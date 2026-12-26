<?php

namespace Tests\Feature\Cabinets;

use App\Domain\Authorization\LecteurDesDroits;
use App\Domain\Authorization\PermissionRegistry;
use App\Domain\Cabinets\Actions\MettreFinAuLienAction;
use App\Domain\Cabinets\Actions\ReglerLesAutorisationsDuCabinetAction;
use App\Domain\Cabinets\Models\LienCabinet;
use App\Domain\Contacts\Actions\ArchiverUneFicheAction;
use App\Domain\Contacts\Actions\ModifierUneFicheAction;
use App\Domain\Contacts\Models\Fournisseur;
use App\Domain\Tenancy\Enums\ActionAuditee;
use App\Domain\Tenancy\Enums\TypeDActivite;
use App\Domain\Tenancy\Models\Magasin;
use App\Domain\Tenancy\Models\Societe;
use App\Domain\Tenancy\Services\TenantContext;
use App\Domain\Tenancy\Support\FicheLue;
use App\Models\User;
use Illuminate\Auth\Access\AuthorizationException;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Illuminate\Support\Facades\Gate;
use LogicException;
use PHPUnit\Framework\Attributes\DataProvider;
use Tests\TestCase;

/**
 * La modification d'une fiche de fournisseur par un compte qui n'est pas de
 * la société : un collaborateur du cabinet lié, à qui le client confie ce
 * client, ou un expert-comptable déclaré par la société. Le client leur
 * accorde « Fournisseurs : modifier » (PermissionRegistry::FOURNISSEUR_UPDATE,
 * une des autorisations qu'il ajoute à son cabinet) ; ils modifient alors la
 * fiche, dans un magasin que le client leur ouvre, par
 * ModifierUneFicheAction, qui contrôle d'abord updateAny() sur le compte
 * relu sous verrou, puis update() sur la fiche relue (voir
 * ControleDesDroits::GESTES_D_UN_CABINET et FournisseurPolicy). Ils ne
 * l'archivent ni ne la restaurent jamais depuis un magasin, et ne la
 * modifient jamais dans un magasin hors de la sélection du client, ni chez
 * un autre client.
 *
 * Chaque test se joue pour le collaborateur d'un cabinet lié et pour
 * l'expert-comptable déclaré. La société « Lyon » a deux magasins, « Lyon 1 »
 * et « Lyon 2 », et sa fiche « Grossiste Lyonnais » ; la société « Paris »,
 * autre client du même cabinet (cabinet lié) ou société sans aucun lien avec
 * le compte (expert-comptable déclaré), a un magasin et sa fiche « Grossiste
 * Parisien ».
 */
class FournisseursModifiesParUnCabinetTest extends TestCase
{
    use RefreshDatabase;

    private const CABINET = 'cabinet';

    private const EXPERT = 'expert';

    /**
     * @return array<string, array{string}>
     */
    public static function lesComptesDUnCabinetOuDeLaSociete(): array
    {
        return [
            'collaborateur d\'un cabinet lié' => [self::CABINET],
            'expert-comptable déclaré par la société' => [self::EXPERT],
        ];
    }

    /**
     * Les consultations que le client accorde par défaut, et la
     * modification des fournisseurs en plus.
     *
     * @return list<string>
     */
    private function avecLaModification(): array
    {
        return [...PermissionRegistry::parDefautDuCabinet(TypeDActivite::Commerce), PermissionRegistry::FOURNISSEUR_UPDATE];
    }

    /**
     * Les consultations par défaut seules : le client n'a rien ajouté.
     *
     * @return list<string>
     */
    private function sansLaModification(): array
    {
        return PermissionRegistry::parDefautDuCabinet(TypeDActivite::Commerce);
    }

    /**
     * Le client « Lyon » à deux magasins, son autre société « Paris », le
     * compte qui agit chez « Lyon » avec ces autorisations et leurs deux
     * fiches. Aucun contexte n'est actif ensuite.
     *
     * Pour le cabinet lié : le cabinet est lié à « Lyon » et à « Paris » avec
     * les mêmes autorisations, et le collaborateur suit les deux clients.
     * Pour l'expert-comptable déclaré : il est déclaré par « Lyon » seule,
     * « Paris » n'a aucun lien avec lui.
     *
     * @param  list<string>  $autorisations
     * @return array{compte: User, lien: LienCabinet, cabinet: Societe|null, lyon1: Magasin, lyon2: Magasin, paris: Magasin, fiche: Fournisseur, ficheDeParis: Fournisseur}
     */
    private function monde(string $mode, array $autorisations): array
    {
        $this->travelTo(self::aParis('2026-10-09 10:00:00'));
        $lyon1 = $this->ouvrirUneSociete(['nom' => 'Lyon 1']);
        $lyon2 = $this->ouvrirUnAutreMagasin($lyon1, ['nom' => 'Lyon 2']);
        $paris = $this->ouvrirUneSociete(['nom' => 'Paris']);
        $cabinet = null;

        if ($mode === self::CABINET) {
            $cabinet = $this->ouvrirUnCabinet('000000935', 'Paul Garnier');
            $lien = $this->lierLeCabinet($cabinet, $lyon1, $autorisations);
            $this->lierLeCabinet($cabinet, $paris, $autorisations);
            $compte = $this->confier($this->collaborateur($cabinet), [$lyon1, $paris]);
        } else {
            $compte = $this->expertComptable($lyon1, autorisations: PermissionRegistry::casesDuCabinet($autorisations));
            $lien = LienCabinet::query()->withoutGlobalScopes()->where('societe_id', $lyon1->societe_id)->orderByDesc('id')->firstOrFail();
        }

        $fiche = $this->fournisseurCreeDans($lyon1, ['nom' => 'Grossiste Lyonnais', 'telephone' => '0100000000', 'pays' => 'FR']);
        $ficheDeParis = $this->fournisseurCreeDans($paris, ['nom' => 'Grossiste Parisien', 'telephone' => '0100000000', 'pays' => 'FR']);
        app(TenantContext::class)->clear();

        return ['compte' => $compte, 'lien' => $lien, 'cabinet' => $cabinet, 'lyon1' => $lyon1, 'lyon2' => $lyon2, 'paris' => $paris, 'fiche' => $fiche, 'ficheDeParis' => $ficheDeParis];
    }

    /**
     * Le compte relu en base, pose la question à la Gate dans ce magasin :
     * le contexte d'avant est rétabli ensuite.
     */
    private function peut(User $compte, Magasin $magasin, string $geste, Fournisseur|string $cible): bool
    {
        $relu = User::query()->findOrFail($compte->getKey());

        return (bool) app(TenantContext::class)->runAs($magasin, fn (): bool => Gate::forUser($relu)->allows($geste, $cible));
    }

    /**
     * La fiche telle qu'un magasin la lit, archivée comprise.
     */
    private function chargee(Magasin $magasin, int $identifiant): Fournisseur
    {
        return app(TenantContext::class)->runAs($magasin, fn (): Fournisseur => Fournisseur::withTrashed()->findOrFail($identifiant));
    }

    /**
     * Ce que le formulaire de la fiche a lu à son ouverture dans ce magasin.
     *
     * @return array<string, mixed>
     */
    private function lue(Magasin $magasin, Fournisseur $fiche): array
    {
        return app(TenantContext::class)->runAs($magasin, fn (): array => FicheLue::de($fiche)->valeurs());
    }

    /**
     * Les tables que la modification d'un fournisseur écrit.
     *
     * @return array<string, list<string>>
     */
    private function instantane(): array
    {
        return $this->instantaneDesTables('fournisseurs', 'journal_audit');
    }

    /**
     * Règle les magasins ouverts et, si elles sont données, les
     * autorisations du lien, comme le propriétaire du client (voir
     * ReglerLesAutorisationsDuCabinetAction) ; $magasins null ouvre tous les
     * magasins, présents et futurs.
     *
     * @param  list<int>|null  $magasins
     * @param  list<string>|null  $autorisations  null pour celles que le lien porte déjà
     */
    private function regler(LienCabinet $lien, Magasin $lyon, ?array $magasins, ?array $autorisations = null): void
    {
        app(TenantContext::class)->clear();
        $lien = LienCabinet::query()->withoutGlobalScopes()->findOrFail($lien->getKey());
        app(ReglerLesAutorisationsDuCabinetAction::class)->handle($this->proprietaireDe($lyon), $lien, $autorisations ?? $lien->autorisations(), $magasins);
        app(TenantContext::class)->clear();
    }

    /**
     * Avec la case « Fournisseurs : modifier », dans chacun des magasins que
     * le client ouvre, le compte peut modifier les fiches de ce genre
     * (updateAny) et la fiche de la société (update) ; jamais la fiche
     * d'une autre société, ni une fiche archivée, qu'un magasin ne montre
     * ni ne modifie.
     */
    #[DataProvider('lesComptesDUnCabinetOuDeLaSociete')]
    public function test_avec_la_case_le_compte_modifie_une_fiche_de_la_societe_dans_chaque_magasin_ouvert(string $mode): void
    {
        $monde = $this->monde($mode, $this->avecLaModification());
        $archivee = $this->fournisseurCreeDans($monde['lyon1'], ['nom' => 'Grossiste fermé', 'pays' => 'FR']);
        $this->archiverLeFournisseurDeLaSociete($archivee);
        $archivee = $this->chargee($monde['lyon1'], $archivee->id);

        foreach (['Lyon 1' => $monde['lyon1'], 'Lyon 2' => $monde['lyon2']] as $nom => $magasin) {
            $this->assertTrue($this->peut($monde['compte'], $magasin, 'updateAny', Fournisseur::class), "{$nom} : updateAny");
            $this->assertTrue($this->peut($monde['compte'], $magasin, 'update', $monde['fiche']), "{$nom} : update");
            $this->assertFalse($this->peut($monde['compte'], $magasin, 'update', $monde['ficheDeParis']), "{$nom} : la fiche d'une autre société");
            $this->assertFalse($this->peut($monde['compte'], $magasin, 'update', $archivee), "{$nom} : la fiche archivée");
        }
    }

    /**
     * Sans la case, même avec toutes les consultations et la création des
     * fournisseurs, le compte ne modifie aucune fiche : updateAny et
     * update sont refusés dans chaque magasin ; la création, elle, reste
     * celle de sa case.
     */
    #[DataProvider('lesComptesDUnCabinetOuDeLaSociete')]
    public function test_sans_la_case_le_compte_ne_modifie_aucune_fiche(string $mode): void
    {
        $monde = $this->monde($mode, [...$this->sansLaModification(), PermissionRegistry::FOURNISSEUR_CREATE]);

        foreach (['Lyon 1' => $monde['lyon1'], 'Lyon 2' => $monde['lyon2']] as $nom => $magasin) {
            $this->assertFalse($this->peut($monde['compte'], $magasin, 'updateAny', Fournisseur::class), "{$nom} : updateAny");
            $this->assertFalse($this->peut($monde['compte'], $magasin, 'update', $monde['fiche']), "{$nom} : update");
            $this->assertTrue($this->peut($monde['compte'], $magasin, 'create', Fournisseur::class), "{$nom} : create");
            $this->assertTrue($this->peut($monde['compte'], $magasin, 'view', $monde['fiche']), "{$nom} : view");
        }
    }

    /**
     * Le client peut accorder « Fournisseurs : modifier » sans « Fournisseurs :
     * voir » (la base ne lie pas ces deux cases) : dans un magasin, modifier
     * une fiche exige les deux (décision de l'éditeur du 06/12/2026), donc
     * le compte ne modifie rien, updateAny et update sont refusés dans
     * chaque magasin, et l'action refuse avec le message des droits sans
     * rien écrire, ni la fiche ni le journal d'audit.
     */
    #[DataProvider('lesComptesDUnCabinetOuDeLaSociete')]
    public function test_avec_la_modification_sans_la_consultation_le_compte_ne_modifie_aucune_fiche(string $mode): void
    {
        $monde = $this->monde($mode, array_values(array_diff($this->avecLaModification(), [PermissionRegistry::FOURNISSEUR_VIEW])));
        $lue = $this->lue($monde['lyon1'], $monde['fiche']);
        $avant = $this->instantane();

        foreach (['Lyon 1' => $monde['lyon1'], 'Lyon 2' => $monde['lyon2']] as $nom => $magasin) {
            $this->assertFalse($this->peut($monde['compte'], $magasin, 'updateAny', Fournisseur::class), "{$nom} : updateAny");
            $this->assertFalse($this->peut($monde['compte'], $magasin, 'update', $monde['fiche']), "{$nom} : update");
            $this->assertFalse($this->peut($monde['compte'], $magasin, 'view', $monde['fiche']), "{$nom} : view");
            $this->assertThrows(
                fn (): Fournisseur => $this->fournisseurModifiePar($monde['compte'], $magasin, $monde['fiche'], ['telephone' => '0400000000']),
                AuthorizationException::class,
                LecteurDesDroits::REFUS,
            );
            $this->assertThrows(
                fn (): mixed => app(TenantContext::class)->runAs($magasin, fn (): mixed => app(ModifierUneFicheAction::class)->handle($monde['compte'], Fournisseur::query()->findOrFail($monde['fiche']->id), $lue, ['telephone' => '0400000000'])),
                AuthorizationException::class,
                LecteurDesDroits::REFUS,
            );
        }

        $this->assertSame($avant, $this->instantane());
        $this->assertSame('0100000000', $this->chargee($monde['lyon1'], $monde['fiche']->id)->telephone);
    }

    /**
     * Archiver, restaurer et supprimer une fiche ne sont jamais permis
     * depuis un magasin à un compte d'un cabinet ou à un expert-comptable
     * déclaré, même quand le client leur accorde toutes les autorisations
     * qu'il peut accorder : delete, deleteAny, restore et forceDelete
     * restent refusés, alors que updateAny est permis.
     */
    #[DataProvider('lesComptesDUnCabinetOuDeLaSociete')]
    public function test_archiver_restaurer_et_supprimer_ne_sont_jamais_permis_meme_avec_toutes_les_cases(string $mode): void
    {
        $monde = $this->monde($mode, PermissionRegistry::duCabinet(TypeDActivite::Commerce));
        $archivee = $this->fournisseurCreeDans($monde['lyon1'], ['nom' => 'Grossiste fermé', 'pays' => 'FR']);
        $this->archiverLeFournisseurDeLaSociete($archivee);
        $archivee = $this->chargee($monde['lyon1'], $archivee->id);

        foreach (['Lyon 1' => $monde['lyon1'], 'Lyon 2' => $monde['lyon2']] as $nom => $magasin) {
            $this->assertTrue($this->peut($monde['compte'], $magasin, 'updateAny', Fournisseur::class), "{$nom} : updateAny");
            $this->assertFalse($this->peut($monde['compte'], $magasin, 'delete', $monde['fiche']), "{$nom} : delete");
            $this->assertFalse($this->peut($monde['compte'], $magasin, 'deleteAny', Fournisseur::class), "{$nom} : deleteAny");
            $this->assertFalse($this->peut($monde['compte'], $magasin, 'restore', $archivee), "{$nom} : restore");
            $this->assertFalse($this->peut($monde['compte'], $magasin, 'forceDelete', $monde['fiche']), "{$nom} : forceDelete");
        }
    }

    /**
     * Le client qui ne choisit que « Lyon 1 » : dans « Lyon 2 », hors de la
     * sélection, le compte ne peut plus rien modifier, alors que « Lyon 1 »
     * reste ouvert ; revenir à tous les magasins rouvre « Lyon 2 ».
     */
    #[DataProvider('lesComptesDUnCabinetOuDeLaSociete')]
    public function test_un_magasin_hors_de_la_selection_du_client_ne_modifie_rien(string $mode): void
    {
        $monde = $this->monde($mode, $this->avecLaModification());
        $this->regler($monde['lien'], $monde['lyon1'], [$monde['lyon1']->id]);

        $this->assertTrue($this->peut($monde['compte'], $monde['lyon1'], 'updateAny', Fournisseur::class));
        $this->assertTrue($this->peut($monde['compte'], $monde['lyon1'], 'update', $monde['fiche']));
        $this->assertFalse($this->peut($monde['compte'], $monde['lyon2'], 'updateAny', Fournisseur::class));
        $this->assertFalse($this->peut($monde['compte'], $monde['lyon2'], 'update', $monde['fiche']));

        $this->regler($monde['lien'], $monde['lyon1'], null);

        $this->assertTrue($this->peut($monde['compte'], $monde['lyon2'], 'updateAny', Fournisseur::class));
        $this->assertTrue($this->peut($monde['compte'], $monde['lyon2'], 'update', $monde['fiche']));
    }

    /**
     * L'isolation des clients : la fiche d'un client ne se modifie jamais
     * depuis le magasin d'un autre. Un cabinet lié à « Lyon » et à « Paris »
     * avec la case modifie la fiche de « Paris » depuis « Paris » et celle de
     * « Lyon » depuis « Lyon », jamais l'une depuis l'autre ; un
     * expert-comptable déclaré par « Lyon » n'ouvre aucun magasin de
     * « Paris », qui ne lui accorde rien.
     */
    #[DataProvider('lesComptesDUnCabinetOuDeLaSociete')]
    public function test_la_fiche_d_un_client_ne_se_modifie_jamais_depuis_le_magasin_d_un_autre(string $mode): void
    {
        $monde = $this->monde($mode, $this->avecLaModification());
        $deParisParLeCabinet = $mode === self::CABINET;

        $this->assertSame($deParisParLeCabinet, $this->peut($monde['compte'], $monde['paris'], 'updateAny', Fournisseur::class));
        $this->assertSame($deParisParLeCabinet, $this->peut($monde['compte'], $monde['paris'], 'update', $monde['ficheDeParis']));
        $this->assertFalse($this->peut($monde['compte'], $monde['paris'], 'update', $monde['fiche']));
        $this->assertFalse($this->peut($monde['compte'], $monde['lyon1'], 'update', $monde['ficheDeParis']));
        $this->assertFalse($this->peut($monde['compte'], $monde['lyon2'], 'update', $monde['ficheDeParis']));
        $this->assertTrue($this->peut($monde['compte'], $monde['lyon1'], 'update', $monde['fiche']));
    }

    /**
     * Un collaborateur à qui le cabinet ne confie pas un client ne l'ouvre
     * pas : « Julie », à qui seul « Paris » est confié, modifie les fiches
     * de « Paris » et aucune de « Lyon », bien que le cabinet soit lié aux
     * deux clients avec la case ; le propriétaire du cabinet, qui voit tous
     * ses clients, les modifie toutes.
     */
    public function test_un_collaborateur_ne_modifie_que_les_fiches_des_clients_qui_lui_sont_confies(): void
    {
        $monde = $this->monde(self::CABINET, $this->avecLaModification());
        $cabinet = $monde['cabinet'];
        $this->assertInstanceOf(Societe::class, $cabinet);
        $julie = $this->confier($this->collaborateur($cabinet, 'Julie Moreau'), [$monde['paris']]);
        $proprietaire = $this->proprietaireDuCabinet($cabinet);

        foreach ([$monde['lyon1'], $monde['lyon2']] as $magasin) {
            $this->assertFalse($this->peut($julie, $magasin, 'updateAny', Fournisseur::class), $magasin->nom);
            $this->assertFalse($this->peut($julie, $magasin, 'update', $monde['fiche']), $magasin->nom);
            $this->assertTrue($this->peut($proprietaire, $magasin, 'update', $monde['fiche']), $magasin->nom);
        }

        $this->assertTrue($this->peut($julie, $monde['paris'], 'updateAny', Fournisseur::class));
        $this->assertTrue($this->peut($julie, $monde['paris'], 'update', $monde['ficheDeParis']));
        $this->assertTrue($this->peut($proprietaire, $monde['paris'], 'update', $monde['ficheDeParis']));
    }

    /**
     * De bout en bout, sans la case : ModifierUneFicheAction refuse le
     * compte, avec le message des droits, avant toute écriture ; ni la
     * fiche ni le journal d'audit ne changent, dans aucun magasin.
     */
    #[DataProvider('lesComptesDUnCabinetOuDeLaSociete')]
    public function test_l_action_refuse_un_compte_sans_la_case_et_n_ecrit_rien(string $mode): void
    {
        $monde = $this->monde($mode, $this->sansLaModification());
        $lue = $this->lue($monde['lyon1'], $monde['fiche']);
        $avant = $this->instantane();

        foreach ([$monde['lyon1'], $monde['lyon2']] as $magasin) {
            $this->assertThrows(
                fn (): Fournisseur => $this->fournisseurModifiePar($monde['compte'], $magasin, $monde['fiche'], ['telephone' => '0400000000']),
                AuthorizationException::class,
                LecteurDesDroits::REFUS,
            );
            $this->assertThrows(
                fn (): mixed => app(TenantContext::class)->runAs($magasin, fn (): mixed => app(ModifierUneFicheAction::class)->handle($monde['compte'], Fournisseur::query()->findOrFail($monde['fiche']->id), $lue, ['telephone' => '0400000000'])),
                AuthorizationException::class,
                LecteurDesDroits::REFUS,
            );
        }

        $this->assertSame($avant, $this->instantane());
        $this->assertSame('0100000000', $this->chargee($monde['lyon1'], $monde['fiche']->id)->telephone);
    }

    /**
     * De bout en bout, avec la case mais dans un magasin hors de la
     * sélection du client : refus, avec le message des droits, et rien
     * d'écrit ; dans « Lyon 1 », que le client ouvre, la même modification
     * passe.
     */
    #[DataProvider('lesComptesDUnCabinetOuDeLaSociete')]
    public function test_l_action_refuse_un_magasin_hors_de_la_selection_et_n_ecrit_rien(string $mode): void
    {
        $monde = $this->monde($mode, $this->avecLaModification());
        $this->regler($monde['lien'], $monde['lyon1'], [$monde['lyon1']->id]);
        $avant = $this->instantane();

        $this->assertThrows(
            fn (): Fournisseur => $this->fournisseurModifiePar($monde['compte'], $monde['lyon2'], $monde['fiche'], ['telephone' => '0400000000']),
            AuthorizationException::class,
            LecteurDesDroits::REFUS,
        );
        $this->assertSame($avant, $this->instantane());

        $modifiee = $this->fournisseurModifiePar($monde['compte'], $monde['lyon1'], $monde['fiche'], ['telephone' => '0400000000']);

        $this->assertSame('0400000000', $modifiee->telephone);
        $this->assertCount(1, $this->entreesDAudit($monde['lyon1']->societe, ActionAuditee::FournisseurModifie));
    }

    /**
     * Un compte qui agit depuis un magasin de « Lyon » avec une fiche de
     * « Paris » déjà chargée (lue dans le contexte de « Paris ») est refusé :
     * l'action relit la fiche dans la société du magasin actif, ne la
     * trouve pas, et refuse avec le message de la fiche introuvable, sans
     * rien écrire, ni chez « Lyon » ni chez « Paris ». Le cabinet est lié aux
     * deux clients avec la case ; l'expert-comptable n'a que « Lyon ».
     */
    #[DataProvider('lesComptesDUnCabinetOuDeLaSociete')]
    public function test_l_action_refuse_la_fiche_d_un_autre_client_deja_chargee_et_n_ecrit_rien(string $mode): void
    {
        $monde = $this->monde($mode, $this->avecLaModification());
        $deParis = $this->chargee($monde['paris'], $monde['ficheDeParis']->id);
        $lueDeParis = $this->lue($monde['paris'], $deParis);
        $avant = $this->instantane();

        foreach ([$monde['lyon1'], $monde['lyon2']] as $magasin) {
            $this->assertThrows(
                fn (): mixed => app(TenantContext::class)->runAs($magasin, fn (): mixed => app(ModifierUneFicheAction::class)->handle($monde['compte'], $deParis, $lueDeParis, ['telephone' => '0400000000'])),
                LogicException::class,
                ArchiverUneFicheAction::REFUS_INTROUVABLE,
            );
        }

        $this->assertSame($avant, $this->instantane());
        $this->assertSame('0100000000', $this->chargee($monde['paris'], $monde['ficheDeParis']->id)->telephone);
    }

    /**
     * Dans l'autre sens, un cabinet lié aux deux clients avec la case qui
     * agit depuis un magasin de « Paris » avec la fiche de « Lyon » déjà
     * chargée est refusé de la même façon, sans rien écrire.
     */
    public function test_l_action_refuse_la_fiche_du_premier_client_depuis_le_magasin_du_second(): void
    {
        $monde = $this->monde(self::CABINET, $this->avecLaModification());
        $deLyon = $this->chargee($monde['lyon1'], $monde['fiche']->id);
        $lueDeLyon = $this->lue($monde['lyon1'], $deLyon);
        $avant = $this->instantane();

        $this->assertThrows(
            fn (): mixed => app(TenantContext::class)->runAs($monde['paris'], fn (): mixed => app(ModifierUneFicheAction::class)->handle($monde['compte'], $deLyon, $lueDeLyon, ['telephone' => '0400000000'])),
            LogicException::class,
            ArchiverUneFicheAction::REFUS_INTROUVABLE,
        );

        $this->assertSame($avant, $this->instantane());
    }

    /**
     * Une fiche archivée par la société ne se modifie pas depuis un
     * magasin, même avec la case : l'action refuse avec le message du
     * fournisseur archivé, qui renvoie à l'espace de la société, et rien ne
     * s'écrit.
     */
    #[DataProvider('lesComptesDUnCabinetOuDeLaSociete')]
    public function test_l_action_refuse_un_fournisseur_archive_et_n_ecrit_rien(string $mode): void
    {
        $monde = $this->monde($mode, $this->avecLaModification());
        $this->archiverLeFournisseurDeLaSociete($monde['fiche']);
        $archivee = $this->chargee($monde['lyon1'], $monde['fiche']->id);
        $lue = $this->lue($monde['lyon1'], $archivee);
        $avant = $this->instantane();

        $this->assertThrows(
            fn (): mixed => app(TenantContext::class)->runAs($monde['lyon1'], fn (): mixed => app(ModifierUneFicheAction::class)->handle($monde['compte'], $archivee, $lue, ['telephone' => '0400000000'])),
            LogicException::class,
            ModifierUneFicheAction::REFUS_FOURNISSEUR_ARCHIVE,
        );

        $this->assertSame($avant, $this->instantane());
    }

    /**
     * Le cas permis, de bout en bout : avec la case, le compte modifie la
     * fiche dans « Lyon 1 » puis dans « Lyon 2 ». Chaque modification écrit
     * la fiche (téléphone, auteur, son nom figé, magasin de l'écriture) et
     * une entrée « Fournisseur modifié » au journal d'audit du client, au
     * nom du compte, avec l'ancien et le nouveau téléphone seuls et le
     * magasin où le geste a été fait.
     */
    #[DataProvider('lesComptesDUnCabinetOuDeLaSociete')]
    public function test_le_cas_permis_ecrit_la_fiche_et_une_entree_au_journal_d_audit_au_nom_du_compte(string $mode): void
    {
        $monde = $this->monde($mode, $this->avecLaModification());
        $compte = $monde['compte'];
        $societe = $monde['lyon1']->societe;

        $this->fournisseurModifiePar($compte, $monde['lyon1'], $monde['fiche'], ['telephone' => '0400000000']);
        $premiere = $this->chargee($monde['lyon1'], $monde['fiche']->id);

        $this->assertSame(['0400000000', $compte->id, $compte->nomPourLHistorique(), $monde['lyon1']->id], [$premiere->telephone, $premiere->modifie_par, $premiere->modifie_par_nom, $premiere->modifie_dans_magasin_id]);

        $this->fournisseurModifiePar($compte, $monde['lyon2'], $premiere, ['telephone' => '0500000000']);
        $seconde = $this->chargee($monde['lyon2'], $monde['fiche']->id);

        $this->assertSame(['0500000000', $compte->id, $monde['lyon2']->id], [$seconde->telephone, $seconde->modifie_par, $seconde->modifie_dans_magasin_id]);
        $this->assertSame($premiere->cree_dans_magasin_id, $seconde->cree_dans_magasin_id);

        $entrees = $this->entreesDAudit($societe, ActionAuditee::FournisseurModifie);
        $this->assertCount(2, $entrees);
        $this->assertSame([$compte->id, $compte->id], [(int) $entrees[0]->auteur_id, (int) $entrees[1]->auteur_id]);
        $this->assertSame([$compte->nomPourLHistorique(), $compte->nomPourLHistorique()], [$entrees[0]->auteur_libelle, $entrees[1]->auteur_libelle]);
        $this->assertSame([$monde['lyon1']->id, $monde['lyon2']->id], [(int) $entrees[0]->magasin_id, (int) $entrees[1]->magasin_id]);
        $this->assertSame([$monde['fiche']->id, $monde['fiche']->id], [(int) $entrees[0]->cible_id, (int) $entrees[1]->cible_id]);
        $this->assertSame([['telephone' => '0100000000'], ['telephone' => '0400000000']], [$entrees[0]->anciennes_valeurs, $entrees[1]->anciennes_valeurs]);
        $this->assertSame([['telephone' => '0400000000'], ['telephone' => '0500000000']], [$entrees[0]->nouvelles_valeurs, $entrees[1]->nouvelles_valeurs]);
        $this->assertSame([], $this->entreesDAudit($monde['paris']->societe, ActionAuditee::FournisseurModifie));
    }

    /**
     * La case retirée par le propriétaire du client prend effet à la
     * requête suivante : le compte, qui avait modifié la fiche, est refusé
     * ensuite avec l'objet qu'il tenait déjà (l'action le relit en base),
     * sans rien écrire ; la remettre rouvre la modification.
     */
    #[DataProvider('lesComptesDUnCabinetOuDeLaSociete')]
    public function test_la_case_retiree_ferme_la_modification_des_la_requete_suivante(string $mode): void
    {
        $monde = $this->monde($mode, $this->avecLaModification());
        $this->fournisseurModifiePar($monde['compte'], $monde['lyon1'], $monde['fiche'], ['telephone' => '0400000000']);

        $this->regler($monde['lien'], $monde['lyon1'], null, $this->sansLaModification());
        $avant = $this->instantane();

        $this->assertThrows(
            fn (): Fournisseur => $this->fournisseurModifiePar($monde['compte'], $monde['lyon1'], $monde['fiche'], ['telephone' => '0500000000']),
            AuthorizationException::class,
            LecteurDesDroits::REFUS,
        );
        $this->assertSame($avant, $this->instantane());
        $this->assertFalse($this->peut($monde['compte'], $monde['lyon1'], 'updateAny', Fournisseur::class));

        $this->regler($monde['lien'], $monde['lyon1'], null, $this->avecLaModification());
        $rouverte = $this->fournisseurModifiePar($monde['compte'], $monde['lyon1'], $monde['fiche'], ['telephone' => '0500000000']);

        $this->assertSame('0500000000', $rouverte->telephone);
    }

    /**
     * Le lien terminé (par le propriétaire du client) ferme tout accès du
     * collaborateur dès la requête suivante : la modification est refusée,
     * avec le message des droits, sans rien écrire.
     */
    public function test_un_lien_termine_ferme_la_modification_et_n_ecrit_rien(): void
    {
        $monde = $this->monde(self::CABINET, $this->avecLaModification());
        $this->fournisseurModifiePar($monde['compte'], $monde['lyon1'], $monde['fiche'], ['telephone' => '0400000000']);

        app(TenantContext::class)->clear();
        app(MettreFinAuLienAction::class)->handle($this->proprietaireDe($monde['lyon1']), LienCabinet::query()->withoutGlobalScopes()->findOrFail($monde['lien']->getKey()));
        app(TenantContext::class)->clear();
        $avant = $this->instantane();

        $this->assertThrows(
            fn (): Fournisseur => $this->fournisseurModifiePar($monde['compte'], $monde['lyon1'], $monde['fiche'], ['telephone' => '0500000000']),
            AuthorizationException::class,
            LecteurDesDroits::REFUS,
        );
        $this->assertSame($avant, $this->instantane());
        $this->assertFalse($this->peut($monde['compte'], $monde['lyon1'], 'updateAny', Fournisseur::class));
    }

    /**
     * Un collaborateur à qui le cabinet ne confie pas le client est refusé
     * par l'action, avec le message des droits, sans rien écrire, bien que
     * le cabinet ait la case chez ce client.
     */
    public function test_l_action_refuse_un_collaborateur_a_qui_le_client_n_est_pas_confie_et_n_ecrit_rien(): void
    {
        $monde = $this->monde(self::CABINET, $this->avecLaModification());
        $cabinet = $monde['cabinet'];
        $this->assertInstanceOf(Societe::class, $cabinet);
        $julie = $this->confier($this->collaborateur($cabinet, 'Julie Moreau'), [$monde['paris']]);
        $avant = $this->instantane();

        $this->assertThrows(
            fn (): Fournisseur => $this->fournisseurModifiePar($julie, $monde['lyon1'], $monde['fiche'], ['telephone' => '0400000000']),
            AuthorizationException::class,
            LecteurDesDroits::REFUS,
        );
        $this->assertSame($avant, $this->instantane());

        $modifiee = $this->fournisseurModifiePar($julie, $monde['paris'], $monde['ficheDeParis'], ['telephone' => '0400000000']);

        $this->assertSame('0400000000', $modifiee->telephone);
    }
}
