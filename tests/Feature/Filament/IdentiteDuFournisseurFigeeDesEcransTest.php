<?php

namespace Tests\Feature\Filament;

use App\Domain\Achats\Models\AvoirFournisseur;
use App\Domain\Achats\Models\FactureAchat;
use App\Domain\Contacts\Models\Fournisseur;
use App\Domain\Tenancy\Models\Magasin;
use App\Filament\App\Resources\AvoirFournisseurResource\Pages\ListAvoirsFournisseur;
use App\Filament\App\Resources\AvoirFournisseurResource\Pages\ViewAvoirFournisseur;
use App\Filament\App\Resources\FactureAchatResource\Pages\ListFacturesAchat;
use App\Filament\App\Resources\FactureAchatResource\Pages\ViewFactureAchat;
use Filament\Forms\Components\Select;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Livewire\Livewire;
use Tests\TestCase;

/**
 * Les écrans d'un achat validé et d'un avoir fournisseur montrent le
 * fournisseur tel que l'achat l'a figé à sa validation (voir
 * FactureAchat::copieFournisseur()), jamais la fiche telle qu'un autre
 * magasin de la société l'a modifiée depuis ; un brouillon, qui n'a rien
 * figé, montre la fiche. La recherche des listes et du choix d'une facture
 * d'achat à créditer suit la même règle. Les fournisseurs d'une autre
 * société n'y paraissent jamais.
 *
 * La société « Lyon » a deux magasins, « Lyon 1 » et « Lyon 2 » ; la société
 * « Marseille » en a un. Le fournisseur « Grossiste Lyonnais » est créé dans
 * « Lyon 1 », acheté (un achat validé, son avoir fournisseur et un
 * brouillon) dans « Lyon 1 », puis le responsable de « Lyon 2 » le renomme
 * « Grossiste du Rhône » et change son SIRET.
 */
class IdentiteDuFournisseurFigeeDesEcransTest extends TestCase
{
    use RefreshDatabase;

    private const ANCIEN_NOM = 'Grossiste Lyonnais';

    private const NOUVEAU_NOM = 'Grossiste du Rhône';

    private const ANCIEN_SIRET = '73282932000074';

    private const NOUVEAU_SIRET = '35600000000048';

    private const NOM_DE_MARSEILLE = 'Épicerie Marseillaise';

    private Magasin $lyon1;

    private Magasin $lyon2;

    private Magasin $marseille;

    private Fournisseur $fournisseur;

    private FactureAchat $valide;

    private FactureAchat $brouillon;

    private AvoirFournisseur $avoir;

    private FactureAchat $deMarseille;

    protected function setUp(): void
    {
        parent::setUp();
        $this->travelTo(self::aParis('2026-10-09 10:00:00'));
        $this->lyon1 = $this->ouvrirUneSociete(['nom' => 'Lyon 1']);
        $this->lyon2 = $this->ouvrirUnAutreMagasin($this->lyon1, ['nom' => 'Lyon 2']);
        $this->marseille = $this->ouvrirUneSociete(['nom' => 'Marseille']);
        $this->fournisseur = $this->fournisseurCreeDans($this->lyon1, ['nom' => self::ANCIEN_NOM, 'siret' => self::ANCIEN_SIRET, 'pays' => 'FR']);
        $this->valide = $this->achatChez($this->lyon1, $this->fournisseur, '10.00', '2026-10-01', true, 3);
        $this->avoir = $this->avoirFournisseurSur($this->valide, 1);
        $this->deMarseille = $this->achatChez($this->marseille, $this->fournisseurCreeDans($this->marseille, ['nom' => self::NOM_DE_MARSEILLE, 'pays' => 'FR']), '5.00');

        $this->fournisseurModifiePar(self::responsableDeTest($this->lyon2), $this->lyon2, $this->fournisseur, ['nom' => self::NOUVEAU_NOM, 'siret' => self::NOUVEAU_SIRET]);
        $this->brouillon = $this->achatChez($this->lyon1, $this->fournisseur, '7.00', '2026-10-03', false);
        $this->dansLeMagasin($this->lyon1, $this->proprietaireDe($this->lyon1));
    }

    /**
     * La fiche a bien changé de nom et de SIRET dans la société, et la
     * copie de l'achat validé et de son avoir garde l'ancienne identité :
     * le point de départ de chaque test ci-dessous.
     */
    public function test_la_fiche_a_change_et_la_copie_de_l_achat_valide_et_de_son_avoir_garde_l_ancienne_identite(): void
    {
        $fiche = Fournisseur::query()->findOrFail($this->fournisseur->id);
        $this->assertSame([self::NOUVEAU_NOM, self::NOUVEAU_SIRET], [$fiche->nom, $fiche->siret]);

        $valide = FactureAchat::query()->findOrFail($this->valide->id);
        $this->assertSame([self::ANCIEN_NOM, self::ANCIEN_SIRET], [$valide->copieFournisseur()->nom, $valide->copieFournisseur()->siret]);
        $avoir = AvoirFournisseur::query()->findOrFail($this->avoir->id);
        $this->assertSame([self::ANCIEN_NOM, self::ANCIEN_SIRET], [$avoir->copieFournisseur()->nom, $avoir->copieFournisseur()->siret]);

        $brouillon = FactureAchat::query()->findOrFail($this->brouillon->id);
        $this->assertSame([self::NOUVEAU_NOM, self::NOUVEAU_SIRET], [$brouillon->copieFournisseur()->nom, $brouillon->copieFournisseur()->siret]);
    }

    /**
     * La fiche d'un achat validé dit l'ancien nom, jamais le nouveau ; celle
     * d'un brouillon dit le nouveau.
     */
    public function test_la_fiche_d_un_achat_valide_montre_le_fournisseur_fige_et_celle_d_un_brouillon_la_fiche(): void
    {
        Livewire::test(ViewFactureAchat::class, ['record' => $this->valide->getRouteKey()])
            ->assertSuccessful()
            ->assertSee(self::ANCIEN_NOM)
            ->assertDontSee(self::NOUVEAU_NOM)
            ->assertDontSee(self::NOM_DE_MARSEILLE);

        Livewire::test(ViewFactureAchat::class, ['record' => $this->brouillon->getRouteKey()])
            ->assertSuccessful()
            ->assertSee(self::NOUVEAU_NOM)
            ->assertDontSee(self::ANCIEN_NOM)
            ->assertDontSee(self::NOM_DE_MARSEILLE);
    }

    /**
     * La fiche d'un avoir fournisseur dit le fournisseur de sa facture
     * d'achat tel qu'il a été figé.
     */
    public function test_la_fiche_d_un_avoir_fournisseur_montre_le_fournisseur_fige_de_sa_facture_d_achat(): void
    {
        Livewire::test(ViewAvoirFournisseur::class, ['record' => $this->avoir->getRouteKey()])
            ->assertSuccessful()
            ->assertSee(self::ANCIEN_NOM)
            ->assertDontSee(self::NOUVEAU_NOM)
            ->assertDontSee(self::NOM_DE_MARSEILLE);
    }

    /**
     * La colonne « Fournisseur » de la liste des factures d'achat montre le
     * nom figé d'un achat validé et celui de la fiche pour un brouillon ; la
     * liste ne montre aucun fournisseur d'une autre société.
     */
    public function test_la_liste_des_factures_d_achat_montre_le_nom_fige_et_celui_de_la_fiche_d_un_brouillon(): void
    {
        Livewire::test(ListFacturesAchat::class)
            ->assertTableColumnStateSet('fournisseur.nom', self::ANCIEN_NOM, $this->valide)
            ->assertTableColumnStateSet('fournisseur.nom', self::NOUVEAU_NOM, $this->brouillon)
            ->assertCanSeeTableRecords([$this->valide, $this->brouillon])
            ->assertCanNotSeeTableRecords([$this->deMarseille])
            ->assertDontSee(self::NOM_DE_MARSEILLE);
    }

    /**
     * La colonne « Fournisseur » de la liste des avoirs fournisseur montre
     * le nom figé de la facture d'achat.
     */
    public function test_la_liste_des_avoirs_fournisseur_montre_le_nom_fige(): void
    {
        Livewire::test(ListAvoirsFournisseur::class)
            ->assertTableColumnStateSet('factureAchat.fournisseur.nom', self::ANCIEN_NOM, $this->avoir)
            ->assertCanSeeTableRecords([$this->avoir])
            ->assertDontSee(self::NOUVEAU_NOM)
            ->assertDontSee(self::NOM_DE_MARSEILLE);
    }

    /**
     * La recherche de la liste des factures d'achat trouve un achat validé
     * par l'ancien nom, et jamais par le nouveau ; un brouillon par le
     * nom de sa fiche, et jamais par l'ancien ; sans tenir compte de la
     * casse ni des accents ; un nom d'une autre société ne trouve rien.
     */
    public function test_la_recherche_des_factures_d_achat_trouve_l_achat_valide_par_le_nom_fige_et_le_brouillon_par_celui_de_la_fiche(): void
    {
        Livewire::test(ListFacturesAchat::class)
            ->searchTable('Lyonnais')
            ->assertCanSeeTableRecords([$this->valide])
            ->assertCanNotSeeTableRecords([$this->brouillon, $this->deMarseille])
            ->searchTable('grossiste lyonnais')
            ->assertCanSeeTableRecords([$this->valide])
            ->assertCanNotSeeTableRecords([$this->brouillon])
            ->searchTable('Rhône')
            ->assertCanSeeTableRecords([$this->brouillon])
            ->assertCanNotSeeTableRecords([$this->valide, $this->deMarseille])
            ->searchTable('rhone')
            ->assertCanSeeTableRecords([$this->brouillon])
            ->assertCanNotSeeTableRecords([$this->valide])
            ->searchTable('Marseillaise')
            ->assertCanNotSeeTableRecords([$this->valide, $this->brouillon, $this->deMarseille])
            ->searchTable('Grossiste')
            ->assertCanSeeTableRecords([$this->valide, $this->brouillon])
            ->assertCanNotSeeTableRecords([$this->deMarseille]);
    }

    /**
     * La recherche de la liste des avoirs fournisseur trouve l'avoir par le
     * nom figé de sa facture d'achat, jamais par le nouveau nom de la
     * fiche.
     */
    public function test_la_recherche_des_avoirs_fournisseur_trouve_l_avoir_par_le_nom_fige(): void
    {
        Livewire::test(ListAvoirsFournisseur::class)
            ->searchTable('Lyonnais')
            ->assertCanSeeTableRecords([$this->avoir])
            ->searchTable('lyonnais')
            ->assertCanSeeTableRecords([$this->avoir])
            ->searchTable('Rhône')
            ->assertCanNotSeeTableRecords([$this->avoir])
            ->searchTable('Marseillaise')
            ->assertCanNotSeeTableRecords([$this->avoir]);
    }

    /**
     * Le choix de la facture d'achat à créditer propose chaque achat validé
     * sous le nom figé de son fournisseur, le trouve par ce nom et non par
     * le nouveau, et ne propose ni ne trouve aucun achat d'une autre société.
     */
    public function test_le_choix_de_la_facture_d_achat_a_crediter_lit_le_nom_fige(): void
    {
        Livewire::test(ListAvoirsFournisseur::class)
            ->mountAction('creer_avoir_fournisseur')
            ->assertFormFieldExists('facture_achat_id', 'mountedActionForm', function (Select $champ): bool {
                $options = $champ->getOptions();

                return array_keys($options) === [$this->valide->id]
                    && str_contains((string) $options[$this->valide->id], self::ANCIEN_NOM)
                    && ! str_contains((string) $options[$this->valide->id], self::NOUVEAU_NOM)
                    && array_keys($champ->getSearchResults('Lyonnais')) === [$this->valide->id]
                    && $champ->getSearchResults('Rhône') === []
                    && $champ->getSearchResults('Marseillaise') === [];
            });
    }

    /**
     * Aucun nom d'un fournisseur d'une autre société ne paraît dans les
     * listes ni dans les fiches du magasin : le fournisseur de « Marseille »
     * est inconnu de « Lyon 1 », même par la recherche.
     */
    public function test_aucun_fournisseur_d_une_autre_societe_ne_parait_dans_les_ecrans_d_achat(): void
    {
        foreach ([ListFacturesAchat::class, ListAvoirsFournisseur::class] as $liste) {
            Livewire::test($liste)->assertSuccessful()->assertDontSee(self::NOM_DE_MARSEILLE)->searchTable('Marseillaise')->assertDontSee(self::NOM_DE_MARSEILLE);
        }

        $this->dansLeMagasin($this->marseille, $this->proprietaireDe($this->marseille));

        Livewire::test(ListFacturesAchat::class)
            ->assertCanSeeTableRecords([$this->deMarseille])
            ->assertCanNotSeeTableRecords([$this->valide, $this->brouillon])
            ->assertDontSee(self::ANCIEN_NOM)
            ->assertDontSee(self::NOUVEAU_NOM);
    }
}
