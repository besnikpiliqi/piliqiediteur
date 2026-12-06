<?php

namespace Tests\Feature\Cabinets;

use App\Domain\Achats\Actions\CreerFactureAchatAction;
use App\Domain\Achats\Actions\ValiderFactureAchatAction;
use App\Domain\Achats\Enums\StatutFactureAchat;
use App\Domain\Achats\Models\FactureAchat;
use App\Domain\Authorization\OperateurCourant;
use App\Domain\Authorization\PermissionRegistry;
use App\Domain\Cabinets\Actions\AccepterLaDemandeDeLienAction;
use App\Domain\Cabinets\Actions\MettreFinAuLienAction;
use App\Domain\Cabinets\Actions\ReglerLesAutorisationsDuCabinetAction;
use App\Domain\Cabinets\Enums\EtatDuLien;
use App\Domain\Cabinets\Models\LienCabinet;
use App\Domain\Cabinets\Services\TableauDeBordDesClients;
use App\Domain\Cabinets\Support\GardesDesCabinets;
use App\Domain\Catalogue\Models\Produit;
use App\Domain\Contacts\Actions\CreerUneFicheAction;
use App\Domain\Contacts\Actions\ModifierUneFicheAction;
use App\Domain\Contacts\Enums\TypeClient;
use App\Domain\Contacts\Models\Client;
use App\Domain\Contacts\Models\Fournisseur;
use App\Domain\Facturation\Actions\CreerFactureAction;
use App\Domain\Facturation\Actions\EmettreFactureAction;
use App\Domain\Facturation\Models\Facture;
use App\Domain\Tenancy\Enums\ActionAuditee;
use App\Domain\Tenancy\Enums\TypeDActivite;
use App\Domain\Tenancy\Models\Magasin;
use App\Domain\Tenancy\Services\TenantContext;
use App\Domain\Tenancy\Support\FicheLue;
use App\Filament\Cabinet\Resources\ClientDuCabinetResource\Pages\FicheDuClient;
use App\Models\User;
use Closure;
use Database\Factories\SocieteFactory;
use Illuminate\Auth\Access\AuthorizationException;
use Illuminate\Database\QueryException;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Illuminate\Support\Facades\DB;
use Illuminate\Support\Str;
use InvalidArgumentException;
use Livewire\Livewire;
use LogicException;
use ReflectionMethod;
use Tests\TestCase;

/**
 * Les magasins qu'un client ouvre à son cabinet lié (décision de l'éditeur
 * du 11/11/2026, § 5 ter) : tous ses magasins, présents et futurs, par
 * défaut, ou une sélection d'au moins un magasin, réglée avec les
 * autorisations, les mêmes dans chaque magasin choisi. Un magasin non
 * choisi n'est ni listé ni ouvert, et un compte du cabinet le perd dès sa
 * requête suivante ; chaque changement s'inscrit au JET 130 de chaque
 * magasin ajouté ou retiré et aux deux journaux d'audit ; la base refuse
 * une sélection vide, un magasin inconnu ou d'une autre société et une
 * sélection sur un lien qui ouvre tous les magasins.
 */
class MagasinsOuvertsAuCabinetTest extends TestCase
{
    use RefreshDatabase;

    /**
     * Un client qui ne choisit que « Lyon 1 » : le cabinet ouvre ce
     * magasin, ni « Lyon 2 » ni un magasin créé ensuite ; revenir à tous les
     * magasins, présents et futurs, les lui rouvre tous.
     */
    public function test_un_magasin_non_choisi_n_est_ni_liste_ni_ouvert_et_tous_les_magasins_couvre_les_futurs(): void
    {
        $cabinet = $this->ouvrirUnCabinet();
        $lyon1 = $this->ouvrirUneSociete(['nom' => 'Lyon 1']);
        $lyon2 = $this->ouvrirUnAutreMagasin($lyon1, ['nom' => 'Lyon 2']);
        $lien = $this->lierLeCabinet($cabinet, $lyon1);
        $collaborateur = $this->confier($this->collaborateur($cabinet), [$lyon1]);

        $this->regler($lien, [$lyon1->id]);
        $villeurbanne = $this->ouvrirUnAutreMagasin($lyon1, ['nom' => 'Villeurbanne']);
        app(TenantContext::class)->clear();
        $this->assertSame([], collect($this->modificationsDesDroits($villeurbanne))->where('membre.id', $this->proprietaireDuCabinet($cabinet)->id)->all());

        foreach ([$this->proprietaireDuCabinet($cabinet), $collaborateur] as $compte) {
            $compte = $compte->fresh();
            $this->assertTrue($compte->peutOuvrir($lyon1), $compte->name);
            $this->assertFalse($compte->peutOuvrir($lyon2), $compte->name);
            $this->assertFalse($compte->peutOuvrir($villeurbanne), $compte->name);
            $this->assertSame(['Lyon 1'], $compte->magasinsAccessibles()->pluck('nom')->all());
            $this->assertNull($compte->droitsDans($lyon2));
            $this->assertNotNull($compte->droitsDans($lyon1));
        }

        $this->regler($lien, null);
        $this->assertSame(['Lyon 1', 'Lyon 2', 'Villeurbanne'], $collaborateur->fresh()->magasinsAccessibles()->pluck('nom')->all());
        $this->assertTrue($lien->fresh()->tous_les_magasins);
        $this->assertSame([], $lien->fresh()->magasinsChoisis());
    }

    /**
     * Le tableau de bord et la fiche du client, dans l'espace du cabinet, ne
     * comptent ni ne listent un magasin non choisi, ni ses factures à
     * encaisser.
     */
    public function test_le_tableau_de_bord_et_la_fiche_du_client_ignorent_un_magasin_non_choisi(): void
    {
        $cabinet = $this->ouvrirUnCabinet();
        $lyon1 = $this->ouvrirUneSociete(['nom' => 'Lyon 1']);
        $lyon2 = $this->ouvrirUnAutreMagasin($lyon1, ['nom' => 'Lyon 2']);
        $lien = $this->lierLeCabinet($cabinet, $lyon1);
        $this->factureAEncaisser($lyon1, '120.00');
        $this->factureAEncaisser($lyon2, '80.00');
        $this->regler($lien, [$lyon1->id]);
        $proprietaire = $this->proprietaireDuCabinet($cabinet);

        [$ligne] = app(TableauDeBordDesClients::class)->pour($proprietaire);
        $this->assertSame(1, $ligne['magasins']);
        $this->assertSame([1, 12000], [$ligne['factures']['nombre'], $ligne['factures']['restant_du']]);

        $this->dansLEspaceDuCabinet($cabinet, $proprietaire);
        $this->assertSame(['Lyon 1'], array_column(Livewire::test(FicheDuClient::class, ['record' => $lien->uuid])->instance()->magasins(), 'nom'));
    }

    /**
     * Retirer « Lyon 2 » de la sélection ferme son accès au compte déjà
     * ouvert dès sa requête suivante ; le JET 130 de « Lyon 2 » inscrit ses
     * droits qui prennent fin, celui de « Lyon 1 » ne change pas ; les deux
     * journaux d'audit retiennent les magasins ouverts et les autorisations.
     */
    public function test_retirer_un_magasin_ferme_son_acces_et_s_inscrit_au_jet_130_et_aux_deux_journaux(): void
    {
        $cabinet = $this->ouvrirUnCabinet();
        $lyon1 = $this->ouvrirUneSociete(['nom' => 'Lyon 1']);
        $lyon2 = $this->ouvrirUnAutreMagasin($lyon1, ['nom' => 'Lyon 2']);
        $lien = $this->lierLeCabinet($cabinet, $lyon1);
        $proprietaire = $this->proprietaireDuCabinet($cabinet);
        $this->dansLeMagasin($lyon2, $proprietaire);
        $this->get(route('filament.app.pages.dashboard', ['tenant' => $lyon2]))->assertOk();
        $jet130 = [count($this->modificationsDesDroits($lyon1)), count($this->modificationsDesDroits($lyon2))];
        app(TenantContext::class)->clear();

        $this->regler($lien, [$lyon1->id]);

        $this->get(route('filament.app.pages.dashboard', ['tenant' => $lyon2]))->assertNotFound();
        $this->assertCount($jet130[0], $this->modificationsDesDroits($lyon1));
        $dernier = collect($this->modificationsDesDroits($lyon2))->last();
        $this->assertSame($proprietaire->id, $dernier['membre']['id']);
        $this->assertNotNull($dernier['avant']);
        $this->assertNull($dernier['apres']);
        $this->assertCount($jet130[1] + 1, $this->modificationsDesDroits($lyon2));

        $attendu = [['id' => $lyon1->id, 'nom' => 'Lyon 1']];
        foreach ([$lyon1->societe, $cabinet] as $journal) {
            $entree = collect($this->entreesDAudit($journal, ActionAuditee::AutorisationsDuCabinetModifiees))->last();
            $this->assertSame($attendu, $entree->nouvelles_valeurs['magasins'], (string) $journal->raison_sociale);
            $this->assertSame($lien->fresh()->autorisations(), $entree->nouvelles_valeurs['autorisations']);
        }
    }

    /**
     * Une sélection vide ou un magasin d'une autre société sont refusés,
     * sans rien changer ; le propriétaire du
     * client qui accepte une demande de rattachement en ajustant choisit
     * aussi ses magasins.
     */
    public function test_une_selection_vide_ou_un_magasin_d_une_autre_societe_sont_refuses(): void
    {
        $cabinet = $this->ouvrirUnCabinet();
        $lyon1 = $this->societeADeuxMagasins();
        $lien = $this->lierLeCabinet($cabinet, $lyon1);
        $autre = $this->ouvrirUneSociete(['nom' => 'Autre']);

        foreach ([[[], LienCabinet::MESSAGE_SELECTION_VIDE], [[$autre->id], 'Seuls les magasins de votre société s\'ouvrent à votre cabinet.']] as [$magasins, $message]) {
            app(TenantContext::class)->clear();
            $this->assertThrows(fn () => $this->regler($lien, $magasins), InvalidArgumentException::class, $message);
        }

        $this->assertTrue($lien->fresh()->tous_les_magasins);

        $inscrite = $this->ouvrirUneSociete(['nom' => 'Inscrite']);
        $this->ouvrirUnAutreMagasin($inscrite, ['nom' => 'Inscrite 2']);
        $this->demanderLeRattachement($this->ouvrirUnCabinet(SocieteFactory::sirenFictif(), 'Hélène Roux'), $inscrite->societe, 'dirigeant@inscrite.test');
        $demande = LienCabinet::query()->withoutGlobalScopes()->where('societe_id', $inscrite->societe_id)->sole();
        app(AccepterLaDemandeDeLienAction::class)->handle($this->proprietaireDe($inscrite), $demande, null, [$inscrite->id]);
        $this->assertSame([false, [$inscrite->id]], [$demande->fresh()->tous_les_magasins, $demande->fresh()->magasinsChoisis()]);
    }

    /**
     * La base refuse une ligne de sélection d'un magasin inconnu ou d'une
     * autre société (la clé étrangère composite), ou sur un lien qui ouvre
     * tous les magasins, et, à la validation de la
     * transaction, un lien actif qui n'ouvre ni tous les magasins ni aucun.
     */
    public function test_la_base_refuse_une_selection_incoherente(): void
    {
        $cabinet = $this->ouvrirUnCabinet();
        $lyon1 = $this->societeADeuxMagasins();
        $autre = $this->ouvrirUneSociete(['nom' => 'Autre']);
        $lien = $this->lierLeCabinet($cabinet, $lyon1);
        $ligne = fn (int $magasin): array => ['societe_id' => $lyon1->societe_id, 'lien_id' => $lien->id, 'magasin_id' => $magasin];
        $aLaValidation = fn (Closure $ecriture): Closure => $this->dansUnPointDeSauvegarde(function () use ($ecriture): void {
            $ecriture();
            DB::statement('SET CONSTRAINTS ALL IMMEDIATE');
        });

        $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('magasins_cabinet')->insert($ligne($lyon1->id))), QueryException::class, GardesDesCabinets::MAGASINS.' : un lien qui ouvre tous les magasins n\'a pas de sélection');
        $this->assertThrows($aLaValidation(fn () => DB::table('liens_cabinet')->where('id', $lien->id)->update(['tous_les_magasins' => false])), QueryException::class, GardesDesCabinets::SELECTION.' : un lien actif ou une déclaration ouvre tous les magasins du client, ou une sélection d\'au moins un magasin');
        DB::statement('SET CONSTRAINTS ALL DEFERRED');
        DB::table('liens_cabinet')->where('id', $lien->id)->update(['tous_les_magasins' => false]);
        $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('magasins_cabinet')->insert($ligne((int) DB::table('magasins')->max('id') + 1000))), QueryException::class, 'magasins_cabinet_societe_id_magasin_id_foreign');
        $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('magasins_cabinet')->insert($ligne($autre->id))), QueryException::class, 'magasins_cabinet_societe_id_magasin_id_foreign');
        DB::table('magasins_cabinet')->insert($ligne($lyon1->id));
        $this->assertThrows($aLaValidation(fn () => DB::table('magasins_cabinet')->where('lien_id', $lien->id)->delete()), QueryException::class, GardesDesCabinets::SELECTION);
        DB::statement('SET CONSTRAINTS ALL DEFERRED');
        $this->assertSame([$lyon1->id], $lien->fresh()->magasinsChoisis());
    }

    /**
     * La base refuse qu'un compte d'un cabinet lié ou un expert-comptable de
     * la société agisse dans un magasin que le client ne lui ouvre pas
     * (§ 5 ter, point 6) : saisie d'un inventaire d'ouverture, validation,
     * téléchargement des documents par période ; seule la colonne changée
     * se contrôle, si bien que le propriétaire valide encore l'inventaire
     * saisi par le cabinet dans un magasin que le client lui a retiré.
     */
    public function test_la_base_refuse_une_autorisation_du_cabinet_utilisee_dans_un_magasin_non_choisi(): void
    {
        $this->travelTo(self::aParis('2026-03-09 10:00:00'));
        $cabinet = $this->ouvrirUnCabinet();
        $lyon1 = $this->ouvrirUneSociete(['nom' => 'Lyon 1']);
        $lyon2 = $this->ouvrirUnAutreMagasin($lyon1, ['nom' => 'Lyon 2']);
        $lien = $this->lierLeCabinet($cabinet, $lyon1);
        $collaborateur = $this->confier($this->collaborateur($cabinet), [$lyon1]);
        $this->regler($lien, [$lyon1->id]);
        $proprietaire = $this->proprietaireDe($lyon1);
        $refus = GardesDesCabinets::MAGASINS_OUVERTS.' : un compte d\'un cabinet d\'expertise comptable ou un expert-comptable de la société n\'agit que dans un magasin que le client lui ouvre';
        $inventaire = fn (Magasin $magasin, User $compte): int => DB::table('inventaires_ouverture')->insertGetId(['magasin_id' => $magasin->id, 'cree_par' => $compte->id, 'created_at' => now(), 'updated_at' => now()]);
        $telechargement = fn (User $compte, array $magasins): bool => DB::table('telechargements_documents')->insert([
            'uuid' => (string) Str::uuid(), 'societe_id' => $lyon1->societe_id, 'demande_par' => $compte->id, 'demande_par_nom' => $compte->name,
            'magasins' => json_encode($magasins), 'charges_de_la_societe' => false, 'toutes_les_charges' => false, 'du' => '2026-03-01', 'au' => '2026-03-09', 'types' => json_encode(['ventes']), 'origine' => 'toutes',
            'piece_manquante_seulement' => false, 'format' => 'zip', 'selection' => json_encode([]), 'statut' => 'en_attente',
            'expire_le' => self::aParis('2026-03-16 10:00:00'), 'created_at' => now(), 'updated_at' => now(),
        ]);
        $ouvre = fn (User $compte, Magasin $magasin): ?bool => DB::selectOne('select compte_ouvre_le_magasin(?, ?) as ouvre', [$compte->id, $magasin->id])->ouvre;

        $dansLyon1 = $inventaire($lyon1, $collaborateur);
        $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => $inventaire($lyon2, $collaborateur)), QueryException::class, $refus);
        $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => $telechargement($collaborateur, [$lyon1->id, $lyon2->id])), QueryException::class, $refus);
        $this->assertTrue($telechargement($collaborateur, [$lyon1->id]));
        $this->assertSame([true, false, true, true], [$ouvre($collaborateur, $lyon1), $ouvre($collaborateur, $lyon2), $ouvre($this->proprietaireDuCabinet($cabinet), $lyon1), $ouvre($proprietaire, $lyon2)]);

        $this->regler($lien, [$lyon2->id]);
        $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('inventaires_ouverture')->where('id', $dansLyon1)->update(['valide_par' => $collaborateur->id])), QueryException::class, $refus);
        DB::table('inventaires_ouverture')->where('id', $dansLyon1)->update(['valide_par' => $proprietaire->id, 'notes' => 'Validé par le propriétaire']);
        $inventaire($lyon2, $collaborateur);

        $this->regler($lien, null);
        $this->assertSame([true, true], [$ouvre($collaborateur, $lyon1), $ouvre($collaborateur, $lyon2)]);

        $paris = $this->ouvrirUneSociete(['nom' => 'Paris 1']);
        $paris2 = $this->ouvrirUnAutreMagasin($paris, ['nom' => 'Paris 2']);
        $marc = $this->declarerSonExpertComptable($paris, SocieteFactory::sirenFictif());
        $declaration = LienCabinet::query()->withoutGlobalScopes()->where('societe_id', $paris->societe_id)->sole();
        $this->assertSame([true, true, false], [$ouvre($marc, $paris), $ouvre($marc, $paris2), $ouvre($marc, $lyon1)]);
        $this->regler($declaration, [$paris->id]);
        $this->assertSame([true, false], [$ouvre($marc, $paris), $ouvre($marc, $paris2)]);
        $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => $inventaire($paris2, $marc)), QueryException::class, $refus);
        $inventaire($paris, $marc);
        $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => $inventaire($lyon2, $marc)), QueryException::class, $refus);
    }

    /**
     * La validation d'une facture d'achat n'écrit son auteur que dans le
     * grand livre du stock : la base refuse qu'un expert-comptable de la
     * société ou un compte d'un cabinet lié la valide dans un magasin que
     * le client ne lui ouvre pas, même quand le code oublie de le vérifier
     * (§ 5 ter, point 6) ; rien ne s'écrit, et le propriétaire valide
     * ensuite cet achat.
     */
    public function test_la_base_refuse_la_validation_d_un_achat_dans_un_magasin_non_choisi(): void
    {
        $lyon1 = $this->ouvrirUneSociete(['nom' => 'Lyon 1']);
        $lyon2 = $this->ouvrirUnAutreMagasin($lyon1, ['nom' => 'Lyon 2']);
        $marc = $this->expertComptable($lyon1, autorisations: [...PermissionRegistry::casesDuCabinet(PermissionRegistry::parDefautDuCabinet(TypeDActivite::Commerce)), PermissionRegistry::FACTURE_ACHAT_VALIDER])->fresh();
        $this->regler(LienCabinet::query()->withoutGlobalScopes()->where('societe_id', $lyon1->societe_id)->sole(), [$lyon1->id]);
        $proprietaire = $this->proprietaireDe($lyon1);
        $refus = GardesDesCabinets::MAGASINS_OUVERTS.' : un compte d\'un cabinet d\'expertise comptable ou un expert-comptable de la société n\'agit que dans un magasin que le client lui ouvre';
        app(TenantContext::class)->set($lyon2);
        $factureAchat = app(CreerFactureAchatAction::class)->handle($proprietaire, Fournisseur::factory()->create(), [['produit_id' => Produit::factory()->create(['taux_tva' => 20])->id, 'quantite' => 2, 'prix_unitaire_ht' => 10]], ['date_facture' => '2026-01-15']);
        $validerSansControle = fn (User $compte): FactureAchat => app(OperateurCourant::class)->pendant($compte, fn (): FactureAchat => (new ReflectionMethod(ValiderFactureAchatAction::class, 'valider'))->invoke(app(ValiderFactureAchatAction::class), $compte, $factureAchat));

        $this->assertFalse($marc->peutOuvrir($lyon2));
        $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): FactureAchat => $validerSansControle($marc)), QueryException::class, $refus);
        $this->assertSame(StatutFactureAchat::Brouillon, $factureAchat->fresh()->statut);
        $this->assertSame(0, DB::table('mouvements_stock')->where('cree_par', $marc->id)->count());

        $this->assertSame(StatutFactureAchat::Validee, $validerSansControle($proprietaire)->statut);
        $this->assertSame(1, DB::table('mouvements_stock')->where('magasin_id', $lyon2->id)->where('source_id', $factureAchat->id)->where('cree_par', $proprietaire->id)->count());
        app(TenantContext::class)->clear();
    }

    /**
     * Une fiche de fournisseur nomme qui l'a créée et qui l'a modifiée,
     * archivée ou restaurée en dernier : l'action pose ces colonnes, avec
     * leur nom figé, et la base refuse qu'un expert-comptable de la société
     * en écrive une dans un magasin que le client ne lui ouvre pas, même
     * quand le code oublie de le vérifier (constat 5 du lot EC2) ; rien ne
     * s'écrit, et le propriétaire, lui, y écrit.
     */
    public function test_la_base_refuse_une_fiche_de_fournisseur_ecrite_dans_un_magasin_non_choisi(): void
    {
        $lyon1 = $this->ouvrirUneSociete(['nom' => 'Lyon 1']);
        $lyon2 = $this->ouvrirUnAutreMagasin($lyon1, ['nom' => 'Lyon 2']);
        $marc = $this->expertComptable($lyon1, autorisations: [...PermissionRegistry::casesDuCabinet(PermissionRegistry::parDefautDuCabinet(TypeDActivite::Commerce)), PermissionRegistry::FOURNISSEUR_CREATE, PermissionRegistry::FOURNISSEUR_UPDATE])->fresh();
        $this->regler(LienCabinet::query()->withoutGlobalScopes()->where('societe_id', $lyon1->societe_id)->sole(), [$lyon1->id]);
        $proprietaire = $this->proprietaireDe($lyon1);
        $refus = GardesDesCabinets::MAGASINS_OUVERTS.' : un compte d\'un cabinet d\'expertise comptable ou un expert-comptable de la société n\'agit que dans un magasin que le client lui ouvre';
        app(TenantContext::class)->set($lyon1);
        $grossiste = app(CreerUneFicheAction::class)->handle($marc, Fournisseur::class, ['nom' => 'Grossiste Lyonnais', 'pays' => 'FR']);
        app(TenantContext::class)->set($lyon2);
        $fiche = app(CreerUneFicheAction::class)->handle($proprietaire, Fournisseur::class, ['nom' => 'Grossiste de Villeurbanne', 'pays' => 'FR']);
        $ecrireSansControle = fn (User $compte): bool => $fiche->fresh()->noterSonAuteur($compte)->fill(['telephone' => '0400000000'])->save();

        $this->assertSame([$marc->id, $marc->id, $marc->nomPourLHistorique(), $marc->nomPourLHistorique()], [$grossiste->cree_par, $grossiste->modifie_par, $grossiste->cree_par_nom, $grossiste->modifie_par_nom]);
        $this->assertStringStartsWith('Marc Petit (expert-comptable déclaré par la société', (string) $grossiste->cree_par_nom);
        $this->assertSame([$proprietaire->id, $proprietaire->id], [$fiche->cree_par, $fiche->modifie_par]);
        $this->assertFalse($marc->peutOuvrir($lyon2));
        $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): bool => $ecrireSansControle($marc)), QueryException::class, $refus);
        $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): bool => DB::table('fournisseurs')->insert(['societe_id' => $lyon1->societe_id, 'cree_dans_magasin_id' => $lyon2->id, 'modifie_dans_magasin_id' => $lyon2->id, 'nom' => 'Fiche forgée', 'pays' => 'FR', 'cree_par' => $marc->id, 'modifie_par' => $marc->id, 'created_at' => now(), 'updated_at' => now()])), QueryException::class, $refus);
        $this->assertSame([null, 0], [$fiche->fresh()->telephone, DB::table('fournisseurs')->where('nom', 'Fiche forgée')->count()]);

        $this->assertTrue($ecrireSansControle($proprietaire));
        $this->archiverLeFournisseurDeLaSociete($fiche->fresh(), $proprietaire);
        $this->assertSame(['0400000000', $proprietaire->id], [$fiche->fresh()->telephone, Fournisseur::withTrashed()->whereKey($fiche->id)->value('modifie_par')]);
        app(TenantContext::class)->clear();
    }

    /**
     * Une fiche de fournisseur dont l'auteur de la dernière écriture n'ouvre
     * plus le magasin (constat de la relecture du lot ER-PRO) :
     * l'expert-comptable de la société la crée à « Lyon 2 » tant que tous
     * les magasins lui sont ouverts, puis le propriétaire ne lui laisse que
     * « Lyon 1 ». La base refuse alors toute écriture qui le garde pour
     * auteur, même quand le code oublie de le vérifier et que la colonne
     * ne change pas : la modifier en son nom, la modifier sans nommer
     * d'auteur ; l'archiver depuis ce magasin, même sans les événements de
     * la fiche (deleteQuietly(), que la fiche ne refuse pas d'elle-même),
     * est refusé d'abord par la garde de l'archivage, un magasin n'archivant
     * jamais un fournisseur (voir
     * GardesDesCabinets::FOURNISSEURS_ARCHIVES_PAR_LA_SOCIETE) ; rien
     * ne s'écrit, et le propriétaire, nommé auteur, la modifie, puis
     * l'archive depuis l'espace de la société.
     */
    public function test_la_base_refuse_d_ecrire_une_fiche_de_fournisseur_au_nom_d_un_auteur_qui_n_ouvre_plus_le_magasin(): void
    {
        $lyon1 = $this->ouvrirUneSociete(['nom' => 'Lyon 1']);
        $lyon2 = $this->ouvrirUnAutreMagasin($lyon1, ['nom' => 'Lyon 2']);
        $marc = $this->expertComptable($lyon1, autorisations: [...PermissionRegistry::casesDuCabinet(PermissionRegistry::parDefautDuCabinet(TypeDActivite::Commerce)), PermissionRegistry::FOURNISSEUR_CREATE, PermissionRegistry::FOURNISSEUR_UPDATE])->fresh();
        $proprietaire = $this->proprietaireDe($lyon1);
        $refus = GardesDesCabinets::MAGASINS_OUVERTS.' : un compte d\'un cabinet d\'expertise comptable ou un expert-comptable de la société n\'agit que dans un magasin que le client lui ouvre';
        $refusDeLArchivage = GardesDesCabinets::FOURNISSEURS_ARCHIVES_PAR_LA_SOCIETE.' : une fiche de fournisseur ne s\'archive et ne se restaure que dans l\'espace de la société';
        app(TenantContext::class)->set($lyon2);
        $fiche = app(CreerUneFicheAction::class)->handle($marc, Fournisseur::class, ['nom' => 'Grossiste de Villeurbanne', 'pays' => 'FR']);
        $this->assertSame([$marc->id, $marc->id], [$fiche->cree_par, $fiche->modifie_par]);
        $this->regler(LienCabinet::query()->withoutGlobalScopes()->where('societe_id', $lyon1->societe_id)->sole(), [$lyon1->id]);
        app(TenantContext::class)->set($lyon2);

        $this->assertFalse($marc->fresh()->peutOuvrir($lyon2));
        $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): bool => $fiche->fresh()->noterSonAuteur($marc)->fill(['telephone' => '0400000000'])->save()), QueryException::class, $refus);
        $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): bool => $fiche->fresh()->fill(['telephone' => '0400000000'])->save()), QueryException::class, $refus);
        $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): ?bool => app(OperateurCourant::class)->pendant($marc, fn (): ?bool => tap($fiche->fresh(), fn (Fournisseur $relue): bool => $relue->noterSonAuteur($marc)->save())->deleteQuietly())), QueryException::class, $refusDeLArchivage);
        $this->assertSame([null, null, $marc->id], [$fiche->fresh()->telephone, Fournisseur::withTrashed()->whereKey($fiche->id)->value('deleted_at'), $fiche->fresh()->modifie_par]);

        $this->assertTrue($fiche->fresh()->noterSonAuteur($proprietaire)->fill(['telephone' => '0400000000'])->save());
        $this->archiverLeFournisseurDeLaSociete($fiche->fresh(), $proprietaire);
        $this->assertSame(['0400000000', $proprietaire->id, true], [$fiche->fresh()->telephone, Fournisseur::withTrashed()->whereKey($fiche->id)->value('modifie_par'), Fournisseur::withTrashed()->findOrFail($fiche->id)->trashed()]);
        app(TenantContext::class)->clear();
    }

    /**
     * La fiche d'un fournisseur est de la société, mais chaque écriture se
     * contrôle dans le magasin où elle est faite : l'expert-comptable de la
     * société, qui n'ouvre que « Lyon 1 », modifie dans « Lyon 1 » une
     * fiche créée dans « Lyon 2 », qu'il n'ouvre pas ; la fiche garde son
     * magasin de création et retient « Lyon 1 » comme magasin de sa
     * dernière écriture.
     */
    public function test_un_expert_comptable_modifie_dans_un_magasin_ouvert_une_fiche_creee_dans_un_magasin_ferme_a_lui(): void
    {
        $lyon1 = $this->ouvrirUneSociete(['nom' => 'Lyon 1']);
        $lyon2 = $this->ouvrirUnAutreMagasin($lyon1, ['nom' => 'Lyon 2']);
        $marc = $this->expertComptable($lyon1, autorisations: [...PermissionRegistry::casesDuCabinet(PermissionRegistry::parDefautDuCabinet(TypeDActivite::Commerce)), PermissionRegistry::FOURNISSEUR_CREATE, PermissionRegistry::FOURNISSEUR_UPDATE])->fresh();
        $this->regler(LienCabinet::query()->withoutGlobalScopes()->where('societe_id', $lyon1->societe_id)->sole(), [$lyon1->id]);
        $proprietaire = $this->proprietaireDe($lyon1);
        app(TenantContext::class)->set($lyon2);
        $fiche = app(CreerUneFicheAction::class)->handle($proprietaire, Fournisseur::class, ['nom' => 'Grossiste de Villeurbanne', 'pays' => 'FR']);
        $this->assertSame([$lyon2->id, $lyon2->id], [$fiche->cree_dans_magasin_id, $fiche->modifie_dans_magasin_id]);
        $this->assertFalse($marc->peutOuvrir($lyon2));
        $this->assertTrue($marc->peutOuvrir($lyon1));

        app(TenantContext::class)->set($lyon1);
        $lue = Fournisseur::query()->findOrFail($fiche->id);
        $modifiee = app(ModifierUneFicheAction::class)->handle($marc, $lue, FicheLue::de($lue)->valeurs(), ['telephone' => '0400000000']);

        $this->assertSame('0400000000', $modifiee->telephone);
        $relue = Fournisseur::query()->findOrFail($fiche->id);
        $this->assertSame([$lyon2->id, $lyon1->id, $marc->id], [$relue->cree_dans_magasin_id, $relue->modifie_dans_magasin_id, $relue->modifie_par]);
        $this->assertSame($proprietaire->id, $relue->cree_par);
        app(TenantContext::class)->clear();
    }

    /**
     * La base contrôle chaque compte dans le magasin de sa propre colonne,
     * quel que soit le magasin de la création : une écriture au nom de
     * l'expert-comptable dans « Lyon 2 » est refusée, qu'elle soit nommée
     * par la création ou par la dernière modification, même sur une fiche
     * créée dans « Lyon 1 » ; la même fiche écrite partout dans « Lyon 1 »
     * passe.
     */
    public function test_la_base_refuse_l_auteur_d_une_ecriture_dans_un_magasin_qui_ne_lui_est_pas_ouvert_quel_que_soit_le_magasin_de_la_creation(): void
    {
        $lyon1 = $this->ouvrirUneSociete(['nom' => 'Lyon 1']);
        $lyon2 = $this->ouvrirUnAutreMagasin($lyon1, ['nom' => 'Lyon 2']);
        $marc = $this->expertComptable($lyon1, autorisations: [...PermissionRegistry::casesDuCabinet(PermissionRegistry::parDefautDuCabinet(TypeDActivite::Commerce)), PermissionRegistry::FOURNISSEUR_CREATE, PermissionRegistry::FOURNISSEUR_UPDATE])->fresh();
        $this->regler(LienCabinet::query()->withoutGlobalScopes()->where('societe_id', $lyon1->societe_id)->sole(), [$lyon1->id]);
        $proprietaire = $this->proprietaireDe($lyon1);
        $refus = GardesDesCabinets::MAGASINS_OUVERTS.' : un compte d\'un cabinet d\'expertise comptable ou un expert-comptable de la société n\'agit que dans un magasin que le client lui ouvre';
        app(TenantContext::class)->set($lyon1);
        $fiche = app(CreerUneFicheAction::class)->handle($proprietaire, Fournisseur::class, ['nom' => 'Grossiste Lyonnais', 'pays' => 'FR']);
        $ligne = fn (string $nom, int $creeDans, int $modifieDans): array => [
            'societe_id' => $lyon1->societe_id, 'cree_dans_magasin_id' => $creeDans, 'modifie_dans_magasin_id' => $modifieDans,
            'nom' => $nom, 'pays' => 'FR', 'cree_par' => $marc->id, 'modifie_par' => $marc->id, 'created_at' => now(), 'updated_at' => now(),
        ];

        $this->assertSame([$lyon1->id, $lyon1->id], [$fiche->cree_dans_magasin_id, $fiche->modifie_dans_magasin_id]);
        $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): int => DB::table('fournisseurs')->where('id', $fiche->id)->update(['modifie_par' => $marc->id, 'modifie_dans_magasin_id' => $lyon2->id])), QueryException::class, $refus);
        $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): bool => DB::table('fournisseurs')->insert($ligne('Forgé 1', $lyon1->id, $lyon2->id))), QueryException::class, $refus);
        $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): bool => DB::table('fournisseurs')->insert($ligne('Forgé 2', $lyon2->id, $lyon1->id))), QueryException::class, $refus);
        $this->assertSame([0, $proprietaire->id], [DB::table('fournisseurs')->whereIn('nom', ['Forgé 1', 'Forgé 2'])->count(), DB::table('fournisseurs')->where('id', $fiche->id)->value('modifie_par')]);

        $this->assertTrue(DB::table('fournisseurs')->insert($ligne('Grossiste de Lyon 1', $lyon1->id, $lyon1->id)));
        $this->assertSame(1, DB::table('fournisseurs')->where('nom', 'Grossiste de Lyon 1')->count());
        $this->assertSame(1, DB::table('fournisseurs')->where('id', $fiche->id)->update(['modifie_par' => $marc->id, 'modifie_dans_magasin_id' => $lyon1->id]));
        app(TenantContext::class)->clear();
    }

    /**
     * Une fiche créée dans « Lyon 1 » par l'expert-comptable de la société,
     * à qui la déclaration n'ouvre que « Lyon 1 » : déplacer sa création
     * vers « Lyon 2 », qui ne lui est pas ouvert, sans toucher à son
     * auteur, est refusé à tous par la base, qui fige le magasin de la
     * création. Sans ce déclencheur (retiré ou désactivé, ce que la
     * vérification de l'isolation de chaque nuit signale), la garde des
     * magasins ouverts le refuse encore : elle contrôle l'auteur de la
     * création dès que son magasin change, même quand son compte ne change
     * pas. Le déclencheur revient avec l'annulation du point de
     * sauvegarde, et la fiche reste née dans « Lyon 1 ».
     */
    public function test_la_creation_d_une_fiche_ne_se_deplace_pas_vers_un_magasin_que_le_client_n_ouvre_pas_a_son_auteur(): void
    {
        $lyon1 = $this->ouvrirUneSociete(['nom' => 'Lyon 1']);
        $lyon2 = $this->ouvrirUnAutreMagasin($lyon1, ['nom' => 'Lyon 2']);
        $marc = $this->expertComptable($lyon1, autorisations: [...PermissionRegistry::casesDuCabinet(PermissionRegistry::parDefautDuCabinet(TypeDActivite::Commerce)), PermissionRegistry::FOURNISSEUR_CREATE, PermissionRegistry::FOURNISSEUR_UPDATE])->fresh();
        $this->regler(LienCabinet::query()->withoutGlobalScopes()->where('societe_id', $lyon1->societe_id)->sole(), [$lyon1->id]);
        $refusDeLaGarde = GardesDesCabinets::MAGASINS_OUVERTS.' : un compte d\'un cabinet d\'expertise comptable ou un expert-comptable de la société n\'agit que dans un magasin que le client lui ouvre';
        app(TenantContext::class)->set($lyon1);
        $fiche = app(CreerUneFicheAction::class)->handle($marc, Fournisseur::class, ['nom' => 'Grossiste de l\'expert-comptable', 'pays' => 'FR']);
        app(TenantContext::class)->clear();
        $deplacerSaCreation = fn (): int => DB::table('fournisseurs')->where('id', $fiche->id)->update(['cree_dans_magasin_id' => $lyon2->id]);
        $actif = fn (): mixed => DB::table('pg_trigger')->where('tgname', 'fournisseurs_cree_dans_magasin_id_figee')->value('tgenabled');

        $this->assertSame([$marc->id, $lyon1->id], [(int) DB::table('fournisseurs')->where('id', $fiche->id)->value('cree_par'), (int) DB::table('fournisseurs')->where('id', $fiche->id)->value('cree_dans_magasin_id')]);
        $this->assertThrows($this->dansUnPointDeSauvegarde($deplacerSaCreation), QueryException::class, 'fournisseurs.cree_dans_magasin_id : valeur figée, changement refusé');
        $this->assertThrows($this->dansUnPointDeSauvegarde(function () use ($deplacerSaCreation): int {
            DB::statement('alter table fournisseurs disable trigger fournisseurs_cree_dans_magasin_id_figee');

            return $deplacerSaCreation();
        }), QueryException::class, $refusDeLaGarde);

        $this->assertSame('O', $actif());
        $this->assertSame($lyon1->id, (int) DB::table('fournisseurs')->where('id', $fiche->id)->value('cree_dans_magasin_id'));
    }

    /**
     * Un collaborateur dont le lien du cabinet a pris fin, et un
     * expert-comptable de la société dont la déclaration n'est plus en
     * attente, n'ouvrent plus aucun magasin du client : la base refuse
     * leurs insertions et leurs modifications de fiches de fournisseur,
     * et l'action refuse le geste par leurs droits ; rien ne s'écrit.
     * Les gardes différées de la déclaration jouent avant que ses
     * déclencheurs soient désactivés : PostgreSQL refuse de modifier une
     * table qui a encore des contrôles différés en attente.
     */
    public function test_un_collaborateur_sans_lien_actif_ou_un_expert_comptable_dont_la_declaration_a_pris_fin_n_ecrit_aucune_fiche(): void
    {
        $refus = GardesDesCabinets::MAGASINS_OUVERTS.' : un compte d\'un cabinet d\'expertise comptable ou un expert-comptable de la société n\'agit que dans un magasin que le client lui ouvre';
        $cabinet = $this->ouvrirUnCabinet();
        $lyon1 = $this->ouvrirUneSociete(['nom' => 'Lyon 1']);
        $lien = $this->lierLeCabinet($cabinet, $lyon1);
        $collaborateur = $this->confier($this->collaborateur($cabinet), [$lyon1]);
        $proprietaire = $this->proprietaireDe($lyon1);
        app(TenantContext::class)->set($lyon1);
        $fiche = app(CreerUneFicheAction::class)->handle($proprietaire, Fournisseur::class, ['nom' => 'Grossiste Lyonnais', 'pays' => 'FR']);
        app(TenantContext::class)->clear();
        $ecrire = fn (Magasin $magasin, User $compte, string $nom): bool => DB::table('fournisseurs')->insert([
            'societe_id' => $magasin->societe_id, 'cree_dans_magasin_id' => $magasin->id, 'modifie_dans_magasin_id' => $magasin->id,
            'nom' => $nom, 'pays' => 'FR', 'cree_par' => $compte->id, 'modifie_par' => $compte->id, 'created_at' => now(), 'updated_at' => now(),
        ]);
        $modifier = fn (Magasin $magasin, User $compte): int => DB::table('fournisseurs')->where('id', $fiche->id)->update(['modifie_par' => $compte->id, 'modifie_dans_magasin_id' => $magasin->id]);

        $this->assertTrue($ecrire($lyon1, $collaborateur, 'Grossiste du cabinet'));
        $this->assertSame(1, $modifier($lyon1, $collaborateur));

        app(MettreFinAuLienAction::class)->handle($proprietaire, $lien);
        app(TenantContext::class)->clear();
        $this->assertFalse($collaborateur->fresh()->peutOuvrir($lyon1));
        $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): bool => $ecrire($lyon1, $collaborateur, 'Grossiste refusé')), QueryException::class, $refus);
        $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): int => $modifier($lyon1, $collaborateur)), QueryException::class, $refus);
        app(TenantContext::class)->set($lyon1);
        $lue = Fournisseur::query()->findOrFail($fiche->id);
        $this->assertThrows(fn () => app(ModifierUneFicheAction::class)->handle($collaborateur->fresh(), $lue, FicheLue::de($lue)->valeurs(), ['telephone' => '0400000000']), AuthorizationException::class);
        app(TenantContext::class)->clear();
        $this->assertSame([0, 1], [DB::table('fournisseurs')->where('nom', 'Grossiste refusé')->count(), DB::table('fournisseurs')->where('id', $fiche->id)->where('modifie_par', $collaborateur->id)->count()]);

        $paris = $this->ouvrirUneSociete(['nom' => 'Paris 1']);
        $marc = $this->declarerSonExpertComptable($paris, SocieteFactory::sirenFictif());
        $declaration = LienCabinet::query()->withoutGlobalScopes()->where('societe_id', $paris->societe_id)->sole();
        $this->assertTrue($ecrire($paris, $marc, 'Grossiste du comptable'));

        DB::beginTransaction();

        try {
            DB::statement('SET CONSTRAINTS ALL IMMEDIATE');
            DB::statement('ALTER TABLE liens_cabinet DISABLE TRIGGER USER');
            DB::table('liens_cabinet')->where('id', $declaration->id)->update(['etat' => EtatDuLien::Termine->value]);
            $this->assertFalse($marc->fresh()->peutOuvrir($paris));
            $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): bool => $ecrire($paris, $marc, 'Grossiste refusé du comptable')), QueryException::class, $refus);
            $this->assertSame(0, DB::table('fournisseurs')->where('nom', 'Grossiste refusé du comptable')->count());
        } finally {
            DB::rollBack();
        }
    }

    /**
     * La garde refuse une colonne de magasin absente, à l'écriture comme à
     * la pose : sur une table d'essai dont le déclencheur nomme un magasin
     * que la table n'a pas, l'insertion au nom d'un compte est refusée ;
     * et la pose de la garde sur les fournisseurs, privés de la colonne de
     * leur dernière écriture, lève une erreur qui la nomme. Le DDL est
     * annulé avec le point de sauvegarde.
     */
    public function test_la_garde_refuse_une_colonne_du_magasin_absente_a_l_ecriture_et_a_la_pose(): void
    {
        $lyon1 = $this->ouvrirUneSociete(['nom' => 'Lyon 1']);
        $marc = $this->expertComptable($lyon1)->fresh();

        DB::beginTransaction();

        try {
            DB::statement('CREATE TABLE essai_garde (id bigserial primary key, cree_par bigint)');
            DB::statement('CREATE TRIGGER essai BEFORE INSERT OR UPDATE ON essai_garde FOR EACH ROW EXECUTE FUNCTION garde_'.GardesDesCabinets::MAGASINS_OUVERTS."('cree_par:faute')");
            $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): bool => DB::table('essai_garde')->insert(['cree_par' => $marc->id])), QueryException::class, 'la colonne du magasin de l\'auteur manque à cette table');
            $this->assertSame(0, DB::table('essai_garde')->count());
        } finally {
            DB::rollBack();
        }

        DB::beginTransaction();

        try {
            GardesDesCabinets::retirerLesMagasinsOuverts('fournisseurs');
            DB::statement('ALTER TABLE fournisseurs DROP COLUMN modifie_dans_magasin_id CASCADE');
            $this->assertThrows(fn () => GardesDesCabinets::poserLesMagasinsOuverts('fournisseurs'), LogicException::class, 'La garde des magasins ouverts de fournisseurs lit modifie_par et modifie_dans_magasin_id, que la table n\'a pas.');
        } finally {
            DB::rollBack();
        }
    }

    /**
     * Chaque table où un compte agit dans un magasin porte la garde, sur
     * les colonnes qui nomment ce compte ; une table où une colonne nomme
     * l'auteur de chaque écriture la porte sur toute modification, cette
     * colonne marquée pour être contrôlée même inchangée.
     */
    public function test_chaque_table_ou_un_compte_agit_dans_un_magasin_porte_la_garde_des_magasins_ouverts(): void
    {
        $declencheurs = collect(DB::select('select c.relname as table_, pg_get_triggerdef(t.oid) as definition from pg_trigger t join pg_class c on c.oid = t.tgrelid where t.tgname = ? and not t.tgisinternal order by c.relname', [GardesDesCabinets::MAGASINS_OUVERTS]))
            ->mapWithKeys(fn (object $declencheur): array => [$declencheur->table_ => $declencheur->definition]);

        $this->assertEqualsCanonicalizing(array_keys(GardesDesCabinets::AUTEURS_DANS_UN_MAGASIN), $declencheurs->keys()->all());
        $this->assertSame(['fournisseurs' => 'modifie_par'], GardesDesCabinets::AUTEUR_DE_CHAQUE_ECRITURE);
        $this->assertSame(['fournisseurs' => ['cree_par' => 'cree_dans_magasin_id', 'modifie_par' => 'modifie_dans_magasin_id']], GardesDesCabinets::MAGASIN_DE_L_AUTEUR);

        foreach (GardesDesCabinets::AUTEURS_DANS_UN_MAGASIN as $table => $colonnes) {
            $aChaqueEcriture = GardesDesCabinets::AUTEUR_DE_CHAQUE_ECRITURE[$table] ?? null;
            $this->assertStringContainsString($aChaqueEcriture === null ? 'BEFORE INSERT OR UPDATE OF '.implode(', ', $colonnes).' ON public.'.$table : 'BEFORE INSERT OR UPDATE ON public.'.$table, (string) $declencheurs[$table]);
            $this->assertStringEndsWith("garde_magasins_ouverts_a_l_expert_comptable('".implode("', '", array_map(fn (string $colonne): string => ($colonne === $aChaqueEcriture ? '*' : '').$colonne.(isset(GardesDesCabinets::MAGASIN_DE_L_AUTEUR[$table][$colonne]) ? ':'.GardesDesCabinets::MAGASIN_DE_L_AUTEUR[$table][$colonne] : ''), $colonnes))."')", (string) $declencheurs[$table]);
        }
    }

    /**
     * Une facture à un professionnel émise et à encaisser dans ce magasin.
     */
    private function factureAEncaisser(Magasin $magasin, string $montant): Facture
    {
        app(TenantContext::class)->set($magasin);
        $this->completerIdentiteLegale($magasin);
        $vendeur = self::responsableDeTest($magasin);
        $produit = Produit::factory()->create(['prix_vente_ttc' => $montant, 'taux_tva' => 20, 'suivi_stock' => false]);
        $client = Client::factory()->create(['nom' => 'Client professionnel', 'type_client' => TypeClient::Professionnel, 'siren' => '732829320']);
        $facture = app(EmettreFactureAction::class)->handle($vendeur, app(CreerFactureAction::class)->handle($vendeur, $client, [['produit_id' => $produit->id, 'quantite' => 1]]));
        app(TenantContext::class)->clear();

        return $facture;
    }

    /**
     * Une société validée à deux magasins, Lyon 1 et Lyon 2 ; rend Lyon 1.
     */
    private function societeADeuxMagasins(): Magasin
    {
        $lyon1 = $this->ouvrirUneSociete(['nom' => 'Lyon 1']);
        $this->ouvrirUnAutreMagasin($lyon1, ['nom' => 'Lyon 2']);
        app(TenantContext::class)->clear();

        return $lyon1->fresh();
    }

    /**
     * @param  list<int>|null  $magasins
     */
    private function regler(LienCabinet $lien, ?array $magasins): void
    {
        app(TenantContext::class)->clear();
        app(ReglerLesAutorisationsDuCabinetAction::class)->handle($this->proprietaireDe($lien->client()->firstOrFail()->magasins()->orderBy('id')->firstOrFail()), $lien, $lien->autorisations(), $magasins);
        app(TenantContext::class)->clear();
    }
}
