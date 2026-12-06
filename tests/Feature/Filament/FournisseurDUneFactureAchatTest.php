<?php

namespace Tests\Feature\Filament;

use App\Domain\Achats\Actions\CreerFactureAchatAction;
use App\Domain\Achats\Models\FactureAchat;
use App\Domain\Catalogue\Models\Produit;
use App\Domain\Contacts\Actions\ArchiverUneFicheAction;
use App\Domain\Contacts\Models\Fournisseur;
use App\Domain\Tenancy\Models\Magasin;
use App\Domain\Tenancy\Services\TenantContext;
use App\Filament\App\Resources\FactureAchatResource\Pages\CreateFactureAchat;
use App\Filament\App\Resources\FactureAchatResource\Pages\EditFactureAchat;
use App\Models\User;
use Filament\Facades\Filament;
use Filament\Forms\Components\Select;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Livewire\Livewire;
use Tests\TestCase;

/**
 * Le fournisseur d'une facture d'achat est un fournisseur de la société :
 * le formulaire d'un magasin propose et accepte celui que la société a créé
 * dans un autre de ses magasins, refuse celui d'une autre société (règle
 * « exists », même forgé), ne propose plus un fournisseur archivé ailleurs
 * mais garde affiché celui d'une facture déjà saisie.
 *
 * La société « Lyon » a deux magasins, « Lyon 1 » et « Lyon 2 », où le
 * propriétaire saisit l'achat ; la société « Marseille » en a un.
 */
class FournisseurDUneFactureAchatTest extends TestCase
{
    use RefreshDatabase;

    private Magasin $lyon1;

    private Magasin $lyon2;

    private Magasin $marseille;

    private User $proprietaire;

    protected function setUp(): void
    {
        parent::setUp();
        $this->travelTo(self::aParis('2026-10-09 10:00:00'));
        $this->proprietaire = User::factory()->create();
        $this->lyon1 = $this->ouvrirUneSociete(['nom' => 'Lyon 1'], $this->proprietaire);
        $this->lyon2 = $this->ouvrirUnAutreMagasin($this->lyon1, ['nom' => 'Lyon 2']);
        $this->marseille = $this->ouvrirUneSociete(['nom' => 'Marseille']);
        $this->saisirDans($this->lyon2);
    }

    /**
     * Le fournisseur créé dans « Lyon 1 » est proposé dans le formulaire de
     * « Lyon 2 », qui l'accepte : la facture d'achat se crée dans « Lyon 2 ».
     */
    public function test_le_fournisseur_d_un_autre_magasin_de_la_societe_est_propose_et_accepte_a_la_creation(): void
    {
        $fournisseur = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais']);
        $deMarseille = $this->fournisseurCreeDans($this->marseille, ['nom' => 'Grossiste Marseillais']);
        $produit = Produit::factory()->create(['cmup_ht' => 20, 'taux_tva' => 20]);

        Livewire::test(CreateFactureAchat::class)
            ->assertFormFieldExists('fournisseur_id', fn (Select $champ): bool => array_keys($champ->getOptions()) === [$fournisseur->id] && ! array_key_exists($deMarseille->id, $champ->getOptions()))
            ->fillForm($this->saisie($fournisseur, $produit))
            ->call('create')
            ->assertHasNoFormErrors();

        $facture = FactureAchat::query()->sole();
        $this->assertSame([$fournisseur->id, $this->lyon2->id], [$facture->fournisseur_id, $facture->magasin_id]);
    }

    /**
     * Le brouillon de « Lyon 2 » passe au fournisseur créé dans « Lyon 1 »
     * à sa modification.
     */
    public function test_le_fournisseur_d_un_autre_magasin_de_la_societe_est_accepte_a_la_modification(): void
    {
        $ancien = Fournisseur::factory()->create(['nom' => 'Grossiste de Villeurbanne']);
        $nouveau = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais']);
        $produit = Produit::factory()->create(['cmup_ht' => 20, 'taux_tva' => 20]);
        $brouillon = app(CreerFactureAchatAction::class)->handle(self::auteur(), $ancien, [['produit_id' => $produit->id, 'quantite' => 5]], ['date_facture' => '2026-10-09']);

        Livewire::test(EditFactureAchat::class, ['record' => $brouillon->getRouteKey()])
            ->fillForm(['fournisseur_id' => $nouveau->id, 'date_facture' => '2026-10-09'])
            ->call('save')
            ->assertHasNoFormErrors();

        $this->assertSame($nouveau->id, $brouillon->fresh()?->fournisseur_id);
    }

    /**
     * Une requête forgée qui envoie le fournisseur de « Marseille » est
     * refusée par la règle « exists », sans rien révéler d'autre, à la
     * création comme à la modification : aucune facture ne s'écrit ni ne
     * change.
     */
    public function test_le_fournisseur_d_une_autre_societe_forge_est_refuse_a_la_creation_et_a_la_modification(): void
    {
        $deMarseille = $this->fournisseurCreeDans($this->marseille, ['nom' => 'Grossiste Marseillais']);
        $local = Fournisseur::factory()->create(['nom' => 'Grossiste de Villeurbanne']);
        $produit = Produit::factory()->create(['cmup_ht' => 20, 'taux_tva' => 20]);

        Livewire::test(CreateFactureAchat::class)
            ->fillForm($this->saisie($deMarseille, $produit))
            ->call('create')
            ->assertHasFormErrors(['fournisseur_id' => 'exists']);

        $this->assertSame(0, FactureAchat::query()->count());

        $brouillon = app(CreerFactureAchatAction::class)->handle(self::auteur(), $local, [['produit_id' => $produit->id, 'quantite' => 5]], ['date_facture' => '2026-10-09']);

        Livewire::test(EditFactureAchat::class, ['record' => $brouillon->getRouteKey()])
            ->fillForm(['fournisseur_id' => $deMarseille->id, 'date_facture' => '2026-10-09'])
            ->call('save')
            ->assertHasFormErrors(['fournisseur_id' => 'exists']);

        $this->assertSame($local->id, $brouillon->fresh()?->fournisseur_id);
    }

    /**
     * Archivé dans « Lyon 1 », le fournisseur n'est plus proposé dans
     * « Lyon 2 » ni accepté à une nouvelle saisie ; la facture d'achat de
     * « Lyon 2 » qui l'a déjà le garde affiché à sa modification.
     */
    public function test_un_fournisseur_archive_dans_un_autre_magasin_n_est_plus_propose_mais_reste_celui_de_sa_facture(): void
    {
        $fournisseur = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste fermé']);
        $autre = Fournisseur::factory()->create(['nom' => 'Grossiste de Villeurbanne']);
        $produit = Produit::factory()->create(['cmup_ht' => 20, 'taux_tva' => 20]);
        $brouillon = app(CreerFactureAchatAction::class)->handle(self::auteur(), $fournisseur, [['produit_id' => $produit->id, 'quantite' => 5]], ['date_facture' => '2026-10-09']);
        $this->saisirDans($this->lyon1);
        app(ArchiverUneFicheAction::class)->archiver($this->proprietaire, Fournisseur::query()->findOrFail($fournisseur->id));
        $this->saisirDans($this->lyon2);

        Livewire::test(CreateFactureAchat::class)
            ->assertFormFieldExists('fournisseur_id', fn (Select $champ): bool => array_keys($champ->getOptions()) === [$autre->id])
            ->fillForm($this->saisie($fournisseur, $produit))
            ->call('create')
            ->assertHasFormErrors(['fournisseur_id' => 'exists']);

        Livewire::test(EditFactureAchat::class, ['record' => $brouillon->getRouteKey()])
            ->assertFormFieldExists('fournisseur_id', fn (Select $champ): bool => $champ->getOptionLabel() === 'Grossiste fermé')
            ->call('save')
            ->assertHasNoFormErrors();

        $this->assertSame(1, FactureAchat::query()->count());
        $this->assertSame($fournisseur->id, $brouillon->fresh()?->fournisseur_id);
    }

    /**
     * Le propriétaire, connecté, saisit dans ce magasin : contexte de
     * l'application et magasin du panneau.
     */
    private function saisirDans(Magasin $magasin): void
    {
        app(TenantContext::class)->set($magasin);
        $this->actingAs($this->proprietaire);
        Filament::setTenant($magasin);
    }

    /**
     * Le formulaire d'une facture d'achat d'une ligne, chez ce fournisseur.
     *
     * @return array<string, mixed>
     */
    private function saisie(Fournisseur $fournisseur, Produit $produit): array
    {
        return [
            'fournisseur_id' => $fournisseur->id,
            'date_facture' => '2026-10-09',
            'lignes' => [
                ['produit_id' => $produit->id, 'description' => $produit->nom, 'quantite' => 5, 'prix_unitaire_ht' => 20, 'taux_tva' => 20, 'remise_pourcentage' => 0],
            ],
        ];
    }
}
