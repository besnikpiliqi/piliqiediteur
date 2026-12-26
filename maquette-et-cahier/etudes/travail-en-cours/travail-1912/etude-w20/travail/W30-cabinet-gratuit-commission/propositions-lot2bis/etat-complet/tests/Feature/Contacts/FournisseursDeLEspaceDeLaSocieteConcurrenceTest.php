<?php

namespace Tests\Feature\Contacts;

use App\Domain\Authorization\AutorisationsSociete;
use App\Domain\Authorization\PermissionRegistry;
use App\Domain\Cabinets\Support\GardesDesCabinets;
use App\Domain\Contacts\Actions\CreerUneFicheAction;
use App\Domain\Contacts\Actions\GererLesFournisseursDeLaSocieteAction;
use App\Domain\Contacts\Models\Fournisseur;
use App\Domain\Contacts\Support\DoublonDUneFiche;
use App\Domain\Tenancy\Actions\ChangerStatutCompteAction;
use App\Domain\Tenancy\Actions\ModifierAdministrateurAction;
use App\Domain\Tenancy\Enums\StatutCompte;
use App\Domain\Tenancy\Enums\TypeDActivite;
use App\Domain\Tenancy\Models\Magasin;
use App\Domain\Tenancy\Models\Societe;
use App\Domain\Tenancy\Services\TenantContext;
use App\Models\User;
use Illuminate\Auth\Access\AuthorizationException;
use Illuminate\Database\QueryException;
use Illuminate\Foundation\Testing\DatabaseMigrations;
use Illuminate\Process\InvokedProcess;
use Illuminate\Support\Facades\DB;
use LogicException;
use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\Attributes\Group;
use RuntimeException;
use Tests\TestCase;

/**
 * Les gestes de l'espace de la société sur un fournisseur (voir
 * GererLesFournisseursDeLaSocieteAction), chacun dans son processus, sur une
 * vraie base PostgreSQL : l'archivage ne passe qu'une fois, la case retirée
 * pendant un geste le refuse, la suspension de l'auteur, son retrait ou
 * sa case retirée pendant un archivage écrit directement en base le fait
 * refuser par la base (le changement s'exécute dans sa propre transaction,
 * jamais dans une transaction ouverte par le test, où le registre fiscal,
 * qui se verrouille en tête de transaction, lèverait une LogicException), et un
 * SIRET pris dans un magasin ou dans l'espace de la société ne l'est
 * qu'une fois.
 *
 * DatabaseMigrations, pas RefreshDatabase : l'autre processus ne voit que
 * ce que le test a validé.
 */
class FournisseursDeLEspaceDeLaSocieteConcurrenceTest extends TestCase
{
    use DatabaseMigrations;

    /**
     * Le propriétaire archive la fiche, pas encore validé, pendant que
     * l'administrateur coché l'archive dans son processus : le second attend
     * le verrou de la fiche, puis, la première validée, est refusé parce que
     * la fiche est déjà archivée ; elle n'est archivée qu'une fois, une seule
     * entrée au journal d'audit.
     */
    #[Group('concurrence')]
    public function test_deux_archivages_simultanes_n_archivent_la_fiche_qu_une_fois(): void
    {
        $magasin = $this->ouvrirUneSociete(['nom' => 'Ma Boutique']);
        $societe = $magasin->societe;
        $administrateur = $this->administrateur($magasin, null, [AutorisationsSociete::FOURNISSEURS_GERER]);
        $fiche = $this->fournisseurCreeDans($magasin, ['nom' => 'Grossiste Lyonnais']);
        $societeId = $societe->id;
        $administrateurId = $administrateur->id;
        $ficheId = $fiche->id;

        DB::beginTransaction();
        $this->archiverLeFournisseurDeLaSociete($fiche);

        $concurrente = $this->demarrerUnProcessusConcurrent(static function () use ($societeId, $administrateurId, $ficheId): void {
            $contexte = app(TenantContext::class);
            $societe = Societe::query()->findOrFail($societeId);
            $administrateur = $contexte->runAsSociete($societe, fn (): User => User::query()->findOrFail($administrateurId));
            $fiche = $contexte->runAsSociete($societe, fn (): Fournisseur => Fournisseur::withTrashed()->findOrFail($ficheId));

            try {
                app(GererLesFournisseursDeLaSocieteAction::class)->archiver($administrateur, $societe, $fiche);
            } catch (LogicException $refus) {
                if ($refus->getMessage() !== GererLesFournisseursDeLaSocieteAction::REFUS_DEJA_ARCHIVE) {
                    throw $refus;
                }

                return;
            }

            throw new RuntimeException('Le fournisseur a été archivé deux fois.');
        });
        $this->attendreQueLeProcessusAttendeUnVerrou($concurrente);
        DB::commit();

        $resultat = $this->attendreLeProcessusConcurrent($concurrente);
        $this->assertTrue($resultat->successful(), $resultat->errorOutput());
        $this->assertSame(1, DB::table('journal_audit')->where('action', 'fournisseur_archive')->where('cible_id', $fiche->id)->count());
        $this->assertNotNull(DB::table('fournisseurs')->where('id', $fiche->id)->value('deleted_at'));
    }

    /**
     * Le propriétaire retire la case « Gérer les fournisseurs de la société »
     * à l'administrateur, dans la transaction de son action, pendant que
     * celui-ci archive une fiche dans son processus : l'archivage démarre
     * dès que le retrait a verrouillé la ligne de l'administrateur
     * (JournalDesDroits::modifier(), « for update » sur les comptes touchés
     * et l'auteur), attend le verrou de sa ligne que prend la relecture de
     * son droit (LecteurDesDroits::exigerDansLaSocieteSousVerrou()), puis,
     * le retrait validé et la case retirée, est refusé ; la fiche reste
     * active.
     */
    #[Group('concurrence')]
    public function test_la_case_retiree_pendant_un_archivage_le_fait_refuser(): void
    {
        $magasin = $this->ouvrirUneSociete(['nom' => 'Ma Boutique']);
        $societe = $magasin->societe;
        $proprietaire = $this->proprietaireDe($magasin);
        $administrateur = $this->administrateur($magasin, null, [AutorisationsSociete::FOURNISSEURS_GERER]);
        $fiche = $this->fournisseurCreeDans($magasin, ['nom' => 'Grossiste Lyonnais']);
        $societeId = $societe->id;
        $administrateurId = $administrateur->id;
        $ficheId = $fiche->id;

        $concurrente = null;
        $this->concurrencerDesQueLaLigneEstVerrouillee('users', 'for update', static function () use ($societeId, $administrateurId, $ficheId): void {
            $contexte = app(TenantContext::class);
            $societe = Societe::query()->findOrFail($societeId);
            $administrateur = $contexte->runAsSociete($societe, fn (): User => User::query()->findOrFail($administrateurId));
            $fiche = $contexte->runAsSociete($societe, fn (): Fournisseur => Fournisseur::withTrashed()->findOrFail($ficheId));

            try {
                app(GererLesFournisseursDeLaSocieteAction::class)->archiver($administrateur, $societe, $fiche);
            } catch (AuthorizationException) {
                return;
            }

            throw new RuntimeException('L\'administrateur a archivé une fiche après le retrait de sa case.');
        }, $concurrente);

        app(ModifierAdministrateurAction::class)->modifier($proprietaire, $administrateur, null, PermissionRegistry::modeleDeLAdministrateur(TypeDActivite::Commerce), []);

        $this->assertInstanceOf(InvokedProcess::class, $concurrente);
        $resultat = $this->attendreLeProcessusConcurrent($concurrente);
        $this->assertTrue($resultat->successful(), $resultat->errorOutput());
        $this->assertNull(DB::table('fournisseurs')->where('id', $fiche->id)->value('deleted_at'));
        $this->assertSame(0, DB::table('journal_audit')->where('action', 'fournisseur_archive')->count());
    }

    /**
     * Ce que le propriétaire change aux droits de l'administrateur coché
     * pendant un archivage écrit à son nom.
     *
     * @return array<string, array{string}>
     */
    public static function changementsDesDroitsDeLAdministrateur(): array
    {
        return [
            'la suspension de son compte' => ['suspendre'],
            'son retrait de la société' => ['retirer'],
            'le retrait de sa case « Gérer les fournisseurs de la société »' => ['decocher'],
        ];
    }

    /**
     * Le propriétaire suspend l'administrateur coché, le retire de la
     * société ou lui retire sa case, dans la transaction de son action,
     * pendant qu'une écriture directe archive une fiche à son nom, hors d'un
     * magasin, dans un autre processus : l'écriture démarre dès que le
     * changement a verrouillé la ligne de l'administrateur
     * (JournalDesDroits::modifier(), « for update » sur les comptes touchés
     * et l'auteur) ; la garde de la base prend « for share » sur le compte
     * de l'auteur, attend la fin de ce changement, puis, le changement
     * validé, refuse l'archivage avec son message ; la fiche reste active.
     */
    #[DataProvider('changementsDesDroitsDeLAdministrateur')]
    #[Group('concurrence')]
    public function test_un_changement_des_droits_de_l_auteur_pendant_un_archivage_ecrit_en_base_le_fait_refuser(string $changement): void
    {
        $this->travelTo(self::aParis('2026-10-09 10:00:00'));
        $magasin = $this->ouvrirUneSociete(['nom' => 'Ma Boutique']);
        $proprietaire = $this->proprietaireDe($magasin);
        $administrateur = $this->administrateur($magasin, null, [AutorisationsSociete::FOURNISSEURS_GERER]);
        $fiche = $this->fournisseurCreeDans($magasin, ['nom' => 'Grossiste Lyonnais']);
        $administrateurId = $administrateur->id;
        $ficheId = $fiche->id;

        $concurrente = null;
        $this->concurrencerDesQueLaLigneEstVerrouillee('users', 'for update', static function () use ($administrateurId, $ficheId): void {
            try {
                DB::table('fournisseurs')->where('id', $ficheId)->update(['deleted_at' => now(), 'modifie_par' => $administrateurId, 'modifie_dans_magasin_id' => null]);
            } catch (QueryException $refus) {
                if (! str_contains($refus->getMessage(), GardesDesCabinets::FOURNISSEURS_ARCHIVES_PAR_LA_SOCIETE.' : une fiche de fournisseur ne s\'archive et ne se restaure que dans l\'espace de la société')) {
                    throw $refus;
                }

                return;
            }

            throw new RuntimeException('La base a archivé une fiche au nom d\'un administrateur dont les droits venaient de changer.');
        }, $concurrente);

        if ($changement === 'suspendre') {
            app(ChangerStatutCompteAction::class)->suspendre($proprietaire, $administrateur);
        } elseif ($changement === 'retirer') {
            app(ChangerStatutCompteAction::class)->retirer($proprietaire, $administrateur);
        } else {
            app(ModifierAdministrateurAction::class)->modifier($proprietaire, $administrateur, null, PermissionRegistry::modeleDeLAdministrateur(TypeDActivite::Commerce), []);
        }

        $this->assertInstanceOf(InvokedProcess::class, $concurrente);
        $resultat = $this->attendreLeProcessusConcurrent($concurrente);
        $this->assertTrue($resultat->successful(), $resultat->errorOutput());
        $this->assertNull(DB::table('fournisseurs')->where('id', $ficheId)->value('deleted_at'));
        $this->assertSame(
            ['suspendre' => StatutCompte::Suspendu, 'retirer' => StatutCompte::Retire, 'decocher' => StatutCompte::Actif][$changement],
            $administrateur->refresh()->statut,
        );
        $this->assertFalse($administrateur->aLAutorisationDeSociete(AutorisationsSociete::FOURNISSEURS_GERER));
    }

    /**
     * Le même SIRET saisi en même temps par le propriétaire depuis l'espace
     * de la société (pas encore validé) et depuis un magasin (dans son
     * processus) n'est accepté qu'une fois : le second attend, puis est
     * refusé avec le message du doublon, jamais par l'erreur de la base. Il
     * ne reste qu'une fiche, lisible des deux magasins.
     */
    #[Group('concurrence')]
    public function test_le_meme_siret_saisi_depuis_l_espace_et_depuis_un_magasin_n_est_accepte_qu_une_fois(): void
    {
        $lyon1 = $this->ouvrirUneSociete(['nom' => 'Lyon 1']);
        $lyon2 = $this->ouvrirUnAutreMagasin($lyon1, ['nom' => 'Lyon 2']);
        $proprietaire = $this->proprietaireDe($lyon1);
        $lyon2Id = $lyon2->id;
        app(TenantContext::class)->clear();

        DB::beginTransaction();
        app(GererLesFournisseursDeLaSocieteAction::class)->creer($proprietaire, $lyon1->societe, ['nom' => 'Grossiste de la société', 'siret' => '73282932000074', 'pays' => 'FR']);

        $concurrente = $this->demarrerUnProcessusConcurrent(static function () use ($lyon2Id): void {
            $magasin = Magasin::query()->findOrFail($lyon2Id);
            app(TenantContext::class)->set($magasin);

            try {
                app(CreerUneFicheAction::class)->handle(User::query()->whereKey($magasin->societe->proprietaire()->value('id'))->firstOrFail(), Fournisseur::class, ['nom' => 'Grossiste de Villeurbanne', 'siret' => '73282932000074', 'pays' => 'FR']);
            } catch (LogicException $refus) {
                if ($refus->getMessage() !== DoublonDUneFiche::SIRET_PRIS) {
                    throw $refus;
                }

                return;
            }

            throw new RuntimeException('Le même SIRET a été accepté depuis l\'espace de la société et depuis un magasin.');
        });
        $this->attendreQueLeProcessusAttendeUnVerrou($concurrente);
        DB::commit();

        $resultat = $this->attendreLeProcessusConcurrent($concurrente);
        $this->assertTrue($resultat->successful(), $resultat->errorOutput());

        foreach ([$lyon1, $lyon2] as $magasin) {
            $this->assertSame(['Grossiste de la société'], app(TenantContext::class)->runAs($magasin, fn (): array => Fournisseur::query()->where('siret', '73282932000074')->pluck('nom')->all()));
        }
    }
}
