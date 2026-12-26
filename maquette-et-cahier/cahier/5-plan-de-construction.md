# Plan de construction du nouveau PILIQI

Ce plan construit PILIQI de A à Z, lot par lot, à partir de son code existant (décision de l'éditeur) : ce qui est fait et suit la maquette se garde, avec ses tests ; ce qui diffère s'adapte ; ce qui manque s'ajoute ; seuls se retirent le site de démonstration du code existant et le semis (décision de l'éditeur, protocole, point 6). Il s'appuie sur la maquette (`ECRANS.md`, `COMPTES.md`, `REPRODUIRE.md`), sur le cahier (`cahier/1` à `cahier/4`), sur l'état des lieux du code existant (`cahier/8-reprise-du-code-existant/`) et sur les règles de `.claude/rules/`. Chaque lot dit ce qu'il garde, adapte, remplace, retire et ajoute du code existant (« Code existant »), puis l'état qu'il atteint (« Ce que le lot écrit »).

## 1. Principes

### 1.1 Ce qui prime

1. Le protocole de rigueur de `CLAUDE.md` (points 1 à 10) prime sur tout, ce plan compris.
2. Viennent ensuite les règles de `.claude/rules/`, où chaque règle s'écrit une seule fois.
3. Viennent enfin les documents de travail : le cahier, ce plan et la maquette, dont les écrans acceptés font foi pour l'aspect. Un écran, une table ou un lot qui contredit une règle se corrige.
4. Une contradiction entre deux règles, ou un point qu'aucune règle ne tranche, se soumet à l'éditeur avant le lot qu'il touche (marque « Entrée », 1.5).

### 1.2 Partir du code existant

- PILIQI part de son code existant, là où il s'est arrêté (décision de l'éditeur). Ce qui est fait et suit la maquette se garde, avec ses tests. Ce qui diffère s'adapte : les écrans comme ceux de la maquette, « établissement » partout, la structure société → établissements → membres, les règles nouvelles. Ce qui manque s'ajoute. Seuls se retirent le site de démonstration du code existant, la démonstration étant la maquette (« Démonstration : la maquette, réservée aux sociétés inscrites »), et le semis (décision de l'éditeur, protocole, point 6).
- `cahier/8-reprise-du-code-existant/` dit, fichier par fichier, ce que devient chaque fichier du dépôt (garder, adapter, remplacer, retirer), dans quel lot, et ce qui change. Sa liste de référence est figée dans `cahier/8-reprise-du-code-existant/0-liste-de-reference.txt` : les 2109 chemins du code existant, triés, sous un en-tête qui dit le commit du code d'où ils viennent (`860014ae`). Le contrôle C17 de la maquette vérifie que chaque chemin de cette liste a exactement une ligne dans `cahier/8`, et que chaque chemin cité par `cahier/8` est dans la liste ; tant que le code n'a pas commencé (constante `LE_CODE_A_COMMENCE` de `maquette/outils/verifier.py`), il vérifie aussi que `git ls-files` donne exactement la liste figée. Chaque lot de la partie 3 en tire sa partie « Code existant ».
- « Ce que le lot écrit » décrit l'état que le lot atteint. Le lot part du fichier existant que `cahier/8` lui donne, et n'écrit de neuf que ce qui manque.
- Chaque test existant se reprend avec toutes ses assertions. Un test d'une règle qui a changé s'adapte à la règle nouvelle, jamais en s'affaiblissant (protocole, points 3 et 4). `cahier/7-tests-de-piliqi/tests-existants/` décrit chaque fichier de test existant, méthode par méthode et assertion par assertion.
- Une règle, la maquette ou le cahier qui contredit le code existant l'emporte : le code s'adapte. Le code existant ne tranche jamais un point que les règles laissent ouvert : ce point se soumet à l'éditeur (1.1, point 4).
- L01 fait la reprise préalable, que tous les lots suivants supposent : le retrait de l'ancien site de démonstration, le retrait du semis, le renommage « magasin » → « établissement » de tout le dépôt, le contexte actif sous son nom (`ContexteActif`), et l'outillage de la partie 2. Au début du code, L01 passe `LE_CODE_A_COMMENCE` à `True` : la comparaison de la liste figée à `git ls-files` s'arrête, et chaque lot coche ensuite dans `cahier/8` les fichiers qu'il a traités. Chaque autre changement se fait dans le lot qui le demande. Un fichier retiré par un autre lot perd ses renvois dans ce même lot. La CI de chaque lot reste verte (protocole, point 3).
- Le code existant d'un lot plus loin dans l'ordre reste en place, renommé par L01, et ses tests restent verts jusqu'à ce lot.
- L'ordre des lots de la partie 3 ne change pas pour la reprise. La reprise préalable tient tout entière dans L01, qui vient déjà en premier. Le code existant des lots suivants ne fait qu'avancer une partie de leur travail.
- Le code ne commence que quand l'éditeur dit « commence à créer le code ». Ensuite, les lots se codent dans l'ordre de la partie 3, sans rien demander à l'éditeur.
- Une question qui reste à l'éditeur est une condition d'entrée d'un lot, écrite dans ce plan (marques de 1.5). Un lot dont une condition d'entrée manque ne commence pas. Le lot suivant dont les dépendances sont faites passe avant lui.
- Deux types de société, « Entreprise » et « Cabinet d'expertise comptable » ; six activités cochées par établissement ; le propriétaire vend, facture et encaisse d'office dans chaque établissement de sa société (dans un cabinet, il y facture, sans caisse personnelle) ; un article fabriqué ou préparé par l'entreprise se vend comme un bien, sans stock suivi ; un cabinet ne travaille et ne facture qu'avec ses clients liés (décision de l'éditeur ; « Société et établissements », « Comptes et équipe », « Clients, produits, fournisseurs », « Cabinets d'expertise comptable, suite »).
- « Établissement » remplace l'ancien mot partout : tables (`etablissements`, `etablissements_cabinet`), colonnes (`etablissement_id`), traits et scopes (`BelongsToEtablissement`, `EtablissementScope`), locataire du panneau `app` (`Etablissement`), routes, textes des écrans, messages, tests et commentaires. L01 fait ce renommage dans tout le dépôt. L'ancien mot ne s'écrit plus nulle part.
- Une table se cite sous le nom de sa fiche de `cahier/2`, jamais sous un autre nom ; les tables d'un lot sont celles de 3.2.

### 1.3 Ce que chaque lot respecte toujours

- **Isolation** (protocole, point 2 ; « Tables de la base » ; « Isolation des sociétés et des établissements, lectures permises hors portée ») :
  - quatre niveaux (site, société, établissement, lien) et six portées (`cahier/3`, « Le socle ») ;
  - toute référence entre tables d'établissement par une clé composée (`etablissement_id`, …) vers une unicité (`etablissement_id`, `id`) ; vers une fiche de la société (un fournisseur), par (`societe_id`, …) vers (`societe_id`, `id`) ;
  - toute unicité limitée à l'établissement ou à la société, hors la liste fermée du protocole ;
  - jamais `etablissement_id` ni `societe_id` dans `$fillable` ;
  - toute action relit sous verrou la fiche qu'elle reçoit, dans l'établissement ou la société actifs ;
  - toute requête qui contourne un scope filtre explicitement et figure dans la liste fermée des lectures permises (« Isolation des sociétés et des établissements, lectures permises hors portée », « Seules lectures permises ») ;
  - aucun écran ni aucun message ne laisse deviner un autre établissement ni une autre société.
- **Montants** : centimes entiers, TVA calculée une seule fois, ligne par ligne, depuis le TTC (« Prix et TVA des ventes », « Calcul d'une vente ») ; aucun total par une somme de la base sur une colonne décimale ; rien ne se recalcule ensuite.
- **Base** : une seule migration de création par table, avec son schéma final ; jamais de migration de reprise (S121) ; la base se recrée sur le poste par `php artisan migrate:fresh`.
- **Semis** : supprimé (décision de l'éditeur, protocole, point 6). L01 retire tout le semis : `database/seeders/` (dont `DatabaseSeeder.php` et `SemisComplet`), ce qui ne sert qu'à lui (`SemisEnCours`), ses tests du groupe `semis`, la tâche « Semis complet » de la CI et le groupe `semis` de `phpunit.xml`, dans un commit à part. Aucun lot ne recrée de semis : une table se remplit par les gestes de l'écran, ou, dans les tests, par les fabriques (`database/factories/`, qui restent). La vérification de l'isolation de toute la base (`app:verifier-isolation`), par Laravel et par SQL, reste : elle existe déjà, chaque lot qui crée ou change une table la tient à jour, et elle tourne chaque nuit, en production comme en développement, en prévenant l'éditeur au moindre problème. Un test du dépôt vérifie qu'il ne reste aucun semis (`tests-generaux.md`, `test_aucun_semis`).
- **Tests** : Claude ne lance aucun test sur le poste. Avant le commit, seuls Pint (`vendor/bin/pint --dirty --format agent`) et Larastan (`vendor/bin/phpstan analyse --no-progress --memory-limit=3G`) se lancent. La CI de GitHub passe tous les tests, à chaque envoi. Un lot n'est fait que quand sa CI est verte.
- **CI rouge** : chaque lot lit la CI de la tête poussée, toutes ses courses, à son début et avant son commit. Rouge à cause du code de PILIQI, il corrige la cause de chaque échec dans un commit à part, « Réparation de la CI rouge de <commit> », envoyé avec le lot. Jamais un test affaibli, sauté ni supprimé. Avant la mise en production, l'échec de la tâche « Audit des dépendances » ne bloque rien : le compte rendu le signale en une ligne.
- **Types** : jamais de `@var`, `@phpstan-var` ni `@psalm-var` hors d'une déclaration de propriété ou de constante ; jamais de `@phpstan-ignore` ni d'`ignoreErrors` (protocole, point 7).
- **Écrans** : chaque écran de la maquette se reproduit comme son image (`REPRODUIRE.md` ; « Écrans », « Images des écrans »). Un écran dont PILIQI a besoin et que la maquette ne montre pas attend son image (marque « Attend l'écran de la maquette »). Un geste qui ne change que l'affichage de données déjà présentes n'appelle jamais le serveur, et son test en navigateur compte zéro requête. Tout geste qui appelle le serveur change des données retenues, et le compte rendu du lot le dit (« Écrans », « Un geste d'écran qui ne change que l'affichage »).
- **Lois** : le code de fiscalité, de finances et de TVA suit les lois en vigueur, cherchées sur Légifrance, le BOFiP et impots.gouv.fr. Une loi à venir déjà publiée s'applique d'elle-même à sa date. La TVA passe au CIBS le 01/01/2027 (`LOIS-S10-S26.md`, « Ce qui vaut pour tous les points »).
- **Agents** (protocole, point 9) : les modèles et l'effort de « Organisation du travail », dont le relecteur TVA et caisse et le relecteur de l'isolation pour chaque lot qui touche l'argent, la TVA, la caisse sécurisée ou l'isolation.
- **Sauvegarde** : chaque lot se code dans la copie de travail `lot/<nom>`. Après chaque étape du lot, et au moins toutes les heures, `notes/installation/sauvegarder.sh` pousse le travail en cours sur `claude/sauvegarde-<nom>` (« [skip ci] »), supprimée quand le lot est fusionné.

### 1.4 Les étapes de chaque lot

Elles reprennent « De A à Z » de `cahier/3` ; aucune ne remplit la base par un semis (1.3). Chaque étape part du code existant que la partie « Code existant » du lot désigne : « écrire » y veut dire adapter le fichier existant quand `cahier/8` en donne un, et l'écrire sinon.

1. Lire la feuille de route, le fichier de règles de chaque thème du lot en entier, les parties du cahier citées, les écrans cités dans la maquette, les lignes du lot dans `cahier/8-reprise-du-code-existant/` et les fichiers qu'elles citent, les fichiers de `cahier/7-tests-de-piliqi/tests-existants/` des tests existants du lot, et la CI de la tête poussée.
2. Écrire chaque migration : colonnes, clés composées, unicités limitées, contraintes CHECK, index partiels, gardes en base posées par `DeclencheursDeProtection`, chaque fonction de garde avec son `search_path` fixé.
3. Inscrire la portée, les références et les gardes de chaque table dans `ReglesDIsolation`.
4. Écrire les énumérations (`app/Domain/<Domaine>/Enums`).
5. Écrire les modèles : `BelongsToEtablissement` ou `BelongsToSociete`, casts (`Instant`, `JourCivil`, montants en entiers), auteurs au nom figé (`FigeLeNomDeSesAuteurs`), relations typées, clé de route `uuid`.
6. Ajouter chaque autorisation : une constante dans `PermissionRegistry`, sa ligne du référentiel par la migration de création du référentiel.
7. Écrire chaque action : une transaction, l'établissement ou la société relus sous verrou, l'auteur contrôlé sous verrou, la fiche reçue relue, le jeton de la demande quand le geste en porte un.
8. Écrire chaque policy : elle compare d'abord l'établissement ou la société, strictement, puis l'autorisation.
9. Écrire chaque écran Filament, dans son panneau : il appelle l'action et n'écrit jamais lui-même.
10. Écrire chaque lecture du cabinet, par `AccesDesCabinets`, filtrée par le lien, jamais par le scope du client.
11. Mettre à jour `app:verifier-isolation` (contrôles de la table, de ses références et de ses gardes).
12. Adapter les tests existants du lot comme le disent leurs fichiers de `cahier/7-tests-de-piliqi/tests-existants/`, chacun avec toutes ses assertions, puis écrire les tests de la liste du lot qu'ils ne portent pas.
13. Lancer Pint et Larastan ; commit ; envoi ; relecture adversariale (Opus) ; corrections ; CI verte.
14. Compte rendu : ce qui est fait, chaque geste qui appelle le serveur et les données qu'il retient, la ligne « Audit des dépendances » s'il y a lieu, la case cochée dans `.claude/feuille-de-route.md` quand l'étape de la feuille de route est entièrement faite.

### 1.5 Les marques

Trois marques, toujours écrites de la même façon, disent ce qui attend autre chose que le code. Une règle marquée « (décision de Claude, option recommandée) » n'attend rien : le lot la code telle qu'elle est écrite.

- **« Entrée : »** une condition à remplir avant que le lot commence (les fiches de ses tables, une réponse de l'éditeur).
- **« Attend l'écran de la maquette : »** un écran nécessaire que la maquette ne montre pas encore. Le lot code tout le reste ; l'écran se code dès que son image est dans la maquette, dans le même lot s'il n'est pas encore fusionné, sinon dans un lot de reprise au même nom suivi de « bis ».
- **« Attend le choix de l'éditeur : »** un service extérieur ou un outil que l'éditeur choisit (S60, S115, S116, S117). Le lot code l'interface et sa fausse implémentation de test ; l'adaptateur réel se code dans le lot qui porte la marque, une fois le choix fait.

### 1.6 Comment ce plan cite ses sources

- Une règle : son numéro (`PTV38`), que `grep -rn "\[PTV38\]" .claude/rules` trouve.
- Le cahier : `cahier/1` § (numéro de section), EF-Mxx-nn et RG-Mxx-nn ; `cahier/2`, le nom de la table ; `cahier/3`, titre de section ; `cahier/4`, LP1 à LP3.
- Un écran : son numéro d'`ECRANS.md`, sa clé de route de la maquette (`v`, `t`, `x`) et les comptes de `COMPTES.md` qui le voient.
- Une décision : S<n> de `CONTRADICTIONS.md` ; Q1 à Q5 pour les réponses de l'éditeur ; les points de loi S10 à S26 de `LOIS-S10-S26.md`.
- L'étude des types d'activité : TA, pour `ETUDE-TYPES-D-ACTIVITE.md`, acceptée par l'éditeur avec son point (D1 à D15) ou sa partie (3 à 7).
- Un scénario de recette : R01 à R37 de `cahier/1` § 33.

## 2. Socle technique

### 2.1 Le dépôt existant

- Branche du premier lot : `lot/socle`, partie de la branche principale.
- Le dépôt garde son code : Laravel 13, Filament 3 (Filament 5 dès L01, S256), les trois panneaux, les domaines, les migrations, les fabriques et les tests existants (`cahier/8-reprise-du-code-existant/`).
- L01 en retire l'ancien site de démonstration, comme le veut « Démonstration : la maquette, réservée aux sociétés inscrites » (« le premier lot du code supprime ce site ») : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions. Il le fait dans un commit à part, « Retrait de l'ancien site de démonstration ».
- L01 en retire aussi le semis (1.3), dans un autre commit à part, « Retrait du semis » : `database/seeders/`, `app/Console/SemisEnCours.php`, les tests du groupe `semis` (`DatabaseSeederTest`, `SemisCompletTest`, `SemisAchatDUnMoisAVenirTest`, `DonneesSemeesTest`) et le test de `PlanificateurTest` qui ne vérifie que lui, la tâche « Semis complet » de `tests.yml`, le groupe `semis` de `phpunit.xml`, l'autochargement `Database\Seeders\` de `composer.json`, `semis_mot_de_passe` de `config/piliqi.php` et ses réglages, les parties du `README.md` sur le semis. Les fabriques restent.
- Les seuls autres fichiers retirés sont ceux qu'une règle condamne, chacun dans le lot qui touche son domaine (`cahier/8`, sort « retirer »).
- `.claude/`, `CLAUDE.md`, `AGENTS.md` et `.github/dependabot.yml` (arrêté : `open-pull-requests-limit: 0`) restent tels quels.
- La licence reste propriétaire (`"license": "proprietary"` dans `composer.json`, `"license": "UNLICENSED"` dans `package.json`).

### 2.2 Versions exactes

Au premier lot (L01), chaque paquet passe à sa dernière version stable, version majeure comprise (Filament 5, Livewire 4, Pest 5 avec PHPUnit 13, Laravel 13.46.0 ou plus récent), après l'analyse de ce qui change, et la CI passe tout ; L01 écrit ici les versions exactes que fixent alors `composer.lock` et `package-lock.json`. Ensuite, aucune mise à jour pendant le développement, hors la version corrective d'une faille publiée, dans un commit à part, aussitôt connue, ou à la demande de l'éditeur (« Outillage », « Paquets », décision de l'éditeur). Les versions d'avant L01 sont celles-ci :

| Paquet | Version avant L01 | Rôle |
| --- | --- | --- |
| PHP | 8.5 | partout : production, développement, CI |
| PostgreSQL | 18 | partout, aucun autre moteur |
| `laravel/framework` | 13.42.0 | cadre |
| `filament/filament` | 3.3.55 | panneaux et écrans |
| `livewire/livewire` | 3.8.10 | tiré par Filament |
| `barryvdh/laravel-dompdf` | 3.1.2 | PDF des documents |
| `bacon/bacon-qr-code` | 3.1.1 | codes QR (double authentification, documents) |
| `brick/math` | 1.0.0 | calculs exacts (prix exacts au dix-millième, prorata) |
| `openspout/openspout` | 4.32.0 | exports XLSX et CSV |
| `laravel/tinker` | 3.x du verrou | console |
| `phpunit/phpunit` | 12.5.33 | tests Feature et Unit (S53) |
| `pestphp/pest` | 4.7.8 | tests en navigateur seulement (S53) |
| `pestphp/pest-plugin-browser` | 4.3.1 | tests en navigateur |
| `pestphp/pest-plugin-laravel` | 4.1.x du verrou | tests en navigateur |
| `brianium/paratest` | 7.20.0 | tests en parallèle |
| `larastan/larastan` | 3.14.0 | analyse statique, niveau 10 |
| `laravel/pint` | 1.32.1 | mise en forme |
| `infection/infection` | 0.35.9 | tests de mutation (étape 15) |
| `laravel/boost`, `laravel/pail`, `laravel/pao`, `nunomaduro/collision`, `mockery/mockery`, `fakerphp/faker` | versions du verrou | outils de développement |
| `playwright` (npm) | 1.65.1 | navigateurs des tests seulement, jamais livré |
| Psalm et son extension Laravel | installés à part dans `tools/psalm` | analyse des flux de données |

- Extensions PHP déclarées dans `composer.json` : `gd`, `openssl`, `pdo_pgsql`, `sodium`, `zip` (« Outillage », « Extensions PHP »).
- Programmes du système : `qpdf` (lecture des PDF reçus) et l'antivirus ClamAV derrière une interface (L08).
- Aucun outil Node pour PILIQI (Vite, Tailwind) : les feuilles de style s'écrivent à la main et s'enregistrent comme ressources de Filament (S56). Node ne sert qu'à Playwright dans la CI.
- Un nouveau paquet suit « Outillage », « Ajout de paquets » ; aucun paquet inutilisé.

### 2.3 PostgreSQL 18

- Base en UTF8, collation `C.UTF-8` (déterministe), créée ainsi en CI et sur le poste (« Outillage », « Collation »).
- Sessions en UTC ; le fuseau par défaut de la base est fixé à UTC par une migration du socle et contrôlé par `caisse:diagnostiquer` (L26).
- Rôles :
  - jusqu'à L87, un seul rôle propriétaire des tables (`piliqi` en CI) ;
  - dès L03, chaque fonction de garde a son `search_path` fixé, et aucune migration ne suppose de droit qu'aura plus tard le compte de l'application ;
  - L87 ajoute le compte de l'application, privé de UPDATE, DELETE et TRUNCATE sur les tables en ajout seul, sans TEMPORARY sur la base ni CREATE sur le schéma public.
- Délais en CI : `lock_timeout = 300s`, `idle_in_transaction_session_timeout = 900s`, réglés sur le rôle, jamais sur la base.

### 2.4 Arborescence du code

L'arborescence est celle du code existant, renommée par L01 (`cahier/8-reprise-du-code-existant/`) :

| Dossier | Contenu |
| --- | --- |
| `app/Domain/<Domaine>/` | `Models`, `Actions`, `Services`, `Support`, `Enums`, `Exceptions`, `Concerns`, `Rules` |
| `app/Domain/Tenancy/` | `Concerns/BelongsToEtablissement.php`, `Concerns/BelongsToSociete.php`, `Scopes/EtablissementScope.php`, `Scopes/SocieteScope.php`, `Services/ContexteActif.php` (L01 renomme `TenantContext`), `Isolation/` (`ReglesDIsolation.php` et la vérification de l'isolation), `Enums/Territoire.php` ; aussi le journal d'audit, l'inscription et les notifications |
| `app/Domain/Authorization/` | `PermissionRegistry.php`, `ControleDesDroits.php`, `LecteurDesDroits.php` |
| `app/Domain/Cabinets/` | le cabinet, ses dossiers et ses liens ; `Services/AccesDesCabinets.php` |
| `app/Domain/Calendrier/` | `Calendrier.php`, casts `Instant` et `JourCivil` (`Casts/`) |
| `app/Integrations/` | les services extérieurs derrière une interface, chacun avec sa fausse implémentation : `Sirene`, `Rne`, `Vies`, `Pdp` (SUPER PDP), `Antivirus`, `Courriel`, `EnvoiRecommande`, `Ordre` |
| `app/Policies/` | une policy par modèle exposé |
| `app/Filament/App/`, `app/Filament/Societe/`, `app/Filament/Cabinet/` | les trois panneaux ; `app/Filament/Concerns/` pour ce qu'ils partagent |
| `app/Console/Commands/` | `app:verifier-isolation`, `caisse:*`, `editeur:*` |
| `database/migrations/` | une migration de création par table |
| `resources/css/` | feuilles de style écrites à la main |
| `tests/Unit`, `tests/Feature` | PHPUnit |
| `tests/Browser` | Pest et son module browser |
| `tests/Qualite/` | contrôles de qualité (2.10) |
| `tests/Fixtures/cas-de-reference/` | cas de référence (2.11), ajoutés par L01 |

Domaines existants, gardés : `Tenancy`, `Authorization`, `Calendrier`, `Fichiers`, `Recherche`, `Contacts` (clients et fournisseurs), `Catalogue`, `Achats`, `Stock`, `Facturation`, `CaisseSecurisee`, `Charges`, `TableauDeBord`, `Cabinets` ; `Demonstration` se retire en L01. Domaines que les lots ajoutent : `Tva`, `Comptabilite`, `Occasion`, `Production` (dossiers du cabinet), `Paie`, `Juridique`, `Conseil`, `Rgpd`, `Api`, `Abonnements`, `Editeur`.

### 2.5 Panneaux et routes

Trois panneaux Filament, chacun avec son locataire lu dans l'adresse par son `uuid`, jamais par son `id` :

| Panneau | Adresse | Locataire | Couleur | Clés `v` de la maquette |
| --- | --- | --- | --- | --- |
| `app` | `/app/{uuid}` | `Etablissement` | indigo `#4F46E5` | `m` |
| `societe` | `/societe/{uuid}` | `Societe` | émeraude `#059669` | `acc`, `fin`, `ventes`, `achats`, `mc`, `mir`, `soc`, `s` |
| `cabinet` | `/cabinet/{uuid}` | `Societe` du cabinet | bleu ciel `#0284C7` | `home`, `dos`, `c`, `queue`, `ech`, `msgs`, `team`, `params`, `audit`, `jur` |

- Chaque page d'un panneau a pour adresse le panneau, puis la clé `t` de la maquette traduite en mot français : `dash` → page d'accueil du panneau, `charges` → `charges`, `societe` → `la-societe`, `caisse` → `caisse`, `clients` → `clients`, `devis` → `devis`, `factures` → `factures`, `avoirs` → `avoirs`, `paiements` → `paiements`, `releves` → `caisses`, `clotures` → `clotures`, `ereporting` → `e-reporting`, `registre` → `caisse-securisee`, `dl` → `telechargements`, `produits` → `produits`, `services` → `services`, `fournisseurs` → `fournisseurs`, `achats` → `factures-achat`, `avf` → `avoirs-fournisseur`, `inventaire` → `inventaire-ouverture`, `police` → `livre-de-police`, `coord` → `coordonnees`, `equipe` → `equipe`, `postes` → `postes-reconnus`, `pfact` → `reglages/factures-et-devis`, `pprix` → `reglages/prix-de-vente`, `prel` → `reglages/relances`.
- `x: new` devient `/<ressource>/creer` ; une fiche devient `/<ressource>/{uuid}`.
- Panneau `societe` : `acc` → accueil ; `fin` + `t` → `finances/<t>` ; `ventes` → `ventes` ; `achats` → `achats-et-depenses` ; `mc` + `t` → `mon-cabinet/<t>` ; `mir` → `mon-cabinet/dossier` ; `soc` + `t` et `s` + `t` → `societe/<t>`.
- Panneau `cabinet` : `home` → accueil ; `dos` + `d` + `t` → `dossiers/{uuid}/<t>` (le `d` de la maquette est le numéro d'ordre du dossier, jamais son adresse) ; `c` + `t` → `cabinet/<t>` ; `queue` → `a-traiter` ; `ech` → `echeancier` ; `msgs` → `messagerie` ; `team` → `equipe` ; `params` → `veille` ; `audit` → `journal-des-dossiers` ; `jur` → `juridique`.
- Hors panneaux : `/connexion`, `/inscription/{jeton}`, `/invitation-cabinet/{jeton}`, `/devis/{jeton}` (réponse du client), `/superpdp/retour` (retour OAuth). Chaque route publique a sa limite de débit.
- Un compte qui ouvre un locataire où il n'a rien reçoit la page « Page introuvable. » (S105), la même que pour un locataire qui n'existe pas : elle ne dit pas si le locataire existe.

### 2.6 Authentification

- Deux gardes : `web` pour les comptes des sociétés et des cabinets, modèle `User`, sessions en base ; `editeur` pour les opérateurs de l'éditeur, modèle `OperateurEditeur`, sessions dans `sessions_editeur`, sur son sous-domaine et son cookie (L84).
- Connexion par identifiant de 8 chiffres ou, pour un propriétaire, par son adresse e-mail (« Comptes et équipe », « Identifiant de connexion », « Connexion »).
- Mots de passe hachés par l'algorithme par défaut de Laravel.
- « Se souvenir de moi » pour le propriétaire seul.
- Postes reconnus, accès perdu, transmission de la propriété : L07 et L12.
- Double authentification : L07.
- Les comptes de l'éditeur sont distincts de ceux des sociétés (L84).

### 2.7 Infrastructure de l'isolation

- `ReglesDIsolation` : la liste fermée de chaque table, avec sa portée (établissement, société, dérivée, globale, technique, racine), ses références, ses gardes. Constantes : `PORTEES`, `DECLENCHEURS`, `SOCIETES_VISEES`, `SOCIETE_PAR_UNE_AUTRE_COLONNE`, `PARENTS`.
- `DeclencheursDeProtection::ajoutSeul()`, `::auMoins()`, `::retirer()` : posent et retirent les gardes en base dans les migrations.
- `ContexteActif` : l'établissement et la société actifs, lus du locataire du panneau ; un job, une commande ou une route hors panneau les reçoivent en argument et filtrent explicitement.
- `AccesDesCabinets` : seule porte de lecture d'un cabinet chez un client, filtrée par le lien, ses cases et ses établissements ouverts.
- `app:verifier-isolation` : vérification de toute la base, par Laravel et par SQL, chaque nuit, en production et en développement ; elle prévient l'éditeur par e-mail au moindre problème (L03).

### 2.8 Tests

- PHPUnit pour `tests/Unit` et `tests/Feature` ; Pest et son module browser pour `tests/Browser` (S53).
- Groupes : `concurrence` (deux processus réels sur PostgreSQL, jamais une simulation), `navigateurs` (le petit groupe passé aussi sous Firefox et WebKit, S58), `protections` (les gardes sous le compte de l'application, dès L87).
- Aucun test ne dépend du hasard ni de la date ou de l'heure réelles : horloge figée par `Carbon::setTestNow()` et `Calendrier` réglé, valeurs choisies, jamais `fake()` sans graine (« Outillage », « Tests sans hasard ni heure réelle »).
- Aucune attente d'un test ne dépasse une minute.
- Les fabriques (`database/factories`) créent les données des tests en passant par les actions quand une garde en base l'exige (une facture d'achat validée par son action pour qu'un produit existe).
- Chaque test d'isolation crée au moins deux sociétés, deux établissements dans la première, et vérifie la lecture, l'écriture et le message de refus, sans rien révéler de l'autre.

### 2.9 CI

Fichier `.github/workflows/tests.yml`, sur l'image `ubuntu-24.04` fixée (le `qpdf` d'Ubuntu 26.04 refuse des PDF que celui de 24.04 accepte). Une seule course par envoi (`push` sur `main` et `claude/**`, jamais `pull_request`), plus une course chaque nuit et le lancement à la main (« Outillage », « La CI tourne une seule fois par envoi »).

| Tâche | Ce qu'elle fait |
| --- | --- |
| Pint | `vendor/bin/pint --test` |
| Analyse statique et seuils | Larastan au niveau 10, puis `php tests/Qualite/qualite.php seuils` contre le `seuils.json` de la branche suivie |
| Analyse des flux de données | Psalm, analyse des flux seulement (`psalm.xml`, niveau 8), `php tests/Qualite/qualite.php flux` et `flux-temoin` |
| Audit des dépendances | `composer audit` et `npm audit --package-lock-only` ; son échec ne bloque rien avant la mise en production |
| Tests | PostgreSQL 18 en service, rôle `piliqi`, `qpdf`, Playwright et Chromium ; `php artisan test --parallel` avec rapports JUnit et TeamCity ; `php tests/Qualite/resume-des-tests.php` échoue si un test est sauté ; état des connexions et des verrous à la fin ; captures des tests en navigateur en artefact |
| Navigateurs | le groupe `navigateurs` sous Firefox et WebKit (S58) |
| Couverture et mutation | lancée à la main seulement jusqu'à l'étape 15 (L85) |

- Le fichier `.github/workflows/audit-quotidien.yml` lance l'audit des dépendances chaque jour à 05:17 UTC.
- La tâche « Semis complet » se retire avec le semis (L01, protocole, point 6), comme la tâche « Bases modèles de la démonstration » avec l'ancien site de démonstration.
- Chaque action GitHub est fixée par son empreinte de commit.

### 2.10 Contrôles de qualité

`tests/Qualite/qualite.php` existe et se garde (`cahier/8`), avec ces commandes :

| Commande | Contrôle |
| --- | --- |
| `seuils [<ancien seuils.json>]` | Aucun seuil ne baisse (couverture et mutation de chaque partie, réglages de Larastan) ; `phpstan.neon` suit exactement `seuils.json` ; aucun commentaire ne fait taire PHPStan ni ne donne un type en ligne (« type donné en ligne par un commentaire ») |
| `couverture <clover.xml> [<rapport.md>]` | couverture des lignes de chaque partie comparée à son seuil |
| `nouveau-code <clover.xml> <commit>` | chaque ligne ajoutée ou modifiée de `app/` est exécutée par au moins un test |
| `mutation <infection.json> [<rapport.md>]` | score de mutation de chaque partie sensible comparé à son seuil |
| `sensibles`, `sensibles-changes <commit>` | liste des fichiers des parties sensibles, et ceux changés depuis le commit |
| `flux <psalm.json>`, `flux-temoin <psalm.json>` | aucun chemin de sécurité de Psalm ; le témoin prouve que l'analyse trouve un chemin planté |

- `tests/Qualite/parties.php` range chaque fichier de `app/` dans une partie : `calculs`, `caisse_securisee`, `droits_et_isolation` (les trois parties sensibles), `achats_et_stock`, `cabinets`, `facturation`, `pages_publiques`, `societe`, `ecrans_et_socle` (le reste). Chaque lot y range ses fichiers.
- `tests/Qualite/seuils.json` garde les seuils suivants, qui ne baissent jamais : analyse statique au niveau 10 (chemins `app`, `bootstrap`, `config`, `database`, `routes`, `tests/Qualite` ; exclusions `bootstrap/cache`, `tests/Qualite/Psalm`, `tests/Qualite/Temoins` ; stub `tests/Qualite/macros.stub` ; option `parseModelCastsMethod`) ; couverture `achats_et_stock` 98,3, `cabinets` 95,3, `caisse_securisee` 98,3, `calculs` 100, `droits_et_isolation` 96,9, `ecrans_et_socle` 97,6, `facturation` 97,9, `pages_publiques` 96,2, `societe` 94,2 ; mutation `calculs` 99,5, `droits_et_isolation` 99,9. La couverture et la mutation ne se mesurent qu'à l'étape 15 (L85).
- `tests/Qualite/resume-des-tests.php` lit les rapports JUnit et TeamCity et échoue si un test est sauté.

### 2.11 Le fichier des cas de référence

Les cas de référence que les tests de PILIQI rejouent au centime près sont les exemples chiffrés des règles et du cahier. La maquette ne calcule rien et n'en écrit aucun (« Démonstration : la maquette, réservée aux sociétés inscrites », « La démonstration de PILIQI est sa maquette » : données fixes, sans vrais calculs) : rien ne se bâtit sur un fichier de la maquette (étude de la partie 26, C26.3).

- **Un fichier**, dans `tests/Fixtures/cas-de-reference/` : `regles.json`, écrit par les lots, avec les exemples chiffrés des règles et du cahier.
- **Format** :

```json
{
  "origine": "regles",
  "cas": [
    {
      "id": "vente-0001",
      "famille": "vente",
      "source": "« Prix et TVA des ventes »",
      "entree": {
        "territoire": "metropole",
        "lignes": [
          { "ttc_unitaire": 999, "quantite": 1, "taux": "20" }
        ]
      },
      "attendu": {
        "lignes": [ { "ttc": 999, "tva": 167, "ht": 832 } ],
        "par_taux": [ { "taux": "20", "ttc": 999, "tva": 167, "ht": 832 } ]
      }
    }
  ]
}
```

- Tous les montants sont des centimes entiers ; un prix exact s'écrit en dix-millièmes d'euro (`"cout_ht_dix_millieme": 187497` pour 18,7497 €) ; un taux s'écrit en texte décimal (`"20"`, `"5.5"`, `"2.1"`, `"8.5"`) ; une quantité est un entier.
- **Familles**, chacune ajoutée par le lot qui écrit son calcul : `vente` et `pu_ht` (L16), `retour` (L23), `bareme` (L19), `achat` (L17), `cloture` (L21, L26), `encaissement_services` (L41), `credit` (L22), `charge` (L34), `tva_periode` (L35), `marge` (L43), `rachat_partage` et `especes_rachat` (L42), `ecritures` (L37), `taxe_sejour` (L31), `situation` et `retenue` (L32), `prorata` (L35), `recette` (R01 à R37, lots du cabinet).
- **Rejeu** : `tests/Unit/CasDeReference/<Famille>Test.php`, un test par famille, dont le fournisseur de données lit le fichier par `Tests\Support\CasDeReference::famille('<famille>')`. Le test appelle le service de PILIQI et compare chaque montant attendu, au centime. Un test vérifie aussi que chaque famille écrite par un lot fait a au moins un cas dans le fichier.
- **Mise à jour** : chaque lot qui écrit ou change un calcul ajoute ses cas au fichier, chacun avec la règle ou le passage du cahier d'où il vient.
- **Écart** : un cas que PILIQI calcule autrement fait échouer la CI. Si le code de PILIQI est faux, le lot le corrige. Si une règle ou le cahier est en cause (calcul, arrondi, obligation légale), la question va à l'éditeur (protocole, point 4) ; le lot n'est pas fait tant qu'elle n'est pas tranchée.

### 2.12 Le poste de l'éditeur

- Windows avec XAMPP : aucun code ni aucune commande n'exige un programme Unix (« Outillage », « Poste de l'éditeur sous Windows »).
- Les commandes artisan, Pint et Larastan s'y lancent ; jamais les tests.
- Quand un geste demande une action sur le poste (`git pull`, une commande), Claude demande la sortie de `git log -1 --format=%h` avant de conclure que cela marche.

## 3. Les lots

### 3.1 L'ordre

113 lots : 108 lots de construction (L01 à L110, sans L81 ni L101, dont les numéros ne se prennent pas) et 5 campagnes de tests (CT1 à CT5), dans cet ordre (le numéro d'un lot ne dit pas sa place) :

L01 → L02 → L89 → L03 → L04 → L05 → L06 → L07 → L08 → L90 → L09 → L10 → L11 → L12 → L91 → L92 → L13 → L14 → L15 → L16 → L17 → L18 → L19 → L20 → L21 → L22 → L23 → L24 → L94 → L95 → L96 → L25 → L26 → L27 → L97 → L98 → L93 → L28 → L29 → L30 → L31 → L99 → L32 → L33 → CT1 → L34 → L100 → L35 → L36 → L37 → L38 → L39 → L40 → L41 → CT2 → L42 → L43 → L44 → L106 → L45 → L46 → L47 → L48 → L49 → L50 → L51 → L52 → L102 → L103 → L104 → L105 → L53 → L54 → L55 → L56 → L57 → L58 → L59 → L60 → L61 → L62 → L63 → L64 → L65 → L66 → L67 → L68 → L69 → L70 → L71 → L72 → L73 → L74 → L75 → L76 → L77 → L78 → L79 → L80 → CT3 → L82 → L83 → L84 → L107 → CT4 → L85 → L86 → L108 → L87 → L109 → L110 → CT5 → L88

| Phase | Lots |
| --- | --- |
| Socle et fondations | L01, L02, L89, L03 à L08, L90, L09 à L12, L91, L92 |
| Catalogue, achats et stock | L13 à L19 |
| Ventes, caisse sécurisée et activités des établissements | L20 à L24, L94 à L96, L25 à L27, L97, L98, L93, L28 à L31, L99, L32, L33, CT1 |
| Espace de la société, comptabilité et facture électronique | L34, L100, L35, L36, L37 à L41, CT2 |
| Occasion (étape 14) et guichet unique OSS | L42 à L44, L106, L45 |
| Cabinets et lien avec le client | L46 à L52 |
| Comptabilité de la société (étape 5) | L102 à L105 |
| Production comptable du cabinet (M01 à M18) | L53 à L70 |
| Autres missions du cabinet (M19 à M25) | L71 à L77 |
| Étapes 7 à 13 de la feuille de route | L78 à L80, CT3, L82 à L84, L107, CT4 |
| Mise en production | L85, L86, L108, L87, L109, L110, CT5, L88 |

### 3.2 Les tables de chaque lot

`cahier/2` a une fiche par table : 295 tables, leurs colonnes, clés, unicités, contraintes, index, droits, politiques et déclencheurs, avec l'ordre de création de toute la base et les fonctions de la base (`cahier/2-base-de-donnees/0-index.md`). La base entière se crée sans erreur sur PostgreSQL 18 d'après ces fiches. Chaque table se crée dans un seul lot, par une seule migration, écrite d'après sa fiche. Une fiche prime sur ce qu'un lot de ce plan dit d'une table ; une règle prime sur la fiche.

Une clé vers une table d'un lot suivant, avec sa colonne, s'ajoute à la migration de création par ce lot-là (troisième colonne) ; les données de test se refont, la base repartant de zéro (`php artisan migrate:fresh`).

| Lot | Tables qu'il crée | Clés qu'un lot suivant y ajoute |
| --- | --- | --- |
| L01 · Reprise du code existant et outillage | `cache`, `cache_locks`, `failed_jobs`, `jobs`, `sessions` | — |
| L03 · Sociétés, établissements et isolation | `societes`, `etablissements` | L04 : `societes` → `users` |
| L04 · Comptes, rôles et autorisations | `users`, `affectations`, `autorisations_affectations`, `autorisations_societe` | L48 : `users` → `liens_cabinet` ; L49 : `autorisations_affectations` → `referentiel_autorisations_etablissement`, `autorisations_societe` → `referentiel_autorisations_etablissement` |
| L05 · Journal d'audit | `tetes_journal_audit`, `journal_audit`, `traces_audit` | L48 : `journal_audit` → `dossiers_cabinet`, `journal_audit` → `liens_cabinet` |
| L06 · Panneaux et coquille des écrans | `versions_des_regles` | — |
| L07 · Connexion, profil et postes reconnus | `appareils_de_confiance`, `codes_de_secours`, `postes_reconnus` | — |
| L08 · E-mails, notifications, fichiers reçus et jetons | `actions_traitees`, `actions_traitees_societe`, `notifications` | L48 : `actions_traitees` → `liens_cabinet`, `actions_traitees_societe` → `liens_cabinet` |
| L90 · Fonctions prises par la société et garde commune | `tarifs_abonnement`, `abonnements`, `fonctions_societe`, `reglages_abonnement` | — |
| L09 · Inscription et vérification de la société | `codes_du_site`, `demandes_inscription`, `echanges_interfaces`, `verifications_societe`, `ecarts_sirene`, `pieces_verification`, `codes_confirmation` | L82 : `echanges_interfaces` → `comptes_paiement_en_ligne` ; L84 : `codes_confirmation` → `recuperations_propriete` |
| L10 · Paramètres fiscaux et régime de TVA | `regimes_tva_societe`, `verifications_documents` | — |
| L11 · Établissements | `sirets_etablissements`, `periodes_activite` | — |
| L12 · Équipe de la société | `transmissions_propriete` | L84 : `transmissions_propriete` → `recuperations_propriete` |
| L91 · Tables de totaux et vérification de chaque nuit | `journaux_systeme`, `reprises_totaux`, `reprises_totaux_societe`, `totaux_ventes_taux_jour`, `totaux_ventes_jour` | L84 : `journaux_systeme` → `operateurs_editeur` |
| L13 · Clients | `clients`, `consultations_vies`, `engagements_clients` | L48 : `clients` → `dossiers_cabinet` ; L78 : `clients` → `imports_fichiers` |
| L14 · Fournisseurs de la société | `fournisseurs` | — |
| L15 · Services | `services` | L31 : `services` → `hebergements` ; L78 : `services` → `categories_produits` |
| L16 · Calcul des ventes | `taux_tva_territoires` | — |
| L17 · Factures d'achat, produits et grand livre du stock | `totaux_a_payer`, `totaux_pieces_jour`, `totaux_stock_jour`, `totaux_achats_jour`, `factures_achat`, `pieces_fournisseur`, `taux_factures_achat`, `lignes_achat`, `produits`, `mouvements_stock` | L18 : `pieces_fournisseur` → `avoirs_fournisseur`, `taux_factures_achat` → `avoirs_fournisseur`, `mouvements_stock` → `avoirs_fournisseur` ; L19 : `mouvements_stock` → `inventaires_ouverture` ; L21 : `factures_achat` → `factures`, `mouvements_stock` → `factures` ; L23 : `mouvements_stock` → `avoirs` ; L93 : `lignes_achat` → `lignes_commande` ; L42 : `factures_achat` → `rachats`, `produits` → `objets_rachetes`, `mouvements_stock` → `mentions_rachat`, `mouvements_stock` → `objets_rachetes` ; L44 : `mouvements_stock` → `contrats_depot` ; L78 : `lignes_achat` → `categories_produits`, `lignes_achat` → `unites_produits`, `produits` → `categories_produits`, `produits` → `unites_produits`, `mouvements_stock` → `fiches_stock` |
| L18 · Avoirs fournisseur et modification d'un achat | `avoirs_fournisseur`, `lignes_avoir_fournisseur` | L23 : `avoirs_fournisseur` → `avoirs` ; L42 : `lignes_avoir_fournisseur` → `objets_rachetes` |
| L19 · Inventaire d'ouverture et prix de vente | `inventaires_ouverture`, `lignes_inventaire_ouverture`, `prix_de_vente` | L78 : `inventaires_ouverture` → `imports_fichiers`, `lignes_inventaire_ouverture` → `categories_produits`, `lignes_inventaire_ouverture` → `unites_produits` |
| L20 · Registre signé et journal des événements | `tetes_registre_fiscal`, `enregistrements_fiscaux`, `traces_evenements` | L21 : `enregistrements_fiscaux` → `clotures_caisse`, `enregistrements_fiscaux` → `factures` ; L22 : `enregistrements_fiscaux` → `paiement_allocations`, `enregistrements_fiscaux` → `paiements` ; L23 : `enregistrements_fiscaux` → `avoirs` ; L26 : `enregistrements_fiscaux` → `clotures_periodes` |
| L21 · Factures et clôture du jour | `sequences_documents`, `bordereaux_detaxe`, `clotures_caisse`, `totaux_clients_jour`, `factures`, `preuves_operation`, `tickets_bordereau_detaxe`, `lignes_facture`, `totaux_produits_jour` | L22 : `lignes_facture` → `recus_paiement` ; L25 : `factures` → `devis`, `lignes_facture` → `lignes_devis` ; L98 : `factures` → `preparations_modele_repete` ; L31 : `factures` → `periodes_taxe_sejour` ; L32 : `factures` → `attestations_assurance`, `factures` → `chantiers` ; L33 : `factures` → `contrats_location` ; L48 : `factures` → `lettres_mission`, `factures` → `liens_cabinet` ; L69 : `lignes_facture` → `honoraires_a_facturer` |
| L22 · Paiements et crédit | `reglages_dates`, `totaux_a_encaisser`, `totaux_encaissements_jour`, `recus_paiement`, `lignes_recu_paiement`, `paiement_allocations`, `paiements` | L23 : `paiement_allocations` → `avoirs`, `paiements` → `avoirs` ; L25 : `recus_paiement` → `devis` ; L33 : `recus_paiement` → `contrats_location`, `paiements` → `contrats_location` ; L42 : `paiements` → `rachats` ; L48 : `recus_paiement` → `lettres_mission` ; L103 : `paiements` → `operations_bancaires` ; L69 : `recus_paiement` → `honoraires_a_facturer` |
| L23 · Avoirs, retours et bons d'avoir | `avoirs`, `etats_preuve_facture`, `totaux_avoirs_ouverts`, `lignes_avoir` | L31 : `avoirs` → `periodes_taxe_sejour` |
| L24 · Caisse au comptoir | `clotures_caisse_personnelles`, `lignes_cloture`, `paniers_caisse` | L26 : `lignes_cloture` → `clotures_periodes` |
| L25 · Devis | `devis`, `liens_des_devis`, `lignes_devis` | L27 : `liens_des_devis` → `envois_documents` ; L32 : `devis` → `attestations_assurance`, `devis` → `chantiers` ; L33 : `liens_des_devis` → `contrats_location` |
| L26 · Clôtures du mois et de l'exercice, archives et attestation | `clotures_periodes`, `archives_fiscales`, `changements_fin_exercice` | L102 : `changements_fin_exercice` → `exercices` ; L84 : `changements_fin_exercice` → `gestes_a_deux` |
| L27 · Envois et relances | `envois_documents` | L93 : `envois_documents` → `commandes_fournisseur` ; L33 : `envois_documents` → `contrats_location` ; L82 : `envois_documents` → `liens_paiement` |
| L98 · Factures répétées et bon de livraison | `modeles_repetes`, `preparations_modele_repete`, `lignes_modele_repete` | — |
| L93 · Commandes aux fournisseurs | `commandes_fournisseur`, `lignes_commande` | — |
| L28 · Téléchargement des documents par période | `telechargements_documents` | L48 : `telechargements_documents` → `liens_cabinet` |
| L31 · Hébergement et taxe de séjour | `taxe_de_sejour_du_site`, `hebergements`, `periodes_taxe_sejour`, `tarifs_taxe_sejour`, `sejours`, `lignes_sejour` | — |
| L32 · Chantiers | `modeles_de_mentions`, `attestations_assurance`, `attestations_assurance_etablissements`, `chantiers` | — |
| L33 · Location et dépôts de garantie | `contrats_location` | — |
| L34 · Charges | `types_de_charge_piliqi`, `types_de_charge_de_la_societe`, `charges`, `lignes_de_charge`, `tva_collectee_des_cadeaux`, `pieces_de_charge` | L35 : `tva_collectee_des_cadeaux` → `prorata_deduction` ; L39 : `pieces_de_charge` → `transmissions_pdp` ; L48 : `types_de_charge_de_la_societe` → `liens_cabinet`, `charges` → `liens_cabinet`, `pieces_de_charge` → `liens_cabinet` ; L102 : `lignes_de_charge` → `comptes` |
| L100 · Barème kilométrique et notes de frais | `baremes_kilometriques`, `vehicules_personnels`, `trajets` | — |
| L35 · TVA de la société | `calendrier_fiscal`, `comptes_paiement_impots`, `credits_de_tva`, `declarations_fiscales`, `prorata_deduction`, `remboursements_credit_tva`, `valeurs_declaration`, `repartitions_encaissements` | L48 : `credits_de_tva` → `liens_cabinet`, `declarations_fiscales` → `liens_cabinet`, `prorata_deduction` → `liens_cabinet`, `remboursements_credit_tva` → `liens_cabinet` ; L104 : `valeurs_declaration` → `comptes_annuels` |
| L36 · Accueil, ventes, achats et trésorerie de la société | `echeances` | L48 : `echeances` → `liens_cabinet` ; L102 : `echeances` → `exercices` |
| L38 · Connexion SUPER PDP et annuaire | `connexions_pdp`, `adresses_reception_pdp` | — |
| L39 · Factures électroniques émises | `transmissions_pdp`, `evenements_transmission_pdp` | L79 : `transmissions_pdp` → `rib_fournisseurs` |
| L42 · Livre de police et rachats | `declarations_prealables`, `livres_police`, `presentations_livre`, `clotures_caisse_personnelles_paiements`, `consultations_livre`, `rachats`, `objets_rachetes`, `mentions_rachat`, `pieces_rachat` | L78 : `mentions_rachat` → `fiches_stock` |
| L44 · Registre des objets, dépôt-vente et globalisation | `releves_marge_globale`, `totaux_depots_jour`, `contrats_depot` | — |
| L45 · Guichet unique OSS | `totaux_ventes_union_mois`, `inscriptions_oss`, `paiements_oss` | L48 : `paiements_oss` → `liens_cabinet` |
| L46 · Inscription et vérification du cabinet | `cabinets` | — |
| L47 · Équipe du cabinet | `qualites_membres_cabinet` | — |
| L48 · Dossiers, invitations et liens | `liens_cabinet`, `dossiers_cabinet`, `equipes_dossier`, `foyers_fiscaux`, `invitations_cabinet`, `membres_foyer`, `lettres_mission`, `missions_dossier`, `relations_dossier`, `beneficiaires_effectifs`, `vigilances_lcbft` | L69 : `lettres_mission` → `modeles_lettre_mission` |
| L49 · Autorisations du lien et pièces du client | `referentiel_autorisations_etablissement`, `autorisations_cabinet`, `etablissements_cabinet`, `suivis_pieces_cabinet`, `questions_pieces` | — |
| L52 · Messagerie et « Mon expert-comptable » | `fils_messages`, `lectures_fils`, `messages`, `demandes_documents`, `questions_dossier` | L102 : `questions_dossier` → `ecritures` ; L103 : `demandes_documents` → `operations_bancaires`, `questions_dossier` → `operations_bancaires` |
| L102 · Comptabilité générale de la société | `comptes`, `designations_comptes`, `exercices`, `documentation_comptable`, `fec_generes`, `imports_ecritures`, `journaux`, `modeles_ecriture`, `periodes_comptables`, `pieces_internes`, `tiers`, `lettrages`, `soldes_comptes_jour`, `lignes_a_lettrer`, `lignes_ecriture`, `lignes_lettrage`, `ecritures` | L103 : `journaux` → `comptes_bancaires_societe`, `ecritures` → `operations_bancaires` ; L56 : `ecritures` → `pieces_deposees` ; L71 : `ecritures` → `pieces_paie` ; L72 : `ecritures` → `decisions_associes` ; L78 : `ecritures` → `fiches_stock` |
| L103 · Banque de la société et rapprochement des achats et de la banque | `comptes_bancaires_societe`, `regles_affectation`, `releves_bancaires`, `rapprochements_bancaires`, `operations_bancaires` | L56 : `operations_bancaires` → `pieces_deposees` |
| L104 · Clôture, inventaire et comptes annuels de la société | `comptes_annuels`, `controles_societe`, `estimations_is`, `bilans_ouverture`, `immobilisations`, `annuites_amortissement`, `travaux_inventaire` | — |
| L105 · Régime micro et passage au réel | `totaux_micro_jour` | — |
| L54 · Plan comptable, tiers et journaux (M02) | `pcg_comptes` | — |
| L55 · Saisie des écritures (M04) | `reglages_cabinet` | — |
| L56 · Collecte et pré-comptabilisation (M03) | `pieces_dossier`, `pieces_deposees` | L63 : `pieces_dossier` → `feuilles_travail` |
| L60 · TVA du dossier et déclarations (M08) | `formulaires_fiscaux`, `cases_formulaires`, `echeances_foyer`, `transmissions_edi` | — |
| L63 · Révision et supervision (M11) | `cycles_revision`, `revisions_cycle`, `controles_revision`, `feuilles_travail`, `points_en_suspens`, `visas_revision` | — |
| L67 · Plaquette et attestation (M15) | `documents_remis`, `attestations`, `plaquettes` | — |
| L69 · Gestion interne du cabinet (M17) | `etablissements_facturation_dossier`, `modeles_lettre_mission`, `honoraires_dossier`, `honoraires_a_facturer`, `paiements_sous_mandat`, `temps_passes`, `totaux_temps_jour` | — |
| L71 · Social et paie (M19) | `totaux_paie_mois`, `lignes_paie_mois`, `pieces_paie`, `dsn_societe`, `variables_paie` | — |
| L72 · Juridique des sociétés (M20) | `associes`, `decisions_associes`, `distributions`, `formalites`, `lignes_distribution`, `operations_juridiques`, `reglages_missions_societe` | — |
| L73 · Conseil, prévisionnel et pilotage (M21) | `travaux_conseil` | — |
| L78 · Stock avancé (étape 7) | `categories_produits`, `totaux_ajustements_stock_jour`, `unites_produits`, `fiches_stock`, `imports_fichiers`, `imports_fournisseurs`, `lignes_import_fichier`, `lignes_import_fournisseurs`, `pieces_fiche_stock`, `lignes_fiche_stock` | — |
| L79 · Pièces jointes, contacts et coordonnées bancaires (étape 8) | `pieces_jointes_fournisseurs`, `rib_fournisseurs`, `fichiers_en_controle`, `fichiers_en_controle_societe` | — |
| L80 · Données personnelles et conservation (étape 9) | `sous_traitants_ulterieurs`, `demandes_personnes`, `exports_personnes`, `violations_signalees` | L84 : `violations_signalees` → `violations_editeur` |
| L82 · Paiement d'une facture par un lien Stripe, sur le compte Stripe de la société (étape 11) | `comptes_paiement_en_ligne`, `connexions_stripe_en_cours`, `liens_paiement`, `paiements_en_ligne`, `remboursements_signales`, `versements_prestataire` | — |
| L83 · Abonnements : forfait, fonctions, options, place des documents, factures de PILIQI et commission du paiement en ligne (étape 12) | `commissions_mois`, `place_documents`, `series_factures_editeur`, `totaux_factures_jour`, `moyens_paiement_abonnement`, `tarifs_propres`, `factures_editeur`, `paiements_factures_editeur`, `relances_factures_editeur`, `commissions_paiement_en_ligne`, `lignes_facture_editeur`, `remboursements_commissions` | L84 : `factures_editeur` → `suspensions_societe` |
| L84 · Administration de l'éditeur (étape 13) | `demandes_recuperation`, `modeles_attestation_editeur`, `operateurs_editeur`, `actions_traitees_editeur`, `cles_securite_editeur`, `pieces_demande_recuperation`, `sessions_editeur`, `tetes_journal_editeur`, `violations_editeur`, `alertes_editeur`, `gestes_a_deux`, `adresses_ip_editeur`, `journal_editeur`, `attestations_editeur`, `ouvertures_editeur`, `lectures_ouverture`, `recuperations_propriete`, `suspensions_societe` | — |
| L107 · Procédures à l'écran de l'éditeur | `maintenances` | — |

La table `migrations`, que crée Laravel, est aussi dans `cahier/2`.

### 3.3 Socle et fondations

#### L01 · Reprise du code existant et outillage

- **But** : préparer le code existant pour tous les lots suivants : retirer l'ancien site de démonstration et le semis, renommer « magasin » en « établissement » dans tout le dépôt, mettre l'outillage de la partie 2 à jour et chaque paquet à sa dernière version stable (S256), sans qu'aucun comportement ne change ni qu'aucun test ne s'affaiblisse.
- **Dépend de** : la phrase de l'éditeur « commence à créer le code ».
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-autres.md`, `app-domain-cabinets.md`, `app-domain-caisse-charges-tableau.md`, `app-domain-demonstration.md`, `app-domain-facturation.md`, `app-domain-tenancy.md`, `app-filament.md`, `app-http-console-et-autres.md`, `config-et-outillage.md`, `database.md`, `resources-public-lang.md`, `tests-browser.md`, `tests-feature-1.md`, `tests-feature-2.md`, `tests-unit-et-appuis.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 64 fichiers : `.editorconfig`, `.gitattributes`, `dependabot.yml`, `audit-quotidien.yml`, `AGENTS.md` et 59 autres ;
  - adapte 731 fichiers : outillage et configuration (17 : `.env.example`, `tests.yml`, `README.md`, `HotesDeConfiance.php` et 13 autres) ; retrait de l'ancien site de démonstration (64 : `.env.example`, `tests.yml`, `.gitignore`, `README.md` et 60 autres) ; renvois aux fichiers retirés ou remplacés (59 : `.env.example`, `README.md`, `DiagnostiquerCaisseSecurisee.php`, `SurveillerLaFileDAttente.php` et 55 autres) ; renommages (681 : `.env.example`, `ClotureAutomatiqueCaisse.php`, `AnnulerLaCession.php`, `CloreLInscription.php` et 677 autres) ; retrait du semis (9 : `.env.example`, `tests.yml`, `README.md`, `phpunit.xml`, `bootstrap/app.php`, `composer.json`, `config/piliqi.php`, `FournisseursExternesServiceProvider.php`, `FauxRepertoireSirene.php`) ;
  - retire 177 fichiers : l'ancien site de démonstration, (153, « Démonstration : la maquette, réservée aux sociétés inscrites » : `.env.demonstration.example`, `ConstruireLesModelesDeLaDemonstration.php`, `EpinglerLaCleDuJournalDAudit.php`, `GenererCleDesMessagesDeLaDemonstration.php` et 149 autres) et le semis, supprimé (24, protocole, point 6 : `DatabaseSeeder.php`, `SemisComplet.php`, `SemisEnCours.php`, `MotsDePasseDuSemis.php` et 20 autres) ;
  - tests : 548 fichiers de tests existants (34 gardés avec toutes leurs assertions, 458 adaptés comme le dit leur ligne, jamais affaiblis, 56 retirés avec ce qu'ils testent, dont les 4 fichiers de tests du semis), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** : aucun écran nouveau. Les écrans existants changent seulement de mot (« établissement ») et perdent leurs renvois à l'ancien site de démonstration (bandeau, carte « Ma démonstration », pied de page qui dit le site servi).
- **Tables** : les tables techniques du cadre (sessions, cache, files d'attente, jobs échoués, lots de jobs) et la migration du socle qui règle le fuseau par défaut de la base à UTC existent et se gardent. Les migrations des tables de l'ancien site de démonstration se retirent. Chaque autre migration renomme « magasin » en « établissement » (tables `etablissements`, `sirets_etablissements`, `referentiel_autorisations_etablissement`, `etablissements_cabinet` ; colonnes `etablissement_id`), sans rien d'autre : les colonnes nouvelles viennent avec leur lot.
- **Ce que le lot écrit**, en cinq commits :
  - « Retrait de l'ancien site de démonstration » : chaque fichier que `cahier/8` retire en L01, et chaque renvoi d'un fichier gardé vers eux (« perd ses renvois aux fichiers retirés ») ; `SiteDePiliqiServiceProvider` devient `ConfigurationDuServeurServiceProvider` et ne garde que les refus du site réel qui valent en production ; `HotesDeConfiance` passe dans `app/Http/` ; la tâche « Bases modèles de la démonstration » de la CI et le groupe de tests `copies` se retirent ;
  - « Retrait du semis » (protocole, point 6 ; 1.3) : `database/seeders/` (`DatabaseSeeder.php` et les 22 fichiers de `database/seeders/Semis/`), `app/Console/SemisEnCours.php` et son `skip` de `bootstrap/app.php`, `tests/Feature/DatabaseSeederTest.php`, `tests/Feature/SemisCompletTest.php`, `tests/Feature/SemisAchatDUnMoisAVenirTest.php`, `tests/Browser/Parcours/DonneesSemeesTest.php`, le test `test_aucune_tache_planifiee_ne_part_pendant_le_semis` de `PlanificateurTest`, la tâche « Semis complet » de `tests.yml`, le groupe `semis` de `phpunit.xml` (liste des groupes et phrase), l'autochargement `Database\Seeders\` de `composer.json`, `semis_mot_de_passe` de `config/piliqi.php` et `PILIQI_SEMIS_MOT_DE_PASSE` de `.env.example`, `SIREN_DU_SEMIS` de `FauxRepertoireSirene`, les lignes de `tests/Unit/matrice-des-decisions.php` que seuls ces tests protégeaient, les renvois de `tests/Browser/inventaire-des-actions.php`, les parties du `README.md` sur le semis, et chaque renvoi d'un fichier gardé vers eux ; `tests/SemeSansTransaction.php` reste (`EcartDesPrixDAchatVolumeDeLaPageTest` s'en sert), sa phrase ne parle plus du semis ; les fabriques restent ; ce commit vient avant le renommage, pour ne pas renommer du code qui part ;
  - « Renommage magasin → établissement » : fichiers, classes, traits et scopes (`BelongsToEtablissement`, `EtablissementScope`), locataire du panneau `app` (`Etablissement`), tables, colonnes, clés, gardes, routes, textes, messages, tests et commentaires, comme `cahier/8` le dit ligne par ligne ; `TenantContext` devient `ContexteActif`, avec ses compagnons (`AvecLeContexteActif`, `ContexteActifAbsentException`, `LierLeContexteActifAuLocataire`) ;
  - « Versions des paquets » (décision de l'éditeur) : chaque paquet à sa dernière version stable, version majeure comprise, après l'analyse écrite de ce qui change (notes de version de Laravel, Filament 5, Livewire 4, Pest 5, PHPUnit 13 et de chaque outil de 2.2), le code et les fichiers publiés de Filament adaptés, chaque test gardé avec toutes ses assertions ; les versions exactes écrites en 2.2 ; le mode sans `eval` de Livewire 4 et d'Alpine essayé sur chaque écran existant par les tests en navigateur de la CI : `'unsafe-eval'` se retire de la politique de contenu s'il les fait tous marcher, sinon il reste, avec sa raison, et `style-src-attr 'unsafe-inline'` se revoit de même, le résultat écrit dans « Écrans », « En-têtes de sécurité » ;
  - « Outillage du socle » : les versions de 2.2 vérifiées dans `composer.lock` et `package-lock.json` ; `config/app.php` (fuseau UTC, langue `fr`, langue de repli `fr`) et `lang/fr` complet (validation, pagination, mots de passe) ; `.env.example` pour PostgreSQL 18 ; `config/database.php` qui impose la session en UTC ; `phpunit.xml` (groupes de 2.8) ; `phpstan.neon` identique à `seuils.json` ; `pint.json` (préréglage Laravel), qui manque ; `psalm.xml` et `tools/psalm` ; `tests/Qualite/` (2.10) ; `.github/workflows/tests.yml` (2.9, sans la tâche « Semis complet ») ; `Tests\Support\CasDeReference` (lecture des deux fichiers de 2.11, contrôle de leur format), qui manque ; `README.md` : installation du poste Windows (XAMPP, PHP 8.5, PostgreSQL 18 en UTF8 et `C.UTF-8`, `composer install`, `.env`, `php artisan key:generate`, `php artisan migrate:fresh`), et la liste des commandes permises sur le poste (Pint, Larastan, artisan), sans l'ancien site de démonstration.
- **Règles appliquées** : « Outillage » en entier ; « Démonstration : la maquette, réservée aux sociétés inscrites », « La démonstration de PILIQI est sa maquette » ; `CLAUDE.md`, « Vocabulaire » ; protocole, points 2, 3, 5, 6 et 7.
- **Tests** :
  - chaque test existant que `cahier/8` garde ou adapte en L01 passe, renommé, avec toutes ses assertions (`cahier/7-tests-de-piliqi/tests-existants/`) ;
  - aucune route, aucune classe, aucune vue, aucune commande ni aucun réglage de l'ancien site de démonstration ne reste (test qui lit les routes, la configuration et le code) ;
  - aucun fichier du dépôt n'écrit plus l'ancien mot « magasin » (test qui lit le dépôt, sans exception) ;
  - aucun semis ne reste (test qui lit le dépôt, `tests-generaux.md`, `test_aucun_semis`) : `database/seeders/` est absent, `composer.json` n'autocharge plus `Database\Seeders\`, aucun groupe `semis` dans `phpunit.xml` ni dans les tests, aucune tâche « Semis complet » dans `tests.yml`, aucun `SemisEnCours`, `semis_mot_de_passe`, `db:seed` ni `migrate:fresh --seed` dans le code, les tests, les réglages et le `README.md` ; `database/factories/` reste ;
  - la configuration lue est en UTC, en `fr`, sur PostgreSQL ;
  - la base est en UTF8, collation `C.UTF-8`, et la session en UTC ; une migration qui poserait une heure par défaut en base est refusée par un test qui lit le catalogue ;
  - `CasDeReference` : un fichier valide se lit ; un montant non entier, un taux non textuel, une famille inconnue, un identifiant en double sont refusés avec un message clair (fichier d'essai dans `tests/Fixtures/cas-de-reference-essai/`) ;
  - `qualite.php` : un `@var` en ligne, un `@phpstan-ignore`, un `ignoreErrors`, un seuil qui baisse, un niveau de Larastan qui baisse, un chemin retiré sont chacun refusés ; un fichier conforme passe ;
  - `resume-des-tests.php` : un rapport avec un test sauté échoue ; un rapport sans saut passe ;
  - `composer.lock` et `package-lock.json` portent les versions de 2.2 (test qui les lit) ; chaque écran existant passe ses tests en navigateur sous la politique de contenu que « Écrans » écrit après l'essai du mode sans `eval`.
- **Vérification de l'isolation** : `app:verifier-isolation` existe et suit le renommage : chaque table, colonne, clé et garde renommée l'est aussi dans `ReglesDIsolation` ; les tables de l'ancien site de démonstration en sortent.
- **Fait** : toutes les tâches de la CI vertes sur `lot/socle`.

#### L02 · Calendrier et instants

- **But** : la seule classe qui connaît un fuseau, et les types des instants et des jours.
- **Dépend de** : L01.
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-autres.md`, `app-domain-tenancy.md`, `tests-browser.md`, `tests-feature-1.md`, `tests-unit-et-appuis.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 2 fichiers : `Instant.php`, `JourCivil.php` ;
  - reçoit de L01, déjà renommés, 1 fichier, qu'il garde ensuite tels quels : `Calendrier.php` ;
  - adapte 1 fichier : règles nouvelles (1 : `Territoire.php`) ;
  - tests : 12 fichiers de tests existants (11 gardés avec toutes leurs assertions, 1 adapté comme le dit sa ligne, jamais affaibli), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** : aucun.
- **Tables** : aucune.
- **Ce que le lot écrit** :
  - `Territoire` (énumération) : les dix territoires que la règle accepte (« Territoires et ventes hors de France », « Territoires » et ses sous-puces ; « Société et établissements », « Territoires ») : la métropole, la Corse, la Guadeloupe, la Martinique et La Réunion, territoires de la TVA ; la Guyane, Mayotte, Saint-Martin, Saint-Barthélemy et Saint-Pierre-et-Miquelon, hors des territoires de la TVA ; une méthode dit si un territoire est un territoire de la TVA ; `estPrisEnCharge()` reste, faux pour la Guyane, Mayotte et les trois collectivités, jusqu'à L11, qui le retire avec le refus de ces territoires (tant que L11 n'est pas fait, le refus du code existant tient et ses tests restent verts) ; chaque territoire avec son fuseau (`Europe/Paris` pour la métropole et la Corse, `America/Guadeloupe`, `America/Martinique`, `America/Cayenne`, `Indian/Reunion`, `Indian/Mayotte`, `America/Marigot`, `America/St_Barthelemy`, `America/Miquelon`) ; la lecture à la commune du répertoire Sirene donne chacun des dix (971 à 978 et la Corse) et rien pour une autre collectivité d'outre-mer ni pour un pays étranger ;
  - `Calendrier` : le fuseau et le libellé de l'heure de chacun des dix territoires (« Outillage », « Heure des territoires » et « une page qui montre des heures de plusieurs calendriers… ») : la métropole et la Corse, `Europe/Paris`, « heure de Paris » ; la Guadeloupe, `America/Guadeloupe`, « heure de la Guadeloupe » ; la Martinique, `America/Martinique`, « heure de la Martinique » ; La Réunion, `Indian/Reunion`, « heure de La Réunion » ; la Guyane, `America/Cayenne`, « heure de la Guyane » ; Mayotte, `Indian/Mayotte`, « heure de Mayotte » ; Saint-Martin, `America/Marigot`, « heure de Saint-Martin » ; Saint-Barthélemy, `America/St_Barthelemy`, « heure de Saint-Barthélemy » ; Saint-Pierre-et-Miquelon, `America/Miquelon`, « heure de Saint-Pierre-et-Miquelon » ;
  - `Calendrier` : le jour (`AAAA-MM-JJ`) d'un instant, l'année, le minuit local d'un jour en instant UTC, le décalage de n jours à la même heure murale, l'affichage d'un instant avec le nom de l'heure d'un autre territoire (« 20:00 (heure de la Martinique) ») et la mention « (heure d'été) » ou « (heure d'hiver) » d'une heure répétée, à Paris (de 02:00 à 02:59 le dernier dimanche d'octobre) et à Saint-Pierre-et-Miquelon, seul territoire d'outre-mer à changer d'heure (de 01:00 à 01:59 le premier dimanche de novembre) ;
  - le calendrier de Paris pour la société, les courriers, les e-mails, le journal d'audit, l'éditeur et les tâches techniques ;
  - les casts `Instant` (horodatage UTC, jamais d'heure par défaut) et `JourCivil` (date sans fuseau) ;
  - le planificateur à l'heure de Paris, sans tâche quotidienne entre 2 h et 3 h ; les tâches des calendriers des établissements passent toutes les heures et ne traitent que ce que chaque calendrier rend dû.
- **Règles appliquées** : « Outillage », « Instants et jours », « Heure des territoires », « Heure répétée », « Planificateur », « Le contenu signé garde ses dates », « Tests sans hasard ni heure réelle » ; « Territoires et ventes hors de France », « Territoires » et ses sous-puces ; « Société et établissements », « Territoires ».
- **Calculs** : minuit du 2027-03-28 à Paris = 2027-03-27T23:00:00Z ; minuit du 2027-10-31 à Paris = 2027-10-30T22:00:00Z ; minuit du 2027-06-15 en Martinique = 2027-06-15T04:00:00Z ; à La Réunion = 2027-06-14T20:00:00Z ; 2027-10-31T00:30:00Z et 2027-10-31T01:30:00Z s'affichent tous deux « 02:30 » à Paris, l'un « (heure d'été) », l'autre « (heure d'hiver) » ; minuit du 2027-06-15 à Cayenne = 2027-06-15T03:00:00Z, à Mayotte = 2027-06-14T21:00:00Z, à Saint-Martin et à Saint-Barthélemy = 2027-06-15T04:00:00Z, à Saint-Pierre-et-Miquelon = 2027-06-15T02:00:00Z (et 2027-12-15T03:00:00Z en hiver) ; à Saint-Pierre-et-Miquelon, 2027-11-07T03:30:00Z et 2027-11-07T04:30:00Z s'affichent tous deux « 01:30 », l'un « (heure d'été) », l'autre « (heure d'hiver) ».
- **Tests** :
  - chacun des dix territoires : jour d'un instant juste avant et juste après son minuit, dans les deux sens ; son fuseau et son libellé de l'heure, ceux de la liste ci-dessus, dans l'ordre de `Territoire::cases()` (`CalendrierDesTerritoiresTest`) ;
  - les deux changements d'heure à Paris : jour de 23 heures et de 25 heures, décalage de n jours à la même heure murale ;
  - les deux changements d'heure de Saint-Pierre-et-Miquelon (le 2027-03-14, jour de 23 heures, du 2027-03-14T03:00:00Z au 2027-03-15T02:00:00Z ; le 2027-11-07, jour de 25 heures, du 2027-11-07T02:00:00Z au 2027-11-08T03:00:00Z) ; aucun autre territoire d'outre-mer ne change d'heure ;
  - la commune d'un établissement donne son territoire : les huit codes 971 à 978 et la Corse (2A, 2B), chacun son territoire, et rien pour une autre collectivité d'outre-mer ni pour un pays étranger ; chaque territoire dit s'il est un territoire de la TVA ;
  - le 31 décembre et le 1er janvier, quand le jour de Paris ou d'un territoire d'outre-mer n'est pas celui de l'UTC ;
  - le cast `Instant` refuse une valeur sans fuseau ; le cast `JourCivil` refuse une heure ;
  - le planificateur n'a aucune tâche quotidienne entre 2 h et 3 h, heure de Paris ;
  - aucune classe hors de `app/Domain/Calendrier` n'appelle `setTimezone`, `date_default_timezone_set` ni un nom de fuseau (test qui lit le code de `app/`).
- **Vérification de l'isolation** : aucune table nouvelle ; le fuseau d'un établissement se lit seulement depuis l'établissement actif (L03).
- **Fait** : CI verte.

#### L89 · Passage sous faketime aux changements d'heure et d'année

- **But** : faire passer toute la suite, sur PostgreSQL, sous faketime au changement d'année, aux changements d'heure (ceux de Paris et les deux de Saint-Pierre-et-Miquelon) et la nuit, quand le jour de Paris ou d'un territoire d'outre-mer n'est pas celui de l'UTC (« Outillage », « Tests sans hasard ni heure réelle », seconde sous-puce).
- **Dépend de** : L01 (CI), L02 (calendrier des territoires, temps figé des tests).
- **Entrée** : les instants de chaque passage, écrits avec leur fuseau d'après les sources de « Outillage » (« Heure répétée ») et la relecture de S288 (« Lois à relire avant leur lot », « L02 ») : passage à l'heure d'été et à l'heure d'hiver de Paris (dernier dimanche de mars et d'octobre, à 1 heure UTC) ; de Saint-Pierre-et-Miquelon (deuxième dimanche de mars, premier dimanche de novembre).
- **Code existant** : aucune ligne de `cahier/8-reprise-du-code-existant/` ne cite ce lot ; il part du fichier de la CI et du README que L01 reprend.
- **Écrans** : aucun.
- **Ce que le lot écrit** :
  - une tâche de la CI par instant, lancée à chaque envoi (`push`) comme les autres, qui pose l'horloge du système sous `libfaketime` pour PHP et pour PostgreSQL et passe toute la suite : le 31/12 à 23:30 et le 01/01 à 00:30, heure de Paris ; 02:30 le jour du passage à l'heure d'été à Paris (heure qui n'existe pas) et 02:30 le jour du passage à l'heure d'hiver (heure répétée, deux fois) ; 02:30 le deuxième dimanche de mars et 01:30 le premier dimanche de novembre à Saint-Pierre-et-Miquelon ; 23:30 UTC un jour où Paris est déjà le lendemain ; 02:00 UTC, quand la Guadeloupe, la Martinique, la Guyane et Saint-Pierre-et-Miquelon sont encore la veille, et 21:00 UTC, quand La Réunion et Mayotte sont déjà le lendemain ;
  - les instants se calculent pour l'année de l'envoi depuis la règle des dates (directive 2000/84/CE, décret n° 2017-292), jamais écrits en dur pour une seule année ; le README dit chaque tâche et comment la relancer à la main ;
  - un test qui vérifie, dans chaque tâche, que PHP et PostgreSQL lisent le même instant (écart nul) ;
  - aucun test ne se saute sous faketime : un test qui y échoue révèle une dépendance à l'heure réelle, corrigée à sa source (protocole, point 4).
- **Règles appliquées** : « Outillage » : « la suite passe aussi » (§20.2) ; en renvoi, codées d'abord par un autre lot : « Outillage » §20 ; et ce qui vaut dans chaque lot (1.3).
- **Calculs** : dates de passage de l'année N : le dernier dimanche de mars et d'octobre à 01:00 UTC (Paris) ; à Saint-Pierre-et-Miquelon, le deuxième dimanche de mars à 02:00 et le premier dimanche de novembre à 02:00, heure locale ; en 2027 : 28/03 et 31/10 (Paris), 14/03 et 07/11 (Saint-Pierre-et-Miquelon).
- **Tests** : toute la suite sous chaque instant ; en plus : l'instant de chaque tâche est celui que donne la règle des dates pour l'année de l'envoi ; ticket Z, clôture du jour et caisses personnelles au passage de l'année ; une heure répétée inscrite « (heure d'été) » puis « (heure d'hiver) » au journal des événements et au journal d'audit ; aucune tâche quotidienne entre 2 h et 3 h, heure de Paris.
- **Vérification de l'isolation** : aucune table ; `app:verifier-isolation` passe aussi dans chaque tâche sous faketime.
- **Fait** : CI verte, chaque tâche sous faketime comprise.

#### L03 · Sociétés, établissements et isolation

- **But** : les deux premières tables, toute l'infrastructure de l'isolation et la vérification de nuit.
- **Dépend de** : L02.
- **Entrée** : les fiches de ses tables (3.2).
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-caisse-charges-tableau.md`, `app-domain-tenancy.md`, `app-http-console-et-autres.md`, `database.md`, `tests-browser.md`, `tests-feature-1.md`, `tests-feature-2.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 9 fichiers : `ProblemeDIsolation.php`, `RapportDIsolation.php`, `ResultatDUnControle.php`, `SchemaDeLaBase.php`, `VerificationDeLIsolation.php` et 4 autres ;
  - reçoit de L01, déjà renommés, 14 fichiers, qu'il garde ensuite tels quels : `VerifierLIsolation.php`, `DeclencheursDeProtection.php`, `AgitDansLaSociete.php`, `BelongsToMagasin.php`, `BelongsToSociete.php` et 9 autres ;
  - adapte 9 fichiers : règles nouvelles (5 : `ControlesDeLApplication.php`, `ControlesDeLaBase.php`, `ReglesDIsolation.php`, `Magasin.php` et 1 autre) ; tables changées comme `cahier/2` (2 : `0001_01_00_000000_create_societes_table.php`, `0001_01_01_000000_create_magasins_table.php`) ; montants en centimes (2 : `Magasin.php`, `Societe.php`) ; fabriques qui passent par les actions (2 : `MagasinFactory.php`, `SocieteFactory.php`) ;
  - tests : 14 fichiers de tests existants (14 gardés avec toutes leurs assertions), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** : aucun.
- **Tables** : `societes` (racine) et `etablissements` (portée société). Le SIREN est unique tant que la société n'est ni close ni révoquée ; le SIRET est unique dans la société ; un SIRET réservé est unique dans tout le logiciel (liste fermée du protocole) ; un seul établissement principal par société ; chaque établissement porte son `Territoire`.
- **Modèles et infrastructure** : `Societe` (sans scope), `Etablissement` (`BelongsToSociete`) ; `BelongsToEtablissement`, `BelongsToSociete`, `EtablissementScope`, `SocieteScope` ; `ContexteActif` ; `ReglesDIsolation` ; `DeclencheursDeProtection` ; la commande `app:verifier-isolation`.
- **Ce que vérifie `app:verifier-isolation`**, par Laravel puis par SQL :
  - chaque table de la base est connue de `ReglesDIsolation`, avec une seule portée ;
  - chaque établissement est dans sa société ;
  - chaque référence entre lignes reste dans le même établissement ou la même société ;
  - chaque clé étrangère entre tables d'établissement est composée ;
  - chaque compte cité par une ligne appartient à la société de la ligne ;
  - aucune vente ni aucun encaissement n'est au nom d'un compte d'un cabinet ou d'un expert-comptable déclaré chez un client (contrôle actif dès L21 ; TA, parties 5 et 6.4) ;
  - chaque chaîne (journal d'audit, registre signé) est continue ;
  - chaque garde de `ReglesDIsolation::DECLENCHEURS` existe en base ;
  - chaque modèle d'une table d'établissement ou de société porte son scope ;
  - la vue de chaque compte ne lui montre que ses établissements et sa société.
- **Planification** : chaque nuit, en production et en développement ; au moindre problème, un e-mail à l'éditeur qui nomme le contrôle et la table, sans aucune donnée d'une société.
- **Règles appliquées** : protocole, point 2 ; « Isolation des sociétés et des établissements, lectures permises hors portée », « Chaque société est strictement isolée », « Les données propres à une société » ; « Société et établissements », « Une société et un établissement ne se suppriment jamais » ; « Tables de la base ».
- **Tests** :
  - le scope cache les lignes d'un autre établissement et d'une autre société, en lecture, en mise à jour et en suppression ;
  - `etablissement_id` et `societe_id` hors de `$fillable` : une affectation de masse est sans effet ;
  - un établissement ne peut pas viser une autre société (clé composée refusée en base) ;
  - une société et un établissement ne se suppriment pas (garde en base) ;
  - `app:verifier-isolation` : une base saine passe ; chaque défaut planté (table inconnue, référence croisée, clé simple, garde absente, scope absent) est trouvé et nommé ; l'e-mail à l'éditeur part et ne contient aucune donnée d'une société ;
  - SIRET : le même SIRET dans deux sociétés est permis, deux fois dans la même société est refusé ;
  - concurrence : deux créations du premier établissement principal en même temps n'en laissent qu'un.
- **Types d'activité (TA)** : `societes.type_activite` à deux valeurs, « entreprise » ou « cabinet », et `etablissements` avec ses six activités, `proprietaire_vend`, `code_activite` et `nomenclature`, avec leurs contraintes de TA, partie 7.3.
- **Étude de la partie 1 (D1.1, R460)** : `societes.en_liquidation` (non nulle, `false` au départ) et `societes.liquidateurs` (contrainte `societes_liquidateurs_en_liquidation`), `etablissements.exploitation` (non nulle, `propre` au départ, contrainte `etablissements_exploitation_connue`), fiches de `societes` et de `etablissements` ; règle : « Documents de vente », « Identité imprimée ». La case et les liquidateurs se règlent dans 100, partie identité (L09), « Exploitation du fonds » dans la fiche de l'établissement (L11). Tests : des liquidateurs sans la case et une exploitation inconnue refusés par la base ; une société en liquidation imprime « Société en liquidation » juste après sa raison sociale, suivie de ses liquidateurs, et un entrepreneur individuel « En liquidation judiciaire » après sa dénomination ; un établissement en location-gérance ou en gérance-mandat imprime « Locataire-gérant » ou « Gérant-mandataire » sur ses seuls documents, jamais sur ceux d'un autre établissement de la société ; un document émis garde la mention de son émission quand la case ou le choix change ensuite (impression et figement vérifiés dès L21, L23, L24 et L25).
- **Fait** : CI verte.

#### L04 · Comptes, rôles et autorisations

- **But** : les comptes, les affectations et les autorisations, avec leurs référentiels en base.
- **Dépend de** : L03.
- **Entrée** : les fiches de ses tables (3.2).
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-autres.md`, `app-domain-tenancy.md`, `app-http-console-et-autres.md`, `database.md`, `tests-feature-1.md`, `tests-feature-2.md`, `tests-unit-et-appuis.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 6 fichiers : `OperateurCourant.php`, `FigeLeNomDeSesAuteurs.php`, `SourceDeHasard.php`, `StatutCompte.php`, `CompteConnecte.php` et 1 autre ;
  - reçoit de L01, déjà renommés, 15 fichiers, qu'il garde ensuite tels quels : `AutorisationsSociete.php`, `LecteurDesDroits.php`, `CompteCree.php`, `Affectation.php`, `Identifiant.php` et 10 autres ;
  - adapte 12 fichiers : règles nouvelles (6 : `ControleDesDroits.php`, `PermissionRegistry.php`, `RoleMagasin.php`, `RoleSociete.php` et 2 autres) ; tables changées comme `cahier/2` (5 : `0001_01_01_000001_create_users_table.php`, `2026_10_02_095000_create_referentiel_autorisations_magasin_table.php`, `2026_10_02_095001_create_referentiel_autorisations_societe_table.php`, `2026_10_02_100005_create_affectations_table.php` et 1 autre) ; fabriques qui passent par les actions (1 : `UserFactory.php`) ;
  - tests : 33 fichiers de tests existants (33 gardés avec toutes leurs assertions), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** : aucun ; les écrans des comptes viennent en L12.
- **Tables** : `users`, `affectations`, `autorisations_affectations`, `autorisations_societe`, `referentiel_autorisations_etablissement`, `referentiel_autorisations_societe`.
- **Modèles, policies, autorisations** :
  - `User` (portée société), `Affectation`, `AutorisationAffectation`, `AutorisationSociete` ;
  - rôles : propriétaire, administrateur (tous les établissements ou une sélection), responsable, vendeur, observateur ; l'expert-comptable déclaré arrive en L50, les comptes des cabinets en L46 ;
  - `PermissionRegistry` : une constante par autorisation, jamais une chaîne écrite ailleurs ; chaque ligne des deux référentiels insérée par leur migration de création ;
  - les droits viennent des cases cochées, jamais du rôle seul (S133) ; les trois cases réservées au propriétaire (télécharger les documents par période, voir les graphiques, et la troisième de `COMPTES.md`) ne viennent que de lui, compte par compte ;
  - `FigeLeNomDeSesAuteurs` : chaque ligne qui cite un compte garde son nom tel qu'il était au moment du geste ;
  - identifiant de connexion de 8 chiffres, tiré au hasard, unique dans tout le logiciel (liste fermée du protocole).
- **Règles appliquées** : « Comptes et équipe », « Identifiant de connexion », « Propriétaire », « Administrateurs », « Responsables », « Vendeurs et observateurs », « « Tableau de bord : voir les graphiques » », « « Charges : ajouter » », « Compte de membre », « L'historique garde le nom » ; « Vendeurs et tableau de bord », « Vendeurs ».
- **Tests** :
  - un compte n'appartient qu'à une société, pour toujours ; un membre n'a qu'un établissement ;
  - un seul propriétaire par société (garde en base) ;
  - chaque case se coche et se décoche par qui en a le droit, et se refuse aux autres ;
  - un administrateur d'une sélection n'atteint que ses établissements ;
  - les cases d'un compte se cochent depuis l'état lu à l'ouverture de leur fenêtre (« Rôle et autorisations », « Modifier la portée et les autorisations de société ») : si ses cases ont changé depuis (un autre onglet), l'enregistrement est refusé sans rien écrire ni défaire, avec « Ces autorisations ont changé depuis l'ouverture de la fenêtre. Fermez-la et rouvrez-la pour voir leur état. » ; le même état, dans un autre ordre ou avec un doublon, est accepté ;
  - le référentiel refuse une autorisation inconnue (clé étrangère) ;
  - identifiant : 8 chiffres, unique ; deux tirages qui tombent sur le même identifiant en même temps n'en gardent qu'un (groupe `concurrence`) ;
  - isolation : un compte de la société A ne lit, ne coche ni ne voit aucun compte de la société B, ni d'un autre établissement de A sans droit ;
  - la garde d'un geste, que les écrans appellent pour montrer un bouton, n'écrit rien, même plus tard (ni promesse, ni minuterie) : l'empreinte de toutes les tables est la même avant et après.
- **Vérification de l'isolation** : contrôles des comptes cités et des affectations.
- **Étude de la partie 1 (Q1.1 a, R462 ; M1.15, M1.16)** : `users.password` devient facultatif, toujours vide pour un compte retiré, comme `remember_token` (contrainte `users_secrets_effaces_au_retrait`) ; index (societe_id, statut, name) de `users` et (societe_id, etablissement_id) de `affectations`. Tests : un compte retiré qui garde son empreinte ou son jeton est refusé par la base ; la liste des comptes et l'équipe d'un établissement se lisent sur leur index (le geste du retrait et de la réintégration se teste en L12).
- **Partage avec les autres lots** : les états de chaque compte (actif, suspendu, retiré) se gardent datés, au jour près : les comptes du forfait (L83) les lisent.
- **Fait** : CI verte.

#### L05 · Journal d'audit

- **But** : le journal d'audit chaîné, en ajout seul, dès les fondations ; chaque lot suivant y inscrit ses actions importantes.
- **Dépend de** : L04.
- **Entrée** : les fiches de ses tables (3.2).
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-tenancy.md`, `app-filament.md`, `app-http-console-et-autres.md`, `config-et-outillage.md`, `database.md`, `tests-feature-2.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 4 fichiers : `VerifierJournalAudit.php`, `JournalAuditNonConfigureException.php`, `TraceAudit.php`, `EntreeAuditPolicy.php` ;
  - reçoit de L01, déjà renommés, 10 fichiers, qu'il garde ensuite tels quels : `PurgerJournalAudit.php`, `PurgerTraces.php`, `CategorieAudit.php`, `EntreeAudit.php`, `TeteJournalAudit.php` et 5 autres ;
  - adapte 7 fichiers : règles nouvelles (1 : `ActionAuditee.php`) ; écrans refaits comme la maquette (4 : `AfficheLeJournalDAudit.php`, `JournalAuditResource.php`, `ListEntreesAudit.php`, `VoirEntreeAudit.php`) ; tables changées comme `cahier/2` (2 : `2026_10_02_100008_create_journal_audit_table.php`, `2026_10_02_100010_create_traces_audit_table.php`) ;
  - tests : 2 fichiers de tests existants (2 gardés avec toutes leurs assertions), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** : 102 « Journal d'audit » (`{"v":"soc","t":"audit"}`), vu par `jmorel`, `srenaud`, `drak`, `nlebrun`, `shaddad`, `jmasson`, `cferrand` (propriétaires) ; il reste au propriétaire (S137).
- **Tables** : `journal_audit` (portée société, établissement facultatif), séquence unique par établissement, ou par société quand l'établissement est vide ; la table des traces (adresse IP, navigateur), à part, effacées après un an.
- **Modèles, policies, autorisations** : `EntreeDAudit` (`BelongsToSociete`), `TraceDAudit` ; l'action `InscrireAuJournal`, appelée dans la transaction de chaque geste ; policy : le propriétaire seul.
- **Règles appliquées** : « E-mails, journal d'audit, téléchargements, fichiers reçus », « Journal d'audit », « Il est en ajout seul, chaîné », « Chaque catégorie se conserve », « L'adresse IP et le navigateur » ; « Outillage », « Heure répétée ».
- **Calculs** : chaque entrée porte l'empreinte SHA-256 de la précédente de sa chaîne et de son propre contenu ; la première entrée d'une chaîne porte une empreinte de départ fixe.
- **Tests** :
  - ajout seul : mise à jour et suppression refusées par la base ;
  - chaîne continue par établissement et par société ; une entrée modifiée en base est trouvée par la vérification ;
  - deux inscriptions en même temps dans la même chaîne gardent une séquence sans trou ni doublon (groupe `concurrence`) ;
  - les traces s'effacent au bout d'un an jour pour jour, l'entrée reste, hors une entrée « Connexion », qui s'efface avec sa trace (Q1.2 a de `etudes/partie-01.md`) ;
  - écran 102 : le propriétaire voit son journal ; un administrateur, un responsable, un vendeur reçoivent la page « Cette page n'est pas ouverte à votre compte. » ; filtres, recherche, tri et compteurs sans appel au serveur ; une autre période (« Ce mois-ci » au départ, un mois, une année ou deux dates) ouvre une nouvelle page, sans rien enregistrer (C1.2 de `etudes/partie-01.md` ; « Écrans ») ; déplier une entrée (zéro requête) ; heure répétée affichée avec sa mention ;
  - isolation : aucune entrée d'une autre société ne se lit, même par une adresse forgée.
- **Vérification de l'isolation** : chaînes du journal.
- **Étude de la partie 1 (E1.1 ; D1.2 et Q1.2 a, R461 et R463 ; M1.14, M1.19)** : 102 reçoit « Période » et « Exporter » (CSV ou XLSX, les seules entrées de la période et des filtres affichés, préparé en file, chaque export au journal) ; index (societe_id, created_at) et index partiel (societe_id, expire_le) de `journal_audit` ; chaque connexion d'un compte, réussie ou non, s'inscrit en entrée « Connexion », dans une catégorie à part, avec `expire_le` un an après et sa trace à part. Règles : « E-mails, journal d'audit, téléchargements, fichiers reçus » (« La page « Journal d'audit » », « Chaque connexion d'un compte », « L'adresse IP et le navigateur »), « Caisse et clôtures » (« Seules s'effacent »). Tests : la page ne lit que les entrées de la période, en une requête sur l'index ; l'export ne sort que la période et les filtres affichés, jamais une entrée d'une autre société, s'efface au septième jour et ne se télécharge plus par l'ancien propriétaire après une transmission de la propriété ; une connexion réussie ou manquée d'un identifiant connu s'inscrit au journal de la seule société du compte, un identifiant inconnu nulle part ; une entrée « Connexion » s'efface au bout d'un an jour pour jour, la chaîne de sa catégorie restant vérifiable et les entrées des opérations et de la gestion des accès restant ; deux connexions en même temps gardent une séquence sans trou (groupe `concurrence`) ; navigateur : changer de période, filtrer, exporter.
- **Partage avec les autres lots** : la fonction unique des effacements, liste fermée de « Conservation et effacements », naît ici, L79 et L80 y ajoutant leurs lignes ; l'outil des exports CSV et XLSX sert aux éditions et aux listes, jamais aux graphiques, dont « Voir les chiffres » se lit à l'écran (décision de l'éditeur).
- **Fait** : CI verte.

#### L06 · Panneaux et coquille des écrans

- **But** : les trois panneaux, leur style tiré de la maquette, et tout ce qui est commun aux écrans.
- **Dépend de** : L04, L05.
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-autres.md`, `app-domain-tenancy.md`, `app-filament.md`, `app-http-console-et-autres.md`, `config-et-outillage.md`, `database.md`, `resources-public-lang.md`, `tests-browser.md`, `tests-feature-1.md`, `tests-feature-2.md`, `tests-unit-et-appuis.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 25 fichiers : `RechercheSansAccents.php`, `EntetesDeConfiance.php`, `RequeteDuModele.php`, `SensDuTri.php`, `TemoinsEnTableau.php` et 20 autres ;
  - reçoit de L01, déjà renommés, 14 fichiers, qu'il garde ensuite tels quels : `GereLesExceptionsMetier.php`, `PrendLeCalendrierDuMagasin.php`, `RevientALaListeSiLeDocumentEstSupprime.php`, `SignaleUneLigneDisparue.php`, `SupprimeEnMasseLigneParLigne.php` et 9 autres ;
  - adapte 13 fichiers : règles nouvelles (11 : `AjouterLesEnTetesDeSecurite.php`, `VerifierLeJetonCsrf.php`, `deux-modes.css`, `rangees-choisies.css` et 7 autres) ; écrans refaits comme la maquette (2 : `CouleursLisibles.php`, `TableauEntry.php`) ;
  - tests : 34 fichiers de tests existants (33 gardés avec toutes leurs assertions, 1 adapté comme le dit sa ligne, jamais affaibli), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute la table nouvelle `versions_des_regles`, les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** : la coquille de chaque écran : barre du haut (« Bonjour », rôle, cloche, bascule clair et sombre), menu de chaque panneau selon les droits, fil d'Ariane, cartes sur téléphone, pied de page ; la page d'un écran non ouvert, « Cette page n'est pas ouverte à votre compte. », et la page « Page introuvable. » (S105) ; les bulles d'information (S104) ; la palette Ctrl K (S108) ; la version des règles affichée (S106).
- **Ce que le lot écrit** :
  - les panneaux `app`, `societe`, `cabinet` de 2.5, le choix du locataire par `uuid`, le refus d'un locataire étranger ;
  - les feuilles de style à la main (S56) : gris Gray de la maquette (S55), contrôle du contraste AA par `App\Filament\CouleursLisibles`, police Inter servie par PILIQI, jamais par un autre site (S157) ;
  - les jetons de couleur de `REPRODUIRE.md`, en clair et en sombre ;
  - la carte d'erreur métier : une alerte claire, en français, qui dit pourquoi le geste est refusé, jamais une erreur technique ;
  - aucun nombre dans un menu (S158) ;
  - Ctrl K : la palette liste les écrans permis au compte, sans appel au serveur, sans chercher de fiches ;
  - une seule fonction de fenêtre pour toute fenêtre de PILIQI (le composant commun, jamais une fenêtre qui gère son clavier à elle) : à l'ouverture, le focus va au premier champ, sinon au premier bouton ; Tab et Maj+Tab tournent dans la fenêtre sans en sortir (un groupe de boutons radio n'est qu'un arrêt) ; Échap la ferme comme son bouton « Annuler » ou « Fermer », sauf pendant l'envoi d'un geste ; à la fermeture, le focus revient au bouton qui l'a ouverte, ou au titre de la page quand ce bouton n'existe plus ; ouvrir et fermer ne demandent rien au serveur (maquette : `app-ui.js`, « les fenêtres au clavier ») ;
  - une fiche affichée se relit par son uuid avant d'ouvrir une fenêtre ou d'envoyer un geste : absente de la portée, la page du catalogue « Page introuvable. » ou le refus du catalogue du geste, jamais l'erreur technique (`cahier/6`, « Fiche relue avant d'agir »).
- **Règles appliquées** : « Écrans » en entier, dont « Écrans : une erreur métier », « Aucune page ne charge rien d'un autre site », « Aucun formulaire ne part vers un autre site », « Aucun écran n'utilise une classe de style absente », « Chaque écran, chaque fenêtre, chaque menu déroulant ouvert », « Le menu de l'espace de la société ne montre à un administrateur » ; « Isolation des sociétés et des établissements, lectures permises hors portée », « Espace d'administration ».
- **Tests** :
  - chaque panneau refuse un locataire d'une autre société et un locataire inexistant, avec la même page « Page introuvable. » ;
  - toute fiche absente ou hors de la portée du compte, sur tout écran de tout module (client, devis, facture, document d'un autre vendeur, avoir, paiement, clôture, journée d'e-reporting, enregistrement, produit, service, fournisseur, facture d'achat, avoir fournisseur, inventaire ; au cabinet, collaborateur, entrée du journal, dossier absent ou hors de l'équipe du compte), donne la même page « Page introuvable. », jamais « pas ouverte », « Accès refusé », « Accès réservé » ni un texte propre à l'écran (le test de la maquette est `tests/pages-de-refus.js`) ;
  - dans le panneau d'un établissement, une page de la société (Comptes, Établissements, journal d'audit, identité…) montre « Cette page n'est pas ouverte à votre compte. », sans la page ni le menu de la société ; le menu du compte n'y propose ni l'administration de la société ni un autre établissement, et le rôle d'un administrateur y est « Administrateur · <établissement> » (`tests/gestes-montres.js`) ;
  - un bouton suit la garde de son geste, jamais le rôle : la vue d'un écran, rendue dans n'importe quelle session, ne montre un bouton que si le geste serait accepté ; le test appelle la fonction même de l'écran qui décide du bouton, jamais une copie de sa condition (le test de la maquette, « gestes des écrans : « Modifier la portée » et « Changer de rôle »… », appelle `peutChangerLaPorteeM1` et `peutChangerDeRoleM1` de `app-m1.js`) ;
  - une erreur du code d'une vue affiche « Écran indisponible » seul, jamais le texte de l'exception, à 1 280 et 390 px, en clair et en sombre ;
  - une notification affichée ne survit pas à un changement de compte, d'espace ou d'établissement ni à une nouvelle connexion ; une notification différée (accusé de réception) ne s'affiche plus après un tel changement, le geste se terminant ;
  - un écran de l'espace courant que le compte n'a pas montre « Cette page n'est pas ouverte à votre compte. » ; aucune page ne s'intitule « Accès refusé » ;
  - le menu de chaque rôle ne montre que ses entrées ;
  - aucune page ne demande une ressource d'un autre site (le test en navigateur liste les requêtes) ;
  - contraste AA de chaque couleur, en clair et en sombre ;
  - navigateur : ouvrir et fermer le menu, ouvrir Ctrl K, filtrer ses écrans, ouvrir une bulle : zéro requête pour chacun ; choisir un écran dans Ctrl K ouvre sa page ; basculer clair et sombre change l'écran aussitôt et ne fait qu'une requête, en arrière-plan, qui retient le thème dans le compte, l'écran revenant au thème enregistré avec une alerte si elle échoue, et rien ne s'écrit dans le navigateur (« Écrans », menu du compte) ;
  - navigateur, les fenêtres (le test de la maquette est `tests/fenetres-clavier.js`) : pour « Rôle et autorisations », « Créer un administrateur », une fenêtre de mot de passe et la fenêtre d'un composant commun, le focus à l'ouverture, Tab et Maj+Tab qui passent par chaque arrêt attendu, dans l'ordre puis dans l'ordre inverse, et tournent sans sortir (les arrêts attendus se calculent dans le test, sur le DOM de la fenêtre : chaque élément rendu et actif, un seul par groupe de ronds, jamais par la fonction de la page), Échap qui ferme, Échap sans effet pendant l'envoi d'un geste puis qui ferme, le focus rendu au bouton ou au titre, zéro requête pour ouvrir et fermer ;
  - navigateur, chaque geste d'affichage de chaque écran du module 1, pour chaque compte : zéro requête (`tests/affichage-zero-appel.js` : 914 gestes d'affichage essayés, boutons, saisies, changements et contrôles des fenêtres, dont ceux qui n'apparaissent qu'après un autre geste, les contrôles rangés dans un menu « ⋯ » d'abord ouverts ; chacun des 37 gestionnaires d'affichage du module 1 est essayé au moins une fois, sinon le test échoue) ;
  - navigateur, deux onglets (`tests/deux-onglets.js`) : deux comptes dans deux onglets ne se mélangent pas, un geste de l'un est lu par l'autre sans rien faire, une carte périmée donne un refus du catalogue, un jeton rejoué depuis l'autre onglet rend le résultat enregistré (même contenu, même compte) ou est refusé ; rejoué par un autre compte du même établissement, autorisé au même geste, il est refusé par la règle du jeton (`refus.jeton.autre_demande`) ; une fenêtre d'autorisations ouverte avant qu'un autre onglet change les cases du compte est refusée dans son alerte, rien n'est écrit ni défait, et rouverte elle montre les cases de l'autre onglet ;
  - mise en page à la largeur d'un téléphone : les listes deviennent des cartes (S102) ; l'application PILIQI est le site ouvert sur un téléphone, et une photo se prend par le champ de fichier du navigateur (S160).
- **Fait** : CI verte.

#### L07 · Connexion, profil et postes reconnus

- **But** : entrer dans PILIQI, en sortir, gérer son profil, ses postes et son accès.
- **Dépend de** : L06.
- **Entrée** : les fiches de ses tables (3.2).
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-tenancy.md`, `app-filament.md`, `app-http-console-et-autres.md`, `config-et-outillage.md`, `database.md`, `resources-public-lang.md`, `tests-browser.md`, `tests-feature-2.md`, `tests-unit-et-appuis.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 16 fichiers : `ChangerSonMotDePasseAction.php`, `ChoisirSonMotDePasseParLeLienAction.php`, `ConfirmerNouvelleAdresseAction.php`, `DemanderUneNouvelleAdresseAction.php`, `AdresseChangeeMail.php` et 11 autres ;
  - reçoit de L01, déjà renommés, 11 fichiers, qu'il garde ensuite tels quels : `PosteReconnu.php`, `FournisseurDesComptes.php`, `JetonsDuLien.php`, `LimitationDesConnexions.php`, `PostesReconnus.php` et 6 autres ;
  - adapte 9 fichiers : règles nouvelles (2 : `choisir-son-mot-de-passe.blade.php`, `page-du-lien.blade.php`) ; écrans refaits comme la maquette (7 : `ChoisirSonMotDePasse.php`, `Connexion.php`, `DemandeDeLien.php`, `ModifierProfil.php` et 3 autres) ;
  - tests : 11 fichiers de tests existants (11 gardés avec toutes leurs assertions), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tables nouvelles `doubles_authentifications`, `codes_de_secours`, les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** :
  - 024 et 062 « Postes reconnus » (`{"v":"m","g":"MTR","t":"postes"}`, `{"v":"m","g":"LYO","t":"postes"}`), vus par `hperrin` et `mjoseph` ;
  - connexion, profil, mot de passe oublié, premier mot de passe, double authentification.
- **Règles appliquées** : « Comptes et équipe », « Identifiant de connexion », « Connexion », « Profil », « Premier mot de passe », « Accès perdu », « Suspension et retrait ».
- **Calculs** : limite de débit des essais de connexion par identifiant et par adresse.
- **Tests** :
  - connexion par identifiant ; par adresse e-mail pour le propriétaire seul ; refus d'un compte suspendu ou retiré, avec un message qui ne dit pas si le compte existe ;
  - premier mot de passe égal à l'identifiant, changement exigé à la première connexion ;
  - mot de passe : longueur minimale et refus des mots trop simples, aux deux bornes ;
  - « Se souvenir de moi » proposé au propriétaire seul ;
  - postes reconnus : ajout, retrait, refus d'un poste d'un autre établissement ;
  - isolation : un compte ne voit que ses postes ;
  - navigateur : chaque geste de 024 et 062 ; connexion, déconnexion, profil.
- **Types d'activité (TA)** : « Se souvenir de moi » ne se propose jamais sur un poste reconnu d'un établissement : le propriétaire qui vend s'y connecte à chaque fois (TA, partie 6.4). Entrée : la règle reportée dans « Comptes et équipe ». Tests : sur un poste reconnu d'un établissement, la case n'apparaît pas ; sur un autre poste, elle apparaît.
- **Marques** :
  - Écrans « connexion, profil, mot de passe oublié, premier mot de passe (S139) ; double authentification (S79) » : dessinés et acceptés (décision de l'éditeur) : `images-module-2/` (C1, C2, C3, C4, C5, P1, P2, P3, P4, P9, P10, M1, M2, M4, M3, D1, D2, D3, D4, D5, P5, P6, P7, P8) ; `images-module-2b/` (C1, P1, P15, M4, D6).
- **Fait** : CI verte.

#### L08 · E-mails, notifications, fichiers reçus et jetons

- **But** : les quatre services communs que tous les lots suivants appellent.
- **Dépend de** : L05, L06.
- **Entrée** : les fiches de ses tables (3.2) ; les e-mails envoyés et les fichiers reçus.
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-autres.md`, `app-domain-tenancy.md`, `app-filament.md`, `app-http-console-et-autres.md`, `config-et-outillage.md`, `database.md`, `resources-public-lang.md`, `tests-browser.md`, `tests-feature-1.md`, `tests-feature-2.md`, `tests-unit-et-appuis.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 35 fichiers : `EssayerUnCourriel.php`, `CelluleDeTableur.php`, `EnTetesDesFichiers.php`, `ContenuActif.php`, `FichierRefuseException.php` et 30 autres ;
  - reçoit de L01, déjà renommés, 16 fichiers, qu'il garde ensuite tels quels : `PurgerActionsTraitees.php`, `AnalyseurDePdf.php`, `ControleDesFichiers.php`, `RaisonDuRefus.php`, `ActionTraitee.php` et 11 autres ;
  - adapte 10 fichiers : règles nouvelles (9 : `SurveillerLaFileDAttente.php`, `PasUnDomaineReserve.php`, `AntivirusFactice.php`, `CourrielsServiceProvider.php` et 5 autres) ; écrans refaits comme la maquette (1 : `CartesDesNotifications.php`) ;
  - tests : 24 fichiers de tests existants (23 gardés avec toutes leurs assertions, 1 adapté comme le dit sa ligne, jamais affaibli), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** : la cloche de chaque panneau ; la carte qui montre toute seule une notification arrivée pendant qu'une page est ouverte (modèle A, 8 secondes, barre de temps, lien « Voir ») ; la confirmation brève d'un geste, sans barre ni lien.
- **Ce que le lot écrit** :
  - e-mails : files d'attente, limites (60 par heure et par membre, 200 par heure et par établissement), nouvel essai aussitôt, puis après 30 secondes et 2 minutes ; refus des domaines réservés en production ; un e-mail demandé ne part que si la personne a encore le droit au moment de l'envoi ;
  - notifications : la cloche marque lue la notification ouverte (S103) ; chaque notification porte la société de l'espace où elle se lit et, pour un établissement, cet établissement, par des clés composées ; la cloche d'un panneau ne lit que celles de son établissement, celle de l'espace de la société celles de la société et des établissements de la portée du compte, par les index de `notifications` (« Isolation des sociétés et des établissements, lectures permises hors portée », « Produit » ; étude de la partie 26, IL26.2) ;
  - jetons des demandes répétées : chaque geste de la liste de « Paiements et avoirs, demandes répétées », « Demandes répétées », porte un jeton unique lié à l'empreinte du contenu de sa demande ; une demande répétée après une réponse perdue renvoie le résultat enregistré ; le même jeton avec un autre contenu est refusé ; les jetons s'effacent après 30 jours ; chaque lot qui écrit l'un de ces gestes l'utilise (validation d'achat dès L17) ;
  - fichiers reçus : type lu dans le contenu (PDF, JPEG, PNG), nom réécrit, PDF lu en entier par `qpdf` et refusé s'il contient du JavaScript, un lancement de programme ou une action automatique, photo décodée et réenregistrée sans ses métadonnées, antivirus derrière l'interface `Antivirus` (ClamAV en production, fausse implémentation en test), téléchargement toujours en pièce jointe, chaque refus au journal d'audit ; l'original gardé octet pour octet à côté de la copie nettoyée (S26).
- **Règles appliquées** : « E-mails, journal d'audit, téléchargements, fichiers reçus », « E-mails », « Un envoi d'e-mail raté », « Fichiers reçus » et ses sous-puces ; « Paiements et avoirs, demandes répétées », « Demandes répétées » et ses sous-puces ; « Caisse et clôtures », « Conservation et effacements » (jetons après 30 jours) ; « Comptes et équipe », « Un e-mail demandé par une personne » ; « Écrans », « Une notification de la cloche » ; « Outillage », « Domaines réservés » ; S26.
- **Tests** :
  - limites d'e-mails : le 60e passe, le 61e attend ; le 200e d'un établissement passe, le 201e attend ;
  - nouvel essai aux trois délais, puis abandon inscrit ;
  - chaque sorte de fichier refusée (faux PDF, PDF avec JavaScript, virus de test, type inconnu) et chaque sorte acceptée ; métadonnées retirées d'une photo ; original gardé à l'identique ;
  - notification : n'arrive qu'aux comptes qui ont la cloche et le droit ; marquée lue à l'ouverture ;
  - jetons : même jeton et même contenu renvoient le même résultat ; même jeton et autre contenu refusés ; deux demandes au même jeton en même temps n'écrivent qu'une fois (groupe `concurrence`) ; effacement au 30e jour, pas au 29e ; un jeton d'une société n'est jamais trouvé pour une autre ;
  - isolation : un fichier, une notification ou un e-mail d'une société ne se lit jamais d'une autre ; une notification d'un établissement ne se lit ni dans le panneau d'un autre établissement ni, l'établissement sorti de la portée du compte, dans l'espace de la société ; la carte n'écrit rien sur la notification ;
  - navigateur : ouvrir la cloche, ouvrir une notification, la carte qui apparaît et disparaît (zéro requête pour l'ouverture de la cloche déjà chargée ; « Voir » ouvre la page).
- **Marques** :
  - « Attend le choix de l'éditeur : bibliothèque de conversion du format HEIC (S60) ».
  - Écrans « carte de notification du modèle A dans les trois espaces (S139) » : dessinés et acceptés (décision de l'éditeur) : `images-module-26/` (N26.5, R26.2).
  - « Point ouvert (étude de la partie 26) : une notification « déjà montrée à ce compte » ne revient pas en carte (« Écrans ») ; la page tient son curseur, sans rien écrire à l'affichage, mais rien ne le tient d'un onglet, d'une session ou d'un appareil à l'autre ; le lot propose la façon de le tenir sans écrire à l'affichage, ou la question va à l'éditeur ».
- **Fait** : CI verte.

#### L90 · Fonctions prises par la société et garde commune

- **But** : les prix datés de PILIQI ; les fonctions que chaque société prend, en périodes datées, avec son paiement et ses factures en plus ; la garde commune que chaque route, chaque action et chaque tâche d'une fonction appelle, dans la transaction de son écriture ; les menus et la palette d'après les fonctions prises. Ni facture, ni encaissement, ni ajout ou retrait par le propriétaire après la validation, ni plafond : L83. Le choix aux premières étapes : L09, qui appelle ce lot.
- **Dépend de** : L03 (sociétés, établissements), L04 (comptes et autorisations), L06 (coquille, menus, palette, pages de refus), L08 (jetons).
- **Entrée** : « Abonnements, forfait et fonctions », avec la liste fermée des fonctions et le lot qui code chacune (tableau ci-dessous) ; les fiches des trois tables que le lot crée, dans le plan par partie.
- **Code existant** : aucune ligne de `cahier/8-reprise-du-code-existant/` ne cite ce lot ; le lot écrit tout ce qu'il décrit.
- **Écrans** : la page de refus d'une fonction, vue du propriétaire et d'un autre compte (`images-module-1d/images-module-24-C08-fonction-non-prise-proprietaire.html`, `…-C08b-fonction-non-prise-autre-compte.html`) ; les menus de chaque sorte de compte selon les fonctions prises (« Le nouveau PILIQI : la maquette et le cahier », « Menus des images de la maquette ») ; la fenêtre des autorisations, celles d'une fonction qui n'est pas prise grisées, « Hors de votre abonnement ».
- **Ce que le lot écrit** :
  - `tarifs_abonnement`, table du site, datée, en ajout seul (« Outillage », « Référentiels du site ») : chaque ligne porte son objet (forfait, option, fonction ou commission), son prix, ce que le forfait comprend, le plafond, la remise à l'année, la place comprise et ses dates d'effet ; un nouveau prix est une nouvelle ligne, jamais une ligne modifiée ; les premières lignes entrent par une migration de données depuis un fichier daté du dépôt, jamais par un semis (protocole, point 6) ;
  - `fonctions_societe`, table de la société (`BelongsToSociete`) : une période par fonction prise (début, fin, prise pour elle-même ou ajoutée d'elle-même, qui l'ajoute, qui la retire, retrait à venir), une seule ouverte par fonction, figée sauf sa fin et son retrait à venir, jamais supprimée, ce que la base garantit, comme elle refuse une période d'une fonction grisée ; avant la validation, les choix se changent librement et aucune période ne commence ; « Paiement par lien », au forfait, n'a jamais de période ;
  - `reglages_abonnement`, table de la société : le paiement (chaque mois ou à l'année) et les factures en plus ; écrits par L09 aux premières étapes, par L48 sur la page d'une invitation, puis par L83 seul ;
  - l'énumération fermée `FonctionDeLAbonnement` : un code par fonction de « Abonnements, forfait et fonctions » ; ce qui n'y est pas est au forfait et n'a pas de garde ;
  - la lecture `FonctionsPrises` (société, jour), une requête par demande, au calendrier du siège, et la garde commune : sur la route, dans l'action avant toute écriture et dans sa transaction, et au début de chaque tâche en file, qui s'arrête sans rien envoyer ;
  - les liens entre les fonctions : « Charges » s'ajoute d'elle-même avec « TVA en temps réel » ou « Comptabilité », ne se retire pas tant que l'une d'elles est prise et part avec la dernière, sauf prise pour elle-même ; la fonction grisée, avec sa raison, refusée aussi par la base : le lot code celle du territoire, L10 celles du régime de TVA et du régime micro ;
  - les refus, chacun avec son texte : « [Fonction] n'est pas dans votre abonnement. », avec « Ajouter cette fonction » pour le propriétaire dans l'espace de la société, et, dans le panneau d'un établissement, sans bouton ni montant, « Ajoutez-la dans l'espace de la société, page « Abonnement ». » ; pour le cabinet lié et l'expert-comptable déclaré, « [Fonction] n'est pas dans l'abonnement de ce client. » ; un geste refusé n'écrit rien et dit le même message que la page ;
  - les menus et la palette d'un établissement et de l'espace de la société d'après les fonctions prises, comme d'après les activités et les autorisations ; une fonction retirée garde son entrée, en lecture seule, tant qu'elle a quelque chose à lire, chaque lot disant ce que son entrée a à lire ; les autorisations d'une fonction qui n'est pas prise restent enregistrées, sans effet ;
  - le cabinet d'expertise comptable : ni garde, ni menu caché, ni prix, ni fonction comptée ; ce qu'un cabinet n'a jamais lui reste refusé par sa propre règle (« Cabinets d'expertise comptable », « Ce que voit un cabinet »).

| Fonction | Lots qui la codent et y branchent la garde |
| --- | --- |
| « Devis en ligne » | L27, L97 ; L33 pour le contrat de location envoyé par son lien |
| « TVA en temps réel » | L35 ; L36 pour la TVA estimée de la « Trésorerie » ; L60 pour la CA3 que prépare le comptable |
| « Charges » | L34, L100 ; L40 pour l'import en charge |
| « Comptabilité » | L102, L103, L104 ; L105 pour la tenue après le régime micro |
| « Chiffres clés » | L29, L36 |
| « Trésorerie » | L36 ; L103 pour ses semaines à venir et l'import des relevés, permis avec « Trésorerie » ou « Comptabilité » |
| « Votre comptable » | L48 à L52 ; L53 à L77 pour ce que le comptable fait chez son client |
| « Stockage » | L83 |

- **Règles appliquées** : « Abonnements, forfait et fonctions » : §1 à §14, §24, §37, §39 ; « Écrans » (pages de refus) ; « Tables de la base » (tables de l'abonnement) ; et ce que chaque lot respecte (1.3).
- **Calculs** : aucun montant : L83 les calcule. « TVA en temps réel » cochée seule : deux périodes naissent, « TVA en temps réel » prise pour elle-même et « Charges » ajoutée d'elle-même ; « TVA en temps réel » retirée : les deux finissent le même jour ; « Charges » cochée d'abord, puis « TVA en temps réel » ajoutée et retirée : « Charges » reste.
- **Tests** :
  - chaque fonction de `FonctionDeLAbonnement` : prise, tout est permis ; non prise, la route, l'action et la tâche sont refusées, avec le même message ; chaque texte de refus dans l'espace de la société, dans un établissement, au propriétaire, à un autre compte, au cabinet lié et à l'expert-comptable déclaré ;
  - aucune fonction sans garde : la liste de l'énumération se compare aux routes, aux actions et aux tâches gardées ; aucune garde sur ce qui est au forfait, « Paiement par lien » compris ;
  - limites : une fonction ajoutée ou retirée un jour donné, à 00:00 au calendrier du siège, la veille et le jour même, dans un siège outre-mer ; une tâche mise en file avant un retrait, qui s'arrête après ; une entrée de menu gardée en lecture seule après un retrait, puis retirée quand elle n'a plus rien à lire ; une autorisation qui reprend effet à l'ajout de sa fonction ;
  - liens entre les fonctions : les trois cas des « Calculs », et « Charges » refusée au retrait tant que « Comptabilité » est prise ; « TVA en temps réel » grisée quand aucun établissement n'est dans un territoire de la TVA, refusée aussi par la base ; une fonction prise qui cesse de servir, gardée ;
  - base : deux périodes ouvertes de la même fonction refusées ; une période close refusée à tout changement ; une ligne de `tarifs_abonnement` qui a servi refusée à tout changement ; un choix d'avant la validation qui ne commence aucune période ;
  - cabinet : aucune garde ne lui refuse ce qui lui sert, et ce qu'il n'a jamais reste refusé ;
  - isolation : les fonctions de la société A ne se lisent jamais pour la société B ; un établissement de A lit les fonctions de A seule ;
  - concurrence (groupe `concurrence`) : une action et un retrait en même temps : l'action voit la fonction prise ou non prise, jamais une moitié ; deux ajouts de la même fonction en même temps : une seule période ;
  - navigateur : les menus et la palette pour chaque fonction prise et non prise et chaque sorte de compte ; la page de refus et « Ajouter cette fonction ».
- **Vérification de l'isolation** : `tarifs_abonnement`, table du site sans `societe_id` ni `etablissement_id`, reconnue comme telle ; `fonctions_societe` et `reglages_abonnement`, leurs clés, leurs contraintes et leur sécurité au niveau des lignes ; `app:verifier-isolation` mis à jour.
- **Fait** : CI verte.

#### L09 · Inscription et vérification de la société

- **But** : une société naît par un lien, se vérifie par courrier recommandé et devient validée.
- **Dépend de** : L07, L08.
- **Entrée** : les fiches de ses tables (3.2).
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-tenancy.md`, `app-filament.md`, `app-http-console-et-autres.md`, `config-et-outillage.md`, `database.md`, `resources-public-lang.md`, `tests-browser.md`, `tests-feature-1.md`, `tests-feature-2.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 58 fichiers : `CloreInscriptionsSansCode.php`, `ConsulterLesPieces.php`, `EnvoyerUnCourrier.php`, `ExaminerLesPieces.php`, `EffacerPiecesVerification.php` et 53 autres ;
  - reçoit de L01, déjà renommés, 39 fichiers, qu'il garde ensuite tels quels : `CloreLInscription.php`, `CorrigerLeSiren.php`, `ExaminerLeSiren.php`, `ProcedureDeLEditeur.php`, `RevoquerLaSociete.php` et 34 autres ;
  - adapte 12 fichiers : règles nouvelles (8 : `TypeDActivite.php`, `ControleSirene.php`, `AvertissementsDuCodeDActivite.php`, `GardesDesTypesDActivite.php` et 4 autres) ; écrans refaits comme la maquette (3 : `InscriptionSociete.php`, `IdentiteSociete.php`, `VerificationSociete.php`) ; tables changées comme `cahier/2` (1 : `2026_10_02_100013_create_codes_confirmation_table.php`) ; montants en centimes (1 : `ModifierIdentiteSocieteAction.php`) ;
  - tests : 22 fichiers de tests existants (19 gardés avec toutes leurs assertions, 3 adaptés comme le dit leur ligne, jamais affaiblis), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** :
  - 104 « Vérification de la société » (`{"v":"s","t":"verif"}`), vu par `nlebrun`, `shaddad`, `lfontaine`, `jmasson`, `cferrand`, `lferrand` ;
  - 100 « Identité et paramètres fiscaux » (`{"v":"soc","t":"id"}`), vu par `jmorel`, `srenaud`, `drak`, `nlebrun`, `shaddad`, `lfontaine`, `jmasson`, `cferrand` (partie identité ; la partie fiscale en L10) ;
  - le lien d'inscription, le choix du type d'activité, le code du courrier, la page d'une société suspendue ou close.
- **Ce que le lot écrit** :
  - l'inscription par un lien envoyé à l'adresse du futur propriétaire, avec le SIREN et le type d'activité choisi dans un menu sans valeur par défaut, confirmé sur la page du lien ;
  - la lecture du répertoire Sirene et du registre national des entreprises derrière les interfaces `RepertoireSirene` et `RegistreNationalDesEntreprises`, avec leurs fausses implémentations ;
  - le courrier recommandé avec son code, derrière l'interface `EnvoiRecommande` (La Poste) ;
  - la validation, la clôture d'une inscription, le refus d'un SIREN déjà pris qui ne dit rien d'autre ;
  - la garde en base : aucune opération commerciale réelle avant la validation, ni dans une société membre d'un assujetti unique ;
  - la société naît avec au moins un établissement : sur la page du lien, une fois le SIREN contrôlé, la liste des établissements actifs du SIREN au répertoire (nom, adresse, code d'activité), dont le propriétaire coche au moins un, le siège coché d'avance quand il est seul ; pour chacun, un code et les activités proposées d'après son code d'activité, que le propriétaire confirme ; la saisie du NIC reste possible (TA, partie 4) ;
  - l'entreprise individuelle en diffusion partielle : NIC saisi à la main, adresse tapée, courrier recommandé toujours envoyé à l'adresse lue au registre national des entreprises (TA, partie 4) ;
  - les refus à l'inscription, chacun avec sa raison : personne morale de droit public administratif (catégorie juridique de niveau I « 7 »), assujetti unique (catégorie « 2800 ») ; le niveau « 4 » est accepté (TA, D13) ;
  - la table versionnée des codes d'activité des deux nomenclatures, NAF rév. 2 et NAF 2025 ; le code se garde tel que le répertoire le donne, avec sa nomenclature (TA, D14).
- **Règles appliquées** : « Société et établissements », « Vérification de la société » et toutes ses sous-puces, « Type d'activité », « Société et établissements », « Une société membre d'un assujetti unique » ; « Comptes et équipe », « Inscription d'une société » ; « Isolation des sociétés et des établissements, lectures permises hors portée », « Avant qu'aucune société ne soit ouverte ».
- **Tests** :
  - SIREN valide (clé de Luhn), invalide, inactif au répertoire, déjà pris (refus qui ne dit rien d'autre) ;
  - catégorie juridique de niveau I « 7 » refusée, de niveau « 4 » acceptée, « 2800 » refusée ; aucun établissement coché refusé ; siège seul coché d'avance ; un code d'activité de chaque nomenclature lu et gardé avec elle (TA, partie 4, D13, D14) ; métier de la santé (INS94 à INS96) : chaque code de la liste refusé dans les deux nomenclatures, pour l'entreprise comme pour un établissement coché, sans qu'aucune société, aucun compte ni aucun établissement ne naisse ; les codes voisins permis (vétérinaire, coiffeur, soins de beauté, salle de sport) ;
  - code du courrier juste, faux, expiré ; nombre d'essais à la limite et au-delà ;
  - aucune facture ni aucun ticket avant la validation (vérifié dès L21) ;
  - deux inscriptions du même SIREN en même temps : une seule société (groupe `concurrence`) ;
  - isolation : aucune page publique ne révèle qu'un SIREN existe ;
  - navigateur : chaque geste de 104 et de 100 (partie identité), et des pages publiques.
- **Marques** :
  - Types de société : « Entreprise » et « Cabinet d'expertise comptable », dans un menu sans valeur par défaut, définitif, la base refusant tout changement.
  - Écrans « inscription (SIREN, type à deux choix, adresse, mot de passe), page du lien (type confirmé, établissements du répertoire à cocher, code et activités de chacun), code du courrier, société suspendue ou close (S139 ; TA, partie 7.1) » : dessinés et acceptés (décision de l'éditeur) : `images-module-2/` (A2, A1, A3, A4, L3, L1, L2, K1, K2, K3, K4, K5, K6, V2, S1, S2, X1) ; `images-module-2b/` (A3) ; la page X1 « Inscription close » est `images-module-1d/images-module-2-X1-inscription-close.html`.
- **Premières étapes** : le choix des fonctions, du paiement et des factures en plus (N24.11 « Vos fonctions et vos options ») s'écrit par L90 dans `fonctions_societe` et `reglages_abonnement`, sans période commencée avant la validation ; une société invitée par son cabinet le fait sur la page de son invitation (N13.5, L48), et ses premières étapes ne l'ont pas (« Abonnements, forfait et fonctions », « Le propriétaire choisit aux premières étapes »).
- **Fait** : CI verte.

#### L10 · Paramètres fiscaux et régime de TVA

- **But** : les réglages communs de la société, dont le régime de TVA, obligatoire avant toute opération commerciale.
- **Dépend de** : L09.
- **Entrée** : les fiches de ses tables (3.2).
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-tenancy.md`, `app-filament.md`, `tests-browser.md`, `tests-feature-2.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 1 fichier : `CadenceDeLaTva.php` ;
  - reçoit de L01, déjà renommés, 2 fichiers, qu'il garde ensuite tels quels : `ExercicesDeLaSociete.php`, `GardesDuRegimeDeTva.php` ;
  - adapte 3 fichiers : règles nouvelles (2 : `ModifierParametresFiscauxSocieteAction.php`, `RegimeTva.php`) ; écrans refaits comme la maquette (1 : `ParametresFiscauxSociete.php`) ;
  - tests : 5 fichiers de tests existants (5 gardés avec toutes leurs assertions), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute la table nouvelle `regimes_tva_societe`, les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** :
  - 106 « Paramètres fiscaux de la société » (`{"v":"s","t":"fisc"}`), vu par `nlebrun`, `shaddad`, `lfontaine`, `jmasson`, `cferrand` ;
  - la partie fiscale de 100 « Identité et paramètres fiscaux » ;
  - N3.12, fenêtre « Régime d'imposition des bénéfices » (`images-module-03/`), et les paramètres fiscaux d'une entreprise individuelle au régime micro (`images-module-1d/images-module-03-E3.1-parametres-fiscaux-micro-entrepreneur.html`), dessinés (S067).
- **Ce que le lot écrit** : régime, parmi les cinq de TA, D3 (réel normal mensuel, réel normal trimestriel, franchise en base, régime simplifié agricole, « Aucune TVA à déclarer : toutes nos opérations sont exonérées »), cadence, option pour les débits, exercice et sa date de clôture, assujetti unique ; chaque choix avec sa date d'effet, en ajout seul (S101) ; aucune TVA affichée en franchise en base ni avant le choix du régime ; les raisons qui grisent une fonction d'après un régime (« Comptabilité » au régime micro, « TVA en temps réel » en franchise en base, au remboursement forfaitaire agricole ou en activité exonérée), refusées aussi par la base (« Abonnements, forfait et fonctions », « Ce qui ne sert pas à une société »).
- **Règles appliquées** : « Société et établissements », « Régime de TVA obligatoire », « Au trimestriel, quand le chiffre d'affaires HT », « Identité et réglages communs » ; « Isolation des sociétés et des établissements, lectures permises hors portée », « L'identité légale et les réglages fiscaux communs n'existent qu'une fois » ; S15 (pas de régime simplifié ni de CA12 à partir de 2027) ; S16 (rythme choisi, passage d'office au mensuel signalé).
- **Tests** :
  - aucune opération commerciale tant que le régime n'est pas choisi (vérifié dès L21) ;
  - un régime daté se lit pour chaque période ; un changement ne réécrit jamais la période passée ;
  - franchise en base : aucune ligne de TVA, pas même zéro, sur aucun écran (vérifié aussi dans les lots des ventes) ;
  - la case « Paramètres de la société » ouvre 100 et 106 (S133) ; sans elle, « Cette page n'est pas ouverte à votre compte. » ;
  - fonctions grisées par un régime : chaque raison, avec son texte, refusée aussi par la base ; la fonction permise dès qu'un autre régime est enregistré, même à venir ; une fonction déjà prise, gardée ;
  - isolation : les réglages d'une société ne se lisent jamais d'une autre ;
  - navigateur : chaque geste de 106 et de 100 (partie fiscale).
- **Types d'activité (TA)** : les motifs d'exonération que la société déclare, pris dans le référentiel des motifs, chacun avec son article du CIBS (TA, D7) ; une société qui n'en déclare aucun ne voit jamais la case « exonérée » ; la société mixte et son prorata de déduction, calculé en L35 (TA, D3). Tests : chaque régime choisi, avec sa date d'effet ; « Aucune TVA à déclarer » : aucune ligne de TVA, chaque ligne avec son motif (vérifié en L21) ; un motif non déclaré n'est jamais proposé.
- **Marques** : Écrans « cinq régimes, motifs d'exonération et prorata dans 100 et 106 (TA, partie 7.1) » : dessinés et acceptés (décision de l'éditeur) : `images-module-03/` (F3.1, N3.1, E3.1, N3.4) ; `images-module-10/` (N10.3). 
- **Fait** : CI verte.

#### L11 · Établissements

- **But** : créer, ouvrir, fermer, rouvrir, céder un établissement, et sa page « La société ».
- **Dépend de** : L10.
- **Entrée** : les fiches de ses tables (3.2).
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-tenancy.md`, `app-filament.md`, `app-http-console-et-autres.md`, `database.md`, `resources-public-lang.md`, `tests-browser.md`, `tests-feature-1.md`, `tests-feature-2.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 1 fichier : `NicValide.php` ;
  - reçoit de L01, déjà renommés, 33 fichiers, qu'il garde ensuite tels quels : `AnnulerLaCession.php`, `CorrigerLeTerritoire.php`, `LibererLeSiret.php`, `LibererUnSiretSaisiParErreur.php`, `AnnulerCessionAction.php` et 28 autres ;
  - adapte 11 fichiers : règles nouvelles (5 : `CreerEtablissementAction.php`, `ModifierEtablissementAction.php`, `LaSociete.php`, `formulaire-de-parametres.blade.php` et 1 autre) ; écrans refaits comme la maquette (5 : `CoordonneesMagasin.php`, `MagasinResource.php`, `CreerMagasin.php`, `ListMagasins.php` et 1 autre) ; tables changées comme `cahier/2` (1 : `2026_10_02_100003_create_sirets_magasins_table.php`) ;
  - tests : 14 fichiers de tests existants (14 gardés avec toutes leurs assertions), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** :
  - 105 « Établissements » (`{"v":"soc","t":"etabs"}`), vu par `nlebrun`, `shaddad`, `lfontaine`, `jmasson`, `cferrand`, `lferrand` ;
  - 022 et 060 « Coordonnées » (`{"v":"m","g":"MTR","t":"coord"}`, `{"v":"m","g":"LYO","t":"coord"}`), vus par `hperrin` et `mjoseph` ;
  - 003, 029 et 042 « La société » (`{"v":"m","t":"societe"}`), vus par `hperrin`, `tgirard`, `mjoseph` ;
  - les fenêtres « Indiquer comme établissement principal » et « Changer de SIRET » de 105 (`images-module-1b/` N1.1-etablissements-indiquer-comme-principal, N1.2-etablissements-changer-de-siret).
- **Règles appliquées** : « Société et établissements », « Société ou établissement suspendu, fermé, résilié ou révoqué » et ses sous-puces, « Établissements », « Un changement de SIRET », « Une activité reprise par une autre société », « Contrôle de chaque établissement », « Territoires » ; S135 (le type d'activité affiché est l'un des types fermés).
- **Tests** :
  - SIRET contrôlé au répertoire ; SIRET d'une autre société refusé sans rien dire d'elle ;
  - fermeture puis réouverture ; cession par le propriétaire seul, une fois la société validée (avant, « Céder » ne se montre pas et la demande est refusée en disant de fermer pour cessation), d'un établissement ouvert ou déjà fermé, jamais deux fois ; un établissement cédé ne montre plus ni « Fermer » ni « Rouvrir » ; un établissement fermé est en lecture seule ;
  - le territoire choisi fixe le calendrier de l'établissement ;
  - « Établissements » : la carte d'un établissement fermé dit « Fermé le JJ/MM/AAAA », la fin de la dernière de ses périodes d'activité au calendrier de son territoire (une fin à 23 h 30 UTC un 31 décembre : le 31/12 en Martinique, le 01/01 à Paris ; la seconde fin d'un établissement rouvert puis refermé), « Fermé » seul sans période d'activité ; un administrateur d'une sélection ne lit que les jours de sa portée ; aucune colonne nouvelle ;
  - création : tout contrôle de PILIQI (code déjà pris dans la société, tous statuts, comparé en majuscules ; forme de l'e-mail et de l'adresse tapée ; champs non déclarés) passe avant la lecture du répertoire Sirene, qui n'est jamais lu pour une demande refusée par PILIQI ;
  - fermeture et réouverture : tout champ non déclaré est refusé avant toute lecture et toute écriture ;
  - répertoire Sirene muet à la création ou à la réouverture : refus « Le répertoire Sirene ne répond pas pour le moment. Rien n'a été modifié ; réessayez dans quelques minutes. », rien d'écrit ;
  - diffusion partielle : une unité de catégorie juridique 1000 ou 2xxx ne diffuse ni son enseigne ni son nom commercial ; la voie et le code postal sont obligatoires, tapés à la création et gardés sur la fiche (`etablissements_adresse_en_diffusion_partielle`) ;
  - isolation : un administrateur d'une sélection ne voit que ses établissements ; un responsable ne voit pas les autres ; la page « La société » d'un établissement ne nomme aucun autre établissement ;
  - concurrence : fermeture et vente en même temps (vérifié dès L21) ;
  - établissement principal : un seul à la fois par société, garanti par la base ; changé par le propriétaire ou l'administrateur autorisé, après la confirmation, chaque changement au journal d'audit de la société avec l'ancien et le nouveau ; l'écran dit « établissement principal », jamais « siège » ; l'indication ne change ni le siège lu au répertoire Sirene, ni le territoire du siège, ni l'établissement compris du forfait ; un établissement cédé n'est jamais proposé ; tout autre compte refusé sans rien écrire (« Société et établissements », QW15-1, décision de Claude, option recommandée) ;
  - changement de SIRET : le nouveau SIRET se choisit parmi ceux que le répertoire Sirene donne pour la société, jamais un SIRET d'un autre territoire ; le même établissement garde son historique ; l'ancien SIRET reste réservé ; l'adresse de réception des factures électroniques passe au nouveau SIRET le même jour ; refusé pour un établissement cédé et à tout compte que la règle n'autorise pas, sans rien écrire (« Société et établissements », « Un changement de SIRET » ; « Inscription et vérification de la société » ; « Facture électronique (SUPER PDP) ») ;
  - navigateur : chaque geste de 105, 022, 060, 003, 029, 042, et des fenêtres N1.1 et N1.2.
- **Types d'activité (TA)** : les six activités de chaque établissement, « Revente d'articles », « Objets d'occasion », « Restauration », « Hébergement », « Chantiers », « Location », proposées d'après son code d'activité ; cochées à sa création, puis par le propriétaire ou un administrateur autorisé à créer les établissements ; chaque changement au journal des événements de l'établissement et au journal d'audit ; un établissement dont le code d'activité est un métier de la santé ne se crée pas (INS94, INS96), testé comme à l'inscription ; une case ne se décoche plus dès qu'un document de l'établissement en dépend ; « Objets d'occasion » exige « Revente d'articles » (contrainte en base) ; les dix territoires de la règle acceptés (`Territoire`, L02 ; « Société et établissements », « Territoires ») : le territoire d'un établissement est celui que lit le répertoire Sirene à sa commune, montré en lecture seule à la création, et aucune collectivité d'outre-mer que la règle accepte n'est refusée ; la Guyane et Mayotte sans TVA, la page de création disant que PILIQI ne calcule pas l'octroi de mer ; Saint-Martin (avec sa TGCA, « Territoires et ventes hors de France »), Saint-Barthélemy et Saint-Pierre-et-Miquelon (avec leur taxe de séjour de 5 %) entrent aussi, sans TVA ni déclaration de TVA, et un établissement d'un territoire hors de la TVA ne demande aucun régime de TVA à la société ; seule une autre collectivité d'outre-mer ou un pays étranger est refusé ; `Territoire::estPrisEnCharge()` disparaît avec ses renvois (`CreerEtablissementAction`, `ControleSirene`, `ReverificationSirene`, `TerritoireTva`) ; les limites connues de TA, partie 3.4, dites à la création (TA, parties 3.2, 3.4 et 7.3, D11). La règle « Une société sans établissement ne vend rien » devient sans objet (TA, partie 4). Tests : chaque case cochée puis décochée ; décochage refusé quand un document en dépend ; « Objets d'occasion » sans « Revente d'articles » refusé par la base ; un établissement de Cayenne, de Marigot (Saint-Martin), de Gustavia (Saint-Barthélemy) et de Saint-Pierre (Saint-Pierre-et-Miquelon) accepté, chacun avec son fuseau (L02) et sans régime de TVA exigé ; un établissement d'une commune du Pacifique ou d'un pays étranger refusé avec son message.
- **Marques** : Écrans « activités de chaque établissement dans 105, proposées d'après le code d'activité, et choix du territoire parmi les dix de la règle » : la création et la fiche d'un établissement les montrent (`en-cours/images-remises-p1-p2/A-creation*`, `A-modification*`).
- **Étude de la partie 1 (D1.1, R460 ; E1.3)** : « Exploitation du fonds » (« En propre », « Location-gérance », « Gérance-mandat ») dans la carte « Établissement » de la fiche, sous l'e-mail, réglée par le propriétaire ou un administrateur autorisé à gérer les établissements, pour ceux de sa portée, en lecture seule pour tout autre compte ; chaque changement au journal d'audit (« Documents de vente », « Identité imprimée »). Tests : un responsable, un administrateur sans l'autorisation ou hors de sa portée refusés sans rien écrire ; un établissement fermé refusé ; navigateur : le choix et son aide.
- **Fait** : CI verte.

#### L12 · Équipe de la société

- **But** : la page Comptes unique, l'équipe de chaque établissement, la transmission de la propriété.
- **Dépend de** : L11.
- **Entrée** : les fiches de ses tables (3.2).
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-tenancy.md`, `app-filament.md`, `app-http-console-et-autres.md`, `database.md`, `resources-public-lang.md`, `tests-feature-1.md`, `tests-feature-2.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 10 fichiers : `AfficherLIdentifiantAction.php`, `AnnulerLaTransmissionDeLaProprieteAction.php`, `DemanderLaTransmissionDeLaProprieteAction.php`, `ModeDAccesRedonne.php`, `TransmissionDeLaProprieteMail.php` et 5 autres ;
  - reçoit de L01, déjà renommés, 19 fichiers, qu'il garde ensuite tels quels : `AccepterLaTransmissionDeLaProprieteAction.php`, `AnnulerUneNominationAction.php`, `ChangerLeRoleDeSocieteAction.php`, `ChangerStatutCompteAction.php`, `CreerAdministrateurAction.php` et 14 autres ;
  - adapte 9 fichiers : règles nouvelles (2 : `saisie-protegee.blade.php`, `accepter-la-transmission.blade.php`) ; écrans refaits comme la maquette (7 : `EquipeDuMagasinResource.php`, `EditMembreDuMagasin.php`, `ListEquipeDuMagasin.php`, `AccepterLaTransmission.php` et 3 autres) ;
  - tests : 12 fichiers de tests existants (10 gardés avec toutes leurs assertions, 2 adaptés comme le dit leur ligne, jamais affaiblis), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** :
  - 101 « Comptes » (`{"v":"soc","t":"roles"}`), vu par `jmorel`, `srenaud`, `drak`, `nlebrun`, `shaddad`, `lfontaine`, `jmasson`, `cferrand`, `lferrand` ; une seule page Comptes, comme l'image E21.2 (`en-cours/images-module-21/E21.2-101-comptes-colonne-paie-*`) ; les cases de chaque compte se lisent dans sa fenêtre (C1.4 et F1.5 de `etudes/partie-01.md`) ;
  - 023 et 061 « Équipe de l'établissement » (`{"v":"m","t":"equipe"}`), vus par `hperrin` et `mjoseph` ;
  - l'acceptation de la transmission de la propriété ;
  - la fenêtre « Redonner l'accès » de 023 et 061 (`images-module-1b/` N1.3-equipe-redonner-l-acces) ; le refus de « Annuler la nomination » ou « Garder » envoyés depuis une carte périmée de l'« À faire » de la société (`images-module-1d/` images-module-09-E9.8-a-faire-nomination-deja-decidee).
- **Règles appliquées** : « Comptes et équipe », « Une personne qui rejoint une autre société », « Administrateurs », « Responsables », « Vendeurs et observateurs », « Changement de rôle », « Suspension et retrait », « Premier mot de passe », « Une demande de création répétée », « Accès perdu », « Les comptes d'un établissement cédé », « Gestes réservés au propriétaire », « Transmission de la propriété » ; S134 (l'observateur reste un rôle) ; S136 (le message à la création dépend du rôle).
- **Tests** :
  - qui crée qui : le propriétaire crée les administrateurs ; le propriétaire ou un responsable crée les vendeurs et les observateurs de son établissement ; chaque autre essai refusé ;
  - un changement de rôle garde le compte, son identifiant et son historique ;
  - une demande de création répétée après une réponse perdue ne crée qu'un compte (groupe `concurrence`) ;
  - transmission de la propriété : demande, acceptation, refus, expiration ; le bouton seulement pour un administrateur actif ; la demande refusée, chaque condition une à une, à un autre compte que le propriétaire, quand l'inscription est close, vers un compte qui n'est pas un autre administrateur de la société, vers un administrateur suspendu ou retiré, sans le mot de passe du propriétaire, tant que le mot de passe de l'administrateur est son identifiant, sans adresse e-mail, et quand cette adresse est l'adresse de connexion d'un propriétaire, de cette société ou d'une autre (aux majuscules et aux blancs près, sans rien dire de l'autre société) ; permise quand tout est rempli ;
  - isolation : un responsable n'atteint aucun compte d'un autre établissement ; aucun compte d'une autre société ne se lit par une adresse forgée ;
  - « Comptes » : la case « Mot de passe encore l'identifiant » ne se montre qu'au propriétaire ; un administrateur ne la voit pas, et aucune ligne ne lui est écartée par elle ;
  - « Redonner l'accès » : la personne présente tape elle-même son nouveau mot de passe, qui suit la règle des mots de passe choisis ; absente, son mot de passe redevient son identifiant, pour une seule connexion depuis un poste reconnu de son établissement, et la liste de l'équipe le dit ; le geste au propriétaire pour tout compte, au responsable pour un vendeur ou un observateur de son établissement, à l'administrateur autorisé dans sa portée ; tout autre compte refusé sans rien écrire (« Connexion et sécurité des comptes » ; « Comptes et équipe ») ;
  - nomination déjà décidée ou refaite depuis : « Annuler la nomination » ou « Garder », envoyés depuis une carte qui a lu une autre nomination, sont refusés sans rien écrire, avec une alerte claire en français, et la carte quitte l'« À faire » (« Comptes et équipe » ; « Écrans ») ;
  - navigateur : chaque geste de 101, 023, 061, de la fenêtre N1.3 et du refus d'une nomination déjà décidée.
- **Propriétaire qui vend** : le propriétaire vend, facture et encaisse d'office dans chaque établissement de sa société, sans autorisation ni case à cocher, avec sa caisse personnelle ; dans un cabinet, il facture, sans caisse personnelle ; la liste d'étapes du propriétaire garde « saisir le code du courrier » et « ajouter l'équipe ». La transmission de la propriété attend que toutes ses caisses personnelles soient fermées ; quand elle passe, le nouveau propriétaire vend d'office et garde la caisse qu'il avait ouverte, et l'ancien, devenu administrateur, ne vend plus sans les autorisations cochées (« Comptes et équipe », « Propriétaire », « Transmission de la propriété »). Tests : le propriétaire vend dans chaque établissement sans rien cocher ; transmission refusée tant qu'une de ses caisses est ouverte ; une vente du compte du propriétaire et la transmission en même temps (groupe `concurrence`).
- **Marques** :
  - Écrans dessinés : acceptation de la transmission de la propriété (S139), T1 à T9 (`en-cours/images-module-2/T1-transmission-proposition*` à `T9-transmission-en-attente*`).
- **Étude de la partie 1 (Q1.1 a, R462)** : tests : le retrait d'un compte efface, dans la même transaction que le statut, son empreinte, sa double authentification et ses codes de secours, ses appareils de confiance et ses sessions, et garde son adresse de contact, son nom et son historique ; la réintégration repart du premier mot de passe de la création du rôle (l'identifiant, pour une seule connexion, d'un poste reconnu, pour un administrateur, un responsable, un vendeur ou un observateur) ; l'ancien mot de passe ne connecte plus ; isolation : le retrait n'efface rien d'un autre compte ni d'une autre société ; navigateur : retirer puis réintégrer.
- **Fait** : CI verte.

#### L91 · Tables de totaux et vérification de chaque nuit

- **But** : installer ce que toute table de totaux partage : sa forme, son écriture dans la transaction du geste, sa lecture par période, et la vérification d'intégrité de chaque nuit qui compare chaque total à ses documents et prévient l'éditeur d'un écart. Chaque table naît ensuite dans le lot de son premier écrivain, comme le dit la feuille de route (étape 6) : `totaux_achats_jour` et `totaux_stock_jour` (L17) ; `totaux_ventes_jour`, `totaux_ventes_taux_jour`, `totaux_produits_jour`, `totaux_clients_jour` et le compte des factures par jour (L21) ; `totaux_encaissements_jour`, `totaux_a_encaisser` et `totaux_avoirs_ouverts` (L22, L23) ; `totaux_a_payer` (L17) ; `totaux_ajustements_stock_jour` (L78) ; `totaux_depots_jour` (L44) ; `soldes_comptes_jour` et `lignes_a_lettrer` (L102) ; celles du cabinet (L48, L53) ; chacune s'inscrit au registre de ce lot.
- **Dépend de** : L02 (jour du calendrier de l'établissement), L03 (isolation), L05 (journal d'audit), L08 (alertes).
- **Entrée** : « Vitesse et tables de totaux » ; feuille de route, étape 6 (tables et lots).
- **Code existant** : aucune ligne de `cahier/8-reprise-du-code-existant/` ne cite ce lot ; les graphiques existants, qui lisent les documents, se refont en L29 et L36 sur ces tables.
- **Écrans** : aucun ; l'écart d'une nuit s'écrit dans les journaux du système que lit l'espace de l'éditeur (L84).
- **Ce que le lot écrit** :
  - `journaux_systeme`, table des erreurs, des alertes et des comptes rendus des tâches de l'éditeur, et la fonction de la base qui y écrit une alerte, unique par nature et par référence, que chaque lot suivant appelle ;
  - le contrat `TableDeTotaux` (table d'établissement, `BelongsToEtablissement`, clés composées, une ligne par jour et par clé de ce que la table sépare ; ou table de la société pour les exceptions que nomme la règle) et son écriture par la base dans la transaction du geste (`INSERT … ON CONFLICT … DO UPDATE` qui ajoute), depuis les montants enregistrés, en centimes, sans jamais recalculer une TVA ; aucune ligne écrite par un écran ;
  - la lecture d'une période qui additionne les jours (semaine, mois, année, exercice) ; une période déclarée reprend sa CA3 ;
  - le registre `RegistreDesTotaux`, où chaque table dit ses documents sources et la requête qui la recompte ;
  - la commande `app:verifier-totaux`, planifiée chaque nuit hors de 2 h à 3 h, heure de Paris, qui travaille un établissement à la fois, filtrée par établissement (et par société pour les tables de la société), recompte chaque total des jours changés depuis la nuit d'avant et le compare ; un écart s'écrit au journal du système et prévient l'éditeur, sans jamais corriger le total en silence ;
  - `app:verifier-isolation` reconnaît chaque table du registre.
- **Règles appliquées** : `CLAUDE.md` : « Vitesse » (§31) ; « Développement » : « Vitesse » (§12), « Vitesse » (§13) ; « Vitesse et tables de totaux » : « Vitesse » (§1), « Graphiques » (§4), « Chaque table de totaux est une table d'établissement » (§6), « La vérification d'intégrité de chaque nuit compare chaque total … » (§7), « Le plan de chaque module dit les index de … » (§8) ; en renvoi, codées d'abord par un autre lot : `.claude/feuille-de-route.md` §8 ; et ce qui vaut dans chaque lot (1.3).
- **Tests** :
  - une table d'essai du dossier des tests, inscrite au registre : l'écriture dans la transaction du geste, l'annulation de la transaction qui n'écrit rien, deux gestes du même jour qui s'additionnent ;
  - la vérification : aucun écart, puis un total changé à la main (hors de PILIQI) trouvé et signalé, l'établissement voisin non signalé ;
  - limites : un geste à 23:59 et à 00:00 au calendrier de l'établissement (deux jours) ; un établissement des Antilles le soir, compté à son jour ;
  - isolation : la vérification d'un établissement ne lit aucune ligne d'un autre, ni d'une autre société ;
  - concurrence (groupe `concurrence`) : deux gestes du même jour et de la même clé en même temps : le total est la somme des deux.
- **Vérification de l'isolation** : le contrat des tables de totaux, leurs clés composées ; la commande de chaque nuit, filtrée par établissement et par société ; `app:verifier-isolation` mis à jour.
- **Fait** : CI verte.

#### L92 · Compteurs des listes

- **But** : les compteurs de chaque liste : les tuiles au-dessus d'une liste, qui suivent sa période et jamais sa recherche ni ses filtres ; l'onglet actif, le pied (« de 1 à 25 sur N ») et le total de la liste, qui comptent toutes ses lignes filtrées de la période, comptés par la base sur ses index (« Écrans », « Compteurs d'une liste »).
- **Dépend de** : L06 (listes de la coquille), L91.
- **Entrée** : la décision de Claude, option recommandée (« Écrans ») ; S92 (« Des compteurs dans les listes », partie 5), qui marquait L13 et vient ici.
- **Code existant** : aucune ligne de `cahier/8-reprise-du-code-existant/` ne cite ce lot.
- **Écrans** : les tuiles et le pied des listes de la maquette (listes de l'établissement, de l'espace de la société et du cabinet) ; il les code sur les listes qui existent à cette étape (comptes, établissements, journal d'audit 102) ; chaque lot suivant met le même composant à chacune de ses listes, ce qui vaut dans chaque lot.
- **Ce que le lot écrit** :
  - le composant de liste qui porte les tuiles, l'onglet actif, le pied et le total ; une tuile n'est marquée choisie que si rien d'autre ne filtre la liste ;
  - le compte par la base, une requête par compteur sur les index de la liste, jamais en chargeant ses lignes ; le changement de page, de tri, de filtre ou de recherche, qui redemande la page au serveur sans rien enregistrer ;
  - la règle de revue de chaque lot suivant : « chaque liste a ses compteurs, ses index et leur test ».
- **Règles appliquées** : « Écrans » : « Compteurs d'une liste » (§50) ; en renvoi, codées d'abord par un autre lot : `.claude/feuille-de-route.md` §8 ; et ce qui vaut dans chaque lot (1.3).
- **Tests** : la tuile ne change pas quand on cherche ou filtre ; l'onglet et le pied changent ; une période vide (zéro partout) ; 25, 26 et 50 lignes (une, deux pages ; 50 au plus par page) ; une ligne d'un autre établissement ou d'une autre société jamais comptée ; navigateur : chaque geste des listes de L04, L11 et L12 et du journal d'audit, aucun appel au serveur pour un geste qui ne change que l'affichage.
- **Vérification de l'isolation** : les requêtes des compteurs passent par les scopes de la liste ; aucune ne les contourne.
- **Fait** : CI verte.

### 3.4 Catalogue, achats et stock

#### L13 · Clients

- **But** : la fiche client de chaque établissement, le client comptoir et la recherche.
- **Dépend de** : L12.
- **Entrée** : les fiches de ses tables (3.2).
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-autres.md`, `app-domain-facturation.md`, `app-domain-tenancy.md`, `app-filament.md`, `app-http-console-et-autres.md`, `database.md`, `resources-public-lang.md`, `tests-feature-1.md`, `tests-unit-et-appuis.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 3 fichiers : `TypeClient.php`, `NomDuPays.php`, `ResultatVies.php` ;
  - reçoit de L01, déjà renommés, 22 fichiers, qu'il garde ensuite tels quels : `ArchiverUneFicheAction.php`, `CreerUneFicheAction.php`, `ModifierUneFicheAction.php`, `VerifierNumeroTvaAction.php`, `Proposable.php` et 17 autres ;
  - adapte 7 fichiers : règles nouvelles (1 : `FauxVies.php`) ; écrans refaits comme la maquette (5 : `ClientResource.php`, `CreateClient.php`, `EditClient.php`, `ListClients.php` et 1 autre) ; fabriques qui passent par les actions (1 : `ClientFactory.php`) ;
  - tests : 7 fichiers de tests existants (7 gardés avec toutes leurs assertions), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** :
  - 005, 031 et 044 « Clients » (`{"v":"m","t":"clients"}`), vus par `hperrin`, `tgirard`, `mjoseph` ;
  - 074 « Créer Client » (`{"v":"m","g":"MTR","t":"clients","x":"new"}`), vu par `hperrin` ;
  - la fenêtre de création d'un client depuis une vente (ouverte dans L21, L24, L25).
- **Tables** : clients (portée établissement), avec le client comptoir créé avec l'établissement.
- **Modèles, policies, autorisations** : `Client` (`BelongsToEtablissement`) ; autorisations « Clients : voir », « Clients : créer », « Clients : modifier », « Clients : archiver » ; policy qui compare l'établissement, puis la case.
- **Règles appliquées** : « Clients, produits, fournisseurs », « Le mode de paiement préféré », « Une fiche ne se supprime pas », « Le client comptoir » et ses sous-puces, « Les recherches ignorent la casse et les accents », « Toute l'équipe qui en a le droit crée un client depuis la vente » ; « Écrans » ; S159.
- **Calculs** : clé de contrôle du SIREN (Luhn) ; recherche sans casse ni accents : la colonne et le terme passent par la fonction SQL existante `sans_casse_ni_accents` (migration `2026_10_02_100001_create_fonction_sans_casse_ni_accents.php`, `RechercheSansAccents` et son test, gardés en L06 : `cahier/8-reprise-du-code-existant/`, `cahier/2-base-de-donnees/0-fonctions-de-la-base.md`).
- **Tests** :
  - professionnel en France : SIREN de 9 chiffres ou SIRET de 14 chiffres, clé juste et fausse ; à l'étranger : n° de TVA ou autre identifiant ;
  - archiver, restaurer ; une fiche archivée reste lisible sur ses documents et n'est plus proposée ;
  - client comptoir : absent de la liste et des sélecteurs, ni consultable ni modifiable, même par une adresse forgée ;
  - recherche : « creme » trouve « Crème », « CRÈME » trouve « crème » ;
  - deux créations répétées après une réponse perdue : une seule fiche ;
  - isolation : un client de l'établissement A n'existe pas pour l'établissement B de la même société ni pour une autre société (« Page introuvable. ») ;
  - navigateur : chaque geste de 005, 031, 044 et 074 ; filtres rapides sur la liste déjà chargée (zéro requête, S92) ; recherche et pagination servies par le serveur, sans rien retenir (S57).
- **Partage avec les autres lots** : les compteurs des listes (S92) sont dans L92, qui porte leur marque.
- **Fait** : CI verte.

#### L14 · Fournisseurs de la société

- **But** : les fiches des fournisseurs, propres à la société, proposées dans chacun de ses établissements.
- **Dépend de** : L12.
- **Entrée** : les fiches de ses tables (3.2).
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-autres.md`, `app-filament.md`, `app-http-console-et-autres.md`, `database.md`, `tests-browser.md`, `tests-feature-1.md`, `tests-feature-2.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - reçoit de L01, déjà renommés, 4 fichiers, qu'il garde ensuite tels quels : `GererLesFournisseursDeLaSocieteAction.php`, `Fournisseur.php`, `SiretDeFournisseurDejaPris.php`, `FournisseurPolicy.php` ;
  - adapte 11 fichiers : écrans refaits comme la maquette (9 : `FournisseurResource.php`, `CreateFournisseur.php`, `EditFournisseur.php`, `ListFournisseurs.php` et 5 autres) ; tables changées comme `cahier/2` (1 : `2026_10_02_200002_create_fournisseurs_table.php`) ; fabriques qui passent par les actions (1 : `FournisseurFactory.php`) ;
  - tests : 11 fichiers de tests existants (11 gardés avec toutes leurs assertions), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** :
  - 017 et 056 « Fournisseurs » (`{"v":"m","t":"fournisseurs"}`), vus par `hperrin` et `mjoseph` ;
  - 072 « Nouveau fournisseur » (`{"v":"m","g":"MTR","t":"fournisseurs","x":"new"}`), vu par `hperrin` ;
  - la page « Fournisseurs » de l'espace de la société, avec sa case « Gérer les fournisseurs de la société ».
- **Tables** : fournisseurs (portée société, S123) ; toute référence vers eux par (`societe_id`, `fournisseur_id`).
- **Modèles, policies, autorisations** : `Fournisseur` (`BelongsToSociete`) ; autorisations d'établissement « Fournisseurs : voir », « Fournisseurs : gérer » ; autorisation de société « Gérer les fournisseurs de la société » ; cocher le droit de modifier coche celui de voir, et l'enregistrement refuse la case seule (S46).
- **Règles appliquées** : « Clients, produits, fournisseurs », « Fournisseurs » et toutes ses sous-puces ; « Isolation des sociétés et des établissements, lectures permises hors portée », « ses fournisseurs, proposés dans chacun de ses établissements ».
- **Tests** :
  - le SIRET est unique dans la société ; les deux messages exacts de refus, dans un établissement et dans l'espace de la société ; le SIRET de l'entreprise elle-même refusé ;
  - seule la page de la société archive et restaure ; un fournisseur archivé n'est plus proposé, et un achat en brouillon chez lui ne se valide plus, avec une alerte qui ne nomme personne ;
  - la fiche vue d'un établissement ne montre que les achats et avoirs de cet établissement, sans l'auteur ni l'établissement de sa création ;
  - la colonne « Créée dans » pour un administrateur d'une sélection écrit « — » pour un établissement hors de sa portée ;
  - isolation : une autre société ne voit jamais la fiche ; un administrateur d'une sélection ne voit aucun achat d'un établissement hors de sa portée ;
  - concurrence : deux créations du même SIRET en même temps dans deux établissements de la société n'en gardent qu'une ;
  - navigateur : chaque geste de 017, 056, 072 et de la page de la société.
- **Types d'activité (TA)** : une société naît avec au moins un établissement (TA, partie 4) : le cas d'une société sans établissement disparaît, ici comme dans « Charges et TVA ».
- **Marques** :
  - Écrans « la case « Gérer les fournisseurs de la société » dans la fenêtre d'un compte de 101, sous le libellé de la règle (S124) » : la case « Gérer les fournisseurs de la société » est dessinée et acceptée (décision de l'éditeur) : `images-module-1d/images-module-04-E4.13-101-comptes-portee-et-autorisations-de-societe.html` ; la page « Fournisseurs » de l'espace de la société est dessinée : `images-module-04/` (N4.1, N4.2) ; `images-module-20/` (E20.7) ; `images-module-1d/` (REF-4-menu-administrateur-d-une-selection).
- **Fait** : CI verte.

#### L15 · Services

- **But** : les services vendus par chaque établissement.
- **Dépend de** : L12.
- **Entrée** : les fiches de ses tables (3.2).
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-autres.md`, `app-filament.md`, `app-http-console-et-autres.md`, `database.md`, `tests-feature-1.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 1 fichier : `ServiceFactory.php` ;
  - reçoit de L01, déjà renommés, 2 fichiers, qu'il garde ensuite tels quels : `TrouverOuCreerServiceAction.php`, `ServicePolicy.php` ;
  - adapte 4 fichiers : écrans refaits comme la maquette (2 : `ServiceResource.php`, `ManageServices.php`) ; tables changées comme `cahier/2` (1 : `2026_10_02_200005_create_services_table.php`) ; montants en centimes (1 : `Service.php`) ;
  - tests : 1 fichier de tests existant (1 gardé avec toutes ses assertions), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** :
  - 016, 038 et 055 « Services » (`{"v":"m","t":"services"}`), vus par `hperrin`, `tgirard`, `mjoseph` ;
  - 071 « Nouveau service » (`{"v":"m","g":"MTR","t":"services","x":"new"}`), vu par `hperrin`.
- **Tables** : services (portée établissement).
- **Modèles, policies, autorisations** : `Service` (`BelongsToEtablissement`) ; autorisations « Services : voir », « Services : gérer » ; fixer le prix de référence d'un service exige « accorder des remises et fixer le prix d'un service ».
- **Règles appliquées** : « Prix et TVA des ventes », « Remises et prix dérogatoires » ; « Clients, produits, fournisseurs », « Les recherches ignorent la casse et les accents » ; S89 (un service se retire de la caisse et des ventes au lieu de s'archiver, reste sur ses documents et s'y remet ; ni stock ni achat).
- **Tests** :
  - prix de référence fixé par qui a l'autorisation, refusé aux autres ;
  - un service retiré n'est plus proposé et reste lisible sur ses documents ; il se remet ;
  - isolation : un service d'un établissement n'existe pas pour un autre ;
  - navigateur : chaque geste de 016, 038, 055 et 071.
- **Fait** : CI verte.

#### L16 · Calcul des ventes

- **But** : le seul calcul de toute vente (ticket, facture, avoir, devis), écrit une fois, utilisé partout.
- **Dépend de** : L02.
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-facturation.md`, `tests-browser.md`, `tests-feature-2.md`, `tests-unit-et-appuis.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 4 fichiers : `MontantAuCentime.php`, `LignesRetirees.php`, `QuantiteEntiere.php`, `TerritoireFiscal.php` ;
  - reçoit de L01, déjà renommés, 4 fichiers, qu'il garde ensuite tels quels : `NatureLigne.php`, `TerritoireTva.php`, `ContexteDeVente.php`, `DerogationsDePrix.php` ;
  - adapte 3 fichiers : règles nouvelles (2 : `CalculateurLigne.php`, `SaisieDecimale.php`) ; montants en centimes (3 : `CalculateurLigne.php`, `DocumentChiffre.php`, `SaisieDecimale.php`) ;
  - tests : 18 fichiers de tests existants (18 gardés avec toutes leurs assertions), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute la table nouvelle `taux_tva_territoires`, les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** : aucun ; les écrans de vente l'appellent.
- **Tables** : aucune.
- **Ce que le lot écrit** (`app/Domain/Facturation/Services/`, partie `calculs`) :
  - `ArrondiAuCentime` : arrondi au centime le plus proche, un demi-centime exact au centime supérieur, en `brick/math` ;
  - `CalculDUneVente` : TTC de chaque ligne (quantité × PU TTC, remise déduite, la remise arrondie une fois au centime), TVA et HT de chaque ligne, TVA de chaque taux, correction d'un centime par ligne au plus ;
  - `PuHtEnregistre` : PU TTC ÷ (1 + taux), au plus six décimales ;
  - `PuHtAffiche` : la seule fonction qui donne le PU HT d'un article montré à l'écran et dans les PDF ;
  - `TauxDuTerritoire` : le taux proposé selon le territoire de l'établissement.
- **Règles appliquées** : « Prix et TVA des ventes », « Taux de TVA », « Remises et prix dérogatoires », « Calcul d'une vente », « PU HT enregistré », « PU HT affiché », « Ventes exonérées et franchise », « Sommes enregistrées » ; S140 (la maquette suit ce calcul) ; S156 (aucun total ne recalcule la TVA).
- **Calculs** (centimes) :
  - 999 à 20 % : TVA 167, HT 832 ; PU HT affiché 832 ;
  - 100 × 1 000 à 20 % : TTC 100 000, TVA 16 667, HT 83 333 ;
  - une ligne de 2 × 2 500 à 20 % : TTC 5 000, TVA 833, HT 4 167 ;
  - deux lignes de 2 500 de deux articles différents : TVA des lignes 417 + 417 = 834, TVA du taux 833 ; la somme est trop haute d'un centime ; les deux lignes dépassent leur TVA exacte de 0,333 centime ; à égalité de TTC, la première reçoit la correction : 2 084 HT et 416 de TVA, puis 2 083 HT et 417 de TVA ;
  - trois lignes de 1 000 de trois articles : 167 × 3 = 501, TVA du taux 500 ; la première ligne passe à 166 de TVA et 834 HT ;
  - trois lignes de 110 de trois articles : 18 × 3 = 54, TVA du taux 55 ; la somme est trop basse ; la première ligne passe à 19 de TVA et 91 HT ;
  - PU HT affiché : 1 000 → 833 ; 99 → 82 ;
  - PU HT enregistré de 999 à 20 % : 8,325000 € ;
  - franchise en base : 999 à 0 %, sans aucune ligne de TVA, mention « TVA non applicable, art. 293 B du CGI » (le libellé suit S14 au 01/01/2027) ;
  - deux tickets de 2 500 additionnés : 4 166 HT et 834 de TVA.
- **Cas de référence** : familles `vente` et `pu_ht` dans `regles.json` (chaque exemple ci-dessus).
- **Tests** :
  - chaque exemple, et des lignes de 1 à 10 000 articles : quantité × PU HT enregistré s'écarte du HT de la ligne de moins de deux centimes ;
  - remise : arrondie une fois ; remise à 0, remise égale au TTC ;
  - correction : trop haute, trop basse, égalités de TVA puis de TTC, puis ordre du document ;
  - taux : 20 %, 10 %, 5,5 %, 2,1 %, et les taux des territoires (8,5 %, 2,1 %) ;
  - tests de mutation prêts pour L85 (chaque branche du calcul a un test qui la tue).
- **Types d'activité (TA)** : une ligne exonérée, avec son motif, et une ligne d'un établissement de Guyane ou de Mayotte n'ont aucune TVA ; une ligne de débours est hors base de la TVA (TA, D7, D8, D11). Exemples : débours 2 976 et main-d'œuvre 12 000 TTC à 20 % : TVA 2 000, total 14 976 ; une vente de 10 000 à Cayenne : aucune TVA, total 10 000 ; un panier de légumes de 1 500 à 5,5 % : TVA 78, HT 1 422 (TA, D15). Les exemples de la restauration, de l'hébergement et des chantiers sont dans L30, L31 et L32. Cas de référence : famille `vente`.
- **Vérification de l'isolation** : aucune table nouvelle ; le calcul ne lit aucune donnée en base, il reçoit les lignes du document.
- **Fait** : CI verte.

#### L17 · Factures d'achat, produits et grand livre du stock

- **But** : la saisie et la validation d'une facture d'achat, la naissance des produits, le grand livre du stock en ajout seul et le coût moyen.
- **Dépend de** : L14, L16, L08.
- **Entrée** : les fiches de ses tables (3.2).
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-autres.md`, `app-domain-facturation.md`, `app-filament.md`, `app-http-console-et-autres.md`, `database.md`, `resources-public-lang.md`, `tests-browser.md`, `tests-feature-1.md`, `tests-feature-2.md`, `tests-unit-et-appuis.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 12 fichiers : `SourceFactureAchat.php`, `StatutFactureAchat.php`, `FactureAchatValidee.php`, `ConfirmationDesEcartsRequiseException.php`, `IncrementerStockApresValidationFactureAchat.php` et 7 autres ;
  - reçoit de L01, déjà renommés, 32 fichiers, qu'il garde ensuite tels quels : `CreerFactureAchatAction.php`, `JoindreDesPiecesAction.php`, `RetirerUnePieceAction.php`, `SupprimerFactureAchatAction.php`, `ValiderFactureAchatAction.php` et 27 autres ;
  - adapte 22 fichiers : règles nouvelles (1 : `Produit.php`) ; écrans refaits comme la maquette (9 : `FactureAchatResource.php`, `CreateFactureAchat.php`, `EditFactureAchat.php`, `ListFacturesAchat.php` et 5 autres) ; tables changées comme `cahier/2` (6 : `2026_10_02_200003_create_produits_table.php`, `2026_10_02_200004_create_mouvements_stock_table.php`, `2026_10_07_100001_create_factures_achat_table.php`, `2026_10_07_100002_create_lignes_achat_table.php` et 2 autres) ; montants en centimes (6 : `PrixDAchat.php`, `FactureAchat.php`, `LigneAchat.php`, `TauxFactureAchat.php` et 2 autres) ; fabriques qui passent par les actions (1 : `ProduitFactory.php`) ;
  - tests : 34 fichiers de tests existants (34 gardés avec toutes leurs assertions), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** :
  - 018 et 057 « Factures d'achat » (`{"v":"m","t":"achats"}`), vus par `hperrin` et `mjoseph` ;
  - 073 « Nouvelle facture d'achat » (`{"v":"m","g":"MTR","t":"achats","x":"new"}`), vu par `hperrin`, avec la création du produit depuis la ligne d'achat, à la validation, et la fenêtre de création d'un fournisseur ;
  - 015, 037 et 054 « Produits » (`{"v":"m","t":"produits"}`), vus par `hperrin`, `tgirard`, `mjoseph` : liste, fiche, modification, archivage et restauration ; la liste vide dit que les produits naissent des factures d'achat, de l'inventaire d'ouverture et du livre de police.
  - L'écran 070 « Nouveau produit » ne se code pas (S148).
- **Tables** : `factures_achat`, `lignes_achat`, `produits`, `mouvements_stock` (portée établissement) ; numérotation des factures d'achat par établissement.
- **Modèles, policies, autorisations** : `FactureAchat`, `LigneAchat`, `Produit`, `MouvementDeStock` (`BelongsToEtablissement`) ; autorisations « Factures d'achat : voir », « Factures d'achat : créer », « Factures d'achat : valider », « Produits : créer », « Produits : modifier », « Produits : voir » ; créer une facture d'achat exige aussi de la voir.
- **Gardes en base** :
  - `mouvements_stock` en ajout seul ; chaque mouvement désigne le document de son établissement qui le justifie, dans la limite de ses lignes ; la base refuse tout autre mouvement et toute autre écriture du stock ;
  - le stock d'un produit est la somme de son grand livre, tenue par la base ;
  - un seul produit par ligne, refusé en double par la base, quel que soit l'écran ;
  - seul un établissement « Revente d'articles » a des factures d'achat de marchandises et des produits suivis en stock ; un article fabriqué ou préparé par l'entreprise (`suivi_stock` faux) n'a jamais de mouvement de stock : les mouvements visent l'unicité (`etablissement_id`, `id`, `suivi_stock`) avec `suivi_stock` vrai (TA, partie 7.3).
- **Règles appliquées** : « Achats et stock » et ses sous-puces 1 à 8, 10 à 12, 15 à 18, et « Achats hors de France » (acquisition intracommunautaire, importation, frais d'approche, monnaie, franchise en base, G6) ; « Prix et TVA des ventes », « Achats » (TVA autoliquidée saisie à la main, TVA étrangère à régulariser) ; « Clients, produits, fournisseurs », « Une référence produit est unique dans l'établissement », « Un produit se cherche aussi par son code-barres scanné » ; S148 ; S149.
- **Calculs** :
  - le HT proposé d'une ligne est quantité × PU HT, remise déduite, arrondi une fois : 10 × 4,1234 € = 41,234 € → 4 123 centimes ;
  - la TVA proposée d'un taux est son total HT × taux, arrondi une fois : 10 000 HT à 20 % → 2 000 ;
  - tolérance : jusqu'à 2 centimes par ligne pour le HT (4 125 accepté sans question, 4 126 demande une confirmation) et 1 centime par ligne du taux pour la TVA (trois lignes à 20 % : 2 003 accepté, 2 004 demande une confirmation) ; la confirmation marque l'achat « TVA à vérifier » et s'inscrit au journal d'audit ;
  - la facture écrit 1 667 de TVA là où le calcul donne 1 666 : PILIQI garde 1 667 (S149) ; la TVA du taux se répartit sur ses lignes par cumul, l'écart au prorata de leur HT ;
  - deux prix pour un produit : 10 câbles à 4,00 € et 2 offerts font une ligne de 12 au prix moyen de 3,333333 €, et l'écart d'un centime avec la facture est accepté ;
  - coût moyen pondéré au dix-millième : 10 en stock à 4,0000 € puis 10 achetés à 5,0000 € donnent 4,5000 €.
- **Cas de référence** : famille `achat` (chaque exemple ci-dessus).
- **Tests** :
  - validation : numéro de la séquence de l'établissement, numéro d'origine du fournisseur, identité du fournisseur figée ;
  - un produit naît de la validation seulement, et seulement avec « Produits : créer » ;
  - sans pièce du fournisseur, l'achat se valide et reste « pièce du fournisseur manquante » dans « À faire » ;
  - un achat de frais est refusé comme achat de marchandises (il va aux charges, L34) ;
  - référence unique sans tenir compte de la casse, générée quand elle manque ; code-barres sans unicité, avec un avertissement ;
  - fournisseur archivé : achat en brouillon non validable ;
  - Monaco : TVA française, sans autoliquidation ;
  - achats hors de France (G6) :
    - acquisition intracommunautaire : saisie hors taxe avec la date de la livraison, refusée sans elle ; TVA de chaque taux = total HT du taux × taux, arrondi une fois, autoliquidée, due et déductible sur la même déclaration, sans effet sur le coût du stock ; exigible à la date de la facture, au plus tard le 15 du mois qui suit la livraison (livraison du 20/01 : facture du 25/01 exigible le 25/01 ; facture du 10/03 exigible le 15/02) ;
    - importation : TVA et droits recopiés de la déclaration en douane, jamais recalculés ; les droits dans le coût du stock ; validée avant la déclaration à coût provisoire, dans « Dédouanement à compléter » ; la déclaration se saisit une fois et corrige le coût ;
    - frais d'approche : la facture d'un transporteur ou d'un transitaire rattachée à l'achat déduit sa TVA et répartit son HT entre les lignes selon leur valeur, par cumul, au centime (10,00 € sur trois lignes de même valeur : 3,33, 3,33 et 3,34) ; la même facture de frais rattachée deux fois est refusée ; une facture de transport rattachée à aucun achat est une charge (L34) ;
    - monnaie : taux à huit décimales et sa source, jamais libre (Banque centrale européenne jusqu'au 31/12/2026, arrêté de l'art. L. 213-77 du CIBS dès le 01/01/2027, de part et d'autre de la date ; taux de la déclaration pour une importation) ; montants convertis une fois en centimes à la validation ; une monnaie sans taux bloque la validation ;
    - TVA étrangère : recopiée, ni déductible ni dans le coût ; « TVA étrangère à régulariser » jusqu'à sa régularisation notée, avec un motif pour « autre » ;
    - TVA autoliquidée saisie à la main : seulement avec l'autorisation « Achats : saisir la TVA à la main » et un motif, inscrite au journal d'audit ; jamais pour un compte d'un cabinet ni pour l'expert-comptable déclaré ;
    - franchise en base, remboursement forfaitaire agricole et activité exonérée : une acquisition et une importation s'enregistrent ; la TVA d'un autre pays et celle payée à la douane dans le coût du stock, sans rien dans « TVA étrangère à régulariser » ; aucune TVA calculée ni déclarée, la phrase grise ;
    - isolation : une facture de frais ne vise jamais l'achat d'un autre établissement ni le fournisseur d'une autre société (clés composées) ;
    - concurrence : deux saisies de la même déclaration, ou deux rattachements de la même facture de frais, n'en gardent qu'un ;
  - isolation : un produit, un achat, un mouvement d'un établissement n'existent pas pour un autre ; un fournisseur d'une autre société est refusé par la clé composée ;
  - concurrence : deux validations de la même facture en même temps n'en font qu'une ; deux validations qui créent le même produit en même temps ne le créent qu'une fois ;
  - navigateur : chaque geste de 018, 057, 073, 015, 037, 054 ; ajouter un produit choisi une deuxième fois ajoute sa quantité (zéro requête s'il est déjà chargé).
- **Vérification de l'isolation** : rapprochement chaque nuit du stock, du coût moyen et du fournisseur de chaque produit avec son grand livre et ses achats ; un écart prévient l'éditeur et le propriétaire, sans rien bloquer.
- **Types d'activité (TA)** : l'article fabriqué ou préparé par l'entreprise (pain, plat, meuble, légumes) se crée au catalogue par qui gère le catalogue, se vend comme un bien et n'a jamais de stock suivi ; les produits suivis en stock naissent toujours d'une facture d'achat, d'un inventaire d'ouverture ou du livre de police (réponse de l'éditeur ; TA, partie 3.2). Tests : un article fabriqué créé sans achat ; tout mouvement de stock d'un article fabriqué refusé par la base ; une facture d'achat refusée dans un établissement sans « Revente d'articles ».
- **Marques** : Écrans « « Nouvel article fabriqué », à côté de « Nouveau produit » et « Nouveau service » (TA, partie 7.1) ; achats hors de France (nature de l'achat, monnaie et taux, déclaration en douane, frais d'approche, listes « Dédouanement à compléter » et « TVA étrangère à régulariser », TVA saisie à la main), écrans à faire accepter par l'éditeur (G6, plan de la maquette, module 5) » : dessinés et acceptés (décision de l'éditeur) : `images-module-05/` (E5.1, F5.1, N5.1, E5.5, E5.6, N5.4, N5.5, E5.4, N5.6). 
- **Fait** : CI verte.

#### L18 · Avoirs fournisseur et modification d'un achat

- **But** : rendre au fournisseur, et corriger un achat validé saisi à la main.
- **Dépend de** : L17.
- **Entrée** : les fiches de ses tables (3.2).
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-autres.md`, `app-filament.md`, `app-http-console-et-autres.md`, `database.md`, `tests-browser.md`, `tests-feature-1.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 6 fichiers : `SourceAvoirFournisseur.php`, `StatutAvoirFournisseur.php`, `AvoirFournisseurEmis.php`, `DecrementerStockApresEmissionAvoirFournisseur.php`, `ChiffrageDUnAvoirFournisseur.php` et 1 autre ;
  - reçoit de L01, déjà renommés, 5 fichiers, qu'il garde ensuite tels quels : `CreerAvoirFournisseurAction.php`, `EmettreAvoirFournisseurAction.php`, `EnregistrerAvoirFournisseurAction.php`, `ModifierFactureAchatAction.php`, `AvoirFournisseurPolicy.php` ;
  - adapte 9 fichiers : écrans refaits comme la maquette (3 : `AvoirFournisseurResource.php`, `ListAvoirsFournisseur.php`, `ViewAvoirFournisseur.php`) ; tables changées comme `cahier/2` (3 : `2026_10_07_100003_create_avoirs_fournisseur_table.php`, `2026_10_07_100004_create_lignes_avoir_fournisseur_table.php`, `2026_10_07_100008_create_taux_avoirs_fournisseur_table.php`) ; montants en centimes (3 : `AvoirFournisseur.php`, `LigneAvoirFournisseur.php`, `TauxAvoirFournisseur.php`) ;
  - tests : 3 fichiers de tests existants (3 gardés avec toutes leurs assertions), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** :
  - 019 et 058 « Avoirs fournisseur » (`{"v":"m","t":"avf"}`), vus par `hperrin` et `mjoseph` ;
  - la création d'un avoir depuis la fiche d'une facture d'achat ; sous chaque ligne de la facture, en orange, ce qui en a été retourné et par quel avoir.
- **Tables** : avoirs fournisseur et leurs lignes (portée établissement), chaque ligne liée à sa ligne d'achat par (`etablissement_id`, `ligne_achat_id`).
- **Règles appliquées** : « Achats et stock », « Un avoir fournisseur se crée à la main », « Un retour au fournisseur sort au coût de la ligne d'achat retournée », « Un produit se modifie ensuite » ; « Prix et TVA des ventes », « Achats » (dernière sous-puce) ; S150 (un achat saisi à la main reste modifiable avec le droit de valider, sauf dès qu'un rachat ou un avoir le vise).
- **Calculs** : 20 en stock au coût moyen de 4,5000 € (valeur 9 000) ; retour de 5 articles d'une ligne achetée à 5,0000 € : sortie de 2 500, reste 15 pour 6 500, coût moyen 4,3333 € ; la valeur du stock ne descend jamais sous 0.
- **Cas de référence** : famille `achat` (retour au fournisseur).
- **Tests** :
  - lignes d'une facture validée seulement, dans la limite de ce qui reste retournable et en stock ;
  - n° de l'avoir du fournisseur manquant : avertissement, sans refus ;
  - TVA proposée : ce qui reste du taux, jamais plus que la TVA restante de la facture d'achat ;
  - une facture visée par un avoir ne se modifie plus ;
  - gel de la correction du coût (G6) : après un avoir fournisseur sur une importation, la déclaration en douane se saisit encore mais ne corrige plus le coût du stock ; une facture de frais rattachée après l'avoir non plus ;
  - isolation : un avoir ne vise jamais la ligne d'achat d'un autre établissement (clé composée) ;
  - concurrence : deux avoirs en même temps sur la même ligne ne rendent jamais plus que la quantité restante ;
  - navigateur : chaque geste de 019 et 058 et de la fiche d'une facture d'achat.
- **Fait** : CI verte.

#### L19 · Inventaire d'ouverture et prix de vente

- **But** : le stock du démarrage d'un établissement et le barème des prix de vente.
- **Dépend de** : L17.
- **Entrée** : les fiches de ses tables (3.2).
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-autres.md`, `app-filament.md`, `app-http-console-et-autres.md`, `database.md`, `resources-public-lang.md`, `tests-browser.md`, `tests-feature-2.md`, `tests-unit-et-appuis.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 2 fichiers : `StatutInventaireOuverture.php`, `InventaireOuvertureFactory.php` ;
  - reçoit de L01, déjà renommés, 7 fichiers, qu'il garde ensuite tels quels : `ArrondiDuPrixDeVente.php`, `BaremePrixDeVente.php`, `CreerInventaireOuvertureAction.php`, `ModifierInventaireOuvertureAction.php`, `SupprimerInventaireOuvertureAction.php` et 2 autres ;
  - adapte 16 fichiers : règles nouvelles (3 : `arrondi-du-prix-de-vente.css`, `arrondi-du-prix-de-vente.css`, `essai-du-bareme.blade.php`) ; écrans refaits comme la maquette (6 : `ParametresPrixDeVente.php`, `InventaireOuvertureResource.php`, `CreateInventaireOuverture.php`, `EditInventaireOuverture.php` et 2 autres) ; tables changées comme `cahier/2` (2 : `2026_10_07_100005_create_inventaires_ouverture_table.php`, `2026_10_07_100006_create_lignes_inventaire_ouverture_table.php`) ; montants en centimes (5 : `EssaiDuBareme.php`, `ExemplesDArrondi.php`, `InventaireOuverture.php`, `LigneInventaireOuverture.php` et 1 autre) ;
  - tests : 11 fichiers de tests existants (11 gardés avec toutes leurs assertions), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** :
  - 020 et 059 « Inventaire d'ouverture » (`{"v":"m","t":"inventaire"}`), vus par `hperrin` et `mjoseph` ; plusieurs inventaires jusqu'à la première vente ;
  - 026 et 064 « Prix de vente » (`{"v":"m","t":"pprix"}`), vus par `hperrin` et `mjoseph`, avec « Essayer le barème ».
- **Tables** : inventaires d'ouverture et leurs lignes (portée établissement) ; barème de l'établissement.
- **Règles appliquées** : « Achats et stock », « Un inventaire d'ouverture se saisit et se valide jusqu'à la première vente », « Une facture d'achat et un inventaire d'ouverture n'ont qu'une ligne par produit » ; « Prix et TVA des ventes », « Arrondi du prix de vente » ; S50 (une ligne d'inventaire peut être un objet d'occasion au régime de la marge, codée en L43).
- **Calculs** (S148 ; seuil de revente à perte, cahier/4 · R54) :
  - coût 18,7497 € HT, TVA 20 %, sans bénéfice : prix exact 22,49964 €, seuil de revente à perte 22,50 € (arrondi au centime supérieur) ;
  - à l'euro le plus proche : 22,00 € serait sous le seuil, d'où l'euro suivant, 23,00 € ;
  - au multiple de 5 € le plus proche : 20,00 € serait sous le seuil, d'où le multiple suivant, 25,00 € ;
  - en 9 : 19,00 € serait sous le seuil, d'où le prix en 9 de la dizaine suivante, 29,00 € ;
  - en 9, au-dessus du seuil : coût 15,0000 € HT, TVA 20 %, bénéfice de 4,50 € (30 %) : prix exact 23,40 €, seuil 18,00 €, prix 19,00 € (dizaine la plus proche 20 €, moins 1 €) ;
  - le milieu monte : 22,50 € exacts donnent 23,00 € à l'euro et 25,00 € au multiple de 5 € ;
  - « Arrondir le prix de vente » est décoché au départ : le prix de vente TTC est alors arrondi une fois au centime, jamais sous le seuil (coût 4,1592 € HT, TVA 20 %, sans bénéfice : prix exact 4,99104 €, arrondi 4,99 €, seuil 5,00 € : 5,00 €) ;
  - denrée alimentaire revendue en l'état : coût 10,0000 € HT, TVA 5,5 %, sans bénéfice : prix exact 10,55 €, seuil 10,55 € × 1,10 = 11,605 €, soit 11,61 € ; à l'euro le plus proche, 11,00 € serait sous le seuil, d'où 12,00 €.
- **Cas de référence** : famille `bareme`.
- **Tests** :
  - inventaire validé avant la première vente ; refusé après (vérifié dès L21) ; validation par qui peut valider les achats et créer des produits ;
  - stock entré au coût saisi, sans TVA ni fournisseur ; journal d'audit ;
  - chaque formule, chaque milieu, chaque bord de dizaine ;
  - « Essayer le barème » montre le prix sans rien écrire : le calcul se fait dans la page, sans appel au serveur (zéro requête), et le test en navigateur rejoue sur cette page chaque cas de la famille `bareme` pour prouver qu'elle donne le même prix que le serveur ;
  - isolation : un inventaire ou un barème d'un établissement n'existe pas pour un autre ;
  - navigateur : chaque geste de 020, 059, 026 et 064.
- **Fait** : CI verte.

### 3.5 Ventes, caisse sécurisée et activités des établissements

#### L20 · Registre signé et journal des événements

- **But** : le cœur de la caisse sécurisée (art. 286 du CGI, puis L. 216-39 et L. 216-40 du CIBS), avant toute vente : chaque document de vente, chaque encaissement et chaque clôture s'y inscriront, signés et chaînés.
- **Dépend de** : L02, L05, L08, L11.
- **Entrée** : les fiches de ses tables (3.2).
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-caisse-charges-tableau.md`, `app-filament.md`, `app-http-console-et-autres.md`, `config-et-outillage.md`, `database.md`, `resources-public-lang.md`, `tests-browser.md`, `tests-feature-1.md`, `tests-unit-et-appuis.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 9 fichiers : `GenererCleFiscale.php`, `DeclenchementVerification.php`, `DonneeFiscaleInalterableException.php`, `ModuleFiscalNonConfigureException.php`, `RefusFiscalException.php` et 4 autres ;
  - reçoit de L01, déjà renommés, 25 fichiers, qu'il garde ensuite tels quels : `VerifierIntegriteFiscale.php`, `ExporterJournalDesEvenementsAction.php`, `VerifierIntegriteAction.php`, `HorodateSonEmission.php`, `ProtegeLesDonneesValidees.php` et 20 autres ;
  - adapte 9 fichiers : règles nouvelles (4 : `CodeEvenement.php`, `RegistreFiscal.php`, `VerificateurIntegrite.php`, `contenu-signe.blade.php`) ; écrans refaits comme la maquette (4 : `EnregistrementFiscalResource.php`, `ListEnregistrementsFiscaux.php`, `ViewEnregistrementFiscal.php`, `ConformiteApercu.php`) ; montants en centimes (2 : `JournaliseSesParametresDeConformite.php`, `VerificateurIntegrite.php`) ;
  - tests : 24 fichiers de tests existants (24 gardés avec toutes leurs assertions), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** : 013 et 052 « Caisse sécurisée » (`{"v":"m","t":"registre"}`), vus par `hperrin` et `mjoseph` : l'état de la chaîne, le journal des événements, la vérification ; la fiche d'une ligne du registre, ouverte par « Afficher », et l'export du journal en XLSX à côté du CSV (`images-module-1d/` images-module-06-E6.8-registre-fiche-d-une-ligne, images-module-06-E6.8-registre-export-xlsx).
- **Tables** : le registre signé et le journal des événements (JET) de chaque établissement (portée établissement, ajout seul) ; les clés de signature (portée technique, clé privée hors de la base).
- **Ce que le lot écrit** (`app/Domain/CaisseSecurisee/`) :
  - la signature Ed25519 (`sodium`) de chaque inscription, sur son contenu canonique et l'empreinte de l'inscription précédente de sa chaîne ;
  - une chaîne par établissement et par sorte d'inscription (ventes, avoirs, encaissements, clôtures, événements), les séquences sans trou ;
  - le contenu signé garde ses dates avec le décalage de leur calendrier et son horodatage en UTC ;
  - une opération horodatée avant le dernier verrou de son établissement est refusée ;
  - le JET : abandon d'une vente, ligne retirée, baisse du prix d'une ligne avant validation, clôture du jour avec son numéro et ses totaux ; jamais de JET 100 ni 105 ; l'événement 130 gardé (S12) ;
  - les commandes `caisse:generer-cle` (clé de signature, jamais affichée), `caisse:verifier` (relit et vérifie chaque chaîne d'un établissement, d'une société ou de tout le logiciel) ;
  - la garde en base qui refuse toute inscription au nom d'un compte d'un cabinet ou d'un expert-comptable déclaré chez un client (TA, parties 5 et 6.4).
- **Règles appliquées** : « Caisse et clôtures », « Journal des événements », « Ticket Z » (deuxième sous-puce), « Mode d'entraînement de la caisse : aucun », « Conservation et effacements » ; « Outillage », « Le contenu signé garde ses dates », « Horloge des serveurs » ; S12, S17 ; S143.
- **Tests** :
  - une inscription modifiée, retirée ou déplacée en base est trouvée par `caisse:verifier`, qui nomme la chaîne et la séquence ;
  - ajout seul : mise à jour et suppression refusées par la base ;
  - deux inscriptions en même temps dans la même chaîne : séquence sans trou ni doublon (groupe `concurrence`) ;
  - horloge : une inscription plus ancienne que le dernier verrou est refusée ;
  - isolation : la chaîne d'un établissement ne cite jamais une inscription d'un autre ;
  - fiche d'une ligne : lue par son uuid dans l'établissement actif, sans rien écrire ; suite, numéro, horodatage, opérateur, document désigné par son numéro, empreinte entière, empreinte de la ligne précédente et signature entière ; le numéro mène à la fiche du document pour qui la lit seulement ; une ligne d'un autre établissement jamais lue (« Caisse et clôtures », QW15-3, décision de Claude, option recommandée) ;
  - export du journal en CSV et en XLSX, avec les filtres de la liste, inscrit au journal d'audit de la société au nom du compte qui l'a fait (« E-mails, journal d'audit, téléchargements, fichiers reçus ») ;
  - navigateur : chaque geste de 013 et 052 (déplier une inscription : zéro requête ; lancer la vérification : appel au serveur qui retient son résultat au journal des événements) ; « Afficher » une ligne et les deux exports du journal.
- **Vérification de l'isolation** : continuité de chaque chaîne du registre et du JET.
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.

#### L21 · Factures et clôture du jour

- **But** : la première vente de PILIQI, la facture, avec tout ce que la loi attache à une vente dès la première : numérotation, mentions, PDF, registre signé, ticket Z de chaque jour.
- **Dépend de** : L13, L15, L16, L17, L20.
- **Entrée** : les fiches de ses tables (3.2).
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-autres.md`, `app-domain-facturation.md`, `app-filament.md`, `app-http-console-et-autres.md`, `config-et-outillage.md`, `database.md`, `resources-public-lang.md`, `tests-browser.md`, `tests-feature-1.md`, `tests-feature-2.md`, `tests-unit-et-appuis.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 25 fichiers : `FigeLeClient.php`, `VentileLaTvaParTaux.php`, `CategorieOperation.php`, `StatutFacture.php`, `FactureEmise.php` et 20 autres ;
  - reçoit de L01, déjà renommés, 55 fichiers, qu'il garde ensuite tels quels : `ClotureAutomatiqueCaisse.php`, `AjouterPreuveOperationAction.php`, `CloturerCaisseAction.php`, `CloturerLesJourneesAction.php`, `CreerFactureAction.php` et 50 autres ;
  - adapte 32 fichiers : règles nouvelles (11 : `EmettreFactureAction.php`, `Facture.php`, `LigneFacture.php`, `Emetteur.php` et 7 autres) ; écrans refaits comme la maquette (14 : `FicheDUnDocument.php`, `SelecteurDeClients.php`, `SelecteurDeProduits.php`, `ParametresFactures.php` et 10 autres) ; tables changées comme `cahier/2` (3 : `2026_10_03_000002_create_clotures_caisse_table.php`, `2026_10_03_100003_create_factures_table.php`, `2026_10_03_100004_create_lignes_facture_table.php`) ; montants en centimes (7 : `ClotureCaisse.php`, `Facture.php`, `LigneFacture.php`, `SelecteurDeProduits.php` et 3 autres) ; fabriques qui passent par les actions (1 : `ClotureCaisseFactory.php`) ;
  - tests : 64 fichiers de tests existants (64 gardés avec toutes leurs assertions), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** :
  - 007, 033 et 046 « Factures » (`{"v":"m","t":"factures"}`), vus par `hperrin`, `tgirard`, `mjoseph` ;
  - 067 « Créer Facture » (`{"v":"m","g":"MTR","t":"factures","x":"new"}`), vu par `hperrin` ;
  - 025 et 063 « Factures et devis » (`{"v":"m","t":"pfact"}`), vus par `hperrin` et `mjoseph` (réglages de l'établissement : délai de paiement, mentions, assurance professionnelle, dépannage à domicile) ;
  - 011 et 050 « Clôtures de caisse » (`{"v":"m","t":"clotures"}`), vus par `hperrin` et `mjoseph` : liste et fiche des clôtures du jour ;
  - la fiche d'une facture : preuve d'exonération, son rappel et la régularisation à 150 jours (S147).
- **Tables** : factures et leurs lignes, numérotation par établissement et par année de son calendrier, journées de caisse et clôtures du jour (portée établissement).
- **Modèles, policies, autorisations** : `Facture`, `LigneDeFacture`, `ClotureDuJour` (`BelongsToEtablissement`) ; autorisations de vente (« Factures : créer », « Factures : émettre », « Factures : voir celles de toute l'équipe ») et « Clôturer la journée » ; la policy laisse le propriétaire vendre dans chaque établissement de sa société et refuse toute vente d'un compte d'un cabinet ou de l'expert-comptable déclaré chez un client.
- **Gardes en base** : aucune vente au nom d'un compte d'un cabinet ou d'un expert-comptable de la société chez un client (TA, parties 5 et 6.4) ; aucune vente avant la validation de la société, avant le choix du régime de TVA, dans une société membre d'un assujetti unique, dans un établissement fermé ; une facture émise ne change plus ; un seul produit par ligne ; la numérotation sans trou ni doublon.
- **Règles appliquées** :
  - « Documents de vente » et ses sous-puces « Le client (nom, adresse, identifiants) et son type sont figés », « Échéance », « Une facture brouillon n'a pas de numéro », « Date de la livraison ou de la prestation », « Facture à un professionnel », « Identité imprimée », « PDF d'une facture, d'un ticket, d'un avoir ou d'un devis », « Une ligne par produit » ;
  - « Caisse et clôtures », « Calendrier », « Clôture du jour », « Contenu d'une clôture », « Ticket Z », « Fiche d'une clôture », « Exercice », « Documents » ;
  - « Comptes et équipe », « Ventes » ; « Vendeurs et tableau de bord », « Vendeurs » ;
  - « Prix et TVA des ventes », « Ventes exonérées et franchise », « Ventes hors de France » et ses sous-puces « Natures d'opération » ;
  - S141 (un ticket Z chaque jour, dimanche compris), S142 (contenu d'une clôture), S146 (nature de l'opération et mentions du PDF), S147.
- **Calculs** :
  - la facture se calcule par L16 une fois, à son émission ;
  - le ticket Z d'un jour additionne les montants enregistrés de ses documents, jamais une TVA recalculée : trois factures de 1 000 à 20 % (167 de TVA chacune) font 3 000 TTC et 501 de TVA (S156) ;
  - un jour sans vente après la première vente a son ticket Z à zéro ;
  - une facture faite à 20 h en Martinique appartient au jour de la Martinique et se clôt à son minuit.
- **Cas de référence** : famille `cloture` (jours avec et sans vente, totaux par taux).
- **Tests** :
  - brouillon : modifiable, supprimé en entier d'un geste ; émission : numéro, identité figée, registre signé ;
  - identité légale complète exigée pour une facture à un professionnel, chaque mention manquante refusée avec un message clair ;
  - PDF : A4 portrait, M6-b pour un professionnel, P1 pour un particulier, « Page x sur y », note de calcul, « PU HT exact », « Duplicata » sur une réimpression ;
  - clôture du jour : par bouton, par la clôture automatique passé minuit, journées manquées rattrapées dans l'ordre ; un Z chaque jour, dimanche compris, à partir de la première vente, même à zéro ; plus aucune vente ce jour-là après la clôture ;
  - un ticket Z s'écrit une fois et ne se modifie ni ne se supprime ; seule la procédure de l'éditeur (L26) retire un ticket Z qui n'a pas été produit par la clôture de sa journée (G5) ;
  - preuves de l'opération (G4) : « Établie par » obligatoire ; une preuve notée par erreur s'annule avec un motif obligatoire, en ajout seul, par qui note les preuves, et ne compte plus ; pour une livraison intracommunautaire, deux « Établie par » égaux, ou égaux à la société ou au client, laissent la preuve incomplète et rappelée, sans bloquer la vente ; une annulation sans motif refusée ; deux annulations simultanées de la même preuve n'en gardent qu'une (groupe `concurrence`) ;
  - facture née d'un ticket transformé (G1, geste en L24) : elle porte le ticket dont elle naît, une seule par ticket (unicité en base), ne fait aucun mouvement de stock et entre dans la clôture du jour du geste, le ticket restant dans celle de sa journée ;
  - vente permise au propriétaire dans chaque établissement de sa société ; refusée à un compte de cabinet chez un client, avant la validation, sans régime, établissement fermé (chacun avec son message) ;
  - vendeur : ne voit que ses factures, sauf « voir celles de toute l'équipe » ;
  - isolation : une facture d'un établissement n'existe pas pour un autre ; un client d'un autre établissement est refusé par la clé composée ;
  - concurrence : deux émissions en même temps gardent une numérotation sans trou ; une émission et une clôture du jour en même temps : la facture tombe dans une seule journée ; deux émissions au même jeton ne font qu'une facture ;
  - navigateur : chaque geste de 007, 033, 046, 067, 025, 063, 011, 050 ; ajouter une ligne, changer une quantité (calcul affiché dans la page) ; ouvrir la fenêtre de création d'un client (L13).
- **Vérification de l'isolation** : le contrôle « aucune vente au nom du propriétaire sans sa case cochée, ni d'un compte d'un cabinet chez un client » devient actif.
- **Types d'activité (TA)** :
  - lignes de débours, avec la référence de leur pièce, hors base de la TVA et hors chiffre d'affaires (TA, D8) ;
  - lignes exonérées, avec un motif déclaré par la société, imprimé sur le PDF (« Exonération de TVA, article L. 213-98 du CIBS ») ; la base refuse un motif non déclaré (TA, D7) ;
  - nature « vente à distance à un particulier d'un autre pays de l'Union » : le total de l'année civile, pour toute la société, en centimes, filtré par `societe_id` ; un avertissement à 800 000 ; la vente qui ferait dépasser 1 000 000 refusée avec un message clair (TA, D10) ;
  - les quatre mentions de TA, D2 : SIREN du client professionnel, adresse de livraison si elle diffère, nature des opérations, option pour les débits ;
  - Guyane et Mayotte : aucune ligne de TVA, mention « TVA non applicable, article L. 211-7 du CIBS » (TA, D11) ;
  - le propriétaire vend où sa case est cochée, et ses ventes sont à son nom ; le cabinet vend dans son propre établissement (TA, parties 5 et 6.4) ;
  - calculs : 950 000 vendus à distance dans l'année, une commande de 80 000 refusée (1 030 000), une de 40 000 acceptée (990 000) ;
  - tests : de part et d'autre de 800 000 et de 1 000 000 ; deux ventes à distance en même temps qui franchissent ensemble 1 000 000 : l'une refusée (groupe `concurrence`) ; un motif non déclaré refusé par la base ; une facture de Cayenne sans TVA.
- **Marques** :
  - Écrans « lignes de débours et lignes exonérées avec leur motif dans 067 et 066 (TA, partie 7.1) » : les lignes de débours et les lignes exonérées sont dessinées et acceptées (décision de l'éditeur) : `images-module-1d/images-module-06-E6.15-creer-facture-debours.html` et `images-module-1d/images-module-06-E6.15-creer-facture-ligne-exoneree.html` ; un devis ne porte pas de débours (« Prix et TVA des ventes », QW13-1, décision de Claude, option recommandée).
  - L'aperçu de l'e-reporting sur la fiche d'une clôture vient en L41.
- **Partage avec les autres lots** : le compte des factures émises de chaque jour (factures comptées, L83) et les cumuls du régime micro (L105) s'écrivent ici, dans la transaction de l'émission, en tables de totaux (L91).
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse et par le relecteur de l'isolation.

#### L22 · Paiements et crédit

- **But** : encaisser, corriger un encaissement, imputer le crédit d'avoir.
- **Dépend de** : L21.
- **Entrée** : les fiches de ses tables (3.2).
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-facturation.md`, `app-filament.md`, `app-http-console-et-autres.md`, `database.md`, `resources-public-lang.md`, `tests-browser.md`, `tests-feature-2.md`, `tests-unit-et-appuis.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 8 fichiers : `ModePaiement.php`, `NatureRecuPaiement.php`, `ApercuDuReglement.php`, `PartDeReglement.php`, `ReglementComptant.php` et 3 autres ;
  - reçoit de L01, déjà renommés, 9 fichiers, qu'il garde ensuite tels quels : `ContrePasserPaiementAction.php`, `EncaisserEnPlusieursModesAction.php`, `RecuPaiement.php`, `RecuPaiementPdfGenerator.php`, `RecusDePaiement.php` et 4 autres ;
  - adapte 10 fichiers : règles nouvelles (1 : `EnregistrerPaiementAction.php`) ; écrans refaits comme la maquette (3 : `PaiementResource.php`, `CreatePaiement.php`, `ListPaiements.php`) ; tables changées comme `cahier/2` (3 : `2026_10_04_100001_create_paiements_table.php`, `2026_10_04_100002_create_paiement_allocations_table.php`, `2026_10_04_100003_create_lignes_recu_paiement_table.php`) ; montants en centimes (3 : `LigneRecuPaiement.php`, `Paiement.php`, `PaiementAllocation.php`) ;
  - tests : 14 fichiers de tests existants (14 gardés avec toutes leurs assertions), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** :
  - 009, 035 et 048 « Paiements » (`{"v":"m","t":"paiements"}`), vus par `hperrin`, `tgirard`, `mjoseph` ;
  - 069 « Nouveau paiement » (`{"v":"m","g":"MTR","t":"paiements","x":"new"}`), vu par `hperrin` ;
  - « Émettre et encaisser » sur 067 ; le reçu de paiement en PDF.
- **Tables** : paiements, imputations, contre-passations (portée établissement), chacun inscrit au registre signé.
- **Règles appliquées** : « Paiements et avoirs, demandes répétées », « Paiements et avoirs », « Modes de règlement », « Crédit d'avoir », « Correction d'un paiement », « Facture en retard » ; « Documents de vente », « Émission et règlements » ; « Comptes et équipe », « Caisse » ; « Caisse et clôtures », « Contenu d'une clôture » (encaissements par mode, crédit d'avoir à part) ; S145 ; S20 (tout acompte s'enregistre dans la caisse, avec sa TVA exigible à l'encaissement, déduite de la facture finale).
- **Calculs** :
  - facture de 8 000, crédit d'avoir de 3 000 imputé d'office : le paiement se plafonne à 5 000 (S145) ;
  - un paiement compte dans la clôture du jour où il est enregistré, ou dans la suivante s'il l'est après la clôture de ce jour ;
  - le paiement est égal au total imputé.
- **Cas de référence** : famille `credit`.
- **Tests** :
  - un ou plusieurs modes ; le prélèvement n'est pas proposé à la caisse ; la somme ne dépasse jamais le restant dû ;
  - contre-passation liée et signée, puis bon paiement ; à la contre-passation, le crédit disponible s'impute aussitôt ;
  - facture en retard tant qu'un montant reste dû après l'échéance, plus après ;
  - aucun encaissement au nom d'un compte d'un cabinet chez un client (garde en base) ;
  - isolation : un paiement ne vise jamais une facture d'un autre établissement (clé composée) ;
  - concurrence : deux paiements en même temps sur la même facture ne dépassent jamais le restant dû ; même jeton, un seul paiement ;
  - navigateur : chaque geste de 009, 035, 048, 069 et d'« Émettre et encaisser ».
- **Types d'activité (TA)** : titres-restaurant et chèques-vacances ajoutés aux modes de règlement de tout établissement, sans règle de TVA propre (TA, D4). Entrée : « Paiements et avoirs, demandes répétées », « Modes de règlement », complété.
- **Partage avec les autres lots** : les cumuls du régime micro qui suivent les encaissements (L105) s'écrivent ici, dans la transaction de l'encaissement.
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.

#### L23 · Avoirs, retours et bons d'avoir

- **But** : corriger une vente par un avoir, sans jamais rembourser.
- **Dépend de** : L22.
- **Entrée** : les fiches de ses tables (3.2).
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-facturation.md`, `app-filament.md`, `app-http-console-et-autres.md`, `database.md`, `resources-public-lang.md`, `tests-feature-2.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 9 fichiers : `AppliquerAvoirsDisponiblesAction.php`, `ImputerAvoirSurSesFacturesAction.php`, `MotifDeRegularisation.php`, `StatutAvoir.php`, `AvoirEmis.php` et 4 autres ;
  - reçoit de L01, déjà renommés, 8 fichiers, qu'il garde ensuite tels quels : `CreerAvoirAction.php`, `EmettreAvoirAction.php`, `EnregistrerAvoirAction.php`, `FaireLAvoirDeRegularisationAction.php`, `AvoirPdfGenerator.php` et 3 autres ;
  - adapte 10 fichiers : écrans refaits comme la maquette (4 : `AvoirResource.php`, `CreateAvoir.php`, `ListAvoirs.php`, `ViewAvoir.php`) ; tables changées comme `cahier/2` (3 : `2026_10_05_100001_create_avoirs_table.php`, `2026_10_05_100002_create_lignes_avoir_table.php`, `2026_10_12_100001_create_avoir_allocations_table.php`) ; montants en centimes (3 : `Avoir.php`, `AvoirAllocation.php`, `LigneAvoir.php`) ;
  - tests : 8 fichiers de tests existants (8 gardés avec toutes leurs assertions), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** :
  - 008, 034 et 047 « Avoirs » (`{"v":"m","t":"avoirs"}`), vus par `hperrin`, `tgirard`, `mjoseph` ;
  - 068 « Nouvel avoir » (`{"v":"m","g":"MTR","t":"avoirs","x":"new"}`), vu par `hperrin`.
- **Tables** : avoirs et leurs lignes (une ligne par ligne du document corrigé), crédits, bons d'avoir (portée établissement).
- **Règles appliquées** : « Prix et TVA des ventes », « Retours et avoirs » ; « Paiements et avoirs, demandes répétées », « Retours », « Bon d'avoir » ; « Documents de vente », « Un avoir garde une ligne par ligne du document qu'il corrige » ; « Achats et stock », « Le grand livre du stock » (un avoir émis fait rentrer le stock).
- **Calculs** :
  - une ligne de 3 × 1 000 à 20 % (TVA 500) rendue en trois avoirs d'un article : 167, puis 166, puis 167 ; la somme rend exactement 500 ;
  - 9 articles différents à 2 500 à 20 %, dont les trois premiers ont reçu le centime à la vente, rendus en entier : 6 252 HT et 1 248 de TVA pour 7 500 ;
  - un avoir qui rend toute la facture en rend exactement les montants.
- **Cas de référence** : famille `retour`.
- **Tests** :
  - retours successifs d'une même ligne, jamais au-delà de son HT ni de sa TVA ;
  - bornes : ce qui reste garde une TVA à un centime au plus de celle de son TTC ;
  - le crédit s'impute d'abord sur la facture corrigée, puis sur les autres factures impayées du client, de la plus ancienne à la plus récente ;
  - client comptoir : l'avoir est un bon d'avoir, son numéro s'impute sur une prochaine vente à la caisse, jamais sur une autre facture ;
  - avoir d'annulation d'un ticket transformé en facture (G1) : jamais remis au client ni bon d'avoir ; son crédit ne s'impute que sur la facture née de la transformation, en entier, quel que soit son client, jamais compté comme un encaissement ; la base refuse de l'imputer ailleurs et refuse un second avoir d'annulation du même ticket ;
  - avoir sur un ticket qui porte un bordereau de détaxe (G10) : son émission avertit d'annuler le bordereau dans PABLO, puis d'en émettre un nouveau s'il reste des articles ; le ticket l'indique jusqu'à ce que l'annulation soit notée (L24) ; après le visa noté, l'avoir rend le prix sans TVA et retire sa base de la ligne des exportations ;
  - isolation : un avoir ne corrige jamais une facture d'un autre établissement ;
  - concurrence : deux avoirs en même temps sur la même ligne ne rendent jamais plus que ce qui reste ;
  - navigateur : chaque geste de 008, 034, 047, 068.
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.

#### L24 · Caisse au comptoir

- **But** : la vente rapide au comptoir, les tickets, les caisses personnelles et leurs relevés.
- **Dépend de** : L23.
- **Entrée** : les fiches de ses tables (3.2).
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-facturation.md`, `app-filament.md`, `app-http-console-et-autres.md`, `database.md`, `resources-public-lang.md`, `tests-browser.md`, `tests-feature-2.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 2 fichiers : `ModeFermetureCaisse.php`, `ClotureCaissePersonnelleFactory.php` ;
  - reçoit de L01, déjà renommés, 12 fichiers, qu'il garde ensuite tels quels : `FermerLesCaissesPersonnellesAction.php`, `FermerSaCaisseAction.php`, `PanierCaisse.php`, `CaissesDeLaSociete.php`, `PanierDeCaisse.php` et 7 autres ;
  - adapte 12 fichiers : règles nouvelles (5 : `EnregistrerVenteCaisseAction.php`, `Caisse.php`, `releves-de-caisse.css`, `releves-de-caisse.css` et 1 autre) ; écrans refaits comme la maquette (5 : `Caisse.php`, `ClotureCaissePersonnelleResource.php`, `ListClotureCaissePersonnelles.php`, `CaissesOuvertesDeLEquipeApercu.php` et 1 autre) ; tables changées comme `cahier/2` (1 : `2026_10_09_100001_create_clotures_caisse_personnelles_table.php`) ; montants en centimes (2 : `ClotureCaissePersonnelle.php`, `Caisse.php`) ; fabriques qui passent par les actions (1 : `PanierCaisseFactory.php`) ;
  - tests : 11 fichiers de tests existants (11 gardés avec toutes leurs assertions), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** :
  - 004, 030 et 043 « Caisse » (`{"v":"m","t":"caisse"}`), vus par `hperrin`, `tgirard`, `mjoseph` ;
  - 010 et 049 « Les caisses » (`{"v":"m","t":"releves"}`), vus par `hperrin` et `mjoseph` ; 036 « Ma caisse » (`{"v":"m","g":"VIN","t":"releves"}`), vu par `tgirard` ;
  - 107 « Les caisses » de la société (`{"v":"s","t":"caisses"}`), vu par `nlebrun`, `shaddad`, `lfontaine`, `jmasson`, `cferrand`, `lferrand`.
- **Tables** : tickets et leurs lignes, caisses personnelles et leurs relevés, opérations de détaxe (portée établissement).
- **Règles appliquées** :
  - « Caisse et clôtures », « Caisse et clôtures : une seule caisse par établissement », « Clôture du jour » (caisses personnelles, « Fermer ma caisse » grisé avec sa bulle), « Menus » ;
  - « Comptes et équipe », « Caisse » ; « Vendeurs et tableau de bord », « Le relevé de caisse de chaque compte qui vend » ;
  - « Paiements et avoirs, demandes répétées », « Modes de règlement » (à la caisse, les parts et le crédit égalent exactement le total ; seule la part en espèces rend la monnaie), « Bon d'avoir », « Retours » (détaxe) ;
  - « Achats et stock » ;
  - « Clients, produits, fournisseurs », « Le client comptoir », « Un produit se cherche aussi par son code-barres scanné » ;
  - « Prix et TVA des ventes » ; « Isolation des sociétés et des établissements, lectures permises hors portée », « Caisses » ;
  - S147 (détaxe des voyageurs : n° du bordereau, date du visa, attente dans « À faire », remboursement compté à part dans la clôture).
- **Calculs** : panier de 2 500 + 2 500 de deux articles : 5 000 TTC, 4 167 HT, 833 de TVA (L16) ; espèces 6 000 pour 5 000 : rendu 1 000 ; relevé : TTC vendu, encaissements par mode, crédit d'avoir utilisé, reste dû.
- **Tests** :
  - vente au-delà du stock refusée, permise à qui peut « vendre sans stock », avec un avertissement renouvelé si le stock a encore baissé, et une alerte de stock ;
  - un compte n'encaisse que dans un établissement à la fois ; un administrateur ferme sa caisse d'un établissement avant d'encaisser dans un autre ;
  - « Fermer ma caisse » grisé avec sa bulle quand rien n'est à fermer ; la clôture du jour ferme d'office une caisse personnelle, avec « fermée automatiquement » ;
  - JET : abandon d'une vente, ligne retirée, baisse du prix avant validation ;
  - détaxe : bordereau, visa, remboursement à part dans la clôture ; l'annulation d'un bordereau notée sur la fiche du ticket (date, auteur, n° du nouveau bordereau), en ajout seul, par qui note les bordereaux ; un bordereau annulé par l'établissement ne reçoit plus de visa (G10, refus de la base) ; un visa manuel de la douane se note même quand PABLO montre le bordereau annulé par la douane ; un visa et une annulation simultanés du même bordereau n'en gardent qu'un (groupe `concurrence`) ;
  - ticket transformé en facture (G1, « Documents de vente », « Transformer un ticket en facture ») : un ticket entièrement payé, retrouvé par son numéro, d'un seul geste avec son jeton, où l'on ne saisit que le client ; dans la même transaction signée, l'avoir d'annulation total puis la facture aux mêmes lignes, prix, taux et totaux, payée par le crédit de l'avoir ; le ticket reste tel qu'il a été signé ; aucun mouvement de stock (refus de la base) ; la TVA d'aucune période ne change ; refusé pour un ticket qui reste dû, déjà transformé, repris en tout ou en partie par un avoir, ou qui porte un bordereau de détaxe, et sans les autorisations de créer un avoir et d'émettre une facture ; concurrence : deux transformations du même ticket en même temps n'en font qu'une, l'autre reçoit le refus « déjà transformé » ; une transformation et un avoir simultanés sur le même ticket n'en gardent qu'un ;
  - paiement en ligne (G2) : il ne se propose jamais à la caisse, seulement sur une facture émise (PAI16) ; il n'entre dans aucune caisse personnelle ni aucun relevé de caisse, seulement dans la clôture du jour, mode « Paiement en ligne » (L21, L82) ;
  - isolation : 107 ne montre que les établissements de la portée de l'administrateur ; une caisse ne voit jamais le stock d'un autre établissement ;
  - concurrence : deux ventes simultanées du dernier article : l'une passe, l'autre est refusée ou avertie selon le droit, le stock reste cohérent ; même panier au même jeton, un seul ticket ;
  - navigateur : chaque geste de 004, 030, 043, 010, 049, 036, 107 ; ajouter un produit au panier, changer une quantité, calculer le rendu (zéro requête) ; douchette (saisie du code-barres).
- **Caisse du propriétaire** : dans une entreprise, le propriétaire a sa caisse personnelle, ouverte dans un seul établissement à la fois ; ses ventes sont à son nom et comptent au tableau « Vendeurs » ; dans un cabinet, aucun compte n'a de caisse personnelle (« Comptes et équipe », « Cabinets d'expertise comptable »). Tests : le propriétaire encaisse dans chaque établissement ; sa caisse ouverte dans un établissement l'empêche d'encaisser ailleurs ; dans un cabinet, aucune caisse ne s'ouvre.
- **Marques** : Écrans « « Transformer en facture » sur la fiche d'un ticket et la recherche d'un ticket par son numéro à la caisse (G1) ; l'annulation du bordereau sur la fiche du ticket (G10) ; à faire accepter par l'éditeur » : dessinés et acceptés (décision de l'éditeur) : `images-module-06/` (E6.3, N6.1, E6.1, N6.2) ; `images-module-07/` (N7.6).
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.

#### L94 · Éco-contribution et copie privée

- **But** : les montants « Éco-contribution DEEE (TTC, comprise dans le prix) » et « Copie privée (TTC, comprise dans le prix) » de la fiche d'un produit et d'un article fabriqué, recopiés par chaque ligne de vente et imprimés comme le disent les règles.
- **Dépend de** : L16 (calcul des ventes), L17 (fiches de produit), L21 (documents de vente), L24 (caisse).
- **Entrée** : « Clients, produits, fournisseurs », « La fiche d'un produit et d'un article fabriqué porte « Éco-contribution DEEE » » ; ce que « Prix et TVA des ventes » et « Documents de vente » disent de ces montants ; les fiches des tables qu'il change (3.2).
- **Code existant** : aucune ligne de `cahier/8-reprise-du-code-existant/` ne cite ce lot.
- **Écrans** : la fiche du produit (E5.2) et les lignes des documents de vente qui portent ces montants, dans les études des parties 5 et 6.
- **Ce que le lot écrit** : les deux montants unitaires de la fiche, vides par défaut, modifiables par qui modifie la fiche, chaque changement au journal d'audit ; aucune éco-contribution sur un objet d'occasion ; leur copie figée par chaque ligne de vente à l'émission ; leur mention sur le ticket, la facture, l'avoir et le devis ; aucun champ pour l'éco-contribution de l'ameublement.
- **Règles appliquées** : « Clients, produits, fournisseurs » : « La fiche d'un produit et d'un article fabriqué porte … » (§11) ; en renvoi, codées d'abord par un autre lot : `.claude/feuille-de-route.md` §8 ; et ce qui vaut dans chaque lot (1.3).
- **Calculs** : les montants sont compris dans le prix TTC, jamais ajoutés : une ligne de 3 téléphones à 199,00 € TTC avec 0,30 € d'éco-contribution imprime « dont éco-contribution 0,90 € » (3 × 0,30), le TTC restant 597,00 € ; la TVA se calcule sur le prix, une seule fois, ligne par ligne.
- **Tests** : montant vide, nul, positif ; objet d'occasion sans le champ ; un changement de la fiche après une vente qui ne change pas la ligne émise ; un retour partiel qui reprend la part de la ligne ; isolation : la fiche d'un autre établissement introuvable ; navigateur : chaque geste ajouté à la fiche et à la caisse.
- **Vérification de l'isolation** : les colonnes ajoutées, dans des tables déjà contrôlées ; `app:verifier-isolation` inchangé sauf ses colonnes.
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.

#### L95 · Garantie légale de conformité sur le ticket

- **But** : la case « Garantie légale de conformité à mentionner » de la fiche d'un produit et d'un article fabriqué, objet d'occasion compris, recopiée par chaque ligne de vente, figée à l'émission, et son effet sur le ticket et la facture (code de la consommation, D. 211-6).
- **Dépend de** : L17, L20 (contenu signé du ticket), L21, L24.
- **Entrée** : « Clients, produits, fournisseurs », « La fiche d'un produit et d'un article fabriqué, objet d'occasion compris, porte la case « Garantie légale de conformité à mentionner » » ; ce qu'en disent « Documents de vente » et « Caisse et clôtures ».
- **Code existant** : aucune ligne de `cahier/8-reprise-du-code-existant/` ne cite ce lot.
- **Écrans** : E6.1 « Caisse », garantie légale (`E6.1-caisse-garantie-legale`) ; E6.3 fiche de la facture (`E6.3-fiche-garantie-legale`) (`images-module-06/`).
- **Ce que le lot écrit** : la case, décochée par défaut, et sa bulle qui nomme les biens de la liste de la loi ; sa copie figée par chaque ligne ; la mention imprimée sur le ticket et la facture qui portent au moins une telle ligne, dans le contenu signé du ticket.
- **Règles appliquées** : « Clients, produits, fournisseurs » : « La fiche d'un produit et d'un article fabriqué » (§13) ; en renvoi, codées d'abord par un autre lot : `.claude/feuille-de-route.md` §8 ; et ce qui vaut dans chaque lot (1.3).
- **Tests** : case cochée, décochée ; une ligne cochée parmi d'autres ; la case changée après l'émission sans effet sur le document émis ; duplicata identique ; isolation ; navigateur : chaque geste ajouté.
- **Vérification de l'isolation** : colonnes ajoutées dans des tables déjà contrôlées.
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.

#### L96 · Déclinaisons par modèle et remise de fidélité

- **But** : les déclinaisons d'un modèle (taille et couleur, QL2) et la remise de fidélité (QL8).
- **Dépend de** : L17, L19 (inventaire d'ouverture), L21 (`totaux_clients_jour`), L24 (caisse).
- **Entrée** : « Clients, produits, fournisseurs », « Déclinaisons » et « Remise de fidélité » ; les fiches des tables qu'il change (3.2).
- **Code existant** : aucune ligne de `cahier/8-reprise-du-code-existant/` ne cite ce lot.
- **Écrans** : N19.11 « Produits » groupés par modèle, N19.12 « Modèle », N19.13 saisie en grille dans « Nouvelle facture d'achat », N19.14 choix de la déclinaison à la caisse (QL2, `images-module-19/`) ; N6.16 « Remise de fidélité proposée » à la caisse (QL8, `images-module-06/`) ; les pages existantes à changer de la liste QL (`logiciels-comparables/regles/ecrans.md`, partie B).
- **Ce que le lot écrit** :
  - le modèle, qui regroupe les fiches qui ne diffèrent que par leur taille et leur couleur, une fiche par taille et couleur ; chaque déclinaison reste une fiche entière ; le modèle, sans prix, ni stock, ni TVA, archivé et jamais supprimé ; la liste groupée, la recherche, la grille (taille × couleur) d'une facture d'achat, d'un inventaire d'ouverture et d'une fiche de comptage (L78 l'y ajoute), les étiquettes, le choix à la caisse ; une déclinaison suivie ne naît que d'un achat validé, d'un inventaire d'ouverture ou du livre de police ;
  - la remise de fidélité, au forfait : seuil HT et pourcentage, réglage daté de l'établissement ; cumul HT net des avoirs du client identifié, lu dans `totaux_clients_jour` depuis le lendemain de sa dernière vente remisée, à défaut depuis la date d'effet ; la proposition à la caisse et à la nouvelle facture, appliquée d'un geste par qui a l'autorisation des remises ; la marque « Fidélité » ; l'avertissement du seuil de revente à perte et le rappel du prix du livre ; rien sur la fiche du client.
- **Règles appliquées** : « Clients, produits, fournisseurs » : « Déclinaisons » (§15), « Remise de fidélité » (§31) ; en renvoi, codées d'abord par un autre lot : `.claude/feuille-de-route.md` §8 ; « Abonnements, forfait et fonctions » §6 ; « Clients, produits, fournisseurs » §14 ; et ce qui vaut dans chaque lot (1.3).
- **Calculs** : seuil 500,00 € HT, 5 % ; cumul 512,50 € HT depuis le 01/11 : la remise est proposée ; sur un total de 84,00 € TTC, la remise de 5 % se répartit sur les lignes et se calcule une seule fois, ligne par ligne (« Prix et TVA des ventes ») ; cumul 499,99 € : rien proposé.
- **Tests** : nom de modèle en double, à la casse et aux accents près, refusé ; deux fiches de même taille et couleur dans un modèle refusées ; modèle archivé ; grille partiellement remplie ; seuil atteint exactement, à un centime près de part et d'autre ; un avoir qui fait redescendre le cumul ; un compte sans l'autorisation des remises qui ne voit pas le bouton ; isolation : un modèle ou un réglage d'un autre établissement introuvable ; concurrence (groupe `concurrence`) : deux ventes du même client en même temps, une seule remise proposée sur la base du cumul lu ; navigateur : chaque geste de N19.11 à N19.14 et de N6.16.
- **Vérification de l'isolation** : `modeles_produits` et le réglage de la remise, leurs clés composées ; `app:verifier-isolation` mis à jour.
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.

#### L25 · Devis

- **But** : le devis, sa réponse en ligne par le client et sa transformation en facture.
- **Dépend de** : L21.
- **Entrée** : les fiches de ses tables (3.2).
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-facturation.md`, `app-filament.md`, `app-http-console-et-autres.md`, `database.md`, `resources-public-lang.md`, `tests-browser.md`, `tests-feature-2.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 3 fichiers : `ReponseAuDevis.php`, `StatutDevis.php`, `LienDuDevisInvalideException.php` ;
  - reçoit de L01, déjà renommés, 25 fichiers, qu'il garde ensuite tels quels : `ExpirerDevis.php`, `AccepterDevisAction.php`, `CreerDevisAction.php`, `CreerFactureDepuisDevisAction.php`, `EmettreDevisAction.php` et 20 autres ;
  - adapte 10 fichiers : écrans refaits comme la maquette (5 : `DevisResource.php`, `CreateDevis.php`, `EditDevis.php`, `ListDevis.php` et 1 autre) ; tables changées comme `cahier/2` (2 : `2026_10_03_100001_create_devis_table.php`, `2026_10_03_100002_create_lignes_devis_table.php`) ; montants en centimes (2 : `Devis.php`, `LigneDevis.php`) ; fabriques qui passent par les actions (1 : `DevisFactory.php`) ;
  - tests : 10 fichiers de tests existants (10 gardés avec toutes leurs assertions), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** :
  - 006, 032 et 045 « Devis » (`{"v":"m","t":"devis"}`), vus par `hperrin`, `tgirard`, `mjoseph` ;
  - 066 « Créer Devis » (`{"v":"m","g":"MTR","t":"devis","x":"new"}`), vu par `hperrin` ;
  - la page publique `/devis/{jeton}` (lecture, acceptation, refus, rétractation) ; le devis de dépannage à domicile (S147).
- **Tables** : devis, lignes, envois et leurs liens secrets, acceptations (portée établissement).
- **Règles appliquées** : « Documents de vente », « Devis, états », « Transformation d'un devis accepté » ; « Isolation des sociétés et des établissements, lectures permises hors portée », « Devis, avant qu'aucun établissement ne soit ouvert ».
- **Tests** :
  - chaque passage d'état permis, chaque passage refusé ; expiration automatique à l'échéance du calendrier de l'établissement ;
  - dates (G8, « Documents de vente », « Devis, états ») : une date de validité, ou une date prévue de la livraison ou de la prestation (début comme fin), antérieure au jour de la saisie au calendrier de l'établissement est refusée avec un message clair ; la date d'hier refusée, celle du jour acceptée, à la saisie (attribut `min` du champ, sans appel au serveur) et par une requête forgée au serveur ; à 2 h UTC le 04/12, le 03/12 est refusé à Lyon et accepté à Fort-de-France ; une facture n'a pas ce refus ; en navigateur, comme `maquette/tests/devis-dates.js` ;
  - lien : valable jusqu'à la fin de la validité, caduc dès la réponse, la modification ou un nouvel envoi ; un second envoi du formulaire montre la confirmation, jamais « Ce lien n'est plus valable » ;
  - acceptation : cadre « Bon pour accord » avec « Accepté en ligne », date, heure, nom, référence ACC- et début de l'empreinte, jamais l'adresse IP ;
  - particulier : droit de rétractation de quatorze jours et formulaire ; professionnel : rien de cela ;
  - transformation : une seule fois, par un compte autorisé à vendre ; « Établie d'après le devis n° … » ; aucun stock réservé ;
  - isolation : la page publique ne révèle rien d'autre que ce devis ; un jeton d'un autre établissement ne mène à rien ;
  - concurrence : deux acceptations en même temps n'en enregistrent qu'une ; deux transformations, une seule facture ;
  - navigateur : chaque geste de 006, 032, 045, 066 et de la page publique.
- **Partage avec les autres lots** : le devis signé hors de l'établissement, ses sept jours et la rétractation sont dans L97.
- **Fait** : CI verte.

#### L26 · Clôtures du mois et de l'exercice, archives et attestation

- **But** : la fin de la caisse sécurisée (étape 3) : clôtures mensuelles et d'exercice avec totaux perpétuels, archives signées, attestation de l'éditeur.
- **Dépend de** : L24.
- **Entrée** : les fiches de ses tables (3.2).
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-facturation.md`, `app-domain-tenancy.md`, `app-http-console-et-autres.md`, `database.md`, `tests-feature-1.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 3 fichiers : `ChangerLaFinDExercice.php`, `OrganeDeLaDecision.php`, `ChangementFinExercice.php` ;
  - reçoit de L01, déjà renommés, 5 fichiers, qu'il garde ensuite tels quels : `RetirerUnTicketZNonSigne.php`, `RetirerUnTicketZNonSigneAction.php`, `TicketZNonSigneException.php`, `ChangerFinExerciceAction.php`, `2026_10_02_100016_create_changements_fin_exercice_table.php` ;
  - adapte 1 fichier : règles nouvelles (1 : `DiagnostiquerCaisseSecurisee.php`) ;
  - tests : 2 fichiers de tests existants (2 gardés avec toutes leurs assertions), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tables nouvelles `clotures_periodes`, `archives_fiscales`, les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** : la liste et la fiche des clôtures mensuelle et d'exercice dans 011 et 050, avec le téléchargement de l'archive signée (S147) ; l'attestation de l'établissement et son volet 2 ; le résultat de « Vérifier la signature » sur la fiche d'une clôture du mois, intacte ou rupture trouvée (`images-module-06/` N6.5-fiche-d-un-mois-signature-intacte, N6.5-fiche-d-un-mois-rupture-trouvee).
- **Ce que le lot écrit** :
  - clôtures du mois et de l'exercice calculées depuis le registre, avec les grands totaux perpétuels ;
  - archives signées, qui embarquent la tête des chaînes du journal d'audit ; export indépendant du moteur de base ;
  - justificatifs et duplicatas produits depuis le contenu signé ;
  - fermeture temporaire, réouverture, fermeture définitive (clôtures et archive finales), résiliation de la société ;
  - rattrapage d'une clôture d'exercice dont la date est passée ; changement légal de la date de clôture par la procédure de l'éditeur (commande `editeur:changer-fin-exercice`, écran en L84) ;
  - retrait d'un ticket Z non signé par la procédure de l'éditeur (commande `editeur:retirer-ticket-z`) ;
  - `caisse:diagnostiquer` : fuseau de la base en UTC, horloge du serveur à l'heure (NTP), clé présente, chaînes saines ;
  - l'attestation de l'éditeur par établissement, son volet 2 signé dans l'application par le propriétaire qui a validé la société par le code du courrier, ou à la main.
- **Règles appliquées** : « Caisse et clôtures », « Exercice », « Fermeture, réouverture, résiliation », « Conservation et effacements », « Attestation », « Ticket Z » (troisième sous-puce) ; « Comptes et équipe » ; S17.
- **Calculs** : les totaux d'un mois sont la somme des clôtures du jour du mois ; les grands totaux perpétuels après une clôture sont ceux de la précédente plus ce qu'elle compte.
- **Cas de référence** : famille `cloture` (mois et exercice).
- **Tests** :
  - clôture du mois au dernier minuit du mois du calendrier de l'établissement ; clôture de l'exercice au jour civil commun de la société ;
  - exercice raccourci seulement, terminé le dernier jour d'un mois ; jamais un exercice clos touché ;
  - réouverture : même registre, mêmes séries, mêmes grands totaux ;
  - archive : sa signature vérifiée ; une archive altérée est refusée ;
  - ticket Z non produit par sa clôture : la clôture s'arrête et l'éditeur est prévenu ; la procédure de l'éditeur le retire sur pièces, inscrite au journal d'audit et au journal des événements de l'établissement, puis le vrai ticket Z est produit ; toute autre suppression d'un ticket Z est refusée par la base (`clotures_caisse_ajout_seul_delete`, dont c'est la seule exception, G5) ;
  - isolation : une archive ne contient que son établissement ;
  - concurrence : la clôture automatique et un bouton en même temps ne font qu'une clôture ;
  - « Vérifier la signature » d'une clôture du mois ou de l'exercice, pour qui lit sa fiche : PILIQI recalcule l'empreinte, vérifie la signature et le chaînage à la clôture précédente ; intacte, rien ne s'écrit et l'écran dit « Signature vérifiée le JJ/MM/AAAA à HH:MM : intacte. » ; une rupture écrit sa seule alerte, qui prévient aussi l'éditeur ; la clôture ne se modifie ni ne se supprime ; une clôture d'un autre établissement jamais lue (« Caisse et clôtures », QW15-2, décision de Claude, option recommandée) ;
  - navigateur : chaque geste ajouté à 011 et 050, dont « Vérifier la signature », intacte et rupture trouvée.
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.

#### L27 · Envois et relances

- **But** : envoyer devis, factures, avoirs et reçus par e-mail ; relancer les factures impayées.
- **Dépend de** : L25, L26, L08.
- **Entrée** : les fiches de ses tables (3.2).
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-facturation.md`, `app-filament.md`, `app-http-console-et-autres.md`, `database.md`, `resources-public-lang.md`, `tests-browser.md`, `tests-feature-2.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 2 fichiers : `EstEnvoyeParEmail.php`, `StatutEnvoi.php` ;
  - reçoit de L01, déjà renommés, 12 fichiers, qu'il garde ensuite tels quels : `MarquerFacturesEnRetard.php`, `RelancerFacturesImpayees.php`, `EnvoyerDocumentAction.php`, `DocumentEnvoyable.php`, `NatureEnvoi.php` et 7 autres ;
  - adapte 3 fichiers : écrans refaits comme la maquette (1 : `ParametresRelances.php`) ; tables changées comme `cahier/2` (1 : `2026_10_13_100002_create_envois_documents_table.php`) ; fabriques qui passent par les actions (1 : `EnvoiDocumentFactory.php`) ;
  - tests : 12 fichiers de tests existants (12 gardés avec toutes leurs assertions), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** : 027 et 065 « Relances » (`{"v":"m","t":"prel"}`), vus par `hperrin` et `mjoseph` ; « Envoyer par e-mail » et « Relancer » sur les fiches ; « Voir le message envoyé » d'un envoi de la fiche, ici un reçu de paiement (`images-module-1d/` images-module-23-E23.1-message-envoye-recu-de-paiement).
- **Règles appliquées** : « E-mails, journal d'audit, téléchargements, fichiers reçus », « E-mails », « Les relances partent dans l'ordre », « Les relances automatiques ne partent qu'aux clients professionnels » ; « Clients, produits, fournisseurs », « Les relances automatiques ne partent qu'aux clients professionnels » et ses sous-puces ; « Comptes et équipe », « Un e-mail demandé par une personne » ; « Paiements et avoirs, demandes répétées », « Demandes répétées » (l'envoi porte un jeton).
- **Tests** :
  - relances dans l'ordre, pas avant leur délai, une par jour au plus ;
  - particulier : relance automatique seulement si « Relancer aussi les particuliers » est coché ; jamais de pénalités ni d'indemnité de 40 € ; client comptoir jamais relancé, même par une requête forgée ;
  - limites d'envoi (L08) ;
  - un e-mail ne part que si la personne a encore le droit au moment de l'envoi ;
  - isolation : une relance ne part jamais vers un client d'un autre établissement ;
  - concurrence : deux envois au même jeton, un seul e-mail ;
  - « Voir le message envoyé » montre ce que garde l'envoi : destinataire, objet, message, instant, membre, PDF joint et son empreinte SHA-256, identifiant du message chez le fournisseur d'e-mails et état de remise ; un reçu de paiement part toujours, même au client qui préfère ses factures sur papier, numéroté sur la série RP ; un envoi d'un autre établissement jamais lu (« E-mails, journal d'audit, téléchargements, fichiers reçus » ; « Caisse et clôtures ») ;
  - navigateur : chaque geste de 027, 065 et des boutons d'envoi, dont « Voir le message envoyé ».
- **Fait** : CI verte.

#### L97 · Devis signé hors de l'établissement et rétractation

- **But** : le devis signé hors de l'établissement à un particulier (code de la consommation, L. 221-1 et suivants) : son formulaire de rétractation, la rétractation reçue en ligne ou notée, le délai de sept jours avant tout paiement et l'intervention urgente ; la rétractation d'un devis accepté et ses suites sur la facture et l'avoir.
- **Dépend de** : L22 (paiements), L23 (avoirs), L25 (devis), L27 (envois).
- **Entrée** : « Devis », « Devis signé hors de l'établissement » ; « Activités et limites connues » (signature électronique qualifiée, autres exceptions aux sept jours : limites connues, non codées) ; ce que « Paiements et avoirs, demandes répétées » dit du paiement avant sept jours.
- **Code existant** : ce que L25 a repris du devis existant ; aucune autre ligne de `cahier/8-reprise-du-code-existant/` ne cite ce lot.
- **Écrans** : E7.1 (`E7.1-devis-etat-retracte`, `E7.1-devis-filtres-retracte-et-hors-etablissement`), E7.2 (`E7.2-devis-noter-une-retractation`, `E7.2-devis-retractation-en-ligne-recue`, `E7.2-fiche-devis-accepte-retractation`, `E7.2-fiche-devis-retracte`), E7.3 (`E7.3-creer-devis-signe-hors-de-l-etablissement`, `E7.3-creer-devis-intervention-urgente`, `E7.3-creer-devis-pas-de-droit-de-retractation`), E7.6 (`E7.6-facture-encaisser-refuse-sept-jours`, `E7.6-facture-encaisser-intervention-urgente`, `E7.6-fiche-facture-devis-signe-hors-etablissement`), E7.7 (`E7.7-fiche-avoir-retractation`) (`images-module-07/`).
- **Ce que le lot écrit** : la case « Signé hors de l'établissement » d'un devis à un particulier, figée à l'émission, et ses mentions ; le formulaire de rétractation joint ; la rétractation reçue par le lien du devis ou notée par l'établissement, datée, au journal d'audit ; l'état « Rétracté » ; le refus de tout encaissement avant le huitième jour, sauf la case « Intervention urgente demandée par le client », avec le message de la règle ; la suite d'une rétractation sur une facture déjà émise (avoir, remboursement noté) ; L82 reprend la même règle pour le lien de paiement.
- **Règles appliquées** : « Activités et limites connues » : « signature électronique qualifiée d'un devis » (§18) ; « Devis » : « Devis signé hors de l'établissement » (§7) ; en renvoi, codées d'abord par un autre lot : `.claude/feuille-de-route.md` §8 ; « Demandes répétées » §3 ; « Devis » §3 ; et ce qui vaut dans chaque lot (1.3).
- **Calculs** : devis signé le 03/12 : aucun paiement jusqu'à la fin du septième jour qui suit la signature, le 10/12, au calendrier de l'établissement ; permis le 11/12 ; délai de rétractation : quatorze jours après l'acceptation ou, pour un bien, après la date de livraison de la facture née du devis, reporté au jour ouvrable suivant du territoire (L. 221-18 et L. 221-19).
- **Tests** : à un professionnel, aucune de ces règles ; le septième jour refusé, le huitième permis, à 23:59 et à 00:00 ; intervention urgente permise dès l'émission ; rétractation le dernier jour du délai acceptée, le lendemain refusée, et un dernier jour qui tombe un dimanche ou un jour férié du territoire reporté ; rétractation d'un devis déjà transformé ; isolation : le lien d'un devis d'un autre établissement rend la même page introuvable ; concurrence (groupe `concurrence`) : rétractation en ligne et encaissement en même temps ; navigateur : chaque geste des écrans cités.
- **Vérification de l'isolation** : colonnes et lignes ajoutées aux tables du devis ; `app:verifier-isolation` mis à jour.
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.

#### L98 · Factures répétées et bon de livraison

- **But** : le modèle répété qui prépare, à chaque date prévue, le brouillon d'une facture qui revient, que l'établissement relit puis émet (QL1) ; le bon de livraison imprimé depuis une facture émise ou un devis accepté (QL7).
- **Dépend de** : L21 (factures), L25 (devis), L27 (envois), L13 (clients).
- **Entrée** : « Documents de vente », « Factures répétées » et « Bon de livraison » ; les fiches de ses tables (3.2).
- **Code existant** : aucune ligne de `cahier/8-reprise-du-code-existant/` ne cite ce lot.
- **Écrans** : N6.13 « Modèles répétés », onglet de « Factures » ; N6.14 « Modèle répété » ; N6.15 « À émettre » (QL1, `images-module-06/`) ; N7.12 « Imprimer un bon de livraison » ; N7.13 « Bon de livraison » imprimé (QL7, `images-module-07/`).
- **Ce que le lot écrit** :
  - le modèle répété (client identifié, jamais le client comptoir ; lignes ; rythme ; prochaine date), la tâche du calendrier de l'établissement qui prépare le brouillon à sa date, au nom de l'auteur du modèle, calculé une seule fois à son émission ; la liste « À émettre » ; aucune facture émise d'elle-même ; la période échue qui finit la veille de sa date prévue ;
  - le bon de livraison imprimé par le navigateur, sans appel au serveur : établissement, client et adresse, numéro et date du document d'origine, lignes de biens et quantités sans prix, chaque quantité modifiable jusqu'à celle du document ; ni numéro, ni valeur de facture, rien de gardé.
- **Règles appliquées** : « Demandes répétées » : « Portent aussi chacun leur jeton unique » (§20) ; « Documents de vente » : « Factures répétées » (§16), « Bon de livraison » (§19) ; en renvoi, codées d'abord par un autre lot : `.claude/feuille-de-route.md` §8 ; « Abonnements, forfait et fonctions » §6 ; et ce qui vaut dans chaque lot (1.3).
- **Calculs** : modèle mensuel au 03 : brouillon le 03/12 pour la période du 03/12 au 02/01 ; le brouillon se calcule à son émission, aux taux en vigueur ce jour-là.
- **Tests** : rythme mensuel le 31 (mois de 30 et de 28 jours) ; brouillon jamais émis seul ; client archivé ; modèle d'un autre établissement introuvable ; bon de livraison depuis une facture sans bien (bouton absent), quantité au-delà refusée à l'écran ; aucun appel au serveur à l'impression ; concurrence (groupe `concurrence`) : la tâche lancée deux fois le même jour ne prépare qu'un brouillon ; navigateur : chaque geste de N6.13 à N6.15, N7.12 et N7.13.
- **Vérification de l'isolation** : les tables du modèle répété, leurs clés composées (client de l'établissement) ; la tâche filtrée par établissement ; `app:verifier-isolation` mis à jour.
- **Fait** : CI verte.

#### L93 · Commandes aux fournisseurs

- **But** : la commande au fournisseur d'un établissement « Revente d'articles » (QL4) : brouillon, envoi numéroté, PDF, e-mail, états selon les quantités que reprennent les achats validés, « Reprendre une commande » dans une facture d'achat et « Proposer depuis le stock bas ».
- **Dépend de** : L14 (fournisseurs de la société), L17 (achats, produits, stock), L19, L21 (`totaux_produits_jour`), L27 (envoi par e-mail).
- **Entrée** : « Achats et stock », « Commande au fournisseur » ; les fiches de ses tables (3.2) ; la série « BC » de l'établissement et de l'année.
- **Code existant** : aucune ligne de `cahier/8-reprise-du-code-existant/` ne cite ce lot ; le champ du n° du bon de commande d'un achat vient de L79.
- **Écrans** : N5.11 « Commandes », onglet de « Factures d'achat » ; N5.12 « Nouvelle commande » ; N5.13 « Proposer depuis le stock bas » ; N5.14 « Commande » (fiche, envoi, PDF) ; N5.15 « Reprendre une commande » (étude des logiciels comparables, QL4, `images-module-05/`).
- **Ce que le lot écrit** :
  - la commande, préparée par qui peut créer une facture d'achat : fournisseur de la société, lignes de produits ou libres, quantités entières, PU HT indicatif ; brouillon, envoyée, reçue en partie, reçue, annulée ; ni stock, ni TVA, ni écriture, ni total ;
  - l'envoi, refusé pour un fournisseur archivé, qui donne le numéro de la série « BC » sous le verrou de la série, garde le PDF dix ans et part par e-mail (plafonds de L08), sous son jeton ;
  - « Reprendre une commande » : une nouvelle facture d'achat remplie de ses lignes non reçues, le numéro recopié dans le champ du bon de commande ; l'état suit les quantités des achats validés, jamais celles d'un brouillon ;
  - « Proposer depuis le stock bas », au forfait : pour chaque produit suivi, ni archivé ni d'occasion, dont ce fournisseur est celui du dernier achat validé, ventes des 28 jours qui finissent la veille lues dans `totaux_produits_jour`, plus le seuil, moins le stock et les quantités commandées non reçues, si c'est positif.
- **Règles appliquées** : « Achats et stock » : « Commande au fournisseur » (§28) ; en renvoi, codées d'abord par un autre lot : `.claude/feuille-de-route.md` §8 ; « Abonnements, forfait et fonctions » §6 ; et ce qui vaut dans chaque lot (1.3).
- **Calculs** : ventes des 28 jours 26, seuil 3, stock 1, commandé non reçu 0 : 26 + 3 − 1 − 0 = 28 proposés ; commandé non reçu 30 : rien proposé.
- **Tests** : permis et refusés selon l'autorisation et l'activité « Revente d'articles » ; fournisseur archivé refusé à l'envoi ; numéro continu, sans trou, d'une année à la suivante (« BC » de l'année) ; reprise partielle puis complète (états) ; un brouillon d'achat qui ne change pas l'état ; la proposition à 27, 28 et 29 jours de ventes ; isolation : une commande d'un autre établissement ou d'une autre société introuvable par son uuid, un fournisseur d'une autre société refusé ; concurrence (groupe `concurrence`) : deux envois en même temps (un seul numéro par commande, deux commandes deux numéros) ; navigateur : chaque geste de N5.11 à N5.15.
- **Vérification de l'isolation** : `commandes_fournisseur`, `lignes_commande_fournisseur`, leurs clés composées vers l'établissement et vers le fournisseur de la société ; `app:verifier-isolation` mis à jour.
- **Fait** : CI verte.

#### L28 · Téléchargement des documents par période

- **But** : préparer en arrière-plan un fichier des documents d'une période, pour qui en a la case.
- **Dépend de** : L26, L18.
- **Entrée** : les fiches de ses tables (3.2).
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-facturation.md`, `app-domain-tenancy.md`, `app-filament.md`, `app-http-console-et-autres.md`, `database.md`, `resources-public-lang.md`, `tests-browser.md`, `tests-feature-2.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 5 fichiers : `FormatDuTelechargement.php`, `OrigineDesAchats.php`, `AucunePieceDeChargeAServirException.php`, `StatutDuTelechargement.php`, `indisponible.blade.php` ;
  - reçoit de L01, déjà renommés, 13 fichiers, qu'il garde ensuite tels quels : `EffacerTelechargementsDeDocuments.php`, `TypeDeDocumentTelechargeable.php`, `ArchiveDesDocuments.php`, `ChoixDesCharges.php`, `DocumentTrouve.php` et 8 autres ;
  - adapte 6 fichiers : règles nouvelles (2 : `TelechargementDeDocuments.php`, `vos-telechargements.blade.php`) ; écrans refaits comme la maquette (3 : `TelechargerLesDocuments.php`, `TelechargerLesDocuments.php`, `VosTelechargements.php`) ; tables changées comme `cahier/2` (1 : `2026_10_14_100006_create_telechargements_documents_table.php`) ;
  - tests : 5 fichiers de tests existants (5 gardés avec toutes leurs assertions), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** :
  - 014 et 053 « Télécharger les documents » (`{"v":"m","t":"dl"}`), vus par `hperrin` et `mjoseph`, s'ils ont la case ;
  - 108 « Télécharger les documents » de la société (`{"v":"s","t":"dl"}`), vu par `nlebrun`, `shaddad`, `lfontaine`, `jmasson`, `cferrand`, `lferrand`.
- **Règles appliquées** : « E-mails, journal d'audit, téléchargements, fichiers reçus », « Téléchargement des documents par période » et ses sous-puces ; « Isolation, suite : lectures permises dans l'espace de la société », « Téléchargement des documents par période » ; « Caisse et clôtures », « Conservation et effacements » (fichier effacé 7 jours après la demande) ; S133 (la case ne vient que du propriétaire) ; S162 (exports CSV : trace et désamorçage des formules).
- **Tests** :
  - chacun ne reçoit que les documents qu'il peut voir ; chaque téléchargement au journal d'audit ;
  - la liste se relit d'elle-même tant qu'un fichier se prépare, puis s'arrête ;
  - effacement au 7e jour, pas au 6e ;
  - une cellule qui commence par `=`, `+`, `-` ou `@` est désamorcée ;
  - isolation : un administrateur d'une sélection ne reçoit aucun document hors de sa portée ;
  - navigateur : chaque geste de 014, 053, 108.
- **Types d'activité (TA)** : le livre des recettes et le registre des achats du micro-entrepreneur, produits par PILIQI depuis ses ventes et ses achats, par période, en PDF et en tableur (TA, D12) ; l'état de la taxe de séjour vient en L31. Entrée : « E-mails, journal d'audit, téléchargements, fichiers reçus » complété (TA, partie 7.2). Écrans « « Livre des recettes » et « Registre des achats » parmi les types de « Télécharger les documents » (TA, partie 7.1) » : aucune règle ne met les deux livres parmi les types de « Télécharger les documents », dont la liste est fermée (« E-mails, journal d'audit, téléchargements, fichiers reçus ») : ils se lisent par période dans la comptabilité, où ils sont dessinés ; les deux livres sont dessinés : `images-module-11/` (N11.13, C11.6).
- **Fait** : CI verte.

#### L29 · Tableau de bord de l'établissement

- **But** : le tableau de bord de chaque établissement, son « À faire », son « À surveiller », ses chiffres clés et ses vingt graphiques.
- **Dépend de** : L19, L24, L25, L27.
- **Entrée** : les fiches de ses tables (3.2).
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-caisse-charges-tableau.md`, `app-domain-facturation.md`, `app-domain-tenancy.md`, `app-filament.md`, `database.md`, `resources-public-lang.md`, `tests-browser.md`, `tests-feature-2.md`, `tests-unit-et-appuis.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 10 fichiers : `TypeDeGraphique.php`, `PreferencesDuTableauDeBord.php`, `PreferencesDesGraphiques.php`, `CarteDuTableauDeBord.php`, `DessinDeLEcartDesPrixDAchat.php` et 5 autres ;
  - reçoit de L01, déjà renommés, 25 fichiers, qu'il garde ensuite tels quels : `ChiffreDAffaires.php`, `Graphique.php`, `PeriodeDuTableauDeBord.php`, `SourceDesGraphiques.php`, `AchatsDuTableauDeBord.php` et 20 autres ;
  - adapte 17 fichiers : règles nouvelles (9 : `EcranDuTableauDeBord.php`, `PerimetreDesGraphiques.php`, `TableauDeBordDeLaSociete.php`, `FicheDuClient.php` et 5 autres) ; écrans refaits comme la maquette (4 : `AFaireApercu.php`, `BienvenueApercu.php`, `FacturesApercu.php`, `GraphiquesDuMagasin.php`) ; tables changées comme `cahier/2` (1 : `2026_10_14_100009_create_preferences_tableau_de_bord_table.php`) ; montants en centimes (2 : `CalculDesSeries.php`, `EcritureDesEcarts.php`) ; renvois aux fichiers retirés ou remplacés (2 : `ClientDuCabinetResource.php`, `GrilleDesGraphiques.php`) ;
  - retire 2 fichiers, ce que « Cabinets d'expertise comptable » condamne (ni le cabinet ni l'expert-comptable déclaré ne voient les graphiques ni les chiffres clés de leur client) : `GraphiquesDuClient.php`, `graphiques-du-client.blade.php` ;
  - tests : 33 fichiers de tests existants (28 gardés avec toutes leurs assertions, 5 adaptés comme le dit leur ligne, jamais affaiblis), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** : 001, 028 et 040 « Tableau de bord » (`{"v":"m","t":"dash"}`), vus par `hperrin`, `tgirard`, `mjoseph`.
- **Ce que le lot écrit** : au-dessus, les nouveautés de la maquette (Aujourd'hui avec le TTC en premier, raccourcis, dernières ventes, stock à surveiller) ; puis les quatre chiffres clés du mois, les filtres, « À faire » et « À surveiller » avec toutes leurs entrées, les vingt graphiques (S153) ; « Voir les chiffres » se lit à l'écran, sans export (« Vendeurs et tableau de bord », « Rapports exportables », S260).
- **Règles appliquées** : « Vendeurs et tableau de bord » en entier ; « Isolation, suite : lectures permises dans l'espace de la société », « Chiffres clés et graphiques du tableau de bord » ; S93 ; S153 ; S155 ; Q3 (ni le cabinet ni l'expert-comptable déclaré ne voient de graphiques).
- **Calculs** : chiffre d'affaires net des avoirs, en HT avec le TTC à côté, par somme des montants enregistrés en centimes.
- **Tests** :
  - chaque entrée de « À faire » et de « À surveiller », pour chaque rôle ; un clic mène à la fiche ou à la liste filtrée exacte ;
  - le propriétaire n'a les ventes qu'à surveiller ; le vendeur voit « Mes ventes » ;
  - graphiques : visibles seulement avec la case « voir les graphiques » ; choisir un mois, déplier, replier, ouvrir « Voir les chiffres », changer de forme, de période, de découpage, d'établissement ou de comparaison, cumuler, ajouter la tendance, cliquer sur une barre puis « Revenir » : zéro requête, la préférence s'enregistrant en arrière-plan ; par trimestre et par année, exercice décalé compris ; années vides du début cachées, une année vide au milieu à 0 ; dix années au plus ; écart « – » quand l'année précédente vaut 0 ; tendance sans point pour les deux premières périodes ; « Ventes par vendeur » d'un établissement dont la personne ne voit pas tous les documents absentes ; cartes du départ d'une société, d'un établissement et de la démonstration ; changer l'ordre ou retirer un graphique : préférence retenue ;
  - « Voir les chiffres » : aucun bouton d'export, et aucune route qui exporte un graphique, en CSV, en XLSX ou autrement, vérifié sur la liste des routes (« Vendeurs et tableau de bord », « Rapports exportables », S260) ;
  - isolation : aucun chiffre d'un autre établissement ; montants agrégés seulement là où la lecture permise le dit ;
  - navigateur : chaque geste de 001, 028, 040.
- **Types d'activité (TA)** : les ventes du propriétaire qui vend comptent au tableau « Vendeurs » (TA, partie 6.4). Entrée : « Vendeurs et tableau de bord » réécrit (TA, partie 7.2).
- **Fait** : CI verte.

#### L30 · Restauration

- **But** : la case « Restauration » d'un établissement : « Sur place » ou « À emporter » sur chaque vente, deux taux par article (TA, D4).
- **Dépend de** : L17, L24.
- **Entrée** : TA, D4 et parties 3.2 et 7.2, reporté dans « Prix et TVA des ventes » et « Clients, produits, fournisseurs » (deux taux en restauration) ; les fiches des tables qu'il change (3.2).
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L30) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : le choix « Sur place / À emporter » sur l'écran de la caisse et dans « Créer Facture » d'un établissement « Restauration » ; les deux taux sur la fiche d'un article et dans « Nouvel article fabriqué » (L17). Dessinés depuis : `images-module-08/` (E8.1, N8.12, E8.3) ; `images-module-05/` (N5.1).
- **Tables** : `produits` et les lignes de ticket et de facture, colonnes de TA, partie 7.3 (portée établissement).
- **Ce que le lot écrit** :
  - dans un établissement « Restauration », chaque ticket et chaque facture porte « Sur place » ou « À emporter » ;
  - chaque article d'un tel établissement a deux taux ; PILIQI propose 10 % sur place pour tout plat et toute boisson sans alcool, 20 % pour toute boisson alcoolisée ; à emporter, 10 % pour un plat ou une boisson à consommer tout de suite, 5,5 % pour un produit alimentaire qui se conserve, 20 % pour l'alcool ; la société les confirme ;
  - la ligne prend le taux du choix fait sur la vente, puis se calcule par L16.
- **Gardes en base** : `mode_consommation` exigé dans un établissement « Restauration », refusé ailleurs (TA, partie 7.3).
- **Règles appliquées** : TA, D4, une fois reporté ; « Prix et TVA des ventes », « Calcul d'une vente ».
- **Calculs** (TA, D4, en centimes) :
  - un menu de 2 500 sur place à 10 % : TVA 227, HT 2 273 ;
  - un pichet de vin de 1 200 à 20 % : TVA 200, HT 1 000 ;
  - un sandwich de 600 à emporter, à consommer tout de suite, à 10 % : TVA 55, HT 545 ;
  - un paquet de biscuits de 300 à emporter à 5,5 % : TVA 16, HT 284.
- **Cas de référence** : famille `vente` (chaque exemple ci-dessus).
- **Tests** :
  - vente sans choix refusée dans un établissement « Restauration » ; choix refusé ailleurs ;
  - le taux suit le choix ; changer le choix avant l'émission recalcule dans la page (zéro requête) ;
  - un article sans taux à emporter refusé dans un tel établissement ;
  - isolation : un article et sa vente d'un établissement n'existent pas pour un autre ;
  - concurrence : deux émissions au même jeton ne font qu'un ticket ;
  - navigateur : chaque geste du choix et des deux taux.
- **Vérification de l'isolation** : les colonnes nouvelles entrent dans les contrôles des tables existantes.
- **Marques** : Écrans « deux taux, sur place et à emporter, sur la fiche d'un produit d'un établissement « Restauration » et à sa création depuis la ligne d'achat (TA, partie 7.1) » : les taux sur place et à emporter, proposés par PILIQI et confirmés, sont dessinés sur la fiche d'un article d'un établissement « Restauration » (`images-module-05/` N5.1) ; la fiche d'un produit et sa création depuis la ligne d'achat prennent les mêmes champs (« Clients, produits, fournisseurs », « chaque produit et chaque article fabriqué ») ; le choix « Sur place / À emporter » et les deux taux d'un article fabriqué sont dessinés : `images-module-08/` (E8.1, N8.12, E8.3) ; `images-module-05/` (N5.1).
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.

#### L31 · Hébergement et taxe de séjour

- **But** : la case « Hébergement » d'un établissement : les nuitées et la taxe de séjour au réel, avec ses tarifs, ses états et ses reversements (TA, D5).
- **Dépend de** : L30, L21, L24, L28.
- **Entrée** : TA, D5 et partie 7.2, reporté dans « Hébergement, chantiers et location » (ligne de taxe de séjour, état et reversement), « Caisse et clôtures » (taxe de séjour montrée à part dans la clôture) et « E-mails, journal d'audit, téléchargements, fichiers reçus » (état de la taxe de séjour dans les téléchargements) ; les autorisations de saisir les tarifs et de reverser, écrites dans « Comptes et équipe » avec ce report ; les fiches de ses tables (3.2).
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L31) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : « Taxe de séjour » de l'établissement (tarifs par catégorie et par période, taxe collectée par jour, états et reversements) ; la nuitée dans 067 « Créer Facture ». Dessinés depuis : `images-module-08/` (N8.1, E8.9, E8.3, N8.2).
- **Tables** : `tarifs_taxe_sejour`, `taxes_sejour`, `etats_taxe_sejour` (portée établissement).
- **Ce que le lot écrit** :
  - la nuitée, au taux de 10 % ; le petit-déjeuner suit la restauration (L30) ;
  - la taxe de séjour au réel : le tarif voté par la commune ou l'intercommunalité pour la catégorie de l'établissement, additionnels compris, par personne et par nuit ; une ligne « Taxe de séjour » à part sur chaque facture ou ticket d'hébergement, hors TVA et hors chiffre d'affaires, calculée sur les personnes non exonérées, chaque exonération avec son motif (mineurs, saisonniers employés dans la commune, hébergement d'urgence ou relogement temporaire, loyer sous le montant fixé par la commune) ;
  - au forfait : rien sur la facture, la taxe est une charge de l'établissement (L34) ;
  - l'état de la période, son total et son reversement, avec la date et la référence ;
  - la fiche individuelle de police reste hors de PILIQI, limite dite à la création d'un établissement « Hébergement ».
- **Gardes en base** : les périodes d'un tarif ne se chevauchent pas dans une catégorie ; une taxe de séjour désigne une facture ou un ticket de son établissement par une clé composée, et son état par (`etablissement_id`, `etat_id`) ; un état reversé ne change plus.
- **Règles appliquées** : TA, D5, une fois reporté ; « Caisse et clôtures », « Contenu d'une clôture » ; « Prix et TVA des ventes », « Calcul d'une vente ».
- **Calculs** (TA, D5, en centimes) : deux adultes et un enfant, trois nuits à 8 000 TTC : chambre 24 000 TTC à 10 %, TVA 2 182, HT 21 818 ; tarif voté de 90 et 10 % départemental : 99 par adulte et par nuit ; taxe de séjour 2 × 3 × 99 = 594, l'enfant exonéré ; total à payer 24 594, dont 594 collectés pour la commune.
- **Cas de référence** : famille `taxe_sejour` (l'exemple ci-dessus, et un cas par motif d'exonération).
- **Tests** :
  - le tarif du jour de la nuitée, la veille et le lendemain d'un changement de période ;
  - chaque motif d'exonération ; aucune personne non exonérée : aucune ligne ;
  - la ligne n'a pas de TVA et n'entre pas dans le chiffre d'affaires ; la clôture la montre à part ;
  - au forfait, aucune ligne ;
  - un état reversé ne se modifie plus ; un tarif qui chevauche refusé par la base ;
  - isolation : un tarif, une taxe, un état d'un établissement n'existent pas pour un autre ;
  - concurrence : deux reversements du même état en même temps n'en font qu'un ;
  - navigateur : chaque geste de « Taxe de séjour » et de la nuitée ; filtrer les jours déjà chargés (zéro requête).
- **Vérification de l'isolation** : les trois tables, leurs clés composées et la garde des périodes.
- **Marques** : Écrans « « Taxe de séjour » et la nuitée dans « Créer Facture » (TA, partie 7.1) » : dessinés et acceptés (décision de l'éditeur) : `images-module-08/` (N8.1, E8.9, E8.3, N8.2).
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse et par le relecteur de l'isolation.

#### L99 · Réservation non honorée

- **But** : « Facturer la réservation non honorée » dans un établissement « Hébergement » ou « Restauration » : la somme gardée quand le client ne vient pas ou annule hors délai est le prix de la prestation réservée, jamais une indemnité (BOI-TVA-BASE-10-10-50, § 260).
- **Dépend de** : L21, L22 (acomptes), L25 (devis), L30 (Restauration), L31 (Hébergement).
- **Entrée** : « Hébergement, chantiers et location », « Réservation non honorée » et ses points.
- **Code existant** : aucune ligne de `cahier/8-reprise-du-code-existant/` ne cite ce lot.
- **Écrans** : E8.3 « Facture », réservation non honorée (`E8.3-facture-reservation-non-honoree`, `images-module-08/`).
- **Ce que le lot écrit** : le geste depuis un devis, un acompte ou sans eux, qui émet une facture de la prestation réservée ; les acomptes qui s'y déduisent comme sur toute facture finale, l'acompte en trop qui donne un avoir d'acompte ; aucune ligne « Taxe de séjour », aucun séjour à l'état ; aucune arrhes.
- **Règles appliquées** : « Hébergement, chantiers et location » : « Réservation non honorée » (§8), « « Facturer la réservation non honorée » » (§9), « Ses acomptes s'y déduisent comme sur toute facture finale » (§10), « Elle ne porte aucune ligne « Taxe de séjour … » (§11), « PILIQI ne reçoit pas d'arrhes » (§12) ; en renvoi, codées d'abord par un autre lot : `.claude/feuille-de-route.md` §8 ; « Demandes répétées » §4 ; et ce qui vaut dans chaque lot (1.3).
- **Calculs** : nuitée réservée 120,00 € TTC à 10 %, acompte de 50,00 € : facture de 120,00 € TTC (TVA 10,91 €), reste dû 70,00 € ; acompte de 150,00 € : avoir d'acompte de 30,00 €.
- **Tests** : permis dans « Hébergement » et « Restauration », refusé ailleurs ; avec et sans devis et acompte ; aucune taxe de séjour ; isolation ; concurrence (groupe `concurrence`) : deux clics « Facturer » en même temps, une seule facture ; navigateur : chaque geste.
- **Vérification de l'isolation** : aucune table nouvelle ; les documents émis, dans leurs tables contrôlées.
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.

#### L32 · Chantiers

- **But** : la case « Chantiers » d'un établissement : chantiers, factures de situation, retenue de garantie, autoliquidation de la sous-traitance, taux des travaux dans les logements, assurance obligatoire (TA, D6).
- **Dépend de** : L21, L22, L25, L27.
- **Entrée** : TA, D6 et partie 7.2, reporté dans « Hébergement, chantiers et location » (situations, retenue de garantie, mention de certification du client, attestation d'assurance décennale, avenants, réception, opposition), « Paiements et avoirs, demandes répétées » (encaissement de la retenue de garantie) et « Prix et TVA des ventes » (autoliquidation de la sous-traitance, taux de 10 % et 5,5 % des travaux) ; ce qui se passe au-delà du devis initial (avenant, travaux supplémentaires), écrit dans « Documents de vente » ; le texte exact de la mention de certification, recopié sur le modèle publié par l'administration (TA, D6, « Reste incertain ») ; les fiches de ses tables (3.2).
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L32) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : « Chantiers » (liste, fiche avec son devis, ses situations et ses retenues à encaisser) ; « Nouvelle situation » ; dans 067 « Créer Facture » et 066 « Créer Devis », l'autoliquidation, la retenue de garantie, la mention de certification du client et les mentions d'assurance. Dessinés depuis : `images-module-08/` (N8.3, N8.4, N8.6, N8.5, E8.2, E8.3, C8.2, N8.10).
- **Tables** : `chantiers`, `retenues_garantie` ; `factures` gagne le chantier, le numéro de situation et la mention de certification (portée établissement).
- **Ce que le lot écrit** :
  - le chantier : un client, une adresse, un devis accepté ; ses factures s'y rattachent ;
  - la facture de situation : l'avancement depuis la précédente, en pourcentage du devis, numérotée comme toute facture et calculée ligne par ligne par L16 ; la dernière est la facture de solde ;
  - la retenue de garantie : au plus 5 %, déduite du net à payer sans toucher au TTC ni à la TVA de la facture ; une somme à encaisser un an après la réception des travaux, sauf caution bancaire ou consignation, que la facture indique ; jamais relancée avant son échéance ;
  - l'autoliquidation de la sous-traitance : quand le client est l'entrepreneur principal, assujetti, la facture sans TVA porte « Autoliquidation » ; nature d'opération réservée aux établissements « Chantiers » ;
  - les taux de 10 % et 5,5 % des travaux dans un logement achevé depuis plus de deux ans, proposés seulement si le devis ou la facture porte la mention par laquelle le client certifie les conditions ; l'établissement en garde la copie, archivée avec le document ;
  - les mentions d'assurance professionnelle (assureur, contrat, couverture géographique), obligatoires sur le devis et la facture d'un établissement « Chantiers » ;
  - la TVA des travaux due à l'encaissement, sauf option pour les débits (S19).
- **Gardes en base** : une retenue désigne sa facture par (`etablissement_id`, `facture_id`), une seule par facture ; son taux ne dépasse pas 5 % ; un chantier désigne son client et son devis par des clés composées ; une facture de chantier désigne son chantier par (`etablissement_id`, `chantier_id`).
- **Règles appliquées** : TA, D6, une fois reporté ; « Documents de vente » ; « Paiements et avoirs, demandes répétées », « Paiements et avoirs » ; S19, S20.
- **Calculs** (TA, D6, en centimes) : devis de 2 000 000 TTC à 10 % ; situation n° 1 à 60 % : 1 200 000 TTC, TVA 109 091, HT 1 090 909 ; retenue de 5 % : 60 000 ; net à payer 1 140 000 ; la TVA de la retenue, 5 455, n'est due qu'à son encaissement ; sous-traitant : 500 000 facturés sans TVA, « Autoliquidation ».
- **Cas de référence** : familles `situation` et `retenue` (l'exemple ci-dessus, et une situation de solde).
- **Tests** :
  - situations : chaque situation facture l'avancement depuis la précédente, en pourcentage du devis ; la dernière est la facture de solde ; ce qui se passe au-delà du devis initial (avenant, travaux supplémentaires) suit la règle reportée en entrée ;
  - retenue : 5 % accepté, au-delà refusé ; caution ou consignation : rien à encaisser ; aucune relance avant l'échéance, une relance après ;
  - autoliquidation : refusée hors d'un établissement « Chantiers » ; facture sans TVA, avec sa mention ;
  - taux de 10 % ou 5,5 % refusé sans la mention de certification ;
  - mentions d'assurance manquantes : devis et facture refusés en « Chantiers », acceptés ailleurs ;
  - isolation : un chantier et ses retenues d'un établissement n'existent pas pour un autre ; un devis d'un autre établissement refusé par la clé composée ;
  - concurrence : deux situations du même chantier en même temps gardent un avancement cohérent ; deux encaissements de la même retenue n'en font qu'un ;
  - navigateur : chaque geste de « Chantiers », de « Nouvelle situation » et des lignes nouvelles de 067 et 066 ; le pourcentage tapé recalcule la situation dans la page (zéro requête).
- **Vérification de l'isolation** : les deux tables nouvelles, la colonne de chantier de `factures` et leurs clés composées.
- **Marques** : Écrans « la sous-traitance en autoliquidation dans « Créer Facture » et « Créer Devis » d'un établissement « Chantiers » (TA, partie 7.1) » : la sous-traitance en autoliquidation est une valeur de plus de « Nature de l'opération », dont la liste est dessinée (`images-module-07/` F7.1) ; le document en autoliquidation est dessiné (`images-module-08/` N8.5) et le formulaire « Chantiers » aussi (`images-module-1d/` E8.2) ; le libellé, la condition et le taux viennent des règles ; « Chantiers », « Nouvelle situation », la retenue de garantie et les mentions sont dessinés : `images-module-08/` (N8.3, N8.4, N8.6, N8.5, E8.2, E8.3, C8.2, N8.10).
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse et par le relecteur de l'isolation.

#### L33 · Location et dépôts de garantie

- **But** : la case « Location » d'un établissement : les contrats de location à durée et les dépôts de garantie reçus, rendus et gardés (TA, partie 3.2).
- **Dépend de** : L13, L22, L24.
- **Entrée** : TA, parties 3.2 et 7.2, reporté dans « Paiements et avoirs, demandes répétées » (un dépôt de garantie n'est ni une vente ni le paiement d'une facture), « Caisse et clôtures » (dépôts de garantie montrés à part dans la clôture) et « Hébergement, chantiers et location » (la part gardée pour un dommage traitée comme une indemnité) ; les fiches de ses tables (3.2).
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L33) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : « Dépôts de garantie » (reçus, rendus, gardés) et le contrat de location. Dessinés depuis : `images-module-08/` (N8.7, N8.9, C8.1, E8.1, E8.9, N8.8, E8.11).
- **Tables** : `depots_garantie` et la table des contrats (portée établissement).
- **Ce que le lot écrit** :
  - le dépôt reçu, rendu en tout ou en partie, ou gardé avec son motif ; hors chiffre d'affaires et hors TVA ;
  - la part gardée pour un dommage se traite comme une indemnité, comme le dit la règle reportée en entrée ;
  - le mouvement de caisse de chaque dépôt reçu ou rendu en espèces, par une clé composée (`etablissement_id`, …) ;
  - la location d'un logement nu, exonérée par son motif (TA, D7 ; L21).
- **Gardes en base** : un dépôt désigne son client par (`etablissement_id`, `client_id`) ; le rendu et le gardé ne dépassent jamais le reçu ; un dépôt soldé ne change plus.
- **Règles appliquées** : TA, partie 3.2, une fois reporté ; « Caisse et clôtures », « Contenu d'une clôture ».
- **Calculs** : un dépôt de 50 000 reçu puis rendu : aucun chiffre d'affaires, aucune TVA ; 50 000 reçus, 38 000 rendus, 12 000 gardés pour un dommage.
- **Tests** :
  - rendu plus gardé au-delà du reçu refusé par la base ; un dépôt soldé ne se modifie plus ;
  - la clôture montre les dépôts à part et ne les compte pas dans les ventes ;
  - la case « Location » absente : aucun dépôt ;
  - isolation : un dépôt d'un établissement n'existe pas pour un autre ; un client d'un autre établissement refusé par la clé composée ;
  - concurrence : deux rendus du même dépôt en même temps ne dépassent jamais le reçu ;
  - navigateur : chaque geste de « Dépôts de garantie » et du contrat ; filtrer les dépôts déjà chargés (zéro requête).
- **Vérification de l'isolation** : les tables nouvelles et leurs clés composées.
- **Marques** : Écrans « « Dépôts de garantie » et le contrat de location (TA, partie 7.1) » : dessinés et acceptés (décision de l'éditeur) : `images-module-08/` (N8.7, N8.9, C8.1, E8.1, E8.9, N8.8, E8.11).
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.

#### CT1 · Campagne de tests initiale

- **But** : la campagne de l'étape « 1 bis », sur tout ce que les lots d'avant elle dans l'ordre de 3.1 ont construit (L01 à L33 et L89 à L99, à la place que 3.1 leur donne).
- **Dépend de** : L33.
- **Code existant** : aucun fichier de `cahier/8-reprise-du-code-existant/` n'est à la campagne ; elle relance les tests des lots faits, tests existants compris, tels que les décrivent leurs fichiers de `cahier/7-tests-de-piliqi/tests-existants/`.
- **Ce que la campagne fait** :
  - un environnement isolé, recréé au commit testé ;
  - des sociétés fictives : par société un propriétaire qui vend dans deux établissements, au moins un administrateur sans vente et un administrateur autorisé à vendre dans deux établissements ; par établissement au moins un responsable et deux vendeurs, dont une même personne avec un compte dans deux établissements ;
  - concurrence réelle sur PostgreSQL au plus grand volume que tient la machine de la CI (au-delà, résultats signalés comme extrapolés), d'abord sans Redis, puis avec Redis ;
  - chaque anomalie classée et corrigée par Claude, avec un test qui la reproduit ; l'éditeur ne valide que le déclassement d'une anomalie bloquante ;
  - preuves publiées après chaque palier dans une page privée, avec leur empreinte enregistrée dans le dépôt : commit, moteur et version, commande, code de sortie, nombres de tests réussis, échoués et sautés ;
  - les sociétés fictives se créent par les fabriques et les actions dans les tests, jamais par un semis.
- **Règles appliquées** : feuille de route, étape 1 bis ; protocole, points 3 et 6.
- **Fait** : CI verte et rapport publié.

### 3.6 Espace de la société, comptabilité et facture électronique

#### L34 · Charges

- **But** : les frais de la société, déposés, saisis et validés, avec leur TVA déductible.
- **Dépend de** : L28, L17.
- **Entrée** : les fiches de ses tables (3.2).
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-caisse-charges-tableau.md`, `app-domain-tenancy.md`, `app-filament.md`, `database.md`, `resources-public-lang.md`, `tests-browser.md`, `tests-feature-1.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 18 fichiers : `GererLesTypesDeChargeAction.php`, `EtatDeLaCharge.php`, `FormatDeLEtat.php`, `NatureDeCharge.php`, `OrigineDeLaCharge.php` et 13 autres ;
  - reçoit de L01, déjà renommés, 26 fichiers, qu'il garde ensuite tels quels : `CorrigerUneChargeAction.php`, `DeposerUneChargeAction.php`, `RenvoyerUneChargeAction.php`, `SaisirUneChargeAction.php`, `SupprimerUneChargeAction.php` et 21 autres ;
  - adapte 9 fichiers : règles nouvelles (5 : `Charge.php`, `ChargesDeLaSociete.php`, `charges.css`, `charges.css` et 1 autre) ; écrans refaits comme la maquette (3 : `ChargesDuMagasin.php`, `PageDesCharges.php`, `Charges.php`) ; tables changées comme `cahier/2` (1 : `2026_10_15_100002_create_charges_table.php`) ; montants en centimes (1 : `PageDesCharges.php`) ;
  - tests : 11 fichiers de tests existants (11 gardés avec toutes leurs assertions), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** :
  - 080 « Charges » (`{"v":"fin","t":"charges"}`), vu par `jmorel`, `srenaud`, `nlebrun`, `shaddad`, `lfontaine`, `jmasson`, `cferrand`, `lferrand` ;
  - 002 et 041 « Charges de l'établissement » (`{"v":"m","t":"charges"}`), vus par `hperrin` et `mjoseph` ;
  - la fenêtre « Ajouter une charge » ; le téléchargement de l'état des charges (PDF et Excel, modèle E3) ;
  - les fenêtres « Ajouter un type de charge » et « Supprimer un type de charge » (`images-module-1d/` images-module-09-E9.7-ajouter-un-type-de-charge, images-module-09-E9.7-supprimer-un-type-de-charge).
- **Tables** : charges, leurs lignes par taux, leurs pièces, types de charge de la société (portée société, établissement facultatif par clé composée).
- **Modèles, policies, autorisations** : `Charge`, `LigneDeCharge`, `TypeDeCharge` (`BelongsToSociete`) ; « Charges : ajouter » (famille commune, jamais au vendeur ni à l'observateur) ; « Charges : voir, ajouter, saisir et valider » (cabinet lié et expert-comptable déclaré, L49 et L50).
- **Règles appliquées** : « Charges et TVA », « Données et droits », « Page des charges », « Fenêtre « Ajouter une charge » », « Circuit d'une charge », « « À faire » », « Propositions, que le comptable corrige toujours », « Téléchargement de l'état des charges » ; « Comptes et équipe », « « Charges : ajouter » » ; « Isolation, suite : lectures permises dans l'espace de la société », « Charges de la société » ; S18 (TVA non récupérable) ; S94 ; S95 ; S154.
- **Calculs** :
  - TVA d'une ligne = HT × taux, arrondie une fois : 12 345 HT à 20 % → 2 469 ; TTC 14 814 ;
  - recopie de la pièce à un centime près sans question ; au-delà, confirmation et « TVA à vérifier » ;
  - TVA déductible proposée : 0 pour un véhicule de tourisme, l'hébergement, le transport de personnes ; 80 % du carburant d'un véhicule de tourisme (TVA 1 000 → 800 déductible), 100 % d'un véhicule utilitaire ; cadeaux jusqu'à 73 € TTC par bénéficiaire et par an ;
  - autoliquidation d'un fournisseur hors de France : 50 000 HT à 20 % donnent 10 000 dus et 10 000 déductibles, sans effet sur la TVA à payer.
- **Cas de référence** : famille `charge`.
- **Tests** :
  - circuit : déposée, pièce sans chiffres, renvoyée avec un mot obligatoire, corrigée, validée ; une charge validée ne s'efface jamais (garde en base) et ne change que par « Corriger », avec un motif ;
  - le propriétaire ne valide que sans comptable ;
  - doublon : même fournisseur et même numéro refusé dans la société ; sans numéro, même fournisseur, même mois et même TTC : confirmation ;
  - types : la société les complète, jamais le comptable ; un type qui sert s'archive, un type inutilisé se supprime ;
  - export : état des charges en PDF et en Excel, mêmes requêtes que la page, aucune formule, texte désamorcé, journal d'audit sans contenu ;
  - isolation : un responsable ne voit jamais les charges de « Toute la société » ni d'un autre établissement ; une autre société ne voit rien ;
  - avoir d'un fournisseur sur une charge validée (G9, « Charges et TVA ») : il se dépose et se valide comme une charge, rattaché à elle, sans jamais la modifier, avec les montants de sa note d'avoir ; PILIQI propose pour chaque taux la TVA du HT cumulé des avoirs de la charge, moins ce que ses avoirs précédents ont rendu, avec les tolérances des charges ; une note « nette de taxe » n'a pas de TVA ; sa TVA déductible se réduit dans la proportion de la charge ; il compte en moins au mois de sa note, ou au mois en cours quand celui-ci est déclaré ; un avoir qui rendrait plus que ce qui reste de la charge est refusé ; deux avoirs simultanés ne rendent jamais plus que ce qui reste (groupe `concurrence`) ; sa forme en base (nature de correction ou table à part) se choisit au module 10 du plan de la maquette ;
  - société suspendue, résiliée, révoquée ou close (Q202, décision) : plus aucune charge ne se dépose, ne se valide ni ne se corrige, chaque refus avec son message ; une charge peut désigner un établissement fermé ou cédé, depuis l'espace de la société ; à la levée d'une suspension, tout reprend ;
  - concurrence : deux validations de la même charge en même temps n'en font qu'une ;
  - types de charge de la société : créés par le propriétaire et l'administrateur coché seuls, jamais par le comptable ; nom unique dans la société ; chacun précise un type de PILIQI dont il reprend, sans les changer, le compte, la nature proposée, biens ou services et la marque « achat » ; un type qu'aucune charge ne porte se supprime, un type qui sert s'archive ; chaque geste avec son jeton et au journal d'audit de la société ; un type d'une autre société jamais lu ni choisi (« Charges et TVA », QW15-4, décision de Claude, option recommandée) ;
  - types de PILIQI : la liste datée, chaque type avec son compte du PCG (« Matières premières et fournitures » 601, « Autres approvisionnements » 602, « Fournitures » 606, « Électricité », « Gaz », « Eau » et « Carburant » 6061, « Loyer » 6132, « Honoraires » 6226, « Cadeaux » 6234, « Indemnités kilométriques » 6251, « Impôts et taxes » 635, « Abonnements et logiciels » 6511 et les autres de la règle) ; mois de TVA des biens pour « Matières premières et fournitures », « Autres approvisionnements », « Fournitures », « Eau », « Carburant » et « Cadeaux », des services pour les autres ; marque « achat » des seuls comptes commençant par 601, 602 ou 606 ; nature proposée : « Carburant », les deux types du véhicule de tourisme, « Hébergement », « Transport de personnes » et « Cadeaux » leur nature, « sans TVA » pour « Assurances », « Impôts et taxes » et « Indemnités kilométriques », « toute autre nature » pour les autres ; « Indemnités kilométriques » ne se choisit qu'au dépôt d'un trajet et ne porte aucun type de la société ; l'achat d'un véhicule ou d'un logiciel se saisit sur une ligne « Immobilisation », jamais en charge (« Charges et TVA », QW15-17, décision de Claude, option recommandée) ;
  - navigateur : chaque geste de 080, 002, 041 et des fenêtres, dont l'ajout et la suppression d'un type de charge ; cliquer une case du tableau filtre la liste déjà chargée (zéro requête) ; changer de mois quand la liste est déjà chargée (zéro requête).
- **Types d'activité (TA)** : une charge se marque « mixte » ; sa TVA déductible proposée applique le prorata de l'année précédente (TA, D3) ; les charges existent dans tout établissement, cabinet compris (TA, partie 7.2). Calcul : prorata 60 % ; électricité 24 000 TTC à 20 %, TVA 4 000, déductible proposée 2 400. Entrée : « Charges et TVA » complété. Tests : prorata de 0 %, 60 % et 100 % ; une charge non mixte garde toute sa TVA déductible proposée.
- **Partage avec les autres lots** : les notes de frais du compte (S82) et les indemnités kilométriques sont dans L100, qui porte la marque de S82.
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.

#### L100 · Barème kilométrique et notes de frais

- **But** : les notes de frais que dépose un compte de la société (« Mes notes de frais ») et les indemnités kilométriques d'un véhicule personnel (QL6), au barème kilométrique daté.
- **Dépend de** : L04 (autorisation « Charges : déposer mes notes de frais »), L08 (fichiers reçus : carte grise), L34 (charges et leur circuit), L90 (« Charges »).
- **Entrée** : « Charges et TVA », « Indemnités kilométriques » et « Circuit d'une charge » ; le barème kilométrique, table du site par date de publication et par année de revenus (« Outillage », « Référentiels du site ») ; les fiches de ses tables (3.2) ; S82 (partie 5), qui marquait L34 et vient ici.
- **Code existant** : aucune ligne de `cahier/8-reprise-du-code-existant/` ne cite ce lot.
- **Écrans** : N10.4 « Mes notes de frais » (étude de la partie 10) ; N10.8 « Ajouter un trajet », N10.9 « Mes véhicules », N10.10 « État annuel des trajets », N10.11 « Trajet » dans « Charges » (QL6, `images-module-10/`).
- **Ce que le lot écrit** : « Mes notes de frais » du compte, dans l'établissement et dans l'espace de la société ; le dépôt d'une note de frais comme une charge « À valider » ; les véhicules du compte (carte grise reçue comme tout fichier reçu) ; le trajet, sa charge « Indemnités kilométriques », sans TVA, au barème de l'année ; l'état annuel des trajets ; le barème, table du site, entré par une migration de données depuis un fichier daté du dépôt.
- **Règles appliquées** : « Charges et TVA » : « Indemnités kilométriques » (§6) ; « E-mails, journal d'audit, téléchargements, fichiers reçus » : « Est aussi un fichier reçu » (§55) ; en renvoi, codées d'abord par un autre lot : « Abonnements, forfait et fonctions » §6 ; « Charges et TVA » §5, §15 ; « Comptes et équipe » §12 ; et ce qui vaut dans chaque lot (1.3).
- **Calculs** : montant d'un trajet, calculé une seule fois, à sa validation : B(cumul après le trajet) − B(cumul avant), au dernier barème publié à la date du trajet, chaque B arrondi au centime le plus proche ; le cumul compte les kilomètres de l'année civile du compte pour cette immatriculation, ceux saisis hors de PILIQI compris ; B majoré de 20 % avant l'arrondi pour un véhicule 100 % électrique ; 5 CV thermique, 4 800 km déjà indemnisés, trajet de 320 km : 3 222,84 € − 3 052,80 € = 170,04 €.
- **Tests** : passage d'une tranche à la suivante au kilomètre près ; véhicule électrique ; changement de barème au 1er janvier et barème publié en cours d'année ; carte grise refusée (fichier non conforme) ; compte sans l'autorisation ; sans « Charges », refusé avec le message de L90 ; isolation : le trajet d'un compte jamais lu par un autre compte qui n'a pas « Charges » ; concurrence (groupe `concurrence`) : deux trajets du même compte en même temps, somme juste ; navigateur : chaque geste de N10.4 et N10.8 à N10.11.
- **Vérification de l'isolation** : véhicules et trajets, données de la société liées au compte ; le barème, table du site ; `app:verifier-isolation` mis à jour.
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.

#### L35 · TVA de la société

- **But** : la TVA de chaque période, réelle et estimée, son report, le crédit de départ, et la page TVA.
- **Dépend de** : L34.
- **Entrée** : les fiches de ses tables (3.2).
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-caisse-charges-tableau.md`, `database.md`, `resources-public-lang.md`, `tests-browser.md`, `tests-feature-1.md`, `tests-unit-et-appuis.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 16 fichiers : `ConfirmerUnCreditDeTvaAction.php`, `CorrigerUnCreditDeTvaAction.php`, `DeclarerUnCreditDeTvaAction.php`, `ModifierUnCreditDeTvaAction.php`, `VerifierLeSeuilDuTrimestrielAction.php` et 11 autres ;
  - reçoit de L01, déjà renommés, 6 fichiers, qu'il garde ensuite tels quels : `LectureDeLaTva.php`, `CreditsDeTva.php`, `MessagesDuCreditDeTva.php`, `SeuilDuTrimestriel.php`, `TvaDeLaPeriode.php` et 1 autre ;
  - adapte 1 fichier : règles nouvelles (1 : `message-du-credit.blade.php`) ;
  - tests : 5 fichiers de tests existants (5 gardés avec toutes leurs assertions), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute la table nouvelle `remboursements_credit_tva`, l'écran 081, qu'aucune ligne de `cahier/8` ne cite, les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** : 081 « TVA » (`{"v":"fin","t":"tva"}`), vu par `jmorel`, `srenaud`, `nlebrun`, `shaddad`, `lfontaine`, `jmasson`, `cferrand` ; le bloc du crédit de TVA sur cette page (S97) ; le message de la TVA au tableau de bord de la société ; la fenêtre « Retirer » d'un compte de paiement des impôts et la liste qui le garde, marqué « Retiré le JJ/MM/AAAA » (`images-module-17/` N17.8-retirer-un-compte-de-paiement-fenetre, N17.8-compte-de-paiement-retire).
- **Ce que le lot écrit** : `TvaDeLaPeriode`, la seule fonction qui donne la TVA d'une période à tous les écrans (S98) : l'estimation tant que la période n'est pas déclarée, puis le montant de la déclaration déposée, avec l'écart ; la chaîne du report du crédit ; le crédit de départ ; le message de la TVA.
- **Règles appliquées** : « Prorata et crédit de TVA » en entier ; « TVA exigible et régimes de TVA », « TVA d'une période », « Répartition des encaissements », « Régime de TVA daté » ; « Charges et TVA », « Report du crédit de TVA », « Crédit de TVA de départ », « Message de la TVA », « Tableau de bord et page des charges » ; « Isolation, suite : lectures permises dans l'espace de la société », « Déclarations du crédit de TVA de la société » ; S16 (arrondi à l'euro ligne par ligne sur la CA3 seulement) ; S19 (services exigibles à l'encaissement) ; S81 ; Q5 (la période de l'arrivée est estimée en partie).
- **Calculs** :
  - réelle du mois : collectée des ventes nettes des avoirs 50 000 + autoliquidation 10 000, moins déductible des achats 20 000 et des charges validées 15 000 (dont les 10 000 autoliquidés) : 25 000 à payer ;
  - report : période 1 à −30 000 (crédit), période 2 à 12 000 : 12 000 − 30 000 = −18 000, crédit reporté sur la période 3 ;
  - trimestriel : un trimestre additionne ses trois mois ;
  - crédit de départ : un solde positif est refusé avec le message exact de la règle ; −45 000 sert de point de départ ;
  - arrondi de la CA3 : 123 449 centimes déclarés 1 234 €, les 49 centimes au compte d'arrondi (S16).
- **Cas de référence** : famille `tva_periode`.
- **Tests** :
  - franchise en base : aucune TVA nulle part, pas même zéro ; aucune avant le choix du régime ;
  - le report ne se montre que sur une TVA qui compte toute la société ; dans un établissement, « sans le report du crédit de TVA » ;
  - crédit de départ : qui l'indique, qui le confirme ; ses états ; aucune déclaration ne s'efface ;
  - assujetti unique : refusé par la base ;
  - régime daté : chaque période lit son régime (L10) ;
  - avoir d'un fournisseur sur une charge (G9, L34) : il réduit la TVA déductible du mois de la date de sa note, ou du mois en cours quand celui-ci est déjà déclaré, jamais d'une période déclarée ;
  - achats hors de France (G6) : les lignes de la CA3 de la TVA autoliquidée des acquisitions intracommunautaires et des importations se tirent des achats validés de la société (L17), au mois de leur exigibilité, jamais d'une saisie à part ; un achat en brouillon n'y compte pas ;
  - société suspendue, résiliée, révoquée ou close (Q202, décision) : aucune CA3 ne se prépare, ne s'accepte, ne se télétransmet ni ne se note, même pour une période antérieure ; la page TVA, en lecture seule, dit de déclarer hors de PILIQI ; les clôtures de caisse et l'e-reporting continuent ; à la levée d'une suspension, PILIQI reprend au mois en cours ; le visa d'un bordereau de détaxe se note encore et sa régularisation compte au mois où il est noté, avec le message de report ;
  - isolation : la TVA d'une société ne compte jamais une ligne d'une autre ; un administrateur d'une sélection ne voit pas la page (S81) ;
  - retrait d'un compte de paiement des impôts : au propriétaire seul, avec le code de la double authentification, redemandé même sur un appareil de confiance ; le compte ne s'efface pas, reste marqué « Retiré le JJ/MM/AAAA », sans geste, et ne se modifie jamais : un changement crée un nouveau compte ; un accord qui l'avait choisi tombe, et la CA3 ne se télétransmet pas avant un nouvel accord ; le cabinet lié et l'expert-comptable déclaré lisent seulement « Comptes de paiement des impôts modifiés » et les quatre derniers chiffres ; jeton et journal d'audit de la société (« Isolation : lectures permises aux cabinets et entre cabinets et sociétés » ; « Comptes et équipe » ; « Connexion et sécurité des comptes » ; « Déclaration de TVA ») ;
  - navigateur : chaque geste de 081 ; « Voir les chiffres » et choisir un mois déjà chargé (zéro requête) ; la fenêtre « Retirer » d'un compte de paiement des impôts.
- **Types d'activité (TA)** : les cinq régimes de TA, D3 : au régime simplifié agricole, une déclaration annuelle et des acomptes ; à « Aucune TVA à déclarer », aucune déclaration ; au remboursement forfaitaire agricole, la liste des ventes à des assujettis ; le prorata de déduction de la société mixte (`prorata_deduction`), calculé chaque année depuis les ventes enregistrées de tous ses établissements, filtrées par `societe_id`, appliqué l'année suivante, puis montré définitif en fin d'année et confirmé par le cabinet lié ou l'expert-comptable déclaré. Calcul : 6 000 000 HT taxés et 4 000 000 HT exonérés : prorata 60 %. Entrée : « Prorata et crédit de TVA » et la fiche de `prorata_deduction` (3.2). Tests : prorata aux bornes, 0 % et 100 % ; une année sans vente ; une société d'un autre régime n'a pas de prorata.
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.

#### L36 · Accueil, ventes, achats et trésorerie de la société

- **But** : l'accueil de l'espace de la société et ses vues d'ensemble.
- **Dépend de** : L29, L35.
- **Entrée** : les fiches de ses tables (3.2) ; la règle de la trésorerie et d'« Aujourd'hui », nouveautés sans règle (`CONTRADICTIONS.md`, partie 8), écrite dans « Vendeurs et tableau de bord ».
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-facturation.md`, `app-domain-tenancy.md`, `app-filament.md`, `resources-public-lang.md`, `tests-feature-2.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - reçoit de L01, déjà renommés, 2 fichiers, qu'il garde ensuite tels quels : `FacturesAEncaisserDeLaSociete.php`, `tableau-de-bord.blade.php` ;
  - adapte 2 fichiers : règles nouvelles (2 : `ChosesAFaireDeLaSociete.php`, `TableauDeBord.php`) ; écrans refaits comme la maquette (1 : `TableauDeBord.php`) ;
  - tests : 3 fichiers de tests existants (3 gardés avec toutes leurs assertions), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les écrans 082, 086, 087, qu'aucune ligne de `cahier/8` ne cite, les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** :
  - 075 « Bonjour » (`{"v":"acc"}`), vu par `jmorel`, `srenaud`, `drak`, `nlebrun`, `shaddad`, `lfontaine`, `hperrin`, `tgirard`, `jmasson`, `cferrand`, `lferrand`, `mjoseph`, chacun selon ses droits ;
  - 086 « Ventes » (`{"v":"ventes"}`) et 087 « Achats et dépenses » (`{"v":"achats"}`), vus par `jmorel`, `srenaud`, `drak` ;
  - 082 « Trésorerie » (`{"v":"fin","t":"treso"}`), vu par `jmorel`, `srenaud`, `drak`, `nlebrun`, `shaddad`, `lfontaine`, `jmasson`, `cferrand`.
- **Ce que le lot écrit** : chiffres clés et graphiques de la société, établissement par établissement, sans nom de client ; « À faire » de la société ; aucun export des graphiques : « Voir les chiffres » se lit à l'écran (« Vendeurs et tableau de bord », « Rapports exportables », S260) ; les listes s'exportent en CSV et en XLSX avec l'outil de L05 (S112).
- **Règles appliquées** : « Vendeurs et tableau de bord », « Dans l'espace d'administration », « Le tableau de bord montre aussi, à qui voit les avoirs », « Graphiques du tableau de bord » ; « Isolation, suite : lectures permises dans l'espace de la société », « Chiffres clés et graphiques du tableau de bord » ; « Isolation des sociétés et des établissements, lectures permises hors portée », « Espace d'administration » ; S81 ; S112 ; Q3.
- **Tests** :
  - chaque compte ne voit que les établissements de sa portée ;
  - les montants additionnent les montants enregistrés, jamais une TVA recalculée ;
  - export des listes : mêmes requêtes que l'écran, formules désamorcées ;
  - « Voir les chiffres » des graphiques de la société : aucun bouton ni aucune route d'export (S260) ;
  - isolation : aucun chiffre d'une autre société ;
  - navigateur : chaque geste de 075, 086, 087, 082 ; choisir un mois, déplier, découper par mois, trimestre ou année, cumuler, comparer, « Écart en % sur un an », « Ajouter la tendance », ouvrir le détail d'une barre et « Revenir » : zéro requête.
- **Types d'activité (TA)** : 086 « Ventes » et 087 « Achats et dépenses » deviennent un résumé de tous les établissements de la portée du compte, chaque ligne menant au document dans son établissement ; les recettes arrivées par la banque sans document PILIQI restent dans « Recettes » ; `jmorel`, `srenaud` et `drak` ont chacun leur établissement (TA, partie 4). Écrans « 086 et 087 en résumé des établissements, et ces trois comptes avec leurs établissements (TA, partie 7.1) » : 086 et 087 sont dessinés (`images-module-10/` (N10.6) ; `images-module-06/` (E6.12) ; `images-module-05/` (E5.13) ; `images-module-09/` (E9.7) ; `images-module-15/` (E15.2) ; `images-module-18/` (E18.4) ; `images-module-24/` (N24.1) ; `images-module-2/` (L1)) ; les comptes de démonstration `jmorel`, `srenaud` et `drak` ne changent pas le code : le panneau de chaque établissement montre ce que ses activités ouvrent, comme pour tout compte.
- **Partage avec les autres lots** : aucun rapport des graphiques ne s'exporte (décision de l'éditeur) ; S112 (listes en XLSX) reste ici ; la « Trésorerie » se code ici sans le solde de la banque ni « Semaines à venir », que L103 ajoute.
- **Fait** : CI verte.

#### L37 · Écritures de la société et export comptable

- **But** : l'étape 5 côté société : les écritures générées depuis chaque document, les journaux par établissement, le plan de comptes de la société et son export comptable (FEC), produit et téléchargé par le propriétaire ou l'expert-comptable déclaré (S76).
- **Dépend de** : L26, L34, L35.
- **Entrée** : les fiches de `ecritures`, `lignes_ecriture`, `comptes` et `fec_generes` (3.2), que crée L102.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L37) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : l'export comptable dans 108 « Télécharger les documents ».
- **Ce que le lot écrit** :
  - les journaux des ventes, des achats, de la caisse et de la banque, par établissement ;
  - une écriture équilibrée par document émis ou validé, depuis ses montants enregistrés, sans aucun recalcul ;
  - le plan de comptes de la société ;
  - le FEC de la société (18 champs, nom `<SIREN>FEC<AAAAMMJJ>.txt`), chaque export au journal d'audit ;
  - le signalement d'une société dont la clôture de caisse ne coïncide pas avec l'exercice déclaré.
- **Règles appliquées** : feuille de route, étape 5 ; `cahier/1` § 17 (M13, format du FEC) ; S45 ; S76.
- **Calculs** : une facture de 999 à 20 % donne 411 débit 999, 707 crédit 832, 44571 crédit 167 ; une écriture déséquilibrée est refusée.
- **Cas de référence** : famille `ecritures`.
- **Tests** :
  - chaque sorte de document donne son écriture, équilibrée au centime ;
  - le FEC a ses 18 champs, ses totaux égaux à la balance, son nom exact ;
  - seuls le propriétaire et l'expert-comptable de la société, déclaré ou cabinet lié, le produisent, le cabinet lié depuis le dossier de ce client, aux conditions de « Comptabilité de la société » ;
  - isolation : aucun document d'une autre société ; un administrateur d'une sélection n'exporte rien ;
  - navigateur : chaque geste ajouté à 108.
- **Marques** :
  - Écrans « export comptable de la société dans 108 » : dessinés et acceptés (décision de l'éditeur) : `images-module-11/` (E11.4, N11.12).
- **Partage avec les autres lots** : la comptabilité générale de la société (tenue, écritures saisies, banque, clôture, comptes annuels, régime micro) est dans L102 à L105.
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.

#### L38 · Connexion SUPER PDP et annuaire

- **But** : relier chaque société à la plateforme agréée et donner son adresse de réception à chaque établissement.
- **Dépend de** : L11, L08.
- **Entrée** : les fiches de ses tables (3.2).
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-tenancy.md`, `app-http-console-et-autres.md`, `database.md`, `tests-feature-2.md`, `tests-unit-et-appuis.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - reçoit de L01, déjà renommés, 2 fichiers, qu'il garde ensuite tels quels : `PdpGatewayInterface.php`, `FakePdpGateway.php` ;
  - adapte 1 fichier : tables changées comme `cahier/2` (1 : `2026_10_02_100018_create_mandats_pdp_table.php`) ; renommages (1 : `2026_10_02_100018_create_mandats_pdp_table.php`) ;
  - remplace `CreerMandatPdpAction.php` par `ConnecterSuperPdpAction.php`, `RevokerMandatPdpAction.php` par `DeconnecterSuperPdpAction.php`, `StatutMandatPdp.php` par `StatutConnexionPdp.php`, `MandatPdp.php` par `ConnexionPdp.php`, `ResultatMandatPdp.php` par `ResultatConnexionPdp.php`, `MandatPdpFactory.php` par `ConnexionPdpFactory.php` ;
  - tests : 2 fichiers de tests existants (1 gardé avec toutes ses assertions, 1 adapté comme le dit sa ligne, jamais affaibli), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute la table nouvelle `adresses_reception_pdp`, les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** : la connexion à la plateforme agréée, geste réservé au propriétaire ; l'adresse de réception de chaque établissement ; la case « suivre la plateforme agréée ».
- **Ce que le lot écrit** :
  - OAuth 2.1 par code d'autorisation : `https://api.superpdp.tech/oauth2/authorize` et `/oauth2/token`, retour sur `/superpdp/retour` ; réglages `SUPERPDP_URL`, `SUPERPDP_CLIENT_ID`, `SUPERPDP_CLIENT_SECRET`, `SUPERPDP_REDIRECT_URI` ;
  - l'inscription de chaque adresse `SIREN_SIRET` à l'annuaire (`POST /v1.beta/directory_entries`) ;
  - l'interface `PlateformeAgreee`, son adaptateur SUPER PDP et sa fausse implémentation ; les essais réels sur le bac à sable (Tricatel 000000001, Burger Queen 000000002) seulement à la main, jamais dans la CI ;
  - PILIQI dit à la plateforme le régime de TVA de la société.
- **Règles appliquées** : « Facture électronique (SUPER PDP) » ; « Comptes et équipe », « Gestes réservés au propriétaire » ; « Isolation des sociétés et des établissements, lectures permises hors portée », « à l'étape 2, sa connexion et ses factures reçues SUPER PDP » ; S90.
- **Tests** :
  - connexion par le propriétaire seul ; une seule connexion par société ; jeton d'accès gardé chiffré ;
  - retour OAuth : état vérifié, retour forgé refusé ;
  - isolation : la connexion d'une société ne sert jamais une autre ;
  - navigateur : chaque geste de l'écran de connexion (la plateforme est remplacée par sa fausse implémentation).
- **Marques** : Écrans « connexion à la plateforme agréée et adresses de réception » : dessinés et acceptés (décision de l'éditeur) : `images-module-09/` (N9.1, N9.2, E9.10, E9.12). 
- **Fait** : CI verte.

#### L39 · Factures électroniques émises

- **But** : émettre factures et avoirs par la plateforme et suivre chaque dépôt : PILIQI envoie la facture en données (en_invoice) à SUPER PDP, la fait convertir en Factur-X, envoie ce fichier, puis lit le rapport de validation ; il ne signe rien et ne dépose rien au PPF (G7, « Facture électronique (SUPER PDP) », « Émission »).
- **Dépend de** : L38, L23.
- **Entrée** : les fiches de ses tables (3.2).
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-facturation.md`, `app-http-console-et-autres.md`, `database.md`, `tests-browser.md`, `tests-feature-2.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 3 fichiers : `ResultatSoumissionPdp.php`, `StatutTransmissionPdp.php`, `2026_10_03_100006_create_evenements_transmission_pdp_table.php` ;
  - reçoit de L01, déjà renommés, 7 fichiers, qu'il garde ensuite tels quels : `RelancerTransmissionsPdp.php`, `RelancerLaTransmissionAction.php`, `SubmitFactureToPdpJob.php`, `DeclencherTransmissionPdpApresEmissionFacture.php`, `TransmissionNonAboutie.php` et 2 autres ;
  - adapte 1 fichier : tables changées comme `cahier/2` (1 : `2026_10_03_100005_create_transmissions_pdp_table.php`) ;
  - tests : 2 fichiers de tests existants (2 gardés avec toutes leurs assertions), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** : l'état de transmission sur la fiche de chaque facture et de chaque avoir (déposé, accusé de réception, rejeté, non transmis : incident technique) ; le bouton qui transmet les factures émises avant la connexion.
- **Règles appliquées** : « Facture électronique (SUPER PDP) », « Le crédit d'avoir compte dans le montant déjà payé », « Une vente à 0 % se transmet avec la catégorie de son motif », « Le code de date d'exigibilité de la TVA », « Une transmission interrompue par une panne », « Émission » ; « Prix et TVA des ventes », « PU HT enregistré » (celui de la facture électronique).
- **Tests** :
  - chaque catégorie de 0 % (G, K, O, E) et sa mention ;
  - client public et professionnel non assujetti : hors plateforme, avec le message ;
  - rejet : redépôt sous le même numéro ; panne : reprise sous la même référence, jamais deux dépôts ; « non transmis : incident technique » après la dernière tentative ;
  - Factur-X : le fichier que SUPER PDP a converti porte le XML, PU HT à six décimales ; le rapport de validation est lu, et un rapport en erreur laisse la facture non transmise, avec son message (G7) ;
  - un client professionnel non établi en France (export, livraison intracommunautaire, prestation à un professionnel établi hors de France) ne reçoit pas de facture électronique : sa facture se remet en PDF, et ses données entrent dans l'e-reporting international (L41) ;
  - isolation : une transmission ne porte jamais un document d'un autre établissement ;
  - concurrence : deux reprises en même temps ne déposent qu'une fois ;
  - navigateur : chaque geste ajouté aux fiches.
- **Types d'activité (TA)** : une ligne exonérée par les articles 261 à 261 E du CGI repris au CIBS (enseignement, location de logement) n'entre ni dans la facture électronique ni dans le e-reporting, et reste dans la caisse, les clôtures et les relevés ; les ventes de Guyane et de Mayotte non plus ; l'export et la livraison intracommunautaire y entrent (TA, D2, D7, D11). Calcul : un professeur de musique vend 40 cours exonérés de 5 000 (200 000), hors e-reporting, et 3 métronomes de 6 000 TTC à 20 % (18 000, TVA 3 000), dans le e-reporting. Entrée : « Facture électronique (SUPER PDP) » complété (TA, partie 7.2).
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.

#### L40 · Factures électroniques reçues

- **But** : recevoir, attribuer à l'établissement, importer en brouillon d'achat ou en charge à valider.
- **Dépend de** : L38, L17, L34.
- **Entrée** : les fiches de ses tables (3.2).
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L40) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : la liste « À attribuer » de la société ; les factures reçues de chaque établissement ; refuser ou contester ; la fenêtre « Importer en charge » qui demande le type de la charge, sur une facture reçue de frais (`images-module-09/` N9.4-importer-en-charge-type) et sur la facture de PILIQI depuis « À attribuer » (`images-module-1d/` images-module-24-E24.7-importer-en-charge-facture-de-piliqi).
- **Règles appliquées** : « Facture électronique (SUPER PDP) », « Attribution d'une facture reçue », « Import d'une facture reçue » ; « Achats et stock », « Une facture d'achat reçue automatiquement ne se modifie jamais », « Une facture d'achat et un inventaire d'ouverture n'ont qu'une ligne par produit » (deux lignes du même produit d'une facture reçue passent en saisie manuelle) ; feuille de route, étape 2 (une facture de frais devient une charge « à valider » déjà remplie, origine « plateforme agréée », qu'une clé unique (société, identifiant du fournisseur, numéro de pièce) empêche de saisir deux fois) ; S91.
- **Tests** :
  - attribution certaine par SIRET, adresse électronique ou code de routage ; incertaine : liste « À attribuer », propriétaire et administrateurs autorisés alertés ;
  - jamais importée dans deux établissements ;
  - marchandises dans une société qui a des articles : brouillon d'achat, fournisseur reconnu par son SIRET ; cas non gérés : saisie manuelle ;
  - frais ou société de services : charge « à valider », jamais de produit ni de stock ;
  - type de la charge : « Importer en charge » et « À attribuer » ouvrent une fenêtre qui le demande, préremplie « Abonnements et logiciels » pour une facture de PILIQI, sinon du type de la dernière charge validée du même fournisseur (même fiche, à défaut même SIREN), cherchée parmi les seules charges que la personne voit, jamais un type archivé ni le type d'une charge d'un établissement qu'elle ne voit pas, sinon vide ; sans type, aucune charge ne se crée ; même règle pour un justificatif déposé (« Facture électronique (SUPER PDP) », QW15-16, décision de Claude, option recommandée) ;
  - isolation : un établissement ne voit que ses factures attribuées ;
  - concurrence : deux réceptions de la même facture n'en gardent qu'une ;
  - navigateur : chaque geste de la liste et de la fiche, et de la fenêtre « Importer en charge » (type proposé, autre type choisi, aucune charge sans type) de N9.4-importer-en-charge-type et de images-module-24-E24.7-importer-en-charge-facture-de-piliqi.
- **Types d'activité (TA)** : toute entreprise reçoit les factures électroniques, type et activités confondus, même celle qui ne fait que des opérations exonérées (TA, D2).
- **Marques** : Écrans « liste « À attribuer » et factures reçues » : dessinés et acceptés (décision de l'éditeur) : `images-module-09/` (N9.5, N9.3, N9.4). 
- **Partage avec les autres lots** : le compte des factures reçues de chaque jour (factures comptées, L83) s'écrit ici, dans la transaction de la réception.
- **Fait** : CI verte.

#### L41 · E-reporting

- **But** : déclarer les ventes aux particuliers et les encaissements des services, et l'e-reporting des opérations internationales entre professionnels (`b2bint_invoices`, sens « out » et « in », G7).
- **Dépend de** : L39, L26.
- **Entrée** : les fiches de ses tables (3.2).
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-facturation.md`, `app-filament.md`, `tests-browser.md`, `tests-feature-2.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 3 fichiers : `CategorieEReporting.php`, `ApercuEReporting.php`, `EncaissementsDesPrestations.php` ;
  - reçoit de L01, déjà renommés, 1 fichier, qu'il garde ensuite tels quels : `EReportingDesParticuliers.php` ;
  - adapte 3 fichiers : écrans refaits comme la maquette (3 : `EReportingResource.php`, `ListEReporting.php`, `ViewEReporting.php`) ;
  - tests : 2 fichiers de tests existants (2 gardés avec toutes leurs assertions), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** : 012 et 051 « E-reporting » (`{"v":"m","t":"ereporting"}`), vus par `hperrin` et `mjoseph`, avec l'état réel de chaque envoi (déposé, accusé de réception, rejeté) ; l'aperçu de l'e-reporting sur la fiche d'une clôture (L21).
- **Règles appliquées** : « Facture électronique (SUPER PDP) », « Encaissement des services » et toutes ses sous-puces, « E-reporting des opérations internationales entre professionnels » ; « Caisse et clôtures », « Fiche d'une clôture » ; feuille de route, étape 2 (cadence selon le régime à partir du 1er septembre 2027) ; S144 ; S19.
- **Calculs** :
  - réparation de 6 000 à 20 % payée : 6 000 déclarés au taux de 20 % ;
  - facture de 10 000 (6 000 de biens, 4 000 de service à 20 %) payée 5 000 : service encaissé 5 000 × 4 000 ÷ 10 000 = 2 000 (S144) ;
  - réparation de 6 000 et article de 4 000, 3 000 reçus : l'article rendu déclare 1 200 de plus pour la réparation ; la réparation annulée en déduit 1 800 ;
  - parts arrondies chacune au centime, en cumul dans l'ordre des taux, leur somme égale au paiement.
- **Cas de référence** : famille `encaissement_services`.
- **Tests** :
  - une clôture avec opérations déclarée, suivie jusqu'à l'accusé ; journées manquées rattrapées ; rien pour un jour sans opération ;
  - option pour les débits : aucun paiement de services déclaré ;
  - exportation à un particulier en TLB1, ligne à 0 % avec son motif ;
  - cadence : mensuelle ou par décade selon le régime, à partir du 1er septembre 2027 ;
  - opérations internationales (G7) : sens « out », facture par facture, la facture d'un client professionnel non établi en France ; sens « in », une acquisition intracommunautaire et un service acheté à un fournisseur non établi en France dont la TVA est autoliquidée, en facture d'achat comme en charge ; une importation n'y entre jamais ; une vente à un particulier n'y entre pas ;
  - ticket transformé en facture (G1) : l'avoir d'annulation entre dans les ventes aux particuliers du jour du geste, la facture selon son client ;
  - isolation : un envoi ne compte que son établissement ;
  - ligne de l'« À faire » (QW18-1, étude W18, `etudes/etude-w18/consignes-w18.md`, décision de Claude, option recommandée, écrite dans les règles) : jamais « à transmettre » ; trois jours avant l'échéance d'une période pas acceptée, une période rejetée, une période à rattraper après une connexion tardive et une période partie sans réponse de la plateforme ont chacune leur texte ; aucune tant que la société n'est pas connectée, hors la ligne de la connexion ; en rouge dès le lendemain de l'échéance, avec le rappel de la sanction ; une période pas encore partie se dit « Pas encore transmise · échéance le JJ/MM », en bleu ; une période ne reste jamais en attente de la clôture d'une journée passée, la clôture automatique la faisant passé son minuit ;
  - navigateur : chaque geste de 012 et 051.
- **Types d'activité (TA)** : une ligne exonérée par les articles 261 à 261 E du CGI repris au CIBS (enseignement, location de logement) n'entre ni dans la facture électronique ni dans le e-reporting, et reste dans la caisse, les clôtures et les relevés ; les ventes de Guyane et de Mayotte non plus ; l'export et la livraison intracommunautaire y entrent (TA, D2, D7, D11). Calcul : un professeur de musique vend 40 cours exonérés de 5 000 (200 000), hors e-reporting, et 3 métronomes de 6 000 TTC à 20 % (18 000, TVA 3 000), dans le e-reporting. Entrée : « Facture électronique (SUPER PDP) » complété (TA, partie 7.2).
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.

#### CT2 · Relance de la campagne après les étapes 2, 3 et 5

- **But** : relancer CT1 sur tout ce que les lots d'avant elle dans l'ordre de 3.1 ont construit (étapes 2 et 3 de la feuille de route, et l'étape 5 de L35 et L37 ; L102 à L105, qui viennent après les cabinets, se testent en CT3).
- **Dépend de** : L41.
- **Code existant** : aucun fichier de `cahier/8-reprise-du-code-existant/` n'est à la campagne ; elle relance les tests des lots faits, tests existants compris, tels que les décrivent leurs fichiers de `cahier/7-tests-de-piliqi/tests-existants/`.
- **Ce que la campagne fait** : comme CT1, avec en plus la plateforme agréée remplacée par sa fausse implémentation, les clôtures du mois et de l'exercice, et l'export comptable ; la comptabilité générale de la société (L102 à L105) se teste en CT3.
- **Fait** : CI verte et rapport publié.

### 3.7 Occasion (étape 14) et guichet unique OSS

Selon S52, l'étape 14 se partage : le livre de police, les objets d'occasion et la vente sur la marge objet par objet en L42 et L43 ; le registre des objets, le dépôt-vente, la globalisation et son option en L44.

#### L42 · Livre de police et rachats

- **But** : le livre de police de chaque établissement, ses rachats à des particuliers et à des professionnels, et leur entrée en stock.
- **Dépend de** : L24, L17, L18.
- **Entrée** : les fiches de ses tables (3.2), avec les prix en centimes entiers (S151) et le lien entre rachat et achat de S48.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L42) ; le lot écrit tout ce qu'il décrit.
- **Écrans** :
  - 021 et 039 « Livre de police » (`{"v":"m","t":"police"}`), vus par `hperrin` et `tgirard` (vendeur autorisé) ;
  - 077 « Stock et occasions · Livre de police » (`{"v":"fin","t":"stock","x":"lp"}`), vu par `jmorel`, `srenaud`, `drak`, `nlebrun`, `shaddad`, `lfontaine`, `hperrin`, `tgirard`, `jmasson`, `cferrand`, `lferrand`, `mjoseph`, chacun selon ses droits : déclaration préalable, ouverture et clôture d'un livre, ancien livre papier, vendeurs autorisés, « Présenter le livre ».
- **Tables** : `declarations_prealables`, `pieces_declaration_prealable`, `livres_police`, `rachats`, `objets_rachetes`, `mentions_rachat`, `pieces_rachat`, `presentations_livre` ; le rachat d'un professionnel vise (`etablissement_id`, `ligne_achat_id`) ; la facture d'achat du livre vise (`etablissement_id`, `rachat_id`), unique (S48).
- **Modèles, policies, autorisations** : modèles des huit tables (`BelongsToEtablissement`, la déclaration préalable `BelongsToSociete`) ; « Livre de police : inscrire » (cochée par la société, S83, S86) ; « Livre de police : ouvrir et clore » (propriétaire et administrateurs de toute la société).
- **Règles appliquées** :
  - « Livre de police et objets d'occasion » en entier ;
  - `cahier/1` § 4.7 en entier ; `cahier/4`, LP1 (le rachat est une pièce du journal des achats ; « Traitée » remplace « Marquer contrôlé » ; le ZIP porte les bons signés), LP2 (le produit naît du livre ; un rachat à un particulier donne une facture d'achat validée numérotée par le numéro d'ordre ; un lot d'un professionnel donne une ligne « Lot d'occasion »), LP3 (copie de la pièce facultative à l'inscription, obligatoire quand la pièce est complétée plus tard par une mention) ;
  - « Achats et stock », « Rachat à un particulier payé en espèces » (sortie de la caisse ouverte de la personne qui inscrit, comptée à la fermeture ; ce rachat ouvre la caisse quand elle ne l'est pas) ; Q4 ;
  - S21, S22, S24, S25, S47, S48, S51, S85, S86, S87, S130, S151, S152.
- **Calculs** :
  - espèces : un rachat de 100 000 se paie en espèces ; un lot de 105 000 jamais, même si chaque objet vaut moins de 100 000 ; un lot inscrit en plusieurs fois au-delà de 100 000 jamais en espèces (S25) ; un achat de métaux jamais en espèces ;
  - partage d'un lot de 10 000 entre trois téléphones aux prix prévus de 9 000, 6 000 et 3 000, au plus fort reste : 5 000, 3 333 et 1 667 (S24) ; sans prix prévus, à parts égales : 3 333, 3 333 et 3 334 en somme 10 000 (S151) ;
  - IMEI : 15 chiffres et clé de Luhn juste (356938035643809 est juste) ; unique parmi les objets encore en stock de l'établissement (S152).
- **Cas de référence** : familles `rachat_partage` et `especes_rachat`.
- **Tests** :
  - pas de livre sans récépissé ; pas de rachat sans livre ouvert ; un établissement sans « Objets d'occasion » n'a ni livre ni rachat (TA, D9 ; S87) ;
  - numéro d'ordre par établissement, sans trou ; une ligne inscrite ne se modifie ni ne s'efface ; une mention datée corrige ;
  - rachat sans pièce d'identité produite et notée : refusé ;
  - vendeur non autorisé : ni menu ni page ; cabinet : jamais un bouton d'écriture, et l'écriture forgée est refusée ;
  - lot : vingt objets au plus, la somme des parts égale le prix, figée à la validation ;
  - un produit naît du livre, avec sa facture d'achat validée ; une facture visée par un rachat ne se modifie plus ; la mention de correction crée une pièce de correction liée qui corrige le coût et justifie le mouvement de stock (S47) ;
  - rachat en espèces : sortie justifiée de la caisse ouverte de la personne, comptée à sa fermeture ; caisse ouverte par ce rachat quand elle ne l'est pas ;
  - « Présenter le livre » : PDF daté, au journal d'audit ;
  - identité du vendeur effacée dix ans après la clôture de l'exercice de l'inscription, la ligne restant (S22) ;
  - isolation : un responsable ne voit pas le livre d'un autre établissement ; un même IMEI peut revenir dans un autre établissement, et le message ne cite jamais une ligne d'ailleurs ;
  - concurrence : deux rachats en même temps gardent une suite sans trou ; deux inscriptions du même IMEI en même temps n'en gardent qu'une ;
  - navigateur : chaque geste de 021, 039, 077, dont chaque refus de `cahier/1` § 4.7 (pièce manquante, IMEI faux ou déjà inscrit, espèces de plus de 1 000 €, vendeur non autorisé, cabinet qui tente d'écrire).
- **Vérification de l'isolation** : continuité des suites de numéros d'ordre ; chaque rachat dans le livre de son établissement.
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse et par le relecteur de l'isolation.

#### L43 · Objets d'occasion et TVA sur la marge

- **But** : vendre un objet d'occasion sur la marge, objet par objet, à la caisse et sur facture.
- **Dépend de** : L42, L35.
- **Entrée** : les fiches de ses tables (3.2).
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L43) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : la vente sur la marge dans 004, 030, 043 et 067 ; 079 « Stock et occasions · TVA sur marge » (`{"v":"fin","t":"stock","x":"marge"}`), pour la part objet par objet ; la ligne d'inventaire d'ouverture d'un objet d'occasion (S50) dans 020 et 059.
- **Règles appliquées** : « TVA sur la marge » en entier ; S10 (marge au taux du bien dans le territoire, 5,5 % pour un livre, jamais celui des objets d'art ; prix d'achat facturé sans frais de remise en état ; TVA arrondie une fois par ligne et enregistrée ; aucune TVA sur la facture ; mention « Régime particulier – Biens d'occasion ») ; `cahier/4`, LP2 ; S49, S50, S51 ; S24 (lot hétérogène) ; S88 (tout objet d'occasion vendu sur la marge passe par le livre, même acheté à un commerçant, seul ou en lot).
- **Calculs** (centimes) :
  - téléphone acheté 12 000, revendu 18 000 en métropole : marge 6 000, TVA 6 000 × 20 ÷ 120 = 1 000, HT de la marge 5 000, hors marge 12 000 ;
  - acheté 10 000, revendu 12 703 : marge 2 703, TVA 450,5 → 451, HT de la marge 2 252 ;
  - livre acheté 300, revendu 800 à 5,5 % : marge 500, TVA 26, HT de la marge 474 ;
  - à La Réunion, 12 000 → 18 000 à 8,5 % : TVA 470, HT de la marge 5 530 ;
  - acheté 5 000, revendu 4 000 : marge négative, TVA 0 ;
  - objet d'un lot hétérogène vendu 15 000 TTC à 20 % : prix d'achat réputé 15 000 ÷ 2,2 = 6 818, marge 8 182, TVA 1 364.
- **Cas de référence** : famille `marge`.
- **Tests** :
  - chaque exemple ; aucune TVA imprimée sur la facture ; la mention imprimée ;
  - la référence d'un objet a une forme réservée, refusée à la saisie manuelle (S51) ;
  - un objet vendu ne s'archive pas ; son stock à 0 le sort de la liste ;
  - option ligne par ligne pour la TVA normale ;
  - isolation : un objet d'un établissement ne se vend jamais dans un autre ;
  - navigateur : chaque geste ajouté à la caisse, à la facture, à 079 et à l'inventaire.
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.

#### L44 · Registre des objets, dépôt-vente et globalisation

- **But** : le registre des objets, le dépôt-vente et la globalisation de la marge.
- **Dépend de** : L43.
- **Entrée** : les fiches de ses tables (3.2).
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L44) ; le lot écrit tout ce qu'il décrit.
- **Écrans** :
  - 076 « Stock et occasions · Registre des objets » (`{"v":"fin","t":"stock","x":"reg"}`) et 078 « Stock et occasions · Dépôt-vente » (`{"v":"fin","t":"stock","x":"dep"}`), vus par `jmorel`, `srenaud`, `drak`, `nlebrun`, `shaddad`, `lfontaine`, `hperrin`, `tgirard`, `jmasson`, `cferrand`, `lferrand`, `mjoseph`, chacun selon ses droits ;
  - 079 « Stock et occasions · TVA sur marge », pour la globalisation ;
  - 109 « Stock et occasions » (`{"v":"fin","t":"stock"}`), vu par `nlebrun`, `shaddad`, `lfontaine`, `jmasson`.
- **Règles appliquées** : S49 (le registre est une vue des produits d'occasion, de leurs lignes du livre et de leurs mouvements, pas un second stock ; « En atelier » et « Réservé » ne bougent pas le stock) ; S23 (dépôt-vente au livre, entrée par le contrat de dépôt, sortie d'un invendu par la restitution, marge = prix − somme due au déposant) ; S10 (globalisation en réglage daté) ; `cahier/1` § 12 (EF-M08-15).
- **Calculs** : objet déposé vendu 15 000, somme due au déposant 11 000 : marge 4 000, TVA 4 000 × 20 ÷ 120 = 666,67 → 667.
- **Cas de référence** : famille `marge` (dépôt-vente, globalisation).
- **Tests** :
  - un contrat de dépôt fait entrer l'objet ; la restitution d'un invendu le fait sortir, chaque mouvement justifié par son document ;
  - le registre ne crée aucun mouvement ; « En atelier » et « Réservé » ne bougent pas le stock ;
  - globalisation : réglage daté, en ajout seul ;
  - isolation : le registre d'un établissement ne montre rien d'un autre ; un vendeur ne voit ni le registre ni les marges ;
  - navigateur : chaque geste de 076, 078, 079, 109 ; filtres sur la liste déjà chargée (zéro requête).
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.

#### L106 · Registre des métaux précieux et fiche individuelle de police

- **But** : ce que les règles disent de ces deux registres, tenus hors de PILIQI (« Activités et limites connues », « Limites connues ») : leur mention à la case de l'activité et dans l'aide ; aucun registre ne se tient dans PILIQI.
- **Dépend de** : L11 (activités), L31 (Hébergement), L42 (livre de police), L44.
- **Entrée** : « Activités et limites connues », la fiche individuelle de police des clients étrangers d'un établissement « Hébergement » et le registre de qui détient de l'or, de l'argent ou du platine dans un établissement « Objets d'occasion » ; si l'éditeur décide de les tenir dans PILIQI, une règle s'écrit d'abord, puis ce lot s'étend (incohérence 15 du compte rendu).
- **Code existant** : aucune ligne de `cahier/8-reprise-du-code-existant/` ne cite ce lot.
- **Écrans** : E8.8 (`E8.8-creation-limites-connues`) ; la case « Objets d'occasion » et l'aide du livre de police.
- **Ce que le lot écrit** : la mention à la case « Hébergement » et à la case « Objets d'occasion », et la page d'aide qui dit ce que la loi demande et que PILIQI ne le tient pas (L108 la publie).
- **Règles appliquées** : « Activités et limites connues » : « fiche individuelle de police des clients étrangers d'un établissement … » (§12), « dans un établissement « Objets d'occasion » » (§22) ; en renvoi, codées d'abord par un autre lot : `.claude/feuille-de-route.md` §22 ; et ce qui vaut dans chaque lot (1.3).
- **Tests** : la mention montrée à la création et sur la case cochée, jamais ailleurs ; navigateur : la bulle et le lien d'aide.
- **Vérification de l'isolation** : aucune table.
- **Fait** : CI verte.

#### L45 · Guichet unique OSS

- **But** : les ventes à distance de biens, et les services électroniques, de télécommunication ou de radiodiffusion, à des particuliers des autres pays de l'Union, au-delà de 10 000 € par année civile ou sur option, à la TVA du pays du client, déclarées par le guichet unique OSS (TA, D10 : « Un lot ajouté après l'étape 14 code l'OSS ») ; l'inscription notée, la déclaration trimestrielle préparée, son dépôt et son paiement notés, son registre.
- **Dépend de** : L44, L21, L35, L41.
- **Entrée** : « Guichet unique OSS », en entier, et ses renvois : « Territoires et ventes hors de France » (« Vente à distance dans l'Union »), « Prix et TVA des ventes » (« Taux de TVA », « Ventes exonérées et franchise »), « Déclaration de TVA » (« Page TVA », « Lignes que PILIQI remplit »), « TVA exigible et régimes de TVA », « Comptabilité de la société » (`44575`), « Facture électronique (SUPER PDP) » (catégories de l'e-reporting), « Isolation, suite : lectures permises dans l'espace de la société », « Isolation : lectures permises aux cabinets et entre cabinets et sociétés », « Production comptable du cabinet » (« Échéances d'un dossier »), « Vitesse et tables de totaux » (nature `oss`), « Outillage » (« Référentiels du site ») ; les lois de « Lois à relire avant le lot » de « Guichet unique OSS », relues au début du lot (étude W19, `etudes/etude-w19/etude-oss.md` et `etudes/etude-w19/regles-proposees.md` ; QW19-1 à QW19-10, décision de Claude, option recommandée).
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L45) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : la page « Ventes à distance dans l'Union » avec le bloc « Guichet unique (OSS) », ses fenêtres « Noter l'inscription » et « Noter la fin de l'inscription » et la page de la société inscrite (`images-module-07/` N7.8) ; la fiche d'une facture au taux du pays du client et le refus d'une vente à distance sans inscription (`images-module-07/` N7.14) ; la page « TVA » de la société avec le guichet unique (`images-module-1d/images-module-07-E7.9-tva-de-la-societe-guichet-unique.html`) ; la page « Guichet unique (OSS) » et ses déclarations prête, déposée, payée, néant et en retard, avec les fenêtres « Noter le dépôt » et « Noter le paiement » (`images-module-07/` N7.15) ; la fiche fiscale du dossier et l'échéancier du cabinet (`images-module-03/` E3.11, E3.13) ; l'onglet « TVA » du dossier avec la déclaration du guichet (`images-module-14/` N14.5).
- **Ce que le lot écrit** : le référentiel daté des taux des pays de l'Union, rempli par la commande de l'éditeur depuis la TEDB ; l'inscription et sa fin notées, en ajout seul, qui lèvent ou rendent le refus de L21 au-delà de 10 000 € de ventes à distance dans l'année ; la ligne au taux du pays du client (pays, taux, PU TTC depuis le PU HT français) ; la nature `oss` de `totaux_ventes_taux_jour` ; la déclaration de chaque trimestre préparée depuis les totaux, ses corrections, ses états, ses notes de dépôt et de paiement, son « À faire » et l'échéance du dossier ; le registre de chaque trimestre ; le compte `44575` dans les écritures générées, un seul pour tous les pays, l'écriture du dépôt au journal `TV`, le paiement écrit par l'affectation de son opération de banque, `4674` pour le total négatif d'un pays et le trop-payé (QW19-3) ; les lignes E2, E3 et F8 de la CA3, la TVA du guichet n'entrant jamais dans `TvaDeLaPeriode`.
- **Calculs** : ceux de « Guichet unique OSS », avec leurs exemples chiffrés dans `regles.json` : le PU TTC au taux du pays (39,90 € TTC, PU HT 33,25 €, 40,23 € TTC à 21 %) ; la TVA du portail, base × taux arrondie au centime, à côté de la TVA enregistrée, et son écart en `658` ou `758` ; les totaux par pays, négatifs permis, sans compensation, et le total à payer, jamais négatif ; la correction d'un avoir émis après le trimestre de sa ligne, déclaré ou non, dans les trois ans de sa date limite.
- **Tests** : chaque règle de « Guichet unique OSS », de part et d'autre de chaque seuil et de chaque date : le seuil de 10 000 € avec et sans inscription ; la date d'effet (premier jour du trimestre, ou première vente avec une demande au plus tard le 10 du mois suivant, le 10 et le 11) ; la fin au premier jour d'un trimestre, et la vente à distance refusée de ce jour à une nouvelle inscription ; la quarantaine de deux ans ; la note annulée avant et après une ligne taxée au guichet ; le taux d'un pays à la veille et au jour d'un changement, et un pays sans taux connu ; un bien enlevé par le client, une ligne sur la marge, un établissement d'un DOM, de la Guyane ou d'une collectivité, une livraison vers Monaco et vers les îles Canaries, jamais au guichet ; le trimestre d'un bien à sa livraison et à un acompte, d'un service à son exécution et à un acompte, jamais à l'encaissement, sous l'option pour les débits aussi ; une ligne datée d'un trimestre déjà déposé ; un avoir du même trimestre, d'un trimestre déclaré, d'un trimestre fini pas encore déposé, au dernier jour des trois ans et au lendemain, et après la déclaration finale ; la TVA du guichet jamais dans la TVA de la période, la TVA à payer de la CA3, le report du crédit ni une carte de la TVA ; une société en franchise en base, au remboursement forfaitaire agricole ou en activité exonérée, sans note d'inscription, sa vente à distance refusée au-delà du seuil ; un bien expédié à un professionnel de l'Union avec un n° que VIES dit valide, avec un n° qu'il ne dit pas valide, sans n°, et un produit soumis à accise sans n° ; le registre et chacune de ses colonnes ; la déclaration néant ; un pays négatif et un total qui le serait ; les états de la déclaration et le retard au lendemain de la date limite ; le dépôt et le paiement notés par chacun des trois comptes permis et refusés à tout autre, la double authentification, le jeton, la correction par une nouvelle note ; la société suspendue ; isolation : l'inscription, le cumul, la déclaration, le registre et les notes d'une société ne se lisent jamais d'une autre, un établissement ne voit ni cumul ni déclaration ni l'inscription, un cabinet sans la TVA de la société ne lit pas la déclaration, un administrateur d'une sélection d'établissements non plus ; concurrence (groupe `concurrence`) : deux ventes à distance qui franchissent ensemble le seuil, deux notes du dépôt du même trimestre, une vente pendant la note de l'inscription ; navigateur : chaque geste des écrans du lot, dont le choix du taux sur la ligne et chaque téléchargement.
- **Vérification de l'isolation** : chaque table nouvelle, par société (inscriptions et leurs fins, déclarations, notes de dépôt et de paiement) ; le référentiel des taux, table du site sans société, dans la liste des tables du site de `app:verifier-isolation`.
- **Marques** : Écrans « déclaration OSS et pays de destination » : les écrans du guichet unique sont dessinés et acceptés (décision de l'éditeur) : `images-module-07/` (N7.8, N7.14, N7.15) ; `images-module-1d/images-module-07-E7.9-tva-de-la-societe-guichet-unique.html` ; `images-module-03/` (E3.11, E3.13) ; `images-module-14/` (N14.5) ; ses règles sont écrites dans « Guichet unique OSS ».
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.

### 3.8 Cabinets et lien avec le client

Le cabinet n'entre jamais dans un établissement de son client : il lit les pièces dans le dossier de ce client, selon les huit cases (« Cabinets d'expertise comptable »). La production du cabinet est une donnée de la société du cabinet ; le client la lit par le lien (S40).

#### L46 · Inscription et vérification du cabinet

- **But** : un cabinet s'inscrit comme une société, de type « Cabinet d'expertise comptable », avec son établissement, et se fait vérifier.
- **Dépend de** : L09, L12.
- **Entrée** : les fiches de ses tables (3.2).
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-cabinets.md`, `app-filament.md`, `app-http-console-et-autres.md`, `config-et-outillage.md`, `database.md`, `resources-public-lang.md`, `tests-browser.md`, `tests-feature-1.md`, `tests-feature-2.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 19 fichiers : `RefuserLInscriptionALOrdre.php`, `RetirerLInscriptionALOrdre.php`, `VerifierLInscriptionALOrdre.php`, `ConstaterLInscriptionALOrdreAction.php`, `RefuserLInscriptionALOrdreAction.php` et 14 autres ;
  - adapte 3 fichiers : règles nouvelles (1 : `verification-du-cabinet.blade.php`) ; écrans refaits comme la maquette (2 : `IdentiteDuCabinet.php`, `VerificationDuCabinet.php`) ;
  - tests : 7 fichiers de tests existants (7 gardés avec toutes leurs assertions), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** :
  - 211 « Vérification du cabinet » (`{"v":"c","t":"verif"}`), vu par `claire`, `paul`, `ines`, `sarah`, `marc` ;
  - 212 « Identité du cabinet » (`{"v":"c","t":"id"}`), vu par `claire` ;
  - la liste d'étapes de l'arrivée du propriétaire (code du courrier, vérification à l'Ordre, collaborateurs, clients).
- **Tables** : `cabinets` (portée société du cabinet).
- **Ce que le lot écrit** : le contrôle du code d'activité au répertoire Sirene avant tout courrier, 69.20Y (NAF 2025) ou 69.20Z (NAF rév. 2) (TA, D14) ; l'établissement du cabinet, créé à l'inscription comme pour toute société, où il facture ses honoraires (L69 ; TA, partie 5) ; l'interface `AnnuaireDeLOrdre` et sa fausse implémentation ; la vérification par l'éditeur quand l'annuaire n'offre pas d'accès automatique (commande `editeur:verifier-ordre`, écran en L84) ; les états validé, vérifié, suspendu, révoqué, radié.
- **Règles appliquées** : « Cabinets d'expertise comptable » et ses sous-puces sur l'inscription, le code 69.20Z, l'Ordre, l'arrivée, « Tant qu'il est suspendu », « Une correction de son SIREN », « Sa révocation » ; protocole, point 2 (refus « Ce SIREN ne peut pas être invité par votre cabinet. ») ; « Isolation des sociétés et des établissements, lectures permises hors portée ».
- **Tests** :
  - codes d'activité 69.20Y et 69.20Z acceptés ; un autre refusé ; absent : contrôle par l'éditeur ;
  - tant que le cabinet n'est pas validé, contrôlé, vérifié et actif, il n'invite ni ne voit aucun client ;
  - correction du SIREN : contrôle et vérification à refaire, liens gardés sans accès ;
  - isolation : un cabinet ne voit rien d'un autre cabinet ;
  - navigateur : chaque geste de 211 et 212.
- **Fait** : CI verte ; relecture par le relecteur de l'isolation.

#### L47 · Équipe du cabinet

- **But** : les comptes du cabinet, créés par son propriétaire, avec leurs qualités.
- **Dépend de** : L46.
- **Entrée** : « Équipe et dossiers du cabinet », « Équipe du cabinet » ; « Méthodes du cabinet » pour les méthodes du cabinet, que le propriétaire règle.
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-cabinets.md`, `app-filament.md`, `database.md`, `tests-feature-1.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - adapte 4 fichiers : règles nouvelles (1 : `CreerCollaborateurAction.php`) ; écrans refaits comme la maquette (3 : `CollaborateurResource.php`, `FicheDuCollaborateur.php`, `ListCollaborateurs.php`) ;
  - tests : 1 fichier de tests existant (gardé avec toutes ses assertions), décrit méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** :
  - 210 « Collaborateurs » (`{"v":"c","t":"collab"}`), vu par `claire` ;
  - 219 « Équipe et droits » (`{"v":"team"}`), vu par `claire`, `paul`, `ines`, `sarah`, `marc`.
- **Ce que le lot écrit** : la qualité de chaque membre et sa vérification, le responsable du dispositif anti-blanchiment ; les droits d'un membre suivent ses rôles sur chaque dossier (L48), sans matrice de droits par personne ; chaque compte créé par le propriétaire seul, identifiant de 8 chiffres, premier mot de passe choisi en sa présence faute de poste reconnu ; transmission de la propriété du cabinet.
- **Règles appliquées** : « Équipe et dossiers du cabinet », « Équipe du cabinet » ; « Cabinets d'expertise comptable », « Établissement et honoraires » (le cabinet a ses établissements, où ses membres travaillent avec les autorisations que leur coche son propriétaire ; il n'a pas d'administrateur ; étude de la partie 13, C13.3), « Un compte d'un cabinet appartient au cabinet » ; « Comptes et équipe », « Les comptes d'un cabinet d'expertise comptable appartiennent au cabinet » ; `cahier/1` § 2 « Règles de gestion ».
- **Tests** :
  - le propriétaire seul crée, suspend, réactive, retire, réintègre ; chaque autre essai refusé ;
  - double authentification obligatoire pour un compte du cabinet (S79, L07) ;
  - isolation : un compte du cabinet n'a jamais d'affectation ni de case dans la société d'un client ;
  - navigateur : chaque geste de 210 et 219.
- **Fait** : CI verte ; relecture par le relecteur de l'isolation.

#### L48 · Dossiers, invitations et liens

- **But** : le cabinet invite un client par « Inviter un client » ou demande le rattachement d'une société inscrite ; le lien naît, et avec lui, dans la même transaction, le dossier du client ; aucun dossier ne se crée à la main ni pour un client hors de PILIQI ; son équipe se compose après sa naissance.
- **Dépend de** : L47 ; L90 (fonctions, options et paiement choisis sur la page de l'invitation).
- **Entrée** : les fiches de ses tables (3.2).
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-cabinets.md`, `app-filament.md`, `app-http-console-et-autres.md`, `database.md`, `resources-public-lang.md`, `tests-browser.md`, `tests-feature-1.md`, `tests-feature-2.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 24 fichiers : `ExpirerInvitationsDesCabinets.php`, `PurgerInvitationsDesCabinets.php`, `InviterUneEntrepriseAction.php`, `RefuserLInvitationAction.php`, `RefuserLaDemandeDeLienAction.php` et 19 autres ;
  - reçoit de L01, déjà renommés, 14 fichiers, qu'il garde ensuite tels quels : `AccepterLInvitationAction.php`, `AccepterLaDemandeDeLienAction.php`, `DesignerUnCabinetAction.php`, `LienCabinet.php`, `EnvoiDesLiensDesCabinets.php` et 9 autres ;
  - adapte 9 fichiers : règles nouvelles (4 : `TableauDeBordDuCabinet.php`, `AccepterLInvitationDuCabinetController.php`, `invitations-et-demandes.blade.php`, `cabinet-comptable.blade.php`) ; écrans refaits comme la maquette (4 : `InvitationsEtDemandes.php`, `TableauDeBordDuCabinet.php`, `CabinetComptable.php`, `RattachementDUnCabinet.php`) ; tables changées comme `cahier/2` (2 : `2026_10_02_100022_create_invitations_cabinet_table.php`, `2026_10_02_100025_create_clients_confies_table.php`) ;
  - remplace `ConfierDesClientsAction.php` par `ComposerLEquipeDuDossierAction.php`, `ClientConfie.php` par `EquipeDossier.php`, `ClientDuCabinetResource.php` par `DossierResource.php`, `ChargesDuClient.php` par `ChargesDuDossier.php`, `FicheDuClient.php` par `FicheDuDossier.php`, `ListClientsDuCabinet.php` par `ListDossiers.php`, `fiche-du-client.blade.php` par `fiche-du-dossier.blade.php` ;
  - tests : 9 fichiers de tests existants (7 gardés avec toutes leurs assertions, 2 adaptés comme le dit leur ligne, jamais affaiblis), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute la table nouvelle `dossiers_cabinet`, les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** :
  - 110 « Bonjour Claire » (`{"v":"home"}`) et 209 « Cabinet Exemple » (`{"v":"c","t":"dash"}`), vus par `claire`, `paul`, `ines`, `sarah`, `marc` ;
  - 213 « Clients » (`{"v":"c","t":"clients"}`), vu par `claire`, `paul`, `ines`, `marc` : « Inviter un client », au seul propriétaire ; invitations et demandes ;
  - 103 « Cabinet comptable » (`{"v":"s","t":"cab"}`), vu par `nlebrun`, `shaddad`, `jmasson`, `cferrand` (propriétaires) ;
  - 099 « Liaison et partage » (`{"v":"mc","t":"liaison"}`), vu par `jmorel`, `srenaud`, `drak`, `nlebrun`, `shaddad`, `lfontaine`, `jmasson`, `cferrand` ;
  - la page d'activation `/invitation-cabinet/{jeton}` et la page de rattachement ;
  - l'étape 2 de la page d'activation sans « Votre comptable » : la société validée sans lien, l'invitation « En attente » (`images-module-13/` N13.5-invitation-du-cabinet-votre-abonnement-commence-sans-la-complete) ; l'entrée « [Cabinet] attend votre lien : il demande « Votre comptable ». » de l'« À faire » du propriétaire, dans l'espace de la société, et sa fenêtre « Refuser l'invitation » (`images-module-24/` N24.14-a-faire-cabinet-attend-votre-lien, N24.14-refuser-l-invitation-fenetre) ; la page « Dossiers » du cabinet avec l'invitation « En attente », sans la raison ni date de fin (`images-module-24/` N24.14-dossiers-invitation-en-attente) ; le premier bouton de l'entrée, « Ajouter « Votre comptable » », et l'ajout qui fait naître le lien : L83 ;
  - « Portefeuille », les seuls dossiers où le membre tient un rôle, avec ce rôle (`images-module-13/` N13.6-portefeuille-proprietaire) ; la fiche d'un dossier après « Valider cette équipe » (`images-module-1d/` images-module-13-R13.3-dossier-equipe-validee).
- **Tables** : `dossiers_cabinet` (portée société du cabinet, unique (`societe_id`, `siren`), `lien_id` par (`societe_id`, `lien_id`) vers `liens_cabinet` (`cabinet_id`, `id`)), `equipes_dossier` (le rôle de chaque personne sur un dossier), `invitations_cabinet` (avec les établissements et les activités choisis par le cabinet), `liens_cabinet`.
- **Ce que le lot écrit pour l'équipe d'un dossier** : les rôles (signataire, chef de mission, collaborateur comptable, assistant, consultation ; gestionnaire de paie et juriste en plus) de « Équipe et dossiers du cabinet », donnés par le propriétaire du cabinet, aucun rôle ne donnant de rôle ; accepter une invitation écrit aussi `fonctions_societe` et `reglages_abonnement` (L90) ; un SIREN ou un établissement d'un métier de la santé ne s'invite pas (INS94, INS96) : aucune invitation ne part et aucun dossier ne naît.
- **Règles appliquées** :
  - « Cabinets d'expertise comptable », « Un client est une société PILIQI », « Du côté du cabinet, seul son propriétaire », « Une invitation ou une demande sans réponse expire », « (a) Entreprise pas encore inscrite », « Sur la page de son invitation, la personne choisit aussi ses fonctions », « (b) Société déjà inscrite », « Un rattachement ne valide jamais », « Le lien et les demandes d'une société non validée », « Du côté du client, seul son propriétaire », « Le propriétaire du client ou celui du cabinet met fin au lien », « Au plus 50 invitations et demandes » ;
  - protocole, point 2 (ce qu'apprend le cabinet d'un SIREN déjà inscrit) ;
  - « Cabinets d'expertise comptable, suite » en entier (seulement ses clients liés, garde « client lié », invitation d'un client et sa page, causes, messages et effets de la fin d'un lien) ; « Équipe et dossiers du cabinet », naissance d'un dossier ; « Tables de la base, suite » (fiche client reliée à son dossier, garde en base, dossier au lien terminé, verrous d'un dossier) ; « Isolation : lectures permises aux cabinets et entre cabinets et sociétés » ;
  - S42, S43, S44, S71, S72, S74, S75, S126, S127, S132.
- **Tests** :
  - aucun dossier sans lien : ni à la main, ni par une invitation envoyée, refusée, retirée ou expirée, ni par une validation sans « Votre comptable » ; un dossier par SIREN dans le cabinet ; un nouveau lien reprend le dossier au lien terminé de ce SIREN ;
  - rien ne révèle qu'un SIREN est inscrit (S126) ; seule l'invitation l'apprend, comme le protocole le permet ;
  - invitation d'un SIREN libre : contrôle au répertoire à l'invitation et à l'activation ; la société naît validée, identité lue au registre national des entreprises, de type « Entreprise » (TA, partie 5), avec les établissements et les activités choisis par le cabinet, que la personne voit en lecture seule ; une seule invitation ouverte par cabinet et par SIREN ;
  - adresse de l'invitation déjà celle d'un propriétaire : activation refusée, sans rien dire d'autre (S44) ;
  - SIREN d'un cabinet inscrit : refus exact du protocole ;
  - SIREN déjà inscrit : demande de rattachement ; jusqu'au lien, le cabinet ne connaît que le SIREN saisi ;
  - expiration à 7 jours ; 50 invitations et demandes par cabinet sur 24 heures glissantes, la 51e refusée, puis permise quand la première sort des 24 heures ;
  - un seul cabinet à la fois pour un client ; en lier un autre met fin au précédent ;
  - « Mon expert-comptable » ne se montre qu'avec « Votre comptable » (S127) ; la société y lit l'identité du cabinet et son signataire, jamais l'équipe ni rien d'interne au cabinet ; ses gestes au seul propriétaire, la lecture aussi à l'administrateur de tous les établissements ;
  - chaque rôle ouvre ses écrans et ses gestes, et seulement eux ;
  - isolation : un client ne voit jamais un autre client du cabinet ; un membre ne voit que les dossiers où il a un rôle, et dans chacun ce que son rôle ouvre ; ailleurs, « Page introuvable. » ;
  - invitation acceptée sans « Votre comptable » : la société naît validée, sans lien, et l'abonnement commence ; l'invitation passe « En attente », que l'expiration à 7 jours ne touche jamais, et le cabinet la voit « En attente », sans la raison ni date de fin ; l'entrée « [Cabinet] attend votre lien » ne se montre qu'au propriétaire, dans l'espace de la société, jamais dans un établissement, et s'arrête quand l'invitation prend fin ; le cabinet la retire, et le propriétaire de la société la refuse depuis l'entrée, avec la double authentification redemandée même sur un appareil de confiance, un jeton, et le journal d'audit de la société et celui du cabinet (« Cabinets d'expertise comptable », QW14-1, décision de Claude, option recommandée) ; tout autre compte refusé ; elle s'efface 48 heures après sa fin, 7 jours après un refus (« Cabinets d'expertise comptable » et « Conservation et effacements », QW14-7, décision de Claude, option recommandée) ; avec elle, le lien naît à l'acceptation ;
  - une société dont l'invitation d'un cabinet est « En attente » accepte la demande de rattachement d'un autre cabinet : l'invitation prend fin dans la même transaction, « Close » pour son cabinet, et seule la demande devient le lien (« Cabinets d'expertise comptable », QW14-6, décision de Claude, option recommandée) ;
  - concurrence : deux activations du même jeton, une seule société ; deux invitations du même SIREN en même temps, une seule ouverte ; le retrait d'une invitation « En attente » par le cabinet et son refus par le propriétaire de la société en même temps, un seul geste écrit (« Cabinets d'expertise comptable », S201) ;
  - « Portefeuille » : les seuls dossiers où le membre tient lui-même un rôle, chacun avec son rôle et ce que lit la liste « Dossiers », sans autre chiffre ; « Dossiers » reste la liste de tous les dossiers qu'il ouvre, tous pour le propriétaire du cabinet ; un dossier où il n'a pas de rôle n'est jamais dans son portefeuille (« Écrans », QW15-6, décision de Claude, option recommandée) ;
  - « Valider cette équipe » : l'équipe proposée ne vaut qu'une fois validée ; validée, elle devient l'équipe du dossier, et le bandeau d'un dossier sans signataire s'en va ; jeton et journal d'audit du cabinet (« Équipe et dossiers du cabinet » ; « Demandes répétées ») ;
  - navigateur : chaque geste de 110, 209, 213, 103, 099 et des pages d'activation et de rattachement ; chaque geste de N13.5-invitation-du-cabinet-votre-abonnement-commence-sans-la-complete, N24.14-a-faire-cabinet-attend-votre-lien (hors son premier bouton, en L83), N24.14-refuser-l-invitation-fenetre et N24.14-dossiers-invitation-en-attente ; chaque geste de N13.6-portefeuille-proprietaire et de la fiche d'un dossier dont l'équipe est validée.
- **Types d'activité** : une société invitée est de type « Entreprise » ; en invitant, le cabinet choisit, dans la liste des établissements actifs du SIREN, ceux que la société gérera (au moins un) et leurs activités ; la personne ne choisit que son mot de passe, ses fonctions, ses options et son paiement (« Cabinets d'expertise comptable », « (a) Entreprise pas encore inscrite »).
- **Marques** :
  - Écrans « page d'activation du client invité, et ses états lien expiré et déjà utilisé » : la page d'activation du client invité, ses deux étapes et ses états (lien plus valable, adresse déjà prise, cabinet suspendu) sont dessinés et acceptés (décision de l'éditeur) : `images-module-13/` N13.5 ; ses textes sont ceux de « Cabinets d'expertise comptable » (QW13-5, décision de Claude, option recommandée) ; la fenêtre « Inviter sur PILIQI » est dessinée : `images-module-13/` (R13.3) ; `images-module-24/` (R24.1).
- **Garde** : le lien avec un cabinet et l'expert-comptable déclaré n'existent qu'avec « Votre comptable » (L90) ; leur fin par son retrait et le lien né de son ajout : L83.
- **Fait** : CI verte ; relecture par le relecteur de l'isolation et second contrôle.

#### L49 · Autorisations du lien et pièces du client

- **But** : ce que le client ouvre à son cabinet, et la lecture de ses pièces dans le dossier.
- **Dépend de** : L48, L34, L26, L18, L42.
- **Entrée** : les fiches de ses tables (3.2).
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-cabinets.md`, `app-filament.md`, `database.md`, `tests-feature-1.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - reçoit de L01, déjà renommés, 2 fichiers, qu'il garde ensuite tels quels : `ReglerLesAutorisationsDuCabinetAction.php`, `GardesDesCabinets.php` ;
  - adapte 5 fichiers : règles nouvelles (1 : `AccesDesCabinets.php`) ; écrans refaits comme la maquette (2 : `TelechargerLesDocuments.php`, `ChargesDuClient.php`) ; tables changées comme `cahier/2` (2 : `2026_10_02_100024_create_autorisations_cabinet_table.php`, `2026_10_02_100026_create_magasins_cabinet_table.php`) ;
  - tests : 7 fichiers de tests existants (6 gardés avec toutes leurs assertions, 1 adapté comme le dit sa ligne, jamais affaibli), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tables nouvelles `referentiel_autorisations_cabinet`, `partages_dossier`, `referentiel_partages_dossier`, `suivis_pieces_cabinet`, `questions_pieces`, les écrans 145, 159, 173, 187, qu'aucune ligne de `cahier/8` ne cite, les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** :
  - les cases du lien dans 103 et 099 ;
  - « Ventes et achats » d'un dossier lié : 145, 159, 173, 187 (`{"v":"dos","t":"vach"}`), avec Journaux, Mois par mois, Suivi des pièces ;
  - « Charges » d'un dossier : 114, 126, 146, 160, 174, 188 (`{"v":"dos","t":"charges"}`) ;
  - le stock et les chiffres d'un dossier lié se lisent dans « Mois par mois » et dans l'état du stock à une date de « Ventes et achats », la TVA sur la marge dans l'onglet « TVA » du dossier ; « Stock et occasions » d'un dossier (151, 165, 179, `{"v":"dos","t":"stock"}`, et 197 à 208, `x` : `reg`, `lp`, `dep`, `marge`) se retire, le cabinet ne lisant ni le livre de police, ni le registre des objets, ni les dépôts (« Cabinets d'expertise comptable », « Isolation : lectures permises aux cabinets et entre cabinets et sociétés » ; étude de la partie 14, C14.3 et C14.4) ;
  - 214 « Télécharger les documents » du cabinet (`{"v":"c","t":"dl"}`), vu par `claire`, `paul`, `ines`, `marc`.
  - Les onglets des dossiers sont vus par `claire`, `paul`, `ines`, `sarah`.
- **Tables** : `autorisations_cabinet`, `referentiel_autorisations_cabinet` (huit lignes), `etablissements_cabinet`, `suivis_pieces_cabinet`, `questions_pieces`, et les partages du dossier (S73).
- **Ce que le lot écrit** :
  - les huit cases, clés du référentiel fermé : factures, paiements, avoirs, clôtures de caisse, factures d'achat, avoirs fournisseur, charges, téléchargement par période ; toutes cochées par défaut, sauf le téléchargement ;
  - les partages du dossier : banque en lecture seule, justificatifs déposés, factures électroniques reçues, paie, juridique ;
  - les établissements ouverts : tous, présents et futurs, ou une sélection d'au moins un ;
  - `AccesDesCabinets` : chaque lecture du cabinet passe par lui, filtrée par le lien, ses cases et ses établissements ;
  - Ventes et achats : la lecture des pièces sans aucune copie ; le suivi pièce par pièce ; les questions, auxquelles répond tout compte de la société qui voit la pièce (S78) ; l'export CSV d'un journal, sans autorisation à part, inscrit au journal d'audit du client (réponse 13 de l'éditeur) ; le ZIP du mois par la préparation du téléchargement (S59) ;
  - le livre de police lu comme pièce du journal des achats, « Traitée » au lieu de « Marquer contrôlé » (LP1, S130) ;
  - les charges : le cabinet voit, ajoute, saisit, valide, corrige et renvoie (L34).
- **Règles appliquées** : « Cabinets d'expertise comptable » ; « Isolation des sociétés et des établissements, lectures permises hors portée », « Liens entre cabinets et sociétés » ; `cahier/1` § 22 (EF-M18-01 à EF-M18-18, RG-M18-01 à RG-M18-07) ; S41, S59, S70, S73, S77, S78, S130, S131.
- **Tests** :
  - la base refuse toute autre clé que les huit pour un cabinet (clé étrangère) ;
  - aucun compte d'un cabinet n'ouvre le panneau d'un établissement : le serveur le refuse ;
  - une case retirée ferme sa lecture aussitôt ; un établissement non choisi n'est ni listé, ni ouvert, ni compté ;
  - chaque changement au journal d'audit du client, à celui du cabinet et au JET 130 de chaque établissement ajouté ou retiré ;
  - question : posée par le cabinet, répondue par un compte qui voit la pièce ; un compte ne voit que les questions des pièces qu'il voit ;
  - isolation : un cabinet ne lit jamais un établissement non ouvert, ni une pièce d'une case retirée, ni un autre client ; un membre, seulement les dossiers où il a un rôle ; test de chaque lecture par une adresse forgée ;
  - concurrence : retrait d'une case pendant une lecture : la lecture suivante est refusée ;
  - navigateur : chaque geste de chaque onglet et de 214 ; passer de Journaux à Mois par mois avec les données déjà chargées (zéro requête).
- **Vérification de l'isolation** : chaque ligne d'une table de lien a ses deux clés composées vers `liens_cabinet` ; aucune clé du cabinet vers une table d'établissement hors des tables de lien.
- **Types d'activité (TA)** : les autorisations d'achats et de stock du cabinet lié s'ouvrent dans les établissements « Revente d'articles », au lieu des clients « Commerce ou atelier » (TA, partie 5).
- **Fait** : CI verte ; relecture par le relecteur de l'isolation et second contrôle.

#### L50 · Expert-comptable déclaré

- **But** : la société dont l'expert-comptable n'a pas encore d'espace le déclare ; ce comptable travaille dans l'espace comptable et y crée les comptes des membres de son cabinet.
- **Dépend de** : L49.
- **Entrée** : les fiches de ses tables (3.2).
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-cabinets.md`, `app-domain-caisse-charges-tableau.md`, `app-domain-facturation.md`, `app-domain-tenancy.md`, `app-filament.md`, `app-http-console-et-autres.md`, `database.md`, `resources-public-lang.md`, `tests-browser.md`, `tests-feature-1.md`, `tests-feature-2.md`, `tests-unit-et-appuis.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 17 fichiers : `RattacherLesExpertsComptables.php`, `AjouterUnExpertComptableAction.php`, `ChoisirLeMotDePasseDeLExpertComptableAction.php`, `CorrigerLAdresseDeLExpertComptableAction.php`, `InviterSonCabinetACreerSonEspaceAction.php` et 12 autres ;
  - reçoit de L01, déjà renommés, 9 fichiers, qu'il garde ensuite tels quels : `RattacherUneDeclarationAction.php`, `LienDuMotDePasseDeLExpertComptableMail.php`, `ExpertsComptablesDeclares.php`, `2026_10_02_100027_create_comptes_expert_comptable_table.php`, `lien-expert-comptable-invalide.blade.php` et 4 autres ;
  - adapte 23 fichiers : règles nouvelles (2 : `DeclarerSonExpertComptableAction.php`, `MenerUnCompteSansMagasin.php`) ; renvois aux fichiers retirés ou remplacés (21 : `CorrigerUneChargeAction.php`, `DeposerUneChargeAction.php`, `RenvoyerUneChargeAction.php`, `SaisirUneChargeAction.php` et 17 autres) ;
  - remplace `ChargesDeLaSociete.php` par `Charges.php` ;
  - retire 4 fichiers, ce que « Cabinets d'expertise comptable » condamne (« Le cabinet hors des établissements de son client » : l'expert-comptable déclaré travaille dans l'espace comptable) : `AucunMagasin.php`, `TableauDeBordDeLaSociete.php`, `aucun-magasin.blade.php`, `tableau-de-bord-de-la-societe.blade.php` ;
  - tests : 19 fichiers de tests existants (4 gardés avec toutes leurs assertions, 15 adaptés comme le dit leur ligne, jamais affaiblis), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** : la déclaration dans 103 ; l'espace comptable de l'expert-comptable déclaré, avec les écrans du dossier d'un cabinet (« Ventes et achats », ses trois vues, le suivi des pièces, les questions au client et l'export CSV, sans jamais changer une pièce ; « Charges » ; « TVA » ; les justificatifs dans « Échanges ») (décision de l'éditeur) ; le lien de 7 jours où le comptable choisit son mot de passe ; « Membres et équipes », « Nouveau membre », la fiche d'un membre et « Demander un compte », avec les écrans de l'équipe d'un cabinet ; la ligne « Membres de votre cabinet comptable » de « Changer vos fonctions et vos options » et la demande dans l'« À faire » du propriétaire ; la fenêtre « Inviter votre expert-comptable » à créer l'espace de son cabinet et son e-mail (`images-module-1d/` images-module-13-E13.2-inviter-votre-expert-comptable ; `images-module-13/` EM13.1-email-invitation-a-creer-l-espace-du-cabinet).
- **Règles appliquées** : « Cabinets d'expertise comptable », « Une société dont l'expert-comptable n'a pas encore d'espace », « Seul le propriétaire de la société déclare », « Le SIREN déclaré doit exister », « Déclarer remplace », « Le propriétaire crée le compte de ce comptable », « Ce compte n'a jamais son identifiant pour mot de passe », « PILIQI envoie à cette adresse un lien valable 7 jours », « Tant que la déclaration attend son cabinet », « La déclaration naît », « Le jour où un cabinet de ce SIREN est inscrit », « L'expert-comptable entre désormais », « Jusque-là, le cabinet n'apprend rien », « La déclaration prend fin aussi » ; « Équipe et dossiers du cabinet », « Équipe de l'expert-comptable déclaré » ; « Abonnements, forfait et fonctions », « Comptes du forfait » ; « Comptes et équipe », « Expert-comptable de la société » ; protocole, point 2 (quatrième exception, et aucune unicité du SIREN déclaré hors de la société).
- **Tests** :
  - déclaration par le propriétaire seul, en redonnant son mot de passe ; SIREN inexistant ou inactif refusé ; SIREN d'un cabinet de code 69.20Y ou 69.20Z traité de même ; SIREN d'un cabinet vérifié : refus qui ne dit que ce que la recherche des cabinets montre déjà ;
  - deux sociétés déclarent le même SIREN : permis, sans rien apprendre l'une de l'autre ;
  - lien de 7 jours : valable, expiré, déjà utilisé ;
  - l'équipe de l'expert-comptable déclaré : tous les tests de « Équipe et dossiers du cabinet », « Équipe de l'expert-comptable déclaré », dont la validation, la clôture et le FEC sans lettre de mission, sans honoraires et sans signataire, et ceux de la concurrence ;
  - la page Ventes et achats : les trois vues, le suivi des pièces et les questions au client comme dans le dossier d'un cabinet lié, l'export CSV de chaque journal, et aucune pièce changée (décision de l'éditeur) ;
  - jamais de vente ni d'encaissement (garde en base) ;
  - isolation : un expert-comptable déclaré ne voit que la société qui l'a déclaré ;
  - « Justificatifs » : en lecture, par mois, les dépôts de la société que l'expert-comptable déclaré lit, ceux d'une demande et, sous le partage des justificatifs déposés, ceux faits hors d'une demande, avec leur état (nouveau ou utilisé), un dépôt retiré quittant la liste ; chaque fichier se télécharge en pièce jointe ; aucun geste sur un dépôt depuis cette page ; sans le partage, aucun dépôt fait hors d'une demande (« Le cabinet hors des établissements de son client », QW15-5, décision de Claude, option recommandée) ;
  - « Inviter votre expert-comptable » : par le propriétaire seul, à une adresse saisie ; l'e-mail nomme la société et mène à la page publique d'inscription d'un cabinet, sans aucun lien qui ouvre la société ; une invitation par adresse et par 7 × 24 heures, comptée dans les plafonds d'e-mails, avec son jeton et son entrée au journal d'audit ; le cabinet qui s'inscrit ne se lie pas de lui-même : la société le désigne (« Cabinets d'expertise comptable », QW15-9, décision de Claude, option recommandée) ;
  - navigateur : chaque geste des écrans du lot, dont la page « Justificatifs » et la fenêtre « Inviter votre expert-comptable ».
- **Marques** : Écrans « comptes de l'expert-comptable déclaré et sa page « Ventes et achats » (S139, « Cabinets d'expertise comptable ») » : dessinés et acceptés (décision de l'éditeur) : `images-module-13/` (E13.2, E13.1) ; `images-module-2/` (M3) ; `images-module-1d/` (REF-5-menu-expert-comptable-declare) ; `images-module-14/` (N14.3, N14.1, R14.1, E14.1) ; `images-module-17/` (E17.1). « Entrée : le code 69.20Y avec 69.20Z, reporté dans « Cabinets d'expertise comptable » (TA, D14) ». 
- **Fait** : CI verte ; relecture par le relecteur de l'isolation.

#### L51 · Journaux d'audit du cabinet et des dossiers

- **But** : qui lit quel journal d'audit, côté cabinet.
- **Dépend de** : L49.
- **Entrée** : les fiches de ses tables (3.2), pour le cabinet et ses dossiers.
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-cabinets.md`, `app-filament.md`, `tests-feature-2.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - reçoit de L01, déjà renommés, 1 fichier, qu'il garde ensuite tels quels : `IdentiteDansLeJournal.php` ;
  - adapte 3 fichiers : écrans refaits comme la maquette (3 : `JournalAuditDuCabinetResource.php`, `ListEntreesDuJournal.php`, `VoirEntreeDuJournal.php`) ;
  - tests : 1 fichier de tests existant (1 gardé avec toutes ses assertions), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** :
  - 215 « Journal d'audit » du cabinet entier (`{"v":"c","t":"audit"}`), vu par `claire` ;
  - 221 « Journal d'audit » des dossiers (`{"v":"audit"}`), vu par `claire`, `paul`, `ines`.
- **Règles appliquées** : « Cabinets d'expertise comptable », « Chaque action d'un compte du cabinet » ; « E-mails, journal d'audit, téléchargements, fichiers reçus », « Journal d'audit » ; S109, S110, S111.
- **Tests** :
  - le journal du cabinet entier : son propriétaire seul ;
  - le journal des dossiers : chaque compte n'y voit que les dossiers qui lui sont ouverts, avec ce qu'a fait le cabinet comme le client, et les événements de liaison ;
  - l'adresse IP des actions sensibles, à part, effacée au bout d'un an ;
  - isolation : aucun événement d'un dossier non ouvert ;
  - navigateur : chaque geste de 215 et 221.
- **Fait** : CI verte.

#### L52 · Messagerie et « Mon expert-comptable »

- **But** : les échanges entre le cabinet et son client, et entre la société et son expert-comptable déclaré ; la vue « Mon expert-comptable » de la société ; la question du comptable sur une pièce, lue et répondue dans le panneau de l'établissement.
- **Dépend de** : L49, L50 (comptes de l'expert-comptable déclaré, auteur des mêmes échanges).
- **Entrée** : les fiches de `questions_dossier`, `demandes_documents`, `fils_messages`, `messages` et `lectures_fils`, tables de la société, communes au cabinet lié et à l'expert-comptable déclaré, dans le plan par partie.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L52) ; le lot écrit tout ce qu'il décrit.
- **Écrans** :
  - 218 « Messagerie » (`{"v":"msgs"}`), vu par `claire`, `paul`, `ines`, `sarah`, `marc` ;
  - « Échanges » de chaque dossier : 122, 134, 141, 155, 169, 183, 196 (`{"v":"dos","t":"echanges"}`), vus par `claire`, `paul`, `ines`, `sarah`, `marc` ;
  - 088 « Vue d'ensemble » (`{"v":"mc","t":"over"}`), vu par `jmorel`, `srenaud`, `drak`, `nlebrun`, `shaddad`, `lfontaine`, `jmasson`, `cferrand` ;
  - 089 « À faire », 090 « Messages », 091 « Documents » (`{"v":"mc","t":"todo"}`, `msg`, `docs`), vus par `jmorel`, `srenaud`, `nlebrun`, `shaddad`, `lfontaine`, `jmasson`, `cferrand` ;
  - écrans de l'étude de la partie 15, une fois leur image acceptée : « Échanges » de l'expert-comptable déclaré (N15.1), « Nouvelle demande au client » (N15.2), « Répondre » (N15.3), « Mon expert-comptable » (N15.4), « Questions de votre comptable » dans le panneau de l'établissement (N15.5, E15.6), et les lignes des échanges dans l'« À faire » de l'accueil du cabinet, où se fond 216 (R15.2) ;
  - l'onglet « Échanges » d'un dossier après la clôture d'une question répondue et celle d'un fil (`images-module-15/` R15.1-echanges-question-close-et-fil-clos).
- **Règles appliquées** : `cahier/1` § 22 (EF-M18) ; « E-mails, journal d'audit, téléchargements, fichiers reçus », « Fichiers reçus » (pièces jointes des messages, S114) ; S81 (« Mon expert-comptable » par la portée) ; S115 (60 e-mails par heure et par compte du cabinet, 200 par heure et par cabinet, une relance par jour et par question) ; S163 (un compte du cabinet ne voit que les fils des dossiers qui lui sont ouverts ; côté société, selon les droits sur « Mon expert-comptable ») ; S127 ; « Échanges entre le comptable et la société » ; R220 (conservation dix ans, membre retiré), R221 (échanges « Paie »), R223 (avis sans contenu, relance à la main), Q15.2 (216 fondu dans l'« À faire » de l'accueil), Q15.6 (qui écrit) ; « Paiements et avoirs, demandes répétées » (jetons des échanges) ; « Développement » (« Vitesse », index partiels et `lectures_fils`).
- **Tests** :
  - fils : visibles seulement des comptes à qui le dossier est ouvert, et côté société selon « Mon expert-comptable » ;
  - limites d'e-mails du cabinet, aux deux bornes ;
  - « Mon expert-comptable » : propriétaire et administrateur de tous les établissements seulement ;
  - isolation : un client ne voit jamais un fil d'un autre client ;
  - navigateur : chaque geste de 218, des Échanges, de 088 à 091 ; ouvrir un fil déjà chargé (zéro requête) ;
  - échanges « Paie » : lus et écrits par le gestionnaire de paie et le signataire seulement, côté société par le propriétaire et les comptes « Paie » ; « Page introuvable. » et absence des listes, des nombres et de l'« À faire » pour tout autre compte, propriétaire du cabinet compris ; marque jamais retirée ;
  - rôles : la consultation lit sans écrire ; le propriétaire du cabinet sans rôle lit sans écrire ; l'annulation par l'auteur, le chef de mission ou le signataire seulement ; côté société, seul le propriétaire écrit ;
  - relance : une par jour et par échange, refusée de part et d'autre de la limite ; aucune relance d'elle-même ; e-mail sans texte ni pièce ;
  - jetons : chaque geste d'échange répété avec le même jeton rend le même résultat, avec une autre demande est refusé ; deux ouvertures simultanées d'un fil écrivent une seule ligne de `lectures_fils` (groupe `concurrence`) ;
  - expert-comptable déclaré : chaque test d'échange joué aussi pour une déclaration ; au rattachement, rien ne se copie ni ne se ferme : le cabinet poursuit chaque échange ;
  - panneau d'un établissement : un compte ne lit que les questions des pièces qu'il voit, l'auteur nommé « votre comptable » suivi de son nom, jamais le cabinet ;
  - conservation : aucun échange ne s'efface avant dix ans ; un membre retiré ne lit plus rien ; le comptable suivant lit tous les échanges, ceux de ses prédécesseurs compris ; l'ancien cabinet, les seuls échanges de son lien, en lecture seule ;
  - questions et fils : une question du dossier se lit « Posée », « Répondue » ou « Close », et tout membre de l'équipe du dossier, sauf la consultation, la clôt ; un fil se clôt du côté du comptable seul, jamais par la société ; clos, il se lit sans plus recevoir de message, marqué « Fil clos le JJ/MM/AAAA par [nom] », et un nouveau fil reprend le sujet ; chaque clôture porte son jeton (« Échanges entre le comptable et la société », QW15-13, décision de Claude, option recommandée) ; navigateur : chaque geste de R15.1-echanges-question-close-et-fil-clos.
- **Marques** : « Attend le choix de l'éditeur : réception des e-mails et adresse de collecte d'un dossier (S115, S116) ». 
- **Fait** : CI verte ; relecture par le relecteur de l'isolation.

### 3.8 bis Comptabilité de la société (étape 5)

La comptabilité générale de la société, que « Comptabilité » ouvre (étape 5), après les cabinets, dont elle partage le code avec la production comptable (L53 à L65), et avant elle.

#### L102 · Comptabilité générale de la société

- **But** : la comptabilité générale de chaque société avec « Comptabilité » (étape 5) : la tenue de chaque exercice (« Tenue dans PILIQI », « Tenue par mon expert-comptable », « Tenue hors de PILIQI ») et qui la tient, les écritures saisies, les mois figés, le grand livre, la balance, le lettrage, la documentation, sur les écritures générées de L37.
- **Dépend de** : L37 (écritures générées, plan de comptes, FEC), L48 et L49 (cabinet lié, ce qu'il voit), L50 (expert-comptable déclaré), L90 (« Comptabilité »), L91 (`soldes_comptes_jour`, `lignes_a_lettrer`).
- **Entrée** : « Comptabilité de la société » ; l'étude de la partie 11 et les propositions qu'elle relit (« Le nouveau PILIQI : la maquette et le cahier ») ; les fiches de ses tables (3.2).
- **Code existant** : aucune ligne de `cahier/8-reprise-du-code-existant/` ne cite ce lot.
- **Écrans** : N11.1 « Tenue de l'exercice », N11.2 « Écritures », N11.3 « Saisir une écriture », N11.4 « Grand livre », N11.5 « Balance », N11.6 « Lettrage » (étude de la partie 11, `images-module-11/`) ; N11.22 « Pièces », N11.23 « Modèles d’écritures » et « Depuis un modèle », N11.25 « Éditions » (`images-module-1d/`) ; E11.6 (comptabilité tenue dans ou hors de PILIQI) ; C11.1 (grand livre de l'expert-comptable déclaré).
- **Ce que le lot écrit** : le choix de la tenue par le propriétaire et qui tient la comptabilité ; l'autorisation de société « Tenir la comptabilité » (CEQ109, CEQ110) ; la saisie d'une écriture équilibrée, ses pièces, sa validation ; le figement d'un mois pour toujours ; le grand livre et la balance lus de `soldes_comptes_jour` ; le lettrage en ajout seul, son annulation par une ligne opposée ; la documentation de la comptabilité ; la page « Pièces » du propriétaire qui tient la comptabilité (CPT23, CPT59) ; les modèles d’écritures de la société (CPT81), dont L55 reprend la table et les gestes pour les méthodes du cabinet ; les éditions et la balance âgée (CPT82), que L58 et L59 reprennent ; la même fonction que la comptabilité d'un dossier du cabinet (L53, L55), un seul code.
- **Règles appliquées** : « Le cabinet hors des établissements de son client » : « La comptabilité de la société en « Tenue dans … » (§16) ; « Comptabilité de la société » : « Tiennent la comptabilité d'un exercice « Tenue dans PILIQI … » (§4) ; « Conservation et effacements » : « La comptabilité de la société » (§5) ; « Demandes répétées » : « Portent aussi chacun leur jeton unique » (§7) ; « Lois à relire avant leur lot » : « Comptabilité de la société » (§36) ; en renvoi, codées d'abord par un autre lot : `.claude/feuille-de-route.md` §13 ; « Abonnements, forfait et fonctions » §5 ; « Comptabilité de la société » §5, §10 ; « Vendeurs et tableau de bord » §15 ; « Vitesse et tables de totaux » §15 ; et ce qui vaut dans chaque lot (1.3).
- **Calculs** : une écriture se refuse déséquilibrée au centime ; la balance égale la somme des soldes du grand livre ; un lettrage n'équilibre que des lignes de même compte dont la somme est nulle.
- **Tests** : chaque tenue et chaque passage de l'une à l'autre ; qui tient la comptabilité permis, les autres refusés ; « Tenir la comptabilité » : jamais précochée, cochée par le seul propriétaire, refusée à un administrateur d'une sélection, à un compte d'un autre rôle et dans un cabinet, perdue avec l'accès à tous les établissements ; chaque geste de CPT19 permis avec elle et refusé sans elle, sauf arrêter les comptes, clôturer, produire le FEC et choisir la tenue, toujours refusés ; sans effet en « Tenue par mon expert-comptable » et « Tenue hors de PILIQI » ; mois figé : toute écriture de ce mois refusée ; lettrage partiel, total, annulé ; sans « Comptabilité », refusé, les écritures générées continuant ; « Comptabilité » retirée : lecture seule et exercice « Tenue hors de PILIQI » ; isolation : aucune écriture d'une autre société ; un administrateur d'une sélection ; concurrence (groupe `concurrence`) : deux saisies et un figement en même temps, deux changements du même modèle ; modèle : montants fixes déséquilibrés refusés, brouillard équilibré, modèle désactivé absent des choix, version changée depuis l’ouverture refusée, un autre compte que le propriétaire refusé, jamais montré à l’expert-comptable ; « Pièces » : seulement ce qui attend un geste, l’écart de comptage parti dès son écriture, le classement sans motif refusé ; balance âgée : 0, 1, 30, 31, 60, 61, 90 et 91 jours de retard, totaux égaux à `411` et à `401` ; navigateur : chaque geste de N11.1 à N11.6, N11.22, N11.23 et N11.25.
- **Vérification de l'isolation** : chaque nouvelle table, `BelongsToSociete` (ou de l'établissement pour les écritures d'un établissement), ses clés composées ; `app:verifier-isolation` mis à jour.
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.

#### L103 · Banque de la société et rapprochement des achats et de la banque

- **But** : la banque de la société par l'import de ses relevés seulement (CAMT.053, OFX, CFONB 120, CSV), sans agrégateur ; l'affectation de chaque opération, proposée contre une facture, une charge, une CA3, une facture d'achat et son restant à payer (QL3) et un versement de Stripe (L82) ; le compte d'attente `4711`, l'état de rapprochement ; le solde de la banque et l'onglet « Semaines à venir » de la « Trésorerie ».
- **Dépend de** : L17 (factures d'achat, échéance et paiement, `totaux_a_payer`), L22, L34, L35, L36 (« Trésorerie »), L102.
- **Entrée** : « Comptabilité de la société : clôture, banque et trésorerie », « Banque » et « Trésorerie, impôts et taxes » ; les fiches de ses tables (3.2) ; la banque entre par l'import, sans aucun service extérieur ni clé de banque, et l'agrégateur bancaire, service encore ouvert (Q23.6), reste hors de PILIQI tant que l'éditeur ne l'a pas accepté (« Outillage »).
- **Code existant** : aucune ligne de `cahier/8-reprise-du-code-existant/` ne cite ce lot.
- **Écrans** : N10.5 « Banque de la société » ; N11.7 « Affecter une opération » ; N10.7 « Trésorerie », onglet « Semaines à venir » ; N5.10 « Noter le paiement » d'un achat (QL3) ; E23.7 et R23.2 (versement du prestataire, avec L82) ; la fenêtre « Affecter un remboursement » de la liste « Remboursements à rapprocher » (`images-module-11/` N11.7-affecter-un-remboursement) ; N11.24 « Règles d’affectation » (`images-module-1d/`).
- **Ce que le lot écrit** : les comptes bancaires de la société ; ses règles d’affectation (CCB72), dont L57 reprend la table et les gestes pour les méthodes du cabinet et les règles d’un dossier ; l'import d'un relevé, contrôlé comme tout fichier reçu, sans doublon d'opération ; les propositions d'affectation et l'affectation en plusieurs parts dont la somme égale l'opération ; `4711` et son « À faire » ; l'état de rapprochement ; le solde lu des relevés et les treize semaines à venir, lues dans `totaux_a_encaisser` et `totaux_a_payer`.
- **Règles appliquées** : « Comptabilité de la société : clôture, banque et trésorerie » : « Banque » (§7) ; « Isolation, suite : lectures permises dans l'espace de la société » : « Dans l'espace de la société » (§9) ; en renvoi, codées d'abord par un autre lot : `.claude/feuille-de-route.md` §13 ; « Caisse et clôtures » §26 ; « Comptabilité de la société : clôture, banque et trésorerie » §9 ; « Comptabilité de la société » §7 ; « Demandes répétées » §7 ; « Prix et TVA des achats » §9 ; et ce qui vaut dans chaque lot (1.3).
- **Calculs** : une opération de 1 200,00 € affectée à deux factures (800,00 € et 400,00 €) ; un écart non affecté reste en `4711` ; le solde de la semaine = solde de départ + entrées − sorties.
- **Tests** : chaque format de relevé ; un relevé importé deux fois sans doublon ; une opération en plusieurs parts, au centime ; une proposition refusée puis une autre ; sans relevé, aucune courbe ; isolation : un relevé d'une autre société jamais lu ; une opération ne s'affecte qu'à un document des établissements de la portée ; concurrence (groupe `concurrence`) : deux affectations de la même opération en même temps, deux règles au même rang ; règle d’affectation : la première qui convient dans l’ordre des rangs, jamais avant un document de PILIQI, un compte auxiliaire ou de TVA déductible ou collectée refusé, une règle désactivée sans proposition, rien d’écrit sans « Valider », un autre compte que le propriétaire refusé ; remboursement à rapprocher : une opération de débit se propose contre un remboursement du même montant daté du jour de l'opération ou avant ; son affectation écrit au débit le compte que le remboursement a crédité, `4684` pour un chèque ou un virement, contre le compte de la banque, se lettre avec lui et le sort de la liste, avec son jeton et au journal d'audit de la société (« Comptabilité de la société : clôture, banque et trésorerie », QW15-7, décision de Claude, option recommandée) ; la liste dessinée dit `4684`, comme « Comptabilité de la société » ; navigateur : chaque geste de N10.5, N11.7, N11.24, N10.7 et N5.10, dont « Affecter » un remboursement.
- **Vérification de l'isolation** : `comptes_bancaires_societe`, `operations_bancaires`, leurs clés composées ; `app:verifier-isolation` mis à jour.
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.

#### L104 · Clôture, inventaire et comptes annuels de la société

- **But** : la fin de l'exercice de la société avec « Comptabilité » : travaux d'inventaire, immobilisations et amortissements, contrôles, clôture et à-nouveaux, comptes annuels et liasse fiscale, bilan d'ouverture, FEC d'un exercice clos et son contrôle.
- **Dépend de** : L17 (valeur du stock au grand livre du stock), L26 (clôture de l'exercice de la caisse), L37, L102, L103.
- **Entrée** : « Comptabilité de la société : clôture, banque et trésorerie » ; « Comptes annuels » de « Comptabilité de la société » ; S089 (« Lois à relire avant leur lot », seuils de la catégorie) ; le même code que les contrôles, la clôture et le FEC d'un dossier du cabinet (L63 à L65), qui viennent après : le lot écrit ce code commun, que ces lots reprennent.
- **Code existant** : aucune ligne de `cahier/8-reprise-du-code-existant/` ne cite ce lot.
- **Écrans** : N11.8 « Immobilisations », N11.9 « Travaux d'inventaire », N11.10 « Clôture de l'exercice », N11.11 « Comptes annuels et liasse », N11.12 « Fichier des écritures comptables », N11.14 « Bilan d'ouverture » (`images-module-11/`) ; N11.21 « Déclaration 2035 » (`images-module-1d/`) ; N17.9 « Contrôles » (même page que celle du cabinet) ; C11.1 (FEC de l'expert-comptable déclaré) ; dans N11.9, « Marquer sans objet » avec son motif écrit et la validation des dotations aux amortissements (`images-module-11/` N11.9-sans-objet-avec-motif, N11.9-valider-les-dotations) ; une charge constatée d'avance saisie à la main dans la fenêtre « Ajouter un travail », PILIQI n'en proposant aucune (`images-module-11/` N11.9-valider-une-charge-constatee-d-avance).
- **Ce que le lot écrit** : les immobilisations et leur plan d'amortissement ; les travaux d'inventaire (charges et produits constatés d'avance, provisions, stock de clôture lu au grand livre du stock, auquel l'inventaire de comptage de L78 s'ajoutera plus tard) ; la page « Contrôles » ; la clôture d'un exercice, les à-nouveaux et la réouverture ; la catégorie proposée et les comptes annuels ; la liasse ; la déclaration 2035 d’une société à la déclaration contrôlée (CCB62), dont L76 reprend le code pour un dossier ; le bilan d'ouverture du premier exercice ; le FEC de l'exercice clos et son contrôle ; PILIQI ne dépose rien.
- **Règles appliquées** : « Comptabilité de la société : clôture, banque et trésorerie » : « Comptes annuels » (§1), « Liasse fiscale » (§2), « Bilan d'ouverture » (§3), « Clôture et à-nouveaux » (§4), « Travaux d'inventaire » (§5), « Immobilisations et inventaire » (§6), « Contrôles de la comptabilité de la société » (§8) ; « Comptabilité de la société » : « Comptes annuels » (§12) ; en renvoi, codées d'abord par un autre lot : `.claude/feuille-de-route.md` §13 ; « Comptabilité de la société » §2, §9 ; « Conservation et effacements » §5 ; « Demandes répétées » §7 ; « Lois à relire avant leur lot » §36 ; et ce qui vaut dans chaque lot (1.3).
- **Calculs** : amortissement linéaire au prorata temporis en jours ; un bien de 3 600,00 € mis en service le 01/04 sur 3 ans : 900,00 € la première année d'un exercice civil (3 600 ÷ 3 × 270 ÷ 360, base 360 jours) ; les à-nouveaux reprennent les soldes des comptes de bilan, le résultat en `12` ; 2035 : recettes encaissées 18 500,00 € − dépenses 2 312,28 € − amortissements 833,00 € = bénéfice 15 354,72 €.
- **Tests** : clôture refusée avec un mois non figé ou un contrôle bloquant ; à-nouveaux égaux aux soldes ; réouverture ; FEC d'un exercice clos égal à la balance ; sans « Comptabilité », refusé ; isolation ; concurrence (groupe `concurrence`) : clôture et saisie en même temps ; 2035 : chaque case et son compte, bénéfice et déficit, cases saisies comptées, préparée de nouveau jusqu’au dépôt noté puis refusée, refusée hors de la déclaration contrôlée et à un autre que qui tient la comptabilité, clôture refusée sans elle ; « Sans objet », avec un motif écrit, seulement sur un travail d'inventaire que PILIQI ne calcule pas (charges et produits constatés d'avance, factures non parvenues ou à établir, dépréciations, provisions), par qui valide les travaux d'inventaire, et repris jusqu'à l'arrêté des comptes ; l'écriture du stock et les dotations proposées refusées « Sans objet » (« Comptabilité de la société : clôture, banque et trésorerie », QW15-8, décision de Claude, option recommandée) ; dotations : amortissement linéaire au prorata des jours, sur une année de 360 jours, écriture `6811` contre `28…` au journal `IN`, chaque montant au crédit qui se corrige ; aucune charge constatée d'avance calculée par PILIQI (« Comptabilité de la société : clôture, banque et trésorerie ») ; navigateur : chaque geste de N11.8 à N11.12, N11.14 et N11.21.
- **Vérification de l'isolation** : chaque nouvelle table et ses clés composées ; `app:verifier-isolation` mis à jour.
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.

#### L105 · Régime micro et passage au réel

- **But** : la comptabilité d'une entreprise individuelle au régime micro (S067) : le livre des recettes et, s'il le doit, le registre des achats, au forfait ; les cumuls du plafond et leurs alertes ; le passage au régime réel, sa date d'effet, le bilan d'ouverture du premier exercice ; le retour au micro.
- **Dépend de** : L10 (régime daté de la société), L21 et L22 (cumuls écrits dans la transaction du document ou de l'encaissement), L28 (livres téléchargés), L102, L104 (bilan d'ouverture).
- **Entrée** : « Comptabilité de la société », « Régime micro et régime réel d'une entreprise individuelle » et ses points, presque tous « question posée à l'éditeur » (S067) ; S067 (« Lois à relire avant leur lot ») ; la liste datée des seuils (« Développement », « Seuils datés »).
- **Code existant** : aucune ligne de `cahier/8-reprise-du-code-existant/` ne cite ce lot.
- **Écrans** : N11.13 « Livre des recettes et registre des achats », C11.6 (micro-entrepreneur, livres seulement), N11.14 « Bilan d'ouverture » et sa page après le micro, N11.1 (tenue, sortie du micro), N11.15 (« À faire » du plafond du micro, et le message « Important » du passage au réel sans « Comptabilité », N11.15-a-faire-passage-au-reel-formule, `images-module-1d/LISEZMOI-ECH-W11.md`), N11.16 « Livre-journal des recettes et des dépenses » et N11.17 « Registre des immobilisations et des amortissements » (BNC au réel) (`images-module-11/`), repris ou dessinés (`images-module-1d/LISEZMOI-ECH-W8.md`).
- **Ce que le lot écrit** : le livre des recettes et le registre des achats, qui reprend aussi, en franchise en base de TVA, toutes les autres charges validées et leurs avoirs, biens et services, avec les mêmes colonnes (« E-mails, journal d'audit, téléchargements, fichiers reçus », QW15-20, décision de Claude, option recommandée ; CGI, art. 286, II, 1, S067 de « Lois à relire avant leur lot ») ; la lecture des cumuls que L21 et L22 écrivent depuis leur lot (table de totaux par établissement et par jour) ; le jugement de l'année (cumul de N-1 et de N-2 contre le plafond de N ; année de début ramenée à l'année) ; les alertes de l'« À faire », sans montant, sans rien bloquer ; l'enregistrement du régime réel daté, même passé ; « À venir » ; le bilan d'ouverture en brouillon ; sans « Comptabilité », le message de la règle ; le livre-journal des recettes et des dépenses (déclaration contrôlée) ; le retour au micro.
- **Règles appliquées** : « Régime micro et régime réel » en entier ; « Comptabilité de la société » : §11, §13, §15 à §21 ; « E-mails, journal d'audit, téléchargements, fichiers reçus » : « Pour une entreprise individuelle au régime micro » (§37) ; en renvoi, codées d'abord par un autre lot : `.claude/feuille-de-route.md` §13 ; « Comptabilité de la société : clôture, banque et trésorerie » §3 ; « Comptabilité de la société » §14 ; « Développement » §28 ; « Lois à relire avant leur lot » §36 ; et ce qui vaut dans chaque lot (1.3).
- **Calculs** : plafonds 2026 à 2028 : 203 100 €, 83 600 € (services), 15 000 € (meublés non classés), micro-BNC 83 600 € ; une année dépasse quand un cumul excède son plafond, égal restant dessous ; année de début : cumul × 365 > plafond × jours d'activité, en entiers ; 120 jours d'activité et 70 000 € de services : 70 000 × 365 = 25 550 000 > 83 600 × 120 = 10 032 000 : dépasse.
- **Tests** : registre des achats en franchise en base de TVA : les factures d'achat, toutes les charges validées et leurs avoirs, biens et services ; hors franchise, les seuls achats de marchandises, de denrées et de fournitures ; jamais une charge d'une autre société (QW15-20) ; cumul égal au plafond, un centime au-dessus ; deux années de suite ; année de début ; année bissextile comptée sur 365 ; alerte qui s'arrête à l'enregistrement du réel ou au motif écrit ; la première alerte la veille et le jour de sa fin (31/12 de [année + 1]), la deuxième de même (31/12 de [année]), toutes arrêtées par un régime réel enregistré pour une date à venir ; le message « Important » du passage au réel : montré au propriétaire dès l'enregistrement d'un régime réel, même à venir, sans « Comptabilité », absent avec elle, retiré à son ajout ou par « J'ai compris », inscrit au journal d'audit de la société (décision de l'éditeur) ; régime réel passé ; livres déjà téléchargés pour des jours au réel ; retour au micro ; isolation ; concurrence (groupe `concurrence`) : deux ventes en même temps, cumul juste ; navigateur : chaque geste de N11.1 (sortie du micro), C11.6 et N11.13 à N11.17, et « Ajouter cette fonction » et « J'ai compris » du message « Important ».
- **Vérification de l'isolation** : la table des cumuls (née en L21), les réglages datés ; `app:verifier-isolation` mis à jour.
- **Marques** : aucune (la sortie du micro est dessinée, le message « Important » du passage au réel par le lot W11).
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.

### 3.9 Production comptable du cabinet (M01 à M18)

Ce qui vaut pour chaque lot de cette partie :

- **Entrée** : les fiches des tables de chaque lot (3.2) ; la comptabilité, ses écritures, ses exercices, ses immobilisations, ses lettrages et ses livrables sont ceux de la société, une seule comptabilité quel que soit celui qui la tient (L102 à L105) ; seuls les outils internes du cabinet (révision, temps, vigilance, équipe, honoraires) sont des tables du cabinet, avec leurs clés vers `dossiers_cabinet` et `liens_cabinet`. Le cabinet lié et l'expert-comptable déclaré ont les mêmes droits, gestes, vues et écrans ; seuls diffèrent la CA3 télétransmise sous le mandat d'un signataire vérifié et les outils internes du cabinet (décision de l'éditeur).
- **Écrans** : ceux de la maquette cités par le lot, vus par `claire`, `paul`, `ines`, `sarah` (et `marc` pour Synthèse, Fiche, Mission, Échanges), chacun selon ses rôles (L47) et ses dossiers ouverts. Un écran E-Mxx-nn du cahier que la maquette ne montre pas encore porte la marque « Attend l'écran de la maquette ».
- **Isolation** : une ligne de la comptabilité appartient à la société, une ligne d'un outil interne au cabinet et à son dossier ; le comptable lit et écrit chez son client par `AccesDesCabinets` seulement (L49) ; un dossier au lien terminé ne lit plus de la société que les échanges de son lien, en lecture seule ; un collaborateur ne voit que ses dossiers ouverts ; jamais une donnée d'un client chez un autre.
- **Montants** : centimes entiers ; une écriture est équilibrée au centime ; une écriture validée ne se modifie plus et se corrige par contre-passation (R23).
- **Lois** : chaque calcul fiscal suit les textes en vigueur à la date de la période, cherchés sur Légifrance, le BOFiP et impots.gouv.fr, et la version des règles fiscales s'affiche (S106).
- **Recette** : les scénarios R01 à R37 de `cahier/1` § 33, sur le dossier fictif SAS Atelier Morel (SIREN fictif 001 234 566), passent au centime dans la famille `recette` des cas de référence.
- **Tests** : pour chaque exigence EF citée, un cas permis et un cas refusé ; pour chaque règle RG, ses limites de part et d'autre ; isolation entre deux cabinets, deux dossiers d'un même cabinet et deux collaborateurs ; concurrence sur chaque validation ; chaque geste de chaque écran en navigateur.
- **Vérification de l'isolation** : chaque table du lot entre dans `ReglesDIsolation` et dans `app:verifier-isolation`, avec ses clés composées et ses gardes (« Tables de la base »).
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse pour tout calcul fiscal, et par le relecteur de l'isolation.

#### L53 · Dossiers et exercices (M01)

- **But** : le portefeuille des dossiers, la fiche en sept onglets, l'assistant de création, les exercices.
- **Dépend de** : L48, L51.
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-filament.md`, `resources-public-lang.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - adapte 2 fichiers : écrans refaits comme la maquette (2 : `FicheDuClient.php`, `fiche-du-client.blade.php`) ;
  - ajoute les écrans 123, 135, 142, 156, 170, 184, qu'aucune ligne de `cahier/8` ne cite, les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** : « Synthèse » 111, 123, 135, 142, 156, 170, 184 (`{"v":"dos","t":"syn"}`) ; « Fiche » 112, 124, 136, 143, 157, 171, 185 (`{"v":"dos","t":"fiche"}`).
- **Exigences** : `cahier/1` § 5, EF-M01-01 à EF-M01-18, RG-M01-01 à RG-M01-06 ; E-M01-01 à E-M01-03.
- **Recette** : R21, pour les paramètres fiscaux datés du dossier repris (le calcul de la déclaration se rejoue en L60).
- **Tests propres** : un dossier par SIREN dans le cabinet ; exercices consécutifs sans trou ; la fiche d'un dossier lié lit l'identité légale, le type d'activité et les réglages fiscaux communs dans la société par le lien actif (« Isolation : lectures permises aux cabinets et entre cabinets et sociétés » ; C16.4 de l'étude de la partie 16) ; une période ou un exercice du dossier ne se rouvre jamais (C16.7).
- **Marques** : Écrans « assistant de création (E-M01-03) » : la fenêtre « Nouveau dossier » (`images-module-13/` R13.3) remplace l'assistant, depuis l'étude de la partie 13 ; ni modèle de dossier ni choix des exercices à la création : aucune règle ne les demande, ils ne se codent pas (décision de Claude, option recommandée). 

#### L54 · Plan comptable, tiers et journaux (M02)

- **But** : le plan de comptes du dossier, les fiches de tiers, la grille des journaux et des périodes.
- **Dépend de** : L53.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L54) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : « Comptes » 117, 129, 149, 163, 177, 191 (`{"v":"dos","t":"comptes"}`).
- **Exigences** : `cahier/1` § 6, EF-M02-01 à EF-M02-11, RG-M02-01 à RG-M02-04 ; E-M02-01 à E-M02-03.
- **Recette** : R22 et R23, scénarios de M02 (`cahier/1` § 6), se jouent en L55, dès que la saisie existe.
- **Tests propres** : un compte utilisé ne se supprime pas, il devient inactif ; une période clôturée refuse toute écriture.

#### L55 · Saisie des écritures (M04)

- **But** : la saisie au kilomètre, la saisie guidée, les modèles d'écritures et les règles d'affectation du cabinet et des dossiers (« Méthodes du cabinet »).
- **Dépend de** : L54.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L55) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : « Écritures » 116, 128, 148, 162, 176, 190 (`{"v":"dos","t":"ecr"}`).
- **Exigences** : `cahier/1` § 8, EF-M04-01 à EF-M04-13, RG-M04-01 à RG-M04-07 ; E-M04-01 à E-M04-04.
- **Recette** : R08 (3 factures de 312 000, 18 650 et 300 000 HT à 20 % : débit = crédit = 756 780) ; R22 et R23, scénarios de M02 joués ici : R22 (facture du 15/09/2027 saisie le 01/12/2027, septembre clôturé : écriture au 01/10/2027, date de survenance 15/09/2027) ; R23 (écriture validée : modification refusée, contre-passation proposée et liée).
- **Tests propres** : une écriture déséquilibrée ne se valide pas ; totaux et écart en pied calculés dans la page sans appel au serveur.
- **Marques** : Écrans « modèles d'écritures du cabinet (« Équipe et dossiers du cabinet », méthodes du cabinet) » : les modèles d'écritures, les règles d'affectation, le réglage des cycles de révision et les modèles de lettres de mission sont définis dans « Méthodes du cabinet » (étude W22, `etudes/etude-w22/`, qui remplace QW13-2) et se codent une fois leurs écrans du lot W22 dessinés et acceptés ; le plan standard du cabinet est dessiné et accepté (décision de l'éditeur) : `images-module-16/` N16.7 ; les abonnements d'écritures (E-M04-03) ne se codent pas (« Méthodes du cabinet », « Un modèle ne crée d'écriture qu'à son application », QW22-3, question posée à l'éditeur) et l'import d'écritures (E-M04-04) ne se code pas : aucune règle ne le demande (décision de Claude, option recommandée).

#### L56 · Collecte et pré-comptabilisation (M03)

- **But** : la file des pièces à traiter, leur proposition d'écriture, les pièces manquantes ; les pièces de PILIQI d'un client lié arrivent d'elles-mêmes.
- **Dépend de** : L55, L49.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L56) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : « Pièces » 113, 125, 144, 158, 172, 186 (`{"v":"dos","t":"pieces"}`) ; les fenêtres « Joindre à une écriture » et « Classer sans écriture » d'une pièce : la pièce jointe à une écriture enregistrée au brouillard sans pièce lui donne sa référence et sa date, et l'écriture peut alors se valider ; une pièce se classe avec un motif écrit, obligatoire ; chaque geste avec son jeton et au journal d'audit de la société (`images-module-16/` N16.3-choix-ecriture-laquelle-joindre-piece-cote-cabin, N16.3-piece-classee-sans-ecriture-motif-demande-cote-c ; « Comptabilité de la société » ; « Demandes répétées ») ; tests en navigateur : chaque geste de ces deux fenêtres.
- **Exigences** : `cahier/1` § 7, EF-M03-01 à EF-M03-11, RG-M03-01 à RG-M03-04 ; E-M03-01 à E-M03-03.
- **Règles** : S45 (pour les ventes d'un établissement PILIQI, la CA3 reprend la répartition des encaissements de l'e-reporting ; le lettrage ne sert qu'aux ventes faites hors de PILIQI) ; S113, S114 ; R222 (10 Mo par fichier, dix par envoi, photos « Une seule pièce » rangées en un PDF, facture papier) ; Q15.5 de l'étude de la partie 15, option recommandée (un dépôt se retire tant que le comptable n'en a rien fait, son fichier gardé dix ans ; le déclencheur `pieces_deposees_aucun_effacement_avant_le_terme` remplace `pieces_deposees_gardee_une_fois_comptabilisee`, C15.6).
- **Recette** : R26, scénario de M18 (`cahier/1` § 22) joué ici avec la file des pièces (facture d'achat de 22 380 TTC reçue dans l'espace société : dans la file du cabinet en moins d'une minute, badge « espace société », une seule pièce dans PILIQI).
- **Marques** : « Attend le choix de l'éditeur : service de lecture des pièces (OCR), plateformes agréées autres que SUPER PDP, réception des e-mails (S115, S116) ». 
- **Partage avec les autres lots** : l'adresse de collecte d'un dossier attend l'accord de l'éditeur sur la réception des e-mails, service encore ouvert (« E-mails, journal d'audit, téléchargements, fichiers reçus », « lot à part ») ; la lecture automatique des pièces, refusée, ne se code pas.

#### L57 · Banque (M05)

- **But** : le flux bancaire, les règles d'affectation, le rapprochement.
- **Dépend de** : L56.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L57) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : « Banque » 115, 127, 147, 161, 175, 189 (`{"v":"dos","t":"banque"}`) ; 092 « Banque » de la société (`{"v":"mc","t":"banque"}`), vu par `jmorel`, `srenaud`, `nlebrun`, `shaddad`, `lfontaine`, `jmasson`, `cferrand`, où la société dépose une pièce sur la ligne demandée ; la fenêtre « Joindre à une opération bancaire » d'une pièce : PILIQI propose les opérations sans pièce des comptes de banque que la personne voit, celles du montant de la pièce d'abord, puis celles de son mois, et le choix joint la pièce à l'opération et à l'écriture de son affectation, sans rien créer d'autre, avec son jeton et au journal d'audit de la société (`images-module-16/` N16.3-choix-operation-bancaire-laquelle-joindre-piece ; « Comptabilité de la société : clôture, banque et trésorerie », QW15-15, décision de Claude, option recommandée) ; tests : une opération d'un compte que la personne ne voit pas jamais proposée ; navigateur : chaque geste de la fenêtre.
- **Exigences** : `cahier/1` § 9, EF-M05-01 à EF-M05-11, RG-M05-01 à RG-M05-04 ; E-M05-01 à E-M05-03 ; formats CFONB, CAMT et OFX (`cahier/1` § 30).
- **Recette** : R10 (512, novembre 2027, ouverture 4 138 020 au débit : débits 1 653 000, crédits 4 186 940, solde 1 604 080 au débit) ; R11 (relevé 1 190 030, remise de 348 000 non créditée, prélèvements de 64 250 et 1 800 non comptabilisés : 1 538 030 des deux côtés, écart 0) ; R27, scénario de M18 joué ici avec l'écran Banque de la société (pièce du virement de 45 000 déposée par la société sur la ligne : demande passée à « reçu »).
- **Marques** : « Attend le choix de l'éditeur : agrégateur bancaire, EBICS ou DSP2 (S116) ». 
- **Partage avec les autres lots** : la banque de la société (import de ses relevés, `comptes_bancaires_societe`, `operations_bancaires`) est dans L103 ; ce lot y ajoute ce que le comptable fait chez son client, sur les mêmes tables, les mêmes écrans et le même code.

#### L58 · Lettrage et balance âgée (M06)

- **But** : lettrer les comptes de tiers, à la main et automatiquement, et la balance âgée.
- **Dépend de** : L57.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L58) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : dans « Comptes » (L54) ; la balance âgée.
- **Exigences** : `cahier/1` § 10, EF-M06-01 à EF-M06-10, RG-M06-01 à RG-M06-03 ; E-M06-01 à E-M06-03.
- **Recette** : R12 (client C0108, 3 factures, 3 règlements dont un acompte : lettres A et B soldées, c partiel, solde 328 000 au débit) ; R13 (5 clients au 30/11/2027 : total 2 196 200, plus de 90 jours 298 000).
- **Marques** : Écrans « balance âgée et lettrage automatique (E-M06-02, E-M06-03) » : la balance âgée et les propositions de lettrage sont dessinées (`images-module-16/` (N16.3, R16.6, N16.5) ; `images-module-11/` (N11.6)) ; ni acceptation par lot ni refus d'une proposition : la règle ne les demande pas (« Comptabilité de la société : clôture, banque et trésorerie », « tout autre lettrage est proposé, jamais créé seul »), ils ne se codent pas (décision de Claude, option recommandée).

#### L59 · Éditions (M07)

- **But** : consultation de compte, journal, centralisateur, grand livre, balance, recherche d'écritures.
- **Dépend de** : L58.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L59) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : dans « Comptes » et « Écritures ».
- **Exigences** : `cahier/1` § 11, EF-M07-01 à EF-M07-08, RG-M07-01 à RG-M07-03 ; E-M07-01 à E-M07-03 ; exports PDF et XLSX (S112).
- **Recette** : R01 (balance 2026 à six colonnes : ouverture 24 460 000, mouvements 342 333 000, clôture 109 592 000, débit égal au crédit dans chaque paire) ; R02 (bénéfice 2026 de 9 815 000) ; R10, rejoué sur le grand livre du 512 (L57).

#### L60 · TVA du dossier et déclarations (M08)

- **But** : la déclaration de TVA du dossier, son accord par le propriétaire du client, sa télétransmission, l'IS et l'échéancier fiscal.
- **Dépend de** : L59, L35, L41.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L60) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : « TVA » 118, 130, 150, 164, 178, 192 (`{"v":"dos","t":"tva"}`) ; 094 « Déclarations » de la société (`{"v":"mc","t":"decl"}`), vu par `jmorel`, `srenaud`, `nlebrun`, `shaddad`, `lfontaine`, `jmasson`, `cferrand` ; 217 « Échéancier » (`{"v":"ech"}`), vu par `claire`, `paul`, `ines`, `sarah`, `marc` ; l'onglet « TVA » après « Relancer le client » : tant que l'accord manque, le chef de mission relance le propriétaire à la main, une fois par jour au plus et par CA3, jamais d'elle-même ; la relance renvoie le même avis par la cloche et par un e-mail sans contenu, porte son jeton et s'inscrit au journal d'audit du cabinet et à celui de la société (`images-module-17/` R17.1-tva-relance-envoyee ; « Déclaration de TVA », QW15-10, décision de Claude, option recommandée) ; tests : une seconde relance le même jour refusée sans rien envoyer ; navigateur : « Relancer le client ».
- **Exigences** : `cahier/1` § 12, EF-M08-01 à EF-M08-21 (dont la marge EF-M08-15, la TVA estimée, les droits à déduction, OSS, DOM, recharges et dépôt-vente), RG-M08-01 à RG-M08-04 (RG-M08-01 : montants déclarés arrondis à l'euro, écart sur un compte paramétrable) ; E-M08-01 et E-M08-03 ; E-M08-02 (acomptes et solde d'IS) se code en L66, une fois le résultat fiscal calculé.
- **Règles** : S80 (le propriétaire seul donne l'accord sur la CA3 préparée par le cabinet, ou pose une question ; le cabinet télétransmet dès l'accord ; une société sans cabinet lié ne prépare pas sa CA3 dans PILIQI) ; S98, S99, S100 ; S15, S16 ; Q5.
- **Calculs** : arrondi à l'euro ligne par ligne sur la CA3 seulement (123 449 → 1 234 €, 49 centimes au compte d'arrondi) ; ligne 22 = ligne 27 de la déclaration déposée juste avant, ou le crédit de départ.
- **Recette** : R09 (CA3 d'octobre 2027, encaissements 7 150 000 HT, déductible 698 200 : ligne 08 1 430 000, ligne 28 731 800 ; écriture 44571 débit 1 430 000, 44566 crédit 698 200, 44551 crédit 731 800) ; R21 (dossier au régime simplifié jusqu'au 31/12/2026, chiffre d'affaires 2026 de 64 000 000 : CA3 trimestrielle dès le premier trimestre 2027, dernière CA12 avant le 04/05/2027, aucun acompte en 2027).
- **Marques** : « Partenaire EDI : le principe est tranché (`cahier/4` · R185, option recommandée de Q13.1) ; le partenaire et son contrat se choisissent à l'étape 12 (`cahier/1` § 30, S116) ». 

#### L61 · Immobilisations (M09)

- **But** : le fichier des immobilisations, les plans d'amortissement, les dotations.
- **Dépend de** : L59.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L61) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : le fichier, la fiche et la génération des dotations (E-M09-01 à E-M09-03).
- **Exigences** : `cahier/1` § 13, EF-M09-01 à EF-M09-12, RG-M09-01 à RG-M09-04.
- **Recette** : R14 (1 850 000 HT, mise en service le 01/04/2026, linéaire sur 7 ans : 2026 198 214 ; 2027 264 286 ; VNC au 31/12/2027 1 387 500 ; dernière annuité en 2033 66 070) ; R15 (dotations 2027 : 264 286 + 100 000 + 640 000 + 73 333 = 1 077 619).
- **Marques** : Écrans « aperçu de l'écriture des dotations (E-M09-01 à E-M09-03) » : l'aperçu de l'écriture des dotations est dessiné (`images-module-11/` N11.9, fenêtre « Valider le travail ») ; un exercice hors « Tenue dans PILIQI » n'a pas de fiches d'immobilisation (« Comptabilité de la société : clôture, banque et trésorerie », « dans tout autre exercice, aucune fiche ne naît ») ; les fiches de la société sont dessinées : `images-module-11/` (N11.8, N11.17, N11.9). 

#### L62 · Travaux d'inventaire (M10)

- **But** : charges et produits à rattacher, provisions, extournes.
- **Dépend de** : L61.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L62) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : dans « Écritures » et « Contrôles » ; la maquette montre les travaux d'inventaire à l'étape 3 de la clôture (`images-module-17/` N17.1), et le code les y met.
- **Exigences** : `cahier/1` § 14, EF-M10-01 à EF-M10-09, RG-M10-01 à RG-M10-03.
- **Recette** : R16 (au 31/12/2027 : 418 débit 648 000, 486 débit 360 000, 487 crédit 200 000, extournes au 01/01/2028) ; R17 (créance de 298 000 TTC, risque 50 % : reclassement en 416 de 298 000, base HT 248 333, dotation 124 167).
- **Marques** : Écrans « travaux d'inventaire » : dessinés et acceptés (décision de l'éditeur) : `images-module-17/` (N17.1) ; `images-module-11/` (N11.9).

#### L63 · Révision et supervision (M11)

- **But** : le tableau de bord du dossier, les feuilles maîtresses, la revue analytique, la supervision ; les entrées de la file « À traiter » se fondent dans l'« À faire » de l'accueil du cabinet, sans page ni entrée de menu à part (étude de la partie 15, Q15.2, option recommandée).
- **Dépend de** : L62.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L63) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : « Contrôles » 119, 131, 139, 152, 166, 180, 193 (`{"v":"dos","t":"ctrl"}`) ; 216 « À traiter » (`{"v":"queue"}`), vu par `claire`, `paul`, `ines`, fondu dans l'« À faire » de l'accueil du cabinet (R15.2 de l'étude de la partie 15). La feuille maîtresse d'un cycle de révision, le réglage des cycles, le seuil de signification et les visas sont définis dans « Méthodes du cabinet » (étude W22, qui remplace QW15-11) et se codent une fois leurs écrans du lot W22 dessinés et acceptés.
- **Exigences** : `cahier/1` § 15, EF-M11-01 à EF-M11-13, RG-M11-01 à RG-M11-03 ; E-M11-01 à E-M11-04.
- **Recette** : R19 (601000 : 28 600 000 en 2026 contre 25 100 000 en 2025, +13,9 %, au-dessus du seuil de 10 % : commentaire obligatoire) ; R20 (84 200 000 HT comptabilisés, 83 850 000 déclarés : écart de 350 000 expliqué par la hausse des créances de 420 000 TTC ÷ 1,2).
- **Marques** : Écrans « revue analytique et supervision (E-M11-03, E-M11-04) » : la revue analytique (variations) et la supervision (visas) sont dessinées (`images-module-17/` (R17.2, N17.1)) ; ni ratios ni notes au superviseur : aucune règle ne les demande, ils ne se codent pas (décision de Claude, option recommandée).

#### L64 · Clôture de l'exercice (M12)

- **But** : l'assistant de clôture, les à-nouveaux, l'affectation du résultat.
- **Dépend de** : L63.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L64) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : l'assistant de clôture (E-M12-01).
- **Exigences** : `cahier/1` § 16, EF-M12-01 à EF-M12-08, RG-M12-01 à RG-M12-04.
- **Recette** : R04 (120 crédité de 9 815 000, à-nouveaux 2027 équilibrés à 34 777 000) ; R05 (assemblée du 25/06/2027, dividendes de 4 000 000 : 120 débit 9 815 000, 457 crédit 4 000 000, 110 crédit 5 815 000, 1061 inchangé, déjà à 10 % du capital de 2 000 000) ; R24 (compte 471 à 45 000 : clôture refusée, motif affiché, lien vers l'opération en attente).
- **Tests propres** : une étape irréversible demande une confirmation et se trace ; les à-nouveaux sont équilibrés au centime.
- **Marques** : Écrans « aperçu des écritures de clôture, des à-nouveaux et de l'affectation du résultat (E-M12-01) » : l'écriture d'affectation et de distribution proposée est dessinée et acceptée (décision de l'éditeur) : `images-module-18/` N18.9 ; aucune règle ne demande d'aperçu des écritures de clôture avant la clôture (« Comptabilité de la société : clôture, banque et trésorerie ») : il ne se code pas ; les étapes de la clôture sont dessinées : `images-module-17/` (N17.1) ; `images-module-11/` (N11.10) ; `images-module-18/` (R18.3). 

#### L65 · FEC du dossier (M13)

- **But** : générer, contrôler et importer le FEC du dossier.
- **Dépend de** : L64.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L65) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : dans « Écritures » ou « Contrôles ».
- **Exigences** : `cahier/1` § 17 (format, 18 champs), EF-M13-01 à EF-M13-07, RG-M13-01 à RG-M13-02.
- **Recette** : R18 (FEC 2026 : fichier `001234566FEC20261231.txt`, 18 champs, totaux égaux à la balance, aucune anomalie avec l'outil Test Compta Demat).
- **Règles** : S76 (le cabinet lié produit son FEC dans son dossier).

#### L66 · Liasse fiscale, impôt sur les sociétés et dépôt noté (M14)

- **But** : le résultat fiscal, l'impôt sur les sociétés et ses acomptes, la liasse et les déclarations annuelles, que le cabinet dépose hors de PILIQI, et la note de leur dépôt.
- **Dépend de** : L65.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L66) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : « Conseil et IS » 120, 132, 153, 167, 181, 194 (`{"v":"dos","t":"conseil"}`), pour l'IS, vus par `claire`, `paul`, `ines`, `sarah` ; la liasse (E-M14-01).
- **Exigences** : `cahier/1` § 18, EF-M14-01 à EF-M14-10, RG-M14-01 à RG-M14-02 ; E-M08-02 (acomptes et solde d'IS, `cahier/1` § 12).
- **Calculs** : IS au taux réduit de 15 % jusqu'au plafond de la loi, puis 25 %, d'après les textes en vigueur pour l'exercice.
- **Recette** : R03 (résultat fiscal 12 520 000, soit 9 815 000 plus l'IS réintégré : 637 500 à 15 % de 4 250 000 et 2 067 500 à 25 % de 8 270 000, IS 2 705 000) ; R06 (bilan 2026 : actif = passif = 28 792 000, capitaux propres 19 715 000).
- **Règles** : « Comptabilité de la société », « Liasse fiscale » (PILIQI ne la transmet jamais) ; « Déclaration de TVA », « Déclaration de TVA (CA3) » (la liasse, les déclarations de résultats, les relevés de l'impôt sur les sociétés et les comptes ne passent jamais par le partenaire EDI) ; « Production comptable du cabinet » et « Livrables de fin d'exercice » (dépôt noté, remis au client) ; R171, R262, R265.
- **Marques** : Écrans « contrôles de la liasse et comptes d'origine case par case dans le dossier (E-M14-01) » : les comptes d'origine case par case sont dessinés (`images-module-11/` N11.11, qui fait foi pour la liasse du dossier, N17.2 n'en montrant que le résumé) ; aucune règle ne définit de contrôle propre à la liasse : il ne se code pas ; la liasse, ses imprimés et son dépôt noté sont dessinés : `images-module-17/` (N17.2, E17.1) ; `images-module-11/` (N11.11). La marque « Attend le choix de l'éditeur : partenaire EDI-TDFC (S116) » est retirée : PILIQI ne transmet pas la liasse (étude de la partie 17, Q17.4, option recommandée, et C17.2).

#### L67 · Plaquette et attestation (M15)

- **But** : composer la plaquette et les états financiers, l'attestation, et les remettre au client (« Remettre au client », étude de la partie 17, C17.6).
- **Dépend de** : L66.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L67) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : E-M15-01, E-M15-02 ; la remise dans 091 « Documents » de la société.
- **Exigences** : `cahier/1` § 19, EF-M15-01 à EF-M15-09, RG-M15-01 à RG-M15-03.
- **Recette** : R07 (soldes intermédiaires 2026 : valeur ajoutée 49 850 000, 59,2 % ; EBE 14 880 000, 17,7 % ; résultat d'exploitation 12 735 000 ; résultat net 9 815 000, 11,7 % ; CAF 11 960 000). L'attestation de présentation (EF-M15-04) ne se signe qu'après le visa de la révision (RG-M15-02).
- **Règles** : S40 (un livrable remis au client se copie dans la société du client et lui reste à la fin du lien).
- **Marques** : Écrans « fenêtre « Composer » de la plaquette et son aperçu paginé (E-M15-01, E-M15-02) » : la plaquette est un seul PDF que PILIQI produit, sans composition (« Production comptable du cabinet », QW13-3, décision de Claude, option recommandée) : la fenêtre « Composer » et le « Modèle du cabinet » que montre `images-module-17/` N17.3 ne se codent pas ; la remise de la plaquette est dessinée (N17.3) ; la plaquette et sa remise sont dessinées : `images-module-17/` (N17.3). « Attend le choix de l'éditeur : signature électronique eIDAS (S116) ».

#### L68 · Approbation et dépôt au greffe (M16)

- **But** : l'approbation des comptes et la note de leur dépôt au greffe, fait hors de PILIQI.
- **Dépend de** : L67.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L68) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : dans « Conseil et IS » et « Juridique ».
- **Exigences** : `cahier/1` § 20, EF-M16-01 à EF-M16-05, RG-M16-01 à RG-M16-02.
- **Marques** : « Attend le choix de l'éditeur : signature eIDAS (`cahier/1` § 30, S116) ». Écrans « approbation et dépôt » : dessinés et acceptés (décision de l'éditeur) : `images-module-18/` (R18.3, R18.4, N18.3, E18.2) ; `images-module-17/` (E17.1, N17.10) ; `images-module-11/` (N11.11). Le dépôt au guichet unique et au greffe n'attend plus de choix : PILIQI ne dépose pas les comptes, le dépôt fait hors de PILIQI se note (« Comptabilité de la société », « Comptes annuels » ; « Production comptable du cabinet », « Livrables de fin d'exercice » ; étude de la partie 17, D6).

#### L69 · Gestion interne du cabinet (M17)

- **But** : le portefeuille de production, l'échéancier du portefeuille, le temps, les lettres de mission et les honoraires, la veille.
- **Dépend de** : L68.
- **Entrée** : les fiches de ses tables (3.2).
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L69) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : « Mission » 121, 133, 140, 154, 168, 182, 195 (`{"v":"dos","t":"mission"}`) ; 097 « Mission et honoraires » de la société (`{"v":"mc","t":"mission"}`), vu par `jmorel`, `srenaud`, `nlebrun`, `shaddad`, `lfontaine`, `jmasson`, `cferrand` ; 220 « Veille et mises à jour » (`{"v":"params"}`), vu par `claire`, `paul`, `ines`, `sarah`, `marc` ; le portefeuille de production complète 209 ; « Mon temps » avec une saisie corrigée, une retirée et une reprise dans une facture d'honoraires émise : chacun corrige ou retire ses seules saisies, en ajout seul, la correction gardant l'ancienne valeur et le retrait marquant la saisie « Retirée le JJ/MM/AAAA » sans l'effacer, le total ne la comptant plus ; un temps repris dans une facture d'honoraires émise ne se corrige ni ne se retire ; chaque geste avec son jeton et au journal d'audit du cabinet (`images-module-17/` N17.4-mon-temps-corrigee-retiree-facturee ; « Équipe et dossiers du cabinet », QW15-12, décision de Claude, option recommandée) ; tests : la saisie d'un autre membre jamais corrigée ni retirée ; navigateur : chaque geste de N17.4-mon-temps-corrigee-retiree-facturee.
- **Exigences** : `cahier/1` § 21, EF-M17-01 à EF-M17-09, RG-M17-01 à RG-M17-02 ; E-M17-01 à E-M17-03 ; la vigilance contre le blanchiment, jamais visible de la société (R29, joué en L70).
- **Règles** : « Cabinets d'expertise comptable » ; l'abonnement d'un cabinet et celui de ses clients, chacun payant le sien : « Abonnements » (renvoi à L83) ; S106.
- **Types d'activité (TA)** : « Honoraires à facturer », dans l'espace du cabinet, prépare les factures ; la facture elle-même est une facture ordinaire de l'établissement du cabinet (numérotation, calcul ligne par ligne, avoirs, paiements, relances, caisse et clôtures, facture électronique) ; ses clients sont des fiches clients de son établissement, nées par « Depuis un dossier », chacune reliée au dossier d'un client lié (« Cabinets d'expertise comptable, suite », « Garde « client lié » ») ; côté client, la facture arrive comme toute facture d'un fournisseur, par sa plateforme agréée, et 097 la montre comme une facture reçue ; aucune écriture ne passe d'une société à l'autre (TA, partie 5). `honoraires_a_facturer` est une table du cabinet, et non du lien, ses clés composées allant au dossier, à la lettre de mission, à l'établissement de facturation et à la facture émise, aucune vers la société du client ni vers un de ses établissements (« Tables de la base » ; étude de la partie 17, C17.9). Tests : une facture d'honoraires émise dans l'établissement du cabinet, jamais dans celui d'un client ; isolation : un autre cabinet ne lit jamais ses honoraires.
- **Marques** : Écrans « temps et facturation (E-M17-03) ; établissement du cabinet (factures d'honoraires, clients, caisse) et « Honoraires à facturer » (TA, partie 7.1) » : le temps, la facturation et « Honoraires à facturer » sont dessinés (`images-module-17/` (N17.4, R17.4, F17.12, N17.5) ; `images-module-1d/` (REF-13-menu-proprietaire-panneau-du-cabinet, E4.3) ; `images-module-2c/` (PR6)) ; l'établissement du cabinet a les écrans de tout établissement (REF-13), lus selon ses activités. « Attend le choix de l'éditeur : signature électronique eIDAS des lettres de mission (S116) ».

#### L70 · Fin d'un lien (M18)

- **But** : ce qui reste à chacun quand un lien ou une déclaration prend fin, et le cabinet ou l'expert-comptable suivant, qui reprend tout de la société. La comptabilité, les données, les vues et les écrans restent à la société, avec ou sans comptable (décision de l'éditeur).
- **Dépend de** : L69.
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-cabinets.md`, `tests-feature-1.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - reçoit de L01, déjà renommés, 1 fichier, qu'il garde ensuite tels quels : `MettreFinAuLienAction.php` ;
  - tests : 1 fichier de tests existant (1 gardé avec toutes ses assertions), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les écrans 093, 098, qu'aucune ligne de `cahier/8` ne cite, les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** : 093 « Comptabilité » (`{"v":"mc","t":"compta"}`), vus par `jmorel`, `srenaud`, `nlebrun`, `shaddad`, `lfontaine`, `jmasson`, `cferrand`.
- **Exigences** : `cahier/1` § 22, EF-M18-01 à EF-M18-18, RG-M18-01 à RG-M18-07 ; `cahier/1` § 32 (réversibilité au départ).
- **Règles** : « Cabinets d'expertise comptable, suite » (« Causes de la fin d'un lien », « Même travail ») ; « Tables de la base, suite » (dernière facture d'un dossier au lien terminé, lectures de la fin du lien) ; « Équipe et dossiers du cabinet » (dossier au lien terminé) ; « Échanges entre le comptable et la société » (rien ne se copie ; l'équipe d'un dossier au lien terminé lit les seuls échanges de ce lien, en lecture seule ; les demandes ouvertes « Close, lien terminé »). Le départ d'un cabinet, « Quitter PILIQI » : L83.
- **Recette** : R25 (liaison acceptée et tracée des deux côtés) ; R28 (fin du lien : la société garde ses données ; le cabinet garde ses outils internes et lit encore les échanges de son lien).

### 3.10 Autres missions du cabinet (M19 à M25)

Ce qui vaut pour chaque lot de cette partie : les mêmes règles qu'en 3.9 (entrée, écrans, isolation, montants, lois, recette, tests, fait), avec en plus :

- **Entrée** : les fiches des tables de chaque lot (3.2) ; « Autres missions du cabinet ». La paie se calcule hors de PILIQI (étude de la partie 18, Q18.1, option recommandée, et Q18.3, option recommandée).
- **Confidentialité** : les données des salariés ne se lisent, côté cabinet, que par le gestionnaire de paie et le signataire du dossier, le propriétaire du cabinet sans ces rôles ne lisant que les totaux du mois et l'état des DSN ; côté société, que par le propriétaire et par les comptes à qui il coche la case de société Paie, chacun pour les seuls établissements employeurs de sa portée. Le foyer fiscal du dirigeant ne se lit, côté cabinet, que par l'équipe du dossier du foyer selon ses rôles et par le propriétaire du cabinet ; côté société, pour son seul foyer, par le dirigeant concerné (S84 ; RG-DR-09 ; ENF-23 ; étude de la partie 18, C18.7 et D7). Chaque consultation se trace au journal d'audit.
- **Barèmes** : taux, plafonds et barèmes se mettent à jour avant leur date d'effet (RG-M25-02, ENF-21) ; chaque écran de calcul affiche la date des barèmes qu'il emploie (RG-M21-01, S106). PILIQI ne tient aucun barème de paie (EF-M19-03) ; l'estimation de l'impôt sur les sociétés lit la table datée des taux de son exercice (étude de la partie 18, Q18.1, option recommandée, et D5).

#### L71 · Social et paie (M19)

- **But** : les pièces de paie de chaque mois et de chaque établissement employeur, déposées avec les montants de chaque salarié repris du journal de paie et les totaux du dépôt ; les variables du mois reçues par un échange « Paie » ; la DSN suivie et son dépôt noté ; l'écriture de paie saisie au brouillard depuis le journal de paie ; la lecture par la société. La paie se calcule hors de PILIQI, qui ne tient ni fiche salarié ni bulletin calculé (étude de la partie 18, Q18.1, option recommandée, D1 et D2 ; Q18.2 reste ouverte).
- **Dépend de** : L70.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L71) ; le lot écrit tout ce qu'il décrit.
- **Écrans** :
  - 222 « Atelier Morel · Paie et DSN » (`{"v":"dos","t":"paie"}`), vu par `sarah`, gestionnaire de paie, et `claire`, signataire ; plus par `paul`, chef de mission, `ines`, collaboratrice, ni `marc`, juriste, que la maquette y laisse entrer (étude de la partie 18, M18.46 et F18.2) ;
  - 095 « Paie » de la société (`{"v":"mc","t":"paie"}`), vu par `jmorel` ;
  - 084 « Rémunérations » (`{"v":"fin","t":"remu"}`), vu par `jmorel`, `srenaud`.
- **Exigences** : `cahier/1` § 23, EF-M19-01 à EF-M19-14, RG-M19-01 à RG-M19-05 ; E-M19-01 à E-M19-04 ; reprise des pièces de paie de l'année et des DSN déjà déposées (`cahier/1` § 32) ; ENF-24 sans objet, PILIQI ne calculant aucun bulletin.
- **Règles** : S84 ; « Autres missions du cabinet », « Missions d'un dossier », « Où vivent la paie et la vie sociale », « Paie », « DSN » ; « Comptes et équipe » pour la case de société Paie, bornée aux établissements de la portée du compte ; « Isolation : lectures permises aux cabinets et entre cabinets et sociétés » (partage « paie » d'un lien) ; « Vendeurs et tableau de bord » (DSN dans l'« À faire »).
- **Calculs** : les totaux d'un dépôt s'établissent au dépôt depuis ses lignes, puis ne se recalculent jamais ; le total des nets à payer du mois égale le virement des salaires en banque, sinon une alerte (RG-M19-04) ; l'écriture du journal PA est équilibrée ; l'échéance de la DSN au 5 ou au 15 du mois suivant, reportée au jour ouvrable suivant.
- **Recette** : R30 (journal de paie et 8 bulletins établis hors de PILIQI et déposés pour l'établissement employeur, brut total 2 805 000, cotisations patronales 729 300 : totaux du dépôt égaux à ses 8 lignes ; nets à payer 2 146 000, égaux au virement du 26/11/2027 rapproché en banque ; écriture du journal PA saisie au brouillard, équilibrée à 3 534 300 ; DSN « à déposer », échéance le 15/12/2027) ; R31 (variables du 25/11 envoyées par un échange « Paie » : absence « maladie » de K. Diallo du 18 au 20/11, sans motif ni certificat, prime de chantier de 15 000 pour T. Bernard, 6 heures supplémentaires de E. Masson, sortie de E. Masson le 30/11 à la fin de son CDD : variables lues dans le cabinet par le gestionnaire de paie et le signataire seuls ; un certificat joint refusé ; bulletins, documents de sortie et DSN de fin de contrat faits hors de PILIQI, puis déposés et notés).
- **Tests propres** : un dépôt ne se modifie plus ; un nouveau dépôt du même mois et du même établissement le remplace après confirmation, le précédent restant lisible (RG-M19-01) ; un dépôt ou une note du cabinet refusé après la fin du lien ; un compte sans la case Paie ne voit aucun salaire, ni dans la page, ni dans un export, ni dans une recherche, ni dans l'« À faire » ; un compte « Paie » ne lit que les établissements employeurs de sa portée ; un collaborateur, un chef de mission ou un juriste sans rôle de paie dans le dossier non plus ; le propriétaire du cabinet sans ce rôle ne lit que les totaux et l'état des DSN ; une absence avec un motif médical ou un certificat refusée ; aucune DSN ne part de PILIQI.
- **Marques** : « Attend le choix de l'éditeur : canal de dépôt des DSN (étude de la partie 18, Q18.2, ouverte), import des logiciels de paie (`cahier/1` § 30, S116) » ; la DPAE et le coffre-fort électronique du salarié en sortent : PILIQI ne fait aucune DPAE et ne remet aucun bulletin (étude de la partie 18, Q18.1, option recommandée, et C18.8). Écrans « 222, 095 et 084 corrigés selon l'étude de la partie 18 (dépôt des pièces, DSN notée, lecture par la portée) » : les écrans 222, 095 et 084 sont corrigés selon l'étude de la partie 18 et acceptés (décision de l'éditeur) : `images-module-18/` (R18.2, N18.1, N18.2, E18.1, E18.3, N18.5) ; la fiche salarié et les entrées et sorties (E-M19-02, E-M19-04) n'ont plus d'écran à elles. 

#### L72 · Juridique des sociétés (M20)

- **But** : le dossier juridique, les associés et les réglages juridiques de la société, l'approbation annuelle et son délai, les décisions des associés signées hors de PILIQI et déposées, les distributions, leurs paiements et leurs 2777 notés, les opérations par étapes jusqu'au Kbis noté ; PILIQI ne tient aucun registre légal, ne fait rien signer, et les formalités se font sur le guichet unique, puis se notent (étude de la partie 18, D3, D4 et C18.8).
- **Dépend de** : L71, L68.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L72) ; le lot écrit tout ce qu'il décrit.
- **Écrans** :
  - 223 à 228 « Juridique » des dossiers (`{"v":"dos","t":"juridique"}`), vus par `paul`, `ines`, `marc` (227 par `paul`, `ines`) ;
  - 229 « Juridique » du cabinet (`{"v":"jur"}`), vu par `marc` ;
  - 096 « Juridique » de la société (`{"v":"mc","t":"jur"}`), vu par `jmorel`, `srenaud`, `nlebrun`, `shaddad`, `lfontaine`, `jmasson`, `cferrand`.
- **Exigences** : `cahier/1` § 24, EF-M20-01 à EF-M20-11, RG-M20-01 à RG-M20-03 ; E-M20-01 à E-M20-03 ; reprise des associés et des dirigeants, les registres en PDF (`cahier/1` § 32).
- **Règles** : « Autres missions du cabinet », « Approbation des comptes et décisions des associés », « Dividendes » ; « Isolation : lectures permises aux cabinets et entre cabinets et sociétés » (partage « juridique » d'un lien).
- **Calculs** : la dotation à la réserve légale proposée, un vingtième au moins du bénéfice diminué des pertes antérieures tant que la réserve n'atteint pas le dixième du capital ; le montant de chaque associé proposé au prorata de ses titres ; la mise en paiement au plus tard neuf mois après la clôture ; aucun prélèvement ni aucun prélèvement social calculé.
- **Recette** : R32 (transfert du siège : décision signée par les deux associés le 29/10/2027 hors de PILIQI, puis déposée, annonce publiée le 05/11, formalité faite sur le guichet unique le 08/11 et notée avec son récépissé ; l'opération reste « en cours » tant que le Kbis n'est pas noté ; à son retour, la nouvelle adresse entre dans la fiche du dossier et sur les factures).
- **Tests propres** : une opération ne passe « terminée » qu'au retour du Kbis (RG-M20-01) ; une écriture proposée reste en brouillard jusqu'à sa validation (RG-M20-03) ; un acte signé est archivé et visible de la société (RG-M20-02) ; une mise en paiement au-delà de neuf mois après la clôture refusée sans décision de justice jointe ; un montant d'associé changé sans motif refusé ; une décision ou une distribution du cabinet refusée après la fin du lien ; aucun geste de signature ni de registre ; « Saisir l'écriture » de la fenêtre « Déposer une décision » ne se montre qu'à qui tient la comptabilité de l'exercice où tombe la décision (« Tenue dans PILIQI » : le propriétaire, l'expert-comptable déclaré ou le cabinet lié) et ouvre, dans l'espace de la société comme dans celui du cabinet, la fenêtre de l'écriture d'affectation et de distribution de N18.9 (`images-module-18/`), aux données de la société, saisie au brouillard ; en « Tenue par mon cabinet », seul le dossier du cabinet la saisit, et en « Tenue hors de PILIQI », le bouton n'existe pas (« Comptabilité de la société » l. 17 à l. 19 ; « Autres missions du cabinet » l. 42 ; étude W18).
- **Marques** : « Attend le choix de l'éditeur : supports d'annonces légales (`cahier/1` § 30, S116) » ; le guichet unique et la signature électronique eIDAS en sortent : les formalités se font hors de PILIQI et se notent, et PILIQI ne fait signer aucun acte (étude de la partie 18, C18.8). 

#### L73 · Conseil, prévisionnel et pilotage (M21)

- **But** : le prévisionnel, les simulations, le pilotage, les dossiers de financement, d'évaluation, de transmission et de prévention. Le premier PILIQI n'en garde que l'estimation de l'impôt sur les sociétés et de ses acomptes, préparée par le collaborateur comptable ou le chef de mission et remise par le chef de mission ou le signataire, et les notes de conseil du cabinet, remises en PDF avec elle ; le reste vient après (étude de la partie 18, D5 et Q18.6, option recommandée).
- **Dépend de** : L72.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L73) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : « Conseil et IS » 120, 132, 153, 167, 181, 194 (`{"v":"dos","t":"conseil"}`), pour le conseil, vus par `claire`, `paul`, `ines`, `sarah` ; la publication dans 091 « Documents » de la société.
- **Exigences** : `cahier/1` § 25, EF-M21-01 à EF-M21-10, RG-M21-01 à RG-M21-03 ; E-M21-01 à E-M21-04.
- **Recette** : R33, après le premier PILIQI (prévisionnel 2028, trésorerie de 1 840 000 au 01/01/2028 : fin avril −1 100 000, mois en rouge et alerte ; fin juin 2 304 500 ; aucune écriture comptable créée).
- **Tests propres** : le taux réduit de l'impôt sur les sociétés seulement avec ses trois conditions cochées ; la limitation du dernier acompte, case « minoration » cochée, proposée seulement quand il dépasserait ce qui reste dû, jamais à 250 millions d'euros de chiffre d'affaires ou plus ; une estimation remise ne change plus, une nouvelle la remplace ; une simulation ne crée jamais d'écriture (RG-M21-02) ; changer une hypothèse déjà chargée recalcule le plan dans la page, sans appel au serveur (test en navigateur : zéro requête) ; enregistrer les hypothèses appelle le serveur et retient le prévisionnel.
- **Marques** : Écrans « prévisionnel, simulations, pilotage, dossiers (E-M21-01 à E-M21-04) » : le prévisionnel, les simulations, le pilotage et les dossiers (E-M21-01 à E-M21-04) sont hors du premier PILIQI (étude de la partie 18, Q18.6, option recommandée ; « Autres missions du cabinet », « Conseil, missions particulières et déclarations complémentaires ») : ni ces écrans, ni leurs exigences, ni la recette R33, ni les tests des simulations et des hypothèses ne se codent ; ce que le lot garde, l'estimation de l'impôt sur les sociétés et les notes de conseil, est dessiné (`images-module-18/` R18.1).

#### L74 · Fiscalité personnelle du dirigeant (M22)

- **But** : le dossier « foyer fiscal » du dirigeant, à part de la société, qui ne tient que des pièces, des notes et des échéances ; rien n'y est repris de la société, ni calculé, ni télétransmis (étude de la partie 18, D7 et Q18.5, option recommandée).
- **Dépend de** : L73, L71.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L74) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : E-M22-01 à E-M22-03 ; dans l'espace de la société, « Ma déclaration de revenus », visible du seul dirigeant concerné (`cahier/1` § 4.4).
- **Exigences** : `cahier/1` § 26, EF-M22-01 à EF-M22-10, RG-M22-01 à RG-M22-03 ; reprise des déclarations N-1 des dirigeants, en pièces (`cahier/1` § 32).
- **Isolation** : le foyer est un dossier du cabinet, à part de celui de la société ; il ne se lit que par le dirigeant concerné, l'équipe du dossier du foyer selon ses rôles et le propriétaire du cabinet, chaque consultation au journal d'audit du cabinet ; les autres associés n'y ont pas accès (RG-M22-01) ; rien de la société ne s'y lit (RG-M22-02).
- **Recette** : R34 (IFU 2027 de J. Morel remis par la société, dividendes 3 200 000, prélèvement déjà versé 409 600 : IFU déposé comme pièce du dossier du foyer ; échéance de la déclaration de revenus rappelée ; aucune case remplie et rien d'envoyé par PILIQI ; l'associée A. Perrin n'y a pas accès ; chaque consultation tracée).
- **Tests propres** : l'associée d'une même société, le propriétaire d'une autre société et un collaborateur sans rôle sur le foyer sont chacun refusés, sans message qui révèle l'existence du foyer.
- **Marques** : la marque « Attend le choix de l'éditeur : canal de transmission de la déclaration de revenus » est retirée : PILIQI ne télétransmet aucune déclaration de revenus (étude de la partie 18, Q18.5, option recommandée). Écrans « foyer fiscal (E-M22-01 à E-M22-03) » : dessinés et acceptés (décision de l'éditeur) : `images-module-18/` (N18.7). 

#### L75 · Missions particulières (M23)

- **But** : les attestations particulières, l'assistance au contrôle fiscal et URSSAF, les missions d'assurance, chacune avec sa lettre de mission et son rapport. Hors du premier PILIQI, qui ne garde que l'attestation particulière, remise comme un livrable de L68 (étude de la partie 18, Q18.6, option recommandée).
- **Dépend de** : L74.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L75) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : dans « Mission » (L69) ; E-M23-01 à E-M23-03.
- **Exigences** : `cahier/1` § 27, EF-M23-01 à EF-M23-07, RG-M23-01 à RG-M23-03.
- **Recette** : R35 (attestation de chiffre d'affaires 2026, exercice clôturé définitivement : 84 200 000 repris des écritures validées, avec la date d'extraction ; une fois signée, l'attestation est figée et publiée dans l'espace de la société).
- **Tests propres** : une attestation ne reprend que des écritures validées (RG-M23-01) ; un rapport signé est figé, une nouvelle version porte une nouvelle date et garde la précédente (RG-M23-02) ; chaque remise de FEC à l'administration se trace avec sa date, sa version et l'empreinte du fichier (RG-M23-03).
- **Marques** : Écrans « missions, attestation, contrôle fiscal (E-M23-01 à E-M23-03) » : les missions d'assurance, l'assistance au contrôle fiscal et la liste des missions (E-M23-01, E-M23-03) sont hors du premier PILIQI (étude de la partie 18, Q18.6, option recommandée) et ne se codent pas ; l'attestation particulière se remet comme un livrable de L68, dont la remise est dessinée (`images-module-17/` N17.3). « Attend le choix de l'éditeur : signature électronique eIDAS (S116) ».

#### L76 · Secteurs particuliers (M24)

- **But** : le référentiel de chaque dossier (PCG, BNC, SCI, LMNP, associations, agricole) et la consolidation. Hors du premier PILIQI, hors la déclaration 2035 d'un dossier en BNC (étude de la partie 17), que le lot garde (étude de la partie 18, Q18.6, option recommandée).
- **Dépend de** : L75.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L76) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : 137 « EI A. K. · Recettes et dépenses » (`{"v":"dos","t":"banque"}` du dossier en BNC) et 138 « EI A. K. · Déclaration 2035 » (`{"v":"dos","t":"bnc"}`), vus par `claire`, `paul`, `ines`, `sarah`.
- **Exigences** : `cahier/1` § 28, EF-M24-01 à EF-M24-06, RG-M24-01 à RG-M24-02.
- **Règles** : S96 (régime « activité exonérée de TVA », traité comme la franchise en base : aucune TVA affichée ni crédit de TVA ; un dossier en BNC n'a pas de page Charges).
- **Recette** : R36 (EI A. K. en 2035 : plan de comptes et formulaires chargés selon le référentiel ; FEC de trésorerie pour le BNC ; la SCI Les Marronniers en 2072, après le premier PILIQI).
- **Tests propres** : le référentiel ne change qu'au début d'un exercice, avec une table de passage des comptes (RG-M24-01) ; une filiale extérieure entre par un import, une filiale suivie dans PILIQI sans ressaisie (RG-M24-02).
- **Types d'activité (TA)** : le régime « Aucune TVA à déclarer : toutes nos opérations sont exonérées » (TA, D3) correspond au régime « activité exonérée de TVA » de S96 ; chaque ligne d'un tel dossier porte son motif (TA, D7).

#### L77 · Déclarations complémentaires (M25)

- **But** : détecter les déclarations moins courantes de chaque dossier, les placer dans l'échéancier, les noter faites avec leur pièce ou « sans objet » avec leur raison, et les montrer à la société ; PILIQI ne les prépare ni ne les transmet (étude de la partie 18, Q18.6, option recommandée).
- **Dépend de** : L76.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L77) ; le lot écrit tout ce qu'il décrit.
- **Écrans** :
  - 083 « Impôts et taxes » (`{"v":"fin","t":"impots"}`), vu par `jmorel`, `srenaud`, `drak` : impôt sur les sociétés (L66), échéances fiscales, coût de la paie et déclarations sociales (L71) ;
  - 085 « Associés et dividendes » (`{"v":"fin","t":"assoc"}`), vu par `jmorel`, `srenaud` : capital, associés, dividendes et 2777 notées (L72), déclaration 2035 (L76) ;
  - dans le dossier du cabinet, la liste des déclarations possibles, chacune à faire, faite hors de PILIQI et notée, ou « sans objet » (directive 28 de `cahier/1` § 4.5).
- **Exigences** : `cahier/1` § 29, EF-M25-01 à EF-M25-04, RG-M25-01 à RG-M25-02.
- **Recette** : R37 (dividendes de 4 000 000 versés le 09/07/2027, un fourgon utilitaire, aucune vente de biens dans l'Union, assujettie à la TVA : IFU rappelé, à déposer au plus tard le 15/02/2028 ; 2777 rappelée au plus tard le 15 du mois qui suit le paiement, puis déposée le 05/08/2027 hors de PILIQI et notée avec ses montants, base 4 000 000, prélèvement 512 000 et prélèvements sociaux 744 000, et sa pièce, aucun montant calculé par PILIQI ; véhicules, EMEBI et taxe sur les salaires « sans objet » avec leur raison ; étude de la partie 18, C18.5).
- **Tests propres** : une déclaration non due est marquée « sans objet » avec sa raison et jamais supprimée (RG-M25-01) ; la limite de chaque seuil, de part et d'autre.
- **Marques** : la marque « Attend le choix de l'éditeur : partenaire EDI et portail de la douane » est retirée : PILIQI ne transmet aucune déclaration complémentaire (étude de la partie 18, Q18.6, option recommandée). Écrans « déclarations complémentaires du dossier (directive 28 de `cahier/1` § 4.5) » : l'échéancier du dossier, ses échéances IFU et 2777 et leurs états « faite » et « sans objet » sont dessinés (`images-module-17/` (R17.5, E17.1, R17.1, F17.20) ; `images-module-18/` (R18.3, N18.3, E18.4)) ; la taxe sur les salaires, l'état récapitulatif et l'enquête statistique des échanges de biens en sont d'autres lignes ; les taxes sur les véhicules ne sont pas dans la règle (« Autres missions du cabinet », Q18.6 a) et ne se codent pas. 

### 3.11 Étapes 7 à 13 de la feuille de route

Les écrans de ces étapes sont dessinés : chaque lot les cite dans son « Écrans », et ses tables dans son « Entrée ».

#### L78 · Stock avancé (étape 7)

- **But** : l'inventaire de comptage, les fiches de comptage, de casse et de transfert, le don, les catégories, les unités, les étiquettes de prix, l'import de clients, de services, d'articles fabriqués et de fournisseurs, l'import d'un inventaire d'ouverture en brouillon, jamais d'un produit suivi en stock, et la sortie du stock à la cession d'un établissement (étude de la partie 19, C19.1).
- **Dépend de** : L19, L77.
- **Entrée** : les fiches de ses tables (3.2) et de celles qu'il change (`produits`, `services`, `clients`, `lignes_inventaire_ouverture`, `mouvements_stock`, `periodes_activite`, lignes de vente et d'achat) ; la quantité du livre gardée après chaque mouvement (M5.43 de l'étude de la partie 5), sans laquelle l'écart d'une ligne de comptage ne se lit pas (M19.46).
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L78) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : 020 et 059 « Inventaire » (`{"v":"m","t":"inventaire"}`, L19) gagnent le comptage ; les fiches de casse et de transfert, le don, les catégories, les unités, les étiquettes, l'import et la fenêtre de cession complétée attendent leur image. L'aperçu du PDF de l'état du stock à une date est dessiné (`images-module-1d/` images-module-05-E5.12-pdf-etat-du-stock).
- **Ce que le lot écrit** :
  - la fiche de comptage, la fiche de casse et la fiche de transfert : documents numérotés de l'établissement, avec un motif, validés par le propriétaire, un responsable de l'établissement ou un compte à qui l'autorisation « ajuster le stock » est cochée ; l'inventaire complet et le comptage partiel, à plusieurs et à l'aveugle ; la casse avec ses motifs (destruction et sa raison, perte, vol avec ou sans plainte, don), ses pièces et sa TVA déduite à reverser ; le transfert en sortie et en entrée, sans lien en base entre les deux établissements (étude de la partie 19, D1 à D3, Q19.2 et Q19.3) ;
  - à la validation, un mouvement par ligne au grand livre du stock, qui désigne la fiche ; la garde en base qui refusait tout ajustement reste : elle refuse tout ajustement sans fiche validée ; la TVA à reverser va en ligne 15 de la CA3 et fait son écriture ;
  - les catégories et les unités, propres à l'établissement, et les étiquettes de prix (Q19.1) ;
  - l'import de clients, de services, d'articles fabriqués et de fournisseurs, et d'un inventaire d'ouverture en brouillon, dont les produits naissent à sa validation, pour la reprise d'un établissement par une autre société : le fichier se lit, jamais les données de l'ancienne société, et aucun import ne crée de produit suivi en stock (C19.1, D4, D5, Q19.6) ;
  - à la cession d'un établissement, la fenêtre de cession complétée et la sortie du stock au coût moyen par une tâche en file d'attente (D6, Q19.5).
- **Règles appliquées** : « Achats et stock », « Un ajustement du stock à la main », la règle du grand livre en ajout seul, « Comptage, casse et don », « Cession d'un établissement », « Limites » et « Isolation du stock avancé » ; « Clients, produits, fournisseurs », « Une référence produit est unique dans l'établissement », « Import », « Catégories et unités » et « Étiquettes de prix » ; « Déclaration de TVA » (ligne 15) ; « Comptabilité de la société » (écritures générées) ; « Écrans », quantités entières (S61) ; S70 (aucun compte d'un cabinet n'ouvre le panneau d'un établissement).
- **Calculs** : écart d'une ligne de comptage = quantité comptée moins quantité du grand livre à l'instant de la dernière saisie de la ligne (étude de la partie 19, C19.8) ; 7 comptés pour 9 au livre donnent un mouvement de −2 ; 9 comptés pour 9, aucun mouvement ; la valeur du mouvement suit la règle du coût moyen pondéré d'« Achats et stock » ; cas de référence de l'étude de la partie 19 (M19.58) : 7 comptés pour 9 à 2,5000 € donnent −5,00 € et 1,00 € de TVA à reverser (0,5000 € par unité) ; un don de 3 unités à une banque alimentaire, avec attestation, ne reverse rien ; un vol sans plainte de 2 unités nées d'un inventaire d'ouverture à 20 % sur 2,5000 € reverse 1,00 € ; une cession de 10 unités à 2,5000 € sort 25,00 €.
- **Tests** :
  - fiche sans motif refusée ; validée par le propriétaire, par un responsable, par un compte autorisé ; refusée à un vendeur sans l'autorisation et à tout compte d'un cabinet ;
  - quantité décimale refusée ; deux lignes du même produit refusées ;
  - un mouvement sans fiche validée refusé par la base ;
  - concurrence : deux fiches validées en même temps sur le même produit, une vente pendant la validation d'un comptage ;
  - import : une référence en double sans tenir compte de la casse refusée, une ligne sans quantité refusée, un fichier rejoué sans doublon ;
  - isolation : une fiche, une catégorie ou une unité d'un autre établissement ou d'une autre société n'est jamais lue ni désignée ;
  - navigateur : chaque geste du comptage et de la casse ; filtrer les lignes déjà chargées sans appel au serveur (zéro requête) ;
  - étude de la partie 19 (M19.56) : chaque cas de D1 à D6, la limite de douze mois du rappel de part et d'autre, deux comptes qui comptent la même fiche en même temps (groupe `concurrence`), deux validations simultanées, un import repris après une erreur, le même fichier importé deux fois, une formule dans une cellule, un fichier exécutable nommé `.csv`, une cession de 10 000 produits, chaque refus d'isolation (produit, catégorie, unité, pièce d'un autre établissement ; fournisseur d'une autre société), et chaque geste de chaque écran en navigateur ;
  - état du stock à une date : chaque produit suivi en stock de l'établissement, sa référence, son nom, sa quantité, son coût moyen, sa valeur HT et la date de sa dernière vente, puis le total de l'établissement ; en PDF et en Excel ; PILIQI propose la fin du dernier exercice ; une date à venir refusée ; un produit d'un autre établissement jamais compté (« Achats et stock »).
- **Vérification de l'isolation** : chaque nouvelle table, ses clés composées vers l'établissement, la garde du grand livre.
- **Types d'activité (TA)** : seuls les établissements « Revente d'articles » ont un stock ; un article fabriqué n'entre dans aucune fiche de comptage ni de casse (TA, parties 3.2 et 7.3).
- **Marques** : Écrans « comptage, casse, transfert, don, catégories, unités, étiquettes, import, cession » : dessinés et acceptés (décision de l'éditeur) : `images-module-19/` (N19.1, N19.2, N19.3, N19.5, N19.4, N19.9, E19.5, N19.6, N19.8, N19.7, E19.11, E19.9, E19.10, N19.10). « Achats et stock » (« Un ajustement du stock à la main ») ne laisse aucun compte d'un cabinet ni un expert-comptable de la société faire un ajustement, comme S70 ; le cabinet lié et l'expert-comptable déclaré lisent les fiches validées (étude de la partie 19, C19.4).
- **Partage avec les autres lots** : aucune fiche de transfert : « Achats et stock » et « Société et établissements » refusent tout transfert de marchandises entre établissements (Q19.2 bis) ; le lot fait la fiche de comptage et la fiche de casse, pas celle de transfert.
- **Fait** : CI verte ; étape 7 cochée.

#### L79 · Pièces jointes, contacts et coordonnées bancaires (étape 8)

- **But** : la pièce d'un achat, d'un avoir fournisseur ou d'une charge en plusieurs fichiers, contrôlés avant de rejoindre leur pièce et gardés dix ans tels qu'ils sont reçus ; les documents joints à un achat ou à un avoir fournisseur ; le contact d'un fournisseur ; le compte bancaire d'un fournisseur et les documents de sa fiche, dans l'espace de la société seulement (étude de la partie 20). Aucun contact ni document d'un client, d'un produit ou d'un document de vente (C20.2, C20.7).
- **Dépend de** : L78, L05, L14, L17, L18, L28, L34, L36, L38 (L13 n'en est plus : la partie 20 n'ajoute rien à la fiche d'un client).
- **Entrée** : les fiches de ses tables (3.2) et de celles qu'il change (`pieces_fournisseur`, `pieces_de_charge`, `fournisseurs`, `factures_achat`, `avoirs_fournisseur`).
- **Code existant** : aucun qui lui soit propre (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L79) ; le lot écrit tout ce qu'il décrit, et change les actions de la pièce que L17, L18 et L34 gardent du code existant (`JoindreDesPiecesAction.php`, `RetirerUnePieceAction.php` et celles de la pièce d'une charge), pour qu'un fichier retiré ou remplacé se garde au lieu d'être effacé (C20.1) ; la suppression d'un brouillon d'achat ou d'avoir fournisseur ou d'une charge non validée efface ses fichiers avec lui, retirés ou remplacés compris, seule la trace restant au journal d'audit, sans le contenu d'un fichier (« Caisse et clôtures » ; écart tranché par l'étude de la partie 21, `pieces_fournisseur.md` et `pieces_de_charge.md`).
- **Écrans** : 018, 019, 057, 058 et 073 (achats et avoirs fournisseur : pièce en plusieurs fichiers, documents joints, n° du bon de commande, « Sans pièce ») ; 002, 041 et 080 (pièce d'une charge) ; 017, 056 et 072 (contact du fournisseur) ; 014, 053 et 108 (documents joints dans le téléchargement) ; 113 et 114 (fichiers et documents joints lus par le comptable) ; la fenêtre « Joindre des fichiers », le bloc de la pièce, la section « Compte bancaire », la carte « Comptes bancaires à vérifier » de l'« À faire » de l'espace de la société, la section « Documents » de la fiche dans l'espace de la société et l'e-mail au propriétaire attendent leur image (N20.1 à N20.6). La carte « Comptes bancaires à vérifier » après « Vérifié après appel », que l'administrateur voit avec son seul groupe « À confirmer », est dessinée (`images-module-20/` N20.4-carte-apres-verifie-administrateur).
- **Ce que le lot écrit** :
  - la fenêtre de dépôt commune à la pièce, aux documents joints et aux documents d'une fiche : dix fichiers au plus par pièce, 10 Mo au plus par fichier, ordre réglable, contrôle en arrière-plan dans une zone que personne ne lit ; accepté, le fichier rejoint sa pièce dans la transaction qui relit son document dans son établissement ou sa société ; refusé, il s'efface aussitôt, le journal d'audit gardant son nom réécrit, sa taille, son empreinte, la raison, l'auteur et l'instant ; un document ne se valide pas tant qu'un de ses fichiers est en contrôle (D5, M20.48) ;
  - l'original gardé octet pour octet, avec son empreinte SHA-256 et l'instant de sa réception, et à côté sa copie d'affichage (copie nettoyée d'une photo, JPEG d'un HEIC) ; un PDF signé ou cacheté gardé avec sa signature, jamais refusé pour elle ; la case « C'est une facture papier », qui range les photos en un PDF sans traitement de l'image, avec son empreinte et l'instant de sa création, et la page d'aide « Numériser vos factures papier » (D2, R321, R326) ;
  - un fichier retiré ou remplacé dans un brouillon gardé dix ans et marqué, jamais effacé ; après la validation, « Ajouter une page » et « Ajouter une copie lisible » seulement ; le même fichier refusé deux fois sur un document (D2, C20.1, Q20.2 a) ;
  - les documents joints d'un achat ou d'un avoir fournisseur (bon de livraison, bon de commande, devis…), lus avec la pièce par le cabinet lié et l'expert-comptable déclaré sous la même case, une fois acceptés ; le n° du bon de commande de la société, mention de la facture, sur l'achat ; la vue « Sans pièce » des achats et des avoirs (D1, Q20.1 a, IL20.2) ;
  - le contact d'un fournisseur (nom et fonction), modifiable par « Fournisseurs : modifier » dans l'établissement et « Gérer les fournisseurs de la société » dans l'espace de la société, effacé trois ans après l'archivage de la fiche (D3, Q20.3 a) ;
  - le compte bancaire d'un fournisseur, dans l'espace de la société seulement : IBAN chiffré par la clé de l'application, ses quatre derniers caractères et une empreinte HMAC propre à la société, clé contrôlée par l'application avant le chiffrement et relue chaque nuit par une tâche filtrée par société ; un compte saisi par un administrateur attend la confirmation du propriétaire, avec la case de l'appel au fournisseur ; « Afficher l'IBAN » et « Copier l'IBAN » à la demande, journalisés ; « Comparer un IBAN » ; l'historique des comptes ; la double authentification à chaque geste sur un compte ; aucun virement ni fichier de virements ; au journal d'audit et dans les e-mails, jamais l'IBAN entier, seulement ses quatre derniers caractères (D4, Q20.4 a, Q20.5 a, Q20.6 a, C20.3, C20.4) ;
  - la comparaison du compte de paiement (BT-84) d'une facture électronique reçue au compte en cours de la fiche, et la carte « Comptes bancaires à vérifier » de l'« À faire » de l'espace de la société ; l'e-mail au propriétaire (D4, N20.4, N20.6) ;
  - les documents de la fiche d'un fournisseur (RIB reçu, attestation, conditions générales, catalogue), dans l'espace de la société seulement, retirés sans être effacés, jamais lus par un comptable (Q20.1 a, IL20.1) ;
  - les effacements de la nuit : le contact trois ans après l'archivage, l'IBAN chiffré d'un compte remplacé ou refusé dix ans après, la ligne d'un envoi trente jours après sa fin, par la fonction unique des effacements (« Caisse et clôtures ») ;
  - chaque geste avec son jeton de demande répétée et son entrée au journal d'audit ; jamais un compte d'un cabinet ni l'expert-comptable déclaré sur un contact, un compte ou un document d'une fiche (M20.49).
- **Règles appliquées** : « E-mails, journal d'audit, téléchargements, fichiers reçus », « Fichiers reçus » et toutes ses sous-puces ; « Achats et stock », « Achats » (pièce du fournisseur, pièce en plusieurs fichiers, documents joints, même fichier) ; « Charges et TVA » (pièce d'une charge) ; « Clients, produits, fournisseurs », « Contact, compte bancaire et documents d'un fournisseur » ; « Connexion et sécurité des comptes » (double authentification) ; « Comptes et équipe » (gestes réservés au propriétaire) ; « Vendeurs et tableau de bord » (« Comptes bancaires à vérifier ») ; « Facture électronique (SUPER PDP) » (« Import d'une facture reçue ») ; « Paiements et avoirs, demandes répétées » (« Demandes répétées ») ; « Caisse et clôtures » (« Conservation et effacements ») ; « Développement » (« Pièces et fournisseurs », « Sécurité ») ; « Isolation des sociétés et des établissements, lectures permises hors portée » et « Isolation : lectures permises aux cabinets et entre cabinets et sociétés » (lectures du cabinet) ; « Cabinets d'expertise comptable » (chemin d'une pièce) ; `cahier/4`, R320 à R326, S26, R47, R102, R120 et R222 ; S123.
- **Tests** :
  - permis et refusés pour chaque rôle (propriétaire, administrateur de tous les établissements, administrateur d'une sélection avec et sans « Gérer les fournisseurs de la société », responsable, vendeur, observateur, cabinet lié et ses rôles, expert-comptable déclaré) sur chaque geste ;
  - fichier contrôlé avant de rejoindre sa pièce, refusé s'il est infecté, d'un type non permis, d'un PDF dangereux, ou sans réponse de l'antivirus ; un PDF signé accepté ; un HEIC converti, un fichier nommé `.heic` qui n'en est pas un refusé ;
  - limites : 10 Mo exactement accepté, 10 Mo et un octet refusé ; dix fichiers acceptés, onze refusés ; un IBAN de 15 et de 34 caractères ; une clé juste, une clé fausse, un pays hors de la liste ; un n° de bon de commande de 35 caractères accepté, de 36 refusé ;
  - isolation : un fichier, un envoi en contrôle, un compte, un contact ou un document d'un autre établissement ou d'une autre société jamais lu ni écrit, même par son uuid, avec la même réponse qu'un uuid inconnu ; l'empreinte d'un même IBAN différente dans deux sociétés ;
  - conservation : un fichier retiré d'un brouillon reste lisible par le propriétaire ; un brouillon supprimé emporte ses fichiers, retirés compris, et le journal d'audit n'en garde que la trace ; un fichier d'un achat validé ou d'une charge validée ne s'efface pas ; un fichier refusé ne reste pas ; le contact s'efface trois ans après l'archivage, pas un jour avant ; l'IBAN d'un compte remplacé reste chiffré dix ans ;
  - concurrence (groupe `concurrence`) : deux onglets qui enregistrent un nouveau compte pour le même fournisseur, un seul « À confirmer » ; deux confirmations simultanées ; un dépôt accepté pendant la validation de l'achat ; deux dépôts du même fichier sur le même achat ;
  - « Vérifié après appel » : la facture quitte la carte, le geste porte son jeton et s'inscrit au journal d'audit de la société ; un administrateur, qui ne confirme pas le compte, garde le seul groupe « À confirmer » (« Vendeurs et tableau de bord » ; « Facture électronique (SUPER PDP) » ; « Demandes répétées ») ;
  - navigateur : chaque geste de N20.1 à N20.6 et des écrans cités ; le refus de taille sans appel au serveur ; la relecture des seuls envois en cours ; l'ouverture d'un bloc déjà chargé sans appel ; « Copier l'IBAN » sans appel.
- **Vérification de l'isolation** : chaque nouvelle table et chaque table changée, ses clés composées, ses déclencheurs et ses contrôles de la nuit (`0-controle-verifier-isolation.md`, « Tables connues »).
- **Marques** : Écrans « fenêtre « Joindre des fichiers », bloc de la pièce, compte bancaire, « Comptes bancaires à vérifier », documents d'une fiche, e-mail au propriétaire (N20.1 à N20.6) » : dessinés et acceptés (décision de l'éditeur) : `images-module-20/` (N20.1, N20.2, N20.3, N20.4, N20.5, N20.6). La marque « Attend le choix de l'éditeur : bibliothèque de conversion du format HEIC (S60) » est retirée : la règle la tranche, une bibliothèque libre ajoutée selon la règle des paquets (« E-mails, journal d'audit, téléchargements, fichiers reçus », « Fichiers reçus » ; étude de la partie 20, C20.8).
- **Partage avec les autres lots** : la fonction unique des effacements vient de L05.
- **Fait** : CI verte ; étape 8 cochée.

#### L80 · Données personnelles et conservation (étape 9)

- **But** : les demandes des personnes et leur réponse, l'export d'une personne, l'anonymisation et la limitation des clients, les durées de conservation et leurs effacements, l'avis d'une violation à la société, les registres, le départ d'une société, le sort des sociétés jamais validées, la démonstration publique sans traceur, l'analyse d'impact de la vérification par courrier.
- **Dépend de** : L79.
- **Entrée** : les fiches de ses tables (3.2) ; les gestes `demande_personne.noter`, `.prolonger`, `.rechercher`, `.exporter`, `.repondre`, `client.limiter`, `client.lever_limitation`, `client.anonymiser`, `exercice.effacer`, `depart.instruire`, `violation.lire` et `paie.exporter_salarie`, chacun avec son jeton, sauf la recherche.
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `config-et-outillage.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 1 fichier : `conservation.php` ;
  - ajoute les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** : « Données personnelles » de l'espace de la société et de l'espace d'un cabinet, la fiche d'une demande, la réponse, le registre prérempli, les durées, les violations signalées, « Après votre départ », l'attestation de départ et la page publique des sous-traitants (N21.1 à N21.11) ; les cartes de l'« À faire » et la fiche d'un client (E21.1 à E21.6) ; « Rémunérations » d'un administrateur d'une sélection et l'export de paie du cabinet (R21.1, R21.2) ; chacun attend son image. La lettre de prolongation du délai de réponse, en PDF, est dessinée (`images-module-21/` N21.4-pdf-lettre-de-prolongation).
- **Ce que le lot écrit** :
  - les demandes des personnes, de la société : la note, l'échéance au même quantième, la prolongation, la recherche dans les établissements, l'export d'une personne en CSV et en PDF dans un ZIP, la réponse en PDF ; l'anonymisation d'un client particulier ou entrepreneur individuel, refusée tant qu'une facture est due, qu'un devis envoyé attend sa réponse ou qu'un brouillon existe, et la limitation ; les documents émis gardent leurs mentions, conservés à part comme documents légaux (« Données personnelles » ; « Clients, produits, fournisseurs ») ;
  - l'avis d'une violation dans les 24 heures, par étapes, « Violations signalées » ; le registre prérempli ; la liste des sous-traitants et l'annonce d'un changement trente jours avant ; la transmission d'une demande par l'éditeur ; l'export complet d'une société ou d'un cabinet, avec les archives signées de la caisse de chaque établissement, livré sous 30 jours, puis l'attestation de départ (« Outillage », « Réversibilité ») ; l'instruction de départ et l'état des données d'une société qui part ;
  - les effacements de la liste fermée, chacun à son échéance, par une commande planifiée qui filtre explicitement par établissement ou par société : traces techniques après un an ; copies de pièces de la vérification dès la décision ; jetons après 30 jours ; téléchargements par période 7 jours après leur demande ; demandes d'inscription non confirmées ; invitations d'un cabinet 48 heures après leur fin, 7 jours pour une invitation refusée ; entrées d'audit de gestion des accès après 5 ans ; vérifications d'une société 5 ans après la fin de la relation ; identité du vendeur d'une ligne du livre de police dix ans après son inscription, le jour anniversaire ; demandes des personnes et leurs réponses cinq ans après la réponse ; export d'une personne au septième jour ; nom de contact d'un client professionnel trois ans après sa dernière activité ; documents, pièces, échanges et journaux d'un exercice clos depuis dix ans, sur l'accord du propriétaire ; fichiers d'une charge supprimée avant sa validation ou d'un brouillon d'achat ou d'avoir fournisseur supprimé ; données d'une société ou d'un cabinet qui part, après la livraison de son export complet, sa ligne et celles de ses établissements restant ;
  - la durée de conservation affichée, chacune avec son nom : opérations 10 ans, adresse IP et navigateur 1 an, entrées d'audit de gestion des accès 5 ans, données de vérification 5 ans après la fin de la relation (S161 ; C21.2 de l'étude de la partie 21) ;
  - le contrôle de la démonstration : les fichiers de la maquette ne chargent aucune ressource d'un autre site et leur politique de contenu interdit toute connexion et tout envoi de formulaire (« Démonstration : la maquette, réservée aux sociétés inscrites ») ;
  - l'analyse d'impact de la vérification des sociétés par courrier, tenue à jour dans le dépôt.
- **Règles appliquées** : « Données personnelles » en entier ; « Caisse et clôtures », « Conservation et effacements » et toutes ses sous-puces ; « Clients, produits, fournisseurs », « Fiche d'un client » ; « Comptes et équipe » (« Rémunérations ») ; « E-mails, journal d'audit, téléchargements, fichiers reçus » ; « Démonstration : la maquette, réservée aux sociétés inscrites », « Tout se passe dans le navigateur de celui qui la regarde » ; S11 ; S22 ; S161 ; `cahier/4`, R340 à R352.
- **Calculs** : échéances en jours du calendrier de l'établissement, ou de la société pour une demande ; une demande reçue le 31/01/2027 échoit le 28/02/2027, reçue le 31/01/2028 le 29/02/2028, reçue le 15/03/2027 le 15/04/2027 ; une ligne du livre de police inscrite le 26/11/2027 perd l'identité du vendeur le 26/11/2037, jamais le 25/11/2037 ni le 2038-01-01 (C21.1 de l'étude de la partie 21).
- **Tests** : chaque effacement la veille de son échéance (rien ne s'efface) et le jour même (l'effacement se fait) ; aucune autre suppression permise par la base ; un exercice clos depuis dix ans jamais effacé sans l'accord du propriétaire, et, effacé, chaque ligne restant, ses données remplacées ; un document émis jamais modifié par l'anonymisation de son client ; l'anonymisation refusée la veille du dernier paiement, permise le jour même ; une prolongation refusée après l'échéance ; un export qui ne contient que les établissements choisis et la personne demandée, effacé au septième jour, pas au sixième, refusé à un responsable pour un autre établissement ; une demande d'un autre établissement jamais lue depuis un établissement ; une recherche qui ne trouve rien dans une autre société ; un avis de violation qui ne nomme aucune autre société ; l'administrateur d'une sélection qui ne lit dans « Rémunérations » que ses établissements employeurs ; chaque ligne du livre lue par la recherche inscrite au journal des consultations ; concurrence : un effacement et une lecture de la même fiche, deux réponses à la même demande, deux instructions de départ ; lettre de prolongation : un PDF daté, que la société télécharge et envoie elle-même, qui dit la société, la personne, la date de réception, les droits demandés, l'échéance d'origine, la nouvelle échéance et le motif, avec le renvoi à l'article 12, § 3, du RGPD (« Données personnelles », QW15-14, décision de Claude, option recommandée) ; navigateur : chaque geste de chaque écran, en clair et en sombre.
- **Vérification de l'isolation** : chaque commande planifiée filtre par établissement ou par société, et `app:verifier-isolation` le contrôle.
- **Marques** : Écrans « N21.1 à N21.11, E21.1 à E21.6, R21.1 et R21.2 » : dessinés et acceptés (décision de l'éditeur) : `images-module-21/` (N21.1, N21.2, N21.3, N21.4, N21.5, N21.6, N21.7, N21.8, N21.9, N21.10, N21.11, E21.1, E21.2, E21.3, E21.4, E21.5, E21.6, R21.1, R21.2). La marque est levée par l'étude de la partie 21 (C21.1, C21.2).
- **Fait** : CI verte ; étape 9 cochée après CT3.

#### CT3 · Relance de la campagne après l'étape 9

- **But** : relancer la campagne sur tout ce que les lots d'avant elle dans l'ordre de 3.1 ont construit, comme le demande l'étape 9, dont la comptabilité générale de la société (L102 à L105).
- **Dépend de** : L80.
- **Code existant** : aucun fichier de `cahier/8-reprise-du-code-existant/` n'est à la campagne ; elle relance les tests des lots faits, tests existants compris, tels que les décrivent leurs fichiers de `cahier/7-tests-de-piliqi/tests-existants/`.
- **Ce que la campagne fait** : comme CT1, avec en plus un cabinet d'expertise comptable vérifié, son propriétaire et deux collaborateurs, lié à deux des sociétés, chacun des collaborateurs avec un dossier ouvert ; un dossier au lien terminé ; l'isolation entre deux cabinets, entre deux dossiers d'un même cabinet et entre deux collaborateurs ; les effacements de L80 à leur échéance.
- **Fait** : CI verte et rapport publié.

#### L82 · Paiement d'une facture par un lien Stripe, sur le compte Stripe de la société (étape 11)

- **But** : le paiement d'une facture émise par un lien envoyé par e-mail, sur le compte Stripe de la société, Stripe seul (décision de l'éditeur) : chaque société a son compte Stripe Standard, à son nom et sous son contrat, que le propriétaire connecte à PILIQI par Stripe Connect (OAuth des comptes Standard, décision de l'éditeur) ; PILIQI ne touche jamais l'argent du paiement ; le lien est au forfait, sans garde de fonction. Les sessions de paiement se créent ici sans commission, que L83 ajoute. Rien d'autre : ni connecteur d'outil comptable, ni API, ni lecture automatique des pièces.
- **Dépend de** : L07 et L08 (double authentification, alertes, jetons, e-mails) ; L21, L22 et L23 (factures, paiements, contre-passation, avoirs, remboursements notés) ; L24 et L26 (caisse sécurisée, mode « Paiement en ligne », clôtures) ; L27 (envois et relances) ; L97 (devis signé hors de l'établissement : sept jours) ; L103 (banque : versements proposés à l'affectation) ; L80 (conservation, effacements, violations, mention d'information des traceurs de Stripe).
- **Entrée** :
  - la décision de l'éditeur (S257-Q2) : stripe.js se charge sur la seule page publique du lien de paiement, comme le demande la clause « France » 9.1 des conditions de Stripe Connect, sans attendre de réponse écrite de Stripe, et seulement avec l'accord du client (« Intégrations et paiement en ligne », « Stripe.js se charge sur la seule page » ; S257-Q7, question posée à l'éditeur) ; l'éditeur relit ces conditions avant la mise en production (« Lois à relire avant leur lot », « L82 · Intégrations externes ») ;
  - la plateforme Stripe Connect de l'éditeur : son identifiant OAuth (`client_id`), ses clés et le secret de signature des notifications, dans la configuration de production, jamais en base, dans le dépôt ni dans un journal (« Administration de l'éditeur ») ;
  - les tables du paiement en ligne, d'après leurs fiches (`comptes_paiement_en_ligne` avec l'identifiant `acct_…`, son état, le nom lu, la confirmation et leurs dates, jamais une clé ni un jeton de la société ; les connexions en cours, uuid public du `state` et empreinte de son secret ; `liens_paiement`, `paiements_en_ligne`, `remboursements_signales`, `versements_prestataire` ; les notifications, uniques par compte et par événement ; la valeur `paiement_en_ligne` de `echanges_interfaces`).
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L82) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : N23.1 « Paiement en ligne » d'un établissement, qui ne lit que l'état du compte (non branché, en attente de vérification, branché, à reconnecter, en erreur, coupé, coupé d'office, débranché, vue du responsable ; l'écran dit « Connecté ») ; N23.3 (page publique du lien, avec le choix des traceurs de Stripe avant « Payer » et la page après « Refuser » ou « Accepter », et page du prestataire) ; N23.4 (retour) ; N23.5 « Intégrations » de l'espace de la société (propriétaire, administrateur), où le compte se connecte, se coupe et se reconnecte ; N23.7 ; N23.8 (compte de la société, connecté, non connecté et depuis un poste reconnu, et ses fenêtres : connecter, couper, double authentification) ; N23.9 ; N23.10 ; N23.11 (retour de Stripe Connect : confirmer le compte, nom différent, compte refusé, connexion qui n'a pas abouti) ; N23.12 (compte d'un établissement) ; N23.13 (contre-passer un paiement en ligne) ; E23.1 à E23.11 ; EM23.1 à EM23.3 ; F23.1 ; R23.1 ; R23.2 (`images-module-23/`, et les pages à part que disent `images-module-1d/LISEZMOI-ECH-W7.md`, `LISEZMOI-ECH-W8.md` et `LISEZMOI-ECH-W9.md`). Ne se codent pas : N23.2 « Notifications », les fenêtres de N23.6, trois pages de N23.1 (poste reconnu, société suspendue, versements) ; des noms de fichiers gardent « branche », l'écran dit « connecté », et le code suit les règles. Les pages N23.8, N23.11 et N23.12 n'ont ni onglets « Compte », « Notifications » et « Versements », ni rangée « Dernière notification reçue » (`images-module-1d/LISEZMOI-ECH-W13e.md`, `LISEZMOI-ECH-W13f.md`). Se lisent aussi la fiche d'une facture avec un trop-perçu, remboursé depuis le crédit sans avoir (`images-module-1d/` E23.1, `images-module-23-E23.1-fiche-facture-trop-percu.html`, QW13-4), le paiement en ligne en attente, payé par carte (`images-module-23-E23.1-fiche-facture-paiement-en-attente.html`), et l'« À faire » du propriétaire dans un établissement, sans « Reconnecter » (`images-module-23-E23.9-a-faire-etablissement-proprietaire.html`) (`LISEZMOI-ECH-W13g.md`). S'y ajoute le mode « Paiement en ligne » choisi dans la fenêtre « Nouveau paiement » d'une facture : choisi, la fenêtre du lien avec son QR code, payé, l'envoi par e-mail et le mode grisé sans compte Stripe connecté (`images-module-1d/images-module-06-E6.11-paiement-en-ligne-choisi.html`, `…-lien-et-qr-code.html`, `…-paye.html`, `…-envoyer-par-e-mail.html`, `…-sans-compte-stripe.html`), l'e-mail envoyé dans les envois de la facture (`images-module-23-E23.1-message-envoye-payer-en-ligne.html`) ; il complète en place la fenêtre du lien de la fiche de la facture (`images-module-23-E23.1-fiche-facture-fenetre-lien-cree.html` : QR code, « Envoyer par e-mail », attente du paiement, « Copiez-le maintenant » retiré) (`LISEZMOI-ECH-W17a.md` ; décision de l'éditeur).
- **Ce que le lot écrit** :
  - l'interface `PlateformeStripe` (adresse d'autorisation, échange du code, lecture du compte, session de paiement `card` seule et Link caché, expiration d'une session, lecture d'un paiement, d'un remboursement, d'une contestation et d'un versement, vérification d'une notification), son pilote `faux` pour la CI, qui n'appelle jamais Stripe, et son pilote réel, choisis dans `FournisseursExternesServiceProvider` ;
  - la connexion : « Connecter votre compte Stripe », propriétaire seul, double authentification redemandée, jamais depuis un poste reconnu, société validée et régime de TVA choisi ; le `state` lié à la session et à la société, son secret gardé par son empreinte ; au retour, l'échange du code, dont la réponse (jetons dépréciés, clé publiable) ne s'écrit nulle part ; le nom lu et la case de confirmation, l'état « à confirmer » puis l'abandon ; le refus « Le compte Stripe » quand l'identifiant sert déjà à un compte encore connecté, sans rien dire de l'autre ligne ;
  - les états lus chez Stripe (à confirmer, à compléter chez Stripe, connecté, à reconnecter, en erreur, coupé, débranché, abandonné), leur tâche quotidienne ; « Couper le compte » ; la fermeture et la cession d'un établissement qui ferment ses liens et coupent son compte propre ; le débranchement chez Stripe au terme des quinze mois ;
  - le lien de paiement : `/payer/<uuid public>.<secret>`, secret de 32 octets, empreinte SHA-256 comparée en temps constant, sans unicité dans tout le logiciel ; un lien ouvert par facture, un an ; « Payé », « Réglée autrement », « Expiré », « Retiré », « Fermé » ; sa page publique, sans témoin de PILIQI, avec le choix des traceurs de Stripe avant « Payer » : « Accepter » ajoute dans le navigateur, sans appel au serveur, la balise exacte `<script src="https://js.stripe.com/v3/" nonce="…" async></script>`, sans `integrity`, sans copie servie par PILIQI, sans `Stripe()` ni Elements ; « Refuser » ou aucun choix ne charge rien de Stripe, et « Payer » mène quand même à la page de Stripe ; le choix ne se garde pas ; son en-tête de sécurité propre (`script-src` et `frame-src` avec `https://js.stripe.com https://*.js.stripe.com`, `connect-src` avec `https://api.stripe.com`, rien d'autre ; L110 ajoute ces traceurs à « Cookies et traceurs ») ; sa création avec l'envoi de la facture ou de sa relance (case « Joindre le lien de paiement en ligne ») ; pas avant le huitième jour d'un devis signé hors de l'établissement, sauf « Intervention urgente demandée par le client » ; Dans la fenêtre « Nouveau paiement » d'une facture, le mode « Paiement en ligne », offert à qui peut créer le lien, se choisit seul, sans montant, référence ni date, et ouvre la fenêtre du lien, la même que « Lien de paiement » de la facture : le restant dû, le lien ouvert ou créé sous le jeton de « créer un lien », son QR code fait par PILIQI sans aucun service extérieur (un paquet libre ajouté par le lot, « Outillage »), « Copier le lien » et « Envoyer par e-mail » (« Payer la facture [numéro] en ligne », à l'adresse du client de la facture, modifiable, avec le lien, son QR code en image jointe et le PDF de la facture, sous le jeton de l'envoi d'un document, dans les envois de la facture) ; l'état du lien relu toutes les cinq secondes, au plus quinze minutes, « En attente du paiement » puis « Payé le JJ/MM à HH:MM » ; le secret du lien gardé aussi chiffré par la clé de la configuration, jamais en clair, pour montrer de nouveau le lien ouvert et son QR code sans en créer un autre, ce qui n'écrit rien ; sans compte connecté, il se montre grisé avec « Le paiement en ligne demande un compte Stripe connecté : le propriétaire le connecte dans « Intégrations ». » ; jamais à la caisse (décision de l'éditeur).
  - le passage : facture relue dans son établissement, montant fixé au restant dû, session d'une heure, reprise d'un passage ouvert, expiration des passages à un paiement au comptoir, à un avoir ou au retrait du lien ;
  - les notifications à `/stripe/notifications` : signature vérifiée sur le corps brut avant toute lecture, `livemode` comparé, compte cherché sur l'unicité de son identifiant, événement unique pour son compte, chaque écriture unique dans l'établissement par l'objet de Stripe et le type de l'événement ; travail en file depuis le contexte de l'établissement ; les douze événements de la règle ;
  - le paiement confirmé enregistré par l'action de paiement de L22, sans vendeur, en mode « Paiement en ligne », sous le jeton de l'événement, dans la caisse sécurisée ; « en attente » n'enregistre rien ; le trop-perçu imputé puis laissé en crédit ; la contestation par la contre-passation de PILIQI, motif « Paiement en ligne contesté », et le litige gagné ; la contre-passation à la main d'un compte débranché ; le remboursement signalé qui prépare la note sans rien enregistrer, et `refund.failed` ; le versement gardé avec ce qu'il porte et proposé à l'affectation d'une opération de banque de même montant (L103) ;
  - la société suspendue, résiliée ou révoquée, l'établissement fermé ; le cabinet lié et l'expert-comptable déclaré, qui lisent le paiement comme une pièce, jamais le compte ni le lien ;
  - les entrées du journal d'audit, les alertes de sécurité de la connexion, de la coupure et du débranchement, les e-mails aux comptes de la société, jamais aux clients, les entrées de l'« À faire » ; la clause des conditions générales sur ce que PILIQI fait sur le compte connecté, que Claude écrit et que l'éditeur valide (publiée par L110) ;
  - les lectures permises de la règle (« Lectures permises hors portée »), et aucune autre ; l'avis aux sociétés d'une violation qui touche une clé de la plateforme, dans la procédure de l'éditeur (L84, L107).
- **Règles appliquées** : `.claude/feuille-de-route.md` : « Paiement d'une facture émise par un lien Stripe » (§19) ; « Conservation et effacements » : « les notifications de Stripe qui n'ont fait ni changé … » (§32) ; « Demandes répétées » : « Paiement en ligne » (§18) ; « Intégrations et paiement en ligne » : §1 à §19 ; « Lois à relire avant leur lot » : « L82 · Intégrations externes » (§32) ; « Vendeurs et tableau de bord » : « L'« À faire » reçoit aussi les entrées du … » (§19) ; « Vitesse et tables de totaux » : « Paiement en ligne » (§18) ; en renvoi, codées d'abord par un autre lot : « Abonnements, forfait et fonctions » §5, §8 ; « API et webhooks » §1 ; « Comptabilité de la société : clôture, banque et trésorerie » §7 ; « Données personnelles » §5 ; « Écrans » §23.4, §28, §29 ; « E-mails, journal d'audit, téléchargements, fichiers reçus » §27 ; « Isolation des sociétés et des établissements, lectures permises hors portée » §13, §14 ; « Paiements et avoirs, demandes répétées » §2, §5, §8 ; et ce qui vaut dans chaque lot (1.3).
- **Calculs** : montant du passage = restant dû de la facture à ce moment, en centimes ; un paiement de 120,00 € sur un restant dû de 100,00 € solde la facture et impute 20,00 € sur la plus ancienne facture impayée du client dans l'établissement, puis le reste au crédit ; versement net de 975,30 € (paiements 1 000,00 €, remboursement 15,00 €, frais 9,70 €) : `512` débit 975,30, `5118` crédit 1 000,00 et débit 15,00, frais 9,70 vers la charge du prestataire saisie par la société, sinon en `4711`.
- **Tests** :
  - connexion acceptée, refusée chez Stripe, abandonnée ; `state` faux, expiré ou d'une autre société ; compte déjà connecté ailleurs, même refus et rien d'autre ; nom lu qui ne contient pas la dénomination ; poste reconnu, administrateur, responsable, société non validée, régime de TVA non choisi : refusés ; chaque état et chaque passage d'un état à l'autre ;
  - notification à la signature fausse ou trop ancienne refusée sans rien lire ; `livemode` contraire ignoré ; rejouée sans doublon ; deux événements pour un même objet sans doublon ; compte inconnu ignoré ; objet d'un autre établissement ou d'une autre société ignoré ;
  - lien inconnu, faux, retiré ou d'une autre société : la même page « Lien introuvable » ; un devis jamais payable ; sept jours : le septième refusé, le huitième permis, l'intervention urgente permise dès l'émission ; « en attente », refus, abandon ; paiement au comptoir qui expire le passage ; trop-perçu ; contestation puis litige gagné ; remboursement signalé, `refund.failed` avant et après la note ; société suspendue puis levée ; établissement fermé ; Fenêtre du paiement (W17) : le QR code décodé rend exactement l'adresse du lien ; montrer de nouveau un lien ouvert rend le même lien et n'écrit rien ; le secret n'est jamais en clair en base ni dans un journal ; e-mail du lien (W18, QW17-4) : le PDF de la facture joint, et l'envoi compté comme le sien, seulement si elle n'est encore partie au client ni par e-mail ni par la plateforme agréée et que le client n'a pas demandé ses factures sur papier, sinon un envoi `lien_paiement` sans PDF ; le reçu « Paiement reçu : facture [numéro] », avec le reçu du paiement en PDF, envoyé de lui-même au nom de l'établissement, sans membre, à la dernière adresse où le lien est parti, une seule fois pour deux notifications du même événement de Stripe, l'heure suivante quand il atteindrait le plafond de l'établissement, et rien pour un lien payé sur place sans e-mail ; l'e-mail porte le lien, le QR code et le PDF, une fois sous son jeton ; « Paiement en ligne » avec une autre part dans le même geste refusé ; mode absent à la caisse, grisé sans compte connecté ; le suivi s'arrête au bout de quinze minutes et ne relit que l'état du lien de sa facture, dans son établissement.
  - page publique du lien : l'en-tête de sécurité exact de cette page et la balise exacte de stripe.js, lus sans jamais charger le script de Stripe ; aucune balise de Stripe avant le choix ni après « Refuser », et « Payer » qui mène au passage dans les deux cas ; « Accepter » qui ajoute la balise sans aucun appel au serveur ; le choix redemandé à chaque ouverture ; aucune autre page qui charge quoi que ce soit de Stripe ;
  - chaque société a le lien de paiement, quelles que soient ses fonctions, cabinet compris ;
  - concurrence (groupe `concurrence`) : deux notifications du même paiement en même temps ; un paiement en ligne et un paiement au comptoir de la même facture en même temps ;
  - navigateur : chaque geste de N23.1, N23.5, N23.8, de N23.11 et N23.12 une fois acceptés, de la connexion par Stripe Connect, de E23.1 à E23.11 et de la page publique, choix des traceurs de Stripe compris. Et chaque geste de la fenêtre « Nouveau paiement » en mode « Paiement en ligne » : choix du mode et de la facture, « Montrer le lien et le QR code », « Copier le lien », « Envoyer par e-mail », « Envoyer », « Retour », l'attente puis « Payé », « Voir la facture », « Fermer », le mode grisé sans compte connecté (lot W17) ; « Voir le message envoyé » du reçu envoyé de lui-même après le paiement en ligne (lot W18).
- **Vérification de l'isolation** : chaque nouvelle table, ses clés composées (établissement, ou société pour le compte de la société) et ses déclencheurs ; l'unicité de l'identifiant d'un compte Stripe encore connecté, voulue dans tout le logiciel (« Isolation des sociétés et des établissements, lectures permises hors portée », S257-Q4), qu'aucun écran ni message ne révèle ; les lectures permises de la règle, chacune testée, et aucune autre ; `app:verifier-isolation` mis à jour.
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse et par le relecteur sécurité de l'isolation ; étape 11 cochée.

#### L83 · Abonnements : forfait, fonctions, options, place des documents, factures de PILIQI et commission du paiement en ligne (étape 12)

- **But** : l'abonnement de chaque société : le forfait, les fonctions et leur plafond, les options (établissements, comptes, factures en plus), les factures comptées et leurs alertes, l'ajout et le retrait d'une fonction, ce que cache un retrait, les prix gardés, le paiement chaque mois ou à l'année ; la place des documents déposés et « Stockage » ; les factures et avoirs de PILIQI, leur TVA, leur transmission, leur conservation et leur encaissement ; l'impayé, la suspension, la résiliation et la réactivation ; la commission de chaque paiement en ligne, de l'acceptation à la facture du mois et au rapprochement de chaque nuit. Les fonctions prises et leur garde : L90. L'onglet « Commissions », la file « À traiter », l'avoir d'une commission remboursée et le forfait propre écrit par deux opérateurs : L84.
- **Dépend de** : L90 ; L04 et L12 (comptes et leurs états datés) ; L08 (réception d'un fichier, jetons, e-mails) ; L09 (validation, choix aux premières étapes) ; L11 (périodes d'activité, fermeture, réouverture, cession) ; L21 et L40 (compte des factures émises et reçues) ; L34 et L35 (lecture seule d'une société suspendue) ; L38 à L41 (« À attribuer », import en charge, réception) ; L48 à L50 (lien, déclaration, et leur fin par un retrait) ; L80 (départ, export complet, conservation) ; L82 (session de paiement, passage, compte connecté) ; L91 (tables de totaux et vérification de chaque nuit) ; L102 et L103 (comptes de la société, versement affecté) ; CT3.
- **Entrée** : le compte SUPER PDP au nom de l'entreprise PILIQI, séparé de ceux des sociétés, pour ses factures (décision de l'éditeur) ; le compte Stripe de la plateforme, avec ses clés restreintes et son adresse de notifications à part (« Administration de l'éditeur », « Compte Stripe de la plateforme ») ; les fiches de ses tables dans le plan par partie ; les points de « Lois à relire avant leur lot » (« L83 · Abonnements ») et de « Lois à relire avant leur lot (suite) » (W30-1 à W30-8), relus.
- **Code existant** : `periodes_activite` et ses événements (`SocieteValidee`, et ceux de l'ouverture, de la fermeture et de la réouverture d'un établissement), `RevoquerSocieteAction`, dont la révocation arrête l'abonnement, et le type de charge « Abonnements et logiciels » ; `cahier/8-reprise-du-code-existant/` n'a aucune autre ligne pour L83 ; le lot écrit tout le reste.
- **Écrans** (`images-module-24/`) : N24.1 « Abonnement » et ses états, dont « Forfait seul », « Fonction ajoutée », la place à 80 % et au-delà, et la page d'un cabinet ; N24.2 « Factures de PILIQI » ; N24.3 (régler maintenant) ; N24.4 « Résilier l'abonnement » ; N24.5 « Réactiver l'abonnement » ; N24.6 (factures et avoir de PILIQI, facture de l'année, factures au-delà, hausse en cours d'année, deux territoires, facture des commissions, facture complémentaire) ; N24.8 ; N24.9 ; N24.10 « Changer vos fonctions et vos options » (ajouter une fonction, « Charges » ajoutée, fonction grisée, plafond atteint, retirer « Votre comptable », retirer « Stockage », plus de factures à l'année, forfait propre) ; N24.12 « À faire : nombre de factures » ; N24.13 « Passer à l'année », « Revenir au mois » ; N24.14 « Ajouter « Votre comptable » » depuis l'entrée « [Cabinet] attend votre lien » ; E24.1 à E24.11 ; EM24.1 à EM24.18 ; F24.1 ; R24.1 ; R24.2 ; la case d'acceptation de la commission et le texte de la page « Paiement en ligne » (`images-module-23/`, N23.1 et N23.8). N24.11 (premières étapes) est en L09. Le code suit la règle, jamais le texte d'une image qui en diffère (décision de l'éditeur, « zéro erreur pour le code »).
- **Ce que le lot écrit**, l'abonnement :
  - les tables `abonnements`, `moyens_paiement_abonnement`, `suspensions_societe`, `factures_editeur`, `lignes_facture_editeur`, `series_factures_editeur`, `paiements_factures_editeur`, `relances_factures_editeur`, `tarifs_propres` (écrite par le seul geste à deux de L84) et les valeurs `encaissement_editeur` et `pdp_editeur` de `echanges_interfaces` ; `tarifs_abonnement`, `fonctions_societe` et `reglages_abonnement` viennent de L90, le compte des factures par jour (`totaux_factures_jour`) de L21 ;
  - le calcul de chaque jour compté : le forfait et les fonctions prises ce jour-là, ramenés au plafond ; les établissements ouverts, celui compris fixé chaque jour ; les comptes, hors celui du propriétaire ; les factures en plus ; au calendrier du siège ou de l'établissement ; aucun jour de suspension, ni après la révocation ;
  - les factures comptées, lues dans `totaux_factures_jour`, leurs trois alertes, jamais un arrêt d'une facture, d'une réception ni d'une vente ; les factures au-delà, au mois et à l'année ;
  - « Changer vos fonctions et vos options » : propriétaire seul, double authentification redemandée même sur un appareil de confiance, jamais depuis un poste reconnu ; jeton, journal d'audit avant et après, e-mail ; chaque fonction avec ce qu'elle ajoute, ce qu'elle coûte de plus ce jour-là et ses liens ; un ajout le jour même, un retrait à sa date d'effet, annulable jusque-là ;
  - la tâche qui applique un retrait à 00:00, au calendrier du siège : la fin du lien ou de la déclaration avec tous ses effets (L48, L50), la comptabilité en lecture seule et l'exercice « Tenue hors de PILIQI » (L102 à L105), ce qu'un retrait cache sans rien effacer ; reprendre une fonction ne fait rien revivre ;
  - « Votre comptable » ajoutée par une société dont l'invitation d'un cabinet est « En attente » : la fenêtre envoie l'invitation qu'elle a lue, la transaction verrouille la ligne de la société, relit l'invitation et fait naître le lien, ou n'écrit rien si elle n'est plus « En attente » ; un cabinet qui n'est plus vérifié, plus actif ou suspendu : la fonction s'ajoute sans lien et l'invitation se clôt (« Cabinets d'expertise comptable », « Sur la page de son invitation ») ; « Ajouter « Votre comptable » et accepter » d'une demande de rattachement, un seul geste ;
  - les prix gardés après la validation, puis l'année payée ; le changement de prix annoncé, commission comprise ; le forfait propre lu pour sa seule société ;
  - le paiement à l'année : passer à l'année, revenir au mois, le renouvellement annoncé, la hausse en cours d'année facturée le jour même, le plus grand nombre payé pour l'année, rien de remboursé hors l'arrêt venu de l'éditeur ;
  - la tâche du 1er du mois, une société à la fois : la facture du mois écoulé, une ligne par prix et la ligne du plafond quand elle existe, au taux du territoire de chaque ligne ou avec sa mention, numérotée dans la série de la société, son PDF, son empreinte, son dépôt sur la plateforme de l'éditeur ou son PDF seul, son e-mail ; la facture de l'année ; l'avoir de PILIQI ;
  - l'interface `EncaissementEditeur`, son pilote `faux` et son pilote Stripe, sur le compte de l'éditeur ; l'interface de la plateforme de l'éditeur, son pilote `faux` et son pilote réel, choisis dans `FournisseursExternesServiceProvider` ; les notifications signées, enregistrées une seule fois ;
  - l'impayé (relances, mise en demeure, suspension et sa levée, résolution), la résiliation, la réception après la résiliation, la réactivation ; la partie « Abonnement » des conditions générales, acceptée avant la validation et avant tout paiement (publiée par L110) ;
  - le cabinet d'expertise comptable : ni prix, ni moyen de paiement, ni limite ; sa page d'abonnement et sa seule facture, celle de ses commissions ; « Quitter PILIQI », qui remplace pour lui « Résilier » : ses gardes, sa liste et son e-mail, son annulation, chaque lien fini dans sa propre transaction au jour d'effet, la lecture seule, la réactivation (« Cabinets d'expertise comptable, suite », « Départ d'un cabinet » ; « Tables de la base, suite », lectures du départ).
- **Ce que le lot écrit**, la place des documents déposés :
  - `place_documents`, une ligne par société, et la fonction de la base qui ajoute un envoi et ne rend que oui ou non ; le contrôle branché une seule fois, dans l'action commune de réception d'un fichier de L08, que chaque dépôt de PILIQI appelle ; tout l'envoi refusé, avec sa ligne d'audit et son seuil, quand il dépasse la place comprise sans « Stockage » ; un envoi du cabinet lié ou de l'expert-comptable déclaré compté et jamais refusé ;
  - la place rendue dans la transaction de chaque effacement d'un fichier compté ; les refus selon l'écran et le compte ; les alertes à 80 % et à la place pleine ; la section de la page « Abonnement » ; la fin de « Stockage » ; la vérification de chaque nuit (L91).
- **Ce que le lot écrit**, la commission de chaque paiement en ligne :
  - la case que le propriétaire coche avant de connecter son compte Stripe, sous son jeton, et son inscription au journal d'audit ; la bulle de « Paiement par lien » et le texte de la page « Paiement en ligne », au prix lu au moment de l'affichage ;
  - la somme retenue, prix TTC en vigueur ou celui du forfait propre, figée sur le passage et donnée à Stripe à la création de la session de L82 (`application_fee_amount`) ; aucune à 0 € ; un nouveau prix fait expirer les passages ouverts à sa date d'effet ;
  - les tables `commissions_paiement_en_ligne`, `commissions_mois` et `remboursements_commissions` et leurs fonctions de la base (naissance, rapprochement, compte connecté, sociétés de la facture du mois), chacune avec sa politique ; la commission naît dans la transaction de la notification du paiement ; les notifications `application_fee.created` et `application_fee.refunded`, à l'adresse du compte de la plateforme ;
  - la facture des commissions du mois et la facture complémentaire : HT et TVA de chaque taux tirés de la somme retenue, déjà payées par la retenue, leur dépôt et leur statut « Encaissée » ;
  - le rapprochement de chaque nuit, et avant chaque facture du mois ; chaque remboursement fait hors de PILIQI écrit une seule fois ; ses alertes dans `journaux_systeme` (L91) ;
  - les comptes de la société : la commission en `4711` à l'affectation du versement, soldée par la facture de PILIQI importée en charge.
- **Règles appliquées** : `.claude/feuille-de-route.md`, étape 12 ; « Abonnements, forfait et fonctions » : §15 à §23, §25 à §36, §38 ; « Abonnements » : §1 à §7, §9 à §16 ; « Place des documents déposés » et « Commission du paiement en ligne » en entier, hors la lecture de l'éditeur et l'avoir d'une commission remboursée (L84) ; « Cabinets d'expertise comptable », « Sur la page de son invitation » et « Un cabinet a PILIQI gratuit » ; « Conservation et effacements », « Place des documents » et les factures de PILIQI ; « Demandes répétées », les gestes de l'abonnement et du paiement en ligne ; « E-mails, journal d'audit, téléchargements, fichiers reçus », les gestes de l'abonnement au journal d'audit ; « Vendeurs et tableau de bord », « Abonnement » ; « Vitesse et tables de totaux », « Abonnements » et « `place_documents` » ; « Isolation des sociétés et des établissements, lectures permises hors portée », « Abonnements » ; « Sécurité du code » (notifications signées, secrets) ; et ce que chaque lot respecte (1.3).
- **Calculs** (mois de 30 jours, prix de « Abonnements, forfait et fonctions ») :
  - mois incomplet : prix × jours comptés ÷ jours du mois, arrondi une fois au centime ; un établissement en plus ouvert le 11 avril : 20,00 × 20 ÷ 30 = 13,33 € ;
  - plafond : l'exemple de « Abonnements, forfait et fonctions », « Plafond » : lignes 77,00 + 2,50 = 79,50 €, plafond − 1,50 €, total 78,00 € HT ;
  - factures : 40 en plus choisies (60 par mois) : 40 × 0,20 = 8,00 € pour le mois entier dès qu'un jour compte, au plus haut nombre choisi du mois ; 75 comptées : 15 au-delà × 0,30 = 4,50 € ; aucune en plus et 16 comptées : alerte des 80 % ;
  - factures à l'année, sans option : 240 pour l'année ; la 241e, émise en octobre, est sur la facture du 1er novembre ; 30 en plus pris le 1er juillet d'une année payée du 01/01 au 31/12 (365 jours) : 30 × 12 × 184 ÷ 365 = 181,48, soit 182 factures ajoutées au nombre de l'année (422) ;
  - à l'année : chaque ligne × 12 × 0,85, arrondie une fois ; le forfait : 13,00 × 12 × 0,85 = 132,60 € ; hausse en cours d'année, un compte en plus, 100 jours restants sur 365 : 5,00 × 12 × 0,85 × 100 ÷ 365 = 13,97 € ;
  - place : 1 Go comprend 1 073 741 824 octets ; alerte des 80 % dès 858 993 460 octets ;
  - facture des commissions : les cas de « Commission du paiement en ligne », « Tests » (3,00 € à 8,5 % : 2,76 € HT et 0,24 € de TVA ; 4,40 € à 8,5 % : 4,05 € HT et 0,35 €) ; le prix se lit dans `tarifs_abonnement`, jamais dans le code ;
  - TVA de chaque ligne au taux de son territoire, arrondie une fois ; totaux par taux ; reste dû écrit dans la transaction de chaque mouvement, jamais recompté.
- **Tests** :
  - jours comptés au premier et au dernier jour du mois, au calendrier du siège et de l'établissement ; un compte qui existe une minute du jour ; un compte suspendu tout le jour, compté jusqu'à son retrait ; un compte dont les établissements sont tous fermés ou cédés, non compté ; le propriétaire, le cabinet lié et l'expert-comptable déclaré, jamais comptés ; l'établissement compris qui change le jour où le siège ferme ;
  - plafond : un centime dessous, égal et au-dessus ; une fonction ajoutée au milieu du mois ; ligne du plafond présente ou absente ; établissements, comptes et factures hors du plafond ; à l'année et en cours d'année ;
  - factures comptées : 15, 16, 20 et 21 sur 20 par mois ; à l'année, 239, 240 et 241 sur 240 ; 480 en plus permis, 481 mène au devis ; un avoir, un acompte, un ticket et une facture de PILIQI jamais comptés ; une facture reçue « À attribuer » comptée ; rien de bloqué au-delà ;
  - ajouter et retirer chaque fonction : propriétaire seul, double authentification, poste reconnu refusé ; ajout le jour même ; retrait annulé ; « Votre comptable » retirée, qui finit le lien à 00:00 ; « Votre comptable » ajoutée avec une invitation « En attente », retirée, refusée ou déjà devenue le lien, et avec un cabinet plus vérifié, plus actif ou suspendu ; ce que chaque retrait garde lisible ;
  - forfait propre : ses prix dès la date de l'accord, son nombre de factures et son paiement inchangeables ; le quitter ; son retrait et sa hausse annoncés ; jamais lu pour une autre société ni par la page publique ;
  - facturation, numéros continus, avoir, prélèvement rejeté, carte refusée, notification rejouée sans doublon, signature fausse refusée sans rien lire ; impayé jusqu'à la suspension et sa levée ; résiliation, réactivation ; à l'année, passer, renouveler, monter, aucun remboursement ;
  - place : la liste de « Place des documents déposés », « Tests de la place des documents », avec un test par dépôt de PILIQI : la liste des appels de l'action de réception se compare à celle des dépôts testés, et aucun dépôt ne passe à côté ;
  - commission : la liste de « Commission du paiement en ligne », « Tests », hors l'onglet, la file et l'avoir (L84) ;
  - cabinet : aucune facture d'abonnement, aucune limite, aucune alerte ; sa facture des commissions ; « Quitter PILIQI » : la liste des tests de « Cabinets d'expertise comptable, suite », « le départ » ;
  - isolation : aucune facture, commission, place ni notification d'une société lue ou changée pour une autre ; aucun écran d'un établissement ne montre la place, un prix ni une facture de PILIQI ;
  - concurrence (groupe `concurrence`) : deux changements des fonctions en même temps ; un changement pendant la tâche du 1er du mois ; une notification et « Régler maintenant » ; ajout de « Votre comptable » et retrait, refus ou expiration de l'invitation ; deux dépôts qui ne tiennent pas ensemble ; deux notifications du même paiement, une notification et le rapprochement ;
  - navigateur : chaque geste de N24.1 à N24.14 et de E24.1 à E24.11, de la case d'acceptation et de la bulle.
- **Vérification de l'isolation** : chaque nouvelle table, ses clés composées, ses contraintes, sa sécurité au niveau des lignes et ses déclencheurs ; les lectures permises de « Abonnements » et de « Commission du paiement en ligne », et aucune autre ; `app:verifier-isolation` mis à jour.
- **Marques** : aucune.
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse et par le relecteur de l'isolation ; étape 12 cochée avec L84.

#### L84 · Administration de l'éditeur (étape 13)

- **But** : l'espace de l'éditeur : ses opérateurs et leur connexion, ses gestes à deux personnes, son journal chaîné, les ouvertures qui seules lui font lire les données d'une société, la récupération de l'accès du propriétaire et le transfert forcé de la propriété, la suspension d'une société ou d'un établissement, l'attestation de l'éditeur par version majeure, ses statistiques et ses journaux du système.
- **Dépend de** : L83 ; L03 (isolation), L05 (journal d'audit), L07 (connexion, double authentification), L08 (e-mails, fichiers reçus, jetons), L09 (inscription, vérification et courrier recommandé), L11 (établissements, fermeture, cession), L12 (équipe, transmission de la propriété), L20 et L26 (journal des événements, ticket Z, attestation), L80 (conservation, effacements, violations).
- **Entrée** : aucun outil extérieur d'administration ni de surveillance (OUT29) ; les écrans E25.1 à E25.9, N25.1 à N25.21, R25.1 et R25.2, et les e-mails EM25.1 à EM25.12 (`images-module-25/`) acceptés par l'éditeur avant le lot, dont N25.16 (« Commissions » : totaux du mois, liste, refus d'un compte limité à l'approbation, avoir d'une commission remboursée), N25.7 (entrées de la commission dans « À traiter ») et N25.21 (forfait propre à une société) ; les règles de l'éditeur écrites dans « Administration de l'éditeur », avec ses « Lectures permises hors portée », dont la lecture de l'éditeur dans les données d'un établissement, explicite et auditée (l'ouverture) ; les fiches de ses tables (3.2) ; la partie « Éditeur » des conditions générales et de la politique de confidentialité, écrite (CG25.1 à CG25.4, PC25.1 à PC25.3).
- **Code existant** : les seize commandes `editeur:*` (`app/Console/Commands/`) et les actions qu'elles appellent, avec `ProcedureDeLEditeur` et `InterventionDeLEditeur`, restent la source des règles de chaque procédure : l'écran appelle l'action, jamais une copie de ses contrôles, et les commandes restent pour le secours, derrière les mêmes comptes d'opérateurs ; `InterventionDeLEditeur` porte l'uuid de chaque opérateur au lieu de l'utilisateur du système et de la machine ; `RegistreDesOperateurs` et la liste des opérateurs de `config/editeur.php` se remplacent par `operateurs_editeur` (C25.6) ; le lot écrit tout le reste.
- **Ce que le lot écrit** :
  - les comptes des opérateurs, leur garde `editeur`, leur sous-domaine et leur cookie, leur invitation, leur double authentification, leur clé de sécurité à la mise en production, leurs sessions, leur revue ; la commande du serveur qui invite les deux premiers opérateurs et, en secours, remplace un opérateur qui a perdu son second facteur quand le geste à deux ne le peut plus, seule entrée sans semis (2.6) ;
  - les gestes à deux personnes, approuvés depuis la session du second opérateur, double authentification redemandée, dans les 24 heures, chacun avec son jeton ;
  - le journal de l'éditeur, en ajout seul, chaîné par durée de conservation, vérifié chaque nuit, et l'inscription de chaque acte sur une société à son journal d'audit, auteur « L'éditeur » ;
  - les ouvertures (à la demande du propriétaire, pour un incident, pour une réquisition), leur cadre rouge, leurs pages lues, « Assistance de PILIQI » du propriétaire ;
  - la récupération de l'accès du propriétaire et le transfert forcé de la propriété : demande et pièces, même réponse que le SIREN soit inscrit ou non, courrier recommandé, sept jours d'opposition, décision de deux opérateurs, transmission acceptée par le compte visé ;
  - la suspension d'une société ou d'un établissement par l'éditeur, sa mise en demeure et sa levée ; ses gestes sur l'abonnement (avoir de PILIQI, note d'un virement reçu, forfait propre à une société écrit, changé ou retiré par deux opérateurs dans `tarifs_propres`, N25.21) ;
  - la commission de chaque paiement en ligne, que L83 retient et facture : l'onglet « Commissions » de « Factures de PILIQI », ses totaux du mois et sa liste, par la seule fonction de la base de la règle ; les entrées de la commission dans « À traiter », lues dans `journaux_systeme`, et « Marquer traitée » ; l'avoir d'une commission remboursée chez Stripe, par deux opérateurs (« Commission du paiement en ligne », « Lecture de l'éditeur », « Remboursement fait hors de PILIQI » ; « Administration de l'éditeur », « La file « À traiter » ») ;
  - l'attestation de l'éditeur, une par établissement et par version majeure, et le modèle signé de chaque version majeure ;
  - les statistiques, sans table du site ni société, et les journaux du système ;
  - la sécurité de l'espace : sous-domaine, liste d'adresses IP, en-têtes, limites, alertes.
- **Règles appliquées** : feuille de route, étape 13 ; « Administration de l'éditeur » en entier, hors « Procédures à l'écran » (L107) ; « Comptes et équipe » ; « Connexion et sécurité des comptes » ; « Inscription et vérification de la société » ; « Société et établissements » ; « Cabinets d'expertise comptable » ; « Caisse et clôtures » (« Ticket Z », « Seules s'effacent », « Attestation ») ; « Abonnements » ; « E-mails, journal d'audit, téléchargements, fichiers reçus » ; « Données personnelles » ; « Paiements et avoirs, demandes répétées » (« Demandes répétées ») ; « Vendeurs et tableau de bord » ; « Développement » (« Vitesse », « Sécurité ») ; « Outillage » ; « Isolation des sociétés et des établissements, lectures permises hors portée » ; `cahier/4`, R420 à R428, S17, R8, R23, R25 et R39.
- **Tests** : un compte d'une société refusé sur chaque adresse de l'éditeur et un opérateur sur chaque adresse d'une société (« Page introuvable. ») ; un geste à deux préparé et approuvé par le même opérateur, refusé ; le forfait propre d'une société : écrit par deux opérateurs, en vigueur à la date de l'accord écrit, sans annonce de trois mois, sa hausse sans nouvel accord et son retrait annoncés trois mois avant, la société gardant ses fonctions au forfait public ; jamais lu pour une autre société (page publique, « Changer vos fonctions et vos options », facturation) ; la fiche qui le montre sans ses prix ; l'onglet « Commissions », la file « À traiter » et l'avoir d'une commission remboursée : les cas de « Commission du paiement en ligne », « Tests », que L83 laisse à ce lot ; un geste échu à 24 heures ; un seul opérateur actif ; l'opposition la veille et le jour de son terme, à la minute ; la même réponse à une demande de récupération, SIREN inscrit ou non ; l'ouverture échue à 24 heures, chaque page lue inscrite, l'ouverture d'une société A qui ne lit rien de B, l'ouverture de l'espace de la société qui n'ouvre aucun document d'un établissement ; la suspension d'un établissement qui laisse le reste de la société continuer ; la chaîne du journal rompue, détectée ; l'effacement à son terme ; isolation (le cabinet lié et l'expert-comptable déclaré voient « Suspendue », jamais le motif ni une ouverture ; aucune procédure ne dit à une société le nom ni le numéro d'une autre) ; concurrence (deux opérateurs qui approuvent le même geste en même temps, une approbation pendant que la règle change, une opposition au moment de la décision) ; en navigateur, chaque geste de E25.1 à E25.9 et de N25.1 à N25.21.
- **Vérification de l'isolation** : chaque nouvelle table, ses clés composées et ses déclencheurs ; les tables de l'éditeur, de portée globale, chacune avec sa raison ; les lectures de « Administration de l'éditeur » (« Lectures permises hors portée »), chacune filtrée et testée, et aucune autre.
- **Marques** : aucune.
- **Partage avec les autres lots** : les écrans des procédures exceptionnelles sont dans L107 ; le lot garde l'espace, les opérateurs, les gestes à deux et le journal de l'éditeur.
- **Fait** : CI verte ; étape 13 cochée après CT4.

#### L107 · Procédures à l'écran de l'éditeur

- **But** : les écrans des procédures exceptionnelles de l'éditeur, qui reprennent ses commandes `editeur:*` (sortis de L84) : clôture d'une inscription (refus ou type d'activité choisi par erreur), pièces, nouveaux courriers et traitement à la main d'un courrier non reçu, révocation d'une société qui a pris le SIREN d'un autre, libération d'un SIRET, vérification et refus de l'inscription d'un cabinet à l'Ordre, constat de sa radiation, examen et correction exceptionnelle d'un SIREN, changement légal de fin d'exercice, retrait d'un ticket Z non signé, registre des violations de l'éditeur, transmission d'une demande d'une personne, pièces d'une récupération ou d'un transfert forcé ; l'annulation d'une cession (ADM99), avec ses tests : cession annulée d'un établissement ouvert, fermé temporairement et fermé pour cessation ; refus avec un document, un paiement ou un mouvement de stock postérieur, avec une sortie de stock encore en cours, avec un seul opérateur, pour une société résiliée ou révoquée ; stock et coûts retrouvés au centime ; deux annulations en même temps et annulation pendant une vente.
- **Dépend de** : L84 (espace, opérateurs, gestes à deux, journal de l'éditeur).
- **Entrée** : « Administration de l'éditeur », « Procédures à l'écran » ; les seize commandes `editeur:*` et leurs actions, qui restent la source des règles de chaque procédure.
- **Code existant** : les commandes `editeur:*` (`app/Console/Commands/`), `ProcedureDeLEditeur`, `InterventionDeLEditeur` : l'écran appelle l'action, jamais une copie de ses contrôles ; les commandes restent pour le secours, derrière les mêmes comptes d'opérateurs.
- **Écrans** : N25.1 à N25.20 de l'étude de la partie 25 qui portent une procédure (`images-module-25/`, dont N25.10, N25.16, N25.17), E25.1 à E25.9 de leurs suites côté société.
- **Ce que le lot écrit** : un écran par procédure, chacun dans le contexte de la seule société et du seul établissement qu'il désigne par uuid ; le geste à deux là où la règle le demande ; chaque acte au journal de l'éditeur et au journal d'audit de la société, auteur « L'éditeur » ; une procédure qui touche deux sociétés donne à chacune son seul résultat.
- **Règles appliquées** : « Administration de l'éditeur » : « Procédures à l'écran » (§9), « Chaque procédure travaille dans le contexte de la seule … » (§19) ; « Conservation et effacements » : « un ticket Z qui n'a pas été produit par … » (§35) ; « E-mails, journal d'audit, téléchargements, fichiers reçus » : « Pièces d'une demande de récupération ou de transfert forcé » (§73) ; « Inscription et vérification de la société » : « La même procédure postale sert à récupérer le compte … » (§11) ; en renvoi, codées d'abord par un autre lot : `.claude/feuille-de-route.md` §21 ; « Caisse et clôtures » §16 ; « Demandes répétées » §21 ; « Société et établissements » §7, §25, §27 ; et ce qui vaut dans chaque lot (1.3).
- **Tests** : chaque procédure permise et refusée ; un geste à deux préparé et approuvé par le même opérateur, refusé ; isolation : une procédure sur A ne lit ni n'écrit rien de B ; concurrence (groupe `concurrence`) : la même procédure lancée deux fois ; navigateur : chaque geste de chaque écran de procédure.
- **Vérification de l'isolation** : les lectures de « Administration de l'éditeur » (« Lectures permises hors portée ») qu'il emploie, chacune filtrée et testée.
- **Marques** : aucune.
- **Fait** : CI verte ; relecture par le relecteur sécurité de l'isolation.

#### CT4 · Relance de la campagne après l'étape 13

- **But** : relancer la campagne sur tout ce que les lots d'avant elle dans l'ordre de 3.1 ont construit, comme le demande l'étape 13.
- **Dépend de** : L84, L107.
- **Code existant** : aucun fichier de `cahier/8-reprise-du-code-existant/` n'est à la campagne ; elle relance les tests des lots faits, tests existants compris, tels que les décrivent leurs fichiers de `cahier/7-tests-de-piliqi/tests-existants/`.
- **Ce que la campagne fait** : comme CT3, avec en plus le paiement d'une facture par un lien Stripe par sa fausse implémentation, les fonctions, les abonnements, la place des documents et la commission de chaque paiement en ligne, et les procédures de l'éditeur à l'écran (L107).
- **Fait** : CI verte et rapport publié.

### 3.12 Mise en production (étape 15)

#### L85 · Analyse statique au plus strict, couverture et mutation

- **But** : passer une seule fois, sur tout le code, l'analyse statique au plus strict, la couverture et les tests de mutation.
- **Dépend de** : CT4.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L85) ; le lot écrit tout ce qu'il décrit.
- **Ce que le lot écrit** :
  - Larastan avec ses règles strictes, ses règles de dépréciation et ses options encore inactives ; chaque erreur corrigée à sa cause, jamais par un commentaire de type (protocole, point 7) ;
  - Psalm au niveau 1 sur tout le code, en plus de l'analyse des flux ;
  - la couverture et les tests de mutation par la tâche de la CI lancée à la main (`qualite.php couverture`, `mutation`), aux seuils de `seuils.json`, partie par partie ; chaque mutant survivant tué par un test qui vérifie un vrai comportement.
- **Règles appliquées** : protocole, points 3 et 7 ; « Outillage ».
- **Tests** : les seuils atteints dans chaque partie ; `qualite.php seuils` refuse toute baisse.
- **Vérification de l'isolation** : aucune table nouvelle ; la partie `droits_et_isolation` tient ses seuils de couverture et de mutation.
- **Fait** : CI verte, tâche de couverture et de mutation verte.

#### L86 · Tests de chaque action de chaque écran pour chaque rôle, et finition des écrans

- **But** : la matrice complète des tests en navigateur, compte par compte, et la finition des écrans.
- **Dépend de** : L85.
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `tests-browser.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - tests : 10 fichiers de tests existants (10 gardés avec toutes leurs assertions), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Ce que le lot écrit** :
  - pour chaque compte de `COMPTES.md` et chaque écran d'`ECRANS.md`, chaque action permise réussit et chaque action refusée est absente ou refusée par le serveur, avec une alerte claire ;
  - les gestes d'affichage comptés à zéro requête ;
  - la finition : version des écrans (S54), gris (S55), cartes sur téléphone (S102), clavier, chiffres alignés, états et confirmations (S107), palette Ctrl K (S108), bulles d'information (S104), pages « Cette page n'est pas ouverte à votre compte. » et « Page introuvable. » (S105) ; clavier seul dans la saisie et les écrans de production (ENF-18) ; WCAG 2.1 niveau AA sur tous les écrans, sur ordinateur et sur téléphone (ENF-19) ; Chromium, plus le petit groupe sous Firefox et WebKit (S58, ENF-20) ;
  - le menu du compte de chaque espace (« Écrans », menu du compte : « Votre profil », « Thème clair ou sombre » retenu dans le compte, « Aide et contact », « Informations légales », « Mes établissements », « Déconnexion ») ; les pages du serveur (erreur avec sa référence tirée au hasard, trop de demandes, maintenance, session finie ou jeton de formulaire expiré) ; le bandeau de la connexion perdue hors de la caisse ; le bouton « Enregistrement… » pendant l'envoi d'un geste ; tout texte en français (étude de la partie 26, M26.29) ;
  - la double authentification des propriétaires et des administrateurs que demande l'étape 15, dans la forme de S79 codée en L07.
- **Règles appliquées** : « Écrans » en entier ; « Isolation des sociétés et des établissements, lectures permises hors portée », « Produit » (page introuvable, notifications, palette, référence d'une erreur) ; « Connexion et sécurité des comptes », « Durée d'une session » ; protocole, point 8 ; S54, S55, S58, S102, S104, S105, S107, S108 ; S79.
- **Tests** : la matrice elle-même, dans `tests/Browser`, groupe par panneau ; chaque page de refus et d'erreur dans les trois espaces (texte, code de réponse, rien d'un autre établissement ni d'une autre société), une fiche absente et une fiche d'une autre société rendant la même page « Page introuvable. » avec le même code ; la carte (8 secondes, trois au plus, une à l'ouverture de la session, jamais revue, annoncée, sans glissement avec « réduire les animations ») ; le menu du compte de chaque compte de `COMPTES.md` comparé aux gardes de ses écrans ; un formulaire envoyé après la fin de la session, qui n'enregistre rien ; la connexion coupée puis rendue, rien ne repartant de soi-même ; un double clic qui n'envoie qu'une fois ; le téléphone à 390 px (étude de la partie 26, M26.30).
- **Vérification de l'isolation** : aucune table nouvelle ; la matrice prouve, compte par compte, qu'aucun écran ne montre un autre établissement ni une autre société.
- **Marques** : « Attend la réponse de l'éditeur : Q26.6 (menu de l'espace de la société), Q26.9 (libellés officiels des codes d'activité), Q26.10 (pastille de la cloche) ; images des écrans communs de l'étude de la partie 26 ».
- **Fait** : CI verte.

#### L108 · Pages d'aide et « Écrire à l'éditeur »

- **But** : les deux aides de PILIQI. L'aide publique du site : les questions d'un visiteur et leurs réponses, sans traceur, et la page « Aide et contact ». L'aide du logiciel, dans l'espace de la société et le panneau d'un établissement : comment se servir de chaque page, rangée comme le menu ; dans l'espace comptable : le guide « Faire sa comptabilité pas à pas » et les réponses du compte (ECR122). Chacune avec une recherche faite dans le navigateur ; « Écrire à l'éditeur » dans le menu du compte des trois espaces.
- **Dépend de** : L86 (tous les écrans finis : chaque bouton a sa réponse), L06 (menu du compte et menus).
- **Entrée** : « Écrans », « Aide et contact » et « Écrire à l'éditeur » ; QL9 et QL10 de l'étude des logiciels comparables.
- **Code existant** : aucune ligne de `cahier/8-reprise-du-code-existant/` ne cite ce lot.
- **Écrans** : SP10 « Aide et contact », SP14 « Aide » (réponses, recherche sans réponse, page introuvable) (`site-public/`) ; N26.23 « Aide et contact » du logiciel, dans le panneau d'un établissement, l'espace de la société et l'espace comptable (`images-module-1d/`, `images-module-26-N26.23-…`) ; E25.5 « Aide et contact » (demande, formulaire) ; E26.1 et E26.2 (menu du compte).
- **Ce que le lot écrit** : l'aide publique, reprise de `cahier/9-site-public/questions-de-l-aide.json` ; l'aide du logiciel, reprise de `cahier/10-aide-du-logiciel/questions.json`, dont le serveur n'envoie que les questions des pages du menu du compte ; le guide de la comptabilité, repris de `cahier/10-aide-du-logiciel/guide-comptabilite.json`, envoyé dans l'espace de la société et l'espace comptable ; leur recherche dans le navigateur, sans appel au serveur ; l'adresse de chaque réponse ; « Aide et contact » ; « Écrire à l'éditeur » (lien `mailto:` dont le sujet ne porte que le nom de la société) ; un test qui vérifie que chaque bouton qui enregistre a sa réponse, ou la raison écrite de son absence.
- **Règles appliquées** : ECR42, ECR43, ECR75, ECR76, ECR107 à ECR123 ; et ce qui vaut dans chaque lot (1.3).
- **Tests** : chaque bouton de la liste des boutons a sa réponse ou sa raison ; chaque nom de menu ou de bouton cité par une réponse existe à l'écran ; pour chaque compte de `COMPTES.md`, les cartes de l'aide sont celles de son menu et rien d'autre n'est envoyé ; dans le panneau d'un établissement, aucune question de la société ni d'un autre établissement ; dans l'espace comptable, aucune question d'une page de la société ni d'un établissement, et « Ouvrir » mène à l'espace comptable ; recherche d'un mot, d'une question, avec et sans accents, sans réponse ; aucune requête au serveur pour chercher ; aucun témoin posé ; « Écrire à l'éditeur » sans aucune donnée autre que le nom de la société ; navigateur : chaque geste de SP10, SP14, N26.23 et du menu du compte ; « En savoir plus » d'une bulle ouvre sa réponse dans un nouvel onglet, la saisie en cours restant ouverte.
- **Vérification de l'isolation** : aucune table ; les pages publiques ne lisent aucune donnée d'une société ; l'aide d'un établissement ne parle d'aucun autre établissement ni d'aucune page de la société (ECR114).
- **Bulle de la date de réception d'un paiement** : son « En savoir plus » ouvre la réponse « Comment enregistrer un paiement reçu ? » de l'aide du logiciel.
- **Fait** : CI verte.

#### L87 · Configuration de production, sécurité et paquets

- **But** : tout ce que la mise en ligne demande, hors le déploiement lui-même.
- **Dépend de** : L86.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L87) ; le lot écrit tout ce qu'il décrit.
- **Ce que le lot écrit** :
  - PostgreSQL avec deux rôles : le propriétaire des tables, qui lance les migrations, et le compte de l'application, privé de UPDATE, DELETE et TRUNCATE sur les tables en ajout seul, sans TEMPORARY sur la base ni CREATE sur le schéma public, chaque fonction de garde avec son `search_path` fixé ; une tâche de la CI migre avec le propriétaire puis lance, sous le compte de l'application, les tests du groupe `protections` ;
  - le fuseau par défaut de la base à UTC, posé par les migrations et contrôlé par `caisse:diagnostiquer` ;
  - Redis, les files d'attente, le planificateur sur un seul serveur ;
  - les sauvegardes avec restauration à un instant donné, sans perte d'un document validé (ENF-13 : perte au plus d'une heure, reprise en 4 heures, sauvegardes chiffrées sur un second site, restauration testée chaque trimestre) ;
  - la procédure de reprise après restauration : journal des événements, relecture de SUPER PDP avant toute vente, séries reprises après le plus grand numéro remis, jamais un numéro redonné, documents perdus reconstitués sous leur numéro et signés, incident tracé et procès-verbal, procédure de l'éditeur testée ; `caisse:verifier` après toute restauration ;
  - l'export des archives signées, indépendant du moteur ;
  - les clés de production : la clé privée de signature fiscale, générée par l'éditeur (`caisse:generer-cle`), sa clé publique épinglée dans le dépôt, et la clé du journal d'audit, hors du dépôt, dans un coffre, avec une copie de secours et une rotation ;
  - le diagnostic de la configuration de production : APP_DEBUG faux, témoins de session sécurisés, HTTPS, TLS 1.2 au moins, chiffrement AES-256 au repos (ENF-09) ;
  - les en-têtes de sécurité et la politique de contenu de « Écrans » (« En-têtes de sécurité ») dans `AjouterLesEnTetesDeSecurite`, le nonce de chaque page donné aux blocs de Livewire et, par des vues publiées, à ceux de Filament, sans `'unsafe-inline'` pour les scripts ni paquet nouveau ; les rapports de violation reçus par PILIQI (étude de la partie 26, D5, M26.31) ;
  - la maintenance : la table `maintenances`, l'annonce dans l'espace de l'éditeur, le bandeau des 48 heures, l'avertissement de la caisse 15 minutes avant, la page de maintenance et l'intervention urgente (« Administration de l'éditeur », « Maintenance » ; étude de la partie 26, Q26.3 a) ;
  - l'audit de sécurité interne selon l'OWASP ASVS 5.0.0, niveau 2, l'isolation des sociétés, des établissements et des clients d'un cabinet d'abord, sur une copie aux données fictives, avec son rapport dans une page privée ; le test d'intrusion extérieur si l'éditeur le commande (ENF-11) ;
  - la revue fiscale indépendante, qui relit les décisions de `cahier/4` sans qu'aucune n'en dépende ;
  - la mise à jour de tous les paquets à leur dernière version, version majeure comprise, tout testé ; Dependabot remis en route (`open-pull-requests-limit` retiré de `.github/dependabot.yml`) ; les paquets restent ensuite toujours à jour.
- **Règles appliquées** : feuille de route, étape 15 ; « Outillage » ; « Caisse et clôtures » ; « Écrans », « En-têtes de sécurité » ; « Administration de l'éditeur », « Sécurité de l'espace » et « Maintenance » ; S117 (hébergement en France ou dans l'Union, chiffrement, sauvegardes et objectifs de reprise) ; ENF-01, ENF-02, ENF-09, ENF-12, ENF-13.
- **Tests** : groupe `protections` sous le compte de l'application : chaque UPDATE, DELETE et TRUNCATE refusé sur chaque table en ajout seul ; une restauration d'essai suivie de `caisse:verifier` ; le diagnostic refuse une configuration où APP_DEBUG est vrai, où les témoins ne sont pas sécurisés, où HTTPS manque ; un test lit les en-têtes d'une page de chaque espace, d'une page publique et d'un lien secret, et un script sans nonce est refusé par le navigateur ; une maintenance annoncée à moins de 48 heures, en journée ouvrée ou du 1er avril au 20 mai est refusée, à chaque limite de part et d'autre ; pendant la maintenance, chaque espace montre la page sans geste, et un geste envoyé n'enregistre rien.
- **Vérification de l'isolation** : `app:verifier-isolation` tourne chaque nuit en production, sous le compte de l'application, et prévient l'éditeur au moindre problème (protocole, point 6) ; elle connaît `maintenances`, table du site sans `societe_id` ni `etablissement_id`.
- **Marques** : « Attend le choix de l'éditeur : hébergeur en France ou dans l'Union, coffre des clés, second site des sauvegardes (S117) ». 
- **Fait** : CI verte, rapport d'audit publié.

#### L109 · Hébergement chez Scaleway et test de restauration trimestriel

- **But** : l'hébergement de production en France, chez Scaleway, région de Paris (fr-par) seule, sauvegardes chiffrées dans une autre zone de disponibilité ; une heure de données perdues au plus (RPO) et une reprise en quatre heures au plus (RTO) ; le test de restauration chaque trimestre ; pas de page de l'état du service pour l'instant (décision de l'éditeur).
- **Dépend de** : L87 (configuration de production), L84 (journal de l'éditeur).
- **Entrée** : « Outillage », « Avant la mise en production : hébergement en France, chez Scaleway » et « Reprise après une panne et état du service » ; S264 (décision de l'éditeur) ; l'accord de l'éditeur sur le service payant (Scaleway, décision).
- **Code existant** : aucune ligne de `cahier/8-reprise-du-code-existant/` ne cite ce lot.
- **Écrans** : aucun.
- **Ce que le lot écrit** : la description de l'infrastructure dans le dépôt, sans secret ; les sauvegardes, leur chiffrement et leur rétention ; la procédure de restauration, écrite et jouée une fois avant la mise en production, puis chaque trimestre, chaque essai daté au journal de l'éditeur.
- **Règles appliquées** : « Outillage » : « Avant la mise en production » (§26), « Reprise après une panne et état du service » (§31), « Pas de page de l'état du service pour l'instant » (§32), « Ni lien « État du service » au pied du site public » (§33) ; et ce qui vaut dans chaque lot (1.3).
- **Tests** : aucune route ni aucun lien « État du service » ; la restauration d'une sauvegarde de l'essai, dans les quatre heures, avec au plus une heure de données perdues.
- **Vérification de l'isolation** : la sauvegarde restaurée garde chaque société et chaque établissement isolés (`app:verifier-isolation` sur la base restaurée).
- **Fait** : CI verte ; premier test de restauration réussi et noté.

#### L110 · Site public et pages légales

- **But** : le site public de PILIQI (accueil, ce que fait PILIQI et pour qui, abonnements, sécurité et conformité, aide, Mentions légales, Politique de confidentialité, Conditions générales, Cookies et traceurs), rédigé depuis `cahier/9-site-public/`, chaque idée acceptée une à une et l'image de chaque page acceptée par l'éditeur (étape 15) ; les pages légales que l'étape 9 rédige (L80 en écrit le texte).
- **Dépend de** : L80 (textes de la Politique de confidentialité et des droits), L83 (prix publics, partie « Abonnement » des conditions générales), L108 (aide), L109 (hébergement).
- **Entrée** : « Le nouveau PILIQI : la maquette et le cahier », « Site public » et ses points ; `cahier/9-site-public/` (`pages-legales.md`, `pages-de-presentation.md`, idées) ; le oui de l'éditeur à chaque idée et à chaque image ; les conditions générales, dont la clause de Stripe Connect que Claude écrit et que l'éditeur valide (« Intégrations et paiement en ligne »).
- **Code existant** : aucun ; l'ancien site de démonstration est retiré par L01.
- **Écrans** : SP1 « Accueil », SP2 « Ce que fait PILIQI », SP3 « Facture électronique », SP4 « Caisse sécurisée », SP5 « Pour votre activité », SP6 « Cabinets », SP7 « Sécurité et données », SP8 « Abonnements », SP9 « Commencer », SP13 « Avec votre comptable » (`site-public/`) ; E26.1 et E26.2 (« Informations légales ») ; les pages légales, dont l'image passe à l'éditeur avant le code.
- **Ce que le lot écrit** : chaque page, au français seul, sans traceur ni site tiers ; la phrase de la loi en haut de l'accueil et au pied de chaque page ; la page publique des abonnements, qui ne lit que les prix publics en vigueur et à venir, commission comprise ; les pages légales et « Cookies et traceurs », qui liste aussi les traceurs de Stripe de la seule page d'un lien de paiement, posés avec l'accord du client (L82) ; le pied des pages publiques (L07) qui y mène ; sans page ni lien « État du service » (décision de l'éditeur).
- **Règles appliquées** : « Abonnements » : « La page publique des abonnements ne lit que les … » (§56) ; « Écrans » : « Les mentions légales donnent les mentions de la loi … » (§23.1) ; « Le nouveau PILIQI : la maquette et le cahier » : « Le site public de PILIQI » (§6), « Site public » (§16), « Site public » (§17), « Site public » (§18), « Site public » (§19) ; « Outillage » : « Le site public le dit pour rassurer les sociétés » (§27) ; en renvoi, codées d'abord par un autre lot : `.claude/feuille-de-route.md` §17 ; « Abonnements, forfait et fonctions » §35 ; « Données personnelles » §5, §11 ; « Écrans » §23, §23.4 ; « Le nouveau PILIQI : la maquette et le cahier » §4 ; et ce qui vaut dans chaque lot (1.3).
- **Tests** : chaque page s'ouvre sans compte, sans témoin, sans appel à un autre site ; aucune page ne mène à la démonstration ; la page des abonnements ne lit aucun forfait propre à une société ; chaque lien du pied ; navigateur : chaque geste de chaque page.
- **Vérification de l'isolation** : la page des abonnements ne lit que `tarifs_abonnement`, jamais `tarifs_propres` ; aucune autre lecture.
- **Marques** : Écrans « pages légales » : N9 « Mentions légales », N10 « Politique de confidentialité », N11 « Conditions générales » et N12 « Cookies et traceurs » de `images-module-2b/` sont acceptées (décision de l'éditeur), et le menu du compte y mène (`images-module-26/` E26.1, E26.2) ; leur texte suit les règles, dont « Données personnelles » pour la politique de confidentialité. Pour N10 et N12, les pages à suivre, avec les traceurs de Stripe de la seule page d'un lien de paiement et la plateforme agréée qui reçoit les factures, sont `images-module-1d/images-module-2b-N12-cookies-et-traceurs.html` et `images-module-1d/images-module-2b-N10-politique-de-confidentialite.html` (`images-module-1d/LISEZMOI-ECH-W13b.md`).
- **Fait** : CI verte ; chaque page acceptée par l'éditeur.

#### CT5 · Campagne de tests finale

- **But** : la campagne finale sur une machine dédiée, au volume complet.
- **Dépend de** : L87, L108, L109, L110.
- **Code existant** : aucun fichier de `cahier/8-reprise-du-code-existant/` n'est à la campagne ; elle relance les tests des lots faits, tests existants compris, tels que les décrivent leurs fichiers de `cahier/7-tests-de-piliqi/tests-existants/`.
- **Ce que la campagne fait** : comme CT4, au volume de `cahier/1` § 31 (1 000 dossiers par cabinet, un million de lignes par exercice et par dossier, ENF-07), avec les temps de réponse d'ENF-03 à ENF-06 et d'ENF-24 mesurés, et les protections sous le compte de l'application.
- **Marques** : « Attend le choix de l'éditeur : machine dédiée au volume complet (service payant, « Outillage ») ».
- **Fait** : CI verte et rapport publié.

#### L88 · Mise en ligne et démonstration

- **But** : déployer PILIQI et mettre en ligne la démonstration, réservée aux sociétés inscrites, chacune celle de son type.
- **Dépend de** : CT5.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L88) ; le lot écrit tout ce qu'il décrit.
- **Ce que le lot écrit** :
  - le déploiement, avec les caches de configuration et de routes refaits sur chaque serveur ;
  - les deux démonstrations, « Entreprise » et « Cabinet d'expertise comptable », construites depuis la version de la maquette que réalise entièrement le code mis en production, chacune avec les seuls comptes et écrans de son type ; cette version (l'étiquette de la maquette publiée) s'écrit dans ce plan, à cette ligne, au moment de la mise en ligne, et la démonstration se remplace à chaque mise en production ;
  - chacune servie comme des fichiers statiques d'un stockage privé, sur le domaine de la démonstration, jamais celui du site réel ni l'un de ses sous-domaines, avec `connect-src 'none'`, `form-action 'none'` et `X-Robots-Tag: noindex`, sans les annotations de travail ni l'administration de l'éditeur ;
  - « Voir la démonstration », dans l'espace d'une société seulement : PILIQI vérifie la session, l'état de l'espace et le type de la société, puis ouvre l'adresse signée, valable deux heures, dont le jeton, dans le chemin, ne porte que le type et la fin de validité.
- **Règles appliquées** : « Démonstration : la maquette, réservée aux sociétés inscrites » en entier ; feuille de route, étape 15.
- **Tests** : un visiteur sans compte, une adresse sans jeton, un jeton faux, périmé (à deux heures et une seconde, contre deux heures) ou de l'autre type, et un compte dont l'espace est bloqué, fermé ou suspendu n'ouvrent rien (« page introuvable ») ; une entreprise n'ouvre que celle des entreprises et un cabinet que celle des cabinets, pendant l'essai comme après ; le jeton ne porte ni société ni compte ; les fichiers publiés ne chargent aucune ressource d'un autre site ; leurs en-têtes interdisent toute connexion et tout envoi de formulaire ; chaque document qu'ils produisent porte « Démonstration — sans valeur » ; elle n'écrit rien dans le navigateur, ni témoin ni stockage ; sa police est dans la page ; chaque SIREN, SIRET, numéro de TVA, IBAN et EAN fictif a sa clé juste, et chaque EAN commence par 2 ; chaque code d'activité est de la NAF 2025, avec son libellé officiel exact ; aucune mention « (proposé) » ni annotation de travail (étude de la partie 26, M26.32, C26.3).
- **Vérification de l'isolation** : la commande tourne sur chaque serveur après le déploiement.
- **Types d'activité (TA)** : la démonstration montre le propriétaire qui vend, l'article fabriqué, `jmorel`, `srenaud` et `drak` avec leurs établissements, et le compte d'une personne seule qui vend, une boulangère micro-entrepreneuse (TA, partie 7.1). Entrée : « Démonstration : la maquette, réservée aux sociétés inscrites » réécrit (TA, partie 7.2).
- **Marques** : « Attend le choix de l'éditeur : domaine de la démonstration et hébergeur (S117) ».
- **Fait** : CI verte, PILIQI en ligne ; étape 15 cochée.

## 4. Tableaux de couverture

### 4.1 Fichiers de règles et lots

Le plan par partie range chaque puce de chaque fichier de règles dans une partie de PILIQI ou dans un fichier commun. Ce tableau en est tiré : pour chaque fichier, les lots des parties où ses puces sont rangées et ceux qui le citent, dans l'ordre de 3.1. « Commun » : une part de ses puces est dans un fichier commun, que lit chaque lot qu'il touche.

| Fichier | Lots | Commun |
| --- | --- | --- |
| « Abonnements, forfait et fonctions » | L90, L09, L21, L96, L98, L93, L100, L48, L102, L82, L83, L84, L108, L110 | oui |
| « Abonnements » | L90, L09, L11, L21, L48, L69, L83, L84, L110 | non |
| « Achats et stock » | L03, L09, L11, L17, L18, L19, L23, L24, L96, L93, L33, L40, L42, L43, L44, L106, L78, L79 | oui |
| « Activités et limites connues » | L03, L09, L11, L97, L33, L106, L108 | non |
| « Administration de l'éditeur » | L01, L91, L26, L53, L63, L70, L80, L82, L83, L84, L107, L87, L88 | oui |
| « API et webhooks » | L82 | oui |
| « Le cabinet hors des établissements de son client » | L50, L102 | oui |
| « Cabinets d'expertise comptable, suite » | L48, L69, L70, L83 | oui |
| « Cabinets d'expertise comptable » | L90, L24, L29, L46, L47, L48, L49, L50, L51, L69, L79, L83, L84 | oui |
| « Caisse et clôtures » | L02, L05, L08, L20, L21, L22, L24, L94, L95, L96, L26, L27, L28, L30, L31, L33, L41, L42, L43, L103, L79, L80, L82, L84, L107, L87 | oui |
| « Clients, produits, fournisseurs » | L13, L14, L15, L17, L22, L24, L94, L95, L96, L27, L30, L31, L78, L79, L80 | oui |
| « Charges et TVA » | L14, L34, L100, L35, L40, L79 | non |
| « Commission du paiement en ligne » | L83, L84 | oui |
| « Comptabilité de la société : clôture, banque et trésorerie » | L36, L103, L104, L105, L57, L58, L61, L64, L82 | oui |
| « Comptabilité de la société » | L37, L45, L52, L102, L103, L104, L105, L56, L66, L68, L72, L78 | oui |
| « Comptes et équipe » | L04, L05, L07, L08, L09, L12, L21, L22, L24, L94, L95, L96, L26, L27, L30, L31, L33, L34, L100, L35, L38, L43, L46, L47, L48, L49, L50, L71, L79, L80, L84 | oui |
| « Connexion et sécurité des comptes » | L04, L07, L08, L12, L35, L79, L80, L84, L86, L87 | oui |
| « Conservation et effacements » | L05, L48, L102, L104, L82, L83, L107 | oui |
| « Déclaration de TVA » | L22, L23, L35, L45, L60, L66, L78 | non |
| « Demandes répétées » | L08, L97, L98, L99, L48, L102, L103, L104, L56, L79, L82, L83, L84, L107 | oui |
| « Démonstration : la maquette, réservée aux sociétés inscrites » | L01, L80, L84, L88 | oui |
| « Développement » | L91, L52, L105, L79, L80, L82, L84 | oui |
| « Devis » | L90, L25, L27, L97, L32, L82 | oui |
| « Documents de vente » | L03, L90, L11, L21, L22, L23, L24, L94, L95, L25, L27, L97, L98, L30, L31, L99, L32, L39, L43, L45, L82 | oui |
| « Données personnelles » | L05, L80, L82, L84, L110 | non |
| « Échanges entre le comptable et la société » | L49, L52, L56, L67, L70 | non |
| « Écrans » | L01, L05, L06, L08, L90, L12, L92, L13, L48, L78, L82, L86, L108, L87, L110 | oui |
| « E-mails, journal d'audit, téléchargements, fichiers reçus » | L05, L08, L90, L17, L20, L22, L23, L96, L25, L27, L97, L28, L31, L32, L100, L35, L51, L52, L105, L56, L60, L78, L79, L80, L82, L83, L84, L107 | oui |
| « Équipe et dossiers du cabinet » | L47, L48, L55, L69, L70 | oui |
| « Facture électronique (SUPER PDP) » | L11, L34, L100, L38, L39, L40, L41, L45, L79 | oui |
| « Guichet unique OSS » | L45 | non |
| « Hébergement, chantiers et location » | L21, L22, L24, L95, L27, L97, L98, L30, L31, L99, L32, L33, L39, L43, L45, L82 | oui |
| « Inscription et vérification de la société » | L03, L04, L09, L10, L11, L33, L106, L46, L48, L84, L107 | oui |
| « Intégrations et paiement en ligne » | L22, L37, L103, L80, L82, L84, L110 | oui |
| « Isolation : lectures permises aux cabinets et entre cabinets et sociétés » | L35, L45, L48, L49, L53, L71, L72, L79 | oui |
| « Isolation, suite : lectures permises dans l'espace de la société » | L28, L29, L34, L35, L36, L45, L103 | oui |
| « Isolation des sociétés et des établissements, lectures permises hors portée » | L03, L06, L08, L09, L10, L14, L24, L25, L36, L38, L46, L49, L79, L82, L83, L84, L86 | oui |
| « Livre de police et objets d'occasion » | L42, L43, L44, L106 | oui |
| « Lois à relire avant leur lot (suite) » | L69, L83 | oui |
| « Lois à relire avant leur lot » | L89, L05, L90, L10, L11, L91, L92, L14, L16, L17, L19, L20, L21, L22, L24, L94, L95, L96, L25, L26, L27, L97, L98, L28, L29, L30, L31, L99, L32, L33, L34, L100, L35, L37, L38, L39, L40, L42, L43, L44, L106, L45, L46, L47, L51, L102, L104, L105, L54, L55, L57, L58, L59, L60, L63, L68, L69, L71, L72, L78, L79, L80, L82, L83, L84, L110, L88 | oui |
| « Méthodes du cabinet » | L47, L55, L62, L63, L64 | oui |
| « Autres missions du cabinet » | L47, L66, L67, L68, L69, L71, L72, L73, L74, L75, L77 | oui |
| « Le nouveau PILIQI : la maquette et le cahier » | L01, L90, L102, L80, L84, L110, L88 | oui |
| « Organisation du travail » | chaque lot | oui |
| « Outillage » | L01, L02, L89, L05, L08, L90, L20, L100, L45, L103, L80, L82, L84, L85, L87, L109, L110, CT5 | oui |
| « Paiements et avoirs, demandes répétées » | L08, L22, L23, L24, L27, L97, L32, L33, L39, L52, L79, L82, L84 | oui |
| « Place des documents déposés » | L90, L11, L83 | oui |
| « Prix et TVA des achats » | L17, L18, L40, L103, L79 | non |
| « Prix et TVA des ventes » | L15, L16, L17, L18, L19, L21, L23, L24, L94, L96, L30, L31, L32, L39, L45 | oui |
| « Production comptable du cabinet » | L45, L60, L66, L67, L68, L69, L76, L77 | oui |
| « Prorata et crédit de TVA » | L35 | non |
| « Régime micro et régime réel » | L37, L102, L105 | non |
| « Sécurité du code » | L83 | oui |
| « Société et établissements » | L02, L03, L09, L10, L11, L16, L33, L34, L35, L106, L46, L78, L84, L107 | oui |
| « Vendeurs et tableau de bord » | L04, L91, L92, L21, L24, L29, L36, L46, L48, L102, L63, L69, L71, L79, L82, L83, L84 | oui |
| « Tables de la base, suite » | L48, L70, L83 | oui |
| « Tables de la base » | L90 | oui |
| « Territoires et ventes hors de France » | L02, L11, L45 | oui |
| « TVA exigible et régimes de TVA » | L10, L11, L16, L22, L23, L35, L45, L60 | non |
| « TVA sur la marge » | L43 | oui |
| « Vitesse et tables de totaux » | L91, L45, L102, L82, L83 | oui |

### 4.2 Étapes de la feuille de route

| Étape | Lots |
| --- | --- |
| 0 · Nouveau PILIQI, conçu dans la maquette et le cahier | condition de départ de L01 (« commence à créer le code ») ; ce plan. Le lot CIBS n'a pas de lot à part : la TVA au CIBS s'écrit dès L16 et L21 (S14), et chaque calcul suit la loi à sa date (1.3) |
| 1 · Corrections et architecture société, établissements, membres | L01 à L33 (L30 à L33 : activités des établissements, TA) ; L89 à L99 |
| 1 bis · Campagne de tests initiale | CT1, relancée en CT2, CT3, CT4 et CT5 |
| 2 · Intégration SUPER PDP | L38 à L41 |
| 3 · Caisse sécurisée, fin | L20, L21, L24, L26 |
| 4 · Journal d'audit des actions importantes | L05, puis chaque lot qui ajoute une action importante ; L51 pour le cabinet |
| 5 · Comptabilité | L35, L37, L49 ; la comptabilité générale de la société : L102 à L105 |
| 6 · Tableau de bord et rapports | L29, L36 ; tables de totaux et vérification de chaque nuit : L91 ; compteurs des listes : L92 ; rapports exportables : aucun (S260) |
| 7 · Stock | L78 |
| 8 · Pièces jointes, contacts, coordonnées bancaires | L79 |
| 9 · Données personnelles, puis relance de la campagne | L80, CT3 |
| 10 · API v1 et webhooks | sans objet ; L01 écrit le test « aucune route /api » |
| 11 · Paiement d'une facture par un lien Stripe | L82 |
| 12 · Abonnements | L90 (fonctions prises et garde commune), L83, et l'onglet « Commissions » de l'éditeur en L84 |
| 13 · Administration de l'éditeur, puis relance de la campagne | L84, L107, CT4 |
| 14 · Achats auprès de particuliers | L42, L43, L44, L106, puis L45, le guichet unique OSS, que TA, D10, place après l'étape 14 |
| 15 · Mise en production | L85, L86, L108, L87, L109, L110, CT5, L88 |

### 4.3 Modules et sections du cahier

| `cahier/1` | Lots |
| --- | --- |
| § 2 · Utilisateurs, rôles et droits | L04, L12, L47 |
| § 3 · Exigences réglementaires | chaque lot qui calcule ou déclare (1.3, « Lois ») |
| § 4.1 à 4.3 · Deux espaces liés, synchronisation, liaison | L48, L49, L52, L70 |
| § 4.4 à 4.6 · Plan de navigation, directives des maquettes, maquette unique | L06, L52, L86 |
| § 4.7 · Livre de police | L42 |
| § 5 · M01 Dossiers clients et paramétrage | L53 |
| § 6 · M02 Plan comptable, tiers et journaux | L54 |
| § 7 · M03 Collecte et pré-comptabilisation | L56 |
| § 8 · M04 Saisie des écritures | L55 |
| § 9 · M05 Banque | L57 |
| § 10 · M06 Lettrage, comptes de tiers, balance âgée | L58 |
| § 11 · M07 Consultations et éditions | L59 |
| § 12 · M08 TVA et déclarations courantes | L60 ; E-M08-02 en L66 ; la TVA de la société en L35 ; la marge en L43 et L44 |
| § 13 · M09 Immobilisations | L61 |
| § 14 · M10 Travaux d'inventaire | L62 |
| § 15 · M11 Révision et supervision | L63 |
| § 16 · M12 Clôture de l'exercice | L64 |
| § 17 · M13 FEC | L65 ; l'export de la société en L37 |
| § 18 · M14 Liasse fiscale et dépôt noté | L66 |
| § 19 · M15 Plaquette, états financiers, attestation | L67 |
| § 20 · M16 Approbation et dépôt au greffe | L68 |
| § 21 · M17 Gestion interne du cabinet | L69 |
| § 22 · M18 Liaison avec l'espace de la société | L48, L49, L51, L52, L70 |
| § 23 · M19 Social et paie | L71 |
| § 24 · M20 Juridique des sociétés | L72 |
| § 25 · M21 Conseil, prévisionnel et pilotage | L73 |
| § 26 · M22 Fiscalité personnelle du dirigeant | L74 |
| § 27 · M23 Missions particulières | L75 |
| § 28 · M24 Secteurs particuliers | L76 |
| § 29 · M25 Déclarations complémentaires | L77 |
| § 30 · Interfaces et intégrations externes | L09 (Sirene), L38 (plateformes agréées), L56, L57, L60, L68, L71, L72, L74, L77, L82, L103 ; liste en 5.9 |
| § 31 · Exigences non fonctionnelles | L05 (ENF-14), L49 (ENF-10, ENF-22), L71 (ENF-23, ENF-24), L85 à L88, L89 (faketime), L109 (hébergement, reprise après une panne), CT5 |
| § 32 · Reprise de données et réversibilité | L65 (import du FEC), L70, L71, L72, L74, L80 |
| § 33 · Recette R01 à R37 | L53 à L77, famille `recette` des cas de référence |
| § 34 · Lotissement | l'ordre de 3.1 : tout se code, P1 à P3, lot par lot |

### 4.4 Code existant

Les 2109 fichiers de la liste de référence de `cahier/8-reprise-du-code-existant/` : 557 à garder, 1299 à adapter, 14 à remplacer, 239 à retirer. Un fichier compte dans son lot principal ; la dernière colonne compte aussi les fichiers qu'un lot reçoit d'un autre (renommés par L01, ou qui perdent un renvoi). Un lot absent du tableau n'a aucun code existant.

| Lot | Fichiers | Garder | Adapter | Remplacer | Retirer | Lignes qui citent le lot |
| --- | --- | --- | --- | --- | --- | --- |
| L01 | 1297 | 98 | 966 | 0 | 233 | 1520 |
| L02 | 4 | 2 | 2 | 0 | 0 | 16 |
| L03 | 20 | 11 | 9 | 0 | 0 | 46 |
| L04 | 20 | 8 | 12 | 0 | 0 | 66 |
| L05 | 11 | 4 | 7 | 0 | 0 | 23 |
| L06 | 44 | 30 | 14 | 0 | 0 | 86 |
| L07 | 27 | 18 | 9 | 0 | 0 | 47 |
| L08 | 56 | 45 | 11 | 0 | 0 | 85 |
| L09 | 78 | 63 | 15 | 0 | 0 | 131 |
| L10 | 4 | 1 | 3 | 0 | 0 | 11 |
| L11 | 12 | 1 | 11 | 0 | 0 | 62 |
| L12 | 21 | 10 | 11 | 0 | 0 | 50 |
| L13 | 11 | 4 | 7 | 0 | 0 | 39 |
| L14 | 11 | 0 | 11 | 0 | 0 | 26 |
| L15 | 5 | 1 | 4 | 0 | 0 | 8 |
| L16 | 15 | 12 | 3 | 0 | 0 | 29 |
| L17 | 38 | 16 | 22 | 0 | 0 | 100 |
| L18 | 15 | 6 | 9 | 0 | 0 | 23 |
| L19 | 22 | 6 | 16 | 0 | 0 | 36 |
| L20 | 24 | 15 | 9 | 0 | 0 | 67 |
| L21 | 70 | 38 | 32 | 0 | 0 | 176 |
| L22 | 21 | 11 | 10 | 0 | 0 | 41 |
| L23 | 19 | 9 | 10 | 0 | 0 | 35 |
| L24 | 14 | 2 | 12 | 0 | 0 | 37 |
| L25 | 13 | 3 | 10 | 0 | 0 | 48 |
| L26 | 4 | 3 | 1 | 0 | 0 | 11 |
| L27 | 5 | 2 | 3 | 0 | 0 | 29 |
| L28 | 11 | 5 | 6 | 0 | 0 | 29 |
| L29 | 39 | 21 | 16 | 0 | 2 | 87 |
| L34 | 28 | 20 | 8 | 0 | 0 | 64 |
| L35 | 18 | 17 | 1 | 0 | 0 | 28 |
| L36 | 2 | 0 | 2 | 0 | 0 | 7 |
| L38 | 9 | 1 | 2 | 6 | 0 | 11 |
| L39 | 4 | 3 | 1 | 0 | 0 | 13 |
| L41 | 6 | 3 | 3 | 0 | 0 | 9 |
| L46 | 26 | 23 | 3 | 0 | 0 | 29 |
| L47 | 4 | 0 | 4 | 0 | 0 | 5 |
| L48 | 43 | 25 | 11 | 7 | 0 | 63 |
| L49 | 5 | 0 | 5 | 0 | 0 | 14 |
| L50 | 27 | 17 | 5 | 1 | 4 | 73 |
| L51 | 3 | 0 | 3 | 0 | 0 | 5 |
| L53 | 0 | 0 | 0 | 0 | 0 | 2 |
| L70 | 0 | 0 | 0 | 0 | 0 | 2 |
| L80 | 1 | 1 | 0 | 0 | 0 | 1 |
| L86 | 2 | 2 | 0 | 0 | 0 | 10 |
| — | 29 | 29 | 0 | 0 | 0 | 29 |

## 5. Services extérieurs soumis à l'éditeur

« Outillage » demande que chaque service extérieur du cahier se soumette à l'éditeur, un par un, avant le début du code, et que ce plan en tienne la liste. Un service non accepté reste hors de PILIQI, simulé seulement dans la maquette. Chaque lot code l'interface et sa fausse implémentation ; l'adaptateur réel attend le choix.

| Service | Source | Lots |
| --- | --- | --- |
| Signature électronique eIDAS (Q23.7 de l'étude de la partie 23, ouverte) | « Outillage » ; S116 ; `cahier/1` § 30 | L67, L68, L69, L75 ; plus L72, qui ne fait signer aucun acte (étude de la partie 18, C18.8) |
| Agrégateur bancaire, EBICS ou DSP2 (Q23.6, ouverte) | « Outillage » ; S116 ; `cahier/1` § 30 | L57, L103 : d'ici l'accord, la banque entre par l'import des relevés |
| Lecture des pièces (OCR) : refusée (décision de l'éditeur) ; Q23.8 sans objet | « Outillage » ; S116 | aucun |
| Réception des e-mails et adresse de collecte d'un dossier (Q23.9, ouverte) | « Outillage » ; S115 ; S116 | L52, L56 |
| Plateformes agréées autres que SUPER PDP (Q23.11, ouverte) | « Outillage » ; S90 ; S116 | L56 |
| Authentification unique (SSO) (Q23.10, ouverte) | « Outillage » ; S79 | aucun : pas de SSO tant que l'éditeur ne le demande pas |
| API publique REST, webhooks, OAuth 2.0 : refusés (décision de l'éditeur) ; Q22.1 et Q23.12 sans objet ; PILIQI n'est que client de l'OAuth de Stripe (décision de l'éditeur-Q1) | « Outillage » ; « API et webhooks » | aucun ; L01 écrit le test « aucune route /api » |
| Partenaire EDI (TVA et son télérèglement ; jamais la liasse ni les déclarations de résultats, étude de la partie 17, Q17.4) | `cahier/1` § 30 ; S116 | L60, L77 |
| Guichet unique, greffe : sans objet, les formalités et le dépôt des comptes se font hors de PILIQI et se notent (étude de la partie 17, D6 ; étude de la partie 18, C18.8) | `cahier/1` § 30 | L72 |
| Supports d'annonces légales | `cahier/1` § 30 | L72 |
| net-entreprises.fr (canal de dépôt des DSN, étude de la partie 18, Q18.2, ouverte), import des logiciels de paie ; ni DPAE ni coffre-fort du salarié (Q18.1, option recommandée, et C18.8) | `cahier/1` § 30 | L71 |
| Portail de la douane : sans objet, l'état récapitulatif et l'enquête se déposent hors de PILIQI et se notent (étude de la partie 18, Q18.6, option recommandée) | `cahier/1` § 30 | L77 |
| Transmission de la déclaration de revenus du dirigeant : sans objet, PILIQI n'en télétransmet aucune (étude de la partie 18, Q18.5, option recommandée) | `cahier/1` § 30 ; EF-M22-07 | L74 |
| Prestataire de paiement en ligne : Stripe, accepté (décision de l'éditeur), par Stripe Connect (décision de l'éditeur) ; Q23.1 close | « Outillage » ; « Intégrations et paiement en ligne » ; feuille de route, étape 11 | L82 (« Entrée » : stripe.js sur la seule page du lien de paiement, sans attendre de réponse écrite de Stripe, avec l'accord du client, S257-Q2, S257-Q7) |
| Outils comptables et outils du client : connecteurs refusés (décision de l'éditeur) ; Q23.12 sans objet | « Outillage » ; `cahier/1` § 30 | aucun |
| Prestataire d'encaissement des abonnements et plateforme agréée des factures de l'éditeur (Stripe, sur le compte de l'éditeur ; SUPER PDP, par un compte au nom de l'entreprise PILIQI : décision de l'éditeur) | « Outillage » ; « Abonnements » ; `cahier/1` § 30 ; feuille de route, étape 12 | L83 (« Entrée ») |
| Hébergeur, coffre des clés, second site des sauvegardes, domaine de la démonstration : Scaleway, région de Paris, accepté (« Outillage ») | S117 ; « Démonstration : la maquette, réservée aux sociétés inscrites » ; « Outillage » | L87, L109, L88 |
| Page de l'état du service : pas pour l'instant (décision de l'éditeur) | « Outillage » | aucun |
| Machine dédiée au volume complet | feuille de route, étape 15 | CT5 |
| Conversion du format HEIC | S60 | L08 ; L79 ne l'attend plus, la règle la tranche (étude de la partie 20, C20.8) |
| Guichet unique OSS des ventes à distance | TA, D10 | L45 (« Entrée ») |

Déjà choisis par les règles, derrière une interface et une fausse implémentation (« Société et établissements », « Chaque fournisseur externe ») : le répertoire Sirene (INSEE), le registre national des entreprises (INPI), l'envoi recommandé, l'annuaire de l'Ordre des experts-comptables, SUPER PDP et l'antivirus.
