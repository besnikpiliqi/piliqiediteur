<?php

namespace Tests\Feature\Contacts;

use App\Domain\Achats\Actions\CreerFactureAchatAction;
use App\Domain\Achats\Actions\ValiderFactureAchatAction;
use App\Domain\Achats\Enums\StatutFactureAchat;
use App\Domain\Achats\Models\FactureAchat;
use App\Domain\Authorization\AutorisationsSociete;
use App\Domain\Authorization\LecteurDesDroits;
use App\Domain\Authorization\PermissionRegistry;
use App\Domain\Cabinets\Support\GardesDesCabinets;
use App\Domain\Catalogue\Models\Produit;
use App\Domain\Contacts\Actions\ArchiverUneFicheAction;
use App\Domain\Contacts\Actions\CreerUneFicheAction;
use App\Domain\Contacts\Actions\GererLesFournisseursDeLaSocieteAction;
use App\Domain\Contacts\Actions\ModifierUneFicheAction;
use App\Domain\Contacts\Models\Fournisseur;
use App\Domain\Contacts\Support\DoublonDUneFiche;
use App\Domain\Contacts\Support\SiretDeFournisseurDejaPris;
use App\Domain\Tenancy\Actions\ChangerStatutCompteAction;
use App\Domain\Tenancy\Actions\ModifierAdministrateurAction;
use App\Domain\Tenancy\Enums\RoleMagasin;
use App\Domain\Tenancy\Enums\StatutCompte;
use App\Domain\Tenancy\Enums\StatutSociete;
use App\Domain\Tenancy\Enums\TypeDActivite;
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
use LogicException;
use Tests\TestCase;

/**
 * Les quatre gestes de l'espace de la société sur un fournisseur : créer,
 * modifier, archiver et restaurer, que seuls font le propriétaire et
 * l'administrateur coché « Gérer les fournisseurs de la société » (voir
 * GererLesFournisseursDeLaSocieteAction et FournisseurPolicy) ; la base les
 * refuse à tout autre compte, cabinet et expert-comptable compris, et
 * l'autorisation ne se coche jamais pour eux. Un magasin crée et modifie
 * une fiche, il ne l'archive ni ne la restaure jamais.
 *
 * La société « Lyon » a deux magasins, « Lyon 1 » et « Lyon 2 » ; la société
 * « Marseille » en a un.
 */
class FournisseursDeLEspaceDeLaSocieteTest extends TestCase
{
    use RefreshDatabase;

    /**
     * Les quatre gestes, tels que le journal d'audit les nomme.
     *
     * @var list<string>
     */
    private const ACTIONS_AUDITEES = ['fournisseur_cree', 'fournisseur_modifie', 'fournisseur_archive', 'fournisseur_restaure'];

    private const REFUS_CREATION_HORS_D_UN_MAGASIN = GardesDesCabinets::FOURNISSEURS_HORS_D_UN_MAGASIN.' : une fiche de fournisseur ne naît hors d\'un magasin que par le propriétaire de sa société ou un administrateur autorisé à gérer les fournisseurs';

    private const REFUS_ECRITURE_HORS_D_UN_MAGASIN = GardesDesCabinets::FOURNISSEURS_HORS_D_UN_MAGASIN.' : une fiche de fournisseur ne s\'écrit hors d\'un magasin que par le propriétaire de sa société ou un administrateur autorisé à gérer les fournisseurs';

    private const REFUS_ARCHIVAGE_HORS_DE_LA_SOCIETE = GardesDesCabinets::FOURNISSEURS_ARCHIVES_PAR_LA_SOCIETE.' : une fiche de fournisseur ne s\'archive et ne se restaure que dans l\'espace de la société, au nom de son propriétaire ou d\'un administrateur autorisé à gérer les fournisseurs';

    private const REFUS_AUTORISATION_DE_SOCIETE = 'seul un administrateur a des autorisations de société';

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
     * Le propriétaire fait les quatre gestes depuis l'espace de la société :
     * la fiche naît et s'écrit hors de tout magasin (magasins d'écriture
     * nuls), à son nom, et se propose dans chacun des magasins de la société,
     * jamais dans une autre société ; archivée, elle n'est plus proposée
     * nulle part, restaurée, elle l'est de nouveau.
     */
    public function test_le_proprietaire_cree_modifie_archive_et_restaure_depuis_l_espace_de_la_societe(): void
    {
        $proprietaire = $this->proprietaireDe($this->lyon1);
        $societe = $this->lyon1->societe;

        $fiche = $this->espace()->creer($proprietaire, $societe, ['nom' => 'Grossiste de la société', 'siret' => '73282932000074', 'pays' => 'FR']);

        $creee = $this->relue($fiche);
        $this->assertSame(
            [$societe->id, 'Grossiste de la société', $proprietaire->id, $proprietaire->name, $proprietaire->id, $proprietaire->name, null, null],
            [$creee->societe_id, $creee->nom, $creee->cree_par, $creee->cree_par_nom, $creee->modifie_par, $creee->modifie_par_nom, $creee->cree_dans_magasin_id, $creee->modifie_dans_magasin_id],
        );
        $this->assertSame([$fiche->id], $this->identifiantsVusDans($this->lyon1));
        $this->assertSame([$fiche->id], $this->identifiantsVusDans($this->lyon2));
        $this->assertSame([], $this->identifiantsVusDans($this->marseille));

        $modifiee = $this->espace()->modifier($proprietaire, $societe, $fiche, $this->ficheLue($fiche), ['telephone' => '0400000000']);
        $this->assertSame('0400000000', $modifiee->telephone);
        $this->assertSame('0400000000', $this->relue($fiche)->telephone);
        $this->assertNull($this->relue($fiche)->modifie_dans_magasin_id);

        $this->espace()->archiver($proprietaire, $societe, $fiche);
        $this->assertTrue($this->relue($fiche)->trashed());
        $this->assertSame([], $this->identifiantsVusDans($this->lyon1));
        $this->assertSame([], $this->identifiantsVusDans($this->lyon2));

        $this->espace()->restaurer($proprietaire, $societe, $fiche);
        $this->assertFalse($this->relue($fiche)->trashed());
        $this->assertSame([$fiche->id], $this->identifiantsVusDans($this->lyon1));
        $this->assertSame([$fiche->id], $this->identifiantsVusDans($this->lyon2));
        $this->assertSame([], $this->identifiantsVusDans($this->marseille));
    }

    /**
     * L'administrateur coché « Gérer les fournisseurs de la société » fait
     * les quatre gestes, sur la fiche du propriétaire comme sur la sienne,
     * et la fiche porte son nom ; l'administrateur qui gère tous les
     * magasins et dont la case est cochée n'a pas besoin d'un magasin.
     */
    public function test_l_administrateur_coche_cree_modifie_archive_et_restaure_depuis_l_espace_de_la_societe(): void
    {
        $societe = $this->lyon1->societe;
        $administrateur = $this->administrateur($this->lyon1, null, [AutorisationsSociete::FOURNISSEURS_GERER]);
        $deLyon1 = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais', 'telephone' => '0100000000']);

        $fiche = $this->espace()->creer($administrateur, $societe, ['nom' => 'Grossiste de l\'administrateur', 'pays' => 'FR']);
        $this->assertSame([$administrateur->id, $administrateur->name, null], [$this->relue($fiche)->cree_par, $this->relue($fiche)->cree_par_nom, $this->relue($fiche)->cree_dans_magasin_id]);

        $this->espace()->modifier($administrateur, $societe, $deLyon1, $this->ficheLue($deLyon1), ['telephone' => '0400000000']);
        $this->assertSame([$administrateur->id, '0400000000', null], [$this->relue($deLyon1)->modifie_par, $this->relue($deLyon1)->telephone, $this->relue($deLyon1)->modifie_dans_magasin_id]);

        $this->espace()->archiver($administrateur, $societe, $deLyon1);
        $this->assertTrue($this->relue($deLyon1)->trashed());
        $this->espace()->restaurer($administrateur, $societe, $deLyon1);
        $this->assertFalse($this->relue($deLyon1)->trashed());
        $this->assertSame($administrateur->id, $this->relue($deLyon1)->modifie_par);
    }

    /**
     * L'administrateur sans la case, même de tous les magasins et même coché
     * pour toute autre autorisation de société, est refusé pour chacun des
     * quatre gestes, avec le message de la société ; rien ne s'écrit, ni la
     * fiche ni le journal d'audit.
     */
    public function test_l_administrateur_non_coche_est_refuse_pour_chacun_des_quatre_gestes(): void
    {
        $administrateur = $this->administrateur($this->lyon1, null, array_values(array_diff(AutorisationsSociete::toutes(), [AutorisationsSociete::FOURNISSEURS_GERER])));
        $fiche = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais']);
        $archivee = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste fermé']);
        $this->archiverLeFournisseurDeLaSociete($archivee);

        $this->assertGestesRefuses($administrateur, $fiche, $archivee);
    }

    /**
     * L'administrateur coché « Gérer les fournisseurs de la société » mais
     * suspendu, qui garde sa case en base, ou retiré de la société n'a plus
     * aucun droit : chacun est refusé pour les quatre gestes, sans rien
     * écrire.
     */
    public function test_l_administrateur_coche_suspendu_ou_retire_est_refuse_pour_chacun_des_quatre_gestes(): void
    {
        $fiche = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais']);
        $archivee = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste fermé']);
        $this->archiverLeFournisseurDeLaSociete($archivee);

        foreach ([$this->administrateurCocheSuspendu(), $this->administrateurCocheRetire()] as $compte) {
            $this->assertGestesRefuses($compte, $fiche, $archivee);
        }
    }

    /**
     * Le responsable, le vendeur et l'expert-comptable de la société,
     * aucun n'a l'autorisation de la société : chacun est refusé pour les
     * quatre gestes, sans rien écrire.
     */
    public function test_un_responsable_un_vendeur_et_l_expert_comptable_de_la_societe_sont_refuses(): void
    {
        $fiche = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais']);
        $archivee = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste fermé']);
        $this->archiverLeFournisseurDeLaSociete($archivee);

        foreach ([
            $this->responsable($this->lyon1),
            $this->membre($this->lyon1, RoleMagasin::Vendeur, [PermissionRegistry::FOURNISSEUR_VIEW, PermissionRegistry::FOURNISSEUR_CREATE, PermissionRegistry::FOURNISSEUR_UPDATE]),
            $this->expertComptable($this->lyon1),
        ] as $compte) {
            $this->assertGestesRefuses($compte, $fiche, $archivee);
        }
    }

    /**
     * Un cabinet d'expertise comptable lié à la société est toujours refusé :
     * son propriétaire, son collaborateur à qui la société est confiée, et
     * le propriétaire du cabinet sur son propre espace (un cabinet n'a aucune
     * fiche de fournisseur).
     */
    public function test_un_cabinet_lie_est_toujours_refuse(): void
    {
        $cabinet = $this->ouvrirUnCabinet();
        $this->lierLeCabinet($cabinet, $this->lyon1);
        $collaborateur = $this->confier($this->collaborateur($cabinet), [$this->lyon1]);
        $fiche = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais']);
        $archivee = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste fermé']);
        $this->archiverLeFournisseurDeLaSociete($archivee);

        foreach ([$collaborateur, $this->proprietaireDuCabinet($cabinet)] as $compte) {
            $this->assertGestesRefuses($compte, $fiche, $archivee);
        }

        $avant = $this->instantaneDesTables('fournisseurs', 'journal_audit');
        $proprietaireDuCabinet = $this->proprietaireDuCabinet($cabinet);

        $this->assertThrows(fn () => $this->espace()->creer($proprietaireDuCabinet, $cabinet, ['nom' => 'Grossiste du cabinet', 'pays' => 'FR']), AuthorizationException::class, LecteurDesDroits::REFUS_DANS_LA_SOCIETE);
        $this->assertSame($avant, $this->instantaneDesTables('fournisseurs', 'journal_audit'));
    }

    /**
     * Le droit se relit sous verrou à chaque geste : l'administrateur à qui
     * le propriétaire retire la case pendant qu'un écran restait ouvert est
     * refusé, et la case que le propriétaire coche de nouveau lui rend les
     * gestes ; le propriétaire garde toujours les siens.
     */
    public function test_la_case_retiree_ou_cochee_prend_effet_au_geste_suivant(): void
    {
        $societe = $this->lyon1->societe;
        $proprietaire = $this->proprietaireDe($this->lyon1);
        $administrateur = $this->administrateur($this->lyon1, null, [AutorisationsSociete::FOURNISSEURS_GERER]);
        $fiche = $this->espace()->creer($administrateur, $societe, ['nom' => 'Grossiste de l\'administrateur', 'pays' => 'FR']);
        $magasinsDeLAdministrateur = PermissionRegistry::modeleDeLAdministrateur(TypeDActivite::Commerce);

        app(ModifierAdministrateurAction::class)->modifier($proprietaire, $administrateur, null, $magasinsDeLAdministrateur, []);

        $this->assertThrows(fn () => $this->espace()->archiver($administrateur, $societe, $fiche), AuthorizationException::class, LecteurDesDroits::REFUS_DANS_LA_SOCIETE);
        $this->assertFalse($this->relue($fiche)->trashed());
        $this->espace()->archiver($proprietaire, $societe, $fiche);

        app(ModifierAdministrateurAction::class)->modifier($proprietaire, $administrateur, null, $magasinsDeLAdministrateur, [AutorisationsSociete::FOURNISSEURS_GERER]);

        $this->espace()->restaurer($administrateur, $societe, $fiche);
        $this->assertFalse($this->relue($fiche)->trashed());
    }

    /**
     * L'autorisation n'est jamais précochée : ni le modèle de l'administrateur,
     * ni un administrateur créé sans case ne l'a ; le propriétaire de la
     * société l'a sans case, jamais le propriétaire d'un cabinet.
     */
    public function test_l_autorisation_n_est_jamais_precochee_et_le_proprietaire_l_a_sans_case(): void
    {
        $administrateur = $this->administrateur($this->lyon1);
        $cabinet = $this->ouvrirUnCabinet();

        $this->assertSame('Gérer les fournisseurs de la société', AutorisationsSociete::libelles()[AutorisationsSociete::FOURNISSEURS_GERER]);
        $this->assertNotContains(AutorisationsSociete::FOURNISSEURS_GERER, AutorisationsSociete::modeleDeLAdministrateur());
        $this->assertContains(AutorisationsSociete::FOURNISSEURS_GERER, AutorisationsSociete::toutes());
        $this->assertNotContains(AutorisationsSociete::FOURNISSEURS_GERER, AutorisationsSociete::duProprietaireDUnCabinet());
        $this->assertFalse($administrateur->refresh()->aLAutorisationDeSociete(AutorisationsSociete::FOURNISSEURS_GERER));
        $this->assertTrue($this->proprietaireDe($this->lyon1)->aLAutorisationDeSociete(AutorisationsSociete::FOURNISSEURS_GERER));
        $this->assertFalse($this->proprietaireDuCabinet($cabinet)->aLAutorisationDeSociete(AutorisationsSociete::FOURNISSEURS_GERER));
    }

    /**
     * La base refuse la case « Gérer les fournisseurs de la société » à tout
     * compte qui n'est pas administrateur : un responsable, le propriétaire,
     * l'expert-comptable de la société, un collaborateur d'un cabinet et le
     * propriétaire d'un cabinet ; l'administrateur l'accepte.
     */
    public function test_la_base_refuse_la_case_a_tout_compte_qui_n_est_pas_administrateur(): void
    {
        // Un autre cabinet que celui que la société déclare : un cabinet vérifié ne se déclare pas.
        $cabinet = $this->ouvrirUnCabinet('000000935', 'Paul Garnier');
        $collaborateur = $this->collaborateur($cabinet);
        $expert = $this->expertComptable($this->lyon1);
        $administrateur = $this->administrateur($this->lyon1);

        foreach ([
            $this->responsable($this->lyon1),
            $this->proprietaireDe($this->lyon1),
            $expert,
            $collaborateur,
            $this->proprietaireDuCabinet($cabinet),
        ] as $compte) {
            $this->assertThrows(
                $this->dansUnPointDeSauvegarde(fn (): bool => DB::table('autorisations_societe')->insert(['societe_id' => $compte->societe_id, 'user_id' => $compte->id, 'autorisation' => AutorisationsSociete::FOURNISSEURS_GERER])),
                QueryException::class,
                self::REFUS_AUTORISATION_DE_SOCIETE,
            );
        }

        $this->assertTrue(DB::table('autorisations_societe')->insert(['societe_id' => $administrateur->societe_id, 'user_id' => $administrateur->id, 'autorisation' => AutorisationsSociete::FOURNISSEURS_GERER]));
    }

    /**
     * La base n'accepte une fiche de fournisseur sans magasin d'écriture (écrite
     * dans l'espace de la société) qu'au nom du propriétaire de sa société ou
     * de l'administrateur coché et actif : un responsable, un vendeur, un
     * administrateur non coché, un administrateur coché mais suspendu,
     * l'expert-comptable de la société, le propriétaire d'une autre société
     * et une fiche sans auteur sont refusés, en création comme en écriture
     * d'une fiche existante. La garde refuse aussi une naissance déplacée
     * hors d'un magasin au nom de l'un d'eux : la base fige d'abord la
     * naissance de toute fiche, pour tous (voir
     * test_la_base_refuse_de_changer_la_naissance_d_une_fiche()) ; la garde
     * s'éprouve donc sans les déclencheurs qui la figent, le temps de cette
     * écriture (voir sansFigerLaNaissance()).
     */
    public function test_la_base_n_accepte_hors_d_un_magasin_que_le_proprietaire_et_l_administrateur_coche(): void
    {
        $existante = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais']);
        $permis = [$this->proprietaireDe($this->lyon1), $this->administrateur($this->lyon1, null, [AutorisationsSociete::FOURNISSEURS_GERER])];
        $refuses = [
            $this->responsable($this->lyon1),
            $this->membre($this->lyon1, RoleMagasin::Vendeur, [PermissionRegistry::FOURNISSEUR_CREATE]),
            $this->administrateur($this->lyon1),
            $this->administrateurCocheSuspendu(),
            $this->expertComptable($this->lyon1),
            $this->proprietaireDe($this->marseille),
        ];

        foreach ($permis as $compte) {
            $this->assertTrue($this->inscrireUneFicheHorsDUnMagasin($compte->id), $compte->name);
            $this->assertSame(1, $this->ecrireLaFicheHorsDUnMagasin($existante, $compte->id), $compte->name);
        }

        foreach ($refuses as $compte) {
            $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): bool => $this->inscrireUneFicheHorsDUnMagasin($compte->id)), QueryException::class, self::REFUS_CREATION_HORS_D_UN_MAGASIN);
            $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): int => $this->ecrireLaFicheHorsDUnMagasin($existante, $compte->id)), QueryException::class, self::REFUS_ECRITURE_HORS_D_UN_MAGASIN);
            $this->assertThrows($this->dansUnPointDeSauvegarde($this->sansFigerLaNaissance(fn (): int => DB::table('fournisseurs')->where('id', $existante->id)->update(['cree_par' => $compte->id, 'cree_dans_magasin_id' => null]))), QueryException::class, self::REFUS_CREATION_HORS_D_UN_MAGASIN);
        }

        $this->assertSame(
            ['fournisseurs_cree_dans_magasin_id_figee' => 'O', 'fournisseurs_cree_par_figee' => 'O'],
            DB::table('pg_trigger')->whereIn('tgname', ['fournisseurs_cree_dans_magasin_id_figee', 'fournisseurs_cree_par_figee'])->orderBy('tgname')->pluck('tgenabled', 'tgname')->all(),
            'Le point de sauvegarde annulé remet en service les déclencheurs qui figent la naissance de la fiche.',
        );

        $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): bool => $this->inscrireUneFicheHorsDUnMagasin(null)), QueryException::class, self::REFUS_CREATION_HORS_D_UN_MAGASIN);
        $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): int => $this->ecrireLaFicheHorsDUnMagasin($existante, null)), QueryException::class, self::REFUS_ECRITURE_HORS_D_UN_MAGASIN);
    }

    /**
     * La base refuse aussi, hors d'un magasin, le collaborateur et le
     * propriétaire du cabinet lié à la société, et le propriétaire d'un
     * cabinet sur la société du cabinet (un cabinet n'a aucune fiche de
     * fournisseur).
     */
    public function test_la_base_refuse_hors_d_un_magasin_un_compte_d_un_cabinet(): void
    {
        $cabinet = $this->ouvrirUnCabinet();
        $this->lierLeCabinet($cabinet, $this->lyon1);
        $collaborateur = $this->confier($this->collaborateur($cabinet), [$this->lyon1]);
        $proprietaireDuCabinet = $this->proprietaireDuCabinet($cabinet);

        foreach ([[$collaborateur, $this->lyon1->societe_id], [$proprietaireDuCabinet, $this->lyon1->societe_id], [$proprietaireDuCabinet, $cabinet->id]] as [$compte, $societe]) {
            $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): bool => $this->inscrireUneFicheHorsDUnMagasin($compte->id, $societe)), QueryException::class, self::REFUS_CREATION_HORS_D_UN_MAGASIN);
        }
    }

    /**
     * La base refuse, dans une fiche écrite hors d'un magasin, un compte de
     * la société qui n'est pas celle de la fiche, même propriétaire ; et la
     * clé composée refuse toujours le magasin d'une autre société.
     */
    public function test_la_base_refuse_le_magasin_d_une_autre_societe_et_le_compte_d_une_autre_societe(): void
    {
        $fiche = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais']);
        $etranger = $this->proprietaireDe($this->marseille);

        $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): bool => $this->inscrireUneFicheHorsDUnMagasin($etranger->id, $this->lyon1->societe_id)), QueryException::class, self::REFUS_CREATION_HORS_D_UN_MAGASIN);

        foreach (['cree_dans_magasin_id', 'modifie_dans_magasin_id'] as $colonne) {
            $this->assertRefuseeParLaCleDeLaSociete(function () use ($fiche, $colonne): int {
                DB::statement('ALTER TABLE fournisseurs DISABLE TRIGGER USER');

                return DB::table('fournisseurs')->where('id', $fiche->id)->update([$colonne => $this->marseille->id]);
            }, 'fournisseurs', $colonne);
        }
    }

    /**
     * La base archive et restaure une fiche de fournisseur par une écriture
     * faite hors d'un magasin, au nom du propriétaire de sa société ou de
     * l'administrateur coché « Gérer les fournisseurs de la société » :
     * écrites directement dans la table, l'une et l'autre passent pour
     * chacun d'eux, et la fiche porte leur nom, sans magasin d'écriture.
     */
    public function test_la_base_archive_et_restaure_hors_d_un_magasin_au_nom_du_proprietaire_ou_de_l_administrateur_coche(): void
    {
        $fiche = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais']);

        foreach ([$this->proprietaireDe($this->lyon1), $this->administrateur($this->lyon1, null, [AutorisationsSociete::FOURNISSEURS_GERER])] as $compte) {
            $this->assertSame(1, $this->changerLArchivageDansLaTable($fiche, true, $compte->id), $compte->name);
            $this->assertSame([true, $compte->id, null], $this->etatDeLArchivage($fiche), $compte->name);
            $this->assertSame(1, $this->changerLArchivageDansLaTable($fiche, false, $compte->id), $compte->name);
            $this->assertSame([false, $compte->id, null], $this->etatDeLArchivage($fiche), $compte->name);
        }
    }

    /**
     * La base accepte qu'une fiche archivée soit écrite hors d'un magasin au
     * nom du propriétaire ou de l'administrateur coché, tant que sa date
     * d'archivage ne change pas : l'écriture ne la restaure pas ; au nom de
     * tout autre compte, elle est refusée comme pour une fiche active.
     */
    public function test_la_base_accepte_l_ecriture_d_une_fiche_archivee_hors_d_un_magasin_sans_toucher_a_son_archivage(): void
    {
        $fiche = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais']);
        $this->archiverLeFournisseurDeLaSociete($fiche);
        $permis = [$this->proprietaireDe($this->lyon1), $this->administrateur($this->lyon1, null, [AutorisationsSociete::FOURNISSEURS_GERER])];
        $refuses = [$this->responsable($this->lyon1), $this->administrateur($this->lyon1), $this->expertComptable($this->lyon1), $this->proprietaireDe($this->marseille)];

        foreach ($permis as $compte) {
            $this->assertSame(1, $this->ecrireLaFicheHorsDUnMagasin($fiche, $compte->id), $compte->name);
            $this->assertSame([true, $compte->id, null], $this->etatDeLArchivage($fiche), $compte->name);
        }

        $avant = $this->instantaneDesTables('fournisseurs');

        foreach ($refuses as $compte) {
            $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): int => $this->ecrireLaFicheHorsDUnMagasin($fiche, $compte->id)), QueryException::class, self::REFUS_ECRITURE_HORS_D_UN_MAGASIN);
        }

        $this->assertSame($avant, $this->instantaneDesTables('fournisseurs'));
    }

    /**
     * La base refuse d'archiver comme de restaurer, même hors d'un magasin,
     * au nom de tout compte qui ne gère pas les fournisseurs de la société
     * de la fiche : un responsable, un vendeur qui crée et modifie les
     * fiches, un administrateur coché de toutes les autres autorisations de
     * société, un administrateur coché mais suspendu, un administrateur
     * coché puis retiré de la société, l'expert-comptable de la société, le
     * propriétaire d'une autre société, et sans auteur. La
     * mise à jour refusée n'écrit rien : ni sa date, ni son auteur, ni le
     * téléphone qu'elle changeait.
     */
    public function test_la_base_refuse_l_archivage_et_la_restauration_au_nom_d_un_compte_qui_ne_gere_pas_les_fournisseurs(): void
    {
        $active = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais']);
        $archivee = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste fermé']);
        $this->archiverLeFournisseurDeLaSociete($archivee);
        $refuses = [
            $this->responsable($this->lyon1)->id,
            $this->membre($this->lyon1, RoleMagasin::Vendeur, [PermissionRegistry::FOURNISSEUR_VIEW, PermissionRegistry::FOURNISSEUR_CREATE, PermissionRegistry::FOURNISSEUR_UPDATE])->id,
            $this->administrateur($this->lyon1, null, array_values(array_diff(AutorisationsSociete::toutes(), [AutorisationsSociete::FOURNISSEURS_GERER])))->id,
            $this->administrateurCocheSuspendu()->id,
            $this->administrateurCocheRetire()->id,
            $this->expertComptable($this->lyon1)->id,
            $this->proprietaireDe($this->marseille)->id,
            null,
        ];
        $avant = $this->instantaneDesTables('fournisseurs');

        foreach ($refuses as $compte) {
            $this->assertArchivageRefuse(fn (): int => $this->changerLArchivageDansLaTable($active, true, $compte));
            $this->assertArchivageRefuse(fn (): int => $this->changerLArchivageDansLaTable($archivee, false, $compte));
        }

        $this->assertSame($avant, $this->instantaneDesTables('fournisseurs'));
    }

    /**
     * La base refuse aussi d'archiver ou de restaurer au nom d'un compte
     * d'un cabinet d'expertise comptable lié à la société : le collaborateur
     * à qui la société est confiée et le propriétaire du cabinet, qui
     * n'appartiennent pas à la société de la fiche ; rien ne s'écrit.
     */
    public function test_la_base_refuse_l_archivage_et_la_restauration_au_nom_d_un_compte_d_un_cabinet(): void
    {
        $cabinet = $this->ouvrirUnCabinet();
        $this->lierLeCabinet($cabinet, $this->lyon1);
        $collaborateur = $this->confier($this->collaborateur($cabinet), [$this->lyon1]);
        $active = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais']);
        $archivee = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste fermé']);
        $this->archiverLeFournisseurDeLaSociete($archivee);
        $avant = $this->instantaneDesTables('fournisseurs');

        foreach ([$collaborateur, $this->proprietaireDuCabinet($cabinet)] as $compte) {
            $this->assertArchivageRefuse(fn (): int => $this->changerLArchivageDansLaTable($active, true, $compte->id));
            $this->assertArchivageRefuse(fn (): int => $this->changerLArchivageDansLaTable($archivee, false, $compte->id));
        }

        $this->assertSame($avant, $this->instantaneDesTables('fournisseurs'));
    }

    /**
     * Un magasin n'archive ni ne restaure jamais une fiche, même au nom du
     * propriétaire ou de l'administrateur coché. La base refuse :
     * - une écriture qui change la date d'archivage avec un magasin
     *   d'écriture, l'un ou l'autre magasin de la société ;
     * - une mise à jour de la seule date, sans auteur nommé, sur une fiche
     *   écrite en dernier dans un magasin (par sa fabrique, sans auteur, ou
     *   par le propriétaire depuis « Lyon 2 »), comme celle de
     *   deleteQuietly() depuis un magasin, qui n'écrit que ses dates sans
     *   les événements de la fiche.
     * delete() et restore() depuis un magasin sont refusés avant, par la
     * fiche elle-même (voir Fournisseur::booted()). Rien ne s'écrit.
     */
    public function test_la_base_refuse_l_archivage_et_la_restauration_ecrits_dans_un_magasin_meme_au_nom_du_proprietaire(): void
    {
        $contexte = app(TenantContext::class);
        $proprietaire = $this->proprietaireDe($this->lyon1);
        $active = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais']);
        $modifieeDansLyon2 = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste de Villeurbanne']);
        $contexte->runAs($this->lyon2, function () use ($modifieeDansLyon2, $proprietaire): void {
            $lue = Fournisseur::query()->findOrFail($modifieeDansLyon2->id);
            app(ModifierUneFicheAction::class)->handle($proprietaire, $lue, FicheLue::de($lue)->valeurs(), ['telephone' => '0400000000']);
        });
        $archivee = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste fermé']);
        $this->archiverLeFournisseurDeLaSociete($archivee);
        $administrateur = $this->administrateur($this->lyon1, null, [AutorisationsSociete::FOURNISSEURS_GERER]);
        $this->assertSame([false, $proprietaire->id, $this->lyon2->id], $this->etatDeLArchivage($modifieeDansLyon2));
        $this->assertSame([true, $proprietaire->id, null], $this->etatDeLArchivage($archivee));
        $avant = $this->instantaneDesTables('fournisseurs');

        foreach ([$proprietaire, $administrateur] as $compte) {
            foreach ([$this->lyon1, $this->lyon2] as $magasin) {
                $this->assertArchivageRefuse(fn (): int => $this->changerLArchivageDansLaTable($active, true, $compte->id, $magasin->id));
                $this->assertArchivageRefuse(fn (): int => $this->changerLArchivageDansLaTable($archivee, false, $compte->id, $magasin->id));
            }
        }

        foreach ([$active, $modifieeDansLyon2] as $fiche) {
            $this->assertArchivageRefuse(fn (): int => DB::table('fournisseurs')->where('id', $fiche->id)->update(['deleted_at' => now()]));
        }

        $contexte->runAs($this->lyon1, function () use ($active, $archivee): void {
            $this->assertArchivageRefuse(fn (): ?bool => Fournisseur::query()->findOrFail($active->id)->deleteQuietly());
            $this->assertThrows(fn (): ?bool => Fournisseur::query()->findOrFail($active->id)->delete(), LogicException::class, ArchiverUneFicheAction::REFUS_FOURNISSEUR);
            $this->assertThrows(fn (): bool => Fournisseur::withTrashed()->findOrFail($archivee->id)->restore(), LogicException::class, ArchiverUneFicheAction::REFUS_FOURNISSEUR);
        });

        $this->assertSame($avant, $this->instantaneDesTables('fournisseurs'));
    }

    /**
     * delete(), forceDelete() et restore() sont refusés par la fiche
     * elle-même, avant toute écriture : dans un magasin, l'un ou l'autre de
     * la société, le refus dit que cela se fait dans l'espace de la
     * société, même sur une fiche écrite en dernier dans l'espace de la
     * société par le propriétaire, que la garde de la base laisserait
     * passer (la mise à jour de delete() n'écrit que ses dates) ; sans
     * magasin actif, le refus dit que seule la page « Fournisseurs » de
     * l'espace de la société le fait. Rien ne change, ni les fiches ni le
     * journal d'audit ; l'action de l'espace de la société, qui ne passe
     * pas par ces événements, archive et restaure toujours.
     */
    public function test_la_fiche_refuse_d_etre_archivee_ou_restauree_par_delete_ou_restore(): void
    {
        $contexte = app(TenantContext::class);
        $societe = $this->lyon1->societe;
        $proprietaire = $this->proprietaireDe($this->lyon1);
        $active = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais', 'telephone' => '0100000000']);
        $this->espace()->modifier($proprietaire, $societe, $active, $this->ficheLue($active), ['telephone' => '0400000000']);
        $archivee = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste fermé']);
        $this->archiverLeFournisseurDeLaSociete($archivee);
        $this->assertSame([[false, $proprietaire->id, null], [true, $proprietaire->id, null]], [$this->etatDeLArchivage($active), $this->etatDeLArchivage($archivee)]);
        $avant = $this->instantaneDesTables('fournisseurs', 'journal_audit');

        foreach ([$this->lyon1, $this->lyon2] as $magasin) {
            $contexte->runAs($magasin, function () use ($active, $archivee): void {
                $this->assertThrows(fn (): ?bool => Fournisseur::query()->findOrFail($active->id)->delete(), LogicException::class, ArchiverUneFicheAction::REFUS_FOURNISSEUR);
                $this->assertThrows(fn (): ?bool => Fournisseur::query()->findOrFail($active->id)->forceDelete(), LogicException::class, ArchiverUneFicheAction::REFUS_FOURNISSEUR);
                $this->assertThrows(fn (): bool => Fournisseur::withTrashed()->findOrFail($archivee->id)->restore(), LogicException::class, ArchiverUneFicheAction::REFUS_FOURNISSEUR);
            });
        }

        $contexte->runAsSociete($societe, function () use ($active, $archivee): void {
            $this->assertThrows(fn (): ?bool => Fournisseur::query()->findOrFail($active->id)->delete(), LogicException::class, Fournisseur::REFUS_ARCHIVAGE_HORS_DE_LA_SOCIETE);
            $this->assertThrows(fn (): ?bool => Fournisseur::query()->findOrFail($active->id)->forceDelete(), LogicException::class, Fournisseur::REFUS_ARCHIVAGE_HORS_DE_LA_SOCIETE);
            $this->assertThrows(fn (): bool => Fournisseur::withTrashed()->findOrFail($archivee->id)->restore(), LogicException::class, Fournisseur::REFUS_ARCHIVAGE_HORS_DE_LA_SOCIETE);
        });

        $this->assertSame($avant, $this->instantaneDesTables('fournisseurs', 'journal_audit'));

        $this->espace()->archiver($proprietaire, $societe, $active);
        $this->espace()->restaurer($proprietaire, $societe, $archivee);

        $this->assertSame([[true, $proprietaire->id, null], [false, $proprietaire->id, null]], [$this->etatDeLArchivage($active), $this->etatDeLArchivage($archivee)]);
    }

    /**
     * Une fiche ne se supprime jamais : la base refuse d'effacer une ligne
     * de la table des fournisseurs et de la vider (voir
     * DeclencheursDeProtection::sansSuppression()), même pour une fiche
     * qu'aucun produit ni aucun achat ne retient par une clé étrangère,
     * active comme archivée, écrite en dernier par le propriétaire dans
     * l'espace de la société, le propriétaire connecté. forceDelete() de la
     * fiche est refusé par la fiche elle-même, dans l'espace de la société
     * comme dans un magasin ; forceDeleteQuietly(), qui passe sans ses
     * événements, forceDelete() du constructeur de requêtes, DB::table(),
     * une requête SQL brute, préparée ou non, sont refusés par la base, avec
     * le message de sa garde ; le vidage de la table aussi. Rien ne change,
     * ni les fiches ni le journal d'audit.
     */
    public function test_la_base_refuse_la_suppression_definitive_d_une_fiche_sans_achat_ni_produit_meme_au_nom_du_proprietaire(): void
    {
        $refus = 'fournisseurs : suppression définitive refusée';
        $contexte = app(TenantContext::class);
        $societe = $this->lyon1->societe;
        $proprietaire = $this->proprietaireDe($this->lyon1);
        $active = $this->espace()->creer($proprietaire, $societe, ['nom' => 'Grossiste de la société', 'pays' => 'FR']);
        $archivee = $this->espace()->creer($proprietaire, $societe, ['nom' => 'Grossiste fermé', 'pays' => 'FR']);
        $this->espace()->archiver($proprietaire, $societe, $archivee);
        $fiches = [$active->id, $archivee->id];
        $this->assertSame([[false, $proprietaire->id, null], [true, $proprietaire->id, null]], [$this->etatDeLArchivage($active), $this->etatDeLArchivage($archivee)]);
        $this->assertSame([0, 0], [DB::table('produits')->whereIn('fournisseur_id', $fiches)->count(), DB::table('factures_achat')->whereIn('fournisseur_id', $fiches)->count()]);
        $this->actingAs($proprietaire);
        $avant = $this->instantaneDesTables('fournisseurs', 'journal_audit');

        foreach ([$active, $archivee] as $fiche) {
            $contexte->runAsSociete($societe, function () use ($fiche, $refus): void {
                $this->assertThrows(fn (): ?bool => Fournisseur::withTrashed()->findOrFail($fiche->id)->forceDelete(), LogicException::class, Fournisseur::REFUS_ARCHIVAGE_HORS_DE_LA_SOCIETE);
                $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): ?bool => Fournisseur::withTrashed()->findOrFail($fiche->id)->forceDeleteQuietly()), QueryException::class, $refus);
                $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): mixed => Fournisseur::withTrashed()->whereKey($fiche->id)->forceDelete()), QueryException::class, $refus);
            });

            $contexte->runAs($this->lyon1, function () use ($fiche, $refus): void {
                $this->assertThrows(fn (): ?bool => Fournisseur::withTrashed()->findOrFail($fiche->id)->forceDelete(), LogicException::class, ArchiverUneFicheAction::REFUS_FOURNISSEUR);
                $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): ?bool => Fournisseur::withTrashed()->findOrFail($fiche->id)->forceDeleteQuietly()), QueryException::class, $refus);
            });

            $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): int => DB::table('fournisseurs')->where('id', $fiche->id)->delete()), QueryException::class, $refus);
            $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): int => DB::delete('delete from fournisseurs where id = ?', [$fiche->id])), QueryException::class, $refus);
            $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): bool => DB::unprepared('delete from fournisseurs where id = '.(int) $fiche->id)), QueryException::class, $refus);
        }

        $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('fournisseurs')->truncate()), QueryException::class, 'fournisseurs : vidage refusé');

        $this->assertSame($avant, $this->instantaneDesTables('fournisseurs', 'journal_audit'));
    }

    /**
     * Une fiche de fournisseur naît toujours active : la base refuse une
     * fiche insérée déjà archivée, par la fabrique dans un magasin comme
     * directement dans la table hors d'un magasin au nom du propriétaire,
     * avec son message, et rien ne s'écrit ; la même fiche insérée active
     * est acceptée.
     */
    public function test_la_base_refuse_une_fiche_de_fournisseur_qui_nait_archivee(): void
    {
        $refus = GardesDesCabinets::FOURNISSEURS_ARCHIVES_PAR_LA_SOCIETE.' : une fiche de fournisseur naît toujours active';
        $proprietaire = $this->proprietaireDe($this->lyon1);
        $avant = $this->instantaneDesTables('fournisseurs');

        $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): Fournisseur => $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste fermé', 'deleted_at' => now()])), QueryException::class, $refus);
        $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): bool => $this->inscrireUneFicheHorsDUnMagasin($proprietaire->id, null, true)), QueryException::class, $refus);
        $this->assertSame($avant, $this->instantaneDesTables('fournisseurs'));

        $this->assertTrue($this->inscrireUneFicheHorsDUnMagasin($proprietaire->id));
        $this->assertSame(1, DB::table('fournisseurs')->where('nom', 'Grossiste forgé')->whereNull('deleted_at')->count());
    }

    /**
     * La société d'une fiche ne change jamais : la base refuse de la
     * changer, par la table comme par la fiche, même pour une fiche née
     * dans l'espace de la société, qu'aucun achat, aucun produit ni aucun
     * magasin d'écriture ne rattache encore à sa société par une clé
     * composée ; rien ne s'écrit, et la fiche reste de sa société.
     */
    public function test_la_base_refuse_de_changer_la_societe_d_une_fiche(): void
    {
        $refus = 'fournisseurs.societe_id : valeur figée, changement refusé';
        $fiche = $this->espace()->creer($this->proprietaireDe($this->lyon1), $this->lyon1->societe, ['nom' => 'Grossiste de la société', 'pays' => 'FR']);
        $this->assertSame([null, null], [$this->relue($fiche)->cree_dans_magasin_id, $this->relue($fiche)->modifie_dans_magasin_id]);
        $avant = $this->instantaneDesTables('fournisseurs');

        $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): int => DB::table('fournisseurs')->where('id', $fiche->id)->update(['societe_id' => $this->marseille->societe_id])), QueryException::class, $refus);
        $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): bool => app(TenantContext::class)->runAsSociete($this->lyon1->societe, fn (): bool => Fournisseur::query()->findOrFail($fiche->id)->forceFill(['societe_id' => $this->marseille->societe_id])->save())), QueryException::class, $refus);

        $this->assertSame($avant, $this->instantaneDesTables('fournisseurs'));
        $this->assertSame([$fiche->id], $this->identifiantsVusDans($this->lyon1));
        $this->assertSame([], $this->identifiantsVusDans($this->marseille));
    }

    /**
     * La naissance d'une fiche ne change jamais : la base refuse de changer
     * ou d'effacer son auteur, son nom figé, son magasin et sa date, et d'en
     * poser un sur une colonne restée nulle (une fiche née sans auteur, une
     * fiche née dans l'espace de la société, dont le magasin de la création
     * est nul), par la table comme par une requête brute ou par la fiche,
     * au nom de quiconque, propriétaire compris, même dans la même écriture
     * qu'une dernière modification permise ; rien ne s'écrit. Redonner à
     * ces colonnes la valeur qu'elles ont déjà, en écrivant le reste de la
     * fiche, reste permis.
     */
    public function test_la_base_refuse_de_changer_la_naissance_d_une_fiche(): void
    {
        $proprietaire = $this->proprietaireDe($this->lyon1);
        $lucie = $this->membre($this->lyon1, RoleMagasin::Responsable, null, ['name' => 'Lucie Garnier']);
        $deLyon1 = $this->fournisseurCreePar($lucie, $this->lyon1, ['nom' => 'Grossiste Lyonnais', 'pays' => 'FR']);
        $sansAuteur = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste sans auteur']);
        $deLaSociete = $this->espace()->creer($proprietaire, $this->lyon1->societe, ['nom' => 'Grossiste de la société', 'pays' => 'FR']);
        app(TenantContext::class)->clear();
        $figee = static fn (string $colonne): string => "fournisseurs.{$colonne} : valeur figée, changement refusé";
        $refuseeSurLaLigne = static fn (string $colonne): string => "fournisseurs.{$colonne} : valeur refusée sur cette ligne";
        $this->assertSame([$lucie->id, 'Lucie Garnier', $this->lyon1->id], [$this->relue($deLyon1)->cree_par, $this->relue($deLyon1)->cree_par_nom, $this->relue($deLyon1)->cree_dans_magasin_id]);
        $this->assertSame([null, null, $this->lyon1->id], [$this->relue($sansAuteur)->cree_par, $this->relue($sansAuteur)->cree_par_nom, $this->relue($sansAuteur)->cree_dans_magasin_id]);
        $this->assertSame([$proprietaire->id, null], [$this->relue($deLaSociete)->cree_par, $this->relue($deLaSociete)->cree_dans_magasin_id]);
        $avant = $this->instantaneDesTables('fournisseurs');

        foreach ([
            [$deLyon1, 'cree_par', $proprietaire->id, $figee('cree_par')],
            [$deLyon1, 'cree_par', null, $figee('cree_par')],
            [$deLyon1, 'cree_par_nom', 'Un autre nom', $figee('cree_par_nom')],
            [$deLyon1, 'cree_par_nom', null, $figee('cree_par_nom')],
            [$deLyon1, 'cree_dans_magasin_id', $this->lyon2->id, $figee('cree_dans_magasin_id')],
            [$deLyon1, 'cree_dans_magasin_id', null, $figee('cree_dans_magasin_id')],
            [$deLyon1, 'created_at', self::aParis('2026-10-01 10:00:00')->toDateTimeString(), $figee('created_at')],
            [$deLyon1, 'created_at', null, $figee('created_at')],
            [$sansAuteur, 'cree_par', $lucie->id, $refuseeSurLaLigne('cree_par')],
            [$sansAuteur, 'cree_par_nom', 'Lucie Garnier', $refuseeSurLaLigne('cree_par_nom')],
            [$deLaSociete, 'cree_dans_magasin_id', $this->lyon2->id, $refuseeSurLaLigne('cree_dans_magasin_id')],
            [$deLaSociete, 'cree_par', $lucie->id, $figee('cree_par')],
        ] as [$fiche, $colonne, $valeur, $refus]) {
            $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): int => DB::table('fournisseurs')->where('id', $fiche->id)->update([$colonne => $valeur])), QueryException::class, $refus);
            $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): int => DB::update("update fournisseurs set {$colonne} = ? where id = ?", [$valeur, $fiche->id])), QueryException::class, $refus);
            $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): int => DB::table('fournisseurs')->where('id', $fiche->id)->update([
                $colonne => $valeur, 'modifie_par' => $proprietaire->id, 'modifie_par_nom' => $proprietaire->name, 'modifie_dans_magasin_id' => null, 'updated_at' => now(),
            ])), QueryException::class, $refus);
        }

        $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): bool => app(TenantContext::class)->runAsSociete($this->lyon1->societe, fn (): bool => Fournisseur::query()->findOrFail($deLyon1->id)->noterSonAuteur($proprietaire)->forceFill(['cree_dans_magasin_id' => null])->save())), QueryException::class, $figee('cree_dans_magasin_id'));
        $this->assertSame($avant, $this->instantaneDesTables('fournisseurs'));

        $creeeLe = DB::table('fournisseurs')->where('id', $deLyon1->id)->value('created_at');
        $this->assertSame(1, DB::table('fournisseurs')->where('id', $deLyon1->id)->update([
            'cree_par' => $lucie->id, 'cree_par_nom' => 'Lucie Garnier', 'cree_dans_magasin_id' => $this->lyon1->id, 'created_at' => $creeeLe, 'telephone' => '0400000000',
        ]));
        $this->assertSame(
            [$lucie->id, 'Lucie Garnier', $this->lyon1->id, $creeeLe, '0400000000'],
            [(int) DB::table('fournisseurs')->where('id', $deLyon1->id)->value('cree_par'), DB::table('fournisseurs')->where('id', $deLyon1->id)->value('cree_par_nom'), (int) DB::table('fournisseurs')->where('id', $deLyon1->id)->value('cree_dans_magasin_id'), DB::table('fournisseurs')->where('id', $deLyon1->id)->value('created_at'), DB::table('fournisseurs')->where('id', $deLyon1->id)->value('telephone')],
        );
    }

    /**
     * L'archivage et la restauration de l'espace de la société écrivent
     * leur date, leur auteur, son nom figé et le magasin nul de l'espace de
     * la société dans une seule mise à jour de la fiche : la garde de la
     * base lit l'auteur de ce geste, jamais celui d'une écriture
     * précédente. La fiche, créée par le responsable dans « Lyon 1 », est
     * archivée par l'administrateur coché, puis restaurée par le
     * propriétaire.
     */
    public function test_l_archivage_et_la_restauration_ecrivent_leur_auteur_dans_la_meme_mise_a_jour_que_leur_date(): void
    {
        $societe = $this->lyon1->societe;
        $proprietaire = $this->proprietaireDe($this->lyon1);
        $administrateur = $this->administrateur($this->lyon1, null, [AutorisationsSociete::FOURNISSEURS_GERER]);
        $responsable = $this->responsable($this->lyon1);
        $fiche = app(TenantContext::class)->runAs($this->lyon1, fn (): Fournisseur => app(CreerUneFicheAction::class)->handle($responsable, Fournisseur::class, ['nom' => 'Grossiste Lyonnais', 'pays' => 'FR']));
        $this->assertSame([false, $responsable->id, $this->lyon1->id], $this->etatDeLArchivage($fiche));

        $archivage = $this->misesAJourDesFournisseurs(fn () => $this->espace()->archiver($administrateur, $societe, $fiche));

        $this->assertCount(1, $archivage);
        foreach (['deleted_at', 'modifie_par', 'modifie_par_nom', 'modifie_dans_magasin_id'] as $colonne) {
            $this->assertStringContainsString("\"{$colonne}\" = ?", $archivage[0], $colonne);
        }
        $this->assertSame([true, $administrateur->id, null], $this->etatDeLArchivage($fiche));
        $this->assertSame($administrateur->name, $this->relue($fiche)->modifie_par_nom);

        $restauration = $this->misesAJourDesFournisseurs(fn () => $this->espace()->restaurer($proprietaire, $societe, $fiche));

        $this->assertCount(1, $restauration);
        foreach (['deleted_at', 'modifie_par', 'modifie_par_nom'] as $colonne) {
            $this->assertStringContainsString("\"{$colonne}\" = ?", $restauration[0], $colonne);
        }
        $this->assertSame([false, $proprietaire->id, null], $this->etatDeLArchivage($fiche));
        $this->assertSame($proprietaire->name, $this->relue($fiche)->modifie_par_nom);
    }

    /**
     * Un magasin n'archive ni ne restaure jamais un fournisseur, même
     * l'administrateur coché de la société ou le propriétaire : le refus dit
     * que cela se fait dans l'espace de la société, la policy refuse, et
     * rien ne change.
     */
    public function test_un_magasin_n_archive_ni_ne_restaure_jamais_un_fournisseur(): void
    {
        $contexte = app(TenantContext::class);
        $fiche = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais']);
        $archivee = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste fermé']);
        $this->archiverLeFournisseurDeLaSociete($archivee);
        $administrateur = $this->administrateur($this->lyon1, null, [AutorisationsSociete::FOURNISSEURS_GERER]);
        $responsable = $this->responsable($this->lyon1);
        $avant = $this->instantaneDesTables('fournisseurs', 'journal_audit');

        foreach ([$this->proprietaireDe($this->lyon1), $administrateur, $responsable] as $compte) {
            $contexte->runAs($this->lyon1, function () use ($compte, $fiche, $archivee): void {
                $this->assertFalse(Gate::forUser($compte)->allows('delete', $fiche));
                $this->assertFalse(Gate::forUser($compte)->allows('deleteAny', Fournisseur::class));
                $this->assertFalse(Gate::forUser($compte)->allows('restore', Fournisseur::withTrashed()->findOrFail($archivee->id)));
                $this->assertThrows(fn () => app(ArchiverUneFicheAction::class)->archiver($compte, Fournisseur::query()->findOrFail($fiche->id)), LogicException::class, ArchiverUneFicheAction::REFUS_FOURNISSEUR);
                $this->assertThrows(fn () => app(ArchiverUneFicheAction::class)->restaurer($compte, Fournisseur::withTrashed()->findOrFail($archivee->id)), LogicException::class, ArchiverUneFicheAction::REFUS_FOURNISSEUR);
            });
        }

        $this->assertSame($avant, $this->instantaneDesTables('fournisseurs', 'journal_audit'));
    }

    /**
     * Dans l'espace de la société, la policy répond comme le droit : le
     * propriétaire et l'administrateur coché peuvent tout ; l'administrateur
     * non coché, le responsable et la fiche d'une autre société, rien ;
     * « forceDelete » n'est jamais permis.
     */
    public function test_la_policy_de_l_espace_de_la_societe_suit_le_droit_et_la_societe(): void
    {
        $contexte = app(TenantContext::class);
        $fiche = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais']);
        $deMarseille = $this->fournisseurCreeDans($this->marseille, ['nom' => 'Grossiste Marseillais']);
        $coche = $this->administrateur($this->lyon1, null, [AutorisationsSociete::FOURNISSEURS_GERER]);
        $comptes = [
            'propriétaire' => [$this->proprietaireDe($this->lyon1), true],
            'administrateur coché' => [$coche, true],
            'administrateur non coché' => [$this->administrateur($this->lyon1), false],
            'responsable' => [$this->responsable($this->lyon1), false],
        ];

        foreach ($comptes as $nom => [$compte, $permis]) {
            $contexte->runAsSociete($this->lyon1->societe, function () use ($compte, $permis, $nom, $fiche, $deMarseille): void {
                foreach (['view', 'update', 'delete'] as $geste) {
                    $this->assertSame($permis, Gate::forUser($compte)->allows($geste, $fiche), "{$nom} : {$geste}");
                    $this->assertFalse(Gate::forUser($compte)->allows($geste, $deMarseille), "{$nom} : {$geste} sur une fiche d'une autre société");
                }

                $this->assertSame($permis, Gate::forUser($compte)->allows('create', Fournisseur::class), "{$nom} : create");
                $this->assertSame($permis, Gate::forUser($compte)->allows('deleteAny', Fournisseur::class), "{$nom} : deleteAny");
                $this->assertFalse(Gate::forUser($compte)->allows('forceDelete', $fiche), "{$nom} : forceDelete");
            });
        }
    }

    /**
     * Une société sans magasin n'a aucun fournisseur : le propriétaire ne
     * peut pas en créer depuis son espace, avec une alerte qui dit pourquoi,
     * et rien ne s'écrit.
     */
    public function test_une_societe_sans_magasin_ne_cree_aucun_fournisseur_depuis_son_espace(): void
    {
        $proprietaire = User::factory()->create(['societe_id' => Societe::factory()->commeApresLInscription()]);
        $avant = $this->instantaneDesTables('fournisseurs', 'journal_audit');

        $this->assertThrows(fn () => $this->espace()->creer($proprietaire, $proprietaire->societe, ['nom' => 'Grossiste forgé', 'pays' => 'FR']), LogicException::class, GererLesFournisseursDeLaSocieteAction::REFUS_SANS_MAGASIN);

        $this->assertSame($avant, $this->instantaneDesTables('fournisseurs', 'journal_audit'));
    }

    /**
     * Isolation des sociétés : le propriétaire de « Marseille » ne touche
     * pas un fournisseur de « Lyon » (fiche introuvable dans sa société, sans
     * rien dire d'elle), ne gère pas la société « Lyon » (refusé) et celui
     * de « Lyon » ne touche pas la fiche de « Marseille » ; une société
     * forgée dans la saisie ne déplace pas la fiche. Rien ne s'écrit.
     */
    public function test_une_societe_ne_touche_jamais_les_fournisseurs_d_une_autre(): void
    {
        $deLyon = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais']);
        $deMarseille = $this->fournisseurCreeDans($this->marseille, ['nom' => 'Grossiste Marseillais']);
        $proprietaireDeLyon = $this->proprietaireDe($this->lyon1);
        $proprietaireDeMarseille = $this->proprietaireDe($this->marseille);
        $lueDeLyon = $this->ficheLue($deLyon);
        $lueDeMarseille = $this->ficheLue($deMarseille);
        $avant = $this->instantaneDesTables('fournisseurs', 'journal_audit');

        foreach ([
            fn () => $this->espace()->archiver($proprietaireDeMarseille, $this->marseille->societe, $deLyon),
            fn () => $this->espace()->restaurer($proprietaireDeMarseille, $this->marseille->societe, $deLyon),
            fn () => $this->espace()->modifier($proprietaireDeMarseille, $this->marseille->societe, $deLyon, $lueDeLyon, ['telephone' => '0400000000']),
            fn () => $this->espace()->archiver($proprietaireDeLyon, $this->lyon1->societe, $deMarseille),
            fn () => $this->espace()->modifier($proprietaireDeLyon, $this->lyon1->societe, $deMarseille, $lueDeMarseille, ['telephone' => '0400000000']),
        ] as $geste) {
            $this->assertThrows($geste, LogicException::class, GererLesFournisseursDeLaSocieteAction::REFUS_INTROUVABLE);
        }

        $this->assertThrows(fn () => $this->espace()->archiver($proprietaireDeMarseille, $this->lyon1->societe, $deLyon), AuthorizationException::class, LecteurDesDroits::REFUS_DANS_LA_SOCIETE);
        $this->assertThrows(fn () => $this->espace()->creer($proprietaireDeMarseille, $this->lyon1->societe, ['nom' => 'Grossiste forgé', 'pays' => 'FR']), AuthorizationException::class, LecteurDesDroits::REFUS_DANS_LA_SOCIETE);
        $this->assertSame($avant, $this->instantaneDesTables('fournisseurs', 'journal_audit'));

        $forgee = $this->espace()->creer($proprietaireDeMarseille, $this->marseille->societe, ['nom' => 'Grossiste de Marseille', 'pays' => 'FR', 'societe_id' => $this->lyon1->societe_id, 'cree_dans_magasin_id' => $this->lyon1->id]);
        $this->assertSame([$this->marseille->societe_id, null], [$this->relue($forgee)->societe_id, $this->relue($forgee)->cree_dans_magasin_id]);
    }

    /**
     * Les refus d'état disent pourquoi : archiver une fiche déjà archivée,
     * restaurer une fiche qui ne l'est pas, et une correction qui porte sur
     * un attribut qu'une autre personne a changé depuis que l'écran a lu la
     * fiche, archivée ou non.
     */
    public function test_les_refus_d_etat_disent_pourquoi(): void
    {
        $societe = $this->lyon1->societe;
        $proprietaire = $this->proprietaireDe($this->lyon1);
        $fiche = $this->espace()->creer($proprietaire, $societe, ['nom' => 'Grossiste Lyonnais', 'telephone' => '0100000000', 'pays' => 'FR']);
        $luParLEcran = $this->ficheLue($fiche);

        $this->assertThrows(fn () => $this->espace()->restaurer($proprietaire, $societe, $fiche), LogicException::class, GererLesFournisseursDeLaSocieteAction::REFUS_PAS_ARCHIVE);

        $this->espace()->modifier($proprietaire, $societe, $fiche, $luParLEcran, ['telephone' => '0200000000']);
        $this->assertThrows(fn () => $this->espace()->modifier($proprietaire, $societe, $fiche, $luParLEcran, ['telephone' => '0300000000']), LogicException::class, GererLesFournisseursDeLaSocieteAction::REFUS_PERIMEE);
        $this->assertSame('0200000000', $this->relue($fiche)->telephone);

        $this->espace()->archiver($proprietaire, $societe, $fiche);
        $this->assertThrows(fn () => $this->espace()->archiver($proprietaire, $societe, $fiche), LogicException::class, GererLesFournisseursDeLaSocieteAction::REFUS_DEJA_ARCHIVE);

        $luALArchive = $this->ficheLue($fiche);
        $this->espace()->modifier($proprietaire, $societe, $fiche, $luALArchive, ['telephone' => '0300000000']);
        $this->assertThrows(fn () => $this->espace()->modifier($proprietaire, $societe, $fiche, $luALArchive, ['telephone' => '0400000000']), LogicException::class, GererLesFournisseursDeLaSocieteAction::REFUS_PERIMEE);
        $this->assertSame([true, '0300000000'], [$this->relue($fiche)->trashed(), $this->relue($fiche)->telephone]);
    }

    /**
     * Une modification depuis l'espace de la société qui ne change rien de
     * la fiche (aucune correction, ou celle qu'une autre personne a déjà
     * faite depuis que l'écran l'a lue) n'écrit rien : ni la fiche, dont
     * l'auteur, le magasin d'écriture et la date restent ceux de sa
     * dernière vraie écriture, ni le journal d'audit ; elle rend la fiche
     * relue. Chaque écriture hors d'un magasin garde ainsi son entrée au
     * journal d'audit (voir ControlesDeLaBase::fichesEcritesHorsDUnMagasin()).
     */
    public function test_une_modification_qui_ne_change_rien_n_ecrit_rien(): void
    {
        $societe = $this->lyon1->societe;
        $proprietaire = $this->proprietaireDe($this->lyon1);
        $administrateur = $this->administrateur($this->lyon1, null, [AutorisationsSociete::FOURNISSEURS_GERER]);
        $fiche = $this->fournisseurCreeDans($this->lyon2, ['nom' => 'Grossiste Lyonnais', 'telephone' => '0100000000']);
        $luParLEcran = $this->ficheLue($fiche);
        $this->espace()->modifier($proprietaire, $societe, $fiche, $this->ficheLue($fiche), ['telephone' => '0400000000']);
        $this->travelTo(self::aParis('2026-10-09 11:00:00'));
        $avant = $this->instantaneDesTables('fournisseurs', 'journal_audit');

        $sansCorrection = $this->espace()->modifier($administrateur, $societe, $fiche, $this->ficheLue($fiche), $this->ficheLue($fiche));
        $dejaFaite = $this->espace()->modifier($administrateur, $societe, $fiche, $luParLEcran, ['telephone' => '0400000000']);

        $this->assertSame($avant, $this->instantaneDesTables('fournisseurs', 'journal_audit'));
        $this->assertSame([$fiche->id, '0400000000', $fiche->id, '0400000000'], [$sansCorrection->id, $sansCorrection->telephone, $dejaFaite->id, $dejaFaite->telephone]);
        $this->assertSame([false, $proprietaire->id, null], $this->etatDeLArchivage($fiche));
    }

    /**
     * Une fiche archivée se modifie depuis l'espace de la société, par le
     * propriétaire comme par l'administrateur coché, et reste archivée : sa
     * date d'archivage ne bouge pas, la fiche porte le nom de qui l'a
     * modifiée, sans magasin d'écriture, aucun magasin ne la propose, et le
     * journal d'audit garde chaque modification (« fournisseur_modifie »),
     * jamais une restauration.
     */
    public function test_une_fiche_archivee_se_modifie_depuis_l_espace_et_reste_archivee(): void
    {
        $societe = $this->lyon1->societe;
        $proprietaire = $this->proprietaireDe($this->lyon1);
        $administrateur = $this->administrateur($this->lyon1, null, [AutorisationsSociete::FOURNISSEURS_GERER]);
        $fiche = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais', 'telephone' => '0100000000', 'pays' => 'FR']);
        $this->archiverLeFournisseurDeLaSociete($fiche, $proprietaire);
        $archiveeLe = DB::table('fournisseurs')->where('id', $fiche->id)->value('deleted_at');
        $this->assertNotNull($archiveeLe);

        foreach ([[$proprietaire, '0200000000'], [$administrateur, '0300000000']] as [$auteur, $telephone]) {
            $modifiee = $this->espace()->modifier($auteur, $societe, $fiche, $this->ficheLue($fiche), ['telephone' => $telephone]);

            $relue = $this->relue($fiche);
            $this->assertTrue($modifiee->trashed(), $auteur->name);
            $this->assertSame([true, $telephone, $auteur->id, null], [$relue->trashed(), $relue->telephone, $relue->modifie_par, $relue->modifie_dans_magasin_id], $auteur->name);
            $this->assertSame($archiveeLe, DB::table('fournisseurs')->where('id', $fiche->id)->value('deleted_at'), $auteur->name);
            $this->assertSame([], $this->identifiantsVusDans($this->lyon1), $auteur->name);
            $this->assertSame([], $this->identifiantsVusDans($this->lyon2), $auteur->name);
        }

        $entrees = $this->entreesDuJournal();
        $this->assertSame(['fournisseur_archive', 'fournisseur_modifie', 'fournisseur_modifie'], array_column($entrees, 'action'));
        $this->assertSame([$proprietaire->id, $administrateur->id], [$entrees[1]['auteur'], $entrees[2]['auteur']]);
        $this->assertSame([null, null], [$entrees[1]['magasin'], $entrees[2]['magasin']]);
        $this->assertSame(
            [[['telephone' => '0100000000'], ['telephone' => '0200000000']], [['telephone' => '0200000000'], ['telephone' => '0300000000']]],
            [[$entrees[1]['anciennes'], $entrees[1]['nouvelles']], [$entrees[2]['anciennes'], $entrees[2]['nouvelles']]],
        );
    }

    /**
     * Un magasin ne montre ni ne modifie une fiche archivée : elle n'y est
     * plus proposée, la policy la refuse, et la modification que tente une
     * page restée ouverte, par le propriétaire ou par le responsable du
     * magasin, est refusée avec l'alerte qui renvoie à la société, sans
     * rien écrire.
     */
    public function test_un_magasin_ne_montre_ni_ne_modifie_une_fiche_archivee(): void
    {
        $contexte = app(TenantContext::class);
        $fiche = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais', 'telephone' => '0100000000']);
        $lue = $this->ficheLue($fiche);
        $this->archiverLeFournisseurDeLaSociete($fiche);

        foreach ([$this->lyon1, $this->lyon2] as $magasin) {
            foreach ([$this->proprietaireDe($this->lyon1), $this->responsable($magasin)] as $compte) {
                $contexte->runAs($magasin, function () use ($compte, $fiche, $lue): void {
                    $this->assertNull(Fournisseur::query()->find($fiche->id));
                    $archivee = Fournisseur::withTrashed()->findOrFail($fiche->id);
                    $avant = $this->instantaneDesTables('fournisseurs', 'journal_audit');

                    $this->assertFalse(Gate::forUser($compte)->allows('update', $archivee));
                    $this->assertThrows(fn () => app(ModifierUneFicheAction::class)->handle($compte, $archivee, $lue, ['telephone' => '0400000000']), LogicException::class, ModifierUneFicheAction::REFUS_FOURNISSEUR_ARCHIVE);
                    $this->assertSame($avant, $this->instantaneDesTables('fournisseurs', 'journal_audit'));
                });
            }
        }

        $this->assertSame(['0100000000', true], [$this->relue($fiche)->telephone, $this->relue($fiche)->trashed()]);
    }

    /**
     * Le SIRET d'un fournisseur reste unique dans la société, archivés
     * compris, depuis l'espace de la société comme depuis un magasin : le
     * refus est celui de l'éditeur, qui ne nomme aucun magasin, et la base
     * n'a rien écrit ; il se libère dans une autre société.
     */
    public function test_le_siret_est_unique_dans_la_societe_depuis_l_espace_et_libre_ailleurs(): void
    {
        $proprietaire = $this->proprietaireDe($this->lyon1);
        $siret = '73282932000074';
        $fiche = $this->espace()->creer($proprietaire, $this->lyon1->societe, ['nom' => 'Grossiste Lyonnais', 'siret' => $siret, 'pays' => 'FR']);

        $this->assertThrows(fn () => $this->espace()->creer($proprietaire, $this->lyon1->societe, ['nom' => 'Autre grossiste', 'siret' => $siret, 'pays' => 'FR']), SiretDeFournisseurDejaPris::class, DoublonDUneFiche::SIRET_PRIS);

        $this->espace()->archiver($proprietaire, $this->lyon1->societe, $fiche);
        $this->assertThrows(fn () => $this->espace()->creer($proprietaire, $this->lyon1->societe, ['nom' => 'Autre grossiste', 'siret' => $siret, 'pays' => 'FR']), SiretDeFournisseurDejaPris::class, DoublonDUneFiche::SIRET_PRIS);
        $this->assertThrows(function () use ($siret): void {
            app(TenantContext::class)->runAs($this->lyon2, fn (): Fournisseur => app(CreerUneFicheAction::class)->handle($this->proprietaireDe($this->lyon2), Fournisseur::class, ['nom' => 'Autre grossiste', 'siret' => $siret, 'pays' => 'FR']));
        }, LogicException::class, 'Ce SIRET est déjà celui d\'un autre fournisseur de la société, peut-être archivé : demandez à la société de le restaurer.');
        $this->assertSame(1, DB::table('fournisseurs')->where('societe_id', $this->lyon1->societe_id)->count());

        $accepte = $this->espace()->creer($this->proprietaireDe($this->marseille), $this->marseille->societe, ['nom' => 'Grossiste Marseillais', 'siret' => $siret, 'pays' => 'FR']);
        $this->assertSame($siret, $this->relue($accepte)->siret);
    }

    /**
     * Une société suspendue est en lecture seule : ses fournisseurs ne se
     * créent, ne se modifient, ne s'archivent ni ne se restaurent plus, même
     * par le propriétaire, avec le message de la société suspendue.
     */
    public function test_une_societe_suspendue_ne_gere_plus_ses_fournisseurs(): void
    {
        $societe = $this->lyon1->societe;
        $proprietaire = $this->proprietaireDe($this->lyon1);
        $fiche = $this->espace()->creer($proprietaire, $societe, ['nom' => 'Grossiste Lyonnais', 'pays' => 'FR']);
        $archivee = $this->espace()->creer($proprietaire, $societe, ['nom' => 'Grossiste fermé', 'pays' => 'FR']);
        $this->espace()->archiver($proprietaire, $societe, $archivee);
        $lue = $this->ficheLue($fiche);
        $societe->forceFill(['statut' => StatutSociete::Suspendue])->save();
        $message = 'Votre société est '.mb_strtolower(StatutSociete::Suspendue->getLabel()).' : seules la consultation et les téléchargements restent possibles.';
        $avant = $this->instantaneDesTables('fournisseurs', 'journal_audit');

        foreach ([
            fn () => $this->espace()->creer($proprietaire, $societe, ['nom' => 'Nouveau', 'pays' => 'FR']),
            fn () => $this->espace()->modifier($proprietaire, $societe, $fiche, $lue, ['telephone' => '0400000000']),
            fn () => $this->espace()->archiver($proprietaire, $societe, $fiche),
            fn () => $this->espace()->restaurer($proprietaire, $societe, $archivee),
        ] as $geste) {
            $this->assertThrows($geste, LogicException::class, $message);
        }

        $this->assertSame($avant, $this->instantaneDesTables('fournisseurs', 'journal_audit'));
    }

    /**
     * Le journal d'audit de la société garde chacun des quatre gestes de
     * l'espace de la société, dans sa chaîne propre (hors magasin), au nom de
     * son auteur : la création avec la fiche, la modification avec les seuls
     * champs changés (avant et après), l'archivage et la restauration avec
     * le nom et le SIRET ; une modification qui ne change rien n'écrit rien.
     */
    public function test_le_journal_d_audit_garde_les_quatre_gestes_de_l_espace_de_la_societe(): void
    {
        $societe = $this->lyon1->societe;
        $proprietaire = $this->proprietaireDe($this->lyon1);

        $fiche = $this->espace()->creer($proprietaire, $societe, ['nom' => 'Grossiste Lyonnais', 'siret' => '73282932000074', 'telephone' => '0100000000', 'pays' => 'FR']);
        $this->espace()->modifier($proprietaire, $societe, $fiche, $this->ficheLue($fiche), ['telephone' => '0400000000']);
        $this->espace()->modifier($proprietaire, $societe, $fiche, $this->ficheLue($fiche), ['telephone' => '0400000000']);
        $this->espace()->archiver($proprietaire, $societe, $fiche);
        $this->espace()->restaurer($proprietaire, $societe, $fiche);

        $entrees = $this->entreesDuJournal();

        $this->assertSame(self::ACTIONS_AUDITEES, array_column($entrees, 'action'));
        foreach ($entrees as $entree) {
            $this->assertSame([null, $proprietaire->id, 'fournisseur#'.$fiche->id], [$entree['magasin'], $entree['auteur'], $entree['cible']], $entree['action']);
            $this->assertSame($societe->id, $entree['societe']);
        }
        $this->assertNull($entrees[0]['anciennes']);
        $this->assertSame(['Grossiste Lyonnais', '73282932000074', '0100000000'], [$entrees[0]['nouvelles']['nom'] ?? null, $entrees[0]['nouvelles']['siret'] ?? null, $entrees[0]['nouvelles']['telephone'] ?? null]);
        $this->assertSame([['telephone' => '0100000000'], ['telephone' => '0400000000']], [$entrees[1]['anciennes'], $entrees[1]['nouvelles']]);
        $this->assertSame([['nom' => 'Grossiste Lyonnais', 'siret' => '73282932000074']], [$entrees[2]['nouvelles']]);
        $this->assertSame([['nom' => 'Grossiste Lyonnais', 'siret' => '73282932000074']], [$entrees[3]['nouvelles']]);
    }

    /**
     * Le journal d'audit garde aussi la création et la modification faites
     * depuis un magasin, dans la chaîne de ce magasin, et rien d'un geste
     * refusé : ni l'archivage d'un magasin, ni le geste d'un compte sans le
     * droit.
     */
    public function test_le_journal_d_audit_garde_les_gestes_des_magasins_dans_leur_chaine_et_rien_d_un_refus(): void
    {
        $contexte = app(TenantContext::class);
        $proprietaire = $this->proprietaireDe($this->lyon1);
        $responsable = $this->responsable($this->lyon1);
        $fiche = $contexte->runAs($this->lyon1, fn (): Fournisseur => app(CreerUneFicheAction::class)->handle($proprietaire, Fournisseur::class, ['nom' => 'Grossiste Lyonnais', 'pays' => 'FR']));
        $contexte->runAs($this->lyon2, function () use ($fiche, $proprietaire): void {
            $lue = Fournisseur::query()->findOrFail($fiche->id);
            app(ModifierUneFicheAction::class)->handle($proprietaire, $lue, FicheLue::de($lue)->valeurs(), ['telephone' => '0400000000']);
        });
        $avant = $this->instantaneDesTables('journal_audit');

        $contexte->runAs($this->lyon1, function () use ($fiche, $proprietaire): void {
            $this->assertThrows(fn () => app(ArchiverUneFicheAction::class)->archiver($proprietaire, Fournisseur::query()->findOrFail($fiche->id)), LogicException::class, ArchiverUneFicheAction::REFUS_FOURNISSEUR);
        });
        $this->assertThrows(fn () => $this->espace()->archiver($responsable, $this->lyon1->societe, $fiche), AuthorizationException::class, LecteurDesDroits::REFUS_DANS_LA_SOCIETE);

        $entrees = $this->entreesDuJournal();
        $this->assertSame(['fournisseur_cree', 'fournisseur_modifie'], array_column($entrees, 'action'));
        $this->assertSame([$this->lyon1->id, $this->lyon2->id], array_column($entrees, 'magasin'));
        $this->assertSame($avant, $this->instantaneDesTables('journal_audit'));
    }

    /**
     * Un brouillon d'achat d'un magasin chez un fournisseur archivé par
     * l'administrateur coché ne se valide plus, avec une alerte qui dit de
     * demander la restauration à la société et ne nomme aucun magasin ;
     * restauré par ce même administrateur, il se valide.
     */
    public function test_un_brouillon_d_achat_ne_se_valide_qu_apres_la_restauration_par_la_societe(): void
    {
        $contexte = app(TenantContext::class);
        $administrateur = $this->administrateur($this->lyon1, null, [AutorisationsSociete::FOURNISSEURS_GERER]);
        $fournisseur = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais']);
        $brouillon = $contexte->runAs($this->lyon2, function () use ($fournisseur): FactureAchat {
            $produit = Produit::factory()->create();

            return app(CreerFactureAchatAction::class)->handle(self::auteur(), $fournisseur, [['produit_id' => $produit->id, 'quantite' => 2, 'prix_unitaire_ht' => 5]], ['date_facture' => '2026-10-09']);
        });
        $this->archiverLeFournisseurDeLaSociete($fournisseur, $administrateur);

        $refus = 'Le fournisseur « Grossiste Lyonnais » a été archivé : sa restauration se demande dans l\'espace de la société avant de valider cette facture d\'achat.';
        $contexte->set($this->lyon2);
        $this->assertThrows(fn () => app(ValiderFactureAchatAction::class)->handle(self::auteur(), $brouillon), LogicException::class, $refus);
        $this->assertSame(StatutFactureAchat::Brouillon, $brouillon->fresh()?->statut);
        $this->assertStringNotContainsStringIgnoringCase('lyon 1', $refus);

        $this->restaurerLeFournisseurDeLaSociete($fournisseur, $administrateur);
        $contexte->set($this->lyon2);

        $this->assertSame(StatutFactureAchat::Validee, app(ValiderFactureAchatAction::class)->handle(self::auteur(), $brouillon)->statut);
    }

    private function espace(): GererLesFournisseursDeLaSocieteAction
    {
        return app(GererLesFournisseursDeLaSocieteAction::class);
    }

    /**
     * La fiche relue dans sa société, archivée comprise, comme le ferait
     * l'espace de la société ; le contexte d'avant est rétabli ensuite.
     */
    private function relue(Fournisseur $fiche): Fournisseur
    {
        return app(TenantContext::class)->runAsSociete(Societe::query()->findOrFail($fiche->societe_id), fn (): Fournisseur => Fournisseur::withTrashed()->findOrFail($fiche->id));
    }

    /**
     * Les attributs de la fiche tels que l'écran les a lus (voir FicheLue).
     *
     * @return array<string, mixed>
     */
    private function ficheLue(Fournisseur $fiche): array
    {
        return FicheLue::de($this->relue($fiche))->valeurs();
    }

    /**
     * Les fournisseurs que ce magasin propose, par identifiant.
     *
     * @return list<int>
     */
    private function identifiantsVusDans(Magasin $magasin): array
    {
        return app(TenantContext::class)->runAs($magasin, fn (): array => array_values(array_map(intval(...), Fournisseur::query()->orderBy('id')->pluck('id')->all())));
    }

    /**
     * Chacun des quatre gestes de l'espace de la société, tenté par ce
     * compte sur la société « Lyon », la modification d'une fiche archivée
     * comprise : refusé avec le message de la société, sans rien écrire, ni
     * les fiches ni le journal d'audit.
     */
    private function assertGestesRefuses(User $compte, Fournisseur $fiche, Fournisseur $archivee): void
    {
        $societe = $this->lyon1->societe;
        $lue = $this->ficheLue($fiche);
        $avant = $this->instantaneDesTables('fournisseurs', 'journal_audit');

        foreach ([
            fn () => $this->espace()->creer($compte, $societe, ['nom' => 'Grossiste forgé', 'pays' => 'FR']),
            fn () => $this->espace()->modifier($compte, $societe, $fiche, $lue, ['telephone' => '0400000000']),
            fn () => $this->espace()->archiver($compte, $societe, $fiche),
            fn () => $this->espace()->restaurer($compte, $societe, $archivee),
            fn () => $this->espace()->modifier($compte, $societe, $archivee, $this->ficheLue($archivee), ['telephone' => '0400000000']),
        ] as $tentative) {
            $this->assertThrows($tentative, AuthorizationException::class, LecteurDesDroits::REFUS_DANS_LA_SOCIETE);
        }

        $this->assertSame($avant, $this->instantaneDesTables('fournisseurs', 'journal_audit'), $compte->name);
    }

    /**
     * Une fiche de fournisseur sans magasin d'écriture, au nom de ce compte,
     * écrite directement dans la table, active ou déjà archivée : seule la
     * base la garde.
     */
    private function inscrireUneFicheHorsDUnMagasin(?int $compte, ?int $societe = null, bool $archivee = false): bool
    {
        return DB::table('fournisseurs')->insert([
            'societe_id' => $societe ?? $this->lyon1->societe_id,
            'nom' => 'Grossiste forgé',
            'pays' => 'FR',
            'cree_par' => $compte,
            'modifie_par' => $compte,
            'cree_dans_magasin_id' => null,
            'modifie_dans_magasin_id' => null,
            'created_at' => now(),
            'updated_at' => now(),
            'deleted_at' => $archivee ? now() : null,
        ]);
    }

    /**
     * Cette écriture, faite sans les deux déclencheurs qui figent l'auteur
     * et le magasin de la naissance d'une fiche (voir la migration
     * create_fournisseurs_table), le temps de l'écriture : ils refusent
     * d'abord, pour tous, de déplacer une naissance ; sans eux, la garde
     * qu'ils précèdent (GardesDesCabinets::FOURNISSEURS_HORS_D_UN_MAGASIN)
     * s'éprouve. Les déclencheurs reviennent après l'écriture, ou avec
     * l'annulation du point de sauvegarde quand elle est refusée.
     *
     * @template TResultat
     *
     * @param  Closure(): TResultat  $ecriture
     * @return Closure(): TResultat
     */
    private function sansFigerLaNaissance(Closure $ecriture): Closure
    {
        return static function () use ($ecriture): mixed {
            DB::statement('alter table fournisseurs disable trigger fournisseurs_cree_par_figee');
            DB::statement('alter table fournisseurs disable trigger fournisseurs_cree_dans_magasin_id_figee');
            $resultat = $ecriture();
            DB::statement('alter table fournisseurs enable trigger fournisseurs_cree_par_figee');
            DB::statement('alter table fournisseurs enable trigger fournisseurs_cree_dans_magasin_id_figee');

            return $resultat;
        };
    }

    /**
     * La dernière écriture de cette fiche au nom de ce compte, sans magasin.
     */
    private function ecrireLaFicheHorsDUnMagasin(Fournisseur $fiche, ?int $compte): int
    {
        return DB::table('fournisseurs')->where('id', $fiche->id)->update(['modifie_par' => $compte, 'modifie_dans_magasin_id' => null]);
    }

    /**
     * Archive (vrai) ou restaure (faux) cette fiche directement dans la
     * table, au nom de ce compte, hors d'un magasin ou dans ce magasin, en
     * changeant aussi son téléphone : seule la base la garde.
     */
    private function changerLArchivageDansLaTable(Fournisseur $fiche, bool $archiver, ?int $compte, ?int $magasin = null): int
    {
        return DB::table('fournisseurs')->where('id', $fiche->id)->update([
            'deleted_at' => $archiver ? now() : null,
            'modifie_par' => $compte,
            'modifie_dans_magasin_id' => $magasin,
            'telephone' => '0999999999',
        ]);
    }

    /**
     * Cette écriture, faite dans un point de sauvegarde, est refusée par la
     * garde de l'archivage des fournisseurs, avec son message.
     */
    private function assertArchivageRefuse(Closure $ecriture): void
    {
        $this->assertThrows($this->dansUnPointDeSauvegarde($ecriture), QueryException::class, self::REFUS_ARCHIVAGE_HORS_DE_LA_SOCIETE);
    }

    /**
     * La fiche, lue dans la table : archivée ou non, puis l'auteur et le
     * magasin de sa dernière écriture.
     *
     * @return array{bool, mixed, mixed}
     */
    private function etatDeLArchivage(Fournisseur $fiche): array
    {
        $ligne = DB::table('fournisseurs')->where('id', $fiche->id)->first(['deleted_at', 'modifie_par', 'modifie_dans_magasin_id']);
        $this->assertNotNull($ligne);

        return [$ligne->deleted_at !== null, $ligne->modifie_par, $ligne->modifie_dans_magasin_id];
    }

    /**
     * Les mises à jour de la table des fournisseurs qu'envoie ce geste, en
     * SQL, dans l'ordre.
     *
     * @return list<string>
     */
    private function misesAJourDesFournisseurs(Closure $geste): array
    {
        DB::flushQueryLog();
        DB::enableQueryLog();

        try {
            $geste();
        } finally {
            DB::disableQueryLog();
        }

        $misesAJour = [];

        foreach (DB::getQueryLog() as $requete) {
            if (str_starts_with($requete['query'], 'update "fournisseurs"')) {
                $misesAJour[] = $requete['query'];
            }
        }

        return $misesAJour;
    }

    /**
     * Un administrateur de « Lyon », de tous ses magasins, coché « Gérer les
     * fournisseurs de la société », puis suspendu par le propriétaire : sa
     * case reste en base, seul son statut le prive de ses droits.
     */
    private function administrateurCocheSuspendu(): User
    {
        $administrateur = $this->administrateur($this->lyon1, null, [AutorisationsSociete::FOURNISSEURS_GERER], null, 'Administrateur suspendu');
        app(ChangerStatutCompteAction::class)->suspendre($this->proprietaireDe($this->lyon1), $administrateur);
        $this->assertSame(StatutCompte::Suspendu, $administrateur->statut);
        $this->assertTrue(DB::table('autorisations_societe')->where('user_id', $administrateur->id)->where('autorisation', AutorisationsSociete::FOURNISSEURS_GERER)->exists());

        return $administrateur;
    }

    /**
     * Un administrateur de « Lyon », de tous ses magasins, coché « Gérer les
     * fournisseurs de la société », puis retiré de la société par le
     * propriétaire.
     */
    private function administrateurCocheRetire(): User
    {
        $administrateur = $this->administrateur($this->lyon1, null, [AutorisationsSociete::FOURNISSEURS_GERER], null, 'Administrateur retiré');
        app(ChangerStatutCompteAction::class)->retirer($this->proprietaireDe($this->lyon1), $administrateur);
        $this->assertSame(StatutCompte::Retire, $administrateur->statut);

        return $administrateur;
    }

    /**
     * Les entrées du journal d'audit des quatre gestes, dans l'ordre.
     *
     * @return list<array{action: string, societe: int, magasin: int|null, auteur: int|null, cible: string, anciennes: array<string, mixed>|null, nouvelles: array<string, mixed>|null}>
     */
    private function entreesDuJournal(): array
    {
        $entrees = [];

        foreach (DB::table('journal_audit')->whereIn('action', self::ACTIONS_AUDITEES)->orderBy('id')->get() as $ligne) {
            $entrees[] = [
                'action' => (string) $ligne->action,
                'societe' => (int) $ligne->societe_id,
                'magasin' => $ligne->magasin_id === null ? null : (int) $ligne->magasin_id,
                'auteur' => $ligne->auteur_id === null ? null : (int) $ligne->auteur_id,
                'cible' => $ligne->cible_type.'#'.$ligne->cible_id,
                'anciennes' => $ligne->anciennes_valeurs === null ? null : json_decode((string) $ligne->anciennes_valeurs, true),
                'nouvelles' => $ligne->nouvelles_valeurs === null ? null : json_decode((string) $ligne->nouvelles_valeurs, true),
            ];
        }

        return $entrees;
    }
}
