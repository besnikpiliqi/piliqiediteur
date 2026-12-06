<?php

namespace Tests\Feature\Authorization;

use App\Domain\Authorization\PermissionRegistry;
use App\Domain\Contacts\Models\Fournisseur;
use App\Domain\Tenancy\Enums\RoleMagasin;
use App\Domain\Tenancy\Enums\TypeDActivite;
use App\Models\User;
use Illuminate\Foundation\Testing\RefreshDatabase;
use PHPUnit\Framework\Attributes\DataProvider;
use Tests\TestCase;

/**
 * Un magasin n'archive ni ne restaure jamais un fournisseur, un par un ou
 * en masse, quelle que soit la personne, même cochée « Fournisseurs :
 * archiver et restaurer » : seule la société le fait, depuis son espace
 * (voir FournisseursDeLEspaceDeLaSocieteTest).
 */
class FournisseurPolicyTest extends TestCase
{
    use RefreshDatabase;

    /**
     * @return array<string, array{RoleMagasin, list<string>|null}>
     */
    public static function roles(): array
    {
        return [
            'vendeur aux cases de l\'administrateur' => [RoleMagasin::Vendeur, PermissionRegistry::modeleDeLAdministrateur(TypeDActivite::Commerce)],
            'vendeur aux cases de l\'ancien comptable' => [RoleMagasin::Vendeur, self::casesDeLAncienComptable()],
            'vendeur' => [RoleMagasin::Vendeur, null],
            'observateur' => [RoleMagasin::Observateur, null],
            'responsable' => [RoleMagasin::Responsable, null],
        ];
    }

    #[DataProvider('roles')]
    public function test_un_magasin_n_archive_aucun_fournisseur_quel_que_soit_le_role(RoleMagasin $role, ?array $autorisations): void
    {
        $magasin = $this->ouvrirUneSociete(['nom' => 'Ma Boutique']);
        $membre = $this->membre($magasin, $role, $autorisations, ['name' => 'Membre', 'email' => 'membre@example.test']);
        $fournisseur = Fournisseur::factory()->create();

        $this->assertFalse($membre->can('deleteAny', Fournisseur::class));
        $this->assertFalse($membre->can('delete', $fournisseur));
        $this->assertFalse($membre->can('forceDelete', $fournisseur));
    }

    /**
     * Restaurer défait l'archivage : refusé de même dans un magasin.
     */
    #[DataProvider('roles')]
    public function test_un_magasin_ne_restaure_aucun_fournisseur_quel_que_soit_le_role(RoleMagasin $role, ?array $autorisations): void
    {
        $magasin = $this->ouvrirUneSociete(['nom' => 'Ma Boutique']);
        $membre = $this->membre($magasin, $role, $autorisations, ['name' => 'Membre', 'email' => 'membre@example.test']);
        $fournisseur = Fournisseur::factory()->trashed()->create();

        $this->assertFalse($membre->can('restore', $fournisseur));
    }

    /**
     * Le propriétaire, dans un magasin, n'archive ni ne restaure non plus :
     * il le fait depuis l'espace de sa société.
     */
    public function test_le_proprietaire_n_archive_ni_ne_restaure_dans_un_magasin(): void
    {
        $proprietaire = User::factory()->create();
        $this->ouvrirUneSociete(['nom' => 'Ma Boutique'], $proprietaire);
        $fournisseur = Fournisseur::factory()->create();
        $archive = Fournisseur::factory()->trashed()->create();

        $this->assertFalse($proprietaire->can('delete', $fournisseur));
        $this->assertFalse($proprietaire->can('deleteAny', Fournisseur::class));
        $this->assertFalse($proprietaire->can('restore', $archive));
    }

    /**
     * Sa page de modification ne trouve plus un fournisseur archivé : il
     * se restaure d'abord. Aucune fiche ne s'efface, même pour le
     * propriétaire.
     */
    public function test_un_fournisseur_archive_ne_se_modifie_pas_avant_sa_restauration_et_ne_s_efface_jamais(): void
    {
        $proprietaire = User::factory()->create();
        $this->ouvrirUneSociete(['nom' => 'Ma Boutique'], $proprietaire);
        $fournisseur = Fournisseur::factory()->create();
        $archive = Fournisseur::factory()->trashed()->create();

        $this->assertTrue($proprietaire->can('update', $fournisseur));
        $this->assertFalse($proprietaire->can('update', $archive));
        $this->assertFalse($proprietaire->can('forceDelete', $archive));
    }
}
