<?php

namespace Tests\Feature\Cabinets;

use App\Domain\Authorization\LecteurDesDroits;
use App\Domain\Authorization\PermissionRegistry;
use App\Domain\Cabinets\Actions\MettreFinAuLienAction;
use App\Domain\Cabinets\Actions\ReglerLesAutorisationsDuCabinetAction;
use App\Domain\Cabinets\Enums\EtatDuLien;
use App\Domain\Cabinets\Models\LienCabinet;
use App\Domain\Contacts\Actions\ModifierUneFicheAction;
use App\Domain\Contacts\Models\Fournisseur;
use App\Domain\Tenancy\Enums\ActionAuditee;
use App\Domain\Tenancy\Enums\TypeDActivite;
use App\Domain\Tenancy\Models\Magasin;
use App\Domain\Tenancy\Services\TenantContext;
use App\Domain\Tenancy\Support\FicheLue;
use App\Models\User;
use Illuminate\Contracts\Process\ProcessResult;
use Illuminate\Foundation\Testing\DatabaseMigrations;
use Illuminate\Process\InvokedProcess;
use Illuminate\Support\Facades\DB;
use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\Attributes\Group;
use Tests\TestCase;
use Throwable;

/**
 * La modification d'une fiche de fournisseur par un compte d'un cabinet lié
 * ou par un expert-comptable déclaré (voir
 * FournisseursModifiesParUnCabinetTest), face au geste simultané du
 * propriétaire du client qui lui retire la case « Fournisseurs : modifier »
 * ou met fin au lien, chacun dans son processus, sur une vraie base
 * PostgreSQL.
 *
 * Les verrous, dans l'ordre de l'application : ModifierUneFicheAction prend
 * la ligne de la société (« for key share »), la ligne du magasin (« for
 * share »), puis relit son auteur sous « for no key update » ; le geste du
 * propriétaire du client (voir JournalDesDroits::modifierLeLien()) prend les
 * registres des magasins, la ligne du client (« for no key update »), les
 * liens, puis les lignes des comptes qui ont accès, sous « for update », qui
 * attend l'auteur de la modification. Les deux gestes se sérialisent donc
 * sur la ligne du compte : celui qui la prend le premier passe tout entier
 * avant l'autre, qui relit alors l'état validé.
 *
 * DatabaseMigrations, pas RefreshDatabase : l'autre processus ne voit que
 * ce que le test a validé.
 */
#[Group('concurrence')]
class FournisseursModifiesParUnCabinetConcurrenceTest extends TestCase
{
    use DatabaseMigrations;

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
     * Le client « Lyon » et sa fiche « Grossiste Lyonnais », le compte qui
     * peut la modifier (la case est accordée), le propriétaire du client et
     * ce que le formulaire de la fiche a lu à son ouverture. Aucun contexte
     * n'est actif ensuite.
     *
     * @return array{compte: User, proprietaire: User, lien: LienCabinet, lyon: Magasin, fiche: Fournisseur, lue: array<string, mixed>, restantes: list<string>}
     */
    private function monde(string $mode): array
    {
        $this->travelTo(self::aParis('2026-10-09 10:00:00'));
        $lyon = $this->ouvrirUneSociete(['nom' => 'Lyon']);
        $autorisations = [...PermissionRegistry::parDefautDuCabinet(TypeDActivite::Commerce), PermissionRegistry::FOURNISSEUR_UPDATE];

        if ($mode === self::CABINET) {
            $cabinet = $this->ouvrirUnCabinet('000000935', 'Paul Garnier');
            $lien = $this->lierLeCabinet($cabinet, $lyon, $autorisations);
            $compte = $this->confier($this->collaborateur($cabinet), [$lyon]);
        } else {
            $compte = $this->expertComptable($lyon, autorisations: PermissionRegistry::casesDuCabinet($autorisations));
            $lien = LienCabinet::query()->withoutGlobalScopes()->where('societe_id', $lyon->societe_id)->orderByDesc('id')->firstOrFail();
        }

        $fiche = $this->fournisseurCreeDans($lyon, ['nom' => 'Grossiste Lyonnais', 'telephone' => '0100000000', 'pays' => 'FR']);
        $lue = app(TenantContext::class)->runAs($lyon, fn (): array => FicheLue::de(Fournisseur::query()->findOrFail($fiche->id))->valeurs());
        $proprietaire = $this->proprietaireDe($lyon);
        app(TenantContext::class)->clear();

        return [
            'compte' => $compte,
            'proprietaire' => $proprietaire,
            'lien' => $lien,
            'lyon' => $lyon,
            'fiche' => $fiche,
            'lue' => $lue,
            'restantes' => array_values(array_diff($lien->autorisations(), [PermissionRegistry::FOURNISSEUR_UPDATE])),
        ];
    }

    /**
     * Le téléphone de la fiche et le nombre d'entrées « Fournisseur modifié »
     * du journal d'audit, lus en base.
     *
     * @return array{0: string|null, 1: int}
     */
    private function etatDeLaFiche(int $ficheId): array
    {
        $telephone = DB::table('fournisseurs')->where('id', $ficheId)->value('telephone');

        return [is_string($telephone) ? $telephone : null, DB::table('journal_audit')->where('action', ActionAuditee::FournisseurModifie->value)->where('cible_id', $ficheId)->count()];
    }

    /**
     * Le propriétaire du client retire la case « Fournisseurs : modifier »
     * pendant que la modification attend. Le retrait tient la ligne du
     * compte (« for update ») quand l'autre processus démarre, qui attend
     * alors ce verrou : la modification, qui passe après le retrait validé,
     * relit le compte, est refusée par le message des droits et n'écrit
     * rien, ni la fiche ni le journal d'audit ; le retrait, lui, reste.
     */
    #[DataProvider('lesComptesDUnCabinetOuDeLaSociete')]
    public function test_la_case_retiree_pendant_que_la_modification_attend_la_refuse_sans_rien_ecrire(string $mode): void
    {
        $monde = $this->monde($mode);
        [$compteId, $lyonId, $ficheId, $lienId, $lue] = [(int) $monde['compte']->getKey(), (int) $monde['lyon']->getKey(), (int) $monde['fiche']->getKey(), (int) $monde['lien']->getKey(), $monde['lue']];
        $concurrente = null;
        $this->concurrencerDesQueLaLigneEstVerrouillee('users', 'for update', static function () use ($compteId, $lyonId, $ficheId, $lue): void {
            app(TenantContext::class)->set(Magasin::query()->findOrFail($lyonId));
            app(ModifierUneFicheAction::class)->handle(User::query()->findOrFail($compteId), Fournisseur::query()->findOrFail($ficheId), $lue, ['telephone' => '0400000000']);
        }, $concurrente);

        app(ReglerLesAutorisationsDuCabinetAction::class)->handle($monde['proprietaire'], LienCabinet::query()->withoutGlobalScopes()->findOrFail($lienId), $monde['restantes'], null);
        app(TenantContext::class)->clear();

        $resultat = $this->attendre($concurrente);
        $this->assertFalse($resultat->successful());
        $this->assertStringContainsString('AuthorizationException', $resultat->errorOutput());
        $this->assertStringContainsString(LecteurDesDroits::REFUS, $resultat->errorOutput());
        $this->assertSame(['0100000000', 0], $this->etatDeLaFiche($ficheId));
        $this->assertNotContains(PermissionRegistry::FOURNISSEUR_UPDATE, LienCabinet::query()->withoutGlobalScopes()->findOrFail($lienId)->autorisations());
        $this->assertNotEmpty($this->entreesDAudit($monde['lyon']->societe, ActionAuditee::AutorisationsDuCabinetModifiees));
    }

    /**
     * Le propriétaire du client met fin au lien du cabinet pendant que la
     * modification du collaborateur attend la ligne de son compte : la
     * modification, qui passe après la fin du lien, est refusée par le
     * message des droits et n'écrit rien.
     */
    public function test_un_lien_termine_pendant_que_la_modification_attend_la_refuse_sans_rien_ecrire(): void
    {
        $monde = $this->monde(self::CABINET);
        [$compteId, $lyonId, $ficheId, $lienId, $lue] = [(int) $monde['compte']->getKey(), (int) $monde['lyon']->getKey(), (int) $monde['fiche']->getKey(), (int) $monde['lien']->getKey(), $monde['lue']];
        $concurrente = null;
        $this->concurrencerDesQueLaLigneEstVerrouillee('users', 'for update', static function () use ($compteId, $lyonId, $ficheId, $lue): void {
            app(TenantContext::class)->set(Magasin::query()->findOrFail($lyonId));
            app(ModifierUneFicheAction::class)->handle(User::query()->findOrFail($compteId), Fournisseur::query()->findOrFail($ficheId), $lue, ['telephone' => '0400000000']);
        }, $concurrente);

        app(MettreFinAuLienAction::class)->handle($monde['proprietaire'], LienCabinet::query()->withoutGlobalScopes()->findOrFail($lienId));
        app(TenantContext::class)->clear();

        $resultat = $this->attendre($concurrente);
        $this->assertFalse($resultat->successful());
        $this->assertStringContainsString('AuthorizationException', $resultat->errorOutput());
        $this->assertStringContainsString(LecteurDesDroits::REFUS, $resultat->errorOutput());
        $this->assertSame(['0100000000', 0], $this->etatDeLaFiche($ficheId));
        $this->assertSame(EtatDuLien::Termine, LienCabinet::query()->withoutGlobalScopes()->findOrFail($lienId)->etat);
    }

    /**
     * L'ordre inverse : la modification tient la ligne du compte
     * (« for no key update ») quand le propriétaire du client retire la case
     * dans l'autre processus, qui attend alors cette ligne. La modification
     * passe tout entière avant le retrait : la fiche est écrite, son entrée
     * d'audit, au nom du compte, vient avant celle du retrait, et le retrait
     * aboutit ensuite.
     */
    #[DataProvider('lesComptesDUnCabinetOuDeLaSociete')]
    public function test_la_modification_qui_tient_le_compte_passe_avant_le_retrait_de_la_case(string $mode): void
    {
        $monde = $this->monde($mode);
        [$proprietaireId, $lienId, $ficheId] = [(int) $monde['proprietaire']->getKey(), (int) $monde['lien']->getKey(), (int) $monde['fiche']->getKey()];
        $restantes = $monde['restantes'];
        $concurrente = null;
        $this->concurrencerDesQueLaLigneEstVerrouillee('users', 'for no key update', static function () use ($proprietaireId, $lienId, $restantes): void {
            app(ReglerLesAutorisationsDuCabinetAction::class)->handle(User::query()->findOrFail($proprietaireId), LienCabinet::query()->withoutGlobalScopes()->findOrFail($lienId), $restantes, null);
        }, $concurrente);

        $modifiee = app(TenantContext::class)->runAs($monde['lyon'], fn (): mixed => app(ModifierUneFicheAction::class)->handle($monde['compte'], Fournisseur::query()->findOrFail($ficheId), $monde['lue'], ['telephone' => '0400000000']));
        app(TenantContext::class)->clear();

        $this->assertTrue($this->attendre($concurrente)->successful());
        $this->assertInstanceOf(Fournisseur::class, $modifiee);
        $this->assertSame(['0400000000', 1], $this->etatDeLaFiche($ficheId));
        $this->assertNotContains(PermissionRegistry::FOURNISSEUR_UPDATE, LienCabinet::query()->withoutGlobalScopes()->findOrFail($lienId)->autorisations());
        [$modification] = $this->entreesDAudit($monde['lyon']->societe, ActionAuditee::FournisseurModifie);
        $retrait = collect($this->entreesDAudit($monde['lyon']->societe, ActionAuditee::AutorisationsDuCabinetModifiees))->last();
        $this->assertNotNull($retrait);
        $this->assertSame((int) $monde['compte']->getKey(), (int) $modification->auteur_id);
        $this->assertLessThan((int) $retrait->id, (int) $modification->id);
    }

    private function attendre(?InvokedProcess $concurrente): ProcessResult
    {
        $this->assertInstanceOf(InvokedProcess::class, $concurrente);

        try {
            return $this->attendreLeProcessusConcurrent($concurrente);
        } catch (Throwable $erreur) {
            $this->fail($erreur->getMessage());
        }
    }
}
