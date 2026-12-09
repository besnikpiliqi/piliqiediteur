# Réalisation · de la table à l'écran

Dec 6, 2026

Comment créer, dans le vrai PILIQI, chaque table proposée dans l'onglet « Base de données » : la migration SQL, le modèle Laravel, l'action qui écrit, l'écran Filament, la fabrique et les tests. Tout suit les conventions déjà en place dans le code de PILIQI.

## Le socle

| Élément | Dans PILIQI |
| --- | --- |
| Cadre | Laravel 13, Filament 3, base PostgreSQL ; tests Pest 4, dont des tests en navigateur ; mise en forme par Pint, analyse par Larastan dans la CI |
| Code métier | `app/Domain/<Domaine>/` : `Models`, `Actions`, `Services`, `Support`, `Enums`, `Exceptions` ; les policies dans `app/Policies` |
| Base | `database/migrations` ; chaque migration pose aussi ses gardes en base (`DeclencheursDeProtection`) |
| Fabriques | `database/factories` ; elles servent aux tests ; il n'y a plus de semis (décision de l'éditeur du 08/12/2026, `CLAUDE.md` point 6) et `php artisan migrate:fresh` laisse les tables vides |
| Autorisations | une constante par autorisation dans `PermissionRegistry` (`client.create`…), jamais une chaîne écrite ailleurs |

Trois panneaux Filament, chacun avec son locataire, lu dans l'adresse par son `uuid` :

| Panneau | Adresse | Locataire | Pour qui |
| --- | --- | --- | --- |
| `app` | `/app/{uuid}` | `Établissement` | les comptes d'un établissement : vente, caisse, achats, stock, livre de police |
| `societe` | `/societe/{uuid}` | `Societe` | le propriétaire et les administrateurs : établissements, membres, journal d'audit |
| `cabinet` | `/cabinet/{uuid}` | `Societe` du cabinet | les comptes du cabinet : clients, collaborateurs, dossiers |

Chaque table de la base a une portée, et une seule. Ce sont les six portées que vérifie `ReglesDIsolation` :

| Portée | Colonne | Modèle | Exemples |
| --- | --- | --- | --- |
| établissement | `etablissement_id`, jamais nul | `BelongsToEtablissement` + `EtablissementScope` | factures, paiements, rachats |
| société | `societe_id`, jamais nul ; `etablissement_id` facultatif | `BelongsToSociete` + `SocieteScope` | charges, journal d'audit, liens\_cabinet |
| dérivée | aucune | suit la ligne de sa table parente | une table de lignes rattachée à son document |
| globale | aucune | référentiel commun à tout PILIQI | referentiel\_autorisations\_etablissement |
| technique | aucune | tables du cadre | file d'attente, cache, sessions |
| racine | — | `Societe`, sans scope | societes |

Les niveaux « lien » et « cabinet » de l'onglet « Base de données » sont, dans le code, des tables de portée société. Leur `societe_id` est celui du client pour les liens, les autorisations et les établissements ouverts, et celui du cabinet pour les tables propres au cabinet, comme `clients_confies`.

## De A à Z

Pour chaque nouvelle table, dans cet ordre. Une étape n'est faite que quand la suivante peut s'appuyer dessus. Pour une table qui existe déjà (« Existe », « À changer »), chaque étape part du fichier existant que désigne `cahier/8-reprise-du-code-existant/` (décision de l'éditeur du 08/12/2026 : PILIQI part de son code existant).

1. **La table dans l'onglet « Base de données »** : son niveau, ses clés, ce qu'elle garde, son état (« Nouvelle », « À changer »). L'éditeur la valide avant toute ligne de code.
2. **La migration** : les colonnes, les clés composées, les unicités limitées à l'établissement ou à la société, les contraintes CHECK, les index partiels, les gardes en base.
3. **La règle d'isolation** : la portée de la table, ses références et ses gardes dans `ReglesDIsolation`. Sans elle, la vérification de nuit signale la table.
4. **Les énumérations** : chaque état et chaque choix fermé (type de vendeur, mode de paiement) dans `app/Domain/<Domaine>/Enums`.
5. **Le modèle** : `BelongsToEtablissement` ou `BelongsToSociete` ; jamais `etablissement_id` ni `societe_id` dans `$fillable` ; les casts, les auteurs au nom figé, les relations typées.
6. **L'autorisation** : une constante dans `PermissionRegistry`, inscrite dans le référentiel par une migration.
7. **L'action** : toute écriture passe par une action, dans une transaction, avec l'établissement relu sous verrou et l'auteur contrôlé sous verrou.
8. **La policy** : dans `app/Policies` ; elle compare d'abord l'établissement ou la société, strictement, puis l'autorisation.
9. **L'écran Filament** : dans le bon panneau ; il appelle l'action et n'écrit jamais lui-même.
10. **La lecture du cabinet**, s'il en a une : par `AccesDesCabinets`, filtrée par le lien, jamais par le scope du client.
11. **La fabrique** : `database/factories`, avec un état par état de la table, pour les tests ; aucun semis.
12. **La vérification et les tests** : sur la machine, `migrate:fresh`, Pint et Larastan seulement ; les tests ciblés et `app:verifier-isolation` passent dans la CI (`CLAUDE.md` points 3 et 6).

Une correction ne modifie jamais une ligne inscrite : elle en ajoute une, comme un avoir, une contre-passation ou une mention datée.

## La migration

Exemple complet : la table `rachats` de la Partie 4. Le fichier se nomme `database/migrations/<date>_create_rachats_table.php`, après celle de `livres_police`, qu'il référence.

```php
<?php

use App\Domain\CaisseSecurisee\Support\DeclencheursDeProtection;
use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\DB;
use Illuminate\Support\Facades\Schema;

/**
 * Les rachats du livre de police d'un établissement (voir Rachat) : une ligne par
 * rachat, inscrite une fois, jamais modifiée ni effacée. Une pièce oubliée
 * s'ajoute par une mention datée (voir MentionDeRachat).
 */
return new class extends Migration
{
    public function up(): void
    {
        Schema::create('rachats', function (Blueprint $table) {
            $table->id();
            $table->uuid('uuid')->unique();
            $table->foreignId('etablissement_id')->constrained('etablissements')->restrictOnDelete();
            $table->foreignId('livre_id');
            $table->unsignedBigInteger('numero_ordre');
            $table->timestamp('rachete_le');
            $table->string('type_vendeur', 20);
            $table->string('vendeur_nom');
            $table->string('vendeur_prenom')->nullable();
            $table->string('vendeur_adresse')->nullable();
            $table->string('piece_identite_nature', 30)->nullable();
            $table->string('piece_identite_numero', 50)->nullable();
            $table->string('piece_identite_delivree_par')->nullable();
            $table->date('piece_identite_delivree_le')->nullable();
            $table->foreignId('fournisseur_id')->nullable();
            $table->foreignId('facture_achat_id')->nullable();
            $table->string('representant_nom')->nullable();
            $table->decimal('prix', 12, 2);
            $table->string('mode_paiement', 20);
            $table->foreignId('inscrit_par')->constrained('users')->restrictOnDelete();
            $table->string('inscrit_par_nom');
            $table->timestamps();

            $table->unique(['etablissement_id', 'id']);
            $table->unique(['etablissement_id', 'numero_ordre']);
            $table->index(['etablissement_id', 'rachete_le']);
            $table->foreign(['etablissement_id', 'livre_id'])->references(['etablissement_id', 'id'])->on('livres_police')->restrictOnDelete();
            $table->foreign(['etablissement_id', 'fournisseur_id'])->references(['etablissement_id', 'id'])->on('fournisseurs')->restrictOnDelete();
            $table->foreign(['etablissement_id', 'facture_achat_id'])->references(['etablissement_id', 'id'])->on('factures_achat')->restrictOnDelete();
        });

        DB::statement("alter table rachats add constraint rachats_type_de_vendeur_connu check (type_vendeur in ('particulier', 'professionnel'))");
        DB::statement("alter table rachats add constraint rachats_vendeur_identifie check ((type_vendeur = 'particulier' and vendeur_prenom is not null and vendeur_adresse is not null and piece_identite_nature is not null and piece_identite_numero is not null and piece_identite_delivree_le is not null and fournisseur_id is null) or (type_vendeur = 'professionnel' and fournisseur_id is not null))");
        DB::statement("alter table rachats add constraint rachats_especes_au_plus_1000 check (mode_paiement <> 'especes' or prix <= 1000)");
        DB::statement('alter table rachats add constraint rachats_prix_positif check (prix > 0)');

        DeclencheursDeProtection::auMoins('rachats', 'numero_ordre', 1);
        DeclencheursDeProtection::ajoutSeul('rachats');
    }

    public function down(): void
    {
        Schema::dropIfExists('rachats');
        DeclencheursDeProtection::retirer('rachats');
    }
};
```

| Ligne | Pourquoi |
| --- | --- |
| `uuid` unique | l'adresse de la fiche porte l'uuid, jamais l'id : on ne devine pas les rachats d'un autre établissement |
| `etablissement_id` non nul, `restrictOnDelete` | la ligne appartient à un établissement pour toujours ; un établissement ne s'efface jamais |
| `unique(['etablissement_id', 'id'])` | permet aux autres tables de l'établissement (objets, mentions, pièces, contrôles du cabinet) de viser un rachat par une clé composée |
| clés composées `(etablissement_id, …)` | la base refuse un livre, un fournisseur ou une facture d'achat d'un autre établissement, même si le code se trompe |
| `unique(['etablissement_id', 'numero_ordre'])` | un numéro par établissement, jamais deux fois ; le numéro se tire comme celui des documents, sans trou |
| contraintes CHECK | les règles du livre tiennent en base : vendeur identifié, espèces au plus 1 000 €, prix positif |
| `inscrit_par` et `inscrit_par_nom` | l'auteur et son nom figé au moment de l'inscription |
| `ajoutSeul` | la base refuse toute modification, suppression ou vidage de la table |
| `down()` | la table d'abord, puis la fonction de garde |

Une garde propre au livre, à écrire sur le modèle des gardes des charges, refuse aussi un rachat dans un livre clos.

## La règle d'isolation

`ReglesDIsolation` est une liste fermée. Une table sans règle, ou une garde absente, est signalée chaque nuit par `php artisan app:verifier-isolation`. Pour `rachats` :

```php
// PORTEES
'rachats' => self::ÉTABLISSEMENT,

// DECLENCHEURS, tels que la migration les pose
'rachats' => ['rachats_ajout_seul_delete', 'rachats_ajout_seul_truncate', 'rachats_ajout_seul_update'],
```

Une table de lien qui vise aussi la société du cabinet, comme `controles_livre_cabinet`, déclare en plus la colonne qui vise l'autre société et la clé qui passe par elle :

```php
// PORTEES : la société du client
'controles_livre_cabinet' => self::SOCIETE,

// SOCIETES_VISEES
'controles_livre_cabinet.cabinet_id' => 'le cabinet d\'expertise comptable du lien',

// SOCIETE_PAR_UNE_AUTRE_COLONNE : (cabinet_id, lien_id) vise liens_cabinet (cabinet_id, id)
'controles_livre_cabinet.cabinet_id,lien_id' => 'cabinet_id',
```

Toute table d'un établissement porte son propre `etablissement_id`, même une table de lignes : c'est lui qui rend possibles les clés composées. La portée « dérivée » (`PARENTS`) reste pour les tables existantes.

Ce que vérifie la commande, chaque nuit, en production comme en développement :

| Contrôle | Ce qu'il refuse |
| --- | --- |
| Tables connues | une table sans portée |
| Établissements dans leur société | une ligne dont l'établissement n'est pas de sa société |
| Références entre lignes | une ligne qui vise une ligne d'un autre établissement ou d'une autre société |
| Clés composées | une référence entre tables d'un établissement sans clé composée |
| Comptes cités | un auteur qui n'est pas un compte de la société, ou de son cabinet par le lien |
| Ventes et encaissements | une vente au nom du propriétaire, d'un compte du cabinet ou d'un compte non autorisé à vendre |
| Chaînes | un maillon du registre ou d'un journal pris dans un autre établissement ou une autre société |
| Déclencheurs | une garde absente, désactivée, ou qui n'est pas dans la liste |
| Portée des modèles | un modèle d'une table d'établissement ou de société sans son trait et son scope |
| Vue de chaque compte | un compte qui voit une donnée hors de ce que sa portée lui ouvre |

## Le modèle

Exemple complet : `app/Domain/LivreDePolice/Models/Rachat.php`, sur le modèle de `Paiement`, lui aussi en ajout seul.

```php
<?php

namespace App\Domain\LivreDePolice\Models;

use App\Domain\Achats\Models\FactureAchat;
use App\Domain\CaisseSecurisee\Concerns\ProtegeLesDonneesValidees;
use App\Domain\Calendrier\Casts\Instant;
use App\Domain\Calendrier\Casts\JourCivil;
use App\Domain\Contacts\Models\Fournisseur;
use App\Domain\Facturation\Enums\ModePaiement;
use App\Domain\LivreDePolice\Enums\TypeDeVendeur;
use App\Domain\Tenancy\Concerns\BelongsToEtablissement;
use App\Domain\Tenancy\Concerns\FigeLeNomDeSesAuteurs;
use Illuminate\Database\Eloquent\Model;
use Illuminate\Database\Eloquent\Relations\BelongsTo;
use Illuminate\Database\Eloquent\Relations\HasMany;
use Illuminate\Support\Str;

/**
 * Un rachat inscrit au livre de police de son établissement (voir
 * InscrireUnRachatAction) : jamais modifié ni supprimé, ni par le modèle
 * (ProtegeLesDonneesValidees) ni en base (DeclencheursDeProtection::ajoutSeul()).
 * Une pièce oubliée s'ajoute par une mention datée (voir MentionDeRachat).
 *
 * @property string $uuid
 * @property int $livre_id
 * @property int $numero_ordre
 * @property TypeDeVendeur $type_vendeur
 * @property ModePaiement $mode_paiement
 * @property string $prix
 */
class Rachat extends Model
{
    use BelongsToEtablissement, FigeLeNomDeSesAuteurs, ProtegeLesDonneesValidees;

    protected $table = 'rachats';

    // etablissement_id : jamais, BelongsToEtablissement le pose. livre_id, numero_ordre
    // et inscrit_par : jamais en mass assignment, seule
    // InscrireUnRachatAction les pose.
    protected $fillable = [
        'rachete_le',
        'type_vendeur',
        'vendeur_nom',
        'vendeur_prenom',
        'vendeur_adresse',
        'piece_identite_nature',
        'piece_identite_numero',
        'piece_identite_delivree_par',
        'piece_identite_delivree_le',
        'fournisseur_id',
        'facture_achat_id',
        'representant_nom',
        'prix',
        'mode_paiement',
    ];

    protected $casts = [
        'livre_id' => 'integer',
        'numero_ordre' => 'integer',
        'rachete_le' => Instant::class,
        'type_vendeur' => TypeDeVendeur::class,
        'piece_identite_delivree_le' => JourCivil::class,
        'prix' => 'decimal:2',
        'mode_paiement' => ModePaiement::class,
    ];

    /**
     * @return array<string, string>
     */
    protected static function colonnesAuNomFige(): array
    {
        return [
            'inscrit_par' => 'inscrit_par_nom',
        ];
    }

    protected static function booted(): void
    {
        static::creating(function (Rachat $rachat): void {
            $rachat->uuid ??= (string) Str::uuid();
        });
    }

    public function estValidee(): bool
    {
        return $this->exists;
    }

    protected function regleDInalterabilite(): string
    {
        return 'Un rachat inscrit au livre de police ne se modifie ni ne se supprime : une pièce oubliée s\'ajoute par une mention datée.';
    }

    /**
     * Un rachat se désigne dans une adresse ou un geste par son uuid,
     * jamais par son identifiant.
     */
    public function getRouteKeyName(): string
    {
        return 'uuid';
    }

    /**
     * @return BelongsTo<LivrePolice, $this>
     */
    public function livre(): BelongsTo
    {
        return $this->belongsTo(LivrePolice::class, 'livre_id');
    }

    /**
     * @return BelongsTo<Fournisseur, $this>
     */
    public function fournisseur(): BelongsTo
    {
        return $this->belongsTo(Fournisseur::class);
    }

    /**
     * @return BelongsTo<FactureAchat, $this>
     */
    public function factureAchat(): BelongsTo
    {
        return $this->belongsTo(FactureAchat::class);
    }

    /**
     * @return HasMany<ObjetRachete, $this>
     */
    public function objets(): HasMany
    {
        return $this->hasMany(ObjetRachete::class);
    }

    /**
     * @return HasMany<MentionDeRachat, $this>
     */
    public function mentions(): HasMany
    {
        return $this->hasMany(MentionDeRachat::class);
    }
}
```

| Choix | Pourquoi |
| --- | --- |
| `BelongsToEtablissement` | toute lecture est filtrée par l'établissement actif ; à la création, `etablissement_id` est toujours celui de l'établissement actif, quelle que soit la valeur reçue |
| `$fillable` sans `etablissement_id` | un formulaire forgé ne rattache jamais un rachat à un autre établissement |
| `FigeLeNomDeSesAuteurs` | l'historique montre le nom de l'auteur tel qu'il était le jour de l'inscription |
| `ProtegeLesDonneesValidees` | le modèle refuse de modifier ou de supprimer, avant même la base |
| relations vers des modèles de l'établissement | elles passent par leur propre scope : un fournisseur d'un autre établissement ne se lit pas |
