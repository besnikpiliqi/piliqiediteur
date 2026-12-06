# Cahier du lot FOURNISSEURS-SOCIETE

Lot de l'étape 1 de la feuille de route. Branche `lot/fournisseurs-societe`, partie de la tête 71bc8344 (« Fournisseurs de la société : décision écrite, lot FOURNISSEURS-SOCIETE à venir »). Cahier écrit le 06/12/2026 par l'architecte (Opus 5.5, xhigh), sans toucher au dépôt et sans lancer de test.

## 0. Ce que fait le lot, en une page

La décision de l'éditeur (FOURNISSEURS-SOCIETE-06-12, déjà écrite dans `catalogue.md`, `achats-et-stock.md`, `isolation-et-lectures.md` l.21 et CLAUDE.md l.14) :
- Un fournisseur appartient à la **société** (`BelongsToSociete`), jamais à un magasin, et se propose dans chacun de ses magasins.
- Toute personne autorisée à gérer les fournisseurs dans un magasin crée la fiche (y compris à la saisie d'un achat) et la modifie pour toute la société. Chaque création et chaque modification va au journal d'audit.
- Le SIRET d'un fournisseur est unique **dans la société**.
- Dans un magasin, la fiche montre l'identité du fournisseur et **les seuls** achats et avoirs fournisseur de ce magasin. Le propriétaire voit tout depuis l'espace de la société.
- Produits, stock, coût moyen et prix de vente restent ceux de chaque magasin. Le fournisseur d'un produit est celui de son dernier achat validé **dans ce magasin**.
- La plateforme agréée reste liée à la société. Un fournisseur d'une facture reçue est reconnu par son SIRET **dans la société**.
- Une société sans magasin n'a aucune fiche de fournisseur ; ses charges nomment leur fournisseur en texte libre.

Le code tient aujourd'hui les fournisseurs par magasin :
- `fournisseurs.magasin_id`, unicité `(magasin_id, siret)` ;
- clés composées `(magasin_id, fournisseur_id)` depuis `produits` et `factures_achat` ;
- `BelongsToMagasin` ;
- garde des magasins ouverts lue sur `magasin_id`.

Choix d'architecture du lot (justifiés plus bas) :
1. `fournisseurs` devient une table de **société** : `societe_id`, unicité `(societe_id, siret)` et `(societe_id, id)`.
2. `produits` et `factures_achat` (tables de magasin) reçoivent une colonne `societe_id`, posée à la création depuis le magasin actif et figée. Elles visent leur fournisseur par une clé composée `(societe_id, fournisseur_id) → fournisseurs (societe_id, id)` et leur magasin par `(societe_id, magasin_id) → magasins (societe_id, id)`. La base refuse ainsi qu'un produit ou un achat vise le fournisseur d'une autre société. C'est le nouveau patron « magasin → société », contrôlé par `app:verifier-isolation`.
3. La fiche garde le **magasin de chaque écriture** : `cree_dans_magasin_id` et `modifie_dans_magasin_id`, NOT NULL, avec une clé composée vers `magasins (societe_id, id)`. La garde des magasins ouverts d'un cabinet lié ou d'un expert-comptable déclaré continue ainsi de contrôler que l'auteur agit dans un magasin que le client lui ouvre. Les colonnes ne s'appellent **pas** `magasin_id`, pour que rien ne prenne la table pour une table de magasin.
4. Les quatre gestes sur une fiche (création, modification, archivage, restauration) s'inscrivent au journal d'audit, dans la chaîne du magasin où le geste est fait.
5. Écrans :
   - la liste des fournisseurs du magasin (I1) et une **fiche de consultation** dans le magasin (I2), avec ses seuls achats et avoirs ;
   - la fenêtre « Nouveau fournisseur » dans la facture d'achat (I3) ;
   - une page « Fournisseurs » et une fiche dans l'espace de la société, réservées au propriétaire (I4, I5).
6. `app:verifier-isolation` contrôle les fournisseurs par société (couche SQL et couche Laravel).

Hors du lot :
- la réception automatique des factures (étape 2) : aucune méthode de recherche par SIRET n'est écrite, ce serait du code mort ;
- le rapprochement par l'API, qui passe déjà par `CreerFactureAchatAction` (`SourceFactureAchat::Api`) avec un fournisseur choisi par l'appelant.

Décision de l'éditeur du 06/12/2026, qui prime sur le point 6 de CLAUDE.md (et déjà écrite `SEMIS-ARRET-06-12` dans la matrice) : **le lot ne touche pas le semis** (`database/seeders/`, `SemisComplet`, ses classes de gestes, ses tests du groupe `semis`), ni les bases modèles de la démonstration. Il ne répare pas le semis si le changement de schéma le casse : il le dit dans les risques (§ 8). Les fabriques des tests (`database/factories/`) et `app:verifier-isolation` restent dans le lot.

---

## 1. Schéma final des tables touchées (texte exact des migrations)

Une seule migration de création par table : on modifie la migration de création existante, jamais une migration `add_…`. Aucun code de reprise de données. `php artisan migrate:fresh` reconstruit la base, et la CI la recrée à chaque test.

### 1.1 `database/migrations/2026_10_02_200002_create_fournisseurs_table.php` (remplacer tout le fichier)

```php
<?php

use App\Domain\Cabinets\Support\GardesDesCabinets;
use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;

return new class extends Migration
{
    public function up(): void
    {
        Schema::create('fournisseurs', function (Blueprint $table) {
            $table->id();
            // Un fournisseur facture la société, qui fait livrer l'achat à
            // l'un de ses magasins : il appartient à la société, jamais à
            // un magasin, et se propose dans chacun d'eux (voir
            // Fournisseur).
            $table->foreignId('societe_id')->constrained('societes')->restrictOnDelete();
            $table->string('nom', 150);
            // SIRET (établissement précis), pas SIREN : unique dans la
            // société, archivés compris (voir FournisseurResource).
            $table->string('siret', 14)->nullable();
            $table->string('numero_tva', 20)->nullable();
            $table->string('adresse')->nullable();
            $table->string('complement_adresse')->nullable();
            $table->string('code_postal', 10)->nullable();
            $table->string('ville', 100)->nullable();
            $table->string('pays', 2)->default('FR');
            $table->string('telephone', 30)->nullable();
            $table->string('email', 150)->nullable();
            // Qui a créé la fiche et qui l'a modifiée, archivée ou
            // restaurée en dernier, avec leur nom figé (voir
            // FigeLeNomDeSesAuteurs), et le magasin où chacun l'a fait,
            // posé depuis le magasin actif (voir Fournisseur::booted()) :
            // la garde des magasins ouverts refuse un compte d'un cabinet
            // lié ou un expert-comptable de la société dans un magasin que
            // le client ne lui ouvre pas (voir
            // GardesDesCabinets::AUTEURS_DANS_UN_MAGASIN et
            // MAGASIN_DE_L_AUTEUR). Ces magasins ne se montrent que dans
            // l'espace de la société.
            $table->foreignId('cree_par')->nullable()->constrained('users')->restrictOnDelete();
            $table->string('cree_par_nom')->nullable();
            $table->unsignedBigInteger('cree_dans_magasin_id');
            $table->foreignId('modifie_par')->nullable()->constrained('users')->restrictOnDelete();
            $table->string('modifie_par_nom')->nullable();
            $table->unsignedBigInteger('modifie_dans_magasin_id');
            $table->timestamps();
            // Un fournisseur ne se supprime pas : il s'archive (voir
            // FournisseurResource), ses factures et ses produits le gardent,
            // et il se restaure.
            $table->softDeletes();

            $table->unique(['societe_id', 'siret']);
            $table->index(['societe_id', 'nom']);

            // La clé que visent les produits et les factures d'achat des
            // magasins de la société (voir les migrations
            // create_produits_table et create_factures_achat_table).
            $table->unique(['societe_id', 'id']);

            $table->foreign(['societe_id', 'cree_dans_magasin_id'])->references(['societe_id', 'id'])->on('magasins')->restrictOnDelete();
            $table->foreign(['societe_id', 'modifie_dans_magasin_id'])->references(['societe_id', 'id'])->on('magasins')->restrictOnDelete();
        });

        GardesDesCabinets::poserLesMagasinsOuverts('fournisseurs');
    }

    public function down(): void
    {
        GardesDesCabinets::retirerLesMagasinsOuverts('fournisseurs');
        Schema::dropIfExists('fournisseurs');
    }
};
```

Notes :
- `magasins` a déjà `unique(['societe_id', 'id'])` (migration `0001_01_01_000000_create_magasins_table.php`). Les deux clés vers `magasins` reposent dessus.
- Laravel nomme les clés `fournisseurs_societe_id_cree_dans_magasin_id_foreign` et `fournisseurs_societe_id_modifie_dans_magasin_id_foreign`.
- Les deux colonnes `*_dans_magasin_id` sont NOT NULL. La garde des magasins ouverts ne reçoit donc jamais de magasin nul, ce qui ferait rendre NULL à `compte_ouvre_le_magasin` et laisserait passer l'écriture (voir § 2.1.6).

### 1.2 `database/migrations/2026_10_02_200003_create_produits_table.php` (deux modifications)

(a) Juste après la ligne `$table->foreignId('magasin_id')->constrained('magasins')->restrictOnDelete();`, ajouter :

```php
            // La société de son magasin, posée à sa création et jamais
            // changée (voir PorteLaSocieteDeSonMagasin) : son fournisseur,
            // un fournisseur de la société (voir Fournisseur), se vise
            // avec elle.
            $table->unsignedBigInteger('societe_id');
```

Le commentaire au-dessus de `fournisseur_id` devient :

```php
            // Celui de son dernier achat validé dans son magasin (voir
            // Produit::fournisseur()), même archivé depuis : une fiche
            // utilisée ne s'efface jamais. Un fournisseur de la société.
            $table->foreignId('fournisseur_id')->nullable();
```

(b) Remplacer la ligne :

```php
            $table->foreign(['magasin_id', 'fournisseur_id'])->references(['magasin_id', 'id'])->on('fournisseurs')->restrictOnDelete();
```

par :

```php
            $table->foreign(['societe_id', 'magasin_id'])->references(['societe_id', 'id'])->on('magasins')->restrictOnDelete();
            $table->foreign(['societe_id', 'fournisseur_id'])->references(['societe_id', 'id'])->on('fournisseurs')->restrictOnDelete();
```

La clé simple `magasin_id → magasins` reste, comme dans toutes les tables de magasin. `fournisseur_id` reste nullable : la clé composée (MATCH SIMPLE) ne contrôle rien quand il est nul, ce qui est le cas d'un produit né d'un inventaire d'ouverture.

### 1.3 `database/migrations/2026_10_07_100001_create_factures_achat_table.php` (trois modifications)

(a) Juste après `$table->foreignId('magasin_id')->constrained('magasins')->restrictOnDelete();`, ajouter :

```php
            // La société de son magasin, posée à sa création et jamais
            // changée (voir PorteLaSocieteDeSonMagasin) : son fournisseur
            // est un fournisseur de la société (voir Fournisseur).
            $table->unsignedBigInteger('societe_id');
```

(b) Sous `$table->index(['magasin_id', 'fournisseur_id']);`, ajouter :

```php
            // Les achats d'un fournisseur dans toute la société, pour sa
            // fiche dans l'espace de la société (voir AchatsChezUnFournisseur).
            $table->index(['societe_id', 'fournisseur_id']);
```

(c) Remplacer la ligne :

```php
            $table->foreign(['magasin_id', 'fournisseur_id'])->references(['magasin_id', 'id'])->on('fournisseurs')->restrictOnDelete();
```

par :

```php
            $table->foreign(['societe_id', 'magasin_id'])->references(['societe_id', 'id'])->on('magasins')->restrictOnDelete();
            $table->foreign(['societe_id', 'fournisseur_id'])->references(['societe_id', 'id'])->on('fournisseurs')->restrictOnDelete();
```

### 1.4 Tables non touchées

- `avoirs_fournisseur` vise sa facture d'achat par `(magasin_id, facture_achat_id)` et ne vise jamais le fournisseur directement : rien à changer.
- `charges` nomme son fournisseur en texte (`charges.fournisseur`) : rien à changer.

---

## 2. Changements du code, fichier par fichier

Le code est en anglais Laravel, mais les noms et les commentaires sont en français, comme dans tout le dépôt. Les règles qui valent partout :
- aucun `@var`, `@phpstan-var` ni `@psalm-var` en ligne (seulement devant une propriété ou une constante) ;
- aucun `@phpstan-ignore` ;
- un type se donne par le PHPDoc de la méthode, ou se vérifie dans le code (`instanceof`, `ValeurSimple`, `ValeursLues`, `CleDuModele`).

Avant tout fichier, lire les règles de son thème (`.claude/rules/…`). `.ai/rules` n'existe pas dans ce dépôt.

### 2.1 Partie P1 — Base et isolation

#### 2.1.1 Nouveau trait `app/Domain/Tenancy/Concerns/PorteLaSocieteDeSonMagasin.php`

Raison : une table de magasin qui vise une fiche de société doit porter `societe_id` pour sa clé composée. Ce `societe_id` doit être celui du magasin et ne jamais changer.

```php
<?php

namespace App\Domain\Tenancy\Concerns;

use App\Domain\Tenancy\Services\TenantContext;
use App\Domain\Tenancy\Support\ValeurSimple;
use Illuminate\Database\Eloquent\Model;
use LogicException;

/**
 * À appliquer, avec BelongsToMagasin, sur un modèle d'un magasin qui vise
 * une fiche de sa société : un produit et une facture d'achat visent un
 * fournisseur de la société (voir Fournisseur). Sa table porte
 * societe_id, la société de son magasin, que deux clés composées
 * tiennent : (societe_id, magasin_id) → magasins (societe_id, id), qui la
 * garde égale à celle de son magasin, et (societe_id, fournisseur_id) →
 * fournisseurs (societe_id, id), qui refuse le fournisseur d'une autre
 * société.
 *
 * societe_id est TOUJOURS celui du magasin actif à la création, quelle
 * que soit la valeur reçue : il ne figure jamais dans $fillable. Il ne
 * change jamais ensuite.
 */
trait PorteLaSocieteDeSonMagasin
{
    public static function bootPorteLaSocieteDeSonMagasin(): void
    {
        static::creating(function (Model $model): void {
            $model->setAttribute('societe_id', ValeurSimple::enEntier(app(TenantContext::class)->magasin()->getAttribute('societe_id')));
        });

        static::updating(function (Model $model): void {
            if ($model->isDirty('societe_id')) {
                throw new LogicException('La société d\'une donnée d\'un magasin ne change jamais.');
            }
        });
    }

    /**
     * La société se lit toujours en entier, comme le magasin (voir
     * BelongsToMagasin::initializeBelongsToMagasin()).
     */
    public function initializePorteLaSocieteDeSonMagasin(): void
    {
        $this->mergeCasts(['societe_id' => 'integer']);
    }
}
```

Le développeur vérifie le nom exact de l'aide `ValeurSimple::enEntier` (`app/Domain/Tenancy/Support/ValeurSimple.php`, utilisée par `AchatsDuTableauDeBord`). Si `Magasin` déclare `@property int $societe_id`, `app(TenantContext::class)->magasin()->societe_id` suffit.

#### 2.1.2 `app/Domain/Tenancy/Concerns/BelongsToSociete.php`

Raison : les deux outils de `BelongsToMagasin` dont un fournisseur a besoin manquent à `BelongsToSociete`. Il faut relire une fiche reçue et donner la règle « exists » d'un choix.

Ajouter les `use` : `Illuminate\Database\Eloquent\Builder`, `Illuminate\Database\Eloquent\SoftDeletes`, `Illuminate\Database\Eloquent\SoftDeletingScope`, `Illuminate\Database\Query\Builder as QueryBuilder`, `Illuminate\Validation\Rule`, `Illuminate\Validation\Rules\Exists`, `App\Domain\Tenancy\Support\ValeursLues`, `LogicException`.

Compléter le docblock de la classe, à la manière de celui de `BelongsToMagasin` :
- un identifiant choisi dans un formulaire se valide avec `regleExisteDansLaSociete()` ;
- une action qui reçoit une fiche déjà chargée la relit avec `relueDansLaSociete()` ;
- un fournisseur est le premier modèle de société proposé dans les magasins.

Ajouter les deux méthodes :

```php
    /**
     * La fiche reçue, relue par sa clé dans la société active
     * (SocieteScope), fiches archivées comprises si le modèle s'archive :
     * une facture d'achat déjà rattachée à un fournisseur archivé depuis se
     * modifie encore (voir ModifierFactureAchatAction). Seule la fiche relue
     * sert ensuite : ni le societe_id qu'elle porte en mémoire, ni ses
     * autres attributs ne sont crus.
     *
     * @throws LogicException avec $refus, quand la fiche n'est pas une fiche de la société active
     */
    public static function relueDansLaSociete(self $fiche, string $refus): static
    {
        $requete = static::query();

        if (in_array(SoftDeletes::class, class_uses_recursive(static::class), true)) {
            $requete->withoutGlobalScope(SoftDeletingScope::class);
        }

        return $requete->whereKey($fiche->getKey())->first() ?? throw new LogicException($refus);
    }

    /**
     * La règle « exists » d'un identifiant de ce modèle choisi dans un
     * formulaire : une fiche de la société active, et pas une fiche
     * archivée -- ou, avec $parmi, l'une des fiches de cette requête. La
     * validation interroge la table sans passer par SocieteScope : une
     * règle « exists » nue accepterait l'identifiant d'une fiche d'une
     * autre société, et révélerait lesquels existent.
     *
     * @param  Builder<static>|null  $parmi
     */
    public static function regleExisteDansLaSociete(?Builder $parmi = null): Exists
    {
        $modele = static::query()->getModel();
        $regle = Rule::exists($modele->getTable(), $modele->getKeyName())
            ->where('societe_id', CleDuModele::de(app(TenantContext::class)->societe()));

        if ($parmi !== null) {
            return $regle->where(fn (QueryBuilder $fiches): QueryBuilder => $fiches->whereIn($modele->getKeyName(), $parmi->select($modele->getQualifiedKeyName())));
        }

        return method_exists($modele, 'getDeletedAtColumn')
            ? $regle->whereNull(ValeursLues::texte($modele->getDeletedAtColumn()))
            : $regle;
    }
```

#### 2.1.3 `app/Domain/Contacts/Models/Fournisseur.php` (réécrire)

Raison : le modèle passe à la société et pose le magasin de chaque écriture.

- `use BelongsToSociete, FigeLeNomDeSesAuteurs, HasFactory, Proposable, SoftDeletes;` (retirer `BelongsToMagasin`).
- Supprimer `REFUS_AUTRE_MAGASIN`. Ajouter :
  - `public const REFUS_AUTRE_SOCIETE = 'Ce fournisseur n\'est pas un fournisseur de la société.';`
  - `public const REFUS_HORS_D_UN_MAGASIN = 'Une fiche de fournisseur ne s\'écrit que dans un magasin de la société.';`
- `$fillable` reste celui d'aujourd'hui. `societe_id`, `cree_par`, `modifie_par`, `cree_dans_magasin_id` et `modifie_dans_magasin_id` n'y figurent jamais.
- `$casts` : ajouter `'cree_dans_magasin_id' => 'integer'` et `'modifie_dans_magasin_id' => 'integer'`.
- Docblock de la classe, à réécrire. Il dit :
  - le fournisseur de la société, proposé dans chacun de ses magasins ;
  - qui l'a créé et modifié, et dans quel magasin (magasin posé par `booted()` depuis le magasin actif) ;
  - la garde des magasins ouverts (`GardesDesCabinets::AUTEURS_DANS_UN_MAGASIN`, `MAGASIN_DE_L_AUTEUR`, `AUTEUR_DE_CHAQUE_ECRITURE`) ;
  - une fiche ne s'écrit que dans un magasin (refus `REFUS_HORS_D_UN_MAGASIN`) ;
  - le magasin de la fiche ne se montre jamais dans un magasin.

  Ajouter `@property int|null $cree_par`, `string|null $cree_par_nom`, `int|null $modifie_par`, `string|null $modifie_par_nom`, `int $cree_dans_magasin_id`, `int $modifie_dans_magasin_id`, `int $societe_id`, `string $nom`, `string|null $siret`, `-read Magasin $magasinDeCreation`, `-read Magasin $magasinDeLaDerniereModification`.
- Nouveau `booted()` :

```php
    /**
     * Chaque écriture de la fiche (création, modification, archivage par
     * noterSonAuteur() puis save(), restauration) se fait dans un magasin
     * de la société, qu'elle retient : celui de sa création, une fois, et
     * celui de sa dernière écriture. La garde des magasins ouverts y
     * contrôle son auteur (voir GardesDesCabinets::MAGASIN_DE_L_AUTEUR).
     * Hors d'un magasin (espace de la société, du cabinet, tâche sans
     * magasin), elle ne s'écrit pas.
     */
    protected static function booted(): void
    {
        static::saving(function (Fournisseur $fournisseur): void {
            $contexte = app(TenantContext::class);

            if (! $contexte->has()) {
                throw new LogicException(self::REFUS_HORS_D_UN_MAGASIN);
            }

            $magasin = CleDuModele::de($contexte->magasin());

            if (! $fournisseur->exists) {
                $fournisseur->setAttribute('cree_dans_magasin_id', $magasin);
            }

            $fournisseur->setAttribute('modifie_dans_magasin_id', $magasin);
        });
    }
```

  Vérifier que `TenantContext::has()` dit bien « un magasin est actif » (c'est son sens dans `MagasinPolicy::appartientAuMagasinActif()`). Si `FigeLeNomDeSesAuteurs` déclare déjà un `booted()`, utiliser plutôt `static::saving` dans un `bootFournisseur…` : le développeur lit le trait avant d'écrire.
- Nouvelles relations, pour l'espace de la société seulement (`Magasin` n'a aucun scope global) :

```php
    /**
     * @return BelongsTo<Magasin, $this>
     */
    public function magasinDeCreation(): BelongsTo
    {
        return $this->belongsTo(Magasin::class, 'cree_dans_magasin_id');
    }

    /**
     * @return BelongsTo<Magasin, $this>
     */
    public function magasinDeLaDerniereModification(): BelongsTo
    {
        return $this->belongsTo(Magasin::class, 'modifie_dans_magasin_id');
    }
```

- `noterSonAuteur()` et `colonnesAuNomFige()` ne changent pas.
- **Pas** de relation `facturesAchat()` sur `Fournisseur`. `FactureAchat` porte `MagasinScope` : une telle relation lue dans l'espace de la société échouerait, et lue dans un magasin ne donnerait que ce magasin sans le dire. Les lectures passent par le service du § 2.2.8.

#### 2.1.4 `app/Domain/Catalogue/Models/Produit.php` et `app/Domain/Achats/Models/FactureAchat.php`

Raison : ils portent désormais `societe_id`.
- Ajouter `PorteLaSocieteDeSonMagasin` à leurs `use` de traits, après `BelongsToMagasin`.
- `Produit` :
  - le docblock de `fournisseur()` (l.148) et le commentaire de la l.77 disent « un fournisseur de la société, celui du dernier achat validé dans ce magasin » ;
  - `rattacherAuFournisseur()` (l.267) ne change pas de code (la clé composée garde la société).
- `FactureAchat::fournisseur()` (l.153) reste `belongsTo(Fournisseur::class)->withTrashed()` ; son docblock dit « un fournisseur de la société ».
- Ajouter `@property int $societe_id` aux deux.
- Fabriques des tests (`database/factories/`), relues une à une :
  - `ProduitFactory` et `FactureAchatFactory` : aucun changement de code. Le hook `creating` du trait pose `societe_id` depuis le magasin actif, comme `BelongsToMagasin` pose `magasin_id`. `ProduitFactory::faireEntrerLeStockDeDepart()` écrit l'inventaire et ses lignes par `forceFill(['magasin_id' => …])`, tables qui ne changent pas.
  - `FournisseurFactory` : aucun changement de `definition()`. Les hooks posent `societe_id` (`BelongsToSociete`), `cree_dans_magasin_id` et `modifie_dans_magasin_id` (`Fournisseur::booted()`). Compléter son docblock de classe : « Un fournisseur est de la société et ne s'écrit que dans un de ses magasins (voir Fournisseur::booted()) : la fabrique s'appelle avec un magasin actif ; un test de l'espace de la société crée d'abord ses fournisseurs dans un magasin (runAs). »
  - `AvoirFournisseurFactory` : aucun changement.
  - Aucun test n'appelle `Fournisseur::factory()` avec `magasin_id` (313 appels relus, `grep -rn "Fournisseur::factory()" tests`) : rien à réécrire.

#### 2.1.5 `app/Domain/Tenancy/Models/Magasin.php`

Raison : la relation `fournisseurs()` ne servait qu'à la création que Filament faisait par la relation du magasin. `CreateFournisseur` surcharge `handleRecordCreation()`, et la ressource ne sera plus limitée au magasin (§ 2.4.1).
- Supprimer la méthode `fournisseurs()` (l.939-945).
- Réécrire le docblock de `clients()` (l.922-931) sans les fournisseurs : « clients() et services() servent aux créations que Filament enregistre lui-même (CreateClient et la fenêtre « Nouveau » de ManageServices)… ».
- `grep -rn "fournisseurs()" app tests database` doit ensuite ne plus rien trouver.

#### 2.1.6 `app/Domain/Cabinets/Support/GardesDesCabinets.php`

Raison : la garde lit le magasin de l'écriture dans `magasin_id`, que `fournisseurs` n'a plus. Elle doit lire `cree_dans_magasin_id` pour `cree_par` et `modifie_dans_magasin_id` pour `modifie_par`. Elle ne doit jamais laisser passer un magasin introuvable.

(a) Nouvelle constante publique, après `AUTEUR_DE_CHAQUE_ECRITURE` :

```php
    /**
     * Les tables de AUTEURS_DANS_UN_MAGASIN qui ne sont pas des tables d'un
     * magasin : pour chaque colonne qui nomme un compte, la colonne du
     * magasin où ce compte a écrit. Une fiche de fournisseur est de la
     * société (voir Fournisseur) et retient le magasin de sa création et
     * celui de sa dernière écriture. Toute autre table lit magasin_id.
     */
    public const MAGASIN_DE_L_AUTEUR = [
        'fournisseurs' => ['cree_par' => 'cree_dans_magasin_id', 'modifie_par' => 'modifie_dans_magasin_id'],
    ];
```

(b) Nouvelle constante privée, après `A_CHAQUE_ECRITURE` :

```php
    /**
     * Le séparateur, dans un argument du déclencheur, entre la colonne du
     * compte et celle de son magasin (voir MAGASIN_DE_L_AUTEUR).
     */
    private const COLONNE_DU_MAGASIN = ':';
```

(c) Docblock de `AUTEURS_DANS_UN_MAGASIN` : remplacer « Une fiche de fournisseur nomme qui l'a créée et qui l'a modifiée, archivée ou restaurée en dernier » par « Une fiche de fournisseur, de la société, nomme qui l'a créée et qui l'a modifiée, archivée ou restaurée en dernier, et le magasin où chacun l'a fait (voir MAGASIN_DE_L_AUTEUR) ». Le tableau lui-même ne change pas.

(d) `poserLaFonctionDesMagasinsOuverts()`. La fonction `compte_ouvre_le_magasin` ne change pas. La fonction de garde devient :

```php
        $connexion->unprepared('CREATE OR REPLACE FUNCTION garde_'.self::MAGASINS_OUVERTS.'() RETURNS trigger LANGUAGE plpgsql '.DeclencheursDeProtection::CHEMIN_DE_RECHERCHE.' AS $$ DECLARE argument text; colonne text; magasin text; compte bigint; BEGIN '
            .'FOREACH argument IN ARRAY TG_ARGV LOOP '
            ."colonne := split_part(ltrim(argument, '".self::A_CHAQUE_ECRITURE."'), '".self::COLONNE_DU_MAGASIN."', 1); "
            ."magasin := COALESCE(NULLIF(split_part(ltrim(argument, '".self::A_CHAQUE_ECRITURE."'), '".self::COLONNE_DU_MAGASIN."', 2), ''), 'magasin_id'); "
            ."IF TG_OP = 'UPDATE' AND left(argument, 1) <> '".self::A_CHAQUE_ECRITURE."' AND (to_jsonb(OLD) ->> colonne) IS NOT DISTINCT FROM (to_jsonb(NEW) ->> colonne) THEN CONTINUE; END IF; "
            .'compte := (to_jsonb(NEW) ->> colonne)::bigint; '
            ."IF compte IS NOT NULL AND TG_TABLE_NAME <> 'telechargements_documents' AND NOT (to_jsonb(NEW) ? magasin) "
            ."THEN RAISE EXCEPTION '%', ".self::message(self::MAGASINS_OUVERTS, 'la colonne du magasin de l\'auteur manque à cette table').'; END IF; '
            ."IF compte IS NOT NULL AND (CASE WHEN TG_TABLE_NAME = 'telechargements_documents' THEN EXISTS (SELECT 1 FROM jsonb_array_elements_text(to_jsonb(NEW) -> 'magasins') choisi WHERE compte_ouvre_le_magasin(compte, choisi::bigint) = FALSE) ELSE compte_ouvre_le_magasin(compte, (to_jsonb(NEW) ->> magasin)::bigint) = FALSE END) "
            ."THEN RAISE EXCEPTION '%', ".self::message(self::MAGASINS_OUVERTS, 'un compte d\'un cabinet d\'expertise comptable ou un expert-comptable de la société n\'agit que dans un magasin que le client lui ouvre').'; END IF; '
            .'END LOOP; RETURN NEW; END $$');
```

Pourquoi garder `= FALSE` : `compte_ouvre_le_magasin` rend NULL pour un compte ou un magasin inconnus. La clé étrangère de la colonne refuse alors la ligne, avec son propre code (23503), que des tests existants attendent. Un magasin nul ne passe pas davantage, la colonne étant NOT NULL : la contrainte se contrôle après le déclencheur BEFORE, et la ligne est refusée. Le seul trou serait une colonne de magasin mal nommée dans un argument : `to_jsonb(NEW) ->> 'faute'` serait toujours NULL et la garde ne refuserait plus jamais rien. Deux protections le ferment :
- le nouveau `RAISE` sur `NOT (to_jsonb(NEW) ? magasin)` ;
- le contrôle PHP du point (e), à la pose.

(e) `poserLesMagasinsOuverts()` devient :

```php
    public static function poserLesMagasinsOuverts(string $table): void
    {
        $colonnes = self::AUTEURS_DANS_UN_MAGASIN[$table];
        $aChaqueEcriture = self::AUTEUR_DE_CHAQUE_ECRITURE[$table] ?? null;
        $magasins = self::MAGASIN_DE_L_AUTEUR[$table] ?? [];
        $moments = $aChaqueEcriture === null ? 'INSERT OR UPDATE OF '.implode(', ', $colonnes) : 'INSERT OR UPDATE';

        foreach ($colonnes as $colonne) {
            $magasin = $magasins[$colonne] ?? 'magasin_id';

            if (! Schema::hasColumn($table, $colonne) || ($table !== 'telechargements_documents' && ! Schema::hasColumn($table, $magasin))) {
                throw new LogicException("La garde des magasins ouverts de {$table} lit {$colonne} et {$magasin}, que la table n'a pas.");
            }
        }

        $arguments = array_map(
            fn (string $colonne): string => ($colonne === $aChaqueEcriture ? self::A_CHAQUE_ECRITURE : '').$colonne.(isset($magasins[$colonne]) ? self::COLONNE_DU_MAGASIN.$magasins[$colonne] : ''),
            $colonnes,
        );

        DB::connection()->unprepared('CREATE TRIGGER '.self::MAGASINS_OUVERTS." BEFORE {$moments} ON {$table} FOR EACH ROW EXECUTE FUNCTION garde_".self::MAGASINS_OUVERTS."('".implode("', '", $arguments)."')");
    }
```

Ajouter les `use Illuminate\Support\Facades\Schema;` et `use LogicException;` s'ils manquent. Le docblock de `poserLesMagasinsOuverts()` ajoute une phrase : « Sur une table de MAGASIN_DE_L_AUTEUR, chaque compte se contrôle dans le magasin de sa colonne ; la pose refuse une colonne absente. »

Le déclencheur posé sur `fournisseurs` a pour arguments `('cree_par:cree_dans_magasin_id', '*modifie_par:modifie_dans_magasin_id')`. Celui des autres tables ne change pas (`('cree_par')`, etc.).

#### 2.1.7 `app/Domain/Tenancy/Isolation/ReglesDIsolation.php`

- `PORTEES` : `'fournisseurs' => self::SOCIETE,` (l.118).
- `DECLENCHEURS['fournisseurs']` reste `['magasins_ouverts_a_l_expert_comptable']`.
- Nouveau texte de règle, avec les autres `REGLE_*` :

```php
    public const REGLE_CLES_DE_SOCIETE = 'Protocole de rigueur, point 2 : toute référence d\'une table d\'un magasin vers une fiche de sa société (le fournisseur d\'un achat ou d\'un produit) est une clé composée (societe_id, …) vers une unicité (societe_id, id).';
```

  La question Q5 propose d'écrire cette règle dans CLAUDE.md, point 2, « Clés ». Si l'éditeur dit non, le texte cite « Produit : chaque société est strictement isolée des autres » à la place.

#### 2.1.8 `app/Domain/Tenancy/Isolation/ControlesDeLaBase.php`

(a) `magasinsDansLeurSociete()` (l.97). Raison : cette méthode ne regarde aujourd'hui que la colonne `magasin_id` des tables de société. Elle doit regarder toute colonne qui vise `magasins` depuis une table qui porte `societe_id` : `cree_dans_magasin_id`, `modifie_dans_magasin_id`, ainsi que `magasin_id` de `produits` et `factures_achat`. Réécrire :

```php
    /**
     * Une ligne qui porte sa société et vise un magasin (sa colonne
     * magasin_id, ou le magasin d'une écriture d'une fiche de société,
     * voir GardesDesCabinets::MAGASIN_DE_L_AUTEUR) vise un magasin de sa
     * société.
     */
    public function magasinsDansLeurSociete(): ResultatDUnControle
    {
        $resultat = new ResultatDUnControle('Magasin dans la société de la ligne', self::COUCHE);

        foreach ($this->schema->clesEtrangeres() as $cle) {
            $table = $cle['table'];
            $rang = array_search('id', $cle['colonnes_visees'], true);

            if ($cle['visee'] !== 'magasins' || $table === 'magasins' || $rang === false || ! $this->schema->aLaColonne($table, 'societe_id')) {
                continue;
            }

            $colonne = $cle['colonnes'][$rang];
            $identifiant = $this->identifiant($table, 't');
            $resultat->compter($this->compter("select count(*) as nombre from {$table} t where t.{$colonne} is not null"));

            foreach ($this->base->select("select {$identifiant} as identifiant, t.societe_id as attendu, m.societe_id as trouve from {$table} t join magasins m on m.id = t.{$colonne} where m.societe_id <> t.societe_id") as $ligne) {
                $champs = SchemaDeLaBase::champsDe($ligne);
                $resultat->signaler($table, self::texteDe($champs, 'identifiant'), $colonne, 'un magasin de la société n° '.self::texteDe($champs, 'attendu'), 'un magasin de la société n° '.self::texteDe($champs, 'trouve'), ReglesDIsolation::REGLE_SOCIETES);
            }
        }

        return $resultat;
    }
```

Aucune couverture d'aujourd'hui ne doit se perdre. Les colonnes contrôlées sont l'**union** de deux ensembles :
1. la colonne `magasin_id` de toute table qui porte `societe_id`, de société comme de magasin, même sans clé étrangère : c'est ce que fait le code d'aujourd'hui pour les tables de société ;
2. toute colonne qui vise `magasins (id)` par une clé étrangère depuis une table qui porte `societe_id`.

Le développeur écrit d'abord la liste des paires `[table, colonne]` des deux ensembles, puis la dédoublonne par `"{$table}.{$colonne}"`. Une table qui a une clé simple `magasin_id → magasins (id)` **et** une clé composée `(societe_id, magasin_id) → magasins (societe_id, id)`, comme `produits` et `factures_achat`, n'est ainsi comptée et signalée qu'une fois. Le test l.194 (`test_un_magasin_d_une_autre_societe_dans_une_ligne_d_une_societe_est_signale_par_la_base`) garde son attente, et le libellé du signalement reste celui d'aujourd'hui.

(b) `comptesCites()` (l.187). Raison : pour `fournisseurs`, le membre cité doit être un membre du magasin de **son** écriture. Remplacer `$magasin = $this->magasinDe($table, 't');` par :

```php
            $colonneDuMagasin = GardesDesCabinets::MAGASIN_DE_L_AUTEUR[$table][$colonne] ?? null;
            $magasin = $colonneDuMagasin !== null ? "t.{$colonneDuMagasin}" : $this->magasinDe($table, 't');
```

Ajouter la phrase correspondante au docblock : « dans une fiche de société qui retient le magasin de chaque écriture, son auteur membre est un membre de ce magasin ».

(c) `clesComposees()` (l.393). Raison : accepter le patron société → magasin avec une autre colonne que `magasin_id`, et exiger le nouveau patron magasin → société. Le corps de la boucle devient :

```php
            if ($portee === ReglesDIsolation::MAGASIN && ReglesDIsolation::porteeDe($visee) === ReglesDIsolation::MAGASIN) {
                // inchangé
            }

            if ($portee === ReglesDIsolation::SOCIETE && $visee === 'magasins' && $table !== 'magasins') {
                $resultat->compter(1);

                if (! self::estUneCleDeSaSociete($associees)) {
                    $resultat->signaler($table, $cle['nom'], implode(', ', $cle['colonnes']), '(societe_id, magasin) vers magasins (societe_id, id)', '('.implode(', ', $cle['colonnes']).') vers magasins ('.implode(', ', $cle['colonnes_visees']).')', ReglesDIsolation::REGLE_CLES_COMPOSEES);
                }
            }

            if ($portee === ReglesDIsolation::MAGASIN && ReglesDIsolation::porteeDe($visee) === ReglesDIsolation::SOCIETE && ! in_array($visee, ['users', 'magasins'], true)) {
                $resultat->compter(1);

                if (! self::estUneCleDeSaSociete($associees)) {
                    $resultat->signaler($table, $cle['nom'], implode(', ', $cle['colonnes']), "(societe_id, …) vers {$visee} (societe_id, id)", '('.implode(', ', $cle['colonnes']).") vers {$visee} (".implode(', ', $cle['colonnes_visees']).')', ReglesDIsolation::REGLE_CLES_DE_SOCIETE);
                }
            }
```

avec, en bas de la classe :

```php
    /**
     * Une clé (societe_id, x) vers (societe_id, id) : la ligne visée est de
     * la société de la ligne qui la vise.
     *
     * @param  array<string, string>  $associees  colonne de la ligne => colonne visée
     */
    private static function estUneCleDeSaSociete(array $associees): bool
    {
        return count($associees) === 2 && ($associees['societe_id'] ?? null) === 'societe_id' && in_array('id', $associees, true);
    }
```

Le texte attendu du deuxième signalement passe de `'(societe_id, magasin_id) vers magasins (societe_id, id)'` à `'(societe_id, magasin) vers magasins (societe_id, id)'`. Aucun test ne cite l'ancien texte (vérifié par `grep -rn "vers magasins (societe_id, id)" tests`, qui ne rend rien) ; le signalement est prouvé par `VerificationDeLIsolationTest` n° 9 (§ 6.2). Le docblock de la méthode ajoute le troisième patron.

(d) `referencesEntreLignes()` ne change pas. Elle compare déjà, pour toute clé, la société de la ligne (`t.societe_id` dès que la table a cette colonne) à celle de la ligne visée, et le magasin seulement quand les deux tables en ont un. `fournisseurs` n'a pas de `magasin_id`, donc aucun contrôle de magasin pour la clé d'un produit vers son fournisseur, ce qui est le comportement voulu.

#### 2.1.9 `app/Domain/Tenancy/Isolation/ControlesDeLApplication.php`

(a) `lecturesDuMagasin()` (l.215) : ajouter, après `'produits'` :

```php
            'fournisseurs' => [fn (): iterable => $ids(Fournisseur::query()), $this->ids('select id from fournisseurs where societe_id = (select societe_id from magasins where id = ?) and deleted_at is null order by id', [$id])],
```

Son docblock ajoute : « les fournisseurs non archivés de la société du magasin, proposés dans chacun de ses magasins ».

(b) Partie société de `controlerLeCompte()` (l.186-189), dans le `runAsSociete` : ajouter :

```php
            $this->comparer($resultat, 'fournisseurs', $compte, null, ValeursLues::entiers(Fournisseur::query()->orderBy('id')->pluck('id')), $this->ids('select id from fournisseurs where societe_id = ? and deleted_at is null order by id', [$compte->societe_id]));
```

Pour un compte d'un cabinet, la société posée est le cabinet, qui n'a aucun fournisseur : les deux côtés sont vides, ce qui est juste.

(c) `use App\Domain\Contacts\Models\Fournisseur;`.

#### 2.1.10 `app/Providers/AppServiceProvider.php` (l.524-606)

Raison : la règle « exists » d'un Select de relation n'est ajoutée qu'aux modèles qui ont `regleExisteDansLeMagasin`. Passé à la société, le choix du fournisseur d'une facture d'achat perdrait sa règle, et une requête Livewire forgée y ferait passer le fournisseur d'une autre société. La base le refuserait encore par la clé composée, mais avec une erreur technique.
- Renommer `limiterLesChoixAuMagasin()` en `limiterLesChoixASaPortee()` et `regleDuChoixDansLeMagasin()` en `regleDuChoixDansSaPortee()`, puis remplacer tous les appels et les mentions dans les commentaires (`grep -rn "limiterLesChoixAuMagasin\|regleDuChoixDansLeMagasin" app tests`).
- Le corps de `regleDuChoixDansSaPortee()` :

```php
    private static function regleDuChoixDansSaPortee(Select $component): ?Exists
    {
        $relation = $component->getRelationship();

        if (! $relation instanceof BelongsTo) {
            return null;
        }

        $modele = $relation->getRelated()::class;
        $fiche = $relation->getParent();
        $methode = match (true) {
            method_exists($modele, 'regleExisteDansLeMagasin') => 'regleExisteDansLeMagasin',
            method_exists($modele, 'regleExisteDansLaSociete') => 'regleExisteDansLaSociete',
            default => null,
        };

        if ($methode === null
            || ($fiche->exists && ValeurSimple::enTexte($component->getState()) === ValeurSimple::enTexte($fiche->getOriginal($relation->getForeignKeyName())))) {
            return null;
        }

        $parmi = in_array(Proposable::class, class_uses_recursive($modele), true) ? $modele::query()->scopes(['proposables']) : null;

        return ValeursLues::instance($modele::{$methode}($parmi), Exists::class);
    }
```

  Si Larastan refuse l'appel dynamique `$modele::{$methode}()`, écrire les deux branches avec `is_a($modele, …)`, ou faire une méthode de `match` qui appelle chaque méthode directement. Jamais de `@phpstan-ignore`.
- Les docblocks des deux méthodes disent « un modèle de magasin (BelongsToMagasin) ou de société (BelongsToSociete) ».
- Le seul Select de relation vers un modèle de société est aujourd'hui celui du fournisseur d'une facture d'achat (`grep -rnE "relationProposable\(|->relationship\(" app/Filament`). Le filtre `SelectFilter` de `ProduitResource` n'est pas un Select de formulaire avec relation.

#### 2.1.11 `app/Domain/Contacts/Concerns/Proposable.php`

Docblock : « Une fiche choisie dans un formulaire se valide avec BelongsToMagasin::regleExisteDansLeMagasin() ou BelongsToSociete::regleExisteDansLaSociete() » et « À utiliser avec BelongsToMagasin ou BelongsToSociete, et SoftDeletes ». Le code ne change pas.

#### 2.1.12 `app/Policies/MagasinPolicy.php` et `app/Policies/FournisseurPolicy.php`

Raison : la policy compare aujourd'hui `magasin_id` au magasin actif, et refuserait tout fournisseur. Ajouter dans `MagasinPolicy` :

```php
    /**
     * Pour une fiche de la société proposée dans chacun de ses magasins (un
     * fournisseur) : un magasin est actif et la fiche est de sa société.
     * Les droits du compte se lisent ensuite dans ce magasin.
     */
    protected function appartientALaSocieteDuMagasinActif(Model $model): bool
    {
        $contexte = app(TenantContext::class);

        return $contexte->has() && $model->getAttribute('societe_id') === CleDuModele::de($contexte->societe());
    }
```

Dans `FournisseurPolicy`, `view`, `update`, `delete` et `restore` appellent `appartientALaSocieteDuMagasinActif($fournisseur)` au lieu de `appartientAuMagasinActif($fournisseur)`. Le docblock de la classe le dit. `MagasinPolicy` reste la base de toutes les policies : son docblock ajoute la nouvelle méthode.

#### 2.1.13 `app/Domain/Achats/Actions/CreerFactureAchatAction.php` et `ModifierFactureAchatAction.php`

- Création, l.108 : `$fournisseur = Fournisseur::relueDansLaSociete($fournisseur, Fournisseur::REFUS_AUTRE_SOCIETE);`. Le docblock de la classe dit « le fournisseur relu dans la société active (voir BelongsToSociete::relueDansLaSociete()) ».
- Modification, l.168-169 : `Fournisseur::withTrashed()->whereKey(...)->sharedLock()->first() ?? throw new LogicException(Fournisseur::REFUS_AUTRE_SOCIETE);`. Le scope de société filtre déjà ; seul le message change.
- `ValiderFactureAchatAction` l.152-156 ne change pas (verrou partagé ; refus d'un fournisseur archivé, avec son message).
- `CreateFactureAchat.php` l.31 et `EditFactureAchat.php` l.57 : seulement les commentaires, s'ils parlent du magasin.

### 2.2 Partie P2 — Actions, journal d'audit, lectures hors du magasin

Le changement de schéma de P1 force une partie de cette section : **§ 2.2.4 et § 2.2.9 à 2.2.12 se font dans P1** (§ 7), sans quoi la CI de P1 serait rouge (message du doublon, graphiques, propositions des charges, lectures relues). P2 garde § 2.2.1 à 2.2.3 et § 2.2.5 à 2.2.8 (journal d'audit et service des achats d'un fournisseur).

#### 2.2.1 `app/Domain/Contacts/Actions/CreerUneFicheAction.php`

Raison : la création d'un fournisseur s'inscrit au journal d'audit. Le verrou de la société, que toute entrée du journal prend, se pose en tête de transaction, dans l'ordre des verrous de l'application : société, puis magasin, puis auteur (voir `Societe::verrouillerAvantSonJournalDAudit()`, `CreerFactureAchatAction` l.105).
- Injecter `private readonly JournalAudit $journalAudit` (`App\Domain\Tenancy\Services\JournalAudit`).
- En tête de la transaction, avant le verrou du magasin :

```php
                $magasin = app(TenantContext::class)->magasin();

                if ($classe === Fournisseur::class) {
                    Societe::verrouillerAvantSonJournalDAudit(ValeurSimple::enEntier($magasin->getAttribute('societe_id')));
                }

                Magasin::query()->whereKey($magasin->getKey())->sharedLock()->firstOrFail()->verifierQuIlEstOuvert();
```

- Après la création, dans le même `pendant` ou juste après lui, mais dans la transaction :

```php
                if ($fiche instanceof Fournisseur) {
                    $this->journalAudit->inscrire(ActionAuditee::FournisseurCree, $compte, $magasin, null, $fiche->only(Fournisseur::CHAMPS_AUDITES), $fiche);
                }
```

- Docblock : ajouter « la création d'un fournisseur, fiche de la société, s'inscrit au journal d'audit, dans la chaîne du magasin où elle se fait » et « un SIRET de fournisseur qu'une autre personne vient d'enregistrer dans la société ».

`Fournisseur::CHAMPS_AUDITES` est une nouvelle constante publique du modèle, **écrite dans P1** avec le reste de `Fournisseur.php` (§ 7), pour que P2 ne touche pas ce fichier :

```php
    /**
     * Ce que le journal d'audit retient d'une création ou d'une
     * modification de la fiche (voir ActionAuditee::FournisseurCree et
     * FournisseurModifie) : son identité et ses coordonnées.
     *
     * @var list<string>
     */
    public const CHAMPS_AUDITES = ['nom', 'siret', 'numero_tva', 'adresse', 'complement_adresse', 'code_postal', 'ville', 'pays', 'telephone', 'email'];
```

`$fillable` peut s'écrire `protected $fillable = self::CHAMPS_AUDITES;` : c'est la même liste, et une seule source vaut mieux que deux. Si une forme constante dans `$fillable` déplaît à Larastan, garder deux listes identiques et un test qui les compare.

#### 2.2.2 `app/Domain/Contacts/Actions/ModifierUneFicheAction.php`

- Injecter `JournalAudit`.
- En tête de transaction, avant le registre fiscal et le magasin, pour un fournisseur seulement : `Societe::verrouillerAvantSonJournalDAudit(...)`, comme au § 2.2.1. Pour un produit, le registre fiscal ne se verrouille jamais en même temps qu'un fournisseur : les deux branches s'excluent.
- La relecture sous verrou (`$fiche->newQueryWithoutScope(SoftDeletingScope::class)->whereKey(...)->lockForUpdate()->first()`) passe par `SocieteScope` pour un fournisseur. Une fiche d'une autre société est donc introuvable (`REFUS_INTROUVABLE`). Celle d'un autre magasin de la même société se modifie : c'est le changement voulu.
- Pour un fournisseur, remplacer la ligne d'écriture par :

```php
                $avant = $relue instanceof Fournisseur ? $relue->only(Fournisseur::CHAMPS_AUDITES) : [];
                $this->operateur->pendant($compte, fn (): bool => ($relue instanceof Fournisseur ? $relue->noterSonAuteur($compte) : $relue)->fill($corrections)->save());

                if ($relue instanceof Fournisseur) {
                    $this->journalAudit->inscrireLesChangements(ActionAuditee::FournisseurModifie, $compte, $magasin, $avant, $relue->only(Fournisseur::CHAMPS_AUDITES), $relue);
                }
```

  `inscrireLesChangements()` n'inscrit rien quand aucun champ retenu n'a changé (retour `null`).
- Docblock : ajouter le verrou de la société pour un fournisseur et l'inscription au journal d'audit ; remplacer « une fiche qui n'est plus dans le magasin » par « une fiche qui n'est plus dans le magasin, ou, pour un fournisseur, dans la société ».

#### 2.2.3 `app/Domain/Contacts/Actions/ArchiverUneFicheAction.php`

- Injecter `JournalAudit`.
- Dans `sousVerrou()`, en tête de transaction, pour un fournisseur : `Societe::verrouillerAvantSonJournalDAudit(...)`.
- La relecture `$fiche::withTrashed()->whereKey(...)->lockForUpdate()->first()` passe par `SocieteScope` pour un fournisseur.
- Après `$geste($relue)`, dans le `pendant` :

```php
                if ($relue instanceof Fournisseur) {
                    $this->journalAudit->inscrire($question === 'delete' ? ActionAuditee::FournisseurArchive : ActionAuditee::FournisseurRestaure, $compte, $magasin, null, $relue->only(['nom', 'siret']), $relue);
                }
```

  La closure doit recevoir `$magasin` et `$question` par `use`.
- `noterSonAuteur($compte)->save()`, qui précède `delete()`, pose aussi `modifie_dans_magasin_id` (hook `saving`, § 2.1.3). `delete()` (SoftDeletes) ne déclenche pas `saving`, mais le `save()` d'avant l'a fait. Un `save()` sans changement (même auteur, même magasin) n'écrit rien. Le `UPDATE` de `deleted_at` passe alors la garde avec l'auteur et le magasin déjà enregistrés, ce qui est juste.
- `REFUS_INTROUVABLE` (« Cette fiche n'existe pas dans ce magasin. ») ne change pas. Pour un fournisseur d'une autre société, il dit la vérité vue du magasin, sans rien révéler.
- Docblock : « l'archivage et la restauration d'un fournisseur valent pour toute la société et s'inscrivent au journal d'audit ».

#### 2.2.4 `app/Domain/Contacts/Support/DoublonDUneFiche.php`

`SIRET_PRIS` devient : `'Ce SIRET est déjà celui d\'un autre fournisseur de la société, peut-être archivé : affichez les fournisseurs archivés pour le restaurer.'`. La correspondance se fait par classe de modèle et ne change pas. Le docblock parle de l'index `(societe_id, siret)`.

#### 2.2.5 `app/Domain/Tenancy/Enums/ActionAuditee.php`

- Quatre cas, après `InventaireOuvertureValide` :
  - `FournisseurCree = 'fournisseur_cree'`
  - `FournisseurModifie = 'fournisseur_modifie'`
  - `FournisseurArchive = 'fournisseur_archive'`
  - `FournisseurRestaure = 'fournisseur_restaure'`
- `getLabel()` : « Fournisseur créé », « Fournisseur modifié », « Fournisseur archivé », « Fournisseur restauré ».
- `categorie()` : rien à ajouter, `default => CategorieAudit::Operations` (conservation de 10 ans des opérations).
- `champsAudites()` :
  - `self::FournisseurCree, self::FournisseurModifie => Fournisseur::CHAMPS_AUDITES,`
  - `self::FournisseurArchive, self::FournisseurRestaure => ['nom', 'siret'],`
- Ajouter le cas à **chaque** `match ($this)` qui n'a pas de `default` (l.153, l.285, l.313, et tout autre que donne `grep -n "match (\$this)"`).

#### 2.2.6 `app/Domain/Tenancy/Support/NomsPolymorphes.php`

Ajouter `'fournisseur' => Fournisseur::class,` (dans l'ordre alphabétique du tableau). La cible d'une entrée du journal d'audit s'enregistre sous ce nom. `ControlesDeLaBase::referencesPolymorphes()` contrôle alors que la cible est de la même société, `fournisseurs` n'ayant pas de magasin.

#### 2.2.7 `app/Filament/Concerns/AfficheLeJournalDAudit.php`

`OBJETS` : ajouter `Fournisseur::class => 'Fournisseur',`.

#### 2.2.8 Nouveau service `app/Domain/Achats/Services/AchatsChezUnFournisseur.php`

Raison : les deux fiches (I2 dans un magasin, I5 dans l'espace de la société) lisent les achats et les avoirs d'un fournisseur. Les lectures du magasin passent par `MagasinScope`. Celles de la société sont explicites, filtrées et limitées aux colonnes nommées (§ 3).

```php
/**
 * Les achats et les avoirs fournisseur d'un fournisseur de la société.
 *
 * - dansLeMagasin() : dans le magasin actif seulement (MagasinScope), pour
 *   la fiche du fournisseur dans ce magasin (voir ViewFournisseur) : rien
 *   n'y dit qu'un autre magasin achète chez lui.
 * - parMagasin() : pour le propriétaire, dans l'espace de la société (voir
 *   FournisseursDeLaSociete), un total par magasin de la société, lu par
 *   des requêtes filtrées par la société et limitées aux colonnes nommées ;
 *   seuls les achats validés et les avoirs émis comptent, en centimes
 *   additionnés dans le code.
 */
final class AchatsChezUnFournisseur
{
    public function __construct(private readonly CalculateurLigne $calculateur) {}

    /**
     * @return array{achats: list<array{id: int, numero: string|null, numero_fournisseur: string|null, jour: string|null, statut: StatutFactureAchat, ht: int, ttc: int}>, avoirs: list<array{id: int, numero: string|null, numero_fournisseur: string|null, jour: string|null, statut: StatutAvoirFournisseur, ht: int, ttc: int}>}
     */
    public function dansLeMagasin(Fournisseur $fournisseur): array

    /**
     * @return list<array{magasin: Magasin, achats: int, achats_ht: int, avoirs: int, avoirs_ht: int, dernier_achat: string|null}>
     */
    public function parMagasin(Societe $societe, Fournisseur $fournisseur): array
}
```

Corps attendus :

`dansLeMagasin()` :
- Achats : `FactureAchat::query()->where('fournisseur_id', $fournisseur->getKey())->orderByDesc('date_facture')->orderByDesc('id')->get(['id', 'numero', 'numero_fournisseur', 'date_facture', 'date_validation', 'statut', 'total_ht', 'total_ttc'])`. `MagasinScope` limite au magasin actif. Brouillons compris : la fiche les montre, en gris, avec leur état.
- Avoirs fournisseur : `AvoirFournisseur::query()->whereHas('factureAchat', fn (Builder $achats): Builder => $achats->where('fournisseur_id', $fournisseur->getKey()))->orderByDesc('id')->get([...])`, avec les colonnes équivalentes : numéro, n° de l'avoir du fournisseur, jour, statut, `total_ht`, `total_ttc`. Le développeur lit les noms réels des colonnes dans la migration `create_avoirs_fournisseur_table`.
- `jour` : `date_facture`, ou, quand elle manque (achat reçu par l'API), le jour de `date_validation` dans le calendrier du magasin. On reprend exactement la règle de `DocumentsDeLaPeriode`, qui classe un tel achat au jour de sa validation : le développeur cherche la méthode qui le fait et la réutilise, sans recopier un calcul de fuseau (seule la classe `Calendrier` connaît un fuseau).
- `ht`, `ttc` : `$this->calculateur->enCentiemes($facture->total_ht)`, etc.

`parMagasin()` :
- Les magasins : `Magasin::query()->where('societe_id', CleDuModele::de($societe))->orderBy('nom')->orderBy('id')->get(['id', 'societe_id', 'nom', …colonnes que le calendrier du magasin demande])`. Tous les magasins de la société, ouverts, fermés ou cédés : la fiche les liste tous (une ligne grise quand rien n'y compte).
- Achats validés :

```php
FactureAchat::query()->withoutGlobalScope(MagasinScope::class)
    ->where('societe_id', CleDuModele::de($societe))
    ->where('fournisseur_id', $fournisseur->getKey())
    ->where('statut', StatutFactureAchat::Validee)
    ->get(['id', 'magasin_id', 'total_ht', 'date_facture', 'date_validation'])
```

- Avoirs émis :

```php
AvoirFournisseur::query()->withoutGlobalScope(MagasinScope::class)
    ->whereIn('magasin_id', $magasins->modelKeys())
    ->where('statut', StatutAvoirFournisseur::Emise)
    ->whereIn('facture_achat_id', FactureAchat::query()->withoutGlobalScope(MagasinScope::class)->select('id')->where('societe_id', CleDuModele::de($societe))->where('fournisseur_id', $fournisseur->getKey()))
    ->get(['id', 'magasin_id', 'total_ht'])
```

- Sommes en centimes dans le code (`enCentiemes`), jamais `sum()` en base. `dernier_achat` : le jour le plus récent des achats validés du magasin (même règle de jour que plus haut).
- Le fournisseur reçu est relu d'abord : `Fournisseur::query()->withoutGlobalScope(SocieteScope::class)->where('societe_id', CleDuModele::de($societe))->withTrashed()->whereKey($fournisseur->getKey())->firstOrFail()`. Dans l'espace de la société, `SocieteScope` vaut déjà la société de l'espace ; la relecture explicite protège un appel hors de ce contexte.

#### 2.2.9 `app/Domain/TableauDeBord/Services/AchatsDuTableauDeBord.php` (l.194-208)

`nomsDesFournisseurs()` lit `DB::table('fournisseurs')` hors de tout scope. Elle filtre aujourd'hui par `magasin_id`, colonne qui n'existe plus. Nouvelle requête :

```php
        $societes = array_values(array_unique(array_map(static fn (Magasin $magasin): int => ValeurSimple::enEntier($magasin->getAttribute('societe_id')), $magasins->all())));

        foreach (DB::table('fournisseurs')->whereIn('societe_id', $societes)->whereIn('id', $fournisseurs)->get(['id', 'nom']) as $fournisseur) {
```

Docblock : « les noms des fournisseurs de la société de ces magasins, ceux que leurs achats désignent seulement, sans autre colonne ». Les identifiants viennent des achats des magasins du périmètre, déjà contrôlés par `$perimetre->exiger()` : aucun nom d'un fournisseur sans achat dans ces magasins ne sort.

#### 2.2.10 `app/Domain/TableauDeBord/Services/SeriesDesGraphiques.php`

- `achatsParFournisseur()` (l.500) : un fournisseur de la société peut être acheté par plusieurs magasins. Son total réunit les magasins du périmètre, et son libellé ne nomme plus de magasin. Écrire `'magasin' => null` dans `$parFournisseur[...]` et `$classes[...]`.
- `classement()` (l.674) : le type des classes devient `array{libelle: string, magasin: int|null, valeur: int}` (PHPDoc de la méthode). Le libellé devient `$classe['libelle'].($plusieurs && $classe['magasin'] !== null ? ' · '.$noms[$classe['magasin']] : '')`. Les classements des produits et des clients gardent leur magasin, un produit et un client étant d'un magasin.
- Docblock de `achatsParFournisseur()` : « un fournisseur de la société, ses achats additionnés sur les magasins comptés ».

#### 2.2.11 `app/Filament/PageDesCharges.php` (l.1599-1620)

`fournisseursProposes()` lit les fournisseurs d'une société qui peut ne pas être celle du contexte. Dans l'espace d'un cabinet, la société posée est le cabinet. La lecture contourne donc `SocieteScope` et filtre explicitement :

```php
        $deLaSociete = ValeursLues::textes(Fournisseur::query()->withoutGlobalScope(SocieteScope::class)
            ->where('societe_id', CleDuModele::de($acces->societe))
            ->distinct()->orderBy('nom')->limit(200)->pluck('nom'));
```

- `SoftDeletes` reste actif : seuls les fournisseurs non archivés sont proposés.
- Le docblock dit : « les fournisseurs non archivés de la société, leur nom seulement, lus filtrés par la société : un fournisseur est celui de la société, proposé dans chacun de ses magasins ».
- Retirer `MagasinScope`, `Magasin` et `Builder` des `use` s'ils ne servent plus.
- Le texte d'aide (l.1169) devient : `'Texte libre, ou un fournisseur de la société ou de vos charges ; aucune fiche de fournisseur n\'est créée.'`.

#### 2.2.12 Lectures qui ne changent pas

Elles se font toutes dans un contexte qui a la société du document, et passent désormais par `SocieteScope`. Chaque contexte qui avait un magasin a aussi sa société (`TenantContext::set()` pose les deux), donc aucune lecture qui marchait ne casse. Le développeur relit chacune et ne change que les commentaires qui disent « fournisseur du magasin » :
- `FicheDeSaisiePdfGenerator` l.64/80 ;
- `DocumentsDeLaPeriode` l.388, 607, 617 ;
- `RecapitulatifDesDocuments` l.252-253, 308 ;
- `SelecteurDeProduits` l.244 ;
- `FactureAchatResource` l.169, 267, 859, 874 ;
- `AvoirFournisseurResource` l.58, 83, 120 ;
- `PreparerLeTelechargementDesDocumentsJob` ;
- `VerificateurDuStock` l.266-270 (identifiants seulement).

`grep -rn "fournisseur du magasin\|fournisseurs du magasin" app database tests resources` doit ensuite ne plus rien trouver de faux.

### 2.3 Partie P4 — Écrans

Chaque écran ne se code qu'une fois son image acceptée (§ 4). P4a ne demande aucune image : ce sont des corrections de comportement et de texte, sans rien de nouveau à l'écran. **P4a se fait dans P1** (§ 7) : sans elle, la ressource lirait la colonne `magasin_id` et la relation `Magasin::fournisseurs()` que P1 retire, et la CI de P1 serait rouge. Seuls `GereLesExceptionsMetier` et `champsDeLaFiche()` (§ 2.3.1) attendent P4b, qui en a besoin pour la fenêtre I3.

#### 2.3.1 P4a — `app/Filament/App/Resources/FournisseurResource.php` (sans image)

- `protected static bool $isScopedToTenant = false;`, avec ce commentaire :

  « Un fournisseur est de la société, proposé dans chacun de ses magasins (voir Fournisseur) : la ressource n'est pas limitée au magasin par Filament, qui filtrerait par une relation magasin qu'il n'a plus ; SocieteScope limite ses requêtes à la société du magasin, et FournisseurPolicy exige que la fiche soit de cette société. »

  Modèle déjà dans le dépôt : `app/Filament/Cabinet/Resources/ClientDuCabinetResource.php` l.53.
- `use GereLesExceptionsMetier` (comme `ClientResource`), pour `creerUnFournisseur()` (§ 2.3.3).
- Extraire le schéma du formulaire dans `public static function champsDeLaFiche(): array`, qui rend les deux `Section` « Identité » et « Coordonnées » d'aujourd'hui. `form()` rend `$form->schema(self::champsDeLaFiche())`.
- Règle d'unicité du SIRET :

```php
                    ->unique(
                        table: Fournisseur::class,
                        ignorable: fn (?Model $record): ?Fournisseur => $record instanceof Fournisseur ? $record : null,
                        modifyRuleUsing: fn (Unique $rule): Unique => $rule->where('societe_id', CleDuModele::de(app(TenantContext::class)->societe())),
                    )
```

  `ignoreRecord: true` est retiré. Dans la fenêtre de création ouverte depuis une facture d'achat, l'enregistrement du formulaire parent est la facture : `ignoreRecord` y ignorerait l'identifiant de la **facture** dans la table des fournisseurs, et un SIRET déjà pris par le fournisseur de même identifiant passerait la validation.

  Le commentaire dit « Archivés compris, comme l'index unique (societe_id, siret) : … ». Le message `'unique' => DoublonDUneFiche::SIRET_PRIS` lit la constante, pour ne garder qu'une source du texte.
- `HorsDeLEntrepriseDuMagasin` ne change pas : la règle compare au SIREN de la société du magasin.
- `getEloquentQuery()` n'a pas besoin d'être surchargée pour P4a.
- `EditFournisseur.php` : le texte de la confirmation d'archivage (l.25) devient

  `'Il ne sera plus proposé pour une nouvelle facture d\'achat, et une facture d\'achat en brouillon qui le porte ne se validera qu\'après sa restauration. Il reste sur ses factures et ses produits ; vous pourrez le restaurer depuis les fournisseurs archivés.'`

  Le texte ne nomme aucun autre magasin (`isolation-et-lectures.md`, « Produit »). Ce changement de texte n'attend pas d'image, sauf si l'éditeur répond autrement à Q1.

#### 2.3.2 P4b — Liste du magasin (image I1)

Dans `FournisseurResource::table()` :
- colonnes `nom` (recherche sans accents, triable), `siret` (« SIRET », recherche), `ville`, `telephone` (« Téléphone ») et « Dernier achat ici » (`dernier_achat`) ;
- `recordUrl` vers la fiche de consultation (`view`) pour qui peut la voir (`can('view', $record)`), aucune pour un fournisseur archivé : c'est le comportement d'aujourd'hui, testé l.235 ;
- actions de ligne : `ViewAction` (« Voir »), `EditAction` (« Modifier »), `static::actionRestaurer()` ;
- action groupée : l'archivage en masse ;
- filtre des archivés.

« Dernier achat ici » vient de deux sous-requêtes ajoutées par `getEloquentQuery()` (surchargée en P4b) :

```php
    public static function getEloquentQuery(): Builder
    {
        $dernierAchat = fn (string $colonne): Builder => FactureAchat::query()
            ->select($colonne)
            ->whereColumn('factures_achat.fournisseur_id', 'fournisseurs.id')
            ->where('statut', StatutFactureAchat::Validee)
            ->orderByDesc('rang_validation')
            ->limit(1);

        return parent::getEloquentQuery()->addSelect([
            'fournisseurs.*',
            'dernier_achat_date_facture' => $dernierAchat('date_facture'),
            'dernier_achat_valide_le' => $dernierAchat('date_validation'),
        ]);
    }
```

- `MagasinScope` sur `FactureAchat` limite la sous-requête au magasin actif. L'index `(magasin_id, fournisseur_id)` la sert.
- La colonne écrit le jour selon la règle du § 2.2.8 (`date_facture`, sinon le jour de la validation dans le calendrier du magasin), et `–` en gris sans achat validé dans ce magasin. Elle n'est pas triable.
- Le développeur vérifie que la résolution de l'enregistrement d'une page (`getRecordRouteBindingEloquentQuery()`) ne garde pas ces sous-requêtes. Si elle les garde, elles sont seulement inutiles et sans danger.

#### 2.3.3 P4b — Fenêtre « Nouveau fournisseur » dans la facture d'achat (image I3)

`FactureAchatResource.php` l.118-131 : le Select du fournisseur reçoit, sur le modèle de `FactureResource` l.247-250 :

```php
                Select::make('fournisseur_id')
                    ->label('Fournisseur')
                    ->relationProposable('fournisseur', 'nom')
                    ->searchable()
                    ->preload()
                    ->required()
                    ->createOptionForm(FournisseurResource::champsDeLaFiche())
                    ->createOptionModalHeading('Nouveau fournisseur')
                    ->createOptionAction(fn (Action $action): Action => $action->visible(CompteConnecte::exiger()->can('create', Fournisseur::class)))
                    ->createOptionUsing(fn (array $data): int => FournisseurResource::creerUnFournisseur(ValeursLues::champs($data))),
```

Le commentaire au-dessus devient :

« Un fournisseur est de la société : tous ceux qui ne sont pas archivés sont proposés, et qui peut créer un fournisseur le crée ici, pour toute la société, dans une fenêtre (voir FournisseurResource::creerUnFournisseur()). Archivé, il n'est plus proposé ; celui de la facture modifiée reste affiché (voir FactureAchat::fournisseur() et AppServiceProvider::limiterLesChoixASaPortee()), mais elle ne se valide pas tant qu'il n'est pas restauré (voir ValiderFactureAchatAction). »

Dans `FournisseurResource` :

```php
    /**
     * Le fournisseur créé depuis la fenêtre « Nouveau fournisseur » d'une
     * facture d'achat, par l'action du domaine, qui relit sous verrou la
     * société, le magasin et son auteur et l'inscrit au journal d'audit
     * (voir CreerUneFicheAction) ; un refus se lit en notification et la
     * fenêtre reste ouverte. Rend son identifiant.
     *
     * @param  array<string, mixed>  $data
     */
    public static function creerUnFournisseur(array $data): int
    {
        return CleDuModele::de(static::executerOuInterrompre(fn (): Fournisseur => app(CreerUneFicheAction::class)->handle(CompteConnecte::exiger(), Fournisseur::class, $data)));
    }
```

`CreateFournisseur::handleRecordCreation()` reste tel quel.

#### 2.3.4 P4b — Fiche du fournisseur dans un magasin (image I2)

Nouvelle page `app/Filament/App/Resources/FournisseurResource/Pages/ViewFournisseur.php` (`ViewRecord`), route `'view' => Pages\ViewFournisseur::route('/{record}')` dans `getPages()`.
- Infolist de la ressource, `FournisseurResource::infolist(Infolist $infolist)` :
  - Section « Identité » : Nom, SIRET, N° TVA intracommunautaire.
  - Section « Coordonnées » : Adresse, Complément d'adresse, Code postal, Ville, Pays, Téléphone, E-mail. Une valeur vide s'écrit « – » en gris (placeholder).
  - Section « Achats dans ce magasin », visible si `can('viewAny', FactureAchat::class)` : un `TableauEntry` (modèle D, `app/Filament/TableauEntry.php`) dont l'état vient de `AchatsChezUnFournisseur::dansLeMagasin($record)['achats']`. Colonnes :
    - « N° » : lien vers la fiche de l'achat si `can('view', …)`, sinon le texte seul ; « Brouillon » en gris pour un brouillon sans numéro ;
    - « N° du fournisseur » ;
    - « Date » ;
    - « État » (libellé de `StatutFactureAchat`) ;
    - « Total HT » et « Total TTC » (`alignEnd()`).

    Ligne de total « Total des achats validés » : les sommes HT et TTC des seuls achats validés, en centimes, écrites en euros. Lignes d'information : « Les brouillons ne comptent pas dans le total. ». Liste vide : la seule ligne d'information « Aucun achat de ce fournisseur dans ce magasin. ».
  - Section « Avoirs fournisseur dans ce magasin », visible si `can('viewAny', AvoirFournisseur::class)` : même tableau. Colonnes :
    - « N° » ;
    - « N° de l'avoir du fournisseur » ;
    - « Date » ;
    - « État » ;
    - « Total HT » et « Total TTC ».

    Total « Total des avoirs émis ». Liste vide : « Aucun avoir de ce fournisseur dans ce magasin. ».
  - **Jamais** : l'auteur, le magasin de création ou de modification, une date de création, un total d'un autre magasin.
- En-tête : `EditAction::make()` (« Modifier ») si `can('update', $record)`, et le même `actionArchiver(...)` que la page de modification si `can('delete', $record)`.
- `EditFournisseur` : son action « Archiver » ne change pas. Après l'enregistrement, l'écran revient à la liste (`RevientALaListe`, déjà là).
- L'enregistrement relu par Filament passe par `SocieteScope` : la fiche d'une autre société répond 404.

#### 2.3.5 P4b — Espace de la société : « Fournisseurs » (images I4 et I5)

Nouvelle ressource `app/Filament/Societe/Resources/FournisseurDeLaSocieteResource.php`, sur le modèle de `JournalAuditResource` du même panneau :
- `protected static ?string $model = Fournisseur::class;`, `$tenantOwnershipRelationshipName = 'societe'`, `$slug = 'fournisseurs'`.
- Navigation : `$navigationIcon = 'heroicon-o-truck'`, `$navigationLabel = 'Fournisseurs'`, `$modelLabel = 'fournisseur'`, `$pluralModelLabel = 'fournisseurs'`. `$navigationSort = 5` : les pages ont aujourd'hui 0, 1, 2, 3, 4, et le journal 90 ; le développeur vérifie qu'aucune autre ne prend 5.
- `$isGloballySearchable = false`.
- Accès, sans passer par `FournisseurPolicy`, qui exige un magasin actif :

```php
    /**
     * Le propriétaire seul (voir « Clients, produits, fournisseurs » : « Le
     * propriétaire voit tout depuis l'espace de la société »), d'une
     * société qui a des articles et au moins un magasin : une société sans
     * magasin n'a aucune fiche de fournisseur. Lecture seule, même quand la
     * société est en lecture seule.
     */
    private static function peutVoir(): bool
    {
        $compte = auth()->user();
        $societe = Filament::getTenant();

        return $compte instanceof User
            && $societe instanceof Societe
            && $compte->societe_id === CleDuModele::de($societe)
            && $compte->role_societe === RoleSociete::Proprietaire
            && $societe->type_activite->aDesArticles()
            && $societe->magasins()->exists();
    }

    public static function canViewAny(): bool { return self::peutVoir(); }
    public static function canView(Model $record): bool { return self::peutVoir() && $record instanceof Fournisseur && $record->societe_id === CleDuModele::de(Filament::getTenant()); }
    public static function canCreate(): bool { return false; }
    public static function canEdit(Model $record): bool { return false; }
    public static function canDelete(Model $record): bool { return false; }
    public static function canDeleteAny(): bool { return false; }
    public static function canRestore(Model $record): bool { return false; }
    public static function canRestoreAny(): bool { return false; }
    public static function canForceDelete(Model $record): bool { return false; }
    public static function canForceDeleteAny(): bool { return false; }
```

  (Une méthode par ligne dans le vrai fichier, chacune avec son type de retour.) Le développeur vérifie les noms exacts (`role_societe`, `RoleSociete::Proprietaire`, `type_activite->aDesArticles()`) dans `User`, `Societe` et `TypeDActivite`, et suit `LesCaisses::canAccess()`.
- `getEloquentQuery()` : `parent::getEloquentQuery()->withoutGlobalScope(SoftDeletingScope::class)` pour que le filtre des archivés marche. `SocieteScope` et le scope du tenant (par `societe`) limitent à la société de l'espace.
- Table (I4) :
  - Nom (recherche sans accents, tri) ;
  - SIRET (recherche) ;
  - Ville ;
  - « Créée dans » (nom du magasin de création, relation `magasinDeCreation`) ;
  - « Achats validés » : le nombre, par une sous-requête `count(*)` qui contourne `MagasinScope` et filtre par `factures_achat.societe_id = fournisseurs.societe_id` et `fournisseur_id = fournisseurs.id` et le statut validé. Un `count` n'est pas une somme de montants ; il est permis ;
  - « État » : « Archivé » en gris, sinon rien.

  Filtre : `TrashedFilter` aux mêmes libellés que `ArchiveLaFiche::filtreDesArchives()` (« Archivés », « Sans les archivés », « Avec les archivés », « Seulement les archivés »). Aucune action de ligne ni action groupée ; la ligne mène à la fiche.
- Page `view` (I5), `Pages\VoirFournisseurDeLaSociete` (`ViewRecord`), infolist :
  - Section « Identité » et section « Coordonnées », comme I2.
  - Une ligne grise, sous le titre : « Créée le 12/03/2026 dans le magasin Les Halles par Camille Laurent ; dernière modification le 02/11/2026 dans le magasin République par Hugo Lefebvre. » Les dates sont les instants `created_at` et `updated_at` montrés au jour de Paris par `Calendrier` : la société, ses écrans et le journal suivent l'heure de Paris. Les noms viennent de `cree_par_nom` et `modifie_par_nom`, figés ; un nom vide s'écrit « – ». Les magasins viennent des relations `magasinDeCreation` et `magasinDeLaDerniereModification`.
  - Section « Achats par magasin » : un `TableauEntry` dont l'état vient de `AchatsChezUnFournisseur::parMagasin(Filament::getTenant(), $record)`. Une ligne par magasin de la société, dans l'ordre des noms. Colonnes :
    - « Magasin » : lien vers `FournisseurResource::getUrl('view', ['record' => $record], panel: 'app', tenant: $magasin)` quand la fiche n'est pas archivée, texte sinon ;
    - « Achats validés » (nombre) ;
    - « Achats HT » ;
    - « Avoirs émis » (nombre) ;
    - « Avoirs HT » ;
    - « Net HT » (achats HT − avoirs HT) ;
    - « Dernier achat » (jour).

    Ligne de total « Total » sur toutes les colonnes chiffrées. Lignes d'information : « Seuls les achats validés et les avoirs émis comptent ; les brouillons ne comptent pas. ». Un magasin sans rien est une ligne grise (modèle D).
  - Aucune action d'en-tête.
- `getPages()` : `'index' => Pages\ListFournisseursDeLaSociete::route('/')`, `'view' => Pages\VoirFournisseurDeLaSociete::route('/{record}')`.

#### 2.3.6 P1 — `app/Filament/App/Resources/ProduitResource.php` (sans image, fait dans P1)

- l.262, placeholder du fournisseur d'un produit : « Aucun achat validé » ne change pas.
- l.346, filtre `SelectFilter` sur le fournisseur : ses choix se limitent aux fournisseurs des produits du magasin, archivés compris :

  `->relationship('fournisseur', 'nom', fn (Builder $fournisseurs): Builder => $fournisseurs->withoutGlobalScope(SoftDeletingScope::class)->whereIn('fournisseurs.id', Produit::query()->select('fournisseur_id')->whereNotNull('fournisseur_id')))`

  Sans cela, le filtre listerait tous les fournisseurs de la société, même ceux dont ce magasin n'a aucun produit. Pas d'image : un filtre existant ne fait que montrer moins de choix.

#### 2.3.7 `tests/Browser/inventaire-des-actions.php` (P4b)

Ajouter les entrées de chaque action nouvelle, lot NAV-3 pour le panneau du magasin et NAV-4 pour l'espace de la société, avec leurs tests :
- `ViewFournisseur.php` : `page`, `action:edit`, `action:delete` ;
- `FournisseurResource.php` : `action:view` ;
- `FactureAchatResource.php` : l'action de création du Select. Le développeur lance d'abord `InventaireDesActionsTest` par la CI (ou lit `Tests\Browser\Support\ActionsDeLInterface`) pour connaître le nom exact que la lecture du code donne à l'action `createOption` ;
- la ressource de la société : `page`, `recherche`, `filtre:trashed`, la page `view`.

Les balayages (`tests/Browser/Balayage/…`) ouvrent les nouvelles pages d'eux-mêmes si leur liste de pages est générée. Sinon, le développeur les y ajoute.

### 2.4 Partie P5 — Règles écrites et matrice des décisions

#### 2.4.1 `.claude/rules/societe-et-magasins.md`, l.43

« Chacun garde sa caisse, ses stocks, ses ventes, ses factures, ses clients, ses produits, ses fournisseurs, son équipe… » devient « Chacun garde sa caisse, ses stocks, ses ventes, ses factures, ses clients, ses produits, son équipe… ; les fournisseurs sont ceux de la société (voir « Clients, produits, fournisseurs ») ».

#### 2.4.2 `.claude/rules/facture-electronique.md`, l.21

« un fournisseur est reconnu par son SIRET » devient « un fournisseur est reconnu par son SIRET parmi les fournisseurs de la société ».

#### 2.4.3 `.claude/rules/isolation-et-lectures.md`

Texte proposé au § 3.3.

#### 2.4.4 CLAUDE.md, point 2, « Clés »

Seulement si l'éditeur dit oui à Q5. La ligne devient :

« Clés : en base, toute référence d'une table d'un magasin vers une autre table d'un magasin est une clé composée (magasin_id, …) vers une unicité (magasin_id, id) ; vers une fiche de sa société (un fournisseur), une clé composée (societe_id, …) vers une unicité (societe_id, id). »

#### 2.4.5 `tests/Unit/matrice-des-decisions.php`

Voir § 6.3.

---

## 3. Lectures hors du magasin courant

### 3.1 Liste des lectures (champs et filtres)

Chaque lecture est explicite, filtrée, limitée aux champs nommés et testée (§ 6). « Hors du magasin » veut dire ici : un fournisseur créé ou utilisé par un autre magasin de la même société, ou une lecture de plusieurs magasins de la société.

| N° | Où | Qui | Ce qui est lu | Filtre | Test qui le prouve |
|---|---|---|---|---|---|
| L1 | Panneau d'un magasin : liste, fiche, Select de la facture d'achat, PDF et récapitulatifs qui nomment le fournisseur d'un achat | Tout compte qui voit les fournisseurs ou les achats dans ce magasin (droits du magasin) | Fiche du fournisseur : identité et coordonnées. Jamais `cree_par*`, `modifie_par*`, `cree_dans_magasin_id`, `modifie_dans_magasin_id` à l'écran | `SocieteScope` = société du magasin actif, et `SoftDeletes` hors filtre des archivés | `FournisseursDeLaSocieteTest::test_un_fournisseur_cree_dans_un_magasin_est_propose_dans_chaque_magasin_de_la_societe_et_jamais_ailleurs`, `FicheDUnFournisseurTest::test_la_fiche_ne_montre_ni_l_auteur_ni_le_magasin_de_la_creation` |
| L2 | Panneau d'un magasin : validation du SIRET (formulaire et fenêtre) | Qui crée ou modifie un fournisseur | L'existence d'un fournisseur de la société, archivés compris, avec ce SIRET | `Rule::unique` limitée à `societe_id` = société active | `FournisseurResourceTest::test_le_siret_d_un_fournisseur_d_un_autre_magasin_de_la_societe_est_refuse`, `test_le_siret_d_un_fournisseur_d_une_autre_societe_est_accepte` |
| L3 | Panneau d'un magasin : achats et avoirs de la fiche (I2), colonne « Dernier achat ici » (I1) | Qui voit les achats ou les avoirs fournisseur du magasin | Achats et avoirs du **seul** magasin actif | `MagasinScope` | `FicheDUnFournisseurTest::test_la_fiche_ne_montre_que_les_achats_et_les_avoirs_du_magasin` |
| L4 | Espace de la société, « Fournisseurs » (I4, I5) | Propriétaire seul | Fiches de la société (archivées avec le filtre) ; magasin et nom figé de l'auteur de la création et de la dernière modification ; par magasin de la société : nom, nombre et HT des achats validés, nombre et HT des avoirs émis, jour du dernier achat validé | `SocieteScope` + scope du tenant ; `factures_achat.societe_id = société` ; `avoirs_fournisseur.magasin_id ∈ magasins de la société` et `facture_achat_id ∈ achats de ce fournisseur dans la société` ; colonnes nommées | `FournisseursDeLaSocietePageTest` (§ 6) |
| L5 | Graphique « Meilleurs fournisseurs » (espace de la société, panneau d'un magasin, espace du cabinet, page de l'expert-comptable) | Ceux qui voient les graphiques et les achats de ces magasins | `id`, `nom` des fournisseurs que désignent les achats des magasins comptés | `DB::table('fournisseurs')->whereIn('societe_id', sociétés des magasins comptés)->whereIn('id', fournisseurs de ces achats)` | `SeriesDesGraphiquesTest::test_un_fournisseur_de_deux_magasins_n_a_qu_une_barre_sans_nom_de_magasin`, `test_les_noms_des_fournisseurs_ne_sortent_jamais_de_la_societe` |
| L6 | Page des charges (société, cabinet, expert-comptable) | Qui saisit une charge | `nom` des fournisseurs non archivés de la société, 200 au plus | `withoutGlobalScope(SocieteScope)->where('societe_id', société de l'accès)` | `PagesDesChargesTest::test_les_fournisseurs_proposes_sont_ceux_de_la_societe_et_jamais_d_une_autre` |
| L7 | `app:verifier-isolation` | Tâche de nuit et commande lancée à la main | Identifiants des fournisseurs par société | SQL explicite par société | `VerificationDeLIsolationTest` (§ 6) |

### 3.2 Contextes de lecture

Pour chaque contexte, ce que `TenantContext` porte et ce qui filtre `Fournisseur` :

| Contexte | Magasin actif | Société active | Ce qui filtre les fournisseurs | Remarque |
|---|---|---|---|---|
| Panneau d'un magasin (`BindTenantContextFromFilamentTenant`) | oui | celle du magasin | `SocieteScope` | Toutes les fiches de la société ; écriture permise (hook `saving`) |
| Panneau d'un magasin ouvert par un compte d'un cabinet ou un expert-comptable | oui (magasin du client) | celle du client | `SocieteScope` | Écriture gardée par la base (garde des magasins ouverts, `cree_dans`/`modifie_dans_magasin_id`) |
| Espace de la société (`poserSociete`) | non | la société | `SocieteScope` | Lecture seule ; écriture refusée (`REFUS_HORS_D_UN_MAGASIN`) ; achats lus par `AchatsChezUnFournisseur::parMagasin()` |
| Espace du cabinet | non | **le cabinet** | `SocieteScope` ne rend rien | Toute lecture d'un client passe par `runAsSociete(client)`/`runAs(magasin)` (téléchargements) ou contourne le scope et filtre (charges L6, noms L5) |
| Page de l'expert-comptable « Tableau de bord de la société » | non | sa société | `SocieteScope` | Graphiques : L5 |
| `PreparerLeTelechargementDesDocumentsJob` | par magasin (`runAs`) | `runAsSociete` | `SocieteScope` | Inchangé |
| `app:verifier-isolation` | tour à tour | tour à tour | SQL explicite + scopes comparés | § 2.1.8, 2.1.9 |

Garantie : tout contexte qui a un magasin a aussi sa société. Passer `Fournisseur` de `MagasinScope` à `SocieteScope` ne casse donc aucune lecture qui marchait. Une lecture sans société échoue fermée (`TenantContextMissingException`), comme avant sans magasin.

### 3.3 Texte proposé pour `.claude/rules/isolation-et-lectures.md`

(a) Dans « Les données propres à une société utilisent `BelongsToSociete` + `SocieteScope` », ajouter une puce après « les téléchargements des documents par période qu'elle sert ; » :

« - ses fournisseurs, proposés dans chacun de ses magasins, chaque fiche gardant le magasin de sa création et celui de sa dernière écriture, jamais montrés dans un magasin ; un produit et une facture d'achat, données d'un magasin, visent leur fournisseur avec la société de leur magasin ; »

(b) Dans « Espace d'administration, pour le propriétaire et, dans sa portée, un administrateur : », ajouter une puce après celle de « Les caisses » :

« - à la page « Fournisseurs », pour le propriétaire seul, chaque fournisseur de la société, le magasin et le nom figé de l'auteur de sa création et de sa dernière modification, et, pour chaque magasin, le nombre et le montant hors taxe de ses achats validés et de ses avoirs fournisseur émis, et le jour de son dernier achat validé, sans aucun autre document ; »

(c) Dans « Chiffres clés et graphiques du tableau de bord… », à la fin de la phrase d'en-tête, avant les sous-puces :

« ; le graphique des meilleurs fournisseurs lit en plus le seul nom des fournisseurs de la société que désignent les achats des magasins comptés »

(d) Dans « Charges de la société », remplacer dans la puce de l'expert-comptable « avec, pour proposer le fournisseur d'une charge, le seul nom des fournisseurs de la société » par rien, et ajouter une puce :

« - pour proposer le fournisseur d'une charge, à quiconque la saisit, le seul nom des fournisseurs non archivés de la société ; »

La ligne 21 (« Les fournisseurs sont ceux de la société (`BelongsToSociete`), partagés par ses magasins : aucun écran ni aucun message d'un magasin ne montre l'achat d'un autre magasin chez un fournisseur. ») est déjà juste.

Le fichier fait aujourd'hui 15 618 caractères et reste sous 40 000.

---

## 4. Écrans et images

Règle : pas de maquette. Claude propose une image de chaque écran ; l'écran ne se code qu'une fois l'image acceptée, et comme elle. Les images se dessinent au modèle des écrans voisins (Filament, modèle D pour les listes d'une fiche), en clair et en sombre.

### I1 — Liste « Fournisseurs » du magasin (panneau d'un magasin, menu « Achats »)

- Titre « Fournisseurs », bouton « Nouveau fournisseur » (pour qui peut créer), recherche, filtre « Archivés » (« Sans les archivés », « Avec les archivés », « Seulement les archivés »).
- Colonnes : Nom · SIRET · Ville · Téléphone · Dernier achat ici. La dernière colonne montre un jour `JJ/MM/AAAA`, ou « – » en gris sans achat validé dans ce magasin.
- La ligne mène à la fiche (I2). Actions de ligne : « Voir », « Modifier », « Restaurer » (fiche archivée seulement). Action groupée : « Archiver ».
- Exemple de contenu, aux Halles : Grossiste Lumière (achat 03/11/2026), Imprimerie Vasseur (–), Artisans de la Caraïbe (–), Cirerie Montagne (–)…
- Aucune mention d'un autre magasin.

### I2 — Fiche d'un fournisseur dans un magasin

- En-tête : nom du fournisseur ; boutons « Modifier » et « Archiver » selon les droits.
- Bloc « Identité » : Nom, SIRET, N° TVA intracommunautaire.
- Bloc « Coordonnées » : adresse, complément, code postal, ville, pays, téléphone, e-mail.
- Bloc « Achats dans ce magasin » (modèle D) :
  - colonnes N° (lien) · N° du fournisseur · Date · État · Total HT · Total TTC ;
  - les brouillons en gris ;
  - dernière ligne en gras « Total des achats validés » ;
  - ligne grise « Les brouillons ne comptent pas dans le total. » ;
  - vide : « Aucun achat de ce fournisseur dans ce magasin. ».
- Bloc « Avoirs fournisseur dans ce magasin » :
  - colonnes N° (lien) · N° de l'avoir du fournisseur · Date · État · Total HT · Total TTC ;
  - total « Total des avoirs émis » ;
  - vide : « Aucun avoir de ce fournisseur dans ce magasin. ».
- Jamais : auteur, magasin de création, autre magasin, date de création.
- Un compte qui ne voit pas les achats (ou les avoirs) n'a pas le bloc correspondant.

### I3 — Fenêtre « Nouveau fournisseur » (dans la facture d'achat)

- À droite du champ « Fournisseur » de la saisie d'une facture d'achat, le bouton « + » de Filament, visible seulement avec l'autorisation de créer un fournisseur.
- Fenêtre « Nouveau fournisseur » : les blocs « Identité » et « Coordonnées » de la fiche, puis les boutons « Créer » et « Annuler ».
- Un SIRET déjà pris dans la société se dit sous le champ : « Ce SIRET est déjà celui d'un autre fournisseur de la société, peut-être archivé : affichez les fournisseurs archivés pour le restaurer. », et la fenêtre reste ouverte.
- Après « Créer », le fournisseur est choisi dans la facture.

### I4 — « Fournisseurs » de l'espace de la société (propriétaire seul)

- Entrée de menu « Fournisseurs », après « Les caisses », « Charges » et « Télécharger les documents ».
- Titre « Fournisseurs », recherche, filtre « Archivés ».
- Colonnes : Nom · SIRET · Ville · Créée dans · Achats validés · État.
- Pas de bouton de création ni de modification : une phrase grise sous le titre dit « Les fournisseurs se créent et se modifient dans les magasins. ».
- La ligne mène à I5.

### I5 — Fiche d'un fournisseur dans l'espace de la société

- Blocs « Identité » et « Coordonnées » comme I2.
- Ligne grise : « Créée le JJ/MM/AAAA dans le magasin X par Y ; dernière modification le JJ/MM/AAAA dans le magasin Z par W. »
- Bloc « Achats par magasin » (modèle D) :
  - colonnes Magasin (lien vers la fiche I2 de ce magasin) · Achats validés · Achats HT · Avoirs émis · Avoirs HT · Net HT · Dernier achat ;
  - une ligne par magasin de la société, grise quand tout y est nul ;
  - ligne « Total » en gras ;
  - ligne grise « Seuls les achats validés et les avoirs émis comptent ; les brouillons ne comptent pas. ».

### Ce qui se code avant les images (P4a) et ce qui les attend (P4b)

- **Avant les images** :
  - `$isScopedToTenant = false` ;
  - la règle d'unicité par société et son message ;
  - `champsDeLaFiche()` (extraction sans changement visible) ;
  - le texte de la confirmation d'archivage ;
  - le filtre du fournisseur dans « Produits » ;
  - les tests de comportement de P4a (§ 6).

  Ils ne changent aucun écran : ils le gardent juste, une fois les fournisseurs passés à la société.
- **Après l'acceptation** :
  - I1 : colonnes et lien de ligne ;
  - I2 : `ViewFournisseur` et infolist ;
  - I3 : `createOption` ;
  - I4 et I5 : la ressource de la société ;
  - leurs tests Livewire et en navigateur, et l'inventaire des actions.
- **Sans image** (texte seul) :
  - le message du SIRET pris ;
  - le texte de la confirmation d'archivage ;
  - le libellé du graphique « Meilleurs fournisseurs » (plus de « · magasin ») ;
  - le texte d'aide du fournisseur d'une charge.

Gestes de ces écrans qui appellent le serveur (ils changent des données retenues) :
- créer, modifier, archiver et restaurer une fiche ;
- créer depuis la fenêtre « Nouveau fournisseur ».

La recherche, le filtre et la pagination des listes appellent aussi le serveur (listes Filament), comme toutes les listes du logiciel, sans rien retenir : ce ne sont pas des gestes « d'affichage de données déjà présentes ». I2 et I5 n'ont aucun geste d'affichage local (rien ne se déplie).

---

## 5. Semis

Aucune donnée semée : par décision de l'éditeur (§ 0, `SEMIS-ARRET-06-12`), le lot ne touche ni `database/seeders/`, ni ses tests du groupe `semis`, ni les bases modèles de la démonstration. Les comptes rendus des parties ne listent donc aucune donnée semée. Ce que le changement de schéma peut faire au semis est au § 8 (R1, R2), avec la question Q6.

---

## 6. Tests

Règles communes à chaque test du lot :
- Heures écrites avec leur fuseau (`self::aParis(...)`), temps figé (`travelTo`), Faker semé : aucun test ne dépend du hasard ni de l'heure réelle.
- Montants vérifiés au centime, en entiers ou en chaînes exactes (« 100,03 € »), jamais par une somme en base.
- Chaque refus est vérifié par son message exact (constante), et par « rien ne s'écrit » (`instantaneDesTables(...)` avant et après, ou un compte de lignes).
- Chaque cas d'isolation a ses deux côtés : même société (permis) et autre société (refusé ou invisible). Chaque limite de rôle a ses deux côtés : avec le droit et sans lui.
- Tests de la base : la contrainte est nommée (`{table}_societe_id_{colonne}_foreign`, `{table}_magasin_id_{colonne}_foreign`) et l'état SQL vérifié (`23503`, `23505`, `23502`, `P0001`).
- `#[Group('concurrence')]` sur chaque test à deux processus, classe en `DatabaseMigrations`.
- Aucun `@var` en ligne, aucun `@phpstan-ignore` : les types se donnent par le PHPDoc des méthodes et des propriétés, ou se vérifient (`instanceof`, `ValeurRequise::de`).

### 6.1 Outils de test (P1, `tests/TestCase.php`)

Ajouter, après `falsifierMalgreLaCleDuMagasin()` :

```php
    /**
     * L'écriture, faite dans un point de sauvegarde, est refusée par la clé
     * composée qui garde cette référence dans sa société (une ligne d'un
     * magasin qui vise une fiche de sa société, voir
     * PorteLaSocieteDeSonMagasin, ou une fiche de société qui vise un
     * magasin) : état 23503 et nom de la contrainte dans le message du
     * pilote.
     */
    protected function assertRefuseeParLaCleDeLaSociete(Closure $ecriture, string $table, string $colonne): void
    {
        try {
            $this->dansUnPointDeSauvegarde($ecriture)();
        } catch (QueryException $refus) {
            $this->assertSame('23503', $refus->errorInfo[0] ?? null, $refus->getMessage());
            $this->assertStringContainsString("\"{$table}_societe_id_{$colonne}_foreign\"", (string) ($refus->errorInfo[2] ?? ''));

            return;
        }

        $this->fail("La clé de {$table}.{$colonne} accepte une ligne d'une autre société.");
    }

    /**
     * Retire la clé composée qui garde cette référence dans sa société,
     * comme le ferait le propriétaire des tables, pour fabriquer le temps
     * d'un test une référence vers une ligne d'une autre société et
     * éprouver ce qui doit la détecter ou l'ignorer. Le DDL est annulé avec
     * la transaction du test. Le test prouve d'abord le refus de la base
     * (voir assertRefuseeParLaCleDeLaSociete()).
     */
    protected function falsifierMalgreLaCleDeLaSociete(string $table, string $colonne): void
    {
        DB::unprepared("ALTER TABLE {$table} DROP CONSTRAINT {$table}_societe_id_{$colonne}_foreign");
    }

    /**
     * Un fournisseur de la société de ce magasin, écrit dans ce magasin
     * (sa fiche retient le magasin de sa création), par sa fabrique ; le
     * contexte d'avant est rétabli ensuite.
     *
     * @param  array<string, mixed>  $attributs
     */
    protected function fournisseurCreeDans(Magasin $magasin, array $attributs = []): Fournisseur
    {
        return app(TenantContext::class)->runAs($magasin, fn (): Fournisseur => Fournisseur::factory()->create($attributs));
    }
```

Le nom Laravel d'une clé `foreign(['societe_id', 'fournisseur_id'])` sur `produits` est `produits_societe_id_fournisseur_id_foreign` : le développeur le vérifie dans la migration écrite (§ 1). `runAs()` rétablit le magasin et la société d'avant (testé par `IsolationDesSocietesTest::test_run_as_restaure_le_magasin_et_la_societe_poses_avant`).

### 6.2 Tests par partie

Chaque ligne donne : chemin, nom du test, ce qu'il prouve.

#### P1 — nouveaux fichiers

`tests/Feature/Contacts/FournisseursDeLaSocieteTest.php` (`RefreshDatabase`). Préparation commune : une société « Lyon » avec deux magasins (`Lyon 1`, `Lyon 2` par `ouvrirUnAutreMagasin`) et une autre société (« Marseille »), chacune avec son propriétaire, un responsable par magasin.
1. `test_un_fournisseur_cree_dans_un_magasin_est_propose_dans_chaque_magasin_de_la_societe_et_jamais_ailleurs` : créé dans Lyon 1 par l'action ; `Fournisseur::query()` le rend dans Lyon 1 et Lyon 2, pas dans Marseille ; `regleExisteDansLaSociete()` l'accepte dans Lyon 2 et le refuse dans Marseille.
2. `test_une_fiche_archivee_reste_de_la_societe_et_n_est_proposee_nulle_part` : archivée dans Lyon 2 ; `withTrashed()` la rend dans Lyon 1 ; `proposables` ne la rend nulle part ; `regleExisteDansLaSociete()` la refuse, et l'accepte avec `$parmi = Fournisseur::withTrashed()` ; dans Marseille, jamais.
3. `test_le_fournisseur_d_une_autre_societe_deja_charge_est_refuse_sans_rien_ecrire` (`#[DataProvider('achatsAvecLeFournisseurDUneAutreSociete')]` : « facture d'achat créée », « brouillon d'achat modifié » × « telle que chargée », « societe_id changé en mémoire ») : `LogicException` `Fournisseur::REFUS_AUTRE_SOCIETE`, tables `factures_achat`, `lignes_achat`, `taux_factures_achat`, `pieces_fournisseur`, `journal_audit` inchangées, le brouillon garde son fournisseur ; le même geste réussit avec un fournisseur de Lyon 2 vu depuis Lyon 1.
4. `test_le_fournisseur_d_un_autre_magasin_de_la_societe_sert_a_un_achat_et_au_produit_de_ce_seul_magasin` : fournisseur créé dans Lyon 1 ; achat validé dans Lyon 2 ; le produit de Lyon 2 a ce fournisseur, le produit de même référence de Lyon 1 garde le sien (ou aucun).
5. `test_le_fournisseur_archive_d_une_autre_societe_ne_se_lit_pas_par_la_relation` : reprend `TenantIsolationTest` l.403 avec `assertRefuseeParLaCleDeLaSociete(..., 'produits', 'fournisseur_id')` puis `falsifierMalgreLaCleDeLaSociete('produits', 'fournisseur_id')` ; `Produit::fournisseur` rend `null`.
6. `test_le_fournisseur_archive_d_un_autre_magasin_de_la_societe_se_lit_par_la_relation` : l'autre côté ; un produit de Lyon 2 lit le fournisseur archivé créé dans Lyon 1.
7. `test_la_base_refuse_qu_un_achat_ou_un_produit_vise_le_fournisseur_d_une_autre_societe` : `update` direct de `factures_achat.fournisseur_id` et `produits.fournisseur_id` vers un fournisseur de Marseille : `assertRefuseeParLaCleDeLaSociete` ; le même `update` vers un fournisseur créé dans Lyon 2 passe (dans un point de sauvegarde, déclencheurs de la table levés comme dans `ReferencesEntreMagasinsEnBaseTest::ecrireSansDeclencheurs()`, si une garde de document l'arrêterait).
8. `test_la_societe_d_un_produit_et_d_un_achat_est_celle_de_leur_magasin_et_ne_change_jamais` : une création qui reçoit `societe_id` de Marseille enregistre celui de Lyon ; un `update()` Eloquent de `societe_id` lève `LogicException` « La société d'une donnée d'un magasin ne change jamais. » ; un `update` direct est refusé par `produits_societe_id_magasin_id_foreign` (23503), de même pour `factures_achat`.
9. `test_une_fiche_de_fournisseur_ne_s_ecrit_que_dans_un_magasin` : dans l'espace de la société (`poserSociete`), création, modification, archivage : `LogicException` `REFUS_HORS_D_UN_MAGASIN`, aucune ligne ; même chose dans l'espace d'un cabinet.
10. `test_chaque_ecriture_retient_le_magasin_ou_elle_est_faite` : créé dans Lyon 1 (création et dernière écriture Lyon 1) ; modifié dans Lyon 2 (création Lyon 1, dernière Lyon 2) ; archivé dans Lyon 1 ; restauré dans Lyon 2 ; un `fill(['cree_dans_magasin_id' => …, 'modifie_dans_magasin_id' => …, 'societe_id' => …])` est ignoré (hors `$fillable`).
11. `test_la_base_refuse_un_magasin_d_ecriture_hors_de_la_societe_ou_nul` : `update` direct de `modifie_dans_magasin_id` vers un magasin de Marseille : 23503 `fournisseurs_societe_id_modifie_dans_magasin_id_foreign` ; de même pour `cree_dans_magasin_id` ; à `null` : 23502.
12. `test_le_siret_d_un_fournisseur_est_unique_dans_la_societe_et_libre_ailleurs` : `CreerUneFicheAction` dans Lyon 2 avec le SIRET d'un fournisseur de Lyon 1 (actif, puis archivé) : `LogicException` `DoublonDUneFiche::SIRET_PRIS`, aucune ligne ; dans Marseille, le même SIRET est accepté ; un `insert` direct du doublon dans la société : 23505.
13. `test_une_societe_sans_magasin_n_a_aucun_fournisseur` : société sans magasin, `poserSociete` : `Fournisseur::query()->count() === 0` ; toute création refusée (`REFUS_HORS_D_UN_MAGASIN`).
14. `test_un_membre_d_un_autre_magasin_de_la_societe_modifie_et_archive_la_fiche_pour_toute_la_societe` : le responsable de Lyon 2 modifie le téléphone d'un fournisseur créé dans Lyon 1 ; Lyon 1 lit le nouveau téléphone ; il l'archive ; Lyon 1 ne le propose plus.
15. `test_un_compte_sans_le_droit_ou_d_une_autre_societe_ne_touche_pas_la_fiche` : un vendeur de Lyon 2 sans `FOURNISSEUR_UPDATE` est refusé par la policy ; le responsable de Marseille, avec la fiche chargée ailleurs, reçoit `ArchiverUneFicheAction::REFUS_INTROUVABLE` ; la fiche ne change pas.
16. `test_la_policy_ne_donne_la_fiche_que_dans_un_magasin_de_sa_societe` : `FournisseurPolicy::view/update/delete/restore` vrais dans Lyon 2 pour un compte qui a les droits ; faux sans magasin actif (espace de la société) ; faux pour une fiche dont `societe_id` est celui de Marseille.
17. `test_un_achat_en_brouillon_d_un_autre_magasin_ne_se_valide_plus_apres_l_archivage` (Q1) : brouillon dans Lyon 2 ; archivage dans Lyon 1 ; validation dans Lyon 2 refusée avec « Le fournisseur « … » a été archivé : restaurez-le… » ; après restauration dans Lyon 2, elle passe.
18. `test_un_collaborateur_d_un_cabinet_ne_voit_dans_le_magasin_d_un_client_que_les_fournisseurs_de_ce_client` : un cabinet lié à Lyon et à Marseille ; dans le magasin Lyon 1 ouvert, `Fournisseur::query()` ne rend que ceux de Lyon ; dans l'espace du cabinet, aucun.
19. `test_le_scope_de_la_societe_echoue_ferme_sans_contexte_pour_un_fournisseur` : sans contexte, `Fournisseur::query()->get()` lève `TenantContextMissingException` (en plus du jeu de données d'`IsolationDesSocietesTest`, pour que le fichier se lise seul).

`tests/Feature/Tenancy/ReferencesVersLaSocieteEnBaseTest.php` (`RefreshDatabase`), sur le modèle de `ReferencesEntreMagasinsEnBaseTest`, la liste lue dans `pg_constraint` (tables source avec `magasin_id`, tables visées avec `societe_id` sans `magasin_id`, hors `users`, `magasins`, `societes`) :
1. `test_toute_reference_d_une_table_d_un_magasin_vers_une_fiche_de_sa_societe_est_une_cle_composee` : chaque référence est `[societe_id, colonne] → [societe_id, id]` ; au moins 2 (`produits.fournisseur_id`, `factures_achat.fournisseur_id`).
2. `test_la_base_refuse_qu_une_ligne_d_un_magasin_designe_une_fiche_d_une_autre_societe` : pour chaque référence du catalogue, une ligne du magasin A qu'on fait désigner une fiche d'une autre société est refusée (23503, nom de la contrainte), et la même écriture vers une autre fiche de la société de A passe (déclencheurs levés dans un point de sauvegarde annulé, comme `ecrireSansDeclencheurs()`).
3. `test_toute_fiche_de_societe_qui_vise_un_magasin_le_vise_dans_sa_societe` : chaque clé d'une table de société vers `magasins` est composée `(societe_id, …) → (societe_id, id)` (`ecarts_sirene`, `fournisseurs.cree_dans_magasin_id`, `fournisseurs.modifie_dans_magasin_id`, …).

`tests/Feature/Achats/AchatsRecusParLApiChezLesFournisseursDeLaSocieteTest.php` (`RefreshDatabase`) :
1. `test_un_achat_recu_par_l_api_chez_un_fournisseur_cree_dans_un_autre_magasin_de_la_societe_est_accepte` : `CreerFactureAchatAction` avec `['source' => SourceFactureAchat::Api]` dans Lyon 2, fournisseur créé dans Lyon 1 ; validé, le produit reçu de Lyon 2 a ce fournisseur.
2. `test_un_achat_recu_par_l_api_avec_le_fournisseur_d_une_autre_societe_est_refuse_sans_rien_ecrire` : `REFUS_AUTRE_SOCIETE`, tables inchangées.

`tests/Feature/Filament/FournisseurDUneFactureAchatTest.php` (`RefreshDatabase`, Livewire) :
1. `test_le_fournisseur_d_un_autre_magasin_de_la_societe_se_choisit_a_la_creation_et_a_la_modification` : `CreateFactureAchat` dans Lyon 2 propose et accepte le fournisseur créé dans Lyon 1 ; `EditFactureAchat` aussi.
2. `test_le_fournisseur_d_une_autre_societe_force_a_la_creation_est_refuse_sans_rien_ecrire` : `fillForm(['fournisseur_id' => <Marseille>])` : erreur `exists`, aucune facture.
3. `test_un_fournisseur_archive_dans_un_autre_magasin_n_est_plus_propose` : options du Select sans lui ; celui d'une facture déjà rattachée reste affiché à la modification.

#### P1 — fichiers adaptés

- `tests/Feature/Tenancy/TenantIsolationTest.php` :
  - retirer `Fournisseur::class` de `MODELES_AVEC_FABRIQUE`, de `fichesArchivables()` et de `fichesModifiables()` ;
  - supprimer `test_le_fournisseur_archive_d_un_autre_magasin_ne_se_lit_pas_par_la_relation` (repris, retourné pour la société, en `FournisseursDeLaSocieteTest` n° 5 et 6) ;
  - supprimer `achatsAvecLeFournisseurDUnAutreMagasin()` et `test_le_fournisseur_d_un_autre_magasin_deja_charge_est_refuse_sans_rien_ecrire` (repris en n° 3, l'autre magasin de la société passant du refus à l'accord, n° 3 et 4) ;
  - garder `'fournisseur, modification'` dans `pagesDUnEnregistrement()` : `magasinB` est d'une autre société (`MagasinFactory` crée sa société), la page répond toujours 404 ; renommer le jeu `'fournisseur d\'une autre société, modification'` ;
  - docblocks et `use` : retirer ce qui ne sert plus (Pint, Larastan).
  Ce ne sont pas des tests affaiblis : la règle qu'ils prouvaient est remplacée par FOURNISSEURS-SOCIETE-06-12, et chaque refus qui tient (autre société) est repris plus fort ailleurs.
- `tests/Feature/Tenancy/IsolationDesSocietesTest.php` : ajouter `Fournisseur::class` à `MODELES_DE_SOCIETE` (`test_chaque_modele_de_societe_est_liste_ici` et `test_societe_scope_echoue_ferme_sans_contexte` le couvrent).
- `tests/Feature/Tenancy/ReferencesEntreMagasinsEnBaseTest.php` : aucun changement de code (57 références composées aujourd'hui, 55 après le lot, au-dessus du plancher de 48). Docblock : « les références d'une table d'un magasin vers une fiche de sa société (un fournisseur) sont éprouvées par ReferencesVersLaSocieteEnBaseTest ».
- `tests/Feature/Tenancy/VerificationDeLIsolationTest.php` : ajouter un helper privé `deuxSocietesAvecLeursFournisseurs()` (deux sociétés ; la première avec deux magasins, un fournisseur créé dans le premier et modifié dans le second, un fournisseur archivé ; la seconde avec un fournisseur) sans toucher `deuxSocietes()`, et les tests :
  1. `test_des_fournisseurs_partages_par_les_magasins_d_une_societe_ne_donnent_aucun_probleme` : `app:verifier-isolation` rend 0 et « aucun problème ».
  2. `test_une_cle_simple_d_une_table_d_un_magasin_vers_une_fiche_de_sa_societe_est_signalee` : `drop constraint produits_societe_id_fournisseur_id_foreign`, `add constraint produits_fournisseur_simple foreign key (fournisseur_id) references fournisseurs (id)` ; `clesComposees()` signale `['SQL', 'produits', 'produits_fournisseur_simple', '(fournisseur_id) vers fournisseurs (id)']`.
  3. `test_un_fournisseur_d_une_autre_societe_dans_un_achat_est_signale_par_la_base` : clé composée retirée, `factures_achat.fournisseur_id` vers le fournisseur de la seconde société ; `referencesEntreLignes()` le signale. Le développeur lit le format de l'identifiant et du « trouvé » dans `referencesEntreLignes()` et l'écrit exactement, comme le test l.118.
  4. `test_un_magasin_d_ecriture_d_une_autre_societe_dans_une_fiche_de_fournisseur_est_signale_par_la_base` : `drop constraint fournisseurs_societe_id_modifie_dans_magasin_id_foreign`, `modifie_dans_magasin_id` vers le magasin de la seconde société ; `magasinsDansLeurSociete()` rend exactement `[['SQL', 'fournisseurs', (string) $id, 'un magasin de la société n° '.$second->societe_id]]`.
  5. `test_un_produit_dont_la_societe_n_est_pas_celle_de_son_magasin_n_est_signale_qu_une_fois` : `drop constraint produits_societe_id_magasin_id_foreign` (et celle vers le fournisseur), `produits.societe_id` changé ; `magasinsDansLeurSociete()` rend exactement un problème, sur `produits`, colonne `magasin_id` (la clé simple et la clé composée ne comptent pas deux fois).
  6. `test_un_membre_cite_comme_auteur_d_un_fournisseur_hors_du_magasin_de_son_ecriture_est_signale_par_la_base` : `modifie_par` d'un vendeur de Lyon 2 avec `modifie_dans_magasin_id` de Lyon 1 (update direct, la garde ne vise que les cabinets) ; `comptesCites()` le signale ; le même vendeur avec Lyon 2 ne l'est pas.
  7. `test_un_compte_qui_verrait_les_fournisseurs_d_une_autre_societe_est_une_fuite_signalee` : sur le modèle du test l.153, un `TenantContext` fautif dont `runAsSociete()` pose l'autre société ; `vueDeChaqueCompte()` signale une fuite sur `fournisseurs`, couche « Laravel et SQL ».
  8. `test_les_fournisseurs_d_une_societe_se_lisent_dans_chacun_de_ses_magasins_sans_probleme` : `vueDeChaqueCompte()` juste, archivés compris.
  9. `test_une_cle_simple_d_une_fiche_de_societe_vers_le_magasin_de_son_ecriture_est_signalee` : `drop constraint fournisseurs_societe_id_modifie_dans_magasin_id_foreign`, `add constraint fournisseurs_magasin_simple foreign key (modifie_dans_magasin_id) references magasins (id)` ; `clesComposees()` signale `['SQL', 'fournisseurs', 'fournisseurs_magasin_simple', '(modifie_dans_magasin_id) vers magasins (id)']` (même forme que le test l.99, lue par `problemesDe()`). Aucun test ne cite aujourd'hui l'ancien texte attendu `'(societe_id, magasin_id) vers magasins (societe_id, id)'` (vérifié : `grep -rn "vers magasins (societe_id, id)" tests` ne rend rien) ; le nouveau est celui du § 2.1.8.
- `tests/Feature/Cabinets/MagasinsOuvertsAuCabinetTest.php` :
  - l.320, l'`insert` forgé devient `['societe_id' => $lyon1->societe_id, 'cree_dans_magasin_id' => $lyon2->id, 'modifie_dans_magasin_id' => $lyon2->id, 'nom' => 'Fiche forgée', 'pays' => 'FR', 'cree_par' => $marc->id, 'modifie_par' => $marc->id, 'created_at' => now(), 'updated_at' => now()]` ; il reste refusé avec le même message ;
  - `test_chaque_table_ou_un_compte_agit_dans_un_magasin_porte_la_garde_des_magasins_ouverts` : ajouter `$this->assertSame(['fournisseurs' => ['cree_par' => 'cree_dans_magasin_id', 'modifie_par' => 'modifie_dans_magasin_id']], GardesDesCabinets::MAGASIN_DE_L_AUTEUR);`, et l'argument attendu de chaque colonne devient `($colonne === $aChaqueEcriture ? '*' : '').$colonne.(isset(GardesDesCabinets::MAGASIN_DE_L_AUTEUR[$table][$colonne]) ? ':'.GardesDesCabinets::MAGASIN_DE_L_AUTEUR[$table][$colonne] : '')` ;
  - nouveaux tests :
    1. `test_un_expert_comptable_modifie_dans_un_magasin_ouvert_une_fiche_creee_dans_un_magasin_ferme_a_lui` : fiche créée par le propriétaire dans Lyon 2, modifiée par Marc dans Lyon 1 (ouvert) : acceptée, `modifie_dans_magasin_id` = Lyon 1, `cree_dans_magasin_id` = Lyon 2 inchangé.
    2. `test_la_base_refuse_l_auteur_d_une_ecriture_dans_un_magasin_qui_ne_lui_est_pas_ouvert_quel_que_soit_le_magasin_de_la_creation` : `update` direct `modifie_par = Marc, modifie_dans_magasin_id = Lyon 2` d'une fiche créée dans Lyon 1 : refusé ; `insert` direct `cree_dans = Lyon 1, modifie_dans = Lyon 2`, Marc aux deux : refusé ; `cree_dans = modifie_dans = Lyon 1` : accepté.
    3. `test_un_collaborateur_sans_lien_actif_ou_un_expert_comptable_dont_la_declaration_a_pris_fin_n_ecrit_aucune_fiche` : lien du cabinet terminé, puis déclaration de l'expert-comptable terminée : `insert` et `update` directs refusés par la garde, l'action refusée par ses droits, rien ne s'écrit.
    4. `test_la_garde_refuse_une_colonne_du_magasin_absente_a_l_ecriture_et_a_la_pose` : dans un point de sauvegarde, une table d'essai `essai_garde (id bigserial primary key, cree_par bigint)` avec un déclencheur posé à la main `garde_magasins_ouverts_a_l_expert_comptable('cree_par:faute')` : l'`insert` d'une ligne au nom de Marc est refusé avec « la colonne du magasin de l'auteur manque à cette table » ; puis, `fournisseurs` privée de `modifie_dans_magasin_id` (`alter table … drop column … cascade` et `drop trigger`), `GardesDesCabinets::poserLesMagasinsOuverts('fournisseurs')` lève `LogicException` « La garde des magasins ouverts de fournisseurs lit modifie_par et modifie_dans_magasin_id, que la table n'a pas. ». Le DDL est annulé avec la transaction du test.
- `tests/Feature/Filament/FournisseurResourceTest.php` :
  - `MESSAGE_SIRET_PRIS` devient `DoublonDUneFiche::SIRET_PRIS` (lire la constante) ;
  - renommer `test_le_siret_d_un_fournisseur_d_un_autre_magasin_est_accepte` (l.97, autre société) en `test_le_siret_d_un_fournisseur_d_une_autre_societe_est_accepte` ;
  - nouveaux tests :
    1. `test_le_siret_d_un_fournisseur_d_un_autre_magasin_de_la_societe_est_refuse` : à la création et à la modification, fournisseur actif puis archivé, depuis Lyon 2 ; message `SIRET_PRIS` sous le champ.
    2. `test_la_modification_garde_son_propre_siret_et_ne_garde_que_lui` : enregistrer la fiche sans changer son SIRET passe ; prendre celui d'un autre est refusé (la fermeture `ignorable` n'ignore que la fiche modifiée).
    3. `test_un_fournisseur_d_un_autre_magasin_de_la_societe_se_modifie_et_s_archive_depuis_ce_magasin` : `EditFournisseur` dans Lyon 2 d'une fiche créée dans Lyon 1 : la page s'ouvre, l'enregistrement et l'archivage passent.
    4. `test_la_page_d_un_fournisseur_d_une_autre_societe_repond_404` : `EditFournisseur` sous Marseille d'une fiche de Lyon.
    5. `test_la_liste_montre_les_fournisseurs_de_la_societe_et_jamais_ceux_d_une_autre` : `ListFournisseurs` dans Lyon 2 voit la fiche créée dans Lyon 1, pas celle de Marseille.
    6. `test_la_confirmation_d_archivage_dit_ce_qui_suit_sans_parler_des_autres_magasins` : le texte exact du § 2.3.1, sans le mot « magasin ».
- `tests/Feature/Catalogue/ProduitTest.php` l.119 : ajouter `'societe_id' => $produit->societe_id` à l'`insert` ; l.145 : lire `$societeId = app(TenantContext::class)->societe()->getKey()` avant `DB::listen` et l'ajouter à l'`insert`.
- `tests/Feature/Filament/ProduitResourceTest.php` l.330 : même ajout de `societe_id`. Nouveau test `test_le_filtre_du_fournisseur_ne_propose_que_les_fournisseurs_des_produits_du_magasin` : un fournisseur de la société sans produit dans Lyon 2 n'est pas un choix du filtre de Lyon 2 ; celui d'un produit de Lyon 2, archivé compris, l'est ; aucun de Marseille.
- `tests/Feature/Contacts/DoublonDUneFicheConcurrenceTest.php` : docblock `(magasin_id, siret)` → `(societe_id, siret)` ; le test ne change pas.
- `tests/Feature/TableauDeBord/SeriesDesGraphiquesTest.php`, nouveaux tests :
  1. `test_un_fournisseur_de_deux_magasins_n_a_qu_une_barre_sans_nom_de_magasin` : Lyon 1 et Villeurbanne achètent au même fournisseur (50,00 € et 30,01 € HT) ; le propriétaire voit une barre « Grossiste Est » de 8 001 centimes, sans « · Lyon 1 » ; un produit vendu dans les deux magasins garde ses deux barres nommées.
  2. `test_les_noms_des_fournisseurs_ne_sortent_jamais_de_la_societe` : une autre société a un fournisseur au même identifiant de ligne impossible à atteindre ; `nomsDesFournisseurs()` appelée avec un identifiant d'un fournisseur de l'autre société (forgé) ne rend pas son nom ; un fournisseur de la société sans achat dans le périmètre n'est pas nommé.
- `tests/Feature/Charges/PagesDesChargesTest.php` :
  - renommer `test_le_client_voit_le_mois_et_la_deductible_proposes_et_les_fournisseurs_des_magasins` (l.433) en `test_le_client_voit_le_mois_et_la_deductible_proposes_et_les_fournisseurs_de_la_societe`, docblock « parmi ceux de la société » ;
  - nouveau `test_les_fournisseurs_proposes_sont_ceux_de_la_societe_et_jamais_d_une_autre` : dans l'espace de la société, du cabinet et de la page de l'expert-comptable, les noms proposés sont les fournisseurs non archivés de la société, plus ceux de ses charges ; jamais un fournisseur de Marseille ni un archivé ; un administrateur limité à Lyon 1 voit aussi un fournisseur créé dans Lyon 2 (c'est une fiche de la société, déjà proposée dans Lyon 1) ; le texte d'aide est celui du § 2.2.11.
- `tests/Unit/matrice-des-decisions.php` : seulement les règles qui citent un test retiré ou renommé en P1 (§ 6.3 a).

#### P2 — nouveaux fichiers

`tests/Feature/Contacts/JournalDesFournisseursTest.php` (`RefreshDatabase`) :
1. `test_la_creation_s_inscrit_au_journal_du_magasin_ou_elle_est_faite` : `FournisseurCree`, magasin Lyon 2, auteur, `nouvelles` = les champs de `CHAMPS_AUDITES`, cible `fournisseur` n° id ; rien dans la chaîne de Lyon 1.
2. `test_une_modification_n_inscrit_que_les_champs_changes_et_rien_sans_changement` : changer le téléphone inscrit `anciennes`/`nouvelles` du seul téléphone ; enregistrer sans changement n'inscrit rien.
3. `test_l_archivage_et_la_restauration_s_inscrivent_avec_le_nom_et_le_siret` : `FournisseurArchive` dans Lyon 1, `FournisseurRestaure` dans Lyon 2, `nouvelles = ['nom' => …, 'siret' => …]`.
4. `test_un_geste_refuse_n_inscrit_rien` : SIRET pris, fiche introuvable, archivée deux fois : aucune entrée.
5. `test_un_expert_comptable_qui_ecrit_dans_un_magasin_ouvert_s_inscrit_a_son_nom` : nom figé « Marc Petit (expert-comptable déclaré par la société …) ».
6. `test_le_proprietaire_lit_les_gestes_sur_les_fournisseurs_au_journal_d_audit` : `JournalAuditResource` montre « Fournisseur créé », « Fournisseur modifié », « Fournisseur archivé », « Fournisseur restauré », objet « Fournisseur ».
7. `test_les_gestes_sur_les_fournisseurs_sont_des_operations_conservees_dix_ans` : `categorie()` de chaque cas = `CategorieAudit::Operations`.
8. `test_la_creation_prend_le_verrou_de_la_societe_avant_celui_du_magasin` : `DB::listen` relève, dans l'ordre, `from "societes" … for key share` avant `from "magasins" … for share`, pour la création, la modification et l'archivage.
9. `test_la_cible_d_une_entree_est_un_fournisseur_de_la_meme_societe` : `ControlesDeLaBase::referencesPolymorphes()` ne signale rien pour des entrées justes, et signale une entrée de Lyon dont la cible (`fournisseur`, id) est un fournisseur de Marseille (insert direct).

`tests/Feature/Contacts/FournisseursDeLaSocieteConcurrenceTest.php` (`DatabaseMigrations`, chaque test `#[Group('concurrence')]`) :
1. `test_un_siret_enregistre_dans_un_autre_magasin_de_la_societe_pendant_une_creation_la_fait_refuser_avec_un_message` : création dans Lyon 1 ; `concurrencerDesQueLaLigneEstVerrouillee('magasins', 'for share', …)` lance la création du même SIRET dans Lyon 2, qui finit la première ; la création de Lyon 1 lève `DoublonDUneFiche::SIRET_PRIS` ; une seule fiche à ce SIRET, une seule entrée `FournisseurCree`, dans la chaîne de Lyon 2.
2. `test_un_siret_enregistre_dans_un_autre_magasin_pendant_une_modification_la_fait_refuser` : comme `DoublonDUneFicheConcurrenceTest`, la création concurrente dans Lyon 2.
3. `test_l_archivage_dans_un_magasin_attend_la_validation_d_un_achat_dans_un_autre` : validation dans Lyon 2, déclencheur `('fournisseurs', 'for share')` ; archivage concurrent dans Lyon 1, qui attend ; l'achat est validé, le produit rattaché, puis la fiche archivée ; `FournisseurArchive` dans la chaîne de Lyon 1.
4. `test_la_validation_d_un_achat_pendant_l_archivage_du_fournisseur_dans_un_autre_magasin_est_refusee` : archivage dans Lyon 1, déclencheur `('fournisseurs', 'for update')` ; validation concurrente dans Lyon 2, qui attend puis échoue : le processus finit en erreur avec « a été archivé : restaurez-le » ; l'achat reste en brouillon (`DB::table('factures_achat')`), aucun mouvement de stock.
5. `test_deux_magasins_qui_corrigent_deux_champs_differents_de_la_meme_fiche_gardent_les_deux` : téléphone dans Lyon 1, déclencheur `('fournisseurs', 'for update')` ; e-mail dans Lyon 2 avec la fiche lue avant ; les deux corrections restent ; deux `FournisseurModifie`, un par chaîne, chacun avec son seul champ.
6. `test_deux_magasins_qui_corrigent_le_meme_champ_refusent_la_seconde_correction` : le même téléphone des deux côtés ; la seconde lève `ModifierUneFicheAction::REFUS_PERIMEE` ; une seule entrée.
7. `test_une_modification_pendant_l_archivage_dans_un_autre_magasin_est_refusee` : archivage dans Lyon 1, modification concurrente dans Lyon 2 : `REFUS_ARCHIVEE`.

Le développeur relit `demarrerUnProcessusConcurrent()` pour la façon dont un processus concurrent rend son échec (sortie d'erreur), et l'utilise.

`tests/Feature/Achats/AchatsChezUnFournisseurTest.php` (`RefreshDatabase`) :
1. `test_dans_le_magasin_ne_rend_que_les_achats_et_avoirs_de_ce_magasin` : dans Lyon 2, les achats (brouillon compris) et avoirs de Lyon 2 seulement, triés, montants en centimes.
2. `test_par_magasin_compte_les_achats_valides_et_les_avoirs_emis_de_chaque_magasin_en_centimes` : Lyon 1 : 100,01 € + 0,02 € HT validés, un brouillon de 500,00 € ; Lyon 2 : un avoir émis de 10,00 € et un avoir en brouillon ; un magasin sans rien : zéros ; `achats_ht` = 10 003, `avoirs_ht` = 1 000 ; `dernier_achat` exact.
3. `test_par_magasin_ne_compte_jamais_une_autre_societe` : un achat de Marseille chez un fournisseur de même nom et de même SIRET n'entre nulle part ; un fournisseur de Marseille passé à `parMagasin(Lyon, …)` lève `ModelNotFoundException`.
4. `test_un_achat_recu_sans_date_prend_le_jour_de_sa_validation_dans_le_calendrier_du_magasin` : magasin en Martinique, validé le 31/01 à 23 h 30, heure de la Martinique : jour `2027-01-31`.
5. `test_un_magasin_ferme_ou_cede_reste_dans_les_lignes` : ses achats passés comptent.

#### P4b — nouveaux fichiers

`tests/Feature/Filament/FicheDUnFournisseurTest.php` (`RefreshDatabase`, Livewire) :
1. `test_la_fiche_ne_montre_que_les_achats_et_les_avoirs_du_magasin`.
2. `test_la_fiche_ne_montre_ni_l_auteur_ni_le_magasin_de_la_creation` : `assertDontSee` du nom de Lyon 1, du nom de l'auteur, de « Créée ».
3. `test_le_total_ne_compte_que_les_achats_valides_et_les_avoirs_emis` : ligne « Total des achats validés » exacte, brouillon en gris, ligne « Les brouillons ne comptent pas dans le total. ».
4. `test_sans_achat_ni_avoir_la_fiche_le_dit` : « Aucun achat de ce fournisseur dans ce magasin. », « Aucun avoir de ce fournisseur dans ce magasin. ».
5. `test_un_compte_qui_ne_voit_pas_les_achats_n_a_pas_leur_tableau` : vendeur sans droit de voir les achats ; sans droit de voir les avoirs.
6. `test_le_numero_d_un_achat_mene_a_sa_fiche_pour_qui_peut_la_voir` : lien pour le responsable, texte seul sinon.
7. `test_la_fiche_d_un_fournisseur_d_une_autre_societe_repond_404`.
8. `test_modifier_et_archiver_depuis_la_fiche_selon_les_droits` : boutons visibles ou non ; archivage depuis la fiche, retour à la liste.
9. `test_la_colonne_dernier_achat_ici_ne_lit_que_le_magasin` : `ListFournisseurs` de Lyon 2 : « – » pour un fournisseur acheté seulement dans Lyon 1 ; jour exact pour un achat de Lyon 2 ; un brouillon ne compte pas.
10. `test_un_compte_d_un_cabinet_lie_voit_la_fiche_dans_un_magasin_ouvert_et_pas_ailleurs`.

`tests/Feature/Filament/NouveauFournisseurDepuisUnAchatTest.php` (`RefreshDatabase`, Livewire, `CreateFactureAchat` et `EditFactureAchat`) :
1. `test_qui_peut_creer_un_fournisseur_le_cree_depuis_la_facture_d_achat_et_il_est_choisi`.
2. `test_sans_le_droit_de_creer_un_fournisseur_la_fenetre_n_est_pas_offerte` : action cachée ; appel forgé (`forgerLAction`) refusé, rien ne s'écrit.
3. `test_un_siret_deja_pris_dans_la_societe_est_refuse_dans_la_fenetre` : actif et archivé, créé dans un autre magasin.
4. `test_un_siret_pris_par_le_fournisseur_de_meme_identifiant_que_la_facture_est_refuse` : la facture modifiée a l'id N, le fournisseur n° N a le SIRET saisi : refus (preuve que `ignoreRecord` n'est plus là).
5. `test_un_siret_pris_entre_la_validation_et_l_ecriture_est_refuse_par_une_notification` : `DB::listen`, comme `FournisseurResourceTest` l.318 ; la fenêtre reste ouverte.
6. `test_la_creation_depuis_la_fenetre_s_inscrit_au_journal_dans_le_magasin`.
7. `test_le_fournisseur_cree_dans_la_fenetre_est_propose_dans_les_autres_magasins_de_la_societe`.
8. `test_un_compte_d_un_cabinet_lie_avec_le_droit_cree_dans_un_magasin_ouvert`.

`tests/Feature/Societe/FournisseursDeLaSocietePageTest.php` (`RefreshDatabase`, Livewire) :
1. `test_le_proprietaire_voit_chaque_fournisseur_de_la_societe_et_jamais_d_une_autre`.
2. `test_ni_un_administrateur_ni_un_compte_d_un_cabinet_ni_un_expert_comptable_n_ont_le_menu_ni_la_page` : pas d'entrée de menu ; l'adresse répond 403 ou 404, comme les autres pages réservées au propriétaire (le développeur lit `JournalAuditResourceTest`).
3. `test_la_fiche_dit_le_magasin_et_l_auteur_de_la_creation_et_de_la_derniere_modification` : la phrase grise exacte du § 4 (I5).
4. `test_les_achats_par_magasin_comptent_en_centimes_les_achats_valides_et_les_avoirs_emis` : chaque ligne exacte ; ligne grise d'un magasin sans rien ; total ; ligne d'information.
5. `test_un_magasin_ferme_ou_cede_reste_dans_les_achats_par_magasin`.
6. `test_la_page_est_en_lecture_seule` : aucune action de création, de modification ni d'archivage ; un appel forgé est refusé.
7. `test_une_societe_de_services_n_a_pas_la_page`.
8. `test_sans_magasin_la_page_n_est_pas_offerte`.
9. `test_la_fiche_d_un_fournisseur_d_une_autre_societe_repond_404`.
10. `test_les_fournisseurs_archives_se_voient_avec_le_filtre`.
11. `test_le_lien_d_un_magasin_mene_a_la_fiche_du_fournisseur_dans_ce_magasin`.
12. `test_une_societe_suspendue_garde_la_page_consultable`.

`tests/Browser/Parcours/FournisseursDeLaSocieteTest.php` (Pest, comme les autres parcours), un test par geste, chacun en mode clair puis en mode sombre si le contrôle de contraste ne couvre pas déjà la page (le développeur lit comment le test de contraste liste les pages, et y fait entrer les nouvelles) :
1. `le responsable d’un second magasin retrouve le fournisseur créé dans le premier, sans rien de l’autre magasin` (I1, I2).
2. `le responsable ouvre la fiche d’un fournisseur et passe d’un achat à sa fiche, et retour` (I2).
3. `le responsable modifie puis archive un fournisseur depuis sa fiche et revient à la liste` (I2).
4. `le responsable crée un fournisseur depuis la saisie d’une facture d’achat et le retrouve choisi` (I3).
5. `un SIRET déjà pris dans la société reste affiché sous son champ et la fenêtre reste ouverte` (I3).
6. `le vendeur sans le droit de créer un fournisseur ne voit pas le bouton de la fenêtre` (I3).
7. `le propriétaire ouvre les fournisseurs de la société, une fiche, puis la fiche du fournisseur dans un magasin` (I4, I5).
8. `l’administrateur ne voit pas les fournisseurs dans l’espace de la société` (I4).

Aucun geste de ces écrans ne se contente de changer l'affichage de données déjà là : aucun test de « zéro requête » n'est dû. Chaque geste qui appelle le serveur (créer, modifier, archiver, restaurer, créer depuis la fenêtre) change des données retenues ; la recherche, le filtre et la pagination des listes Filament lisent seulement.

#### P4b — fichiers adaptés

- `tests/Feature/Filament/FactureAchatResourceTest.php` :
  - supprimer `test_un_fournisseur_ne_se_cree_pas_depuis_une_facture_dachat` (l.578). La décision qu'il prouvait est remplacée par FOURNISSEURS-SOCIETE-06-12 (`catalogue.md` : « y compris à la saisie d'un achat ») ; `NouveauFournisseurDepuisUnAchatTest` n° 1 et 2 prouvent la règle nouvelle, refus compris. La matrice ne cite pas ce test ;
  - renommer `test_le_fournisseur_d_un_autre_magasin_est_refuse_a_la_modification` (l.1122, autre société) en `test_le_fournisseur_d_une_autre_societe_est_refuse_a_la_modification`, variable `$fournisseurDUneAutreSociete`.
- `tests/Feature/Filament/FournisseurResourceTest.php` l.235 : `test_la_ligne_d_un_fournisseur_archive_ne_mene_a_aucune_page` attend désormais `FournisseurResource::getUrl('view', ['record' => $fournisseur])` pour la ligne active ; la ligne archivée reste sans lien.
- `tests/Browser/inventaire-des-actions.php` : § 2.3.7.

### 6.3 Matrice des décisions (`tests/Unit/matrice-des-decisions.php`)

`MatriceDesDecisionsTest::test_chaque_regle_nomme_au_moins_un_test_et_chaque_test_nomme_existe` exige que chaque test cité existe. La matrice change donc en deux temps : en P1 pour les tests retirés ou renommés en P1, en P5 pour le reste, une fois tous les tests du lot écrits.

(a) **P1** :
- `protocole.fiche-relue-dans-le-magasin-actif` (l.100) : remplacer `TenantIsolationTest.php::test_le_fournisseur_d_un_autre_magasin_deja_charge_est_refuse_sans_rien_ecrire` par `tests/Feature/Contacts/FournisseursDeLaSocieteTest.php::test_le_fournisseur_d_une_autre_societe_deja_charge_est_refuse_sans_rien_ecrire`. Texte de la règle : celui de CLAUDE.md tant que l'éditeur n'a pas répondu à Q5 ; s'il dit oui, « Une action qui reçoit une fiche déjà chargée la relit avant toute écriture : un client ou un produit dans le magasin actif, un fournisseur dans la société du magasin actif. ».
- `produit.magasins-isoles` (l.162) : texte « Dans une société, chaque magasin est strictement isolé : aucun client, produit, service, document, stock, caisse ni réglage local n'est partagé ni mélangé entre magasins ; seuls les fournisseurs sont ceux de la société, et aucun magasin ne voit les achats d'un autre chez eux. » ; remplacer `test_le_fournisseur_archive_d_un_autre_magasin_ne_se_lit_pas_par_la_relation` par `tests/Feature/Contacts/FournisseursDeLaSocieteTest.php::test_le_fournisseur_archive_d_une_autre_societe_ne_se_lit_pas_par_la_relation`.
- Toute autre règle qui citerait un test retiré ou renommé en P1 : `grep -n "test_le_fournisseur_d_un_autre_magasin\|test_le_fournisseur_archive_d_un_autre_magasin\|les_fournisseurs_des_magasins\|le_siret_d_un_fournisseur_d_un_autre_magasin_est_accepte" tests/Unit/matrice-des-decisions.php` doit ne plus rien rendre.

(b) **P5** :
- `cabinets.fiche-de-fournisseur-dans-un-magasin-ouvert` (l.1107) : texte « Une fiche de fournisseur, de la société, nomme qui l'a créée et qui l'a modifiée en dernier, et le magasin de chacune de ces écritures ; la base refuse qu'un compte d'un cabinet lié ou un expert-comptable de la société y écrive dans un magasin que le client ne lui ouvre pas. » ; ajouter les quatre nouveaux tests de `MagasinsOuvertsAuCabinetTest` (§ 6.2, P1).
- `achats.fiche-produit-et-fournisseur-du-dernier-achat` (l.2228) : « … le fournisseur d'un produit est celui de son dernier achat validé dans son magasin, même saisi à la main … » ; ajouter `FournisseursDeLaSocieteTest.php::test_le_fournisseur_d_un_autre_magasin_de_la_societe_sert_a_un_achat_et_au_produit_de_ce_seul_magasin`.
- Nouvelles règles, à la fin de la section « // Clients, produits, fournisseurs. » (après `fiches.reference-produit-unique` et avant la section suivante), sauf celles d'une autre puce, placées dans leur section :

```php
        'fiches.fournisseurs-de-la-societe' => [
            'puce' => 'Clients, produits, fournisseurs',
            'regle' => 'Un fournisseur appartient à la société, jamais à un magasin, et se propose de lui-même dans chacun de ses magasins ; sa fiche ne s\'écrit que dans un de ses magasins, et une société sans magasin n\'en a aucune.',
            'tests' => [
                'tests/Feature/Contacts/FournisseursDeLaSocieteTest.php::test_un_fournisseur_cree_dans_un_magasin_est_propose_dans_chaque_magasin_de_la_societe_et_jamais_ailleurs',
                'tests/Feature/Contacts/FournisseursDeLaSocieteTest.php::test_une_fiche_archivee_reste_de_la_societe_et_n_est_proposee_nulle_part',
                'tests/Feature/Contacts/FournisseursDeLaSocieteTest.php::test_une_fiche_de_fournisseur_ne_s_ecrit_que_dans_un_magasin',
                'tests/Feature/Contacts/FournisseursDeLaSocieteTest.php::test_une_societe_sans_magasin_n_a_aucun_fournisseur',
                'tests/Feature/Contacts/FournisseursDeLaSocieteTest.php::test_un_collaborateur_d_un_cabinet_ne_voit_dans_le_magasin_d_un_client_que_les_fournisseurs_de_ce_client',
                'tests/Feature/Tenancy/IsolationDesSocietesTest.php::test_societe_scope_echoue_ferme_sans_contexte',
                'tests/Feature/Tenancy/ReferencesVersLaSocieteEnBaseTest.php::test_toute_reference_d_une_table_d_un_magasin_vers_une_fiche_de_sa_societe_est_une_cle_composee',
                'tests/Feature/Tenancy/ReferencesVersLaSocieteEnBaseTest.php::test_la_base_refuse_qu_une_ligne_d_un_magasin_designe_une_fiche_d_une_autre_societe',
                'tests/Feature/Tenancy/VerificationDeLIsolationTest.php::test_des_fournisseurs_partages_par_les_magasins_d_une_societe_ne_donnent_aucun_probleme',
            ],
        ],
        'fiches.fournisseur-cree-et-modifie-pour-toute-la-societe' => [
            'puce' => 'Clients, produits, fournisseurs',
            'regle' => 'Toute personne autorisée à gérer les fournisseurs dans un magasin crée la fiche, y compris à la saisie d\'un achat, la modifie, l\'archive et la restaure pour toute la société ; chaque geste s\'inscrit au journal d\'audit, dans le magasin où il est fait, et la fiche retient le magasin de sa création et de sa dernière écriture.',
            'tests' => [
                'tests/Feature/Contacts/FournisseursDeLaSocieteTest.php::test_un_membre_d_un_autre_magasin_de_la_societe_modifie_et_archive_la_fiche_pour_toute_la_societe',
                'tests/Feature/Contacts/FournisseursDeLaSocieteTest.php::test_un_compte_sans_le_droit_ou_d_une_autre_societe_ne_touche_pas_la_fiche',
                'tests/Feature/Contacts/FournisseursDeLaSocieteTest.php::test_chaque_ecriture_retient_le_magasin_ou_elle_est_faite',
                'tests/Feature/Contacts/JournalDesFournisseursTest.php::test_la_creation_s_inscrit_au_journal_du_magasin_ou_elle_est_faite',
                'tests/Feature/Contacts/JournalDesFournisseursTest.php::test_une_modification_n_inscrit_que_les_champs_changes_et_rien_sans_changement',
                'tests/Feature/Contacts/JournalDesFournisseursTest.php::test_l_archivage_et_la_restauration_s_inscrivent_avec_le_nom_et_le_siret',
                'tests/Feature/Contacts/JournalDesFournisseursTest.php::test_un_geste_refuse_n_inscrit_rien',
                'tests/Feature/Contacts/FournisseursDeLaSocieteConcurrenceTest.php::test_deux_magasins_qui_corrigent_deux_champs_differents_de_la_meme_fiche_gardent_les_deux',
                'tests/Feature/Contacts/FournisseursDeLaSocieteConcurrenceTest.php::test_deux_magasins_qui_corrigent_le_meme_champ_refusent_la_seconde_correction',
                'tests/Feature/Filament/NouveauFournisseurDepuisUnAchatTest.php::test_qui_peut_creer_un_fournisseur_le_cree_depuis_la_facture_d_achat_et_il_est_choisi',
                'tests/Feature/Filament/NouveauFournisseurDepuisUnAchatTest.php::test_sans_le_droit_de_creer_un_fournisseur_la_fenetre_n_est_pas_offerte',
                'tests/Browser/Parcours/FournisseursDeLaSocieteTest.php › le responsable crée un fournisseur depuis la saisie d’une facture d’achat et le retrouve choisi',
            ],
        ],
        'fiches.siret-du-fournisseur-unique-dans-la-societe' => [
            'puce' => 'Clients, produits, fournisseurs',
            'regle' => 'Le SIRET d\'un fournisseur est unique dans la société, fiches archivées comprises ; une autre société peut avoir un fournisseur au même SIRET, et le refus ne révèle rien d\'elle.',
            'tests' => [
                'tests/Feature/Contacts/FournisseursDeLaSocieteTest.php::test_le_siret_d_un_fournisseur_est_unique_dans_la_societe_et_libre_ailleurs',
                'tests/Feature/Filament/FournisseurResourceTest.php::test_le_siret_d_un_fournisseur_d_un_autre_magasin_de_la_societe_est_refuse',
                'tests/Feature/Filament/FournisseurResourceTest.php::test_le_siret_d_un_fournisseur_d_une_autre_societe_est_accepte',
                'tests/Feature/Filament/NouveauFournisseurDepuisUnAchatTest.php::test_un_siret_deja_pris_dans_la_societe_est_refuse_dans_la_fenetre',
                'tests/Feature/Filament/NouveauFournisseurDepuisUnAchatTest.php::test_un_siret_pris_par_le_fournisseur_de_meme_identifiant_que_la_facture_est_refuse',
                'tests/Feature/Contacts/FournisseursDeLaSocieteConcurrenceTest.php::test_un_siret_enregistre_dans_un_autre_magasin_de_la_societe_pendant_une_creation_la_fait_refuser_avec_un_message',
            ],
        ],
        'fiches.fiche-du-fournisseur-dans-un-magasin' => [
            'puce' => 'Clients, produits, fournisseurs',
            'regle' => 'Dans un magasin, la fiche d\'un fournisseur montre son identité et les seuls achats et avoirs fournisseur de ce magasin : rien ne dit qu\'un autre magasin achète chez lui, ni où sa fiche a été créée ou modifiée.',
            'tests' => [
                'tests/Feature/Filament/FicheDUnFournisseurTest.php::test_la_fiche_ne_montre_que_les_achats_et_les_avoirs_du_magasin',
                'tests/Feature/Filament/FicheDUnFournisseurTest.php::test_la_fiche_ne_montre_ni_l_auteur_ni_le_magasin_de_la_creation',
                'tests/Feature/Filament/FicheDUnFournisseurTest.php::test_le_total_ne_compte_que_les_achats_valides_et_les_avoirs_emis',
                'tests/Feature/Filament/FicheDUnFournisseurTest.php::test_la_colonne_dernier_achat_ici_ne_lit_que_le_magasin',
                'tests/Feature/Achats/AchatsChezUnFournisseurTest.php::test_dans_le_magasin_ne_rend_que_les_achats_et_avoirs_de_ce_magasin',
                'tests/Feature/Filament/FournisseurResourceTest.php::test_la_confirmation_d_archivage_dit_ce_qui_suit_sans_parler_des_autres_magasins',
                'tests/Feature/TableauDeBord/SeriesDesGraphiquesTest.php::test_un_fournisseur_de_deux_magasins_n_a_qu_une_barre_sans_nom_de_magasin',
                'tests/Browser/Parcours/FournisseursDeLaSocieteTest.php › le responsable d’un second magasin retrouve le fournisseur créé dans le premier, sans rien de l’autre magasin',
            ],
        ],
        'fiches.fournisseurs-vus-par-le-proprietaire' => [
            'puce' => 'Clients, produits, fournisseurs',
            'regle' => 'Le propriétaire, et lui seul, voit dans l\'espace de la société chaque fournisseur, le magasin et l\'auteur de sa création et de sa dernière modification, et, pour chaque magasin, ses achats validés et ses avoirs fournisseur émis chez lui, en lecture seule.',
            'tests' => [
                'tests/Feature/Societe/FournisseursDeLaSocietePageTest.php::test_le_proprietaire_voit_chaque_fournisseur_de_la_societe_et_jamais_d_une_autre',
                'tests/Feature/Societe/FournisseursDeLaSocietePageTest.php::test_ni_un_administrateur_ni_un_compte_d_un_cabinet_ni_un_expert_comptable_n_ont_le_menu_ni_la_page',
                'tests/Feature/Societe/FournisseursDeLaSocietePageTest.php::test_la_fiche_dit_le_magasin_et_l_auteur_de_la_creation_et_de_la_derniere_modification',
                'tests/Feature/Societe/FournisseursDeLaSocietePageTest.php::test_les_achats_par_magasin_comptent_en_centimes_les_achats_valides_et_les_avoirs_emis',
                'tests/Feature/Societe/FournisseursDeLaSocietePageTest.php::test_la_page_est_en_lecture_seule',
                'tests/Feature/Achats/AchatsChezUnFournisseurTest.php::test_par_magasin_compte_les_achats_valides_et_les_avoirs_emis_de_chaque_magasin_en_centimes',
                'tests/Feature/Achats/AchatsChezUnFournisseurTest.php::test_par_magasin_ne_compte_jamais_une_autre_societe',
                'tests/Browser/Parcours/FournisseursDeLaSocieteTest.php › le propriétaire ouvre les fournisseurs de la société, une fiche, puis la fiche du fournisseur dans un magasin',
            ],
        ],
```

Dans la section « Achats et stock » (après `achats.fiche-produit-et-fournisseur-du-dernier-achat`) :

```php
        'achats.fournisseur-de-la-societe' => [
            'puce' => 'Achats et stock',
            'regle' => 'Le fournisseur d\'un achat, saisi à la main ou reçu par l\'API, est un fournisseur de la société, relu dans la société avant toute écriture ; la base refuse le fournisseur d\'une autre société, et un fournisseur archivé dans un magasin ne se valide plus sur un achat d\'aucun magasin avant sa restauration.',
            'tests' => [
                'tests/Feature/Contacts/FournisseursDeLaSocieteTest.php::test_le_fournisseur_d_une_autre_societe_deja_charge_est_refuse_sans_rien_ecrire',
                'tests/Feature/Contacts/FournisseursDeLaSocieteTest.php::test_la_base_refuse_qu_un_achat_ou_un_produit_vise_le_fournisseur_d_une_autre_societe',
                'tests/Feature/Contacts/FournisseursDeLaSocieteTest.php::test_un_achat_en_brouillon_d_un_autre_magasin_ne_se_valide_plus_apres_l_archivage',
                'tests/Feature/Achats/AchatsRecusParLApiChezLesFournisseursDeLaSocieteTest.php::test_un_achat_recu_par_l_api_chez_un_fournisseur_cree_dans_un_autre_magasin_de_la_societe_est_accepte',
                'tests/Feature/Achats/AchatsRecusParLApiChezLesFournisseursDeLaSocieteTest.php::test_un_achat_recu_par_l_api_avec_le_fournisseur_d_une_autre_societe_est_refuse_sans_rien_ecrire',
                'tests/Feature/Filament/FournisseurDUneFactureAchatTest.php::test_le_fournisseur_d_une_autre_societe_force_a_la_creation_est_refuse_sans_rien_ecrire',
                'tests/Feature/Filament/FactureAchatResourceTest.php::test_le_fournisseur_d_une_autre_societe_est_refuse_a_la_modification',
                'tests/Feature/Contacts/FournisseursDeLaSocieteConcurrenceTest.php::test_l_archivage_dans_un_magasin_attend_la_validation_d_un_achat_dans_un_autre',
                'tests/Feature/Contacts/FournisseursDeLaSocieteConcurrenceTest.php::test_la_validation_d_un_achat_pendant_l_archivage_du_fournisseur_dans_un_autre_magasin_est_refusee',
            ],
        ],
```

Dans la section « Charges et TVA » (après `charges.propositions-de-tva`) :

```php
        'charges.fournisseurs-proposes' => [
            'puce' => 'Charges et TVA',
            'regle' => 'Le fournisseur d\'une charge se saisit en texte libre ou se choisit parmi les fournisseurs non archivés de la société et ceux de ses charges, leur nom seulement, sans créer de fiche.',
            'tests' => [
                'tests/Feature/Charges/PagesDesChargesTest.php::test_les_fournisseurs_proposes_sont_ceux_de_la_societe_et_jamais_d_une_autre',
                'tests/Feature/Charges/PagesDesChargesTest.php::test_le_client_voit_le_mois_et_la_deductible_proposes_et_les_fournisseurs_de_la_societe',
            ],
        ],
```

Le développeur vérifie que `charges-et-tva.md` l.27 dit bien la même chose (« texte libre ou un fournisseur de la société, sans fiche nouvelle ») ; si une règle `charges.*` existante porte déjà ce point, il y ajoute les deux tests au lieu de créer `charges.fournisseurs-proposes`.

- La décision `FOURNISSEURS-SOCIETE-06-12` (l.7267) : remplacer `'a_venir' => '…'` par :

```php
                'regles' => ['fiches.fournisseurs-de-la-societe', 'fiches.fournisseur-cree-et-modifie-pour-toute-la-societe', 'fiches.siret-du-fournisseur-unique-dans-la-societe', 'fiches.fiche-du-fournisseur-dans-un-magasin', 'fiches.fournisseurs-vus-par-le-proprietaire', 'achats.fournisseur-de-la-societe', 'achats.fiche-produit-et-fournisseur-du-dernier-achat', 'charges.fournisseurs-proposes', 'produit.magasins-isoles'],
```

  La phrase de la décision sur la plateforme agréée (« liée à la société, chaque magasin avec son adresse de réception SIREN_SIRET ») redit la décision S2 de la série 4 (l.4015), qui garde son « a_venir » de l'étape 2 : rien à ajouter ici.

---

## 7. Découpage en parties

Les parties se suivent dans cet ordre. Chacune :
- commence par relire la CI de la tête poussée (toutes ses courses) ; rouge à cause du code de PILIQI, elle répare d'abord, dans un commit à part (« Réparation de la CI rouge de <commit> ») ;
- lance avant son commit `vendor/bin/pint --dirty --format agent` puis `vendor/bin/phpstan analyse --no-progress --memory-limit=3G`, et aucun test ;
- relit la CI de sa propre tête ; elle n'est faite que verte. Un échec de « Audit des dépendances » ne se répare pas et se signale en une ligne du compte rendu ;
- se fait relire (revue indépendante Opus 5.5 xhigh ; P1 aussi par le relecteur de la sécurité de l'isolation, Opus 5.5 xhigh) ; développement Sonnet 5.5 high.

Le changement de schéma de P1 casse tout ce qui lit `fournisseurs.magasin_id`, la relation `Magasin::fournisseurs()` ou `regleExisteDansLeMagasin()` d'un fournisseur. P1 réunit donc tout ce qui doit changer pour que la CI reste verte, y compris les points de P4a et deux lectures du § 2.2. La partie P3 (le semis) n'existe plus (§ 0) ; les noms P4b et P5 sont gardés pour ne pas changer les renvois du cahier.

| Partie | Contenu (renvois du cahier) | Fichiers | À finir avant la suivante |
|---|---|---|---|
| **P1 — Base, isolation, et tout ce que le schéma touche** | § 1 ; § 2.1 entier (avec `Fournisseur::CHAMPS_AUDITES`) ; § 2.2.4 (`SIRET_PRIS`) ; § 2.2.9 ; § 2.2.10 ; § 2.2.11 ; § 2.2.12 sauf `FactureAchatResource` ; § 2.3.1 sauf `GereLesExceptionsMetier` et `champsDeLaFiche()` ; § 2.3.6 ; § 6.1 ; tests P1 du § 6.2 ; § 6.3 (a) | les trois migrations ; `PorteLaSocieteDeSonMagasin.php` (nouveau) ; `BelongsToSociete.php` ; `Fournisseur.php` ; `Produit.php` ; `FactureAchat.php` ; `Magasin.php` ; `GardesDesCabinets.php` ; `ReglesDIsolation.php` ; `ControlesDeLaBase.php` ; `ControlesDeLApplication.php` ; `AppServiceProvider.php` ; `Proposable.php` ; `MagasinPolicy.php` ; `FournisseurPolicy.php` ; `CreerFactureAchatAction.php` ; `ModifierFactureAchatAction.php` ; `CreateFactureAchat.php`, `EditFactureAchat.php` (commentaires) ; `DoublonDUneFiche.php` ; `AchatsDuTableauDeBord.php` ; `SeriesDesGraphiques.php` ; `PageDesCharges.php` ; fichiers du § 2.2.12 (commentaires) ; `FournisseurResource.php` ; `EditFournisseur.php` ; `ProduitResource.php` ; `FournisseurFactory.php` (docblock) ; `tests/TestCase.php` ; les tests P1 nouveaux et adaptés ; `matrice-des-decisions.php` (a) | CI verte ; `grep -rn "fournisseurs()\|REFUS_AUTRE_MAGASIN\|regleExisteDansLeMagasin.*Fournisseur" app tests database` sans résultat pour un fournisseur |
| **P2 — Journal d'audit et achats d'un fournisseur** | § 2.2.1 à 2.2.3 ; § 2.2.5 à 2.2.8 ; tests P2 du § 6.2 | `CreerUneFicheAction.php` ; `ModifierUneFicheAction.php` ; `ArchiverUneFicheAction.php` ; `ActionAuditee.php` ; `NomsPolymorphes.php` ; `AfficheLeJournalDAudit.php` ; `AchatsChezUnFournisseur.php` (nouveau) ; `JournalDesFournisseursTest.php`, `FournisseursDeLaSocieteConcurrenceTest.php`, `AchatsChezUnFournisseurTest.php` (nouveaux) | CI verte, groupe `concurrence` compris |
| *(attente)* | Images I1 à I5 proposées à l'éditeur dès la fin de P1 ; acceptées avant P4b | — | images acceptées |
| **P4b — Écrans** | § 2.3.2 à 2.3.5 ; § 2.3.7 ; `GereLesExceptionsMetier` et `champsDeLaFiche()` (§ 2.3.1) ; commentaires de `FactureAchatResource` (§ 2.2.12) ; tests P4b du § 6.2 | `FournisseurResource.php` ; `ViewFournisseur.php` (nouveau) ; `FactureAchatResource.php` ; `FournisseurDeLaSocieteResource.php` et ses pages (nouveaux) ; `FicheDUnFournisseurTest.php`, `NouveauFournisseurDepuisUnAchatTest.php`, `FournisseursDeLaSocietePageTest.php`, `tests/Browser/Parcours/FournisseursDeLaSocieteTest.php` (nouveaux) ; `FactureAchatResourceTest.php` ; `FournisseurResourceTest.php` ; `inventaire-des-actions.php` ; les balayages si leur liste de pages n'est pas générée | CI verte, navigateur compris |
| **P5 — Règles écrites et matrice** | § 2.4 ; § 3.3 ; § 6.3 (b) | `.claude/rules/societe-et-magasins.md` ; `.claude/rules/facture-electronique.md` ; `.claude/rules/isolation-et-lectures.md` ; `CLAUDE.md` (seulement si Q5 = oui) ; `matrice-des-decisions.php` (b) | CI verte ; étape cochée dans `.claude/feuille-de-route.md` |

Fichiers touchés par deux parties, toujours l'une après l'autre, jamais en même temps :
- `FournisseurResource.php` et `FournisseurResourceTest.php` (P1 puis P4b) : P1 doit garder la ressource en état de marche après le changement de schéma (portée Filament, règle d'unicité), et P4b dessine l'écran une fois l'image acceptée ;
- `matrice-des-decisions.php` (P1 puis P5) : la matrice ne peut citer un test qu'une fois écrit, et ne peut garder un test retiré.

Aucune autre paire de parties ne partage un fichier. P2 peut se coder pendant que l'éditeur regarde les images.

---

## 8. Risques et questions à l'éditeur

### 8.1 Risques

- **R1 — Le semis, lancé à chaque envoi par un test hors du groupe `semis`.** `tests/Browser/Parcours/DonneesSemeesTest.php` lance `db:seed` (il n'a pas `#[Group('semis')]`) : la CI de chaque envoi passe donc tout le semis, et sa vérification de l'isolation de toute la base. Lecture du code du semis : il crée ses fournisseurs par `CreerUneFicheAction`, dans un magasin, et les retrouve par `where('nom', …)->sole()` dans le magasin. Les noms sont tous distincts dans chaque société (Maison Ferrand : Grossiste Lumière, Papeterie du Centre, Parfums de Monte-Carlo, Atelier Lin et Laine, Artisans de la Caraïbe, Cirerie Montagne, Verrerie du Perche, Maison Delcourt Textiles, Emballages Bourdon, Fournitures Lacroix, Paniers de Provence ; l'épicerie : Coopérative du Sud, Les Coffrets du Terroir). Aucun SIRET n'y est semé deux fois (trois SIRET en tout : Grossiste Lumière, Atelier Lin et Laine, Les Coffrets du Terroir). Aucun compte de cabinet n'y écrit de fournisseur. Vérifié en lecture : `grep -rn "fournisseurs()\|REFUS_AUTRE_MAGASIN\|regleExisteDansLeMagasin\|table('fournisseurs')" database` ne rend rien ; `GestesDuMagasin::fiche()` crée chaque fiche par `CreerUneFicheAction` dans `dans()`, c'est-à-dire dans un magasin ; aucun `insert` direct dans `produits`, `factures_achat` ni `fournisseurs` sous `database/`. Le semis ne devrait donc pas casser : Q6 n'est pas bloquante pour commencer P1. S'il casse quand même, le lot ne le répare pas : la partie s'arrête et pose Q6, qui devient alors bloquante.
- **R2 — Comptes du semis.** P2 ajoute une entrée au journal d'audit par fournisseur semé et une pour l'archivage de Papeterie du Centre. `SemisCompletTest` (groupe `semis`, lancé seulement à la main) verra donc d'autres nombres de lignes de `journal_audit`, et peut-être de `fournisseurs` s'il compte les fiches par magasin. Le lot ne touche pas ce test (décision de l'éditeur) : à la prochaine relance du semis, ces nombres sont à reprendre.
- **R3 — `SocieteScope` sans contexte.** Toute lecture d'un fournisseur sans société posée lève `TenantContextMissingException` (fermé, voulu). Les lectures relues (§ 2.2.12, 3.2) ont toutes la société. Une lecture oubliée se verrait en CI par cette exception, jamais par une fuite.
- **R4 — Filament et la portée du magasin.** Sans `$isScopedToTenant = false`, Filament filtrerait par une relation que `Magasin` n'a plus et la page planterait. Le Select de relation de la facture d'achat, lui, garde sa règle « exists » par `regleDuChoixDansSaPortee()` (§ 2.1.10) : à prouver par `FournisseurDUneFactureAchatTest` n° 2.
- **R5 — `ignoreRecord` dans la fenêtre de création.** Dans une fenêtre ouverte depuis la facture, l'enregistrement du formulaire est la facture : d'où la fermeture `ignorable`. Prouvé par `NouveauFournisseurDepuisUnAchatTest` n° 4.
- **R6 — Garde des magasins ouverts.** Un nom de colonne faux dans un argument rendrait la garde muette. Elle est fermée par le `RAISE` SQL et par le contrôle PHP à la pose ; tous deux sont testés.
- **R7 — Archivage sans `saving`.** `delete()` ne déclenche pas `saving` ; le `save()` de `noterSonAuteur()` qui précède pose le magasin de l'écriture. Un futur archivage qui sauterait ce `save()` laisserait l'ancien magasin : la garde contrôlerait alors l'auteur dans l'ancien magasin. Le test n° 10 de `FournisseursDeLaSocieteTest` le surveille.
- **R8 — Insertions directes.** Relevé complet en lecture (`tests`, `database`, `app` ; `DB::table(...)->insert`, `insertGetId`, `upsert`, `insert into`, `createQuietly`, `saveQuietly`, `withoutEvents`) : `produits` à `tests/Feature/Catalogue/ProduitTest.php` l.119 et l.145 et `tests/Feature/Filament/ProduitResourceTest.php` l.330 ; `fournisseurs` à `tests/Feature/Cabinets/MagasinsOuvertsAuCabinetTest.php` l.320 ; aucun dans `factures_achat` (`FactureAchatActionsTest` l.1834 ne fait que chercher le texte `insert into "factures_achat"` dans les requêtes relevées, et reste juste). Aucune écriture sans événements sur ces trois modèles : `PorteLaSocieteDeSonMagasin` remplit donc toujours `societe_id`. Une insertion ajoutée d'ici P1 se verrait en CI par une violation `NOT NULL`.
- **R9 — Libellés des graphiques.** Un fournisseur n'a plus de nom de magasin dans « Meilleurs fournisseurs ». Un test du jeu de données qui l'attendrait est à corriger avec la règle, jamais affaibli.
- **R10 — Coût de « Dernier achat ici ».** Deux sous-requêtes par ligne de la liste, servies par l'index `(magasin_id, fournisseur_id)` ; la liste est paginée. Si la CI montre une lenteur, ne garder qu'une sous-requête (le jour calculé en SQL est exclu, seul `Calendrier` connaît un fuseau) : en parler dans le compte rendu de P4b.
- **R11 — Texte attendu de `clesComposees()`.** Le signalement des clés d'une table de société vers un magasin (`ControlesDeLaBase` l.415) change de texte attendu (§ 2.1.8) ; aucun test ne cite l'ancien aujourd'hui ; le signalement d'une clé simple est prouvé par `VerificationDeLIsolationTest` n° 9 (§ 6.2, P1).
- **R12 — Plateforme agréée (étape 2).** La réception des factures (étape 2) devra reconnaître un fournisseur par son SIRET parmi ceux de la société (`SocieteScope`), jamais par une lecture hors de la société : à écrire dans le cahier de l'étape 2.
- **R13 — Bases modèles de la démonstration.** Leur construction passe le semis et `app:verifier-isolation` (tâche « copies », lancée à la main). Le lot ne les touche pas. Une base modèle qui ne se construirait plus ne serait pas réparée par ce lot (décision de l'éditeur).
- **R14 — Audit des dépendances.** Un échec de cette tâche ne se répare pas avant la mise en production : chaque compte rendu de partie le signale en une ligne.

### 8.2 Questions à l'éditeur, chacune avec la recommandation de Claude

- **Q1 — Archivage d'un fournisseur pour toute la société.** Archiver un fournisseur dans un magasin le retire de tous les magasins, et un achat en brouillon d'un autre magasin chez lui ne se valide plus qu'après sa restauration (le message le dit, sans nommer de magasin). **Recommandation : oui**, c'est la suite logique d'une fiche de la société ; un magasin qui en a encore besoin le restaure, geste inscrit au journal.
- **Q2 — Page « Fournisseurs » de l'espace de la société en lecture seule.** Les fiches se créent et se modifient dans les magasins (le magasin de chaque écriture est retenu et la garde des cabinets en dépend). **Recommandation : oui, lecture seule.**
- **Q3 — Qui voit cette page.** `catalogue.md` dit « le propriétaire voit tout depuis l'espace de la société ». Un administrateur, même limité à quelques magasins, y verrait les achats des autres. **Recommandation : le propriétaire seul.** Un administrateur pourra l'avoir plus tard par une autorisation cochée, limitée à sa portée, si l'éditeur le demande.
- **Q4 — Auteur et magasin sur la fiche dans un magasin.** **Recommandation : ne pas les montrer** (ni l'auteur, ni le magasin de création ou de modification). Ils sont au journal d'audit et sur la page du propriétaire. Les montrer dirait qu'un autre magasin existe.
- **Q5 — CLAUDE.md, point 2.** Écrire la règle des clés « magasin → société » et celle de la relecture d'un fournisseur dans la société (texte au § 2.4.4, plus « Fiches : … un client ou un produit dans le magasin actif, un fournisseur dans la société du magasin actif »). **Recommandation : oui** ; sinon la matrice garde le texte actuel et le contrôle de la base cite « Produit ».
- **Q6 — `DonneesSemeesTest`, qui sème toute la base à chaque envoi.** Si le lot le faisait tomber (R1), faut-il réparer le seul geste du semis en cause, ou ranger ce test dans le groupe `semis`, lancé à la main comme le reste du semis arrêté ? **Recommandation : le ranger dans le groupe `semis`**, qui est sa vraie place depuis l'arrêt du semis ; d'ici la réponse, le lot ne change ni le semis ni ce test.

### 8.3 Ce qui reste hors du lot

- La réception des factures par la plateforme agréée et la reconnaissance du fournisseur par son SIRET (étape 2, R12).
- Le semis et les bases modèles (décision de l'éditeur, R1, R2, R13).

## § 9. Réponses de l'éditeur (06/12/2026) : elles priment sur le cahier

- **Q1 : seule la société archive.**
  - Un magasin crée et modifie une fiche, mais ne l'archive ni ne la restaure jamais.
  - Les actions « Archiver » et « Restaurer » disparaissent du panneau d'un magasin : liste, fiche, actions groupées.
  - Le panneau d'un magasin ne montre plus les fournisseurs archivés : pas de filtre « Archivés ». Un document existant garde le nom de son fournisseur.
  - Un brouillon chez un fournisseur archivé ne se valide plus avant sa restauration, avec une alerte claire qui ne nomme personne.
- **Q2 + Q3 : la page « Fournisseurs » de l'espace de la société est modifiable.**
  - Elle sert au propriétaire et à l'administrateur coché d'une nouvelle autorisation de société, « Gérer les fournisseurs de la société ».
  - Cette autorisation entre au référentiel des autorisations de société, comme les autres cases d'administrateur. Elle n'est jamais précochée et ne se coche jamais pour un cabinet ni pour un expert-comptable.
  - La page crée, modifie, archive et restaure les fiches.
  - Elle montre les achats et avoirs de chaque magasin. Pour un administrateur, elle ne montre que ceux des magasins de sa portée, sans aucun nom ni nombre des autres.
  - Une fiche créée ou modifiée depuis l'espace de la société n'a pas de magasin d'écriture : `cree_dans` et `modifie_dans` deviennent nullables, nul voulant dire « l'espace de la société ». La base n'accepte nul que pour une écriture faite hors d'un magasin, par le propriétaire ou un administrateur autorisé.
  - La phrase grise de la fiche de société dit « Créée le … dans l'espace de la société par … » ou « … dans le magasin … par … ».
  - Chaque geste s'inscrit au journal d'audit de la société.
- **Q4 : dans un magasin, la fiche ne montre ni l'auteur ni le magasin de création ou de modification.**
- **Q5 : oui.**
- **Q6 : sans objet.** `DonneesSemeesTest` est déjà dans le groupe `semis`.
- **Images I1 à I5 acceptées** (06/12/2026), dans leur version refaite d'après ce § 9 (`images-ecrans/fournisseurs-societe/`, jamais commitées) : les écrans se codent exactement comme elles, avec ce qui suit.
  - Message du SIRET déjà pris, dans un magasin : « Ce SIRET est déjà celui d'un autre fournisseur de la société, peut-être archivé : demandez à la société de le restaurer. »
  - Colonne « Créée dans » de I4 : « La société » quand `cree_dans` est nul ; pour un administrateur, « — » pour un magasin hors de sa portée, que la phrase grise de I5 ne nomme pas non plus (elle omet alors « dans le magasin … »).
  - Menu de l'espace de la société pour un administrateur : seules les entrées que ses autorisations ouvrent, jamais le journal d'audit, les administrateurs ni l'expert-comptable de la société (l'image I5 « administrateur » garde le menu du propriétaire : c'est le code qui fait foi).
