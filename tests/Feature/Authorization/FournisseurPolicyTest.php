<?php

namespace Tests\Feature\Authorization;

use App\Domain\Authorization\PermissionRegistry;
use App\Domain\Contacts\Models\Fournisseur;
use App\Domain\Tenancy\Actions\ModifierMembreAction;
use App\Domain\Tenancy\Enums\RoleMagasin;
use App\Domain\Tenancy\Enums\TypeDActivite;
use App\Domain\Tenancy\Models\Affectation;
use App\Models\User;
use Illuminate\Database\QueryException;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Illuminate\Support\Facades\DB;
use InvalidArgumentException;
use PHPUnit\Framework\Attributes\DataProvider;
use Tests\TestCase;

/**
 * Un magasin n'archive ni ne restaure jamais un fournisseur, un par un ou
 * en masse, quelle que soit la personne et quelles que soient ses cases :
 * aucune autorisation de magasin ne le permet, seule la société le fait,
 * depuis son espace (voir FournisseursDeLEspaceDeLaSocieteTest).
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
        $fournisseur = $this->fournisseurArchive();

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
        $archive = $this->fournisseurArchive();

        $this->assertFalse($proprietaire->can('delete', $fournisseur));
        $this->assertFalse($proprietaire->can('deleteAny', Fournisseur::class));
        $this->assertFalse($proprietaire->can('restore', $archive));
    }

    /**
     * Dans un magasin, un fournisseur archivé ne se modifie pas : seule la
     * société le modifie, depuis son espace (voir
     * FournisseursDeLEspaceDeLaSocieteTest). Aucune fiche ne s'efface, même
     * pour le propriétaire.
     */
    public function test_un_fournisseur_archive_ne_se_modifie_pas_dans_un_magasin_et_ne_s_efface_jamais(): void
    {
        $proprietaire = User::factory()->create();
        $this->ouvrirUneSociete(['nom' => 'Ma Boutique'], $proprietaire);
        $fournisseur = Fournisseur::factory()->create();
        $archive = $this->fournisseurArchive();

        $this->assertTrue($proprietaire->can('update', $fournisseur));
        $this->assertFalse($proprietaire->can('update', $archive));
        $this->assertFalse($proprietaire->can('forceDelete', $archive));
    }

    /**
     * L'ancienne case de magasin « Fournisseurs : archiver et restaurer »
     * n'existe plus : ni au registre (ni libellé, ni modèle de rôle, ni
     * autorisation qu'un client ajoute à son cabinet), ni au référentiel en
     * base. L'action des membres la refuse comme une autorisation inconnue,
     * la clé étrangère du référentiel la refuse à une écriture directe, et
     * les cases du vendeur restent les mêmes.
     */
    public function test_l_ancienne_case_d_archivage_des_fournisseurs_n_existe_plus(): void
    {
        $magasin = $this->ouvrirUneSociete(['nom' => 'Ma Boutique']);
        $vendeur = $this->membre($magasin, RoleMagasin::Vendeur, [PermissionRegistry::FOURNISSEUR_VIEW]);
        $affectation = Affectation::query()->where('user_id', $vendeur->id)->sole();
        $ancienne = 'fournisseur.archiver';

        $this->assertNotContains($ancienne, PermissionRegistry::toutes());
        $this->assertArrayNotHasKey($ancienne, PermissionRegistry::libelles());
        $this->assertNotContains($ancienne, PermissionRegistry::modeleDeLAdministrateur(TypeDActivite::Commerce));
        $this->assertNotContains($ancienne, PermissionRegistry::duCabinet(TypeDActivite::Commerce));
        foreach (RoleMagasin::cases() as $role) {
            $this->assertNotContains($ancienne, $role->permissionsParDefaut(TypeDActivite::Commerce), $role->value);
        }
        $this->assertFalse(DB::table('referentiel_autorisations_magasin')->where('cle', $ancienne)->exists());

        $this->assertThrows(
            fn () => app(ModifierMembreAction::class)->handle($this->proprietaireDe($magasin), $vendeur, RoleMagasin::Vendeur, [PermissionRegistry::FOURNISSEUR_VIEW, $ancienne]),
            InvalidArgumentException::class,
            'Autorisation inconnue : '.$ancienne,
        );
        $this->assertThrows(
            $this->dansUnPointDeSauvegarde(fn (): bool => DB::table('autorisations_affectations')->insert(['affectation_id' => $affectation->id, 'autorisation' => $ancienne])),
            QueryException::class,
            'autorisations_affectations_autorisation_foreign',
        );
        $this->assertSame([PermissionRegistry::FOURNISSEUR_VIEW], $affectation->autorisations());
    }

    /**
     * Un fournisseur de la société du magasin actif, créé dans ce magasin
     * puis archivé depuis l'espace de la société (une fiche naît toujours
     * active), relu archivé.
     */
    private function fournisseurArchive(): Fournisseur
    {
        $fournisseur = Fournisseur::factory()->create();
        $this->archiverLeFournisseurDeLaSociete($fournisseur);

        return Fournisseur::withTrashed()->findOrFail($fournisseur->id);
    }
}
