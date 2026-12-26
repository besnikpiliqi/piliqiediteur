<?php

namespace Tests\Feature\Achats;

use App\Domain\Achats\Actions\CreerFactureAchatAction;
use App\Domain\Achats\Actions\ModifierFactureAchatAction;
use App\Domain\Achats\Actions\ValiderFactureAchatAction;
use App\Domain\Achats\Enums\SourceFactureAchat;
use App\Domain\Achats\Models\AvoirFournisseur;
use App\Domain\Achats\Models\FactureAchat;
use App\Domain\Achats\Services\FicheDeSaisiePdfGenerator;
use App\Domain\Achats\Support\GardesDeLIdentiteDuFournisseur;
use App\Domain\Catalogue\Models\Produit;
use App\Domain\Contacts\Actions\GererLesFournisseursDeLaSocieteAction;
use App\Domain\Contacts\Actions\ModifierUneFicheAction;
use App\Domain\Contacts\Models\Fournisseur;
use App\Domain\Facturation\Enums\OrigineDesAchats;
use App\Domain\Facturation\Enums\TypeDeDocumentTelechargeable;
use App\Domain\Facturation\Services\DocumentsDeLaPeriode;
use App\Domain\Facturation\Services\DocumentTrouve;
use App\Domain\Facturation\Services\RecapitulatifDesDocuments;
use App\Domain\Tenancy\Models\Magasin;
use App\Domain\Tenancy\Services\TenantContext;
use App\Domain\Tenancy\Support\FicheLue;
use Illuminate\Database\QueryException;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Illuminate\Support\Facades\DB;
use PHPUnit\Framework\Attributes\DataProvider;
use Tests\TestCase;

/**
 * Une facture d'achat fige à sa validation l'identité de son fournisseur
 * (nom, SIRET, n° de TVA, adresse, complément, code postal, ville et pays,
 * voir FactureAchat::figerLeFournisseur()) : sa fiche de saisie en PDF, le
 * récapitulatif CSV et le téléchargement des documents par période la
 * lisent là, jamais sur la fiche du fournisseur, commune aux magasins de la
 * société, qu'un autre magasin ou l'espace de la société modifie ensuite ;
 * un avoir fournisseur reprend celle de sa facture d'achat ; un brouillon
 * n'en a aucune et lit la fiche. La base tient la copie (voir
 * GardesDeLIdentiteDuFournisseur et la contrainte
 * factures_achat_identite_du_fournisseur).
 *
 * La société « Lyon » a deux magasins, « Lyon 1 » et « Lyon 2 » ; la société
 * « Marseille » en a un. Le fournisseur « Grossiste Lyonnais » est créé
 * dans « Lyon 1 », avec toute son identité.
 */
class IdentiteDuFournisseurFigeeTest extends TestCase
{
    use RefreshDatabase;

    /**
     * Les champs de l'identité, sous les noms de la fiche du fournisseur ;
     * les colonnes d'une facture d'achat les reprennent préfixées de
     * « fournisseur_ ».
     */
    private const CHAMPS = ['nom', 'siret', 'numero_tva', 'adresse', 'complement_adresse', 'code_postal', 'ville', 'pays'];

    private const ANCIENNE = [
        'nom' => 'Grossiste Lyonnais',
        'siret' => '73282932000074',
        'numero_tva' => 'FR40732829320',
        'adresse' => '12 rue de la Soie',
        'complement_adresse' => 'Bâtiment B',
        'code_postal' => '69001',
        'ville' => 'Lyon',
        'pays' => 'FR',
    ];

    /**
     * La même fiche, toute son identité changée : le fournisseur s'est
     * établi en Belgique, sans SIRET ni complément d'adresse.
     */
    private const NOUVELLE = [
        'nom' => 'Grossiste du Rhône',
        'siret' => null,
        'numero_tva' => 'BE0123456789',
        'adresse' => 'Avenue Louise 1',
        'complement_adresse' => null,
        'code_postal' => '1000',
        'ville' => 'Bruxelles',
        'pays' => 'BE',
    ];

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
        $this->fournisseur = $this->fournisseurCreeDans($this->lyon1, self::ANCIENNE);
        app(TenantContext::class)->clear();
    }

    /**
     * Les deux chemins par lesquels la fiche se modifie pour toute la
     * société : un autre magasin que celui de l'achat, ou l'espace de la
     * société.
     *
     * @return array<string, array{string}>
     */
    public static function chemins(): array
    {
        return [
            'depuis un autre magasin de la société' => ['magasin'],
            'depuis l\'espace de la société' => ['societe'],
        ];
    }

    /**
     * Change toute l'identité de la fiche pour la nouvelle, par ce chemin :
     * le responsable de « Lyon 2 » dans son magasin, ou le propriétaire dans
     * l'espace de la société ; chacun a lu la fiche juste avant.
     */
    private function modifierLaFiche(string $chemin): void
    {
        if ($chemin === 'magasin') {
            app(TenantContext::class)->runAs($this->lyon2, function (): void {
                $fiche = Fournisseur::query()->findOrFail($this->fournisseur->id);
                app(ModifierUneFicheAction::class)->handle(self::responsableDeTest($this->lyon2), $fiche, FicheLue::de($fiche)->valeurs(), self::NOUVELLE);
            });
        } else {
            $societe = $this->lyon1->societe;
            $fiche = app(TenantContext::class)->runAsSociete($societe, fn (): Fournisseur => Fournisseur::withTrashed()->findOrFail($this->fournisseur->id));
            app(GererLesFournisseursDeLaSocieteAction::class)->modifier($this->proprietaireDe($this->lyon1), $societe, $fiche, FicheLue::de($fiche)->valeurs(), self::NOUVELLE);
        }

        app(TenantContext::class)->clear();
        $this->assertSame(self::NOUVELLE, (array) DB::table('fournisseurs')->where('id', $this->fournisseur->id)->first(self::CHAMPS));
    }

    /**
     * L'identité figée de cet achat telle que la base l'enregistre, sous les
     * noms de la fiche du fournisseur.
     *
     * @return array<string, mixed>
     */
    private static function identiteFigee(FactureAchat $achat): array
    {
        $ligne = (array) DB::table('factures_achat')->where('id', $achat->id)->first(array_map(fn (string $champ): string => "fournisseur_{$champ}", self::CHAMPS));

        return array_combine(self::CHAMPS, array_values($ligne));
    }

    /**
     * La fiche de saisie en PDF de ce document, telle que le téléchargement
     * par période la range, en HTML, lue dans son magasin.
     */
    private function ficheDeSaisie(FactureAchat|AvoirFournisseur $document): string
    {
        $magasin = Magasin::query()->findOrFail($document->magasin_id);

        return app(TenantContext::class)->runAs($magasin, fn (): string => app(FicheDeSaisiePdfGenerator::class)->html($document::query()->findOrFail($document->id)));
    }

    /**
     * Les achats et les avoirs fournisseur d'octobre 2026 de ce magasin que
     * trouve le téléchargement par période de son propriétaire.
     *
     * @return list<DocumentTrouve>
     */
    private function trouves(Magasin $magasin): array
    {
        app(TenantContext::class)->clear();

        return app(DocumentsDeLaPeriode::class)->trouver($this->proprietaireDe($magasin), [$magasin], '2026-10-01', '2026-10-31', [TypeDeDocumentTelechargeable::FacturesAchat, TypeDeDocumentTelechargeable::AvoirsFournisseur], OrigineDesAchats::Toutes);
    }

    /**
     * Le tiers que le téléchargement par période donne à chaque document
     * trouvé, par son numéro, dans l'ordre des numéros.
     *
     * @return array<string, string|null>
     */
    private function tiersTrouves(Magasin $magasin): array
    {
        $tiers = [];

        foreach ($this->trouves($magasin) as $document) {
            $tiers[$document->numero] = $document->tiers;
        }

        ksort($tiers);

        return $tiers;
    }

    /**
     * Le tiers et son identifiant que le récapitulatif CSV écrit sur chaque
     * ligne, par numéro de document, dans l'ordre des numéros, une paire par
     * taux.
     *
     * @return array<string, list<array{string, string}>>
     */
    private function tiersDuRecapitulatif(Magasin $magasin): array
    {
        $csv = app(RecapitulatifDesDocuments::class)->ecrire($this->proprietaireDe($magasin), $this->trouves($magasin), '2026-10-01', '2026-10-31');
        $lignes = array_map(fn (string $ligne): array => str_getcsv($ligne, ';', '"', ''), explode("\r\n", rtrim(substr($csv, 3), "\r\n")));
        $this->assertSame(RecapitulatifDesDocuments::COLONNES, $lignes[0]);
        $parNumero = [];

        foreach (array_slice($lignes, 1) as $ligne) {
            $parNumero[(string) $ligne[2]][] = [(string) $ligne[4], (string) $ligne[5]];
        }

        ksort($parNumero);

        return $parNumero;
    }

    /**
     * Ce tableau attendu, rangé dans l'ordre des numéros, comme les lectures
     * ci-dessus.
     *
     * @template TValeur
     *
     * @param  array<string, TValeur>  $attendu
     * @return array<string, TValeur>
     */
    private static function parNumero(array $attendu): array
    {
        ksort($attendu);

        return $attendu;
    }

    /**
     * À la validation, la facture d'achat copie toute l'identité de la
     * fiche, chaque champ dans sa colonne ; elle la lit ensuite là.
     */
    public function test_la_validation_fige_toute_l_identite_du_fournisseur(): void
    {
        $achat = $this->achatChez($this->lyon1, $this->fournisseur, '10.00');

        $this->assertSame(self::ANCIENNE, self::identiteFigee($achat));
        $this->assertSame(self::ANCIENNE, $achat->copieFournisseur()->enTableau());
    }

    /**
     * Un brouillon n'a aucune identité figée : il lit la fiche, telle
     * qu'elle est aujourd'hui, et prend la nouvelle identité à sa
     * validation, faite après la modification de la fiche.
     */
    public function test_un_brouillon_n_a_aucune_identite_figee_et_lit_la_fiche(): void
    {
        $brouillon = $this->achatChez($this->lyon1, $this->fournisseur, '10.00', valide: false);
        $this->assertSame(array_fill_keys(self::CHAMPS, null), self::identiteFigee($brouillon));
        $this->assertSame(self::ANCIENNE, app(TenantContext::class)->runAs($this->lyon1, fn (): array => FactureAchat::query()->findOrFail($brouillon->id)->copieFournisseur()->enTableau()));

        $this->modifierLaFiche('societe');

        $this->assertSame(array_fill_keys(self::CHAMPS, null), self::identiteFigee($brouillon));
        $this->assertSame(self::NOUVELLE, app(TenantContext::class)->runAs($this->lyon1, fn (): array => FactureAchat::query()->findOrFail($brouillon->id)->copieFournisseur()->enTableau()));

        $valide = app(TenantContext::class)->runAs($this->lyon1, fn (): FactureAchat => app(ValiderFactureAchatAction::class)->handle(self::responsableDeTest($this->lyon1), FactureAchat::query()->findOrFail($brouillon->id)));
        $this->assertSame(self::NOUVELLE, self::identiteFigee($valide));
    }

    /**
     * La fiche modifiée depuis « Lyon 2 » ou depuis l'espace de la société
     * (nom, SIRET, n° de TVA, adresse et pays) : l'achat validé de « Lyon 1 »
     * et son avoir fournisseur gardent l'ancienne identité dans la fiche de
     * saisie en PDF, le récapitulatif CSV et le téléchargement par période ;
     * un achat validé ensuite, dans « Lyon 1 » comme dans « Lyon 2 », prend
     * la nouvelle, et son PDF, sa ligne du récapitulatif et son tiers la
     * disent.
     */
    #[DataProvider('chemins')]
    public function test_une_modification_de_la_fiche_ne_reecrit_jamais_un_achat_valide(string $chemin): void
    {
        $ancien = $this->achatChez($this->lyon1, $this->fournisseur, '10.00', '2026-10-01', true, 2);
        $avoir = $this->avoirFournisseurSur($ancien, 1);

        $this->modifierLaFiche($chemin);
        $nouveau = $this->achatChez($this->lyon1, $this->fournisseur, '30.00', '2026-10-09');
        $deLyon2 = $this->achatChez($this->lyon2, $this->fournisseur, '40.00', '2026-10-09');

        $this->assertSame(self::ANCIENNE, self::identiteFigee($ancien));
        $this->assertSame(self::NOUVELLE, self::identiteFigee($nouveau));
        $this->assertSame(self::NOUVELLE, self::identiteFigee($deLyon2));
        $this->assertSame(self::ANCIENNE, app(TenantContext::class)->runAs($this->lyon1, fn (): array => AvoirFournisseur::query()->findOrFail($avoir->id)->copieFournisseur()->enTableau()));

        foreach ([$this->ficheDeSaisie($ancien), $this->ficheDeSaisie($avoir)] as $pdf) {
            $this->assertStringContainsString('Grossiste Lyonnais', $pdf);
            $this->assertStringContainsString('SIRET 73282932000074', $pdf);
            $this->assertStringContainsString('N° de TVA FR40732829320', $pdf);
            $this->assertStringNotContainsString('Grossiste du Rhône', $pdf);
            $this->assertStringNotContainsString('BE0123456789', $pdf);
        }

        $pdfDuNouveau = $this->ficheDeSaisie($nouveau);
        $this->assertStringContainsString('Grossiste du Rhône', $pdfDuNouveau);
        $this->assertStringContainsString('N° de TVA BE0123456789', $pdfDuNouveau);
        $this->assertStringNotContainsString('Grossiste Lyonnais', $pdfDuNouveau);
        $this->assertStringNotContainsString('73282932000074', $pdfDuNouveau);
        $this->assertStringNotContainsString('FR40732829320', $pdfDuNouveau);

        $this->assertSame(self::parNumero([
            (string) $ancien->numero => 'Grossiste Lyonnais',
            (string) $nouveau->numero => 'Grossiste du Rhône',
            (string) $avoir->numero => 'Grossiste Lyonnais',
        ]), $this->tiersTrouves($this->lyon1));
        $this->assertSame([(string) $deLyon2->numero => 'Grossiste du Rhône'], $this->tiersTrouves($this->lyon2));

        $this->assertSame(self::parNumero([
            (string) $ancien->numero => [['Grossiste Lyonnais', '73282932000074']],
            (string) $nouveau->numero => [['Grossiste du Rhône', 'BE0123456789']],
            (string) $avoir->numero => [['Grossiste Lyonnais', '73282932000074']],
        ]), $this->tiersDuRecapitulatif($this->lyon1));
    }

    /**
     * La correction d'un achat validé qui garde son fournisseur garde son
     * identité figée, même quand la fiche a changé depuis ; celle qui
     * change de fournisseur prend l'identité de la fiche du nouveau, dans
     * la même écriture que son fournisseur.
     */
    public function test_seul_un_changement_de_fournisseur_a_la_correction_refige_l_identite(): void
    {
        $achat = $this->achatChez($this->lyon1, $this->fournisseur, '10.00');
        $autre = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Autre grossiste', 'siret' => '12121212000020', 'numero_tva' => null, 'adresse' => '5 rue Mercière', 'code_postal' => '69002', 'ville' => 'Lyon', 'pays' => 'FR']);
        $this->modifierLaFiche('magasin');
        $corriger = fn (Fournisseur $fournisseur, int $quantite): FactureAchat => app(TenantContext::class)->runAs($this->lyon1, function () use ($achat, $fournisseur, $quantite): FactureAchat {
            $relu = FactureAchat::query()->findOrFail($achat->id);
            $produit = (int) $relu->lignes()->firstOrFail()->produit_id;

            return app(ModifierFactureAchatAction::class)->handle(self::responsableDeTest($this->lyon1), $relu, Fournisseur::query()->findOrFail($fournisseur->id), [['produit_id' => $produit, 'quantite' => $quantite, 'prix_unitaire_ht' => '10.00']]);
        });

        $corriger($this->fournisseur, 2);
        $this->assertSame(self::ANCIENNE, self::identiteFigee($achat));

        $corriger($autre, 3);
        $this->assertSame(['nom' => 'Autre grossiste', 'siret' => '12121212000020', 'numero_tva' => null, 'adresse' => '5 rue Mercière', 'complement_adresse' => null, 'code_postal' => '69002', 'ville' => 'Lyon', 'pays' => 'FR'], self::identiteFigee($achat));
        $this->assertSame($autre->id, DB::table('factures_achat')->where('id', $achat->id)->value('fournisseur_id'));
    }

    /**
     * Un achat reçu par l'API, sans date de facture, suit la même règle :
     * figé à sa validation, il garde son identité quand la fiche change.
     */
    public function test_un_achat_recu_par_l_api_fige_aussi_son_fournisseur(): void
    {
        $achat = app(TenantContext::class)->runAs($this->lyon1, function (): FactureAchat {
            $auteur = self::responsableDeTest($this->lyon1);
            $produit = Produit::factory()->create(['taux_tva' => 20, 'suivi_stock' => false]);
            $recu = app(CreerFactureAchatAction::class)->handle($auteur, $this->fournisseur, [['produit_id' => $produit->id, 'quantite' => 1, 'prix_unitaire_ht' => '15.00']], ['source' => SourceFactureAchat::Api]);

            return app(ValiderFactureAchatAction::class)->handle($auteur, $recu);
        });
        $this->assertSame(SourceFactureAchat::Api, $achat->source);
        $this->assertSame(self::ANCIENNE, self::identiteFigee($achat));

        $this->modifierLaFiche('magasin');

        $this->assertSame(self::ANCIENNE, self::identiteFigee($achat));
        $this->assertSame([(string) $achat->numero => 'Grossiste Lyonnais'], $this->tiersTrouves($this->lyon1));
        $this->assertStringContainsString('SIRET 73282932000074', $this->ficheDeSaisie($achat));
    }

    /**
     * Chaque colonne de l'identité figée d'un achat validé, changée en base
     * hors de toute action, et l'écriture qui la vide.
     *
     * @return array<string, array{string, string|null}>
     */
    public static function ecrituresDirectes(): array
    {
        return [
            'le nom' => ['fournisseur_nom', 'Autre nom'],
            'le SIRET' => ['fournisseur_siret', '12121212000020'],
            'le SIRET effacé' => ['fournisseur_siret', null],
            'le n° de TVA' => ['fournisseur_numero_tva', 'FR00000000000'],
            'l\'adresse' => ['fournisseur_adresse', '1 rue Neuve'],
            'le complément' => ['fournisseur_complement_adresse', 'Étage 3'],
            'le code postal' => ['fournisseur_code_postal', '69009'],
            'la ville' => ['fournisseur_ville', 'Villeurbanne'],
            'le pays' => ['fournisseur_pays', 'BE'],
        ];
    }

    /**
     * La base refuse de changer une colonne de l'identité figée d'un achat
     * validé, même par DB::table(), sans rien écrire.
     */
    #[DataProvider('ecrituresDirectes')]
    public function test_la_base_refuse_d_ecrire_l_identite_figee_d_un_achat_valide(string $colonne, ?string $valeur): void
    {
        $achat = $this->achatChez($this->lyon1, $this->fournisseur, '10.00');

        $this->assertRefusDeLaGarde(fn () => DB::table('factures_achat')->where('id', $achat->id)->update([$colonne => $valeur]));
        $this->assertSame(self::ANCIENNE, self::identiteFigee($achat));
    }

    /**
     * Même la fiche telle qu'elle est devenue ne se recopie pas sur un achat
     * validé : la base refuse de « rafraîchir » son identité.
     */
    public function test_la_base_refuse_de_recopier_la_fiche_modifiee_sur_un_achat_valide(): void
    {
        $achat = $this->achatChez($this->lyon1, $this->fournisseur, '10.00');
        $this->modifierLaFiche('societe');
        $nouvelle = [];

        foreach (self::NOUVELLE as $champ => $valeur) {
            $nouvelle["fournisseur_{$champ}"] = $valeur;
        }

        $this->assertRefusDeLaGarde(fn () => DB::table('factures_achat')->where('id', $achat->id)->update($nouvelle));
        $this->assertSame(self::ANCIENNE, self::identiteFigee($achat));
    }

    /**
     * Un brouillon ne porte aucune identité : la base refuse de lui en
     * écrire une, et refuse une validation écrite en base dont la copie
     * n'égale pas la fiche de son fournisseur.
     */
    public function test_la_base_refuse_une_identite_sur_un_brouillon_et_une_copie_qui_n_est_pas_la_fiche(): void
    {
        $brouillon = $this->achatChez($this->lyon1, $this->fournisseur, '10.00', valide: false);
        $copie = [];

        foreach (self::ANCIENNE as $champ => $valeur) {
            $copie["fournisseur_{$champ}"] = $valeur;
        }

        $this->assertRefusDeLaGarde(fn () => DB::table('factures_achat')->where('id', $brouillon->id)->update(['fournisseur_nom' => 'Grossiste Lyonnais']));
        $this->assertRefusDeLaGarde(fn () => DB::table('factures_achat')->where('id', $brouillon->id)->update(['statut' => 'validee', ...$copie, 'fournisseur_ville' => 'Villeurbanne']));
        $this->assertRefusDeLaGarde(fn () => DB::table('factures_achat')->where('id', $brouillon->id)->update(['statut' => 'validee']));
        $this->assertSame(array_fill_keys(self::CHAMPS, null), self::identiteFigee($brouillon));
        $this->assertSame('brouillon', DB::table('factures_achat')->where('id', $brouillon->id)->value('statut'));
    }

    /**
     * Sans la garde, retirée comme le ferait un administrateur de la base,
     * la contrainte de la table refuse encore une identité sur un brouillon
     * et un achat validé sans le nom ni le pays de son fournisseur.
     */
    public function test_sans_la_garde_la_contrainte_de_la_table_tient_encore(): void
    {
        $brouillon = $this->achatChez($this->lyon1, $this->fournisseur, '10.00', valide: false);
        $valide = $this->achatChez($this->lyon1, $this->fournisseur, '20.00');
        $this->retirerLeDeclencheur('factures_achat', GardesDeLIdentiteDuFournisseur::GARDE);

        foreach ([
            fn () => DB::table('factures_achat')->where('id', $brouillon->id)->update(['fournisseur_ville' => 'Lyon']),
            fn () => DB::table('factures_achat')->where('id', $valide->id)->update(['fournisseur_nom' => null]),
            fn () => DB::table('factures_achat')->where('id', $valide->id)->update(['fournisseur_pays' => null]),
        ] as $ecriture) {
            try {
                $this->dansUnPointDeSauvegarde($ecriture)();
                $this->fail('La contrainte de l\'identité du fournisseur accepte cette écriture.');
            } catch (QueryException $refus) {
                $this->assertSame('23514', $refus->errorInfo[0] ?? null, $refus->getMessage());
                $this->assertStringContainsString('factures_achat_identite_du_fournisseur', $refus->getMessage());
            }
        }

        $this->assertSame(self::ANCIENNE, self::identiteFigee($valide));
    }

    /**
     * Isolation : la société « Marseille » a un fournisseur du même nom,
     * d'une autre identité. Chaque achat fige la fiche de sa société, jamais
     * celle de l'autre ; la base refuse de valider un achat de « Lyon 1 »
     * avec l'identité de la fiche de Marseille ; le téléchargement et le
     * récapitulatif de chaque société ne disent que la sienne.
     */
    public function test_un_achat_ne_fige_jamais_l_identite_d_une_autre_societe(): void
    {
        $deMarseille = ['nom' => 'Grossiste Lyonnais', 'siret' => '12121212000020', 'numero_tva' => 'FR61121212000', 'adresse' => '3 quai du Port', 'complement_adresse' => null, 'code_postal' => '13002', 'ville' => 'Marseille', 'pays' => 'FR'];
        $homonyme = $this->fournisseurCreeDans($this->marseille, $deMarseille);
        $deLyon = $this->achatChez($this->lyon1, $this->fournisseur, '10.00');
        $aMarseille = $this->achatChez($this->marseille, $homonyme, '99.00');
        $brouillon = $this->achatChez($this->lyon1, $this->fournisseur, '5.00', valide: false);

        $this->assertSame(self::ANCIENNE, self::identiteFigee($deLyon));
        $this->assertSame($deMarseille, self::identiteFigee($aMarseille));

        $copieDeMarseille = [];

        foreach ($deMarseille as $champ => $valeur) {
            $copieDeMarseille["fournisseur_{$champ}"] = $valeur;
        }

        $this->assertRefusDeLaGarde(fn () => DB::table('factures_achat')->where('id', $brouillon->id)->update(['statut' => 'validee', ...$copieDeMarseille]));
        $this->assertRefusDeLaGarde(fn () => DB::table('factures_achat')->where('id', $deLyon->id)->update($copieDeMarseille));

        $this->assertSame([(string) $deLyon->numero => [['Grossiste Lyonnais', '73282932000074']]], $this->tiersDuRecapitulatif($this->lyon1));
        $this->assertSame([(string) $aMarseille->numero => [['Grossiste Lyonnais', '12121212000020']]], $this->tiersDuRecapitulatif($this->marseille));
        $this->assertStringNotContainsString('73282932000074', $this->ficheDeSaisie($aMarseille));
        $this->assertStringNotContainsString('12121212000020', $this->ficheDeSaisie($deLyon));
    }

    /**
     * L'écriture est refusée par la garde de l'identité du fournisseur,
     * dans un point de sauvegarde : une erreur de la base levée par la
     * garde (P0001), qui se nomme.
     */
    private function assertRefusDeLaGarde(callable $ecriture): void
    {
        try {
            $this->dansUnPointDeSauvegarde($ecriture(...))();
            $this->fail('La garde de l\'identité du fournisseur accepte cette écriture.');
        } catch (QueryException $refus) {
            $this->assertSame('P0001', $refus->errorInfo[0] ?? null, $refus->getMessage());
            $this->assertStringContainsString(GardesDeLIdentiteDuFournisseur::GARDE.' : ', $refus->getMessage());
        }
    }
}
