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
- **Tests existants repris** :
  - `tests/Feature/Calendrier/FuseauParDefautDeLaBaseTest.php` · `test_sans_le_droit_de_changer_les_reglages_de_la_base_la_migration_echoue_en_disant_quoi_faire`
  - `tests/Feature/Calendrier/FuseauParDefautDeLaBaseTest.php` · `test_sans_reglage_de_la_base_le_diagnostic_nomme_le_fuseau_du_serveur_et_la_commande_qui_le_corrige`
  - `tests/Feature/Calendrier/FuseauParDefautDeLaBaseTest.php` · `test_un_reglage_du_role_dans_la_base_est_nomme_avec_la_commande_qui_le_retire`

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
- **Tests existants repris** :
  - `tests/Feature/Calendrier/FuseauParDefautDeLaBaseTest.php` · `test_les_migrations_fixent_a_utc_le_fuseau_par_defaut_de_la_base`
  - `tests/Feature/Calendrier/FuseauParDefautDeLaBaseTest.php` · `test_une_base_deja_a_utc_laisse_passer_la_migration_d_un_role_sans_le_droit_de_changer_ses_reglages`
  - `tests/Feature/Calendrier/FuseauParDefautDeLaBaseTest.php` · `test_un_reglage_de_la_base_qui_n_est_pas_utc_est_nomme_avec_la_commande_qui_le_corrige`
  - `tests/Feature/Calendrier/FuseauParDefautDeLaBaseTest.php` · `test_des_options_de_connexion_qui_remplacent_l_utc_de_la_base_sont_nommees`
  - `tests/Feature/Calendrier/HorodatageEnUtcTest.php` · `test_la_session_postgresql_est_en_utc`
  - `tests/Feature/Calendrier/HorodatageEnUtcTest.php` · `test_les_colonnes_d_horodatage_ont_leur_cast_et_aucune_valeur_par_defaut`
  - `tests/Feature/Calendrier/HorodatageEnUtcTest.php` · `test_les_colonnes_et_les_fiches_affichent_les_instants_a_l_heure_de_paris`
  - `tests/Feature/Calendrier/HorodatageEnUtcTest.php` · `test_le_panneau_d_un_magasin_d_outre_mer_affiche_ses_instants_a_son_heure`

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
- **Tests existants repris** :
  - `tests/Feature/Calendrier/HorodatageEnUtcTest.php` · `test_l_application_refuse_un_fuseau_autre_que_utc`
  - `tests/Feature/Providers/AppServiceProviderTest.php` · `test_le_message_d_une_regle_de_date_ecrit_la_date_en_francais`

### `tests/Unit/Qualite/DepotTest` · `test_licence_php_et_extensions_de_composer_json`

- **Lot** : L01.
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · Licence propriétaire.
  - `outillage.md` · Extensions PHP gd, openssl, pdo_pgsql, sodium (signatures Ed25519
  - `outillage.md` · PHP 8.5 et PostgreSQL 18 en production, en
- **Données de départ** : `composer.json` et `composer.lock` du dépôt.
- **Geste** : lire les deux fichiers.
- **Résultat attendu** : `license` vaut `proprietary` ; `require.php` n'accepte que 8.5 (`~8.5.0`) ; `require` déclare
  `ext-gd`, `ext-openssl`, `ext-pdo_pgsql`, `ext-sodium` et `ext-zip` (`cahier/5`, 2.2 : `sodium` signe le registre
  de la caisse) ; `config.platform.php` vaut une version 8.5 ; aucun paquet de `composer.lock` n'exige une autre
  extension que celles déclarées ou celles du cœur de PHP (liste écrite dans le test).
- **Variantes d'isolation** : sans objet.
- **Tests existants repris** :
  - `tests/Feature/OutillageTest.php` · `test_composer_declare_la_licence_proprietaire_et_les_extensions_php`
  - `tests/Feature/OutillageTest.php` · `test_piliqi_ne_vise_que_php_8_5_et_postgresql_18_dans_composer_et_dans_la_ci`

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
- **Tests existants repris** :
  - `tests/Feature/OutillageTest.php` · `test_les_consignes_des_agents_ne_renvoient_a_aucun_outil_absent`
  - `tests/Feature/OutillageTest.php` · `test_package_json_ne_declare_que_playwright_pour_les_tests_en_navigateur`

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
- **Tests existants repris** :
  - `tests/Feature/OutillageTest.php` · `test_postgresql_est_le_seul_moteur_de_la_base`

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

### `tests/Feature/Calendrier/FuseauParDefautDeLaBaseTest` · `test_un_reglage_du_role_est_nomme_avec_la_commande_qui_le_retire`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · Instants et jours :
  - `outillage.md` · les instants (horodatages) s'enregistrent, se comparent et se
  - `CLAUDE.md` · Les instants s'enregistrent, se comparent et se calculent
- **Données de départ** : Une connexion simulée (le changer pour de bon toucherait les bases des autres processus de
  tests parallèles) : la base courante, son propriétaire, et un réglage du fuseau propre au rôle dans cette base
  (`alter role … in database … set timezone`), autre que UTC.
- **Geste** : `FuseauParDefautDeLaBase::exigerUtc($connexion)`.
- **Résultat attendu** :
  - Refus : `RuntimeException` ; le message nomme le réglage du rôle qui l'emporte sur le fuseau de la base, et donne
    la commande qui le retire (`alter role … in database … reset timezone`).
  - Rien n'est changé dans la base.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; seul le fuseau par
    défaut de la base, commun à toutes les sociétés, est lu.
- **Tests existants repris** :
  - `tests/Feature/Calendrier/FuseauParDefautDeLaBaseTest.php` · `test_un_reglage_du_role_est_nomme_avec_la_commande_qui_le_retire`

### `tests/Feature/OutillageTest` · `test_les_pages_d_un_pdf_se_lisent_quand_un_flux_compresse_finit_par_un_retour_chariot`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · Tests : PHPUnit pour les tests Feature et
  - `CLAUDE.md` · 3. Tests : Claude ne lance aucun test
- **Données de départ** : Un PDF d'une page A4 écrit par dompdf, dont le flux compressé finit par un retour chariot
  (octet 0x0D) juste avant le saut de ligne et « endstream », avec sa longueur exacte (`/Length`).
- **Geste** : lire les pages du PDF avec l'aide des tests.
- **Résultat attendu** :
  - La page a le format `0.000 0.000 595.280 841.890` (A4) et son texte est lu en entier : la lecture suit `/Length`,
    jamais le mot « endstream », et ne perd pas le dernier octet du flux.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; le test lit un PDF
    d'essai.
- **Tests existants repris** :
  - `tests/Feature/OutillageTest.php` · `test_les_pages_d_un_pdf_se_lisent_quand_un_flux_compresse_finit_par_un_retour_chariot`

### `tests/Feature/OutillageTest` · `test_faker_est_seme_par_test_et_redonne_les_memes_valeurs_a_chaque_execution`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · Tests sans hasard ni heure réelle :
  - `outillage.md` · aucun test ne dépend du hasard ni de
- **Données de départ** : La graine de Faker tirée, au début du test, du nom de sa classe, de sa méthode et de son jeu
  de données (`TestCase::setUp()`).
- **Geste** : tirer des valeurs par `fake()` et par une fabrique, puis ressemer Faker de la même graine et les tirer
  de nouveau.
- **Résultat attendu** :
  - Les valeurs tirées la seconde fois sont exactement celles du test : un test tire les mêmes valeurs à chaque
    exécution, quel que soit l'ordre des tests.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; les valeurs tirées ne
    sont écrites nulle part.
- **Tests existants repris** :
  - `tests/Feature/OutillageTest.php` · `test_faker_est_seme_par_test_et_redonne_les_memes_valeurs_a_chaque_execution`

### `tests/Feature/OutillageTest` · `test_str_random_est_seme_par_test_et_redonne_les_memes_chaines_a_chaque_execution`

- **Lot** : L01 (repris du code existant, renommé).
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · Tests sans hasard ni heure réelle :
  - `outillage.md` · aucun test ne dépend du hasard ni de
- **Données de départ** : La même graine que Faker, posée au début du test sur `Str::random()` (`TestCase::setUp()`).
- **Geste** : tirer des chaînes par `Str::random()` (dont l'identifiant d'un composant de page, qui revient partout
  dans son HTML), puis ressemer et les tirer de nouveau.
- **Résultat attendu** :
  - Les chaînes sont exactement celles du test : une assertion qui vérifie l'absence d'un mot court dans le HTML d'une
    page ne dépend jamais du hasard.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; les chaînes tirées ne
    sont écrites nulle part.
- **Tests existants repris** :
  - `tests/Feature/OutillageTest.php` · `test_str_random_est_seme_par_test_et_redonne_les_memes_chaines_a_chaque_execution`

### `tests/Feature/OutillageTest` · `test_aucune_route_d_un_paquet_retire_n_est_exposee`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · Outillage : aucun paquet inutilisé.
  - `outillage.md` · Aucun outil Node (Vite, Tailwind) tant qu'aucun thème
- **Données de départ** : L'application sans Filament Shield ni Sanctum, retirés.
- **Geste** : `GET /sanctum/csrf-cookie`.
- **Résultat attendu** :
  - La réponse est 404 : aucune route d'un paquet retiré n'est exposée.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; la route n'existe pour
    personne.
- **Tests existants repris** :
  - `tests/Feature/OutillageTest.php` · `test_aucune_route_d_un_paquet_retire_n_est_exposee`

### `tests/Feature/OutillageTest` · `test_aucune_commande_d_un_paquet_retire_n_est_proposee`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · Outillage : aucun paquet inutilisé.
  - `outillage.md` · Aucun outil Node (Vite, Tailwind) tant qu'aucun thème
- **Données de départ** : La liste des commandes d'Artisan.
- **Geste** : relever les commandes qui commencent par `shield:` ou `sanctum:`.
- **Résultat attendu** :
  - Aucune : `[]`.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; le test lit la liste
    des commandes.
- **Tests existants repris** :
  - `tests/Feature/OutillageTest.php` · `test_aucune_commande_d_un_paquet_retire_n_est_proposee`

### `tests/Feature/OutillageTest` · `test_une_ancienne_base_sqlite_ne_s_ouvre_ni_pour_les_migrations_ni_pour_le_diagnostic_ni_pour_l_application`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · PHP 8.5 et PostgreSQL 18 en production, en
- **Données de départ** : Le poste d'une installation d'avant PostgreSQL : `DB_CONNECTION=sqlite`, une base SQLite
  déjà migrée (`database.sqlite`, contenu témoin « SQLite format 3\0 base migrée avant PostgreSQL ») et le chemin
  d'une base absente.
- **Geste** : lancer, en vrais processus artisan, `migrate --force` sur la base migrée, puis sur la base absente, et
  `caisse:diagnostiquer` ; dans l'application, lancer une recherche sur une connexion SQLite
  (`RechercheSansAccents::appliquer(Societe::query(), 'creme', ['raison_sociale'])`).
- **Résultat attendu** :
  - Chaque migration s'arrête avec le code 1 et le refus du moteur (`refusDuMoteur('sqlite', 'sqlite')`) ; le
    diagnostic s'arrête de même ; la recherche lève `RuntimeException` avec le refus du moteur de sa connexion.
  - La base migrée garde exactement son contenu témoin, et la base absente n'est pas créée.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; aucune base de PILIQI
    ne s'ouvre.
- **Tests existants repris** :
  - `tests/Feature/OutillageTest.php` · `test_une_ancienne_base_sqlite_ne_s_ouvre_ni_pour_les_migrations_ni_pour_le_diagnostic_ni_pour_l_application`

### `tests/Feature/OutillageTest` · `test_la_base_trie_les_textes_dans_l_ordre_binaire`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · Collation : la base PostgreSQL est en UTF8
  - `outillage.md` · PHP 8.5 et PostgreSQL 18 en production, en
- **Données de départ** : La base PostgreSQL en collation déterministe C.UTF-8 ; une table temporaire de textes :
  `facture_achat.view`, `Éco`, `FAC-1`, `facture.view`, `eco`.
- **Geste** : les lire triés par `order by`.
- **Résultat attendu** :
  - L'ordre est binaire : `['FAC-1', 'eco', 'facture.view', 'facture_achat.view', 'Éco']` (majuscules d'abord, « . »
    avant « _ », lettres accentuées après « z ») ; un contenu signé trié en SQL garde toujours le même ordre.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; la collation est celle
    de toute la base.
- **Tests existants repris** :
  - `tests/Feature/OutillageTest.php` · `test_la_base_trie_les_textes_dans_l_ordre_binaire`

### `tests/Feature/OutillageTest` · `test_aucun_skill_d_un_paquet_absent_n_est_propose_aux_agents`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · Outillage : aucun paquet inutilisé.
  - `outillage.md` · Aucun outil Node (Vite, Tailwind) tant qu'aucun thème
- **Données de départ** : Les skills suivis par Boost (`boost.json`) et ceux que lisent les agents (`.claude/skills`)
  ; ceux que Boost propose d'après les paquets installés.
- **Geste** : comparer les deux listes.
- **Résultat attendu** :
  - Aucun skill proposé aux agents n'est hors de ceux des paquets installés (`[]`) : un skill resté après le retrait
    de son paquet (Fortify, Tailwind) enverrait l'agent vers un outil absent.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; le test lit des
    fichiers du dépôt.
- **Tests existants repris** :
  - `tests/Feature/OutillageTest.php` · `test_aucun_skill_d_un_paquet_absent_n_est_propose_aux_agents`

### `tests/Feature/OutillageTest` · `test_aucun_commentaire_des_tests_n_avale_une_fonction`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 1. Jamais de raccourci : pas de `// ...`,
  - `CLAUDE.md` · 3. Tests : Claude ne lance aucun test
- **Données de départ** : Les fichiers PHP de `tests/`.
- **Geste** : chercher chaque fonction prise entre un docbloc resté ouvert et la fermeture du suivant.
- **Résultat attendu** :
  - Aucune : `[]`. Une méthode avalée par un commentaire ne tournerait plus sans que la suite le signale.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; le test lit le code des
    tests.
- **Tests existants repris** :
  - `tests/Feature/OutillageTest.php` · `test_aucun_commentaire_des_tests_n_avale_une_fonction`

### `tests/Feature/OutillageTest` · `test_aucun_commentaire_du_code_ne_laisse_un_raccourci`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 1. Jamais de raccourci : pas de `// ...`,
- **Données de départ** : Le code, les migrations, les routes, la configuration, les tests et les vues ; des témoins :
  `// TODO : finir le calcul`, un docbloc fait d'une ligne de points de suspension, la phrase qui dit que le reste ne
  change pas.
- **Geste** : passer chaque témoin, puis chaque commentaire du dépôt, à la reconnaissance des raccourcis.
- **Résultat attendu** :
  - Chaque témoin est reconnu comme un raccourci.
  - Aucun commentaire du dépôt n'en est un : `[]`, l'échec nomme le fichier et la ligne.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; le test lit le code.
- **Tests existants repris** :
  - `tests/Feature/OutillageTest.php` · `test_aucun_commentaire_du_code_ne_laisse_un_raccourci`

### `tests/Feature/OutillageTest` · `test_aucun_texte_du_code_ne_garde_une_formule_retiree_meme_coupee_en_fin_de_ligne`

- **Lot** : L01 (repris du code existant, renommé).
- **Groupe** : aucun.
- **Règles protégées** :
  - `societe-et-etablissements.md` · PILIQI parle d'établissements, jamais de magasins, partout :
  - `CLAUDE.md` · Vocabulaire (décision du 07/12/2026) : PILIQI parle d'établissements,
  - `CLAUDE.md` · 1. Jamais de raccourci : pas de `// ...`,
- **Données de départ** : Les dossiers `app`, `database` et `resources` ; les formules retirées : « Super Admin », «
  un seul établissement », « écran de sélection », « seul le propriétaire coche », « établissement réel », «
  établissements réels » (A1 ; « magasin principal » ne se traduit pas : l'établissement principal existe dans la
  maquette, module 1) ; des témoins coupés en fin de ligne par un commentaire.
- **Geste** : remettre chaque texte en une ligne, puis y chercher chaque formule.
- **Résultat attendu** :
  - Les témoins coupés se retrouvent : « un seul établissement », « seul le propriétaire coche », « établissements
    réels ».
  - Aucun texte de ces dossiers ne garde une formule retirée : `[]`.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; le test lit le code.
- **Tests existants repris** :
  - `tests/Feature/OutillageTest.php` · `test_aucun_texte_du_code_ne_garde_une_formule_retiree_meme_coupee_en_fin_de_ligne`

### `tests/Feature/OutillageTest` · `test_le_controle_des_versions_de_la_ci_reconnait_chaque_ecart`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · PHP 8.5 et PostgreSQL 18 en production, en
  - `outillage.md` · La CI tourne une seule fois par envoi
- **Données de départ** : Des tâches de CI d'essai : en PHP 8.5 et `postgres:18`, installés en clair ou par la
  matrice, en service ou en conteneur ; une autre version de PHP ; une autre image de PostgreSQL ; une tâche qui lance
  PHP ou Composer sans l'installer ; une tâche qui ne lance ni l'un ni l'autre.
- **Geste** : `ecartsDeVersionDeLaCI()` sur chacune.
- **Résultat attendu** :
  - Aucun écart pour une tâche en PHP 8.5 et `postgres:18`, ni pour une tâche sans PHP ; chaque autre cas est reconnu,
    avec son écart nommé.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; le test lit des tâches
    d'essai.
- **Tests existants repris** :
  - `tests/Feature/OutillageTest.php` · `test_le_controle_des_versions_de_la_ci_reconnait_chaque_ecart`

### `tests/Feature/OutillageTest` · `test_aucun_texte_n_attend_l_avis_d_un_professionnel`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `organisation-du-travail.md` · Aucun code, écran, mention ni règle n'attend l'avis
- **Données de départ** : Les fichiers PHP et Markdown de `app`, `database` et `resources`, et `CLAUDE.md` ; le motif
  des formules d'attente (« confirmation de l'expert-comptable », « faire confirmer », « validée par
  l'expert-comptable », « en attente de … ») ; des témoins : « en attente de la confirmation de l'expert-comptable »,
  « à faire confirmer par l'expert-comptable », « une durée validée par l'expert-comptable », et les autres de la
  liste.
- **Geste** : chercher chaque motif dans le dépôt, et vérifier que chaque témoin le déclenche.
- **Résultat attendu** :
  - Aucun texte trouvé : `[]` ; chaque témoin correspond au motif. Chaque point légal a sa décision, appliquée sans
    attendre.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; le test lit le dépôt.
- **Tests existants repris** :
  - `tests/Feature/OutillageTest.php` · `test_aucun_texte_n_attend_l_avis_d_un_professionnel`

### `tests/Feature/Tenancy/ReglageTest` · `test_un_reglage_du_type_attendu_est_rendu_tel_quel`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
- **Données de départ** : La configuration `piliqi.essai` : `texte` = '0', `vide` = null, `entier` = 0, `tableau` =
  ['a' => 1] ; puis `texte` = '30', `entier` = 30, `booleen` = false.
- **Geste** : lire chaque réglage par `Reglage::texte()`, `texteOuNul()`, `entier()`, `tableau()` et `booleen()`.
- **Résultat attendu** :
  - Chaque réglage du type attendu est rendu tel que son fichier l'écrit : « 0 » (même pour `texteOuNul`), null pour
    `vide`, 0, `['a' => 1]`, « 30 », 30, false.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; un réglage de
    l'application est commun à toutes les sociétés.
- **Tests existants repris** :
  - `tests/Feature/Tenancy/ReglageTest.php` · `test_un_reglage_du_type_attendu_est_rendu_tel_quel`

### `tests/Feature/Tenancy/ReglageTest` · `test_un_reglage_absent_ou_d_un_autre_type_est_refuse`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
- **Données de départ** : La même configuration ; les cas du fournisseur de données : texte absent, texte qui est un
  entier, texte facultatif qui est un booléen, entier écrit en texte, entier absent, tableau qui est un texte.
- **Geste** : lire chaque réglage par sa lecture.
- **Résultat attendu** :
  - Refus : `UnexpectedValueException`, avec le message qui nomme le réglage et le type trouvé
    (`sprintf(Reglage::REFUS_TEXTE, 'piliqi.essai.absent', 'null')`, `REFUS_ENTIER`, `REFUS_TABLEAU`, …).
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; un réglage de
    l'application est commun à toutes les sociétés.
- **Tests existants repris** :
  - `tests/Feature/Tenancy/ReglageTest.php` · `test_un_reglage_absent_ou_d_un_autre_type_est_refuse`

## Qualité du code

### `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`

- **Lot** : L01.
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
  - `developpement.md` · Types : un type se donne par le
- **Données de départ** : fichiers d'essai dans `tests/Qualite/Temoins/` : un `@var` devant une variable locale, un
  `@phpstan-var` en ligne, un `@psalm-var` en ligne, un `@phpstan-ignore-next-line`, un `phpstan.neon` avec
  `ignoreErrors`, et un fichier conforme (`@var` devant une propriété et devant une constante, `@param`, `@return`).
- **Geste** : `php tests/Qualite/qualite.php seuils` lancé par `Process` sur chaque témoin.
- **Résultat attendu** : chaque témoin fautif fait sortir la commande avec le code 1 et le message « type donné en
  ligne par un commentaire » (ou « silence de PHPStan ») suivi du fichier et de la ligne ; le fichier conforme sort
  avec 0.
- **Variantes d'isolation** : sans objet.
- **Tests existants repris** :
  - `tests/Feature/Qualite/OutilDeQualiteTest.php` · `test_la_ci_donne_a_infection_les_chemins_des_fichiers_sensibles_changes`
  - `tests/Feature/Qualite/OutilDeQualiteTest.php` · `test_sans_commande_ou_avec_une_commande_inconnue_l_outil_ecrit_l_usage_et_sort_avec_le_code_2`
  - `tests/Feature/Qualite/OutilDeQualiteTest.php` · `test_une_exclusion_un_stub_ou_une_regle_desactivee_qui_apparait_est_refuse`
  - `tests/Feature/Qualite/OutilDeQualiteTest.php` · `test_un_commentaire_qui_fait_taire_phpstan_est_refuse`
  - `tests/Feature/Qualite/OutilDeQualiteTest.php` · `test_un_type_donne_en_ligne_par_un_commentaire_est_refuse`
  - `tests/Unit/SensDuTriTest.php` · `test_un_autre_sens_est_refuse`
  - `tests/Unit/ValeurSimpleTest.php` · `test_un_tableau_ou_un_objet_est_refuse_en_texte`
  - `tests/Unit/ValeurSimpleTest.php` · `test_un_tableau_ou_un_objet_est_refuse_en_entier`
  - `tests/Unit/ValeurSimpleTest.php` · `test_un_tableau_ou_un_objet_est_refuse_en_texte_facultatif`
  - `tests/Unit/ValeurSimpleTest.php` · `test_un_tableau_ou_un_objet_est_refuse_en_entier_facultatif`
  - `tests/Unit/ValeurSimpleTest.php` · `test_un_tableau_ou_un_objet_est_refuse_tel_quel`
  - `tests/Unit/ValeursLuesTest.php` · `test_un_champ_absent_est_refuse`
  - `tests/Unit/ValeursLuesTest.php` · `test_un_champ_d_un_autre_type_est_refuse`
  - `tests/Unit/ValeursLuesTest.php` · `test_des_textes_par_cle_dont_une_cle_ou_une_valeur_est_d_un_autre_type_sont_refuses`
  - `tests/Unit/ValeursLuesTest.php` · `test_l_entier_facultatif_d_un_autre_type_est_refuse`
  - `tests/Unit/ValeursLuesTest.php` · `test_l_entier_d_un_champ_absent_ou_d_un_autre_type_est_refuse`
  - `tests/Unit/ValeursLuesTest.php` · `test_un_texte_facultatif_d_un_autre_type_est_refuse`
  - `tests/Unit/ValeursLuesTest.php` · `test_un_tableau_qui_a_une_cle_entiere_ou_une_valeur_qui_n_est_pas_un_tableau_est_refuse`

### `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_seuil_qui_baisse`

- **Lot** : L01.
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 3. Tests : Claude ne lance aucun test
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
  - `developpement.md` · Types : un type se donne par le
- **Données de départ** : un `seuils.json` de référence et des copies modifiées : un seuil de couverture d'une partie
  baissé de 0,1, un seuil de mutation baissé, le niveau de Larastan passé de 10 à 9, un chemin retiré de l'analyse,
  un `phpstan.neon` qui ne suit pas `seuils.json`.
- **Geste** : `php tests/Qualite/qualite.php seuils <ancien seuils.json>` pour chaque copie.
- **Résultat attendu** : code de sortie 1 et un message qui nomme le seuil ou le réglage en baisse, pour chaque
  copie ; 0 quand les seuils sont égaux ou plus hauts.
- **Variantes d'isolation** : sans objet.
- **Tests existants repris** :
  - `tests/Feature/Qualite/OutilDeQualiteTest.php` · `test_une_partie_qui_a_un_seuil_sans_aucune_ligne_mesuree_fait_echouer_le_controle`
  - `tests/Feature/Qualite/OutilDeQualiteTest.php` · `test_une_condition_ou_un_echec_permis_sur_les_analyses_est_refuse`
  - `tests/Feature/Qualite/OutilDeQualiteTest.php` · `test_les_seuils_avec_plus_d_un_ancien_fichier_ecrivent_l_usage_et_sortent_avec_le_code_2`
  - `tests/Feature/Qualite/OutilDeQualiteTest.php` · `test_les_seuils_sans_argument_se_comparent_a_la_branche_suivie_ou_a_eux_memes`
  - `tests/Feature/Qualite/OutilDeQualiteTest.php` · `test_une_analyse_reglee_comme_seuils_json_l_enregistre_est_acceptee`
  - `tests/Feature/Qualite/OutilDeQualiteTest.php` · `test_un_niveau_qui_baisse_est_refuse`
  - `tests/Feature/Qualite/OutilDeQualiteTest.php` · `test_un_phpstan_neon_qui_ne_regle_pas_l_analyse_comme_seuils_json_est_refuse`
  - `tests/Feature/Qualite/OutilDeQualiteTest.php` · `test_un_chemin_qui_n_est_plus_analyse_est_refuse`
  - `tests/Feature/Qualite/OutilDeQualiteTest.php` · `test_une_exclusion_une_option_un_stub_ou_une_regle_hors_du_cahier_est_refuse`
  - `tests/Feature/Qualite/OutilDeQualiteTest.php` · `test_un_controle_relache_dans_phpstan_neon_est_refuse`
  - `tests/Feature/Qualite/OutilDeQualiteTest.php` · `test_un_fichier_inclus_autre_que_l_extension_de_larastan_est_refuse_avec_chaque_relachement`
  - `tests/Feature/Qualite/OutilDeQualiteTest.php` · `test_un_stub_que_phpstan_neon_charge_sans_que_seuils_json_l_enregistre_ou_l_inverse_est_refuse`
  - `tests/Feature/Qualite/OutilDeQualiteTest.php` · `test_une_regle_que_seuils_json_enregistre_desactivee_sans_que_phpstan_neon_la_desactive_est_refusee`
  - `tests/Feature/Qualite/OutilDeQualiteTest.php` · `test_un_seuil_de_couverture_ou_de_mutation_qui_baisse_est_refuse`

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
- **Tests existants repris** :
  - `tests/Feature/Qualite/OutilDeQualiteTest.php` · `test_un_rapport_venu_d_un_autre_depot_est_refuse`
  - `tests/Feature/Qualite/TestsSautesTest.php` · `test_un_test_ne_se_saute_que_pour_une_raison_permise`
  - `tests/Feature/Qualite/TestsSautesTest.php` · `test_un_test_saute_a_revoir_fait_echouer_la_regle`
  - `tests/Feature/Qualite/TestsSautesTest.php` · `test_le_resume_de_la_ci_compte_les_tests_et_echoue_sur_un_test_saute`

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
  - `developpement.md` · Il n'y a qu'une version du logiciel ;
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
  - `developpement.md` · Semis : le premier lot du code retire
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
  - `nouveau-piliqi.md` · Le cahier des tests (dossier `cahier/7-tests-de-piliqi/`, décision du
- **Données de départ** : `tests/Fixtures/cahier-des-tests.json`, produit par
  `maquette/outils/registre_cahier7.py cles` (liste des entrées : fichier, méthode, lot, groupe) ; les fichiers de
  `tests/Unit`, `tests/Feature` et `tests/Browser`.
- **Geste** : relever chaque test de PILIQI (méthode `test_*` d'une classe PHPUnit, description d'un `test(` Pest) avec
  son fichier, et son groupe.
- **Résultat attendu** : chaque test relevé a son entrée, au même fichier et au même nom ; son groupe est celui de
  l'entrée. Un test sans entrée fait échouer la CI avec son fichier et son nom : il se décrit d'abord dans ce cahier.
- **Variantes d'isolation** : sans objet.
- **Tests existants repris** :
  - `tests/Unit/MatriceDesDecisionsTest.php` · `test_chaque_decision_renvoie_a_ses_regles_ou_dit_pourquoi_aucun_test_ne_la_porte`
  - `tests/Unit/MatriceDesDecisionsTest.php` · `test_les_decisions_de_claude_de_l_onglet_y_sont_toutes_et_aucune_n_attend`
  - `tests/Unit/MatriceDesDecisionsTest.php` · `test_une_decision_remplacee_en_partie_garde_ses_regles_et_une_question_a_trancher_se_dit`
  - `tests/Unit/MatriceDesDecisionsTest.php` · `test_la_lecture_des_references_trouve_les_tests_et_refuse_ceux_qui_n_existent_pas`
  - `tests/Unit/MatriceDesDecisionsTest.php` · `test_la_lecture_de_claude_md_trouve_chaque_puce_des_decisions_de_l_editeur`
  - `tests/Unit/MatriceDesDecisionsTest.php` · `test_aucune_regle_ne_distingue_un_magasin_reel`

### `tests/Unit/Qualite/CahierDesTestsTest` · `test_chaque_entree_d_un_lot_fait_est_ecrite`

- **Lot** : L01.
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · Chaque test de PILIQI est décrit en entier
  - `CLAUDE.md` · 4. Si un test échoue dans la CI,
  - `nouveau-piliqi.md` · Le cahier des tests (dossier `cahier/7-tests-de-piliqi/`, décision du
- **Données de départ** : `tests/Fixtures/cahier-des-tests.json` et `tests/Fixtures/lots-faits.json` (la liste des
  lots faits, à laquelle chaque lot ajoute son nom dans son dernier commit).
- **Geste** : pour chaque entrée dont le lot est dans `lots-faits.json`, chercher le test dans le dépôt.
- **Résultat attendu** : chacune existe ; une entrée d'un lot fait sans son test (test supprimé ou renommé pour le
  faire taire) fait échouer la CI avec sa clé.
- **Variantes d'isolation** : sans objet.
- **Tests existants repris** :
  - `tests/Unit/MatriceDesDecisionsTest.php` · `test_chaque_partie_de_claude_md_a_ses_regles_et_chaque_regle_nomme_une_partie_qui_existe`
  - `tests/Unit/MatriceDesDecisionsTest.php` · `test_chaque_regle_nomme_au_moins_un_test_et_chaque_test_nomme_existe`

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
- **Tests existants repris** :
  - `tests/Feature/Calendrier/ReglesDuCalendrierTest.php` · `test_un_voyage_dans_le_temps_exige_une_horloge_figee`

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
- **Tests existants repris** :
  - `tests/Feature/Calendrier/ReglesDuCalendrierTest.php` · `test_les_tests_donnent_le_fuseau_de_chaque_heure_ecrite`
  - `tests/Feature/Calendrier/ReglesDuCalendrierTest.php` · `test_aucun_test_ne_voyage_en_jours_ni_ne_part_de_l_heure_reelle`

### `tests/Feature/EcrituresSansBaseDeTestTest` · `test_seules_les_ecritures_hors_transaction_ou_validees_sont_durables`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · Tests : PHPUnit pour les tests Feature et
  - `CLAUDE.md` · 3. Tests : Claude ne lance aucun test
- **Données de départ** : Une classe de test sans base de test (ni `RefreshDatabase` ni `DatabaseMigrations`), la
  surveillance des écritures de `TestCase::surveillerLesEcrituresSansBaseDeTest()` active ; une table temporaire
  témoin (`create temporary table temoin_des_ecritures`).
- **Geste** : écrire 1 hors transaction ; dans une transaction validée, écrire 2, puis le changer en 3 dans une
  transaction imbriquée validée ; écrire 4 dans une transaction annulée ; lire la table `for update` ; relire la liste
  des écritures durables et la table témoin.
- **Résultat attendu** :
  - Les écritures durables relevées sont exactement, dans l'ordre : la création de la table, l'insertion de 1, celle
    de 2 et le changement en 3 ; ni l'écriture annulée ni la lecture `for update` n'y sont.
  - La table témoin contient `[1, 3]`.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; le test écrit dans une
    table temporaire de sa session.
- **Tests existants repris** :
  - `tests/Feature/EcrituresSansBaseDeTestTest.php` · `test_seules_les_ecritures_hors_transaction_ou_validees_sont_durables`

### `tests/Feature/EcrituresSansBaseDeTestTest` · `test_une_ecriture_annulee_par_un_point_de_sauvegarde_ne_devient_pas_durable`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · Tests : PHPUnit pour les tests Feature et
  - `CLAUDE.md` · 3. Tests : Claude ne lance aucun test
- **Données de départ** : Une classe de test sans base de test (ni `RefreshDatabase` ni `DatabaseMigrations`), la
  surveillance des écritures de `TestCase::surveillerLesEcrituresSansBaseDeTest()` active ; une table temporaire
  témoin (`create temporary table temoin_des_ecritures`).
- **Geste** : dans une transaction validée : écrire 1, puis 9 dans une transaction imbriquée qui échoue (point de
  sauvegarde annulé), puis 2 dans deux transactions imbriquées validées ; ensuite, écrire 5 dans une transaction
  imbriquée validée, puis annuler la transaction qui l'entoure.
- **Résultat attendu** :
  - Les écritures durables relevées sont exactement la création de la table, l'insertion de 1 et celle de 2.
  - La table témoin contient `[1, 2]` : ni l'écriture annulée par le point de sauvegarde, ni celle validée dans une
    transaction imbriquée puis annulée avec la transaction qui l'entoure.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; le test écrit dans une
    table temporaire de sa session.
- **Tests existants repris** :
  - `tests/Feature/EcrituresSansBaseDeTestTest.php` · `test_une_ecriture_annulee_par_un_point_de_sauvegarde_ne_devient_pas_durable_a_la_validation_de_la_transaction_qui_l_entoure`

### `tests/Feature/EcrituresSansBaseDeTestTest` · `test_un_test_sans_base_de_test_qui_a_ecrit_est_refuse_en_nommant_ses_ecritures`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · Tests : PHPUnit pour les tests Feature et
  - `CLAUDE.md` · 3. Tests : Claude ne lance aucun test
- **Données de départ** : Une classe de test sans base de test (ni `RefreshDatabase` ni `DatabaseMigrations`), la
  surveillance des écritures de `TestCase::surveillerLesEcrituresSansBaseDeTest()` active ; une table temporaire
  témoin (`create temporary table temoin_des_ecritures`).
- **Geste** : un test qui ne fait que lire (`select 1`), puis un test qui crée la table témoin ; demander le refus de
  chacun (`refusSansBaseDeTest()`).
- **Résultat attendu** :
  - Le test qui n'écrit pas n'a aucun refus (`null`).
  - Celui qui a écrit est refusé par un message qui nomme sa classe et sa méthode, dit qu'il écrit en base sans base
    de test, demande `RefreshDatabase` ou `DatabaseMigrations`, et liste ses écritures.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; le test écrit dans une
    table temporaire de sa session.
- **Tests existants repris** :
  - `tests/Feature/EcrituresSansBaseDeTestTest.php` · `test_un_test_sans_base_de_test_qui_a_ecrit_est_refuse_en_nommant_ses_ecritures`

### `tests/Feature/Qualite/MacrosDeclareesTest` · `test_chaque_macro_declaree_a_l_analyse_statique_est_enregistree_avec_ses_parametres`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
  - `CLAUDE.md` · 3. Tests : Claude ne lance aucun test
- **Données de départ** : Le fichier `tests/Qualite/macros.stub`, qui déclare à l'analyse statique les macros que
  `AppServiceProvider` ajoute aux composants de Filament.
- **Geste** : lire chaque macro déclarée, puis la chercher sur sa classe.
- **Résultat attendu** :
  - La liste n'est pas vide ; chaque macro déclarée est enregistrée (`hasMacro()`), avec les mêmes paramètres (noms,
    types, valeurs par défaut) ; l'échec nomme la classe et la macro.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; le test lit le code.
- **Tests existants repris** :
  - `tests/Feature/Qualite/MacrosDeclareesTest.php` · `test_chaque_macro_declaree_a_l_analyse_statique_est_enregistree_avec_ses_parametres`

### `tests/Feature/Qualite/OutilDeQualiteTest` · `test_un_depot_monte_sous_app_range_chaque_fichier_dans_sa_partie`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 3. Tests : Claude ne lance aucun test
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
  - `outillage.md` · La CI tourne une seule fois par envoi
- **Données de départ** : Un dépôt d'essai monté sous `/app`, avec ses parties (`calculs`, `droits_et_isolation`, …)
  et leurs seuils ; un rapport Clover dont les chemins sont absolus.
- **Geste** : `php tests/Qualite/qualite.php couverture <rapport>`.
- **Résultat attendu** :
  - Code de sortie 0 ; chaque fichier est rangé dans sa partie par son chemin relatif à la racine du dépôt, quel que
    soit le dossier de montage : `| calculs | 2 | 2 | 100.0 % | 100.0 % |`.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; le test lit un dépôt
    d'essai.
- **Tests existants repris** :
  - `tests/Feature/Qualite/OutilDeQualiteTest.php` · `test_un_depot_monte_sous_app_range_chaque_fichier_dans_sa_partie`

### `tests/Feature/Qualite/OutilDeQualiteTest` · `test_le_nouveau_code_d_un_depot_monte_sous_app_retrouve_ses_lignes_changees`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 3. Tests : Claude ne lance aucun test
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
  - `outillage.md` · La CI tourne une seule fois par envoi
- **Données de départ** : Un dépôt d'essai monté sous `/app`, avec ses parties (`calculs`, `droits_et_isolation`, …)
  et leurs seuils ; une ligne changée de `app/Domain/Exemple.php` que le rapport ne couvre pas.
- **Geste** : `php tests/Qualite/qualite.php couverture <rapport>` avec le nouveau code de l'envoi.
- **Résultat attendu** :
  - Code de sortie 1 ; la sortie nomme `app/Domain/Exemple.php:5`, la ligne nouvelle non couverte.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; le test lit un dépôt
    d'essai.
- **Tests existants repris** :
  - `tests/Feature/Qualite/OutilDeQualiteTest.php` · `test_le_nouveau_code_d_un_depot_monte_sous_app_retrouve_ses_lignes_changees`

### `tests/Feature/Qualite/OutilDeQualiteTest` · `test_les_fichiers_sensibles_changes_se_nomment_depuis_la_racine_du_depot`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 3. Tests : Claude ne lance aucun test
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
  - `outillage.md` · La CI tourne une seule fois par envoi
- **Données de départ** : Un dépôt d'essai monté sous `/app`, avec ses parties (`calculs`, `droits_et_isolation`, …)
  et leurs seuils ; un envoi qui ajoute, modifie, renomme et retire des fichiers de parties sensibles et d'autres
  parties.
- **Geste** : `php tests/Qualite/qualite.php sensibles-changes <base>`.
- **Résultat attendu** :
  - Code de sortie 0 ; la sortie liste, un par ligne et depuis la racine du dépôt, les fichiers sensibles ajoutés,
    modifiés ou renommés (`app/Domain/Facturation/Services/CalculateurLigne.php`, …), jamais un fichier d'une autre
    partie ni un fichier retiré : Infection mute chacun en entier.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; le test lit un dépôt
    d'essai.
- **Tests existants repris** :
  - `tests/Feature/Qualite/OutilDeQualiteTest.php` · `test_les_fichiers_sensibles_changes_se_nomment_depuis_la_racine_du_depot`

### `tests/Feature/Qualite/OutilDeQualiteTest` · `test_l_analyse_statique_et_l_analyse_des_flux_passent_a_chaque_envoi`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 3. Tests : Claude ne lance aucun test
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
  - `outillage.md` · La CI tourne une seule fois par envoi
- **Données de départ** : Le fichier de la CI (`.github/workflows/ci.yml`).
- **Geste** : lire ses déclencheurs, ses tâches et leurs commandes.
- **Résultat attendu** :
  - La CI part à chaque envoi (`push`), jamais une seconde fois pour une demande de fusion (pas de `pull_request`).
  - La tâche `analyse` lance Larastan et `php tests/Qualite/qualite.php seuils` ; la tâche `flux` lance `psalm
    --taint-analysis`, `qualite.php flux` et `qualite.php flux-temoin` ; la couverture et la mutation ne partent qu'à
    la demande (`workflow_dispatch`) ; aucune de ces tâches n'est facultative.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; le test lit la CI.
- **Tests existants repris** :
  - `tests/Feature/Qualite/OutilDeQualiteTest.php` · `test_l_analyse_statique_et_l_analyse_des_flux_passent_a_chaque_envoi`

### `tests/Feature/Qualite/OutilDeQualiteTest` · `test_le_temoin_de_l_analyse_des_flux_exige_exactement_les_chemins_qu_il_annonce`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 3. Tests : Claude ne lance aucun test
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
  - `outillage.md` · La CI tourne une seule fois par envoi
- **Données de départ** : Des rapports de Psalm d'essai pour le témoin de l'analyse des flux : un qui trouve
  exactement les chemins annoncés, un qui en manque un, un qui en trouve un de plus.
- **Geste** : `php tests/Qualite/qualite.php flux-temoin <rapport>` sur chacun.
- **Résultat attendu** :
  - Code 0 pour le rapport exact ; code 1 pour chacun des autres, avec le chemin manquant ou en trop nommé.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; le test lit des
    rapports d'essai.
- **Tests existants repris** :
  - `tests/Feature/Qualite/OutilDeQualiteTest.php` · `test_le_temoin_de_l_analyse_des_flux_exige_exactement_les_chemins_qu_il_annonce`

### `tests/Feature/Qualite/OutilDeQualiteTest` · `test_le_controle_des_flux_ne_compte_que_les_chemins_de_securite`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 3. Tests : Claude ne lance aucun test
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
  - `outillage.md` · La CI tourne une seule fois par envoi
- **Données de départ** : Un rapport de Psalm d'essai : un chemin de sécurité (`TaintedSql` dans `app/Requete.php`,
  ligne 4) et une autre erreur.
- **Geste** : `php tests/Qualite/qualite.php flux <rapport>`, puis avec l'autre erreur seule.
- **Résultat attendu** :
  - Code 1 avec le chemin de sécurité, nommé par son fichier, sa ligne, son type et son message (`…/app/Requete.php:4
    TaintedSql : …`) ; code 0 quand il n'y a que l'autre erreur.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; le test lit des
    rapports d'essai.
- **Tests existants repris** :
  - `tests/Feature/Qualite/OutilDeQualiteTest.php` · `test_le_controle_des_flux_ne_compte_que_les_chemins_de_securite`

### `tests/Feature/Qualite/OutilDeQualiteTest` · `test_le_controle_de_la_mutation_lit_chaque_mutant_du_journal_d_infection`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 3. Tests : Claude ne lance aucun test
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
  - `outillage.md` · La CI tourne une seule fois par envoi
- **Données de départ** : Des journaux JSON d'Infection d'essai : un mutant tué d'une partie ; un mutant sans son
  mutateur.
- **Geste** : `php tests/Qualite/qualite.php mutation <journal>`.
- **Résultat attendu** :
  - Code 0 et chaque mutant dans sa partie (`| calculs | 1 | 0 | 0 | 0 | 0 | 100.0 % | — |`), avec la liste de ceux
    qu'aucun test n'arrête ; un mutant sans mutateur rend le journal illisible et le contrôle échoue.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; le test lit des
    journaux d'essai.
- **Tests existants repris** :
  - `tests/Feature/Qualite/OutilDeQualiteTest.php` · `test_le_controle_de_la_mutation_lit_chaque_mutant_du_journal_d_infection`

### `tests/Feature/Qualite/OutilDeQualiteTest` · `test_une_option_qui_disparait_ou_change_de_valeur_est_refusee`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 3. Tests : Claude ne lance aucun test
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
  - `outillage.md` · La CI tourne une seule fois par envoi
- **Données de départ** : Les seuils de l'analyse statique, puis une configuration où l'option `parseModelCastsMethod`
  disparaît, puis une où elle change de valeur.
- **Geste** : `php tests/Qualite/qualite.php seuils` sur chacune.
- **Résultat attendu** :
  - Code 1, « l'option parseModelCastsMethod disparaît » ; code 1, « l'option parseModelCastsMethod change de valeur :
    false → true ».
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; le test lit des
    configurations d'essai.
- **Tests existants repris** :
  - `tests/Feature/Qualite/OutilDeQualiteTest.php` · `test_une_option_qui_disparait_ou_change_de_valeur_est_refusee`

### `tests/Feature/Qualite/OutilDeQualiteTest` · `test_une_erreur_ignoree_ou_une_classe_aux_proprietes_libres_est_refusee`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 3. Tests : Claude ne lance aucun test
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
  - `outillage.md` · La CI tourne une seule fois par envoi
- **Données de départ** : Une configuration de Larastan d'essai avec `ignoreErrors`, `universalObjectCratesClasses`
  qui ajoute `App\Models\User`, et `reportUnmatchedIgnoredErrors` à false.
- **Geste** : `php tests/Qualite/qualite.php seuils`.
- **Résultat attendu** :
  - Code 1 ; la sortie dit « ignoreErrors cache des erreurs », « universalObjectCratesClasses ajoute App\Models\User »
    et « reportUnmatchedIgnoredErrors ne passe jamais à false ».
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; le test lit une
    configuration d'essai.
- **Tests existants repris** :
  - `tests/Feature/Qualite/OutilDeQualiteTest.php` · `test_une_erreur_ignoree_ou_une_classe_aux_proprietes_libres_est_refusee`

### `tests/Feature/Qualite/OutilDeQualiteTest` · `test_les_types_des_phpdoc_restent_tenus_pour_certains`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 3. Tests : Claude ne lance aucun test
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
  - `outillage.md` · La CI tourne une seule fois par envoi
- **Données de départ** : Une configuration de Larastan d'essai avec `treatPhpDocTypesAsCertain: false`.
- **Geste** : `php tests/Qualite/qualite.php seuils`.
- **Résultat attendu** :
  - Code 1 ; la sortie dit « treatPhpDocTypesAsCertain ne passe jamais à false ».
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; le test lit une
    configuration d'essai.
- **Tests existants repris** :
  - `tests/Feature/Qualite/OutilDeQualiteTest.php` · `test_les_types_des_phpdoc_restent_tenus_pour_certains`

### `tests/Unit/ResultatDePhpTest` · `test_un_texte_est_rendu_tel_quel_meme_vide`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
- **Données de départ** : « 1 234,50 », puis un texte vide.
- **Geste** : `ResultatDePhp::texte($texte, 'Number::format()')`.
- **Résultat attendu** :
  - Rendus tels quels : « 1 234,50 », « ».
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; l'outil ne lit que la
    valeur qu'on lui donne.
- **Tests existants repris** :
  - `tests/Unit/ResultatDePhpTest.php` · `test_un_texte_est_rendu_tel_quel_meme_vide`

### `tests/Unit/ResultatDePhpTest` · `test_un_texte_qui_echoue_leve_une_exception_qui_nomme_l_operation`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
- **Données de départ** : Le résultat `false` d'une fonction qui a échoué.
- **Geste** : `ResultatDePhp::texte(false, 'Number::format()')`.
- **Résultat attendu** :
  - Refus : `RuntimeException`, message `sprintf(ResultatDePhp::ECHEC, 'Number::format()')`.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; l'outil ne lit que la
    valeur qu'on lui donne.
- **Tests existants repris** :
  - `tests/Unit/ResultatDePhpTest.php` · `test_un_texte_qui_echoue_leve_une_exception_qui_nomme_l_operation`

### `tests/Unit/ResultatDePhpTest` · `test_un_flux_ouvert_est_rendu_tel_quel`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
- **Données de départ** : Un flux ouvert.
- **Geste** : `ResultatDePhp::flux($ouvert, 'fopen()')`.
- **Résultat attendu** :
  - Le même flux est rendu.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; l'outil ne lit que la
    valeur qu'on lui donne.
- **Tests existants repris** :
  - `tests/Unit/ResultatDePhpTest.php` · `test_un_flux_ouvert_est_rendu_tel_quel`

### `tests/Unit/ResultatDePhpTest` · `test_un_flux_qui_n_a_pas_pu_s_ouvrir_leve_une_exception_qui_nomme_l_operation`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
- **Données de départ** : `false` à la place d'un flux.
- **Geste** : `ResultatDePhp::flux(false, 'fopen()')`.
- **Résultat attendu** :
  - Refus : `RuntimeException`, message `sprintf(ResultatDePhp::ECHEC, 'fopen()')`.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; l'outil ne lit que la
    valeur qu'on lui donne.
- **Tests existants repris** :
  - `tests/Unit/ResultatDePhpTest.php` · `test_un_flux_qui_n_a_pas_pu_s_ouvrir_leve_une_exception_qui_nomme_l_operation`

### `tests/Unit/SensDuTriTest` · `test_asc_et_desc_sont_lus_sans_tenir_compte_de_la_casse`

- **Lot** : L06 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
- **Données de départ** : Les sens reçus du navigateur (fournisseur de données) : « asc », « desc », « DESC », « Asc
  ».
- **Geste** : `SensDuTri::de($sens)`.
- **Résultat attendu** :
  - « asc », « desc », « desc », « asc » : lus comme le constructeur de requêtes les lit. (Les autres sens, « », «
    ascending », « asc » avec une espace, « asc, (select 1) », sont refusés avec leur message par le test voisin.)
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; l'outil ne lit que la
    valeur qu'on lui donne.
- **Tests existants repris** :
  - `tests/Unit/SensDuTriTest.php` · `test_asc_et_desc_sont_lus_sans_tenir_compte_de_la_casse`

### `tests/Unit/ValeurRequiseTest` · `test_une_valeur_non_nulle_est_rendue_telle_quelle_meme_vide_ou_fausse`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
- **Données de départ** : Des valeurs non nulles : « 2026-11-10 », un texte vide, 0, false, un tableau vide.
- **Geste** : `ValeurRequise::de($valeur, <son nom>)`.
- **Résultat attendu** :
  - Chacune est rendue telle quelle, même vide ou fausse.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; l'outil ne lit que la
    valeur qu'on lui donne.
- **Tests existants repris** :
  - `tests/Unit/ValeurRequiseTest.php` · `test_une_valeur_non_nulle_est_rendue_telle_quelle_meme_vide_ou_fausse`

### `tests/Unit/ValeurRequiseTest` · `test_une_valeur_nulle_est_refusee_avec_son_nom`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
- **Données de départ** : Une valeur nulle nommée « l'échéance de la facture émise ».
- **Geste** : `ValeurRequise::de(null, …)`.
- **Résultat attendu** :
  - Refus : `UnexpectedValueException`, message `sprintf(ValeurRequise::REFUS, "l'échéance de la facture émise")`.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; l'outil ne lit que la
    valeur qu'on lui donne.
- **Tests existants repris** :
  - `tests/Unit/ValeurRequiseTest.php` · `test_une_valeur_nulle_est_refusee_avec_son_nom`

### `tests/Unit/ValeurSimpleTest` · `test_une_valeur_simple_est_lue_comme_la_lisait_une_conversion`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
- **Données de départ** : Chaque forme que le navigateur, Livewire et la base rendent (fournisseur de données) : clé
  en texte « 12 » et en nombre 12, champ vide, rien (null), « 0 », « 1 », case cochée (true), case décochée (false),
  nombre décimal 1.5, texte libre « abc ».
- **Geste** : `ValeurSimple::enTexte($valeur)` et `ValeurSimple::enEntier($valeur)`.
- **Résultat attendu** :
  - En texte : « 12 », « 12 », « », « », « 0 », « 1 », « 1 », « », « 1.5 », « abc » ; en entier : 12, 12, 0, 0, 0, 1,
    1, 0, 1, 0 ; exactement ce que rendait une conversion `(string)` et `(int)`.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; l'outil ne lit que la
    valeur qu'on lui donne.
- **Tests existants repris** :
  - `tests/Unit/ValeurSimpleTest.php` · `test_une_valeur_simple_est_lue_comme_la_lisait_une_conversion`

### `tests/Unit/ValeurSimpleTest` · `test_une_valeur_simple_facultative_reste_nulle_et_une_valeur_simple_est_rendue_telle_quelle`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
- **Données de départ** : Les mêmes formes que le test voisin.
- **Geste** : `ValeurSimple::enTexteOuNul()`, `enEntierOuNul()` et `simple()`.
- **Résultat attendu** :
  - Une lecture facultative rend null pour null, et sinon ce que rend la lecture obligatoire ; `simple()` rend la
    valeur telle quelle.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; l'outil ne lit que la
    valeur qu'on lui donne.
- **Tests existants repris** :
  - `tests/Unit/ValeurSimpleTest.php` · `test_une_valeur_simple_facultative_reste_nulle_et_une_valeur_simple_est_rendue_telle_quelle`

### `tests/Unit/ValeursLuesTest` · `test_un_texte_et_un_entier_sont_rendus_tels_quels`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
- **Données de départ** : « 0 », un texte vide ; 0 et -12.
- **Geste** : `ValeursLues::texte()` et `ValeursLues::entier()`.
- **Résultat attendu** :
  - Rendus tels quels : « 0 », « », 0, -12.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; l'outil ne lit que la
    valeur qu'on lui donne.
- **Tests existants repris** :
  - `tests/Unit/ValeursLuesTest.php` · `test_un_texte_et_un_entier_sont_rendus_tels_quels`

### `tests/Unit/ValeursLuesTest` · `test_une_valeur_qui_n_est_pas_un_texte_est_refusee`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
- **Données de départ** : Des valeurs d'autres types (fournisseur de données) : null, 12, 1.5, false, `['a']`.
- **Geste** : `ValeursLues::texte($valeur)`.
- **Résultat attendu** :
  - Refus : `UnexpectedValueException`, message `sprintf(ValeursLues::REFUS_TEXTE, <type>)`, le type trouvé nommé
    (`null`, `int`, `float`, `bool`, `array`).
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; l'outil ne lit que la
    valeur qu'on lui donne.
- **Tests existants repris** :
  - `tests/Unit/ValeursLuesTest.php` · `test_une_valeur_qui_n_est_pas_un_texte_est_refusee`

### `tests/Unit/ValeursLuesTest` · `test_une_valeur_qui_n_est_pas_un_entier_est_refusee`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
- **Données de départ** : Des valeurs d'autres types : null, « 12 » (entier écrit en texte), 12.0, true.
- **Geste** : `ValeursLues::entier($valeur)`.
- **Résultat attendu** :
  - Refus : `UnexpectedValueException`, message `sprintf(ValeursLues::REFUS_ENTIER, <type>)` (`null`, `string`,
    `float`, `bool`).
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; l'outil ne lit que la
    valeur qu'on lui donne.
- **Tests existants repris** :
  - `tests/Unit/ValeursLuesTest.php` · `test_une_valeur_qui_n_est_pas_un_entier_est_refusee`

### `tests/Unit/ValeursLuesTest` · `test_une_cle_saisie_est_rendue_telle_quelle`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
- **Données de départ** : Une clé saisie dans un écran, sous chaque forme que le navigateur et Livewire envoient : «
  12 », 12, « 1 », « 0 », « », true, null.
- **Geste** : `ValeursLues::cle($valeur)`.
- **Résultat attendu** :
  - Chacune est rendue telle quelle, pour que `whereKey()` la lise comme `find()` lisait une seule clé.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; l'outil ne lit que la
    valeur qu'on lui donne.
- **Tests existants repris** :
  - `tests/Unit/ValeursLuesTest.php` · `test_une_cle_saisie_est_rendue_telle_quelle`

### `tests/Unit/ValeursLuesTest` · `test_une_cle_saisie_qui_n_est_pas_une_seule_cle_est_refusee`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
- **Données de départ** : Des valeurs qui ne sont pas une seule clé (fournisseur de données) : `[12, 13]`, `[]`, un
  `ArrayIterator`.
- **Geste** : `ValeursLues::cle($valeur)`.
- **Résultat attendu** :
  - Refus : `UnexpectedValueException`, message `sprintf(ValeursLues::REFUS_CLE, <type>)` (`array`, `array`,
    `ArrayIterator`).
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; l'outil ne lit que la
    valeur qu'on lui donne.
- **Tests existants repris** :
  - `tests/Unit/ValeursLuesTest.php` · `test_une_cle_saisie_qui_n_est_pas_une_seule_cle_est_refusee`

### `tests/Unit/ValeursLuesTest` · `test_une_cle_saisie_se_lit_comme_la_cle_de_tableau_que_php_en_fait`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
- **Données de départ** : Des clés saisies (fournisseur de données) : 12, « 12 », « 12 » entouré d'espaces, « 0 », «
  », null, true, false, 12.0, 12.5, -1.5.
- **Geste** : `ValeursLues::cleDeTableau($valeur)`.
- **Résultat attendu** :
  - La clé que PHP en ferait : 12, « 12 », « 12 » avec ses espaces, « 0 », « », « », 1, 0, 12, 12, -1.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; l'outil ne lit que la
    valeur qu'on lui donne.
- **Tests existants repris** :
  - `tests/Unit/ValeursLuesTest.php` · `test_une_cle_saisie_se_lit_comme_la_cle_de_tableau_que_php_en_fait`

### `tests/Unit/ValeursLuesTest` · `test_une_cle_de_tableau_qui_n_est_pas_une_seule_cle_est_refusee`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
- **Données de départ** : Les mêmes valeurs que pour une clé saisie : `[12, 13]`, `[]`, un `ArrayIterator`.
- **Geste** : `ValeursLues::cleDeTableau($valeur)`.
- **Résultat attendu** :
  - Refus : `UnexpectedValueException`, message `sprintf(ValeursLues::REFUS_CLE, <type>)`.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; l'outil ne lit que la
    valeur qu'on lui donne.
- **Tests existants repris** :
  - `tests/Unit/ValeursLuesTest.php` · `test_une_cle_de_tableau_qui_n_est_pas_une_seule_cle_est_refusee`

### `tests/Unit/ValeursLuesTest` · `test_les_champs_d_un_tableau_lu_sont_rendus_tels_quels`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
- **Données de départ** : Un tableau lu : `['nom' => 'Caisse 1', 'complement' => null, 'personne_morale' => false,
  'adresse' => ['ville' => 'Lyon']]`.
- **Geste** : `ValeursLues::texteDe()`, `texteOuNulDe()`, `booleenDe()` et `tableauDe()`.
- **Résultat attendu** :
  - « Caisse 1 » (par les deux lectures du texte), null pour `complement`, false pour `personne_morale` (true quand le
    champ vaut true), `['ville' => 'Lyon']` pour `adresse`.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; l'outil ne lit que la
    valeur qu'on lui donne.
- **Tests existants repris** :
  - `tests/Unit/ValeursLuesTest.php` · `test_les_champs_d_un_tableau_lu_sont_rendus_tels_quels`

### `tests/Unit/ValeursLuesTest` · `test_vrai_ou_faux_est_rendu_tel_quel`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
- **Données de départ** : true, false.
- **Geste** : `ValeursLues::booleen($valeur)`.
- **Résultat attendu** :
  - Rendus tels quels.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; l'outil ne lit que la
    valeur qu'on lui donne.
- **Tests existants repris** :
  - `tests/Unit/ValeursLuesTest.php` · `test_vrai_ou_faux_est_rendu_tel_quel`

### `tests/Unit/ValeursLuesTest` · `test_une_valeur_ni_vraie_ni_fausse_est_refusee`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
- **Données de départ** : Des valeurs ni vraies ni fausses : 1, « 0 », null.
- **Geste** : `ValeursLues::booleen($valeur)`.
- **Résultat attendu** :
  - Refus : `UnexpectedValueException`, message `sprintf(ValeursLues::REFUS_BOOLEEN, <type>)` (`int`, `string`,
    `null`).
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; l'outil ne lit que la
    valeur qu'on lui donne.
- **Tests existants repris** :
  - `tests/Unit/ValeursLuesTest.php` · `test_une_valeur_ni_vraie_ni_fausse_est_refusee`

### `tests/Unit/ValeursLuesTest` · `test_un_entier_ou_un_texte_est_rendu_tel_quel`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
- **Données de départ** : Une quantité saisie : 3 (valeur par défaut du champ), « 3 » (texte du navigateur), « ».
- **Geste** : `ValeursLues::entierOuTexte($valeur)`.
- **Résultat attendu** :
  - Rendue telle quelle, sans conversion : 3, « 3 », « ».
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; l'outil ne lit que la
    valeur qu'on lui donne.
- **Tests existants repris** :
  - `tests/Unit/ValeursLuesTest.php` · `test_un_entier_ou_un_texte_est_rendu_tel_quel`

### `tests/Unit/ValeursLuesTest` · `test_une_valeur_ni_entiere_ni_texte_est_refusee`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
- **Données de départ** : null, 1.5, true, `['3']`.
- **Geste** : `ValeursLues::entierOuTexte($valeur)`.
- **Résultat attendu** :
  - Refus : `UnexpectedValueException`, message `sprintf(ValeursLues::REFUS_ENTIER_OU_TEXTE, <type>)` (`null`,
    `float`, `bool`, `array`).
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; l'outil ne lit que la
    valeur qu'on lui donne.
- **Tests existants repris** :
  - `tests/Unit/ValeursLuesTest.php` · `test_une_valeur_ni_entiere_ni_texte_est_refusee`

### `tests/Unit/ValeursLuesTest` · `test_une_liste_de_textes_ou_d_entiers_garde_son_ordre_sans_ses_cles`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
- **Données de départ** : `['x' => 'b', 'y' => 'a']`, une liste vide, `new ArrayIterator([7 => 3, 2 => 1, 5 => 2])`.
- **Geste** : `ValeursLues::textes()` et `ValeursLues::entiers()`.
- **Résultat attendu** :
  - L'ordre de la source, sans ses clés : `['b', 'a']`, `[]`, `[3, 1, 2]`, d'un tableau comme d'un itérable.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; l'outil ne lit que la
    valeur qu'on lui donne.
- **Tests existants repris** :
  - `tests/Unit/ValeursLuesTest.php` · `test_une_liste_de_textes_ou_d_entiers_garde_son_ordre_sans_ses_cles`

### `tests/Unit/ValeursLuesTest` · `test_une_liste_qui_contient_une_autre_valeur_est_refusee`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
- **Données de départ** : Une liste de textes qui contient null, une liste d'entiers qui contient un texte.
- **Geste** : `ValeursLues::textes()`, `ValeursLues::entiers()`.
- **Résultat attendu** :
  - Refus de chacune, avec les messages `[sprintf(REFUS_TEXTE, 'null'), sprintf(REFUS_ENTIER, 'string')]`.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; l'outil ne lit que la
    valeur qu'on lui donne.
- **Tests existants repris** :
  - `tests/Unit/ValeursLuesTest.php` · `test_une_liste_qui_contient_une_autre_valeur_est_refusee`

### `tests/Unit/ValeursLuesTest` · `test_des_textes_par_cle_gardent_leur_cle_et_leur_ordre`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
- **Données de départ** : `new ArrayIterator([7 => 'Lyon', 2 => 'Annecy'])` (ce que rend `pluck('nom', 'id')`), une
  liste vide.
- **Geste** : `ValeursLues::textesParCle()`.
- **Résultat attendu** :
  - `[7 => 'Lyon', 2 => 'Annecy']` (clé entière et ordre de la source gardés), `[]`.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; l'outil ne lit que la
    valeur qu'on lui donne.
- **Tests existants repris** :
  - `tests/Unit/ValeursLuesTest.php` · `test_des_textes_par_cle_gardent_leur_cle_et_leur_ordre`

### `tests/Unit/ValeursLuesTest` · `test_l_entier_facultatif_d_un_champ_est_rendu_tel_quel_ou_nul`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
- **Données de départ** : `['capital_social' => 0]`, `['capital_social' => null]`.
- **Geste** : `ValeursLues::entierOuNulDe($tableau, 'capital_social')`.
- **Résultat attendu** :
  - 0, null.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; l'outil ne lit que la
    valeur qu'on lui donne.
- **Tests existants repris** :
  - `tests/Unit/ValeursLuesTest.php` · `test_l_entier_facultatif_d_un_champ_est_rendu_tel_quel_ou_nul`

### `tests/Unit/ValeursLuesTest` · `test_un_champ_present_est_rendu_tel_quel_meme_nul`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
- **Données de départ** : `['jusqu_a' => '12.50', 'benefice' => null]`, `['paliers' => []]`.
- **Geste** : `ValeursLues::champ()` sur `jusqu_a`, `benefice` et `paliers`.
- **Résultat attendu** :
  - « 12.50 », null, `[]` : un champ présent est rendu tel quel, même nul ou vide.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; l'outil ne lit que la
    valeur qu'on lui donne.
- **Tests existants repris** :
  - `tests/Unit/ValeursLuesTest.php` · `test_un_champ_present_est_rendu_tel_quel_meme_nul`

### `tests/Unit/ValeursLuesTest` · `test_l_entier_d_un_champ_est_rendu_tel_quel`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
- **Données de départ** : `['sequence' => 0]`, `['montant' => -12, 'sequence' => 3]`.
- **Geste** : `ValeursLues::entierDe()`.
- **Résultat attendu** :
  - 0, -12.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; l'outil ne lit que la
    valeur qu'on lui donne.
- **Tests existants repris** :
  - `tests/Unit/ValeursLuesTest.php` · `test_l_entier_d_un_champ_est_rendu_tel_quel`

### `tests/Unit/ValeursLuesTest` · `test_un_texte_facultatif_est_rendu_tel_quel_ou_nul`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
- **Données de départ** : « 0 », un texte vide, null.
- **Geste** : `ValeursLues::texteOuNul()`.
- **Résultat attendu** :
  - « 0 », « », null.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; l'outil ne lit que la
    valeur qu'on lui donne.
- **Tests existants repris** :
  - `tests/Unit/ValeursLuesTest.php` · `test_un_texte_facultatif_est_rendu_tel_quel_ou_nul`

### `tests/Unit/ValeursLuesTest` · `test_un_tableau_est_rendu_tel_quel`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
- **Données de départ** : `['ville' => 'Lyon', 3 => null]`, un tableau vide.
- **Geste** : `ValeursLues::tableau()`.
- **Résultat attendu** :
  - Rendus tels quels, clés comprises.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; l'outil ne lit que la
    valeur qu'on lui donne.
- **Tests existants repris** :
  - `tests/Unit/ValeursLuesTest.php` · `test_un_tableau_est_rendu_tel_quel`

### `tests/Unit/ValeursLuesTest` · `test_une_valeur_qui_n_est_pas_un_tableau_est_refusee`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
- **Données de départ** : null, « Lyon », un `ArrayIterator`.
- **Geste** : `ValeursLues::tableau($valeur)`.
- **Résultat attendu** :
  - Refus : `UnexpectedValueException`, message `sprintf(ValeursLues::REFUS_TABLEAU, <type>)` (`null`, `string`,
    `ArrayIterator`).
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; l'outil ne lit que la
    valeur qu'on lui donne.
- **Tests existants repris** :
  - `tests/Unit/ValeursLuesTest.php` · `test_une_valeur_qui_n_est_pas_un_tableau_est_refusee`

### `tests/Unit/ValeursLuesTest` · `test_les_champs_d_un_tableau_sont_rendus_tels_quels_dans_leur_ordre`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
- **Données de départ** : `['nom' => 'Caisse 1', 'code' => null]`, un tableau vide.
- **Geste** : `ValeursLues::champs()`.
- **Résultat attendu** :
  - Rendus tels quels, dans leur ordre ; `[]`.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; l'outil ne lit que la
    valeur qu'on lui donne.
- **Tests existants repris** :
  - `tests/Unit/ValeursLuesTest.php` · `test_les_champs_d_un_tableau_sont_rendus_tels_quels_dans_leur_ordre`

### `tests/Unit/ValeursLuesTest` · `test_les_lignes_d_un_repeteur_sont_rendues_sous_leurs_cles_dans_leur_ordre`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
- **Données de départ** : Les lignes d'un répéteur : `['record-7' => ['quantite' => '2', 'produit_id' => 12], 'a3f9'
  => ['quantite' => 1, 'produit_id' => null]]`, et une liste vide.
- **Geste** : `ValeursLues::lignes()`.
- **Résultat attendu** :
  - Rendues sous leurs clés, dans leur ordre ; `[]`.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; l'outil ne lit que la
    valeur qu'on lui donne.
- **Tests existants repris** :
  - `tests/Unit/ValeursLuesTest.php` · `test_les_lignes_d_un_repeteur_sont_rendues_sous_leurs_cles_dans_leur_ordre`

### `tests/Unit/ValeursLuesTest` · `test_des_lignes_qui_ne_sont_pas_des_tableaux_de_champs_sont_refusees`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
- **Données de départ** : Un texte « lignes », une ligne qui n'est pas un tableau (« 3 »), une ligne en liste (`['2',
  12]`).
- **Geste** : `ValeursLues::lignes($valeur)`.
- **Résultat attendu** :
  - Refus : `UnexpectedValueException`, message `sprintf(REFUS_TABLEAU, 'string')` pour les deux premiers,
    `sprintf(REFUS_CHAMPS, 0)` pour la ligne en liste.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; l'outil ne lit que la
    valeur qu'on lui donne.
- **Tests existants repris** :
  - `tests/Unit/ValeursLuesTest.php` · `test_des_lignes_qui_ne_sont_pas_des_tableaux_de_champs_sont_refusees`

### `tests/Unit/ValeursLuesTest` · `test_la_valeur_au_bout_d_un_chemin_est_rendue_ou_nulle_quand_un_maillon_manque`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
- **Données de départ** : Une réponse d'un fournisseur : `['adresse' => ['source' => 'rne', 'complement' => null,
  'voie' => '', 'numero' => 0], 'nom' => 'SAS EXEMPLE']`.
- **Geste** : `ValeursLues::valeurAu()` sur plusieurs chemins, et sur null et un texte.
- **Résultat attendu** :
  - Comme `$valeur['a']['b'] ?? null` : « rne », le tableau de l'adresse, « », 0, la réponse entière sans chemin ;
    null pour `complement`, pour `ville` (absent), pour `nom` › `source` (maillon qui n'est pas un tableau), et quand
    la valeur de départ est null ou un texte.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; l'outil ne lit que la
    valeur qu'on lui donne.
- **Tests existants repris** :
  - `tests/Unit/ValeursLuesTest.php` · `test_la_valeur_au_bout_d_un_chemin_est_rendue_ou_nulle_quand_un_maillon_manque`

### `tests/Unit/ValeursLuesTest` · `test_un_objet_de_la_classe_attendue_ou_d_une_classe_qui_en_herite_est_rendu_tel_quel`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
- **Données de départ** : Un `ArrayIterator` et un `RecursiveArrayIterator`.
- **Geste** : `ValeursLues::instance($objet, ArrayIterator::class)`.
- **Résultat attendu** :
  - Chacun est rendu tel quel.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; l'outil ne lit que la
    valeur qu'on lui donne.
- **Tests existants repris** :
  - `tests/Unit/ValeursLuesTest.php` · `test_un_objet_de_la_classe_attendue_ou_d_une_classe_qui_en_herite_est_rendu_tel_quel`

### `tests/Unit/ValeursLuesTest` · `test_une_valeur_qui_n_est_pas_un_objet_de_la_classe_attendue_est_refusee`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
- **Données de départ** : null, `[12]`, un `EmptyIterator`.
- **Geste** : `ValeursLues::instance($valeur, ArrayIterator::class)`.
- **Résultat attendu** :
  - Refus : `UnexpectedValueException`, message `sprintf(ValeursLues::REFUS_INSTANCE, ArrayIterator::class, <type>)`
    (`null`, `array`, `EmptyIterator`).
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; l'outil ne lit que la
    valeur qu'on lui donne.
- **Tests existants repris** :
  - `tests/Unit/ValeursLuesTest.php` · `test_une_valeur_qui_n_est_pas_un_objet_de_la_classe_attendue_est_refusee`

### `tests/Unit/SaisieDecimaleTest` · `test_la_lecture_d_un_flottant_ne_depend_pas_des_reglages_de_php`

- **Lot** : L16 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `prix-et-tva.md` · Les montants se calculent en centimes entiers, et
  - `CLAUDE.md` · Les montants se calculent en centimes entiers, et
- **Données de départ** : Les réglages `precision` et `serialize_precision` de PHP mis à dix-sept chiffres, puis
  rendus.
- **Geste** : `enCentiemes(8.325)` et `enCentiemes(8.3249996)`.
- **Résultat attendu** :
  - Toujours `[833, 832]`.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; la lecture ne dépend
    que de la saisie.
- **Tests existants repris** :
  - `tests/Unit/SaisieDecimaleTest.php` · `test_la_lecture_d_un_flottant_ne_depend_pas_des_reglages_de_php`

### `tests/Unit/SaisieDecimaleTest` · `test_un_nombre_hors_limites_est_refuse_jamais_lu_zero`

- **Lot** : L16 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `prix-et-tva.md` · Les montants se calculent en centimes entiers, et
  - `CLAUDE.md` · Les montants se calculent en centimes entiers, et
- **Données de départ** : Des nombres hors limites (fournisseur de données) : « 1e400 », « -1e400 », « 1e20 », « 1e-50
  ».
- **Geste** : `SaisieDecimale::enCentiemes($saisie)`.
- **Résultat attendu** :
  - Refus : `InvalidArgumentException('Montant hors limites.')`, jamais lu zéro.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; la lecture ne dépend
    que de la saisie.
- **Tests existants repris** :
  - `tests/Unit/SaisieDecimaleTest.php` · `test_un_nombre_hors_limites_est_refuse_jamais_lu_zero`

### `tests/Unit/SaisieDecimaleTest` · `test_un_montant_hors_limites_est_refuse_jamais_lu_zero`

- **Lot** : L16 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `prix-et-tva.md` · Les montants se calculent en centimes entiers, et
  - `CLAUDE.md` · Les montants se calculent en centimes entiers, et
- **Données de départ** : Les mêmes nombres hors limites.
- **Geste** : `SaisieDecimale::montantAuCentime($saisie)`.
- **Résultat attendu** :
  - Refus : `InvalidArgumentException('Montant hors limites.')`, jamais lu zéro.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; la lecture ne dépend
    que de la saisie.
- **Tests existants repris** :
  - `tests/Unit/SaisieDecimaleTest.php` · `test_un_montant_hors_limites_est_refuse_jamais_lu_zero`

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
- **Tests existants repris** :
  - `tests/Feature/Calendrier/ReglesDuCalendrierTest.php` · `test_seul_le_calendrier_connait_un_fuseau_et_met_les_dates_en_forme`
  - `tests/Feature/Calendrier/ReglesDuCalendrierTest.php` · `test_le_code_d_un_magasin_prend_le_calendrier_de_son_magasin`
  - `tests/Feature/Calendrier/ReglesDuCalendrierTest.php` · `test_le_calendrier_d_affichage_ne_sert_qu_a_filament`
  - `tests/Feature/Calendrier/ReglesDuCalendrierTest.php` · `test_les_colonnes_de_date_ont_les_casts_du_calendrier_et_aucune_heure_par_defaut`
  - `tests/Feature/Calendrier/ReglesDuCalendrierTest.php` · `test_les_tests_lisent_le_jour_et_le_fuseau_par_le_calendrier`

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
- **Tests existants repris** :
  - `tests/Feature/Calendrier/HorodatageEnUtcTest.php` · `test_un_instant_enregistre_au_premier_passage_de_l_heure_repetee_se_relit_au_meme_instant`
  - `tests/Feature/Calendrier/HorodatageEnUtcTest.php` · `test_l_horloge_figee_au_premier_passage_de_l_heure_repetee_garde_son_instant`
  - `tests/Feature/Calendrier/HorodatageEnUtcTest.php` · `test_la_base_compare_les_instants_des_deux_passages_dans_leur_ordre`
  - `tests/Feature/Calendrier/HorodatageEnUtcTest.php` · `test_un_instant_s_ecrit_en_utc_quel_que_soit_le_fuseau_de_la_date_donnee`
  - `tests/Feature/Calendrier/HorodatageEnUtcTest.php` · `test_une_chaine_est_refusee_pour_un_instant`
  - `tests/Feature/Calendrier/HorodatageEnUtcTest.php` · `test_un_texte_lu_en_base_qui_n_est_pas_un_instant_exact_est_refuse`
  - `tests/Feature/Calendrier/HorodatageEnUtcTest.php` · `test_un_jour_civil_s_ecrit_et_se_relit_tel_quel_et_refuse_un_objet_date`
  - `tests/Feature/Calendrier/HorodatageEnUtcTest.php` · `test_une_date_liee_a_une_requete_est_comparee_en_utc`
  - `tests/Feature/Calendrier/HorodatageEnUtcTest.php` · `test_un_agregat_sur_un_instant_se_relit_en_utc`
  - `tests/Feature/Calendrier/HorodatageEnUtcTest.php` · `test_la_garde_du_schema_signale_une_colonne_d_instant_sans_cast`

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
- **Tests existants repris** :
  - `tests/Feature/Calendrier/PlanificateurTest.php` · `test_chaque_tache_planifiee_a_son_horaire_attendu`
  - `tests/Feature/Calendrier/PlanificateurTest.php` · `test_les_taches_quotidiennes_et_mensuelles_partent_a_l_heure_de_paris_en_ete_en_hiver_et_les_jours_de_changement_d_heure`
  - `tests/Feature/Calendrier/PlanificateurTest.php` · `test_aucune_tache_quotidienne_n_est_planifiee_entre_2_et_3_heures`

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
- **Tests existants repris** :
  - `tests/Feature/Calendrier/PlanificateurTest.php` · `test_les_taches_du_calendrier_des_magasins_ne_se_chevauchent_pas`

### `tests/Feature/Calendrier/HorodatageEnUtcTest` · `test_un_jour_s_affiche_tel_quel_dans_le_panneau_d_un_etablissement_de_la_martinique`

- **Lot** : L01 (repris du code existant, renommé) ; L06 l'adapte aux écrans de la maquette (liste et fiche des
  factures).
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · un jour (échéance, journée de caisse, validité, date
  - `outillage.md` · les instants (horodatages) s'enregistrent, se comparent et se
  - `CLAUDE.md` · Le calendrier d'un établissement est celui de son
- **Données de départ** : Une société validée et son établissement de la Martinique (calendrier de la Martinique,
  UTC−4), par `ouvrirUneSocieteSituee()`, son identité légale complétée ; son responsable ; un client professionnel à
  30 jours et un produit sans stock à 24,00 € TTC, TVA 8,5 % (fabriques) ; l'horloge figée le 16 novembre 2026 à 20 h,
  heure de la Martinique (déjà le 17 à minuit en UTC).
- **Geste** : émettre une facture (`EmettreFactureAction`), enregistrer un virement de 10,00 € reçu le 16 novembre
  (`EnregistrerPaiementAction`), clôturer la journée du 16 novembre (`CloturerCaisseAction`) ; ouvrir les listes et
  les fiches des factures, des clôtures et des paiements.
- **Résultat attendu** :
  - Les jours enregistrés sont `['2026-12-16', '2026-11-16', '2026-11-16']` (échéance, réception du paiement, journée
    de la clôture), des dates sans fuseau.
  - La liste et la fiche de la facture montrent l'échéance « 16/12/2026 », jamais « 15/12/2026 », qu'afficherait un
    jour relu comme un instant de minuit UTC puis converti à l'heure de la Martinique.
  - La liste et la fiche de la clôture montrent « 16/11/2026 », jamais « 15/11/2026 » ; la liste des paiements montre
    la réception le « 16/11/2026 ».
- **Variantes d'isolation** :
  - Autre établissement : un établissement de métropole de la même société, au même instant, garde ses propres jours
    (le 17 novembre à Paris) ; aucun jour d'un établissement ne s'écrit au calendrier d'un autre.
- **Tests existants repris** :
  - `tests/Feature/Calendrier/HorodatageEnUtcTest.php` · `test_un_jour_s_affiche_tel_quel_dans_le_panneau_d_un_magasin_de_la_martinique`

### `tests/Feature/Calendrier/PlanificateurTest` · `test_chaque_minuit_local_tombe_sur_un_passage_horaire`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · Planificateur : il suit l'heure de Paris, sans
  - `CLAUDE.md` · Le calendrier d'un établissement est celui de son
- **Données de départ** : Le minuit de chaque territoire de `Territoire`, en été, en hiver, le 31 décembre et les
  jours où Paris change d'heure ; l'horloge figée à chacun (`travelTo($minuit)`).
- **Geste** : lire l'instant UTC de chaque minuit, puis demander au planificateur si la clôture automatique, qui passe
  chaque heure à la minute 0, est due à cet instant.
- **Résultat attendu** :
  - Chaque minuit tombe à une heure ronde en UTC (minute 0, seconde 0 : `getTimestamp() % 3600 === 0`), avec le
    territoire et le jour dans le message d'échec.
  - La clôture automatique est due à chacun de ces instants (`isDue()`).
  - Un territoire futur dont le décalage ne serait pas d'heures entières ferait échouer le test.
- **Variantes d'isolation** :
  - Autre établissement : chaque établissement est clôturé à son minuit à lui ; la tâche qui passe à l'heure ne
    clôture que les établissements dont c'est le minuit (`tests/Feature/Socle/PlanificateurTest` ·
    `test_taches_des_etablissements_toutes_les_heures`).
- **Tests existants repris** :
  - `tests/Feature/Calendrier/PlanificateurTest.php` · `test_chaque_minuit_local_tombe_sur_un_passage_horaire`

### `tests/Feature/Calendrier/ReglesDuCalendrierTest` · `test_aucune_requete_n_extrait_une_date_en_sql_ni_ne_compare_par_where_date`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · seule la classe Calendrier connaît un fuseau :
  - `outillage.md` · un jour (échéance, journée de caisse, validité, date
  - `CLAUDE.md` · Les instants s'enregistrent, se comparent et se calculent
- **Données de départ** : Le code de l'application ; les motifs de `MOTIFS_DES_REQUETES` : comparaison d'un jour par
  une date (`whereDate(`, `whereYear(`, `whereMonth(`, `whereDay(` …) et date extraite en SQL (`DATE(`, `strftime`,
  `date_trunc`, `EXTRACT(`, `::date`, `AT TIME ZONE`).
- **Geste** : chercher chaque motif dans le code de l'application.
- **Résultat attendu** :
  - Aucune violation : `[]`. Un jour se compare à un jour par `where()`, une période de jours sur un instant par des
    bornes calculées en PHP par la classe Calendrier ; aucune requête n'extrait une date en SQL, dans le fuseau de la
    base.
  - Une violation est nommée par son fichier et sa ligne.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; le test lit le code.
- **Tests existants repris** :
  - `tests/Feature/Calendrier/ReglesDuCalendrierTest.php` · `test_aucune_requete_n_extrait_une_date_en_sql_ni_ne_compare_par_where_date`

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
  - `developpement.md` · Chaque table est définie par UNE seule migration
- **Données de départ** : la base migrée.
- **Geste** : lister les tables (`relkind` `r` et `p`) du schéma `public` ; lire `ReglesDIsolation::PORTEES`.
- **Résultat attendu** : chaque table de la base a une et une seule portée parmi établissement, société, dérivée,
  globale, technique et racine ; chaque table de `PORTEES` existe en base ; une table d'établissement a
  `etablissement_id bigint NOT NULL` ; une table de société, `societe_id bigint NOT NULL` ; une table dérivée a son
  parent dans `PARENTS`, et seules les trois tables dérivées de RG-BD-01 (`autorisations_affectations`,
  `evenements_transmission_pdp`, `notifications`) le sont. Le message nomme chaque table en défaut.
- **Variantes d'isolation** : sans objet : le test lit le catalogue de toute la base.
- **Tests existants repris** :
  - `tests/Unit/MigrationsDeCreationTest.php` · `test_chaque_table_est_definie_par_sa_seule_migration_de_creation`
  - `tests/Unit/MigrationsDeCreationTest.php` · `test_la_regle_refuse_une_migration_qui_change_une_table_d_une_autre`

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
- **Tests existants repris** :
  - `tests/Feature/Tenancy/ReferencesEntreMagasinsEnBaseTest.php` · `test_toute_reference_entre_deux_tables_d_un_magasin_est_une_cle_composee`
  - `tests/Feature/Tenancy/ReferencesEntreMagasinsEnBaseTest.php` · `test_la_base_refuse_qu_une_ligne_designe_une_ligne_d_un_autre_magasin`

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
- **Tests existants repris** :
  - `tests/Feature/Tenancy/ReferencesVersLaSocieteEnBaseTest.php` · `test_toute_reference_d_une_table_d_un_magasin_vers_une_fiche_de_societe_est_une_cle_composee`
  - `tests/Feature/Tenancy/ReferencesVersLaSocieteEnBaseTest.php` · `test_toute_reference_d_une_fiche_de_societe_vers_un_magasin_est_une_cle_composee`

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
- **Tests existants repris** :
  - `tests/Feature/Tenancy/ReferencesVersLaSocieteEnBaseTest.php` · `test_la_table_des_fournisseurs_est_de_la_societe_et_retient_ses_magasins_d_ecriture`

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

### `tests/Feature/RetourArriereDesMigrationsTest` · `test_toutes_les_migrations_se_defont_une_par_une_puis_se_rejouent`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 2. À chaque modification, vérifier l'isolation des sociétés
  - `outillage.md` · PHP 8.5 et PostgreSQL 18 en production, en
- **Données de départ** : La base de test migrée (`DatabaseMigrations`), avec toutes les migrations de création (une
  par table).
- **Geste** : défaire les migrations une par une (`migrate:rollback --step=1`) jusqu'à la dernière, puis les rejouer
  (`migrate`).
- **Résultat attendu** :
  - Chaque retour réussit ; à la fin, la table `migrations` est vide et le schéma n'a plus que la table `migrations` ;
    une table référencée n'est supprimée qu'après celles qui la référencent.
  - Le rejeu réussit et redonne tout le schéma, gardes et clés composées comprises.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; le test porte sur le
    schéma, commun à toutes les sociétés.
- **Tests existants repris** :
  - `tests/Feature/RetourArriereDesMigrationsTest.php` · `test_toutes_les_migrations_se_defont_une_par_une_puis_se_rejouent`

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
- **Tests existants repris** :
  - `tests/Feature/Tenancy/ModeleReluTest.php` · `test_un_modele_est_relu_a_jour_avec_les_relations_demandees`
  - `tests/Feature/Tenancy/ModeleReluTest.php` · `test_un_modele_qui_n_existe_pas_en_base_est_refuse`
  - `tests/Feature/Tenancy/RequeteDuModeleTest.php` · `test_la_requete_d_un_modele_sur_sa_table_est_rendue_elle_meme_inchangee`
  - `tests/Feature/Tenancy/RequeteDuModeleTest.php` · `test_la_requete_d_un_autre_modele_est_refusee`
  - `tests/Feature/Tenancy/TenantIsolationTest.php` · `test_chaque_modele_de_magasin_est_liste_ici`
  - `tests/Feature/Tenancy/TenantIsolationTest.php` · `test_un_magasin_de_la_meme_societe_n_encaisse_pas_une_vente_d_un_autre`
  - `tests/Feature/Tenancy/TenantIsolationTest.php` · `test_un_magasin_de_la_meme_societe_ne_justifie_pas_une_vente_d_un_autre`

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
- **Tests existants repris** :
  - `tests/Feature/Tenancy/TenantIsolationTest.php` · `test_un_magasin_de_la_meme_societe_ne_fait_pas_d_avoir_sur_une_vente_d_un_autre`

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
- **Tests existants repris** :
  - `tests/Feature/Tenancy/RequeteDuModeleTest.php` · `test_la_sous_requete_d_une_relation_vers_soi_meme_est_rendue_elle_meme_inchangee`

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
- **Tests existants repris** :
  - `tests/Feature/Tenancy/IsolationDesSocietesTest.php` · `test_la_page_du_lien_de_transmission_ne_lit_que_la_demande_qu_il_designe`
  - `tests/Feature/Tenancy/RequeteDuModeleTest.php` · `test_une_requete_qui_lit_la_table_sous_un_autre_nom_est_refusee_et_reste_inchangee`
  - `tests/Feature/Tenancy/TenantIsolationTest.php` · `test_magasin_id_est_toujours_force_par_le_contexte_actif`
  - `tests/Feature/Tenancy/TenantIsolationTest.php` · `test_acces_sans_contexte_tenant_echoue_fermee`
  - `tests/Feature/Tenancy/TenantIsolationTest.php` · `test_retirer_explicitement_magasin_scope_lit_tous_les_magasins_sans_contexte`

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

### `tests/Feature/Tenancy/CompteConnecteTest` · `test_le_compte_connecte_est_rendu_tel_quel`

- **Lot** : L04 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `isolation-et-lectures.md` · Chaque société est strictement isolée des autres, et
  - `CLAUDE.md` · Chaque société est strictement isolée des autres, et
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
- **Données de départ** : Une société et son établissement (`ouvrirUneSociete()`) ; son propriétaire connecté
  (`actingAs`).
- **Geste** : `CompteConnecte::exiger()`.
- **Résultat attendu** :
  - Le compte rendu est le propriétaire lui-même (`is($proprietaire)`), un `User`.
- **Variantes d'isolation** :
  - Autre compte : le compte rendu est toujours celui de la session, jamais un autre ; la portée de chaque geste se
    lit de ce compte.
- **Tests existants repris** :
  - `tests/Feature/Tenancy/CompteConnecteTest.php` · `test_le_compte_connecte_est_rendu_tel_quel`

### `tests/Feature/Tenancy/CompteConnecteTest` · `test_sans_compte_connecte_l_appel_est_refuse`

- **Lot** : L04 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `isolation-et-lectures.md` · Chaque société est strictement isolée des autres, et
  - `CLAUDE.md` · Chaque société est strictement isolée des autres, et
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
- **Données de départ** : Aucun compte connecté.
- **Geste** : `CompteConnecte::exiger()`.
- **Résultat attendu** :
  - Refus : `RuntimeException`, message `CompteConnecte::REFUS` ; jamais un geste sans auteur.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; aucun compte n'est
    connecté.
- **Tests existants repris** :
  - `tests/Feature/Tenancy/CompteConnecteTest.php` · `test_sans_compte_connecte_l_appel_est_refuse`

### `tests/Feature/Tenancy/ExpressionDUneColonneTest` · `test_chaque_marque_devient_la_colonne_protegee_par_la_grammaire`

- **Lot** : L03 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · Requêtes : toute requête qui contourne `EtablissementScope` ou
  - `isolation-et-lectures.md` · Seules lectures permises hors de l'établissement ou de
- **Données de départ** : Des expressions d'essai autour d'une colonne : `lower({colonne}) || {colonne}` sur
  `clients.nom`, et une colonne au nom piégé (`nom"; drop table clients; --`).
- **Geste** : écrire chaque expression par la grammaire de PostgreSQL.
- **Résultat attendu** :
  - Chaque marque `{colonne}` devient le nom de la colonne protégé et qualifié par sa table : `lower("clients"."nom")
    || "clients"."nom"`.
  - Le nom piégé est protégé, guillemet doublé : `"nom""; drop table clients; --" is null` ; rien ne s'exécute hors de
    l'expression.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; l'expression ne lit
    qu'une table d'essai ; une requête qui contourne une portée filtre toujours par établissement ou par société.
- **Tests existants repris** :
  - `tests/Feature/Tenancy/ExpressionDUneColonneTest.php` · `test_chaque_marque_devient_la_colonne_protegee_par_la_grammaire`

### `tests/Feature/Tenancy/ExpressionDUneColonneTest` · `test_le_constructeur_de_requetes_l_execute_comme_toute_expression`

- **Lot** : L03 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · Requêtes : toute requête qui contourne `EtablissementScope` ou
  - `isolation-et-lectures.md` · Seules lectures permises hors de l'établissement ou de
- **Données de départ** : Une table temporaire `t` de noms : « PAIN », « Pain », « pomme ».
- **Geste** : filtrer par `where(new ExpressionDUneColonne('lower({colonne})', 't.nom'), 'pain')`, puis trier.
- **Résultat attendu** :
  - La requête s'exécute comme toute expression et rend `['PAIN', 'Pain']`.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; l'expression ne lit
    qu'une table d'essai ; une requête qui contourne une portée filtre toujours par établissement ou par société.
- **Tests existants repris** :
  - `tests/Feature/Tenancy/ExpressionDUneColonneTest.php` · `test_le_constructeur_de_requetes_l_execute_comme_toute_expression`

### `tests/Feature/Tenancy/LitteralSqlTest` · `test_postgresql_relit_tel_quel_le_texte_ecrit_entre_dollars`

- **Lot** : L03 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · Requêtes : toute requête qui contourne `EtablissementScope` ou
  - `isolation-et-lectures.md` · Seules lectures permises hors de l'établissement ou de
- **Données de départ** : Un texte avec apostrophes et barre oblique inverse : « une pièce ne s'efface que d'un
  brouillon \ ; fin ».
- **Geste** : `DB::selectOne('SELECT '.LitteralSql::de($texte).' AS texte')`.
- **Résultat attendu** :
  - Le littéral s'écrit `$texte$une pièce ne s'efface que d'un brouillon \ ; fin$texte$`.
  - PostgreSQL le relit tel quel, apostrophes et barre oblique inverse comprises.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; le texte est celui du
    code (un message d'une garde).
- **Tests existants repris** :
  - `tests/Feature/Tenancy/LitteralSqlTest.php` · `test_postgresql_relit_tel_quel_le_texte_ecrit_entre_dollars`

### `tests/Feature/Tenancy/LitteralSqlTest` · `test_le_corps_d_une_fonction_entre_dollars_garde_le_texte_tel_quel`

- **Lot** : L03 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · Requêtes : toute requête qui contourne `EtablissementScope` ou
  - `isolation-et-lectures.md` · Seules lectures permises hors de l'établissement ou de
- **Données de départ** : Un texte « l'apostrophe et la barre \ ».
- **Geste** : créer une fonction temporaire (`pg_temp.litteral_entre_dollars()`) dont le corps, entre `$$`, rend
  `LitteralSql::de($texte)` ; l'appeler.
- **Résultat attendu** :
  - La fonction rend exactement « l'apostrophe et la barre \ » : le littéral se place dans le corps d'une fonction de
    garde sans le couper.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; le texte est celui du
    code (un message d'une garde).
- **Tests existants repris** :
  - `tests/Feature/Tenancy/LitteralSqlTest.php` · `test_le_corps_d_une_fonction_entre_dollars_garde_le_texte_tel_quel`

### `tests/Feature/Tenancy/LitteralSqlTest` · `test_un_texte_qui_contient_un_dollar_est_refuse`

- **Lot** : L03 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · Requêtes : toute requête qui contourne `EtablissementScope` ou
  - `isolation-et-lectures.md` · Seules lectures permises hors de l'établissement ou de
- **Données de départ** : Un texte qui contient un « $ ».
- **Geste** : `LitteralSql::de($texte)`.
- **Résultat attendu** :
  - Refus : `InvalidArgumentException`, message `LitteralSql::REFUS_DOLLAR`.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; le texte est celui du
    code (un message d'une garde).
- **Tests existants repris** :
  - `tests/Feature/Tenancy/LitteralSqlTest.php` · `test_un_texte_qui_contient_un_dollar_est_refuse`

### `tests/Feature/Tenancy/LitteralSqlTest` · `test_un_texte_vide_est_refuse`

- **Lot** : L03 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · Requêtes : toute requête qui contourne `EtablissementScope` ou
  - `isolation-et-lectures.md` · Seules lectures permises hors de l'établissement ou de
- **Données de départ** : Un texte vide.
- **Geste** : `LitteralSql::de('')`.
- **Résultat attendu** :
  - Refus : `InvalidArgumentException`, message `LitteralSql::REFUS_VIDE` : vide, il s'écrirait « $texte$$texte$ », où
    PostgreSQL lirait la fin du corps de la fonction qui le contient.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; le texte est celui du
    code (un message d'une garde).
- **Tests existants repris** :
  - `tests/Feature/Tenancy/LitteralSqlTest.php` · `test_un_texte_vide_est_refuse`

### `tests/Feature/Tenancy/RequeteDuModeleTest` · `test_une_requete_qui_n_est_pas_celle_d_une_relation_vers_soi_meme_est_refusee`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · Modèles : tout modèle de données d'un établissement
  - `CLAUDE.md` · Requêtes : toute requête qui contourne `EtablissementScope` ou
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
- **Données de départ** : Trois requêtes : celle d'un client sur sa table `clients` ; celle d'un produit sur `produits
  as laravel_reserved_0` ; celle d'un client sur `clients as laravel_reserved_0`, attendues comme la relation d'un
  client vers lui-même.
- **Geste** : `RequeteDuModele::deSoiMeme($requete, Client::class)` sur chacune.
- **Résultat attendu** :
  - Chacune est refusée : `UnexpectedValueException`, message `sprintf(RequeteDuModele::REFUS_SOI_MEME, Client::class,
    <classe du modèle de la requête>, <table lue>)` ; l'échec dit la table si la requête passe.
  - La requête n'est pas changée : sa table reste celle qu'elle lisait.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; aucune requête n'est
    exécutée ; la portée des requêtes acceptées reste celle de `EtablissementScope`.
- **Tests existants repris** :
  - `tests/Feature/Tenancy/RequeteDuModeleTest.php` · `test_une_requete_qui_n_est_pas_celle_d_une_relation_vers_soi_meme_est_refusee`

### `tests/Feature/Tenancy/TenantIsolationTest` · `test_un_etablissement_ne_voit_pas_les_enregistrements_dun_autre`

- **Lot** : L01 (repris du code existant, renommé) ; L03 l'adapte (modèles de la maquette, `BelongsToEtablissement`).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · Modèles : tout modèle de données d'un établissement
  - `CLAUDE.md` · Chaque société est strictement isolée des autres, et
  - `isolation-et-lectures.md` · Chaque société est strictement isolée des autres, et
  - `cahier/2` · RG-BD-02
- **Données de départ** : Deux établissements A et B de deux sociétés (fabrique `Etablissement`, dans `setUp`) ; pour
  chaque modèle qui utilise `BelongsToEtablissement` (fournisseur de données), un enregistrement dans A et un dans B
  (`creerEnregistrement()`).
- **Geste** : activer A (`TenantContext::set`), créer ; activer B, créer ; lire la liste, puis l'enregistrement de A
  par sa clé (`find`, `findOrFail`).
- **Résultat attendu** :
  - La liste ne rend que l'enregistrement de B : `[<clé de B>]`.
  - `find()` de l'enregistrement de A rend null ; `findOrFail()` lève `ModelNotFoundException` : à l'écran,
    `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid qui n'existe pas.
- **Variantes d'isolation** :
  - Autre établissement de la même société : même résultat
    (`test_un_etablissement_de_la_meme_societe_ne_corrige_pas_la_fiche_d_un_autre`) ; un nouveau modèle
    d'établissement entre de lui-même dans le fournisseur de données.
- **Tests existants repris** :
  - `tests/Feature/Tenancy/TenantIsolationTest.php` · `test_un_magasin_ne_voit_pas_les_enregistrements_dun_autre`

### `tests/Feature/Tenancy/TenantIsolationTest` · `test_une_fiche_archivee_d_un_autre_etablissement_reste_invisible`

- **Lot** : L01 (repris du code existant, renommé) ; L03 l'adapte (modèles de la maquette, `BelongsToEtablissement`).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · Modèles : tout modèle de données d'un établissement
  - `CLAUDE.md` · Chaque société est strictement isolée des autres, et
  - `isolation-et-lectures.md` · Chaque société est strictement isolée des autres, et
  - `isolation-et-lectures.md` · Une référence vers une ligne qu'un compte ne
- **Données de départ** : Deux établissements A et B de deux sociétés (fabrique `Etablissement`, dans `setUp`) ; une
  fiche archivée dans A et une dans B, pour chaque fiche archivable (client, produit).
- **Geste** : activer B ; lire avec `withTrashed()`, `onlyTrashed()`, et passer chaque fiche à la règle « exists »
  d'un formulaire de B (`regleExisteDansLEtablissement`), avec et sans les fiches archivées.
- **Résultat attendu** :
  - `withTrashed()->find()` de la fiche archivée de A rend null : `withTrashed()` ne retire que le filtre des fiches
    archivées, jamais `EtablissementScope`.
  - `onlyTrashed()` ne rend que la fiche archivée de B.
  - La règle « exists » de B refuse la fiche de A, qu'elle exclue les fiches archivées ou les accepte ; elle accepte
    celle de B.
- **Variantes d'isolation** :
  - Autre établissement de la même société : même refus ; le refus de la règle ne dit pas que la fiche existe ailleurs
    (même message qu'une fiche qui n'existe pas).
- **Tests existants repris** :
  - `tests/Feature/Tenancy/TenantIsolationTest.php` · `test_une_fiche_archivee_d_un_autre_magasin_reste_invisible`

### `tests/Feature/Tenancy/TenantIsolationTest` · `test_un_etablissement_de_la_meme_societe_ne_corrige_pas_la_fiche_d_un_autre`

- **Lot** : L01 (repris du code existant, renommé) ; L03 l'adapte (modèles de la maquette, `BelongsToEtablissement`).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · Modèles : tout modèle de données d'un établissement
  - `CLAUDE.md` · Chaque société est strictement isolée des autres, et
  - `isolation-et-lectures.md` · Chaque société est strictement isolée des autres, et
  - `isolation-et-lectures.md` · Une référence vers une ligne qu'un compte ne
- **Données de départ** : Un établissement A et un second établissement de la même société
  (`ouvrirUnAutreEtablissement()`) ; une fiche « Nom d'origine » créée dans A, pour chaque fiche modifiable (client,
  produit, service).
- **Geste** : activer l'autre établissement, puis `ModifierUneFicheAction::handle()` avec la fiche de A déjà chargée
  et un nouveau nom.
- **Résultat attendu** :
  - Refus : l'action ne retrouve pas la fiche sous son verrou dans l'établissement actif, et le dit (`assertThrows`,
    message du refus de la fiche) ; même réponse qu'une fiche qui n'existe pas.
  - La fiche garde « Nom d'origine ».
- **Variantes d'isolation** :
  - Autre société : la même tentative depuis un établissement d'une autre société est refusée de même.
- **Tests existants repris** :
  - `tests/Feature/Tenancy/TenantIsolationTest.php` · `test_un_magasin_de_la_meme_societe_ne_corrige_pas_la_fiche_d_un_autre`

### `tests/Feature/Tenancy/TenantIsolationTest` · `test_le_client_d_un_autre_etablissement_deja_charge_est_refuse_sans_rien_ecrire`

- **Lot** : L01 (repris du code existant, renommé) ; L03 l'adapte (modèles de la maquette, `BelongsToEtablissement`).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · Modèles : tout modèle de données d'un établissement
  - `CLAUDE.md` · Chaque société est strictement isolée des autres, et
  - `isolation-et-lectures.md` · Chaque société est strictement isolée des autres, et
  - `isolation-et-lectures.md` · Une référence vers une ligne qu'un compte ne
- **Données de départ** : Deux établissements A et B de deux sociétés (fabrique `Etablissement`, dans `setUp`) ; un
  client local et un produit dans B, un client de A déjà chargé (`avecUneFicheDUnAutreEtablissement()`) ; pour chaque
  document (fournisseur de données : facture, devis, brouillon modifié…).
- **Geste** : dans B, le même geste avec le client local, puis avec le client de A (`CreerFactureAction`,
  `CreerDevisAction`, …).
- **Résultat attendu** :
  - Avec le client local, le geste réussit et rend son document.
  - Avec le client de A : `LogicException`, message du refus du client (relu dans l'établissement actif avant toute
    écriture) ; les tables des ventes sont identiques avant et après (`instantaneDesTables`).
- **Variantes d'isolation** :
  - Autre établissement de la même société : même refus ; un client d'une autre société, même refus.
- **Tests existants repris** :
  - `tests/Feature/Tenancy/TenantIsolationTest.php` · `test_le_client_d_un_autre_magasin_deja_charge_est_refuse_sans_rien_ecrire`

### `tests/Feature/Tenancy/TenantIsolationTest` · `test_la_caisse_l_encaissement_et_l_avoir_refusent_le_client_d_un_autre_etablissement`

- **Lot** : L01 (repris du code existant, renommé) ; L03 l'adapte (modèles de la maquette, `BelongsToEtablissement`).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · Modèles : tout modèle de données d'un établissement
  - `CLAUDE.md` · Chaque société est strictement isolée des autres, et
  - `isolation-et-lectures.md` · Chaque société est strictement isolée des autres, et
  - `isolation-et-lectures.md` · Une référence vers une ligne qu'un compte ne
- **Données de départ** : Deux établissements A et B de deux sociétés (fabrique `Etablissement`, dans `setUp`) ; un
  client local, un ticket émis dans B, et un client de A déjà chargé ; pour la caisse, l'encaissement et l'avoir
  (fournisseur de données).
- **Geste** : dans B, le geste avec le client du ticket, puis avec le client de A.
- **Résultat attendu** :
  - Avec le client du ticket, le geste réussit.
  - Avec le client de A : `LogicException`, message `Client::REFUS_…`, avant d'ouvrir un reçu ou de numéroter quoi que
    ce soit ; les tables des ventes sont identiques avant et après.
- **Variantes d'isolation** :
  - Autre établissement de la même société : même refus ; aucun numéro de reçu ni de facture n'est consommé dans B.
- **Tests existants repris** :
  - `tests/Feature/Tenancy/TenantIsolationTest.php` · `test_la_caisse_l_encaissement_et_l_avoir_refusent_le_client_d_un_autre_magasin`

### `tests/Feature/Tenancy/TenantIsolationTest` · `test_l_url_d_un_enregistrement_d_un_autre_etablissement_repond_404`

- **Lot** : L01 (repris du code existant, renommé) ; L03 l'adapte (modèles de la maquette, `BelongsToEtablissement`).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · Modèles : tout modèle de données d'un établissement
  - `CLAUDE.md` · Chaque société est strictement isolée des autres, et
  - `isolation-et-lectures.md` · Chaque société est strictement isolée des autres, et
  - `isolation-et-lectures.md` · Une référence vers une ligne qu'un compte ne
  - `CLAUDE.md` · Aucun écran ni aucun message du panneau d'un
- **Données de départ** : Deux établissements A et B de deux sociétés (fabrique `Etablissement`, dans `setUp`) ; pour
  chaque page d'un enregistrement (fournisseur de données : détail et modification d'un avoir, d'une facture, d'un
  devis, d'une facture d'achat, d'un inventaire d'ouverture, d'un client, d'un produit, d'un membre de l'équipe, d'une
  clôture, de la caisse sécurisée, d'un fournisseur d'une autre société…), un enregistrement de A ; le responsable de
  B connecté (tous les droits de B).
- **Geste** : ouvrir l'adresse de l'enregistrement de A sous l'établissement B, puis sous A avec son responsable.
- **Résultat attendu** :
  - Sous B : `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid qui n'existe pas.
  - Sous A, la même page s'ouvre pour son responsable : le 404 vient de la portée, pas d'une page cassée.
- **Variantes d'isolation** :
  - Autre établissement de la même société : même réponse ; l'adresse désigne l'enregistrement par son uuid, jamais
    par son `id`.
- **Tests existants repris** :
  - `tests/Feature/Tenancy/TenantIsolationTest.php` · `test_l_url_d_un_enregistrement_d_un_autre_magasin_repond_404`

## Vérification de nuit

### `tests/Feature/Tenancy/VerifierIsolationTest` · `test_base_saine_aucun_probleme`

- **Lot** : L03 ; chaque lot qui crée une table ajoute ses lignes au jeu sain.
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 6. Semis : supprimé (décision de l'éditeur du
  - `cahier/2` · RG-BD-08
  - `developpement.md` · La vérification de l'isolation de toute la base
- **Données de départ** : `JeuDIsolation` complet (toutes les tables des lots faits, au moins une ligne chacune, dans
  A1, A2 et B1).
- **Geste** : `php artisan app:verifier-isolation`.
- **Résultat attendu** : code de sortie 0, « Aucun problème » ; aucun e-mail (`Mail::fake()`, rien d'envoyé) ; aucune
  ligne écrite.
- **Variantes d'isolation** : la base porte deux sociétés et deux établissements de la même société : aucun faux
  positif sur une référence légitime de A1 vers une fiche de A (fournisseur).
- **Tests existants repris** :
  - `tests/Feature/Tenancy/VerificationDeLIsolationTest.php` · `test_deux_societes_justes_ne_donnent_aucun_probleme_et_le_code_0`
  - `tests/Feature/Tenancy/VerificationDeLIsolationTest.php` · `test_un_declencheur_retire_ou_desactive_est_signale_par_la_base`
  - `tests/Feature/Tenancy/VerificationDeLIsolationTest.php` · `test_la_garde_qui_refuse_d_effacer_un_fournisseur_retiree_est_signalee_par_la_base`
  - `tests/Feature/Tenancy/VerificationDeLIsolationTest.php` · `test_les_declencheurs_qui_figent_la_naissance_d_un_fournisseur_retires_ou_desactives_sont_signales_par_la_base`
  - `tests/Feature/Tenancy/VerificationDeLIsolationTest.php` · `test_une_vente_au_nom_du_proprietaire_dans_un_magasin_est_signalee_par_la_base`
  - `tests/Feature/Tenancy/VerificationDeLIsolationTest.php` · `test_un_maillon_du_registre_qui_ne_suit_pas_le_precedent_de_son_magasin_est_signale_par_la_base`
  - `tests/Feature/Tenancy/VerificationDeLIsolationTest.php` · `test_des_fournisseurs_partages_par_les_magasins_d_une_societe_ne_donnent_aucun_probleme`
  - `tests/Feature/Tenancy/VerificationDeLIsolationTest.php` · `test_un_membre_cite_comme_auteur_d_un_fournisseur_hors_du_magasin_de_son_ecriture_est_signale_par_la_base`
  - `tests/Feature/Tenancy/VerificationDeLIsolationTest.php` · `test_des_fournisseurs_ecrits_dans_l_espace_de_la_societe_ne_donnent_aucun_probleme`
  - `tests/Feature/Tenancy/VerificationDeLIsolationTest.php` · `test_une_fiche_de_fournisseur_ecrite_hors_d_un_magasin_par_un_compte_qui_ne_les_gere_pas_est_signalee_par_la_base`
  - `tests/Feature/Tenancy/VerificationDeLIsolationTest.php` · `test_les_fournisseurs_d_une_societe_se_lisent_dans_chacun_de_ses_magasins_sans_probleme`
  - `tests/Feature/Tenancy/VerificationDeLIsolationTest.php` · `test_la_verification_entiere_sort_avec_le_code_1_au_premier_probleme`

### `tests/Feature/Tenancy/VerifierIsolationTest` · `test_chaque_defaut_plante_est_trouve_et_nomme`

- **Lot** : L03 ; chaque lot qui crée une table ajoute au fournisseur de données un défaut planté par contrôle de sa
  table (la section « ## Contrôle de la nuit » du fichier de la table dans `cahier/2-base-de-donnees/` ; les contrôles communs sont dans `0-controle-verifier-isolation.md`).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 2. À chaque modification, vérifier l'isolation des sociétés
  - `CLAUDE.md` · 6. Semis : supprimé (décision de l'éditeur du
  - `demonstration.md` · Ce que la maquette ne prouve pas (le
  - `cahier/2` · RG-BD-08
  - `developpement.md` · La vérification de l'isolation de toute la base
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
- **Tests existants repris** :
  - `tests/Feature/Tenancy/VerificationDeLIsolationTest.php` · `test_un_modele_d_une_table_d_un_magasin_sans_son_scope_est_signale_par_laravel`
  - `tests/Feature/Tenancy/VerificationDeLIsolationTest.php` · `test_les_ecritures_d_un_administrateur_devenu_membre_d_un_autre_magasin_faites_avant_son_changement_de_role_ne_sont_pas_signalees`
  - `tests/Feature/Tenancy/VerificationDeLIsolationTest.php` · `test_une_ecriture_d_un_administrateur_devenu_membre_faite_apres_son_changement_de_role_hors_de_son_magasin_est_signalee`
  - `tests/Feature/Tenancy/VerificationDeLIsolationTest.php` · `test_une_ecriture_hors_d_un_magasin_sans_son_entree_au_journal_d_audit_est_signalee_meme_au_nom_du_proprietaire`
  - `tests/Feature/Tenancy/VerificationDeLIsolationTest.php` · `test_une_ecriture_dont_l_entree_a_pu_expirer_n_est_pas_signalee_et_une_ecriture_posterieure_l_est`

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
  - `developpement.md` · La vérification de l'isolation de toute la base
- **Données de départ** : le jeu sain et un défaut planté (une ligne de A1 qui vise A2) ; `Mail::fake()` ; l'adresse
  de l'éditeur dans `config('piliqi.editeur.adresse')`.
- **Geste** : `php artisan app:verifier-isolation`.
- **Résultat attendu** : un seul e-mail, à l'éditeur seul ; il nomme le contrôle et la table ; il ne contient ni nom,
  ni SIREN, ni SIRET, ni uuid, ni montant, ni aucune autre valeur d'une ligne de A ou de B (le test cherche chacune
  dans le sujet et le corps).
- **Variantes d'isolation** : le défaut planté dans B : l'e-mail est le même, sans rien de B.
- **Tests existants repris** :
  - `tests/Feature/Tenancy/VerificationDeLIsolationTest.php` · `test_la_commande_n_ecrit_rien_et_ne_montre_aucune_donnee_personnelle`
  - `tests/Feature/Tenancy/VerificationDeLIsolationTest.php` · `test_un_probleme_previent_l_editeur_une_seule_fois_par_nuit_sans_aucune_donnee_personnelle`
  - `tests/Feature/Tenancy/VerificationDeLIsolationTest.php` · `test_une_verification_qui_ne_finit_pas_previent_l_editeur`

### `tests/Feature/Tenancy/VerifierIsolationTest` · `test_planifiee_chaque_nuit_en_production_et_en_developpement`

- **Lot** : L03.
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 6. Semis : supprimé (décision de l'éditeur du
  - `developpement.md` · La vérification de l'isolation de toute la base
- **Données de départ** : `Schedule` de l'application.
- **Geste** : chercher l'événement de `app:verifier-isolation`.
- **Résultat attendu** : il existe, une fois par nuit, hors de 02:00 à 02:59 heure de Paris, sans condition
  d'environnement (`environments()` vide : production et développement), `withoutOverlapping()`.
- **Variantes d'isolation** : sans objet.
- **Tests existants repris** :
  - `tests/Feature/Tenancy/VerificationDeLIsolationTest.php` · `test_la_verification_est_planifiee_chaque_nuit_a_4_h_40_heure_de_paris_sur_un_seul_serveur`
  - `tests/Feature/Tenancy/VerificationDeLIsolationTest.php` · `test_une_nuit_juste_ne_previent_personne_et_retient_sa_reussite`

### `tests/Feature/Tenancy/VerificationDeLIsolationTest` · `test_un_archivage_ou_une_restauration_sans_les_evenements_de_la_fiche_est_signale`

- **Lot** : L01 (repris du code existant, renommé) ; L03 l'adapte (tables de la maquette).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 2. À chaque modification, vérifier l'isolation des sociétés
  - `CLAUDE.md` · 6. Semis : supprimé (décision de l'éditeur du
  - `cahier/2` · RG-BD-08
- **Données de départ** : Une société et son établissement « Premier » (`ouvrirUneSociete()`), son propriétaire ; un
  fournisseur de la société créé par le propriétaire dans l'espace de la société
  (`GererLesFournisseursDeLaSocieteAction`) ; l'horloge du 9 octobre 2026, de 10 h à 10 h 20, heure de Paris.
- **Geste** : archiver la fiche sans ses événements (`deleteQuietly()`) depuis l'établissement ; la restaurer depuis
  l'espace de la société ; l'archiver depuis l'espace de la société ; la restaurer sans ses événements
  (`restoreQuietly()`) depuis l'établissement ; lancer la vérification après chaque geste.
- **Résultat attendu** :
  - Avant tout geste, la vérification ne signale rien.
  - Archivage sans événements : la base l'accepte (`[true, <id du propriétaire>, null]` : archivée, au nom du dernier
    auteur, sans établissement), mais sa nouvelle date n'a aucune entrée au journal d'audit, et la vérification la
    signale : `[['SQL', 'fournisseurs', <id>, SANS_ENTREE]]`.
  - Restauration puis archivage depuis l'espace de la société : rien n'est signalé.
  - Restauration sans événements : `[false, <id du propriétaire>, null]`, et la vérification la signale de nouveau.
- **Variantes d'isolation** :
  - Autre société : la vérification nomme la table et la ligne de la fiche fautive, et rien d'une autre société ;
    l'e-mail à l'éditeur ne porte aucune donnée d'une société (`tests/Feature/Tenancy/VerifierIsolationTest` ·
    `test_e_mail_a_l_editeur_sans_donnee_d_une_societe`).
- **Tests existants repris** :
  - `tests/Feature/Tenancy/VerificationDeLIsolationTest.php` · `test_un_archivage_ou_une_restauration_sans_les_evenements_de_la_fiche_est_signale`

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
- **Tests existants repris** :
  - `tests/Feature/Tenancy/CleDuModeleTest.php` · `test_la_cle_d_un_enregistrement_en_base_est_rendue_en_entier`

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
- **Tests existants repris** :
  - `tests/Feature/Tenancy/CleDuModeleTest.php` · `test_un_modele_qui_n_est_pas_en_base_est_refuse`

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
- **Tests existants repris** :
  - `tests/Feature/Filament/FichesAUneCleIllisibleTest.php` · `test_chaque_fiche_de_l_espace_de_la_societe_a_une_cle_illisible_repond_404`
  - `tests/Feature/Filament/RequetesRefuseesTest.php` · `test_un_avis_ferme_ne_revient_que_pour_un_autre_motif_ou_un_geste_de_la_personne`

### `tests/Feature/Socle/PagesRefuseesTest` · `test_fiche_d_un_autre_etablissement_page_introuvable`

- **Lot** : L12 (première fiche d'un établissement : un compte de l'équipe) ; chaque ressource nouvelle est trouvée par
  la liste des routes ; L21 ajoute le document d'un autre vendeur ; L48 le dossier hors de l'équipe du collaborateur et
  l'établissement d'un client du cabinet.
- **Groupe** : aucun.
- **Règles protégées** :
  - `ecrans.md` · Un écran de l'espace courant que le compte
  - `CLAUDE.md` · Aucun écran ni aucun message du panneau d'un
  - `ecrans.md` · Une page qui désigne une fiche absente, ou
- **Données de départ** : `JeuDIsolation`, une fiche de chaque ressource dans A1, A2 et B1.
- **Geste** :
  - Sous `/app/{uuid de A1}`, ouvrir la fiche de A2 et celle de B1 de chaque ressource (`/app/{A1}/<ressource>/{uuid}`),
    et un uuid qui n'existe pas.
  - Dès L21 : V de A1, dont le rôle ne lit que ses propres documents, ouvre la fiche d'une facture, d'un avoir, d'un
    devis et d'un paiement faits par un autre vendeur de A1.
  - Dès L48 : dans l'espace du cabinet C, un collaborateur ouvre le dossier d'un client hors de son équipe et un dossier
    qui n'existe pas ; un compte du cabinet ouvre l'adresse du panneau de A1, l'établissement d'un client du cabinet.
- **Résultat attendu** :
  - « Page introuvable. » (clé `page.introuvable`), statut 404, la même page pour chaque cas, fiche absente ou hors de
    la portée du compte, dans tous les modules : identique hors du jeton CSRF (même corps, mêmes en-têtes) ; rien ne dit
    lequel des cas est le vrai.
  - Jamais « Cette page n’est pas ouverte à votre compte. » (clé `page.pas_ouverte`), « Accès refusé », « Accès réservé
    » ni un texte propre à l'écran demandé (son titre, son fil d'Ariane, le nom de la ressource) : ces textes sont
    cherchés dans le corps, le titre de la page et celui de l'onglet de chaque réponse.
  - Rien n'est écrit (empreinte de la base la même avant et après).
- **Variantes d'isolation** :
  - Chaque compte de A qui voit A1, sur les fiches de A2 et de B1 ; P de B sur les fiches de A : la même page.
  - Compte d'un cabinet (L46 ajoute la variante) : CP et CS du cabinet C, lié à A, sur une fiche de A depuis l'espace du
    cabinet : la même page.
- **Tests existants repris** :
  - `tests/Feature/Filament/FichesAUneCleIllisibleTest.php` · `test_chaque_fiche_du_magasin_a_une_cle_illisible_repond_404`
  - `tests/Feature/Filament/FichesAUneCleIllisibleTest.php` · `test_chaque_fiche_de_l_espace_du_cabinet_a_une_cle_illisible_repond_404`
  - `tests/Feature/Filament/FichesAUneCleIllisibleTest.php` · `test_une_cle_lisible_ouvre_la_fiche_et_celle_d_une_autre_societe_reste_introuvable`
  - `tests/Feature/Filament/RequetesRefuseesTest.php` · `test_l_avis_ne_prend_jamais_le_focus_ni_ne_recharge_la_page_et_reste_tel_quel`
  - `tests/Feature/Filament/RequetesRefuseesTest.php` · `test_un_formulaire_envoye_sous_la_page_qui_l_affiche_recharge_cette_page`
  - `tests/Feature/Filament/RequetesRefuseesTest.php` · `test_un_envoi_sans_aucune_page_sur_son_chemin_renvoie_a_l_accueil`
  - `tests/Feature/Filament/RequetesRefuseesTest.php` · `test_la_page_d_un_magasin_que_le_compte_connecte_n_ouvre_pas_reste_introuvable_en_francais`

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

### `tests/Feature/Socle/BoutonsSelonLaGardeTest` · `test_chaque_bouton_montre_si_et_seulement_si_le_serveur_accepte_le_geste`

- **Lot** : L06 (le test et sa page d'essai) ; L12 et L11 y passent les premiers boutons, ceux des comptes et des
  établissements ; chaque lot qui écrit un bouton est trouvé par la liste des pages et de leurs actions, sans rien
  ajouter au test.
- **Groupe** : aucun.
- **Règles protégées** :
  - `ecrans.md` · Un bouton suit la garde de son geste,
  - `CLAUDE.md` · 8. Écrans et gestes : pas de maquette,
- **Données de départ** :
  - `JeuDIsolation` ; chaque compte de A et de B (et, dès L46, du cabinet C), dans chacun de ses espaces ; chaque page
    de chaque panneau (liste des routes) et chacune de ses actions Filament (en-tête, ligne de tableau, action groupée,
    action de formulaire), lues sur la page elle-même ; chaque fiche que la page désigne.
  - Une page d'essai (`tests/Fixtures/PagesEssai/BoutonSelonLeRole`) dont le bouton suit le nom du rôle (`role ===
    'administrateur'`) alors que le serveur exige une autorisation de la société.
- **Geste** : Pour chaque (compte, page, action, fiche visée) : lire si la page montre l'action en appelant la page
  elle-même (`Livewire::test(<Page>)->assertActionVisible()` ou `assertActionHidden()`, c'est-à-dire la fonction
  `visible()` ou `hidden()` de l'action), jamais une copie de sa condition écrite dans le test ; puis envoyer le geste
  au serveur (`callAction()`, ou la route du geste) dans une transaction annulée, avec une saisie valable (le bon mot de
  passe, le bon nom retapé).
- **Résultat attendu** :
  - Montrée si et seulement si acceptée : une action montrée que le serveur refuse, ou cachée alors qu'il l'accepte,
    fait échouer le test, qui nomme la page, l'action, le compte et la fiche.
  - La page d'essai fait échouer le test sur le compte qui a le rôle sans l'autorisation (montrée, refusée) et sur celui
    qui a l'autorisation sans le rôle (cachée, acceptée) : la preuve que le test lit la page, pas une copie de sa
    condition.
  - Une action qu'aucun cas n'a essayée fait échouer le test (la liste des actions lues sur les pages est comparée à
    celle des cas essayés) : un bouton ajouté par un lot est pris sans rien ajouter au test.
  - Lire si un bouton est montré n'écrit rien : l'empreinte de la base est la même avant et après la lecture.
- **Variantes d'isolation** :
  - Autre établissement : AS (portée {A1}) sur les pages de A2 : la page est introuvable (404), aucune action n'est
    montrée, et chaque geste envoyé est refusé par `page.introuvable` (« Page introuvable. »), HTTP 404.
  - Autre société : P de B sur les fiches de A : aucune action montrée, chaque geste refusé par `page.introuvable` («
    Page introuvable. »), HTTP 404, la même réponse qu'un uuid qui n'existe pas ; rien de A n'est lu ni écrit.
  - Compte d'un cabinet (L46 ajoute la variante) : CP et CS du cabinet C, lié à A, sur une fiche de A depuis l'espace du
    cabinet : aucune action montrée, chaque geste refusé par `page.introuvable`, HTTP 404.

### `tests/Feature/Filament/RequetesRefuseesTest` · `test_dans_une_fenetre_ouverte_l_avis_se_place_sous_son_verrou_de_focus`

- **Lot** : L01 (repris du code existant, renommé) ; L06 l'adapte aux écrans de la maquette (la règle protégée reste).
- **Groupe** : aucun.
- **Règles protégées** :
  - `ecrans.md` · Écrans : une erreur métier s'affiche partout en
  - `CLAUDE.md` · Une erreur métier s'affiche partout en alerte claire,
  - `CLAUDE.md` · Aucun écran ni aucun message du panneau d'un
- **Données de départ** : La page d'un panneau rejouée hors du serveur (`rejouerLAvis`) : une fenêtre de Filament
  ouverte (« Chercher un client ») qui garde le clavier, une ligne de la fenêtre cliquée ; des requêtes refusées (404,
  419).
- **Geste** : refuser une requête pendant que la fenêtre est ouverte, puis la fermer et refuser une requête de nouveau
  ; relever, à chaque refus, l'avis, sa place et le focus.
- **Résultat attendu** :
  - Fenêtre ouverte : un seul avis, placé dans la fenêtre, sous son verrou de focus, sans prendre le focus de la ligne
    cliquée (`[1, 'fenetre', 'ligne de la fenêtre']`).
  - Fenêtre fermée : l'avis revient dans la page ; une fenêtre fermée ne le reçoit jamais.
  - Jamais une page technique en anglais.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; la page est rejouée
    sans base.
- **Tests existants repris** :
  - `tests/Feature/Filament/RequetesRefuseesTest.php` · `test_dans_une_fenetre_ouverte_l_avis_se_place_sous_son_verrou_de_focus`

### `tests/Feature/Tenancy/CleDuModeleTest` · `test_les_cles_de_plusieurs_enregistrements_sont_rendues_dans_leur_ordre`

- **Lot** : L01 (repris du code existant, renommé).
- **Groupe** : aucun.
- **Règles protégées** :
  - `isolation-et-lectures.md` · Aucun identifiant interne (`id`) d'une ligne ne sort
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
- **Données de départ** : Un établissement « Ma Boutique » en base (`ouvrirUneSociete(['nom' => 'Ma Boutique'])`) ; un
  autre établissement construit en mémoire avec une clé de 7 de plus ; un établissement neuf, pas en base.
- **Geste** : `CleDuModele::desModeles([$autre, $etablissement])`, puis `desModeles([])`, puis
  `desModeles([$etablissement, new Etablissement])`.
- **Résultat attendu** :
  - Les clés sont rendues dans l'ordre donné : `[CleDuModele::de($autre), CleDuModele::de($etablissement)]`.
  - Une liste vide rend `[]`.
  - Un modèle qui n'est pas en base est refusé : `UnexpectedValueException`.
  - La clé ne sert qu'au code : elle ne sort jamais dans une réponse (désignation par uuid).
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; l'outil ne lit que la
    valeur qu'on lui donne ; aucune requête n'est faite.
- **Tests existants repris** :
  - `tests/Feature/Tenancy/CleDuModeleTest.php` · `test_les_cles_de_plusieurs_enregistrements_sont_rendues_dans_leur_ordre`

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
  de plus ou de moins de part et d'autre fait échouer le test avec son nom. `page.ecran_indisponible` (« Écran
  indisponible ») est des deux côtés, sous la même clé (`ecrans.md`, « Une erreur du code d'un écran affiche… » ;
  `EcranIndisponibleTest`).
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
- **Tests existants repris** :
  - `tests/Browser/Parcours/PhrasesDInformationTest.php` · « le vendeur lit, dans les formulaires d’une nouvelle facture et d’un nouveau devis, qu’un acompte reçu avant la facture ne s’enregistre pas encore »
  - `tests/Feature/Filament/RequetesRefuseesTest.php` · `test_chaque_panneau_pose_l_avis_en_francais_des_requetes_refusees`
  - `tests/Feature/Filament/RequetesRefuseesTest.php` · `test_un_formulaire_au_jeton_perime_montre_la_page_expiree_en_francais_qui_recharge_le_formulaire`
  - `tests/Feature/Filament/RequetesRefuseesTest.php` · `test_le_refus_du_jeton_d_une_requete_livewire_s_inscrit_au_journal_avec_sa_cause`
  - `tests/Feature/Filament/RequetesRefuseesTest.php` · `test_un_instantane_qui_n_est_pas_une_chaine_garde_le_refus_et_s_inscrit_sans_nom`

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
- **Tests existants repris** :
  - `tests/Browser/Parcours/PhrasesDInformationTest.php` · « la page d’inscription dit qu’une société membre d’un assujetti unique ne vend pas encore dans PILIQI »
  - `tests/Feature/Filament/RequetesRefuseesTest.php` · `test_une_autre_erreur_garde_le_comportement_de_livewire`
  - `tests/Feature/Filament/RequetesRefuseesTest.php` · `test_un_419_de_livewire_s_inscrit_au_journal_avec_le_nom_de_ses_composants`
  - `tests/Feature/Filament/RequetesRefuseesTest.php` · `test_le_journal_d_un_419_de_livewire_reste_borne_quel_que_soit_le_nombre_de_composants`

### `tests/Browser/Parcours/PhrasesDInformationTest` · `test_une_ristourne_sans_retour_de_marchandise_ne_se_saisit_pas_encore`

- **Lot** : L01 (repris du code existant, renommé) ; L06 l'adapte aux écrans de la maquette (la règle protégée reste).
- **Groupe** : aucun.
- **Règles protégées** :
  - `ecrans.md` · Écrans : une erreur métier s'affiche partout en
  - `CLAUDE.md` · Une erreur métier s'affiche partout en alerte claire,
- **Données de départ** : `societeComplete()` : une société validée (métropole, calendrier de Paris), son
  établissement, ses comptes (propriétaire, responsable, vendeur) et son cabinet lié avec ses comptes ; le responsable
  de l'établissement connecté dans le navigateur (`seConnecter`).
- **Geste** : ouvrir « Avoirs fournisseur » de l'établissement, lire la page, puis ouvrir la fenêtre « Créer un avoir
  fournisseur ».
- **Résultat attendu** :
  - La phrase d'information `AvoirFournisseurResource::INFORMATION_RISTOURNE` (une ristourne sans retour de
    marchandise ne se saisit pas encore) se lit dans la liste, là où la personne la chercherait.
  - Elle se lit aussi, une seule fois, dans la fenêtre de création (`.fi-modal-window`).
  - Ni la page ni la fenêtre ne montrent d'erreur technique.
- **Variantes d'isolation** :
  - Autre établissement, autre société : la phrase ne dépend d'aucune donnée ; la liste ne montre que les avoirs
    fournisseur de l'établissement ouvert. Les pages servies ne montrent que les données de l'établissement, de la
    société ou du cabinet ouverts ; une adresse d'un autre établissement ou d'une autre société rend
    `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid qui n'existe pas
    (`tests/Feature/Socle/PagesRefuseesTest`).
- **Tests existants repris** :
  - `tests/Browser/Parcours/PhrasesDInformationTest.php` · « le responsable lit, dans la liste des avoirs fournisseur et dans la fenêtre « Créer un avoir fournisseur », qu’une ristourne sans retour de marchandise ne se saisit pas encore »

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
- **Tests existants repris** :
  - `tests/Feature/Facturation/ActionsUniquesTest.php` · `test_une_emission_repetee_avec_le_meme_jeton_renvoie_la_meme_facture_sans_second_numero`
  - `tests/Feature/Facturation/ActionsUniquesTest.php` · `test_un_paiement_repete_n_est_enregistre_qu_une_fois`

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
- **Tests existants repris** :
  - `tests/Feature/Facturation/ActionsUniquesTest.php` · `test_le_meme_jeton_avec_un_autre_montant_est_refuse`
  - `tests/Feature/Facturation/ActionsUniquesTest.php` · `test_un_jeton_reutilise_pour_une_autre_action_ou_par_un_autre_compte_est_refuse`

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
- **Tests existants repris** :
  - `tests/Feature/Facturation/ActionsUniquesTest.php` · `test_les_jetons_sont_isoles_par_magasin`
  - `tests/Feature/Facturation/ActionsUniquesTest.php` · `test_fermer_deux_fois_un_magasin_dit_deja_fait_sans_rien_refaire`

### `tests/Feature/Tenancy/DemandesRepeteesTest` · `test_un_refus_n_inscrit_pas_son_jeton`

- **Lot** : L08.
- **Groupe** : aucun.
- **Règles protégées** :
  - `paiements-et-avoirs.md` · Une demande répétée après une réponse perdue renvoie
- **Données de départ** : un geste d'essai que sa règle refuse (montant négatif).
- **Geste** : la demande refusée avec J ; puis une demande valide avec J.
- **Résultat attendu** : le refus n'écrit rien dans `actions_traitees` ; la demande valide passe comme une demande neuve.
- **Variantes d'isolation** : sans objet.
- **Tests existants repris** :
  - `tests/Feature/Facturation/ActionsUniquesTest.php` · `test_une_action_echouee_n_inscrit_pas_son_jeton`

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
- **Tests existants repris** :
  - `tests/Feature/Facturation/ActionsUniquesTest.php` · `test_recharger_la_caisse_apres_une_reponse_perdue_ne_cree_pas_un_second_ticket`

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
- **Tests existants repris** :
  - `tests/Feature/Facturation/ActionsUniquesConcurrenceTest.php` · `test_deux_demandes_simultanees_avec_le_meme_jeton_ne_font_qu_un_effet`
  - `tests/Feature/Facturation/ActionsUniquesCourseConcurrenceTest.php` · `test_la_demande_qui_perd_la_course_est_annulee_et_rend_le_resultat_de_l_autre`
  - `tests/Feature/Facturation/ActionsUniquesCourseConcurrenceTest.php` · `test_l_etape_qui_perd_la_course_est_annulee_et_rend_le_resultat_de_l_autre_deja_enregistre`
  - `tests/Feature/Facturation/ActionsUniquesCourseConcurrenceTest.php` · `test_la_demande_qui_perd_la_course_contre_une_demande_differente_est_refusee_et_annulee`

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
- **Tests existants repris** :
  - `tests/Feature/Facturation/ActionsUniquesTest.php` · `test_une_vente_a_la_caisse_repetee_ne_cree_qu_un_ticket_et_un_paiement`
  - `tests/Feature/Facturation/ActionsUniquesTest.php` · `test_une_vente_a_la_caisse_et_son_emission_n_utilisent_qu_un_jeton`
  - `tests/Feature/Facturation/ActionsUniquesTest.php` · `test_une_cloture_manuelle_repetee_ne_cree_qu_une_cloture`

### `tests/Feature/Facturation/ActionsUniquesTest` · `test_un_avoir_repete_n_est_emis_qu_une_fois`

- **Lot** : L08 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `paiements-et-avoirs.md` · Demandes répétées : chaque émission, vente à la
  - `paiements-et-avoirs.md` · Une demande répétée après une réponse perdue renvoie
  - `CLAUDE.md` · Chaque émission, vente à la caisse, émission de
- **Données de départ** : Une société validée, son établissement (métropole, calendrier de Paris) et ses comptes, par
  `ouvrirUneSociete()` (la société naît de son inscription, avec son premier établissement) ; un client et un câble
  suivi en stock, 5 en stock, à 12,00 € TTC, TVA 20 % (fabriques) ; une facture émise de 2 câbles.
- **Geste** : enregistrer l'avoir du retour d'un câble sous un jeton (`EnregistrerAvoirAction`), puis répéter la même
  demande, au même jeton et au même contenu, après une réponse perdue.
- **Résultat attendu** :
  - La demande répétée rend l'avoir déjà émis (`is($premier)`) ; un seul avoir existe.
  - Le stock n'est rentré qu'une fois : `[4, 1]` (quantité en stock, mouvements `retour_client` du grand livre).
- **Variantes d'isolation** :
  - Autre établissement : le même jeton dans un autre établissement de la société est une demande neuve de cet
    établissement (`tests/Feature/Tenancy/DemandesRepeteesTest` · `test_jeton_d_un_etablissement_libre_dans_un_autre`)
    ; un autre compte qui rejoue le jeton reçoit le refus d'une demande neuve (`test_meme_jeton_autre_compte_refuse`).
- **Tests existants repris** :
  - `tests/Feature/Facturation/ActionsUniquesTest.php` · `test_un_avoir_repete_n_est_emis_qu_une_fois`

### `tests/Feature/Facturation/ActionsUniquesTest` · `test_un_envoi_repete_ne_part_qu_une_fois`

- **Lot** : L08 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `paiements-et-avoirs.md` · Demandes répétées : chaque émission, vente à la
  - `paiements-et-avoirs.md` · Une demande répétée après une réponse perdue renvoie
  - `CLAUDE.md` · Chaque émission, vente à la caisse, émission de
- **Données de départ** : Une société validée, son établissement (métropole, calendrier de Paris) et ses comptes, par
  `ouvrirUneSociete()` (la société naît de son inscription, avec son premier établissement) ; une facture émise depuis
  un brouillon ; la file d'attente simulée (`Queue::fake()`).
- **Geste** : envoyer la facture sous un jeton (`EnvoyerDocumentAction`), puis répéter la même demande au même jeton.
- **Résultat attendu** :
  - La demande répétée rend l'envoi déjà enregistré ; un seul `EnvoiDocument` existe.
  - Un seul `EnvoyerDocumentJob` part dans la file : le courriel ne part qu'une fois.
- **Variantes d'isolation** :
  - Autre établissement : le jeton d'un établissement est libre dans un autre ; un autre compte qui le rejoue reçoit
    la réponse d'une demande neuve, après les contrôles de portée et d'autorisation.
- **Tests existants repris** :
  - `tests/Feature/Facturation/ActionsUniquesTest.php` · `test_un_envoi_repete_ne_part_qu_une_fois`

### `tests/Feature/Facturation/ActionsUniquesTest` · `test_les_jetons_de_plus_de_30_jours_sont_effaces`

- **Lot** : L01 (repris du code existant, renommé).
- **Groupe** : aucun.
- **Règles protégées** :
  - `paiements-et-avoirs.md` · Demandes répétées : chaque émission, vente à la
  - `caisse-et-clotures.md` · Seules s'effacent, à leur échéance :
- **Données de départ** : Une société validée, son établissement (métropole, calendrier de Paris) et ses comptes, par
  `ouvrirUneSociete()` (la société naît de son inscription, avec son premier établissement) et un second établissement
  B de la même société ; des ventes à la caisse sous jeton, anciennes (le 1er octobre 2026, heure de Paris) dans A et
  dans B, et récente (le 20 octobre) dans B ; l'horloge au 1er novembre 2026, 10 h 00 min 01 s, heure de Paris.
- **Geste** : `php artisan app:purger-actions-traitees`, puis la même commande 30 jours plus tard.
- **Résultat attendu** :
  - La commande réussit ; ne reste que le jeton de la vente récente de B (`[[ActionsUniques::VENDRE_A_LA_CAISSE,
    'facture', <id de la vente récente>]]`).
  - Plus tard, plus aucun jeton.
  - Les trois ventes restent toutes (3 factures) : seul le jeton s'efface, jamais le document.
- **Variantes d'isolation** :
  - Autre établissement : la purge traite chaque établissement selon l'âge de ses jetons, sans rien effacer d'autre ;
    elle filtre par établissement et ne lit que la table des jetons.
- **Tests existants repris** :
  - `tests/Feature/Facturation/ActionsUniquesTest.php` · `test_les_jetons_de_plus_de_30_jours_sont_effaces`

### `tests/Feature/Facturation/ActionsUniquesTest` · `test_valider_deux_fois_une_facture_d_achat_n_entre_le_stock_qu_une_fois`

- **Lot** : L08 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `paiements-et-avoirs.md` · Demandes répétées : chaque émission, vente à la
  - `paiements-et-avoirs.md` · Une demande répétée après une réponse perdue renvoie
  - `CLAUDE.md` · Chaque émission, vente à la caisse, émission de
- **Données de départ** : Une société validée, son établissement (métropole, calendrier de Paris) et ses comptes, par
  `ouvrirUneSociete()` (la société naît de son inscription, avec son premier établissement) ; un fournisseur de la
  société et un câble suivi en stock (fabriques) ; une facture d'achat de 5 câbles à 4,00 € HT, en brouillon
  (`CreerFactureAchatAction`).
- **Geste** : valider la facture d'achat sous un jeton, puis répéter la même validation au même jeton.
- **Résultat attendu** :
  - La validation répétée rend la facture déjà validée (`is($premiere)`).
  - Le stock n'est entré qu'une fois : `[5, 1]` (quantité, mouvements `reception_achat`).
- **Variantes d'isolation** :
  - Autre établissement : la facture d'achat d'un établissement ne se valide pas depuis un autre (`page.introuvable`
    (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid qui n'existe pas) ; le fournisseur est une fiche de
    la société, lu dans la société active.
- **Tests existants repris** :
  - `tests/Feature/Facturation/ActionsUniquesTest.php` · `test_valider_deux_fois_une_facture_d_achat_n_entre_le_stock_qu_une_fois`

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
- **Tests existants repris** :
  - `tests/Feature/ProcessusConcurrentTest.php` · `test_un_processus_bloque_au_dela_de_sa_limite_echoue_avec_l_etat_de_la_base_et_sa_sortie`
  - `tests/Feature/ProcessusConcurrentTest.php` · `test_un_processus_qui_n_attend_aucun_verrou_fait_echouer_l_attente_du_verrou`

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
  - `nouveau-piliqi.md` · Ses calculs écrivent un fichier de cas de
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
  - `nouveau-piliqi.md` · Ses calculs écrivent un fichier de cas de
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
  - `nouveau-piliqi.md` · Ses calculs écrivent un fichier de cas de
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
- **Tests existants repris** :
  - `tests/Browser/Parcours/GestesSansAttenteTest.php` · « le type, « Monter », « Descendre », la croix, « Classer par » et « Afficher : » changent l’écran avant la réponse du serveur, retenue trois secondes ; le serveur les retient ensuite sans redessiner la grille, et un rechargement les redonne »
  - `tests/Browser/Parcours/GestesSansAttenteTest.php` · « plusieurs gestes rapides s’enregistrent dans l’ordre, et le redessin d’un autre geste (la période) ne défait pas le dernier »
  - `tests/Browser/Parcours/GestesSansAttenteTest.php` · « si l’enregistrement échoue (réseau coupé, erreur du serveur, refus), l’écran revient à ce qui est enregistré et une alerte en français le dit »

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
- **Tests existants repris** :
  - `tests/Browser/Balayage/ContrasteDeLaCarteEcartDesPrixDAchatTest.php` · « la carte « Écart des prix d’achat » se lit en clair et en sombre dans ses deux affichages, ses tableaux ouverts »
  - `tests/Browser/Balayage/ContrasteDeLaCarteEcartDesPrixDAchatTest.php` · « le contrôle du dessin relève une graduation, une barre et un cadre trop pâles, et rien sur la carte telle qu’elle est »
  - `tests/Browser/Balayage/ContrasteDesDeuxModesTest.php` · « chaque page de l’espace de la société se lit en clair et en sombre, pour son propriétaire »
  - `tests/Browser/Balayage/ContrasteDesDeuxModesTest.php` · « chaque page du magasin se lit en clair et en sombre, pour son responsable et pour le propriétaire »
  - `tests/Browser/Balayage/ContrasteDesDeuxModesTest.php` · « la page « Prix de vente » se lit en clair et en sombre avec l’arrondi coché, ses exemples et son essai, puis décoché »
  - `tests/Browser/Balayage/ContrasteDesDeuxModesTest.php` · « chaque page de l’espace du cabinet se lit en clair et en sombre, pour son propriétaire »
  - `tests/Browser/Balayage/ContrasteDesDeuxModesTest.php` · « chaque page de l’expert-comptable déclaré se lit en clair et en sombre »
  - `tests/Browser/Balayage/ContrasteDesDeuxModesTest.php` · « le contrôle relève le menu déroulant nu d’avant, illisible en sombre, et un texte gris trop pâle, et rien sur la page corrigée »
  - `tests/Browser/Parcours/StylesDesEcransTest.php` · « chaque case du tableau des charges est un carré coloré de son état, en clair comme en sombre »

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
- **Tests existants repris** :
  - `tests/Unit/CouleursLisiblesTest.php` · `test_chaque_couleur_d_un_panneau_se_lit_dans_les_deux_modes`
  - `tests/Unit/CouleursLisiblesTest.php` · `test_le_rapport_de_contraste_suit_wcag`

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
- **Tests existants repris** :
  - `tests/Feature/Ecrans/ClassesDeStyleConnuesTest.php` · `test_aucun_ecran_n_utilise_une_classe_absente_des_feuilles`
  - `tests/Feature/Ecrans/ClassesDeStyleConnuesTest.php` · `test_chaque_vue_autonome_exclue_existe_et_porte_son_propre_style`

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
- **Tests existants repris** :
  - `tests/Unit/QuantiteEntiereTest.php` · `test_une_quantite_entiere_est_acceptee_telle_quelle`
  - `tests/Unit/QuantiteEntiereTest.php` · `test_une_quantite_non_entiere_ou_inferieure_a_1_est_refusee`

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
- **Tests existants repris** :
  - `tests/Browser/AucunSiteTiersTest.php` · « les pages publiques ne chargent rien d’un autre site »
  - `tests/Browser/AucunSiteTiersTest.php` · « chaque panneau ne charge rien d’un autre site, et les initiales du compte sont dessinées par PILIQI »
  - `tests/Feature/Filament/RessourcesServiesParPiliqiTest.php` · `test_chaque_panneau_charge_la_police_servie_par_piliqi`
  - `tests/Feature/Filament/RessourcesServiesParPiliqiTest.php` · `test_l_image_des_initiales_est_dessinee_dans_l_adresse_sans_aucune_requete`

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
- **Tests existants repris** :
  - `tests/Feature/EnTetesDeSecuriteTest.php` · `test_chaque_reponse_porte_les_en_tetes_de_securite`
  - `tests/Feature/EnTetesDeSecuriteTest.php` · `test_la_politique_de_contenu_ne_permet_aucune_source_tierce_ni_objet_ni_cadre`
  - `tests/Feature/EnTetesDeSecuriteTest.php` · `test_en_production_le_transport_strict_s_ajoute`
  - `tests/Unit/EntetesDeConfianceTest.php` · `test_un_masque_des_en_tetes_de_symfony_est_rendu_tel_quel`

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

### `tests/Browser/Parcours/StylesDesEcransTest` · `test_les_grilles_a_deux_colonnes_en_ont_deux_sur_un_ecran_de_1024_px`

- **Lot** : L01 (repris du code existant, renommé) ; L06 l'adapte aux écrans de la maquette (la règle protégée reste).
- **Groupe** : aucun.
- **Règles protégées** :
  - `ecrans.md` · Chaque écran, chaque fenêtre, chaque menu déroulant ouvert,
  - `ecrans.md` · Aucun écran n'utilise une classe de style absente
- **Données de départ** : `societeComplete()` : une société validée (métropole, calendrier de Paris), son
  établissement, ses comptes (propriétaire, responsable, vendeur) et son cabinet lié avec ses comptes ; une fenêtre du
  navigateur de 1 024 px de large ; le propriétaire de la société, puis le propriétaire du cabinet lié (A4 : un membre
  du cabinet y voit la même page).
- **Geste** : le propriétaire ouvre « Télécharger les documents » de l'espace de la société ; le cabinet ouvre la
  fiche de son client, dans le dossier du client de l'espace du cabinet ; le test compte les colonnes de chaque grille
  (`fieldset .grid`, `dl.grid`).
- **Résultat attendu** :
  - Chacune des deux grilles a deux colonnes : `[2, 2]`.
  - Aucune n'est repliée en une seule colonne faute d'une classe de style servie (le panneau charge la feuille qui
    donne `sm:grid-cols-2`).
- **Variantes d'isolation** :
  - Autre société : le cabinet n'ouvre que le dossier d'un client qui l'a lié ; le dossier d'une société qui ne l'a
    pas lié rend `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid qui n'existe pas. La
    mesure des colonnes ne dépend pas de la portée.
- **Tests existants repris** :
  - `tests/Browser/Parcours/StylesDesEcransTest.php` · « les grilles à deux colonnes de « Télécharger les documents » et de la fiche d’un client du cabinet en ont deux sur un écran de 1 024 px »

### `tests/Browser/Parcours/StylesDesEcransTest` · `test_la_grille_a_deux_colonnes_de_la_societe_de_l_expert_comptable_declare_en_a_deux_sur_un_ecran_de_1_024_px`

- **Lot** : L01 (repris du code existant, renommé) ; L06 l'adapte aux écrans de la maquette (la règle protégée reste).
- **Groupe** : aucun.
- **Règles protégées** :
  - `ecrans.md` · Chaque écran, chaque fenêtre, chaque menu déroulant ouvert,
  - `ecrans.md` · Aucun écran n'utilise une classe de style absente
- **Données de départ** : Une société validée, son établissement (métropole, calendrier de Paris) et ses comptes, par
  `ouvrirUneSociete()` (la société naît de son inscription, avec son premier établissement) ; son expert-comptable
  déclaré (compte de la société) ; l'horloge figée au 9 mars 2026, 8 h, heure de Paris ; une fenêtre de 1 024 px de
  large.
- **Geste** : l'expert-comptable déclaré ouvre « La société » ; le test compte les colonnes de la grille `dl.grid`.
- **Résultat attendu** :
  - La grille a deux colonnes.
- **Variantes d'isolation** :
  - Autre société : l'expert-comptable déclaré d'une société ne voit que la page de cette société ; l'adresse de la
    page d'une autre société rend `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid qui
    n'existe pas. Il n'ouvre aucun établissement de la société (`cabinets.md`).
- **Tests existants repris** :
  - `tests/Browser/Parcours/StylesDesEcransTest.php` · « la grille à deux colonnes de « La société » de l’expert-comptable déclaré en a deux sur un écran de 1 024 px »

### `tests/Browser/Parcours/TempsDeReponseTest` · `test_chaque_page_principale_du_etablissement_s_ouvre_pour_le_responsable_en_moins_du_plafond`

- **Lot** : L01 (repris du code existant, renommé) ; L06 l'adapte aux écrans de la maquette (la règle protégée reste).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 8. Écrans et gestes : pas de maquette,
- **Données de départ** : `societeComplete()` : une société validée (métropole, calendrier de Paris), son
  établissement, ses comptes (propriétaire, responsable, vendeur) et son cabinet lié avec ses comptes ; le responsable
  de l'établissement connecté dans le navigateur.
- **Geste** : ouvrir, l'une après l'autre, les pages principales de l'établissement (`/app/{uuid}`) : tableau de bord,
  factures, caisse, clients, produits, paiements, avoirs, factures d'achat, clôtures, sous leurs adresses des écrans
  de la maquette ; mesurer chaque chargement.
- **Résultat attendu** :
  - Chaque page s'ouvre en moins du le plafond `PLAFOND_EN_MS` (5 000 ms, de la demande de la page à la fin de son
    chargement, Navigation Timing) ; l'échec nomme la page et sa durée.
- **Variantes d'isolation** :
  - Autre établissement : chaque page ne lit que les données de l'établissement ouvert. Les pages servies ne montrent
    que les données de l'établissement, de la société ou du cabinet ouverts ; une adresse d'un autre établissement ou
    d'une autre société rend `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid qui
    n'existe pas (`tests/Feature/Socle/PagesRefuseesTest`).
- **Tests existants repris** :
  - `tests/Browser/Parcours/TempsDeReponseTest.php` · « chaque page principale du magasin s’ouvre pour le responsable en moins du plafond »

### `tests/Browser/Parcours/TempsDeReponseTest` · `test_le_tableau_de_bord_et_les_caisses_de_la_societe_s_ouvrent_pour_son_proprietaire_en_moins_du_plafond`

- **Lot** : L01 (repris du code existant, renommé) ; L06 l'adapte aux écrans de la maquette (la règle protégée reste).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 8. Écrans et gestes : pas de maquette,
- **Données de départ** : `societeComplete()` : une société validée (métropole, calendrier de Paris), son
  établissement, ses comptes (propriétaire, responsable, vendeur) et son cabinet lié avec ses comptes ; le
  propriétaire connecté dans l'espace de la société.
- **Geste** : ouvrir le tableau de bord de la société (`/societe/{uuid}`), puis « Les caisses » ; mesurer chaque
  chargement.
- **Résultat attendu** :
  - Chaque page s'ouvre en moins du le plafond `PLAFOND_EN_MS` (5 000 ms, de la demande de la page à la fin de son
    chargement, Navigation Timing).
- **Variantes d'isolation** :
  - Autre société : l'espace de la société ne lit que ses établissements ; l'adresse de l'espace d'une autre société
    rend `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid qui n'existe pas.
- **Tests existants repris** :
  - `tests/Browser/Parcours/TempsDeReponseTest.php` · « le tableau de bord et les caisses de la société s’ouvrent pour son propriétaire en moins du plafond »

### `tests/Browser/Parcours/TempsDeReponseTest` · `test_le_tableau_de_bord_du_cabinet_s_ouvre_pour_son_proprietaire_en_moins_du_plafond`

- **Lot** : L01 (repris du code existant, renommé) ; L06 l'adapte aux écrans de la maquette (la règle protégée reste).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 8. Écrans et gestes : pas de maquette,
- **Données de départ** : `societeComplete()` : une société validée (métropole, calendrier de Paris), son
  établissement, ses comptes (propriétaire, responsable, vendeur) et son cabinet lié avec ses comptes ; le
  propriétaire du cabinet connecté dans l'espace du cabinet.
- **Geste** : ouvrir le tableau de bord du cabinet (`/cabinet/{uuid}`) ; mesurer son chargement.
- **Résultat attendu** :
  - La page s'ouvre en moins du le plafond `PLAFOND_EN_MS` (5 000 ms, de la demande de la page à la fin de son
    chargement, Navigation Timing).
- **Variantes d'isolation** :
  - Autre société : le tableau de bord ne montre que les clients qui ont lié le cabinet ; l'espace d'un autre cabinet
    rend `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid qui n'existe pas.
- **Tests existants repris** :
  - `tests/Browser/Parcours/TempsDeReponseTest.php` · « le tableau de bord du cabinet s’ouvre pour son propriétaire en moins du plafond »

### `tests/Feature/Ecrans/ClassesDeStyleConnuesTest` · `test_la_lecture_d_une_vue_trouve_ses_classes`

- **Lot** : L06 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `ecrans.md` · Aucun écran n'utilise une classe de style absente
- **Données de départ** : Des vues d'essai (fournisseur de données) : un attribut `class`, une directive `@class`, une
  liaison d'Alpine (`:class`, `x-bind:class`) et des chaînes de classes du code PHP, avec, à côté, un texte et un nom
  de composant qui ne sont pas des classes.
- **Geste** : `classesDUneVue($vue)`.
- **Résultat attendu** :
  - La liste des classes trouvées est exactement celle attendue pour chaque cas, sans doublon et dans l'ordre ; aucun
    texte ni nom de composant n'est pris pour une classe.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; le test lit des vues
    d'essai.
- **Tests existants repris** :
  - `tests/Feature/Ecrans/ClassesDeStyleConnuesTest.php` · `test_la_lecture_d_une_vue_trouve_ses_classes`

### `tests/Feature/Ecrans/ClassesDeStyleConnuesTest` · `test_la_lecture_du_code_trouve_les_classes_des_chaines`

- **Lot** : L06 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `ecrans.md` · Aucun écran n'utilise une classe de style absente
- **Données de départ** : Un code PHP d'essai dont des chaînes portent des classes (`text-success-600`, `font-medium`,
  `mt-4`, `gap-0.5`, `bg-…`).
- **Geste** : lire les classes des chaînes de ce code.
- **Résultat attendu** :
  - La liste est exactement `['text-success-600', 'font-medium', 'mt-4', 'gap-0.5', …]`, dans l'ordre du code.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; le test lit un code
    d'essai.
- **Tests existants repris** :
  - `tests/Feature/Ecrans/ClassesDeStyleConnuesTest.php` · `test_la_lecture_du_code_trouve_les_classes_des_chaines`

### `tests/Feature/Ecrans/ClassesDeStyleConnuesTest` · `test_les_classes_connues_se_lisent_dans_les_selecteurs_echappes`

- **Lot** : L06 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `ecrans.md` · Aucun écran n'utilise une classe de style absente
- **Données de départ** : Une feuille de style d'essai dont les sélecteurs sont échappés (`.dark\:bg-white\/5`,
  `.sm\:grid-cols-2`, `.gap-0\.5`).
- **Geste** : lire les classes connues de cette feuille.
- **Résultat attendu** :
  - Les classes se lisent sans leurs échappements : `['dark:bg-white/5', 'dark', 'sm:grid-cols-2', 'gap-0.5', …]`.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; le test lit une feuille
    d'essai.
- **Tests existants repris** :
  - `tests/Feature/Ecrans/ClassesDeStyleConnuesTest.php` · `test_les_classes_connues_se_lisent_dans_les_selecteurs_echappes`

### `tests/Feature/EnTetesDeSecuriteTest` · `test_un_en_tete_deja_pose_par_la_reponse_est_garde`

- **Lot** : L01 (repris du code existant, renommé).
- **Groupe** : aucun.
- **Règles protégées** :
  - `ecrans.md` · Aucune page ne charge rien d'un autre site
  - `ecrans.md` · Aucun formulaire ne part vers un autre site,
- **Données de départ** : Aucune donnée : la page publique d'un lien d'inscription (`/inscription/{jeton}`, un jeton
  de 64 caractères qui n'existe pas).
- **Geste** : `GET /inscription/aaaa…` (64 « a »).
- **Résultat attendu** :
  - La réponse garde l'en-tête que la page pose elle-même : `Referrer-Policy: no-referrer` (le jeton de l'adresse ne
    part vers aucun site), au lieu de la valeur par défaut du middleware.
  - Elle porte la politique de contenu `AjouterLesEnTetesDeSecurite::POLITIQUE_DE_CONTENU`.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; la page est publique et
    le jeton n'existe pas.
- **Tests existants repris** :
  - `tests/Feature/EnTetesDeSecuriteTest.php` · `test_un_en_tete_deja_pose_par_la_reponse_est_garde`

### `tests/Feature/Filament/RessourcesServiesParPiliqiTest` · `test_chaque_panneau_sert_la_feuille_des_rangees_choisies_publiee_telle_quelle`

- **Lot** : L01 (repris du code existant, renommé) ; L06 l'adapte aux écrans de la maquette (la règle protégée reste).
- **Groupe** : aucun.
- **Règles protégées** :
  - `ecrans.md` · Aucune page ne charge rien d'un autre site
  - `ecrans.md` · Aucun écran n'utilise une classe de style absente
- **Données de départ** : Aucune donnée : la page de connexion de chaque espace (fournisseur de données :
  établissement `/app/login`, société `/societe/login`, cabinet `/cabinet/login`) ; la feuille écrite à la main
  `resources/css/rangees-choisies.css` et sa copie publiée par `php artisan filament:assets`.
- **Geste** : `GET` de la page de connexion de l'espace.
- **Résultat attendu** :
  - La page répond 200 et charge la feuille qui teinte les rangées choisies et les lignes cochées depuis PILIQI :
    `css/app/rangees-choisies.css`, jamais depuis un autre site.
  - La copie publiée `public/css/app/rangees-choisies.css` est identique à la feuille du dépôt : une feuille changée
    sans être republiée fait échouer le test.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; les pages de connexion
    sont publiques.
- **Tests existants repris** :
  - `tests/Feature/Filament/RessourcesServiesParPiliqiTest.php` · `test_chaque_panneau_sert_la_feuille_des_rangees_choisies_publiee_telle_quelle`

### `tests/Feature/Filament/RessourcesServiesParPiliqiTest` · `test_chaque_panneau_sert_la_feuille_des_tableaux_publiee_telle_quelle`

- **Lot** : L01 (repris du code existant, renommé) ; L06 l'adapte aux écrans de la maquette (la règle protégée reste).
- **Groupe** : aucun.
- **Règles protégées** :
  - `ecrans.md` · Aucune page ne charge rien d'un autre site
  - `ecrans.md` · Aucun écran n'utilise une classe de style absente
- **Données de départ** : Aucune donnée : la page de connexion de chaque espace (fournisseur de données :
  établissement `/app/login`, société `/societe/login`, cabinet `/cabinet/login`) ; la feuille écrite à la main
  `resources/css/tableaux.css` et sa copie publiée par `php artisan filament:assets`.
- **Geste** : `GET` de la page de connexion de l'espace.
- **Résultat attendu** :
  - La page répond 200 et charge la feuille des tableaux des fiches depuis PILIQI : `css/app/tableaux.css`, jamais
    depuis un autre site.
  - La copie publiée `public/css/app/tableaux.css` est identique à la feuille du dépôt : une feuille changée sans être
    republiée fait échouer le test.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; les pages de connexion
    sont publiques.
- **Tests existants repris** :
  - `tests/Feature/Filament/RessourcesServiesParPiliqiTest.php` · `test_chaque_panneau_sert_la_feuille_des_tableaux_publiee_telle_quelle`

### `tests/Feature/Filament/RessourcesServiesParPiliqiTest` · `test_chaque_panneau_sert_la_feuille_des_fenetres_de_selection_publiee_telle_quelle`

- **Lot** : L01 (repris du code existant, renommé) ; L06 l'adapte aux écrans de la maquette (la règle protégée reste).
- **Groupe** : aucun.
- **Règles protégées** :
  - `ecrans.md` · Aucune page ne charge rien d'un autre site
  - `ecrans.md` · Aucun écran n'utilise une classe de style absente
- **Données de départ** : Aucune donnée : la page de connexion de chaque espace (fournisseur de données :
  établissement `/app/login`, société `/societe/login`, cabinet `/cabinet/login`) ; la feuille écrite à la main
  `resources/css/fenetres-de-selection.css` et sa copie publiée par `php artisan filament:assets`.
- **Geste** : `GET` de la page de connexion de l'espace.
- **Résultat attendu** :
  - La page répond 200 et charge la feuille des fenêtres de sélection en plein écran depuis PILIQI :
    `css/app/fenetres-de-selection.css`, jamais depuis un autre site.
  - La copie publiée `public/css/app/fenetres-de-selection.css` est identique à la feuille du dépôt : une feuille
    changée sans être republiée fait échouer le test.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; les pages de connexion
    sont publiques.
- **Tests existants repris** :
  - `tests/Feature/Filament/RessourcesServiesParPiliqiTest.php` · `test_chaque_panneau_sert_la_feuille_des_fenetres_de_selection_publiee_telle_quelle`

### `tests/Feature/Filament/RessourcesServiesParPiliqiTest` · `test_chaque_panneau_sert_la_feuille_des_graphiques_publiee_telle_quelle`

- **Lot** : L01 (repris du code existant, renommé) ; L06 l'adapte aux écrans de la maquette (la règle protégée reste).
- **Groupe** : aucun.
- **Règles protégées** :
  - `ecrans.md` · Aucune page ne charge rien d'un autre site
  - `ecrans.md` · Aucun écran n'utilise une classe de style absente
- **Données de départ** : Aucune donnée : la page de connexion de chaque espace (fournisseur de données :
  établissement `/app/login`, société `/societe/login`, cabinet `/cabinet/login`) ; la feuille écrite à la main
  `resources/css/graphiques.css` et sa copie publiée par `php artisan filament:assets`.
- **Geste** : `GET` de la page de connexion de l'espace.
- **Résultat attendu** :
  - La page répond 200 et charge la feuille de la grille des graphiques du tableau de bord (Chart.js est celui de
    Filament, servi par PILIQI) depuis PILIQI : `css/app/graphiques.css`, jamais depuis un autre site.
  - La copie publiée `public/css/app/graphiques.css` est identique à la feuille du dépôt : une feuille changée sans
    être republiée fait échouer le test.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; les pages de connexion
    sont publiques.
- **Tests existants repris** :
  - `tests/Feature/Filament/RessourcesServiesParPiliqiTest.php` · `test_chaque_panneau_sert_la_feuille_des_graphiques_publiee_telle_quelle`

### `tests/Feature/Filament/RessourcesServiesParPiliqiTest` · `test_chaque_panneau_sert_la_feuille_des_charges_publiee_telle_quelle`

- **Lot** : L01 (repris du code existant, renommé) ; L06 l'adapte aux écrans de la maquette (la règle protégée reste).
- **Groupe** : aucun.
- **Règles protégées** :
  - `ecrans.md` · Aucune page ne charge rien d'un autre site
  - `ecrans.md` · Aucun écran n'utilise une classe de style absente
- **Données de départ** : Aucune donnée : la page de connexion de chaque espace (fournisseur de données :
  établissement `/app/login`, société `/societe/login`, cabinet `/cabinet/login`) ; la feuille écrite à la main
  `resources/css/charges.css` et sa copie publiée par `php artisan filament:assets`.
- **Geste** : `GET` de la page de connexion de l'espace.
- **Résultat attendu** :
  - La page répond 200 et charge la feuille de la page « Charges » depuis PILIQI : `css/app/charges.css`, jamais
    depuis un autre site.
  - La copie publiée `public/css/app/charges.css` est identique à la feuille du dépôt : une feuille changée sans être
    republiée fait échouer le test.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; les pages de connexion
    sont publiques.
- **Tests existants repris** :
  - `tests/Feature/Filament/RessourcesServiesParPiliqiTest.php` · `test_chaque_panneau_sert_la_feuille_des_charges_publiee_telle_quelle`

### `tests/Feature/Filament/RessourcesServiesParPiliqiTest` · `test_chaque_panneau_sert_la_feuille_de_l_arrondi_du_prix_de_vente_publiee_telle_quelle`

- **Lot** : L01 (repris du code existant, renommé) ; L06 l'adapte aux écrans de la maquette (la règle protégée reste).
- **Groupe** : aucun.
- **Règles protégées** :
  - `ecrans.md` · Aucune page ne charge rien d'un autre site
  - `ecrans.md` · Aucun écran n'utilise une classe de style absente
- **Données de départ** : Aucune donnée : la page de connexion de chaque espace (fournisseur de données :
  établissement `/app/login`, société `/societe/login`, cabinet `/cabinet/login`) ; la feuille écrite à la main
  `resources/css/arrondi-du-prix-de-vente.css` et sa copie publiée par `php artisan filament:assets`.
- **Geste** : `GET` de la page de connexion de l'espace.
- **Résultat attendu** :
  - La page répond 200 et charge la feuille de la page « Prix de vente » (essai du barème et tableau d'exemples de la
    formule d'arrondi) depuis PILIQI : `css/app/arrondi-du-prix-de-vente.css`, jamais depuis un autre site.
  - La copie publiée `public/css/app/arrondi-du-prix-de-vente.css` est identique à la feuille du dépôt : une feuille
    changée sans être republiée fait échouer le test.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; les pages de connexion
    sont publiques.
- **Tests existants repris** :
  - `tests/Feature/Filament/RessourcesServiesParPiliqiTest.php` · `test_chaque_panneau_sert_la_feuille_de_l_arrondi_du_prix_de_vente_publiee_telle_quelle`

### `tests/Feature/Filament/RessourcesServiesParPiliqiTest` · `test_chaque_panneau_sert_la_feuille_des_deux_modes_publiee_telle_quelle`

- **Lot** : L01 (repris du code existant, renommé) ; L06 l'adapte aux écrans de la maquette (la règle protégée reste).
- **Groupe** : aucun.
- **Règles protégées** :
  - `ecrans.md` · Aucune page ne charge rien d'un autre site
  - `ecrans.md` · Aucun écran n'utilise une classe de style absente
- **Données de départ** : Aucune donnée : la page de connexion de chaque espace (fournisseur de données :
  établissement `/app/login`, société `/societe/login`, cabinet `/cabinet/login`) ; la feuille écrite à la main
  `resources/css/deux-modes.css` et sa copie publiée par `php artisan filament:assets`.
- **Geste** : `GET` de la page de connexion de l'espace.
- **Résultat attendu** :
  - La page répond 200 et charge la feuille qui rend lisibles, en clair comme en sombre, les textes que Filament écrit
    trop pâles depuis PILIQI : `css/app/deux-modes.css`, jamais depuis un autre site.
  - La copie publiée `public/css/app/deux-modes.css` est identique à la feuille du dépôt : une feuille changée sans
    être republiée fait échouer le test.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; les pages de connexion
    sont publiques.
- **Tests existants repris** :
  - `tests/Feature/Filament/RessourcesServiesParPiliqiTest.php` · `test_chaque_panneau_sert_la_feuille_des_deux_modes_publiee_telle_quelle`

### `tests/Feature/Filament/RessourcesServiesParPiliqiTest` · `test_chaque_panneau_sert_la_feuille_des_releves_de_caisse_publiee_telle_quelle`

- **Lot** : L01 (repris du code existant, renommé) ; L06 l'adapte aux écrans de la maquette (la règle protégée reste).
- **Groupe** : aucun.
- **Règles protégées** :
  - `ecrans.md` · Aucune page ne charge rien d'un autre site
  - `ecrans.md` · Aucun écran n'utilise une classe de style absente
- **Données de départ** : Aucune donnée : la page de connexion de chaque espace (fournisseur de données :
  établissement `/app/login`, société `/societe/login`, cabinet `/cabinet/login`) ; la feuille écrite à la main
  `resources/css/releves-de-caisse.css` et sa copie publiée par `php artisan filament:assets`.
- **Geste** : `GET` de la page de connexion de l'espace.
- **Résultat attendu** :
  - La page répond 200 et charge la feuille de la cellule « Encaissé » des relevés de caisse depuis PILIQI :
    `css/app/releves-de-caisse.css`, jamais depuis un autre site.
  - La copie publiée `public/css/app/releves-de-caisse.css` est identique à la feuille du dépôt : une feuille changée
    sans être republiée fait échouer le test.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; les pages de connexion
    sont publiques.
- **Tests existants repris** :
  - `tests/Feature/Filament/RessourcesServiesParPiliqiTest.php` · `test_chaque_panneau_sert_la_feuille_des_releves_de_caisse_publiee_telle_quelle`

### `tests/Feature/Filament/RessourcesServiesParPiliqiTest` · `test_les_initiales_sont_la_premiere_lettre_des_deux_premiers_mots`

- **Lot** : L01 (repris du code existant, renommé) ; L06 l'adapte aux écrans de la maquette (la règle protégée reste).
- **Groupe** : aucun.
- **Règles protégées** :
  - `ecrans.md` · Aucune page ne charge rien d'un autre site
- **Données de départ** : Des noms de compte (fournisseur de données) : « Alice Martin », « Émilie de Villiers », «
  zoé », «   Jean   Dupont  » (espaces autour et entre), et un nom vide.
- **Geste** : `InitialesDuCompte::initiales($nom)` (l'image des initiales du compte, dessinée par PILIQI, sans aucun
  site tiers).
- **Résultat attendu** :
  - « AM », « ÉD », « Z », « JD », et une chaîne vide pour le nom vide : la première lettre des deux premiers mots, en
    majuscule, accent gardé.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; le calcul ne lit que le
    nom donné.
- **Tests existants repris** :
  - `tests/Feature/Filament/RessourcesServiesParPiliqiTest.php` · `test_les_initiales_sont_la_premiere_lettre_des_deux_premiers_mots`

### `tests/Feature/Qualite/PlafondsDeRequetesTest` · `test_une_page_principale_lit_la_base_autant_de_fois_avec_deux_lignes_ou_huit`

- **Lot** : L01 (repris du code existant, renommé) ; L06 l'adapte aux écrans de la maquette (chaque lot ajoute ses
  pages).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 8. Écrans et gestes : pas de maquette,
- **Données de départ** : Une société validée, son établissement (métropole, calendrier de Paris) et ses comptes, par
  `ouvrirUneSociete()` (la société naît de son inscription, avec son premier établissement) ; son responsable ;
  l'horloge figée ; chaque page principale de l'établissement (fournisseur de données : tableau de bord, ventes,
  paiements, avoirs, clients, produits, factures d'achat, clôtures), remplie de deux lignes, puis de huit
  (`remplir()`).
- **Geste** : `GET` de la page, en comptant les requêtes, avec deux lignes puis avec huit.
- **Résultat attendu** :
  - La page répond 200 les deux fois ; le nombre de requêtes est le même dans les deux cas ; l'échec nomme la page et
    l'écart : aucune requête par ligne.
- **Variantes d'isolation** :
  - Autre établissement : les lignes d'un autre établissement de la société, créées en plus, ne changent ni le nombre
    de requêtes ni la page, qui ne les montre pas.
- **Tests existants repris** :
  - `tests/Feature/Qualite/PlafondsDeRequetesTest.php` · `test_une_page_principale_lit_la_base_autant_de_fois_avec_deux_lignes_ou_huit`

### `tests/Feature/Qualite/PlafondsDeRequetesTest` · `test_la_liste_des_ventes_a_l_export_lit_la_base_autant_de_fois_avec_deux_lignes_ou_huit`

- **Lot** : L01 (repris du code existant, renommé) ; L06 l'adapte aux écrans de la maquette (chaque lot ajoute ses
  pages).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 8. Écrans et gestes : pas de maquette,
- **Données de départ** : Une société validée, son établissement (métropole, calendrier de Paris) et ses comptes, par
  `ouvrirUneSociete()` (la société naît de son inscription, avec son premier établissement) ; son responsable ; un
  client hors de l'Union et un produit ; deux ventes à l'export, puis huit, chacune réglée par virement à son émission
  et en attente de sa preuve de douane.
- **Geste** : `GET` de la liste des ventes, en comptant les requêtes.
- **Résultat attendu** :
  - La page répond 200 et dit « Preuve à fournir » sur chaque vente à l'export (colonne « À faire »).
  - Ce drapeau se lit dans la requête de la liste, jamais facture par facture : le nombre de requêtes est le même dans
    les deux cas ; l'échec nomme la page et l'écart.
- **Variantes d'isolation** :
  - Autre établissement : les ventes à l'export d'un autre établissement ne sont ni lues ni montrées.
- **Tests existants repris** :
  - `tests/Feature/Qualite/PlafondsDeRequetesTest.php` · `test_la_liste_des_ventes_a_l_export_lit_la_base_autant_de_fois_avec_deux_lignes_ou_huit`

### `tests/Feature/Qualite/PlafondsDeRequetesTest` · `test_le_pdf_d_une_facture_lit_la_base_autant_de_fois_avec_deux_lignes_ou_vingt`

- **Lot** : L01 (repris du code existant, renommé) ; L06 l'adapte aux écrans de la maquette (chaque lot ajoute ses
  pages).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 8. Écrans et gestes : pas de maquette,
- **Données de départ** : Une société validée, son établissement (métropole, calendrier de Paris) et ses comptes, par
  `ouvrirUneSociete()` (la société naît de son inscription, avec son premier établissement) ; son responsable ; un
  client et des produits ; une facture émise de deux lignes, puis une de vingt.
- **Geste** : produire le PDF de chaque facture (`FacturePdfGenerator`), en comptant les requêtes.
- **Résultat attendu** :
  - Le PDF lit la base autant de fois avec deux lignes qu'avec vingt, et au plus 40 fois.
- **Variantes d'isolation** :
  - Autre établissement : le PDF ne lit que les données de l'établissement de la facture.
- **Tests existants repris** :
  - `tests/Feature/Qualite/PlafondsDeRequetesTest.php` · `test_le_pdf_d_une_facture_lit_la_base_autant_de_fois_avec_deux_lignes_ou_vingt`

### `tests/Feature/Qualite/PlafondsDeRequetesTest` · `test_une_page_de_la_societe_lit_la_base_autant_de_fois_avec_un_etablissement_ou_trois`

- **Lot** : L01 (repris du code existant, renommé) ; L06 l'adapte aux écrans de la maquette (chaque lot ajoute ses
  pages).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 8. Écrans et gestes : pas de maquette,
- **Données de départ** : Une société validée, son établissement (métropole, calendrier de Paris) et ses comptes, par
  `ouvrirUneSociete()` (la société naît de son inscription, avec son premier établissement), avec un établissement,
  puis trois, chacun avec ses factures à encaisser, ses relevés et ses caisses ouvertes ; le propriétaire, puis un
  administrateur de tous les établissements.
- **Geste** : `GET` du tableau de bord de la société et de « Les caisses », pour chacun, en comptant les requêtes.
- **Résultat attendu** :
  - Chaque page répond 200 et montre le dernier établissement créé ; le nombre de requêtes est le même dans les deux
    cas ; l'échec nomme la page et l'écart.
- **Variantes d'isolation** :
  - Autre société : les établissements d'une autre société ne sont ni lus ni montrés ; un administrateur d'une
    sélection d'établissements ne voit que ceux de sa portée.
- **Tests existants repris** :
  - `tests/Feature/Qualite/PlafondsDeRequetesTest.php` · `test_une_page_de_la_societe_lit_la_base_autant_de_fois_avec_un_magasin_ou_trois`

### `tests/Feature/Qualite/PlafondsDeRequetesTest` · `test_la_page_des_charges_lit_la_base_autant_de_fois_avec_un_etablissement_et_deux_charges_ou_trois_et_vingt`

- **Lot** : L01 (repris du code existant, renommé) ; L06 l'adapte aux écrans de la maquette (chaque lot ajoute ses
  pages).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 8. Écrans et gestes : pas de maquette,
- **Données de départ** : Une société validée, son établissement (métropole, calendrier de Paris) et ses comptes, par
  `ouvrirUneSociete()` (la société naît de son inscription, avec son premier établissement) ; le propriétaire ; un
  établissement et deux charges, puis trois établissements et vingt charges de plusieurs types, réparties entre toute
  la société et ses établissements, déposées par `DeposerUneChargeAction`.
- **Geste** : `GET` de la page « Charges » de l'espace de la société, en comptant les requêtes.
- **Résultat attendu** :
  - La page répond 200 et montre « Ce qui est déjà saisi » (le tableau « type de charge × mois » en une requête, puis
    la liste) ; le nombre de requêtes est le même dans les deux cas ; l'échec nomme la page et l'écart.
- **Variantes d'isolation** :
  - Autre société : les charges d'une autre société ne sont ni lues ni montrées.
- **Tests existants repris** :
  - `tests/Feature/Qualite/PlafondsDeRequetesTest.php` · `test_la_page_des_charges_lit_la_base_autant_de_fois_avec_un_magasin_et_deux_charges_ou_trois_et_vingt`

### `tests/Feature/Qualite/PlafondsDeRequetesTest` · `test_le_tableau_de_bord_du_cabinet_lit_la_base_autant_de_fois_avec_un_client_ou_trois`

- **Lot** : L01 (repris du code existant, renommé) ; L06 l'adapte aux écrans de la maquette (chaque lot ajoute ses
  pages).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 8. Écrans et gestes : pas de maquette,
- **Données de départ** : Une société validée, son établissement (métropole, calendrier de Paris) et ses comptes, par
  `ouvrirUneSociete()` (la société naît de son inscription, avec son premier établissement) ; un cabinet
  (`ouvrirUnCabinet()`) et son propriétaire ; le cabinet lié à un client, puis à trois, chacun avec des factures à
  encaisser dans ses établissements.
- **Geste** : `GET` du tableau de bord du cabinet, en comptant les requêtes.
- **Résultat attendu** :
  - La page répond 200 et montre la raison sociale du dernier client lié ; le nombre de requêtes est le même dans les
    deux cas ; l'échec nomme la page et l'écart.
- **Variantes d'isolation** :
  - Autre société : une société qui n'a pas lié le cabinet n'est ni lue ni montrée ; le cabinet n'ouvre aucun
    établissement de ses clients (A8).
- **Tests existants repris** :
  - `tests/Feature/Qualite/PlafondsDeRequetesTest.php` · `test_le_tableau_de_bord_du_cabinet_lit_la_base_autant_de_fois_avec_un_client_ou_trois`

### `tests/Feature/Qualite/PlafondsDeRequetesTest` · `test_la_grille_des_graphiques_lit_la_base_autant_de_fois_avec_un_etablissement_ou_trois`

- **Lot** : L01 (repris du code existant, renommé) ; L06 l'adapte aux écrans de la maquette (chaque lot ajoute ses
  pages).
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · 8. Écrans et gestes : pas de maquette,
- **Données de départ** : Une société validée, son établissement (métropole, calendrier de Paris) et ses comptes, par
  `ouvrirUneSociete()` (la société naît de son inscription, avec son premier établissement), avec un établissement,
  puis trois ; le propriétaire ; les chiffres clés et la grille de graphiques de chaque écran qui les montre
  (fournisseur de données), les dix-neuf graphiques affichés et la comparaison cochée.
- **Geste** : afficher la grille, en comptant les requêtes, avec un établissement puis trois.
- **Résultat attendu** :
  - La grille montre « CA HT du mois » et « Valeur du stock au coût moyen » ; chaque source se lit au plus une fois
    par page, quel que soit le nombre de cartes : le nombre de requêtes est le même dans les deux cas ; l'échec nomme
    la page et l'écart.
- **Variantes d'isolation** :
  - Autre société : les chiffres d'une autre société ne sont ni lus ni montrés. Le cabinet lié et l'expert-comptable
    déclaré ne voient ni les chiffres clés ni les graphiques de leur client (A11).
- **Tests existants repris** :
  - `tests/Feature/Qualite/PlafondsDeRequetesTest.php` · `test_la_grille_des_graphiques_lit_la_base_autant_de_fois_avec_un_magasin_ou_trois`

### `tests/Unit/CouleursLisiblesTest` · `test_une_palette_garde_ses_teintes_et_change_seulement_les_teintes_400_500_et_600_qui_ne_se_lisent_pas`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `ecrans.md` · Chaque écran, chaque fenêtre, chaque menu déroulant ouvert,
  - `ecrans.md` · Le gris des écrans est le gris «
- **Données de départ** : Les palettes des espaces : `Color::Emerald` (société) et `Color::Indigo` (établissement),
  passées à `CouleursLisibles`.
- **Geste** : rendre les palettes lisibles.
- **Résultat attendu** :
  - Chaque palette garde ses onze teintes (50 à 950).
  - Vert : 500 et 600 deviennent `Emerald[700]`, 400 reste `Emerald[400]` ; indigo : 500 et 600 deviennent
    `Indigo[600]`, 400 devient `Indigo[300]`.
  - Les autres teintes ne changent pas (`Emerald[50]`, `Emerald[700]`).
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; les couleurs sont
    celles de toutes les pages.
- **Tests existants repris** :
  - `tests/Unit/CouleursLisiblesTest.php` · `test_une_palette_garde_ses_teintes_et_change_seulement_les_teintes_400_500_et_600_qui_ne_se_lisent_pas`

### `tests/Unit/RelaisDuProtocoleDePlaywrightTest` · `test_le_delai_des_parametres_est_recopie_dans_les_metadonnees_sans_rien_changer_d_autre`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · Tests : PHPUnit pour les tests Feature et
  - `CLAUDE.md` · 3. Tests : Claude ne lance aucun test
- **Données de départ** : Un appel `click` du module browser de Pest, avec `params.timeout` à 15 000 et un sélecteur
  `#ok`, sans métadonnées.
- **Geste** : `RelaisDuProtocoleDePlaywright::adapter($appel)`.
- **Résultat attendu** :
  - Le délai est recopié dans `metadata.timeout`, là où le serveur de Playwright 1.62 et suivants le lit ; le reste de
    l'appel est identique, octet pour octet.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; le relais ne lit que
    les messages du protocole.
- **Tests existants repris** :
  - `tests/Unit/RelaisDuProtocoleDePlaywrightTest.php` · `test_le_delai_des_parametres_est_recopie_dans_les_metadonnees_sans_rien_changer_d_autre`

### `tests/Unit/RelaisDuProtocoleDePlaywrightTest` · `test_un_delai_en_nombre_a_virgule_se_recopie_dans_des_metadonnees_deja_remplies`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · Tests : PHPUnit pour les tests Feature et
  - `CLAUDE.md` · 3. Tests : Claude ne lance aucun test
- **Données de départ** : Un appel `goto` avec `params.timeout` à 2 500,5 et des métadonnées déjà remplies.
- **Geste** : `RelaisDuProtocoleDePlaywright::adapter($appel)`.
- **Résultat attendu** :
  - Le délai 2500.5 s'ajoute aux métadonnées existantes, gardées telles quelles.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; le relais ne lit que
    les messages du protocole.
- **Tests existants repris** :
  - `tests/Unit/RelaisDuProtocoleDePlaywrightTest.php` · `test_un_delai_en_nombre_a_virgule_se_recopie_dans_des_metadonnees_deja_remplies`

### `tests/Unit/RelaisDuProtocoleDePlaywrightTest` · `test_un_delai_deja_dans_les_metadonnees_n_est_pas_remplace`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · Tests : PHPUnit pour les tests Feature et
  - `CLAUDE.md` · 3. Tests : Claude ne lance aucun test
- **Données de départ** : Un appel qui a déjà `metadata.timeout`.
- **Geste** : `RelaisDuProtocoleDePlaywright::adapter($appel)`.
- **Résultat attendu** :
  - L'appel est rendu tel quel.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; le relais ne lit que
    les messages du protocole.
- **Tests existants repris** :
  - `tests/Unit/RelaisDuProtocoleDePlaywrightTest.php` · `test_un_delai_deja_dans_les_metadonnees_n_est_pas_remplace`

### `tests/Unit/RelaisDuProtocoleDePlaywrightTest` · `test_un_message_qui_n_a_rien_a_adapter_reste_tel_quel`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · Tests : PHPUnit pour les tests Feature et
  - `CLAUDE.md` · 3. Tests : Claude ne lance aucun test
- **Données de départ** : Des messages sans délai ni fichier (fournisseur de données).
- **Geste** : `RelaisDuProtocoleDePlaywright::adapter($message)`.
- **Résultat attendu** :
  - Chaque message est rendu tel quel.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; le relais ne lit que
    les messages du protocole.
- **Tests existants repris** :
  - `tests/Unit/RelaisDuProtocoleDePlaywrightTest.php` · `test_un_message_qui_n_a_rien_a_adapter_reste_tel_quel`

### `tests/Unit/RelaisDuProtocoleDePlaywrightTest` · `test_les_fichiers_d_un_champ_de_fichier_partent_par_leur_nom_et_leur_contenu`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · Tests : PHPUnit pour les tests Feature et
  - `CLAUDE.md` · 3. Tests : Claude ne lance aucun test
- **Données de départ** : Un appel `setInputFiles` qui donne des chemins de fichiers d'un dossier d'essai.
- **Geste** : `RelaisDuProtocoleDePlaywright::adapter($appel)`.
- **Résultat attendu** :
  - Chaque fichier part par son nom, son type et son contenu en base64 (`payloads`), au lieu de son chemin ; le délai
    est dans les métadonnées.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; le relais ne lit que
    les messages du protocole.
- **Tests existants repris** :
  - `tests/Unit/RelaisDuProtocoleDePlaywrightTest.php` · `test_les_fichiers_d_un_champ_de_fichier_partent_par_leur_nom_et_leur_contenu`

### `tests/Unit/RelaisDuProtocoleDePlaywrightTest` · `test_un_fichier_qui_n_existe_pas_est_refuse_en_le_nommant`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · Tests : PHPUnit pour les tests Feature et
  - `CLAUDE.md` · 3. Tests : Claude ne lance aucun test
- **Données de départ** : Un appel `setInputFiles` qui donne `absent.pdf`, absent du dossier d'essai.
- **Geste** : `RelaisDuProtocoleDePlaywright::adapter($appel)`.
- **Résultat attendu** :
  - Refus : `RuntimeException`, message « <dossier>/absent.pdf n'existe pas ou ne se lit pas ».
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; le relais ne lit que
    les messages du protocole.
- **Tests existants repris** :
  - `tests/Unit/RelaisDuProtocoleDePlaywrightTest.php` · `test_un_fichier_qui_n_existe_pas_est_refuse_en_le_nommant`

### `tests/Unit/RelaisDuProtocoleDePlaywrightTest` · `test_le_relais_envoie_l_appel_adapte_et_laisse_passer_le_reste`

- **Lot** : L01 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · Tests : PHPUnit pour les tests Feature et
  - `CLAUDE.md` · 3. Tests : Claude ne lance aucun test
- **Données de départ** : Une connexion simulée au serveur de Playwright.
- **Geste** : passer par le relais un appel à adapter, puis un message à laisser passer.
- **Résultat attendu** :
  - La connexion reçoit une fois l'appel adapté et une fois le message tel quel ; rien d'autre n'est envoyé.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; le relais ne lit que
    les messages du protocole.
- **Tests existants repris** :
  - `tests/Unit/RelaisDuProtocoleDePlaywrightTest.php` · `test_le_relais_envoie_l_appel_adapte_et_laisse_passer_le_reste`

### `tests/Unit/SaisieDecimaleTest` · `test_une_notation_scientifique_se_lit_par_son_ecriture_decimale`

- **Lot** : L16 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `prix-et-tva.md` · Les montants se calculent en centimes entiers, et
  - `CLAUDE.md` · Les montants se calculent en centimes entiers, et
- **Données de départ** : Des notations scientifiques (fournisseur de données) : « 1e3 », « -2.5E1 », « 8.325e0 ».
- **Geste** : `SaisieDecimale::enCentiemes($saisie)`.
- **Résultat attendu** :
  - 100000, -2500, 833 : la notation se lit par son écriture décimale, arrondie une fois au centième (le demi-centième
    au centième supérieur).
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; la lecture ne dépend
    que de la saisie.
- **Tests existants repris** :
  - `tests/Unit/SaisieDecimaleTest.php` · `test_une_notation_scientifique_se_lit_par_son_ecriture_decimale`

### `tests/Unit/SaisieDecimaleTest` · `test_une_notation_scientifique_garde_toutes_ses_decimales`

- **Lot** : L16 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `prix-et-tva.md` · Les montants se calculent en centimes entiers, et
  - `CLAUDE.md` · Les montants se calculent en centimes entiers, et
- **Données de départ** : « 8.3249996e0 », « 1.23456e-1 », et un montant ou un prix d'achat écrit avec une décimale de
  trop.
- **Geste** : `enCentiemes()`, `enMillioniemes()`, `montantAuCentime()`.
- **Résultat attendu** :
  - 832 (sous le demi-centième, sans arrondi préalable), 123456 ; la décimale de trop est refusée, jamais arrondie.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; la lecture ne dépend
    que de la saisie.
- **Tests existants repris** :
  - `tests/Unit/SaisieDecimaleTest.php` · `test_une_notation_scientifique_garde_toutes_ses_decimales`

### `tests/Unit/SaisieDecimaleTest` · `test_un_flottant_se_lit_par_son_ecriture_la_plus_courte_et_s_arrondit_une_seule_fois`

- **Lot** : L16 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `prix-et-tva.md` · Les montants se calculent en centimes entiers, et
  - `CLAUDE.md` · Les montants se calculent en centimes entiers, et
- **Données de départ** : Des flottants (fournisseur de données) : 8.3249996, 12.3449999, 0.0049999652, 8.325, 0.1 +
  0.2, -2.5, 25.0, 1.5e-7.
- **Geste** : `SaisieDecimale::enCentiemes($saisie)`.
- **Résultat attendu** :
  - 832, 1234, 0, 833, 30, -250, 2500, 0 : chacun se lit par son écriture la plus courte et s'arrondit une seule fois.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; la lecture ne dépend
    que de la saisie.
- **Tests existants repris** :
  - `tests/Unit/SaisieDecimaleTest.php` · `test_un_flottant_se_lit_par_son_ecriture_la_plus_courte_et_s_arrondit_une_seule_fois`

### `tests/Unit/SaisieDecimaleTest` · `test_un_montant_et_un_prix_d_achat_en_flottant_se_lisent_a_leur_derniere_decimale`

- **Lot** : L16 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `prix-et-tva.md` · Les montants se calculent en centimes entiers, et
  - `CLAUDE.md` · Les montants se calculent en centimes entiers, et
- **Données de départ** : Des flottants : 6.5, 0.123456 ; 6.005, 6.0000001 et 0.1 + 0.2 comme montants ; 0.1234567
  comme prix d'achat.
- **Geste** : `montantAuCentime()` et `enMillioniemes()`.
- **Résultat attendu** :
  - 650 et 123456.
  - Refus `SaisieDecimale::REFUS_MONTANT_TROP_PRECIS` pour 6.005, 6.0000001 et 0.1 + 0.2 (qui s'écrit
    0.30000000000000004) ; refus `REFUS_PRIX_D_ACHAT_TROP_PRECIS` pour 0.1234567 : jamais arrondis en silence.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; la lecture ne dépend
    que de la saisie.
- **Tests existants repris** :
  - `tests/Unit/SaisieDecimaleTest.php` · `test_un_montant_et_un_prix_d_achat_en_flottant_se_lisent_a_leur_derniere_decimale`

### `tests/Unit/SaisieDecimaleTest` · `test_la_borne_du_calcul_se_compte_apres_l_arrondi`

- **Lot** : L16 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `prix-et-tva.md` · Les montants se calculent en centimes entiers, et
  - `CLAUDE.md` · Les montants se calculent en centimes entiers, et
- **Données de départ** : « 999999999999.99 », « 999999999999.994 », « -999999999999.99 », « 999999999999.995 ».
- **Geste** : `montantAuCentime()` et `enCentiemes()`.
- **Résultat attendu** :
  - 99 999 999 999 999 centimes pour les deux premiers, -99 999 999 999 999 pour le troisième (999 999 999 999,99 €,
    le plus grand montant que douze chiffres entiers écrivent, sous la borne du calcul).
  - Le dernier, que son demi-centième porte au-delà de la borne une fois arrondi, est refusé :
    `InvalidArgumentException('Montant hors limites.')`.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; la lecture ne dépend
    que de la saisie.
- **Tests existants repris** :
  - `tests/Unit/SaisieDecimaleTest.php` · `test_la_borne_du_calcul_se_compte_apres_l_arrondi`

### `tests/Unit/SaisieDecimaleTest` · `test_une_saisie_se_lit_exactement_quelle_que_soit_son_ecriture`

- **Lot** : L16 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `prix-et-tva.md` · Les montants se calculent en centimes entiers, et
  - `CLAUDE.md` · Les montants se calculent en centimes entiers, et
- **Données de départ** : 25, « 0.05 », « 0000000000001.50 », « 0.1234 », « 123456789012.345678 » entouré d'espaces ;
  null, [], « douze », « 12,50 ».
- **Geste** : `enCentiemes()`, `enMillioniemes()`, `montantAuCentime()`.
- **Résultat attendu** :
  - 2500, 5, 150, 123400, 123456789012345678 : un entier compte des unités entières, des zéros de tête et des espaces
    autour ne changent rien, même pour un prix à six décimales qu'un flottant ne garderait pas exact.
  - Refus : « Nombre illisible. » pour null et [], « « douze » n'est pas un nombre. », « « 12,50 » n'est pas un
    nombre. ».
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; la lecture ne dépend
    que de la saisie.
- **Tests existants repris** :
  - `tests/Unit/SaisieDecimaleTest.php` · `test_une_saisie_se_lit_exactement_quelle_que_soit_son_ecriture`

### `tests/Unit/SaisieDecimaleTest` · `test_un_montant_et_un_prix_d_achat_se_lisent_a_leur_derniere_decimale`

- **Lot** : L16 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `prix-et-tva.md` · Les montants se calculent en centimes entiers, et
  - `CLAUDE.md` · Les montants se calculent en centimes entiers, et
- **Données de départ** : « 6.5 », « 0.50 », « 6.050 », « 6.000 », « 0.1234560 » ; « 6.005 » comme montant, «
  0.1234567 » comme prix d'achat.
- **Geste** : `montantAuCentime()` et `enMillioniemes()`.
- **Résultat attendu** :
  - 650, 50, 605, 600, 123456 : des zéros après la dernière décimale ne comptent pas.
  - Refus `REFUS_MONTANT_TROP_PRECIS` pour « 6.005 », `REFUS_PRIX_D_ACHAT_TROP_PRECIS` pour « 0.1234567 » : un chiffre
    de plus est refusé, jamais arrondi.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; la lecture ne dépend
    que de la saisie.
- **Tests existants repris** :
  - `tests/Unit/SaisieDecimaleTest.php` · `test_un_montant_et_un_prix_d_achat_se_lisent_a_leur_derniere_decimale`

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

### `tests/Unit/EntetesDeConfianceTest` · `test_un_nombre_hors_du_masque_est_refuse`

- **Lot** : L06 (repris du code existant tel quel).
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · Avant la mise en production : hébergement en
  - `CLAUDE.md` · 7. Types : jamais de `@var`, `@phpstan-var` ni
- **Données de départ** : Les nombres hors du masque des six en-têtes de confiance que Symfony connaît (fournisseur de
  données) : -1, et 64, au-delà des six en-têtes.
- **Geste** : `EntetesDeConfiance::masque($entetes)`.
- **Résultat attendu** :
  - Refus : `InvalidArgumentException`, message `sprintf(EntetesDeConfiance::REFUS, $entetes)` ; jamais un masque
    accepté hors de 0 à 63.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; le réglage du
    mandataire est commun au serveur.
- **Tests existants repris** :
  - `tests/Unit/EntetesDeConfianceTest.php` · `test_un_nombre_hors_du_masque_est_refuse`

### `tests/Feature/Providers/FournisseursExternesServiceProviderTest` · `test_aucun_pilote_factice_n_est_accepte_en_production`

- **Lot** : L01 (repris du code existant, renommé) ; L09 garde le câblage de chaque fournisseur (vérification de la
  société).
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · Avant la mise en production : hébergement en
- **Données de départ** : L'application en environnement de production, chaque fournisseur externe réglé sur son
  pilote factice (répertoire Sirene, RNE, VIES, envoi recommandé, annuaire de l'Ordre, SUPER PDP, antivirus).
- **Geste** : démarrer le fournisseur de services qui câble les fournisseurs externes.
- **Résultat attendu** :
  - Refus : `RuntimeException`, qui nomme chaque fournisseur factice de la liste unique ; PILIQI ne démarre pas en
    production avec un seul faux. La part du site de démonstration sort de l'assertion (A9).
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; le câblage est commun à
    toutes les sociétés.
- **Tests existants repris** :
  - `tests/Feature/Providers/FournisseursExternesServiceProviderTest.php` · `test_aucun_pilote_factice_n_est_accepte_en_production`

### `tests/Feature/Providers/FournisseursExternesServiceProviderTest` · `test_chaque_fournisseur_suit_son_pilote_et_un_pilote_inconnu_est_refuse`

- **Lot** : L01 (repris du code existant, renommé) ; L09 garde le câblage de chaque fournisseur (vérification de la
  société).
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · Avant la mise en production : hébergement en
- **Données de départ** : Chaque contrat de fournisseur externe et ses pilotes réglés tour à tour ; un pilote inconnu.
- **Geste** : résoudre chaque contrat par le conteneur.
- **Résultat attendu** :
  - Chaque contrat se résout selon son pilote (`RepertoireSirene` → `InseeSirene`, `RegistreNationalDesEntreprises` →
    `InpiRne`, et les autres).
  - Un pilote inconnu fait échouer la résolution, au lieu de choisir un fournisseur au hasard.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; le câblage est commun à
    toutes les sociétés.
- **Tests existants repris** :
  - `tests/Feature/Providers/FournisseursExternesServiceProviderTest.php` · `test_chaque_fournisseur_suit_son_pilote_et_un_pilote_inconnu_est_refuse`

### `tests/Feature/Providers/FournisseursExternesServiceProviderTest` · `test_la_plateforme_agreee_suit_son_pilote`

- **Lot** : L01 (repris du code existant, renommé) ; L09 garde le câblage de chaque fournisseur (vérification de la
  société).
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · Avant la mise en production : hébergement en
- **Données de départ** : Le contrat de la plateforme agréée (`PdpGatewayInterface`), pilote factice en test ; un
  pilote inconnu.
- **Geste** : résoudre le contrat deux fois, puis avec le pilote inconnu.
- **Résultat attendu** :
  - En test, la passerelle factice (`FakePdpGateway`), la même instance à chaque résolution ; jamais en production ;
    un pilote inconnu est refusé.
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; le câblage est commun à
    toutes les sociétés.
- **Tests existants repris** :
  - `tests/Feature/Providers/FournisseursExternesServiceProviderTest.php` · `test_la_plateforme_agreee_suit_son_pilote`

### `tests/Feature/Providers/FournisseursExternesServiceProviderTest` · `test_vies_suit_son_pilote_et_le_faux_ne_joint_jamais_l_exterieur`

- **Lot** : L01 (repris du code existant, renommé) ; L09 garde le câblage de chaque fournisseur (vérification de la
  société).
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · Avant la mise en production : hébergement en
- **Données de départ** : Le contrat `ServiceVies` réglé sur le vrai service (simulé par les tests), puis sur le faux
  (développement) ; toute requête HTTP vers l'extérieur interdite.
- **Geste** : résoudre le contrat ; avec le faux, vérifier un n° de TVA de l'Union, puis un n° hors de l'Union.
- **Résultat attendu** :
  - Le vrai pilote rend `ClientVies`, le faux `FauxVies`.
  - Le faux dit valide le n° de l'Union sans aucune requête, et refuse, comme le vrai, le n° hors de l'Union. La part
    du semis et du site de démonstration sort de l'assertion (A9, R6).
- **Variantes d'isolation** :
  - sans objet : le test ne lit ni n'écrit aucune donnée d'une société ni d'un établissement ; le câblage est commun à
    toutes les sociétés.
- **Tests existants repris** :
  - `tests/Feature/Providers/FournisseursExternesServiceProviderTest.php` · `test_vies_suit_son_pilote_et_le_faux_ne_joint_jamais_l_exterieur`
