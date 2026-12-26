<?php

namespace Tests\Feature\Authorization;

use App\Domain\Authorization\LecteurDesDroits;
use App\Domain\Authorization\PermissionRegistry;
use App\Domain\Contacts\Actions\ArchiverUneFicheAction;
use App\Domain\Contacts\Actions\ModifierUneFicheAction;
use App\Domain\Contacts\Models\Fournisseur;
use App\Domain\Tenancy\Actions\ModifierMembreAction;
use App\Domain\Tenancy\Enums\RoleMagasin;
use App\Domain\Tenancy\Enums\TypeDActivite;
use App\Domain\Tenancy\Models\Affectation;
use App\Domain\Tenancy\Services\TenantContext;
use App\Domain\Tenancy\Support\FicheLue;
use App\Models\User;
use Illuminate\Auth\Access\AuthorizationException;
use Illuminate\Database\QueryException;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Illuminate\Support\Facades\DB;
use Illuminate\Support\Facades\Gate;
use InvalidArgumentException;
use LogicException;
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
     * @return array<string, array{list<string>, bool}>
     */
    public static function casesDeModification(): array
    {
        return [
            'modifier sans voir' => [[PermissionRegistry::FOURNISSEUR_UPDATE], false],
            'voir et modifier' => [[PermissionRegistry::FOURNISSEUR_VIEW, PermissionRegistry::FOURNISSEUR_UPDATE], true],
            'voir sans modifier' => [[PermissionRegistry::FOURNISSEUR_VIEW], false],
            'voir et créer sans modifier' => [[PermissionRegistry::FOURNISSEUR_VIEW, PermissionRegistry::FOURNISSEUR_CREATE], false],
        ];
    }

    /**
     * Dans un magasin, modifier une fiche exige « Fournisseurs : modifier »
     * et aussi « Fournisseurs : voir » (décision de l'éditeur du
     * 06/12/2026) : updateAny() et update() suivent cette règle, et
     * ModifierUneFicheAction, qui la relit sous verrou, refuse sans rien
     * écrire (ni la fiche, ni le journal d'audit) ce que la policy refuse.
     *
     * @param  list<string>  $cases
     */
    #[DataProvider('casesDeModification')]
    public function test_modifier_une_fiche_dans_un_magasin_exige_de_voir_et_de_modifier(array $cases, bool $permis): void
    {
        $magasin = $this->ouvrirUneSociete(['nom' => 'Ma Boutique']);
        $membre = $this->membre($magasin, RoleMagasin::Vendeur, $cases);
        $fournisseur = Fournisseur::factory()->create(['telephone' => '0100000000']);
        $avant = $this->instantaneDesTables('fournisseurs', 'journal_audit');

        $this->assertSame($permis, $membre->can('updateAny', Fournisseur::class));
        $this->assertSame($permis, $membre->can('update', $fournisseur));

        $modifier = fn (): Fournisseur => $this->fournisseurModifiePar($membre, $magasin, $fournisseur, ['telephone' => '0400000000']);

        if ($permis) {
            $this->assertSame('0400000000', $modifier()->telephone);

            return;
        }

        $this->assertThrows($modifier, AuthorizationException::class, LecteurDesDroits::REFUS);
        $this->assertSame($avant, $this->instantaneDesTables('fournisseurs', 'journal_audit'));
    }

    /**
     * L'isolation : « voir » et « modifier » les fournisseurs dans un
     * magasin ne donnent rien dans un autre magasin de la société, où le
     * compte n'a pas ces cases, ni dans la société d'un autre ; la fiche
     * d'une autre société reste refusée dans le magasin du compte, et rien
     * n'est écrit.
     */
    public function test_voir_et_modifier_dans_un_magasin_ne_modifient_rien_ailleurs(): void
    {
        $magasin = $this->ouvrirUneSociete(['nom' => 'Ma Boutique']);
        $autre = $this->ouvrirUnAutreMagasin($magasin, ['nom' => 'Autre boutique']);
        $ailleurs = $this->ouvrirUneSociete(['nom' => 'Ailleurs']);
        $membre = $this->membre($magasin, RoleMagasin::Vendeur, [PermissionRegistry::FOURNISSEUR_VIEW, PermissionRegistry::FOURNISSEUR_UPDATE]);
        $fiche = $this->fournisseurCreeDans($magasin, ['nom' => 'Grossiste Lyonnais', 'telephone' => '0100000000']);
        $ficheDAilleurs = $this->fournisseurCreeDans($ailleurs, ['nom' => 'Grossiste Parisien', 'telephone' => '0100000000']);
        $avant = $this->instantaneDesTables('fournisseurs', 'journal_audit');
        $contexte = app(TenantContext::class);

        $contexte->runAs($magasin, function () use ($membre, $fiche, $ficheDAilleurs): void {
            $this->assertTrue(Gate::forUser($membre)->allows('updateAny', Fournisseur::class));
            $this->assertTrue(Gate::forUser($membre)->allows('update', $fiche));
            $this->assertFalse(Gate::forUser($membre)->allows('update', $ficheDAilleurs));
        });

        foreach ([$autre, $ailleurs] as $lieu) {
            $contexte->runAs($lieu, function () use ($membre, $fiche, $lieu): void {
                $this->assertFalse(Gate::forUser($membre)->allows('updateAny', Fournisseur::class), $lieu->nom);
                $this->assertFalse(Gate::forUser($membre)->allows('update', $fiche), $lieu->nom);
            });
        }

        $this->assertThrows(
            fn (): Fournisseur => $this->fournisseurModifiePar($membre, $autre, $fiche, ['telephone' => '0400000000']),
            AuthorizationException::class,
            LecteurDesDroits::REFUS,
        );
        $this->assertThrows(
            fn (): mixed => $contexte->runAs($magasin, fn (): mixed => app(ModifierUneFicheAction::class)->handle($membre, $ficheDAilleurs, FicheLue::de($ficheDAilleurs)->valeurs(), ['telephone' => '0400000000'])),
            LogicException::class,
            ArchiverUneFicheAction::REFUS_INTROUVABLE,
        );

        $this->assertSame($avant, $this->instantaneDesTables('fournisseurs', 'journal_audit'));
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
