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

---

## 1. Schéma final des tables touchées (texte exact des migrations)

Une seule migration de création par table : on modifie la migration de création existante, jamais une migration `add_…`. Aucun code de reprise de données. `php artisan migrate:fresh --seed` reconstruit tout.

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
- Les fabriques (`ProduitFactory`, `FactureAchatFactory`) ne changent pas : le hook `creating` pose `societe_id`.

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

Le texte attendu du deuxième signalement passe de `'(societe_id, magasin_id) vers magasins (societe_id, id)'` à `'(societe_id, magasin) vers magasins (societe_id, id)'`. Avant de changer ce texte, le développeur cherche `grep -rn "vers magasins (societe_id, id)" tests` et met à jour l'attente trouvée. Le docblock de la méthode ajoute le troisième patron.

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

`Fournisseur::CHAMPS_AUDITES` est une nouvelle constante publique du modèle :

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

Chaque écran ne se code qu'une fois son image acceptée (§ 4). P4a ne demande aucune image : ce sont des corrections de comportement et de texte, sans rien de nouveau à l'écran.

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

#### 2.3.6 P4b — `app/Filament/App/Resources/ProduitResource.php`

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
| L7 | `app:verifier-isolation` | Tâche de nuit, semis, modèles de démonstration | Identifiants des fournisseurs par société | SQL explicite par société | `VerificationDeLIsolationTest` (§ 6) |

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
| Semis (`GestesDuMagasin::dans()`) | oui | oui | `SocieteScope` | `sole()` par nom : noms uniques dans chaque société (§ 5) |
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
