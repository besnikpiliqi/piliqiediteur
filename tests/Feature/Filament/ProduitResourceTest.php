<?php

namespace Tests\Feature\Filament;

use App\Domain\Achats\Actions\CreerFactureAchatAction;
use App\Domain\Achats\Actions\ModifierFactureAchatAction;
use App\Domain\Achats\Actions\ValiderFactureAchatAction;
use App\Domain\Achats\Enums\SourceFactureAchat;
use App\Domain\CaisseSecurisee\Enums\CodeEvenement;
use App\Domain\CaisseSecurisee\Models\EnregistrementFiscal;
use App\Domain\CaisseSecurisee\Services\RegistreFiscal;
use App\Domain\Catalogue\Models\Produit;
use App\Domain\Contacts\Models\Client;
use App\Domain\Contacts\Models\Fournisseur;
use App\Domain\Facturation\Models\Facture;
use App\Domain\Stock\Models\InventaireOuverture;
use App\Domain\Tenancy\Enums\RegimeTva;
use App\Domain\Tenancy\Enums\RoleMagasin;
use App\Domain\Tenancy\Services\TenantContext;
use App\Filament\App\Livewire\SelecteurDeProduits;
use App\Filament\App\Resources\FactureResource\Pages\CreateFacture;
use App\Filament\App\Resources\InventaireOuvertureResource\Pages\CreateInventaireOuverture;
use App\Filament\App\Resources\ProduitResource;
use App\Filament\App\Resources\ProduitResource\Pages\EditProduit;
use App\Filament\App\Resources\ProduitResource\Pages\ListProduits;
use App\Models\User;
use Filament\Facades\Filament;
use Filament\Tables\Filters\SelectFilter;
use Illuminate\Database\Events\QueryExecuted;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Illuminate\Support\Facades\DB;
use Livewire\Livewire;
use PHPUnit\Framework\Attributes\DataProvider;
use Tests\TestCase;

/**
 * Le prix de vente d'un produit se saisit et s'enregistre en TTC (voir
 * ProduitResource::prixVenteTtcSchema()) : c'est le prix affiché au client,
 * et c'est lui qu'une ligne de vente reprend. Le HT n'en est que la
 * conversion au centime, affichée sans être enregistrée (voir
 * ProduitResource::detailPrixDeVente()).
 */
class ProduitResourceTest extends TestCase
{
    use RefreshDatabase;

    private const MESSAGE_REFERENCE_PRISE = 'Cette référence est déjà celle d\'un autre produit, peut-être archivé : affichez les produits archivés pour le restaurer.';

    /**
     * Le responsable de test d'un nouveau magasin, connecté : il vend, ce
     * que le propriétaire ne fait jamais.
     */
    private function connecterLeResponsable(): void
    {
        $magasin = $this->ouvrirUneSociete(['nom' => 'Ma Boutique']);
        $this->actingAs($this->responsableDeTest($magasin));
        Filament::setTenant($magasin);
    }

    private function connecterProprietaire(): void
    {
        $proprietaire = User::factory()->create();
        $magasin = $this->ouvrirUneSociete(['nom' => 'Ma Boutique'], $proprietaire);
        $this->actingAs($proprietaire);
        Filament::setTenant($magasin);
    }

    /**
     * Le produit naît de la validation de sa facture d'achat, avec le prix
     * de vente TTC saisi sur sa ligne.
     */
    public function test_le_prix_de_vente_ttc_saisi_est_enregistre_tel_quel_et_son_ht_seulement_affiche(): void
    {
        $this->connecterProprietaire();

        app(ValiderFactureAchatAction::class)->handle(self::auteur(), app(CreerFactureAchatAction::class)->handle(self::auteur(), Fournisseur::factory()->create(), [
            ['produit' => ['nom' => 'Ecran Iphone 18 Pro', 'prix_vente_ttc' => 40, 'taux_tva' => 20], 'quantite' => 1, 'prix_unitaire_ht' => 25],
        ], ['date_facture' => '2026-01-15']));

        $produit = Produit::query()->where('nom', 'Ecran Iphone 18 Pro')->firstOrFail();

        $this->assertSame('40.00', $produit->prix_vente_ttc);
        Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])
            ->assertSee('Soit 33,33 € HT + 6,67 € de TVA');
    }

    public function test_modifier_le_prix_de_vente_ttc_affiche_son_nouveau_ht(): void
    {
        $this->connecterProprietaire();

        $produit = Produit::factory()->create(['prix_vente_ttc' => 120, 'taux_tva' => 20]);

        Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])
            ->assertFormSet(['prix_vente_ttc' => '120.00'])
            ->fillForm(['prix_vente_ttc' => 144])
            ->call('save')
            ->assertHasNoFormErrors();

        $this->assertSame('144.00', $produit->fresh()->prix_vente_ttc);
        Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])
            ->assertSee('Soit 120,00 € HT + 24,00 € de TVA');
    }

    public function test_changer_le_taux_de_tva_garde_le_prix_ttc_et_affiche_son_nouveau_ht(): void
    {
        $this->connecterProprietaire();

        $produit = Produit::factory()->create(['prix_vente_ttc' => 12, 'taux_tva' => 20]);

        $produit->update(['taux_tva' => 5.5]);

        $this->assertSame('12.00', $produit->fresh()->prix_vente_ttc);
        Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])
            ->assertSee('Soit 11,37 € HT + 0,63 € de TVA');
    }

    /**
     * Le taux de TVA a un impact sur la conformité : sans clé de signature,
     * son changement ne peut pas s'inscrire au journal des événements,
     * donc ne s'enregistre pas, et l'écran dit pourquoi.
     */
    public function test_sans_cle_de_signature_le_taux_de_tva_ne_change_pas_et_l_ecran_dit_pourquoi(): void
    {
        $this->connecterProprietaire();
        $produit = Produit::factory()->create(['prix_vente_ttc' => 12, 'taux_tva' => 20]);
        config(['caisse_securisee.cle_privee' => null]);
        $this->app->forgetInstance(RegistreFiscal::class);

        Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])
            ->fillForm(['taux_tva' => 5.5])
            ->call('save')
            ->assertNotified('Caisse sécurisée non configurée : la clé privée de signature (CAISSE_SECURISEE_CLE_PRIVEE) est absente.');

        $this->assertSame('20.00', $produit->fresh()->taux_tva);
    }

    /**
     * Reproduit exactement la capture d'écran du magasin : un produit à
     * 40 € TTC choisi sur une ligne de facture, quantité 2, affichait
     * "Total TTC 79,99 €". Le total doit être 80,00 €, à l'écran comme une
     * fois la facture enregistrée.
     */
    public function test_un_produit_a_40_euros_ttc_vendu_par_2_totalise_80_euros_a_lecran_et_en_base(): void
    {
        $this->connecterLeResponsable();

        $produit = Produit::factory()->create(['nom' => 'Ecran Iphone 18 Pro', 'prix_vente_ttc' => 40, 'taux_tva' => 20, 'suivi_stock' => false]);
        $client = Client::factory()->create();

        $component = Livewire::test(CreateFacture::class)
            ->fillForm(['client_id' => $client->id]);

        $component->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 1]]);
        $cle = array_key_first($component->get('data.lignes'));
        $component
            ->set("data.lignes.{$cle}.quantite", '2')
            ->assertSet("data.lignes.{$cle}.prix_unitaire_ttc", '40.00')
            ->assertSet("data.lignes.{$cle}.prix_unitaire_ht", '33.33')
            ->assertSee('80,00 €')
            ->assertDontSee('79,99 €')
            ->call('create')
            ->assertHasNoFormErrors();

        $facture = Facture::query()->where('client_id', $client->id)->latest('id')->firstOrFail();
        $ligne = $facture->lignes->firstOrFail();

        $this->assertSame('80.00', $ligne->montant_ttc);
        $this->assertSame('40.00', $ligne->prix_unitaire_ttc);
        $this->assertSame('33.333333', $ligne->prix_unitaire_ht);
        $this->assertSame('80.00', $facture->total_ttc);
        $this->assertSame('66.67', $facture->total_ht);
        $this->assertSame('13.33', $facture->total_tva);
    }

    public function test_le_cmup_est_enregistre_au_dix_millieme(): void
    {
        $this->connecterProprietaire();

        $produit = Produit::factory()->create(['cmup_ht' => 8.33335]);

        $this->assertEquals(8.3334, DB::table('produits')->where('id', $produit->id)->value('cmup_ht'));
    }

    /**
     * Le fournisseur et le coût moyen d'un produit ne se modifient pas dans
     * « Produits » : seuls les achats, les retours et les inventaires les
     * font évoluer. Le coût s'affiche sans se saisir, et une requête forgée
     * qui envoie un autre coût ou un autre fournisseur ne change rien.
     */
    public function test_le_fournisseur_et_le_cout_ne_se_modifient_pas_dans_produits(): void
    {
        $this->connecterProprietaire();
        $fournisseur = Fournisseur::factory()->create(['nom' => 'Grossiste du Sud']);
        $autreFournisseur = Fournisseur::factory()->create(['nom' => 'Grossiste du Nord']);
        $produit = Produit::factory()->create(['cmup_ht' => 6.8]);
        $produit->rattacherAuFournisseur($fournisseur->id);

        Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])
            ->assertFormFieldIsDisabled('cmup_ht')
            ->assertFormSet(['cmup_ht' => '6.80'])
            ->assertSee('Grossiste du Sud')
            ->set('data.cmup_ht', '1.00')
            ->set('data.fournisseur_id', $autreFournisseur->id)
            ->call('save')
            ->assertHasNoFormErrors();

        $this->assertSame(['6.8000', $fournisseur->id], [$produit->fresh()->cmup_ht, $produit->fresh()->fournisseur_id]);
    }

    /**
     * Un fournisseur est de la société, mais le filtre de « Lyon 2 » ne
     * propose que ceux des produits de « Lyon 2 », archivés compris : un
     * fournisseur dont « Lyon 2 » n'a aucun produit (celui de « Lyon 1 »
     * ou sans produit) et un fournisseur d'une autre société n'y sont
     * jamais.
     */
    public function test_le_filtre_du_fournisseur_ne_propose_que_les_fournisseurs_des_produits_du_magasin(): void
    {
        $lyon1 = $this->ouvrirUneSociete(['nom' => 'Lyon 1']);
        $lyon2 = $this->ouvrirUnAutreMagasin($lyon1, ['nom' => 'Lyon 2']);
        $marseille = $this->ouvrirUneSociete(['nom' => 'Marseille']);
        $actif = $this->fournisseurCreeDans($lyon1, ['nom' => 'Grossiste du Sud']);
        $archive = app(TenantContext::class)->runAs($lyon1, fn (): Fournisseur => Fournisseur::factory()->trashed()->create(['nom' => 'Grossiste fermé']));
        $deLyon1Seulement = $this->fournisseurCreeDans($lyon1, ['nom' => 'Grossiste de Lyon 1']);
        $this->fournisseurCreeDans($lyon1, ['nom' => 'Grossiste sans produit']);
        $deMarseille = $this->fournisseurCreeDans($marseille, ['nom' => 'Grossiste Marseillais']);
        app(TenantContext::class)->runAs($lyon2, function () use ($actif, $archive): void {
            Produit::factory()->create()->rattacherAuFournisseur($actif->id);
            Produit::factory()->create()->rattacherAuFournisseur($archive->id);
            Produit::factory()->create();
        });
        app(TenantContext::class)->runAs($lyon1, fn () => Produit::factory()->create()->rattacherAuFournisseur($deLyon1Seulement->id));
        $this->dansLeMagasin($lyon2, $this->proprietaireDe($lyon2));

        $filtre = Livewire::test(ListProduits::class)->instance()->getTable()->getFilter('fournisseur_id');

        $this->assertInstanceOf(SelectFilter::class, $filtre);
        $this->assertSame(['Grossiste du Sud', 'Grossiste fermé'], $filtre->getRelationshipQuery()->pluck('fournisseurs.nom')->all());
        $this->assertNotContains($deMarseille->nom, $filtre->getRelationshipQuery()->pluck('fournisseurs.nom')->all());
    }

    /**
     * Un produit reçu sur une facture d'achat affiche le fournisseur chez
     * qui il vient d'être acheté ; un produit jamais acheté n'en a pas, ni
     * un produit que la correction de sa seule facture d'achat validée a
     * retiré.
     */
    public function test_la_fiche_produit_affiche_le_fournisseur_de_sa_facture_dachat(): void
    {
        $this->connecterProprietaire();
        $fournisseur = Fournisseur::factory()->create(['nom' => 'Grossiste du Sud']);
        $factureAchat = app(CreerFactureAchatAction::class)->handle(self::auteur(), $fournisseur, [
            ['produit' => ['nom' => 'Câble USB-C', 'prix_vente_ttc' => 10, 'taux_tva' => 20], 'quantite' => 3, 'prix_unitaire_ht' => 0.47],
        ], ['date_facture' => '2026-01-15']);
        app(ValiderFactureAchatAction::class)->handle(self::auteur(), $factureAchat);
        $cable = Produit::query()->sole();

        Livewire::test(EditProduit::class, ['record' => $cable->getRouteKey()])
            ->assertFormSet(['cmup_ht' => '0.47'])
            ->assertSee('Grossiste du Sud')
            ->assertSee('Celui de sa dernière facture d\'achat validée, saisie à la main ou reçue automatiquement.');
        Livewire::test(EditProduit::class, ['record' => Produit::factory()->create()->getRouteKey()])
            ->assertSee('Aucun achat validé');

        app(ModifierFactureAchatAction::class)->handle(self::auteur(), $factureAchat, $fournisseur, [
            ['produit_id' => Produit::factory()->create(['taux_tva' => 20])->id, 'quantite' => 1, 'prix_unitaire_ht' => 2],
        ]);

        Livewire::test(EditProduit::class, ['record' => $cable->getRouteKey()])
            ->assertSee('Aucun achat validé')
            ->assertDontSee('Grossiste du Sud');
    }

    /**
     * Ce que le fournisseur dit d'un produit reçu par API (référence, nom,
     * prix d'achat) reste affiché mais figé ; le magasin garde la main sur
     * son prix de vente.
     */
    public function test_un_produit_recu_par_api_garde_ce_que_son_fournisseur_en_dit(): void
    {
        $this->connecterProprietaire();
        $produit = Produit::factory()->create(['nom' => 'Ecran', 'prix_vente_ttc' => 100, 'taux_tva' => 20, 'suivi_stock' => false]);
        app(CreerFactureAchatAction::class)->handle(self::auteur(), Fournisseur::factory()->create(), [['produit_id' => $produit->id, 'quantite' => 1]], ['source' => SourceFactureAchat::Api]);

        $component = Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()]);

        foreach (['reference', 'nom', 'code_barres', 'cmup_ht'] as $champ) {
            $component->assertFormFieldIsDisabled($champ);
        }

        $component
            ->assertFormFieldIsEnabled('prix_vente_ttc')
            ->fillForm(['prix_vente_ttc' => 110])
            ->call('save')
            ->assertHasNoFormErrors();

        $this->assertSame(['Ecran', '110.00'], [$produit->fresh()->nom, $produit->fresh()->prix_vente_ttc]);
    }

    public function test_un_produit_saisi_a_la_main_reste_entierement_modifiable(): void
    {
        $this->connecterProprietaire();
        $produit = Produit::factory()->create(['nom' => 'Ecran']);
        app(CreerFactureAchatAction::class)->handle(self::auteur(), Fournisseur::factory()->create(), [['produit_id' => $produit->id, 'quantite' => 1]], ['date_facture' => '2026-01-15']);

        Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])
            ->assertFormFieldIsEnabled('nom')
            ->fillForm(['nom' => 'Écran OLED'])
            ->call('save')
            ->assertHasNoFormErrors();

        $this->assertSame('Écran OLED', $produit->fresh()->nom);
    }

    public function test_une_reference_deja_prise_est_refusee(): void
    {
        $this->connecterProprietaire();
        Produit::factory()->create(['reference' => 'ECR-1']);
        $autre = Produit::factory()->create(['reference' => 'ECR-2', 'nom' => 'Autre écran']);

        Livewire::test(EditProduit::class, ['record' => $autre->getRouteKey()])
            ->fillForm(['reference' => 'ECR-1'])
            ->call('save')
            ->assertHasFormErrors(['reference' => fn (array $reglesEnEchec, array $messages): bool => $messages === [self::MESSAGE_REFERENCE_PRISE]]);

        $this->assertSame('ECR-2', $autre->fresh()->reference);
    }

    /**
     * « ABC » et « abc » sont la même référence (voir
     * Produit::normaliserReference()) : la saisie est refusée comme un
     * doublon, au lieu d'échouer sur l'index.
     */
    public function test_une_reference_deja_prise_sous_une_autre_casse_est_refusee(): void
    {
        $this->connecterProprietaire();
        Produit::factory()->create(['reference' => 'ABC']);
        $autre = Produit::factory()->create(['reference' => 'XYZ-1', 'nom' => 'Autre écran']);

        Livewire::test(EditProduit::class, ['record' => $autre->getRouteKey()])
            ->fillForm(['reference' => 'abc'])
            ->call('save')
            ->assertHasFormErrors(['reference' => fn (array $reglesEnEchec, array $messages): bool => $messages === [self::MESSAGE_REFERENCE_PRISE]]);

        $this->assertSame(['ABC', 'XYZ-1'], Produit::query()->orderBy('reference')->pluck('reference')->all());
    }

    /**
     * Un autre membre du magasin enregistre « ABC » juste après la
     * validation du formulaire (simulé par un enregistrement direct en
     * base, dès la fin de la requête de validation) : le refus du modèle
     * s'affiche et la saisie reste à l'écran, jamais une page d'erreur.
     */
    public function test_une_reference_prise_juste_apres_la_validation_du_formulaire_est_refusee_par_une_notification(): void
    {
        $this->connecterProprietaire();
        $autre = Produit::factory()->create(['reference' => 'XYZ-1', 'nom' => 'Autre écran']);
        $magasinId = app(TenantContext::class)->id();
        $societeId = app(TenantContext::class)->societe()->getKey();
        $autreMembreAEnregistre = false;
        DB::listen(static function (QueryExecuted $requete) use (&$autreMembreAEnregistre, $magasinId, $societeId): void {
            if (! $autreMembreAEnregistre && str_starts_with($requete->sql, 'select') && str_contains($requete->sql, 'reference_normalisee')) {
                $autreMembreAEnregistre = true;
                DB::table('produits')->insert(['magasin_id' => $magasinId, 'societe_id' => $societeId, 'reference' => 'ABC', 'reference_normalisee' => 'abc', 'nom' => 'Écran', 'taux_tva' => 20]);
            }
        });

        Livewire::test(EditProduit::class, ['record' => $autre->getRouteKey()])
            ->fillForm(['reference' => 'abc'])
            ->call('save')
            ->assertHasNoFormErrors()
            ->assertNotified('La référence « abc » est déjà celle d\'un autre produit.')
            ->assertFormSet(['reference' => 'abc', 'nom' => 'Autre écran']);

        $this->assertSame(['ABC', 'XYZ-1'], Produit::query()->orderBy('reference')->pluck('reference')->all());
    }

    /**
     * L'unicité ne vaut que dans le magasin : la référence d'un produit
     * d'un autre magasin, sous quelque casse que ce soit, reste libre.
     */
    public function test_une_reference_prise_dans_un_autre_magasin_est_acceptee(): void
    {
        $this->ouvrirUneSociete(['nom' => 'Autre boutique']);
        Produit::factory()->create(['reference' => 'ABC']);
        $this->connecterProprietaire();
        $produit = Produit::factory()->create(['reference' => 'XYZ-1', 'nom' => 'Écran']);

        Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])
            ->fillForm(['reference' => 'abc'])
            ->call('save')
            ->assertHasNoFormErrors();

        $this->assertDatabaseHas('produits', ['reference' => 'abc', 'magasin_id' => app(TenantContext::class)->id()]);
    }

    /**
     * La référence d'un produit archivé reste prise, comme dans l'index
     * unique : le message dit où le retrouver. Il contient « : », que
     * Livewire lirait comme le nom d'une règle : il se compare donc aux
     * messages eux-mêmes.
     */
    public function test_la_reference_d_un_produit_archive_est_refusee_avec_un_message_qui_dit_ou_le_retrouver(): void
    {
        $this->connecterProprietaire();
        Produit::factory()->trashed()->create(['reference' => 'ECR-1']);
        $autre = Produit::factory()->create(['reference' => 'ECR-2', 'nom' => 'Autre écran']);

        Livewire::test(EditProduit::class, ['record' => $autre->getRouteKey()])
            ->fillForm(['reference' => 'ECR-1'])
            ->call('save')
            ->assertHasFormErrors(['reference' => fn (array $reglesEnEchec, array $messages): bool => $messages === [self::MESSAGE_REFERENCE_PRISE]]);

        $this->assertSame('ECR-2', $autre->fresh()->reference);
    }

    /**
     * Le fournisseur d'un produit est celui de son dernier achat validé :
     * il ne se choisit pas sur la fiche, et un fournisseur glissé dans une
     * requête forgée -- ici celui d'une autre société -- est ignoré à la
     * modification.
     */
    public function test_un_fournisseur_force_sur_la_fiche_est_ignore(): void
    {
        $this->ouvrirUneSociete(['nom' => 'Autre boutique']);
        $fournisseurDUneAutreSociete = Fournisseur::factory()->create();
        $this->connecterProprietaire();
        $produit = Produit::factory()->create();

        Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])
            ->set('data.fournisseur_id', $fournisseurDUneAutreSociete->id)
            ->call('save')
            ->assertHasNoFormErrors();

        $this->assertNull($produit->fresh()->fournisseur_id);
    }

    public function test_le_proprietaire_archive_des_produits_en_masse(): void
    {
        $this->connecterProprietaire();
        $produits = Produit::factory()->count(2)->create();

        Livewire::test(ListProduits::class)
            ->callTableBulkAction('archiver', $produits)
            ->assertNotified('Archivés');

        $produits->each(fn (Produit $produit) => $this->assertSoftDeleted($produit));
    }

    /**
     * Sans la permission d'archiver les produits, le vendeur n'a pas le
     * bouton d'archivage en masse, et une requête forgée n'archive rien.
     */
    public function test_un_vendeur_n_archive_pas_de_produits_en_masse(): void
    {
        $magasin = $this->ouvrirUneSociete(['nom' => 'Ma Boutique']);
        $vendeur = $this->membre($magasin, RoleMagasin::Vendeur, null, [
            'name' => 'Paul', 'email' => 'paul@example.test',
        ]);
        $this->actingAs($vendeur);
        Filament::setTenant($magasin);
        $produits = Produit::factory()->count(2)->create();

        Livewire::test(ListProduits::class)
            ->assertTableBulkActionHidden('archiver')
            ->call('mountTableBulkAction', 'archiver', $produits->modelKeys())
            ->call('callMountedTableBulkAction');

        $produits->each(fn (Produit $produit) => $this->assertNotSoftDeleted($produit));
    }

    /**
     * Le taux se saisit librement (B2) : 19,6 %, qui n'est plus en vigueur
     * en métropole, est signalé sous le champ, et le produit s'enregistre
     * quand même (X8).
     */
    public function test_un_taux_inhabituel_est_signale_et_s_enregistre(): void
    {
        $this->connecterProprietaire();
        $produit = Produit::factory()->create(['prix_vente_ttc' => 12, 'taux_tva' => 20]);

        Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])
            ->fillForm(['taux_tva' => '19.6'])
            ->assertSee('Taux inhabituel pour un magasin en métropole (en vigueur : 20 ; 10 ; 5,5 ; 2,1 %) : vérifiez votre saisie.')
            ->call('save')
            ->assertHasNoFormErrors();

        $this->assertSame('19.60', $produit->fresh()->taux_tva);
    }

    /**
     * Un magasin en franchise en base garde le taux de ses produits, mais
     * la fiche rappelle qu'il vend sans TVA, au prix TTC indiqué (B10).
     */
    public function test_la_fiche_d_un_magasin_en_franchise_rappelle_qu_il_vend_sans_tva(): void
    {
        $this->connecterProprietaire();
        $this->reglerLaSociete(Filament::getTenant(), ['regime_tva' => RegimeTva::FranchiseEnBase]);
        $produit = Produit::factory()->create(['taux_tva' => 20]);

        Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])
            ->assertFormSet(['taux_tva' => '20'])
            ->assertSee('Votre société est en franchise en base : vos ventes sont facturées sans TVA (art. 293 B du CGI), au prix TTC indiqué.');
    }

    /**
     * Un taux vidé n'est ni 0 % ni le taux par défaut : à la création d'un
     * produit, sur la ligne d'un inventaire d'ouverture, il est demandé,
     * plutôt que d'échouer sur la base.
     */
    public function test_un_taux_de_tva_vide_est_demande_a_la_creation(): void
    {
        $this->connecterProprietaire();
        $page = Livewire::test(CreateInventaireOuverture::class);
        $cle = array_key_first($page->get('data.lignes'));

        $page
            ->set("data.lignes.{$cle}.produit.nom", 'Écran')
            ->set("data.lignes.{$cle}.produit.prix_vente_ttc", '12')
            ->set("data.lignes.{$cle}.produit.taux_tva", '')
            ->set("data.lignes.{$cle}.quantite", 1)
            ->set("data.lignes.{$cle}.cout_unitaire_ht", '10')
            ->call('create')
            ->assertHasFormErrors(["lignes.{$cle}.produit.taux_tva" => 'required']);

        $this->assertSame(0, InventaireOuverture::query()->count());
        $this->assertSame(0, Produit::query()->count());
    }

    public function test_un_taux_de_tva_vide_est_demande_a_la_modification(): void
    {
        $this->connecterProprietaire();
        $produit = Produit::factory()->create(['prix_vente_ttc' => 12, 'taux_tva' => 20]);

        Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])
            ->fillForm(['taux_tva' => ''])
            ->call('save')
            ->assertHasFormErrors(['taux_tva' => 'required']);

        $this->assertSame('20.00', $produit->fresh()->taux_tva);
    }

    /**
     * La fiche d'un produit montre le PU HT d'un article, le même que sur
     * ses ventes (décision de l'éditeur du 14/11/2026) : son prix TTC moins
     * la TVA d'un article, arrondie une fois au centime. 9,99 € TTC à 20 % :
     * TVA 1,665 €, arrondie à 1,67 €, soit 8,32 € HT, jamais 8,33 € ;
     * 10,00 € : 8,33 € HT + 1,67 € ; 0,99 € : 0,82 € HT + 0,17 € ; 10,00 €
     * à 5,5 % : 9,48 € HT + 0,52 € ; à 10 % : 9,09 € HT + 0,91 €.
     */
    public function test_la_fiche_d_un_produit_montre_le_pu_ht_d_un_article(): void
    {
        $this->connecterProprietaire();
        $produit = Produit::factory()->create(['prix_vente_ttc' => '9.99', 'taux_tva' => 20]);

        $fiche = Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])
            ->assertSee('Soit 8,32 € HT + 1,67 € de TVA')
            ->assertDontSee('8,33 € HT');

        foreach ([['10.00', '20', 'Soit 8,33 € HT + 1,67 € de TVA'], ['0.99', '20', 'Soit 0,82 € HT + 0,17 € de TVA'], ['10.00', '5.5', 'Soit 9,48 € HT + 0,52 € de TVA'], ['10.00', '10', 'Soit 9,09 € HT + 0,91 € de TVA']] as [$prix, $taux, $detail]) {
            $fiche->fillForm(['prix_vente_ttc' => $prix, 'taux_tva' => $taux])->assertSee($detail);
        }
    }

    /**
     * Le détail HT et TVA du prix de vente ne se calcule pas tant que la
     * TVA est vide.
     */
    public function test_le_detail_du_prix_de_vente_attend_le_taux_de_tva(): void
    {
        $this->connecterProprietaire();
        $produit = Produit::factory()->create();

        Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])
            ->fillForm(['prix_vente_ttc' => '12', 'taux_tva' => '20'])
            ->assertSee('Soit 10,00 € HT + 2,00 € de TVA')
            ->fillForm(['taux_tva' => ''])
            ->assertDontSee('€ de TVA');
    }

    /**
     * @return array<string, array{string, string, string}>
     */
    public static function prixHorsLimites(): array
    {
        return [
            'prix de vente négatif' => ['prix_vente_ttc', '-12', 'min'],
            'prix de vente démesuré' => ['prix_vente_ttc', '99999999999', 'max'],
        ];
    }

    /**
     * Le coût d'un nouveau produit se saisit sur la ligne de sa facture
     * d'achat ou de son inventaire d'ouverture (voir
     * InventaireOuvertureResourceTest::test_un_cout_negatif_ou_demesure_est_refuse()).
     */
    #[DataProvider('prixHorsLimites')]
    public function test_un_prix_negatif_ou_demesure_est_refuse(string $champ, string $prix, string $regle): void
    {
        $this->connecterProprietaire();
        $produit = Produit::factory()->create(['prix_vente_ttc' => 12, 'taux_tva' => 20]);

        Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])
            ->fillForm([$champ => $prix])
            ->call('save')
            ->assertHasFormErrors([$champ => $regle]);

        $this->assertSame('12.00', $produit->fresh()->prix_vente_ttc);
    }

    /**
     * Un produit qui ne suit pas son stock n'est ni « En stock » ni
     * « Épuisé », comme dans le widget de la liste -- même s'il gardait une
     * quantité d'avant l'arrêt du suivi.
     */
    public function test_le_statut_du_stock_ne_retient_que_les_produits_suivis(): void
    {
        $this->connecterProprietaire();
        $enStock = Produit::factory()->create(['suivi_stock' => true, 'stock_quantite' => 5]);
        $epuise = Produit::factory()->create(['suivi_stock' => true, 'stock_quantite' => 0]);
        $sansSuiviAZero = Produit::factory()->create(['suivi_stock' => false, 'stock_quantite' => 0]);
        $sansSuiviAvecQuantite = Produit::factory()->create(['suivi_stock' => false, 'stock_quantite' => 3]);

        Livewire::test(ListProduits::class)
            ->filterTable('statut_stock', 'epuise')
            ->assertCanSeeTableRecords([$epuise])
            ->assertCanNotSeeTableRecords([$enStock, $sansSuiviAZero, $sansSuiviAvecQuantite])
            ->filterTable('statut_stock', 'en_stock')
            ->assertCanSeeTableRecords([$enStock])
            ->assertCanNotSeeTableRecords([$epuise, $sansSuiviAZero, $sansSuiviAvecQuantite]);
    }

    /**
     * Le prix de vente de la liste s'écrit comme tout prix unitaire montré
     * en lecture (voir CalculateurLigne::prixUnitaireAffiche()) : 1 234,50 €,
     * comme dans le sélecteur de produits de la caisse, et non dans
     * l'écriture propre aux montants de Filament (espace fine insécable
     * entre les milliers).
     */
    public function test_la_liste_ecrit_le_prix_de_vente_comme_tout_prix_unitaire(): void
    {
        $this->connecterProprietaire();
        Produit::factory()->create(['nom' => 'Vélo', 'prix_vente_ttc' => '1234.50', 'suivi_stock' => false]);

        Livewire::test(ListProduits::class)
            ->assertSee('1 234,50 €')
            ->assertDontSee("1\u{202F}234,50");
    }

    /**
     * Archivé depuis sa page de modification, il quitte la liste.
     */
    public function test_le_proprietaire_archive_un_produit_depuis_sa_fiche(): void
    {
        $this->connecterProprietaire();
        $produit = Produit::factory()->create();

        Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])
            ->callAction('archiver')
            ->assertNotified('Produit archivé')
            ->assertRedirect(ProduitResource::getUrl('index'));

        $this->assertSoftDeleted($produit);
    }

    /**
     * Sa référence reste prise (voir Produit::verifierQueSaReferenceEstLibre()) :
     * un produit archivé se retrouve et se restaure depuis la liste.
     */
    public function test_un_produit_archive_se_retrouve_et_se_restaure_depuis_la_liste(): void
    {
        $this->connecterProprietaire();
        $produit = Produit::factory()->trashed()->create();

        Livewire::test(ListProduits::class)
            ->assertCanNotSeeTableRecords([$produit])
            ->filterTable('trashed', false)
            ->assertCanSeeTableRecords([$produit])
            ->assertTableActionHidden('edit', $produit)
            ->callTableAction('restore', $produit);

        $this->assertNotSoftDeleted($produit);
    }

    /**
     * Sans la permission d'archiver les produits, pas de restauration non
     * plus : ni bouton, ni effet pour une requête forgée.
     */
    public function test_un_vendeur_ne_restaure_pas_un_produit_archive(): void
    {
        $magasin = $this->ouvrirUneSociete(['nom' => 'Ma Boutique']);
        $this->actingAs($this->membre($magasin, RoleMagasin::Vendeur));
        Filament::setTenant($magasin);
        $produit = Produit::factory()->trashed()->create();

        Livewire::test(ListProduits::class)
            ->filterTable('trashed', false)
            ->assertTableActionHidden('restore', $produit)
            ->call('mountTableAction', 'restore', (string) $produit->getKey())
            ->call('callMountedTableAction');

        $this->assertSoftDeleted($produit);
    }

    /**
     * Sa page de modification ne trouve plus un produit archivé (voir
     * ProduitPolicy::update()) : sa ligne n'y mène pas.
     */
    public function test_la_ligne_d_un_produit_archive_ne_mene_a_aucune_page(): void
    {
        $this->connecterProprietaire();
        $produit = Produit::factory()->create();
        $archive = Produit::factory()->trashed()->create();

        $table = Livewire::test(ListProduits::class)
            ->filterTable('trashed', false)
            ->instance()
            ->getTable();

        $this->assertSame(ProduitResource::getUrl('edit', ['record' => $produit]), $table->getRecordUrl($produit));
        $this->assertNull($table->getRecordUrl($archive));
    }

    /**
     * La recherche de produit des devis, des factures et de la caisse, celle
     * du tableau des produits (voir SelecteurDeProduits), ignore la casse et
     * les accents, sur le nom comme sur la référence.
     */
    public function test_la_recherche_de_produit_a_la_vente_ignore_la_casse_et_les_accents(): void
    {
        $this->connecterProprietaire();
        $ecran = Produit::factory()->create(['nom' => 'Écran OLED', 'reference' => 'ECR-1']);
        $protection = Produit::factory()->create(['nom' => 'Protection', 'reference' => 'Écran-verre']);
        $chargeur = Produit::factory()->create(['nom' => 'Chargeur', 'reference' => 'CHG-1']);

        Livewire::test(SelecteurDeProduits::class)
            ->searchTable('ecran')
            ->assertCanSeeTableRecords([$ecran, $protection])
            ->assertCanNotSeeTableRecords([$chargeur]);
    }

    /**
     * La recherche de produit des devis, des factures et de la caisse (voir
     * SelecteurDeProduits) ne propose plus un produit archivé.
     */
    public function test_un_produit_archive_n_est_plus_propose_a_la_vente(): void
    {
        $this->connecterProprietaire();
        $archive = Produit::factory()->trashed()->create(['nom' => 'Chargeur ancien modèle']);

        Livewire::test(SelecteurDeProduits::class)
            ->searchTable('Chargeur')
            ->assertCanNotSeeTableRecords([$archive]);
    }

    /**
     * Une requête forgée qui vend malgré tout un produit archivé reçoit un
     * message, plutôt qu'une page d'erreur, et aucune facture n'est créée.
     */
    public function test_une_ligne_forgee_avec_un_produit_archive_est_refusee_avec_un_message(): void
    {
        $this->connecterLeResponsable();
        $client = Client::factory()->create();
        $produit = Produit::factory()->trashed()->create(['nom' => 'Chargeur ancien modèle', 'prix_vente_ttc' => 24, 'taux_tva' => 20, 'suivi_stock' => false]);

        Livewire::test(CreateFacture::class)
            ->fillForm([
                'client_id' => $client->id,
                'lignes' => [['produit_id' => $produit->id, 'quantite' => 1, 'prix_unitaire_ttc' => 24, 'taux_tva' => 20, 'remise_pourcentage' => 0]],
            ])
            ->call('create')
            ->assertHasNoFormErrors()
            ->assertNotified('Le produit « Chargeur ancien modèle » est archivé : restaurez-le depuis le catalogue, ou retirez-le du document.');

        $this->assertSame(0, Facture::query()->count());
    }

    /**
     * Un produit naît seulement de la validation d'une facture d'achat ou
     * d'un inventaire d'ouverture : la liste des produits n'a plus de
     * bouton « Nouveau », et le dit.
     */
    public function test_la_liste_des_produits_n_a_plus_de_bouton_nouveau(): void
    {
        $this->connecterProprietaire();

        Livewire::test(ListProduits::class)
            ->assertActionDoesNotExist('create')
            ->assertSee('Un produit naît de la validation d\'une facture d\'achat ou d\'un inventaire d\'ouverture');
    }

    /**
     * L'adresse de l'ancienne page de création d'un produit ne mène plus
     * nulle part, même pour le propriétaire.
     */
    public function test_la_page_de_creation_d_un_produit_n_existe_plus(): void
    {
        $proprietaire = User::factory()->create();
        $magasin = $this->ouvrirUneSociete(['nom' => 'Ma Boutique'], $proprietaire);

        $this->actingAs($proprietaire)->get("/app/{$magasin->uuid}/produits/create")->assertNotFound();

        $this->assertSame(0, Produit::query()->count());
    }

    /**
     * Le fournisseur du dernier achat reste celui de la fiche, même archivé
     * depuis : affiché, et gardé à l'enregistrement.
     */
    public function test_la_fiche_produit_garde_son_fournisseur_archive(): void
    {
        $this->connecterProprietaire();
        $fournisseur = Fournisseur::factory()->create(['nom' => 'Grossiste fermé']);
        $produit = Produit::factory()->create(['nom' => 'Écran']);
        $produit->rattacherAuFournisseur($fournisseur->id);
        $this->archiverLeFournisseurDeLaSociete($fournisseur);

        Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])
            ->assertSee('Grossiste fermé')
            ->fillForm(['nom' => 'Écran OLED'])
            ->call('save')
            ->assertHasNoFormErrors();

        $this->assertSame(['Écran OLED', $fournisseur->id], [$produit->fresh()->nom, $produit->fresh()->fournisseur_id]);
        $this->assertSame('Grossiste fermé', $produit->fresh()->fournisseur->nom);
    }

    /**
     * La page d'un produit, ouverte avant qu'une facture d'achat ne
     * corrige son prix de vente, enregistre seulement le nom qu'on y
     * corrige : le prix de la facture d'achat reste.
     */
    public function test_une_page_ouverte_avant_une_correction_par_une_facture_d_achat_ne_l_efface_pas(): void
    {
        $this->connecterProprietaire();
        $produit = Produit::factory()->create(['nom' => 'Coque iPhone 15', 'prix_vente_ttc' => 15, 'taux_tva' => 20]);
        $page = Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()]);

        app(CreerFactureAchatAction::class)->handle(self::auteur(), Fournisseur::factory()->create(), [
            ['produit_id' => $produit->id, 'produit' => ['prix_vente_ttc' => '18'], 'quantite' => 1, 'prix_unitaire_ht' => '5.00'],
        ], ['date_facture' => '2026-01-15']);
        $page->fillForm(['nom' => 'Coque iPhone 15 Pro'])->call('save')->assertHasNoFormErrors();

        $produit->refresh();
        $this->assertSame(['Coque iPhone 15 Pro', '18.00'], [$produit->nom, $produit->prix_vente_ttc]);
    }

    /**
     * La page corrige le prix de vente qu'elle a lu, 15,00 € vers
     * 16,00 € ; une autre personne l'a entre-temps passé à 18,00 €.
     * L'enregistrement est refusé, avec un message qui dit quoi faire, et
     * rien ne s'écrit.
     */
    public function test_une_page_ouverte_refuse_de_reecrire_un_prix_change_depuis_son_ouverture(): void
    {
        $this->connecterProprietaire();
        $produit = Produit::factory()->create(['nom' => 'Coque iPhone 15', 'prix_vente_ttc' => 15, 'taux_tva' => 20]);
        $page = Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()]);

        Produit::query()->findOrFail($produit->id)->update(['prix_vente_ttc' => 18]);
        $page->fillForm(['nom' => 'Coque iPhone 15 Pro', 'prix_vente_ttc' => '16'])
            ->call('save')
            ->assertNotified('Cette fiche a été modifiée par une autre personne depuis que vous l\'avez ouverte : rechargez la page pour repartir de la fiche actuelle, puis refaites votre correction.');

        $produit->refresh();
        $this->assertSame(['Coque iPhone 15', '18.00'], [$produit->nom, $produit->prix_vente_ttc]);
    }

    /**
     * Un taux de TVA corrigé depuis la page s'inscrit au journal des
     * événements, une fois, avec son ancienne et sa nouvelle valeur ; un
     * enregistrement qui ne le change pas n'y inscrit rien.
     */
    public function test_un_taux_corrige_depuis_la_page_s_inscrit_une_fois_au_journal_des_evenements(): void
    {
        $this->connecterProprietaire();
        $produit = Produit::factory()->create(['nom' => 'Livre de recettes', 'reference' => 'LIV-01', 'prix_vente_ttc' => 15, 'taux_tva' => 20]);

        Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])->fillForm(['taux_tva' => '5.5'])->call('save')->assertHasNoFormErrors();
        Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])->fillForm(['nom' => 'Livre de cuisine'])->call('save')->assertHasNoFormErrors();

        $this->assertSame(['5.50', 'Livre de cuisine'], [$produit->fresh()->taux_tva, $produit->fresh()->nom]);
        $this->assertSame([[
            'parametre' => 'taux_tva',
            'produit' => ['id' => $produit->id, 'reference' => 'LIV-01', 'nom' => 'Livre de recettes'],
            'ancienne_valeur' => '20.00',
            'nouvelle_valeur' => '5.50',
        ]], EnregistrementFiscal::query()
            ->where('type', (string) CodeEvenement::ParametreDeConformite->value)
            ->get()
            ->map(fn (EnregistrementFiscal $evenement): array => $evenement->contenuSigne()['donnees']['details'])
            ->filter(fn (array $details): bool => $details['parametre'] === 'taux_tva')
            ->values()
            ->all());
    }

    /**
     * Le registre fiscal, que les ventes attendent, ne se verrouille que
     * pour un changement de taux de TVA, et alors avant l'écriture du
     * produit : une autre correction de la fiche ne fait pas attendre les
     * ventes.
     */
    public function test_seul_un_changement_de_taux_verrouille_le_registre_avant_le_produit(): void
    {
        $this->connecterProprietaire();
        $produit = Produit::factory()->create(['nom' => 'Livre de recettes', 'prix_vente_ttc' => 15, 'taux_tva' => 20]);
        $requetes = [];
        DB::listen(function (QueryExecuted $requete) use (&$requetes): void {
            $requetes[] = $requete->sql;
        });

        Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])->fillForm(['nom' => 'Livre de cuisine'])->call('save')->assertHasNoFormErrors();
        $sansTaux = $requetes;
        $requetes = [];
        Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])->fillForm(['taux_tva' => '5.5'])->call('save')->assertHasNoFormErrors();

        $this->assertSame([], array_values(array_filter($sansTaux, fn (string $sql): bool => str_contains($sql, '"tetes_registre_fiscal"'))));
        $verrouDuRegistre = array_key_first(array_filter($requetes, fn (string $sql): bool => str_contains($sql, '"tetes_registre_fiscal"')));
        $ecritureDuProduit = array_key_first(array_filter($requetes, fn (string $sql): bool => str_starts_with($sql, 'update "produits"')));
        $this->assertNotNull($verrouDuRegistre);
        $this->assertLessThan($ecritureDuProduit, $verrouDuRegistre);
        $this->assertSame(['Livre de cuisine', '5.50'], [$produit->fresh()->nom, $produit->fresh()->taux_tva]);
    }
}
