<?php

namespace Tests\Feature\Filament;

use App\Domain\Authorization\PermissionRegistry;
use App\Domain\Contacts\Actions\ArchiverUneFicheAction;
use App\Domain\Contacts\Actions\ModifierUneFicheAction;
use App\Domain\Contacts\Models\Fournisseur;
use App\Domain\Contacts\Support\DoublonDUneFiche;
use App\Domain\Tenancy\Enums\RoleMagasin;
use App\Domain\Tenancy\Models\Magasin;
use App\Filament\App\Resources\FournisseurResource;
use App\Filament\App\Resources\FournisseurResource\Pages\CreateFournisseur;
use App\Filament\App\Resources\FournisseurResource\Pages\EditFournisseur;
use App\Filament\App\Resources\FournisseurResource\Pages\ListFournisseurs;
use App\Models\User;
use Closure;
use Filament\Facades\Filament;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Livewire\Livewire;
use LogicException;
use Tests\TestCase;

/**
 * Un fournisseur est de la société, proposé dans chacun de ses magasins :
 * la base refuse deux fournisseurs de la société avec le même SIRET,
 * archivés compris, quel que soit le magasin qui les a écrits ; le
 * formulaire le dit clairement ; un magasin crée et modifie un
 * fournisseur, il ne l'archive ni ne le restaure jamais.
 */
class FournisseurResourceTest extends TestCase
{
    use RefreshDatabase;

    private const MESSAGE_PROPRE_ENTREPRISE = 'Ce SIRET est celui de votre propre entreprise : un achat entre magasins d\'une même société n\'est pas un achat.';

    /**
     * Le message contient « : », que Livewire lirait comme le nom d'une
     * règle : il se compare donc aux messages eux-mêmes.
     */
    private static function siretPris(): Closure
    {
        return fn (array $reglesEnEchec, array $messages): bool => $messages === [DoublonDUneFiche::SIRET_PRIS];
    }

    /**
     * Une société « Lyon » à deux magasins, « Lyon 1 » et « Lyon 2 » ; aucun
     * contexte ne reste actif pour l'écran, qui s'ouvre par dansLeMagasin().
     *
     * @return array{0: Magasin, 1: Magasin}
     */
    private function lyonEtSesDeuxMagasins(): array
    {
        $lyon1 = $this->ouvrirUneSociete(['nom' => 'Lyon 1']);
        $lyon2 = $this->ouvrirUnAutreMagasin($lyon1, ['nom' => 'Lyon 2']);

        return [$lyon1, $lyon2];
    }

    private function connecterLeProprietaire(): void
    {
        $proprietaire = User::factory()->create();
        $magasin = $this->ouvrirUneSociete(['nom' => 'Ma Boutique'], $proprietaire);
        $this->actingAs($proprietaire);
        Filament::setTenant($magasin);
    }

    public function test_le_siret_d_un_autre_fournisseur_du_magasin_est_refuse(): void
    {
        $this->connecterLeProprietaire();
        Fournisseur::factory()->create(['siret' => '12121212000012']);

        Livewire::test(CreateFournisseur::class)
            ->fillForm(['nom' => 'Grossiste B', 'siret' => '12121212000012'])
            ->call('create')
            ->assertHasFormErrors(['siret' => self::siretPris()]);

        $this->assertSame(1, Fournisseur::query()->count());
    }

    public function test_le_siret_d_un_fournisseur_archive_est_refuse(): void
    {
        $this->connecterLeProprietaire();
        $this->archiverLeFournisseurDeLaSociete(Fournisseur::factory()->create(['siret' => '12121212000012']));

        Livewire::test(CreateFournisseur::class)
            ->fillForm(['nom' => 'Grossiste B', 'siret' => '12121212000012'])
            ->call('create')
            ->assertHasFormErrors(['siret' => self::siretPris()]);

        $this->assertSame(1, Fournisseur::withTrashed()->count());
    }

    public function test_la_modification_refuse_le_siret_d_un_autre_fournisseur_et_garde_le_sien(): void
    {
        $this->connecterLeProprietaire();
        Fournisseur::factory()->create(['siret' => '12121212000012']);
        $fournisseur = Fournisseur::factory()->create(['siret' => '98765432100019', 'telephone' => '0102030405']);

        Livewire::test(EditFournisseur::class, ['record' => $fournisseur->getRouteKey()])
            ->fillForm(['siret' => '12121212000012'])
            ->call('save')
            ->assertHasFormErrors(['siret' => self::siretPris()]);
        Livewire::test(EditFournisseur::class, ['record' => $fournisseur->getRouteKey()])
            ->fillForm(['nom' => 'Grossiste renommé'])
            ->call('save')
            ->assertHasNoFormErrors();

        $this->assertSame(['Grossiste renommé', '98765432100019'], [$fournisseur->fresh()->nom, $fournisseur->fresh()->siret]);
    }

    /**
     * La règle ne regarde que la société : une autre société peut acheter
     * chez le même fournisseur.
     */
    public function test_le_siret_d_un_fournisseur_d_une_autre_societe_est_accepte(): void
    {
        $this->ouvrirUneSociete(['nom' => 'Autre boutique']);
        Fournisseur::factory()->create(['siret' => '12121212000012']);
        $this->connecterLeProprietaire();

        Livewire::test(CreateFournisseur::class)
            ->fillForm(['nom' => 'Grossiste A', 'siret' => '12121212000012'])
            ->call('create')
            ->assertHasNoFormErrors();

        $this->assertSame(1, Fournisseur::query()->where('siret', '12121212000012')->count());
    }

    public function test_un_siret_qui_ne_compte_pas_14_chiffres_est_refuse(): void
    {
        $this->connecterLeProprietaire();

        Livewire::test(CreateFournisseur::class)
            ->fillForm(['nom' => 'Grossiste A', 'siret' => '1212121200001'])
            ->call('create')
            ->assertHasFormErrors(['siret' => 'Le SIRET compte 14 chiffres, sans espace.']);

        $this->assertSame(0, Fournisseur::query()->count());
    }

    public function test_un_numero_de_tva_sans_le_code_du_pays_est_refuse(): void
    {
        $this->connecterLeProprietaire();

        Livewire::test(CreateFournisseur::class)
            ->fillForm(['nom' => 'Grossiste A', 'numero_tva' => '32 123 456 789'])
            ->call('create')
            ->assertHasFormErrors(['numero_tva' => 'Le n° de TVA commence par les deux lettres du pays (FR...), suivies de 2 à 13 chiffres ou lettres ; les espaces, points et tirets ne comptent pas.']);

        $this->assertSame(0, Fournisseur::query()->count());
    }

    /**
     * Même règle que pour un client : saisi avec ses séparateurs, le n° de
     * TVA s'enregistre sans eux, en majuscules.
     */
    public function test_le_numero_de_tva_s_enregistre_sans_separateurs(): void
    {
        $this->connecterLeProprietaire();

        Livewire::test(CreateFournisseur::class)
            ->fillForm(['nom' => 'Brasserie de Namur', 'numero_tva' => 'be 0123.456.789'])
            ->call('create')
            ->assertHasNoFormErrors();

        $this->assertDatabaseHas('fournisseurs', ['nom' => 'Brasserie de Namur', 'numero_tva' => 'BE0123456789']);
    }

    /**
     * Le SIRET est facultatif : le n° de TVA de l'entreprise du magasin,
     * saisi seul, est refusé aussi.
     */
    public function test_le_numero_de_tva_de_l_entreprise_du_magasin_est_refuse(): void
    {
        $magasin = $this->ouvrirUneSociete(['nom' => 'Ma Boutique', 'siren' => '100000009', 'numero_tva' => 'FR88100000009']);
        $proprietaire = $magasin->societe->proprietaire;
        $this->actingAs($proprietaire);
        Filament::setTenant($magasin);

        Livewire::test(CreateFournisseur::class)
            ->fillForm(['nom' => 'Ma Boutique Lyon', 'numero_tva' => 'FR88100000009'])
            ->call('create')
            ->assertHasFormErrors(['numero_tva' => fn (array $reglesEnEchec, array $messages): bool => $messages === ['Ce n° de TVA est celui de votre propre entreprise : un achat entre magasins d\'une même société n\'est pas un achat.']]);

        $this->assertSame(0, Fournisseur::query()->count());
    }

    public function test_un_numero_de_tva_au_format_est_accepte(): void
    {
        $this->connecterLeProprietaire();

        Livewire::test(CreateFournisseur::class)
            ->fillForm(['nom' => 'Grossiste A', 'numero_tva' => 'FR56121212120'])
            ->call('create')
            ->assertHasNoFormErrors();

        $this->assertDatabaseHas('fournisseurs', ['nom' => 'Grossiste A', 'numero_tva' => 'FR56121212120']);
    }

    /**
     * Acheter à un autre magasin de la même société n'est pas un achat.
     */
    public function test_le_siret_d_un_etablissement_de_l_entreprise_du_magasin_est_refuse(): void
    {
        $magasin = $this->ouvrirUneSociete(['nom' => 'Ma Boutique', 'siren' => '100000009']);
        $proprietaire = $magasin->societe->proprietaire;
        $this->actingAs($proprietaire);
        Filament::setTenant($magasin);

        Livewire::test(CreateFournisseur::class)
            ->fillForm(['nom' => 'Ma Boutique Lyon', 'siret' => '10000000900025'])
            ->call('create')
            ->assertHasFormErrors(['siret' => fn (array $reglesEnEchec, array $messages): bool => $messages === [self::MESSAGE_PROPRE_ENTREPRISE]]);

        $this->assertSame(0, Fournisseur::query()->count());
    }

    /**
     * Le SIRET d'un fournisseur d'un autre magasin de la société, actif ou
     * archivé, est refusé à la création et à la modification, depuis
     * « Lyon 2 » : un fournisseur est de la société.
     */
    public function test_le_siret_d_un_fournisseur_d_un_autre_magasin_de_la_societe_est_refuse(): void
    {
        [$lyon1, $lyon2] = $this->lyonEtSesDeuxMagasins();
        $this->fournisseurCreeDans($lyon1, ['siret' => '12121212000012']);
        $this->archiverLeFournisseurDeLaSociete($this->fournisseurCreeDans($lyon1, ['siret' => '98765432100019']));
        $propre = $this->fournisseurCreeDans($lyon2, ['siret' => null, 'nom' => 'Grossiste de Lyon 2']);
        $this->dansLeMagasin($lyon2, $this->proprietaireDe($lyon2));

        foreach (['12121212000012', '98765432100019'] as $siret) {
            Livewire::test(CreateFournisseur::class)
                ->fillForm(['nom' => 'Grossiste B', 'siret' => $siret])
                ->call('create')
                ->assertHasFormErrors(['siret' => self::siretPris()]);
            Livewire::test(EditFournisseur::class, ['record' => $propre->getRouteKey()])
                ->fillForm(['siret' => $siret])
                ->call('save')
                ->assertHasFormErrors(['siret' => self::siretPris()]);
        }

        $this->assertSame(3, Fournisseur::withTrashed()->count());
        $this->assertNull($propre->fresh()->siret);
    }

    /**
     * La fermeture « ignorable » n'ignore que la fiche modifiée : elle
     * garde son SIRET, et ne peut pas prendre celui d'un autre fournisseur
     * de la société, écrit dans un autre magasin.
     */
    public function test_la_modification_garde_son_propre_siret_et_ne_garde_que_lui(): void
    {
        [$lyon1, $lyon2] = $this->lyonEtSesDeuxMagasins();
        $fiche = $this->fournisseurCreeDans($lyon1, ['siret' => '12121212000012', 'nom' => 'Grossiste Lyonnais']);
        $this->fournisseurCreeDans($lyon2, ['siret' => '98765432100019']);
        $this->dansLeMagasin($lyon2, $this->proprietaireDe($lyon2));

        Livewire::test(EditFournisseur::class, ['record' => $fiche->getRouteKey()])
            ->fillForm(['siret' => '12121212000012', 'telephone' => '0400000000'])
            ->call('save')
            ->assertHasNoFormErrors();
        Livewire::test(EditFournisseur::class, ['record' => $fiche->getRouteKey()])
            ->fillForm(['siret' => '98765432100019'])
            ->call('save')
            ->assertHasFormErrors(['siret' => self::siretPris()]);

        $this->assertSame(['12121212000012', '0400000000'], [$fiche->fresh()->siret, $fiche->fresh()->telephone]);
    }

    /**
     * Une fiche créée dans « Lyon 1 » s'ouvre et se modifie depuis « Lyon
     * 2 », pour toute la société ; elle garde son magasin de création et
     * retient « Lyon 2 » comme magasin de sa dernière écriture. Sa page n'a
     * aucune action d'archivage : un magasin n'archive jamais un
     * fournisseur.
     */
    public function test_un_fournisseur_d_un_autre_magasin_de_la_societe_se_modifie_depuis_ce_magasin_sans_s_archiver(): void
    {
        [$lyon1, $lyon2] = $this->lyonEtSesDeuxMagasins();
        $fiche = $this->fournisseurCreeDans($lyon1, ['nom' => 'Grossiste Lyonnais', 'telephone' => null]);
        $this->dansLeMagasin($lyon2, $this->proprietaireDe($lyon2));

        Livewire::test(EditFournisseur::class, ['record' => $fiche->getRouteKey()])
            ->assertSuccessful()
            ->assertActionDoesNotExist('archiver')
            ->fillForm(['telephone' => '0400000000'])
            ->call('save')
            ->assertHasNoFormErrors();

        $modifiee = Fournisseur::query()->findOrFail($fiche->id);
        $this->assertSame(['0400000000', $lyon1->id, $lyon2->id], [$modifiee->telephone, $modifiee->cree_dans_magasin_id, $modifiee->modifie_dans_magasin_id]);
        $this->assertNotSoftDeleted($fiche);
    }

    /**
     * La page de modification ne garde dans son état, que le navigateur lit
     * (wire:snapshot), que les champs de la fiche : une fiche créée puis
     * modifiée dans « Lyon 1 » par deux de ses responsables, ouverte dans
     * « Lyon 2 » par un responsable ou par un vendeur qui gère les
     * fournisseurs, ne dit ni ses auteurs, ni leurs noms, ni « Lyon 1 », ni
     * son identifiant, ni les dates de ses écritures. La correction du
     * vendeur s'enregistre, au nom de « Lyon 2 », sans rien perdre de la
     * fiche.
     */
    public function test_la_page_de_modification_ne_garde_ni_les_auteurs_ni_le_magasin_des_ecritures_de_la_fiche(): void
    {
        [$lyon1, $lyon2] = $this->lyonEtSesDeuxMagasins();
        $fiche = $this->fournisseurCreePar($this->membre($lyon1, RoleMagasin::Responsable, null, ['name' => 'Odile Marchand']), $lyon1, ['nom' => 'Grossiste Lyonnais', 'pays' => 'FR']);
        $this->fournisseurModifiePar($this->membre($lyon1, RoleMagasin::Responsable, null, ['name' => 'Victor Renaud']), $lyon1, $fiche, ['telephone' => '04 72 00 00 00']);
        $vendeur = $this->membre($lyon2, RoleMagasin::Vendeur, [PermissionRegistry::FOURNISSEUR_VIEW, PermissionRegistry::FOURNISSEUR_UPDATE]);

        foreach ([$this->responsable($lyon2), $vendeur] as $compte) {
            $this->dansLeMagasin($lyon2, $compte);
            $page = Livewire::test(EditFournisseur::class, ['record' => $fiche->getRouteKey()])
                ->assertSuccessful()
                ->assertFormSet(['nom' => 'Grossiste Lyonnais', 'telephone' => '04 72 00 00 00']);

            $this->assertQueLaPageNeGardeQueLesChampsDuFournisseur($page, [$lyon1->id], ['Odile Marchand', 'Victor Renaud', 'Lyon 1']);
        }

        $page->fillForm(['ville' => 'Villeurbanne'])->call('save')->assertHasNoFormErrors();

        $modifiee = Fournisseur::query()->findOrFail($fiche->id);
        $this->assertSame(
            ['Villeurbanne', 'Grossiste Lyonnais', '04 72 00 00 00', $lyon1->id, $lyon2->id, $vendeur->id],
            [$modifiee->ville, $modifiee->nom, $modifiee->telephone, $modifiee->cree_dans_magasin_id, $modifiee->modifie_dans_magasin_id, $modifiee->modifie_par],
        );
    }

    /**
     * « Sauvegarder » sans rien changer, depuis « Lyon 2 », sur une fiche
     * créée dans « Lyon 1 » par Odile Marchand : la page revient à la liste
     * sans rien écrire. La fiche garde Odile pour auteur, « Lyon 1 » pour
     * magasin et 10 h pour date de sa dernière écriture, et le journal
     * d'audit ne change pas : la page de la société n'apprendra rien de ce
     * « Sauvegarder » (voir ModifierUneFicheAction).
     */
    public function test_sauvegarder_sans_rien_changer_depuis_un_autre_magasin_n_ecrit_rien(): void
    {
        $this->travelTo(self::aParis('2026-10-09 10:00:00'));
        [$lyon1, $lyon2] = $this->lyonEtSesDeuxMagasins();
        $odile = $this->membre($lyon1, RoleMagasin::Responsable, null, ['name' => 'Odile Marchand']);
        $fiche = $this->fournisseurCreePar($odile, $lyon1, ['nom' => 'Grossiste Lyonnais', 'telephone' => '04 72 00 00 00', 'pays' => 'FR']);
        $responsable = $this->responsable($lyon2);
        $this->travelTo(self::aParis('2026-10-09 10:10:00'));
        $avant = $this->instantaneDesTables('fournisseurs', 'journal_audit');
        $this->dansLeMagasin($lyon2, $responsable);

        Livewire::test(EditFournisseur::class, ['record' => $fiche->getRouteKey()])
            ->assertSuccessful()
            ->call('save')
            ->assertHasNoFormErrors()
            ->assertRedirect(FournisseurResource::getUrl('index'));

        $this->assertSame($avant, $this->instantaneDesTables('fournisseurs', 'journal_audit'));
        $relue = Fournisseur::query()->findOrFail($fiche->id);
        $this->assertSame([$odile->id, 'Odile Marchand', $lyon1->id], [$relue->modifie_par, $relue->modifie_par_nom, $relue->modifie_dans_magasin_id]);
    }

    /**
     * La page d'un fournisseur d'une autre société répond 404, comme pour
     * un identifiant qui n'existe pas ; celle d'une fiche de sa société
     * s'ouvre depuis chacun de ses magasins.
     */
    public function test_la_page_d_un_fournisseur_d_une_autre_societe_repond_404(): void
    {
        [$lyon1, $lyon2] = $this->lyonEtSesDeuxMagasins();
        $marseille = $this->ouvrirUneSociete(['nom' => 'Marseille']);
        $fiche = $this->fournisseurCreeDans($lyon1, ['nom' => 'Grossiste Lyonnais']);
        $responsableDeLyon2 = $this->responsableDeTest($lyon2);
        $responsableDeMarseille = $this->responsableDeTest($marseille);

        $this->actingAs($responsableDeLyon2)
            ->get(FournisseurResource::getUrl('edit', ['record' => $fiche, 'tenant' => $lyon2]))
            ->assertSuccessful();
        $this->flushSession();

        $this->actingAs($responsableDeMarseille)
            ->get(FournisseurResource::getUrl('edit', ['record' => $fiche, 'tenant' => $marseille]))
            ->assertNotFound();
    }

    /**
     * La liste de « Lyon 2 » montre les fournisseurs de la société, écrits
     * dans « Lyon 1 » comme dans « Lyon 2 », et jamais ceux d'une autre
     * société.
     */
    public function test_la_liste_montre_les_fournisseurs_de_la_societe_et_jamais_ceux_d_une_autre(): void
    {
        [$lyon1, $lyon2] = $this->lyonEtSesDeuxMagasins();
        $marseille = $this->ouvrirUneSociete(['nom' => 'Marseille']);
        $deLyon1 = $this->fournisseurCreeDans($lyon1, ['nom' => 'Grossiste Lyonnais']);
        $deLyon2 = $this->fournisseurCreeDans($lyon2, ['nom' => 'Grossiste de Villeurbanne']);
        $deMarseille = $this->fournisseurCreeDans($marseille, ['nom' => 'Grossiste Marseillais']);
        $this->dansLeMagasin($lyon2, $this->proprietaireDe($lyon2));

        Livewire::test(ListFournisseurs::class)
            ->assertCanSeeTableRecords([$deLyon1, $deLyon2])
            ->assertCanNotSeeTableRecords([$deMarseille]);
    }

    /**
     * Le message du SIRET déjà pris est celui de l'éditeur, mot pour mot ; il
     * ne nomme aucun magasin ni aucune autre société, même quand la fiche
     * qui le porte a été écrite dans un autre magasin ou archivée.
     */
    public function test_le_refus_du_siret_pris_dit_de_demander_a_la_societe_sans_nommer_aucun_magasin(): void
    {
        [$lyon1, $lyon2] = $this->lyonEtSesDeuxMagasins();
        $this->fournisseurCreeDans($lyon1, ['siret' => '12121212000012']);
        $this->dansLeMagasin($lyon2, $this->proprietaireDe($lyon2));
        $message = 'Ce SIRET est déjà celui d\'un autre fournisseur de la société, peut-être archivé : demandez à la société de le restaurer.';

        $page = Livewire::test(CreateFournisseur::class)
            ->fillForm(['nom' => 'Grossiste B', 'siret' => '12121212000012'])
            ->call('create')
            ->assertHasFormErrors(['siret' => fn (array $reglesEnEchec, array $messages): bool => $messages === [$message]]);

        $this->assertSame($message, DoublonDUneFiche::SIRET_PRIS);
        $this->assertStringNotContainsStringIgnoringCase('lyon', implode(' ', $page->errors()->get('data.siret')));
        $this->assertStringNotContainsStringIgnoringCase('magasin', DoublonDUneFiche::SIRET_PRIS);
    }

    /**
     * La page d'un fournisseur n'a aucun bouton « Archiver » : un magasin
     * n'archive jamais un fournisseur, seule la société le fait.
     */
    public function test_la_page_d_un_fournisseur_n_offre_aucun_archivage(): void
    {
        $this->connecterLeProprietaire();
        $fournisseur = Fournisseur::factory()->create();

        Livewire::test(EditFournisseur::class, ['record' => $fournisseur->getRouteKey()])
            ->assertSuccessful()
            ->assertActionDoesNotExist('archiver');

        $this->assertNotSoftDeleted($fournisseur);
    }

    /**
     * Un fournisseur archivé par la société n'est plus proposé dans la
     * liste, qui n'a ni filtre des archivés, ni « Restaurer », ni action
     * groupée d'archivage : un magasin ne retrouve ni ne restaure une fiche
     * archivée.
     */
    public function test_la_liste_ne_montre_pas_les_fournisseurs_archives_et_n_offre_ni_archivage_ni_restauration(): void
    {
        $this->connecterLeProprietaire();
        $actif = Fournisseur::factory()->create();
        $archive = Fournisseur::factory()->create();
        $this->archiverLeFournisseurDeLaSociete($archive);

        $page = Livewire::test(ListFournisseurs::class)
            ->assertCanSeeTableRecords([$actif])
            ->assertCanNotSeeTableRecords([$archive])
            ->assertTableActionDoesNotExist('restore')
            ->assertTableActionDoesNotExist('delete')
            ->assertTableBulkActionDoesNotExist('delete');
        $table = $page->instance()->getTable();

        $this->assertNull($table->getFilter('trashed'));
        $this->assertSame([], $table->getFilters());
        $this->assertSame([], $table->getBulkActions());
        $this->assertSoftDeleted($archive);
    }

    /**
     * Un observateur, qui voit les fournisseurs, ne restaure pas un
     * fournisseur archivé : aucune action dans la liste, et la restauration
     * demandée à l'action d'une fiche est refusée en disant que seule la
     * société le fait.
     */
    public function test_un_observateur_ne_restaure_pas_un_fournisseur_archive(): void
    {
        $magasin = $this->ouvrirUneSociete(['nom' => 'Ma Boutique']);
        $observateur = $this->membre($magasin, RoleMagasin::Observateur, null, [
            'name' => 'Léa', 'email' => 'lea@example.test',
        ]);
        $this->actingAs($observateur);
        Filament::setTenant($magasin);
        $creee = Fournisseur::factory()->create();
        $this->archiverLeFournisseurDeLaSociete($creee);
        $fournisseur = Fournisseur::withTrashed()->findOrFail($creee->id);

        Livewire::test(ListFournisseurs::class)
            ->assertCanNotSeeTableRecords([$fournisseur])
            ->assertTableActionDoesNotExist('restore');

        $this->assertThrows(fn () => app(ArchiverUneFicheAction::class)->restaurer($observateur, $fournisseur), LogicException::class, ArchiverUneFicheAction::REFUS_FOURNISSEUR);
        $this->assertSoftDeleted($fournisseur);
    }

    /**
     * La page d'un fournisseur, ouverte avant qu'un collègue ne corrige
     * son adresse e-mail, enregistre seulement le téléphone qu'on y
     * corrige : l'adresse du collègue reste.
     */
    public function test_une_page_ouverte_avant_la_correction_d_un_collegue_ne_l_efface_pas(): void
    {
        $this->connecterLeProprietaire();
        $fournisseur = Fournisseur::factory()->create(['nom' => 'Grossiste', 'email' => 'ancien@grossiste.test', 'telephone' => '01 02 03 04 05']);
        $page = Livewire::test(EditFournisseur::class, ['record' => $fournisseur->getRouteKey()]);

        Fournisseur::query()->findOrFail($fournisseur->id)->update(['email' => 'commandes@grossiste.test']);
        $page->fillForm(['telephone' => '04 72 00 00 00'])->call('save')->assertHasNoFormErrors();

        $fournisseur->refresh();
        $this->assertSame(['commandes@grossiste.test', '04 72 00 00 00'], [$fournisseur->email, $fournisseur->telephone]);
    }

    /**
     * La page corrige l'adresse e-mail qu'elle a lue ; un collègue l'a
     * changée entre-temps. L'enregistrement est refusé, avec un message
     * qui dit quoi faire, et rien ne s'écrit.
     */
    public function test_une_correction_sur_un_attribut_change_entre_temps_est_refusee(): void
    {
        $this->connecterLeProprietaire();
        $fournisseur = Fournisseur::factory()->create(['nom' => 'Grossiste', 'email' => 'ancien@grossiste.test', 'telephone' => '01 02 03 04 05']);
        $page = Livewire::test(EditFournisseur::class, ['record' => $fournisseur->getRouteKey()]);

        Fournisseur::query()->findOrFail($fournisseur->id)->update(['email' => 'commandes@grossiste.test']);
        $page->fillForm(['email' => 'contact@grossiste.test', 'telephone' => '04 72 00 00 00'])
            ->call('save')
            ->assertNotified(ModifierUneFicheAction::REFUS_PERIMEE);

        $fournisseur->refresh();
        $this->assertSame(['commandes@grossiste.test', '01 02 03 04 05'], [$fournisseur->email, $fournisseur->telephone]);
    }

    /**
     * La page valide un SIRET encore libre ; un collègue enregistre un
     * fournisseur avec ce SIRET juste avant l'écriture (ici au moment où
     * la page écrit le sien) : l'index unique arrête la modification, la
     * page le dit comme son formulaire, jamais par une erreur du serveur,
     * et la fiche reste telle qu'elle était.
     */
    public function test_un_siret_pris_entre_la_validation_et_l_ecriture_est_refuse_et_le_dit(): void
    {
        $this->connecterLeProprietaire();
        $fournisseur = Fournisseur::factory()->create(['nom' => 'Grossiste', 'siret' => null]);
        $page = Livewire::test(EditFournisseur::class, ['record' => $fournisseur->getRouteKey()])->fillForm(['siret' => '73282932000074']);
        Fournisseur::updating(static function (): void {
            Fournisseur::factory()->create(['nom' => 'Grossiste du Sud', 'siret' => '73282932000074']);
        });

        $page->call('save')->assertNotified(DoublonDUneFiche::SIRET_PRIS);

        $this->assertNull($fournisseur->fresh()->siret);
    }
}
