<?php

namespace Tests\Feature\Contacts;

use App\Domain\Contacts\Actions\CreerUneFicheAction;
use App\Domain\Contacts\Actions\ModifierUneFicheAction;
use App\Domain\Contacts\Models\Fournisseur;
use App\Domain\Contacts\Support\DoublonDUneFiche;
use App\Domain\Tenancy\Models\Magasin;
use App\Domain\Tenancy\Services\TenantContext;
use App\Domain\Tenancy\Support\FicheLue;
use App\Models\User;
use Illuminate\Foundation\Testing\DatabaseMigrations;
use Illuminate\Process\InvokedProcess;
use Illuminate\Support\Facades\DB;
use LogicException;
use PHPUnit\Framework\Attributes\Group;
use RuntimeException;
use Tests\TestCase;

/**
 * Un collègue enregistre un fournisseur avec un SIRET pendant qu'une
 * autre personne donne ce même SIRET à un fournisseur existant, chacun
 * dans son processus, sur une vraie base PostgreSQL. La modification et
 * la création relisent toutes deux la ligne du magasin sous un verrou
 * partagé (voir ModifierUneFicheAction et CreerUneFicheAction) : la
 * création passe pendant la modification, déjà validée par son
 * formulaire, et l'index unique (societe_id, siret) arrête la
 * modification au moment d'écrire. Elle est refusée comme par le
 * formulaire, jamais par l'erreur de la base, et la fiche reste telle
 * qu'elle était.
 *
 * DatabaseMigrations, pas RefreshDatabase : l'autre processus ne voit que
 * ce que le test a validé.
 */
class DoublonDUneFicheConcurrenceTest extends TestCase
{
    use DatabaseMigrations;

    #[Group('concurrence')]
    public function test_un_siret_enregistre_par_un_collegue_pendant_une_modification_la_fait_refuser_avec_un_message(): void
    {
        $magasin = $this->ouvrirUneSociete(['nom' => 'Ma Boutique']);
        $responsable = self::responsableDeTest($magasin);
        $fournisseur = Fournisseur::factory()->create(['nom' => 'Grossiste', 'siret' => null]);
        $magasinId = $magasin->id;
        $creation = null;
        $this->concurrencerDesQueLaLigneEstVerrouillee('magasins', 'for share', static function () use ($magasinId): void {
            $magasin = Magasin::query()->findOrFail($magasinId);
            app(TenantContext::class)->set($magasin);
            app(CreerUneFicheAction::class)->handle(User::query()->whereKey($magasin->societe->proprietaire()->value('id'))->firstOrFail(), Fournisseur::class, ['nom' => 'Grossiste du Sud', 'siret' => '73282932000074']);
        }, $creation);

        $this->assertThrows(
            fn () => app(ModifierUneFicheAction::class)->handle($responsable, $fournisseur, FicheLue::de($fournisseur)->valeurs(), ['siret' => '73282932000074']),
            LogicException::class,
            DoublonDUneFiche::SIRET_PRIS,
        );

        $this->assertInstanceOf(InvokedProcess::class, $creation);
        $resultat = $this->attendreLeProcessusConcurrent($creation);
        $this->assertTrue($resultat->successful(), $resultat->errorOutput());
        app(TenantContext::class)->set($magasin);
        $this->assertNull($fournisseur->fresh()->siret);
        $this->assertSame(['Grossiste du Sud'], Fournisseur::query()->where('siret', '73282932000074')->pluck('nom')->all());
    }

    /**
     * Deux magasins de la même société enregistrent en même temps le même
     * SIRET pour un fournisseur : le SIRET est unique dans la société, pas
     * dans le magasin. Le premier, pas encore validé, tient le SIRET ; le
     * second, dans son processus, attend, puis, la première validée, est
     * refusé avec le message du doublon, jamais par l'erreur de la base. Il
     * ne reste qu'une fiche, lisible des deux magasins.
     */
    #[Group('concurrence')]
    public function test_le_meme_siret_enregistre_en_meme_temps_par_deux_magasins_de_la_societe_n_est_accepte_qu_une_fois(): void
    {
        $lyon1 = $this->ouvrirUneSociete(['nom' => 'Lyon 1']);
        $lyon2 = $this->ouvrirUnAutreMagasin($lyon1, ['nom' => 'Lyon 2']);
        $proprietaire = $this->proprietaireDe($lyon1);
        $lyon2Id = $lyon2->id;
        $contexte = app(TenantContext::class);
        $contexte->set($lyon1);

        DB::beginTransaction();
        app(CreerUneFicheAction::class)->handle($proprietaire, Fournisseur::class, ['nom' => 'Grossiste Lyonnais', 'siret' => '73282932000074']);

        $concurrente = $this->demarrerUnProcessusConcurrent(static function () use ($lyon2Id): void {
            $magasin = Magasin::query()->findOrFail($lyon2Id);
            app(TenantContext::class)->set($magasin);

            try {
                app(CreerUneFicheAction::class)->handle(User::query()->whereKey($magasin->societe->proprietaire()->value('id'))->firstOrFail(), Fournisseur::class, ['nom' => 'Grossiste de Villeurbanne', 'siret' => '73282932000074']);
            } catch (LogicException $refus) {
                if ($refus->getMessage() !== DoublonDUneFiche::SIRET_PRIS) {
                    throw $refus;
                }

                return;
            }

            throw new RuntimeException('Le même SIRET a été accepté dans deux magasins de la société.');
        });
        $this->attendreQueLeProcessusAttendeUnVerrou($concurrente);
        DB::commit();

        $resultat = $this->attendreLeProcessusConcurrent($concurrente);
        $this->assertTrue($resultat->successful(), $resultat->errorOutput());

        foreach ([$lyon1, $lyon2] as $magasin) {
            $contexte->set($magasin);
            $this->assertSame(['Grossiste Lyonnais'], Fournisseur::query()->where('siret', '73282932000074')->pluck('nom')->all());
        }
    }
}
