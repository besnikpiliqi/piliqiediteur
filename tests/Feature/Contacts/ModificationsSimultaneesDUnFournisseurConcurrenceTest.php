<?php

namespace Tests\Feature\Contacts;

use App\Domain\Contacts\Actions\GererLesFournisseursDeLaSocieteAction;
use App\Domain\Contacts\Actions\ModifierUneFicheAction;
use App\Domain\Contacts\Models\Fournisseur;
use App\Domain\Tenancy\Models\Magasin;
use App\Domain\Tenancy\Models\Societe;
use App\Domain\Tenancy\Services\TenantContext;
use App\Domain\Tenancy\Support\FicheLue;
use App\Models\User;
use Illuminate\Foundation\Testing\DatabaseMigrations;
use Illuminate\Support\Facades\DB;
use LogicException;
use PHPUnit\Framework\Attributes\Group;
use RuntimeException;
use Tests\TestCase;

/**
 * La même fiche de fournisseur modifiée en même temps depuis l'espace de la
 * société et depuis l'un de ses magasins (voir
 * GererLesFournisseursDeLaSocieteAction et ModifierUneFicheAction), chacune
 * dans son processus, sur une vraie base PostgreSQL : les deux écrans ont lu
 * la fiche dans le même état ; la première modification validée passe, la
 * seconde, qui attendait le verrou de la fiche, la relit et, si elle porte
 * sur un attribut que la première a changé, est refusée avec un message qui
 * dit de recharger la page, sans rien écrire ; si elle porte sur un autre
 * attribut, elle s'ajoute à la première, qui n'est jamais perdue en silence.
 *
 * DatabaseMigrations, pas RefreshDatabase : l'autre processus ne voit que
 * ce que le test a validé.
 */
class ModificationsSimultaneesDUnFournisseurConcurrenceTest extends TestCase
{
    use DatabaseMigrations;

    /**
     * La société « Lyon » à deux magasins et sa fiche, lue par les deux
     * écrans dans le même état.
     *
     * @return array{lyon1: Magasin, lyon2: Magasin, societe: Societe, proprietaire: User, responsable: User, fiche: Fournisseur, lue: array<string, mixed>}
     */
    private function lyonEtUneFicheLueParLesDeuxEcrans(): array
    {
        $this->travelTo(self::aParis('2026-10-09 10:00:00'));
        $lyon1 = $this->ouvrirUneSociete(['nom' => 'Lyon 1']);
        $lyon2 = $this->ouvrirUnAutreMagasin($lyon1, ['nom' => 'Lyon 2']);
        $societe = $lyon1->societe;
        $fiche = $this->fournisseurCreeDans($lyon1, ['nom' => 'Grossiste Lyonnais', 'telephone' => '0100000000', 'email' => 'ancien@grossiste.test', 'pays' => 'FR']);
        $lue = app(TenantContext::class)->runAsSociete($societe, fn (): array => FicheLue::de(Fournisseur::withTrashed()->findOrFail($fiche->id))->valeurs());
        $responsable = $this->responsable($lyon2);
        app(TenantContext::class)->clear();

        return ['lyon1' => $lyon1, 'lyon2' => $lyon2, 'societe' => $societe, 'proprietaire' => $this->proprietaireDe($lyon1), 'responsable' => $responsable, 'fiche' => $fiche, 'lue' => $lue];
    }

    /**
     * Le propriétaire corrige le téléphone depuis l'espace de la société, pas
     * encore validé, pendant que le responsable de « Lyon 2 », qui a lu la
     * fiche avant, corrige le même téléphone dans son magasin : le second
     * attend, puis, la première validée, est refusé parce que le téléphone a
     * changé depuis sa lecture ; la correction de l'espace reste, une seule
     * entrée au journal d'audit.
     */
    #[Group('concurrence')]
    public function test_une_correction_du_magasin_sur_le_meme_attribut_est_refusee_apres_celle_de_l_espace(): void
    {
        $monde = $this->lyonEtUneFicheLueParLesDeuxEcrans();
        $lyon2Id = $monde['lyon2']->id;
        $responsableId = $monde['responsable']->id;
        $ficheId = $monde['fiche']->id;
        $lue = $monde['lue'];

        DB::beginTransaction();
        app(GererLesFournisseursDeLaSocieteAction::class)->modifier($monde['proprietaire'], $monde['societe'], $monde['fiche'], $lue, ['telephone' => '0200000000']);

        $concurrente = $this->demarrerUnProcessusConcurrent(static function () use ($lyon2Id, $responsableId, $ficheId, $lue): void {
            $contexte = app(TenantContext::class);
            $contexte->set(Magasin::query()->findOrFail($lyon2Id));
            $responsable = User::query()->findOrFail($responsableId);
            $fiche = Fournisseur::query()->findOrFail($ficheId);

            try {
                app(ModifierUneFicheAction::class)->handle($responsable, $fiche, $lue, ['telephone' => '0300000000']);
            } catch (LogicException $refus) {
                if ($refus->getMessage() !== ModifierUneFicheAction::REFUS_PERIMEE) {
                    throw $refus;
                }

                return;
            }

            throw new RuntimeException('Le magasin a écrasé en silence la correction de l\'espace de la société.');
        });
        $this->attendreQueLeProcessusAttendeUnVerrou($concurrente);
        DB::commit();

        $resultat = $this->attendreLeProcessusConcurrent($concurrente);
        $this->assertTrue($resultat->successful(), $resultat->errorOutput());
        $this->assertSame('0200000000', DB::table('fournisseurs')->where('id', $ficheId)->value('telephone'));
        $this->assertNull(DB::table('fournisseurs')->where('id', $ficheId)->value('modifie_dans_magasin_id'));
        $this->assertSame(1, DB::table('journal_audit')->where('action', 'fournisseur_modifie')->where('cible_id', $ficheId)->count());
    }

    /**
     * Le responsable de « Lyon 2 » corrige le téléphone dans son magasin,
     * pas encore validé, pendant que le propriétaire, qui a lu la fiche
     * avant, corrige le même téléphone depuis l'espace de la société : le
     * second attend, puis est refusé parce que le téléphone a changé depuis
     * sa lecture ; la correction du magasin reste, une seule entrée au
     * journal d'audit.
     */
    #[Group('concurrence')]
    public function test_une_correction_de_l_espace_sur_le_meme_attribut_est_refusee_apres_celle_du_magasin(): void
    {
        $monde = $this->lyonEtUneFicheLueParLesDeuxEcrans();
        $societeId = $monde['societe']->id;
        $proprietaireId = $monde['proprietaire']->id;
        $ficheId = $monde['fiche']->id;
        $lyon2Id = $monde['lyon2']->id;
        $lue = $monde['lue'];

        DB::beginTransaction();
        app(TenantContext::class)->runAs($monde['lyon2'], fn () => app(ModifierUneFicheAction::class)->handle($monde['responsable'], Fournisseur::query()->findOrFail($ficheId), $lue, ['telephone' => '0200000000']));
        app(TenantContext::class)->clear();

        $concurrente = $this->demarrerUnProcessusConcurrent(static function () use ($societeId, $proprietaireId, $ficheId, $lue): void {
            $contexte = app(TenantContext::class);
            $societe = Societe::query()->findOrFail($societeId);
            $proprietaire = $contexte->runAsSociete($societe, fn (): User => User::query()->findOrFail($proprietaireId));
            $fiche = $contexte->runAsSociete($societe, fn (): Fournisseur => Fournisseur::withTrashed()->findOrFail($ficheId));

            try {
                app(GererLesFournisseursDeLaSocieteAction::class)->modifier($proprietaire, $societe, $fiche, $lue, ['telephone' => '0300000000']);
            } catch (LogicException $refus) {
                if ($refus->getMessage() !== GererLesFournisseursDeLaSocieteAction::REFUS_PERIMEE) {
                    throw $refus;
                }

                return;
            }

            throw new RuntimeException('L\'espace de la société a écrasé en silence la correction du magasin.');
        });
        $this->attendreQueLeProcessusAttendeUnVerrou($concurrente);
        DB::commit();

        $resultat = $this->attendreLeProcessusConcurrent($concurrente);
        $this->assertTrue($resultat->successful(), $resultat->errorOutput());
        $this->assertSame('0200000000', DB::table('fournisseurs')->where('id', $ficheId)->value('telephone'));
        $this->assertSame($lyon2Id, (int) DB::table('fournisseurs')->where('id', $ficheId)->value('modifie_dans_magasin_id'));
        $this->assertSame(1, DB::table('journal_audit')->where('action', 'fournisseur_modifie')->where('cible_id', $ficheId)->count());
    }

    /**
     * Le propriétaire corrige le téléphone depuis l'espace de la société,
     * pas encore validé, pendant que le responsable de « Lyon 2 » corrige
     * l'adresse e-mail dans son magasin : les deux corrections portent sur
     * des attributs différents, le second attend, puis s'ajoute à la
     * première, qui n'est pas perdue ; deux entrées au journal d'audit, la
     * fiche portant le dernier magasin d'écriture.
     */
    #[Group('concurrence')]
    public function test_deux_corrections_d_attributs_differents_se_cumulent_sans_rien_perdre(): void
    {
        $monde = $this->lyonEtUneFicheLueParLesDeuxEcrans();
        $lyon2Id = $monde['lyon2']->id;
        $responsableId = $monde['responsable']->id;
        $ficheId = $monde['fiche']->id;
        $lue = $monde['lue'];

        DB::beginTransaction();
        app(GererLesFournisseursDeLaSocieteAction::class)->modifier($monde['proprietaire'], $monde['societe'], $monde['fiche'], $lue, ['telephone' => '0200000000']);

        $concurrente = $this->demarrerUnProcessusConcurrent(static function () use ($lyon2Id, $responsableId, $ficheId, $lue): void {
            app(TenantContext::class)->set(Magasin::query()->findOrFail($lyon2Id));
            $responsable = User::query()->findOrFail($responsableId);

            app(ModifierUneFicheAction::class)->handle($responsable, Fournisseur::query()->findOrFail($ficheId), $lue, ['email' => 'nouveau@grossiste.test']);
        });
        $this->attendreQueLeProcessusAttendeUnVerrou($concurrente);
        DB::commit();

        $resultat = $this->attendreLeProcessusConcurrent($concurrente);
        $this->assertTrue($resultat->successful(), $resultat->errorOutput());
        $this->assertSame(['0200000000', 'nouveau@grossiste.test', $lyon2Id], [
            DB::table('fournisseurs')->where('id', $ficheId)->value('telephone'),
            DB::table('fournisseurs')->where('id', $ficheId)->value('email'),
            (int) DB::table('fournisseurs')->where('id', $ficheId)->value('modifie_dans_magasin_id'),
        ]);
        $this->assertSame(2, DB::table('journal_audit')->where('action', 'fournisseur_modifie')->where('cible_id', $ficheId)->count());
    }
}
