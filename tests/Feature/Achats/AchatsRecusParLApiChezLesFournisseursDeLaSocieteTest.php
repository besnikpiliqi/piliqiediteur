<?php

namespace Tests\Feature\Achats;

use App\Domain\Achats\Actions\CreerFactureAchatAction;
use App\Domain\Achats\Actions\ValiderFactureAchatAction;
use App\Domain\Achats\Enums\SourceFactureAchat;
use App\Domain\Achats\Enums\StatutFactureAchat;
use App\Domain\Catalogue\Models\Produit;
use App\Domain\Contacts\Models\Fournisseur;
use App\Domain\Tenancy\Models\Magasin;
use App\Domain\Tenancy\Services\TenantContext;
use Illuminate\Foundation\Testing\RefreshDatabase;
use LogicException;
use Tests\TestCase;

/**
 * Un achat reçu par l'API (source « api », sans pièce ni date de facture
 * du fournisseur) chez un fournisseur de la société suit les mêmes règles
 * qu'une saisie à la main : le fournisseur est de la société, créé dans
 * n'importe lequel de ses magasins, et jamais celui d'une autre société,
 * que le fournisseur ait été chargé là-bas ou ailleurs.
 */
class AchatsRecusParLApiChezLesFournisseursDeLaSocieteTest extends TestCase
{
    use RefreshDatabase;

    /**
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
     * Le fournisseur créé dans « Lyon 1 » est celui de l'achat reçu par
     * l'API dans « Lyon 2 » : l'achat se crée, se valide, et le produit de
     * « Lyon 2 » a ce fournisseur.
     */
    public function test_un_achat_recu_par_l_api_chez_un_fournisseur_cree_dans_un_autre_magasin_de_la_societe_se_valide(): void
    {
        $fournisseur = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais']);
        app(TenantContext::class)->set($this->lyon2);
        $produit = Produit::factory()->create();

        $achat = app(CreerFactureAchatAction::class)->handle(self::auteur(), $fournisseur, [['produit_id' => $produit->id, 'quantite' => 2, 'prix_unitaire_ht' => 5]], ['source' => SourceFactureAchat::Api]);

        $this->assertSame([$fournisseur->id, $this->lyon2->id, SourceFactureAchat::Api], [$achat->fournisseur_id, $achat->magasin_id, $achat->source]);

        $validee = app(ValiderFactureAchatAction::class)->handle(self::auteur(), $achat);

        $this->assertSame(StatutFactureAchat::Validee, $validee->statut);
        $this->assertSame($fournisseur->id, $produit->fresh()?->fournisseur_id);
    }

    /**
     * Le fournisseur d'une autre société, chargé là-bas ou reçu avec son
     * societe_id changé en mémoire, est refusé sans rien écrire.
     */
    public function test_un_achat_recu_par_l_api_chez_le_fournisseur_d_une_autre_societe_est_refuse_sans_rien_ecrire(): void
    {
        $etranger = $this->fournisseurCreeDans($this->marseille, ['nom' => 'Grossiste Marseillais']);
        app(TenantContext::class)->set($this->lyon1);
        $produit = Produit::factory()->create();
        $lignes = [['produit_id' => $produit->id, 'quantite' => 2, 'prix_unitaire_ht' => 5]];
        $creer = fn (Fournisseur $fournisseur) => app(CreerFactureAchatAction::class)->handle(self::auteur(), $fournisseur, $lignes, ['source' => SourceFactureAchat::Api]);

        $avant = $this->instantaneDesTables(...self::TABLES_DES_ACHATS);
        $this->assertThrows(fn () => $creer($etranger), LogicException::class, Fournisseur::REFUS_AUTRE_SOCIETE);

        $etranger->setAttribute('societe_id', $this->lyon1->societe_id);
        $this->assertThrows(fn () => $creer($etranger), LogicException::class, Fournisseur::REFUS_AUTRE_SOCIETE);

        $this->assertSame($avant, $this->instantaneDesTables(...self::TABLES_DES_ACHATS));
    }
}
