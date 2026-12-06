<?php

namespace Tests\Feature\Contacts;

use App\Domain\Achats\Models\FactureAchat;
use App\Domain\Contacts\Actions\CreerUneFicheAction;
use App\Domain\Contacts\Actions\ModifierUneFicheAction;
use App\Domain\Contacts\Models\Fournisseur;
use App\Domain\Facturation\Services\CalculateurLigne;
use App\Domain\Tenancy\Actions\FermerMagasinAction;
use App\Domain\Tenancy\Enums\MotifFermeture;
use App\Domain\Tenancy\Models\Magasin;
use App\Domain\Tenancy\Services\TenantContext;
use App\Domain\Tenancy\Support\FicheLue;
use App\Filament\App\Resources\FournisseurResource\Pages\CreateFournisseur;
use App\Filament\App\Resources\FournisseurResource\Pages\EditFournisseur;
use App\Filament\App\Resources\FournisseurResource\Pages\ListFournisseurs;
use App\Filament\App\Resources\FournisseurResource\Pages\ViewFournisseur;
use App\Filament\Societe\Resources\FournisseurDeLaSocieteResource\Pages\VoirFournisseurDeLaSociete;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Livewire\Livewire;
use LogicException;
use PHPUnit\Framework\Attributes\DataProvider;
use Tests\TestCase;

/**
 * Les fournisseurs d'un magasin en lecture seule, fermé temporairement,
 * fermé pour cessation ou cédé : sa liste et sa fiche se lisent, avec les
 * achats qu'il a validés avant sa fermeture ; en créer ou en modifier un
 * depuis ce magasin est refusé avec le message de lecture seule, sans rien
 * écrire ; et ses achats restent comptés dans « Achats par magasin » de
 * l'espace de la société.
 *
 * La société « Lyon » a deux magasins, « Lyon 1 » et « Lyon 2 » : le
 * fournisseur est écrit dans « Lyon 1 » et acheté dans « Lyon 2 », qui ferme
 * ensuite.
 */
class FournisseursDUnMagasinEnLectureSeuleTest extends TestCase
{
    use RefreshDatabase;

    private const MESSAGE = 'Ce magasin est fermé : seules la consultation et les téléchargements restent possibles.';

    private Magasin $lyon1;

    private Magasin $lyon2;

    private Fournisseur $fournisseur;

    private FactureAchat $achat;

    /**
     * @return array<string, array{string}>
     */
    public static function fermetures(): array
    {
        return [
            'fermé temporairement' => ['fermé temporairement'],
            'fermé pour cessation' => ['fermé pour cessation'],
            'cédé' => ['cédé'],
        ];
    }

    /**
     * Le fournisseur de « Lyon 1 », acheté pour 100,00 € HT dans « Lyon 2 »,
     * puis « Lyon 2 » fermé de cette façon par le propriétaire.
     */
    private function fermerLyon2(string $fermeture): void
    {
        $this->travelTo(self::aParis('2026-10-09 10:00:00'));
        $this->lyon1 = $this->ouvrirUneSociete(['nom' => 'Lyon 1']);
        $this->lyon2 = $this->ouvrirUnAutreMagasin($this->lyon1, ['nom' => 'Lyon 2']);
        $this->fournisseur = $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste Lyonnais', 'telephone' => '0100000000', 'pays' => 'FR']);
        $this->achat = $this->achatChez($this->lyon2, $this->fournisseur, '100.00', '2026-10-01');
        app(TenantContext::class)->clear();

        $proprietaire = $this->proprietaireDe($this->lyon1);
        $action = app(FermerMagasinAction::class);
        $lyon2 = $this->lyon2->fresh() ?? $this->lyon2;

        match ($fermeture) {
            'fermé temporairement' => $action->handle($proprietaire, $lyon2, MotifFermeture::Temporaire, 'password'),
            'fermé pour cessation' => $action->handle($proprietaire, $lyon2, MotifFermeture::Cessation, 'password'),
            'cédé' => $action->handle($proprietaire, $lyon2, MotifFermeture::Cession, 'password', $lyon2->nom),
        };

        app(TenantContext::class)->clear();
        $this->lyon2 = $this->lyon2->fresh() ?? $this->lyon2;
        $this->assertTrue($this->lyon2->estEnLectureSeule());
    }

    /**
     * Dans le magasin en lecture seule, la liste et la fiche des
     * fournisseurs se lisent, pour le propriétaire comme pour le
     * responsable : la fiche montre les achats validés du magasin, et ni
     * « Nouveau fournisseur » ni « Modifier » n'y sont.
     */
    #[DataProvider('fermetures')]
    public function test_la_liste_et_la_fiche_se_lisent_sans_aucun_bouton_d_ecriture(string $fermeture): void
    {
        $this->fermerLyon2($fermeture);

        foreach ([$this->proprietaireDe($this->lyon1), $this->responsable($this->lyon2)] as $compte) {
            $this->dansLeMagasin($this->lyon2, $compte);

            Livewire::test(ListFournisseurs::class)
                ->assertSuccessful()
                ->assertCanSeeTableRecords([$this->fournisseur])
                ->assertActionHidden('create')
                ->assertTableActionVisible('view', (string) $this->fournisseur->getKey())
                ->assertTableActionHidden('edit', (string) $this->fournisseur->getKey());
            Livewire::test(ViewFournisseur::class, ['record' => $this->fournisseur->getRouteKey()])
                ->assertSuccessful()
                ->assertSee('Grossiste Lyonnais')
                ->assertSee('Achats dans ce magasin')
                ->assertSee((string) $this->achat->numero)
                ->assertActionHidden('edit');
            Livewire::test(CreateFournisseur::class)->assertForbidden();
            Livewire::test(EditFournisseur::class, ['record' => $this->fournisseur->getRouteKey()])->assertForbidden();
        }
    }

    /**
     * Créer ou modifier un fournisseur depuis le magasin en lecture seule
     * est refusé côté serveur, par le propriétaire comme par le responsable,
     * même sans écran : le message dit que seules la consultation et les
     * téléchargements restent possibles, et rien ne s'écrit, ni la fiche ni
     * le journal d'audit.
     */
    #[DataProvider('fermetures')]
    public function test_creer_ou_modifier_un_fournisseur_depuis_ce_magasin_est_refuse_sans_rien_ecrire(string $fermeture): void
    {
        $this->fermerLyon2($fermeture);
        $contexte = app(TenantContext::class);
        $lue = $contexte->runAsSociete($this->lyon1->societe, fn (): array => FicheLue::de(Fournisseur::withTrashed()->findOrFail($this->fournisseur->id))->valeurs());
        $comptes = [$this->proprietaireDe($this->lyon1), $this->responsable($this->lyon2)];
        $avant = $this->instantaneDesTables('fournisseurs', 'journal_audit');

        foreach ($comptes as $compte) {
            $contexte->runAs($this->lyon2, function () use ($compte, $lue): void {
                $this->assertThrows(fn () => app(CreerUneFicheAction::class)->handle($compte, Fournisseur::class, ['nom' => 'Grossiste forgé', 'pays' => 'FR']), LogicException::class, self::MESSAGE);
                $this->assertThrows(fn () => app(ModifierUneFicheAction::class)->handle($compte, Fournisseur::query()->findOrFail($this->fournisseur->id), $lue, ['telephone' => '0400000000']), LogicException::class, self::MESSAGE);
            });
        }

        $this->assertSame($avant, $this->instantaneDesTables('fournisseurs', 'journal_audit'));
        $this->assertSame('0100000000', $contexte->runAsSociete($this->lyon1->societe, fn (): ?string => Fournisseur::query()->findOrFail($this->fournisseur->id)->telephone));
    }

    /**
     * Le magasin de la même société qui reste ouvert modifie toujours la
     * fiche : la lecture seule de « Lyon 2 » ne touche que « Lyon 2 ».
     */
    #[DataProvider('fermetures')]
    public function test_un_autre_magasin_de_la_societe_modifie_toujours_la_fiche(string $fermeture): void
    {
        $this->fermerLyon2($fermeture);
        $contexte = app(TenantContext::class);
        $lue = $contexte->runAsSociete($this->lyon1->societe, fn (): array => FicheLue::de(Fournisseur::withTrashed()->findOrFail($this->fournisseur->id))->valeurs());

        $contexte->runAs($this->lyon1, fn () => app(ModifierUneFicheAction::class)->handle($this->proprietaireDe($this->lyon1), Fournisseur::query()->findOrFail($this->fournisseur->id), $lue, ['telephone' => '0400000000']));

        $this->assertSame('0400000000', $contexte->runAsSociete($this->lyon1->societe, fn (): ?string => Fournisseur::query()->findOrFail($this->fournisseur->id)->telephone));
    }

    /**
     * Les achats validés du magasin fermé ou cédé restent comptés dans
     * « Achats par magasin » de la fiche de l'espace de la société, avec son
     * nom, son total et le total général.
     */
    #[DataProvider('fermetures')]
    public function test_les_achats_du_magasin_restent_comptes_dans_l_espace_de_la_societe(string $fermeture): void
    {
        $this->fermerLyon2($fermeture);
        $this->dansLEspaceDeLaSociete($this->lyon1->societe, $this->proprietaireDe($this->lyon1));

        Livewire::test(VoirFournisseurDeLaSociete::class, ['record' => $this->fournisseur->getRouteKey()])
            ->assertSuccessful()
            ->assertSeeInOrder(['Lyon 2', $this->euros(10000), 'Total', $this->euros(10000)]);
    }

    private function euros(int $centimes): string
    {
        return app(CalculateurLigne::class)->enEuros($centimes);
    }
}
