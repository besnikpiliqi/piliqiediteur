<?php

namespace Tests\Feature\Tenancy;

use App\Console\Commands\VerifierLIsolation;
use App\Domain\Achats\Actions\CreerFactureAchatAction;
use App\Domain\Achats\Models\FactureAchat;
use App\Domain\Authorization\AutorisationsSociete;
use App\Domain\Authorization\PermissionRegistry;
use App\Domain\Calendrier\Calendrier;
use App\Domain\Catalogue\Models\Produit;
use App\Domain\Contacts\Actions\GererLesFournisseursDeLaSocieteAction;
use App\Domain\Contacts\Actions\ModifierUneFicheAction;
use App\Domain\Contacts\Models\Client;
use App\Domain\Contacts\Models\Fournisseur;
use App\Domain\Facturation\Actions\CreerFactureAction;
use App\Domain\Facturation\Actions\EmettreFactureAction;
use App\Domain\Facturation\Models\Facture;
use App\Domain\TableauDeBord\Enums\EcranDuTableauDeBord;
use App\Domain\Tenancy\Actions\ChangerLeRoleDeSocieteAction;
use App\Domain\Tenancy\Actions\ChangerStatutCompteAction;
use App\Domain\Tenancy\Actions\ModifierAdministrateurAction;
use App\Domain\Tenancy\Enums\ActionAuditee;
use App\Domain\Tenancy\Enums\RoleMagasin;
use App\Domain\Tenancy\Enums\StatutCompte;
use App\Domain\Tenancy\Enums\TypeDActivite;
use App\Domain\Tenancy\Isolation\ControlesDeLaBase;
use App\Domain\Tenancy\Isolation\ControlesDeLApplication;
use App\Domain\Tenancy\Isolation\ProblemeDIsolation;
use App\Domain\Tenancy\Isolation\RapportDIsolation;
use App\Domain\Tenancy\Isolation\ReglesDIsolation;
use App\Domain\Tenancy\Isolation\SchemaDeLaBase;
use App\Domain\Tenancy\Isolation\VerificationDeLIsolation;
use App\Domain\Tenancy\Mail\AlerteEditeurMail;
use App\Domain\Tenancy\Models\Magasin;
use App\Domain\Tenancy\Models\Societe;
use App\Domain\Tenancy\Services\TenantContext;
use App\Domain\Tenancy\Support\FicheLue;
use App\Models\User;
use Carbon\CarbonInterval;
use Closure;
use Database\Factories\SocieteFactory;
use Illuminate\Console\Scheduling\Event;
use Illuminate\Console\Scheduling\Schedule;
use Illuminate\Database\Eloquent\Model;
use Illuminate\Database\Query\Builder;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Illuminate\Support\Facades\Artisan;
use Illuminate\Support\Facades\Cache;
use Illuminate\Support\Facades\DB;
use Illuminate\Support\Facades\Log;
use Illuminate\Support\Facades\Mail;
use Illuminate\Support\Str;
use Tests\TestCase;

/**
 * La vérification de l'isolation de toute la base (protocole de rigueur,
 * point 6, demande de l'éditeur du 15/11/2026) : juste sur des données
 * justes, elle trouve chaque faute introduite volontairement, par la base
 * (SQL) comme par l'application (Laravel), n'écrit rien et ne montre aucune
 * donnée personnelle.
 */
class VerificationDeLIsolationTest extends TestCase
{
    use RefreshDatabase;

    /**
     * Ce que trouve le contrôle des fiches écrites hors d'un magasin quand
     * l'écriture n'a pas son entrée au journal d'audit de la société, au
     * nom de son auteur (voir ControlesDeLaBase::fichesEcritesHorsDUnMagasin()).
     */
    private const SANS_ENTREE = 'aucune entrée de cette écriture au journal d\'audit de la société, à son nom';

    public function test_deux_societes_justes_ne_donnent_aucun_probleme_et_le_code_0(): void
    {
        $this->deuxSocietes();

        $code = Artisan::call('app:verifier-isolation');
        $sortie = Artisan::output();

        $this->assertSame(0, $code, $sortie);
        $this->assertStringContainsString('Isolation vérifiée : aucun problème', $sortie);
    }

    public function test_la_commande_n_ecrit_rien_et_ne_montre_aucune_donnee_personnelle(): void
    {
        [$premier] = $this->deuxSocietes();
        $ecritures = [];
        DB::listen(function ($requete) use (&$ecritures): void {
            if (preg_match('/^\s*(insert|update|delete|truncate|alter|create|drop)\b/i', $requete->sql) === 1) {
                $ecritures[] = $requete->sql;
            }
        });
        DB::statement('alter table paiements disable trigger paiements_ajout_seul_update');

        Artisan::call('app:verifier-isolation');
        $sortie = Artisan::output();

        $this->assertSame(['alter table paiements disable trigger paiements_ajout_seul_update'], $ecritures);
        $this->assertStringContainsString('un déclencheur désactivé', $sortie);
        $proprietaire = $premier->societe->proprietaire()->firstOrFail();
        foreach ([(string) $proprietaire->name, (string) $proprietaire->email, (string) $proprietaire->identifiantDeConnexion(), (string) $premier->nom, (string) $premier->societe->raison_sociale] as $donneePersonnelle) {
            $this->assertStringNotContainsString($donneePersonnelle, $sortie);
        }
    }

    public function test_un_declencheur_retire_ou_desactive_est_signale_par_la_base(): void
    {
        DB::statement('drop trigger mouvements_stock_justifies on mouvements_stock');
        DB::statement('alter table factures disable trigger garde_vente_factures');

        $problemes = $this->problemesDe((new ControlesDeLaBase(DB::connection(), new SchemaDeLaBase(DB::connection())))->declencheurs()->problemes());

        $this->assertContains(['SQL', 'mouvements_stock', 'mouvements_stock_justifies', 'aucun déclencheur'], $problemes);
        $this->assertContains(['SQL', 'factures', 'garde_vente_factures', 'un déclencheur désactivé'], $problemes);
    }

    /**
     * La garde qui refuse d'effacer une fiche de fournisseur et de vider
     * leur table (voir DeclencheursDeProtection::sansSuppression()) est
     * attendue comme toute protection : posée par sa migration, elle ne
     * donne aucun problème ; chacun de ses deux déclencheurs retiré est
     * signalé, et rien d'autre de la table des fournisseurs.
     */
    public function test_la_garde_qui_refuse_d_effacer_un_fournisseur_retiree_est_signalee_par_la_base(): void
    {
        $controles = new ControlesDeLaBase(DB::connection(), new SchemaDeLaBase(DB::connection()));
        $deLaTableDesFournisseurs = static fn (array $probleme): bool => $probleme[1] === 'fournisseurs';
        $this->assertSame([], array_values(array_filter($this->problemesDe($controles->declencheurs()->problemes()), $deLaTableDesFournisseurs)));

        DB::statement('drop trigger fournisseurs_sans_suppression_delete on fournisseurs');
        DB::statement('drop trigger fournisseurs_sans_suppression_truncate on fournisseurs');

        $this->assertSame([
            ['SQL', 'fournisseurs', 'fournisseurs_sans_suppression_delete', 'aucun déclencheur'],
            ['SQL', 'fournisseurs', 'fournisseurs_sans_suppression_truncate', 'aucun déclencheur'],
        ], array_values(array_filter($this->problemesDe($controles->declencheurs()->problemes()), $deLaTableDesFournisseurs)));
    }

    /**
     * Les quatre déclencheurs qui figent la naissance d'une fiche de
     * fournisseur (son auteur, son nom figé, son magasin et sa date, voir
     * la migration create_fournisseurs_table) sont attendus comme toute
     * protection : posés par leur migration, ils ne donnent aucun
     * problème ; chacun retiré ou désactivé est signalé, et rien d'autre
     * de la table des fournisseurs.
     */
    public function test_les_declencheurs_qui_figent_la_naissance_d_un_fournisseur_retires_ou_desactives_sont_signales_par_la_base(): void
    {
        $controles = new ControlesDeLaBase(DB::connection(), new SchemaDeLaBase(DB::connection()));
        $deLaTableDesFournisseurs = static fn (array $probleme): bool => $probleme[1] === 'fournisseurs';
        $this->assertSame([], array_values(array_filter($this->problemesDe($controles->declencheurs()->problemes()), $deLaTableDesFournisseurs)));

        DB::statement('drop trigger fournisseurs_cree_par_figee on fournisseurs');
        DB::statement('drop trigger fournisseurs_cree_par_nom_figee on fournisseurs');
        DB::statement('alter table fournisseurs disable trigger fournisseurs_cree_dans_magasin_id_figee');
        DB::statement('drop trigger fournisseurs_created_at_figee on fournisseurs');

        $problemes = array_values(array_filter($this->problemesDe($controles->declencheurs()->problemes()), $deLaTableDesFournisseurs));
        sort($problemes);

        $this->assertSame([
            ['SQL', 'fournisseurs', 'fournisseurs_created_at_figee', 'aucun déclencheur'],
            ['SQL', 'fournisseurs', 'fournisseurs_cree_dans_magasin_id_figee', 'un déclencheur désactivé'],
            ['SQL', 'fournisseurs', 'fournisseurs_cree_par_figee', 'aucun déclencheur'],
            ['SQL', 'fournisseurs', 'fournisseurs_cree_par_nom_figee', 'aucun déclencheur'],
        ], $problemes);
    }

    public function test_une_fonction_de_garde_sans_chemin_de_recherche_fixe_est_signalee(): void
    {
        DB::statement('alter function garde_vente_factures() reset search_path');

        $problemes = $this->problemesDe((new ControlesDeLaBase(DB::connection(), new SchemaDeLaBase(DB::connection())))->declencheurs()->problemes());

        $this->assertContains(['SQL', 'factures', 'garde_vente_factures', 'aucun search_path fixé'], $problemes);
    }

    public function test_une_cle_simple_entre_deux_tables_d_un_magasin_est_signalee(): void
    {
        DB::statement('alter table lignes_facture drop constraint lignes_facture_magasin_id_facture_id_foreign');
        DB::statement('alter table lignes_facture add constraint lignes_facture_facture_simple foreign key (facture_id) references factures (id)');

        $problemes = $this->problemesDe((new ControlesDeLaBase(DB::connection(), new SchemaDeLaBase(DB::connection())))->clesComposees()->problemes());

        $this->assertContains(['SQL', 'lignes_facture', 'lignes_facture_facture_simple', '(facture_id) vers factures (id)'], $problemes);
    }

    public function test_une_table_sans_regle_d_isolation_est_signalee(): void
    {
        DB::statement('create table essai_sans_regle (id bigint primary key, magasin_id bigint)');

        $problemes = $this->problemesDe((new ControlesDeLaBase(DB::connection(), new SchemaDeLaBase(DB::connection())))->tablesConnues()->problemes());

        $this->assertContains(['SQL', 'essai_sans_regle', '—', 'aucune règle'], $problemes);
    }

    public function test_une_reference_vers_une_ligne_d_une_autre_societe_est_signalee_par_la_base(): void
    {
        [$premier, $second] = $this->deuxSocietes();
        $entree = (int) DB::table('journal_audit')->where('societe_id', $second->societe_id)->min('id');
        DB::table('traces_audit')->insert(['societe_id' => $premier->societe_id, 'entree_audit_id' => $entree, 'ip' => '127.0.0.1', 'agent_utilisateur' => 'essai', 'expire_le' => Calendrier::deParis()->decaler(now(), CarbonInterval::year()), 'created_at' => now()]);

        $problemes = $this->problemesDe((new ControlesDeLaBase(DB::connection(), new SchemaDeLaBase(DB::connection())))->referencesEntreLignes()->problemes());

        $this->assertContains(['SQL', 'traces_audit', 'entree_audit_id='.$entree.', societe_id='.$premier->societe_id, 'société n° '.$second->societe_id.' (ligne de journal_audit)'], $problemes);
    }

    public function test_un_compte_cite_d_une_autre_societe_est_signale_par_la_base(): void
    {
        [$premier, $second] = $this->deuxSocietes();
        $intrus = $second->societe->proprietaire()->firstOrFail();
        $client = app(TenantContext::class)->runAs($premier, fn (): Client => Client::factory()->create());
        DB::table('consultations_vies')->insert(['magasin_id' => $premier->id, 'client_id' => $client->id, 'numero_tva' => 'FR00000000000', 'valide' => true, 'consultee_le' => now(), 'consultee_par' => $intrus->id, 'reponse' => '{}']);

        $problemes = $this->problemesDe((new ControlesDeLaBase(DB::connection(), new SchemaDeLaBase(DB::connection())))->comptesCites()->problemes());

        $this->assertContains(['SQL', 'consultations_vies', (string) DB::table('consultations_vies')->max('id'), 'un compte de la société n° '.$second->societe_id], $problemes);
    }

    public function test_un_modele_d_une_table_d_un_magasin_sans_son_scope_est_signale_par_laravel(): void
    {
        $sansScope = new class extends Model
        {
            protected $table = 'clients';
        };

        $problemes = $this->problemesDe((new ControlesDeLApplication(DB::connection(), app(TenantContext::class)))->porteeDesModeles([$sansScope::class])->problemes());

        $this->assertSame([['Laravel', 'clients', $sansScope::class, 'un modèle sans le scope de sa portée']], $problemes);
    }

    public function test_un_compte_qui_verrait_les_clients_d_un_autre_magasin_est_une_fuite_signalee(): void
    {
        [$premier, $second] = $this->deuxSocietes();
        app(TenantContext::class)->runAs($second, fn (): Client => Client::factory()->create());
        $contexteFautif = new class($second) extends TenantContext
        {
            public function __construct(private readonly Magasin $autre) {}

            public function runAs(Magasin $magasin, Closure $callback): mixed
            {
                return parent::runAs($this->autre, $callback);
            }
        };

        app()->instance(TenantContext::class, $contexteFautif);

        $rapport = new RapportDIsolation([(new ControlesDeLApplication(DB::connection(), $contexteFautif))->vueDeChaqueCompte()]);
        $fuites = array_filter($rapport->problemes(), fn (ProblemeDIsolation $probleme): bool => $probleme->table === 'clients' && str_starts_with($probleme->identifiant, 'compte n° '.$premier->societe->proprietaire()->firstOrFail()->id.', magasin n° '.$premier->id));

        $this->assertNotSame([], $fuites);
        $this->assertSame('Laravel et SQL', array_values($fuites)[0]->couche);
        $this->assertStringContainsString('désaccord entre Laravel et la base', array_values($fuites)[0]->trouve);
        $this->assertFalse($rapport->estJuste());
    }

    public function test_un_client_ou_un_produit_archive_n_est_pas_du_a_un_compte_et_n_est_pas_un_probleme(): void
    {
        [$premier] = $this->deuxSocietes();
        app(TenantContext::class)->runAs($premier, function (): void {
            Client::factory()->create()->delete();
            Produit::factory()->create()->delete();
            Produit::factory()->create();
        });
        app(TenantContext::class)->clear();

        $rapport = new RapportDIsolation([(new ControlesDeLApplication(DB::connection(), app(TenantContext::class)))->vueDeChaqueCompte()]);

        $this->assertSame([], $this->problemesDe($rapport->problemes()), 'Un client ou un produit archivé ne se lit plus : la base ne le donne pas à voir.');
        $this->assertTrue($rapport->estJuste());
    }

    public function test_un_magasin_d_une_autre_societe_dans_une_ligne_d_une_societe_est_signale_par_la_base(): void
    {
        [$premier, $second] = $this->deuxSocietes();
        DB::statement('alter table ecarts_sirene drop constraint ecarts_sirene_societe_id_magasin_id_foreign');
        $ecart = (int) DB::table('ecarts_sirene')->insertGetId(['societe_id' => $premier->societe_id, 'magasin_id' => $second->id, 'motif' => 'essai', 'negatif' => false, 'signale_le' => now()]);

        $problemes = $this->problemesDe($this->controlesDeLaBase()->magasinsDansLeurSociete()->problemes());

        $this->assertSame([['SQL', 'ecarts_sirene', (string) $ecart, 'un magasin de la société n° '.$second->societe_id]], $problemes);
    }

    public function test_une_vente_au_nom_du_proprietaire_dans_un_magasin_est_signalee_par_la_base(): void
    {
        [$premier] = $this->deuxSocietes();
        $ticket = $this->ticketEmis($premier);
        $this->assertSame([], $this->controlesDeLaBase()->ventesEtEncaissements()->problemes());
        $this->sansSesDeclencheurs('factures', fn () => DB::table('factures')->where('id', $ticket->id)->update(['cree_par' => $premier->societe->proprietaire()->firstOrFail()->id]));

        $problemes = $this->problemesDe($this->controlesDeLaBase()->ventesEtEncaissements()->problemes());

        $this->assertSame([['SQL', 'factures', (string) $ticket->id, 'un compte de rôle « proprietaire »']], $problemes);
    }

    public function test_un_maillon_du_registre_qui_ne_suit_pas_le_precedent_de_son_magasin_est_signale_par_la_base(): void
    {
        [$premier] = $this->deuxSocietes();
        $this->ticketEmis($premier);
        $this->ticketEmis($premier);
        $this->assertSame([], $this->controlesDeLaBase()->chaines()->problemes());
        $dernier = DB::table('enregistrements_fiscaux')->where('magasin_id', $premier->id)->orderByDesc('sequence')->firstOrFail(['id', 'chaine']);
        $this->sansSesDeclencheurs('enregistrements_fiscaux', fn () => DB::table('enregistrements_fiscaux')->where('id', $dernier->id)->update(['signature_precedente' => 'une signature qui n\'est pas celle du maillon précédent']));

        $problemes = $this->problemesDe($this->controlesDeLaBase()->chaines()->problemes());

        $this->assertSame([['SQL', 'enregistrements_fiscaux', (string) $dernier->id, 'aucun maillon précédent de ce magasin']], $problemes);
    }

    public function test_un_enregistrement_fiscal_qui_designe_un_document_d_une_autre_societe_est_signale_par_la_base(): void
    {
        [$premier, $second] = $this->deuxSocietes();
        $ticket = $this->ticketEmis($premier);
        $autre = $this->ticketEmis($second);
        $this->assertSame([], $this->controlesDeLaBase()->referencesPolymorphes()->problemes());
        $enregistrement = (int) DB::table('enregistrements_fiscaux')->where('document_type', $ticket->getMorphClass())->where('document_id', $ticket->id)->value('id');
        $this->sansSesDeclencheurs('enregistrements_fiscaux', fn () => DB::table('enregistrements_fiscaux')->where('id', $enregistrement)->update(['document_id' => $autre->id]));

        $problemes = $this->problemesDe($this->controlesDeLaBase()->referencesPolymorphes()->problemes());

        $this->assertSame([['SQL', 'enregistrements_fiscaux', (string) $enregistrement, 'une ligne de la société n° '.$second->societe_id]], $problemes);
    }

    public function test_une_notification_qui_parle_d_une_autre_societe_est_signalee_par_la_base(): void
    {
        [$premier, $second] = $this->deuxSocietes();
        $proprietaire = $premier->societe->proprietaire()->firstOrFail();
        $notification = (string) Str::uuid();
        DB::table('notifications')->insert(['id' => $notification, 'type' => 'essai', 'notifiable_type' => $proprietaire->getMorphClass(), 'notifiable_id' => $proprietaire->id, 'data' => json_encode(['societe_id' => $second->societe_id, 'titre' => 'essai'], JSON_THROW_ON_ERROR), 'created_at' => now(), 'updated_at' => now()]);

        $problemes = $this->problemesDe($this->controlesDeLaBase()->referencesPolymorphes()->problemes());

        $this->assertSame([['SQL', 'notifications', $notification, 'la société n° '.$second->societe_id.' (ou un magasin d\'une autre société)']], $problemes);
    }

    public function test_des_fournisseurs_partages_par_les_magasins_d_une_societe_ne_donnent_aucun_probleme(): void
    {
        $this->deuxSocietesAvecLeursFournisseurs();

        $code = Artisan::call('app:verifier-isolation');
        $sortie = Artisan::output();

        $this->assertSame(0, $code, $sortie);
        $this->assertStringContainsString('Isolation vérifiée : aucun problème', $sortie);
    }

    public function test_une_cle_simple_d_une_table_d_un_magasin_vers_une_fiche_de_sa_societe_est_signalee(): void
    {
        DB::statement('alter table produits drop constraint produits_societe_id_fournisseur_id_foreign');
        DB::statement('alter table produits add constraint produits_fournisseur_simple foreign key (fournisseur_id) references fournisseurs (id)');

        $problemes = $this->problemesDe($this->controlesDeLaBase()->clesComposees()->problemes());

        $this->assertContains(['SQL', 'produits', 'produits_fournisseur_simple', '(fournisseur_id) vers fournisseurs (id)'], $problemes);
    }

    public function test_un_fournisseur_d_une_autre_societe_dans_un_achat_est_signale_par_la_base(): void
    {
        [$premier, , $second] = $this->deuxSocietesAvecLeursFournisseurs();
        $achat = app(TenantContext::class)->runAs($premier, function (): FactureAchat {
            $produit = Produit::factory()->create(['taux_tva' => 20]);

            return app(CreerFactureAchatAction::class)->handle(self::auteur(), Fournisseur::query()->where('nom', 'Grossiste partagé')->firstOrFail(), [['produit_id' => $produit->id, 'quantite' => 2, 'prix_unitaire_ht' => 10]], ['date_facture' => '2026-01-15']);
        });
        $deLAutre = (int) DB::table('fournisseurs')->where('societe_id', $second->societe_id)->value('id');
        $this->assertSame([], $this->controlesDeLaBase()->referencesEntreLignes()->problemes());
        DB::statement('alter table factures_achat drop constraint factures_achat_societe_id_fournisseur_id_foreign');
        $this->sansSesDeclencheurs('factures_achat', fn () => DB::table('factures_achat')->where('id', $achat->id)->update(['fournisseur_id' => $deLAutre]));

        $problemes = $this->problemesDe($this->controlesDeLaBase()->referencesEntreLignes()->problemes());

        $this->assertSame([['SQL', 'factures_achat', (string) $achat->id, 'société n° '.$second->societe_id.' (ligne de fournisseurs)']], $problemes);
    }

    public function test_un_magasin_d_ecriture_d_une_autre_societe_dans_une_fiche_de_fournisseur_est_signale_par_la_base(): void
    {
        [, , $second, $partage] = $this->deuxSocietesAvecLeursFournisseurs();
        $this->assertSame([], $this->controlesDeLaBase()->magasinsDansLeurSociete()->problemes());
        DB::statement('alter table fournisseurs drop constraint fournisseurs_societe_id_modifie_dans_magasin_id_foreign');
        DB::table('fournisseurs')->where('id', $partage->id)->update(['modifie_dans_magasin_id' => $second->id]);

        $problemes = $this->problemesDe($this->controlesDeLaBase()->magasinsDansLeurSociete()->problemes());

        $this->assertSame([['SQL', 'fournisseurs', (string) $partage->id, 'un magasin de la société n° '.$second->societe_id]], $problemes);
    }

    /**
     * La clé simple et la clé composée vers « magasins » qui désignent la
     * même colonne ne comptent qu'une fois : un produit dont la société
     * n'est pas celle de son magasin n'est signalé qu'une fois.
     */
    public function test_un_produit_dont_la_societe_n_est_pas_celle_de_son_magasin_n_est_signale_qu_une_fois(): void
    {
        [$premier, , $second] = $this->deuxSocietesAvecLeursFournisseurs();
        $produit = app(TenantContext::class)->runAs($premier, fn (): Produit => Produit::factory()->create());
        $this->assertSame([], $this->controlesDeLaBase()->magasinsDansLeurSociete()->problemes());
        DB::statement('alter table produits drop constraint produits_societe_id_magasin_id_foreign');
        DB::statement('alter table produits drop constraint if exists produits_societe_id_fournisseur_id_foreign');
        $this->sansSesDeclencheurs('produits', fn () => DB::table('produits')->where('id', $produit->id)->update(['societe_id' => $second->societe_id]));

        $problemes = $this->problemesDe($this->controlesDeLaBase()->magasinsDansLeurSociete()->problemes());

        $this->assertSame([['SQL', 'produits', (string) $produit->id, 'un magasin de la société n° '.$premier->societe_id]], $problemes);
    }

    /**
     * Un vendeur de « Premier bis », membre depuis toujours, nommé auteur
     * de la dernière écriture d'une fiche de fournisseur faite dans
     * « Premier », après la naissance de son affectation : la base le
     * signale ; la même écriture dans son magasin ne l'est pas.
     */
    public function test_un_membre_cite_comme_auteur_d_un_fournisseur_hors_du_magasin_de_son_ecriture_est_signale_par_la_base(): void
    {
        $this->travelTo(self::aParis('2026-10-09 10:00:00'));
        [$premier, $premierBis, , $partage] = $this->deuxSocietesAvecLeursFournisseurs();
        $vendeur = $this->membre($premierBis, RoleMagasin::Vendeur, null, ['name' => 'Léa']);
        $this->assertSame([], $this->controlesDeLaBase()->comptesCites()->problemes());
        $this->travelTo(self::aParis('2026-10-09 10:05:00'));

        DB::table('fournisseurs')->where('id', $partage->id)->update(['modifie_par' => $vendeur->id, 'modifie_dans_magasin_id' => $premier->id, 'updated_at' => now()]);
        $problemes = $this->problemesDe($this->controlesDeLaBase()->comptesCites()->problemes());

        $this->assertSame([['SQL', 'fournisseurs', (string) $partage->id, 'un membre du magasin n° '.$premierBis->id]], $problemes);

        DB::table('fournisseurs')->where('id', $partage->id)->update(['modifie_dans_magasin_id' => $premierBis->id]);

        $this->assertSame([], $this->problemesDe($this->controlesDeLaBase()->comptesCites()->problemes()));
    }

    /**
     * Un administrateur de tous les magasins modifie à 10 h 05 une fiche de
     * fournisseur dans « Premier » (la fiche le nomme pour sa dernière
     * écriture, faite dans « Premier », et le journal d'audit l'inscrit
     * dans « Premier ») et y saisit une facture d'achat, puis devient à
     * 10 h 10 vendeur de « Premier bis » : ces écritures, faites comme
     * administrateur dans sa portée avant son changement de rôle, ne sont
     * signalées ni sur la fiche, ni au journal d'audit, ni sur la facture
     * d'achat, et la vérification entière répond 0.
     */
    public function test_les_ecritures_d_un_administrateur_devenu_membre_d_un_autre_magasin_faites_avant_son_changement_de_role_ne_sont_pas_signalees(): void
    {
        $this->travelTo(self::aParis('2026-10-09 10:00:00'));
        [$premier, $premierBis, , $partage] = $this->deuxSocietesAvecLeursFournisseurs();
        $administrateur = $this->administrateur($premier, null, [], null, 'Administrateur passé vendeur');
        $this->travelTo(self::aParis('2026-10-09 10:05:00'));
        $achat = $this->ecrireCommeAdministrateurDans($premier, $administrateur, $partage);

        $this->assertSame([$administrateur->id, $premier->id], [(int) DB::table('fournisseurs')->where('id', $partage->id)->value('modifie_par'), (int) DB::table('fournisseurs')->where('id', $partage->id)->value('modifie_dans_magasin_id')]);
        $this->assertSame([$premier->id], array_map(intval(...), DB::table('journal_audit')->where('auteur_id', $administrateur->id)->where('action', 'fournisseur_modifie')->pluck('magasin_id')->all()));
        $this->assertSame([$administrateur->id, $premier->id], [(int) DB::table('factures_achat')->where('id', $achat->id)->value('cree_par'), (int) DB::table('factures_achat')->where('id', $achat->id)->value('magasin_id')]);
        $this->assertSame([], $this->controlesDeLaBase()->comptesCites()->problemes());

        $this->travelTo(self::aParis('2026-10-09 10:10:00'));
        app(ChangerLeRoleDeSocieteAction::class)->versMembre($this->proprietaireDe($premier), $administrateur->refresh(), RoleMagasin::Vendeur, null, $premierBis->id);

        $this->assertSame([$premierBis->id], array_map(intval(...), DB::table('affectations')->where('user_id', $administrateur->id)->whereNotNull('role')->pluck('magasin_id')->all()));
        $this->assertSame([], $this->problemesDe($this->controlesDeLaBase()->comptesCites()->problemes()));
        $this->assertSame(0, Artisan::call('app:verifier-isolation'), Artisan::output());
    }

    /**
     * Le même administrateur, devenu vendeur de « Premier bis » à 10 h 10 :
     * une écriture forgée à son nom dans « Premier » après son changement
     * de rôle est signalée, sur la fiche de fournisseur comme sur la
     * facture d'achat. Les instants se gardent à la seconde : une écriture
     * de la seconde même du changement, qui a pu le précéder, ne l'est pas
     * ; une seconde plus tard, elle l'est. Son écriture d'avant, au journal
     * d'audit, ne l'est jamais.
     */
    public function test_une_ecriture_d_un_administrateur_devenu_membre_faite_apres_son_changement_de_role_hors_de_son_magasin_est_signalee(): void
    {
        $this->travelTo(self::aParis('2026-10-09 10:00:00'));
        [$premier, $premierBis, , $partage] = $this->deuxSocietesAvecLeursFournisseurs();
        $administrateur = $this->administrateur($premier, null, [], null, 'Administrateur passé vendeur');
        $this->travelTo(self::aParis('2026-10-09 10:05:00'));
        $achat = $this->ecrireCommeAdministrateurDans($premier, $administrateur, $partage);
        $this->travelTo(self::aParis('2026-10-09 10:10:00'));
        app(ChangerLeRoleDeSocieteAction::class)->versMembre($this->proprietaireDe($premier), $administrateur->refresh(), RoleMagasin::Vendeur, null, $premierBis->id);
        $signale = static fn (string $table, int $id): array => ['SQL', $table, (string) $id, 'un membre du magasin n° '.$premierBis->id];

        DB::table('fournisseurs')->where('id', $partage->id)->update(['telephone' => '0600000000', 'updated_at' => now()]);
        $this->assertSame([], $this->problemesDe($this->controlesDeLaBase()->comptesCites()->problemes()));

        $this->travelTo(self::aParis('2026-10-09 10:10:01'));
        DB::table('fournisseurs')->where('id', $partage->id)->update(['telephone' => '0700000000', 'updated_at' => now()]);
        $this->assertSame([$signale('fournisseurs', $partage->id)], $this->problemesDe($this->controlesDeLaBase()->comptesCites()->problemes()));

        $this->travelTo(self::aParis('2026-10-09 10:15:00'));
        $this->sansSesDeclencheurs('factures_achat', fn () => DB::table('factures_achat')->where('id', $achat->id)->update(['created_at' => now()]));
        $problemes = $this->problemesDe($this->controlesDeLaBase()->comptesCites()->problemes());
        sort($problemes);
        $attendus = [$signale('factures_achat', $achat->id), $signale('fournisseurs', $partage->id)];
        sort($attendus);
        $this->assertSame($attendus, $problemes);
    }

    /**
     * Un vendeur de « Premier bis », membre depuis toujours, nommé auteur
     * d'une facture d'achat de « Premier » saisie après la naissance de son
     * affectation : la base le signale, comme pour une fiche de
     * fournisseur.
     */
    public function test_un_membre_cite_comme_auteur_d_une_ligne_d_un_autre_magasin_est_signale_par_la_base(): void
    {
        $this->travelTo(self::aParis('2026-10-09 10:00:00'));
        [$premier, $premierBis, , $partage] = $this->deuxSocietesAvecLeursFournisseurs();
        $vendeur = $this->membre($premierBis, RoleMagasin::Vendeur, null, ['name' => 'Léa']);
        $administrateur = $this->administrateur($premier, null, [], null, 'Administrateur');
        $this->travelTo(self::aParis('2026-10-09 10:05:00'));
        $achat = $this->ecrireCommeAdministrateurDans($premier, $administrateur, $partage);
        $this->assertSame([], $this->problemesDe($this->controlesDeLaBase()->comptesCites()->problemes()));

        $this->sansSesDeclencheurs('factures_achat', fn () => DB::table('factures_achat')->where('id', $achat->id)->update(['cree_par' => $vendeur->id]));

        $this->assertSame([['SQL', 'factures_achat', (string) $achat->id, 'un membre du magasin n° '.$premierBis->id]], $this->problemesDe($this->controlesDeLaBase()->comptesCites()->problemes()));
    }

    /**
     * Une fiche de fournisseur écrite dans l'espace de la société (magasin
     * d'écriture nul) par son propriétaire, archivée et restaurée, ne pose
     * aucun problème : ni le contrôle des fiches écrites hors d'un magasin,
     * ni ceux des comptes cités, des magasins de la société ou des clés
     * composées (une clé composée à magasin nul n'est pas contrôlée), ni la
     * commande entière.
     */
    public function test_des_fournisseurs_ecrits_dans_l_espace_de_la_societe_ne_donnent_aucun_probleme(): void
    {
        [, , , $partage] = $this->deuxSocietesAvecLeursFournisseurs();
        $this->archiverLeFournisseurDeLaSociete($partage);
        $this->restaurerLeFournisseurDeLaSociete($partage);
        $this->assertNull(DB::table('fournisseurs')->where('id', $partage->id)->value('modifie_dans_magasin_id'));

        $controles = $this->controlesDeLaBase();

        $this->assertSame([], $controles->fichesEcritesHorsDUnMagasin()->problemes());
        $this->assertSame([], $controles->comptesCites()->problemes());
        $this->assertSame([], $controles->magasinsDansLeurSociete()->problemes());
        $this->assertSame([], $controles->clesComposees()->problemes());
        $this->assertSame(0, Artisan::call('app:verifier-isolation'), Artisan::output());
    }

    /**
     * Une fiche écrite hors d'un magasin sans l'action de l'espace de la
     * société est signalée par la base, une fois par colonne fautive : au
     * nom d'un membre ou d'un administrateur non coché, que la base
     * refuserait (voir GardesDesCabinets::FOURNISSEURS_HORS_D_UN_MAGASIN),
     * l'écriture n'a pu se faire qu'en levant ses déclencheurs et n'a
     * aucune entrée à son nom au journal d'audit de la société ; au nom
     * d'un compte d'une autre société ou d'aucun compte, elle l'est pour ce
     * compte.
     */
    public function test_une_fiche_de_fournisseur_ecrite_hors_d_un_magasin_par_un_compte_qui_ne_les_gere_pas_est_signalee_par_la_base(): void
    {
        $this->travelTo(self::aParis('2026-10-09 10:00:00'));
        [$premier, , $second, $partage] = $this->deuxSocietesAvecLeursFournisseurs();
        $membre = $this->membre($premier, RoleMagasin::Responsable, null, ['name' => 'Léa']);
        $administrateur = $this->administrateur($premier);
        $etranger = $this->proprietaireDe($second);
        $this->assertSame([], $this->fichesHorsDUnMagasin());

        foreach ([
            [$membre->id, self::SANS_ENTREE],
            [$administrateur->id, self::SANS_ENTREE],
            [$etranger->id, 'un compte d\'une autre société'],
            [null, 'aucun compte'],
        ] as [$compte, $trouve]) {
            $this->sansSesDeclencheurs('fournisseurs', fn () => DB::table('fournisseurs')->where('id', $partage->id)->update(['modifie_par' => $compte, 'modifie_dans_magasin_id' => null]));

            $this->assertSame([['SQL', 'fournisseurs', (string) $partage->id, $trouve]], $this->fichesHorsDUnMagasin());
        }
    }

    /**
     * Un auteur permis au moment de son écriture hors d'un magasin le
     * reste : l'administrateur coché « Gérer les fournisseurs de la
     * société » crée, modifie et archive depuis l'espace de la société,
     * chaque écriture avec son entrée au journal d'audit ; décoché, puis
     * devenu vendeur d'un magasin, puis suspendu, puis retiré, il ne fait
     * signaler aucune de ses écritures, la garde de la base ayant contrôlé
     * son droit au moment de chacune. Ce qui ne change jamais se contrôle
     * chaque nuit : la même fiche au nom d'un compte d'une autre société,
     * d'un compte d'un cabinet d'expertise comptable, d'un expert-comptable
     * de la société ou d'aucun compte est signalée ; rendue à
     * l'administrateur, elle ne l'est plus ; une fiche d'un cabinet, qui
     * n'en a aucune, au nom d'un compte du cabinet, l'est pour chacun de
     * ses deux auteurs.
     */
    public function test_un_auteur_permis_au_moment_de_l_ecriture_le_reste_et_un_compte_hors_de_la_societe_un_cabinet_ou_un_expert_comptable_est_signale(): void
    {
        $this->travelTo(self::aParis('2026-10-09 10:00:00'));
        [$premier, , $second, $partage] = $this->deuxSocietesAvecLeursFournisseurs();
        $societe = $premier->societe;
        $proprietaire = $this->proprietaireDe($premier);
        $administrateur = $this->administrateur($premier, null, [AutorisationsSociete::FOURNISSEURS_GERER], null, 'Administrateur coché');
        $espace = app(GererLesFournisseursDeLaSocieteAction::class);

        $creee = $espace->creer($administrateur, $societe, ['nom' => 'Grossiste de l\'administrateur', 'pays' => 'FR']);
        $espace->modifier($administrateur, $societe, $partage, $this->ficheLueDansLaSociete($partage), ['telephone' => '0500000000']);
        $espace->archiver($administrateur, $societe, $creee);
        $this->assertSame([[false, $administrateur->id, null], [true, $administrateur->id, null]], [$this->archivageDe($partage), $this->archivageDe($creee)]);
        $this->assertSame([], $this->fichesHorsDUnMagasin());

        app(ModifierAdministrateurAction::class)->modifier($proprietaire, $administrateur, null, PermissionRegistry::modeleDeLAdministrateur(TypeDActivite::Commerce), []);
        $this->assertFalse(DB::table('autorisations_societe')->where('user_id', $administrateur->id)->exists());
        $this->assertSame([], $this->fichesHorsDUnMagasin());

        app(ChangerLeRoleDeSocieteAction::class)->versMembre($proprietaire, $administrateur->refresh(), RoleMagasin::Vendeur, null, $premier->id);
        $this->assertSame([], $this->fichesHorsDUnMagasin());

        app(ChangerStatutCompteAction::class)->suspendre($proprietaire, $administrateur->refresh());
        $this->assertSame([], $this->fichesHorsDUnMagasin());

        app(ChangerStatutCompteAction::class)->retirer($proprietaire, $administrateur->refresh());
        $this->assertSame(StatutCompte::Retire, $administrateur->refresh()->statut);
        $this->assertSame([], $this->fichesHorsDUnMagasin());

        $cabinet = $this->ouvrirUnCabinet(SocieteFactory::sirenFictif());
        $collaborateur = $this->collaborateur($cabinet, 'Paul Lefevre');
        $expert = $this->expertComptable($premier, 'Marc Petit');

        foreach ([
            [$this->proprietaireDe($second)->id, 'un compte d\'une autre société'],
            [$collaborateur->id, 'un compte d\'une autre société'],
            [$expert->id, 'un expert-comptable de la société'],
            [null, 'aucun compte'],
        ] as [$compte, $trouve]) {
            $this->sansSesDeclencheurs('fournisseurs', fn () => DB::table('fournisseurs')->where('id', $partage->id)->update(['modifie_par' => $compte]));

            $this->assertSame([['SQL', 'fournisseurs', (string) $partage->id, $trouve]], $this->fichesHorsDUnMagasin());
        }

        $this->sansSesDeclencheurs('fournisseurs', fn () => DB::table('fournisseurs')->where('id', $partage->id)->update(['modifie_par' => $administrateur->id]));
        $this->assertSame([], $this->fichesHorsDUnMagasin());

        $this->sansSesDeclencheurs('fournisseurs', fn () => DB::table('fournisseurs')->insert([
            'societe_id' => $cabinet->id,
            'nom' => 'Fournisseur du cabinet',
            'pays' => 'FR',
            'cree_par' => $collaborateur->id,
            'modifie_par' => $collaborateur->id,
            'created_at' => now(),
            'updated_at' => now(),
        ]));
        $duCabinet = (string) DB::table('fournisseurs')->where('societe_id', $cabinet->id)->value('id');

        $this->assertSame([
            ['SQL', 'fournisseurs', $duCabinet, 'un compte d\'un cabinet d\'expertise comptable'],
            ['SQL', 'fournisseurs', $duCabinet, 'un compte d\'un cabinet d\'expertise comptable'],
        ], $this->fichesHorsDUnMagasin());
    }

    /**
     * Même au nom du propriétaire, que la base accepte hors d'un magasin,
     * une écriture de la fiche faite sans l'action de l'espace de la
     * société n'a pas d'entrée à son nom au journal d'audit de la société
     * et se signale : ni l'entrée de sa modification dans un magasin
     * (chaîne de ce magasin), ni celle d'un autre compte (l'administrateur
     * coché) ne comptent ; sa propre modification depuis l'espace de la
     * société, avec son entrée, ne se signale pas. Une création hors d'un
     * magasin sans son entrée se signale pour cree_par, sous la règle du
     * journal des fiches.
     */
    public function test_une_ecriture_hors_d_un_magasin_sans_son_entree_au_journal_d_audit_est_signalee_meme_au_nom_du_proprietaire(): void
    {
        $this->travelTo(self::aParis('2026-10-09 10:00:00'));
        [$premier, , , $partage] = $this->deuxSocietesAvecLeursFournisseurs();
        $societe = $premier->societe;
        $proprietaire = $this->proprietaireDe($premier);
        $administrateur = $this->administrateur($premier, null, [AutorisationsSociete::FOURNISSEURS_GERER]);
        $espace = app(GererLesFournisseursDeLaSocieteAction::class);
        $sansEntree = [['SQL', 'fournisseurs', (string) $partage->id, self::SANS_ENTREE]];
        $this->assertSame($proprietaire->id, $this->archivageDe($partage)[1]);

        $this->assertSame(1, DB::table('fournisseurs')->where('id', $partage->id)->update(['modifie_dans_magasin_id' => null]));
        $this->assertSame($sansEntree, $this->fichesHorsDUnMagasin());

        $this->travelTo(self::aParis('2026-10-09 11:00:00'));
        $espace->modifier($administrateur, $societe, $partage, $this->ficheLueDansLaSociete($partage), ['telephone' => '0500000000']);
        $this->assertSame([], $this->fichesHorsDUnMagasin());

        $this->assertSame(1, DB::table('fournisseurs')->where('id', $partage->id)->update(['modifie_par' => $proprietaire->id]));
        $this->assertSame($sansEntree, $this->fichesHorsDUnMagasin());

        $this->travelTo(self::aParis('2026-10-09 12:00:00'));
        $espace->modifier($proprietaire, $societe, $partage, $this->ficheLueDansLaSociete($partage), ['telephone' => '0600000000']);
        $this->assertSame([[false, $proprietaire->id, null]], [$this->archivageDe($partage)]);
        $this->assertSame([], $this->fichesHorsDUnMagasin());

        $this->sansSesDeclencheurs('fournisseurs', fn () => DB::table('fournisseurs')->where('id', $partage->id)->update(['cree_par' => $proprietaire->id, 'cree_dans_magasin_id' => null]));

        $this->assertSame(
            [['fournisseurs', (string) $partage->id, 'cree_par', self::SANS_ENTREE, ReglesDIsolation::REGLE_JOURNAL_DES_FICHES]],
            array_map(static fn (ProblemeDIsolation $probleme): array => [$probleme->table, $probleme->identifiant, $probleme->colonne, $probleme->trouve, $probleme->regle], $this->controlesDeLaBase()->fichesEcritesHorsDUnMagasin()->problemes()),
        );
    }

    /**
     * Le journal d'audit s'efface par le début de chaque chaîne, à
     * l'expiration de ses entrées (voir PurgerJournalAudit) : une écriture
     * hors d'un magasin qui n'est pas postérieure à la plus ancienne entrée
     * que garde la chaîne de la société a pu perdre la sienne, et ne se
     * signale pas, jusqu'à la seconde de cette entrée comprise ; une
     * écriture postérieure, même d'une seconde, sans son entrée, se
     * signale.
     */
    public function test_une_ecriture_dont_l_entree_a_pu_expirer_n_est_pas_signalee_et_une_ecriture_posterieure_l_est(): void
    {
        $this->travelTo(self::aParis('2026-10-09 10:00:00'));
        $magasin = $this->ouvrirUneSociete(['nom' => 'Premier']);
        app(TenantContext::class)->clear();
        $societe = $magasin->societe;
        $proprietaire = $this->proprietaireDe($magasin);
        $espace = app(GererLesFournisseursDeLaSocieteAction::class);
        $ancienne = $espace->creer($proprietaire, $societe, ['nom' => 'Grossiste ancien', 'pays' => 'FR']);
        $categorie = ActionAuditee::FournisseurCree->categorie()->value;
        $entreeDeLAncienne = fn (): Builder => DB::table('journal_audit')->where('societe_id', $societe->id)->whereNull('magasin_id')->where('action', ActionAuditee::FournisseurCree->value)->where('cible_id', $ancienne->id);
        $sequence = $entreeDeLAncienne()->value('sequence');
        $this->assertNotNull($sequence);
        $this->travelTo(self::aParis('2026-10-09 11:00:00'));
        $espace->creer($proprietaire, $societe, ['nom' => 'Grossiste récent', 'pays' => 'FR']);
        $this->sansSesDeclencheurs('journal_audit', fn () => DB::table('journal_audit')->where('societe_id', $societe->id)->whereNull('magasin_id')->where('categorie', $categorie)->where('sequence', '<=', $sequence)->update(['expire_le' => self::enUtc('2020-01-01 00:00:00')]));

        $this->artisan('app:purger-journal-audit')->assertSuccessful();

        $this->assertFalse($entreeDeLAncienne()->exists());
        $this->assertSame([], $this->fichesHorsDUnMagasin());

        $this->sansSesDeclencheurs('fournisseurs', fn () => DB::table('fournisseurs')->where('id', $ancienne->id)->update(['updated_at' => self::aParis('2026-10-09 11:00:00')]));
        $this->assertSame([], $this->fichesHorsDUnMagasin());

        $this->sansSesDeclencheurs('fournisseurs', fn () => DB::table('fournisseurs')->where('id', $ancienne->id)->update(['updated_at' => self::aParis('2026-10-09 11:00:01')]));
        $this->assertSame([['SQL', 'fournisseurs', (string) $ancienne->id, self::SANS_ENTREE]], $this->fichesHorsDUnMagasin());
    }

    /**
     * Un archivage ou une restauration sans les événements de la fiche
     * (deleteQuietly(), restoreQuietly(), que la fiche ne refuse pas
     * d'elle-même), dans un magasin, sur une fiche écrite en dernier dans
     * l'espace de la société par le propriétaire : la base l'accepte, sa
     * mise à jour n'écrivant que ses dates, au nom du dernier auteur et
     * sans magasin, mais sa nouvelle date n'a aucune entrée au journal
     * d'audit, et la vérification de chaque nuit la signale ; l'archivage et
     * la restauration de l'espace de la société n'en font signaler aucune.
     */
    public function test_un_archivage_ou_une_restauration_sans_les_evenements_de_la_fiche_est_signale(): void
    {
        $this->travelTo(self::aParis('2026-10-09 10:00:00'));
        $magasin = $this->ouvrirUneSociete(['nom' => 'Premier']);
        app(TenantContext::class)->clear();
        $proprietaire = $this->proprietaireDe($magasin);
        $fiche = app(GererLesFournisseursDeLaSocieteAction::class)->creer($proprietaire, $magasin->societe, ['nom' => 'Grossiste de la société', 'pays' => 'FR']);
        $sansEntree = [['SQL', 'fournisseurs', (string) $fiche->id, self::SANS_ENTREE]];
        $this->assertSame([], $this->fichesHorsDUnMagasin());

        $this->travelTo(self::aParis('2026-10-09 10:05:00'));
        app(TenantContext::class)->runAs($magasin, fn (): ?bool => Fournisseur::query()->findOrFail($fiche->id)->deleteQuietly());
        $this->assertSame([true, $proprietaire->id, null], $this->archivageDe($fiche));
        $this->assertSame($sansEntree, $this->fichesHorsDUnMagasin());

        $this->travelTo(self::aParis('2026-10-09 10:10:00'));
        $this->restaurerLeFournisseurDeLaSociete($fiche);
        $this->assertSame([], $this->fichesHorsDUnMagasin());

        $this->travelTo(self::aParis('2026-10-09 10:15:00'));
        $this->archiverLeFournisseurDeLaSociete($fiche);
        $this->assertSame([true, $proprietaire->id, null], $this->archivageDe($fiche));
        $this->assertSame([], $this->fichesHorsDUnMagasin());

        $this->travelTo(self::aParis('2026-10-09 10:20:00'));
        app(TenantContext::class)->runAs($magasin, fn (): bool => Fournisseur::withTrashed()->findOrFail($fiche->id)->restoreQuietly());
        $this->assertSame([false, $proprietaire->id, null], $this->archivageDe($fiche));
        $this->assertSame($sansEntree, $this->fichesHorsDUnMagasin());
    }

    public function test_un_compte_qui_verrait_les_fournisseurs_d_une_autre_societe_est_une_fuite_signalee(): void
    {
        [$premier, , $second] = $this->deuxSocietesAvecLeursFournisseurs();
        $contexteFautif = new class($second) extends TenantContext
        {
            public function __construct(private readonly Magasin $autre) {}

            public function runAs(Magasin $magasin, Closure $callback): mixed
            {
                return parent::runAs($this->autre, $callback);
            }
        };

        app()->instance(TenantContext::class, $contexteFautif);

        $rapport = new RapportDIsolation([(new ControlesDeLApplication(DB::connection(), $contexteFautif))->vueDeChaqueCompte()]);
        $fuites = array_filter($rapport->problemes(), fn (ProblemeDIsolation $probleme): bool => $probleme->table === 'fournisseurs' && str_starts_with($probleme->identifiant, 'compte n° '.$premier->societe->proprietaire()->firstOrFail()->id.', magasin n° '.$premier->id));

        $this->assertNotSame([], $fuites);
        $this->assertSame('Laravel et SQL', array_values($fuites)[0]->couche);
        $this->assertStringContainsString('désaccord entre Laravel et la base', array_values($fuites)[0]->trouve);
        $this->assertFalse($rapport->estJuste());
    }

    public function test_les_fournisseurs_d_une_societe_se_lisent_dans_chacun_de_ses_magasins_sans_probleme(): void
    {
        $this->deuxSocietesAvecLeursFournisseurs();

        $rapport = new RapportDIsolation([(new ControlesDeLApplication(DB::connection(), app(TenantContext::class)))->vueDeChaqueCompte()]);

        $this->assertSame([], $this->problemesDe($rapport->problemes()), 'Chaque magasin lit les fournisseurs de sa société, archivés exclus, comme la base les donne.');
        $this->assertTrue($rapport->estJuste());
    }

    public function test_une_cle_simple_d_une_fiche_de_societe_vers_le_magasin_de_son_ecriture_est_signalee(): void
    {
        DB::statement('alter table fournisseurs drop constraint fournisseurs_societe_id_modifie_dans_magasin_id_foreign');
        DB::statement('alter table fournisseurs add constraint fournisseurs_magasin_simple foreign key (modifie_dans_magasin_id) references magasins (id)');

        $problemes = $this->problemesDe($this->controlesDeLaBase()->clesComposees()->problemes());

        $this->assertContains(['SQL', 'fournisseurs', 'fournisseurs_magasin_simple', '(modifie_dans_magasin_id) vers magasins (id)'], $problemes);
    }

    /**
     * Une référence composée déclarée (voir
     * ReglesDIsolation::REFERENCES_COMPOSEES) dont la migration aurait
     * oublié la clé est signalée par la base, une seule fois, avec la clé
     * attendue et la règle de sa famille : vers un fournisseur depuis une
     * table d'un magasin, vers un magasin depuis une fiche de la société,
     * entre deux tables d'un magasin, vers un compte, et vers le lien d'un
     * client confié, que son cabinet porte. Avec toutes ses clés, le schéma
     * ne donne aucun problème.
     */
    public function test_une_reference_composee_declaree_privee_de_sa_cle_est_signalee_par_la_base(): void
    {
        $this->assertSame([], $this->controlesDeLaBase()->clesComposees()->problemes());

        foreach ([
            ['factures_achat', 'factures_achat_societe_id_fournisseur_id_foreign'],
            ['fournisseurs', 'fournisseurs_societe_id_modifie_dans_magasin_id_foreign'],
            ['lignes_facture', 'lignes_facture_magasin_id_facture_id_foreign'],
            ['preferences_tableau_de_bord', 'preferences_tableau_de_bord_societe_id_user_id_foreign'],
            ['clients_confies', 'clients_confies_societe_id_lien_id_foreign'],
        ] as [$table, $cle]) {
            DB::statement("alter table {$table} drop constraint {$cle}");
        }

        $problemes = array_map(static fn (ProblemeDIsolation $probleme): array => [$probleme->couche, $probleme->table, $probleme->identifiant, $probleme->colonne, $probleme->attendu, $probleme->trouve, $probleme->regle], $this->controlesDeLaBase()->clesComposees()->problemes());
        sort($problemes);

        $this->assertSame([
            ['SQL', 'clients_confies', '—', 'societe_id, lien_id', '(societe_id, lien_id) vers liens_cabinet (cabinet_id, id)', 'aucune clé étrangère', ReglesDIsolation::REGLE_CLES_DE_SOCIETE],
            ['SQL', 'factures_achat', '—', 'societe_id, fournisseur_id', '(societe_id, fournisseur_id) vers fournisseurs (societe_id, id)', 'aucune clé étrangère', ReglesDIsolation::REGLE_CLES_DE_SOCIETE],
            ['SQL', 'fournisseurs', '—', 'societe_id, modifie_dans_magasin_id', '(societe_id, modifie_dans_magasin_id) vers magasins (societe_id, id)', 'aucune clé étrangère', ReglesDIsolation::REGLE_CLES_DE_SOCIETE],
            ['SQL', 'lignes_facture', '—', 'magasin_id, facture_id', '(magasin_id, facture_id) vers factures (magasin_id, id)', 'aucune clé étrangère', ReglesDIsolation::REGLE_CLES_COMPOSEES],
            ['SQL', 'preferences_tableau_de_bord', '—', 'societe_id, user_id', '(societe_id, user_id) vers users (societe_id, id)', 'aucune clé étrangère', ReglesDIsolation::REGLE_CLES_DE_SOCIETE],
        ], $problemes);
    }

    /**
     * Une clé en trop sur la colonne d'une référence composée déclarée,
     * posée à côté de sa clé composée (une clé simple entre deux tables
     * d'un magasin, d'une fiche de la société vers le magasin de son
     * écriture, vers un compte), est signalée par la base, par son nom,
     * une seule fois, avec la règle de sa famille : la clé composée ne la
     * rend pas juste. La clé simple magasin_id vers magasins (id) d'un
     * produit, à côté de sa clé composée (societe_id, magasin_id), n'est
     * pas en trop.
     */
    public function test_une_cle_en_trop_a_cote_de_la_cle_composee_d_une_reference_declaree_est_signalee_par_la_base(): void
    {
        $noms = array_column((new SchemaDeLaBase(DB::connection()))->clesEtrangeres(), 'nom');
        $this->assertContains('produits_magasin_id_foreign', $noms);
        $this->assertContains('produits_societe_id_magasin_id_foreign', $noms);
        $this->assertSame([], $this->controlesDeLaBase()->clesComposees()->problemes());

        DB::statement('alter table lignes_facture add constraint lignes_facture_facture_en_trop foreign key (facture_id) references factures (id)');
        DB::statement('alter table fournisseurs add constraint fournisseurs_magasin_en_trop foreign key (modifie_dans_magasin_id) references magasins (id)');
        DB::statement('alter table preferences_tableau_de_bord add constraint preferences_tableau_de_bord_compte_en_trop foreign key (user_id) references users (id)');

        $problemes = array_map(static fn (ProblemeDIsolation $probleme): array => [$probleme->couche, $probleme->table, $probleme->identifiant, $probleme->colonne, $probleme->attendu, $probleme->trouve, $probleme->regle], $this->controlesDeLaBase()->clesComposees()->problemes());
        sort($problemes);

        $this->assertSame([
            ['SQL', 'fournisseurs', 'fournisseurs_magasin_en_trop', 'modifie_dans_magasin_id', '(societe_id, modifie_dans_magasin_id) vers magasins (societe_id, id)', '(modifie_dans_magasin_id) vers magasins (id)', ReglesDIsolation::REGLE_CLES_DE_SOCIETE],
            ['SQL', 'lignes_facture', 'lignes_facture_facture_en_trop', 'facture_id', '(magasin_id, facture_id) vers factures (magasin_id, id)', '(facture_id) vers factures (id)', ReglesDIsolation::REGLE_CLES_COMPOSEES],
            ['SQL', 'preferences_tableau_de_bord', 'preferences_tableau_de_bord_compte_en_trop', 'user_id', '(societe_id, user_id) vers users (societe_id, id)', '(user_id) vers users (id)', ReglesDIsolation::REGLE_CLES_DE_SOCIETE],
        ], $problemes);
    }

    /**
     * Une référence composée déclarée dont la colonne manque au schéma (sa
     * clé et son unicité partent avec elle) est signalée par la base, une
     * seule fois ; aucun contrôle ligne à ligne ne la lit, et aucun ne
     * s'arrête : la vérification entière, celle de chaque nuit, va jusqu'au
     * bout sur deux sociétés justes, sort avec le code 1 et ne trouve que ce
     * problème.
     */
    public function test_une_reference_composee_declaree_dont_la_colonne_manque_au_schema_est_signalee_sans_arreter_la_verification(): void
    {
        $this->deuxSocietes();
        DB::statement('alter table preferences_tableau_de_bord drop column user_id');

        $code = Artisan::call('app:verifier-isolation');
        $sortie = Artisan::output();
        $problemes = array_map(static fn (ProblemeDIsolation $probleme): array => [$probleme->couche, $probleme->controle, $probleme->table, $probleme->identifiant, $probleme->colonne, $probleme->attendu, $probleme->trouve, $probleme->regle], app(VerificationDeLIsolation::class)->verifier()->problemes());

        $this->assertSame(1, $code, $sortie);
        $this->assertStringContainsString('Isolation : 1 problème(s).', $sortie);
        $this->assertSame([
            ['SQL', 'Clés composées', 'preferences_tableau_de_bord', '—', 'societe_id, user_id', '(societe_id, user_id) vers users (societe_id, id)', 'une colonne absente du schéma', ReglesDIsolation::REGLE_CLES_DE_SOCIETE],
        ], $problemes);
    }

    /**
     * La liste des références composées ne vieillit jamais : elle est
     * exactement celle des clés composées du schéma depuis une table qui
     * porte societe_id ou magasin_id (une colonne de portée de la ligne et
     * une colonne vers l'id de la table visée), chacune avec sa table
     * visée, sa colonne de portée et la colonne de portée qu'elle vise ; et
     * aucune autre clé d'une telle table ne vise un magasin ou un
     * fournisseur, hors la colonne magasin_id d'une ligne, qui se contrôle
     * toujours (voir ControlesDeLaBase::magasinsDansLeurSociete()).
     */
    public function test_la_liste_des_references_composees_est_exactement_celle_des_cles_composees_du_schema(): void
    {
        $schema = new SchemaDeLaBase(DB::connection());
        $composees = [];
        $autres = [];

        foreach ($schema->clesEtrangeres() as $cle) {
            $table = $cle['table'];

            if (! $schema->aLaColonne($table, 'societe_id') && ! $schema->aLaColonne($table, 'magasin_id')) {
                continue;
            }

            $associees = array_combine($cle['colonnes'], $cle['colonnes_visees']);
            $colonne = array_search('id', $associees, true);
            $portee = array_values(array_diff(array_keys($associees), [$colonne]))[0] ?? null;

            if (count($associees) === 2 && is_string($colonne) && in_array($portee, ['societe_id', 'magasin_id'], true)) {
                $composees["{$table}.{$colonne}"] = ['visee' => $cle['visee'], 'portee' => $portee, 'portee_visee' => $associees[$portee]];
            } elseif (in_array($cle['visee'], ['magasins', 'fournisseurs'], true) && $cle['colonnes'] !== ['magasin_id']) {
                $autres[] = $cle['nom'];
            }
        }

        $declarees = ReglesDIsolation::REFERENCES_COMPOSEES;
        ksort($declarees);
        ksort($composees);

        $this->assertSame($declarees, $composees);
        $this->assertSame([], $autres);
    }

    /**
     * Une ligne de ticket privée de sa clé composée (magasin_id,
     * facture_id), qui vise le ticket d'un magasin d'une autre société, est
     * signalée par la base, une seule fois, avec le texte qu'aurait donné
     * sa clé : la liste des références composées couvre aussi les
     * références entre deux tables d'un magasin.
     */
    public function test_une_ligne_d_un_magasin_privee_de_sa_cle_composee_qui_vise_le_ticket_d_une_autre_societe_est_signalee_par_la_base(): void
    {
        [$premier, $second] = $this->deuxSocietes();
        $ticket = $this->ticketEmis($premier);
        $autre = $this->ticketEmis($second);
        $ligne = (int) DB::table('lignes_facture')->where('facture_id', $ticket->id)->value('id');
        $this->assertSame([], $this->controlesDeLaBase()->referencesEntreLignes()->problemes());
        DB::statement('alter table lignes_facture drop constraint lignes_facture_magasin_id_facture_id_foreign');
        $this->sansSesDeclencheurs('lignes_facture', fn () => DB::table('lignes_facture')->where('id', $ligne)->update(['facture_id' => $autre->id]));

        $problemes = $this->problemesDe($this->controlesDeLaBase()->referencesEntreLignes()->problemes());

        $this->assertSame([['SQL', 'lignes_facture', (string) $ligne, 'société n° '.$second->societe_id.', magasin n° '.$second->id.' (ligne de factures)']], $problemes);
    }

    /**
     * Une ligne de ticket privée de sa clé composée (magasin_id,
     * facture_id), qui vise le ticket d'un autre magasin de sa propre
     * société, est signalée par la base, une seule fois, comme une ligne
     * d'un autre magasin : la même société ne suffit pas, chaque magasin
     * est strictement isolé.
     */
    public function test_une_ligne_d_un_magasin_privee_de_sa_cle_composee_qui_vise_le_ticket_d_un_autre_magasin_de_sa_societe_est_signalee_par_la_base(): void
    {
        $premier = $this->ouvrirUneSociete(['nom' => 'Premier']);
        $premierBis = $this->ouvrirUnAutreMagasin($premier, ['nom' => 'Premier bis']);
        app(TenantContext::class)->clear();
        $ticket = $this->ticketEmis($premier);
        $autre = $this->ticketEmis($premierBis);
        $ligne = (int) DB::table('lignes_facture')->where('facture_id', $ticket->id)->value('id');
        $this->assertSame([], $this->controlesDeLaBase()->referencesEntreLignes()->problemes());
        DB::statement('alter table lignes_facture drop constraint lignes_facture_magasin_id_facture_id_foreign');
        $this->sansSesDeclencheurs('lignes_facture', fn () => DB::table('lignes_facture')->where('id', $ligne)->update(['facture_id' => $autre->id]));

        $problemes = array_map(static fn (ProblemeDIsolation $probleme): array => [$probleme->couche, $probleme->table, $probleme->identifiant, $probleme->colonne, $probleme->attendu, $probleme->trouve, $probleme->regle], $this->controlesDeLaBase()->referencesEntreLignes()->problemes());

        $this->assertSame([
            ['SQL', 'lignes_facture', (string) $ligne, 'magasin_id, facture_id', 'société n° '.$premier->societe_id.', magasin n° '.$premier->id, 'société n° '.$premier->societe_id.', magasin n° '.$premierBis->id.' (ligne de factures)', ReglesDIsolation::REGLE_MAGASINS],
        ], $problemes);
    }

    /**
     * Privé de sa clé composée, un client confié dont le lien est réécrit
     * vers le lien d'un autre cabinet est signalé par la base, une seule
     * fois : son lien se vise par son cabinet (cabinet_id), qui n'est plus
     * la société de sa ligne. Les écritures des cabinets attendent la fin de
     * la transaction pour leurs contrôles différés, rendus immédiats avant
     * de toucher au schéma.
     */
    public function test_un_client_confie_prive_de_sa_cle_composee_qui_vise_le_lien_d_un_autre_cabinet_est_signale_par_la_base(): void
    {
        [$premier, $second] = $this->deuxSocietes();
        $collaborateur = $this->collaborateurDuCabinetLie($premier, null, 'Paul Lefèvre');
        $autreCollaborateur = $this->collaborateurDuCabinetLie($second, null, 'Jeanne Moreau');
        $confie = (int) DB::table('clients_confies')->where('user_id', $collaborateur->id)->value('id');
        $lienDeLAutreCabinet = (int) DB::table('clients_confies')->where('user_id', $autreCollaborateur->id)->value('lien_id');
        $this->assertNotSame($collaborateur->societe_id, $autreCollaborateur->societe_id);
        $this->assertSame([], $this->controlesDeLaBase()->referencesEntreLignes()->problemes());
        DB::statement('SET CONSTRAINTS ALL IMMEDIATE');
        DB::statement('alter table clients_confies drop constraint clients_confies_societe_id_lien_id_foreign');
        $this->sansSesDeclencheurs('clients_confies', fn () => DB::table('clients_confies')->where('id', $confie)->update(['lien_id' => $lienDeLAutreCabinet]));

        $problemes = array_map(static fn (ProblemeDIsolation $probleme): array => [$probleme->couche, $probleme->table, $probleme->identifiant, $probleme->colonne, $probleme->attendu, $probleme->trouve, $probleme->regle], $this->controlesDeLaBase()->referencesEntreLignes()->problemes());

        $this->assertSame([
            ['SQL', 'clients_confies', (string) $confie, 'societe_id, lien_id', 'société n° '.$collaborateur->societe_id, 'société n° '.$autreCollaborateur->societe_id.' (ligne de liens_cabinet)', ReglesDIsolation::REGLE_SOCIETES],
        ], $problemes);
    }

    /**
     * Une ligne d'une société privée de la clé composée qui garde son
     * magasin dans sa société, et qui vise le magasin d'une autre société,
     * n'est signalée qu'une fois, comme un magasin hors de sa société : le
     * contrôle des références entre lignes ne la signale pas une seconde
     * fois (un défaut, un signalement).
     */
    public function test_un_magasin_d_une_autre_societe_dans_une_ligne_d_une_societe_privee_de_sa_cle_n_est_signale_qu_une_fois(): void
    {
        [$premier, $second] = $this->deuxSocietes();
        DB::statement('alter table ecarts_sirene drop constraint ecarts_sirene_societe_id_magasin_id_foreign');
        $ecart = (int) DB::table('ecarts_sirene')->insertGetId(['societe_id' => $premier->societe_id, 'magasin_id' => $second->id, 'motif' => 'essai', 'negatif' => false, 'signale_le' => now()]);
        $controles = $this->controlesDeLaBase();

        $this->assertSame([['SQL', 'ecarts_sirene', (string) $ecart, 'un magasin de la société n° '.$second->societe_id]], $this->problemesDe($controles->magasinsDansLeurSociete()->problemes()));
        $this->assertSame([], $controles->referencesEntreLignes()->problemes());
    }

    /**
     * Privés de leurs clés composées, les clients confiés justes d'un
     * cabinet lié ne sont signalés ni comme références (leur lien se vise
     * par son cabinet) ni comme comptes cités. Un compte cité par une
     * référence composée privée de sa clé (la préférence du tableau de bord
     * d'un compte) qui n'est pas de la société de la ligne est signalé,
     * celui d'une autre société comme celui du cabinet lié, que la clé
     * composée refuserait aussi. Les écritures du cabinet lié attendent la
     * fin de la transaction pour leurs contrôles différés, rendus immédiats
     * avant de toucher au schéma.
     */
    public function test_sans_leurs_cles_composees_les_clients_confies_justes_ne_sont_pas_signales_et_un_compte_hors_de_la_societe_l_est(): void
    {
        [$premier, $second] = $this->deuxSocietes();
        $collaborateur = $this->collaborateurDuCabinetLie($premier, null, 'Paul Lefèvre');
        $etranger = $this->proprietaireDe($second);
        $this->assertTrue(DB::table('clients_confies')->where('user_id', $collaborateur->id)->exists());
        DB::statement('SET CONSTRAINTS ALL IMMEDIATE');

        foreach ([
            ['clients_confies', 'clients_confies_societe_id_lien_id_foreign'],
            ['clients_confies', 'clients_confies_societe_id_user_id_foreign'],
            ['preferences_tableau_de_bord', 'preferences_tableau_de_bord_societe_id_user_id_foreign'],
        ] as [$table, $cle]) {
            DB::statement("alter table {$table} drop constraint {$cle}");
        }

        $this->assertSame([], $this->controlesDeLaBase()->referencesEntreLignes()->problemes());
        $this->assertSame([], $this->controlesDeLaBase()->comptesCites()->problemes());

        $preference = static fn (User $compte, EcranDuTableauDeBord $ecran): int => (int) DB::table('preferences_tableau_de_bord')->insertGetId(['societe_id' => $premier->societe_id, 'user_id' => $compte->id, 'ecran' => $ecran->value, 'reglages' => '{}', 'created_at' => now(), 'updated_at' => now()]);
        $attendus = [
            ['SQL', 'preferences_tableau_de_bord', (string) $preference($etranger, EcranDuTableauDeBord::Societe), 'un compte de la société n° '.$second->societe_id],
            ['SQL', 'preferences_tableau_de_bord', (string) $preference($collaborateur, EcranDuTableauDeBord::Cabinet), 'un compte de la société n° '.$collaborateur->societe_id],
        ];
        $problemes = $this->problemesDe($this->controlesDeLaBase()->comptesCites()->problemes());
        sort($attendus);
        sort($problemes);

        $this->assertSame($attendus, $problemes);
    }

    /**
     * Chaque nuit à 4 h 40, heure de Paris, en développement comme en
     * production, sur un seul serveur, jamais deux passages à la fois, en
     * prévenant l'éditeur.
     */
    public function test_la_verification_est_planifiee_chaque_nuit_a_4_h_40_heure_de_paris_sur_un_seul_serveur(): void
    {
        $this->artisan('schedule:list')->assertSuccessful();

        $taches = app(Schedule::class)->events();
        $verification = array_values(array_filter($taches, static fn (Event $tache): bool => str_contains((string) $tache->command, 'app:verifier-isolation')));

        $this->assertCount(1, $verification);
        $this->assertSame('40 4 * * *', $verification[0]->expression);
        $this->assertSame(Calendrier::deParis()->fuseau(), $verification[0]->timezone);
        $this->assertTrue($verification[0]->onOneServer);
        $this->assertTrue($verification[0]->withoutOverlapping);
        $this->assertStringContainsString('--prevenir-l-editeur', (string) $verification[0]->command);
    }

    public function test_une_nuit_juste_ne_previent_personne_et_retient_sa_reussite(): void
    {
        Mail::fake();
        config(['editeur.email' => 'alertes@editeur.test']);
        $this->travelTo(self::aParis('2026-11-15 04:40:00'));
        $this->deuxSocietes();
        Log::spy();

        $this->assertSame(0, Artisan::call('app:verifier-isolation', ['--prevenir-l-editeur' => true]));

        Mail::assertNothingSent();
        $this->assertSame(self::aParis('2026-11-15 04:40:00')->getTimestamp(), Cache::get(VerifierLIsolation::CLE_DE_LA_DERNIERE_REUSSITE));
        Log::shouldHaveReceived('info')->withArgs(static fn (string $message): bool => (bool) preg_match('/^Vérification de l\'isolation : \d+ lignes vérifiées en \d+,\d s, 0 problème\(s\)\.$/u', $message))->once();
    }

    public function test_un_probleme_previent_l_editeur_une_seule_fois_par_nuit_sans_aucune_donnee_personnelle(): void
    {
        Mail::fake();
        config(['editeur.email' => 'alertes@editeur.test']);
        $this->travelTo(self::aParis('2026-11-15 04:40:00'));
        [$premier] = $this->deuxSocietes();
        DB::statement('create table essai_sans_regle (id bigint primary key)');
        Log::spy();

        $this->assertSame(1, Artisan::call('app:verifier-isolation', ['--prevenir-l-editeur' => true]));
        $this->assertSame(1, Artisan::call('app:verifier-isolation', ['--prevenir-l-editeur' => true]));

        Mail::assertSentCount(1);
        Mail::assertSent(AlerteEditeurMail::class, function (AlerteEditeurMail $alerte) use ($premier): bool {
            $texte = implode("\n", $alerte->lignes);
            $proprietaire = $premier->societe->proprietaire()->firstOrFail();

            foreach ([(string) $proprietaire->name, (string) $proprietaire->email, (string) $proprietaire->identifiantDeConnexion(), (string) $premier->nom, (string) $premier->societe->raison_sociale, (string) $premier->societe->siren] as $donneePersonnelle) {
                $this->assertStringNotContainsString($donneePersonnelle, $texte);
            }

            return $alerte->hasTo('alertes@editeur.test')
                && $alerte->objet === VerifierLIsolation::OBJET_DES_PROBLEMES
                && str_contains($texte, 'a trouvé 1 problème(s)')
                && str_contains($texte, 'Tables connues : 1 problème(s).')
                && str_contains($texte, 'table essai_sans_regle, ligne —, colonne — ; attendu : une règle d\'isolation ; trouvé : aucune règle.');
        });
        $this->assertNull(Cache::get(VerifierLIsolation::CLE_DE_LA_DERNIERE_REUSSITE));
        Log::shouldHaveReceived('critical')->withArgs(static fn (string $message): bool => $message === 'Isolation : 1 problème(s). Tables connues : 1 problème(s).')->twice();

        $this->travelTo(self::aParis('2026-11-16 04:40:00'));
        $this->assertSame(1, Artisan::call('app:verifier-isolation', ['--prevenir-l-editeur' => true]));
        Mail::assertSentCount(2);
    }

    public function test_une_verification_qui_ne_finit_pas_previent_l_editeur(): void
    {
        Mail::fake();
        config(['editeur.email' => 'alertes@editeur.test']);
        $this->travelTo(self::aParis('2026-11-15 04:40:00'));
        Cache::forever(VerifierLIsolation::CLE_DE_LA_DERNIERE_REUSSITE, self::aParis('2026-11-14 04:41:00')->getTimestamp());
        DB::statement('alter table liens_cabinet rename to liens_cabinet_disparus');

        $this->assertSame(1, Artisan::call('app:verifier-isolation', ['--prevenir-l-editeur' => true]));

        Mail::assertSent(AlerteEditeurMail::class, static fn (AlerteEditeurMail $alerte): bool => $alerte->objet === 'Contrôle de l\'isolation non terminé'
            && str_contains(implode(' ', $alerte->lignes), 's\'est arrêtée avant la fin (QueryException) : l\'isolation des sociétés et des magasins n\'a pas été contrôlée cette nuit.'));
        $this->assertSame(self::aParis('2026-11-14 04:41:00')->getTimestamp(), Cache::get(VerifierLIsolation::CLE_DE_LA_DERNIERE_REUSSITE));
    }

    public function test_la_verification_entiere_sort_avec_le_code_1_au_premier_probleme(): void
    {
        $this->deuxSocietes();
        DB::statement('create table essai_sans_regle (id bigint primary key)');

        $code = Artisan::call('app:verifier-isolation');

        $this->assertSame(1, $code);
        $this->assertStringContainsString('Isolation : 1 problème(s).', Artisan::output());
        $this->assertFalse(app(VerificationDeLIsolation::class)->verifier()->estJuste());
    }

    /**
     * Les contrôles de la base, sur la connexion des tests.
     */
    private function controlesDeLaBase(): ControlesDeLaBase
    {
        return new ControlesDeLaBase(DB::connection(), new SchemaDeLaBase(DB::connection()));
    }

    /**
     * Un ticket émis dans ce magasin par sa vraie action, au nom du
     * responsable de test du magasin (qui vend).
     */
    private function ticketEmis(Magasin $magasin): Facture
    {
        return app(TenantContext::class)->runAs($magasin, function (): Facture {
            $produit = Produit::factory()->create(['prix_vente_ttc' => 12, 'taux_tva' => 20, 'suivi_stock' => false]);

            return app(EmettreFactureAction::class)->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $produit->id, 'quantite' => 1]]));
        });
    }

    /**
     * Les écritures de cet administrateur dans ce magasin, par les actions
     * des écrans du magasin : il corrige le téléphone de la fiche (que la
     * fiche nomme pour sa dernière écriture, faite dans ce magasin, et que
     * le journal d'audit inscrit dans ce magasin) et saisit une facture
     * d'achat en brouillon chez ce fournisseur, qu'il crée. Le contexte
     * d'avant est rétabli ensuite.
     */
    private function ecrireCommeAdministrateurDans(Magasin $magasin, User $administrateur, Fournisseur $fiche): FactureAchat
    {
        return app(TenantContext::class)->runAs($magasin, function () use ($administrateur, $fiche): FactureAchat {
            $lue = Fournisseur::query()->findOrFail($fiche->id);
            app(ModifierUneFicheAction::class)->handle($administrateur, $lue, FicheLue::de($lue)->valeurs(), ['telephone' => '0500000000']);
            $produit = Produit::factory()->create(['taux_tva' => 20]);

            return app(CreerFactureAchatAction::class)->handle($administrateur, Fournisseur::query()->findOrFail($fiche->id), [['produit_id' => $produit->id, 'quantite' => 2, 'prix_unitaire_ht' => 10]], ['date_facture' => '2026-10-05']);
        });
    }

    /**
     * Une écriture fautive faite en coupant les déclencheurs de la table,
     * dans la transaction du test, puis remis : seule une faute introduite
     * ainsi montre que la vérification trouve ce que les gardes empêchent.
     */
    private function sansSesDeclencheurs(string $table, Closure $ecriture): void
    {
        DB::statement("alter table {$table} disable trigger user");
        $ecriture();
        DB::statement("alter table {$table} enable trigger user");
    }

    /**
     * Deux sociétés, chacune avec son propriétaire et un magasin.
     *
     * @return array{0: Magasin, 1: Magasin}
     */
    private function deuxSocietes(): array
    {
        $premier = $this->ouvrirUneSociete(['nom' => 'Premier']);
        $second = $this->ouvrirUneSociete(['nom' => 'Second']);
        app(TenantContext::class)->clear();

        return [$premier, $second];
    }

    /**
     * Deux sociétés : la première a deux magasins, un fournisseur créé dans
     * le premier et modifié dans le second par le propriétaire, un
     * fournisseur créé dans le premier puis archivé depuis l'espace de la
     * société ; la seconde a un fournisseur.
     *
     * @return array{0: Magasin, 1: Magasin, 2: Magasin, 3: Fournisseur}
     */
    private function deuxSocietesAvecLeursFournisseurs(): array
    {
        $premier = $this->ouvrirUneSociete(['nom' => 'Premier']);
        $premierBis = $this->ouvrirUnAutreMagasin($premier, ['nom' => 'Premier bis']);
        $second = $this->ouvrirUneSociete(['nom' => 'Second']);
        $partage = $this->fournisseurCreeDans($premier, ['nom' => 'Grossiste partagé']);
        app(TenantContext::class)->runAs($premierBis, function () use ($partage, $premierBis): void {
            $lue = Fournisseur::query()->findOrFail($partage->id);
            app(ModifierUneFicheAction::class)->handle($this->proprietaireDe($premierBis), $lue, FicheLue::de($lue)->valeurs(), ['telephone' => '0400000000']);
        });
        $this->archiverLeFournisseurDeLaSociete($this->fournisseurCreeDans($premier, ['nom' => 'Grossiste fermé']));
        $this->fournisseurCreeDans($second, ['nom' => 'Grossiste du second']);
        app(TenantContext::class)->clear();

        return [$premier, $premierBis, $second, $partage->fresh() ?? $partage];
    }

    /**
     * Les problèmes du contrôle des fiches écrites hors d'un magasin, en
     * [couche, table, identifiant, trouvé].
     *
     * @return list<array{0: string, 1: string, 2: string, 3: string}>
     */
    private function fichesHorsDUnMagasin(): array
    {
        return $this->problemesDe($this->controlesDeLaBase()->fichesEcritesHorsDUnMagasin()->problemes());
    }

    /**
     * La fiche telle que l'écran de l'espace de sa société la lit (voir
     * FicheLue), archivée comprise.
     *
     * @return array<string, mixed>
     */
    private function ficheLueDansLaSociete(Fournisseur $fiche): array
    {
        return app(TenantContext::class)->runAsSociete(Societe::query()->findOrFail($fiche->societe_id), fn (): array => FicheLue::de(Fournisseur::withTrashed()->findOrFail($fiche->id))->valeurs());
    }

    /**
     * La fiche, lue dans la table : archivée ou non, puis l'auteur et le
     * magasin de sa dernière écriture.
     *
     * @return array{bool, mixed, mixed}
     */
    private function archivageDe(Fournisseur $fiche): array
    {
        $ligne = DB::table('fournisseurs')->where('id', $fiche->id)->first(['deleted_at', 'modifie_par', 'modifie_dans_magasin_id']);
        $this->assertNotNull($ligne);

        return [$ligne->deleted_at !== null, $ligne->modifie_par, $ligne->modifie_dans_magasin_id];
    }

    /**
     * Chaque problème en [couche, table, identifiant, trouvé].
     *
     * @param  list<ProblemeDIsolation>  $problemes
     * @return list<array{0: string, 1: string, 2: string, 3: string}>
     */
    private function problemesDe(array $problemes): array
    {
        return array_map(static fn (ProblemeDIsolation $probleme): array => [$probleme->couche, $probleme->table, $probleme->identifiant, $probleme->trouve], $problemes);
    }
}
