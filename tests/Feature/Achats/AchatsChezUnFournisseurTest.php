<?php

namespace Tests\Feature\Achats;

use App\Domain\Achats\Enums\StatutAvoirFournisseur;
use App\Domain\Achats\Enums\StatutFactureAchat;
use App\Domain\Achats\Models\FactureAchat;
use App\Domain\Achats\Models\TauxFactureAchat;
use App\Domain\Achats\Services\AchatsChezUnFournisseur;
use App\Domain\Authorization\AutorisationsSociete;
use App\Domain\Contacts\Models\Fournisseur;
use App\Domain\Facturation\Services\CalculateurLigne;
use App\Domain\Tenancy\Enums\Territoire;
use App\Domain\Tenancy\Models\Magasin;
use App\Domain\Tenancy\Services\TenantContext;
use Illuminate\Database\Eloquent\ModelNotFoundException;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Tests\TestCase;

/**
 * Les achats et les avoirs fournisseur d'un fournisseur de la société, tels
 * que les deux fiches le lisent (voir AchatsChezUnFournisseur) : dans un
 * magasin, ceux de ce magasin seulement ; dans l'espace de la société, un
 * total par magasin de la portée de la personne connectée, en centimes
 * entiers additionnés à partir des montants enregistrés, jamais une autre
 * société et jamais un magasin hors de la portée.
 *
 * La société « Lyon » a deux magasins, « Lyon 1 » et « Lyon 2 » ; la société
 * « Marseille » en a un.
 */
class AchatsChezUnFournisseurTest extends TestCase
{
    use RefreshDatabase;

    private Magasin $lyon1;

    private Magasin $lyon2;

    private Magasin $marseille;

    private Fournisseur $fournisseur;

    protected function setUp(): void
    {
        parent::setUp();
        $this->travelTo(self::aParis('2026-10-09 10:00:00'));
        $this->lyon1 = $this->ouvrirUneSociete(['nom' => 'Lyon 1']);
        $this->lyon2 = $this->ouvrirUnAutreMagasin($this->lyon1, ['nom' => 'Lyon 2']);
        $this->marseille = $this->ouvrirUneSociete(['nom' => 'Marseille']);
        $this->fournisseur = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais']);
        app(TenantContext::class)->clear();
    }

    /**
     * Lyon 1 : deux achats validés (100,01 € et 0,02 € HT) et un brouillon
     * de 500,00 € ; Lyon 2 : un achat validé de 20,00 € HT, dont 10,00 €
     * retournés par un avoir émis et 5,00 € par un avoir en brouillon, et un
     * brouillon de 7,00 € ; Marseille : un achat chez un fournisseur de même
     * nom et de même SIRET, que rien ne compte.
     */
    private function lesAchats(): void
    {
        $this->achatChez($this->lyon1, $this->fournisseur, '100.01', '2026-10-01');
        $this->achatChez($this->lyon1, $this->fournisseur, '0.02', '2026-10-05');
        $this->achatChez($this->lyon1, $this->fournisseur, '500.00', '2026-10-06', false);
        $valide = $this->achatChez($this->lyon2, $this->fournisseur, '1.00', '2026-10-02', true, 20);
        $this->avoirFournisseurSur($valide, 10);
        $this->avoirFournisseurSur($valide, 5, false);
        $this->achatChez($this->lyon2, $this->fournisseur, '7.00', '2026-10-03', false);
        $homonyme = $this->fournisseurCreeDans($this->marseille, ['nom' => $this->fournisseur->nom, 'siret' => '73282932000074']);
        $this->achatChez($this->marseille, $homonyme, '999.00', '2026-10-04');
    }

    private function service(): AchatsChezUnFournisseur
    {
        return app(AchatsChezUnFournisseur::class);
    }

    /**
     * @param  list<array{magasin: Magasin, achats: int, achats_ht: int, avoirs: int, avoirs_ht: int, dernier_achat: string|null}>  $lignes
     * @return list<array{string, int, int, int, int, string|null}>
     */
    private static function sansLeModele(array $lignes): array
    {
        return array_map(fn (array $ligne): array => [$ligne['magasin']->nom, $ligne['achats'], $ligne['achats_ht'], $ligne['avoirs'], $ligne['avoirs_ht'], $ligne['dernier_achat']], $lignes);
    }

    /**
     * Dans « Lyon 2 », la fiche ne lit que les achats et les avoirs de
     * « Lyon 2 », brouillons compris, du plus récent au plus ancien ; le
     * total ne compte que l'achat validé et l'avoir émis, en centimes.
     */
    public function test_dans_le_magasin_ne_rend_que_les_achats_et_avoirs_de_ce_magasin(): void
    {
        $this->lesAchats();

        $lus = app(TenantContext::class)->runAs($this->lyon2, fn (): array => $this->service()->dansLeMagasin($this->fournisseur));

        $this->assertSame(
            [[StatutFactureAchat::Brouillon, '2026-10-03', 700], [StatutFactureAchat::Validee, '2026-10-02', 2000]],
            array_map(fn (array $ligne): array => [$ligne['statut'], $ligne['jour'], $ligne['ht']], $lus['achats']),
        );
        $this->assertSame([StatutAvoirFournisseur::Emise, StatutAvoirFournisseur::Brouillon], array_map(fn (array $ligne): StatutAvoirFournisseur => $ligne['statut'], array_reverse($lus['avoirs'])));
        $this->assertSame([1000, 500], array_map(fn (array $ligne): int => $ligne['ht'], array_reverse($lus['avoirs'])));
        $this->assertSame([2000, 1000], [$lus['total_achats_ht'], $lus['total_avoirs_ht']]);
        $this->assertSame(2400, $lus['total_achats_ttc']);
        $this->assertSame(1200, $lus['total_avoirs_ttc']);
    }

    /**
     * Dans « Lyon 1 », rien de « Lyon 2 » : le total des achats est celui de
     * ses deux achats validés, le brouillon n'y compte pas, et aucun avoir.
     */
    public function test_le_total_de_lyon_1_ne_compte_ni_le_brouillon_ni_lyon_2(): void
    {
        $this->lesAchats();

        $lus = app(TenantContext::class)->runAs($this->lyon1, fn (): array => $this->service()->dansLeMagasin($this->fournisseur));

        $this->assertCount(3, $lus['achats']);
        $this->assertSame([], $lus['avoirs']);
        $this->assertSame([10003, 0], [$lus['total_achats_ht'], $lus['total_avoirs_ht']]);
    }

    /**
     * Le propriétaire lit un total par magasin de sa société, dans l'ordre
     * des noms, en centimes entiers : seuls les achats validés et les
     * avoirs émis comptent, et le jour du dernier achat est celui du dernier
     * achat validé.
     */
    public function test_par_magasin_compte_les_achats_valides_et_les_avoirs_emis_de_chaque_magasin_en_centimes(): void
    {
        $this->lesAchats();
        $societe = $this->lyon1->societe;

        $lignes = app(TenantContext::class)->runAsSociete($societe, fn (): array => $this->service()->parMagasin($this->proprietaireDe($this->lyon1), $societe, $this->fournisseur));

        $this->assertSame([
            ['Lyon 1', 2, 10003, 0, 0, '2026-10-05'],
            ['Lyon 2', 1, 2000, 1, 1000, '2026-10-02'],
        ], self::sansLeModele($lignes));
    }

    /**
     * Un magasin où rien ne s'est acheté reste une ligne de zéros, sans jour.
     */
    public function test_un_magasin_sans_achat_est_une_ligne_de_zeros(): void
    {
        $this->achatChez($this->lyon1, $this->fournisseur, '12.50', '2026-10-01');
        $societe = $this->lyon1->societe;

        $lignes = app(TenantContext::class)->runAsSociete($societe, fn (): array => $this->service()->parMagasin($this->proprietaireDe($this->lyon1), $societe, $this->fournisseur));

        $this->assertSame([
            ['Lyon 1', 1, 1250, 0, 0, '2026-10-01'],
            ['Lyon 2', 0, 0, 0, 0, null],
        ], self::sansLeModele($lignes));
    }

    /**
     * Un administrateur affecté à « Lyon 1 » seul ne lit que « Lyon 1 » : ni
     * le nom, ni le nombre, ni le montant de « Lyon 2 » ; un administrateur
     * de tous les magasins lit les deux ; un administrateur affecté à
     * « Lyon 2 » seul ne lit que « Lyon 2 ».
     */
    public function test_un_administrateur_ne_lit_que_les_magasins_de_sa_portee(): void
    {
        $this->lesAchats();
        $societe = $this->lyon1->societe;
        $deLyon1 = $this->administrateur($this->lyon1, [$this->lyon1->id], [AutorisationsSociete::FOURNISSEURS_GERER]);
        $deLyon2 = $this->administrateur($this->lyon1, [$this->lyon2->id], [AutorisationsSociete::FOURNISSEURS_GERER]);
        $detous = $this->administrateur($this->lyon1, null, [AutorisationsSociete::FOURNISSEURS_GERER]);
        $lire = fn ($compte): array => app(TenantContext::class)->runAsSociete($societe, fn (): array => self::sansLeModele($this->service()->parMagasin($compte, $societe, $this->fournisseur)));

        $this->assertSame([['Lyon 1', 2, 10003, 0, 0, '2026-10-05']], $lire($deLyon1));
        $this->assertSame([['Lyon 2', 1, 2000, 1, 1000, '2026-10-02']], $lire($deLyon2));
        $this->assertSame(['Lyon 1', 'Lyon 2'], array_column($lire($detous), 0));
        $this->assertSame(['Lyon 1'], $this->service()->magasinsDeLaPortee($deLyon1, $societe)->pluck('nom')->all());
    }

    /**
     * Une autre société n'entre nulle part : l'achat de Marseille chez un
     * fournisseur de même nom et de même SIRET n'est compté ni dans « Lyon
     * 1 » ni ailleurs ; le fournisseur de Marseille, demandé depuis Lyon,
     * est introuvable ; le propriétaire de Marseille n'a aucun magasin dans
     * la portée de Lyon.
     */
    public function test_par_magasin_ne_compte_jamais_une_autre_societe(): void
    {
        $this->lesAchats();
        $societe = $this->lyon1->societe;
        $deMarseille = Fournisseur::query()->withoutGlobalScopes()->where('societe_id', $this->marseille->societe_id)->firstOrFail();

        $lignes = app(TenantContext::class)->runAsSociete($societe, fn (): array => $this->service()->parMagasin($this->proprietaireDe($this->lyon1), $societe, $this->fournisseur));
        $this->assertSame([2, 1], array_column($lignes, 'achats'));
        $this->assertSame(['Lyon 1', 'Lyon 2'], array_map(fn (array $ligne): string => $ligne['magasin']->nom, $lignes));

        $this->assertThrows(
            fn () => app(TenantContext::class)->runAsSociete($societe, fn (): array => $this->service()->parMagasin($this->proprietaireDe($this->lyon1), $societe, $deMarseille)),
            ModelNotFoundException::class,
        );
        $this->assertCount(0, $this->service()->magasinsDeLaPortee($this->proprietaireDe($this->marseille), $societe));
        $this->assertSame([], $this->service()->parMagasin($this->proprietaireDe($this->marseille), $societe, $this->fournisseur));
    }

    /**
     * Un fournisseur archivé garde ses achats : la fiche archivée de
     * l'espace de la société lit les mêmes totaux.
     */
    public function test_un_fournisseur_archive_garde_ses_totaux(): void
    {
        $this->achatChez($this->lyon1, $this->fournisseur, '12.50', '2026-10-01');
        $this->archiverLeFournisseurDeLaSociete($this->fournisseur);
        $societe = $this->lyon1->societe;

        $lignes = app(TenantContext::class)->runAsSociete($societe, fn (): array => $this->service()->parMagasin($this->proprietaireDe($this->lyon1), $societe, $this->fournisseur));

        $this->assertSame([1, 0], array_column($lignes, 'achats'));
        $this->assertSame([1250, 0], array_column($lignes, 'achats_ht'));
    }

    /**
     * Un achat reçu sans date de facture prend le jour de sa validation dans
     * le calendrier de son magasin : validé le 31/01 à 23 h 30, heure de la
     * Martinique (le 01/02 à 03 h 30 UTC), il est du 31/01.
     */
    public function test_un_achat_recu_sans_date_prend_le_jour_de_sa_validation_dans_le_calendrier_du_magasin(): void
    {
        $martinique = $this->ouvrirUnAutreMagasinSitue($this->lyon1, Territoire::Martinique, ['nom' => 'Fort-de-France']);
        $this->travelTo(self::aLHeureDe(Territoire::Martinique, '2027-01-31 23:30:00'));
        $this->achatChez($martinique, $this->fournisseur, '30.00', null);
        $societe = $this->lyon1->societe;

        $lignes = app(TenantContext::class)->runAsSociete($societe, fn (): array => $this->service()->parMagasin($this->proprietaireDe($this->lyon1), $societe, $this->fournisseur));
        $deLaMartinique = array_values(array_filter($lignes, fn (array $ligne): bool => $ligne['magasin']->nom === 'Fort-de-France'));

        $this->assertSame([['Fort-de-France', 1, 3000, 0, 0, '2027-01-31']], self::sansLeModele($deLaMartinique));
    }

    /**
     * Les achats de ce fournisseur que lit la fiche dans ce magasin, chacun
     * en [HT, TTC] centimes, et les totaux des achats validés.
     *
     * @return array{achats: list<array{int, int}>, total_ht: int, total_ttc: int}
     */
    private function lusDans(Magasin $magasin): array
    {
        $lus = app(TenantContext::class)->runAs($magasin, fn (): array => $this->service()->dansLeMagasin($this->fournisseur));

        return [
            'achats' => array_map(fn (array $ligne): array => [$ligne['ht'], $ligne['ttc']], $lus['achats']),
            'total_ht' => $lus['total_achats_ht'],
            'total_ttc' => $lus['total_achats_ttc'],
        ];
    }

    /**
     * La TVA de chaque taux de cet achat telle qu'il l'enregistre, en
     * [taux en centièmes de point, base HT, TVA] centimes, dans l'ordre de
     * ses taux.
     *
     * @return list<array{int, int, int}>
     */
    private function tauxEnregistres(FactureAchat $achat): array
    {
        $calculateur = app(CalculateurLigne::class);

        return app(TenantContext::class)->runAs(Magasin::query()->findOrFail($achat->magasin_id), fn (): array => FactureAchat::query()->findOrFail($achat->id)->taux()->get()->map(fn (TauxFactureAchat $taux): array => [
            $calculateur->enCentiemes($taux->taux_tva),
            $calculateur->enCentiemes($taux->base_ht),
            $calculateur->enCentiemes($taux->montant_tva),
        ])->values()->all());
    }

    /**
     * Un achat de 10,00 € HT dont la facture du fournisseur écrit 2,01 € de
     * TVA, au lieu des 2,00 € que PILIQI propose (un centime d'écart,
     * accepté sans question), passé par MontantsDuFournisseur à
     * CreerFactureAchatAction : l'achat enregistre 12,01 € TTC, et la fiche
     * du fournisseur dit 12,01 €, jamais les 12,00 € d'une TVA recalculée.
     */
    public function test_le_ttc_de_la_fiche_est_celui_qu_ecrit_la_facture_du_fournisseur(): void
    {
        $achat = $this->achatAuxMontantsDuFournisseur($this->lyon1, $this->fournisseur, [['taux' => '20', 'prix_ht' => '10.00']], [['taux_tva' => '20', 'montant_tva' => '2.01']]);

        $this->assertSame(['10.00', '2.01', '12.01'], [(string) $achat->total_ht, (string) $achat->total_tva, (string) $achat->total_ttc]);
        $this->assertSame([[2000, 1000, 201]], $this->tauxEnregistres($achat));
        $this->assertSame(['achats' => [[1000, 1201]], 'total_ht' => 1000, 'total_ttc' => 1201], $this->lusDans($this->lyon1));
    }

    /**
     * Deux achats de 0,03 € HT, chacun à 0,04 € TTC (0,006 € de TVA, arrondie
     * une fois à 0,01 €) : la fiche additionne les TTC enregistrés, 0,08 €,
     * jamais les 0,07 € que donnerait la TVA de leur total HT (0,06 € × 20 %
     * = 0,012 €).
     */
    public function test_deux_achats_de_trois_centimes_font_huit_centimes_ttc(): void
    {
        $this->achatChez($this->lyon1, $this->fournisseur, '0.03', '2026-10-01');
        $this->achatChez($this->lyon1, $this->fournisseur, '0.03', '2026-10-02');

        $this->assertSame(['achats' => [[3, 4], [3, 4]], 'total_ht' => 6, 'total_ttc' => 8], $this->lusDans($this->lyon1));
    }

    /**
     * Plusieurs taux : un achat de 10,00 € HT à 20 % (la facture écrit
     * 2,01 € de TVA) et de 3,33 € HT à 5,5 % (PILIQI propose 0,18 €, pour
     * 0,183 15 €), soit 15,52 € TTC, puis un achat de 2,00 € HT à 5,5 %
     * (0,11 €), soit 2,11 € TTC : chaque taux garde sa TVA, et la fiche
     * additionne 15,33 € HT et 17,63 € TTC, sans recalculer la TVA d'aucun
     * total.
     */
    public function test_plusieurs_taux_additionnent_les_montants_enregistres_de_chaque_taux(): void
    {
        $deuxTaux = $this->achatAuxMontantsDuFournisseur($this->lyon1, $this->fournisseur, [['taux' => '20', 'prix_ht' => '10.00'], ['taux' => '5.5', 'prix_ht' => '3.33']], [['taux_tva' => '20', 'montant_tva' => '2.01']], '2026-10-01');
        $unTaux = $this->achatAuxMontantsDuFournisseur($this->lyon1, $this->fournisseur, [['taux' => '5.5', 'prix_ht' => '2.00']], [], '2026-10-02');

        $this->assertSame([[2000, 1000, 201], [550, 333, 18]], $this->tauxEnregistres($deuxTaux));
        $this->assertSame([[550, 200, 11]], $this->tauxEnregistres($unTaux));
        $this->assertSame(['achats' => [[200, 211], [1333, 1552]], 'total_ht' => 1533, 'total_ttc' => 1763], $this->lusDans($this->lyon1));
        $this->assertSame([['Lyon 1', 2, 1533, 0, 0, '2026-10-02'], ['Lyon 2', 0, 0, 0, 0, null]], self::sansLeModele(app(TenantContext::class)->runAsSociete($this->lyon1->societe, fn (): array => $this->service()->parMagasin($this->proprietaireDe($this->lyon1), $this->lyon1->societe, $this->fournisseur))));
    }
}
