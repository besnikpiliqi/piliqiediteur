<?php

namespace Tests\Feature\Achats;

use App\Domain\Achats\Actions\ValiderFactureAchatAction;
use App\Domain\Achats\Models\FactureAchat;
use App\Domain\Contacts\Actions\GererLesFournisseursDeLaSocieteAction;
use App\Domain\Contacts\Actions\ModifierUneFicheAction;
use App\Domain\Contacts\Models\Fournisseur;
use App\Domain\Tenancy\Models\Magasin;
use App\Domain\Tenancy\Models\Societe;
use App\Domain\Tenancy\Services\TenantContext;
use App\Domain\Tenancy\Support\FicheLue;
use App\Models\User;
use Illuminate\Foundation\Testing\DatabaseMigrations;
use Illuminate\Process\InvokedProcess;
use Illuminate\Support\Facades\DB;
use PHPUnit\Framework\Attributes\Group;
use Tests\TestCase;

/**
 * La fiche d'un fournisseur modifiée pendant la validation d'une facture
 * d'achat chez lui, chacune dans son processus, sur une vraie base
 * PostgreSQL. La validation relit la fiche sous un verrou partagé et y
 * prend la copie de son identité (voir ValiderFactureAchatAction et
 * FactureAchat::figerLeFournisseur()) ; la modification, d'un autre magasin
 * ou de l'espace de la société, verrouille la fiche pour l'écrire (voir
 * ModifierUneFicheAction et GererLesFournisseursDeLaSocieteAction). L'une
 * passe donc tout entière avant l'autre : l'achat fige l'ancienne identité
 * entière, ou la nouvelle entière, jamais un mélange des deux.
 *
 * DatabaseMigrations, pas RefreshDatabase : l'autre processus ne voit que
 * ce que le test a validé.
 */
class IdentiteDuFournisseurFigeeConcurrenceTest extends TestCase
{
    use DatabaseMigrations;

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

    /**
     * La société « Lyon » à deux magasins ; dans « Lyon 1 », la fiche du
     * fournisseur, avec toute son identité, et un brouillon de facture
     * d'achat chez lui ; la fiche lue par l'écran qui va la modifier.
     *
     * @return array{lyon1: Magasin, lyon2: Magasin, societe: Societe, fiche: Fournisseur, brouillon: FactureAchat, valideur: User, responsableDeLyon2: User, proprietaire: User, lue: array<string, mixed>}
     */
    private function lyonEtUnBrouillon(): array
    {
        $this->travelTo(self::aParis('2026-10-09 10:00:00'));
        $lyon1 = $this->ouvrirUneSociete(['nom' => 'Lyon 1']);
        $lyon2 = $this->ouvrirUnAutreMagasin($lyon1, ['nom' => 'Lyon 2']);
        $societe = $lyon1->societe;
        $fiche = $this->fournisseurCreeDans($lyon1, self::ANCIENNE);
        $brouillon = $this->achatChez($lyon1, $fiche, '10.00', valide: false);
        $lue = app(TenantContext::class)->runAsSociete($societe, fn (): array => FicheLue::de(Fournisseur::withTrashed()->findOrFail($fiche->id))->valeurs());
        $valideur = self::responsableDeTest($lyon1);
        $responsableDeLyon2 = self::responsableDeTest($lyon2);
        app(TenantContext::class)->clear();

        return ['lyon1' => $lyon1, 'lyon2' => $lyon2, 'societe' => $societe, 'fiche' => $fiche, 'brouillon' => $brouillon, 'valideur' => $valideur, 'responsableDeLyon2' => $responsableDeLyon2, 'proprietaire' => $this->proprietaireDe($lyon1), 'lue' => $lue];
    }

    /**
     * L'identité figée de cet achat telle que la base l'enregistre, sous les
     * noms de la fiche du fournisseur.
     *
     * @return array<string, mixed>
     */
    private static function identiteFigee(int $achat): array
    {
        $ligne = (array) DB::table('factures_achat')->where('id', $achat)->first(array_map(fn (string $champ): string => "fournisseur_{$champ}", self::CHAMPS));

        return array_combine(self::CHAMPS, array_values($ligne));
    }

    /**
     * L'identité de la fiche telle que la base l'enregistre.
     *
     * @return array<string, mixed>
     */
    private static function fiche(int $fiche): array
    {
        return (array) DB::table('fournisseurs')->where('id', $fiche)->first(self::CHAMPS);
    }

    /**
     * La validation de « Lyon 1 » tient la fiche sous son verrou partagé
     * quand le responsable de « Lyon 2 » la modifie : la modification
     * attend la fin de la validation, puis passe ; l'achat garde
     * l'ancienne identité entière, la fiche porte la nouvelle.
     */
    #[Group('concurrence')]
    public function test_une_modification_d_un_autre_magasin_attend_la_validation_qui_fige_l_ancienne_identite(): void
    {
        $monde = $this->lyonEtUnBrouillon();
        $lyon2Id = $monde['lyon2']->id;
        $responsableId = $monde['responsableDeLyon2']->id;
        $ficheId = $monde['fiche']->id;
        $lue = $monde['lue'];
        $concurrente = null;

        $this->concurrencerDesQueLaLigneEstVerrouillee('fournisseurs', 'for share', static function () use ($lyon2Id, $responsableId, $ficheId, $lue): void {
            app(TenantContext::class)->set(Magasin::query()->findOrFail($lyon2Id));
            app(ModifierUneFicheAction::class)->handle(User::query()->findOrFail($responsableId), Fournisseur::query()->findOrFail($ficheId), $lue, self::NOUVELLE);
        }, $concurrente);

        app(TenantContext::class)->runAs($monde['lyon1'], fn (): FactureAchat => app(ValiderFactureAchatAction::class)->handle($monde['valideur'], $monde['brouillon']));

        $this->assertInstanceOf(InvokedProcess::class, $concurrente);
        $resultat = $this->attendreLeProcessusConcurrent($concurrente);
        $this->assertTrue($resultat->successful(), $resultat->errorOutput());
        $this->assertSame('validee', DB::table('factures_achat')->where('id', $monde['brouillon']->id)->value('statut'));
        $this->assertSame(self::ANCIENNE, self::identiteFigee($monde['brouillon']->id));
        $this->assertSame(self::NOUVELLE, self::fiche($ficheId));
    }

    /**
     * Le propriétaire modifie la fiche dans l'espace de la société et la
     * tient sous son verrou quand « Lyon 1 » valide l'achat : la validation
     * attend la fin de la modification, puis relit la fiche et fige la
     * nouvelle identité entière.
     */
    #[Group('concurrence')]
    public function test_une_validation_attend_la_modification_de_l_espace_de_la_societe_et_fige_la_nouvelle_identite(): void
    {
        $monde = $this->lyonEtUnBrouillon();
        $lyon1Id = $monde['lyon1']->id;
        $valideurId = $monde['valideur']->id;
        $brouillonId = $monde['brouillon']->id;
        $concurrente = null;

        $this->concurrencerDesQueLaLigneEstVerrouillee('fournisseurs', 'for update', static function () use ($lyon1Id, $valideurId, $brouillonId): void {
            app(TenantContext::class)->set(Magasin::query()->findOrFail($lyon1Id));
            app(ValiderFactureAchatAction::class)->handle(User::query()->findOrFail($valideurId), FactureAchat::query()->findOrFail($brouillonId));
        }, $concurrente);

        $fiche = app(TenantContext::class)->runAsSociete($monde['societe'], fn (): Fournisseur => Fournisseur::withTrashed()->findOrFail($monde['fiche']->id));
        app(TenantContext::class)->clear();
        app(GererLesFournisseursDeLaSocieteAction::class)->modifier($monde['proprietaire'], $monde['societe'], $fiche, $monde['lue'], self::NOUVELLE);

        $this->assertInstanceOf(InvokedProcess::class, $concurrente);
        $resultat = $this->attendreLeProcessusConcurrent($concurrente);
        $this->assertTrue($resultat->successful(), $resultat->errorOutput());
        $this->assertSame('validee', DB::table('factures_achat')->where('id', $brouillonId)->value('statut'));
        $this->assertSame(self::NOUVELLE, self::identiteFigee($brouillonId));
        $this->assertSame(self::NOUVELLE, self::fiche($monde['fiche']->id));
    }
}
