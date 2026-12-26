<?php

namespace Tests\Feature\Filament;

use App\Domain\Achats\Actions\CreerAvoirFournisseurAction;
use App\Domain\Achats\Actions\CreerFactureAchatAction;
use App\Domain\Achats\Actions\EmettreAvoirFournisseurAction;
use App\Domain\Achats\Actions\SupprimerFactureAchatAction;
use App\Domain\Achats\Actions\ValiderFactureAchatAction;
use App\Domain\Achats\Enums\SourceFactureAchat;
use App\Domain\Achats\Enums\StatutFactureAchat;
use App\Domain\Achats\Models\AvoirFournisseur;
use App\Domain\Achats\Models\FactureAchat;
use App\Domain\Achats\Models\LigneAchat;
use App\Domain\Authorization\PermissionRegistry;
use App\Domain\CaisseSecurisee\Enums\CodeEvenement;
use App\Domain\CaisseSecurisee\Models\EnregistrementFiscal;
use App\Domain\Catalogue\Enums\ArrondiDuPrixDeVente;
use App\Domain\Catalogue\Models\Produit;
use App\Domain\Catalogue\Services\BaremePrixDeVente;
use App\Domain\Contacts\Models\Fournisseur;
use App\Domain\Tenancy\Enums\RoleMagasin;
use App\Domain\Tenancy\Enums\TypeDActivite;
use App\Domain\Tenancy\Models\Magasin;
use App\Domain\Tenancy\Services\TenantContext;
use App\Filament\App\Resources\FactureAchatResource;
use App\Filament\App\Resources\FactureAchatResource\Pages\CreateFactureAchat;
use App\Filament\App\Resources\FactureAchatResource\Pages\EditFactureAchat;
use App\Filament\App\Resources\FactureAchatResource\Pages\ListFacturesAchat;
use App\Filament\App\Resources\FactureAchatResource\Pages\ViewFactureAchat;
use App\Filament\App\Resources\ProduitResource\Pages\EditProduit;
use App\Models\User;
use Filament\Actions\CreateAction;
use Filament\Actions\DeleteAction;
use Filament\Facades\Filament;
use Filament\Forms\Components\Select;
use Illuminate\Database\Events\QueryExecuted;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Illuminate\Support\Facades\DB;
use Livewire\Features\SupportTesting\Testable;
use Livewire\Livewire;
use PHPUnit\Framework\Attributes\DataProvider;
use Tests\TestCase;

class FactureAchatResourceTest extends TestCase
{
    use RefreshDatabase;

    /**
     * Même bug que sur FactureResource (voir son test équivalent) : un
     * RepeatableEntry nourri par un state() arbitraire ne doit jamais
     * s'appuyer sur la résolution implicite de Filament pour ses champs
     * imbriqués -- ici pour "Avoirs fournisseur émis".
     */
    public function test_la_facture_dachat_affiche_le_detail_des_avoirs_fournisseur_emis(): void
    {
        $proprietaire = User::factory()->create();
        $magasin = $this->ouvrirUneSociete(['nom' => 'Ma Boutique'], $proprietaire);
        $this->actingAs($proprietaire);
        Filament::setTenant($magasin);

        $fournisseur = Fournisseur::factory()->create();
        $produit = Produit::factory()->create(['taux_tva' => 20, 'suivi_stock' => false]);

        Livewire::test(CreateFactureAchat::class)->fillForm([
            'fournisseur_id' => $fournisseur->id,
            'date_facture' => '2026-01-15',
            'lignes' => [['produit_id' => $produit->id, 'description' => $produit->nom, 'quantite' => 5, 'prix_unitaire_ht' => 20, 'taux_tva' => 20, 'remise_pourcentage' => 0]],
        ])->call('create');

        $factureAchat = FactureAchat::query()->where('fournisseur_id', $fournisseur->id)->latest('id')->firstOrFail();
        $factureAchat = app(ValiderFactureAchatAction::class)->handle(self::auteur(), $factureAchat);

        $ligneAchat = $factureAchat->lignes->firstOrFail();
        $avoir = app(CreerAvoirFournisseurAction::class)->handle(self::auteur(), $factureAchat, [
            ['ligne_achat_id' => $ligneAchat->id, 'quantite' => 5],
        ], 'Marchandise non conforme');
        app(EmettreAvoirFournisseurAction::class)->handle(self::auteur(), $avoir);

        Livewire::test(ViewFactureAchat::class, ['record' => $factureAchat->getRouteKey()])
            ->assertSuccessful()
            ->assertSee('Avoirs fournisseur émis')
            ->assertSee($avoir->fresh()->numero)
            ->assertSee('Marchandise non conforme');
    }

    /**
     * Même raisonnement que le test équivalent sur FactureResource ("avoir"
     * sans aucune ligne) : le Repeater de lignes à retourner est
     * "deletable(true)", un vendeur peut donc les retirer toutes avant de
     * valider. CreerAvoirFournisseurAction refuse alors de créer un avoir
     * sans aucune ligne -- avant la correction, cette LogicException
     * remontait telle quelle jusqu'à une page d'erreur brute.
     */
    public function test_laction_avoir_fournisseur_sans_aucune_ligne_affiche_une_notification(): void
    {
        $proprietaire = User::factory()->create();
        $magasin = $this->ouvrirUneSociete(['nom' => 'Ma Boutique'], $proprietaire);
        $this->actingAs($proprietaire);
        Filament::setTenant($magasin);

        $fournisseur = Fournisseur::factory()->create();
        $produit = Produit::factory()->create(['taux_tva' => 20, 'suivi_stock' => false]);

        Livewire::test(CreateFactureAchat::class)->fillForm([
            'fournisseur_id' => $fournisseur->id,
            'date_facture' => '2026-01-15',
            'lignes' => [['produit_id' => $produit->id, 'description' => $produit->nom, 'quantite' => 2, 'prix_unitaire_ht' => 10, 'taux_tva' => 20, 'remise_pourcentage' => 0]],
        ])->call('create');
        $factureAchat = FactureAchat::query()->where('fournisseur_id', $fournisseur->id)->latest('id')->firstOrFail();
        $factureAchat = app(ValiderFactureAchatAction::class)->handle(self::auteur(), $factureAchat);

        Livewire::test(ListFacturesAchat::class)
            ->callTableAction('avoir_fournisseur', $factureAchat->fresh(), data: ['lignes' => [], 'motif' => 'Oups'])
            ->assertNotified('Un avoir fournisseur doit porter sur au moins une ligne.');

        $this->assertSame(0, AvoirFournisseur::query()->count());
    }

    /**
     * Bug rapporté par un magasin : 0,47 € HT de prix d'achat puis 10 € TTC
     * de prix de vente, et la ligne passait à 8,33 € HT -- le prix de vente
     * était pris pour le TTC de l'achat. Les deux prix se saisissent dans le
     * formulaire de ligne, chacun dans son champ, et aucun ne recalcule
     * l'autre : le brouillon les garde tels quels, et le produit les prend à
     * la validation.
     */
    public function test_le_prix_de_vente_saisi_ne_change_jamais_le_prix_dachat(): void
    {
        $this->connecterLeProprietaire();
        $fournisseur = Fournisseur::factory()->create();

        $component = Livewire::test(CreateFactureAchat::class)
            ->fillForm(['fournisseur_id' => $fournisseur->id, 'date_facture' => '2026-01-15'])
            ->callFormComponentAction('ajouterUnProduitAction', 'ajouterUnProduit', data: [
                'origine' => 'nouveau',
                'reference' => 'CBL-USBC',
                'nom' => 'Câble USB-C',
                'quantite' => 3,
                'prix_unitaire_ht' => '0.47',
                'prix_vente_ttc' => '10',
                'taux_tva' => '20',
            ])
            ->assertHasNoFormComponentActionErrors();

        $ligne = collect($component->get('data.lignes'))->sole();
        $this->assertSame('0.47', $ligne['prix_unitaire_ht']);
        $this->assertSame('10.00', $ligne['produit']['prix_vente_ttc']);
        $component->call('create')->assertHasNoFormErrors();

        $this->assertSame(0, Produit::query()->count(), 'Le produit naît à la validation de la facture, pas avant.');
        $factureAchat = FactureAchat::query()->sole();
        $this->assertSame(['0.47', '1.41', '10.00'], [$factureAchat->lignes->sole()->prix_unitaire_ht, $factureAchat->lignes->sole()->montant_ht, $factureAchat->lignes->sole()->nouveau_produit['prix_vente_ttc']]);

        Livewire::test(ListFacturesAchat::class)->callTableAction('valider', $factureAchat);

        $produit = Produit::query()->sole();
        $this->assertSame('Câble USB-C', $produit->nom);
        $this->assertSame($fournisseur->id, $produit->fournisseur_id);
        $this->assertSame(['0.4700', '10.00'], [$produit->cmup_ht, $produit->prix_vente_ttc]);

        $ligneAchat = FactureAchat::query()->sole()->lignes->sole();
        $this->assertSame(['0.47', '1.41'], [$ligneAchat->prix_unitaire_ht, $ligneAchat->montant_ht]);
    }

    /**
     * Une coque achetée 0,47 € HT et vendue 12 € TTC : la ligne montre
     * d'un côté ce qu'elle coûte au magasin (0,47 € HT + 0,09 € de TVA =
     * 0,56 € TTC payés au fournisseur), de l'autre son prix de vente et ce
     * qu'il rapporte (10,00 € HT - 0,47 € = 9,53 € par article) -- sans
     * jamais laisser croire que 0,56 € est un prix de vente.
     */
    public function test_la_ligne_separe_le_montant_paye_au_fournisseur_du_prix_de_vente(): void
    {
        $this->connecterLeProprietaire();

        Livewire::test(CreateFactureAchat::class)
            ->fillForm(['fournisseur_id' => Fournisseur::factory()->create()->id, 'date_facture' => '2026-01-15'])
            ->callFormComponentAction('ajouterUnProduitAction', 'ajouterUnProduit', data: [
                'origine' => 'nouveau',
                'nom' => 'Coque Iphone 16',
                'quantite' => 1,
                'prix_unitaire_ht' => '0.47',
                'prix_vente_ttc' => '12',
                'taux_tva' => '20',
            ])
            ->assertSee('Montant payé au fournisseur')
            ->assertSee('0,56 € TTC')
            ->assertSee('1 x 0,47 € HT = 0,47 € HT + 0,09 € de TVA')
            ->assertSee('Vente en magasin')
            ->assertSee("12,00 € TTC l'article · bénéfice 9,53 € HT par article")
            ->assertSee("Total de la facture d'achat (à payer au fournisseur)")
            ->assertSee('Total HT 0,47 € · TVA 0,09 € · Total TTC 0,56 €');
    }

    /**
     * Le bénéfice affiché part du coût exact : 2,01 € remisés de 50 %
     * coûtent 1,005 € ; vendu 13,20 € TTC (11,00 € HT), l'article rapporte
     * 9,995 € -> 10,00 €, et non 11,00 € - 1,01 € = 9,99 €.
     */
    public function test_le_benefice_affiche_part_du_cout_exact(): void
    {
        $this->connecterLeProprietaire();

        Livewire::test(CreateFactureAchat::class)
            ->fillForm(['fournisseur_id' => Fournisseur::factory()->create()->id, 'date_facture' => '2026-01-15'])
            ->callFormComponentAction('ajouterUnProduitAction', 'ajouterUnProduit', data: [
                'origine' => 'nouveau',
                'nom' => 'Câble USB-C',
                'quantite' => 1,
                'prix_unitaire_ht' => '2.01',
                'remise_pourcentage' => '50',
                'prix_vente_ttc' => '13.20',
                'taux_tva' => '20',
            ])
            ->assertSee("13,20 € TTC l'article · bénéfice 10,00 € HT par article");
    }

    /**
     * Facture signalée par le magasin : 10 x 1,18 € HT montrait 2,40 € de
     * TVA (10 x 1,42 €, le PU TTC arrondi) ; la TVA est 20 % des 11,80 € HT
     * de la ligne.
     */
    public function test_la_tva_dune_ligne_dachat_est_celle_de_son_total_ht(): void
    {
        $this->connecterLeProprietaire();

        Livewire::test(CreateFactureAchat::class)
            ->fillForm(['fournisseur_id' => Fournisseur::factory()->create()->id, 'date_facture' => '2026-01-15'])
            ->callFormComponentAction('ajouterUnProduitAction', 'ajouterUnProduit', data: [
                'origine' => 'nouveau',
                'nom' => 'Coque Iphone 16',
                'quantite' => 10,
                'prix_unitaire_ht' => '1.18',
                'prix_vente_ttc' => '12',
                'taux_tva' => '20',
            ])
            ->assertSee('14,16 € TTC')
            ->assertSee('10 x 1,18 € HT = 11,80 € HT + 2,36 € de TVA')
            ->assertSee('Total HT 11,80 € · TVA 2,36 € · Total TTC 14,16 €');
    }

    /**
     * Une quantité absurde, dont le montant dépasse ce que le calcul
     * accepte, n'efface pas les autres lignes : le montant payé au
     * fournisseur de la ligne valable et les totaux restent affichés
     * (3 x 10,01 € HT = 30,03 € HT + 6,01 € de TVA).
     */
    public function test_une_ligne_de_quantite_absurde_ne_remet_pas_a_zero_les_autres_lignes(): void
    {
        $this->connecterLeProprietaire();
        $coque = Produit::factory()->create(['taux_tva' => 20]);
        $ecran = Produit::factory()->create(['taux_tva' => 20]);

        $facture = Livewire::test(CreateFactureAchat::class)->fillForm([
            'fournisseur_id' => Fournisseur::factory()->create()->id,
            'date_facture' => '2026-01-15',
            'lignes' => [
                ['produit_id' => $coque->id, 'quantite' => 3, 'prix_unitaire_ht' => '10.01', 'taux_tva' => 20, 'remise_pourcentage' => 0],
                ['produit_id' => $ecran->id, 'quantite' => 999999999999, 'prix_unitaire_ht' => '10.00', 'taux_tva' => 20, 'remise_pourcentage' => 0],
            ],
        ]);

        $facture->assertSee('36,04 € TTC')
            ->assertSee('3 x 10,01 € HT = 30,03 € HT + 6,01 € de TVA')
            ->assertSee('Total HT 30,03 € · TVA 6,01 € · Total TTC 36,04 €');
    }

    /**
     * Seuls les écrans de vente détaillent leurs totaux par taux : une
     * facture d'achat à 20 % et à 5,5 % n'affiche que son total (30,03 €
     * HT + 6,01 € de TVA, et 10,00 € HT + 0,55 €).
     */
    public function test_les_totaux_d_une_facture_d_achat_a_deux_taux_tiennent_en_une_rangee(): void
    {
        $this->connecterLeProprietaire();
        $coque = Produit::factory()->create(['taux_tva' => 20]);
        $livre = Produit::factory()->create(['taux_tva' => 5.5]);

        $facture = Livewire::test(CreateFactureAchat::class)->fillForm([
            'fournisseur_id' => Fournisseur::factory()->create()->id,
            'date_facture' => '2026-01-15',
            'lignes' => [
                ['produit_id' => $coque->id, 'quantite' => 3, 'prix_unitaire_ht' => '10.01', 'taux_tva' => 20, 'remise_pourcentage' => 0],
                ['produit_id' => $livre->id, 'quantite' => 1, 'prix_unitaire_ht' => '10.00', 'taux_tva' => '5.5', 'remise_pourcentage' => 0],
            ],
        ]);

        $facture->assertSee('Total HT 40,03 € · TVA 6,56 € · Total TTC 46,59 €')
            ->assertDontSee('À 20 %')
            ->assertDontSee('À 5,5 %');
    }

    public function test_choisir_un_produit_du_catalogue_reprend_sa_fiche_et_son_dernier_prix_dachat(): void
    {
        $this->connecterLeProprietaire();
        $fournisseur = Fournisseur::factory()->create();
        $produit = Produit::factory()->create(['nom' => 'Coque iPhone 15', 'cmup_ht' => 2.1, 'prix_vente_ttc' => 15, 'taux_tva' => 20]);

        Livewire::test(CreateFactureAchat::class)
            ->fillForm(['fournisseur_id' => $fournisseur->id, 'date_facture' => '2026-01-15'])
            ->mountFormComponentAction('ajouterUnProduitAction', 'ajouterUnProduit')
            ->setFormComponentActionData(['produit_id' => $produit->id])
            ->assertFormComponentActionDataSet(['nom' => 'Coque iPhone 15', 'prix_unitaire_ht' => '2.10', 'prix_vente_ttc' => '15.00', 'taux_tva' => '20'])
            ->setFormComponentActionData(['quantite' => 4])
            ->callMountedFormComponentAction()
            ->assertHasNoFormComponentActionErrors()
            ->call('create')
            ->assertHasNoFormErrors();

        $ligne = FactureAchat::query()->sole()->lignes->sole();
        $this->assertSame([$produit->id, 4, '2.10', '8.40'], [$ligne->produit_id, $ligne->quantite, $ligne->prix_unitaire_ht, $ligne->montant_ht]);
        $this->assertSame(1, Produit::query()->count());
    }

    /**
     * Une fois le barème du magasin activé (voir
     * BaremePrixDeVente::parDefaut()), le prix de vente TTC est proposé dès
     * que le prix d'achat est saisi : 0,47 € d'achat HT + 10 € de bénéfice
     * = 10,47 € HT, soit 12,56 € TTC, TVA de 2,09 € comprise. La personne
     * qui enregistre la facture d'achat peut toujours changer ce prix.
     */
    public function test_le_bareme_du_magasin_propose_le_prix_de_vente_dun_nouveau_produit(): void
    {
        $this->connecterLeProprietaire()->update(['prix_vente_automatique' => true]);

        $component = Livewire::test(CreateFactureAchat::class)
            ->fillForm(['fournisseur_id' => Fournisseur::factory()->create()->id, 'date_facture' => '2026-01-15'])
            ->mountFormComponentAction('ajouterUnProduitAction', 'ajouterUnProduit')
            ->setFormComponentActionData(['origine' => 'nouveau', 'nom' => 'Câble USB-C', 'prix_unitaire_ht' => '0.47'])
            ->assertFormComponentActionDataSet(['prix_vente_ttc' => '12.56'])
            ->assertSee('bénéfice 10,00 € HT par article')
            ->setFormComponentActionData(['prix_vente_ttc' => '15'])
            ->callMountedFormComponentAction()
            ->assertHasNoFormComponentActionErrors();

        $this->assertSame('15.00', collect($component->get('data.lignes'))->sole()['produit']['prix_vente_ttc']);

        $component->call('create')->assertHasNoFormErrors();

        $this->assertSame('15.00', FactureAchat::query()->sole()->lignes->sole()->nouveau_produit['prix_vente_ttc']);
    }

    /**
     * La remise du fournisseur et la TVA font aussi recalculer la
     * proposition : 10 € HT + 35 € de bénéfice = 45 € HT, soit 54,00 € TTC ;
     * remisés de 50 %, 5 € HT + 30 € de bénéfice = 35 € HT, soit 42,00 €
     * TTC à 20 % et 36,93 € TTC à 5,5 %.
     */
    public function test_la_remise_et_la_tva_font_recalculer_le_prix_de_vente_propose(): void
    {
        $this->connecterLeProprietaire()->update(['prix_vente_automatique' => true]);

        Livewire::test(CreateFactureAchat::class)
            ->fillForm(['fournisseur_id' => Fournisseur::factory()->create()->id, 'date_facture' => '2026-01-15'])
            ->mountFormComponentAction('ajouterUnProduitAction', 'ajouterUnProduit')
            ->setFormComponentActionData(['origine' => 'nouveau', 'nom' => 'Coque', 'prix_unitaire_ht' => '10'])
            ->assertFormComponentActionDataSet(['prix_vente_ttc' => '54.00'])
            ->setFormComponentActionData(['remise_pourcentage' => '50'])
            ->assertFormComponentActionDataSet(['prix_vente_ttc' => '42.00'])
            ->setFormComponentActionData(['taux_tva' => '5.5'])
            ->assertFormComponentActionDataSet(['prix_vente_ttc' => '36.93']);
    }

    /**
     * Une TVA vidée n'est pas un taux de 0 % : le barème ne propose rien
     * (2 € d'achat + 15 € de bénéfice donneraient 17,00 € au lieu de
     * 20,40 € TTC), et la ligne la demande avant d'être ajoutée.
     */
    public function test_une_tva_videe_ne_fait_rien_proposer_et_est_demandee(): void
    {
        $this->connecterLeProprietaire()->update(['prix_vente_automatique' => true]);

        $component = Livewire::test(CreateFactureAchat::class)
            ->fillForm(['fournisseur_id' => Fournisseur::factory()->create()->id, 'date_facture' => '2026-01-15'])
            ->mountFormComponentAction('ajouterUnProduitAction', 'ajouterUnProduit')
            ->setFormComponentActionData(['origine' => 'nouveau', 'nom' => 'Câble USB-C', 'taux_tva' => ''])
            ->setFormComponentActionData(['prix_unitaire_ht' => '2'])
            ->assertFormComponentActionDataSet(['prix_vente_ttc' => null])
            ->setFormComponentActionData(['taux_tva' => '20'])
            ->assertFormComponentActionDataSet(['prix_vente_ttc' => '20.40'])
            ->setFormComponentActionData(['taux_tva' => ''])
            ->callMountedFormComponentAction()
            ->assertHasFormComponentActionErrors(['taux_tva' => 'required']);

        $this->assertSame([], $component->get('data.lignes'));
    }

    /**
     * Au-delà du dernier palier, sans bénéfice prévu, le barème ne propose
     * rien : une proposition faite pour un prix d'achat précédent est
     * retirée (vide pour un nouveau produit, prix de sa fiche pour un
     * produit du catalogue), mais un prix changé à la main reste.
     */
    public function test_au_dela_du_dernier_palier_la_proposition_precedente_est_retiree(): void
    {
        $magasin = $this->connecterLeProprietaire();
        $magasin->update([
            'prix_vente_automatique' => true,
            'bareme_prix_vente' => new BaremePrixDeVente([['jusqu_a' => 9900, 'benefice' => 5000]], null, ArrondiDuPrixDeVente::Aucun),
        ]);
        $produit = Produit::factory()->create(['cmup_ht' => 100, 'prix_vente_ttc' => 200, 'taux_tva' => 20]);
        $component = Livewire::test(CreateFactureAchat::class)
            ->fillForm(['fournisseur_id' => Fournisseur::factory()->create()->id, 'date_facture' => '2026-01-15']);

        $component
            ->mountFormComponentAction('ajouterUnProduitAction', 'ajouterUnProduit')
            ->setFormComponentActionData(['origine' => 'nouveau', 'nom' => 'Écran', 'prix_unitaire_ht' => '15'])
            ->assertFormComponentActionDataSet(['prix_vente_ttc' => '78.00'])
            ->setFormComponentActionData(['prix_unitaire_ht' => '150'])
            ->assertFormComponentActionDataSet(['prix_vente_ttc' => null])
            ->setFormComponentActionData(['prix_unitaire_ht' => '15'])
            ->setFormComponentActionData(['prix_vente_ttc' => '80'])
            ->setFormComponentActionData(['prix_unitaire_ht' => '150'])
            ->assertFormComponentActionDataSet(['prix_vente_ttc' => '80'])
            ->unmountFormComponentAction();

        $component
            ->mountFormComponentAction('ajouterUnProduitAction', 'ajouterUnProduit')
            ->setFormComponentActionData(['produit_id' => $produit->id])
            ->setFormComponentActionData(['prix_unitaire_ht' => '12'])
            ->assertFormComponentActionDataSet(['prix_vente_ttc' => '74.40'])
            ->setFormComponentActionData(['prix_unitaire_ht' => '120'])
            ->assertFormComponentActionDataSet(['prix_vente_ttc' => '200.00']);
    }

    /**
     * @return array<string, array{ArrondiDuPrixDeVente, string}>
     */
    public static function formulesEtLeurPrixDeVente(): array
    {
        return [
            'sans arrondi' => [ArrondiDuPrixDeVente::Aucun, '12.56'],
            'un prix en 9' => [ArrondiDuPrixDeVente::UnPrixEn9, '9.00'],
            'l\'euro le plus proche' => [ArrondiDuPrixDeVente::EuroLePlusProche, '13.00'],
            'le multiple de 5 €' => [ArrondiDuPrixDeVente::MultipleDeCinq, '15.00'],
        ];
    }

    /**
     * La formule d'arrondi du magasin s'applique à la proposition de la
     * fenêtre « Ajouter un produit » : « Câble USB-C » à 0,47 € d'achat,
     * barème du logiciel, 20 % (exact 12,564 €) ; la personne garde la main
     * sur le prix proposé.
     */
    #[DataProvider('formulesEtLeurPrixDeVente')]
    public function test_la_formule_du_magasin_s_applique_a_la_proposition_de_la_fenetre_d_un_produit(ArrondiDuPrixDeVente $formule, string $prixDeVente): void
    {
        $this->connecterLeProprietaire()->update([
            'prix_vente_automatique' => true,
            'bareme_prix_vente' => new BaremePrixDeVente(BaremePrixDeVente::parDefaut()->paliers, 6000, $formule),
        ]);

        Livewire::test(CreateFactureAchat::class)
            ->fillForm(['fournisseur_id' => Fournisseur::factory()->create()->id, 'date_facture' => '2026-01-15'])
            ->mountFormComponentAction('ajouterUnProduitAction', 'ajouterUnProduit')
            ->setFormComponentActionData(['origine' => 'nouveau', 'nom' => 'Câble USB-C', 'prix_unitaire_ht' => '0.47'])
            ->assertFormComponentActionDataSet(['prix_vente_ttc' => $prixDeVente])
            ->setFormComponentActionData(['prix_vente_ttc' => '15'])
            ->assertFormComponentActionDataSet(['prix_vente_ttc' => '15']);
    }

    /**
     * Choisir un produit du catalogue garde son prix de vente ; c'est un
     * nouveau prix d'achat qui fait recalculer le barème.
     */
    public function test_un_nouveau_prix_dachat_recalcule_le_prix_de_vente_dun_produit_du_catalogue(): void
    {
        $this->connecterLeProprietaire()->update(['prix_vente_automatique' => true]);
        $produit = Produit::factory()->create(['cmup_ht' => 2.1, 'prix_vente_ttc' => 15, 'taux_tva' => 20]);

        Livewire::test(CreateFactureAchat::class)
            ->fillForm(['fournisseur_id' => Fournisseur::factory()->create()->id, 'date_facture' => '2026-01-15'])
            ->mountFormComponentAction('ajouterUnProduitAction', 'ajouterUnProduit')
            ->setFormComponentActionData(['produit_id' => $produit->id])
            ->assertFormComponentActionDataSet(['prix_unitaire_ht' => '2.10', 'prix_vente_ttc' => '15.00'])
            ->setFormComponentActionData(['prix_unitaire_ht' => '3'])
            ->assertFormComponentActionDataSet(['prix_vente_ttc' => '21.60']);
    }

    /**
     * Rouverte avec « Modifier », une ligne garde la proposition du barème
     * (2 € d'achat + 5 € de bénéfice, soit 8,40 € TTC) : passée à 20 €
     * d'achat, au-delà du dernier palier, la proposition est retirée comme
     * à la première ouverture.
     */
    public function test_rouvrir_une_ligne_garde_la_proposition_du_bareme(): void
    {
        $this->connecterLeProprietaire()->update([
            'prix_vente_automatique' => true,
            'bareme_prix_vente' => new BaremePrixDeVente([['jusqu_a' => 1000, 'benefice' => 500]], null, ArrondiDuPrixDeVente::Aucun),
        ]);
        $component = Livewire::test(CreateFactureAchat::class)
            ->fillForm(['fournisseur_id' => Fournisseur::factory()->create()->id, 'date_facture' => '2026-01-15'])
            ->mountFormComponentAction('ajouterUnProduitAction', 'ajouterUnProduit')
            ->setFormComponentActionData(['origine' => 'nouveau', 'nom' => 'Coque', 'prix_unitaire_ht' => '2'])
            ->assertFormComponentActionDataSet(['prix_vente_ttc' => '8.40'])
            ->callMountedFormComponentAction()
            ->assertHasNoFormComponentActionErrors();
        $cle = array_key_first($component->get('data.lignes'));

        $component
            ->mountFormComponentAction('lignes', 'modifierLaLigne', arguments: ['item' => $cle])
            ->assertFormComponentActionDataSet(['prix_vente_ttc' => '8.40'])
            ->setFormComponentActionData(['prix_unitaire_ht' => '20']);

        $component->assertFormComponentActionDataSet(['prix_vente_ttc' => null]);
    }

    /**
     * Tant que le magasin n'a pas activé son barème (désactivé au départ),
     * le prix de vente se saisit à la main.
     */
    public function test_sans_calcul_automatique_le_prix_de_vente_se_saisit_a_la_main(): void
    {
        $this->connecterLeProprietaire();

        Livewire::test(CreateFactureAchat::class)
            ->fillForm(['fournisseur_id' => Fournisseur::factory()->create()->id, 'date_facture' => '2026-01-15'])
            ->mountFormComponentAction('ajouterUnProduitAction', 'ajouterUnProduit')
            ->setFormComponentActionData(['origine' => 'nouveau', 'nom' => 'Câble USB-C', 'prix_unitaire_ht' => '0.47'])
            ->assertFormComponentActionDataSet(['prix_vente_ttc' => null]);
    }

    /**
     * Une ligne ne se corrige jamais en direct dans la facture : ses champs
     * sont en lecture seule, et « Modifier » rouvre son formulaire, rempli,
     * pour la remplacer -- sans en ajouter une autre.
     */
    public function test_une_ligne_se_modifie_par_son_formulaire_et_non_en_direct(): void
    {
        $this->connecterLeProprietaire();
        $fournisseur = Fournisseur::factory()->create();
        $produit = Produit::factory()->create(['nom' => 'Écran iPhone 13', 'cmup_ht' => 40, 'prix_vente_ttc' => 120, 'taux_tva' => 20]);

        $component = Livewire::test(CreateFactureAchat::class)
            ->fillForm(['fournisseur_id' => $fournisseur->id, 'date_facture' => '2026-01-15'])
            ->callFormComponentAction('ajouterUnProduitAction', 'ajouterUnProduit', data: ['produit_id' => $produit->id, 'quantite' => 2]);

        $cle = array_key_first($component->get('data.lignes'));

        foreach (['quantite', 'prix_unitaire_ht', 'remise_pourcentage', 'taux_tva', 'produit.prix_vente_ttc'] as $champ) {
            $component->assertFormFieldIsDisabled("lignes.{$cle}.{$champ}");
        }

        $component
            ->mountFormComponentAction('lignes', 'modifierLaLigne', arguments: ['item' => $cle])
            ->assertFormComponentActionDataSet(['origine' => 'existant', 'produit_id' => $produit->id, 'nom' => 'Écran iPhone 13', 'quantite' => 2, 'prix_unitaire_ht' => '40.00'])
            ->setFormComponentActionData(['quantite' => 5, 'prix_unitaire_ht' => '38.50', 'nom' => 'Écran iPhone 13 OLED'])
            ->callMountedFormComponentAction()
            ->assertHasNoFormComponentActionErrors();

        $lignes = $component->get('data.lignes');
        $this->assertSame([$cle], array_keys($lignes));
        $this->assertSame([5, '38.50', 'Écran iPhone 13 OLED'], [$lignes[$cle]['quantite'], $lignes[$cle]['prix_unitaire_ht'], $lignes[$cle]['produit']['nom']]);

        $component->call('create')->assertHasNoFormErrors();

        $this->assertSame('192.50', FactureAchat::query()->sole()->total_ht);
        $this->assertSame('Écran iPhone 13 OLED', $produit->fresh()->nom, 'La fiche du produit se corrige depuis sa facture d\'achat.');
    }

    public function test_une_facture_dachat_sans_produit_est_refusee(): void
    {
        $this->connecterLeProprietaire();

        Livewire::test(CreateFactureAchat::class)
            ->fillForm(['fournisseur_id' => Fournisseur::factory()->create()->id, 'date_facture' => '2026-01-15'])
            ->call('create')
            ->assertHasFormErrors(['lignes' => 'required']);

        $this->assertSame(0, FactureAchat::query()->count());
    }

    /**
     * Un fournisseur archivé n'est plus proposé pour une nouvelle facture
     * d'achat.
     */
    public function test_un_fournisseur_archive_n_est_plus_propose(): void
    {
        $this->connecterLeProprietaire();
        $proposable = Fournisseur::factory()->create();
        $this->archiverLeFournisseurDeLaSociete(Fournisseur::factory()->create());

        Livewire::test(CreateFactureAchat::class)
            ->assertFormFieldExists('fournisseur_id', fn (Select $champ): bool => array_keys($champ->getOptions()) === [$proposable->id]);
    }

    /**
     * Une requête forgée qui envoie malgré tout un fournisseur archivé est
     * refusée, et aucune facture d'achat n'est créée.
     */
    public function test_un_fournisseur_archive_est_refuse_a_la_creation_d_une_facture_dachat(): void
    {
        $this->connecterLeProprietaire();
        $archive = Fournisseur::factory()->create();
        $this->archiverLeFournisseurDeLaSociete($archive);
        $produit = Produit::factory()->create(['cmup_ht' => 20, 'taux_tva' => 20]);

        Livewire::test(CreateFactureAchat::class)
            ->fillForm([
                'fournisseur_id' => $archive->id,
                'date_facture' => '2026-01-15',
                'lignes' => [
                    ['produit_id' => $produit->id, 'description' => $produit->nom, 'quantite' => 5, 'prix_unitaire_ht' => 20, 'taux_tva' => 20, 'remise_pourcentage' => 0],
                ],
            ])
            ->call('create')
            ->assertHasFormErrors(['fournisseur_id' => 'exists']);

        $this->assertSame(0, FactureAchat::query()->count());
    }

    /**
     * Une facture d'achat garde son fournisseur archivé depuis (voir
     * FactureAchat::fournisseur()) : sa fiche l'affiche, et sa
     * modification le garde.
     */
    public function test_le_fournisseur_archive_reste_celui_de_sa_facture_dachat(): void
    {
        $this->connecterLeProprietaire();
        $fournisseur = Fournisseur::factory()->create(['nom' => 'Grossiste fermé']);
        $produit = Produit::factory()->create(['cmup_ht' => 20, 'taux_tva' => 20]);
        $factureAchat = app(CreerFactureAchatAction::class)->handle(self::auteur(), $fournisseur, [
            ['produit_id' => $produit->id, 'quantite' => 5],
        ], ['date_facture' => '2026-01-15']);
        $this->archiverLeFournisseurDeLaSociete($fournisseur);

        Livewire::test(ViewFactureAchat::class, ['record' => $factureAchat->getRouteKey()])
            ->assertSee('Grossiste fermé');
        Livewire::test(EditFactureAchat::class, ['record' => $factureAchat->getRouteKey()])
            ->assertFormFieldExists('fournisseur_id', fn (Select $champ): bool => $champ->getOptionLabel() === 'Grossiste fermé')
            ->call('save')
            ->assertHasNoFormErrors();

        $this->assertSame($fournisseur->id, $factureAchat->fresh()->fournisseur_id);
    }

    /**
     * Ce que le fournisseur dit d'un produit reçu par API (référence, nom)
     * reste affiché mais figé ; le magasin garde la main sur son prix de
     * vente.
     */
    public function test_la_fiche_dun_produit_recu_par_api_ne_se_corrige_pas_depuis_une_ligne(): void
    {
        $magasin = $this->connecterLeProprietaire();
        app(TenantContext::class)->set($magasin);
        $fournisseur = Fournisseur::factory()->create();
        $produit = Produit::factory()->create(['cmup_ht' => 5, 'taux_tva' => 20]);
        app(CreerFactureAchatAction::class)->handle(self::auteur(), $fournisseur, [['produit_id' => $produit->id, 'quantite' => 1]], ['source' => SourceFactureAchat::Api]);

        Livewire::test(CreateFactureAchat::class)
            ->fillForm(['fournisseur_id' => $fournisseur->id, 'date_facture' => '2026-01-15'])
            ->mountFormComponentAction('ajouterUnProduitAction', 'ajouterUnProduit')
            ->setFormComponentActionData(['produit_id' => $produit->id])
            ->assertFormFieldIsDisabled('nom', 'mountedFormComponentActionForm0')
            ->assertFormFieldIsDisabled('reference', 'mountedFormComponentActionForm0')
            ->assertFormFieldIsEnabled('prix_vente_ttc', 'mountedFormComponentActionForm0')
            ->assertSee('Reçu sur une facture d\'achat récupérée automatiquement');
    }

    /**
     * Sans droit sur les produits, la ligne reprend la fiche telle quelle :
     * la facture s'enregistre sans rien refuser.
     */
    public function test_sans_droit_sur_les_produits_un_produit_du_catalogue_s_achete_tel_quel(): void
    {
        $this->connecterUnMembreQuiSaisitLesAchatsSansDroitProduit();
        $fournisseur = Fournisseur::factory()->create();
        $produit = Produit::factory()->create(['nom' => 'Coque iPhone 15', 'cmup_ht' => 2.1, 'prix_vente_ttc' => 15, 'taux_tva' => 20, 'seuil_alerte' => 3]);

        Livewire::test(CreateFactureAchat::class)
            ->fillForm(['fournisseur_id' => $fournisseur->id, 'date_facture' => '2026-01-15'])
            ->callFormComponentAction('ajouterUnProduitAction', 'ajouterUnProduit', data: ['produit_id' => $produit->id, 'quantite' => 4])
            ->assertHasNoFormComponentActionErrors()
            ->call('create')
            ->assertHasNoFormErrors();

        $this->assertSame($produit->id, FactureAchat::query()->sole()->lignes->sole()->produit_id);
        $produit->refresh();
        $this->assertSame(['Coque iPhone 15', '15.00', 3], [$produit->nom, $produit->prix_vente_ttc, $produit->seuil_alerte]);
    }

    /**
     * Une ligne forgée qui change la fiche d'un produit est refusée, avec un
     * message, quand la personne ne peut pas modifier les produits.
     */
    public function test_une_ligne_forgee_ne_change_pas_le_prix_d_un_produit_sans_droit_de_le_modifier(): void
    {
        $this->connecterUnMembreQuiSaisitLesAchatsSansDroitProduit();
        $produit = Produit::factory()->create(['nom' => 'Écran iPhone 13', 'prix_vente_ttc' => 150, 'taux_tva' => 20]);

        Livewire::test(CreateFactureAchat::class)
            ->fillForm([
                'fournisseur_id' => Fournisseur::factory()->create()->id,
                'date_facture' => '2026-01-15',
                'lignes' => [
                    ['produit_id' => $produit->id, 'produit' => ['nom' => 'Écran iPhone 13', 'prix_vente_ttc' => '1.00'], 'quantite' => 1, 'prix_unitaire_ht' => '40.00', 'remise_pourcentage' => 0, 'taux_tva' => '20'],
                ],
            ])
            ->call('create')
            ->assertNotified('Vous ne pouvez pas modifier la fiche du produit « Écran iPhone 13 » : seule la ligne se modifie ici.');

        $this->assertSame('150.00', $produit->fresh()->prix_vente_ttc);
        $this->assertSame(0, FactureAchat::query()->count());
    }

    public function test_creer_une_facture_dachat_depuis_le_panneau(): void
    {
        $proprietaire = User::factory()->create();
        $magasin = $this->ouvrirUneSociete(['nom' => 'Ma Boutique'], $proprietaire);
        $this->actingAs($proprietaire);
        Filament::setTenant($magasin);

        $fournisseur = Fournisseur::factory()->create();
        $produit = Produit::factory()->create(['cmup_ht' => 20, 'taux_tva' => 20]);

        Livewire::test(CreateFactureAchat::class)
            ->fillForm([
                'fournisseur_id' => $fournisseur->id,
                'date_facture' => '2026-01-15',
                'numero_fournisseur' => 'INV-2026-42',
                'lignes' => [
                    ['produit_id' => $produit->id, 'description' => $produit->nom, 'quantite' => 5, 'prix_unitaire_ht' => 20, 'taux_tva' => 20, 'remise_pourcentage' => 0],
                ],
            ])
            ->call('create')
            ->assertHasNoFormErrors();

        $factureAchat = FactureAchat::query()->firstOrFail();
        $this->assertSame(StatutFactureAchat::Brouillon, $factureAchat->statut);
        $this->assertSame('INV-2026-42', $factureAchat->numero_fournisseur);
        $this->assertSame('100.00', $factureAchat->total_ht);
    }

    /**
     * Une ligne forgée de moins d'un article (une demi-unité, zéro), que
     * le formulaire laisse passer sans erreur de champ, est refusée par la
     * saisie de la ligne, avec un message, sans rien créer (constat C97 des
     * audits du 07/11/2026 : le test externe ne prouvait pas le refus).
     */
    public function test_une_ligne_forgee_de_moins_d_un_article_est_refusee_avec_un_message(): void
    {
        $this->connecterLeProprietaire();
        $produit = Produit::factory()->create(['taux_tva' => 20]);

        foreach (['0.5', '0'] as $quantite) {
            Livewire::test(CreateFactureAchat::class)
                ->fillForm([
                    'fournisseur_id' => Fournisseur::factory()->create()->id,
                    'date_facture' => '2026-01-15',
                    'lignes' => [
                        ['produit_id' => $produit->id, 'quantite' => $quantite, 'prix_unitaire_ht' => '20.00', 'taux_tva' => 20, 'remise_pourcentage' => 0],
                    ],
                ])
                ->call('create')
                ->assertHasNoFormErrors()
                ->assertNotified("La quantité doit être un nombre entier d'articles, au moins 1.");

            $this->assertSame(0, FactureAchat::query()->count(), "quantité {$quantite}");
        }
    }

    /**
     * Un prix d'achat trop grand pour être lu (« 1e400 ») est refusé,
     * jamais enregistré à 0,00 € HT : il fausserait le coût moyen à la
     * validation.
     */
    public function test_un_prix_d_achat_illisible_est_refuse_plutot_qu_enregistre_a_zero(): void
    {
        $this->connecterLeProprietaire();
        $produit = Produit::factory()->create(['taux_tva' => 20]);

        Livewire::test(CreateFactureAchat::class)
            ->fillForm([
                'fournisseur_id' => Fournisseur::factory()->create()->id,
                'date_facture' => '2026-01-15',
                'lignes' => [
                    ['produit_id' => $produit->id, 'quantite' => 1, 'prix_unitaire_ht' => '1e400', 'taux_tva' => 20, 'remise_pourcentage' => 0],
                ],
            ])
            ->call('create')
            ->assertNotified('Montant hors limites.');

        $this->assertSame(0, FactureAchat::query()->count());
    }

    public function test_lescompte_saisi_sur_la_facture_dachat_est_enregistre(): void
    {
        $proprietaire = User::factory()->create();
        $magasin = $this->ouvrirUneSociete(['nom' => 'Ma Boutique'], $proprietaire);
        $this->actingAs($proprietaire);
        Filament::setTenant($magasin);
        $fournisseur = Fournisseur::factory()->create();
        $produit = Produit::factory()->create(['cmup_ht' => 20, 'taux_tva' => 20]);

        Livewire::test(CreateFactureAchat::class)
            ->fillForm([
                'fournisseur_id' => $fournisseur->id,
                'date_facture' => '2026-01-15',
                'escompte_pourcentage' => 2,
                'lignes' => [
                    ['produit_id' => $produit->id, 'description' => $produit->nom, 'quantite' => 5, 'prix_unitaire_ht' => 20, 'taux_tva' => 20, 'remise_pourcentage' => 0],
                ],
            ])
            ->call('create')
            ->assertHasNoFormErrors();

        $this->assertSame('2.00', FactureAchat::query()->sole()->escompte_pourcentage);
    }

    public function test_valider_une_facture_dachat_depuis_le_panneau_incremente_le_stock(): void
    {
        $proprietaire = User::factory()->create();
        $magasin = $this->ouvrirUneSociete(['nom' => 'Ma Boutique'], $proprietaire);
        $this->actingAs($proprietaire);
        Filament::setTenant($magasin);

        $fournisseur = Fournisseur::factory()->create();
        $produit = Produit::factory()->create(['cmup_ht' => 20, 'taux_tva' => 20, 'stock_quantite' => 0, 'suivi_stock' => true]);

        Livewire::test(CreateFactureAchat::class)->fillForm([
            'fournisseur_id' => $fournisseur->id,
            'date_facture' => '2026-01-15',
            'lignes' => [
                ['produit_id' => $produit->id, 'description' => $produit->nom, 'quantite' => 5, 'prix_unitaire_ht' => 20, 'taux_tva' => 20, 'remise_pourcentage' => 0],
            ],
        ])->call('create');

        $factureAchat = FactureAchat::query()->firstOrFail();
        Livewire::test(ListFacturesAchat::class)->callTableAction('valider', $factureAchat);

        $factureAchat->refresh();
        $this->assertSame(StatutFactureAchat::Validee, $factureAchat->statut);
        $this->assertNotNull($factureAchat->numero);
        $this->assertSame(5, $produit->fresh()->stock_quantite);
    }

    /**
     * Un brouillon que le bouton « Valider la réception » a chargé, supprimé
     * par une autre requête avant que la validation ne le relise, est
     * refusé par une notification qui le dit, au lieu d'une page
     * introuvable ; rien n'entre en stock.
     */
    public function test_valider_un_brouillon_supprime_entre_temps_le_dit_au_lieu_d_une_page_introuvable(): void
    {
        $proprietaire = User::factory()->create();
        $magasin = $this->ouvrirUneSociete(['nom' => 'Ma Boutique'], $proprietaire);
        $this->actingAs($proprietaire);
        Filament::setTenant($magasin);
        $produit = Produit::factory()->create(['cmup_ht' => 20, 'taux_tva' => 20, 'stock_quantite' => 0, 'suivi_stock' => true]);
        $factureAchat = app(CreerFactureAchatAction::class)->handle($proprietaire, Fournisseur::factory()->create(), [['produit_id' => $produit->id, 'quantite' => 5, 'prix_unitaire_ht' => 20, 'taux_tva' => 20]], ['date_facture' => '2026-01-15']);
        $ecran = Livewire::test(ListFacturesAchat::class)->mountTableAction('valider', $factureAchat);
        $supprimeEntreTemps = false;
        DB::listen(function (QueryExecuted $requete) use (&$supprimeEntreTemps, $factureAchat, $proprietaire): void {
            if (! $supprimeEntreTemps && str_contains($requete->sql, 'from "factures_achat"')) {
                $supprimeEntreTemps = true;
                app(SupprimerFactureAchatAction::class)->handle($proprietaire, FactureAchat::query()->findOrFail($factureAchat->getKey()));
            }
        });

        $ecran->callMountedTableAction()->assertNotified(FactureAchat::REFUS_INTROUVABLE);

        $this->assertTrue($supprimeEntreTemps);
        $this->assertModelMissing($factureAchat);
        $this->assertSame(0, $produit->fresh()->stock_quantite);
    }

    public function test_un_brouillon_reste_modifiable_et_supprimable(): void
    {
        $proprietaire = User::factory()->create();
        $magasin = $this->ouvrirUneSociete(['nom' => 'Ma Boutique'], $proprietaire);
        $this->actingAs($proprietaire);
        Filament::setTenant($magasin);

        $fournisseur = Fournisseur::factory()->create();
        $produit = Produit::factory()->create(['cmup_ht' => 20, 'taux_tva' => 20]);

        Livewire::test(CreateFactureAchat::class)->fillForm([
            'fournisseur_id' => $fournisseur->id,
            'date_facture' => '2026-01-15',
            'lignes' => [
                ['produit_id' => $produit->id, 'description' => $produit->nom, 'quantite' => 5, 'prix_unitaire_ht' => 20, 'taux_tva' => 20, 'remise_pourcentage' => 0],
            ],
        ])->call('create');

        $factureAchat = FactureAchat::query()->firstOrFail();

        Livewire::test(ListFacturesAchat::class)->assertTableActionVisible('edit', $factureAchat);
        Livewire::test(ListFacturesAchat::class)->assertTableActionVisible('delete', $factureAchat);

        Livewire::test(EditFactureAchat::class, ['record' => $factureAchat->getRouteKey()])
            ->fillForm([
                'lignes' => [
                    ['produit_id' => $produit->id, 'description' => $produit->nom, 'quantite' => 2, 'prix_unitaire_ht' => 20, 'taux_tva' => 20, 'remise_pourcentage' => 0],
                ],
            ])
            ->call('save')
            ->assertHasNoFormErrors()
            // Filament reste par défaut sur le formulaire après sauvegarde :
            // une fois la facture d'achat corrigée, le vendeur doit revenir
            // directement à la liste.
            ->assertRedirect(FactureAchatResource::getUrl('index'));

        $this->assertSame('40.00', $factureAchat->fresh()->total_ht);
    }

    /**
     * Exigence explicite : une facture d'achat saisie manuellement (donc
     * depuis ce panneau) reste modifiable même une fois validée -- seule
     * sa suppression redevient interdite sans exception.
     */
    public function test_une_facture_dachat_saisie_manuellement_reste_modifiable_apres_validation(): void
    {
        $proprietaire = User::factory()->create();
        $magasin = $this->ouvrirUneSociete(['nom' => 'Ma Boutique'], $proprietaire);
        $this->actingAs($proprietaire);
        Filament::setTenant($magasin);

        $fournisseur = Fournisseur::factory()->create();
        $produit = Produit::factory()->create(['cmup_ht' => 20, 'taux_tva' => 20, 'stock_quantite' => 0, 'suivi_stock' => true]);

        Livewire::test(CreateFactureAchat::class)->fillForm([
            'fournisseur_id' => $fournisseur->id,
            'date_facture' => '2026-01-15',
            'lignes' => [
                ['produit_id' => $produit->id, 'description' => $produit->nom, 'quantite' => 5, 'prix_unitaire_ht' => 20, 'taux_tva' => 20, 'remise_pourcentage' => 0],
            ],
        ])->call('create');

        $factureAchat = FactureAchat::query()->firstOrFail();
        Livewire::test(ListFacturesAchat::class)->callTableAction('valider', $factureAchat);

        Livewire::test(ListFacturesAchat::class)->assertTableActionVisible('edit', $factureAchat->fresh());
        Livewire::test(ListFacturesAchat::class)->assertTableActionHidden('delete', $factureAchat->fresh());

        Livewire::test(EditFactureAchat::class, ['record' => $factureAchat->getRouteKey()])
            ->fillForm([
                'lignes' => [
                    ['produit_id' => $produit->id, 'description' => $produit->nom, 'quantite' => 8, 'prix_unitaire_ht' => 20, 'taux_tva' => 20, 'remise_pourcentage' => 0],
                ],
            ])
            ->call('save')
            ->assertHasNoFormErrors();

        $this->assertSame(8, $produit->fresh()->stock_quantite, 'La correction doit recalculer le stock déjà incrémenté à la validation.');
    }

    public function test_une_facture_dachat_recuperee_par_api_nest_jamais_modifiable(): void
    {
        $proprietaire = User::factory()->create();
        $magasin = $this->ouvrirUneSociete(['nom' => 'Ma Boutique'], $proprietaire);
        $this->actingAs($proprietaire);
        Filament::setTenant($magasin);

        app(TenantContext::class)->set($magasin);
        $factureAchat = FactureAchat::factory()->create(['source' => SourceFactureAchat::Api]);

        Livewire::test(ListFacturesAchat::class)->assertTableActionHidden('edit', $factureAchat);
    }

    /**
     * La fiche d'un nouveau produit se remplit dans le formulaire de ligne
     * avec les mêmes informations que la page Produits (prix, TVA, stock),
     * et le produit naît à la validation, rattaché au fournisseur de la
     * facture.
     */
    public function test_un_nouveau_produit_recu_a_la_meme_fiche_que_dans_la_page_produits(): void
    {
        $this->connecterLeProprietaire();
        $fournisseur = Fournisseur::factory()->create();

        Livewire::test(CreateFactureAchat::class)
            ->fillForm(['fournisseur_id' => $fournisseur->id, 'date_facture' => '2026-01-15'])
            ->callFormComponentAction('ajouterUnProduitAction', 'ajouterUnProduit', data: [
                'origine' => 'nouveau',
                'reference' => 'ECR-IP17-PRO',
                'code_barres' => '3700000000017',
                'nom' => 'Ecran Iphone 17 Pro',
                'quantite' => 2,
                'prix_unitaire_ht' => '80',
                // Seul le TTC est saisi et enregistré (voir
                // ProduitResource::prixVenteTtcSchema()).
                'prix_vente_ttc' => '180',
                'taux_tva' => '20',
                'suivi_stock' => true,
                'seuil_alerte' => 1,
            ])
            ->assertHasNoFormComponentActionErrors()
            ->call('create')
            ->assertHasNoFormErrors();
        Livewire::test(ListFacturesAchat::class)->callTableAction('valider', FactureAchat::query()->sole());

        $this->assertDatabaseHas('produits', [
            'reference' => 'ECR-IP17-PRO',
            'code_barres' => '3700000000017',
            'nom' => 'Ecran Iphone 17 Pro',
            'fournisseur_id' => $fournisseur->id,
            'cmup_ht' => 80,
            'prix_vente_ttc' => 180,
            'seuil_alerte' => 1,
        ]);
    }

    /**
     * Rouvert, un brouillon garde la fiche de son nouveau produit, pas
     * encore créé : sa fiche le dit, et le formulaire de sa ligne la
     * retrouve telle que saisie.
     */
    public function test_rouvrir_un_brouillon_affiche_son_nouveau_produit(): void
    {
        $this->connecterLeProprietaire();
        $brouillon = app(CreerFactureAchatAction::class)->handle(self::auteur(), Fournisseur::factory()->create(), [
            ['produit' => ['nom' => 'Câble USB-C', 'reference' => 'CBL-USBC', 'prix_vente_ttc' => 10, 'taux_tva' => 20, 'suivi_stock' => true, 'seuil_alerte' => 2], 'quantite' => 3, 'prix_unitaire_ht' => '0.47'],
        ], ['date_facture' => '2026-01-15']);

        Livewire::test(ViewFactureAchat::class, ['record' => $brouillon->getRouteKey()])
            ->assertSee('Câble USB-C')
            ->assertSee('Nouveau produit, créé à la validation');
        $component = Livewire::test(EditFactureAchat::class, ['record' => $brouillon->getRouteKey()]);
        $cle = array_key_first($component->get('data.lignes'));

        $component
            ->mountFormComponentAction('lignes', 'modifierLaLigne', arguments: ['item' => $cle])
            ->assertFormComponentActionDataSet(['origine' => 'nouveau', 'produit_id' => null, 'reference' => 'CBL-USBC', 'nom' => 'Câble USB-C', 'prix_vente_ttc' => '10.00', 'taux_tva' => '20', 'seuil_alerte' => 2, 'quantite' => 3, 'prix_unitaire_ht' => '0.47'])
            ->callMountedFormComponentAction()
            ->call('save')
            ->assertHasNoFormErrors();

        $this->assertSame(0, Produit::query()->count());
        $this->assertSame(['Câble USB-C', '1.41'], [$brouillon->lignes()->sole()->nouveau_produit['nom'], $brouillon->fresh()->total_ht]);
    }

    /**
     * Un membre qui ne peut pas créer de produits rouvre le brouillon où le
     * propriétaire a saisi un nouveau produit et corrige la quantité de
     * l'autre ligne : la fiche gardée, relue et renvoyée par le formulaire,
     * n'a pas changé (le suivi du stock et le seuil d'alerte que le
     * propriétaire n'avait pas donnés prennent leur valeur par défaut).
     * Valider ce brouillon créerait la Coque : sa validation lui dit qu'il
     * faut aussi le droit de créer des produits, et rien n'est créé
     * (complément 3) ; validé par le propriétaire, le brouillon fait naître
     * la Coque.
     */
    public function test_sans_droit_de_creer_des_produits_un_brouillon_qui_garde_le_nouveau_produit_d_un_collegue_se_corrige_sans_se_valider(): void
    {
        $magasin = $this->ouvrirUneSociete(['nom' => 'Ma Boutique']);
        $existant = Produit::factory()->create(['nom' => 'Écran iPhone 13', 'taux_tva' => 20, 'suivi_stock' => true]);
        $brouillon = app(CreerFactureAchatAction::class)->handle(self::auteur(), Fournisseur::factory()->create(), [
            ['produit_id' => $existant->id, 'quantite' => 1, 'prix_unitaire_ht' => 2],
            ['produit' => ['nom' => 'Coque', 'prix_vente_ttc' => 15, 'taux_tva' => 20], 'quantite' => 4, 'prix_unitaire_ht' => 3],
        ], ['date_facture' => '2026-01-15']);
        $this->actingAs($this->membre($magasin, RoleMagasin::Observateur, [
            PermissionRegistry::FACTURE_ACHAT_VIEW,
            PermissionRegistry::FACTURE_ACHAT_CREER,
            PermissionRegistry::FACTURE_ACHAT_VALIDER,
            PermissionRegistry::PRODUIT_VIEW,
        ]));
        Filament::setTenant($magasin);
        $component = Livewire::test(EditFactureAchat::class, ['record' => $brouillon->getRouteKey()]);
        $cle = array_key_first($component->get('data.lignes'));

        $component
            ->mountFormComponentAction('lignes', 'modifierLaLigne', arguments: ['item' => $cle])
            ->setFormComponentActionData(['quantite' => 2])
            ->callMountedFormComponentAction()
            ->assertHasNoFormComponentActionErrors()
            ->call('save')
            ->assertHasNoFormErrors()
            ->assertNotNotified('Vous ne pouvez pas créer de produit : « Coque » ne peut être saisi que par une personne autorisée à créer des produits.');
        $this->assertSame([2, 4], $brouillon->lignes()->orderBy('ordre')->pluck('quantite')->all());
        Livewire::test(ListFacturesAchat::class)
            ->callTableAction('valider', $brouillon)
            ->assertNotified('Valider cette facture crée de nouveaux produits : il faut aussi le droit de créer des produits.');
        $this->assertSame([StatutFactureAchat::Brouillon, 0], [$brouillon->fresh()->statut, Produit::query()->where('nom', 'Coque')->count()]);

        $this->actingAs($this->proprietaireDe($magasin));
        Livewire::test(ListFacturesAchat::class)->callTableAction('valider', $brouillon);

        $coque = Produit::query()->where('nom', 'Coque')->sole();
        $this->assertSame(['15.00', true, 0, 4], [$coque->prix_vente_ttc, $coque->suivi_stock, $coque->seuil_alerte, $coque->stock_quantite]);
        $this->assertSame(2, $existant->fresh()->stock_quantite);
        $this->assertSame(['16.00', '19.20'], [$brouillon->fresh()->total_ht, $brouillon->fresh()->total_ttc]);
    }

    /**
     * Corriger une facture d'achat validée, c'est corriger une réception
     * déjà entrée en stock : sans le droit de valider les factures d'achat,
     * sa page de modification est refusée et le stock ne bouge pas.
     */
    public function test_sans_droit_de_valider_une_facture_dachat_validee_ne_se_corrige_pas(): void
    {
        $magasin = $this->ouvrirUneSociete(['nom' => 'Ma Boutique']);
        $produit = Produit::factory()->create(['taux_tva' => 20, 'suivi_stock' => true]);
        $factureAchat = app(ValiderFactureAchatAction::class)->handle(self::auteur(), app(CreerFactureAchatAction::class)->handle(self::auteur(), Fournisseur::factory()->create(), [
            ['produit_id' => $produit->id, 'quantite' => 2, 'prix_unitaire_ht' => 5],
        ], ['date_facture' => '2026-01-15']));
        $this->actingAs($this->membre($magasin, RoleMagasin::Vendeur, [PermissionRegistry::FACTURE_ACHAT_VIEW, PermissionRegistry::FACTURE_ACHAT_CREER]));
        Filament::setTenant($magasin);

        Livewire::test(ListFacturesAchat::class)->assertTableActionHidden('edit', $factureAchat);
        Livewire::test(EditFactureAchat::class, ['record' => $factureAchat->getRouteKey()])->assertForbidden();

        $this->assertSame(2, $produit->fresh()->stock_quantite);
    }

    /**
     * Créer une facture d'achat exige « voir » et « créer » les factures
     * d'achat (décision de l'éditeur du 06/12/2026) : sans « voir », la page
     * de création est refusée ; sans « créer », la liste n'offre pas
     * « Nouvelle facture d'achat » et la page est refusée ; avec les deux,
     * la liste l'offre et la page s'ouvre. Rien n'est écrit par les refus.
     */
    public function test_creer_une_facture_d_achat_exige_de_voir_et_de_creer(): void
    {
        $magasin = $this->ouvrirUneSociete(['nom' => 'Ma Boutique']);
        $sansVoir = $this->membre($magasin, RoleMagasin::Vendeur, [PermissionRegistry::FACTURE_ACHAT_CREER]);
        $voirSeulement = $this->membre($magasin, RoleMagasin::Vendeur, [PermissionRegistry::FACTURE_ACHAT_VIEW]);
        $complet = $this->membre($magasin, RoleMagasin::Vendeur, [PermissionRegistry::FACTURE_ACHAT_VIEW, PermissionRegistry::FACTURE_ACHAT_CREER]);

        $this->actingAs($sansVoir);
        Filament::setTenant($magasin);
        Livewire::test(ListFacturesAchat::class)->assertForbidden();
        Livewire::test(CreateFactureAchat::class)->assertForbidden();

        $this->actingAs($voirSeulement);
        Filament::setTenant($magasin);
        Livewire::test(ListFacturesAchat::class)->assertSuccessful()->assertActionHidden(CreateAction::class);
        Livewire::test(CreateFactureAchat::class)->assertForbidden();

        $this->actingAs($complet);
        Filament::setTenant($magasin);
        Livewire::test(ListFacturesAchat::class)->assertSuccessful()->assertActionVisible(CreateAction::class);
        Livewire::test(CreateFactureAchat::class)->assertSuccessful();

        $this->assertSame(0, FactureAchat::query()->count());
    }

    /**
     * Le fournisseur de la facture est recopié sur les produits reçus : le
     * fournisseur d'une autre société, envoyé par une requête forgée, est
     * refusé et rien ne change, ni sur la facture ni sur le produit.
     */
    public function test_le_fournisseur_d_une_autre_societe_est_refuse_a_la_modification(): void
    {
        $this->ouvrirUneSociete(['nom' => 'Autre boutique']);
        $fournisseurDUneAutreSociete = Fournisseur::factory()->create();
        $this->connecterLeProprietaire();
        $fournisseur = Fournisseur::factory()->create();
        $produit = Produit::factory()->create(['cmup_ht' => 20, 'taux_tva' => 20]);
        $factureAchat = app(ValiderFactureAchatAction::class)->handle(self::auteur(), app(CreerFactureAchatAction::class)->handle(self::auteur(), $fournisseur, [
            ['produit_id' => $produit->id, 'quantite' => 5],
        ], ['date_facture' => '2026-01-15']));

        Livewire::test(EditFactureAchat::class, ['record' => $factureAchat->getRouteKey()])
            ->fillForm(['fournisseur_id' => $fournisseurDUneAutreSociete->id, 'date_facture' => '2026-01-15'])
            ->call('save')
            ->assertHasFormErrors(['fournisseur_id' => 'exists']);

        $this->assertSame($fournisseur->id, $factureAchat->fresh()->fournisseur_id);
        $this->assertSame($fournisseur->id, $produit->fresh()->fournisseur_id);
    }

    /**
     * Sur sa page de modification, seul FactureAchatPolicy::delete() cache
     * le bouton Supprimer : une facture validée, dont le stock est déjà
     * entré, ne se supprime pas.
     */
    public function test_une_facture_dachat_validee_ne_se_supprime_pas_depuis_sa_modification(): void
    {
        $this->connecterLeProprietaire();
        $produit = Produit::factory()->create(['cmup_ht' => 20, 'taux_tva' => 20]);
        $factureAchat = app(ValiderFactureAchatAction::class)->handle(self::auteur(), app(CreerFactureAchatAction::class)->handle(self::auteur(), Fournisseur::factory()->create(), [
            ['produit_id' => $produit->id, 'quantite' => 5],
        ], ['date_facture' => '2026-01-15']));

        Livewire::test(EditFactureAchat::class, ['record' => $factureAchat->getRouteKey()])
            ->assertActionHidden(DeleteAction::class);

        $this->assertFalse(auth()->user()->can('delete', $factureAchat));
    }

    /**
     * Dix câbles reçus sur une ligne -- une facture d'achat n'a qu'une
     * ligne par produit (décision de l'éditeur du 26/10/2026, série 9) --,
     * 4 vendus : l'avoir fournisseur en propose 6, et refuse d'en retourner
     * 10.
     */
    public function test_l_avoir_fournisseur_plafonne_sa_ligne_au_stock_restant(): void
    {
        $this->connecterLeProprietaire();
        $produit = Produit::factory()->create(['nom' => 'Câble USB-C', 'taux_tva' => 20, 'suivi_stock' => true]);
        $factureAchat = app(ValiderFactureAchatAction::class)->handle(self::auteur(), app(CreerFactureAchatAction::class)->handle(self::auteur(), Fournisseur::factory()->create(), [
            ['produit_id' => $produit->id, 'quantite' => 10, 'prix_unitaire_ht' => 20],
        ], ['date_facture' => '2026-01-15']));
        $this->sortirParUneVente($produit, 4);
        $component = Livewire::test(ListFacturesAchat::class)->mountTableAction('avoir_fournisseur', $factureAchat);
        $lignes = $component->get('mountedTableActionsData.0.lignes');
        $this->assertSame([6], array_column(array_values($lignes), 'quantite'));
        $ligne = array_key_first($lignes);

        $component
            ->set("mountedTableActionsData.0.lignes.{$ligne}.quantite", 10)
            ->set('mountedTableActionsData.0.motif', 'Marchandise non conforme')
            ->callMountedTableAction()
            ->assertHasTableActionErrors(["lignes.{$ligne}.quantite"]);

        $this->assertSame(0, AvoirFournisseur::query()->count());
        $this->assertSame(6, $produit->fresh()->stock_quantite);
    }

    /**
     * Le produit d'une réception validée a été archivé : enregistrer sa
     * correction affiche pourquoi elle est refusée, au lieu d'une page
     * d'erreur.
     */
    public function test_corriger_une_reception_dont_le_produit_est_archive_affiche_pourquoi(): void
    {
        $this->connecterLeProprietaire();
        $produit = Produit::factory()->create(['nom' => 'Câble USB-C', 'taux_tva' => 20, 'suivi_stock' => true]);
        $factureAchat = app(ValiderFactureAchatAction::class)->handle(self::auteur(), app(CreerFactureAchatAction::class)->handle(self::auteur(), Fournisseur::factory()->create(), [
            ['produit_id' => $produit->id, 'quantite' => 5, 'prix_unitaire_ht' => 2],
        ], ['date_facture' => '2026-01-15']));
        $produit->delete();

        Livewire::test(EditFactureAchat::class, ['record' => $factureAchat->getRouteKey()])
            ->call('save')
            ->assertNotified('Le produit « Câble USB-C » a été archivé : restaurez-le depuis le catalogue avant de corriger cette facture d\'achat.');

        $this->assertSame(5, Produit::withTrashed()->find($produit->id)->stock_quantite);
    }

    /**
     * Le fournisseur d'une réception validée a été archivé : enregistrer sa
     * correction affiche pourquoi elle est refusée, et le stock ne bouge
     * pas.
     */
    public function test_corriger_une_reception_dont_le_fournisseur_est_archive_affiche_pourquoi(): void
    {
        $this->connecterLeProprietaire();
        $fournisseur = Fournisseur::factory()->create(['nom' => 'Grossiste fermé']);
        $produit = Produit::factory()->create(['taux_tva' => 20, 'suivi_stock' => true]);
        $factureAchat = app(ValiderFactureAchatAction::class)->handle(self::auteur(), app(CreerFactureAchatAction::class)->handle(self::auteur(), $fournisseur, [
            ['produit_id' => $produit->id, 'quantite' => 5, 'prix_unitaire_ht' => 2],
        ], ['date_facture' => '2026-01-15']));
        $this->archiverLeFournisseurDeLaSociete($fournisseur);

        Livewire::test(EditFactureAchat::class, ['record' => $factureAchat->getRouteKey()])
            ->call('save')
            ->assertNotified('Le fournisseur « Grossiste fermé » a été archivé : sa restauration se demande dans l\'espace de la société avant de corriger cette facture d\'achat.');

        $this->assertSame(5, $produit->fresh()->stock_quantite);
    }

    /**
     * Rouverte, la ligne d'un produit archivé depuis la saisie du brouillon
     * reste celle de ce produit : sa référence n'est pas prise pour celle
     * d'un autre. C'est l'enregistrement qui la refuse, avec un message.
     */
    public function test_rouvrir_la_ligne_d_un_produit_archive_n_affiche_aucune_erreur_de_reference(): void
    {
        $this->connecterLeProprietaire();
        $produit = Produit::factory()->create(['nom' => 'Câble USB-C', 'reference' => 'CAB-1', 'taux_tva' => 20]);
        $brouillon = app(CreerFactureAchatAction::class)->handle(self::auteur(), Fournisseur::factory()->create(), [
            ['produit_id' => $produit->id, 'quantite' => 5, 'prix_unitaire_ht' => 2],
        ], ['date_facture' => '2026-01-15']);
        $produit->delete();
        $component = Livewire::test(EditFactureAchat::class, ['record' => $brouillon->getRouteKey()]);
        $cle = array_key_first($component->get('data.lignes'));

        $component
            ->mountFormComponentAction('lignes', 'modifierLaLigne', arguments: ['item' => $cle])
            ->setFormComponentActionData(['quantite' => 4])
            ->callMountedFormComponentAction()
            ->assertHasNoFormComponentActionErrors();

        $component
            ->call('save')
            ->assertNotified('Le produit « Câble USB-C » a été archivé : restaurez-le depuis le catalogue, ou retirez-le de la facture.');
        $this->assertSame(4, $component->get("data.lignes.{$cle}.quantite"));
        $this->assertSame(5, $brouillon->fresh()->lignes->sole()->quantite);
    }

    /**
     * La ligne a lu la fiche du produit à son choix ; un collègue corrige
     * ensuite son nom, son prix de vente et le suivi de son stock dans
     * « Produits ». La facture s'enregistre sans rien remettre de la fiche
     * que la ligne avait lue : sa correction reste.
     */
    public function test_une_ligne_ouverte_avant_une_correction_dans_produits_ne_l_efface_pas(): void
    {
        $this->connecterLeProprietaire();
        $produit = Produit::factory()->create(['nom' => 'Coque iPhone 15', 'prix_vente_ttc' => 15, 'taux_tva' => 20, 'suivi_stock' => true]);
        $page = $this->factureDAchatQuiAchete($produit);

        Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])
            ->fillForm(['nom' => 'Coque iPhone 15 Pro', 'prix_vente_ttc' => '18', 'suivi_stock' => false])
            ->call('save')
            ->assertHasNoFormErrors();
        $page->call('create')->assertHasNoFormErrors();

        $produit->refresh();
        $this->assertSame(['Coque iPhone 15 Pro', '18.00', false], [$produit->nom, $produit->prix_vente_ttc, $produit->suivi_stock]);
        $this->assertSame($produit->id, FactureAchat::query()->sole()->lignes->sole()->produit_id);
    }

    /**
     * Rouvrir un brouillon lit la fiche de chacun de ses produits ; un
     * collègue corrige ensuite un prix de vente. Enregistrer le brouillon
     * pour ses seules notes ne remet pas l'ancien prix.
     */
    public function test_enregistrer_un_brouillon_rouvert_ne_retablit_pas_l_ancienne_fiche(): void
    {
        $this->connecterLeProprietaire();
        $produit = Produit::factory()->create(['nom' => 'Coque iPhone 15', 'prix_vente_ttc' => 15, 'taux_tva' => 20]);
        $brouillon = app(CreerFactureAchatAction::class)->handle(self::auteur(), Fournisseur::factory()->create(), [['produit_id' => $produit->id, 'quantite' => 4, 'prix_unitaire_ht' => '2.10']], ['date_facture' => '2026-01-15']);
        $page = Livewire::test(EditFactureAchat::class, ['record' => $brouillon->getRouteKey()]);

        Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])->fillForm(['prix_vente_ttc' => '18'])->call('save')->assertHasNoFormErrors();
        $page->fillForm(['notes' => 'Livrée en deux colis'])->call('save')->assertHasNoFormErrors();

        $this->assertSame(['18.00', 'Livrée en deux colis'], [$produit->fresh()->prix_vente_ttc, $brouillon->fresh()->notes]);
    }

    /**
     * Une personne qui saisit les achats sans pouvoir modifier les
     * produits ne corrige aucune fiche : le changement de prix qu'un
     * collègue fait pendant qu'elle remplit sa facture ne fait pas refuser
     * celle-ci, et reste.
     */
    public function test_sans_droit_sur_les_produits_une_fiche_changee_entre_temps_ne_refuse_pas_la_facture(): void
    {
        $this->connecterUnMembreQuiSaisitLesAchatsSansDroitProduit();
        $produit = Produit::factory()->create(['nom' => 'Coque iPhone 15', 'prix_vente_ttc' => 15, 'taux_tva' => 20]);
        $page = $this->factureDAchatQuiAchete($produit);

        Produit::query()->findOrFail($produit->id)->update(['prix_vente_ttc' => 18]);
        $page->call('create')->assertHasNoFormErrors();

        $this->assertSame(1, FactureAchat::query()->count());
        $this->assertSame('18.00', $produit->fresh()->prix_vente_ttc);
    }

    /**
     * Le taux de TVA changé dans « Produits » pendant que la facture se
     * remplit n'est ni rétabli par elle ni inscrit une seconde fois au
     * journal des événements : un seul changement, 20 % vers 5,5 %.
     */
    public function test_un_taux_change_dans_produits_n_est_ni_retabli_ni_journalise_par_la_facture(): void
    {
        $this->connecterLeProprietaire();
        $produit = Produit::factory()->create(['nom' => 'Livre de recettes', 'reference' => 'LIV-01', 'prix_vente_ttc' => 15, 'taux_tva' => 20]);
        $page = $this->factureDAchatQuiAchete($produit);

        Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])->fillForm(['taux_tva' => '5.5'])->call('save')->assertHasNoFormErrors();
        $page->call('create')->assertHasNoFormErrors();

        $this->assertSame('5.50', $produit->fresh()->taux_tva);
        $this->assertSame([['20.00', '5.50']], $this->changementsDeTauxJournalises());
    }

    /**
     * La ligne corrige le prix de vente qu'elle a lu, 15,00 € vers
     * 16,00 € ; un collègue l'a entre-temps passé à 18,00 €. La facture
     * est refusée, avec un message qui dit quoi faire, et rien ne
     * s'écrit : la correction du collègue reste.
     */
    public function test_corriger_dans_la_ligne_un_prix_change_entre_temps_est_refuse(): void
    {
        $this->connecterLeProprietaire();
        $produit = Produit::factory()->create(['nom' => 'Coque iPhone 15', 'prix_vente_ttc' => 15, 'taux_tva' => 20]);
        $page = $this->factureDAchatQuiAchete($produit, ['prix_vente_ttc' => '16']);

        Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])->fillForm(['prix_vente_ttc' => '18'])->call('save')->assertHasNoFormErrors();
        $page->call('create')->assertNotified('La fiche du produit « Coque iPhone 15 » a été modifiée depuis que cette ligne l\'a lue : choisissez de nouveau ce produit dans la ligne pour repartir de sa fiche actuelle, puis refaites votre correction.');

        $this->assertSame(0, FactureAchat::query()->count());
        $this->assertSame('18.00', $produit->fresh()->prix_vente_ttc);
    }

    /**
     * La ligne corrige le nom du produit pendant qu'un collègue change son
     * prix : les deux corrections restent.
     */
    public function test_corriger_dans_la_ligne_un_autre_attribut_garde_le_changement_d_un_collegue(): void
    {
        $this->connecterLeProprietaire();
        $produit = Produit::factory()->create(['nom' => 'Coque iPhone 15', 'prix_vente_ttc' => 15, 'taux_tva' => 20]);
        $page = $this->factureDAchatQuiAchete($produit, ['nom' => 'Coque iPhone 15 noire']);

        Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])->fillForm(['prix_vente_ttc' => '18'])->call('save')->assertHasNoFormErrors();
        $page->call('create')->assertHasNoFormErrors();

        $produit->refresh();
        $this->assertSame(['Coque iPhone 15 noire', '18.00'], [$produit->nom, $produit->prix_vente_ttc]);
    }

    /**
     * Une facture d'achat n'a qu'une ligne par produit (décision de
     * l'éditeur du 26/10/2026, série 9) : 10 câbles à 4,00 € HT puis 2
     * offerts à 0,00 € font une ligne de 12 câbles au prix moyen, 3,333333 €
     * HT, dont le HT reste 40,00 € ; la fenêtre le dit dès le choix du
     * produit, et un message après l'ajout. Le même produit au même prix
     * n'ajoute que sa quantité.
     */
    public function test_un_produit_ajoute_de_nouveau_rejoint_sa_ligne_au_prix_moyen(): void
    {
        $this->connecterLeProprietaire();
        $cable = Produit::factory()->create(['nom' => 'Câble USB-C', 'prix_vente_ttc' => '9.90', 'taux_tva' => 20, 'suivi_stock' => true]);
        $chargeur = Produit::factory()->create(['nom' => 'Chargeur', 'prix_vente_ttc' => '19.90', 'taux_tva' => 20, 'suivi_stock' => true]);

        $page = Livewire::test(CreateFactureAchat::class)
            ->fillForm(['fournisseur_id' => Fournisseur::factory()->create()->id, 'date_facture' => '2026-01-15'])
            ->mountFormComponentAction('ajouterUnProduitAction', 'ajouterUnProduit')
            ->setFormComponentActionData(['produit_id' => $cable->id])
            ->setFormComponentActionData(['quantite' => 10, 'prix_unitaire_ht' => '4.00'])
            ->callMountedFormComponentAction()
            ->mountFormComponentAction('ajouterUnProduitAction', 'ajouterUnProduit')
            ->setFormComponentActionData(['produit_id' => $chargeur->id])
            ->setFormComponentActionData(['quantite' => 3, 'prix_unitaire_ht' => '8.00'])
            ->callMountedFormComponentAction()
            ->mountFormComponentAction('ajouterUnProduitAction', 'ajouterUnProduit')
            ->setFormComponentActionData(['produit_id' => $cable->id])
            ->assertSee('Ce produit est déjà sur cette facture d\'achat, qui n\'a qu\'une ligne par produit')
            ->setFormComponentActionData(['quantite' => 2, 'prix_unitaire_ht' => '0'])
            ->callMountedFormComponentAction()
            ->assertHasNoFormComponentActionErrors()
            ->assertNotified('« Câble USB-C » était déjà sur la facture : sa ligne compte désormais 12 articles à 3,333333 € HT, vendus 9,90 € TTC l\'article.');

        $this->assertSame(
            [[$cable->id, 12, '3.333333', null], [$chargeur->id, 3, '8.00', null]],
            array_map(fn (array $ligne): array => [$ligne['produit_id'], $ligne['quantite'], $ligne['prix_unitaire_ht'], $ligne['montant_ht']], array_values($page->get('data.lignes'))),
        );

        $page->mountFormComponentAction('ajouterUnProduitAction', 'ajouterUnProduit')
            ->setFormComponentActionData(['produit_id' => $chargeur->id])
            ->setFormComponentActionData(['quantite' => 1, 'prix_unitaire_ht' => '8.00'])
            ->callMountedFormComponentAction()
            ->call('create')
            ->assertHasNoFormErrors();

        $this->assertSame(
            [['Câble USB-C', 12, '3.333333', '40.00'], ['Chargeur', 4, '8.00', '32.00']],
            FactureAchat::query()->sole()->lignes->map(fn (LigneAchat $ligne): array => [$ligne->description, $ligne->quantite, $ligne->prix_unitaire_ht, $ligne->montant_ht])->all(),
        );
    }

    /**
     * Avec le barème du magasin (5,00 € de bénéfice HT jusqu'à 99,00 €),
     * 10 câbles à 4,00 € HT font proposer 10,80 € TTC ; 2 câbles offerts à
     * 0,00 € HT les rejoignent au prix moyen de 3,333333 € HT, et le barème
     * propose le prix de vente de ce prix moyen, 10,00 € TTC, jamais celui
     * des seuls articles offerts (6,00 €). La fiche du câble se vend 10,00 €
     * une fois le brouillon enregistré, et l'avis le dit.
     */
    public function test_avec_le_bareme_le_produit_ajoute_de_nouveau_prend_le_prix_de_vente_du_prix_moyen(): void
    {
        $this->connecterLeProprietaire()->update([
            'prix_vente_automatique' => true,
            'bareme_prix_vente' => new BaremePrixDeVente([['jusqu_a' => 9900, 'benefice' => 500]], null, ArrondiDuPrixDeVente::Aucun),
        ]);
        $cable = Produit::factory()->create(['nom' => 'Câble', 'prix_vente_ttc' => '15.00', 'taux_tva' => 20, 'suivi_stock' => true]);

        $page = Livewire::test(CreateFactureAchat::class)
            ->fillForm(['fournisseur_id' => Fournisseur::factory()->create()->id, 'date_facture' => '2026-01-15'])
            ->mountFormComponentAction('ajouterUnProduitAction', 'ajouterUnProduit')
            ->setFormComponentActionData(['produit_id' => $cable->id])
            ->setFormComponentActionData(['quantite' => 10, 'prix_unitaire_ht' => '4.00'])
            ->assertFormComponentActionDataSet(['prix_vente_ttc' => '10.80'])
            ->callMountedFormComponentAction()
            ->mountFormComponentAction('ajouterUnProduitAction', 'ajouterUnProduit')
            ->setFormComponentActionData(['produit_id' => $cable->id])
            ->assertFormComponentActionDataSet(['prix_vente_ttc' => '10.80', 'prix_unitaire_ht' => '4.00'])
            ->setFormComponentActionData(['quantite' => 2, 'prix_unitaire_ht' => '0'])
            ->assertFormComponentActionDataSet(['prix_vente_ttc' => '10.00'])
            ->assertSee('bénéfice 5,00 € HT par article, au prix d\'achat moyen de la ligne')
            ->callMountedFormComponentAction()
            ->assertHasNoFormComponentActionErrors()
            ->assertNotified('« Câble » était déjà sur la facture : sa ligne compte désormais 12 articles à 3,333333 € HT, vendus 10,00 € TTC l\'article.');

        $this->assertSame([[12, '3.333333', '10.00']], array_map(
            fn (array $ligne): array => [$ligne['quantite'], $ligne['prix_unitaire_ht'], $ligne['produit']['prix_vente_ttc']],
            array_values($page->get('data.lignes')),
        ));

        $page->call('create')->assertHasNoFormErrors();

        $this->assertSame('10.00', $cable->fresh()->prix_vente_ttc);
    }

    /**
     * Sans barème, la fiche corrigée par la première ligne (prix de vente
     * passé de 15,00 € à 20,00 €, nom complété) est celle que reprend la
     * fenêtre quand le produit est ajouté de nouveau, et celle que garde la
     * ligne réunie : rien ne revient en silence à la fiche de la base.
     */
    public function test_la_fiche_corrigee_par_la_premiere_ligne_est_gardee_apres_la_reunion(): void
    {
        $this->connecterLeProprietaire();
        $cable = Produit::factory()->create(['nom' => 'Câble', 'prix_vente_ttc' => '15.00', 'taux_tva' => 20, 'suivi_stock' => true]);

        $page = Livewire::test(CreateFactureAchat::class)
            ->fillForm(['fournisseur_id' => Fournisseur::factory()->create()->id, 'date_facture' => '2026-01-15'])
            ->mountFormComponentAction('ajouterUnProduitAction', 'ajouterUnProduit')
            ->setFormComponentActionData(['produit_id' => $cable->id])
            ->setFormComponentActionData(['quantite' => 10, 'prix_unitaire_ht' => '4.00', 'prix_vente_ttc' => '20', 'nom' => 'Câble USB-C 2 m'])
            ->callMountedFormComponentAction()
            ->mountFormComponentAction('ajouterUnProduitAction', 'ajouterUnProduit')
            ->setFormComponentActionData(['produit_id' => $cable->id])
            ->assertFormComponentActionDataSet(['prix_vente_ttc' => '20.00', 'nom' => 'Câble USB-C 2 m'])
            ->setFormComponentActionData(['quantite' => 2, 'prix_unitaire_ht' => '0'])
            ->callMountedFormComponentAction()
            ->assertHasNoFormComponentActionErrors()
            ->assertNotified('« Câble USB-C 2 m » était déjà sur la facture : sa ligne compte désormais 12 articles à 3,333333 € HT, vendus 20,00 € TTC l\'article.');

        $page->call('create')->assertHasNoFormErrors();

        $this->assertSame(['Câble USB-C 2 m', '20.00'], [$cable->fresh()->nom, $cable->fresh()->prix_vente_ttc]);
        $this->assertSame([12], FactureAchat::query()->sole()->lignes->pluck('quantite')->all());
    }

    /**
     * Une ligne ne prend pas le produit d'une autre ligne : « Modifier » la
     * refuse, avec la raison, et la fenêtre reste ouverte ; les lignes ne
     * changent pas.
     */
    public function test_une_ligne_modifiee_ne_prend_pas_le_produit_d_une_autre_ligne(): void
    {
        $this->connecterLeProprietaire();
        $cable = Produit::factory()->create(['nom' => 'Câble USB-C', 'prix_vente_ttc' => '9.90', 'taux_tva' => 20, 'suivi_stock' => true]);
        $chargeur = Produit::factory()->create(['nom' => 'Chargeur', 'prix_vente_ttc' => '19.90', 'taux_tva' => 20, 'suivi_stock' => true]);
        $page = $this->factureDAchatQuiAchete($cable, ['prix_unitaire_ht' => '4.00'])
            ->mountFormComponentAction('ajouterUnProduitAction', 'ajouterUnProduit')
            ->setFormComponentActionData(['produit_id' => $chargeur->id])
            ->setFormComponentActionData(['quantite' => 1, 'prix_unitaire_ht' => '8.00'])
            ->callMountedFormComponentAction();
        $avant = $page->get('data.lignes');
        $ligneDuChargeur = array_keys($avant)[1];

        $page->mountFormComponentAction('lignes', 'modifierLaLigne', ['item' => $ligneDuChargeur])
            ->setFormComponentActionData(['produit_id' => $cable->id])
            ->callMountedFormComponentAction()
            ->assertNotified('« Câble USB-C » est déjà sur une autre ligne de cette facture d\'achat : modifiez cette ligne-là, une facture d\'achat n\'a qu\'une ligne par produit.')
            ->assertFormComponentActionMounted('lignes', 'modifierLaLigne');

        $this->assertSame(array_column(array_values($avant), 'produit_id'), array_column(array_values($page->get('data.lignes')), 'produit_id'));
    }

    /**
     * Une requête forgée qui écrit autrement l'identifiant d'un produit
     * déjà sur la facture (« +12 », que la base lit comme 12) ne lui donne
     * pas une seconde ligne : l'enregistrement compare les produits lus en
     * base et refuse, avec la raison ; rien n'est enregistré.
     */
    public function test_un_produit_force_sous_un_identifiant_ecrit_autrement_n_a_toujours_qu_une_ligne(): void
    {
        $this->connecterLeProprietaire();
        $cable = Produit::factory()->create(['nom' => 'Câble USB-C', 'prix_vente_ttc' => '9.90', 'taux_tva' => 20, 'suivi_stock' => true]);
        $chargeur = Produit::factory()->create(['nom' => 'Chargeur', 'prix_vente_ttc' => '19.90', 'taux_tva' => 20, 'suivi_stock' => true]);
        $page = $this->factureDAchatQuiAchete($cable, ['prix_unitaire_ht' => '4.00'])
            ->mountFormComponentAction('ajouterUnProduitAction', 'ajouterUnProduit')
            ->setFormComponentActionData(['produit_id' => $chargeur->id])
            ->setFormComponentActionData(['quantite' => 1, 'prix_unitaire_ht' => '8.00'])
            ->callMountedFormComponentAction();
        $ligneDuChargeur = array_keys($page->get('data.lignes'))[1];

        $page->set("data.lignes.{$ligneDuChargeur}.produit_id", '+'.$cable->id)
            ->call('create')
            ->assertNotified('« Câble USB-C » figure sur deux lignes : une facture d\'achat n\'a qu\'une ligne par produit. Faites-en une seule ligne de la quantité totale, au prix moyen si le fournisseur le facture à deux prix.');

        $this->assertSame(0, FactureAchat::query()->count());
    }

    /**
     * La page de création d'une facture d'achat, avec une ligne qui achète
     * 4 de ce produit, choisi dans le catalogue, puis corrigé comme
     * l'indique $corrections.
     *
     * @param  array<string, mixed>  $corrections
     */
    private function factureDAchatQuiAchete(Produit $produit, array $corrections = []): Testable
    {
        return Livewire::test(CreateFactureAchat::class)
            ->fillForm(['fournisseur_id' => Fournisseur::factory()->create()->id, 'date_facture' => '2026-01-15'])
            ->mountFormComponentAction('ajouterUnProduitAction', 'ajouterUnProduit')
            ->setFormComponentActionData(['produit_id' => $produit->id])
            ->setFormComponentActionData([...$corrections, 'quantite' => 4])
            ->callMountedFormComponentAction()
            ->assertHasNoFormComponentActionErrors();
    }

    /**
     * Les changements de taux de TVA inscrits au journal des événements
     * du magasin (JET 270), chacun [ancienne valeur, nouvelle valeur].
     *
     * @return list<array{0: string, 1: string}>
     */
    private function changementsDeTauxJournalises(): array
    {
        return EnregistrementFiscal::query()
            ->where('type', (string) CodeEvenement::ParametreDeConformite->value)
            ->orderBy('sequence')
            ->get()
            ->map(fn (EnregistrementFiscal $evenement): array => $evenement->contenuSigne()['donnees']['details'])
            ->filter(fn (array $details): bool => $details['parametre'] === 'taux_tva')
            ->map(fn (array $details): array => [$details['ancienne_valeur'], $details['nouvelle_valeur']])
            ->values()
            ->all();
    }

    private function connecterLeProprietaire(): Magasin
    {
        $proprietaire = User::factory()->create();
        $magasin = $this->ouvrirUneSociete(['nom' => 'Ma Boutique'], $proprietaire);
        $this->actingAs($proprietaire);
        Filament::setTenant($magasin);

        return $magasin;
    }

    /**
     * Un observateur à qui le propriétaire a confié la saisie des achats,
     * sans aucun droit de créer ou de modifier les produits.
     */
    private function connecterUnMembreQuiSaisitLesAchatsSansDroitProduit(): void
    {
        $magasin = $this->ouvrirUneSociete(['nom' => 'Ma Boutique']);
        $membre = $this->membre($magasin, RoleMagasin::Observateur, [...RoleMagasin::Observateur->permissionsParDefaut(TypeDActivite::Commerce), PermissionRegistry::FACTURE_ACHAT_CREER], [
            'name' => 'Léa', 'email' => 'lea@example.test',
        ]);
        $this->actingAs($membre);
        Filament::setTenant($magasin);
    }
}
