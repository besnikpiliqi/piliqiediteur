<?php

namespace Tests\Feature\Filament;

use App\Domain\Authorization\PermissionRegistry;
use App\Domain\Contacts\Models\Fournisseur;
use App\Domain\Contacts\Support\DoublonDUneFiche;
use App\Domain\Tenancy\Enums\ActionAuditee;
use App\Domain\Tenancy\Enums\RoleMagasin;
use App\Domain\Tenancy\Models\Magasin;
use App\Domain\Tenancy\Services\TenantContext;
use App\Filament\App\Resources\FactureAchatResource\Pages\CreateFactureAchat;
use App\Filament\App\Resources\FactureAchatResource\Pages\EditFactureAchat;
use Closure;
use Filament\Forms\Components\Select;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Livewire\Livewire;
use Tests\TestCase;

/**
 * La fenêtre « Nouveau fournisseur » du champ « Fournisseur » d'une facture
 * d'achat (voir FactureAchatResource et FournisseurResource::creerUnFournisseur()) :
 * qui peut créer un fournisseur le crée là, pour toute la société, par
 * l'action du domaine ; elle suit les règles de la fiche, dont le SIRET
 * unique dans la société, archivés compris ; qui ne le peut pas n'a pas le
 * bouton « + ».
 *
 * La société « Lyon » a deux magasins, « Lyon 1 » et « Lyon 2 » ; la société
 * « Marseille » en a un.
 */
class NouveauFournisseurDepuisUnAchatTest extends TestCase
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

    /**
     * Le message contient « : », que Livewire lirait comme le nom d'une
     * règle : il se compare donc aux messages eux-mêmes.
     */
    private static function siretPris(): Closure
    {
        return fn (array $reglesEnEchec, array $messages): bool => $messages === [DoublonDUneFiche::SIRET_PRIS];
    }

    /**
     * Qui peut créer un fournisseur le crée depuis la facture d'achat : la
     * fiche naît dans le magasin actif, à son nom, est choisie dans la
     * facture, et s'inscrit au journal d'audit.
     */
    public function test_qui_peut_creer_un_fournisseur_le_cree_depuis_la_facture_d_achat_et_il_est_choisi(): void
    {
        $responsable = $this->responsable($this->lyon2);
        $this->dansLeMagasin($this->lyon2, $responsable);

        $page = Livewire::test(CreateFactureAchat::class)
            ->assertFormComponentActionVisible('fournisseur_id', 'createOption')
            ->callFormComponentAction('fournisseur_id', 'createOption', data: ['nom' => 'Nouveau grossiste', 'siret' => '73282932000074', 'pays' => 'FR'])
            ->assertHasNoFormComponentActionErrors();

        $fournisseur = Fournisseur::query()->where('nom', 'Nouveau grossiste')->firstOrFail();
        $this->assertSame([$this->lyon1->societe_id, '73282932000074', $this->lyon2->id, $responsable->id], [$fournisseur->societe_id, $fournisseur->siret, $fournisseur->cree_dans_magasin_id, $fournisseur->cree_par]);
        $page->assertFormSet(['fournisseur_id' => $fournisseur->id]);
        $this->assertCount(1, $this->entreesDAudit($this->lyon1->societe, ActionAuditee::FournisseurCree));
    }

    /**
     * Le même geste depuis la modification d'une facture d'achat en
     * brouillon.
     */
    public function test_la_fenetre_est_offerte_aussi_a_la_modification_d_une_facture_d_achat(): void
    {
        $fournisseur = $this->fournisseurCreeDans($this->lyon2, ['nom' => 'Grossiste Bêta']);
        $achat = $this->achatChez($this->lyon2, $fournisseur, '10.00', '2026-10-01', false);
        $this->dansLeMagasin($this->lyon2, $this->responsable($this->lyon2));

        Livewire::test(EditFactureAchat::class, ['record' => $achat->getRouteKey()])
            ->assertFormComponentActionVisible('fournisseur_id', 'createOption')
            ->callFormComponentAction('fournisseur_id', 'createOption', data: ['nom' => 'Autre grossiste', 'pays' => 'FR'])
            ->assertHasNoFormComponentActionErrors();

        $this->assertSame(1, Fournisseur::query()->where('nom', 'Autre grossiste')->count());
    }

    /**
     * Sans le droit de créer un fournisseur, la fenêtre n'est pas offerte à
     * un vendeur qui voit et saisit les achats ; un appel forgé (Livewire
     * appelé comme si le bouton « + » était là, la fenêtre montée puis
     * envoyée avec ses données) ne la monte pas et ne crée rien.
     */
    public function test_sans_le_droit_de_creer_un_fournisseur_la_fenetre_n_est_pas_offerte(): void
    {
        $vendeur = $this->membre($this->lyon2, RoleMagasin::Vendeur, [PermissionRegistry::FACTURE_ACHAT_VIEW, PermissionRegistry::FACTURE_ACHAT_CREER, PermissionRegistry::FOURNISSEUR_VIEW]);
        $this->dansLeMagasin($this->lyon2, $vendeur);

        Livewire::test(CreateFactureAchat::class)
            ->assertFormComponentActionHidden('fournisseur_id', 'createOption')
            ->call('mountFormComponentAction', 'data.fournisseur_id', 'createOption')
            ->assertSet('mountedFormComponentActions', [])
            ->set([
                'mountedFormComponentActionsComponents' => ['data.fournisseur_id'],
                'mountedFormComponentActionsArguments' => [[]],
                'mountedFormComponentActionsData' => [['nom' => 'Nouveau grossiste', 'pays' => 'FR']],
                'mountedFormComponentActions' => ['createOption'],
            ])
            ->call('callMountedFormComponentAction');

        $this->assertSame(0, Fournisseur::query()->count());
    }

    /**
     * Un SIRET déjà pris dans la société, par une fiche active ou archivée,
     * écrite dans un autre magasin, est refusé sous son champ, avec le
     * message de l'éditeur ; rien ne s'écrit.
     */
    public function test_un_siret_deja_pris_dans_la_societe_est_refuse_dans_la_fenetre(): void
    {
        $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Actif', 'siret' => '12121212000012']);
        $archive = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Archivé', 'siret' => '98765432100019']);
        $this->archiverLeFournisseurDeLaSociete($archive);
        $this->dansLeMagasin($this->lyon2, $this->responsable($this->lyon2));

        foreach (['12121212000012', '98765432100019'] as $siret) {
            Livewire::test(CreateFactureAchat::class)
                ->callFormComponentAction('fournisseur_id', 'createOption', data: ['nom' => 'Doublon', 'siret' => $siret, 'pays' => 'FR'])
                ->assertHasFormComponentActionErrors(['siret' => self::siretPris()]);
        }

        $this->assertSame(2, Fournisseur::withTrashed()->count());
    }

    /**
     * Le SIRET d'une autre société ne se refuse pas : chaque société a ses
     * fournisseurs.
     */
    public function test_le_siret_d_un_fournisseur_d_une_autre_societe_est_accepte(): void
    {
        $this->fournisseurCreeDans($this->marseille, ['nom' => 'Grossiste Marseillais', 'siret' => '12121212000012']);
        $this->dansLeMagasin($this->lyon2, $this->responsable($this->lyon2));

        Livewire::test(CreateFactureAchat::class)
            ->callFormComponentAction('fournisseur_id', 'createOption', data: ['nom' => 'Grossiste Lyonnais', 'siret' => '12121212000012', 'pays' => 'FR'])
            ->assertHasNoFormComponentActionErrors();

        $this->assertSame(1, Fournisseur::query()->where('siret', '12121212000012')->count());
    }

    /**
     * La facture modifiée porte un identifiant ; le fournisseur de même
     * identifiant garde son SIRET : le refuser prouve que la règle d'unicité
     * ignore la seule fiche modifiée par un formulaire de fournisseur, jamais
     * l'enregistrement du formulaire parent.
     */
    public function test_un_siret_pris_par_le_fournisseur_de_meme_identifiant_que_la_facture_est_refuse(): void
    {
        $fournisseur = $this->fournisseurCreeDans($this->lyon2, ['nom' => 'Grossiste Bêta', 'siret' => '12121212000012']);
        $achat = $this->achatChez($this->lyon2, $fournisseur, '10.00', '2026-10-01', false);
        $memeIdentifiant = Fournisseur::query()->withoutGlobalScopes()->whereKey($achat->id)->first()
            ?? app(TenantContext::class)->runAs($this->lyon2, fn (): Fournisseur => Fournisseur::factory()->create(['id' => $achat->id, 'nom' => 'Même identifiant', 'siret' => '98765432100019']));
        $siret = (string) $memeIdentifiant->siret;
        $this->dansLeMagasin($this->lyon2, $this->responsable($this->lyon2));

        Livewire::test(EditFactureAchat::class, ['record' => $achat->getRouteKey()])
            ->callFormComponentAction('fournisseur_id', 'createOption', data: ['nom' => 'Doublon', 'siret' => $siret, 'pays' => 'FR'])
            ->assertHasFormComponentActionErrors(['siret' => self::siretPris()]);

        $this->assertSame(0, Fournisseur::query()->where('nom', 'Doublon')->count());
    }

    /**
     * Un SIRET encore libre à la validation, qu'une autre personne enregistre
     * juste avant l'écriture, est refusé comme par le formulaire : une
     * notification claire, jamais une erreur du serveur, et rien ne s'écrit.
     */
    public function test_un_siret_pris_entre_la_validation_et_l_ecriture_est_refuse_par_une_notification(): void
    {
        $this->dansLeMagasin($this->lyon2, $this->responsable($this->lyon2));
        $deja = false;
        Fournisseur::creating(function () use (&$deja): void {
            if ($deja) {
                return;
            }

            $deja = true;
            Fournisseur::factory()->create(['nom' => 'Grossiste du Sud', 'siret' => '73282932000074']);
        });

        Livewire::test(CreateFactureAchat::class)
            ->callFormComponentAction('fournisseur_id', 'createOption', data: ['nom' => 'Grossiste', 'siret' => '73282932000074', 'pays' => 'FR'])
            ->assertNotified(DoublonDUneFiche::SIRET_PRIS);

        $this->assertSame(0, Fournisseur::query()->count());
    }

    /**
     * Le fournisseur créé dans la fenêtre est celui de la société : il est
     * proposé dans ses autres magasins et jamais dans une autre société.
     */
    public function test_le_fournisseur_cree_dans_la_fenetre_est_propose_dans_les_autres_magasins_de_la_societe(): void
    {
        $this->dansLeMagasin($this->lyon2, $this->responsable($this->lyon2));
        Livewire::test(CreateFactureAchat::class)
            ->callFormComponentAction('fournisseur_id', 'createOption', data: ['nom' => 'Nouveau grossiste', 'pays' => 'FR'])
            ->assertHasNoFormComponentActionErrors();
        $identifiant = Fournisseur::query()->where('nom', 'Nouveau grossiste')->firstOrFail()->id;

        $this->dansLeMagasin($this->lyon1, $this->responsable($this->lyon1));
        Livewire::test(CreateFactureAchat::class)
            ->assertFormFieldExists('fournisseur_id', fn (Select $champ): bool => in_array($identifiant, array_keys($champ->getOptions()), true));

        $this->dansLeMagasin($this->marseille, $this->responsable($this->marseille));
        Livewire::test(CreateFactureAchat::class)
            ->assertFormFieldExists('fournisseur_id', fn (Select $champ): bool => ! in_array($identifiant, array_keys($champ->getOptions()), true));
    }
}
