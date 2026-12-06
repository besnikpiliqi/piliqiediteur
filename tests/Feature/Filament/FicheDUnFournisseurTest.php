<?php

namespace Tests\Feature\Filament;

use App\Domain\Authorization\PermissionRegistry;
use App\Domain\Contacts\Actions\GererLesFournisseursDeLaSocieteAction;
use App\Domain\Contacts\Models\Fournisseur;
use App\Domain\Facturation\Services\CalculateurLigne;
use App\Domain\Tenancy\Enums\RoleMagasin;
use App\Domain\Tenancy\Models\Magasin;
use App\Domain\Tenancy\Services\TenantContext;
use App\Filament\App\Resources\FactureAchatResource;
use App\Filament\App\Resources\FournisseurResource;
use App\Filament\App\Resources\FournisseurResource\Pages\ListFournisseurs;
use App\Filament\App\Resources\FournisseurResource\Pages\ViewFournisseur;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Livewire\Livewire;
use Tests\TestCase;

/**
 * La liste et la fiche d'un fournisseur dans un magasin (voir
 * FournisseurResource et ViewFournisseur) : l'identité, les coordonnées et
 * les seuls achats et avoirs fournisseur de ce magasin, sans l'auteur, le
 * magasin ni la date de création ou de modification de la fiche : rien n'y
 * dit qu'un autre magasin achète chez le même fournisseur. Un magasin ne
 * l'archive ni ne la restaure jamais.
 *
 * La société « Lyon » a deux magasins, « Lyon 1 » et « Lyon 2 » ; la société
 * « Marseille » en a un.
 */
class FicheDUnFournisseurTest extends TestCase
{
    use RefreshDatabase;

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

    private function euros(int $centimes): string
    {
        return app(CalculateurLigne::class)->enEuros($centimes);
    }

    /**
     * Un fournisseur créé dans « Lyon 1 », acheté dans « Lyon 1 » (100,00 €
     * HT validé) et dans « Lyon 2 » (20,00 € HT validé, 10,00 € retournés par
     * un avoir émis, et un brouillon de 7,00 € HT).
     *
     * @return array{fournisseur: Fournisseur, deLyon1: string, deLyon2: string, brouillon: string, avoir: string}
     */
    private function unFournisseurAcheteDansLesDeuxMagasins(): array
    {
        $fournisseur = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais']);
        $deLyon1 = $this->achatChez($this->lyon1, $fournisseur, '100.00', '2026-10-01');
        $deLyon2 = $this->achatChez($this->lyon2, $fournisseur, '1.00', '2026-10-02', true, 20);
        $brouillon = $this->achatChez($this->lyon2, $fournisseur, '7.00', '2026-10-03', false);
        $avoir = $this->avoirFournisseurSur($deLyon2, 10);

        return [
            'fournisseur' => $fournisseur,
            'deLyon1' => (string) $deLyon1->numero,
            'deLyon2' => (string) $deLyon2->numero,
            'brouillon' => (string) $brouillon->numero,
            'avoir' => (string) $avoir->numero,
        ];
    }

    /**
     * Dans « Lyon 2 », la fiche montre les achats et les avoirs de « Lyon 2 »
     * et jamais le numéro d'un achat de « Lyon 1 ».
     */
    public function test_la_fiche_ne_montre_que_les_achats_et_les_avoirs_du_magasin(): void
    {
        $lus = $this->unFournisseurAcheteDansLesDeuxMagasins();
        $this->dansLeMagasin($this->lyon2, $this->proprietaireDe($this->lyon2));

        Livewire::test(ViewFournisseur::class, ['record' => $lus['fournisseur']->getRouteKey()])
            ->assertSuccessful()
            ->assertSee('Achats dans ce magasin')
            ->assertSee($lus['deLyon2'])
            ->assertSee($lus['avoir'])
            ->assertSee('Brouillon')
            ->assertDontSee($lus['deLyon1']);
    }

    /**
     * La fiche ne dit ni qui l'a créée ou modifiée, ni dans quel magasin, ni
     * quand : rien n'y laisse deviner qu'un autre magasin achète chez ce
     * fournisseur.
     */
    public function test_la_fiche_ne_montre_ni_l_auteur_ni_le_magasin_ni_les_dates_de_la_fiche(): void
    {
        $proprietaire = $this->proprietaireDe($this->lyon1);
        $societe = $this->lyon1->societe;
        $fiche = app(GererLesFournisseursDeLaSocieteAction::class)->creer($proprietaire, $societe, ['nom' => 'Grossiste de la société', 'pays' => 'FR']);
        $fournisseurDeLyon1 = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Alpha']);
        $this->achatChez($this->lyon1, $fournisseurDeLyon1, '10.00');
        $this->dansLeMagasin($this->lyon2, $this->proprietaireDe($this->lyon2));

        foreach ([$fiche, $fournisseurDeLyon1] as $fournisseur) {
            Livewire::test(ViewFournisseur::class, ['record' => $fournisseur->getRouteKey()])
                ->assertSuccessful()
                ->assertSee($fournisseur->nom)
                ->assertDontSee('Lyon 1')
                ->assertDontSee($proprietaire->name)
                ->assertDontSee('Créée')
                ->assertDontSee('dernière modification')
                ->assertDontSee('espace de la société');
        }
    }

    /**
     * La fiche écrit le pays par son nom (« France », « Belgique »), jamais
     * par son code à deux lettres.
     */
    public function test_la_fiche_ecrit_le_nom_du_pays(): void
    {
        $francais = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais', 'pays' => 'FR']);
        $belge = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Brasserie belge', 'pays' => 'BE']);
        $this->dansLeMagasin($this->lyon2, $this->proprietaireDe($this->lyon2));

        Livewire::test(ViewFournisseur::class, ['record' => $francais->getRouteKey()])->assertSuccessful()->assertSee('France');
        Livewire::test(ViewFournisseur::class, ['record' => $belge->getRouteKey()])->assertSuccessful()->assertSee('Belgique');
    }

    /**
     * Le total ne compte que l'achat validé et l'avoir émis, au centime ; le
     * brouillon est une ligne grise et une ligne d'information le dit.
     */
    public function test_le_total_ne_compte_que_les_achats_valides_et_les_avoirs_emis(): void
    {
        $lus = $this->unFournisseurAcheteDansLesDeuxMagasins();
        $this->dansLeMagasin($this->lyon2, $this->proprietaireDe($this->lyon2));

        Livewire::test(ViewFournisseur::class, ['record' => $lus['fournisseur']->getRouteKey()])
            ->assertSee('Total des achats validés')
            ->assertSee($this->euros(2000))
            ->assertSee($this->euros(2400))
            ->assertSee('Les brouillons ne comptent pas dans le total.')
            ->assertSee('Total des avoirs émis')
            ->assertSee($this->euros(1000))
            ->assertSee($this->euros(1200))
            ->assertDontSee($this->euros(2700));
    }

    /**
     * Un fournisseur sans achat ni avoir dans ce magasin le dit, même s'il
     * est acheté dans un autre magasin de la société.
     */
    public function test_sans_achat_ni_avoir_dans_ce_magasin_la_fiche_le_dit(): void
    {
        $fournisseur = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais']);
        $deLyon1 = $this->achatChez($this->lyon1, $fournisseur, '100.00', '2026-10-01');
        $this->dansLeMagasin($this->lyon2, $this->proprietaireDe($this->lyon2));

        Livewire::test(ViewFournisseur::class, ['record' => $fournisseur->getRouteKey()])
            ->assertSee('Aucun achat de ce fournisseur dans ce magasin.')
            ->assertSee('Aucun avoir de ce fournisseur dans ce magasin.')
            ->assertDontSee((string) $deLyon1->numero)
            ->assertDontSee('Total des achats validés');
    }

    /**
     * Un compte qui voit les fournisseurs sans voir les achats ni les avoirs
     * fournisseur n'a pas leurs tableaux.
     */
    public function test_un_compte_qui_ne_voit_pas_les_achats_n_a_pas_leur_tableau(): void
    {
        $lus = $this->unFournisseurAcheteDansLesDeuxMagasins();
        $sansLesAchats = $this->membre($this->lyon2, RoleMagasin::Observateur, [PermissionRegistry::FOURNISSEUR_VIEW]);
        $avecLesAchats = $this->membre($this->lyon2, RoleMagasin::Observateur, [PermissionRegistry::FOURNISSEUR_VIEW, PermissionRegistry::FACTURE_ACHAT_VIEW]);

        $this->dansLeMagasin($this->lyon2, $sansLesAchats);
        Livewire::test(ViewFournisseur::class, ['record' => $lus['fournisseur']->getRouteKey()])
            ->assertSuccessful()
            ->assertSee('Grossiste Lyonnais')
            ->assertDontSee('Achats dans ce magasin')
            ->assertDontSee('Avoirs fournisseur dans ce magasin')
            ->assertDontSee($lus['deLyon2']);

        $this->dansLeMagasin($this->lyon2, $avecLesAchats);
        Livewire::test(ViewFournisseur::class, ['record' => $lus['fournisseur']->getRouteKey()])
            ->assertSee('Achats dans ce magasin')
            ->assertSee($lus['deLyon2'])
            ->assertDontSee('Avoirs fournisseur dans ce magasin');
    }

    /**
     * Le numéro d'un achat mène à sa fiche pour qui peut la voir.
     */
    public function test_le_numero_d_un_achat_mene_a_sa_fiche_pour_qui_peut_la_voir(): void
    {
        $fournisseur = $this->fournisseurCreeDans($this->lyon2, ['nom' => 'Grossiste Bêta']);
        $achat = $this->achatChez($this->lyon2, $fournisseur, '10.00');
        $this->dansLeMagasin($this->lyon2, $this->responsable($this->lyon2));

        Livewire::test(ViewFournisseur::class, ['record' => $fournisseur->getRouteKey()])
            ->assertSeeHtml('href="'.FactureAchatResource::getUrl('view', ['record' => $achat], panel: 'app', tenant: $this->lyon2).'"');
    }

    /**
     * La fiche d'une autre société répond 404, comme un identifiant qui
     * n'existe pas ; celle de sa société s'ouvre depuis chacun de ses
     * magasins.
     */
    public function test_la_fiche_d_un_fournisseur_d_une_autre_societe_repond_404(): void
    {
        $fournisseur = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais']);

        $this->actingAs($this->responsable($this->lyon2))
            ->get(FournisseurResource::getUrl('view', ['record' => $fournisseur], panel: 'app', tenant: $this->lyon2))
            ->assertSuccessful()
            ->assertSee('Grossiste Lyonnais');
        $this->flushSession();

        $this->actingAs($this->responsable($this->marseille))
            ->get(FournisseurResource::getUrl('view', ['record' => $fournisseur], panel: 'app', tenant: $this->marseille))
            ->assertNotFound();
    }

    /**
     * Un fournisseur archivé par la société n'est plus proposé dans un
     * magasin : sa fiche n'y est plus lue.
     */
    public function test_la_fiche_d_un_fournisseur_archive_n_est_plus_lue_dans_un_magasin(): void
    {
        $fournisseur = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste fermé']);
        $this->archiverLeFournisseurDeLaSociete($fournisseur);

        $this->actingAs($this->responsable($this->lyon2))
            ->get(FournisseurResource::getUrl('view', ['record' => $fournisseur], panel: 'app', tenant: $this->lyon2))
            ->assertNotFound();
    }

    /**
     * Qui peut modifier la fiche voit « Modifier » ; personne n'y voit
     * « Archiver » ni « Supprimer » : seule la société archive.
     */
    public function test_modifier_depuis_la_fiche_selon_les_droits_et_jamais_archiver(): void
    {
        $fournisseur = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais']);
        $observateur = $this->membre($this->lyon2, RoleMagasin::Observateur, [PermissionRegistry::FOURNISSEUR_VIEW]);
        $responsable = $this->responsable($this->lyon2);

        $this->dansLeMagasin($this->lyon2, $responsable);
        Livewire::test(ViewFournisseur::class, ['record' => $fournisseur->getRouteKey()])
            ->assertActionVisible('edit')
            ->assertActionDoesNotExist('archiver')
            ->assertActionDoesNotExist('delete');

        $this->dansLeMagasin($this->lyon2, $observateur);
        Livewire::test(ViewFournisseur::class, ['record' => $fournisseur->getRouteKey()])
            ->assertActionHidden('edit')
            ->assertActionDoesNotExist('archiver');
    }

    /**
     * « Dernier achat ici » ne lit que le magasin : « – » pour un
     * fournisseur acheté seulement dans « Lyon 1 » ou dont l'achat de « Lyon
     * 2 » est un brouillon, le jour de la facture pour un achat validé de
     * « Lyon 2 ».
     */
    public function test_la_colonne_dernier_achat_ici_ne_lit_que_le_magasin(): void
    {
        $ailleurs = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Acheté ailleurs']);
        $ici = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Acheté ici']);
        $brouillon = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Brouillon ici']);
        $this->achatChez($this->lyon1, $ailleurs, '10.00', '2026-10-01');
        $this->achatChez($this->lyon2, $ici, '10.00', '2026-09-20');
        $this->achatChez($this->lyon2, $ici, '10.00', '2026-10-02');
        $this->achatChez($this->lyon1, $ici, '10.00', '2026-10-08');
        $this->achatChez($this->lyon2, $brouillon, '10.00', '2026-10-05', false);
        $this->dansLeMagasin($this->lyon2, $this->proprietaireDe($this->lyon2));

        Livewire::test(ListFournisseurs::class)
            ->assertCanSeeTableRecords([$ailleurs, $ici, $brouillon])
            ->assertTableColumnStateSet('dernier_achat', null, $ailleurs)
            ->assertTableColumnStateSet('dernier_achat', '02/10/2026', $ici)
            ->assertTableColumnStateSet('dernier_achat', null, $brouillon);
    }

    /**
     * La ligne d'un fournisseur mène à sa fiche ; la liste n'a ni archivage
     * ni filtre des archivés.
     */
    public function test_la_ligne_mene_a_la_fiche_et_la_liste_n_archive_rien(): void
    {
        $fournisseur = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais']);
        $this->dansLeMagasin($this->lyon2, $this->responsable($this->lyon2));

        $page = Livewire::test(ListFournisseurs::class)
            ->assertTableActionExists('view')
            ->assertTableActionExists('edit')
            ->assertTableActionDoesNotExist('delete')
            ->assertTableActionDoesNotExist('restore');

        $this->assertSame(FournisseurResource::getUrl('view', ['record' => $fournisseur], panel: 'app', tenant: $this->lyon2), $page->instance()->getTable()->getRecordUrl($fournisseur));
    }
}
