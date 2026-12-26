<?php

namespace Tests\Feature\Societe;

use App\Domain\Authorization\AutorisationsSociete;
use App\Domain\Authorization\PermissionRegistry;
use App\Domain\Contacts\Actions\GererLesFournisseursDeLaSocieteAction;
use App\Domain\Contacts\Models\Fournisseur;
use App\Domain\Contacts\Support\DoublonDUneFiche;
use App\Domain\Contacts\Support\SiretDeFournisseurDejaPris;
use App\Domain\Facturation\Services\CalculateurLigne;
use App\Domain\Tenancy\Enums\ActionAuditee;
use App\Domain\Tenancy\Enums\MotifCloture;
use App\Domain\Tenancy\Enums\RoleMagasin;
use App\Domain\Tenancy\Enums\StatutSociete;
use App\Domain\Tenancy\Enums\TypeDActivite;
use App\Domain\Tenancy\Models\Magasin;
use App\Domain\Tenancy\Models\Societe;
use App\Domain\Tenancy\Services\TenantContext;
use App\Domain\Tenancy\Support\FicheLue;
use App\Filament\App\Resources\FournisseurResource;
use App\Filament\Societe\Pages\CabinetComptable;
use App\Filament\Societe\Pages\TableauDeBord;
use App\Filament\Societe\Resources\FournisseurDeLaSocieteResource;
use App\Filament\Societe\Resources\FournisseurDeLaSocieteResource\Pages\ListFournisseursDeLaSociete;
use App\Filament\Societe\Resources\FournisseurDeLaSocieteResource\Pages\ModifierFournisseurDeLaSociete;
use App\Filament\Societe\Resources\FournisseurDeLaSocieteResource\Pages\VoirFournisseurDeLaSociete;
use App\Filament\Societe\Resources\JournalAuditResource;
use App\Filament\Societe\Resources\MembreResource\Pages\ListMembres;
use App\Models\User;
use Closure;
use Filament\Navigation\NavigationManager;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Illuminate\Testing\TestResponse;
use Livewire\Features\SupportTesting\Testable;
use Livewire\Livewire;
use LogicException;
use PHPUnit\Framework\Attributes\DataProvider;
use Tests\TestCase;

/**
 * La page « Fournisseurs » de l'espace de la société (voir
 * FournisseurDeLaSocieteResource et ses trois pages) : sa liste, sa fiche et
 * sa modification, ouvertes au propriétaire et à l'administrateur coché
 * « Gérer les fournisseurs de la société », jamais à un autre compte ; la
 * création, l'archivage et la restauration d'une fiche ; la colonne
 * « Créée dans », les achats validés et le tableau « Achats par magasin »,
 * limités aux magasins de la portée de la personne connectée ; le menu.
 *
 * La société « Lyon » a deux magasins, « Lyon 1 » et « Lyon 2 » ; la société
 * « Marseille » en a un.
 */
class FournisseursDeLaSocietePageTest extends TestCase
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

    private function societe(): Societe
    {
        return $this->lyon1->societe;
    }

    private function proprietaire(): User
    {
        return $this->proprietaireDe($this->lyon1);
    }

    /**
     * Un administrateur de la société « Lyon », coché « Gérer les
     * fournisseurs de la société », de tous les magasins ou de ceux-ci.
     *
     * @param  list<Magasin>|null  $magasins
     */
    private function administrateurQuiGere(?array $magasins = null): User
    {
        return $this->administrateur(
            $this->lyon1,
            $magasins === null ? null : array_map(fn (Magasin $magasin): int => $magasin->id, $magasins),
            [AutorisationsSociete::FOURNISSEURS_GERER],
        );
    }

    private function espace(): GererLesFournisseursDeLaSocieteAction
    {
        return app(GererLesFournisseursDeLaSocieteAction::class);
    }

    private function cle(Fournisseur $fiche): string
    {
        return (string) $fiche->getKey();
    }

    private function euros(int $centimes): string
    {
        return app(CalculateurLigne::class)->enEuros($centimes);
    }

    /**
     * La fiche relue dans sa société, archivée comprise ; le contexte
     * d'avant est rétabli ensuite.
     */
    private function relue(Fournisseur $fiche): Fournisseur
    {
        return app(TenantContext::class)->runAsSociete(Societe::query()->findOrFail($fiche->societe_id), fn (): Fournisseur => Fournisseur::withTrashed()->findOrFail($fiche->id));
    }

    /**
     * Ni le HTML de la page ni son état (wire:snapshot, que le navigateur
     * lit, compris dans html()) ne portent ce jour (AAAA-MM-JJ), sous
     * aucune forme : affiché (JJ/MM/AAAA), écrit en JSON, qui échappe les
     * barres (JJ\/MM\/AAAA), ou en date ISO, comme Carbon le sérialise.
     */
    private function assertQueLaPageNeDitPasCeJour(Testable $page, string $jour): void
    {
        [$annee, $mois, $quantieme] = explode('-', $jour);
        $html = $page->html();

        foreach ([$jour, "{$quantieme}/{$mois}/{$annee}", "{$quantieme}\\/{$mois}\\/{$annee}"] as $forme) {
            $this->assertStringNotContainsString($forme, $html, "La page ne dit pas le jour {$jour} d'une écriture hors de la portée.");
        }
    }

    /**
     * Un fournisseur créé dans « Lyon 1 », acheté dans « Lyon 1 » (100,00 €
     * HT validé) et dans « Lyon 2 » (20,00 € HT validé, 10,00 € retournés par
     * un avoir émis, et un brouillon de 7,00 € HT).
     */
    private function unFournisseurAcheteDansLesDeuxMagasins(): Fournisseur
    {
        $fournisseur = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais']);
        $this->achatChez($this->lyon1, $fournisseur, '100.00', '2026-10-01');
        $deLyon2 = $this->achatChez($this->lyon2, $fournisseur, '1.00', '2026-10-02', true, 20);
        $this->achatChez($this->lyon2, $fournisseur, '7.00', '2026-10-03', false);
        $this->avoirFournisseurSur($deLyon2, 10);

        return $fournisseur;
    }

    /**
     * Le message de la société quand un SIRET est déjà pris : il contient
     * « : », que Livewire lirait comme le nom d'une règle ; il se compare
     * donc aux messages eux-mêmes.
     */
    private static function siretPris(): Closure
    {
        return fn (array $reglesEnEchec, array $messages): bool => $messages === [FournisseurDeLaSocieteResource::SIRET_PRIS];
    }

    // ---------------------------------------------------------------- liste

    /**
     * Le propriétaire voit toutes les fiches de sa société, créées dans l'un
     * ou l'autre magasin ou dans l'espace de la société, jamais celle d'une
     * autre société ni une fiche archivée tant que le filtre ne le demande
     * pas ; le filtre « Archivés » les ajoute, ou ne montre qu'elles.
     */
    public function test_le_proprietaire_voit_toutes_les_fiches_de_la_societe_et_jamais_celles_d_une_autre(): void
    {
        $deLyon1 = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Alpha']);
        $deLyon2 = $this->fournisseurCreeDans($this->lyon2, ['nom' => 'Grossiste Bêta']);
        $deLaSociete = $this->espace()->creer($this->proprietaire(), $this->societe(), ['nom' => 'Grossiste de la société', 'pays' => 'FR']);
        $archivee = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste fermé']);
        $this->archiverLeFournisseurDeLaSociete($archivee);
        $deMarseille = $this->fournisseurCreeDans($this->marseille, ['nom' => 'Grossiste Marseillais']);
        $this->dansLEspaceDeLaSociete($this->societe(), $this->proprietaire());

        Livewire::test(ListFournisseursDeLaSociete::class)
            ->assertSuccessful()
            ->assertCanSeeTableRecords([$deLyon1, $deLyon2, $deLaSociete])
            ->assertCanNotSeeTableRecords([$archivee, $deMarseille])
            ->assertCountTableRecords(3)
            ->filterTable('trashed', true)
            ->assertCanSeeTableRecords([$deLyon1, $deLyon2, $deLaSociete, $archivee])
            ->assertCanNotSeeTableRecords([$deMarseille])
            ->filterTable('trashed', false)
            ->assertCanSeeTableRecords([$archivee])
            ->assertCanNotSeeTableRecords([$deLyon1, $deLyon2, $deLaSociete, $deMarseille]);
    }

    /**
     * Le propriétaire d'une autre société ne voit que ses propres fiches.
     */
    public function test_le_proprietaire_d_une_autre_societe_ne_voit_que_ses_fiches(): void
    {
        $deLyon = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais']);
        $deMarseille = $this->fournisseurCreeDans($this->marseille, ['nom' => 'Grossiste Marseillais']);
        $this->dansLEspaceDeLaSociete($this->marseille->societe, $this->proprietaireDe($this->marseille));

        Livewire::test(ListFournisseursDeLaSociete::class)
            ->assertCanSeeTableRecords([$deMarseille])
            ->assertCanNotSeeTableRecords([$deLyon])
            ->assertCountTableRecords(1);
    }

    /**
     * La colonne « Créée dans » : le nom du magasin, « La société » pour une
     * fiche créée dans l'espace de la société ; un administrateur d'un seul
     * magasin lit « — » pour la fiche d'un magasin hors de sa portée, que
     * rien d'autre dans la page ne nomme.
     */
    public function test_la_colonne_creee_dans_ne_nomme_que_les_magasins_de_la_portee(): void
    {
        $deLyon1 = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Alpha']);
        $deLyon2 = $this->fournisseurCreeDans($this->lyon2, ['nom' => 'Grossiste Bêta']);
        $deLaSociete = $this->espace()->creer($this->proprietaire(), $this->societe(), ['nom' => 'Grossiste de la société', 'pays' => 'FR']);
        $administrateur = $this->administrateurQuiGere([$this->lyon1]);

        $this->dansLEspaceDeLaSociete($this->societe(), $this->proprietaire());
        Livewire::test(ListFournisseursDeLaSociete::class)
            ->assertTableColumnStateSet('cree_dans', 'Lyon 1', $this->cle($deLyon1))
            ->assertTableColumnStateSet('cree_dans', 'Lyon 2', $this->cle($deLyon2))
            ->assertTableColumnStateSet('cree_dans', 'La société', $this->cle($deLaSociete))
            ->assertSee('Lyon 2');

        $this->dansLEspaceDeLaSociete($this->societe(), $administrateur);
        Livewire::test(ListFournisseursDeLaSociete::class)
            ->assertTableColumnStateSet('cree_dans', 'Lyon 1', $this->cle($deLyon1))
            ->assertTableColumnStateSet('cree_dans', '—', $this->cle($deLyon2))
            ->assertTableColumnStateSet('cree_dans', 'La société', $this->cle($deLaSociete))
            ->assertSee('Lyon 1')
            ->assertDontSee('Lyon 2');
    }

    /**
     * La colonne « Achats validés » compte les achats validés de la fiche
     * dans les magasins de la portée, sans les brouillons : tous pour le
     * propriétaire, ceux du magasin de l'administrateur pour lui.
     */
    public function test_la_colonne_des_achats_valides_ne_compte_que_les_magasins_de_la_portee(): void
    {
        $fournisseur = $this->unFournisseurAcheteDansLesDeuxMagasins();
        $sansAchat = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste sans achat']);
        $deMarseille = $this->fournisseurCreeDans($this->marseille, ['nom' => 'Grossiste Marseillais']);
        $this->achatChez($this->marseille, $deMarseille, '50.00');

        foreach ([
            [$this->proprietaire(), 2],
            [$this->administrateurQuiGere([$this->lyon1]), 1],
            [$this->administrateurQuiGere([$this->lyon2]), 1],
            [$this->administrateurQuiGere(), 2],
        ] as [$compte, $attendu]) {
            $this->dansLEspaceDeLaSociete($this->societe(), $compte);
            Livewire::test(ListFournisseursDeLaSociete::class)
                ->assertTableColumnStateSet('achats_valides', $attendu, $this->cle($fournisseur))
                ->assertTableColumnStateSet('achats_valides', 0, $this->cle($sansAchat))
                ->assertCanNotSeeTableRecords([$deMarseille]);
        }
    }

    /**
     * La recherche ignore la casse et les accents, sur le nom et le SIRET,
     * et ne sort jamais de la société.
     */
    public function test_la_recherche_ignore_la_casse_et_les_accents(): void
    {
        $creme = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Crème Gourmande', 'siret' => '12121212000012']);
        $autre = $this->fournisseurCreeDans($this->lyon2, ['nom' => 'Grossiste du Sud', 'siret' => '98765432100019']);
        $deMarseille = $this->fournisseurCreeDans($this->marseille, ['nom' => 'Crème de Marseille']);
        $this->dansLEspaceDeLaSociete($this->societe(), $this->proprietaire());

        Livewire::test(ListFournisseursDeLaSociete::class)
            ->searchTable('CREME')
            ->assertCanSeeTableRecords([$creme])
            ->assertCanNotSeeTableRecords([$autre, $deMarseille])
            ->searchTable('98765432100019')
            ->assertCanSeeTableRecords([$autre])
            ->assertCanNotSeeTableRecords([$creme, $deMarseille]);
    }

    /**
     * La liste vide dit pourquoi elle est vide.
     */
    public function test_la_liste_vide_le_dit(): void
    {
        $this->dansLEspaceDeLaSociete($this->societe(), $this->proprietaire());

        Livewire::test(ListFournisseursDeLaSociete::class)
            ->assertSee('Aucun fournisseur pour le moment')
            ->assertSee('Créez le premier fournisseur de la société ici');
    }

    // ----------------------------------------------------------------- accès

    /**
     * Le propriétaire et l'administrateur coché ouvrent la liste, la fiche et
     * la modification ; l'administrateur sans la case, un responsable, un
     * vendeur, un collaborateur du cabinet lié et le propriétaire du cabinet
     * n'en ouvrent aucune, même avec l'adresse de la page.
     */
    public function test_seuls_le_proprietaire_et_l_administrateur_coche_ouvrent_les_pages(): void
    {
        $fiche = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais']);
        $archivee = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste fermé']);
        $this->archiverLeFournisseurDeLaSociete($archivee);
        $collaborateur = $this->collaborateurDuCabinetLie($this->lyon1);
        $proprietaireDuCabinet = $this->proprietaireDuCabinet($collaborateur->societe);
        $refuses = [
            'administrateur sans la case' => $this->administrateur($this->lyon1),
            'responsable' => $this->responsable($this->lyon1),
            'vendeur' => $this->membre($this->lyon1, RoleMagasin::Vendeur),
            'collaborateur du cabinet' => $collaborateur,
            'propriétaire du cabinet' => $proprietaireDuCabinet,
        ];

        foreach ([$this->proprietaire(), $this->administrateurQuiGere()] as $compte) {
            $this->dansLEspaceDeLaSociete($this->societe(), $compte);
            $this->assertTrue(FournisseurDeLaSocieteResource::canViewAny());
            Livewire::test(ListFournisseursDeLaSociete::class)->assertSuccessful();
            Livewire::test(VoirFournisseurDeLaSociete::class, ['record' => $fiche->getRouteKey()])->assertSuccessful();
            Livewire::test(ModifierFournisseurDeLaSociete::class, ['record' => $fiche->getRouteKey()])->assertSuccessful();
        }

        foreach ($refuses as $nom => $compte) {
            $this->dansLEspaceDeLaSociete($this->societe(), $compte);
            $this->assertFalse(FournisseurDeLaSocieteResource::canViewAny(), $nom);
            Livewire::test(ListFournisseursDeLaSociete::class)->assertForbidden();
            Livewire::test(VoirFournisseurDeLaSociete::class, ['record' => $fiche->getRouteKey()])->assertForbidden();
            Livewire::test(VoirFournisseurDeLaSociete::class, ['record' => $archivee->getRouteKey()])->assertForbidden();
            Livewire::test(ModifierFournisseurDeLaSociete::class, ['record' => $fiche->getRouteKey()])->assertForbidden();
        }
    }

    /**
     * L'expert-comptable déclaré par la société, qui est un compte de sa
     * société, n'a pas l'autorisation « Gérer les fournisseurs de la
     * société » : aucune page ne s'ouvre pour lui.
     */
    public function test_l_expert_comptable_de_la_societe_n_ouvre_aucune_page(): void
    {
        $fiche = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais']);
        $expert = $this->expertComptable($this->lyon1);

        $this->dansLEspaceDeLaSociete($this->societe(), $expert);
        $this->assertFalse(FournisseurDeLaSocieteResource::canViewAny());
        Livewire::test(ListFournisseursDeLaSociete::class)->assertForbidden();
        Livewire::test(VoirFournisseurDeLaSociete::class, ['record' => $fiche->getRouteKey()])->assertForbidden();
        Livewire::test(ModifierFournisseurDeLaSociete::class, ['record' => $fiche->getRouteKey()])->assertForbidden();
    }

    /**
     * Les mêmes refus par l'adresse des pages, comme les rend le serveur :
     * 403 pour un compte de la société qui n'a pas le droit.
     */
    public function test_les_adresses_des_pages_repondent_403_a_un_compte_sans_le_droit(): void
    {
        $fiche = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais']);
        $liste = FournisseurDeLaSocieteResource::getUrl('index', panel: 'societe', tenant: $this->societe());
        $vue = FournisseurDeLaSocieteResource::getUrl('view', ['record' => $fiche], panel: 'societe', tenant: $this->societe());
        $modification = FournisseurDeLaSocieteResource::getUrl('edit', ['record' => $fiche], panel: 'societe', tenant: $this->societe());

        foreach ([$this->administrateur($this->lyon1), $this->responsable($this->lyon1)] as $compte) {
            foreach ([$liste, $vue, $modification] as $adresse) {
                $this->flushSession();
                $this->actingAs($compte)->get($adresse)->assertForbidden();
            }
        }

        foreach ([$this->proprietaire(), $this->administrateurQuiGere()] as $compte) {
            foreach ([$liste, $vue, $modification] as $adresse) {
                $this->flushSession();
                $this->actingAs($compte)->get($adresse)->assertOk();
            }
        }
    }

    /**
     * La fiche d'une autre société n'existe pas pour le propriétaire de la
     * société : 404 pour sa fiche et sa modification, sous son adresse comme
     * sous celle de l'autre société.
     */
    public function test_la_fiche_d_une_autre_societe_repond_404(): void
    {
        $deMarseille = $this->fournisseurCreeDans($this->marseille, ['nom' => 'Grossiste Marseillais']);
        $deLyon = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais']);

        foreach (['view', 'edit'] as $page) {
            $this->flushSession();
            $this->actingAs($this->proprietaire())
                ->get(FournisseurDeLaSocieteResource::getUrl($page, ['record' => $deMarseille], panel: 'societe', tenant: $this->societe()))
                ->assertNotFound();
            $this->flushSession();
            $this->actingAs($this->proprietaireDe($this->marseille))
                ->get(FournisseurDeLaSocieteResource::getUrl($page, ['record' => $deLyon], panel: 'societe', tenant: $this->marseille->societe))
                ->assertNotFound();
        }
    }

    /**
     * Une société de services n'a pas de fournisseurs, une société sans
     * magasin n'achète rien : ni l'une ni l'autre n'ouvre la page, même pour
     * son propriétaire.
     */
    public function test_une_societe_de_services_ou_sans_magasin_n_a_pas_la_page(): void
    {
        $services = $this->ouvrirUneSociete(['nom' => 'Dépannage Services', 'type' => TypeDActivite::Services]);
        $sansMagasin = $this->inscrireUneSociete();

        foreach ([
            [$services->societe, $this->proprietaireDe($services)],
            [$sansMagasin, $sansMagasin->proprietaire()->firstOrFail()],
        ] as [$societe, $proprietaire]) {
            $this->dansLEspaceDeLaSociete($societe, $proprietaire);
            $this->assertFalse(FournisseurDeLaSocieteResource::canViewAny());
            Livewire::test(ListFournisseursDeLaSociete::class)->assertForbidden();
        }
    }

    // ------------------------------------------------------------------ menu

    /**
     * Le menu de l'espace de la société : « Fournisseurs » pour le
     * propriétaire et pour l'administrateur coché, qui ne voit alors ni le
     * journal d'audit ni le cabinet comptable ; rien pour l'administrateur
     * sans la case.
     */
    public function test_le_menu_ne_montre_a_l_administrateur_que_ce_que_ses_autorisations_ouvrent(): void
    {
        $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais']);
        $tableauDeBord = TableauDeBord::getUrl(panel: 'societe', tenant: $this->societe());
        $fournisseurs = FournisseurDeLaSocieteResource::getUrl('index', panel: 'societe', tenant: $this->societe());
        $journal = JournalAuditResource::getUrl('index', panel: 'societe', tenant: $this->societe());
        $cabinet = CabinetComptable::getUrl(panel: 'societe', tenant: $this->societe());

        $this->menuDe($this->proprietaire(), $tableauDeBord)->assertOk()->assertSee($fournisseurs, false)->assertSee($journal, false);

        $this->menuDe($this->administrateurQuiGere(), $tableauDeBord)->assertOk()
            ->assertSee($fournisseurs, false)
            ->assertDontSee($journal, false)
            ->assertDontSee($cabinet, false);

        $this->menuDe($this->administrateur($this->lyon1), $tableauDeBord)->assertOk()
            ->assertDontSee($fournisseurs, false)
            ->assertDontSee($journal, false);
    }

    /**
     * La page de ce compte, ouverte comme par une première requête : sans
     * la session ni le menu d'une requête précédente du test. Filament
     * garde le menu qu'il a monté, avec les entrées que le compte d'alors
     * pouvait ouvrir, dans son NavigationManager, lié en scoped() ; le
     * test, qui sert toutes ses requêtes par la même application, oublie
     * ici cette seule instance : oublier toutes les instances scoped()
     * remplacerait aussi le FilamentManager que lisent les vues par
     * filament(), quand la façade Filament, qui garde l'ancien, y pose le
     * panneau et la société de la requête.
     */
    private function menuDe(User $compte, string $page): TestResponse
    {
        $this->flushSession();
        $this->app->forgetInstance(NavigationManager::class);

        return $this->actingAs($compte)->get($page);
    }

    // ----------------------------------------------------------------- fiche

    /**
     * La phrase grise sous le titre : où et quand la fiche est née et a été
     * modifiée en dernier, par qui. Le propriétaire lit le magasin et le
     * jour de chaque écriture ; un administrateur d'un autre magasin ne lit
     * rien d'une fiche écrite seulement hors de sa portée, ni le magasin,
     * ni le jour, ni la phrase, que ni le HTML ni l'état de la page ne
     * portent ; une fiche née dans l'espace de la société le dit.
     */
    public function test_la_phrase_de_la_fiche_ne_nomme_que_les_magasins_de_la_portee(): void
    {
        $proprietaire = $this->proprietaire();
        $deLyon1 = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Alpha']);
        $this->travelTo(self::aParis('2026-10-12 10:00:00'));
        $deLyon2 = $this->fournisseurCreeDans($this->lyon2, ['nom' => 'Grossiste Bêta']);
        $this->travelTo(self::aParis('2026-10-14 10:00:00'));
        $deLaSociete = $this->espace()->creer($proprietaire, $this->societe(), ['nom' => 'Grossiste de la société', 'pays' => 'FR']);

        $this->dansLEspaceDeLaSociete($this->societe(), $proprietaire);
        Livewire::test(VoirFournisseurDeLaSociete::class, ['record' => $deLyon1->getRouteKey()])
            ->assertSee('Créée le 09/10/2026 dans le magasin Lyon 1 ; dernière modification le 09/10/2026 dans le magasin Lyon 1.');
        Livewire::test(VoirFournisseurDeLaSociete::class, ['record' => $deLyon2->getRouteKey()])
            ->assertSee('Créée le 12/10/2026 dans le magasin Lyon 2 ; dernière modification le 12/10/2026 dans le magasin Lyon 2.');
        Livewire::test(VoirFournisseurDeLaSociete::class, ['record' => $deLaSociete->getRouteKey()])
            ->assertSee('Créée le 14/10/2026 dans l\'espace de la société par '.$proprietaire->name.' ; dernière modification le 14/10/2026 dans l\'espace de la société par '.$proprietaire->name.'.');

        $this->dansLEspaceDeLaSociete($this->societe(), $this->administrateurQuiGere([$this->lyon1]));
        Livewire::test(VoirFournisseurDeLaSociete::class, ['record' => $deLyon1->getRouteKey()])
            ->assertSee('Créée le 09/10/2026 dans le magasin Lyon 1 ; dernière modification le 09/10/2026 dans le magasin Lyon 1.');
        $page = Livewire::test(VoirFournisseurDeLaSociete::class, ['record' => $deLyon2->getRouteKey()])
            ->assertSuccessful()
            ->assertSee('Grossiste Bêta')
            ->assertDontSee('Créée le')
            ->assertDontSee('ernière modification')
            ->assertDontSee('Lyon 2')
            ->assertDontSee('dans le magasin');
        $this->assertQueLaPageNeDitPasCeJour($page, '2026-10-12');
        Livewire::test(VoirFournisseurDeLaSociete::class, ['record' => $deLaSociete->getRouteKey()])
            ->assertSee('Créée le 14/10/2026 dans l\'espace de la société par '.$proprietaire->name.' ; dernière modification le 14/10/2026 dans l\'espace de la société par '.$proprietaire->name.'.');
    }

    /**
     * La phrase grise, avec les vrais auteurs des écritures faites dans les
     * magasins et dans l'espace de la société, chacune un autre jour : le
     * propriétaire lit chaque magasin, chaque auteur et chaque jour ; un
     * administrateur de « Lyon 1 » ne lit rien d'une écriture faite dans
     * « Lyon 2 », ni ce magasin, ni son auteur, ni son jour, que ni le HTML
     * ni l'état de la page ne portent : seule la dernière modification
     * reste quand la création est hors de sa portée, seule la création
     * quand la dernière modification l'est, et aucune phrase quand les deux
     * le sont. Il lit tout d'une écriture faite dans « Lyon 1 » ou dans
     * l'espace de la société.
     */
    public function test_la_phrase_de_la_fiche_ne_dit_ni_le_magasin_ni_l_auteur_d_une_ecriture_hors_de_la_portee(): void
    {
        $proprietaire = $this->proprietaire();
        $odile = $this->membre($this->lyon2, RoleMagasin::Responsable, null, ['name' => 'Odile Marchand']);
        $victor = $this->membre($this->lyon2, RoleMagasin::Responsable, null, ['name' => 'Victor Renaud']);
        $lucie = $this->membre($this->lyon1, RoleMagasin::Responsable, null, ['name' => 'Lucie Garnier']);

        $alpha = $this->fournisseurCreePar($odile, $this->lyon2, ['nom' => 'Grossiste Alpha', 'pays' => 'FR']);
        $this->travelTo(self::aParis('2026-10-10 10:00:00'));
        $this->fournisseurModifiePar($victor, $this->lyon2, $alpha, ['telephone' => '04 72 00 00 01']);
        $this->travelTo(self::aParis('2026-10-11 10:00:00'));
        $bravo = $this->fournisseurCreePar($lucie, $this->lyon1, ['nom' => 'Grossiste Bravo', 'pays' => 'FR']);
        $this->travelTo(self::aParis('2026-10-12 10:00:00'));
        $this->fournisseurModifiePar($victor, $this->lyon2, $bravo, ['telephone' => '04 72 00 00 02']);
        $this->travelTo(self::aParis('2026-10-13 10:00:00'));
        $charlie = $this->fournisseurCreePar($odile, $this->lyon2, ['nom' => 'Grossiste Charlie', 'pays' => 'FR']);
        $this->travelTo(self::aParis('2026-10-14 10:00:00'));
        $this->espace()->modifier($proprietaire, $this->societe(), $charlie, FicheLue::de($this->relue($charlie))->valeurs(), ['telephone' => '04 72 00 00 03']);
        $this->travelTo(self::aParis('2026-10-15 10:00:00'));
        $delta = $this->espace()->creer($proprietaire, $this->societe(), ['nom' => 'Grossiste Delta', 'pays' => 'FR']);
        $this->travelTo(self::aParis('2026-10-16 10:00:00'));
        $this->fournisseurModifiePar($victor, $this->lyon2, $delta, ['telephone' => '04 72 00 00 04']);
        $this->travelTo(self::aParis('2026-10-17 10:00:00'));
        $parLaSociete = 'dans l\'espace de la société par '.$proprietaire->name;

        $this->dansLEspaceDeLaSociete($this->societe(), $proprietaire);

        foreach ([
            [$alpha, 'Créée le 09/10/2026 dans le magasin Lyon 2 par Odile Marchand ; dernière modification le 10/10/2026 dans le magasin Lyon 2 par Victor Renaud.'],
            [$bravo, 'Créée le 11/10/2026 dans le magasin Lyon 1 par Lucie Garnier ; dernière modification le 12/10/2026 dans le magasin Lyon 2 par Victor Renaud.'],
            [$charlie, 'Créée le 13/10/2026 dans le magasin Lyon 2 par Odile Marchand ; dernière modification le 14/10/2026 '.$parLaSociete.'.'],
            [$delta, 'Créée le 15/10/2026 '.$parLaSociete.' ; dernière modification le 16/10/2026 dans le magasin Lyon 2 par Victor Renaud.'],
        ] as [$fiche, $phrase]) {
            Livewire::test(VoirFournisseurDeLaSociete::class, ['record' => $fiche->getRouteKey()])->assertSuccessful()->assertSee($phrase);
        }

        $this->dansLEspaceDeLaSociete($this->societe(), $this->administrateurQuiGere([$this->lyon1]));

        foreach ([
            [$alpha, null, ['Créée le', 'ernière modification'], ['2026-10-09', '2026-10-10']],
            [$bravo, 'Créée le 11/10/2026 dans le magasin Lyon 1 par Lucie Garnier.', ['ernière modification'], ['2026-10-12']],
            [$charlie, 'Dernière modification le 14/10/2026 '.$parLaSociete.'.', ['Créée le'], ['2026-10-13']],
            [$delta, 'Créée le 15/10/2026 '.$parLaSociete.'.', ['ernière modification'], ['2026-10-16']],
        ] as [$fiche, $phrase, $partiesAbsentes, $joursAbsents]) {
            $page = Livewire::test(VoirFournisseurDeLaSociete::class, ['record' => $fiche->getRouteKey()])
                ->assertSuccessful()
                ->assertSee($fiche->nom)
                ->assertDontSee($partiesAbsentes)
                ->assertDontSee('Lyon 2')
                ->assertDontSee('Odile Marchand')
                ->assertDontSee('Victor Renaud');

            if ($phrase !== null) {
                $page->assertSee($phrase);
            }

            foreach ($joursAbsents as $jour) {
                $this->assertQueLaPageNeDitPasCeJour($page, $jour);
            }
        }
    }

    /**
     * Un tri forgé sur une date d'écriture de la fiche (updated_at,
     * created_at, deleted_at, dans les deux sens) ne change pas l'ordre de
     * la liste : seule la colonne « Nom » se trie, et la liste revient à
     * son tri par nom, de A à Z (voir FournisseurDeLaSocieteResource::table(),
     * defaultSort) ; l'ordre des fiches ne laisse ainsi deviner le jour
     * d'aucune écriture, même faite dans un magasin hors de la portée d'un
     * administrateur. Les trois fiches sont écrites dans l'ordre inverse
     * de leur nom (« Charlie » puis « Bravo » puis « Alpha »), modifiées
     * dans un autre ordre encore.
     */
    public function test_un_tri_force_sur_une_date_d_ecriture_ne_change_pas_l_ordre_de_la_liste(): void
    {
        $charlie = $this->fournisseurCreeDans($this->lyon2, ['nom' => 'Grossiste Charlie']);
        $this->travelTo(self::aParis('2026-10-10 10:00:00'));
        $bravo = $this->fournisseurCreeDans($this->lyon2, ['nom' => 'Grossiste Bravo']);
        $this->travelTo(self::aParis('2026-10-11 10:00:00'));
        $alpha = $this->fournisseurCreeDans($this->lyon2, ['nom' => 'Grossiste Alpha']);
        $this->travelTo(self::aParis('2026-10-12 10:00:00'));
        $responsable = $this->membre($this->lyon2, RoleMagasin::Responsable, null, ['name' => 'Odile Marchand']);
        $this->fournisseurModifiePar($responsable, $this->lyon2, $bravo, ['telephone' => '04 72 00 00 05']);
        $this->travelTo(self::aParis('2026-10-13 10:00:00'));

        foreach ([$this->proprietaire(), $this->administrateurQuiGere([$this->lyon1])] as $compte) {
            $this->dansLEspaceDeLaSociete($this->societe(), $compte);

            foreach (['updated_at', 'created_at', 'deleted_at', 'cree_dans_magasin_id', 'modifie_dans_magasin_id'] as $colonne) {
                Livewire::test(ListFournisseursDeLaSociete::class)
                    ->sortTable($colonne, 'asc')
                    ->assertCanSeeTableRecords([$alpha, $bravo, $charlie], inOrder: true)
                    ->sortTable($colonne, 'desc')
                    ->assertCanSeeTableRecords([$alpha, $bravo, $charlie], inOrder: true);
            }
        }
    }

    /**
     * Le tableau « Achats par magasin » : une ligne par magasin, le total
     * en dernière ligne, au centime, sans les brouillons, et la ligne qui
     * le dit ; le nom du magasin ouvre la fiche du fournisseur dans ce
     * magasin.
     */
    public function test_le_tableau_des_achats_par_magasin_montre_les_totaux_de_chaque_magasin(): void
    {
        $fournisseur = $this->unFournisseurAcheteDansLesDeuxMagasins();
        $this->dansLEspaceDeLaSociete($this->societe(), $this->proprietaire());

        Livewire::test(VoirFournisseurDeLaSociete::class, ['record' => $fournisseur->getRouteKey()])
            ->assertSee('Achats par magasin')
            ->assertSeeInOrder(['Lyon 1', $this->euros(10000), 'Lyon 2', $this->euros(2000), 'Total', $this->euros(12000), $this->euros(1000), $this->euros(11000)])
            ->assertSee('01/10/2026')
            ->assertSee('02/10/2026')
            ->assertDontSee('03/10/2026')
            ->assertSee('Seuls les achats validés et les avoirs émis comptent ; les brouillons ne comptent pas.')
            ->assertDontSee('Marseille')
            ->assertSee(FournisseurResource::getUrl('view', ['record' => $fournisseur], panel: 'app', tenant: $this->lyon1), false)
            ->assertSee(FournisseurResource::getUrl('view', ['record' => $fournisseur], panel: 'app', tenant: $this->lyon2), false)
            ->assertDontSee(FournisseurResource::getUrl('view', ['record' => $fournisseur], panel: 'app', tenant: $this->marseille), false);
    }

    /**
     * Un magasin sans aucun achat chez le fournisseur a sa ligne, à zéro, et
     * une fiche sans achat montre tous les magasins de la portée à zéro.
     */
    public function test_un_magasin_sans_achat_a_sa_ligne_a_zero(): void
    {
        $fournisseur = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste sans achat']);
        $this->dansLEspaceDeLaSociete($this->societe(), $this->proprietaire());

        Livewire::test(VoirFournisseurDeLaSociete::class, ['record' => $fournisseur->getRouteKey()])
            ->assertSeeInOrder(['Lyon 1', '–', 'Lyon 2', '–', 'Total'])
            ->assertDontSee($this->euros(100));
    }

    /**
     * Un administrateur d'un seul magasin ne voit dans le tableau ni le nom,
     * ni le nombre, ni le montant des autres magasins : sa ligne et son
     * total, rien d'autre.
     */
    public function test_le_tableau_d_un_administrateur_ne_compte_que_les_magasins_de_sa_portee(): void
    {
        $fournisseur = $this->unFournisseurAcheteDansLesDeuxMagasins();

        $this->dansLEspaceDeLaSociete($this->societe(), $this->administrateurQuiGere([$this->lyon1]));
        Livewire::test(VoirFournisseurDeLaSociete::class, ['record' => $fournisseur->getRouteKey()])
            ->assertSeeInOrder(['Lyon 1', $this->euros(10000), 'Total', $this->euros(10000)])
            ->assertDontSee('Lyon 2')
            ->assertDontSee($this->euros(12000))
            ->assertDontSee($this->euros(11000))
            ->assertDontSee('02/10/2026')
            ->assertSee(FournisseurResource::getUrl('view', ['record' => $fournisseur], panel: 'app', tenant: $this->lyon1), false)
            ->assertDontSee(FournisseurResource::getUrl('view', ['record' => $fournisseur], panel: 'app', tenant: $this->lyon2), false);

        $this->dansLEspaceDeLaSociete($this->societe(), $this->administrateurQuiGere([$this->lyon2]));
        Livewire::test(VoirFournisseurDeLaSociete::class, ['record' => $fournisseur->getRouteKey()])
            ->assertSeeInOrder(['Lyon 2', $this->euros(2000), $this->euros(1000), 'Total', $this->euros(2000), $this->euros(1000), $this->euros(1000)])
            ->assertDontSee('Lyon 1')
            ->assertDontSee($this->euros(10000))
            ->assertDontSee('01/10/2026');
    }

    /**
     * Une fiche archivée reste lisible avec ses totaux, mais le nom d'un
     * magasin n'y est plus un lien : un magasin ne montre pas les fiches
     * archivées.
     */
    public function test_une_fiche_archivee_garde_ses_totaux_sans_lien_vers_les_magasins(): void
    {
        $fournisseur = $this->unFournisseurAcheteDansLesDeuxMagasins();
        $this->archiverLeFournisseurDeLaSociete($fournisseur);
        $this->dansLEspaceDeLaSociete($this->societe(), $this->proprietaire());

        Livewire::test(VoirFournisseurDeLaSociete::class, ['record' => $fournisseur->getRouteKey()])
            ->assertSeeInOrder(['Lyon 1', $this->euros(10000), 'Lyon 2', $this->euros(2000), 'Total', $this->euros(12000)])
            ->assertDontSee(FournisseurResource::getUrl('view', ['record' => $fournisseur], panel: 'app', tenant: $this->lyon1), false)
            ->assertDontSee(FournisseurResource::getUrl('view', ['record' => $fournisseur], panel: 'app', tenant: $this->lyon2), false);
    }

    /**
     * Un administrateur qui n'a pas « voir les fournisseurs » dans un
     * magasin de sa portée lit pourtant les totaux de ce magasin, mais son
     * nom n'y est pas un lien : il mènerait à un refus.
     */
    public function test_le_nom_d_un_magasin_n_est_un_lien_que_si_le_compte_y_voit_les_fournisseurs(): void
    {
        $fournisseur = $this->unFournisseurAcheteDansLesDeuxMagasins();
        $modele = array_values(array_diff(
            PermissionRegistry::modeleDeLAdministrateur($this->societe()->type_activite),
            [PermissionRegistry::FOURNISSEUR_VIEW],
        ));
        $administrateur = $this->administrateur($this->lyon1, null, [AutorisationsSociete::FOURNISSEURS_GERER], $modele);
        $this->assertNotContains(PermissionRegistry::FOURNISSEUR_VIEW, $administrateur->autorisationsDans($this->lyon1));
        $this->dansLEspaceDeLaSociete($this->societe(), $administrateur);

        Livewire::test(VoirFournisseurDeLaSociete::class, ['record' => $fournisseur->getRouteKey()])
            ->assertSeeInOrder(['Lyon 1', $this->euros(10000), 'Lyon 2', $this->euros(2000), 'Total', $this->euros(12000)])
            ->assertDontSee(FournisseurResource::getUrl('view', ['record' => $fournisseur], panel: 'app', tenant: $this->lyon1), false)
            ->assertDontSee(FournisseurResource::getUrl('view', ['record' => $fournisseur], panel: 'app', tenant: $this->lyon2), false);
    }

    /**
     * Un achat d'une autre société chez un fournisseur du même identifiant,
     * ou d'un autre fournisseur de la société, n'entre jamais dans les
     * totaux de la fiche.
     */
    public function test_les_achats_d_un_autre_fournisseur_et_d_une_autre_societe_ne_comptent_pas(): void
    {
        $fournisseur = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais']);
        $autre = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Autre grossiste']);
        $deMarseille = $this->fournisseurCreeDans($this->marseille, ['nom' => 'Grossiste Marseillais']);
        $this->achatChez($this->lyon1, $fournisseur, '10.00');
        $this->achatChez($this->lyon1, $autre, '500.00');
        $this->achatChez($this->marseille, $deMarseille, '900.00');
        $this->dansLEspaceDeLaSociete($this->societe(), $this->proprietaire());

        Livewire::test(VoirFournisseurDeLaSociete::class, ['record' => $fournisseur->getRouteKey()])
            ->assertSeeInOrder(['Total', $this->euros(1000)])
            ->assertDontSee($this->euros(50000))
            ->assertDontSee($this->euros(90000));
    }

    /**
     * Le tableau « Achats par magasin » additionne les HT que chaque facture
     * d'achat enregistre, en centimes : dans « Lyon 1 », un achat de 10,00 €
     * HT dont la facture écrit 2,01 € de TVA et deux achats de 0,03 € HT
     * (0,04 € TTC chacun), 10,06 € ; dans « Lyon 2 », un achat à deux taux,
     * 10,00 € HT à 20 % et 3,33 € HT à 5,5 %, 13,33 € ; au total, 23,39 €.
     * Le tableau ne montre que des HT : ni la TVA écrite ni un TTC.
     */
    public function test_le_tableau_additionne_les_ht_enregistres_de_plusieurs_taux_au_centime(): void
    {
        $fournisseur = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais']);
        $this->achatAuxMontantsDuFournisseur($this->lyon1, $fournisseur, [['taux' => '20', 'prix_ht' => '10.00']], [['taux_tva' => '20', 'montant_tva' => '2.01']], '2026-10-01');
        $this->achatChez($this->lyon1, $fournisseur, '0.03', '2026-10-02');
        $this->achatChez($this->lyon1, $fournisseur, '0.03', '2026-10-03');
        $this->achatAuxMontantsDuFournisseur($this->lyon2, $fournisseur, [['taux' => '20', 'prix_ht' => '10.00'], ['taux' => '5.5', 'prix_ht' => '3.33']], [['taux_tva' => '20', 'montant_tva' => '2.01']], '2026-10-04');
        $this->dansLEspaceDeLaSociete($this->societe(), $this->proprietaire());

        Livewire::test(VoirFournisseurDeLaSociete::class, ['record' => $fournisseur->getRouteKey()])
            ->assertSeeInOrder(['Lyon 1', $this->euros(1006), 'Lyon 2', $this->euros(1333), 'Total', $this->euros(2339)])
            ->assertSee('03/10/2026')
            ->assertSee('04/10/2026')
            ->assertDontSee($this->euros(1201))
            ->assertDontSee($this->euros(1552))
            ->assertDontSee($this->euros(2761));
    }

    // -------------------------------------------------------------- création

    /**
     * Le propriétaire crée une fiche dans la fenêtre « Nouveau fournisseur » :
     * elle naît dans l'espace de la société (aucun magasin), à son nom, et
     * s'inscrit au journal d'audit ; elle est ensuite proposée dans chacun
     * des magasins de la société, jamais dans une autre société, ce que le
     * test lit hors de l'espace de la société, dont le contexte n'ouvre
     * jamais le magasin d'une autre société (voir TenantContext::set()).
     */
    public function test_le_proprietaire_cree_une_fiche_dans_la_fenetre(): void
    {
        $proprietaire = $this->proprietaire();
        $this->dansLEspaceDeLaSociete($this->societe(), $proprietaire);

        Livewire::test(ListFournisseursDeLaSociete::class)
            ->assertActionVisible('create')
            ->callAction('create', ['nom' => 'Grossiste de la société', 'siret' => '73282932000074', 'pays' => 'FR'])
            ->assertHasNoActionErrors()
            ->assertNotified('Fournisseur créé.');

        $fiche = Fournisseur::query()->where('nom', 'Grossiste de la société')->firstOrFail();
        $this->assertSame(
            [$this->societe()->id, '73282932000074', null, null, $proprietaire->id],
            [$fiche->societe_id, $fiche->siret, $fiche->cree_dans_magasin_id, $fiche->modifie_dans_magasin_id, $fiche->cree_par],
        );
        $this->assertCount(1, $this->entreesDAudit($this->societe(), ActionAuditee::FournisseurCree));
        app(TenantContext::class)->clear();

        foreach ([$this->lyon1, $this->lyon2] as $magasin) {
            $this->assertSame([$fiche->id], app(TenantContext::class)->runAs($magasin, fn (): array => array_values(array_map(intval(...), Fournisseur::query()->pluck('id')->all()))));
        }

        $this->assertSame([], app(TenantContext::class)->runAs($this->marseille, fn (): array => Fournisseur::query()->pluck('id')->all()));
    }

    /**
     * L'administrateur coché crée une fiche de la même façon, à son nom.
     */
    public function test_l_administrateur_coche_cree_une_fiche_dans_la_fenetre(): void
    {
        $administrateur = $this->administrateurQuiGere([$this->lyon1]);
        $this->dansLEspaceDeLaSociete($this->societe(), $administrateur);

        Livewire::test(ListFournisseursDeLaSociete::class)
            ->callAction('create', ['nom' => 'Grossiste de l\'administrateur', 'pays' => 'FR'])
            ->assertHasNoActionErrors();

        $fiche = Fournisseur::query()->where('nom', 'Grossiste de l\'administrateur')->firstOrFail();
        $this->assertSame([$administrateur->id, null], [$fiche->cree_par, $fiche->cree_dans_magasin_id]);
        $this->assertCount(1, $this->entreesDAudit($this->societe(), ActionAuditee::FournisseurCree));
    }

    /**
     * Le nom est obligatoire : la fenêtre refuse une fiche sans nom, et rien
     * ne s'écrit.
     */
    public function test_le_nom_est_obligatoire(): void
    {
        $this->dansLEspaceDeLaSociete($this->societe(), $this->proprietaire());

        Livewire::test(ListFournisseursDeLaSociete::class)
            ->callAction('create', ['nom' => '', 'pays' => 'FR'])
            ->assertHasActionErrors(['nom' => 'required']);

        $this->assertSame(0, Fournisseur::withTrashed()->count());
    }

    /**
     * Un SIRET déjà pris dans la société, par une fiche active ou archivée,
     * écrite dans un magasin ou dans l'espace de la société, est refusé sous
     * son champ avec le message de cette page, qui sait restaurer ; rien ne
     * s'écrit. Le SIRET d'une autre société est accepté.
     */
    public function test_un_siret_deja_pris_dans_la_societe_est_refuse_et_celui_d_une_autre_societe_accepte(): void
    {
        $this->fournisseurCreeDans($this->lyon2, ['nom' => 'Actif', 'siret' => '12121212000012']);
        $archive = $this->espace()->creer($this->proprietaire(), $this->societe(), ['nom' => 'Archivé', 'siret' => '98765432100019', 'pays' => 'FR']);
        $this->archiverLeFournisseurDeLaSociete($archive);
        $this->fournisseurCreeDans($this->marseille, ['nom' => 'Grossiste Marseillais', 'siret' => '73282932000074']);
        $this->dansLEspaceDeLaSociete($this->societe(), $this->proprietaire());

        foreach (['12121212000012', '98765432100019'] as $siret) {
            Livewire::test(ListFournisseursDeLaSociete::class)
                ->callAction('create', ['nom' => 'Doublon', 'siret' => $siret, 'pays' => 'FR'])
                ->assertHasActionErrors(['siret' => self::siretPris()]);
        }

        $this->assertSame(2, Fournisseur::withTrashed()->count());

        Livewire::test(ListFournisseursDeLaSociete::class)
            ->callAction('create', ['nom' => 'Grossiste Lyonnais', 'siret' => '73282932000074', 'pays' => 'FR'])
            ->assertHasNoActionErrors();

        $this->assertSame(1, Fournisseur::query()->where('siret', '73282932000074')->count());
    }

    /**
     * Un SIRET libre à la validation qu'une autre personne enregistre juste
     * avant l'écriture est refusé par une notification claire, avec le
     * message de cette page, sans erreur du serveur ; rien ne s'écrit.
     */
    public function test_un_siret_pris_entre_la_validation_et_l_ecriture_est_refuse_par_une_notification(): void
    {
        $this->dansLEspaceDeLaSociete($this->societe(), $this->proprietaire());
        $deja = false;
        Fournisseur::creating(function () use (&$deja): void {
            if ($deja) {
                return;
            }

            $deja = true;
            $this->fournisseurCreeDans($this->lyon2, ['nom' => 'Grossiste du Sud', 'siret' => '73282932000074']);
        });

        Livewire::test(ListFournisseursDeLaSociete::class)
            ->callAction('create', ['nom' => 'Grossiste', 'siret' => '73282932000074', 'pays' => 'FR'])
            ->assertNotified(FournisseurDeLaSocieteResource::SIRET_PRIS);

        $this->assertNotSame(DoublonDUneFiche::SIRET_PRIS, FournisseurDeLaSocieteResource::SIRET_PRIS);
        $this->assertSame(0, Fournisseur::withTrashed()->count());
    }

    // ------------------------------------------------------------------ pays

    /**
     * La fiche écrit le pays par son nom, jamais par son code à deux lettres.
     */
    public function test_la_fiche_ecrit_le_nom_du_pays(): void
    {
        $francais = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais', 'pays' => 'FR']);
        $belge = $this->fournisseurCreeDans($this->lyon2, ['nom' => 'Brasserie belge', 'pays' => 'BE']);
        $this->dansLEspaceDeLaSociete($this->societe(), $this->proprietaire());

        Livewire::test(VoirFournisseurDeLaSociete::class, ['record' => $francais->getRouteKey()])->assertSuccessful()->assertSee('France');
        Livewire::test(VoirFournisseurDeLaSociete::class, ['record' => $belge->getRouteKey()])->assertSuccessful()->assertSee('Belgique');
    }

    /**
     * L'espace de la société dit le refus d'un SIRET pris avec sa phrase,
     * qui sait le reconnaître à son type (SiretDeFournisseurDejaPris), jamais
     * à son message : le refus typé change de phrase, le même message sur
     * une autre exception, et toute autre exception, passent tels quels.
     */
    public function test_le_refus_du_siret_se_reconnait_a_son_type_et_non_a_son_message(): void
    {
        $this->dansLEspaceDeLaSociete($this->societe(), $this->proprietaire());
        $refus = new SiretDeFournisseurDejaPris;

        $this->assertThrows(fn () => FournisseurDeLaSocieteResource::avecLeRefusDeLaSociete(fn () => throw $refus), SiretDeFournisseurDejaPris::class, FournisseurDeLaSocieteResource::SIRET_PRIS);
        $this->assertThrows(fn () => FournisseurDeLaSocieteResource::avecLeRefusDeLaSociete(fn () => throw new LogicException(DoublonDUneFiche::SIRET_PRIS)), LogicException::class, DoublonDUneFiche::SIRET_PRIS);
        $this->assertThrows(fn () => FournisseurDeLaSocieteResource::avecLeRefusDeLaSociete(fn () => throw new LogicException('Autre refus.')), LogicException::class, 'Autre refus.');
        $this->assertSame('Ce SIRET est déjà celui d\'un autre fournisseur de la société, peut-être archivé : affichez les fournisseurs archivés pour le restaurer.', FournisseurDeLaSocieteResource::SIRET_PRIS);
        $this->assertSame(DoublonDUneFiche::SIRET_PRIS, $refus->getMessage());
    }

    // ---------------------------------------------------------- modification

    /**
     * Le propriétaire corrige une fiche : seule sa correction s'écrit, au
     * nom du propriétaire, sans magasin, au journal d'audit, et l'écran
     * revient à la liste. Le nom du magasin de création reste celui de la
     * fiche.
     */
    public function test_le_proprietaire_modifie_une_fiche_et_revient_a_la_liste(): void
    {
        $proprietaire = $this->proprietaire();
        $fiche = $this->fournisseurCreeDans($this->lyon2, ['nom' => 'Grossiste Lyonnais', 'telephone' => '01 02 03 04 05']);
        $this->dansLEspaceDeLaSociete($this->societe(), $proprietaire);

        Livewire::test(ModifierFournisseurDeLaSociete::class, ['record' => $fiche->getRouteKey()])
            ->assertSee('Modifier Grossiste Lyonnais')
            ->fillForm(['telephone' => '04 72 00 00 00'])
            ->call('save')
            ->assertHasNoFormErrors()
            ->assertRedirect(FournisseurDeLaSocieteResource::getUrl('index'));

        $relue = $this->relue($fiche);
        $this->assertSame(['04 72 00 00 00', $this->lyon2->id, null, $proprietaire->id], [$relue->telephone, $relue->cree_dans_magasin_id, $relue->modifie_dans_magasin_id, $relue->modifie_par]);
        $this->assertCount(1, $this->entreesDAudit($this->societe(), ActionAuditee::FournisseurModifie));
    }

    /**
     * La page de modification ne garde dans son état, que le navigateur lit
     * (wire:snapshot), que les champs de la fiche : ni ses auteurs, ni leurs
     * noms, ni le magasin de ses écritures, ni leurs dates. Un
     * administrateur de « Lyon 1 » qui ouvre une fiche créée puis modifiée
     * dans « Lyon 2 » n'y lit ni ses auteurs ni « Lyon 2 », pas même dans le
     * HTML état compris, et le propriétaire ne reçoit pas davantage que ces
     * champs. La correction de l'administrateur s'enregistre, hors d'un
     * magasin, sans rien perdre de la fiche.
     */
    public function test_la_page_de_modification_ne_garde_ni_les_auteurs_ni_les_magasins_des_ecritures_de_la_fiche(): void
    {
        $fiche = $this->fournisseurCreePar($this->membre($this->lyon2, RoleMagasin::Responsable, null, ['name' => 'Odile Marchand']), $this->lyon2, ['nom' => 'Grossiste Lyonnais', 'pays' => 'FR']);
        $this->fournisseurModifiePar($this->membre($this->lyon2, RoleMagasin::Responsable, null, ['name' => 'Victor Renaud']), $this->lyon2, $fiche, ['telephone' => '04 72 00 00 00']);
        $administrateur = $this->administrateurQuiGere([$this->lyon1]);

        foreach ([$this->proprietaire(), $administrateur] as $compte) {
            $this->dansLEspaceDeLaSociete($this->societe(), $compte);
            $page = Livewire::test(ModifierFournisseurDeLaSociete::class, ['record' => $fiche->getRouteKey()])
                ->assertSuccessful()
                ->assertFormSet(['nom' => 'Grossiste Lyonnais', 'telephone' => '04 72 00 00 00']);

            $this->assertQueLaPageNeGardeQueLesChampsDuFournisseur($page, [$this->lyon2->id], ['Odile Marchand', 'Victor Renaud', 'Lyon 2']);
        }

        $page->fillForm(['ville' => 'Villeurbanne'])->call('save')->assertHasNoFormErrors();

        $relue = $this->relue($fiche);
        $this->assertSame(
            ['Villeurbanne', 'Grossiste Lyonnais', '04 72 00 00 00', $this->lyon2->id, null, $administrateur->id],
            [$relue->ville, $relue->nom, $relue->telephone, $relue->cree_dans_magasin_id, $relue->modifie_dans_magasin_id, $relue->modifie_par],
        );
    }

    /**
     * Le formulaire de modification refuse un SIRET pris par une autre
     * fiche de la société, archivée comprise, avec le message de cette page,
     * et accepte le SIRET de la fiche modifiée elle-même.
     */
    public function test_la_modification_refuse_un_siret_pris_par_une_autre_fiche(): void
    {
        $fiche = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais', 'siret' => '12121212000012']);
        $archive = $this->fournisseurCreeDans($this->lyon2, ['nom' => 'Archivé', 'siret' => '98765432100019']);
        $this->archiverLeFournisseurDeLaSociete($archive);
        $this->dansLEspaceDeLaSociete($this->societe(), $this->proprietaire());

        Livewire::test(ModifierFournisseurDeLaSociete::class, ['record' => $fiche->getRouteKey()])
            ->fillForm(['siret' => '98765432100019'])
            ->call('save')
            ->assertHasFormErrors(['siret' => self::siretPris()]);

        Livewire::test(ModifierFournisseurDeLaSociete::class, ['record' => $fiche->getRouteKey()])
            ->fillForm(['siret' => '12121212000012', 'ville' => 'Lyon'])
            ->call('save')
            ->assertHasNoFormErrors();

        $this->assertSame('12121212000012', $this->relue($fiche)->siret);
    }

    /**
     * La page corrige l'adresse e-mail qu'elle a lue ; une autre personne
     * l'a changée entre-temps : l'enregistrement est refusé avec un message
     * qui dit quoi faire, et rien ne s'écrit.
     */
    public function test_une_correction_sur_un_attribut_change_entre_temps_est_refusee(): void
    {
        $proprietaire = $this->proprietaire();
        $fiche = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste', 'email' => 'ancien@grossiste.test', 'telephone' => '01 02 03 04 05']);
        $this->dansLEspaceDeLaSociete($this->societe(), $proprietaire);
        $page = Livewire::test(ModifierFournisseurDeLaSociete::class, ['record' => $fiche->getRouteKey()]);

        $this->espace()->modifier($proprietaire, $this->societe(), $fiche, FicheLue::de($this->relue($fiche))->valeurs(), ['email' => 'commandes@grossiste.test']);
        $page->fillForm(['email' => 'contact@grossiste.test', 'telephone' => '04 72 00 00 00'])
            ->call('save')
            ->assertNotified(GererLesFournisseursDeLaSocieteAction::REFUS_PERIMEE);

        $relue = $this->relue($fiche);
        $this->assertSame(['commandes@grossiste.test', '01 02 03 04 05'], [$relue->email, $relue->telephone]);
    }

    /**
     * Une fiche archivée se modifie depuis l'espace de la société, par le
     * propriétaire comme par l'administrateur coché : « Modifier » reste sur
     * sa ligne et sur sa fiche, à côté de « Restaurer » (jamais
     * « Archiver »), l'enregistrement revient à la liste, la fiche reste
     * archivée et n'est écrite dans aucun magasin, et le journal d'audit
     * garde la modification, jamais une restauration.
     */
    public function test_une_fiche_archivee_se_modifie_depuis_la_page_et_reste_archivee(): void
    {
        $fiche = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais', 'telephone' => '01 02 03 04 05']);
        $this->archiverLeFournisseurDeLaSociete($fiche);

        foreach ([[$this->proprietaire(), '04 72 00 00 00'], [$this->administrateurQuiGere(), '04 72 00 00 01']] as [$compte, $telephone]) {
            $this->dansLEspaceDeLaSociete($this->societe(), $compte);

            Livewire::test(VoirFournisseurDeLaSociete::class, ['record' => $fiche->getRouteKey()])
                ->assertActionVisible('edit')
                ->assertActionVisible('restaurer')
                ->assertActionHidden('archiver');
            Livewire::test(ListFournisseursDeLaSociete::class)
                ->filterTable('trashed', true)
                ->assertTableActionVisible('view', $this->cle($fiche))
                ->assertTableActionVisible('edit', $this->cle($fiche))
                ->assertTableActionVisible('restaurer', $this->cle($fiche))
                ->assertTableActionHidden('archiver', $this->cle($fiche));

            Livewire::test(ModifierFournisseurDeLaSociete::class, ['record' => $fiche->getRouteKey()])
                ->assertSuccessful()
                ->assertSee('Modifier Grossiste Lyonnais')
                ->fillForm(['telephone' => $telephone])
                ->call('save')
                ->assertHasNoFormErrors()
                ->assertRedirect(FournisseurDeLaSocieteResource::getUrl('index'));

            $relue = $this->relue($fiche);
            $this->assertSame([true, $telephone, $compte->id, null], [$relue->trashed(), $relue->telephone, $relue->modifie_par, $relue->modifie_dans_magasin_id], $compte->name);
        }

        $this->assertCount(2, $this->entreesDAudit($this->societe(), ActionAuditee::FournisseurModifie));
        $this->assertCount(0, $this->entreesDAudit($this->societe(), ActionAuditee::FournisseurRestaure));
    }

    /**
     * Une page de modification restée ouverte pendant qu'une autre personne
     * archive la fiche l'enregistre quand même : la fiche reste archivée.
     */
    public function test_une_page_de_modification_restee_ouverte_enregistre_une_fiche_archivee_entre_temps(): void
    {
        $fiche = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais', 'telephone' => '01 02 03 04 05']);
        $this->dansLEspaceDeLaSociete($this->societe(), $this->proprietaire());
        $page = Livewire::test(ModifierFournisseurDeLaSociete::class, ['record' => $fiche->getRouteKey()]);

        $this->archiverLeFournisseurDeLaSociete($fiche);
        $page->fillForm(['telephone' => '04 72 00 00 00'])
            ->call('save')
            ->assertHasNoFormErrors()
            ->assertRedirect(FournisseurDeLaSocieteResource::getUrl('index'));

        $this->assertSame([true, '04 72 00 00 00'], [$this->relue($fiche)->trashed(), $this->relue($fiche)->telephone]);
    }

    // ------------------------------------------------- archivage, restauration

    /**
     * « Archiver » sur une ligne, par le propriétaire puis par
     * l'administrateur coché : la fiche disparaît de la liste, n'est plus
     * proposée dans aucun magasin, et le geste s'inscrit au journal d'audit.
     * « Restaurer » la rend à la liste et aux magasins.
     */
    public function test_archiver_et_restaurer_depuis_la_liste(): void
    {
        $proprietaire = $this->proprietaire();
        $administrateur = $this->administrateurQuiGere();
        $fiche = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais']);
        $autre = $this->fournisseurCreeDans($this->lyon2, ['nom' => 'Autre grossiste']);
        $identifiantsVusDansLyon2 = fn (): array => app(TenantContext::class)->runAs($this->lyon2, fn (): array => array_values(array_map(intval(...), Fournisseur::query()->orderBy('id')->pluck('id')->all())));

        $this->dansLEspaceDeLaSociete($this->societe(), $proprietaire);
        Livewire::test(ListFournisseursDeLaSociete::class)
            ->assertTableActionVisible('archiver', $this->cle($fiche))
            ->assertTableActionHidden('restaurer', $this->cle($fiche))
            ->callTableAction('archiver', $this->cle($fiche))
            ->assertNotified('Fournisseur archivé.')
            ->assertCanNotSeeTableRecords([$fiche])
            ->assertCanSeeTableRecords([$autre]);

        $this->assertTrue($this->relue($fiche)->trashed());
        $this->assertFalse($this->relue($autre)->trashed());
        $this->assertSame([$autre->id], $identifiantsVusDansLyon2());
        $this->assertCount(1, $this->entreesDAudit($this->societe(), ActionAuditee::FournisseurArchive));

        $this->dansLEspaceDeLaSociete($this->societe(), $administrateur);
        Livewire::test(ListFournisseursDeLaSociete::class)
            ->filterTable('trashed', true)
            ->assertTableColumnStateSet('etat', 'Archivé', $this->cle($fiche))
            ->assertTableActionHidden('archiver', $this->cle($fiche))
            ->assertTableActionVisible('restaurer', $this->cle($fiche))
            ->callTableAction('restaurer', $this->cle($fiche))
            ->assertNotified('Fournisseur restauré.');

        $this->assertFalse($this->relue($fiche)->trashed());
        $this->assertEqualsCanonicalizing([$fiche->id, $autre->id], $identifiantsVusDansLyon2());
        $this->assertCount(1, $this->entreesDAudit($this->societe(), ActionAuditee::FournisseurRestaure));
    }

    /**
     * « Archiver » et « Restaurer » sur la fiche : l'archivage ramène à la
     * liste, la restauration reste sur la fiche, qui montre alors
     * « Archiver » et plus « Restaurer ».
     */
    public function test_archiver_et_restaurer_depuis_la_fiche(): void
    {
        $fiche = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais']);
        $this->dansLEspaceDeLaSociete($this->societe(), $this->proprietaire());

        Livewire::test(VoirFournisseurDeLaSociete::class, ['record' => $fiche->getRouteKey()])
            ->assertActionVisible('archiver')
            ->assertActionHidden('restaurer')
            ->callAction('archiver')
            ->assertNotified('Fournisseur archivé.')
            ->assertRedirect(FournisseurDeLaSocieteResource::getUrl('index'));

        $this->assertTrue($this->relue($fiche)->trashed());

        $page = Livewire::test(VoirFournisseurDeLaSociete::class, ['record' => $fiche->getRouteKey()])
            ->assertActionHidden('archiver')
            ->assertActionVisible('restaurer')
            ->callAction('restaurer')
            ->assertNotified('Fournisseur restauré.')
            ->assertActionVisible('archiver')
            ->assertActionHidden('restaurer');

        $this->assertFalse($this->relue($fiche)->trashed());
        $this->assertFalse($page->instance()->record->trashed());
    }

    /**
     * Archiver une fiche déjà archivée, ou restaurer une fiche qui ne l'est
     * pas, comme le ferait une page restée ouverte : refusé en notification
     * claire, sans second écrit au journal d'audit.
     */
    public function test_un_archivage_ou_une_restauration_devenu_sans_objet_est_refuse(): void
    {
        $fiche = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais']);
        $this->archiverLeFournisseurDeLaSociete($fiche);
        $this->dansLEspaceDeLaSociete($this->societe(), $this->proprietaire());

        $this->assertFalse(FournisseurDeLaSocieteResource::archiver($this->relue($fiche)));
        $this->assertCount(1, $this->entreesDAudit($this->societe(), ActionAuditee::FournisseurArchive));

        $this->restaurerLeFournisseurDeLaSociete($fiche);
        $this->assertFalse(FournisseurDeLaSocieteResource::restaurer($this->relue($fiche)));
        $this->assertCount(1, $this->entreesDAudit($this->societe(), ActionAuditee::FournisseurRestaure));
    }

    /**
     * Les situations de lecture seule d'une société, avec le message qu'elle
     * donne à tout geste d'écriture.
     *
     * @return array<string, array{string, string}>
     */
    public static function societesEnLectureSeule(): array
    {
        return [
            'société suspendue' => ['suspendue', 'Votre société est suspendue : seules la consultation et les téléchargements restent possibles.'],
            'société résiliée' => ['résiliée', 'Votre société est résiliée : seules la consultation et les téléchargements restent possibles.'],
            'société révoquée' => ['révoquée', 'Votre société est révoquée : seules la consultation et les téléchargements restent possibles.'],
            'inscription close' => ['close', 'L\'inscription de votre société est close : seules la consultation et les téléchargements restent possibles.'],
        ];
    }

    /**
     * Les mêmes situations de lecture seule, sans le message : un écran n'en
     * montre aucun, puisqu'il n'offre plus aucun geste d'écriture.
     *
     * @return array<string, array{string}>
     */
    public static function situationsEnLectureSeule(): array
    {
        return array_map(static fn (array $cas): array => [$cas[0]], self::societesEnLectureSeule());
    }

    private function passerLaSocieteEnLectureSeule(string $situation): void
    {
        match ($situation) {
            'suspendue' => $this->societe()->forceFill(['statut' => StatutSociete::Suspendue])->save(),
            'résiliée' => $this->societe()->forceFill(['statut' => StatutSociete::Resiliee])->save(),
            'révoquée' => $this->societe()->forceFill(['statut' => StatutSociete::Revoquee])->save(),
            'close' => $this->societe()->forceFill(['validee_le' => null, 'close_le' => now(), 'motif_cloture' => MotifCloture::Refus])->save(),
        };
    }

    /**
     * Une société en lecture seule (suspendue, résiliée, révoquée,
     * inscription close) se consulte, comme le reste de son espace : la
     * liste et la fiche, archivée ou non, s'ouvrent pour le propriétaire et
     * l'administrateur coché, mais « Nouveau fournisseur », « Modifier »,
     * « Archiver » et « Restaurer » n'y sont plus, la page de modification
     * est refusée, et une requête forgée n'écrit rien.
     */
    #[DataProvider('situationsEnLectureSeule')]
    public function test_une_societe_en_lecture_seule_se_consulte_sans_aucun_bouton_d_ecriture(string $situation): void
    {
        $comptes = [$this->proprietaire(), $this->administrateurQuiGere()];
        $fiche = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais', 'telephone' => '01 02 03 04 05']);
        $archivee = $this->fournisseurCreeDans($this->lyon2, ['nom' => 'Grossiste fermé']);
        $this->archiverLeFournisseurDeLaSociete($archivee);
        $this->passerLaSocieteEnLectureSeule($situation);
        $avant = $this->instantaneDesTables('fournisseurs', 'journal_audit');

        foreach ($comptes as $compte) {
            $this->dansLEspaceDeLaSociete($this->societe(), $compte);

            $liste = Livewire::test(ListFournisseursDeLaSociete::class)
                ->assertSuccessful()
                ->assertActionHidden('create')
                ->assertCanSeeTableRecords([$fiche])
                ->assertTableActionVisible('view', $this->cle($fiche))
                ->assertTableActionHidden('edit', $this->cle($fiche))
                ->assertTableActionHidden('archiver', $this->cle($fiche))
                ->filterTable('trashed', true)
                ->assertCanSeeTableRecords([$archivee])
                ->assertTableActionVisible('view', $this->cle($archivee))
                ->assertTableActionHidden('edit', $this->cle($archivee))
                ->assertTableActionHidden('restaurer', $this->cle($archivee));
            $this->forgerLAction($liste, 'create', ['nom' => 'Grossiste forgé', 'pays' => 'FR']);
            $this->forgerLActionDeLigne($liste, 'archiver', $fiche);
            $this->forgerLActionDeLigne($liste, 'restaurer', $archivee);

            $laFiche = Livewire::test(VoirFournisseurDeLaSociete::class, ['record' => $fiche->getRouteKey()])
                ->assertSuccessful()
                ->assertSee('Grossiste Lyonnais')
                ->assertActionHidden('edit')
                ->assertActionHidden('archiver');
            $this->forgerLAction($laFiche, 'archiver');
            Livewire::test(VoirFournisseurDeLaSociete::class, ['record' => $archivee->getRouteKey()])
                ->assertSuccessful()
                ->assertActionHidden('edit')
                ->assertActionHidden('restaurer');
            Livewire::test(ModifierFournisseurDeLaSociete::class, ['record' => $fiche->getRouteKey()])->assertForbidden();
            Livewire::test(ModifierFournisseurDeLaSociete::class, ['record' => $archivee->getRouteKey()])->assertForbidden();
        }

        $this->assertSame($avant, $this->instantaneDesTables('fournisseurs', 'journal_audit'));
    }

    /**
     * Une société en lecture seule refuse aussi chaque geste côté serveur,
     * même demandé sans écran : création, modification (d'une fiche archivée
     * comme d'une autre), archivage et restauration, par le propriétaire et
     * par l'administrateur coché, avec le message de la société, et rien ne
     * s'écrit ni au journal d'audit.
     */
    #[DataProvider('societesEnLectureSeule')]
    public function test_une_societe_en_lecture_seule_refuse_chaque_geste_avec_son_message(string $situation, string $message): void
    {
        $comptes = [$this->proprietaire(), $this->administrateurQuiGere()];
        $fiche = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais', 'telephone' => '01 02 03 04 05']);
        $archivee = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste fermé']);
        $this->archiverLeFournisseurDeLaSociete($archivee);
        $lue = FicheLue::de($this->relue($fiche))->valeurs();
        $lueArchivee = FicheLue::de($this->relue($archivee))->valeurs();
        $this->passerLaSocieteEnLectureSeule($situation);
        $avant = $this->instantaneDesTables('fournisseurs', 'journal_audit');

        foreach ($comptes as $compte) {
            foreach ([
                fn () => $this->espace()->creer($compte, $this->societe(), ['nom' => 'Nouveau', 'pays' => 'FR']),
                fn () => $this->espace()->modifier($compte, $this->societe(), $fiche, $lue, ['telephone' => '04 72 00 00 00']),
                fn () => $this->espace()->modifier($compte, $this->societe(), $archivee, $lueArchivee, ['telephone' => '04 72 00 00 00']),
                fn () => $this->espace()->archiver($compte, $this->societe(), $fiche),
                fn () => $this->espace()->restaurer($compte, $this->societe(), $archivee),
            ] as $geste) {
                $this->assertThrows($geste, LogicException::class, $message);
            }
        }

        $this->assertSame($avant, $this->instantaneDesTables('fournisseurs', 'journal_audit'));
    }

    // ------------------------------------------------------------ autorisation

    /**
     * La case « Gérer les fournisseurs de la société » est proposée au
     * propriétaire qui crée un administrateur, et jamais précochée.
     */
    public function test_la_case_est_proposee_et_jamais_precochee(): void
    {
        $this->dansLEspaceDeLaSociete($this->societe(), $this->proprietaire());

        $page = Livewire::test(ListMembres::class)
            ->mountAction('creerUnAdministrateur')
            ->assertSee(AutorisationsSociete::libelles()[AutorisationsSociete::FOURNISSEURS_GERER]);

        $this->assertNotContains(AutorisationsSociete::FOURNISSEURS_GERER, $page->get('mountedActionsData.0.autorisations_societe'));
        $this->assertNotContains(AutorisationsSociete::FOURNISSEURS_GERER, AutorisationsSociete::modeleDeLAdministrateur());
    }
}
