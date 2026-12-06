<?php

namespace Tests\Feature\Contacts;

use App\Domain\Achats\Actions\CreerFactureAchatAction;
use App\Domain\Achats\Actions\ModifierFactureAchatAction;
use App\Domain\Achats\Actions\ValiderFactureAchatAction;
use App\Domain\Achats\Enums\StatutFactureAchat;
use App\Domain\Achats\Models\FactureAchat;
use App\Domain\Authorization\PermissionRegistry;
use App\Domain\Catalogue\Models\Produit;
use App\Domain\Contacts\Actions\ArchiverUneFicheAction;
use App\Domain\Contacts\Actions\CreerUneFicheAction;
use App\Domain\Contacts\Actions\GererLesFournisseursDeLaSocieteAction;
use App\Domain\Contacts\Actions\ModifierUneFicheAction;
use App\Domain\Contacts\Models\Fournisseur;
use App\Domain\Contacts\Support\DoublonDUneFiche;
use App\Domain\Tenancy\Enums\RoleMagasin;
use App\Domain\Tenancy\Exceptions\TenantContextMissingException;
use App\Domain\Tenancy\Models\Magasin;
use App\Domain\Tenancy\Models\Societe;
use App\Domain\Tenancy\Services\TenantContext;
use App\Domain\Tenancy\Support\FicheLue;
use App\Models\User;
use Closure;
use Illuminate\Auth\Access\AuthorizationException;
use Illuminate\Database\QueryException;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Illuminate\Support\Facades\DB;
use Illuminate\Support\Facades\Gate;
use Illuminate\Support\Facades\Validator;
use LogicException;
use PHPUnit\Framework\Attributes\DataProvider;
use Tests\TestCase;

/**
 * Un fournisseur est de la société (BelongsToSociete), jamais d'un
 * magasin : il se propose de lui-même dans chacun de ses magasins, se
 * modifie et s'archive depuis n'importe lequel, et ne sort jamais de sa
 * société. Ses achats, ses produits, son stock et ses prix restent ceux de
 * chaque magasin, qui le visent par une clé composée (societe_id,
 * fournisseur_id). Sa fiche retient le magasin de sa création et celui de
 * sa dernière écriture, et ne s'écrit que dans un magasin.
 *
 * La société « Lyon » a deux magasins, « Lyon 1 » et « Lyon 2 » ; la société
 * « Marseille » en a un.
 */
class FournisseursDeLaSocieteTest extends TestCase
{
    use RefreshDatabase;

    /**
     * Les tables qu'écrit une facture d'achat saisie ou corrigée.
     *
     * @var list<string>
     */
    private const TABLES_DES_ACHATS = ['factures_achat', 'lignes_achat', 'taux_factures_achat', 'pieces_fournisseur', 'journal_audit'];

    private Magasin $lyon1;

    private Magasin $lyon2;

    private Magasin $marseille;

    protected function setUp(): void
    {
        parent::setUp();
        $this->travelTo(self::aParis('2026-10-09 10:00:00'));
        $this->lyon1 = $this->ouvrirUneSociete(['nom' => 'Lyon 1']);
        $this->lyon2 = $this->ouvrirUnAutreMagasin($this->lyon1, ['nom' => 'Lyon 2']);
        $this->marseille = $this->ouvrirUneSociete(['nom' => 'Marseille']);
        app(TenantContext::class)->clear();
    }

    /**
     * Créé dans « Lyon 1 », le fournisseur est proposé dans « Lyon 1 » comme
     * dans « Lyon 2 », jamais dans « Marseille » ; la règle « exists » d'un
     * choix de formulaire l'accepte dans la société et le refuse ailleurs.
     */
    public function test_un_fournisseur_cree_dans_un_magasin_est_propose_dans_chaque_magasin_de_la_societe_et_jamais_ailleurs(): void
    {
        $fournisseur = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais']);
        $contexte = app(TenantContext::class);
        $existe = fn (): bool => Validator::make(['fournisseur' => $fournisseur->id], ['fournisseur' => [Fournisseur::regleExisteDansLaSociete()]])->passes();

        $this->assertSame([$fournisseur->id], $contexte->runAs($this->lyon1, fn (): array => Fournisseur::query()->pluck('id')->all()));
        $this->assertSame([$fournisseur->id], $contexte->runAs($this->lyon2, fn (): array => Fournisseur::query()->pluck('id')->all()));
        $this->assertSame([], $contexte->runAs($this->marseille, fn (): array => Fournisseur::query()->pluck('id')->all()));
        $this->assertTrue($contexte->runAs($this->lyon2, $existe));
        $this->assertFalse($contexte->runAs($this->marseille, $existe));
    }

    /**
     * Archivée depuis l'espace de la société, la fiche reste de la société : « Lyon 1 » la
     * lit archivée, aucun magasin ne la propose, la règle « exists » la
     * refuse (sauf parmi les fournisseurs archivés compris) ; « Marseille »
     * ne la voit jamais.
     */
    public function test_une_fiche_archivee_reste_de_la_societe_et_n_est_proposee_nulle_part(): void
    {
        $fournisseur = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais']);
        $contexte = app(TenantContext::class);
        $this->archiverLeFournisseurDeLaSociete($fournisseur);
        $existe = fn (): bool => Validator::make(['fournisseur' => $fournisseur->id], ['fournisseur' => [Fournisseur::regleExisteDansLaSociete()]])->passes();
        $existeParmiLesArchives = fn (): bool => Validator::make(['fournisseur' => $fournisseur->id], ['fournisseur' => [Fournisseur::regleExisteDansLaSociete(Fournisseur::withTrashed())]])->passes();

        foreach ([$this->lyon1, $this->lyon2] as $magasin) {
            $this->assertNotNull($contexte->runAs($magasin, fn (): ?Fournisseur => Fournisseur::withTrashed()->find($fournisseur->id)));
            $this->assertNull($contexte->runAs($magasin, fn (): ?Fournisseur => Fournisseur::query()->find($fournisseur->id)));
            $this->assertSame(0, $contexte->runAs($magasin, fn (): int => Fournisseur::withTrashed()->proposables()->count()));
            $this->assertFalse($contexte->runAs($magasin, $existe));
            $this->assertTrue($contexte->runAs($magasin, $existeParmiLesArchives));
        }

        $this->assertNull($contexte->runAs($this->marseille, fn (): ?Fournisseur => Fournisseur::withTrashed()->find($fournisseur->id)));
        $this->assertFalse($contexte->runAs($this->marseille, $existeParmiLesArchives));
    }

    /**
     * @return array<string, array{0: Closure(User, Fournisseur, list<array<string, mixed>>, FactureAchat): FactureAchat, 1: bool}>
     */
    public static function achatsAvecLeFournisseurDUneAutreSociete(): array
    {
        $gestes = [
            'facture d\'achat créée' => static fn (User $auteur, Fournisseur $fournisseur, array $lignes): FactureAchat => app(CreerFactureAchatAction::class)->handle($auteur, $fournisseur, $lignes, ['date_facture' => '2026-10-09']),
            'brouillon d\'achat modifié' => static fn (User $auteur, Fournisseur $fournisseur, array $lignes, FactureAchat $brouillon): FactureAchat => app(ModifierFactureAchatAction::class)->handle($auteur, $brouillon, $fournisseur, $lignes, ['date_facture' => '2026-10-09']),
        ];
        $cas = [];

        foreach ($gestes as $nom => $geste) {
            foreach (['telle que chargée' => false, 'societe_id changé en mémoire' => true] as $etat => $societeChangee) {
                $cas["{$nom}, fiche {$etat}"] = [$geste, $societeChangee];
            }
        }

        return $cas;
    }

    /**
     * Une facture d'achat saisie ou corrigée relit le fournisseur reçu dans
     * la société avant toute écriture : celui d'une autre société, tel que
     * chargé là-bas ou avec son societe_id changé en mémoire, est refusé,
     * le brouillon garde son fournisseur et rien ne s'écrit ; le même geste
     * réussit avec le fournisseur d'un autre magasin de la société.
     *
     * @param  Closure(User, Fournisseur, list<array<string, mixed>>, FactureAchat): FactureAchat  $geste
     */
    #[DataProvider('achatsAvecLeFournisseurDUneAutreSociete')]
    public function test_le_fournisseur_d_une_autre_societe_deja_charge_est_refuse_sans_rien_ecrire(Closure $geste, bool $societeChangee): void
    {
        $etranger = $this->fournisseurCreeDans($this->marseille, ['nom' => 'Grossiste Marseillais']);
        $deLyon2 = $this->fournisseurCreeDans($this->lyon2, ['nom' => 'Grossiste de Villeurbanne']);
        $local = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais']);
        app(TenantContext::class)->set($this->lyon1);
        $produit = Produit::factory()->create();
        $lignes = [['produit_id' => $produit->id, 'quantite' => 2, 'prix_unitaire_ht' => 1]];
        $brouillon = app(CreerFactureAchatAction::class)->handle(self::auteur(), $local, $lignes, ['date_facture' => '2026-10-09']);

        $this->assertSame($local->id, $geste(self::auteur(), $local, $lignes, $brouillon)->fournisseur_id);
        $this->assertSame($deLyon2->id, $geste(self::auteur(), $deLyon2, $lignes, $brouillon)->fournisseur_id);

        if ($societeChangee) {
            $etranger->setAttribute('societe_id', $this->lyon1->societe_id);
        }

        $avant = $this->instantaneDesTables(...self::TABLES_DES_ACHATS);

        $this->assertThrows(fn () => $geste(self::auteur(), $etranger, $lignes, $brouillon), LogicException::class, Fournisseur::REFUS_AUTRE_SOCIETE);

        $this->assertSame($avant, $this->instantaneDesTables(...self::TABLES_DES_ACHATS));
    }

    /**
     * Le fournisseur de la société, créé dans « Lyon 1 », sert un achat de
     * « Lyon 2 » : son produit de « Lyon 2 » l'a pour fournisseur, et le
     * produit de même référence de « Lyon 1 » garde le sien (aucun).
     */
    public function test_le_fournisseur_d_un_autre_magasin_de_la_societe_sert_a_un_achat_et_au_produit_de_ce_seul_magasin(): void
    {
        $fournisseur = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais']);
        $contexte = app(TenantContext::class);
        $produitDeLyon1 = $contexte->runAs($this->lyon1, fn (): Produit => Produit::factory()->create(['reference' => 'CAB-1', 'nom' => 'Câble']));

        $produitDeLyon2 = $contexte->runAs($this->lyon2, function () use ($fournisseur): Produit {
            $produit = Produit::factory()->create(['reference' => 'CAB-1', 'nom' => 'Câble']);
            $facture = app(CreerFactureAchatAction::class)->handle(self::auteur(), $fournisseur, [['produit_id' => $produit->id, 'quantite' => 3, 'prix_unitaire_ht' => 4]], ['date_facture' => '2026-10-09']);
            $validee = app(ValiderFactureAchatAction::class)->handle(self::auteur(), $facture);
            $this->assertSame([StatutFactureAchat::Validee, $fournisseur->id], [$validee->statut, $validee->fournisseur_id]);

            return $produit->fresh() ?? $produit;
        });

        $this->assertSame($fournisseur->id, $produitDeLyon2->fournisseur_id);
        $this->assertNull($contexte->runAs($this->lyon1, fn (): ?int => $produitDeLyon1->fresh()?->fournisseur_id));
    }

    /**
     * Le fournisseur archivé d'une autre société ne se lit pas par la
     * relation d'un produit, même si l'identifiant y pointe. La base refuse
     * d'abord une telle référence (clé composée) ; le test la fabrique
     * malgré elle, comme le propriétaire des tables, pour éprouver la
     * relation.
     */
    public function test_le_fournisseur_archive_d_une_autre_societe_ne_se_lit_pas_par_la_relation(): void
    {
        $contexte = app(TenantContext::class);
        $fournisseurDeMarseille = $contexte->runAs($this->marseille, fn (): Fournisseur => Fournisseur::factory()->create(['deleted_at' => now()]));
        $contexte->set($this->lyon1);
        $produit = Produit::factory()->create();
        $pointerVersMarseille = fn (): int => $this->ecrireSansDeclencheurs('produits', $produit->id, ['fournisseur_id' => $fournisseurDeMarseille->id]);

        $this->assertRefuseeParLaCleDeLaSociete($pointerVersMarseille, 'produits', 'fournisseur_id');
        $this->falsifierMalgreLaCleDeLaSociete('produits', 'fournisseur_id');
        $pointerVersMarseille();

        $this->assertNull($produit->fresh(['fournisseur'])?->fournisseur);
    }

    /**
     * L'autre côté : le fournisseur archivé d'un autre magasin de la
     * société se lit par la relation du produit de « Lyon 2 ».
     */
    public function test_le_fournisseur_archive_d_un_autre_magasin_de_la_societe_se_lit_par_la_relation(): void
    {
        $contexte = app(TenantContext::class);
        $archive = $contexte->runAs($this->lyon1, fn (): Fournisseur => Fournisseur::factory()->create(['nom' => 'Grossiste fermé', 'deleted_at' => now()]));
        $contexte->set($this->lyon2);
        $produit = Produit::factory()->create();
        $produit->rattacherAuFournisseur($archive->id);

        $fournisseur = $produit->fresh(['fournisseur'])?->fournisseur;

        $this->assertNotNull($fournisseur);
        $this->assertSame([$archive->id, true], [$fournisseur->id, $fournisseur->trashed()]);
    }

    /**
     * La base refuse qu'un achat ou un produit vise le fournisseur d'une
     * autre société (clé composée) ; la même écriture vers un fournisseur
     * créé dans l'autre magasin de la société passe.
     */
    public function test_la_base_refuse_qu_un_achat_ou_un_produit_vise_le_fournisseur_d_une_autre_societe(): void
    {
        $deMarseille = $this->fournisseurCreeDans($this->marseille);
        $deLyon2 = $this->fournisseurCreeDans($this->lyon2);
        app(TenantContext::class)->set($this->lyon1);
        $achat = FactureAchat::factory()->create();
        $produit = Produit::factory()->create();

        foreach ([['factures_achat', $achat->id], ['produits', $produit->id]] as [$table, $identifiant]) {
            $this->assertRefuseeParLaCleDeLaSociete(fn (): int => $this->ecrireSansDeclencheurs($table, $identifiant, ['fournisseur_id' => $deMarseille->id]), $table, 'fournisseur_id');
            $this->assertSame(1, $this->dansUnPointDeSauvegarde(fn (): int => $this->ecrireSansDeclencheurs($table, $identifiant, ['fournisseur_id' => $deLyon2->id]))());
            $this->assertSame($deLyon2->id, (int) DB::table($table)->where('id', $identifiant)->value('fournisseur_id'));
        }
    }

    /**
     * La société d'un produit et d'un achat est toujours celle de leur
     * magasin : une création qui reçoit celle d'une autre société
     * l'ignore, un changement en mémoire est refusé par le modèle, et la
     * base refuse un changement direct (clé composée vers leur magasin).
     */
    public function test_la_societe_d_un_produit_et_d_un_achat_est_celle_de_leur_magasin_et_ne_change_jamais(): void
    {
        app(TenantContext::class)->set($this->lyon1);
        $produit = Produit::factory()->create(['societe_id' => $this->marseille->societe_id]);
        $achat = FactureAchat::factory()->create(['societe_id' => $this->marseille->societe_id]);

        $this->assertSame([$this->lyon1->societe_id, $this->lyon1->societe_id], [$produit->societe_id, $achat->societe_id]);

        foreach ([$produit, $achat] as $donnee) {
            $this->assertThrows(fn () => $donnee->forceFill(['societe_id' => $this->marseille->societe_id])->save(), LogicException::class, 'La société d\'une donnée d\'un magasin ne change jamais.');
        }

        $this->assertRefuseeParLaCleDeLaSociete(fn (): int => $this->ecrireSansDeclencheurs('produits', $produit->id, ['societe_id' => $this->marseille->societe_id]), 'produits', 'magasin_id');

        try {
            $this->dansUnPointDeSauvegarde(fn (): int => $this->ecrireSansDeclencheurs('factures_achat', $achat->id, ['societe_id' => $this->marseille->societe_id]))();
            $this->fail('La base accepte qu\'un achat change de société.');
        } catch (QueryException $refus) {
            $this->assertSame('23503', $refus->errorInfo[0] ?? null, $refus->getMessage());
            $this->assertStringContainsString('"factures_achat_societe_id_', (string) ($refus->errorInfo[2] ?? ''));
        }

        foreach (['produits' => $produit->id, 'factures_achat' => $achat->id] as $table => $identifiant) {
            $this->assertSame($this->lyon1->societe_id, (int) DB::table($table)->where('id', $identifiant)->value('societe_id'));
        }
    }

    /**
     * Sans société active (tâche sans contexte), une fiche de fournisseur ne
     * s'écrit pas : sa création, sa modification et son archivage sont
     * refusés par le modèle, et rien ne s'écrit.
     */
    public function test_une_fiche_de_fournisseur_ne_s_ecrit_pas_sans_societe_active(): void
    {
        $fiche = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais']);
        $proprietaire = $this->proprietaireDe($this->lyon1);
        $avant = $this->instantaneDesTables('fournisseurs');
        $lue = app(TenantContext::class)->runAs($this->lyon1, fn (): Fournisseur => Fournisseur::query()->findOrFail($fiche->id));
        app(TenantContext::class)->clear();

        $this->assertThrows(fn () => (new Fournisseur(['nom' => 'Grossiste forgé']))->noterSonAuteur($proprietaire)->save(), LogicException::class, Fournisseur::REFUS_SANS_SOCIETE);
        $this->assertThrows(fn () => $lue->fill(['telephone' => '0400000000'])->save(), LogicException::class, Fournisseur::REFUS_SANS_SOCIETE);
        $this->assertThrows(fn () => $lue->noterSonAuteur($proprietaire)->save(), LogicException::class, Fournisseur::REFUS_SANS_SOCIETE);

        $this->assertSame($avant, $this->instantaneDesTables('fournisseurs'));
    }

    /**
     * Chaque écriture retient le magasin où elle est faite : la création
     * (création et dernière écriture), la modification dans l'autre
     * magasin, puis l'archivage et la restauration, faits dans l'espace de
     * la société (magasin d'écriture nul) ; ni le magasin ni la société ne
     * se reçoivent d'un formulaire (hors $fillable).
     */
    public function test_chaque_ecriture_retient_le_magasin_ou_elle_est_faite(): void
    {
        $contexte = app(TenantContext::class);
        $proprietaire = $this->proprietaireDe($this->lyon1);
        $magasins = fn (): array => array_map(fn (mixed $magasin): ?int => $magasin === null ? null : (int) $magasin, array_values((array) DB::table('fournisseurs')->where('nom', 'Grossiste Lyonnais')->first(['cree_dans_magasin_id', 'modifie_dans_magasin_id'])));

        $fiche = $contexte->runAs($this->lyon1, fn (): Fournisseur => app(CreerUneFicheAction::class)->handle($proprietaire, Fournisseur::class, ['nom' => 'Grossiste Lyonnais', 'pays' => 'FR']));
        $this->assertSame([$this->lyon1->id, $this->lyon1->id], $magasins());

        $contexte->runAs($this->lyon2, function () use ($fiche, $proprietaire): void {
            $lue = Fournisseur::query()->findOrFail($fiche->id);
            app(ModifierUneFicheAction::class)->handle($proprietaire, $lue, FicheLue::de($lue)->valeurs(), ['telephone' => '0400000000']);
        });
        $this->assertSame([$this->lyon1->id, $this->lyon2->id], $magasins());

        $this->archiverLeFournisseurDeLaSociete($fiche);
        $this->assertSame([$this->lyon1->id, null], $magasins());

        $contexte->runAs($this->lyon2, function () use ($fiche, $proprietaire): void {
            $this->assertThrows(fn () => app(ArchiverUneFicheAction::class)->restaurer($proprietaire, Fournisseur::withTrashed()->findOrFail($fiche->id)), LogicException::class, ArchiverUneFicheAction::REFUS_FOURNISSEUR);
        });
        $this->assertSame([$this->lyon1->id, null], $magasins());

        $this->restaurerLeFournisseurDeLaSociete($fiche);
        $this->assertSame([$this->lyon1->id, null], $magasins());

        $contexte->runAs($this->lyon2, function () use ($fiche, $proprietaire): void {
            $lue = Fournisseur::query()->findOrFail($fiche->id);
            app(ModifierUneFicheAction::class)->handle($proprietaire, $lue, FicheLue::de($lue)->valeurs(), ['telephone' => '0400000001']);
        });
        $this->assertSame([$this->lyon1->id, $this->lyon2->id], $magasins());

        $contexte->set($this->lyon1);
        $lue = Fournisseur::query()->findOrFail($fiche->id);
        $lue->fill(['cree_dans_magasin_id' => $this->marseille->id, 'modifie_dans_magasin_id' => $this->marseille->id, 'societe_id' => $this->marseille->societe_id]);
        $this->assertFalse($lue->isDirty());
    }

    /**
     * La base refuse, dans une fiche de fournisseur, un magasin d'écriture
     * d'une autre société (clé composée) ; un magasin nul, « l'espace de la
     * société », est permis par le schéma mais gardé par un déclencheur (voir
     * FournisseursDeLEspaceDeLaSocieteTest).
     */
    public function test_la_base_refuse_un_magasin_d_ecriture_d_une_autre_societe(): void
    {
        $fiche = $this->fournisseurCreeDans($this->lyon1);

        foreach (['cree_dans_magasin_id', 'modifie_dans_magasin_id'] as $colonne) {
            $this->assertRefuseeParLaCleDeLaSociete(fn (): int => $this->ecrireSansDeclencheurs('fournisseurs', $fiche->id, [$colonne => $this->marseille->id]), 'fournisseurs', $colonne);
        }

        $this->assertSame([$this->lyon1->id, $this->lyon1->id], array_map(intval(...), array_values((array) DB::table('fournisseurs')->where('id', $fiche->id)->first(['cree_dans_magasin_id', 'modifie_dans_magasin_id']))));
    }

    /**
     * Le SIRET d'un fournisseur est unique dans la société, archivés
     * compris, quel que soit le magasin qui l'écrit : refusé avec son
     * message depuis « Lyon 2 », libre dans une autre société ; la base le
     * refuse aussi (index unique).
     */
    public function test_le_siret_d_un_fournisseur_est_unique_dans_la_societe_et_libre_ailleurs(): void
    {
        $contexte = app(TenantContext::class);
        $proprietaire = $this->proprietaireDe($this->lyon1);
        $siret = '73282932000074';
        $fiche = $contexte->runAs($this->lyon1, fn (): Fournisseur => app(CreerUneFicheAction::class)->handle($proprietaire, Fournisseur::class, ['nom' => 'Grossiste Lyonnais', 'siret' => $siret, 'pays' => 'FR']));
        $creerDansLyon2 = fn (): Fournisseur => app(CreerUneFicheAction::class)->handle($proprietaire, Fournisseur::class, ['nom' => 'Grossiste de Villeurbanne', 'siret' => $siret, 'pays' => 'FR']);

        $contexte->set($this->lyon2);
        $this->assertThrows($creerDansLyon2, LogicException::class, DoublonDUneFiche::SIRET_PRIS);
        $this->assertSame('Ce SIRET est déjà celui d\'un autre fournisseur de la société, peut-être archivé : demandez à la société de le restaurer.', DoublonDUneFiche::SIRET_PRIS);
        $this->assertStringNotContainsString('Lyon', DoublonDUneFiche::SIRET_PRIS);
        $this->assertSame(1, Fournisseur::query()->count());

        $this->archiverLeFournisseurDeLaSociete($fiche);
        $contexte->set($this->lyon2);
        $this->assertThrows($creerDansLyon2, LogicException::class, DoublonDUneFiche::SIRET_PRIS);
        $this->assertSame(0, Fournisseur::query()->where('nom', 'Grossiste de Villeurbanne')->count());
        $this->assertSame(1, Fournisseur::withTrashed()->count());

        $contexte->set($this->marseille);
        $accepte = app(CreerUneFicheAction::class)->handle($this->proprietaireDe($this->marseille), Fournisseur::class, ['nom' => 'Grossiste Marseillais', 'siret' => $siret, 'pays' => 'FR']);
        $this->assertSame($siret, $accepte->siret);

        try {
            $this->dansUnPointDeSauvegarde(function () use ($siret): bool {
                DB::statement('ALTER TABLE fournisseurs DISABLE TRIGGER USER');

                return DB::table('fournisseurs')->insert([
                    'societe_id' => $this->lyon1->societe_id, 'cree_dans_magasin_id' => $this->lyon2->id, 'modifie_dans_magasin_id' => $this->lyon2->id,
                    'nom' => 'Doublon forgé', 'siret' => $siret, 'pays' => 'FR', 'created_at' => now(), 'updated_at' => now(),
                ]);
            })();
            $this->fail('L\'index unique (societe_id, siret) accepte un doublon.');
        } catch (QueryException $refus) {
            $this->assertSame('23505', $refus->errorInfo[0] ?? null, $refus->getMessage());
            $this->assertStringContainsString('fournisseurs_societe_id_siret_unique', (string) ($refus->errorInfo[2] ?? ''));
        }
    }

    /**
     * Une société sans magasin n'achète rien et n'a aucune fiche : sa
     * liste est vide et toute création est refusée, même par son
     * propriétaire depuis l'espace de la société.
     */
    public function test_une_societe_sans_magasin_n_a_aucun_fournisseur(): void
    {
        $proprietaire = User::factory()->create(['societe_id' => Societe::factory()->commeApresLInscription()]);
        $contexte = app(TenantContext::class);
        $contexte->clear();
        $contexte->poserSociete($proprietaire->societe);

        $this->assertSame(0, Fournisseur::query()->count());
        $this->assertThrows(fn () => app(GererLesFournisseursDeLaSocieteAction::class)->creer($proprietaire, $proprietaire->societe, ['nom' => 'Grossiste forgé', 'pays' => 'FR']), LogicException::class, GererLesFournisseursDeLaSocieteAction::REFUS_SANS_MAGASIN);
        $this->assertSame(0, Fournisseur::query()->count());
        $this->assertSame(0, DB::table('fournisseurs')->where('societe_id', $proprietaire->societe_id)->count());
    }

    /**
     * Un membre de « Lyon 2 » modifie la fiche créée dans « Lyon 1 » pour
     * toute la société : « Lyon 1 » lit le nouveau téléphone. Il ne
     * l'archive pas (refus) ; seul le propriétaire, depuis l'espace de la
     * société, l'archive, et « Lyon 1 » ne la propose plus.
     */
    public function test_un_membre_d_un_autre_magasin_de_la_societe_modifie_la_fiche_pour_toute_la_societe_sans_l_archiver(): void
    {
        $contexte = app(TenantContext::class);
        $fiche = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais', 'telephone' => '0100000000']);
        $responsable = self::responsableDeTest($this->lyon2);

        $contexte->runAs($this->lyon2, function () use ($fiche, $responsable): void {
            $lue = Fournisseur::query()->findOrFail($fiche->id);
            app(ModifierUneFicheAction::class)->handle($responsable, $lue, FicheLue::de($lue)->valeurs(), ['telephone' => '0400000000']);
        });
        $this->assertSame('0400000000', $contexte->runAs($this->lyon1, fn (): ?string => Fournisseur::query()->findOrFail($fiche->id)->telephone));

        $contexte->runAs($this->lyon2, function () use ($fiche, $responsable): void {
            $this->assertThrows(fn () => app(ArchiverUneFicheAction::class)->archiver($responsable, Fournisseur::query()->findOrFail($fiche->id)), LogicException::class, ArchiverUneFicheAction::REFUS_FOURNISSEUR);
        });
        $this->assertSame([$fiche->id], $contexte->runAs($this->lyon1, fn (): array => Fournisseur::query()->pluck('id')->all()));
        $this->assertSame($responsable->id, $contexte->runAs($this->lyon1, fn (): ?int => Fournisseur::withTrashed()->findOrFail($fiche->id)->modifie_par));

        $this->archiverLeFournisseurDeLaSociete($fiche);
        $this->assertSame([], $contexte->runAs($this->lyon1, fn (): array => Fournisseur::query()->pluck('id')->all()));
        $this->assertSame($this->proprietaireDe($this->lyon1)->id, $contexte->runAs($this->lyon1, fn (): ?int => Fournisseur::withTrashed()->findOrFail($fiche->id)->modifie_par));
    }

    /**
     * Un vendeur de « Lyon 2 » sans le droit de modifier est refusé par la
     * policy, et le responsable de « Marseille », avec la fiche chargée
     * ailleurs, ne l'archive pas (refus d'un magasin, avant toute lecture) :
     * la fiche ne change pas.
     */
    public function test_un_compte_sans_le_droit_ou_d_une_autre_societe_ne_touche_pas_la_fiche(): void
    {
        $contexte = app(TenantContext::class);
        $fiche = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais', 'telephone' => '0100000000']);
        $vendeur = $this->membre($this->lyon2, RoleMagasin::Vendeur, [PermissionRegistry::FOURNISSEUR_VIEW]);
        $responsableDeMarseille = self::responsableDeTest($this->marseille);
        $avant = $this->instantaneDesTables('fournisseurs');

        $contexte->runAs($this->lyon2, function () use ($fiche, $vendeur): void {
            $lue = Fournisseur::query()->findOrFail($fiche->id);
            $this->assertThrows(fn () => app(ModifierUneFicheAction::class)->handle($vendeur, $lue, FicheLue::de($lue)->valeurs(), ['telephone' => '0400000000']), AuthorizationException::class);
            $this->assertFalse(Gate::forUser($vendeur)->allows('update', $lue));
        });
        $contexte->runAs($this->marseille, function () use ($fiche, $responsableDeMarseille): void {
            $this->assertThrows(fn () => app(ArchiverUneFicheAction::class)->archiver($responsableDeMarseille, $fiche), LogicException::class, ArchiverUneFicheAction::REFUS_FOURNISSEUR);
        });

        $this->assertSame($avant, $this->instantaneDesTables('fournisseurs'));
    }

    /**
     * La policy ne donne la fiche que dans sa société : dans « Lyon 2 », un
     * responsable la voit et la modifie, mais ne l'archive ni ne la
     * restaure ; la fiche de « Marseille » lui est refusée en tout ; dans
     * l'espace de la société, ce responsable (compte de membre) n'a rien.
     */
    public function test_la_policy_ne_donne_la_fiche_que_dans_sa_societe_et_n_archive_jamais_dans_un_magasin(): void
    {
        $contexte = app(TenantContext::class);
        $fiche = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais']);
        $deMarseille = $this->fournisseurCreeDans($this->marseille, ['nom' => 'Grossiste Marseillais']);
        $responsable = self::responsableDeTest($this->lyon2);
        $gestes = ['view', 'update', 'delete', 'restore'];

        $contexte->set($this->lyon2);
        $lue = Fournisseur::query()->findOrFail($fiche->id);
        foreach ($gestes as $geste) {
            $this->assertSame(in_array($geste, ['view', 'update'], true), Gate::forUser($responsable)->allows($geste, $lue), $geste);
            $this->assertFalse(Gate::forUser($responsable)->allows($geste, $deMarseille), "{$geste} sur une fiche d'une autre société");
        }
        $this->assertFalse(Gate::forUser($responsable)->allows('forceDelete', $lue));

        $contexte->clear();
        $contexte->poserSociete($this->lyon1->societe);
        foreach ($gestes as $geste) {
            $this->assertFalse(Gate::forUser($responsable)->allows($geste, $lue), "{$geste} sans magasin actif");
        }
    }

    /**
     * Un brouillon d'achat de « Lyon 2 » chez un fournisseur archivé par la
     * société ne se valide plus, avec un message qui dit quoi faire ;
     * restauré par la société, il se valide.
     */
    public function test_un_achat_en_brouillon_d_un_autre_magasin_ne_se_valide_plus_apres_l_archivage(): void
    {
        $contexte = app(TenantContext::class);
        $fournisseur = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais']);
        $brouillon = $contexte->runAs($this->lyon2, function () use ($fournisseur): FactureAchat {
            $produit = Produit::factory()->create();

            return app(CreerFactureAchatAction::class)->handle(self::auteur(), $fournisseur, [['produit_id' => $produit->id, 'quantite' => 2, 'prix_unitaire_ht' => 5]], ['date_facture' => '2026-10-09']);
        });
        $this->archiverLeFournisseurDeLaSociete($fournisseur);
        $contexte->set($this->lyon2);

        $this->assertThrows(fn () => app(ValiderFactureAchatAction::class)->handle(self::auteur(), $brouillon), LogicException::class, 'Le fournisseur « Grossiste Lyonnais » a été archivé : sa restauration se demande dans l\'espace de la société avant de valider cette facture d\'achat.');
        $this->assertSame(StatutFactureAchat::Brouillon, $brouillon->fresh()?->statut);

        $this->restaurerLeFournisseurDeLaSociete($fournisseur);
        $contexte->set($this->lyon2);

        $this->assertSame(StatutFactureAchat::Validee, app(ValiderFactureAchatAction::class)->handle(self::auteur(), $brouillon)->statut);
    }

    /**
     * Un cabinet lié à « Lyon » et à « Marseille » : dans le magasin
     * « Lyon 1 » qu'un collaborateur ouvre, seuls les fournisseurs de Lyon
     * se lisent ; dans « Marseille », ceux de Marseille ; dans l'espace du
     * cabinet, aucun.
     */
    public function test_un_collaborateur_d_un_cabinet_ne_voit_dans_le_magasin_d_un_client_que_les_fournisseurs_de_ce_client(): void
    {
        $contexte = app(TenantContext::class);
        $cabinet = $this->ouvrirUnCabinet();
        $this->lierLeCabinet($cabinet, $this->lyon1);
        $this->lierLeCabinet($cabinet, $this->marseille);
        $collaborateur = $this->confier($this->collaborateur($cabinet), [$this->lyon1, $this->marseille]);
        $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais']);
        $this->fournisseurCreeDans($this->lyon2, ['nom' => 'Grossiste de Villeurbanne']);
        $this->fournisseurCreeDans($this->marseille, ['nom' => 'Grossiste Marseillais']);

        $this->actingAs($collaborateur);
        $this->assertTrue($collaborateur->fresh()?->peutOuvrir($this->lyon1));
        $this->assertTrue($collaborateur->fresh()?->peutOuvrir($this->marseille));
        $this->assertSame(['Grossiste Lyonnais', 'Grossiste de Villeurbanne'], $contexte->runAs($this->lyon1, fn (): array => Fournisseur::query()->orderBy('id')->pluck('nom')->all()));
        $this->assertSame(['Grossiste Marseillais'], $contexte->runAs($this->marseille, fn (): array => Fournisseur::query()->pluck('nom')->all()));
        $this->assertSame(0, $contexte->runAsSociete($cabinet, fn (): int => Fournisseur::query()->count()));
    }

    /**
     * Sans société active, le scope de la société refuse la lecture, plutôt
     * que de rendre les fournisseurs de toutes les sociétés.
     */
    public function test_le_scope_de_la_societe_echoue_ferme_sans_contexte_pour_un_fournisseur(): void
    {
        $this->fournisseurCreeDans($this->lyon1);
        app(TenantContext::class)->clear();

        $this->expectException(TenantContextMissingException::class);

        Fournisseur::query()->get();
    }

    /**
     * Écrit ces valeurs dans la ligne de cette table, déclencheurs de la
     * table levés le temps de l'écriture (seules les clés étrangères, que
     * ces tests éprouvent, restent actives), puis remis. L'appelant
     * l'enveloppe d'un point de sauvegarde quand la base peut la refuser.
     *
     * @param  array<string, mixed>  $valeurs
     */
    private function ecrireSansDeclencheurs(string $table, int $identifiant, array $valeurs): int
    {
        DB::statement("ALTER TABLE {$table} DISABLE TRIGGER USER");
        $lignes = DB::table($table)->where('id', $identifiant)->update($valeurs);
        DB::statement("ALTER TABLE {$table} ENABLE TRIGGER USER");

        return $lignes;
    }
}
