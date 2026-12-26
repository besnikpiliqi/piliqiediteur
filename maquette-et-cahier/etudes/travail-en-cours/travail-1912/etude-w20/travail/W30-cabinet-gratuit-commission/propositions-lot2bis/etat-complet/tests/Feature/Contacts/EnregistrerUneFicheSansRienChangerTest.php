<?php

namespace Tests\Feature\Contacts;

use App\Domain\Catalogue\Models\Produit;
use App\Domain\Contacts\Actions\GererLesFournisseursDeLaSocieteAction;
use App\Domain\Contacts\Actions\ModifierUneFicheAction;
use App\Domain\Contacts\Models\Client;
use App\Domain\Contacts\Models\Fournisseur;
use App\Domain\Tenancy\Enums\RoleMagasin;
use App\Domain\Tenancy\Models\Magasin;
use App\Domain\Tenancy\Services\TenantContext;
use App\Domain\Tenancy\Support\FicheLue;
use App\Models\User;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Illuminate\Support\Facades\DB;
use Tests\TestCase;

/**
 * Une fiche du magasin (un fournisseur, un client, un produit) enregistrée
 * sans rien y changer, ou avec une correction qu'une autre personne a déjà
 * faite, par ModifierUneFicheAction : rien ne s'écrit, ni l'auteur, ni le
 * magasin, ni la date de modification, ni une entrée au journal d'audit,
 * ni un événement au journal des événements, et la fiche relue est rendue
 * telle qu'elle est en base. Pour un fournisseur, fiche de la société, un
 * simple « Sauvegarder » dans un magasin ne déplace donc jamais sa dernière
 * écriture vers ce magasin, ni ne la date de cet instant : l'espace de la
 * société n'apprend d'aucun magasin une écriture qui n'a rien écrit. Une
 * vraie correction écrit toujours son auteur, son magasin, sa date et son
 * entrée au journal d'audit.
 *
 * La société « Lyon » a deux magasins, « Lyon 1 », où Lucie Garnier est
 * responsable, et « Lyon 2 », où Hugo Martin l'est.
 */
class EnregistrerUneFicheSansRienChangerTest extends TestCase
{
    use RefreshDatabase;

    private Magasin $lyon1;

    private Magasin $lyon2;

    private User $lucie;

    private User $hugo;

    protected function setUp(): void
    {
        parent::setUp();
        $this->travelTo(self::aParis('2026-10-09 10:00:00'));
        $this->lyon1 = $this->ouvrirUneSociete(['nom' => 'Lyon 1']);
        $this->lyon2 = $this->ouvrirUnAutreMagasin($this->lyon1, ['nom' => 'Lyon 2']);
        $this->lucie = $this->membre($this->lyon1, RoleMagasin::Responsable, null, ['name' => 'Lucie Garnier']);
        $this->hugo = $this->membre($this->lyon2, RoleMagasin::Responsable, null, ['name' => 'Hugo Martin']);
        app(TenantContext::class)->clear();
    }

    /**
     * La fiche telle qu'un écran de ce magasin la lit en s'ouvrant (voir
     * EnregistreLesCorrectionsDeLaFiche::fillForm()) ; le contexte d'avant
     * est rétabli ensuite.
     *
     * @return array<string, mixed>
     */
    private function lueDans(Magasin $magasin, Client|Fournisseur|Produit $fiche): array
    {
        return app(TenantContext::class)->runAs($magasin, fn (): array => FicheLue::de($fiche->newQuery()->findOrFail($fiche->getKey()))->valeurs());
    }

    /**
     * Ce que le formulaire d'un fournisseur, dont chaque champ est un texte,
     * envoie quand la personne n'y touche à rien : la fiche lue, chaque
     * champ vide en chaîne vide, comme le navigateur le rend.
     *
     * @param  array<string, mixed>  $lue
     * @return array<string, mixed>
     */
    private static function saisieSansChangement(array $lue): array
    {
        return array_map(static fn (mixed $valeur): mixed => $valeur ?? '', $lue);
    }

    /**
     * Enregistre la saisie de ce compte dans ce magasin, depuis la fiche
     * qu'il a lue, par l'action des écrans du magasin ; le contexte d'avant
     * est rétabli ensuite.
     *
     * @template TFiche of Client|Fournisseur|Produit
     *
     * @param  TFiche  $fiche
     * @param  array<string, mixed>  $lue
     * @param  array<string, mixed>  $saisie
     * @return TFiche
     */
    private function enregistrer(User $auteur, Magasin $magasin, Client|Fournisseur|Produit $fiche, array $lue, array $saisie): Client|Fournisseur|Produit
    {
        return app(TenantContext::class)->runAs($magasin, fn (): Client|Fournisseur|Produit => app(ModifierUneFicheAction::class)->handle($auteur, $fiche, $lue, $saisie));
    }

    /**
     * La date de la dernière écriture de cette ligne, telle que la base la
     * garde (UTC, à la seconde).
     */
    private static function modifieeLe(string $table, int $id): mixed
    {
        return DB::table($table)->where('id', $id)->value('updated_at');
    }

    /**
     * Les entrées « Fournisseur modifié » du journal d'audit pour cette
     * fiche, auteur et magasin de chacune.
     *
     * @return list<array{0: int, 1: int}>
     */
    private static function modificationsAuJournal(Fournisseur $fiche): array
    {
        return array_values(DB::table('journal_audit')
            ->where('action', 'fournisseur_modifie')
            ->where('cible_id', $fiche->id)
            ->orderBy('id')
            ->get(['auteur_id', 'magasin_id'])
            ->map(static fn (object $entree): array => [(int) $entree->auteur_id, (int) $entree->magasin_id])
            ->all());
    }

    /**
     * Créée dans « Lyon 1 » par Lucie, la fiche enregistrée sans aucun
     * changement par Hugo dans « Lyon 2 », dix minutes plus tard, garde
     * Lucie pour auteur, « Lyon 1 » pour magasin et 10 h pour date de sa
     * dernière écriture : ni la table des fournisseurs ni le journal
     * d'audit ne changent, que la saisie rende un champ vide par une
     * chaîne vide ou par null.
     */
    public function test_un_fournisseur_enregistre_sans_rien_changer_depuis_un_autre_magasin_garde_l_auteur_le_magasin_et_la_date_de_sa_derniere_ecriture(): void
    {
        $fiche = $this->fournisseurCreePar($this->lucie, $this->lyon1, ['nom' => 'Grossiste Lyonnais', 'telephone' => '0100000000', 'pays' => 'FR']);
        $this->travelTo(self::aParis('2026-10-09 10:10:00'));
        $avant = $this->instantaneDesTables('fournisseurs', 'journal_audit');
        $lue = $this->lueDans($this->lyon2, $fiche);

        foreach ([$lue, self::saisieSansChangement($lue)] as $saisie) {
            $enregistree = $this->enregistrer($this->hugo, $this->lyon2, $fiche, $lue, $saisie);

            $this->assertSame($avant, $this->instantaneDesTables('fournisseurs', 'journal_audit'));
            $this->assertFalse($enregistree->isDirty());
            $this->assertSame([$this->lucie->id, 'Lucie Garnier', $this->lyon1->id], [$enregistree->modifie_par, $enregistree->modifie_par_nom, $enregistree->modifie_dans_magasin_id]);
        }

        $this->assertSame(self::aParis('2026-10-09 10:00:00')->toDateTimeString(), self::modifieeLe('fournisseurs', $fiche->id));
        $this->assertSame([], self::modificationsAuJournal($fiche));
    }

    /**
     * Hugo ouvre la fiche à 10 h 05 ; Lucie corrige le téléphone à 10 h 10
     * dans « Lyon 1 » ; Hugo envoie à 10 h 15 le même téléphone depuis sa
     * lecture d'avant : sa correction est déjà faite, rien ne s'écrit. La
     * fiche garde la dernière écriture de Lucie (son auteur, « Lyon 1 »,
     * 10 h 10) et le journal d'audit sa seule entrée.
     */
    public function test_une_correction_qu_une_autre_personne_a_deja_faite_n_ecrit_rien(): void
    {
        $fiche = $this->fournisseurCreePar($this->lucie, $this->lyon1, ['nom' => 'Grossiste Lyonnais', 'telephone' => '0100000000', 'pays' => 'FR']);
        $this->travelTo(self::aParis('2026-10-09 10:05:00'));
        $lueParHugo = $this->lueDans($this->lyon2, $fiche);
        $this->travelTo(self::aParis('2026-10-09 10:10:00'));
        $this->fournisseurModifiePar($this->lucie, $this->lyon1, $fiche, ['telephone' => '0400000000']);
        $this->travelTo(self::aParis('2026-10-09 10:15:00'));
        $avant = $this->instantaneDesTables('fournisseurs', 'journal_audit');

        $enregistree = $this->enregistrer($this->hugo, $this->lyon2, $fiche, $lueParHugo, [...$lueParHugo, 'telephone' => '0400000000']);

        $this->assertSame($avant, $this->instantaneDesTables('fournisseurs', 'journal_audit'));
        $this->assertSame(['0400000000', $this->lucie->id, $this->lyon1->id], [$enregistree->telephone, $enregistree->modifie_par, $enregistree->modifie_dans_magasin_id]);
        $this->assertSame(self::aParis('2026-10-09 10:10:00')->toDateTimeString(), self::modifieeLe('fournisseurs', $fiche->id));
        $this->assertSame([[$this->lucie->id, $this->lyon1->id]], self::modificationsAuJournal($fiche));
    }

    /**
     * Écrite en dernier dans l'espace de la société par le propriétaire, la
     * fiche enregistrée sans aucun changement par Hugo dans « Lyon 2 »
     * reste écrite dans l'espace de la société (son magasin de dernière
     * écriture reste nul), au nom du propriétaire, à sa date.
     */
    public function test_un_fournisseur_ecrit_en_dernier_dans_l_espace_de_la_societe_y_reste_apres_un_enregistrement_sans_changement_dans_un_magasin(): void
    {
        $proprietaire = $this->proprietaireDe($this->lyon1);
        $fiche = app(GererLesFournisseursDeLaSocieteAction::class)->creer($proprietaire, $this->lyon1->societe, ['nom' => 'Grossiste de la société', 'telephone' => '0100000000', 'pays' => 'FR']);
        app(TenantContext::class)->clear();
        $this->travelTo(self::aParis('2026-10-09 10:10:00'));
        $avant = $this->instantaneDesTables('fournisseurs', 'journal_audit');
        $lue = $this->lueDans($this->lyon2, $fiche);

        $enregistree = $this->enregistrer($this->hugo, $this->lyon2, $fiche, $lue, self::saisieSansChangement($lue));

        $this->assertSame($avant, $this->instantaneDesTables('fournisseurs', 'journal_audit'));
        $this->assertSame([$proprietaire->id, null], [$enregistree->modifie_par, $enregistree->modifie_dans_magasin_id]);
        $this->assertNull(DB::table('fournisseurs')->where('id', $fiche->id)->value('modifie_dans_magasin_id'));
        $this->assertSame(self::aParis('2026-10-09 10:00:00')->toDateTimeString(), self::modifieeLe('fournisseurs', $fiche->id));
    }

    /**
     * Une vraie correction, envoyée avec le reste de la fiche inchangé,
     * écrit toujours : Hugo pour auteur, son nom figé, « Lyon 2 » pour
     * magasin, 10 h 10 pour date, et son entrée au journal d'audit ; la
     * création (Lucie, « Lyon 1 », 10 h) ne change pas.
     */
    public function test_une_vraie_correction_ecrit_son_auteur_son_magasin_sa_date_et_son_entree_au_journal(): void
    {
        $fiche = $this->fournisseurCreePar($this->lucie, $this->lyon1, ['nom' => 'Grossiste Lyonnais', 'telephone' => '0100000000', 'pays' => 'FR']);
        $this->travelTo(self::aParis('2026-10-09 10:10:00'));
        $lue = $this->lueDans($this->lyon2, $fiche);

        $enregistree = $this->enregistrer($this->hugo, $this->lyon2, $fiche, $lue, [...self::saisieSansChangement($lue), 'telephone' => '0400000000']);

        $this->assertSame(['0400000000', $this->hugo->id, 'Hugo Martin', $this->lyon2->id], [$enregistree->telephone, $enregistree->modifie_par, $enregistree->modifie_par_nom, $enregistree->modifie_dans_magasin_id]);
        $ligne = DB::table('fournisseurs')->where('id', $fiche->id)->first(['cree_par', 'cree_par_nom', 'cree_dans_magasin_id', 'created_at', 'modifie_par', 'modifie_dans_magasin_id', 'updated_at']);
        $this->assertNotNull($ligne);
        $this->assertSame(
            [$this->lucie->id, 'Lucie Garnier', $this->lyon1->id, self::aParis('2026-10-09 10:00:00')->toDateTimeString(), $this->hugo->id, $this->lyon2->id, self::aParis('2026-10-09 10:10:00')->toDateTimeString()],
            [(int) $ligne->cree_par, $ligne->cree_par_nom, (int) $ligne->cree_dans_magasin_id, $ligne->created_at, (int) $ligne->modifie_par, (int) $ligne->modifie_dans_magasin_id, $ligne->updated_at],
        );
        $this->assertSame([[$this->hugo->id, $this->lyon2->id]], self::modificationsAuJournal($fiche));
    }

    /**
     * Un client de « Lyon 1 » : enregistré sans aucun changement, ou avec un
     * téléphone qu'une autre personne vient de lui donner, il ne s'écrit
     * pas (sa date de modification reste celle de la dernière vraie
     * écriture) ; une vraie correction l'écrit, à sa date.
     */
    public function test_un_client_enregistre_sans_rien_changer_ou_avec_une_correction_deja_faite_ne_s_ecrit_pas(): void
    {
        $responsable = $this->membre($this->lyon1, RoleMagasin::Responsable, null, ['name' => 'Paul Durand']);
        $client = app(TenantContext::class)->runAs($this->lyon1, fn (): Client => Client::factory()->create(['nom' => 'Martin SARL', 'telephone' => '0100000000']));
        $this->travelTo(self::aParis('2026-10-09 10:05:00'));
        $lueParPaul = $this->lueDans($this->lyon1, $client);
        $avant = $this->instantaneDesTables('clients', 'journal_audit');

        $this->enregistrer($responsable, $this->lyon1, $client, $lueParPaul, $lueParPaul);
        $this->assertSame($avant, $this->instantaneDesTables('clients', 'journal_audit'));
        $this->assertSame(self::aParis('2026-10-09 10:00:00')->toDateTimeString(), self::modifieeLe('clients', $client->id));

        $this->travelTo(self::aParis('2026-10-09 10:10:00'));
        $lueParLucie = $this->lueDans($this->lyon1, $client);
        $this->enregistrer($this->lucie, $this->lyon1, $client, $lueParLucie, ['telephone' => '0400000000']);
        $this->assertSame(self::aParis('2026-10-09 10:10:00')->toDateTimeString(), self::modifieeLe('clients', $client->id));
        $this->travelTo(self::aParis('2026-10-09 10:15:00'));
        $avant = $this->instantaneDesTables('clients', 'journal_audit');

        $enregistre = $this->enregistrer($responsable, $this->lyon1, $client, $lueParPaul, [...$lueParPaul, 'telephone' => '0400000000']);
        $this->assertSame($avant, $this->instantaneDesTables('clients', 'journal_audit'));
        $this->assertSame('0400000000', $enregistre->telephone);
        $this->assertSame(self::aParis('2026-10-09 10:10:00')->toDateTimeString(), self::modifieeLe('clients', $client->id));

        $this->travelTo(self::aParis('2026-10-09 10:20:00'));
        $this->enregistrer($responsable, $this->lyon1, $client, $this->lueDans($this->lyon1, $client), ['telephone' => '0500000000']);
        $this->assertSame(['0500000000', self::aParis('2026-10-09 10:20:00')->toDateTimeString()], [DB::table('clients')->where('id', $client->id)->value('telephone'), self::modifieeLe('clients', $client->id)]);
    }

    /**
     * Un produit de « Lyon 1 » : enregistré sans aucun changement, ou avec
     * un taux de TVA qu'une autre personne vient de lui donner, il ne
     * s'écrit pas, et le journal des événements n'inscrit aucun nouveau
     * changement de ce paramètre de conformité ; une vraie correction
     * l'écrit, à sa date.
     */
    public function test_un_produit_enregistre_sans_rien_changer_ou_avec_une_correction_deja_faite_ne_s_ecrit_pas(): void
    {
        $responsable = $this->membre($this->lyon1, RoleMagasin::Responsable, null, ['name' => 'Paul Durand']);
        $produit = app(TenantContext::class)->runAs($this->lyon1, fn (): Produit => Produit::factory()->create(['nom' => 'Coque rouge', 'prix_vente_ttc' => 12, 'taux_tva' => 20, 'suivi_stock' => false]));
        $tables = ['produits', 'enregistrements_fiscaux', 'journal_audit'];
        $this->travelTo(self::aParis('2026-10-09 10:05:00'));
        $lueParPaul = $this->lueDans($this->lyon1, $produit);
        $creeLe = self::modifieeLe('produits', $produit->id);
        $avant = $this->instantaneDesTables(...$tables);

        $this->enregistrer($responsable, $this->lyon1, $produit, $lueParPaul, $lueParPaul);
        $this->assertSame($avant, $this->instantaneDesTables(...$tables));
        $this->assertSame($creeLe, self::modifieeLe('produits', $produit->id));

        $this->travelTo(self::aParis('2026-10-09 10:10:00'));
        $this->enregistrer($this->lucie, $this->lyon1, $produit, $this->lueDans($this->lyon1, $produit), ['taux_tva' => '5.5']);
        $this->assertSame(self::aParis('2026-10-09 10:10:00')->toDateTimeString(), self::modifieeLe('produits', $produit->id));
        $this->travelTo(self::aParis('2026-10-09 10:15:00'));
        $avant = $this->instantaneDesTables(...$tables);

        $enregistre = $this->enregistrer($responsable, $this->lyon1, $produit, $lueParPaul, [...$lueParPaul, 'taux_tva' => '5.5']);
        $this->assertSame($avant, $this->instantaneDesTables(...$tables));
        $this->assertSame('5.50', $enregistre->taux_tva);
        $this->assertSame(self::aParis('2026-10-09 10:10:00')->toDateTimeString(), self::modifieeLe('produits', $produit->id));

        $this->travelTo(self::aParis('2026-10-09 10:20:00'));
        $this->enregistrer($responsable, $this->lyon1, $produit, $this->lueDans($this->lyon1, $produit), ['nom' => 'Coque bleue']);
        $this->assertSame(['Coque bleue', self::aParis('2026-10-09 10:20:00')->toDateTimeString()], [DB::table('produits')->where('id', $produit->id)->value('nom'), self::modifieeLe('produits', $produit->id)]);
    }
}
