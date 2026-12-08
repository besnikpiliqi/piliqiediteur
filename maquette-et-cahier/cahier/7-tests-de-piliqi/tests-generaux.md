# Tests généraux

8 décembre 2026

Les tests de ce fichier ne dépendent d'aucun module de la maquette : ils tiennent ce que les règles demandent partout
(schéma réel de PostgreSQL, vérification de nuit, modèles et scopes, adresses, messages, demandes répétées,
concurrence, cas de référence, navigateur, heures, qualité du code). La forme d'une entrée est dans
`0-lire-ce-cahier.md`.

## Ce que chaque lot y ajoute

Un test général s'écrit une fois, par le lot que nomme son champ « Lot » ; les lots suivants l'étendent sans changer sa
clé :

- une table nouvelle n'ajoute rien à écrire aux tests qui lisent le catalogue de PostgreSQL (`SchemaReelTest`,
  `BaseDeDonneesTest`, `ColonnesDeTempsTest`) : ils la trouvent d'eux-mêmes ; le lot l'inscrit dans
  `ReglesDIsolation`, dans `tests/Fixtures/schema-du-cahier.json` (copie de la maquette) et dans le jeu sain et les
  défauts plantés de `VerifierIsolationTest` ;
- un modèle nouveau est trouvé par `ModelesEtScopesTest` et `DesignationParUuidTest`, qui parcourent `app/Domain/*/Models` ;
  le lot ajoute sa fabrique à `Tests\Support\JeuDIsolation` ;
- une lecture permise nouvelle ajoute son service dans `app/Domain/Tenancy/LecturesPermises/` et rien d'autre :
  `LecturesPermisesTest` la relie à sa puce de `isolation-et-lectures.md` ;
- un geste à jeton nouveau s'ajoute à `App\Domain\Tenancy\GestesAJeton::LISTE` ; un geste d'affichage nouveau à
  `tests/Browser/Support/GestesDAffichage.php` ; une page nouvelle est trouvée par la liste des routes ;
- une famille de calcul nouvelle ajoute ses cas aux deux fichiers de `tests/Fixtures/cas-de-reference/` et son test
  de rejeu (ci-dessous, « Cas de référence ») ;
- une tâche nouvelle du planificateur est trouvée par `PlanificateurTest` ; un effacement nouveau s'ajoute à
  `App\Domain\Rgpd\Effacements::LISTE` ;
- chaque lot recopie `tests/Fixtures/cahier-des-tests.json` quand ce cahier change, et ajoute son nom à
  `tests/Fixtures/lots-faits.json` dans le dernier commit du lot.

## Données communes

- **`Tests\TestCase`** (L01) : chaque test fige l'horloge à `self::INSTANT_DE_DEPART`, `2027-03-15T10:00:00+01:00`
  (heure de Paris), par `Carbon::setTestNow()`, et sème Faker par `crc32(static::class . '::' . $this->name())` ; un
  test qui a besoin d'un autre instant le fige lui-même, toujours écrit avec son fuseau.
- **`Tests\Support\JeuDIsolation`** (L03, complété par L04 pour les comptes et par chaque lot pour ses fiches) :
  - société A « Atelier Morel » (type « Entreprise », validée, réel normal mensuel) : établissement A1 « Morel Lyon »
    (métropole, calendrier de Paris, établissement principal) et A2 « Morel Fort-de-France » (Martinique) ;
  - société B « Boulangerie Lebrun » (type « Entreprise », validée, franchise en base) : établissement B1 « Lebrun
    Nantes » (métropole) ;
  - cabinet C « Cabinet Ferrand » (type « Cabinet d'expertise comptable », vérifié, dès L46) lié à A, avec ses
    comptes CP, CS, CC, CL (dès L48) ; l'expert-comptable déclaré EC de B (dès L50) ;
  - comptes de A, aux codes de la maquette (`PLAN-BASE-DANS-LE-NAVIGATEUR.md`, 1.15) : P (propriétaire, « Je vends
    moi-même ici » coché dans A1 seulement), AT (administrateur de tous les établissements), AS (administrateur de A1
    seul), R (responsable de A1), V (vendeur de A1), O (observateur de A1) ; P de B ;
  - SIREN et SIRET pris dans `fictif/numeros-fictifs.json` de la maquette, jamais inventés ; adresses e-mail sur
    `.example`.
- **Base** : PostgreSQL 18 de la CI, recréée par les migrations (`RefreshDatabase`) ; les tests du groupe
  `concurrence` utilisent `DatabaseMigrations` et deux connexions réelles.

## Socle technique

### `tests/Feature/Socle/BaseDeDonneesTest` · `test_moteur_php_8_5_et_postgresql_18`

- **Lot** : L01.
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · PHP 8.5 et PostgreSQL 18 en production, en
  - `CLAUDE.md` · Les instants s'enregistrent, se comparent et se calculent
- **Données de départ** : la base de test, sans table métier.
- **Geste** : lire `PHP_VERSION`, `DB::connection()->getDriverName()` et `SHOW server_version_num`.
- **Résultat attendu** : `PHP_MAJOR_VERSION` 8 et `PHP_MINOR_VERSION` 5 ; pilote `pgsql` ; `server_version_num`
  entre 180000 et 189999. Tout autre moteur ou version fait échouer le test avec un message qui nomme la version lue.
- **Variantes d'isolation** : sans objet : aucune donnée d'une société.

### `tests/Feature/Socle/BaseDeDonneesTest` · `test_base_en_utf8_et_collation_c_utf8`

- **Lot** : L01 ; chaque lot qui crée une table est couvert sans rien écrire (le test lit le catalogue).
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · Collation : la base PostgreSQL est en UTF8
- **Données de départ** : la base migrée.
- **Geste** : `SELECT pg_encoding_to_char(encoding), datcollate, datctype FROM pg_database WHERE datname = current_database()` ;
  puis, pour chaque colonne de texte du schéma `public`, `pg_attribute.attcollation` joint à `pg_collation`.
- **Résultat attendu** : encodage `UTF8`, `datcollate` et `datctype` égaux à `C.UTF-8` ; aucune colonne avec une
  autre collation que celle de la base (le message nomme la table et la colonne fautives).
- **Variantes d'isolation** : sans objet.

### `tests/Feature/Socle/BaseDeDonneesTest` · `test_session_en_utc_et_aucune_heure_par_defaut`

- **Lot** : L01 (migration du socle qui règle le fuseau de la base) ; chaque table nouvelle est lue d'elle-même.
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · Instants et jours :
  - `outillage.md` · les instants (horodatages) s'enregistrent, se comparent et se
  - `CLAUDE.md` · Les instants s'enregistrent, se comparent et se calculent
- **Données de départ** : la base migrée ; une migration d'essai, dans `tests/Fixtures/migrations-essai/`, qui pose
  `DEFAULT now()` sur une colonne `timestamptz`.
- **Geste** : `SHOW TimeZone` sur la connexion de l'application ; lecture de `pg_attrdef` pour chaque colonne de type
  `timestamptz`, `timestamp` ou `date` ; puis la migration d'essai appliquée sur une base jetable et le même contrôle.
- **Résultat attendu** : `TimeZone` vaut `UTC` ; aucune colonne `timestamp without time zone` ; aucune valeur par défaut
  qui lit l'heure (`now()`, `CURRENT_TIMESTAMP`, `CURRENT_DATE`, `LOCALTIMESTAMP`, `clock_timestamp()`,
  `statement_timestamp()`, `transaction_timestamp()`) ; la migration d'essai fait échouer le contrôle, qui nomme la
  table et la colonne.
- **Variantes d'isolation** : sans objet.

### `tests/Unit/Socle/ConfigurationTest` · `test_application_en_utc_et_en_francais`

- **Lot** : L01.
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · les instants (horodatages) s'enregistrent, se comparent et se
  - `CLAUDE.md` · Les instants s'enregistrent, se comparent et se calculent
- **Données de départ** : la configuration chargée par l'application de test.
- **Geste** : lire `config('app.timezone')`, `date_default_timezone_get()`, `config('app.locale')`,
  `config('app.fallback_locale')` et `config('database.connections.pgsql.timezone')`.
- **Résultat attendu** : `UTC`, `UTC`, `fr`, `fr`, `UTC` ; `lang/fr` contient `validation.php`, `pagination.php`,
  `passwords.php` et `auth.php`, sans aucune phrase anglaise (aucune valeur égale à celle de `lang/en` du cadre).
- **Variantes d'isolation** : sans objet.

### `tests/Unit/Qualite/DepotTest` · `test_licence_php_et_extensions_de_composer_json`

- **Lot** : L01.
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · Licence propriétaire.
  - `outillage.md` · Extensions PHP gd, openssl, zip et pdo_pgsql, déclarées
  - `outillage.md` · PHP 8.5 et PostgreSQL 18 en production, en
- **Données de départ** : `composer.json` et `composer.lock` du dépôt.
- **Geste** : lire les deux fichiers.
- **Résultat attendu** : `license` vaut `proprietary` ; `require.php` n'accepte que 8.5 (`~8.5.0`) ; `require` déclare
  `ext-gd`, `ext-openssl`, `ext-pdo_pgsql`, `ext-sodium` et `ext-zip` (`cahier/5`, 2.2 : `sodium` signe le registre
  de la caisse) ; `config.platform.php` vaut une version 8.5 ; aucun paquet de `composer.lock` n'exige une autre
  extension que celles déclarées ou celles du cœur de PHP (liste écrite dans le test).
- **Variantes d'isolation** : sans objet.

### `tests/Unit/Qualite/DepotTest` · `test_aucun_outil_node_hors_de_playwright`

- **Lot** : L01.
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · Aucun outil Node (Vite, Tailwind) tant qu'aucun thème
  - `ecrans.md` · Aucun écran n'utilise une classe de style absente
- **Données de départ** : `package.json`, `package-lock.json` et la racine du dépôt.
- **Geste** : lire `package.json` ; chercher à la racine `vite.config.*`, `tailwind.config.*`, `postcss.config.*`,
  `webpack.mix.js`.
- **Résultat attendu** : `dependencies` vide ou absent ; `devDependencies` ne contient que `@playwright/test` à la
  version exacte `1.65.1` ; aucun des fichiers cherchés n'existe ; `resources/css/piliqi/` ne contient que des
  fichiers `.css` écrits à la main (aucune directive `@tailwind`, `@apply`, `@import` d'un paquet).
- **Variantes d'isolation** : sans objet.

### `tests/Unit/Qualite/DepotTest` · `test_aucun_programme_unix_exige`

- **Lot** : L01 ; L08 ajoute `qpdf` et `clamdscan` à la liste fermée des programmes appelés.
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · Poste de l'éditeur sous Windows (XAMPP) : aucun
  - `CLAUDE.md` · Les instants s'enregistrent, se comparent et se calculent
- **Données de départ** : `composer.json` (section `scripts`), `README.md` (liste des commandes permises sur le poste),
  le code de `app/`, `routes/`, `config/`, `database/`.
- **Geste** : relever chaque script de `composer.json`, chaque commande du README et chaque appel de `exec`,
  `shell_exec`, `system`, `passthru`, `proc_open`, `popen`, de l'opérateur `` ` `` et de `Symfony\Component\Process\Process`
  ou `Illuminate\Support\Facades\Process`.
- **Résultat attendu** : aucun script ni aucune commande du README n'appelle `cp`, `mv`, `rm`, `sh`, `bash`, `sed`,
  `awk`, `grep`, `find`, `xargs`, `chmod`, `ln`, `make` ; chaque appel d'un programme dans le code vise un programme de
  la liste fermée (`qpdf`, `clamdscan`), par un chemin lu dans la configuration (`QPDF_BINAIRE`, `CLAMAV_BINAIRE`), et
  rien d'autre.
- **Variantes d'isolation** : sans objet.

### `tests/Unit/Qualite/DepotTest` · `test_ci_une_course_par_envoi_sur_php_8_5_et_postgresql_18`

- **Lot** : L01.
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · La CI tourne une seule fois par envoi
  - `outillage.md` · PHP 8.5 et PostgreSQL 18 en production, en
- **Données de départ** : `.github/workflows/tests.yml` et `.github/workflows/audit-quotidien.yml`.
- **Geste** : lire les deux fichiers (YAML lu par `symfony/yaml`).
- **Résultat attendu** : `on` de `tests.yml` ne contient que `push` (branches `main` et `claude/**`), `schedule` et
  `workflow_dispatch`, jamais `pull_request` ni `pull_request_target` ; chaque tâche tourne sur `ubuntu-24.04` ; la
  version de PHP de chaque tâche est `8.5` et le service de base `postgres:18` (aucune matrice d'autres versions) ;
  chaque `uses:` est fixé par une empreinte de 40 caractères hexadécimaux ; les tâches « Semis complet » et « Bases
  modèles de la démonstration » n'existent pas ; `audit-quotidien.yml` tourne chaque jour à `17 5 * * *`.
- **Variantes d'isolation** : sans objet.

### `tests/Unit/Qualite/DepotTest` · `test_dependabot_arrete`

- **Lot** : L01 ; L87 remet Dependabot en route et change ce test pour qu'il vérifie le contraire (aucune limite
  `open-pull-requests-limit`), dans le même commit.
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · Dependabot est arrêté (`open-pull-requests-limit: 0`). À la mise
- **Données de départ** : `.github/dependabot.yml`.
- **Geste** : lire le fichier.
- **Résultat attendu** : chaque entrée de `updates` (composer, npm, github-actions) porte `open-pull-requests-limit: 0`.
- **Variantes d'isolation** : sans objet.

### `tests/Unit/Qualite/DepotTest` · `test_ci_passe_la_suite_sous_faketime`

- **Lot** : L01.
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · Tests sans hasard ni heure réelle :
  - `outillage.md` · la suite passe aussi, sur PostgreSQL, sous faketime
- **Données de départ** : `.github/workflows/tests.yml`.
- **Geste** : lire la tâche « Heures limites ».
- **Résultat attendu** : la tâche existe, installe `faketime`, et lance la suite complète (PHP et le serveur
  PostgreSQL sous le même `FAKETIME`) à chacun de ces instants, un par course de sa matrice :
  - changement d'année à Paris : `2027-12-31 23:30:00` heure de Paris (`2027-12-31T22:30:00Z`) ;
  - changements d'heure de Paris : `2027-03-28T00:30:00Z` et `2027-10-31T00:30:00Z` ;
  - changements d'heure de Saint-Pierre-et-Miquelon, deuxième dimanche de mars et premier dimanche de novembre :
    `2027-03-14T04:30:00Z` et `2027-11-07T03:30:00Z` ;
  - nuit où le jour de Paris n'est pas celui de l'UTC : `2027-06-15T22:30:00Z` ;
  - nuit où le jour d'un territoire d'outre-mer n'est pas celui de l'UTC : `2027-06-15T02:30:00Z` (encore le 14 en
    Martinique) et `2027-06-15T21:30:00Z` (déjà le 16 à La Réunion).
  Le README dit comment la lancer (sur la CI seulement : `faketime` n'existe pas sur le poste Windows).
- **Variantes d'isolation** : sans objet.

## Qualité du code

### `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`

- **Lot** : L01.
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
- **Données de départ** : fichiers d'essai dans `tests/Qualite/Temoins/` : un `@var` devant une variable locale, un
  `@phpstan-var` en ligne, un `@psalm-var` en ligne, un `@phpstan-ignore-next-line`, un `phpstan.neon` avec
  `ignoreErrors`, et un fichier conforme (`@var` devant une propriété et devant une constante, `@param`, `@return`).
- **Geste** : `php tests/Qualite/qualite.php seuils` lancé par `Process` sur chaque témoin.
- **Résultat attendu** : chaque témoin fautif fait sortir la commande avec le code 1 et le message « type donné en
  ligne par un commentaire » (ou « silence de PHPStan ») suivi du fichier et de la ligne ; le fichier conforme sort
  avec 0.
- **Variantes d'isolation** : sans objet.

### `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_seuil_qui_baisse`

- **Lot** : L01.
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 3. Tests : Claude ne lance aucun test
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
- **Données de départ** : un `seuils.json` de référence et des copies modifiées : un seuil de couverture d'une partie
  baissé de 0,1, un seuil de mutation baissé, le niveau de Larastan passé de 10 à 9, un chemin retiré de l'analyse,
  un `phpstan.neon` qui ne suit pas `seuils.json`.
- **Geste** : `php tests/Qualite/qualite.php seuils <ancien seuils.json>` pour chaque copie.
- **Résultat attendu** : code de sortie 1 et un message qui nomme le seuil ou le réglage en baisse, pour chaque
  copie ; 0 quand les seuils sont égaux ou plus hauts.
- **Variantes d'isolation** : sans objet.

### `tests/Unit/Qualite/QualiteTest` · `test_resume_des_tests_refuse_un_test_saute`

- **Lot** : L01.
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 3. Tests : Claude ne lance aucun test
  - `CLAUDE.md` · 4. Si un test échoue dans la CI,
- **Données de départ** : trois rapports d'essai (JUnit et TeamCity) dans `tests/Fixtures/rapports-essai/` : un
  rapport sans saut, un avec un test sauté (`markTestSkipped`), un avec un test incomplet.
- **Geste** : `php tests/Qualite/resume-des-tests.php <rapport>` pour chacun.
- **Résultat attendu** : 0 pour le rapport sans saut ; 1 pour les deux autres, avec le nom du test sauté ou incomplet.
- **Variantes d'isolation** : sans objet.

### `tests/Unit/Qualite/CodeCompletTest` · `test_aucun_raccourci_ni_fonction_vide`

- **Lot** : L01 ; il lit tout le code à chaque course, donc chaque lot est couvert sans rien écrire.
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 1. Jamais de raccourci : pas de `// ...`,
- **Données de départ** : `app/`, `config/`, `database/`, `routes/`, `resources/`, `lang/`, `tests/` (hors
  `tests/Qualite/Temoins/` et ce fichier de test).
- **Geste** : lire chaque fichier ; analyser les fichiers PHP avec `nikic/php-parser` (déjà installé par Larastan).
- **Résultat attendu** : aucun `TODO`, `FIXME`, `XXX`, `// ...`, `/* ... */`, « reste inchangé », « à compléter » ;
  aucune méthode ni fonction au corps vide, hors un constructeur privé et une méthode d'une interface ; aucun
  `throw new \Exception('Not implemented')` ni équivalent. Le message nomme chaque fichier et chaque ligne.
- **Variantes d'isolation** : sans objet.

### `tests/Unit/Qualite/VocabulaireTest` · `test_aucun_magasin`

- **Lot** : L01 ; chaque lot est couvert sans rien écrire.
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · Vocabulaire (décision du 07/12/2026) : PILIQI parle d'établissements,
  - `societe-et-etablissements.md` · PILIQI parle d'établissements, jamais de magasins, partout :
- **Données de départ** : `app/`, `config/`, `database/`, `routes/`, `resources/`, `lang/`, `tests/` (hors ce
  fichier de test), `README.md`.
- **Geste** : chercher, sans tenir compte de la casse ni des accents, `magasin` et `store` employé comme nom d'un lieu
  de vente (`Store`, `store_id`, `stores`), dans les noms de classes, de tables, de colonnes, de routes, de clés du
  catalogue, et dans les textes.
- **Résultat attendu** : aucune occurrence ; la méthode `store()` d'un contrôleur ou du stockage de fichiers de Laravel
  (`Storage`, `->store(`) n'est pas visée (liste fermée écrite dans le test).
- **Variantes d'isolation** : sans objet.

### `tests/Unit/Qualite/DemonstrationAbsenteTest` · `test_aucune_trace_du_site_de_demonstration`

- **Lot** : L01.
- **Groupe** : aucun.
- **Règles protégées** :
  - `demonstration.md` · elle remplace le site de démonstration (copies, bases
  - `demonstration.md` · le premier lot du code supprime ce site
  - `caisse-et-clotures.md` · Mode d'entraînement de la caisse : aucun. La
  - `ecrans.md` · Ce qui n'est que de la démonstration dans
- **Données de départ** : le dépôt, la base migrée, la liste des routes et des commandes.
- **Geste** : chercher dans `config/`, `.env.example`, `app/`, `routes/`, `resources/`, `lang/`, `database/` ; lire
  `php artisan route:list --json`, `php artisan list --format=json` et `Schedule::events()`.
- **Résultat attendu** :
  - aucun réglage `PILIQI_SITE` ni `piliqi.site` ; aucune table, route, commande ni tâche dont le nom contient
    `demonstration`, `demo`, `modele` ou `entrainement` ;
  - aucun code d'événement JET 100 ni 105 dans l'énumération des événements de la caisse ;
  - aucun texte « Qui regarde », « Parcours guidé », « Réinitialiser » (au sens de la démonstration), « Écran
    proposé », ni de bandeau « Démonstration » dans `resources/` et `lang/` ; aucune clé `demonstration.*` dans
    `lang/fr.json`.
- **Variantes d'isolation** : sans objet.

### `tests/Unit/Qualite/SemisAbsentTest` · `test_aucun_semis`

- **Lot** : L01 ; il lit le dépôt à chaque course, donc aucun lot ne recrée un semis sans que la CI le refuse.
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 6. Semis : supprimé (décision de l'éditeur du
- **Données de départ** : le dépôt (`database/`, `app/`, `config/`, `routes/`, `tests/`, `phpunit.xml`,
  `composer.json`, `.github/workflows/`, `README.md`, `.env.example`), hors `tests/Qualite/Temoins/` et ce fichier de
  test ; les fabriques de `database/factories/` restent et ne sont pas visées.
- **Geste** : lister `database/` ; lire `composer.json` (autoload et autoload-dev), `phpunit.xml`, chaque fichier de
  `.github/workflows/` et `app/Console/` ; chercher dans les fichiers de code, de configuration et de commande les
  mots que le semis employait.
- **Résultat attendu** :
  - `database/seeders/` n'existe pas, et aucun fichier de `database/` ne définit une classe de l'espace de noms
    `Database\Seeders\` ;
  - `composer.json` n'autocharge pas `Database\Seeders\` ;
  - `phpunit.xml` ne déclare aucun groupe `semis` ni suite de semis, et aucun fichier de test n'a l'attribut de
    groupe `semis` ;
  - aucune tâche « Semis complet » dans la CI, aucun appel à `db:seed`, à `migrate:fresh --seed` ni à `--seed` dans la
    CI, le dépôt, ni les commandes de `composer.json` ;
  - aucune classe `SemisEnCours`, aucun réglage `semis_mot_de_passe` ni `piliqi.semis` ;
  - le message nomme chaque fichier et chaque ligne trouvés ;
  - la migration complète (`migrate:fresh`) laisse toutes les tables vides ; seules les lignes qu'une migration de
    référentiel écrit (autorisations, codes) y sont.
- **Variantes d'isolation** : sans objet.

### `tests/Unit/Qualite/OrganisationDesTestsTest` · `test_phpunit_hors_du_navigateur_et_pest_dedans`

- **Lot** : L01.
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · Tests : PHPUnit pour les tests Feature et
  - `CLAUDE.md` · 3. Tests : Claude ne lance aucun test
- **Données de départ** : `phpunit.xml`, `tests/Pest.php`, l'arborescence de `tests/`.
- **Geste** : lire les fichiers ; analyser chaque fichier de test avec `nikic/php-parser`.
- **Résultat attendu** :
  - `phpunit.xml` a les suites `Unit` et `Feature` seulement, sur la connexion `pgsql` ;
  - aucun fichier de `tests/Unit` ni de `tests/Feature` n'appelle `test(`, `it(`, `uses(`, `describe(` ni `expect(` de
    Pest ; chaque fichier de `tests/Browser` est un fichier Pest, et `tests/Pest.php` ne vise que `Browser` ;
  - chaque méthode de test PHPUnit s'appelle `test_<snake_case>` ; chaque test Pest a pour description
    `test_<snake_case>` ;
  - les seuls groupes employés sont `concurrence`, `navigateurs` et `protections` ;
  - aucun test n'est marqué `markTestSkipped`, `markTestIncomplete`, `#[RequiresPhp]`, `->skip(` ni `->todo(`.
- **Variantes d'isolation** : sans objet.

### `tests/Unit/Qualite/OrganisationDesTestsTest` · `test_chaque_test_de_concurrence_dans_son_groupe`

- **Lot** : L01 ; chaque lot qui écrit un test du groupe `concurrence` est couvert sans rien écrire.
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 3. Tests : Claude ne lance aucun test
- **Données de départ** : les classes de `tests/Feature`.
- **Geste** : relever par réflexion chaque classe dont le nom finit par `ConcurrenceTest` et chaque méthode portant le
  groupe `concurrence`.
- **Résultat attendu** : chaque classe `…ConcurrenceTest` porte `#[Group('concurrence')]` et utilise
  `Tests\Support\Concurrence` (le harnais ci-dessous) ; aucune autre classe ne porte ce groupe ; aucune attente d'un
  test ne dépasse 60 secondes (le harnais refuse un délai plus long).
- **Variantes d'isolation** : sans objet.

### `tests/Unit/Qualite/CahierDesTestsTest` · `test_chaque_test_a_son_entree_dans_le_cahier`

- **Lot** : L01 ; chaque lot recopie `tests/Fixtures/cahier-des-tests.json` quand ce cahier change.
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · Chaque test de PILIQI est décrit en entier
  - `CLAUDE.md` · 3. Tests : Claude ne lance aucun test
- **Données de départ** : `tests/Fixtures/cahier-des-tests.json`, produit par
  `maquette/outils/registre_cahier7.py cles` (liste des entrées : fichier, méthode, lot, groupe) ; les fichiers de
  `tests/Unit`, `tests/Feature` et `tests/Browser`.
- **Geste** : relever chaque test de PILIQI (méthode `test_*` d'une classe PHPUnit, description d'un `test(` Pest) avec
  son fichier, et son groupe.
- **Résultat attendu** : chaque test relevé a son entrée, au même fichier et au même nom ; son groupe est celui de
  l'entrée. Un test sans entrée fait échouer la CI avec son fichier et son nom : il se décrit d'abord dans ce cahier.
- **Variantes d'isolation** : sans objet.

### `tests/Unit/Qualite/CahierDesTestsTest` · `test_chaque_entree_d_un_lot_fait_est_ecrite`

- **Lot** : L01.
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · Chaque test de PILIQI est décrit en entier
  - `CLAUDE.md` · 4. Si un test échoue dans la CI,
- **Données de départ** : `tests/Fixtures/cahier-des-tests.json` et `tests/Fixtures/lots-faits.json` (la liste des
  lots faits, à laquelle chaque lot ajoute son nom dans son dernier commit).
- **Geste** : pour chaque entrée dont le lot est dans `lots-faits.json`, chercher le test dans le dépôt.
- **Résultat attendu** : chacune existe ; une entrée d'un lot fait sans son test (test supprimé ou renommé pour le
  faire taire) fait échouer la CI avec sa clé.
- **Variantes d'isolation** : sans objet.

### `tests/Unit/Qualite/TestsDeterministesTest` · `test_horloge_figee_et_faker_seme_dans_chaque_test`

- **Lot** : L01.
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · Tests sans hasard ni heure réelle :
  - `outillage.md` · aucun test ne dépend du hasard ni de
  - `CLAUDE.md` · Les instants s'enregistrent, se comparent et se calculent
- **Données de départ** : `Tests\TestCase`.
- **Geste** : dans un test, lire `Carbon::now()`, `now()` et `Date::now()` ; tirer `fake()->numberBetween(1, 1000000)`
  deux fois dans deux tests de même nom lancés l'un après l'autre (fournisseur de données à deux cas identiques).
- **Résultat attendu** : les trois instants valent `2027-03-15T09:00:00Z` ; les deux tirages sont égaux ; un test
  qui fige un autre instant sans fuseau (`Carbon::setTestNow('2027-01-01 00:00:00')`) est refusé par
  `Tests\TestCase::figerA()`, seule porte permise, avec le message « Instant écrit sans son fuseau ».
- **Variantes d'isolation** : sans objet.

### `tests/Unit/Qualite/TestsDeterministesTest` · `test_aucun_appel_a_l_heure_reelle_ni_au_hasard_dans_les_tests`

- **Lot** : L01 ; il lit tous les tests à chaque course.
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · aucun test ne dépend du hasard ni de
- **Données de départ** : les fichiers de `tests/` (hors `tests/Qualite/Temoins/` et ce fichier).
- **Geste** : analyser chaque fichier avec `nikic/php-parser`.
- **Résultat attendu** : aucun appel à `time()`, `date()` à un seul argument, `new DateTime()` ou
  `new DateTimeImmutable()` sans argument, `rand()`, `mt_rand()`, `random_int()`, `random_bytes()`, `uniqid()`,
  `Str::random()`, `Str::uuid()` hors d'une fabrique semée, `travel()` ou `travelTo()` depuis une heure non figée ;
  aucun appel à `microtime()`, `hrtime()`, `sleep()` ni `usleep()` hors de `Tests\Support\Concurrence`, seul à attendre
  une barrière et à borner l'attente à une minute ; aucune chaîne d'heure sans fuseau passée à `Carbon::parse`,
  `CarbonImmutable::parse` ou `figerA`. Le message nomme le fichier et la ligne.
- **Variantes d'isolation** : sans objet.

## Instants et calendrier

### `tests/Unit/Calendrier/FuseauxTest` · `test_seul_le_calendrier_connait_un_fuseau`

- **Lot** : L02 ; il lit tout `app/` à chaque course.
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · seule la classe Calendrier connaît un fuseau :
  - `CLAUDE.md` · Les instants s'enregistrent, se comparent et se calculent
- **Données de départ** : le code de `app/`, `config/`, `routes/`, `resources/views/`.
- **Geste** : analyser chaque fichier hors de `app/Domain/Calendrier/`.
- **Résultat attendu** : aucun appel à `setTimezone`, `tz(`, `timezone(`, `date_default_timezone_set`, `new DateTimeZone`,
  `CarbonTimeZone`, `->setTimezone`, ni aucune chaîne qui nomme un fuseau (`Europe/`, `America/`, `Indian/`,
  `Pacific/`, `UTC` hors `config/app.php` et `config/database.php`). Le message nomme le fichier et la ligne.
- **Variantes d'isolation** : sans objet.

### `tests/Feature/Calendrier/ColonnesDeTempsTest` · `test_instants_en_timestamptz_et_jours_en_date`

- **Lot** : L03 (premières tables) ; chaque table nouvelle est lue d'elle-même.
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · les instants (horodatages) s'enregistrent, se comparent et se
  - `outillage.md` · un jour (échéance, journée de caisse, validité, date
- **Données de départ** : la base migrée et les modèles de `app/Domain/*/Models`.
- **Geste** : pour chaque modèle, comparer `getCasts()` au type de chaque colonne lu dans `pg_attribute`.
- **Résultat attendu** : chaque colonne `timestamptz` a le cast `Instant` ; chaque colonne `date` a le cast
  `JourCivil` ; aucune colonne `timestamp without time zone` ; aucun cast `datetime`, `date`, `immutable_datetime` ni
  `timestamp` du cadre. Un `Instant` lu revient en UTC ; un `JourCivil` se compare comme une chaîne `AAAA-MM-JJ`.
- **Variantes d'isolation** : sans objet.

### `tests/Feature/Socle/PlanificateurTest` · `test_aucune_tache_quotidienne_entre_deux_et_trois_heures`

- **Lot** : L02 ; chaque tâche nouvelle est lue d'elle-même.
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · Planificateur : il suit l'heure de Paris, sans
- **Données de départ** : `Schedule` de l'application (`routes/console.php`).
- **Geste** : pour chaque événement, lire son fuseau et son expression ; calculer ses prochaines courses sur 400 jours
  depuis `2027-01-01T00:00:00+01:00`, en passant les deux changements d'heure de Paris.
- **Résultat attendu** : chaque événement a pour fuseau celui de `Calendrier::paris()` (`routes/console.php` ne nomme
  aucun fuseau) ; aucune tâche quotidienne, hebdomadaire ou mensuelle ne court entre 02:00 et 02:59, heure de Paris.
- **Variantes d'isolation** : sans objet.

### `tests/Feature/Socle/PlanificateurTest` · `test_taches_des_etablissements_toutes_les_heures`

- **Lot** : L02 ; L21 (clôture du jour et caisses personnelles), L22 (passage en retard), L25 (expiration des
  devis) et L27 (relances) y ajoutent chacun leur tâche.
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · Planificateur : il suit l'heure de Paris, sans
  - `CLAUDE.md` · Le calendrier d'un établissement est celui de son
- **Données de départ** : `JeuDIsolation` ; horloge à `2027-06-15T03:30:00Z` (05:30 à Paris, 23:30 la veille en
  Martinique).
- **Geste** : lancer chaque tâche du calendrier des établissements (`TachesDesEtablissements::taches()`).
- **Résultat attendu** : chaque tâche court toutes les heures (`hourly`), et ne traite que ce que le calendrier de
  chaque établissement rend dû : à cet instant, la journée du 14 juin est due à A1 (Paris) et pas à A2 (Martinique) ;
  une heure plus tard (`04:30:00Z`, 00:30 en Martinique), elle l'est aussi à A2.
- **Variantes d'isolation** : chaque tâche reçoit l'établissement en argument et ne lit que lui (`ContexteActif` fixé
  par établissement) ; un établissement de B n'est traité que par sa propre course, sans rien lire de A.

## Schéma réel de PostgreSQL

Ces tests lisent le catalogue de PostgreSQL (`pg_class`, `pg_attribute`, `pg_constraint`, `pg_index`, `pg_trigger`,
`pg_proc`) de la base migrée, schéma `public`, jamais les migrations : ils prouvent ce que la base garantit vraiment.
Chacun est écrit en L03 et couvre chaque table qu'un lot ajoute sans rien écrire.

### `tests/Feature/Tenancy/SchemaReelTest` · `test_chaque_table_est_dans_regles_d_isolation`

- **Lot** : L03.
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 2. À chaque modification, vérifier l'isolation des sociétés
  - `isolation-et-lectures.md` · Chaque société est strictement isolée des autres, et
  - `cahier/2` · RG-BD-01
  - `cahier/2` · RG-BD-08
- **Données de départ** : la base migrée.
- **Geste** : lister les tables (`relkind` `r` et `p`) du schéma `public` ; lire `ReglesDIsolation::PORTEES`.
- **Résultat attendu** : chaque table de la base a une et une seule portée parmi établissement, société, dérivée,
  globale, technique et racine ; chaque table de `PORTEES` existe en base ; une table d'établissement a
  `etablissement_id bigint NOT NULL` ; une table de société, `societe_id bigint NOT NULL` ; une table dérivée a son
  parent dans `PARENTS`, et seules les trois tables dérivées de RG-BD-01 (`autorisations_affectations`,
  `evenements_transmission_pdp`, `notifications`) le sont. Le message nomme chaque table en défaut.
- **Variantes d'isolation** : sans objet : le test lit le catalogue de toute la base.

### `tests/Feature/Tenancy/SchemaReelTest` · `test_cles_composees_entre_tables_d_etablissement`

- **Lot** : L03.
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
  - `cahier/2` · RG-BD-03
- **Données de départ** : la base migrée ; `ReglesDIsolation::PORTEES`.
- **Geste** : pour chaque clé étrangère (`pg_constraint.contype = 'f'`) d'une table d'établissement vers une autre
  table d'établissement, lire `conkey` et `confkey`.
- **Résultat attendu** : la clé commence par `etablissement_id` et vise une unicité `(etablissement_id, id)` de la
  table visée (contrainte `UNIQUE` ou index unique non partiel) ; une clé simple `x_id → table(id)` entre deux tables
  d'établissement fait échouer le test avec le nom de la contrainte. Une ligne qui vise aussi une fiche de la société
  porte `societe_id` et la clé `(societe_id, etablissement_id) → etablissements (societe_id, id)`.
- **Variantes d'isolation** : le test `tests/Feature/Tenancy/ModelesEtScopesTest` ·
  `test_le_scope_cache_les_autres_en_lecture_ecriture_et_suppression` en prouve l'effet ; ici, sans objet.

### `tests/Feature/Tenancy/SchemaReelTest` · `test_cles_composees_vers_une_fiche_de_la_societe`

- **Lot** : L03 (premières clés vers `societes` et `etablissements`) ; dès L14, les clés vers `fournisseurs`.
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
  - `cahier/2` · RG-BD-02
  - `cahier/2` · RG-BD-04
- **Données de départ** : la base migrée.
- **Geste** : pour chaque clé étrangère vers une table de société (dont `fournisseurs`), et pour chaque clé d'une table
  d'un lien vers `liens_cabinet`, lire `conkey` et `confkey`.
- **Résultat attendu** : chaque clé vers une fiche de la société est `(societe_id, x_id) → table (societe_id, id)`,
  même depuis une table d'établissement ; chaque table d'un lien porte `(societe_id, lien_id) → liens_cabinet
  (societe_id, id)` et, quand le cabinet y écrit, `(cabinet_id, lien_id) → liens_cabinet (cabinet_id, id)`.
- **Variantes d'isolation** : sans objet.

### `tests/Feature/Tenancy/SchemaReelTest` · `test_cabinet_sans_cle_vers_une_table_d_etablissement`

- **Lot** : L03 ; il devient effectif avec les premières tables du cabinet (L46 à L48).
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · RG-BD-05
- **Données de départ** : la base migrée ; les tables du cabinet nommées par `ReglesDIsolation` (portée société, avec
  la marque « cabinet »).
- **Geste** : pour chaque clé étrangère partant d'une table du cabinet, lire la table visée.
- **Résultat attendu** : aucune ne vise une table d'établissement ; une table du cabinet qui vise une ligne d'une
  société cliente le fait par le pont `(client_societe_id, lien_id) → liens_cabinet (societe_id, id)` et
  `(societe_id, lien_id) → liens_cabinet (cabinet_id, id)`.
- **Variantes d'isolation** : sans objet.

### `tests/Feature/Tenancy/SchemaReelTest` · `test_unicites_limitees_sauf_la_liste_fermee`

- **Lot** : L03.
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · Règles `unique`/`exists` : limitées à l'établissement ou à
  - `cahier/2` · RG-BD-06
- **Données de départ** : la base migrée ; `ReglesDIsolation::UNICITES_DANS_TOUT_PILIQI` (les quatre noms de
  RG-BD-06) et `ReglesDIsolation::UNICITES_D_ACCES` (chaque unicité d'un uuid ou d'un jeton haché, nommée une à une).
- **Geste** : pour chaque contrainte `UNIQUE`, clé primaire et index unique, lire ses colonnes et sa table.
- **Résultat attendu** :
  - sur une table d'établissement, chaque unicité contient `etablissement_id` ; sur une table de société ou d'un lien,
    `societe_id` (ou `cabinet_id` pour une table du cabinet) ;
  - seules échappent la clé primaire `id`, les quatre unicités `societes_siren_unique`,
    `sirets_etablissements_siret_reserve`, `identifiants_identifiant_unique`, `users_adresse_de_connexion`, et celles
    de `UNICITES_D_ACCES` ;
  - aucune unicité ne porte, hors de la société, sur le SIREN déclaré pour l'expert-comptable ni sur le SIREN d'un
    dossier de cabinet ;
  - une unicité de la liste fermée absente de la base, ou une unicité de la base hors règle, fait échouer le test
    avec son nom.
- **Variantes d'isolation** : sans objet.

### `tests/Feature/Tenancy/SchemaReelTest` · `test_aucune_suppression_en_cascade`

- **Lot** : L03.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · RG-BD-07
  - `CLAUDE.md` · Une facture émise ne change plus jamais et
- **Données de départ** : la base migrée.
- **Geste** : lire `confdeltype` et `confupdtype` de chaque clé étrangère.
- **Résultat attendu** : chaque clé est en `RESTRICT` (`confdeltype = 'r'`) ; aucune en `CASCADE`, `SET NULL` ni
  `SET DEFAULT` ; le message nomme la contrainte.
- **Variantes d'isolation** : sans objet.

### `tests/Feature/Tenancy/SchemaReelTest` · `test_chaque_garde_existe_avec_son_search_path`

- **Lot** : L03 ; chaque lot qui pose une garde l'ajoute à `ReglesDIsolation::DECLENCHEURS`.
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 2. À chaque modification, vérifier l'isolation des sociétés
  - `cahier/2` · RG-BD-08
- **Données de départ** : la base migrée ; `ReglesDIsolation::DECLENCHEURS`.
- **Geste** : lister `pg_trigger` (hors déclencheurs internes, `tgisinternal`), leur table, leur fonction
  (`pg_proc`) et `proconfig` de chaque fonction.
- **Résultat attendu** : chaque garde de `DECLENCHEURS` existe, active (`tgenabled = 'O'`), sur sa table et pour ses
  opérations ; chaque déclencheur de la base est dans `DECLENCHEURS` (une garde non déclarée fait échouer le test) ;
  chaque fonction de garde a `search_path` fixé dans `proconfig` (`search_path=pg_catalog, public`) et est
  `SECURITY INVOKER`, hors une exception déclarée par son nom dans `ReglesDIsolation::GARDES_SECURITY_DEFINER`, avec sa
  raison.
- **Variantes d'isolation** : sans objet.

### `tests/Feature/Tenancy/SchemaReelTest` · `test_aucune_colonne_de_montant_decimale`

- **Lot** : L03.
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · Les montants se calculent en centimes entiers, et
  - `prix-et-tva.md` · Les montants se calculent en centimes entiers, et
- **Données de départ** : la base migrée.
- **Geste** : lister les colonnes de type `numeric`, `decimal`, `real`, `double precision` et `money`.
- **Résultat attendu** : aucune. Montants en `bigint` (centimes), coûts du stock en `bigint` (dix-millièmes), taux en
  `smallint` (centièmes de point) : aucune somme de la base ne peut porter sur une colonne décimale.
- **Variantes d'isolation** : sans objet.

### `tests/Feature/Tenancy/SchemaReelTest` · `test_tables_et_colonnes_egales_au_cahier`

- **Lot** : L03 ; chaque lot qui crée ou change une table recopie `tests/Fixtures/schema-du-cahier.json` depuis la
  maquette.
- **Groupe** : aucun.
- **Règles protégées** :
  - `demonstration.md` · Ses tables sont celles de la base de
  - `cahier/2` · RG-BD-08
- **Données de départ** : `tests/Fixtures/schema-du-cahier.json`, copie de `SCHEMA` de la maquette (tiré de
  `cahier/2-base-de-donnees/` par `generer_schema.py`), jamais modifiée à la main : pour chaque table, ses colonnes, leur type, leur
  nullité, ses unicités, ses clés et ses contrôles, avec leurs noms ; `tests/Fixtures/lots-faits.json`.
- **Geste** : pour chaque table du fichier qu'un lot fait a créée, comparer au catalogue de PostgreSQL.
- **Résultat attendu** : mêmes tables, mêmes colonnes (nom, type, `NOT NULL`), mêmes contraintes sous les mêmes noms ;
  une table de la base absente du fichier, ou une différence, fait échouer le test en nommant la table et l'écart.
- **Variantes d'isolation** : sans objet.

## Modèles, scopes et requêtes

### `tests/Feature/Tenancy/ModelesEtScopesTest` · `test_chaque_modele_porte_le_trait_de_sa_portee`

- **Lot** : L03 ; chaque modèle nouveau est trouvé de lui-même.
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · Modèles : tout modèle de données d'un établissement
  - `CLAUDE.md` · Chaque société est strictement isolée des autres, et
  - `isolation-et-lectures.md` · Les données propres à une société utilisent `BelongsToSociete`
  - `cahier/2` · RG-BD-02
  - `cahier/2` · RG-BD-03
- **Données de départ** : chaque classe de `app/Domain/*/Models` qui étend `Illuminate\Database\Eloquent\Model`.
- **Geste** : lire la portée de sa table dans `ReglesDIsolation::PORTEES`, ses traits et ses scopes globaux
  (`getGlobalScopes()`).
- **Résultat attendu** : établissement → `BelongsToEtablissement` et `EtablissementScope` ; société → `BelongsToSociete`
  et `SocieteScope` ; dérivée → le scope de son parent (`PARENTS`) ; racine (`societes`) et globale → aucun ; technique →
  aucun modèle métier. Une table sans modèle ou un modèle sans table connue fait échouer le test.
- **Variantes d'isolation** : sans objet : le test lit le code.

### `tests/Feature/Tenancy/ModelesEtScopesTest` · `test_cles_de_portee_hors_de_fillable`

- **Lot** : L03.
- **Groupe** : aucun.
- **Règles protégées** :
  - `isolation-et-lectures.md` · Chaque société est strictement isolée des autres, et
  - `CLAUDE.md` · Modèles : tout modèle de données d'un établissement
- **Données de départ** : `JeuDIsolation` ; `ContexteActif` sur A1.
- **Geste** : pour chaque modèle à scope, `getFillable()` ; puis, pour chaque modèle qui a une fabrique, créer par
  `Model::create([... , 'etablissement_id' => B1->id, 'societe_id' => B->id])` sous `ContexteActif` A1.
- **Résultat attendu** : `etablissement_id` et `societe_id` ne sont jamais dans `$fillable` ; la ligne créée porte A1 et
  A, jamais B1 ni B : l'affectation de masse est sans effet sur la portée, que le trait pose depuis `ContexteActif`.
- **Variantes d'isolation** : de A1 vers A2 (même société) : la ligne porte A1 ; de A1 vers B1 : la ligne porte A1.

### `tests/Feature/Tenancy/ModelesEtScopesTest` · `test_le_scope_cache_les_autres_en_lecture_ecriture_et_suppression`

- **Lot** : L03 ; chaque lot ajoute la fabrique de ses modèles à `JeuDIsolation`, et le fournisseur de données du test
  les parcourt tous.
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · Chaque société est strictement isolée des autres, et
  - `isolation-et-lectures.md` · Chaque société est strictement isolée des autres, et
- **Données de départ** : pour chaque modèle d'établissement, une ligne dans A1, une dans A2, une dans B1 ; pour chaque
  modèle de société, une ligne dans A et une dans B.
- **Geste** : sous `ContexteActif` A1 : `Model::count()`, `Model::where('uuid', <uuid de A2>)->first()`,
  `Model::where('uuid', <uuid de B1>)->update([...])`, `Model::where('uuid', <uuid de B1>)->delete()` ; puis sous A.
- **Résultat attendu** : un modèle d'établissement compte 1 sous A1 ; la ligne de A2 est introuvable (`null`) ; la mise à
  jour et la suppression visant B1 touchent 0 ligne, et les lignes de A2 et B1 sont inchangées (relues sans scope à la
  fin) ; un modèle de société compte 1 sous A et rien de B.
- **Variantes d'isolation** : chaque modèle, dans les deux sens (A1 → A2, A2 → A1, A → B, B → A).

### `tests/Feature/Tenancy/ModelesEtScopesTest` · `test_sans_contexte_actif_aucune_ligne_ne_se_lit`

- **Lot** : L03.
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · Requêtes : toute requête qui contourne `EtablissementScope` ou
- **Données de départ** : `JeuDIsolation`, sans `ContexteActif` fixé (comme dans un job ou une commande).
- **Geste** : `Model::count()` et `Model::first()` pour chaque modèle à scope.
- **Résultat attendu** : l'exception `App\Domain\Tenancy\Exceptions\ContexteAbsent` (« Aucun établissement actif :
  cette lecture doit fixer son établissement ou passer par une lecture permise. »), jamais toutes les lignes ; un job
  ou une commande fixe son contexte par `ContexteActif::pour($etablissement, fn () => …)` ou passe par un service de
  `LecturesPermises`.
- **Variantes d'isolation** : sans objet : aucun contexte n'est fixé.

### `tests/Unit/Tenancy/ContournementsTest` · `test_chaque_contournement_est_une_lecture_permise`

- **Lot** : L03 ; il lit tout le code à chaque course.
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · Requêtes : toute requête qui contourne `EtablissementScope` ou
  - `isolation-et-lectures.md` · Seules lectures permises hors de l'établissement ou de
- **Données de départ** : `app/`, `routes/`, `database/` (hors migrations) ; la liste fermée des fichiers
  d'infrastructure qui peuvent contourner un scope : `ReglesDIsolation.php`, `DeclencheursDeProtection.php`,
  `ContexteActif.php`, la commande `app:verifier-isolation`, `AccesDesCabinets.php` et `app/Domain/Tenancy/LecturesPermises/`.
- **Geste** : analyser chaque fichier avec `nikic/php-parser`.
- **Résultat attendu** : aucun `withoutGlobalScope`, `withoutGlobalScopes`, `DB::table`, `DB::select`, `DB::statement`,
  `DB::raw`, `DB::insert`, `DB::update`, `DB::delete`, `DB::unprepared`, `selectRaw`, `whereRaw`, `fromRaw`,
  `->getConnection()->` hors des fichiers de la liste fermée ; le message nomme le fichier, la ligne et l'appel.
- **Variantes d'isolation** : sans objet.

### `tests/Unit/Tenancy/LecturesPermisesTest` · `test_chaque_lecture_permise_suit_une_regle_et_inversement`

- **Lot** : L03 (la liste est vide jusqu'à la première lecture permise, en L06) ; chaque lot qui écrit une lecture
  permise est couvert sans rien écrire.
- **Groupe** : aucun.
- **Règles protégées** :
  - `isolation-et-lectures.md` · Seules lectures permises hors de l'établissement ou de
- **Données de départ** : les classes de `app/Domain/Tenancy/LecturesPermises/` ; `.claude/rules/isolation-et-lectures.md`
  du dépôt ; `tests/Fixtures/lots-faits.json`.
- **Geste** : lire la constante `REGLE` de chaque classe (les premiers mots de la puce qu'elle sert, comme l'extrait du
  registre) et sa constante `NUMERO` (`LP-01` à `LP-65`, numéro de la maquette) ; lire les sous-puces de « Seules
  lectures permises ».
- **Résultat attendu** : chaque `REGLE` désigne une puce de cette partie, mot pour mot ; chaque numéro est unique ;
  chaque classe déclare les champs qu'elle rend (`CHAMPS`) et rien d'autre ne sort de sa requête (le test de chaque
  lecture, dans son module, le prouve champ par champ) ; chaque puce de cette partie qu'un lot fait sert a au moins
  une classe.
- **Variantes d'isolation** : sans objet ; chaque lecture a ses variantes dans le fichier de son module.

### `tests/Unit/Tenancy/ReglesDeValidationTest` · `test_unique_et_exists_limites_a_la_portee`

- **Lot** : L03 ; il lit tout le code à chaque course.
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · Règles `unique`/`exists` : limitées à l'établissement ou à
- **Données de départ** : les règles de validation de `app/` (requêtes de formulaire, formulaires de Filament,
  actions).
- **Geste** : relever chaque `Rule::unique(`, `Rule::exists(`, chaîne `unique:` et `exists:`.
- **Résultat attendu** : aucune chaîne `unique:` ni `exists:` ; chaque règle passe par `App\Domain\Tenancy\Support\Regles`
  (`uniqueDansLEtablissement`, `uniqueDansLaSociete`, `existeDansLEtablissement`, `existeDansLaSociete`), qui ajoute la
  condition de portée ; les seules règles sans portée sont celles des quatre unicités de la liste fermée, nommées dans
  `Regles::DANS_TOUT_PILIQI`.
- **Variantes d'isolation** : sans objet ; le refus d'une règle limitée a ses variantes dans le fichier de son module.

## Vérification de nuit

### `tests/Feature/Tenancy/VerifierIsolationTest` · `test_base_saine_aucun_probleme`

- **Lot** : L03 ; chaque lot qui crée une table ajoute ses lignes au jeu sain.
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 6. Semis : supprimé (décision de l'éditeur du
  - `cahier/2` · RG-BD-08
- **Données de départ** : `JeuDIsolation` complet (toutes les tables des lots faits, au moins une ligne chacune, dans
  A1, A2 et B1).
- **Geste** : `php artisan app:verifier-isolation`.
- **Résultat attendu** : code de sortie 0, « Aucun problème » ; aucun e-mail (`Mail::fake()`, rien d'envoyé) ; aucune
  ligne écrite.
- **Variantes d'isolation** : la base porte deux sociétés et deux établissements de la même société : aucun faux
  positif sur une référence légitime de A1 vers une fiche de A (fournisseur).

### `tests/Feature/Tenancy/VerifierIsolationTest` · `test_chaque_defaut_plante_est_trouve_et_nomme`

- **Lot** : L03 ; chaque lot qui crée une table ajoute au fournisseur de données un défaut planté par contrôle de sa
  table (la section « ## Contrôle de la nuit » du fichier de la table dans `cahier/2-base-de-donnees/` ; les contrôles communs sont dans `0-controle-verifier-isolation.md`).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 2. À chaque modification, vérifier l'isolation des sociétés
  - `CLAUDE.md` · 6. Semis : supprimé (décision de l'éditeur du
  - `demonstration.md` · Ce que la maquette ne prouve pas (le
  - `cahier/2` · RG-BD-08
- **Données de départ** : le jeu sain, puis un défaut planté par cas, en SQL direct sous le rôle propriétaire, gardes
  désactivées le temps de l'écriture (`SET session_replication_role = replica`) :
  - une table créée hors de `ReglesDIsolation` ;
  - une ligne de A1 qui vise une ligne de A2 ;
  - une ligne de A qui vise une fiche de B ;
  - une clé simple entre deux tables d'établissement ;
  - une garde de `DECLENCHEURS` supprimée ;
  - un modèle sans son scope (classe d'essai de `tests/Fixtures/ModelesEssai/`) ;
  - un compte cité par une ligne qui n'est pas de sa société ;
  - une chaîne du journal d'audit rompue (dès L05) ;
  - une vente au nom du propriétaire dans un établissement où sa case n'était pas cochée, ou au nom d'un compte d'un
    cabinet (dès L21) ;
  - un compte qui voit un établissement hors de sa portée.
- **Geste** : `php artisan app:verifier-isolation`.
- **Résultat attendu** : code de sortie 1 ; la sortie nomme le contrôle et la table (et la ligne par son uuid) ; un
  défaut par cas, rien d'autre ; un seul e-mail à l'éditeur.
- **Variantes d'isolation** : chaque défaut planté dans A et dans B, entre A1 et A2, et entre A et B.

### `tests/Feature/Tenancy/VerifierIsolationTest` · `test_chaque_controle_a_son_defaut_plante`

- **Lot** : L03.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · RG-BD-08
- **Données de départ** : la constante `CONTROLES` de la commande (nom de chaque contrôle, Laravel et SQL) ; le
  fournisseur de données du test précédent.
- **Geste** : comparer les deux listes.
- **Résultat attendu** : chaque contrôle a au moins un défaut planté qui le fait échouer, et chaque défaut planté nomme
  un contrôle qui existe : un contrôle ajouté sans son défaut fait échouer la CI.
- **Variantes d'isolation** : sans objet.

### `tests/Feature/Tenancy/VerifierIsolationTest` · `test_e_mail_a_l_editeur_sans_donnee_d_une_societe`

- **Lot** : L03.
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 6. Semis : supprimé (décision de l'éditeur du
- **Données de départ** : le jeu sain et un défaut planté (une ligne de A1 qui vise A2) ; `Mail::fake()` ; l'adresse
  de l'éditeur dans `config('piliqi.editeur.adresse')`.
- **Geste** : `php artisan app:verifier-isolation`.
- **Résultat attendu** : un seul e-mail, à l'éditeur seul ; il nomme le contrôle et la table ; il ne contient ni nom,
  ni SIREN, ni SIRET, ni uuid, ni montant, ni aucune autre valeur d'une ligne de A ou de B (le test cherche chacune
  dans le sujet et le corps).
- **Variantes d'isolation** : le défaut planté dans B : l'e-mail est le même, sans rien de B.

### `tests/Feature/Tenancy/VerifierIsolationTest` · `test_planifiee_chaque_nuit_en_production_et_en_developpement`

- **Lot** : L03.
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 6. Semis : supprimé (décision de l'éditeur du
- **Données de départ** : `Schedule` de l'application.
- **Geste** : chercher l'événement de `app:verifier-isolation`.
- **Résultat attendu** : il existe, une fois par nuit, hors de 02:00 à 02:59 heure de Paris, sans condition
  d'environnement (`environments()` vide : production et développement), `withoutOverlapping()`.
- **Variantes d'isolation** : sans objet.

## Désignation par uuid et pages refusées

### `tests/Feature/Tenancy/DesignationParUuidTest` · `test_aucune_reponse_ne_porte_d_id`

- **Lot** : L06 ; chaque page et chaque geste nouveaux sont trouvés par la liste des routes et le catalogue des gestes.
- **Groupe** : aucun.
- **Règles protégées** :
  - `isolation-et-lectures.md` · Aucun identifiant interne (`id`) d'une ligne ne sort
  - `CLAUDE.md` · Aucun écran ni aucun message du panneau d'un
- **Données de départ** : `JeuDIsolation`, chaque compte de A connecté tour à tour ; deux gestes d'essai,
  `tests/Fixtures/GestesEssai/GesteQuiRendUnId` (sa réponse porte une clé `id`, puis une clé `etablissement_id`, puis
  une colonne secrète) et `GesteQuiLeveApresLEcriture` (sa confirmation lève après avoir écrit).
- **Geste** : ouvrir chaque route `GET` des trois panneaux et des pages publiques (liste de `route:list`, paramètres
  remplis par les uuid du jeu) ; appeler chaque geste du catalogue (`GestesAJeton::LISTE` et les actions Livewire de
  chaque page) avec une demande valide ; lire chaque fichier produit (PDF, CSV, ZIP) et chaque e-mail (`Mail::fake()`) ;
  puis appeler les deux gestes d'essai.
- **Résultat attendu** : aucune réponse HTML, aucun instantané Livewire (`wire:snapshot`), aucune réponse JSON, aucun
  fichier ni aucun e-mail ne contient une clé `id`, une clé `*_id`, ni la valeur d'un `id` de la base hors d'un
  uuid ; aucune colonne secrète (mot de passe, jeton, secret de double authentification, codes de secours) ; chaque
  ligne y est désignée par son uuid, et la session elle-même désigne le compte, la société et l'établissement par
  leur uuid. Les deux gestes d'essai rendent `refus.base.structure`, rien n'est écrit (la réponse se vérifie avant la
  validation de la transaction), leur jeton reste libre et le détail va au journal de l'application seulement. Le
  message d'échec nomme la route et la clé fautive.
- **Variantes d'isolation** : chaque compte de A (P, AT, AS, R, V, O) ; P de B : la même règle, et aucun uuid de A dans
  une réponse de B.

### `tests/Feature/Tenancy/DesignationParUuidTest` · `test_un_id_dans_l_adresse_ne_designe_rien`

- **Lot** : L06.
- **Groupe** : aucun.
- **Règles protégées** :
  - `isolation-et-lectures.md` · Aucun identifiant interne (`id`) d'une ligne ne sort
- **Données de départ** : `JeuDIsolation` ; P de A connecté.
- **Geste** : ouvrir `/app/{id de A1}`, `/societe/{id de A}`, puis chaque fiche d'une ressource avec l'`id` de la
  ligne à la place de son uuid.
- **Résultat attendu** : la page « Page introuvable. » (clé `page.introuvable`, statut 404), identique, octet pour
  octet hors du jeton CSRF, à celle d'un uuid qui n'existe pas ; aucune ligne n'est trouvée par son `id`.
- **Variantes d'isolation** : l'`id` d'une ligne de B depuis A, et celui d'une ligne de A2 depuis A1 avec un compte qui
  ne voit que A1 (AS) : la même page.

### `tests/Feature/Tenancy/DesignationParUuidTest` · `test_chaque_modele_se_designe_par_son_uuid`

- **Lot** : L03 ; chaque modèle nouveau est trouvé de lui-même.
- **Groupe** : aucun.
- **Règles protégées** :
  - `isolation-et-lectures.md` · Aucun identifiant interne (`id`) d'une ligne ne sort
- **Données de départ** : les modèles de `app/Domain/*/Models` dont la table a une colonne `uuid`.
- **Geste** : lire `getRouteKeyName()`, `getHidden()` et la colonne `uuid` en base.
- **Résultat attendu** : `getRouteKeyName()` vaut `uuid` ; `id`, chaque colonne `*_id` et chaque colonne secrète sont
  dans `$hidden` ; la colonne `uuid` est `NOT NULL`, tirée au hasard (version 4 ou 7 aléatoire, jamais dérivée de
  l'`id`), unique (unicité de `UNICITES_D_ACCES`).
- **Variantes d'isolation** : sans objet.

### `tests/Feature/Tenancy/ReponseDesGestesTest` · `test_seuls_les_champs_declares_sortent`

- **Lot** : L08 ; chaque geste à jeton nouveau déclare la forme de sa réponse.
- **Groupe** : aucun.
- **Règles protégées** :
  - `isolation-et-lectures.md` · Une référence vers une ligne qu'un compte ne
  - `isolation-et-lectures.md` · Aucun identifiant interne (`id`) d'une ligne ne sort
- **Données de départ** : `JeuDIsolation` ; un geste d'essai `tests/Fixtures/GestesEssai/GesteQuiRendTrop` dont
  l'action rend un champ de plus que sa forme déclarée.
- **Geste** : chaque geste de `GestesAJeton::LISTE`, demande neuve puis demande répétée ; puis le geste d'essai.
- **Résultat attendu** : chaque geste de la liste déclare la forme de sa réponse, et aucun autre geste n'en déclare ;
  la réponse ne contient que les champs de la forme du geste, à la demande neuve comme au rejeu ; le geste d'essai
  est refusé avec `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. »),
  rien n'est écrit et son jeton reste libre ; le détail va au journal de l'application seulement.
- **Variantes d'isolation** : sans objet ici ; la relecture dans la portée est le test suivant.

### `tests/Feature/Tenancy/ReponseDesGestesTest` · `test_une_reference_se_relit_dans_la_portee`

- **Lot** : L08.
- **Groupe** : aucun.
- **Règles protégées** :
  - `isolation-et-lectures.md` · Une référence vers une ligne qu'un compte ne
- **Données de départ** : `JeuDIsolation` ; un geste à jeton de A1 dont la réponse porte l'uuid d'une ligne liée ; un
  compte AS qui a perdu A1 de sa portée entre la demande et son rejeu.
- **Geste** : rejouer la demande avec le même jeton.
- **Résultat attendu** : chaque référence de la réponse est relue dans la portée de la session ; une référence que le
  compte ne voit plus ne sort pas, ni seule ni dans une valeur composée (JSON) : la réponse est celle d'une donnée
  absente (`page.introuvable`), sans rien en rendre. La même relecture vaut à la demande neuve : un geste d'essai dont
  la réponse désigne une ligne d'un autre établissement rend `page.introuvable` sans rien d'elle, et rien n'est écrit.
- **Variantes d'isolation** : le même rejeu par un compte de B avec le jeton de A : « Page introuvable. », jamais le
  résultat de A.

### `tests/Feature/Socle/PagesRefuseesTest` · `test_locataire_d_une_autre_societe_comme_un_locataire_inexistant`

- **Lot** : L06.
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · Aucun écran ni aucun message du panneau d'un
  - `ecrans.md` · Un écran de l'espace courant que le compte
- **Données de départ** : `JeuDIsolation` ; P de A connecté.
- **Geste** : ouvrir `/app/{uuid de B1}`, `/societe/{uuid de B}`, `/cabinet/{uuid de C}` (P de A n'y a rien), puis les
  mêmes adresses avec un uuid tiré qui n'existe pas, et un uuid mal formé.
- **Résultat attendu** : statut 404 et la page « Page introuvable. » (clé `page.introuvable`) dans les trois cas,
  identiques hors du jeton CSRF (même corps, mêmes en-têtes) ; rien ne dit que B ou B1 existe ; aucune page ne
  s'intitule « Accès refusé » (décision de l'éditeur du 08/12/2026).
- **Variantes d'isolation** : AS de A sur `/app/{uuid de A2}` (hors de sa portée) : la même page ; un compte de C sur
  `/app/{uuid de A1}` : la même page ; V de A1 sur `/societe/{uuid de A}`, l'espace de sa propre société qu'il n'a
  pas : statut 403 et « Cette page n’est pas ouverte à votre compte. » (clé `page.pas_ouverte`), comme
  `test_ecran_non_ouvert_au_compte`.

### `tests/Feature/Socle/PagesRefuseesTest` · `test_fiche_d_un_autre_etablissement_page_introuvable`

- **Lot** : L12 (première fiche d'un établissement : un compte de l'équipe) ; chaque ressource nouvelle est trouvée par
  la liste des routes.
- **Groupe** : aucun.
- **Règles protégées** :
  - `ecrans.md` · Un écran de l'espace courant que le compte
  - `CLAUDE.md` · Aucun écran ni aucun message du panneau d'un
- **Données de départ** : `JeuDIsolation`, une fiche de chaque ressource dans A1, A2 et B1.
- **Geste** : sous `/app/{uuid de A1}`, ouvrir la fiche de A2 et celle de B1 de chaque ressource (`/app/{A1}/<ressource>/{uuid}`),
  et un uuid qui n'existe pas.
- **Résultat attendu** : « Page introuvable. », statut 404, identique pour les trois.
- **Variantes d'isolation** : chaque compte de A qui voit A1 ; P de B sur les fiches de A.

### `tests/Feature/Socle/PagesRefuseesTest` · `test_ecran_non_ouvert_au_compte`

- **Lot** : L06 ; chaque écran nouveau est trouvé par la liste des routes et la matrice des autorisations.
- **Groupe** : aucun.
- **Règles protégées** :
  - `ecrans.md` · Un écran de l'espace courant que le compte
- **Données de départ** : `JeuDIsolation` ; V et O de A1.
- **Geste** : ouvrir chaque écran de `/app/{uuid de A1}` que l'autorisation du compte ne lui ouvre pas.
- **Résultat attendu** : statut 403 et la page « Cette page n’est pas ouverte à votre compte. » (clé `page.pas_ouverte`),
  en français ; un geste refusé (Livewire) rend l'alerte `refus.autorisation` qui nomme l'autorisation qui manque ;
  aucune page ne s'intitule « Accès refusé », ni dans son titre, ni dans celui de l'onglet, ni dans son texte
  (décision de l'éditeur du 08/12/2026).
- **Variantes d'isolation** : le même écran dans A2 pour un compte de A1 seul : « Page introuvable. » (A2 n'est pas
  dans sa portée) ; jamais « pas ouverte », qui dirait que A2 existe.

## Messages et erreurs

### `tests/Unit/CatalogueDesMessagesTest` · `test_lang_fr_egale_le_catalogue_de_la_maquette`

- **Lot** : L03 ; chaque lot qui reprend une version de la maquette recopie son catalogue.
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · Une erreur métier s'affiche partout en alerte claire,
  - `demonstration.md` · Ses règles sont celles de PILIQI : chaque
  - `ecrans.md` · Écrans : une erreur métier s'affiche partout en
- **Données de départ** : `lang/fr.json` ; `tests/Fixtures/maquette/messages-fr.json`, copie sans retouche de
  `maquette/demo/messages-fr.json` de la version notée dans `tests/Fixtures/cas-de-reference/maquette.json`.
- **Geste** : comparer les deux objets.
- **Résultat attendu** : mêmes clés et mêmes textes, paramètres compris (`:nom`), à l'exception des clés
  `demonstration.*` et `refus.base.quota`, qui n'existent que dans la maquette et jamais dans `lang/fr.json` ; une clé
  de plus ou de moins de part et d'autre fait échouer le test avec son nom.
- **Variantes d'isolation** : sans objet.

### `tests/Unit/MessagesDuCodeTest` · `test_chaque_cle_du_code_est_au_catalogue`

- **Lot** : L03 ; il lit tout le code à chaque course.
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · Une erreur métier s'affiche partout en alerte claire,
  - `ecrans.md` · Écrans : une erreur métier s'affiche partout en
- **Données de départ** : `app/`, `resources/views/`, `lang/fr.json`, `App\Domain\Tenancy\Support\RefusDeLaBase::CATALOGUE`
  (règle de la base → clé).
- **Geste** : relever chaque clé passée à `__()`, `trans()`, `@lang`, `RefusMetier::cle()` et chaque clé du catalogue des
  refus de la base.
- **Résultat attendu** : chaque clé existe dans `lang/fr.json` ; chaque clé `refus.*` de `lang/fr.json` est employée
  par le code ou par `RefusDeLaBase::CATALOGUE` ; aucun texte français écrit en dur dans un `throw` (une exception
  métier se construit toujours par sa clé).
- **Variantes d'isolation** : sans objet.

### `tests/Feature/Tenancy/RefusDeLaBaseTest` · `test_regle_du_catalogue_rend_son_message`

- **Lot** : L03 ; chaque lot qui ajoute une règle « métier » de `cahier/6` ajoute sa ligne au fournisseur de données.
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · Une erreur métier s'affiche partout en alerte claire,
  - `ecrans.md` · Écrans : une erreur métier s'affiche partout en
- **Données de départ** : `JeuDIsolation` ; pour chaque règle « métier » de `cahier/6`, la demande qui l'atteint (par
  exemple deux établissements de A au même code court).
- **Geste** : l'action du geste, qui laisse PostgreSQL refuser.
- **Résultat attendu** : la `QueryException` (SQLSTATE `23505`, `23503`, `23514` ou `P0001` selon la règle) est
  traduite par `RefusDeLaBase` en `RefusMetier` de clé `refus.<table>.<règle>`, avec ses paramètres ; l'écran montre
  le texte du catalogue en alerte ; la base est inchangée.
- **Variantes d'isolation** : la même demande dans B réussit quand la règle est limitée à la société ou à
  l'établissement (le code court pris dans A est libre dans B).

### `tests/Feature/Tenancy/RefusDeLaBaseTest` · `test_regle_hors_du_catalogue_rend_le_message_generique`

- **Lot** : L03.
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · Une erreur métier s'affiche partout en alerte claire,
  - `CLAUDE.md` · Règles `unique`/`exists` : limitées à l'établissement ou à
- **Données de départ** : `JeuDIsolation` ; une écriture forgée qui heurte une règle « structure » (le SIREN de B
  donné à une autre société par une action d'essai qui saute le précontrôle).
- **Geste** : l'action d'essai.
- **Résultat attendu** : l'alerte `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien n’a été
  modifié. »), sans nom de contrainte, de table ni de SQLSTATE à l'écran ; le détail au journal de l'application ; la
  base inchangée ; rien ne dit que le SIREN est celui de B.
- **Variantes d'isolation** : la même écriture depuis B vers le SIREN de A : la même alerte.

### `tests/Feature/Socle/ErreursMetierTest` · `test_refus_metier_en_alerte_francaise_dans_chaque_panneau`

- **Lot** : L06.
- **Groupe** : aucun.
- **Règles protégées** :
  - `ecrans.md` · Écrans : une erreur métier s'affiche partout en
  - `CLAUDE.md` · Une erreur métier s'affiche partout en alerte claire,
- **Données de départ** : `JeuDIsolation` ; une page d'essai dans chacun des trois panneaux (`tests/Fixtures/PagesEssai/`)
  dont l'action lève `RefusMetier` de clé `refus.autorisation`.
- **Geste** : déclencher l'action par Livewire (`Livewire::test(...)->call(...)`), puis par une requête HTTP normale.
- **Résultat attendu** : une notification Filament de couleur « danger », au texte du catalogue, en français, qui dit
  pourquoi le geste est refusé ; statut 200 pour Livewire, 422 pour une requête de formulaire ; aucune trace, aucun nom
  de classe, aucun SQLSTATE, aucun mot anglais du cadre ; la base inchangée.
- **Variantes d'isolation** : sans objet : la page d'essai ne lit aucune donnée.

### `tests/Feature/Socle/ErreursMetierTest` · `test_erreur_technique_jamais_montree`

- **Lot** : L06.
- **Groupe** : aucun.
- **Règles protégées** :
  - `ecrans.md` · Écrans : une erreur métier s'affiche partout en
  - `CLAUDE.md` · Une erreur métier s'affiche partout en alerte claire,
- **Données de départ** : `APP_DEBUG=false` ; une page d'essai dont l'action lève `RuntimeException('détail interne')`,
  une autre une `QueryException` hors du catalogue.
- **Geste** : les deux actions, par Livewire et par HTTP.
- **Résultat attendu** : l'alerte ou la page d'erreur de PILIQI en français (`refus.base.structure` pour la base ; pour
  toute autre erreur, la page 500 de `resources/views/errors/500.blade.php`, en français) ; « détail interne », le nom
  de la classe, la pile et la requête SQL n'apparaissent nulle part dans la réponse ; ils sont au journal de
  l'application.
- **Variantes d'isolation** : sans objet.

## Demandes répétées

Ces tests vérifient le mécanisme commun des jetons (L08) sur un geste d'essai, puis sur chaque geste de la liste à
mesure que les lots l'écrivent. Le jeton se contrôle dans `actions_traitees` (jeton d'établissement) ou
`actions_traitees_de_la_societe` (jeton de société).

### `tests/Feature/Tenancy/DemandesRepeteesTest` · `test_meme_jeton_meme_contenu_rend_le_resultat_enregistre`

- **Lot** : L08 ; chaque lot qui écrit un geste de la liste ajoute ce geste au fournisseur de données.
- **Groupe** : aucun.
- **Règles protégées** :
  - `paiements-et-avoirs.md` · Demandes répétées : chaque émission, vente à la
  - `paiements-et-avoirs.md` · Une demande répétée après une réponse perdue renvoie
  - `CLAUDE.md` · Chaque émission, vente à la caisse, émission de
- **Données de départ** : `JeuDIsolation` ; le geste d'essai `tests/Fixtures/GestesEssai/GesteAJeton` (écrit une ligne
  et avance une séquence), puis chaque geste de `GestesAJeton::LISTE`.
- **Geste** : la demande avec un jeton neuf ; puis la même demande, même jeton, même contenu, même compte.
- **Résultat attendu** : la seconde réponse est égale à la première (champs de la forme) ; une seule ligne écrite, une
  seule entrée d'audit, la séquence avancée une fois.
- **Variantes d'isolation** : dans `test_jeton_d_une_societe_libre_dans_une_autre` et
  `test_jeton_d_un_etablissement_libre_dans_un_autre`.

### `tests/Feature/Tenancy/DemandesRepeteesTest` · `test_meme_jeton_autre_contenu_refuse`

- **Lot** : L08 ; étendu comme le précédent.
- **Groupe** : aucun.
- **Règles protégées** :
  - `paiements-et-avoirs.md` · Le même jeton avec une demande différente est
- **Données de départ** : une demande déjà traitée avec le jeton J.
- **Geste** : une demande au contenu différent (un champ changé) avec J.
- **Résultat attendu** : refus `refus.jeton.autre_demande` (« Cette demande a déjà été envoyée avec un autre contenu.
  Rechargez la page. ») ; rien n'est écrit ; la première ligne est inchangée.
- **Variantes d'isolation** : sans objet ici (voir les deux tests de portée).

### `tests/Feature/Tenancy/DemandesRepeteesTest` · `test_meme_jeton_autre_compte_refuse`

- **Lot** : L08.
- **Groupe** : aucun.
- **Règles protégées** :
  - `paiements-et-avoirs.md` · Le même jeton avec une demande différente est
- **Données de départ** : une demande traitée par R de A1 avec le jeton J.
- **Geste** : la même demande, même contenu, même jeton, par V de A1 ; puis le même jeton pour un autre geste.
- **Résultat attendu** : `refus.jeton.autre_demande` dans les deux cas ; rien n'est écrit ; le résultat de R ne sort
  pas.
- **Variantes d'isolation** : un autre compte de la même société, un autre geste : même refus.

### `tests/Feature/Tenancy/DemandesRepeteesTest` · `test_jeton_d_une_societe_libre_dans_une_autre`

- **Lot** : L08.
- **Groupe** : aucun.
- **Règles protégées** :
  - `paiements-et-avoirs.md` · Demandes répétées : chaque émission, vente à la
- **Données de départ** : un geste à jeton de société traité dans A avec le jeton J.
- **Geste** : un geste à jeton de société dans B avec le même J.
- **Résultat attendu** : le geste de B est traité comme une demande neuve ; rien ne dit que J a servi dans A.
- **Variantes d'isolation** : c'est le test d'isolation lui-même (A puis B, et B puis A).

### `tests/Feature/Tenancy/DemandesRepeteesTest` · `test_jeton_d_un_etablissement_libre_dans_un_autre`

- **Lot** : L08.
- **Groupe** : aucun.
- **Règles protégées** :
  - `paiements-et-avoirs.md` · Demandes répétées : chaque émission, vente à la
- **Données de départ** : un geste à jeton d'établissement traité dans A1 avec le jeton J.
- **Geste** : le même geste dans A2, puis dans B1, avec J.
- **Résultat attendu** : chacun est traité comme une demande neuve, sans rien de A1.
- **Variantes d'isolation** : A1 → A2 (même société), A1 → B1 (autre société).

### `tests/Feature/Tenancy/DemandesRepeteesTest` · `test_un_refus_n_inscrit_pas_son_jeton`

- **Lot** : L08.
- **Groupe** : aucun.
- **Règles protégées** :
  - `paiements-et-avoirs.md` · Une demande répétée après une réponse perdue renvoie
- **Données de départ** : un geste d'essai que sa règle refuse (montant négatif).
- **Geste** : la demande refusée avec J ; puis une demande valide avec J.
- **Résultat attendu** : le refus n'écrit rien dans `actions_traitees` ; la demande valide passe comme une demande neuve.
- **Variantes d'isolation** : sans objet.

### `tests/Feature/Tenancy/DemandesRepeteesTest` · `test_rejeu_en_lecture_seule_n_ecrit_rien_ni_n_avance_de_sequence`

- **Lot** : L08.
- **Groupe** : aucun.
- **Règles protégées** :
  - `paiements-et-avoirs.md` · Une demande répétée après une réponse perdue renvoie
- **Données de départ** : une demande traitée avec J ; l'état des séquences et le nombre de lignes de chaque table.
- **Geste** : le rejeu de J ; puis une cible d'essai qui écrit, numérote ou tire pendant ses contrôles.
- **Résultat attendu** : le rejeu tourne dans une transaction `READ ONLY` : aucune ligne écrite, aucune séquence ni
  aucun tirage avancé ; la cible d'essai est refusée (`refus.base.structure`) sans rien écrire.
- **Variantes d'isolation** : sans objet.

### `tests/Feature/Tenancy/DemandesRepeteesTest` · `test_rejeu_d_un_auteur_qui_a_perdu_son_droit_recoit_la_reponse_d_une_demande_neuve`

- **Lot** : L08 ; chaque lot ajoute un cas par droit qu'exige la cible de son geste.
- **Groupe** : aucun.
- **Règles protégées** :
  - `paiements-et-avoirs.md` · Une demande répétée après une réponse perdue renvoie
- **Données de départ** : une demande traitée par V de A1 avec J ; puis l'autorisation qu'exige le geste décochée.
- **Geste** : le rejeu de J par V.
- **Résultat attendu** : exactement la réponse d'une demande neuve de V sans ce droit (`refus.autorisation`, qui nomme
  l'autorisation) ; le résultat enregistré ne sort pas.
- **Variantes d'isolation** : chaque droit retiré un à un (affectation, case, autorisation de société) ; compte
  suspendu : la réponse d'un compte suspendu.

### `tests/Feature/Tenancy/DemandesRepeteesTest` · `test_rejeu_d_un_auteur_hors_de_sa_portee_est_introuvable`

- **Lot** : L08.
- **Groupe** : aucun.
- **Règles protégées** :
  - `paiements-et-avoirs.md` · Une demande répétée après une réponse perdue renvoie
- **Données de départ** : une demande traitée par AS dans A1 avec J ; puis A1 retiré de la portée de AS.
- **Geste** : le rejeu de J par AS.
- **Résultat attendu** : « Page introuvable. » (`page.introuvable`) : rien du résultat, rien qui dise que la cible
  existe.
- **Variantes d'isolation** : la création d'un compte rejouée : l'identifiant ne sort qu'à qui pourrait encore le voir
  par cette création (P, le responsable pour un vendeur ou un observateur de son établissement, l'administrateur qui
  l'a créé tant que le compte reste dans sa portée).

### `tests/Feature/Tenancy/DemandesRepeteesConcurrenceTest` · `test_deux_demandes_au_meme_jeton_n_ecrivent_qu_une_fois`

- **Lot** : L08 ; chaque lot qui écrit un geste de la liste ajoute ce geste au fournisseur de données.
- **Groupe** : concurrence.
- **Règles protégées** :
  - `paiements-et-avoirs.md` · Une demande répétée après une réponse perdue renvoie
  - `CLAUDE.md` · Chaque émission, vente à la caisse, émission de
- **Données de départ** : `JeuDIsolation`, base migrée (`DatabaseMigrations`) ; le harnais `Tests\Support\Concurrence`.
- **Geste** : deux processus PHP réels envoient au même instant (barrière du harnais) la même demande avec le même
  jeton.
- **Résultat attendu** : une seule ligne écrite ; les deux réponses sont égales (l'une traitée, l'autre rendue depuis
  le résultat enregistré, ou attendue puis rendue) ; aucune erreur technique ; la séquence avancée une fois.
- **Variantes d'isolation** : le même jeton envoyé au même instant dans A1 et dans B1 : deux lignes, une par
  établissement.

### `tests/Feature/Tenancy/GestesAJetonTest` · `test_chaque_geste_de_la_liste_porte_son_jeton`

- **Lot** : L08 ; étendu par chaque lot qui écrit un geste à jeton : L12 (création d'un compte et d'un administrateur,
  jeton de société), L17 (validation d'achat), L21 (émission,
  clôture du jour), L22 (paiement, contre-passation), L23 (avoir), L24 (vente à la caisse, fermeture de caisse, visa et
  remboursement de la détaxe), L25 (émission de devis), L27 (envoi), L33 (dépôt de garantie reçu, rendu ou gardé,
  reçu d'indemnité), L35 (prorata prévisionnel, CA3 notée).
- **Groupe** : aucun.
- **Règles protégées** :
  - `paiements-et-avoirs.md` · Demandes répétées : chaque émission, vente à la
  - `paiements-et-avoirs.md` · Le visa et le remboursement de la détaxe,
  - `paiements-et-avoirs.md` · Les autres gestes sont protégés par leur état
  - `CLAUDE.md` · Chaque émission, vente à la caisse, émission de
  - `comptes-et-equipe.md` · Une demande de création répétée après une réponse
- **Données de départ** : `GestesAJeton::LISTE` (geste → action, et portée du jeton : établissement ou société) ; la
  liste des gestes de la règle, plus la création d'un compte et celle d'un administrateur, écrite dans le test avec le
  lot de chacun ; `tests/Fixtures/lots-faits.json`.
- **Geste** : pour chaque geste d'un lot fait, appeler son action sans jeton, puis avec un jeton mal formé.
- **Résultat attendu** : chaque geste de la liste du test dont le lot est fait est dans `LISTE`, avec sa portée (les
  deux créations de L12 en jeton de société, les autres en jeton d'établissement) ; chacun refuse une demande
  sans jeton ou au jeton mal formé (`refus.base.structure`, rien d'écrit) ; aucune action hors de `LISTE` n'accepte de
  jeton (les autres gestes sont protégés par leur état ou une unicité, que leur module teste).
- **Variantes d'isolation** : sans objet ici ; les variantes sont celles des tests du mécanisme.

## Concurrence et sécurité du serveur

### `tests/Feature/Concurrence/HarnaisConcurrenceTest` · `test_deux_processus_reels_se_croisent_sur_postgresql`

- **Lot** : L03 (premier test du groupe : deux créations du premier établissement principal).
- **Groupe** : concurrence.
- **Règles protégées** :
  - `demonstration.md` · Ce que la maquette ne prouve pas (le
  - `CLAUDE.md` · 3. Tests : Claude ne lance aucun test
- **Données de départ** : base migrée (`DatabaseMigrations`), deux connexions PostgreSQL, une table d'essai
  `essai_ordre` (colonne `rang` tirée d'une séquence) ; le harnais
  `Tests\Support\Concurrence::deuxEnMemeTemps(callable $a, callable $b)`, qui lance deux processus PHP
  (`Symfony\Component\Process\Process`, `php artisan test:processus-concurrent`), les retient à une barrière
  (`pg_advisory_lock`) et rend leurs deux résultats.
- **Geste** : le premier processus prend `SELECT … FOR UPDATE` sur une ligne et ne valide qu'après avoir vu, dans
  `pg_stat_activity`, le second en attente de verrou (`wait_event_type = 'Lock'`) ; chacun écrit une ligne dans
  `essai_ordre` après avoir obtenu le verrou.
- **Résultat attendu** : le second a bien attendu le verrou (vu dans `pg_stat_activity`) et sa ligne a le rang suivant
  celle du premier ; les deux résultats reviennent ; le harnais borne l'attente de chaque processus à 60 secondes, et
  une attente plus longue l'arrête avec « Attente de plus d'une minute ». Le test ne mesure aucune durée.
- **Variantes d'isolation** : sans objet : le harnais n'a pas de donnée métier.

### `tests/Feature/Authorization/SecuriteDuServeurTest` · `test_requete_sans_jeton_csrf_refusee`

- **Lot** : L07 ; chaque route nouvelle qui écrit est trouvée par la liste des routes.
- **Groupe** : aucun.
- **Règles protégées** :
  - `demonstration.md` · Ce que la maquette ne prouve pas (le
- **Données de départ** : `JeuDIsolation` ; P de A connecté ; le contrôle CSRF actif (aucun `withoutMiddleware`).
- **Geste** : chaque route `POST`, `PUT`, `PATCH`, `DELETE` (y compris `/livewire/update`, `/connexion`,
  `/devis/{jeton}`) sans jeton CSRF, puis avec un jeton d'une autre session.
- **Résultat attendu** : statut 419 et la page française d'expiration de la session ; rien n'est écrit.
- **Variantes d'isolation** : le jeton CSRF de la session de P de B sur une route de A : refusé de même.

### `tests/Feature/Authorization/SecuriteDuServeurTest` · `test_session_regeneree_a_la_connexion`

- **Lot** : L07.
- **Groupe** : aucun.
- **Règles protégées** :
  - `demonstration.md` · Ce que la maquette ne prouve pas (le
- **Données de départ** : un visiteur avec une session ouverte (identifiant de session S0) ; P de A.
- **Geste** : `POST /connexion` avec les bons identifiants ; puis la déconnexion.
- **Résultat attendu** : l'identifiant de session change à la connexion (S1 ≠ S0) et à la déconnexion ; S0 ne donne plus
  accès à rien ; le témoin de session est `HttpOnly`, `SameSite=Lax`, et `Secure` en production.
- **Variantes d'isolation** : sans objet.

## Cas de référence

Les deux fichiers de `cahier/5` 2.11 (`tests/Fixtures/cas-de-reference/maquette.json`, copié de la maquette, et
`regles.json`, écrit par les lots avec les exemples chiffrés des règles) se lisent par `Tests\Support\CasDeReference`.
Chaque famille se rejoue par un test d'un seul nom, `test_rejoue_chaque_cas_au_centime`, dont le fournisseur de données
rend un jeu par cas (le nom du jeu est l'`id` du cas, pour que l'échec le nomme). Le service appelé pour une famille est
celui que le lot du calcul déclare dans `Tests\Support\CasDeReference::SERVICES` (famille → service de PILIQI) : un
rejeu n'appelle jamais un calcul écrit pour le test. Les montants attendus sont ceux du fichier, jamais recopiés dans
le test ; un écart fait échouer la CI et suit la règle « Écart » de 2.11.

### `tests/Unit/CasDeReference/FormatTest` · `test_un_fichier_valide_se_lit`

- **Lot** : L01.
- **Groupe** : aucun.
- **Règles protégées** :
  - `demonstration.md` · Ses calculs écrivent les cas de référence que
- **Données de départ** : `tests/Fixtures/cas-de-reference-essai/valide.json`, au format de 2.11, avec un cas de chaque
  forme de valeur (centimes, dix-millièmes d'euro, taux en texte, quantité entière).
- **Geste** : `CasDeReference::lire()` sur ce fichier, puis `CasDeReference::famille('vente')`.
- **Résultat attendu** : chaque cas se lit avec son `id`, sa `famille`, sa `source`, son `entree` et son `attendu` ;
  les montants restent des entiers PHP, les taux des chaînes ; `famille('vente')` ne rend que les cas de cette famille,
  des deux fichiers réunis.
- **Variantes d'isolation** : sans objet.

### `tests/Unit/CasDeReference/FormatTest` · `test_un_fichier_invalide_est_refuse_avec_un_message_clair`

- **Lot** : L01.
- **Groupe** : aucun.
- **Règles protégées** :
  - `demonstration.md` · Ses calculs écrivent les cas de référence que
  - `CLAUDE.md` · Les montants se calculent en centimes entiers, et
- **Données de départ** : dans `tests/Fixtures/cas-de-reference-essai/`, un fichier par défaut : montant non entier
  (`9.99`), taux en nombre (`20`), famille inconnue, deux cas au même `id`, champ `attendu` absent, `origine` autre que
  `maquette` ou `regles`.
- **Geste** : `CasDeReference::lire()` sur chacun.
- **Résultat attendu** : chacun est refusé par `CasDeReference\FichierInvalide`, dont le message, en français, nomme le
  fichier, l'`id` du cas et le champ fautif (par exemple « vente-0002 : attendu.lignes.0.tva n’est pas un nombre entier
  de centimes. ») ; aucun cas du fichier n'est rendu.
- **Variantes d'isolation** : sans objet.

### `tests/Unit/CasDeReference/CouvertureDesFamillesTest` · `test_chaque_famille_d_un_lot_fait_a_un_cas_et_son_test`

- **Lot** : L01 (la liste des familles et de leurs lots y est écrite dès L01 ; elle ne s'exige qu'au lot fait).
- **Groupe** : aucun.
- **Règles protégées** :
  - `demonstration.md` · Ses calculs écrivent les cas de référence que
  - `demonstration.md` · Ses règles sont celles de PILIQI : chaque
- **Données de départ** : la liste des familles de 2.11 avec le lot de chacune ; `tests/Fixtures/lots-faits.json` ; les
  deux fichiers ; `CasDeReference::SERVICES`.
- **Geste** : pour chaque famille dont un lot est fait.
- **Résultat attendu** : la famille a au moins un cas dans l'un des deux fichiers, une entrée dans
  `CasDeReference::SERVICES` et sa classe `tests/Unit/CasDeReference/<Famille>Test.php` ; aucune famille des fichiers
  n'est hors de la liste ; la version de `maquette.json` est celle que note `tests/Fixtures/cas-de-reference/maquette.json`
  et le catalogue des messages copié (`CatalogueDesMessagesTest`).
- **Variantes d'isolation** : sans objet.

### `tests/Unit/CasDeReference/VenteTest` · `test_rejoue_chaque_cas_au_centime`

- **Lot** : L16 ; L21, L24, L30, L31 et L39 ajoutent leurs cas (facture, ticket, restauration, hébergement, territoires).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · Toute vente (ticket, facture, avoir ou devis) se
  - `prix-et-tva.md` · La TVA de chaque ligne est son TTC
  - `prix-et-tva.md` · Pour chaque taux, la TVA du taux est
  - `prix-et-tva.md` · Quand la somme des TVA des lignes d'un
  - `prix-et-tva.md` · Exemples : 9,99 € TTC à 20 %
- **Données de départ** : `CasDeReference::famille('vente')` ; dans `regles.json`, les trois exemples de la règle
  (9,99 € TTC à 20 % ; 100 × 10,00 € ; 50,00 € TTC en une ligne de 2 × 25,00 € et en deux lignes de 25,00 €).
- **Geste** : `CalculDUneVente` sur l'`entree` de chaque cas (territoire, lignes TTC, quantités, taux).
- **Résultat attendu** : pour chaque ligne, `ttc`, `tva` et `ht` égaux à l'`attendu` ; pour chaque taux, `ttc`, `tva`
  et `ht` égaux ; l'ajustement d'un centime par ligne au plus là où le cas l'attend ; les deux formes de l'exemple de
  50,00 € donnent les mêmes totaux.
- **Variantes d'isolation** : sans objet : le calcul ne lit aucune donnée d'une portée.

### `tests/Unit/CasDeReference/PuHtTest` · `test_rejoue_chaque_cas_au_centime`

- **Lot** : L16.
- **Groupe** : aucun.
- **Règles protégées** :
  - `prix-et-tva.md` · Le PU HT d'une ligne est son PU
  - `prix-et-tva.md` · Il vaut son PU TTC moins la TVA
- **Données de départ** : `CasDeReference::famille('pu_ht')`.
- **Geste** : `PuHtEnregistre` puis `PuHtAffiche` sur l'`entree` de chaque cas.
- **Résultat attendu** : le PU HT enregistré et le PU HT affiché égaux à l'`attendu` de chaque cas.
- **Variantes d'isolation** : sans objet.

### `tests/Unit/CasDeReference/RetourTest` · `test_rejoue_chaque_cas_au_centime`

- **Lot** : L23.
- **Groupe** : aucun.
- **Règles protégées** :
  - `prix-et-tva.md` · Un retour rend, pour tous les articles d'une
  - `prix-et-tva.md` · Dans un avoir, la TVA de chaque taux
- **Données de départ** : `CasDeReference::famille('retour')` : la vente d'origine et les quantités rendues.
- **Geste** : le service de `CasDeReference::SERVICES['retour']` (calcul de l'avoir d'un retour).
- **Résultat attendu** : chaque ligne de l'avoir et chaque taux égaux à l'`attendu`, y compris le retour du solde d'une
  ligne déjà en partie rendue.
- **Variantes d'isolation** : sans objet.

### `tests/Unit/CasDeReference/BaremeTest` · `test_rejoue_chaque_cas_au_centime`

- **Lot** : L19.
- **Groupe** : aucun.
- **Règles protégées** :
  - `prix-et-tva.md` · Le barème de l'établissement (Paramètres, « Prix de
  - `prix-et-tva.md` · La formule se calcule sur le prix exact
- **Données de départ** : `CasDeReference::famille('bareme')` : coût exact en dix-millièmes d'euro, formule, taux.
- **Geste** : le service de `CasDeReference::SERVICES['bareme']` (prix de vente proposé par le barème).
- **Résultat attendu** : le prix TTC proposé égal à l'`attendu`, au centime, calculé sur le prix exact.
- **Variantes d'isolation** : sans objet.

### `tests/Unit/CasDeReference/AchatTest` · `test_rejoue_chaque_cas_au_centime`

- **Lot** : L17.
- **Groupe** : aucun.
- **Règles protégées** :
  - `prix-et-tva.md` · Un achat garde les montants qu'écrit la facture
  - `prix-et-tva.md` · PILIQI propose le HT de chaque ligne (quantité
  - `prix-et-tva.md` · PILIQI accepte ces montants sans rien demander jusqu'à
- **Données de départ** : `CasDeReference::famille('achat')` : lignes saisies, montants du fournisseur.
- **Geste** : le service de `CasDeReference::SERVICES['achat']` (proposition et contrôle des montants d'une facture
  d'achat), puis le coût unitaire exact du stock.
- **Résultat attendu** : le HT proposé, l'acceptation ou la demande de confirmation, la TVA déductible gardée et le coût
  exact en dix-millièmes égaux à l'`attendu`.
- **Variantes d'isolation** : sans objet.

### `tests/Unit/CasDeReference/ClotureTest` · `test_rejoue_chaque_cas_au_centime`

- **Lot** : L21 ; L26 ajoute la clôture du mois et de l'exercice.
- **Groupe** : aucun.
- **Règles protégées** :
  - `caisse-et-clotures.md` · Chaque clôture du jour garde, calculés une seule
  - `caisse-et-clotures.md` · Elle additionne les montants de leurs clôtures du
  - `CLAUDE.md` · Le calendrier d'un établissement est celui de son
- **Données de départ** : `CasDeReference::famille('cloture')` : ventes et paiements enregistrés d'une journée (ou des
  clôtures du jour d'un mois), avec leurs instants et le territoire.
- **Geste** : `ClotureDuJour` (et le service de clôture du mois de L26).
- **Résultat attendu** : chaque total de la clôture égal à l'`attendu`, par simple addition des montants enregistrés ;
  une journée sans vente donne la clôture à zéro du cas.
- **Variantes d'isolation** : sans objet.

### `tests/Unit/CasDeReference/EncaissementServicesTest` · `test_rejoue_chaque_cas_au_centime`

- **Lot** : L41.
- **Groupe** : aucun.
- **Règles protégées** :
  - `facture-electronique.md` · chaque paiement, contre-passation, avoir et utilisation d'un crédit
  - `facture-electronique.md` · pour les ventes de PILIQI, la répartition entre
- **Données de départ** : `CasDeReference::famille('encaissement_services')`.
- **Geste** : le service de `CasDeReference::SERVICES['encaissement_services']` (données d'e-reporting des encaissements
  de services).
- **Résultat attendu** : chaque montant transmis, par taux, égal à l'`attendu`.
- **Variantes d'isolation** : sans objet.

### `tests/Unit/CasDeReference/CreditTest` · `test_rejoue_chaque_cas_au_centime`

- **Lot** : L22.
- **Groupe** : aucun.
- **Règles protégées** :
  - `paiements-et-avoirs.md` · La TVA de services que rend le crédit
  - `tva-exigible-et-regimes.md` · Crédit resté au client : R est la
- **Données de départ** : `CasDeReference::famille('credit')`.
- **Geste** : le service de `CasDeReference::SERVICES['credit']` (crédit né d'un avoir et son utilisation).
- **Résultat attendu** : le crédit, sa TVA de services rendue et ce qui reste au client égaux à l'`attendu`.
- **Variantes d'isolation** : sans objet.

### `tests/Unit/CasDeReference/ChargeTest` · `test_rejoue_chaque_cas_au_centime`

- **Lot** : L34.
- **Groupe** : aucun.
- **Règles protégées** :
  - `charges-et-tva.md` · La nature de chaque ligne, que propose le
  - `charges-et-tva.md` · La TVA déductible d'une ligne est sa TVA,
  - `charges-et-tva.md` · Cadeaux : la ligne demande le bénéficiaire, et
- **Données de départ** : `CasDeReference::famille('charge')`.
- **Geste** : le service de `CasDeReference::SERVICES['charge']` (TVA déductible de chaque ligne d'une charge).
- **Résultat attendu** : la nature proposée et la TVA déductible de chaque ligne égales à l'`attendu`, et, pour les
  cadeaux, le cumul TTC par bénéficiaire, par année civile et par nature d'article égal au sien.
- **Variantes d'isolation** : sans objet.

### `tests/Unit/CasDeReference/TvaPeriodeTest` · `test_rejoue_chaque_cas_au_centime`

- **Lot** : L35.
- **Groupe** : aucun.
- **Règles protégées** :
  - `tva-exigible-et-regimes.md` · `TvaDeLaPeriode` est la seule fonction qui donne la
  - `tva-exigible-et-regimes.md` · Elle additionne en centimes, dans le code, les
  - `tva-exigible-et-regimes.md` · La TVA exigible d'un encaissement se calcule une
  - `tva-exigible-et-regimes.md` · C(0) = 0 et C(k) = arrondi(E' ×
  - `tva-exigible-et-regimes.md` · la TVA cumulée de k est arrondi(V(k) ×
- **Données de départ** : `CasDeReference::famille('tva_periode')` : ventes, encaissements répartis, achats et charges
  d'une période.
- **Geste** : `TvaDeLaPeriode`.
- **Résultat attendu** : la TVA collectée, déductible et due de chaque taux et de chaque territoire égales à l'`attendu`,
  et chaque répartition d'un encaissement égale à la sienne.
- **Variantes d'isolation** : sans objet.

### `tests/Unit/CasDeReference/ProrataTest` · `test_rejoue_chaque_cas_au_centime`

- **Lot** : L35.
- **Groupe** : aucun.
- **Règles protégées** :
  - `charges-et-tva.md` · Le prorata d'une année civile est le rapport
  - `charges-et-tva.md` · Le prorata est le rapport de ses deux
- **Données de départ** : `CasDeReference::famille('prorata')`.
- **Geste** : le service de `CasDeReference::SERVICES['prorata']`.
- **Résultat attendu** : les deux sommes en centimes, le prorata qui en suit et la TVA déductible égaux à l'`attendu`.
- **Variantes d'isolation** : sans objet.

### `tests/Unit/CasDeReference/MargeTest` · `test_rejoue_chaque_cas_au_centime`

- **Lot** : L43.
- **Groupe** : aucun.
- **Règles protégées** :
  - `prix-et-tva.md` · Base, objet par objet : la marge d'une
  - `prix-et-tva.md` · Sa TVA est sa base (sa marge, zéro
  - `prix-et-tva.md` · Les lignes sur la marge se totalisent à
  - `prix-et-tva.md` · À la clôture de la période, un relevé
- **Données de départ** : `CasDeReference::famille('marge')` : objets du livre de police, prix d'achat et de vente.
- **Geste** : `CalculDUneVente` pour les lignes sur la marge, puis le service du relevé de la marge globale de la
  période.
- **Résultat attendu** : la marge, sa TVA et son HT de chaque ligne, leur total à part, et le relevé de la période égaux à
  l'`attendu` ; une marge négative donne une base nulle.
- **Variantes d'isolation** : sans objet.

### `tests/Unit/CasDeReference/RachatPartageTest` · `test_rejoue_chaque_cas_au_centime`

- **Lot** : L42.
- **Groupe** : aucun.
- **Règles protégées** :
  - `achats-et-stock.md` · Le partage du prix d'un lot : il
  - `achats-et-stock.md` · PILIQI propose un partage au prorata des prix
  - `achats-et-stock.md` · Pour un lot facturé avec TVA, chaque inscription
- **Données de départ** : `CasDeReference::famille('rachat_partage')`.
- **Geste** : le service de `CasDeReference::SERVICES['rachat_partage']`.
- **Résultat attendu** : la part de chaque objet du lot égale à l'`attendu`, la somme des parts égale au prix du lot.
- **Variantes d'isolation** : sans objet.

### `tests/Unit/CasDeReference/EspecesRachatTest` · `test_rejoue_chaque_cas_au_centime`

- **Lot** : L42.
- **Groupe** : aucun.
- **Règles protégées** :
  - `achats-et-stock.md` · Les espèces : un rachat ou un lot
  - `achats-et-stock.md` · Un achat de métaux, au poids ou pour
- **Données de départ** : `CasDeReference::famille('especes_rachat')`.
- **Geste** : le service de `CasDeReference::SERVICES['especes_rachat']` (plafond des espèces d'un rachat).
- **Résultat attendu** : pour chaque cas, le paiement en espèces permis ou refusé comme l'`attendu` (prix total
  additionné sur les inscriptions et les règlements ; 1 000,00 € tout rond permis ; métaux jamais en espèces).
- **Variantes d'isolation** : sans objet.

### `tests/Unit/CasDeReference/EcrituresTest` · `test_rejoue_chaque_cas_au_centime`

- **Lot** : L37.
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · Les montants se calculent en centimes entiers, et
- **Données de départ** : `CasDeReference::famille('ecritures')` : documents enregistrés d'une période.
- **Geste** : le service de `CasDeReference::SERVICES['ecritures']` (écritures comptables).
- **Résultat attendu** : chaque écriture (journal, compte, débit, crédit) égale à l'`attendu` ; chaque pièce équilibrée.
- **Variantes d'isolation** : sans objet.

### `tests/Unit/CasDeReference/TaxeSejourTest` · `test_rejoue_chaque_cas_au_centime`

- **Lot** : L31.
- **Groupe** : aucun.
- **Règles protégées** :
  - `prix-et-tva.md` · tarif proportionnel par personne, pour chaque nuit =
  - `prix-et-tva.md` · exemples : deux adultes et un enfant, trois
- **Données de départ** : `CasDeReference::famille('taxe_sejour')`, avec les exemples de la règle dans `regles.json`.
- **Geste** : le service de `CasDeReference::SERVICES['taxe_sejour']`.
- **Résultat attendu** : le tarif par personne et par nuit, la taxe additionnelle, la taxe de séjour et le total à payer
  égaux à l'`attendu` de chaque exemple.
- **Variantes d'isolation** : sans objet.

### `tests/Unit/CasDeReference/SituationTest` · `test_rejoue_chaque_cas_au_centime`

- **Lot** : L32.
- **Groupe** : aucun.
- **Règles protégées** :
  - `prix-et-tva.md` · Une facture de situation facture l'avancement depuis la
  - `prix-et-tva.md` · La TVA et le HT de chaque ligne
  - `prix-et-tva.md` · Exemple : un devis de 20 000,00 €
- **Données de départ** : `CasDeReference::famille('situation')`, avec l'exemple de la règle dans `regles.json`.
- **Geste** : le service de `CasDeReference::SERVICES['situation']`.
- **Résultat attendu** : le TTC, la TVA, le HT et le net à payer de chaque situation égaux à l'`attendu`, acompte déduit.
- **Variantes d'isolation** : sans objet.

### `tests/Unit/CasDeReference/RetenueTest` · `test_rejoue_chaque_cas_au_centime`

- **Lot** : L32.
- **Groupe** : aucun.
- **Règles protégées** :
  - `prix-et-tva.md` · La retenue de garantie est au plus 5
  - `prix-et-tva.md` · Elle ne change ni le TTC, ni la
- **Données de départ** : `CasDeReference::famille('retenue')`.
- **Geste** : le service de `CasDeReference::SERVICES['retenue']`.
- **Résultat attendu** : la retenue et le net à payer égaux à l'`attendu` ; le TTC, la TVA et le HT inchangés.
- **Variantes d'isolation** : sans objet.

### `tests/Unit/CasDeReference/RecetteTest` · `test_rejoue_chaque_cas_au_centime`

- **Lot** : L53 ; L54 à L77 ajoutent chacun les scénarios de `cahier/1` § 33 qu'ils réalisent.
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · Les montants se calculent en centimes entiers, et
- **Données de départ** : `CasDeReference::famille('recette')` : les scénarios R01 à R37 sur le dossier fictif SAS
  Atelier Morel.
- **Geste** : le service de chaque scénario, déclaré dans `CasDeReference::SERVICES['recette']` par scénario.
- **Résultat attendu** : chaque montant de chaque scénario égal à l'`attendu`, au centime ; un scénario d'un lot fait
  sans cas fait échouer `CouvertureDesFamillesTest`.
- **Variantes d'isolation** : sans objet.

## Écrans en navigateur

Les tests de `tests/Browser` sont des tests Pest (`test('test_…', function () { … })`) ; Playwright y pilote Chromium,
et le groupe `navigateurs` passe aussi sous Firefox et WebKit. Le compteur de requêtes est
`Tests\Browser\Support\CompteurDeRequetes`, qui écoute chaque requête de la page (`page.on('request')`) entre deux
marques.

### `tests/Browser/Socle/HarnaisDuNavigateurTest` · `test_le_compteur_de_requetes_compte_juste`

- **Lot** : L06.
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `ecrans.md` · Un geste d'écran qui ne change que l'affichage
  - `CLAUDE.md` · 8. Écrans et gestes : pas de maquette,
- **Données de départ** : une page d'essai du panneau d'un établissement (`tests/Fixtures/PagesEssai/PageDuCompteur`) avec
  un bouton « Déplier » (Alpine, sans serveur) et un bouton « Enregistrer » (action Livewire) ; P de A connecté sur A1.
- **Geste** : marque, clic sur « Déplier », marque ; marque, clic sur « Enregistrer », marque.
- **Résultat attendu** : zéro requête pour « Déplier », une requête (`/livewire/update`) pour « Enregistrer » ; le
  compteur compte aussi les images, polices et feuilles chargées après coup.
- **Variantes d'isolation** : sans objet.

### `tests/Browser/Socle/GestesDAffichageTest` · `test_chaque_geste_d_affichage_fait_zero_requete`

- **Lot** : L06 ; chaque lot qui écrit un geste d'affichage l'ajoute à `tests/Browser/Support/GestesDAffichage.php`
  (page, compte, sélecteur, effet attendu à l'écran), en premier les tableaux de bord et les éditions.
- **Groupe** : aucun.
- **Règles protégées** :
  - `ecrans.md` · Un geste d'écran qui ne change que l'affichage
  - `CLAUDE.md` · 8. Écrans et gestes : pas de maquette,
- **Données de départ** : `JeuDIsolation` ; la liste `GestesDAffichage::LISTE`.
- **Geste** : pour chaque geste, ouvrir sa page avec son compte, attendre la fin du chargement, marque, faire le geste,
  attendre son effet à l'écran, marque.
- **Résultat attendu** : l'effet attendu est à l'écran (mois choisi, ligne dépliée, chiffres montrés) et le compteur
  dit zéro requête ; un geste qui appelle le serveur n'est pas dans la liste et change des données retenues.
- **Variantes d'isolation** : la page du geste ouverte par un compte de A1 ne montre, après le geste, que des données
  de A1 (aucune donnée de A2 ni de B déjà dans la page).

### `tests/Browser/Socle/ModesClairEtSombreTest` · `test_chaque_page_lisible_en_clair_et_en_sombre`

- **Lot** : L06 ; chaque écran nouveau est trouvé par la liste des routes, et chaque fenêtre, menu, carte et pastille par
  la liste `tests/Browser/Support/ElementsOuverts.php` que son lot complète.
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `ecrans.md` · Chaque écran, chaque fenêtre, chaque menu déroulant ouvert,
  - `ecrans.md` · Le gris des écrans est le gris «
  - `CLAUDE.md` · Une erreur métier s'affiche partout en alerte claire,
- **Données de départ** : `JeuDIsolation` ; chaque page de chaque panneau et les pages publiques.
- **Geste** : ouvrir chaque page en mode clair, puis en mode sombre (`prefers-color-scheme` et le choix de Filament),
  ouvrir chaque élément listé, puis mesurer chaque texte visible et chaque bordure utile contre son fond réel.
- **Résultat attendu** : aucun texte de la couleur de son fond ; contraste au moins 4,5:1 pour le texte, 3:1 pour les
  grands textes et les bordures utiles, dans les deux modes ; l'échec nomme la page, le mode, l'élément et le
  contraste mesuré, avec une capture en artefact.
- **Variantes d'isolation** : sans objet : la mesure ne dépend pas de la portée.

### `tests/Unit/Ecrans/CouleursLisiblesTest` · `test_chaque_couleur_passe_le_contraste_aa`

- **Lot** : L06.
- **Groupe** : aucun.
- **Règles protégées** :
  - `ecrans.md` · Le gris des écrans est le gris «
  - `ecrans.md` · Chaque écran, chaque fenêtre, chaque menu déroulant ouvert,
- **Données de départ** : `App\Filament\CouleursLisibles` (palette des panneaux : gris « Gray » de la maquette, couleurs
  primaire, succès, alerte, danger) ; les valeurs de la maquette copiées dans le test.
- **Geste** : calculer le contraste de chaque couple texte-fond déclaré, en clair et en sombre.
- **Résultat attendu** : le gris est celui de la maquette, nuance pour nuance ; chaque couple passe 4,5:1 (texte) ou
  3:1 (grand texte, bordure).
- **Variantes d'isolation** : sans objet.

### `tests/Unit/Ecrans/ClassesDeStyleTest` · `test_aucune_classe_absente_des_feuilles`

- **Lot** : L06.
- **Groupe** : aucun.
- **Règles protégées** :
  - `ecrans.md` · Aucun écran n'utilise une classe de style absente
- **Données de départ** : les vues de `resources/views`, les classes de `app/Filament` ; la feuille de Filament publiée
  et les feuilles de `public/css/app`.
- **Geste** : relever chaque classe écrite dans une vue ou passée à `->extraAttributes()`, `->class()` ou
  `->extraInputAttributes()`.
- **Résultat attendu** : chaque classe existe dans l'une des feuilles ; aucun `package.json` ne construit de feuille
  (aucun outil Node hors de Playwright) ; l'échec nomme la vue et la classe.
- **Variantes d'isolation** : sans objet.

### `tests/Browser/Socle/QuantitesEntieresTest` · `test_quantites_entieres_et_durees_en_heures_et_minutes`

- **Lot** : L17 (première saisie d'une quantité) ; L19, L24, L30 à L33 et L86 ajoutent leurs champs à la liste
  `tests/Browser/Support/ChampsDeQuantite.php`.
- **Groupe** : aucun.
- **Règles protégées** :
  - `ecrans.md` · Les quantités de produits s'affichent et se saisissent
  - `CLAUDE.md` · Une erreur métier s'affiche partout en alerte claire,
- **Données de départ** : `JeuDIsolation` ; une facture d'achat de A1 de 2 articles ; la liste des champs.
- **Geste** : lire chaque quantité affichée ; saisir « 2 », « 2,5 », « 2.000 » dans chaque champ de quantité ; saisir
  « 7 h 30 » puis « 7,5 » dans chaque champ de durée.
- **Résultat attendu** : chaque quantité s'affiche « 2 », jamais « 2.000 » ; « 2 » est accepté ; « 2,5 » et « 2.000 »
  sont refusés en alerte française (clé de validation `validation.integer`) ; « 7 h 30 » est accepté et se relit
  « 7 h 30 » ; « 7,5 » est refusé.
- **Variantes d'isolation** : sans objet.

### `tests/Browser/Socle/AutresSitesTest` · `test_aucune_page_ne_demande_un_autre_site`

- **Lot** : L06 ; chaque page nouvelle est trouvée par la liste des routes.
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `ecrans.md` · Aucune page ne charge rien d'un autre site
- **Données de départ** : `JeuDIsolation` ; chaque page de chaque panneau et les pages publiques ; l'origine de
  l'application de test.
- **Geste** : ouvrir chaque page et la laisser se charger entièrement, compteur ouvert.
- **Résultat attendu** : aucune requête vers une autre origine (police Inter servie par PILIQI, aucune feuille, aucun
  script, aucune image, aucun appel d'un autre site) ; l'échec nomme la page et l'adresse demandée.
- **Variantes d'isolation** : sans objet.

### `tests/Feature/Socle/PolitiqueDeContenuTest` · `test_en_tetes_de_chaque_page`

- **Lot** : L06 ; L87 vérifie les mêmes en-têtes sous la configuration de production.
- **Groupe** : aucun.
- **Règles protégées** :
  - `ecrans.md` · Aucune page ne charge rien d'un autre site
  - `ecrans.md` · Aucun formulaire ne part vers un autre site,
- **Données de départ** : `JeuDIsolation` ; chaque route `GET` des panneaux et des pages publiques.
- **Geste** : lire les en-têtes de chaque réponse.
- **Résultat attendu** : `Content-Security-Policy` avec `default-src 'self'`, `form-action 'self'` sans autre site,
  `frame-ancestors 'none'`, `object-src 'none'`, `base-uri 'self'` ; `X-Content-Type-Options: nosniff` ;
  `Referrer-Policy: same-origin` ; aucune page n'élargit `form-action`.
- **Variantes d'isolation** : sans objet.

### `tests/Unit/Ecrans/FormulairesTest` · `test_aucun_formulaire_vers_un_autre_site`

- **Lot** : L06.
- **Groupe** : aucun.
- **Règles protégées** :
  - `ecrans.md` · Aucun formulaire ne part vers un autre site,
- **Données de départ** : les vues de `resources/views` et les composants de `app/Filament`.
- **Geste** : relever chaque attribut `action` et `formaction`, chaque `redirect()->away()` et chaque `->url(…)` d'un
  bouton.
- **Résultat attendu** : aucun ne vise une autre origine ; la liste des sites permis est vide (`ecrans.md` : aucun
  aujourd'hui) et un site ajouté doit y être inscrit avec le service extérieur accepté qu'il sert.
- **Variantes d'isolation** : sans objet.

## Exports

### `tests/Unit/Exports/FormulesNeutraliseesTest` · `test_texte_qui_commence_comme_une_formule_prend_une_apostrophe`

- **Lot** : L28.
- **Groupe** : aucun.
- **Règles protégées** :
  - `emails-audit-fichiers.md` · Tout CSV et tout tableur fait précéder d'une
- **Données de départ** : les cellules `=SOMME(A1:A9)`, `+33612345678`, `-12`, `@A1`, une tabulation suivie de `=1`,
  un retour chariot suivi de `=1`, `Dupont`, et le nombre entier `-12` (montant, pas texte).
- **Geste** : l'outil commun d'export (`App\Domain\Fichiers\Export`) écrit chaque cellule en CSV, puis en XLSX.
- **Résultat attendu** : `'=SOMME(A1:A9)`, `'+33612345678`, `'-12`, `'@A1` et les deux cellules à caractère de
  contrôle précédées d'une apostrophe ; `Dupont` inchangé ; le montant `-12` reste un nombre ; relu par le lecteur de
  tableur du test, aucune cellule n'est une formule.
- **Variantes d'isolation** : sans objet.

### `tests/Unit/Exports/FormulesNeutraliseesTest` · `test_chaque_export_passe_par_le_meme_outil`

- **Lot** : L28 ; chaque export nouveau est trouvé par la lecture du code.
- **Groupe** : aucun.
- **Règles protégées** :
  - `emails-audit-fichiers.md` · Exports : les éditions et les listes s'exportent
  - `emails-audit-fichiers.md` · Tout CSV et tout tableur fait précéder d'une
- **Données de départ** : le code de `app/`.
- **Geste** : relever chaque écriture d'un CSV ou d'un tableur (`fputcsv`, écrivains de tableur, réponses
  `text/csv` ou `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`).
- **Résultat attendu** : toutes passent par `App\Domain\Fichiers\Export` ; aucune autre écriture de CSV ou de tableur.
- **Variantes d'isolation** : sans objet ; l'isolation de chaque export est testée dans son module.

## Conservation et effacements

### `tests/Unit/Rgpd/EffacementsTest` · `test_chaque_effacement_est_dans_la_liste_fermee`

- **Lot** : L05 ; chaque lot qui écrit un effacement de la liste l'ajoute à `App\Domain\Rgpd\Effacements::LISTE` (L07
  traces techniques, L08 jetons, L09 inscriptions non confirmées, pièces et vérifications, L28 téléchargements, L42
  identité du vendeur du livre de police, L48 invitations, L70 et L80 départ d'une société ou d'un cabinet).
- **Groupe** : aucun.
- **Règles protégées** :
  - `caisse-et-clotures.md` · Conservation et effacements :
  - `caisse-et-clotures.md` · Les documents, registres, journaux des événements et le
  - `caisse-et-clotures.md` · Seules s'effacent, à leur échéance :
  - `cahier/2` · RG-BD-07
- **Données de départ** : `Effacements::LISTE` (table, condition, échéance) ; la liste de la règle, écrite dans le
  test avec le lot de chacune ; `tests/Fixtures/lots-faits.json` ; le code de `app/` et les migrations.
- **Geste** : relever chaque `delete()`, `forceDelete()`, `DELETE FROM`, `TRUNCATE` et chaque garde de suppression en
  base.
- **Résultat attendu** : chaque suppression du code est un effacement de `LISTE` ou la suppression d'un brouillon
  (RG-BD-07) ; chaque effacement de la règle dont le lot est fait est dans `LISTE` avec l'échéance de la règle (1 an,
  30 jours, 7 jours, 48 heures, 5 ans, le lendemain du dixième anniversaire de la clôture de l'exercice) ; aucune table
  de documents, de registres ou de journaux n'a d'autre suppression.
- **Variantes d'isolation** : chaque effacement planifié filtre par établissement ou par société (testé dans son module).

### `tests/Feature/Rgpd/AucunePurgeTest` · `test_aucune_tache_ne_supprime_un_document_un_registre_ou_un_journal`

- **Lot** : L05.
- **Groupe** : aucun.
- **Règles protégées** :
  - `caisse-et-clotures.md` · Les documents, registres, journaux des événements et le
  - `CLAUDE.md` · Le calendrier d'un établissement est celui de son
- **Données de départ** : `JeuDIsolation` avec une ligne dans chaque table de documents, registres et journaux des lots
  faits, datée de dix ans et un jour avant l'horloge figée ; les traces techniques d'un an et un jour.
- **Geste** : lancer chaque tâche planifiée de `routes/console.php`, puis `model:prune`.
- **Résultat attendu** : chaque document, registre et journal est encore là ; seules les lignes de `Effacements::LISTE`
  arrivées à échéance ont disparu (les traces techniques d'un an et un jour).
- **Variantes d'isolation** : l'effacement d'une échéance dans A n'efface rien dans B, dont les lignes ne sont pas à
  échéance.

## Production et protections

### `tests/Feature/Protections/AjoutSeulTest` · `test_ecritures_refusees_sous_le_compte_de_l_application`

- **Lot** : L87 ; la liste des tables en ajout seul est celle de `ReglesDIsolation::DECLENCHEURS`, que chaque lot
  complète.
- **Groupe** : protections.
- **Règles protégées** :
  - `caisse-et-clotures.md` · Les documents, registres, journaux des événements et le
  - `cahier/2` · RG-BD-07
- **Données de départ** : base migrée par le rôle propriétaire ; la connexion du test sous le rôle de l'application
  (`piliqi_app`), sans droit sur le schéma ; une ligne dans chaque table en ajout seul.
- **Geste** : sous le rôle de l'application, `UPDATE`, `DELETE` et `TRUNCATE` sur chaque table en ajout seul ;
  `ALTER TABLE … DISABLE TRIGGER` et `DROP TRIGGER` sur chacune.
- **Résultat attendu** : chaque écriture est refusée par PostgreSQL (garde ou droit manquant) ; les déclencheurs
  restent actifs ; les lignes sont inchangées.
- **Variantes d'isolation** : sans objet : le refus vaut pour toutes les lignes.

### `tests/Feature/Protections/DiagnosticDeProductionTest` · `test_configuration_dangereuse_refusee`

- **Lot** : L87.
- **Groupe** : protections.
- **Règles protégées** :
  - `outillage.md` · Avant la mise en production : hébergement en
  - `outillage.md` · Horloge des serveurs : chaque serveur qui écrit
- **Données de départ** : la configuration de production, puis une variante par défaut : `APP_DEBUG=true`, témoin de
  session sans `Secure`, adresse en `http`, TLS de la base en dessous de 1.2, chiffrement autre qu'AES-256, fuseau de
  la base autre qu'UTC, horloge du serveur non synchronisée par NTP (le service qui lit l'état NTP remplacé dans le test par
  un double qui répond « non synchronisée »).
- **Geste** : `php artisan caisse:diagnostiquer` sur chacune.
- **Résultat attendu** : la configuration de production passe (code de sortie 0) ; chaque variante échoue (code non
  nul) avec un message français qui nomme le réglage fautif.
- **Variantes d'isolation** : sans objet.

### `tests/Feature/Protections/DiagnosticDeProductionTest` · `test_qpdf_et_clamav_absents_se_disent_d_entree`

- **Lot** : L26 (première version de `caisse:diagnostiquer`) ; L87 y ajoute ClamAV, exigé en production.
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · Programmes du système : qpdf, qui lit les
- **Données de départ** : `QPDF_BINAIRE` qui désigne un fichier absent ; puis, sous la configuration de production
  (L87), un service ClamAV injoignable.
- **Geste** : `php artisan caisse:diagnostiquer`.
- **Résultat attendu** : le diagnostic échoue (code non nul) dès sa première ligne, avec un message français qui dit
  que qpdf est introuvable et qu'il faut écrire son chemin dans `QPDF_BINAIRE` ; en production, il échoue de même en
  nommant ClamAV ; avec qpdf présent (et ClamAV joignable en production), cette ligne du diagnostic passe.
- **Variantes d'isolation** : sans objet.

### `tests/Feature/Protections/RestaurationTest` · `test_restauration_d_essai_puis_caisse_verifier`

- **Lot** : L87.
- **Groupe** : protections.
- **Règles protégées** :
  - `outillage.md` · Avant la mise en production : hébergement en
  - `caisse-et-clotures.md` · Les documents, registres, journaux des événements et le
- **Données de départ** : `JeuDIsolation` avec une journée de ventes et sa clôture dans A1 ; une sauvegarde prise par
  la commande de sauvegarde de production.
- **Geste** : restaurer la sauvegarde dans une base vide, puis `php artisan caisse:verifier` et
  `php artisan app:verifier-isolation` sur la base restaurée.
- **Résultat attendu** : les deux commandes passent ; chaque chaîne de signatures et chaque journal se vérifie ; les
  totaux de la clôture sont identiques.
- **Variantes d'isolation** : la restauration garde A et B séparées : `app:verifier-isolation` ne trouve aucun défaut.
