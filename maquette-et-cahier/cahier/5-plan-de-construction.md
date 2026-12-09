# Plan de construction du nouveau PILIQI

8 décembre 2026

Ce plan construit PILIQI de A à Z, lot par lot, à partir de son code existant (décision de l'éditeur du 08/12/2026) : ce qui est fait et suit la maquette se garde, avec ses tests ; ce qui diffère s'adapte ; ce qui manque s'ajoute ; seuls l'ancien site de démonstration, remplacé par la maquette, et le semis, supprimé (décision de l'éditeur du 08/12/2026, protocole, point 6), se retirent. Il s'appuie sur la maquette (`ECRANS.md`, `COMPTES.md`, `REPRODUIRE.md`), sur le cahier (`cahier/1` à `cahier/4`), sur l'état des lieux du code existant (`cahier/8-reprise-du-code-existant/`) et sur les règles de `.claude/rules/`. Chaque lot dit ce qu'il garde, adapte, remplace, retire et ajoute du code existant (« Code existant »), puis l'état qu'il atteint (« Ce que le lot écrit »).

## 1. Principes

### 1.1 Ce qui prime

1. Le protocole de rigueur de `CLAUDE.md` (points 1 à 9) prime sur tout, ce plan compris.
2. Viennent ensuite la maquette et le cahier. Ils priment sur une règle de `.claude/rules/` qu'ils contredisent, et cette règle se réécrit.
3. Viennent enfin les règles de `.claude/rules/`.
4. Une contradiction entre la maquette et le cahier, ou un point qu'aucun des deux ne tranche, se soumet à l'éditeur avant le lot qu'il touche (marque « Entrée », 1.5).

### 1.2 Partir du code existant

- PILIQI part de son code existant, là où il s'est arrêté (décision de l'éditeur du 08/12/2026). Ce qui est fait et suit la maquette se garde, avec ses tests. Ce qui diffère s'adapte : les écrans comme ceux de la maquette, « établissement » partout, la structure société → établissements → membres, les règles nouvelles. Ce qui manque s'ajoute. Seuls se retirent l'ancien site de démonstration, remplacé par la maquette (`demonstration.md`, « La démonstration de PILIQI est sa maquette »), et le semis, supprimé (décision de l'éditeur du 08/12/2026, protocole, point 6).
- `cahier/8-reprise-du-code-existant/` dit, fichier par fichier, ce que devient chaque fichier du dépôt (garder, adapter, remplacer, retirer), dans quel lot, et ce qui change. Sa liste de référence est figée dans `cahier/8-reprise-du-code-existant/0-liste-de-reference.txt` : les 2109 chemins du code existant, triés, sous un en-tête qui dit le commit du code d'où ils viennent (`860014ae`). Le contrôle C17 de la maquette vérifie que chaque chemin de cette liste a exactement une ligne dans `cahier/8`, et que chaque chemin cité par `cahier/8` est dans la liste ; tant que le code n'a pas commencé (constante `LE_CODE_A_COMMENCE` de `maquette/outils/verifier.py`), il vérifie aussi que `git ls-files` donne exactement la liste figée. Chaque lot de la partie 3 en tire sa partie « Code existant ».
- « Ce que le lot écrit » décrit l'état que le lot atteint. Le lot part du fichier existant que `cahier/8` lui donne, et n'écrit de neuf que ce qui manque.
- Chaque test existant se reprend avec toutes ses assertions. Un test d'une règle qui a changé s'adapte à la règle nouvelle, jamais en s'affaiblissant (protocole, points 3 et 4). `cahier/7-tests-de-piliqi/tests-existants/` décrit chaque fichier de test existant, méthode par méthode et assertion par assertion.
- Une règle, la maquette ou le cahier qui contredit le code existant l'emporte : le code s'adapte. Le code existant ne tranche jamais un point que la maquette, le cahier et les règles laissent ouvert : ce point se soumet à l'éditeur (1.1, point 4).
- L01 fait la reprise préalable, que tous les lots suivants supposent : le retrait de l'ancien site de démonstration, le retrait du semis, le renommage « magasin » → « établissement » de tout le dépôt, le contexte actif sous son nom (`ContexteActif`), et l'outillage de la partie 2. Au début du code, L01 passe `LE_CODE_A_COMMENCE` à `True` : la comparaison de la liste figée à `git ls-files` s'arrête, et chaque lot coche ensuite dans `cahier/8` les fichiers qu'il a traités. Chaque autre changement se fait dans le lot qui le demande. Un fichier retiré par un autre lot perd ses renvois dans ce même lot. La CI de chaque lot reste verte (protocole, point 3).
- Le code existant d'un lot plus loin dans l'ordre reste en place, renommé par L01, et ses tests restent verts jusqu'à ce lot.
- L'ordre des lots de la partie 3 ne change pas pour la reprise. La reprise préalable tient tout entière dans L01, qui vient déjà en premier. Le code existant des lots suivants ne fait qu'avancer une partie de leur travail.
- Le code ne commence que quand l'éditeur dit « commence à créer le code ». Ensuite, les lots se codent dans l'ordre de la partie 3, sans rien demander à l'éditeur.
- Une question qui reste à l'éditeur est une condition d'entrée d'un lot, écrite dans ce plan (marques de 1.5). Un lot dont une condition d'entrée manque ne commence pas. Le lot suivant dont les dépendances sont faites passe avant lui.
- Les réponses de l'éditeur du 8 décembre 2026 à l'étude des types d'activité (TA, 1.6) valent dès maintenant : deux types, « Entreprise » et « Cabinet d'expertise comptable » ; six activités cochées par établissement ; le propriétaire vend lui-même dans les établissements où il coche « Je vends moi-même ici » ; les articles fabriqués ou préparés par l'entreprise se vendent comme des biens, sans stock suivi. Le reste de l'étude est une décision de Claude, appliquée telle quelle. Les règles, `cahier/1`, `cahier/2` et la maquette ne les portent pas encore : chaque lot qu'elles touchent a pour « Entrée » leur report, et attend les écrans que TA, partie 7.1, ajoute ou change (5.1).
- « Établissement » remplace l'ancien mot partout : tables (`etablissements`, `etablissements_cabinet`), colonnes (`etablissement_id`), traits et scopes (`BelongsToEtablissement`, `EtablissementScope`), locataire du panneau `app` (`Etablissement`), routes, textes des écrans, messages, tests et commentaires. L01 fait ce renommage dans tout le dépôt. L'ancien mot ne s'écrit plus nulle part.
- Une table se cite sous son nom de l'index de `cahier/2`, jamais sous un ancien nom.

### 1.3 Ce que chaque lot respecte toujours

- **Isolation** (protocole, point 2 ; `cahier/2`, règles RG-BD-01 à RG-BD-08 ; `isolation-et-lectures.md`) :
  - quatre niveaux (site, société, établissement, lien) et six portées (`cahier/3`, « Le socle ») ;
  - toute référence entre tables d'établissement par une clé composée (`etablissement_id`, …) vers une unicité (`etablissement_id`, `id`) ; vers une fiche de la société (un fournisseur), par (`societe_id`, …) vers (`societe_id`, `id`) ;
  - toute unicité limitée à l'établissement ou à la société, hors la liste fermée du protocole ;
  - jamais `etablissement_id` ni `societe_id` dans `$fillable` ;
  - toute action relit sous verrou la fiche qu'elle reçoit, dans l'établissement ou la société actifs ;
  - toute requête qui contourne un scope filtre explicitement et figure dans la liste fermée des lectures permises (`isolation-et-lectures.md`, « Seules lectures permises ») ;
  - aucun écran ni aucun message ne laisse deviner un autre établissement ni une autre société.
- **Montants** : centimes entiers, TVA calculée une seule fois, ligne par ligne, depuis le TTC (`prix-et-tva.md`, « Calcul d'une vente ») ; aucun total par une somme de la base sur une colonne décimale ; rien ne se recalcule ensuite.
- **Base** : une seule migration de création par table, avec son schéma final ; jamais de migration de reprise (S121) ; la base se recrée sur le poste par `php artisan migrate:fresh`.
- **Semis** : supprimé (décision de l'éditeur du 08/12/2026, protocole, point 6). L01 retire tout le semis : `database/seeders/` (dont `DatabaseSeeder.php` et `SemisComplet`), ce qui ne sert qu'à lui (`SemisEnCours`), ses tests du groupe `semis`, la tâche « Semis complet » de la CI et le groupe `semis` de `phpunit.xml`, dans un commit à part. Aucun lot ne recrée de semis : une table se remplit par les gestes de l'écran, ou, dans les tests, par les fabriques (`database/factories/`, qui restent). La vérification de l'isolation de toute la base (`app:verifier-isolation`), par Laravel et par SQL, reste : elle existe déjà, chaque lot qui crée ou change une table la tient à jour, et elle tourne chaque nuit, en production comme en développement, en prévenant l'éditeur au moindre problème. Un test du dépôt vérifie qu'il ne reste aucun semis (`tests-generaux.md`, `test_aucun_semis`).
- **Tests** : Claude ne lance aucun test sur le poste. Avant le commit, seuls Pint (`vendor/bin/pint --dirty --format agent`) et Larastan (`vendor/bin/phpstan analyse --no-progress --memory-limit=3G`) se lancent. La CI de GitHub passe tous les tests, à chaque envoi. Un lot n'est fait que quand sa CI est verte.
- **CI rouge** : chaque lot lit la CI de la tête poussée, toutes ses courses, à son début et avant son commit. Rouge à cause du code de PILIQI, il corrige la cause de chaque échec dans un commit à part, « Réparation de la CI rouge de <commit> », envoyé avec le lot. Jamais un test affaibli, sauté ni supprimé. Avant la mise en production, l'échec de la tâche « Audit des dépendances » ne bloque rien : le compte rendu le signale en une ligne.
- **Types** : jamais de `@var`, `@phpstan-var` ni `@psalm-var` hors d'une déclaration de propriété ou de constante ; jamais de `@phpstan-ignore` ni d'`ignoreErrors` (protocole, point 7).
- **Écrans** : chaque écran de la maquette se reproduit comme son image (`REPRODUIRE.md` ; `ecrans.md`, « Images des écrans »). Un écran dont PILIQI a besoin et que la maquette ne montre pas attend son image (marque « Attend l'écran de la maquette »). Un geste qui ne change que l'affichage de données déjà présentes n'appelle jamais le serveur, et son test en navigateur compte zéro requête. Tout geste qui appelle le serveur change des données retenues, et le compte rendu du lot le dit (`ecrans.md`, « Un geste d'écran qui ne change que l'affichage »).
- **Lois** : le code de fiscalité, de finances et de TVA suit les lois en vigueur, cherchées sur Légifrance, le BOFiP et impots.gouv.fr. Une loi à venir déjà publiée s'applique d'elle-même à sa date. La TVA passe au CIBS le 01/01/2027 (`LOIS-S10-S26.md`, « Ce qui vaut pour tous les points »).
- **Agents** (protocole, point 9) : développement par Sonnet 5.5 (effort high) ; relecture indépendante par Opus 5.5 (xhigh) ; relecteur TVA et caisse et relecteur de l'isolation par Opus 5.5 (xhigh) pour chaque lot qui touche l'argent, la TVA, la caisse sécurisée ou l'isolation ; corrections critiques par Opus 5.5 (xhigh), corrections simples par Sonnet 5.5 (high).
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

Quatre marques, toujours écrites de la même façon, disent ce qui attend autre chose que le code.

- **« Entrée : »** une condition à remplir avant que le lot commence (une partie de `cahier/2` écrite et validée par l'éditeur, une réponse de l'éditeur).
- **« Attend l'écran de la maquette : »** un écran nécessaire que la maquette ne montre pas encore. Le lot code tout le reste ; l'écran se code dès que son image est dans la maquette, dans le même lot s'il n'est pas encore fusionné, sinon dans un lot de reprise au même nom suivi de « bis ».
- **« Attend le choix de l'éditeur : »** un service extérieur ou un outil que l'éditeur choisit (S60, S115, S116, S117). Le lot code l'interface et sa fausse implémentation de test ; l'adaptateur réel se code dans le lot qui porte la marque, une fois le choix fait.
- **« À revoir après une étude : »** un point qu'une étude en cours peut changer (partie 5). Le lot se code comme le cahier et les règles le disent aujourd'hui, et comme la maquette et le cahier l'emportent sur une règle qu'ils contredisent. Si l'étude conclut avant le code du lot, le lot suit sa conclusion ; après, un lot de reprise s'ajoute.

### 1.6 Comment ce plan cite ses sources

- Une règle : `fichier.md`, « premiers mots de la puce » de la partie « Décisions de l'éditeur ».
- Le cahier : `cahier/1` § (numéro de section), EF-Mxx-nn et RG-Mxx-nn ; `cahier/2`, partie n et règle RG-BD-nn ; `cahier/3`, titre de section ; `cahier/4`, LP1 à LP3.
- Un écran : son numéro d'`ECRANS.md`, sa clé de route de la maquette (`v`, `t`, `x`) et les comptes de `COMPTES.md` qui le voient.
- Une décision : S<n> de `CONTRADICTIONS.md` ; Q1 à Q5 pour les réponses de l'éditeur du 7 décembre 2026 ; les points de loi S10 à S26 de `LOIS-S10-S26.md`.
- L'étude des types d'activité : TA, pour `ETUDE-TYPES-D-ACTIVITE.md`, acceptée par l'éditeur le 8 décembre 2026, avec son point (D1 à D15) ou sa partie (3 à 7).
- Un scénario de recette : R01 à R37 de `cahier/1` § 33.

## 2. Socle technique

### 2.1 Le dépôt existant

- Branche du premier lot : `lot/socle`, partie de la branche principale.
- Le dépôt garde son code : Laravel 13, Filament 3, les trois panneaux, les domaines, les migrations, les fabriques et les tests existants (`cahier/8-reprise-du-code-existant/`).
- L01 en retire l'ancien site de démonstration, comme le veut `demonstration.md` (« le premier lot du code supprime ce site ») : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables (`cahier/2`, partie 18), ses tests et ses lignes de la matrice des décisions. Il le fait dans un commit à part, « Retrait de l'ancien site de démonstration ».
- L01 en retire aussi le semis (1.3), dans un autre commit à part, « Retrait du semis » : `database/seeders/`, `app/Console/SemisEnCours.php`, les tests du groupe `semis` (`DatabaseSeederTest`, `SemisCompletTest`, `SemisAchatDUnMoisAVenirTest`, `DonneesSemeesTest`) et le test de `PlanificateurTest` qui ne vérifie que lui, la tâche « Semis complet » de `tests.yml`, le groupe `semis` de `phpunit.xml`, l'autochargement `Database\Seeders\` de `composer.json`, `semis_mot_de_passe` de `config/piliqi.php` et ses réglages, les parties du `README.md` sur le semis. Les fabriques restent.
- Les seuls autres fichiers retirés sont ceux qu'une règle condamne, chacun dans le lot qui touche son domaine (`cahier/8`, sort « retirer »).
- `.claude/`, `CLAUDE.md`, `AGENTS.md` et `.github/dependabot.yml` (arrêté : `open-pull-requests-limit: 0`) restent tels quels.
- La licence reste propriétaire (`"license": "proprietary"` dans `composer.json`, `"license": "UNLICENSED"` dans `package.json`).

### 2.2 Versions exactes

Aucune mise à jour pendant le développement (`outillage.md`, « Paquets : pendant le développement, aucune mise à jour »). Les versions sont celles-ci, fixées par `composer.lock` et `package-lock.json` :

| Paquet | Version | Rôle |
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

- Extensions PHP déclarées dans `composer.json` : `gd`, `openssl`, `pdo_pgsql`, `sodium`, `zip` (`outillage.md`, « Extensions PHP »).
- Programmes du système : `qpdf` (lecture des PDF reçus) et l'antivirus ClamAV derrière une interface (L08).
- Aucun outil Node pour PILIQI (Vite, Tailwind) : les feuilles de style s'écrivent à la main et s'enregistrent comme ressources de Filament (S56). Node ne sert qu'à Playwright dans la CI.
- Un nouveau paquet suit `outillage.md`, « Ajout de paquets » ; aucun paquet inutilisé.

### 2.3 PostgreSQL 18

- Base en UTF8, collation `C.UTF-8` (déterministe), créée ainsi en CI et sur le poste (`outillage.md`, « Collation »).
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
- Un compte qui ouvre un locataire où il n'a rien reçoit la page « Page introuvable » (S105), la même que pour un locataire qui n'existe pas : elle ne dit pas si le locataire existe.

### 2.6 Authentification

- Garde unique `web`, modèle `User`, sessions en base.
- Connexion par identifiant de 8 chiffres ou, pour un propriétaire, par son adresse e-mail (`comptes-et-equipe.md`, « Identifiant de connexion », « Connexion »).
- Mots de passe hachés par l'algorithme par défaut de Laravel.
- « Se souvenir de moi » pour le propriétaire seul.
- Postes reconnus, accès perdu, transmission de la propriété : L07 et L12.
- Double authentification : L07, marquée « À revoir après une étude : S79 ».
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
- Aucun test ne dépend du hasard ni de la date ou de l'heure réelles : horloge figée par `Carbon::setTestNow()` et `Calendrier` réglé, valeurs choisies, jamais `fake()` sans graine (`outillage.md`, « Tests sans hasard ni heure réelle »).
- Aucune attente d'un test ne dépasse une minute.
- Les fabriques (`database/factories`) créent les données des tests en passant par les actions quand une garde en base l'exige (une facture d'achat validée par son action pour qu'un produit existe).
- Chaque test d'isolation crée au moins deux sociétés, deux établissements dans la première, et vérifie la lecture, l'écriture et le message de refus, sans rien révéler de l'autre.

### 2.9 CI

Fichier `.github/workflows/tests.yml`, sur l'image `ubuntu-24.04` fixée (le `qpdf` d'Ubuntu 26.04 refuse des PDF que celui de 24.04 accepte). Une seule course par envoi (`push` sur `main` et `claude/**`, jamais `pull_request`), plus une course chaque nuit et le lancement à la main (`outillage.md`, « La CI tourne une seule fois par envoi »).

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

Les calculs de la maquette écrivent les cas de référence que les tests de PILIQI rejouent au centime près (`demonstration.md`, « Ses calculs écrivent les cas de référence »). La maquette ne produit pas encore ce fichier (`ETAT.md`, liste à faire).

- **Deux fichiers**, dans `tests/Fixtures/cas-de-reference/` :
  - `maquette.json`, copié tel quel depuis la sortie de construction de la maquette, jamais modifié à la main ;
  - `regles.json`, écrit par les lots, avec les exemples chiffrés des règles et du cahier.
- **Format**, le même pour les deux :

```json
{
  "origine": "maquette",
  "version": "piliqi-demo-2027-v9",
  "cas": [
    {
      "id": "vente-0001",
      "famille": "vente",
      "source": "écran 067",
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
- **Rejeu** : `tests/Unit/CasDeReference/<Famille>Test.php`, un test par famille, dont le fournisseur de données lit les deux fichiers par `Tests\Support\CasDeReference::famille('<famille>')`. Le test appelle le service de PILIQI et compare chaque montant attendu, au centime. Un test vérifie aussi que chaque famille écrite par un lot fait a au moins un cas dans l'un des deux fichiers.
- **Mise à jour** : chaque construction de la maquette qui change un calcul refait son fichier ; le lot suivant qui touche ce calcul le recopie, dans un commit « Cas de référence de la maquette <version> ».
- **Écart** : un cas que PILIQI calcule autrement fait échouer la CI. Si le code de PILIQI est faux, le lot le corrige. Si la maquette ou une règle est en cause (calcul, arrondi, obligation légale), la question va à l'éditeur (protocole, point 4) ; le lot n'est pas fait tant qu'elle n'est pas tranchée.

### 2.12 Le poste de l'éditeur

- Windows avec XAMPP : aucun code ni aucune commande n'exige un programme Unix (`outillage.md`, « Poste de l'éditeur sous Windows »).
- Les commandes artisan, Pint et Larastan s'y lancent ; jamais les tests.
- Quand un geste demande une action sur le poste (`git pull`, une commande), Claude demande la sortie de `git log -1 --format=%h` avant de conclure que cela marche.

## 3. Les lots

### 3.1 L'ordre

93 lots : 88 lots de construction (L01 à L88) et 5 campagnes de tests (CT1 à CT5), dans cet ordre :

L01 → L02 → L03 → L04 → L05 → L06 → L07 → L08 → L09 → L10 → L11 → L12 → L13 → L14 → L15 → L16 → L17 → L18 → L19 → L20 → L21 → L22 → L23 → L24 → L25 → L26 → L27 → L28 → L29 → L30 → L31 → L32 → L33 → CT1 → L34 → L35 → L36 → L37 → L38 → L39 → L40 → L41 → CT2 → L42 → L43 → L44 → L45 → L46 → L47 → L48 → L49 → L50 → L51 → L52 → L53 → L54 → L55 → L56 → L57 → L58 → L59 → L60 → L61 → L62 → L63 → L64 → L65 → L66 → L67 → L68 → L69 → L70 → L71 → L72 → L73 → L74 → L75 → L76 → L77 → L78 → L79 → L80 → CT3 → L81 → L82 → L83 → L84 → CT4 → L85 → L86 → L87 → CT5 → L88

| Phase | Lots |
| --- | --- |
| Socle et fondations | L01 à L12 |
| Catalogue, achats et stock | L13 à L19 |
| Ventes, caisse sécurisée et activités des établissements | L20 à L33, CT1 |
| Espace de la société, comptabilité et facture électronique | L34 à L41, CT2 |
| Occasion (étape 14) et guichet unique OSS | L42 à L45 |
| Cabinets et lien avec le client | L46 à L52 |
| Production comptable du cabinet (M01 à M18) | L53 à L70 |
| Autres missions du cabinet (M19 à M25) | L71 à L77 |
| Étapes 7 à 13 de la feuille de route | L78 à L84, CT3, CT4 |
| Mise en production | L85 à L88, CT5 |

### 3.2 Les parties de `cahier/2` que les lots attendent

`cahier/2`, réécrit le 8 décembre 2026 et complété le 9 décembre 2026 des 31 tables des étapes 7 à 13, des 10 tables de la comptabilité de la société (étape 5), de `ca3_societe` (les CA3 notées et les CA3 du cabinet lié copiées à l'accusé, troisième contrôle du plan comptable) et de `suspensions_societe` (les suspensions de la société et leur levée, après la réponse à QE25), tient toutes les tables connues du nouveau PILIQI : 255 lignes dans son index (44 tables qui existent, 46 à changer, 148 nouvelles, 17 supprimées), en dix-huit parties, chacune avec ses colonnes, ses clés, ses contraintes, ses gardes et son isolation. Selon `cahier/3` (« De A à Z », étape 1), l'éditeur valide chaque table avant toute ligne de code : la validation de la partie est l'« Entrée » de chaque lot qui la code. Une table se cite sous son nom de l'index de `cahier/2`, et son colonnage ne se recopie pas ici.

| Partie de `cahier/2` | Tables | Lots |
| --- | --- | --- |
| 1 · Socle : sociétés, établissements, comptes | 25 | L03 (`societes`, `etablissements`), L04 (`users`, `identifiants`, `affectations`, `autorisations_affectations`, `autorisations_societe`, les deux référentiels), L07 (`doubles_authentifications`, `codes_de_secours`), L09 (`demandes_inscription`), L10 (`regimes_tva_societe`), L11 (`sirets_etablissements`, `periodes_activite`), L12 (`transmissions_propriete`), L21 (`sequences_documents`), L81 (`jetons_api`, `autorisations_jetons_api`), L83 (`periodes_abonnement`, `series_factures_editeur`, `factures_editeur`, `lignes_facture_editeur`, `paiements_factures_editeur`, `suspensions_societe`) |
| 2 · Vérification de la société et journal d'audit | 17 | L05 (`journal_audit`, `tetes_journal_audit`, `traces_audit`), L09 (`verifications_societe`, `codes_confirmation`, `pieces_verification`, `ecarts_sirene`), L26 (`changements_fin_exercice`), L09 et chaque lot qui ajoute une interface (`echanges_interfaces`), L81 (`adresses_webhooks`, `envois_webhooks`), L82 (`connexions_integrations`), L84 (`operateurs_editeur`, `journal_editeur`, `ouvertures_editeur`, `recuperations_propriete`, `journaux_systeme`) |
| 3 · Cabinet, dossiers et lien avec le client | 11 | L46 (`cabinets`), L47 (`equipes_dossier`), L48 (`dossiers_cabinet`, `invitations_cabinet`, `liens_cabinet`), L49 (`autorisations_cabinet`, `referentiel_autorisations_cabinet`, `partages_dossier`, `referentiel_partages_dossier`, `etablissements_cabinet`), L50 (`comptes_expert_comptable`) |
| 4 · Ventes et achats vus par le cabinet | 2 | L49 (`suivis_pieces_cabinet`, `questions_pieces`) |
| 5 · Clients, produits, services, fournisseurs | 11 | L13 (`clients`, `consultations_vies`), L14 (`fournisseurs`), L15 (`services`), L17 (`produits`), L79 (`pieces_jointes`, `pieces_jointes_fournisseurs`, `contacts_clients`, `contacts_fournisseurs`, `rib_fournisseurs`), L80 (`demandes_donnees_personnelles`) |
| 6 · Caisse et ventes | 34 | L07 (`postes_reconnus`), L08 (`actions_traitees`), L20 (`tetes_registre_fiscal`, `enregistrements_fiscaux`, `traces_evenements`), L21 (`factures`, `lignes_facture`, `preuves_operation`, `bordereaux_detaxe`, `visas_detaxe`, `clotures_caisse`), L22 (`recus_paiement`, `paiements`, `paiement_allocations`, `lignes_recu_paiement`), L23 (`avoirs`, `lignes_avoir`, `avoir_allocations`), L24 (`clotures_caisse_personnelles` et ses tables de factures et de paiements, `paniers_caisse`), L25 (`devis`, `lignes_devis`, `liens_des_devis`, `reponses_des_devis`), L26 (`clotures_periodes`, `archives_fiscales`, `attestations_editeur` sans `operateur_editeur_id`, que L84 ajoute avec sa clé), L27 (`envois_documents`), L42 (`clotures_caisse_personnelles_rachats`), L82 (`comptes_paiement_en_ligne`, `liens_paiement`, `paiements_en_ligne`) |
| 7 · Achats et stock | 15 | L17 (`factures_achat`, `lignes_achat`, `taux_factures_achat`, `pieces_fournisseur`, `mouvements_stock`), L18 (`avoirs_fournisseur`, `lignes_avoir_fournisseur`, `taux_avoirs_fournisseur`), L19 (`inventaires_ouverture`, `lignes_inventaire_ouverture`), L78 (`fiches_stock`, `lignes_fiche_stock`, `categories_produits`, `unites_produits`, `imports_catalogue`) |
| 8 · Livre de police | 8, et `controles_livre_cabinet` supprimée avant d'exister | L42, L43 |
| 9 · Facture électronique | 4 | L38 (`connexions_pdp`, `adresses_reception_pdp`), L39 à L41 (`transmissions_pdp`, `evenements_transmission_pdp`) |
| 10 · Charges et TVA | 7 | L34 (`types_de_charge_de_la_societe`, `charges`, `lignes_de_charge`, `pieces_de_charge`), L35 (`credits_de_tva`, `remboursements_credit_tva`, `ca3_societe`) |
| 11 · Banque et comptabilité de la société | 13 | L57 (`connexions_bancaires`, `comptes_bancaires_societe`, `operations_bancaires`, `affectations_operations_bancaires`) ; L53 (`exercices_comptables`) ; L55 (`ecritures_societe`, `lignes_ecriture_societe`) ; L58 (`lettrages_societe`, `lignes_lettrage_societe`) ; L61 (`immobilisations_societe`) ; L62 (`travaux_inventaire_societe`) ; L65 (`fec_societe`) ; L66 (`etats_annuels_societe`) |
| 12 · Tableau de bord, téléchargements, notifications | 4 | L08 (`notifications`), L28 (`telechargements_documents`), L29 (`preferences_tableau_de_bord`), L34 (`actions_traitees_de_la_societe`) |
| 13 · Production comptable du cabinet (M01 à M17) | 45 | L53 à L69 |
| 14 · Échanges entre le cabinet et le client lié (M18) | 6 | L52 (`questions_dossier`, `demandes_documents`, `fils_messages`, `messages`), L56 (`pieces_deposees`), L67 (`documents_remis`) |
| 15 · Autres missions du cabinet (M19 à M25) | 20 | L71 à L76 |
| 16 · Référentiels du site | 9 | L16 (`taux_tva_territoires`), L06 (`versions_des_regles`), L54 (`pcg_comptes`), L60 et L66 (`formulaires_fiscaux`, `cases_formulaires`, `correspondances_liasse`), L71 (`parametres_paie`, `conventions_collectives`), L83 (`plans_abonnement`) |
| 17 · Tables techniques | 7 | L01 (`sessions`, `cache`, `cache_locks`, `jobs`, `job_batches`, `failed_jobs`), L07 (`password_reset_tokens`) ; elles existent toutes et se gardent |
| 18 · Tables supprimées | 16 | L01 retire leurs migrations existantes, avec l'ancien site de démonstration (`cahier/8`, `database.md`) |

Ce que `cahier/2` ne décrit pas encore, en « Entrée » du lot qui en a besoin :

- les e-mails envoyés et leurs limites, les fichiers reçus : L08 ;
- le registre des objets, le dépôt-vente, la globalisation et son option : L44.

Tranché le 9 décembre 2026 : les écritures générées, le plan de comptes et l'export comptable de la société se calculent depuis les documents, sans table (décision D20 de la maquette, module 11, seconde partie ; export au format du FEC, CS1) : L37 ; la comptabilité générale de la société (décision de l'éditeur du 9 décembre 2026, « Toute la comptabilité ») a ses 10 tables dans la partie 11 : L53, L55, L57, L58, L61, L62, L65 et L66 ; le stock avancé, les pièces jointes, les contacts, les coordonnées bancaires des fournisseurs, les demandes RGPD, l'API et ses webhooks, les intégrations, les abonnements, les comptes et les opérations de l'éditeur ont leurs 31 tables dans `cahier/2` (parties 1, 2, 5, 6, 7 et 16), conçues par les modules 19 à 25 de la maquette : L78 à L84.

Ce que TA, partie 7.3, ajoute ou change dans `cahier/2`, en « Entrée » du lot qui le code : `societes` (deux types) et `etablissements` (six activités, `proprietaire_vend`, `code_activite`, `nomenclature`) : L03, L09, L11, L12 ; la table versionnée des codes d'activité : L09 ; `motifs_exoneration_societe` et `referentiel_motifs_exoneration` : L10 ; `prorata_deduction` : L35 ; `produits` (`suivi_stock`) : L17 ; `produits` (`taux_a_emporter`) et `mode_consommation` des lignes : L30 ; `type_ligne` et `motif_exoneration` des lignes, et le total de l'année des ventes à distance : L21 ; `tarifs_taxe_sejour`, `taxes_sejour`, `etats_taxe_sejour` : L31 ; `chantiers`, `retenues_garantie` et les colonnes de chantier de `factures` : L32 ; `depots_garantie` : L33 ; `honoraires_a_facturer` : L69.

Les quatre « Écarts sans décision » de `cahier/2`, en « Entrée » des lots qu'ils touchent ; TA tranche le premier, les trois autres attendent l'éditeur :

1. factures d'honoraires du cabinet : TA, partie 5, lui donne un établissement où il les facture ; `cahier/2` retire la garde `etablissements_jamais_dans_un_cabinet` et ajoute `honoraires_a_facturer` : L46, L69 ;
2. ce que la société garde à la fin du lien (paie, registres légaux, bénéficiaires effectifs) : L70, L71, L72 ;
3. prix unitaires HT en millionièmes d'euro (le PU HT enregistré à six décimales de `prix-et-tva.md`) : L16, L17, L18, L21 à L25 ;
4. suppression en cascade des lignes d'un brouillon, contre RG-BD-07 : L17, L18, L19, L21 à L25, L55.

### 3.3 Socle et fondations

#### L01 · Reprise du code existant et outillage

- **But** : préparer le code existant pour tous les lots suivants : retirer l'ancien site de démonstration et le semis, renommer « magasin » en « établissement » dans tout le dépôt, mettre l'outillage de la partie 2 à jour, sans qu'aucun comportement ne change ni qu'aucun test ne s'affaiblisse.
- **Dépend de** : la phrase de l'éditeur « commence à créer le code ».
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-autres.md`, `app-domain-cabinets.md`, `app-domain-caisse-charges-tableau.md`, `app-domain-demonstration.md`, `app-domain-facturation.md`, `app-domain-tenancy.md`, `app-filament.md`, `app-http-console-et-autres.md`, `config-et-outillage.md`, `database.md`, `resources-public-lang.md`, `tests-browser.md`, `tests-feature-1.md`, `tests-feature-2.md`, `tests-unit-et-appuis.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 64 fichiers : `.editorconfig`, `.gitattributes`, `dependabot.yml`, `audit-quotidien.yml`, `AGENTS.md` et 59 autres ;
  - adapte 731 fichiers : outillage et configuration (17 : `.env.example`, `tests.yml`, `README.md`, `HotesDeConfiance.php` et 13 autres) ; retrait de l'ancien site de démonstration (64 : `.env.example`, `tests.yml`, `.gitignore`, `README.md` et 60 autres) ; renvois aux fichiers retirés ou remplacés (59 : `.env.example`, `README.md`, `DiagnostiquerCaisseSecurisee.php`, `SurveillerLaFileDAttente.php` et 55 autres) ; renommages (681 : `.env.example`, `ClotureAutomatiqueCaisse.php`, `AnnulerLaCession.php`, `CloreLInscription.php` et 677 autres) ; retrait du semis (9 : `.env.example`, `tests.yml`, `README.md`, `phpunit.xml`, `bootstrap/app.php`, `composer.json`, `config/piliqi.php`, `FournisseursExternesServiceProvider.php`, `FauxRepertoireSirene.php`) ;
  - retire 177 fichiers : l'ancien site de démonstration, remplacé par la maquette (153, `demonstration.md` : `.env.demonstration.example`, `ConstruireLesModelesDeLaDemonstration.php`, `EpinglerLaCleDuJournalDAudit.php`, `GenererCleDesMessagesDeLaDemonstration.php` et 149 autres) et le semis, supprimé (24, protocole, point 6 : `DatabaseSeeder.php`, `SemisComplet.php`, `SemisEnCours.php`, `MotsDePasseDuSemis.php` et 20 autres) ;
  - tests : 548 fichiers de tests existants (34 gardés avec toutes leurs assertions, 458 adaptés comme le dit leur ligne, jamais affaiblis, 56 retirés avec ce qu'ils testent, dont les 4 fichiers de tests du semis), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** : aucun écran nouveau. Les écrans existants changent seulement de mot (« établissement ») et perdent leurs renvois à l'ancien site de démonstration (bandeau, carte « Ma démonstration », pied de page qui dit le site servi).
- **Tables** : les tables techniques du cadre (sessions, cache, files d'attente, jobs échoués, lots de jobs) et la migration du socle qui règle le fuseau par défaut de la base à UTC existent et se gardent. Les migrations des tables de l'ancien site de démonstration (`cahier/2`, partie 18) se retirent. Chaque autre migration renomme « magasin » en « établissement » (tables `etablissements`, `sirets_etablissements`, `referentiel_autorisations_etablissement`, `etablissements_cabinet` ; colonnes `etablissement_id`), sans rien d'autre : les colonnes nouvelles viennent avec leur lot.
- **Ce que le lot écrit**, en quatre commits :
  - « Retrait de l'ancien site de démonstration » : chaque fichier que `cahier/8` retire en L01, et chaque renvoi d'un fichier gardé vers eux (« perd ses renvois aux fichiers retirés ») ; `SiteDePiliqiServiceProvider` devient `ConfigurationDuServeurServiceProvider` et ne garde que les refus du site réel qui valent en production ; `HotesDeConfiance` passe dans `app/Http/` ; la tâche « Bases modèles de la démonstration » de la CI et le groupe de tests `copies` se retirent ;
  - « Retrait du semis » (protocole, point 6 ; 1.3) : `database/seeders/` (`DatabaseSeeder.php` et les 22 fichiers de `database/seeders/Semis/`), `app/Console/SemisEnCours.php` et son `skip` de `bootstrap/app.php`, `tests/Feature/DatabaseSeederTest.php`, `tests/Feature/SemisCompletTest.php`, `tests/Feature/SemisAchatDUnMoisAVenirTest.php`, `tests/Browser/Parcours/DonneesSemeesTest.php`, le test `test_aucune_tache_planifiee_ne_part_pendant_le_semis` de `PlanificateurTest`, la tâche « Semis complet » de `tests.yml`, le groupe `semis` de `phpunit.xml` (liste des groupes et phrase), l'autochargement `Database\Seeders\` de `composer.json`, `semis_mot_de_passe` de `config/piliqi.php` et `PILIQI_SEMIS_MOT_DE_PASSE` de `.env.example`, `SIREN_DU_SEMIS` de `FauxRepertoireSirene`, les lignes de `tests/Unit/matrice-des-decisions.php` que seuls ces tests protégeaient, les renvois de `tests/Browser/inventaire-des-actions.php`, les parties du `README.md` sur le semis, et chaque renvoi d'un fichier gardé vers eux ; `tests/SemeSansTransaction.php` reste (`EcartDesPrixDAchatVolumeDeLaPageTest` s'en sert), sa phrase ne parle plus du semis ; les fabriques restent ; ce commit vient avant le renommage, pour ne pas renommer du code qui part ;
  - « Renommage magasin → établissement » : fichiers, classes, traits et scopes (`BelongsToEtablissement`, `EtablissementScope`), locataire du panneau `app` (`Etablissement`), tables, colonnes, clés, gardes, routes, textes, messages, tests et commentaires, comme `cahier/8` le dit ligne par ligne ; `TenantContext` devient `ContexteActif`, avec ses compagnons (`AvecLeContexteActif`, `ContexteActifAbsentException`, `LierLeContexteActifAuLocataire`) ;
  - « Outillage du socle » : les versions de 2.2 vérifiées dans `composer.lock` et `package-lock.json` ; `config/app.php` (fuseau UTC, langue `fr`, langue de repli `fr`) et `lang/fr` complet (validation, pagination, mots de passe) ; `.env.example` pour PostgreSQL 18 ; `config/database.php` qui impose la session en UTC ; `phpunit.xml` (groupes de 2.8) ; `phpstan.neon` identique à `seuils.json` ; `pint.json` (préréglage Laravel), qui manque ; `psalm.xml` et `tools/psalm` ; `tests/Qualite/` (2.10) ; `.github/workflows/tests.yml` (2.9, sans la tâche « Semis complet ») ; `Tests\Support\CasDeReference` (lecture des deux fichiers de 2.11, contrôle de leur format), qui manque ; `README.md` : installation du poste Windows (XAMPP, PHP 8.5, PostgreSQL 18 en UTF8 et `C.UTF-8`, `composer install`, `.env`, `php artisan key:generate`, `php artisan migrate:fresh`), et la liste des commandes permises sur le poste (Pint, Larastan, artisan), sans l'ancien site de démonstration.
- **Règles appliquées** : `outillage.md` en entier ; `demonstration.md`, « La démonstration de PILIQI est sa maquette » et « Ses calculs écrivent les cas de référence » ; `CLAUDE.md`, « Vocabulaire » ; protocole, points 2, 3, 5, 6 et 7.
- **Tests** :
  - chaque test existant que `cahier/8` garde ou adapte en L01 passe, renommé, avec toutes ses assertions (`cahier/7-tests-de-piliqi/tests-existants/`) ;
  - aucune route, aucune classe, aucune vue, aucune commande ni aucun réglage de l'ancien site de démonstration ne reste (test qui lit les routes, la configuration et le code) ;
  - aucun fichier du dépôt n'écrit plus l'ancien mot « magasin » (test qui lit le dépôt, sans exception) ;
  - aucun semis ne reste (test qui lit le dépôt, `tests-generaux.md`, `test_aucun_semis`) : `database/seeders/` est absent, `composer.json` n'autocharge plus `Database\Seeders\`, aucun groupe `semis` dans `phpunit.xml` ni dans les tests, aucune tâche « Semis complet » dans `tests.yml`, aucun `SemisEnCours`, `semis_mot_de_passe`, `db:seed` ni `migrate:fresh --seed` dans le code, les tests, les réglages et le `README.md` ; `database/factories/` reste ;
  - la configuration lue est en UTC, en `fr`, sur PostgreSQL ;
  - la base est en UTF8, collation `C.UTF-8`, et la session en UTC ; une migration qui poserait une heure par défaut en base est refusée par un test qui lit le catalogue ;
  - `CasDeReference` : un fichier valide se lit ; un montant non entier, un taux non textuel, une famille inconnue, un identifiant en double sont refusés avec un message clair (fichier d'essai dans `tests/Fixtures/cas-de-reference-essai/`) ;
  - `qualite.php` : un `@var` en ligne, un `@phpstan-ignore`, un `ignoreErrors`, un seuil qui baisse, un niveau de Larastan qui baisse, un chemin retiré sont chacun refusés ; un fichier conforme passe ;
  - `resume-des-tests.php` : un rapport avec un test sauté échoue ; un rapport sans saut passe.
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
  - `Territoire` (énumération) : les dix territoires que la règle accepte (`territoires-et-ventes-hors-de-france.md`, « Territoires » et ses sous-puces ; `societe-et-etablissements.md`, « Territoires ») : la métropole, la Corse, la Guadeloupe, la Martinique et La Réunion, territoires de la TVA ; la Guyane, Mayotte, Saint-Martin, Saint-Barthélemy et Saint-Pierre-et-Miquelon, hors des territoires de la TVA ; une méthode dit si un territoire est un territoire de la TVA ; `estPrisEnCharge()` reste, faux pour la Guyane, Mayotte et les trois collectivités, jusqu'à L11, qui le retire avec le refus de ces territoires (tant que L11 n'est pas fait, le refus du code existant tient et ses tests restent verts) ; chaque territoire avec son fuseau (`Europe/Paris` pour la métropole et la Corse, `America/Guadeloupe`, `America/Martinique`, `America/Cayenne`, `Indian/Reunion`, `Indian/Mayotte`, `America/Marigot`, `America/St_Barthelemy`, `America/Miquelon`) ; la lecture à la commune du répertoire Sirene donne chacun des dix (971 à 978 et la Corse) et rien pour une autre collectivité d'outre-mer ni pour un pays étranger ;
  - `Calendrier` : le jour (`AAAA-MM-JJ`) d'un instant, l'année, le minuit local d'un jour en instant UTC, le décalage de n jours à la même heure murale, l'affichage d'un instant avec le nom de l'heure d'un autre territoire (« 20:00 (heure de la Martinique) ») et la mention « (heure d'été) » ou « (heure d'hiver) » d'une heure répétée, à Paris (de 02:00 à 02:59 le dernier dimanche d'octobre) et à Saint-Pierre-et-Miquelon, seul territoire d'outre-mer à changer d'heure (de 01:00 à 01:59 le premier dimanche de novembre) ;
  - le calendrier de Paris pour la société, les courriers, les e-mails, le journal d'audit, l'éditeur et les tâches techniques ;
  - les casts `Instant` (horodatage UTC, jamais d'heure par défaut) et `JourCivil` (date sans fuseau) ;
  - le planificateur à l'heure de Paris, sans tâche quotidienne entre 2 h et 3 h ; les tâches des calendriers des établissements passent toutes les heures et ne traitent que ce que chaque calendrier rend dû.
- **Règles appliquées** : `outillage.md`, « Instants et jours », « Heure des territoires », « Heure répétée », « Planificateur », « Le contenu signé garde ses dates », « Tests sans hasard ni heure réelle » ; `territoires-et-ventes-hors-de-france.md`, « Territoires » et ses sous-puces ; `societe-et-etablissements.md`, « Territoires ».
- **Calculs** : minuit du 2027-03-28 à Paris = 2027-03-27T23:00:00Z ; minuit du 2027-10-31 à Paris = 2027-10-30T22:00:00Z ; minuit du 2027-06-15 en Martinique = 2027-06-15T04:00:00Z ; à La Réunion = 2027-06-14T20:00:00Z ; 2027-10-31T00:30:00Z et 2027-10-31T01:30:00Z s'affichent tous deux « 02:30 » à Paris, l'un « (heure d'été) », l'autre « (heure d'hiver) » ; minuit du 2027-06-15 à Cayenne = 2027-06-15T03:00:00Z, à Mayotte = 2027-06-14T21:00:00Z, à Saint-Martin et à Saint-Barthélemy = 2027-06-15T04:00:00Z, à Saint-Pierre-et-Miquelon = 2027-06-15T02:00:00Z (et 2027-12-15T03:00:00Z en hiver) ; à Saint-Pierre-et-Miquelon, 2027-11-07T03:30:00Z et 2027-11-07T04:30:00Z s'affichent tous deux « 01:30 », l'un « (heure d'été) », l'autre « (heure d'hiver) ».
- **Tests** :
  - chacun des dix territoires : jour d'un instant juste avant et juste après son minuit, dans les deux sens ;
  - les deux changements d'heure à Paris : jour de 23 heures et de 25 heures, décalage de n jours à la même heure murale ;
  - les deux changements d'heure de Saint-Pierre-et-Miquelon (le 2027-03-14, jour de 23 heures, du 2027-03-14T03:00:00Z au 2027-03-15T02:00:00Z ; le 2027-11-07, jour de 25 heures, du 2027-11-07T02:00:00Z au 2027-11-08T03:00:00Z) ; aucun autre territoire d'outre-mer ne change d'heure ;
  - la commune d'un établissement donne son territoire : les huit codes 971 à 978 et la Corse (2A, 2B), chacun son territoire, et rien pour une autre collectivité d'outre-mer ni pour un pays étranger ; chaque territoire dit s'il est un territoire de la TVA ;
  - le 31 décembre et le 1er janvier, quand le jour de Paris ou d'un territoire d'outre-mer n'est pas celui de l'UTC ;
  - le cast `Instant` refuse une valeur sans fuseau ; le cast `JourCivil` refuse une heure ;
  - le planificateur n'a aucune tâche quotidienne entre 2 h et 3 h, heure de Paris ;
  - aucune classe hors de `app/Domain/Calendrier` n'appelle `setTimezone`, `date_default_timezone_set` ni un nom de fuseau (test qui lit le code de `app/`).
- **Vérification de l'isolation** : aucune table nouvelle ; le fuseau d'un établissement se lit seulement depuis l'établissement actif (L03).
- **Fait** : CI verte.

#### L03 · Sociétés, établissements et isolation

- **But** : les deux premières tables, toute l'infrastructure de l'isolation et la vérification de nuit.
- **Dépend de** : L02.
- **Entrée** : `cahier/2`, partie 1, validée.
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-caisse-charges-tableau.md`, `app-domain-tenancy.md`, `app-http-console-et-autres.md`, `database.md`, `tests-browser.md`, `tests-feature-1.md`, `tests-feature-2.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 9 fichiers : `ProblemeDIsolation.php`, `RapportDIsolation.php`, `ResultatDUnControle.php`, `SchemaDeLaBase.php`, `VerificationDeLIsolation.php` et 4 autres ;
  - reçoit de L01, déjà renommés, 14 fichiers, qu'il garde ensuite tels quels : `VerifierLIsolation.php`, `DeclencheursDeProtection.php`, `AgitDansLaSociete.php`, `BelongsToMagasin.php`, `BelongsToSociete.php` et 9 autres ;
  - adapte 9 fichiers : règles nouvelles (5 : `ControlesDeLApplication.php`, `ControlesDeLaBase.php`, `ReglesDIsolation.php`, `Magasin.php` et 1 autre) ; tables changées comme `cahier/2` (2 : `0001_01_00_000000_create_societes_table.php`, `0001_01_01_000000_create_magasins_table.php`) ; montants en centimes (2 : `Magasin.php`, `Societe.php`) ; fabriques qui passent par les actions (2 : `MagasinFactory.php`, `SocieteFactory.php`) ;
  - tests : 14 fichiers de tests existants (14 gardés avec toutes leurs assertions), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** : aucun.
- **Tables** : `societes` (racine) et `etablissements` (portée société), `cahier/2`, partie 1. Le SIREN est unique tant que la société n'est ni close ni révoquée ; le SIRET est unique dans la société ; un SIRET réservé est unique dans tout le logiciel (liste fermée du protocole) ; un seul établissement principal par société ; chaque établissement porte son `Territoire`.
- **Modèles et infrastructure** : `Societe` (sans scope), `Etablissement` (`BelongsToSociete`) ; `BelongsToEtablissement`, `BelongsToSociete`, `EtablissementScope`, `SocieteScope` ; `ContexteActif` ; `ReglesDIsolation` ; `DeclencheursDeProtection` ; la commande `app:verifier-isolation`.
- **Ce que vérifie `app:verifier-isolation`**, par Laravel puis par SQL :
  - chaque table de la base est connue de `ReglesDIsolation`, avec une seule portée ;
  - chaque établissement est dans sa société ;
  - chaque référence entre lignes reste dans le même établissement ou la même société ;
  - chaque clé étrangère entre tables d'établissement est composée ;
  - chaque compte cité par une ligne appartient à la société de la ligne ;
  - aucune vente ni aucun encaissement n'est au nom du propriétaire hors d'un établissement où sa case « Je vends moi-même ici » était cochée, ni au nom d'un compte d'un cabinet ou d'un expert-comptable déclaré chez un client (contrôle actif dès L21 ; TA, parties 5 et 6.4) ;
  - chaque chaîne (journal d'audit, registre signé) est continue ;
  - chaque garde de `ReglesDIsolation::DECLENCHEURS` existe en base ;
  - chaque modèle d'une table d'établissement ou de société porte son scope ;
  - la vue de chaque compte ne lui montre que ses établissements et sa société.
- **Planification** : chaque nuit, en production et en développement ; au moindre problème, un e-mail à l'éditeur qui nomme le contrôle et la table, sans aucune donnée d'une société.
- **Règles appliquées** : protocole, point 2 ; `isolation-et-lectures.md`, « Chaque société est strictement isolée », « Les données propres à une société » ; `societe-et-etablissements.md`, « Une société et un établissement ne se suppriment jamais » ; `cahier/2`, RG-BD-01 à RG-BD-08, RG-BD-06 recopiant mot pour mot les quatre unicités du protocole, sans le SIREN d'un dossier de cabinet, unique dans le cabinet seulement (S122).
- **Tests** :
  - le scope cache les lignes d'un autre établissement et d'une autre société, en lecture, en mise à jour et en suppression ;
  - `etablissement_id` et `societe_id` hors de `$fillable` : une affectation de masse est sans effet ;
  - un établissement ne peut pas viser une autre société (clé composée refusée en base) ;
  - une société et un établissement ne se suppriment pas (garde en base) ;
  - `app:verifier-isolation` : une base saine passe ; chaque défaut planté (table inconnue, référence croisée, clé simple, garde absente, scope absent) est trouvé et nommé ; l'e-mail à l'éditeur part et ne contient aucune donnée d'une société ;
  - SIRET : le même SIRET dans deux sociétés est permis, deux fois dans la même société est refusé ;
  - concurrence : deux créations du premier établissement principal en même temps n'en laissent qu'un.
- **Types d'activité (TA)** : `societes.type_activite` à deux valeurs, « entreprise » ou « cabinet », et `etablissements` avec ses six activités, `proprietaire_vend`, `code_activite` et `nomenclature`, avec leurs contraintes de TA, partie 7.3, une fois reportés dans `cahier/2`, partie 1.
- **Fait** : CI verte.

#### L04 · Comptes, rôles et autorisations

- **But** : les comptes, les affectations et les autorisations, avec leurs référentiels en base.
- **Dépend de** : L03.
- **Entrée** : `cahier/2`, partie 1, validée.
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-autres.md`, `app-domain-tenancy.md`, `app-http-console-et-autres.md`, `database.md`, `tests-feature-1.md`, `tests-feature-2.md`, `tests-unit-et-appuis.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 6 fichiers : `OperateurCourant.php`, `FigeLeNomDeSesAuteurs.php`, `SourceDeHasard.php`, `StatutCompte.php`, `CompteConnecte.php` et 1 autre ;
  - reçoit de L01, déjà renommés, 15 fichiers, qu'il garde ensuite tels quels : `AutorisationsSociete.php`, `LecteurDesDroits.php`, `CompteCree.php`, `Affectation.php`, `Identifiant.php` et 10 autres ;
  - adapte 12 fichiers : règles nouvelles (6 : `ControleDesDroits.php`, `PermissionRegistry.php`, `RoleMagasin.php`, `RoleSociete.php` et 2 autres) ; tables changées comme `cahier/2` (5 : `0001_01_01_000001_create_users_table.php`, `2026_10_02_095000_create_referentiel_autorisations_magasin_table.php`, `2026_10_02_095001_create_referentiel_autorisations_societe_table.php`, `2026_10_02_100005_create_affectations_table.php` et 1 autre) ; fabriques qui passent par les actions (1 : `UserFactory.php`) ;
  - tests : 33 fichiers de tests existants (33 gardés avec toutes leurs assertions), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** : aucun ; les écrans des comptes viennent en L12.
- **Tables** : `users`, `affectations`, `autorisations_affectations`, `autorisations_societe`, `referentiel_autorisations_etablissement`, `referentiel_autorisations_societe` (`cahier/2`, partie 1).
- **Modèles, policies, autorisations** :
  - `User` (portée société), `Affectation`, `AutorisationAffectation`, `AutorisationSociete` ;
  - rôles : propriétaire, administrateur (tous les établissements ou une sélection), responsable, vendeur, observateur ; l'expert-comptable déclaré arrive en L50, les comptes des cabinets en L46 ;
  - `PermissionRegistry` : une constante par autorisation, jamais une chaîne écrite ailleurs ; chaque ligne des deux référentiels insérée par leur migration de création ;
  - les droits viennent des cases cochées, jamais du rôle seul (S133) ; les trois cases réservées au propriétaire (télécharger les documents par période, voir les graphiques, et la troisième de `COMPTES.md`) ne viennent que de lui, compte par compte ;
  - `FigeLeNomDeSesAuteurs` : chaque ligne qui cite un compte garde son nom tel qu'il était au moment du geste ;
  - identifiant de connexion de 8 chiffres, tiré au hasard, unique dans tout le logiciel (liste fermée du protocole).
- **Règles appliquées** : `comptes-et-equipe.md`, « Comptes et équipe », « Identifiant de connexion », « Propriétaire », « Administrateurs », « Responsables », « Vendeurs et observateurs », « « Tableau de bord : voir les graphiques » », « « Charges : ajouter » », « Compte de membre », « L'historique garde le nom » ; `tableau-de-bord.md`, « Vendeurs ».
- **Tests** :
  - un compte n'appartient qu'à une société, pour toujours ; un membre n'a qu'un établissement ;
  - un seul propriétaire par société (garde en base) ;
  - chaque case se coche et se décoche par qui en a le droit, et se refuse aux autres ;
  - un administrateur d'une sélection n'atteint que ses établissements ;
  - le référentiel refuse une autorisation inconnue (clé étrangère) ;
  - identifiant : 8 chiffres, unique ; deux tirages qui tombent sur le même identifiant en même temps n'en gardent qu'un (groupe `concurrence`) ;
  - isolation : un compte de la société A ne lit, ne coche ni ne voit aucun compte de la société B, ni d'un autre établissement de A sans droit.
- **Vérification de l'isolation** : contrôles des comptes cités et des affectations.
- **Fait** : CI verte.

#### L05 · Journal d'audit

- **But** : le journal d'audit chaîné, en ajout seul, dès les fondations ; chaque lot suivant y inscrit ses actions importantes.
- **Dépend de** : L04.
- **Entrée** : `cahier/2`, partie 2 (`journal_audit`, `tetes_journal_audit`, `traces_audit`), validée.
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-tenancy.md`, `app-filament.md`, `app-http-console-et-autres.md`, `config-et-outillage.md`, `database.md`, `tests-feature-2.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 4 fichiers : `VerifierJournalAudit.php`, `JournalAuditNonConfigureException.php`, `TraceAudit.php`, `EntreeAuditPolicy.php` ;
  - reçoit de L01, déjà renommés, 10 fichiers, qu'il garde ensuite tels quels : `PurgerJournalAudit.php`, `PurgerTraces.php`, `CategorieAudit.php`, `EntreeAudit.php`, `TeteJournalAudit.php` et 5 autres ;
  - adapte 7 fichiers : règles nouvelles (1 : `ActionAuditee.php`) ; écrans refaits comme la maquette (4 : `AfficheLeJournalDAudit.php`, `JournalAuditResource.php`, `ListEntreesAudit.php`, `VoirEntreeAudit.php`) ; tables changées comme `cahier/2` (2 : `2026_10_02_100008_create_journal_audit_table.php`, `2026_10_02_100010_create_traces_audit_table.php`) ;
  - tests : 2 fichiers de tests existants (2 gardés avec toutes leurs assertions), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** : 102 « Journal d'audit » (`{"v":"soc","t":"audit"}`), vu par `jmorel`, `srenaud`, `drak`, `nlebrun`, `shaddad`, `jmasson`, `cferrand` (propriétaires) ; il reste au propriétaire (S137).
- **Tables** : `journal_audit` (portée société, établissement facultatif), séquence unique par établissement, ou par société quand l'établissement est vide ; la table des traces (adresse IP, navigateur), à part, effacées après un an.
- **Modèles, policies, autorisations** : `EntreeDAudit` (`BelongsToSociete`), `TraceDAudit` ; l'action `InscrireAuJournal`, appelée dans la transaction de chaque geste ; policy : le propriétaire seul.
- **Règles appliquées** : `emails-audit-fichiers.md`, « Journal d'audit », « Il est en ajout seul, chaîné », « Chaque catégorie se conserve », « L'adresse IP et le navigateur » ; `outillage.md`, « Heure répétée ».
- **Calculs** : chaque entrée porte l'empreinte SHA-256 de la précédente de sa chaîne et de son propre contenu ; la première entrée d'une chaîne porte une empreinte de départ fixe.
- **Tests** :
  - ajout seul : mise à jour et suppression refusées par la base ;
  - chaîne continue par établissement et par société ; une entrée modifiée en base est trouvée par la vérification ;
  - deux inscriptions en même temps dans la même chaîne gardent une séquence sans trou ni doublon (groupe `concurrence`) ;
  - les traces s'effacent au bout d'un an jour pour jour, l'entrée reste ;
  - écran 102 : le propriétaire voit son journal ; un administrateur, un responsable, un vendeur reçoivent la page « Cette page n'est pas ouverte à votre compte. » ; filtres et période (gestes qui changent ce que la page contient : appel au serveur, qui retient le choix du compte, protocole, point 8, et que le compte rendu du lot nomme) ; déplier une entrée (zéro requête) ; heure répétée affichée avec sa mention ;
  - isolation : aucune entrée d'une autre société ne se lit, même par une adresse forgée.
- **Vérification de l'isolation** : chaînes du journal.
- **Marques** : « À revoir après une étude : anciennes maquettes n° 32 (heures en UTC, heure d'été et d'hiver) ».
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
- **Écrans** : la coquille de chaque écran : barre du haut (« Bonjour », rôle, cloche, bascule clair et sombre), menu de chaque panneau selon les droits, fil d'Ariane, cartes sur téléphone, pied de page ; la page d'un écran non ouvert, « Cette page n'est pas ouverte à votre compte. », et la page « Page introuvable » (S105) ; les bulles d'information (S104) ; la palette Ctrl K (S108) ; la version des règles affichée (S106).
- **Ce que le lot écrit** :
  - les panneaux `app`, `societe`, `cabinet` de 2.5, le choix du locataire par `uuid`, le refus d'un locataire étranger ;
  - les feuilles de style à la main (S56) : gris Gray de la maquette (S55), contrôle du contraste AA par `App\Filament\CouleursLisibles`, police Inter servie par PILIQI, jamais par un autre site (S157) ;
  - les jetons de couleur de `REPRODUIRE.md`, en clair et en sombre ;
  - la carte d'erreur métier : une alerte claire, en français, qui dit pourquoi le geste est refusé, jamais une erreur technique ;
  - aucun nombre dans un menu (S158) ;
  - Ctrl K : la palette liste les écrans permis au compte, sans appel au serveur, sans chercher de fiches ;
  - une seule fonction de fenêtre pour toute fenêtre de PILIQI (le composant commun, jamais une fenêtre qui gère son clavier à elle) : à l'ouverture, le focus va au premier champ, sinon au premier bouton ; Tab et Maj+Tab tournent dans la fenêtre sans en sortir (un groupe de boutons radio n'est qu'un arrêt) ; Échap la ferme comme son bouton « Annuler » ou « Fermer », sauf pendant l'envoi d'un geste ; à la fermeture, le focus revient au bouton qui l'a ouverte, ou au titre de la page quand ce bouton n'existe plus ; ouvrir et fermer ne demandent rien au serveur (maquette : `app-ui.js`, « les fenêtres au clavier ») ;
  - une fiche affichée se relit par son uuid avant d'ouvrir une fenêtre ou d'envoyer un geste : absente de la portée, la page du catalogue « Page introuvable » ou le refus du catalogue du geste, jamais l'erreur technique (`cahier/6`, « Fiche relue avant d'agir »).
- **Règles appliquées** : `ecrans.md` en entier, dont « Écrans : une erreur métier », « Aucune page ne charge rien d'un autre site », « Aucun formulaire ne part vers un autre site », « Aucun écran n'utilise une classe de style absente », « Chaque écran, chaque fenêtre, chaque menu déroulant ouvert », « Le menu de l'espace de la société ne montre à un administrateur » ; `isolation-et-lectures.md`, « Espace d'administration ».
- **Tests** :
  - chaque panneau refuse un locataire d'une autre société et un locataire inexistant, avec la même page « Page introuvable » ;
  - un écran de l'espace courant que le compte n'a pas montre « Cette page n'est pas ouverte à votre compte. » ; aucune page ne s'intitule « Accès refusé » ;
  - le menu de chaque rôle ne montre que ses entrées ;
  - aucune page ne demande une ressource d'un autre site (le test en navigateur liste les requêtes) ;
  - contraste AA de chaque couleur, en clair et en sombre ;
  - navigateur : ouvrir et fermer le menu, basculer clair et sombre, ouvrir Ctrl K, filtrer ses écrans, ouvrir une bulle : zéro requête pour chacun ; choisir un écran dans Ctrl K ouvre sa page ;
  - navigateur, les fenêtres (le test de la maquette est `tests/fenetres-clavier.js`) : pour « Rôle et autorisations », « Créer un administrateur », une fenêtre de mot de passe et la fenêtre d'un composant commun, le focus à l'ouverture, Tab et Maj+Tab qui tournent sans sortir (du dernier arrêt au premier et inversement), Échap qui ferme, Échap sans effet pendant l'envoi d'un geste puis qui ferme, le focus rendu au bouton ou au titre, zéro requête pour ouvrir et fermer ;
  - navigateur, chaque geste d'affichage de chaque écran du module 1, pour chaque compte : zéro requête (`tests/affichage-zero-appel.js` : 752 gestes d'affichage essayés, un par gestionnaire distinct et par écran, les contrôles rangés dans un menu « ⋯ » d'abord ouverts) ;
  - navigateur, deux onglets (`tests/deux-onglets.js`) : deux comptes dans deux onglets ne se mélangent pas, un geste de l'un est lu par l'autre sans rien faire, une carte périmée donne un refus du catalogue, un jeton rejoué depuis l'autre onglet rend le résultat enregistré (même contenu, même compte) ou est refusé ;
  - mise en page à la largeur d'un téléphone : les listes deviennent des cartes (S102) ; l'application PILIQI est le site ouvert sur un téléphone, et une photo se prend par le champ de fichier du navigateur (S160).
- **Marques** :
  - « À revoir après une étude : S102, S104, S105, S106, S107, S108 » (règles des écrans à réécrire).
  - « À revoir après une étude : anciennes maquettes n° 16 (noms longs coupés par « … » et leur bulle) ».
- **Fait** : CI verte.

#### L07 · Connexion, profil et postes reconnus

- **But** : entrer dans PILIQI, en sortir, gérer son profil, ses postes et son accès.
- **Dépend de** : L06.
- **Entrée** : `cahier/2`, parties 1 (`doubles_authentifications`, `codes_de_secours`), 6 (`postes_reconnus`) et 17 (`password_reset_tokens`), validées.
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-tenancy.md`, `app-filament.md`, `app-http-console-et-autres.md`, `config-et-outillage.md`, `database.md`, `resources-public-lang.md`, `tests-browser.md`, `tests-feature-2.md`, `tests-unit-et-appuis.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 16 fichiers : `ChangerSonMotDePasseAction.php`, `ChoisirSonMotDePasseParLeLienAction.php`, `ConfirmerNouvelleAdresseAction.php`, `DemanderUneNouvelleAdresseAction.php`, `AdresseChangeeMail.php` et 11 autres ;
  - reçoit de L01, déjà renommés, 11 fichiers, qu'il garde ensuite tels quels : `PosteReconnu.php`, `FournisseurDesComptes.php`, `JetonsDuLien.php`, `LimitationDesConnexions.php`, `PostesReconnus.php` et 6 autres ;
  - adapte 9 fichiers : règles nouvelles (2 : `choisir-son-mot-de-passe.blade.php`, `page-du-lien.blade.php`) ; écrans refaits comme la maquette (7 : `ChoisirSonMotDePasse.php`, `Connexion.php`, `DemandeDeLien.php`, `ModifierProfil.php` et 3 autres) ;
  - tests : 11 fichiers de tests existants (11 gardés avec toutes leurs assertions), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tables nouvelles `doubles_authentifications`, `codes_de_secours`, les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** :
  - 024 et 062 « Postes reconnus » (`{"v":"m","g":"MTR","t":"postes"}`, `{"v":"m","g":"LYO","t":"postes"}`), vus par `hperrin` et `mjoseph` ;
  - connexion, profil, mot de passe oublié, premier mot de passe, double authentification.
- **Règles appliquées** : `comptes-et-equipe.md`, « Identifiant de connexion », « Connexion », « Profil », « Mot de passe choisi par la personne », « Premier mot de passe », « Accès perdu », « Suspension et retrait ».
- **Calculs** : limite de débit des essais de connexion par identifiant et par adresse.
- **Tests** :
  - connexion par identifiant ; par adresse e-mail pour le propriétaire seul ; refus d'un compte suspendu ou retiré, avec un message qui ne dit pas si le compte existe ;
  - premier mot de passe égal à l'identifiant, changement exigé à la première connexion ;
  - mot de passe : longueur minimale et refus des mots trop simples, aux deux bornes ;
  - « Se souvenir de moi » proposé au propriétaire seul ;
  - postes reconnus : ajout, retrait, refus d'un poste d'un autre établissement ;
  - isolation : un compte ne voit que ses postes ;
  - navigateur : chaque geste de 024 et 062 ; connexion, déconnexion, profil.
- **Types d'activité (TA)** : « Se souvenir de moi » ne se propose jamais sur un poste reconnu d'un établissement : le propriétaire qui vend s'y connecte à chaque fois (TA, partie 6.4). Entrée : la règle reportée dans `comptes-et-equipe.md`. Tests : sur un poste reconnu d'un établissement, la case n'apparaît pas ; sur un autre poste, elle apparaît.
- **Marques** :
  - « Attend l'écran de la maquette : connexion, profil, mot de passe oublié, premier mot de passe (S139) ; double authentification (S79) ».
  - « À revoir après une étude : S79 (double authentification par application, obligatoire pour les comptes d'un cabinet) ». Aujourd'hui, la feuille de route la place à l'étape 15 pour les propriétaires et les administrateurs : le lot l'écrit ici, pour ces comptes.
- **Fait** : CI verte.

#### L08 · E-mails, notifications, fichiers reçus et jetons

- **But** : les quatre services communs que tous les lots suivants appellent.
- **Dépend de** : L05, L06.
- **Entrée** : `cahier/2`, parties 6 (`actions_traitees`, les jetons des demandes) et 12 (`notifications`), validées ; les e-mails envoyés et les fichiers reçus, que `cahier/2` ne décrit pas encore.
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-autres.md`, `app-domain-tenancy.md`, `app-filament.md`, `app-http-console-et-autres.md`, `config-et-outillage.md`, `database.md`, `resources-public-lang.md`, `tests-browser.md`, `tests-feature-1.md`, `tests-feature-2.md`, `tests-unit-et-appuis.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 35 fichiers : `EssayerUnCourriel.php`, `CelluleDeTableur.php`, `EnTetesDesFichiers.php`, `ContenuActif.php`, `FichierRefuseException.php` et 30 autres ;
  - reçoit de L01, déjà renommés, 16 fichiers, qu'il garde ensuite tels quels : `PurgerActionsTraitees.php`, `AnalyseurDePdf.php`, `ControleDesFichiers.php`, `RaisonDuRefus.php`, `ActionTraitee.php` et 11 autres ;
  - adapte 10 fichiers : règles nouvelles (9 : `SurveillerLaFileDAttente.php`, `PasUnDomaineReserve.php`, `AntivirusFactice.php`, `CourrielsServiceProvider.php` et 5 autres) ; écrans refaits comme la maquette (1 : `CartesDesNotifications.php`) ;
  - tests : 24 fichiers de tests existants (23 gardés avec toutes leurs assertions, 1 adapté comme le dit sa ligne, jamais affaibli), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** : la cloche de chaque panneau ; la carte qui montre toute seule une notification arrivée pendant qu'une page est ouverte (modèle A, 8 secondes, barre de temps, lien « Voir ») ; la confirmation brève d'un geste, sans barre ni lien.
- **Ce que le lot écrit** :
  - e-mails : files d'attente, limites (60 par heure et par membre, 200 par heure et par établissement), nouvel essai aussitôt, puis après 30 secondes et 2 minutes ; refus des domaines réservés en production ; un e-mail demandé ne part que si la personne a encore le droit au moment de l'envoi ;
  - notifications : la cloche marque lue la notification ouverte (S103) ;
  - jetons des demandes répétées : chaque geste de la liste de `paiements-et-avoirs.md`, « Demandes répétées », porte un jeton unique lié à l'empreinte du contenu de sa demande ; une demande répétée après une réponse perdue renvoie le résultat enregistré ; le même jeton avec un autre contenu est refusé ; les jetons s'effacent après 30 jours ; chaque lot qui écrit l'un de ces gestes l'utilise (validation d'achat dès L17) ;
  - fichiers reçus : type lu dans le contenu (PDF, JPEG, PNG), nom réécrit, PDF lu en entier par `qpdf` et refusé s'il contient du JavaScript, un lancement de programme ou une action automatique, photo décodée et réenregistrée sans ses métadonnées, antivirus derrière l'interface `Antivirus` (ClamAV en production, fausse implémentation en test), téléchargement toujours en pièce jointe, chaque refus au journal d'audit ; l'original gardé octet pour octet à côté de la copie nettoyée (S26).
- **Règles appliquées** : `emails-audit-fichiers.md`, « E-mails », « Un envoi d'e-mail raté », « Fichiers reçus » et ses sous-puces ; `paiements-et-avoirs.md`, « Demandes répétées » et ses sous-puces ; `caisse-et-clotures.md`, « Conservation et effacements » (jetons après 30 jours) ; `comptes-et-equipe.md`, « Un e-mail demandé par une personne » ; `ecrans.md`, « Une notification de la cloche » ; `outillage.md`, « Domaines réservés » ; S26.
- **Tests** :
  - limites d'e-mails : le 60e passe, le 61e attend ; le 200e d'un établissement passe, le 201e attend ;
  - nouvel essai aux trois délais, puis abandon inscrit ;
  - chaque sorte de fichier refusée (faux PDF, PDF avec JavaScript, virus de test, type inconnu) et chaque sorte acceptée ; métadonnées retirées d'une photo ; original gardé à l'identique ;
  - notification : n'arrive qu'aux comptes qui ont la cloche et le droit ; marquée lue à l'ouverture ;
  - jetons : même jeton et même contenu renvoient le même résultat ; même jeton et autre contenu refusés ; deux demandes au même jeton en même temps n'écrivent qu'une fois (groupe `concurrence`) ; effacement au 30e jour, pas au 29e ; un jeton d'une société n'est jamais trouvé pour une autre ;
  - isolation : un fichier, une notification ou un e-mail d'une société ne se lit jamais d'une autre ;
  - navigateur : ouvrir la cloche, ouvrir une notification, la carte qui apparaît et disparaît (zéro requête pour l'ouverture de la cloche déjà chargée ; « Voir » ouvre la page).
- **Marques** :
  - Le format HEIC (S60) est tranché par la règle : converti en JPEG à la réception par une bibliothèque libre (`emails-audit-fichiers.md`, « Fichiers reçus » ; `outillage.md`, ajout de paquets) ; aucun choix de l'éditeur n'est attendu.
  - « Attend l'écran de la maquette : carte de notification du modèle A dans les trois espaces (S139) ».
  - « À revoir après une étude : S103, S113, S114 ; S26 (point de loi) ; anciennes maquettes n° 29 ».
- **Fait** : CI verte.

#### L09 · Inscription et vérification de la société

- **But** : une société naît par un lien, se vérifie par courrier recommandé et devient validée.
- **Dépend de** : L07, L08.
- **Entrée** : `cahier/2`, parties 1 (`demandes_inscription`) et 2 (`verifications_societe`, `codes_confirmation`, `pieces_verification`, `ecarts_sirene`, `echanges_interfaces`), validées.
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-tenancy.md`, `app-filament.md`, `app-http-console-et-autres.md`, `config-et-outillage.md`, `database.md`, `resources-public-lang.md`, `tests-browser.md`, `tests-feature-1.md`, `tests-feature-2.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 56 fichiers : `CloreInscriptionsSansCode.php`, `ConsulterLesPieces.php`, `EnvoyerUnCourrier.php`, `ExaminerLesPieces.php`, `EffacerPiecesVerification.php` et 51 autres ;
  - garde aussi tels quels 2 fichiers, que L84 adapte ensuite (les opérateurs de l'éditeur en table) : `RegistreDesOperateurs.php`, `config/editeur.php` ;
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
  - la date de création de l'entreprise lue au répertoire Sirene (`societes.date_creation`, d'après `dateCreationUniteLegale` ; correction 4b du plan comptable ; `inscription-et-verification.md`), nulle quand le répertoire n'en donne pas : écrite à l'inscription, relue et réécrite par chaque revérification de la société au répertoire, sans rien changer d'enregistré, écrite par aucun autre geste ; la fausse implémentation du répertoire la donne pour chaque SIREN des tests et l'omet pour l'un d'eux ; elle borne la dernière CA12 (L35) ;
  - le courrier recommandé avec son code, derrière l'interface `EnvoiRecommande` (La Poste) ;
  - la validation, la clôture d'une inscription, le refus d'un SIREN déjà pris qui ne dit rien d'autre ;
  - la garde en base : aucune opération commerciale réelle avant la validation, ni dans une société membre d'un assujetti unique ;
  - la société naît avec au moins un établissement : sur la page du lien, une fois le SIREN contrôlé, la liste des établissements actifs du SIREN au répertoire (nom, adresse, code d'activité), dont le propriétaire coche au moins un, le siège coché d'avance quand il est seul ; pour chacun, un code et les activités proposées d'après son code d'activité, que le propriétaire confirme ; la saisie du NIC reste possible (TA, partie 4) ;
  - l'entreprise individuelle en diffusion partielle : NIC saisi à la main, adresse tapée, courrier recommandé toujours envoyé à l'adresse lue au registre national des entreprises (TA, partie 4) ;
  - les refus à l'inscription, chacun avec sa raison : personne morale de droit public administratif (catégorie juridique de niveau I « 7 »), assujetti unique (catégorie « 2800 ») ; le niveau « 4 » est accepté (TA, D13) ;
  - la table versionnée des codes d'activité des deux nomenclatures, NAF rév. 2 et NAF 2025 ; le code se garde tel que le répertoire le donne, avec sa nomenclature (TA, D14).
- **Règles appliquées** : `societe-et-etablissements.md`, « Vérification de la société » et toutes ses sous-puces, « Type d'activité », « Société et établissements », « Une société membre d'un assujetti unique » ; `comptes-et-equipe.md`, « Inscription d'une société » ; `isolation-et-lectures.md`, « Avant qu'aucune société ne soit ouverte ».
- **Tests** :
  - SIREN valide (clé de Luhn), invalide, inactif au répertoire, déjà pris (refus qui ne dit rien d'autre) ;
  - catégorie juridique de niveau I « 7 » refusée, de niveau « 4 » acceptée, « 2800 » refusée ; aucun établissement coché refusé ; siège seul coché d'avance ; un code d'activité de chaque nomenclature lu et gardé avec elle (TA, partie 4, D13, D14) ;
  - code du courrier juste, faux, expiré ; nombre d'essais à la limite et au-delà ;
  - date de création (correction 4b du plan comptable) : écrite à l'inscription depuis le répertoire (une société créée le 15/03/2026), nulle pour le SIREN que le répertoire donne sans date ; une revérification qui lit une autre date la réécrit, sans changer une CA12 déjà notée ni son écriture ; aucun autre geste ne la change ; la date d'une autre société jamais lue ni écrite ;
  - aucune facture ni aucun ticket avant la validation (vérifié dès L21) ;
  - deux inscriptions du même SIREN en même temps : une seule société (groupe `concurrence`) ;
  - isolation : aucune page publique ne révèle qu'un SIREN existe ;
  - navigateur : chaque geste de 104 et de 100 (partie identité), et des pages publiques.
- **Marques** :
  - « Entrée : TA reporté dans `societe-et-etablissements.md` (deux types, société née avec au moins un établissement, personnes publiques, NAF 2025) et dans `cahier/2`, partie 1 ». Le lot code les deux types de TA, partie 3.2, dans un menu sans valeur par défaut, définitif, la base refusant tout changement.
  - « Attend l'écran de la maquette : inscription (SIREN, type à deux choix, adresse, mot de passe), page du lien (type confirmé, établissements du répertoire à cocher, code et activités de chacun, « Je vends moi-même ici »), code du courrier, société suspendue ou close (S139 ; TA, partie 7.1) ».
- **Fait** : CI verte.

#### L10 · Paramètres fiscaux et régime de TVA

- **But** : les réglages communs de la société, dont le régime de TVA, obligatoire avant toute opération commerciale.
- **Dépend de** : L09.
- **Entrée** : `cahier/2`, partie 1 (`regimes_tva_societe`), validée.
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-tenancy.md`, `app-filament.md`, `tests-browser.md`, `tests-feature-2.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 1 fichier : `CadenceDeLaTva.php` ;
  - reçoit de L01, déjà renommés, 2 fichiers, qu'il garde ensuite tels quels : `ExercicesDeLaSociete.php`, `GardesDuRegimeDeTva.php` ;
  - adapte 3 fichiers : règles nouvelles (2 : `ModifierParametresFiscauxSocieteAction.php`, `RegimeTva.php`) ; écrans refaits comme la maquette (1 : `ParametresFiscauxSociete.php`) ;
  - tests : 5 fichiers de tests existants (5 gardés avec toutes leurs assertions), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute la table nouvelle `regimes_tva_societe`, les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** :
  - 106 « Paramètres fiscaux de la société » (`{"v":"s","t":"fisc"}`), vu par `nlebrun`, `shaddad`, `lfontaine`, `jmasson`, `cferrand` ;
  - la partie fiscale de 100 « Identité et paramètres fiscaux ».
- **Ce que le lot écrit** : régime, parmi les cinq de TA, D3 (réel normal mensuel, réel normal trimestriel, franchise en base, régime simplifié agricole, « Aucune TVA à déclarer : toutes nos opérations sont exonérées »), cadence, option pour les débits, exercice et sa date de clôture, assujetti unique ; chaque choix avec sa date d'effet, en ajout seul (S101) ; aucune TVA affichée en franchise en base ni avant le choix du régime.
- **Règles appliquées** : `societe-et-etablissements.md`, « Régime de TVA obligatoire », « Au trimestriel, quand le chiffre d'affaires HT », « Identité et réglages communs » ; `isolation-et-lectures.md`, « L'identité légale et les réglages fiscaux communs n'existent qu'une fois » ; S15 (pas de régime simplifié ni de CA12 à partir de 2027) ; S16 (rythme choisi, passage d'office au mensuel signalé).
- **Tests** :
  - aucune opération commerciale tant que le régime n'est pas choisi (vérifié dès L21) ;
  - un régime daté se lit pour chaque période ; un changement ne réécrit jamais la période passée ;
  - franchise en base : aucune ligne de TVA, pas même zéro, sur aucun écran (vérifié aussi dans les lots des ventes) ;
  - la case « Paramètres de la société » ouvre 100 et 106 (S133) ; sans elle, « Cette page n'est pas ouverte à votre compte. » ;
  - isolation : les réglages d'une société ne se lisent jamais d'une autre ;
  - navigateur : chaque geste de 106 et de 100 (partie fiscale).
- **Types d'activité (TA)** : les motifs d'exonération que la société déclare, pris dans le référentiel des motifs, chacun avec son article du CIBS (TA, D7) ; une société qui n'en déclare aucun ne voit jamais la case « exonérée » ; la société mixte et son prorata de déduction, calculé en L35 (TA, D3). Entrée : TA reporté dans `societe-et-etablissements.md` et `charges-et-tva.md`, et dans `cahier/2` (régime à cinq valeurs, `motifs_exoneration_societe`, `referentiel_motifs_exoneration`). Tests : chaque régime choisi, avec sa date d'effet ; « Aucune TVA à déclarer » : aucune ligne de TVA, chaque ligne avec son motif (vérifié en L21) ; un motif non déclaré n'est jamais proposé.
- **Marques** : « Attend l'écran de la maquette : cinq régimes, motifs d'exonération et prorata dans 100 et 106 (TA, partie 7.1) ». « À revoir après une étude : S101 ; S15, S16 (points de loi) ; anciennes maquettes n° 1 et 2 (coefficient de déduction, doublon d'une facture d'achat, carburant) ».
- **Fait** : CI verte.

#### L11 · Établissements

- **But** : créer, ouvrir, fermer, rouvrir, céder un établissement, et sa page « La société ».
- **Dépend de** : L10.
- **Entrée** : `cahier/2`, partie 1 (`sirets_etablissements`, `periodes_activite`), validée.
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-tenancy.md`, `app-filament.md`, `app-http-console-et-autres.md`, `database.md`, `resources-public-lang.md`, `tests-browser.md`, `tests-feature-1.md`, `tests-feature-2.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 1 fichier : `NicValide.php` ;
  - reçoit de L01, déjà renommés, 33 fichiers, qu'il garde ensuite tels quels : `AnnulerLaCession.php`, `CorrigerLeTerritoire.php`, `LibererLeSiret.php`, `LibererUnSiretSaisiParErreur.php`, `AnnulerCessionAction.php` et 28 autres ;
  - adapte 11 fichiers : règles nouvelles (5 : `CreerEtablissementAction.php`, `ModifierEtablissementAction.php`, `LaSociete.php`, `formulaire-de-parametres.blade.php` et 1 autre) ; écrans refaits comme la maquette (5 : `CoordonneesMagasin.php`, `MagasinResource.php`, `CreerMagasin.php`, `ListMagasins.php` et 1 autre) ; tables changées comme `cahier/2` (1 : `2026_10_02_100003_create_sirets_magasins_table.php`) ;
  - tests : 14 fichiers de tests existants (14 gardés avec toutes leurs assertions), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** :
  - 105 « Établissements » (`{"v":"soc","t":"mags"}`), vu par `nlebrun`, `shaddad`, `lfontaine`, `jmasson`, `cferrand`, `lferrand` ;
  - 022 et 060 « Coordonnées » (`{"v":"m","g":"MTR","t":"coord"}`, `{"v":"m","g":"LYO","t":"coord"}`), vus par `hperrin` et `mjoseph` ;
  - 003, 029 et 042 « La société » (`{"v":"m","t":"societe"}`), vus par `hperrin`, `tgirard`, `mjoseph`.
- **Règles appliquées** : `societe-et-etablissements.md`, « Société ou établissement suspendu, fermé, résilié ou révoqué » et ses sous-puces, « Création des établissements », « Établissements », « Un changement de SIRET », « Une activité reprise par une autre société », « Contrôle de chaque établissement », « Territoires » ; S135 (le type d'activité affiché est l'un des types fermés).
- **Tests** :
  - SIRET contrôlé au répertoire ; SIRET d'une autre société refusé sans rien dire d'elle ;
  - fermeture puis réouverture ; cession par le propriétaire seul ; un établissement fermé est en lecture seule ;
  - le territoire choisi fixe le calendrier de l'établissement ;
  - isolation : un administrateur d'une sélection ne voit que ses établissements ; un responsable ne voit pas les autres ; la page « La société » d'un établissement ne nomme aucun autre établissement ;
  - concurrence : fermeture et vente en même temps (vérifié dès L21) ;
  - navigateur : chaque geste de 105, 022, 060, 003, 029, 042.
- **Types d'activité (TA)** : les six activités de chaque établissement, « Revente d'articles », « Objets d'occasion », « Restauration », « Hébergement », « Chantiers », « Location », proposées d'après son code d'activité ; cochées à sa création, puis par le propriétaire ou un administrateur autorisé à créer les établissements ; chaque changement au journal des événements de l'établissement et au journal d'audit ; une case ne se décoche plus dès qu'un document de l'établissement en dépend ; « Objets d'occasion » exige « Revente d'articles » (contrainte en base) ; les dix territoires de la règle acceptés (`Territoire`, L02 ; `societe-et-etablissements.md`, « Territoires ») : le territoire d'un établissement est celui que lit le répertoire Sirene à sa commune, montré en lecture seule à la création, et aucune collectivité d'outre-mer que la règle accepte n'est refusée ; la Guyane et Mayotte sans TVA, la page de création disant que PILIQI ne calcule pas l'octroi de mer ; Saint-Martin (avec sa TGCA, `territoires-et-ventes-hors-de-france.md`), Saint-Barthélemy et Saint-Pierre-et-Miquelon (avec leur taxe de séjour de 5 %) entrent aussi, sans TVA ni déclaration de TVA, et un établissement d'un territoire hors de la TVA ne demande aucun régime de TVA à la société ; seule une autre collectivité d'outre-mer ou un pays étranger est refusé ; `Territoire::estPrisEnCharge()` disparaît avec ses renvois (`CreerEtablissementAction`, `ControleSirene`, `ReverificationSirene`, `TerritoireTva`) ; les limites connues de TA, partie 3.4, dites à la création (TA, parties 3.2, 3.4 et 7.3, D11). La règle « Une société sans établissement ne vend rien » devient sans objet (TA, partie 4). Entrée : TA reporté dans `societe-et-etablissements.md` et dans `cahier/2`, partie 1. Tests : chaque case cochée puis décochée ; décochage refusé quand un document en dépend ; « Objets d'occasion » sans « Revente d'articles » refusé par la base ; un établissement de Cayenne, de Marigot (Saint-Martin), de Gustavia (Saint-Barthélemy) et de Saint-Pierre (Saint-Pierre-et-Miquelon) accepté, chacun avec son fuseau (L02) et sans régime de TVA exigé ; un établissement d'une commune du Pacifique ou d'un pays étranger refusé avec son message.
- **Marques** : « Attend l'écran de la maquette : activités de chaque établissement dans 105, proposées d'après le code d'activité, et choix du territoire parmi les dix de la règle, collectivités d'outre-mer comprises (TA, partie 7.1, que la décision du 08/12/2026 sur les collectivités change) ». « À revoir après une étude : correction S135 ».
- **Fait** : CI verte.

#### L12 · Équipe de la société

- **But** : la page Comptes unique, l'équipe de chaque établissement, la transmission de la propriété.
- **Dépend de** : L11.
- **Entrée** : `cahier/2`, partie 1 (`transmissions_propriete`), validée.
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-tenancy.md`, `app-filament.md`, `app-http-console-et-autres.md`, `database.md`, `resources-public-lang.md`, `tests-feature-1.md`, `tests-feature-2.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 10 fichiers : `AfficherLIdentifiantAction.php`, `AnnulerLaTransmissionDeLaProprieteAction.php`, `DemanderLaTransmissionDeLaProprieteAction.php`, `ModeDAccesRedonne.php`, `TransmissionDeLaProprieteMail.php` et 5 autres ;
  - reçoit de L01, déjà renommés, 19 fichiers, qu'il garde ensuite tels quels : `AccepterLaTransmissionDeLaProprieteAction.php`, `AnnulerUneNominationAction.php`, `ChangerLeRoleDeSocieteAction.php`, `ChangerStatutCompteAction.php`, `CreerAdministrateurAction.php` et 14 autres ;
  - adapte 9 fichiers : règles nouvelles (2 : `saisie-protegee.blade.php`, `accepter-la-transmission.blade.php`) ; écrans refaits comme la maquette (7 : `EquipeDuMagasinResource.php`, `EditMembreDuMagasin.php`, `ListEquipeDuMagasin.php`, `AccepterLaTransmission.php` et 3 autres) ;
  - tests : 12 fichiers de tests existants (10 gardés avec toutes leurs assertions, 2 adaptés comme le dit leur ligne, jamais affaiblis), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** :
  - 101 « Comptes et rôles » (`{"v":"soc","t":"roles"}`), vu par `jmorel`, `srenaud`, `drak`, `nlebrun`, `shaddad`, `lfontaine`, `jmasson`, `cferrand`, `lferrand` ; une seule page Comptes, avec les colonnes de droits lues dans les cases (S138) ;
  - 023 et 061 « Équipe de l'établissement » (`{"v":"m","t":"equipe"}`), vus par `hperrin` et `mjoseph` ;
  - l'acceptation de la transmission de la propriété.
- **Règles appliquées** : `comptes-et-equipe.md`, « Une personne qui rejoint une autre société », « Administrateurs », « Responsables », « Vendeurs et observateurs », « Changement de rôle », « Suspension et retrait », « Premier mot de passe », « Une demande de création répétée », « Accès perdu », « Les comptes d'un établissement cédé », « Gestes réservés au propriétaire », « Transmission de la propriété », « Attestations » ; S134 (l'observateur reste un rôle) ; S136 (le message à la création dépend du rôle).
- **Tests** :
  - qui crée qui : le propriétaire crée les administrateurs ; le propriétaire ou un responsable crée les vendeurs et les observateurs de son établissement ; chaque autre essai refusé ;
  - un changement de rôle garde le compte, son identifiant et son historique ;
  - une demande de création répétée après une réponse perdue ne crée qu'un compte (groupe `concurrence`) ;
  - transmission de la propriété : demande, acceptation, refus, expiration ;
  - isolation : un responsable n'atteint aucun compte d'un autre établissement ; aucun compte d'une autre société ne se lit par une adresse forgée ;
  - navigateur : chaque geste de 101, 023, 061.
- **Types d'activité (TA)** : la case « Je vends moi-même ici » de « Équipe de l'établissement », cochée par le propriétaire seul, mot de passe redemandé, à la création de l'établissement ou ensuite ; décochée quand sa caisse y est fermée ; chaque geste au journal d'audit et au journal des événements de l'établissement ; la liste d'étapes du propriétaire perd « créer le premier établissement » et garde « saisir le code du courrier » et « ajouter l'équipe » (TA, parties 4 et 6.4). Entrée : TA reporté dans `comptes-et-equipe.md` (propriétaire, « Se souvenir de moi », ventes, transmission) et le rappel de `CLAUDE.md` sur le propriétaire réécrit. Tests : la case cochée par un administrateur refusée ; sans mot de passe refusée ; décochée pendant que sa caisse est ouverte refusée ; la transmission de la propriété attend que ses caisses soient fermées.
- **Marques** :
  - « Attend l'écran de la maquette : acceptation de la transmission de la propriété (S139) ».
  - « Attend l'écran de la maquette : la case « Je vends moi-même ici » dans 023 et 061 (TA, partie 7.1) ».
  - « À revoir après une étude : corrections S133, S134, S136, S138 ».
- **Fait** : CI verte.

### 3.4 Catalogue, achats et stock

#### L13 · Clients

- **But** : la fiche client de chaque établissement, le client comptoir et la recherche.
- **Dépend de** : L12.
- **Entrée** : `cahier/2`, partie 5 (`clients`, `consultations_vies`), validée.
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
- **Règles appliquées** : `catalogue.md`, « Clients, produits, fournisseurs », « Le mode de paiement préféré », « Une fiche ne se supprime pas », « Le client comptoir » et ses sous-puces, « Les recherches ignorent la casse et les accents », « Toute l'équipe qui en a le droit crée un client depuis la vente » ; `ecrans.md`, « Après chaque enregistrement, l'écran revient à la liste » ; S159.
- **Calculs** : clé de contrôle du SIREN (Luhn) ; recherche sans casse ni accents : la colonne et le terme passent par la fonction SQL existante `sans_casse_ni_accents` (migration `2026_10_02_100001_create_fonction_sans_casse_ni_accents.php`, `RechercheSansAccents` et son test, gardés en L06 : `cahier/8-reprise-du-code-existant/`, `cahier/2-base-de-donnees/0-reglages-et-fonctions-de-la-base.md`).
- **Tests** :
  - professionnel en France : SIREN de 9 chiffres ou SIRET de 14 chiffres, clé juste et fausse ; à l'étranger : n° de TVA ou autre identifiant ;
  - archiver, restaurer ; une fiche archivée reste lisible sur ses documents et n'est plus proposée ;
  - client comptoir : absent de la liste et des sélecteurs, ni consultable ni modifiable, même par une adresse forgée ;
  - recherche : « creme » trouve « Crème », « CRÈME » trouve « crème » ;
  - deux créations répétées après une réponse perdue : une seule fiche ;
  - isolation : un client de l'établissement A n'existe pas pour l'établissement B de la même société ni pour une autre société (« Page introuvable ») ;
  - navigateur : chaque geste de 005, 031, 044 et 074 ; filtres rapides sur la liste déjà chargée (zéro requête, S92) ; recherche et pagination servies par le serveur, sans rien retenir (S57).
- **Marques** : « À revoir après une étude : S92 ».
- **Fait** : CI verte.

#### L14 · Fournisseurs de la société

- **But** : les fiches des fournisseurs, propres à la société, proposées dans chacun de ses établissements.
- **Dépend de** : L12.
- **Entrée** : `cahier/2`, partie 5 (`fournisseurs`), validée.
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
- **Règles appliquées** : `catalogue.md`, « Fournisseurs » et toutes ses sous-puces ; `isolation-et-lectures.md`, « ses fournisseurs, proposés dans chacun de ses établissements ».
- **Tests** :
  - le SIRET est unique dans la société ; les deux messages exacts de refus, dans un établissement et dans l'espace de la société ; le SIRET de l'entreprise elle-même refusé ;
  - seule la page de la société archive et restaure ; un fournisseur archivé n'est plus proposé, et un achat en brouillon chez lui ne se valide plus, avec une alerte qui ne nomme personne ;
  - la fiche vue d'un établissement ne montre que les achats et avoirs de cet établissement, sans l'auteur ni l'établissement de sa création ;
  - la colonne « Créée dans » pour un administrateur d'une sélection écrit « — » pour un établissement hors de sa portée ;
  - isolation : une autre société ne voit jamais la fiche ; un administrateur d'une sélection ne voit aucun achat d'un établissement hors de sa portée ;
  - concurrence : deux créations du même SIRET en même temps dans deux établissements de la société n'en gardent qu'une ;
  - navigateur : chaque geste de 017, 056, 072 et de la page de la société.
- **Types d'activité (TA)** : une société naît avec au moins un établissement (TA, partie 4) : le cas d'une société sans établissement disparaît, ici comme dans `charges-et-tva.md`.
- **Marques** :
  - « Attend l'écran de la maquette : page « Fournisseurs » de l'espace de la société et sa case (S124) ».
  - « À revoir après une étude : correction S124 ».
- **Fait** : CI verte.

#### L15 · Services

- **But** : les services vendus par chaque établissement.
- **Dépend de** : L12.
- **Entrée** : `cahier/2`, partie 5 (`services`), validée.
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
- **Règles appliquées** : `prix-et-tva.md`, « Remises et prix dérogatoires » ; `catalogue.md`, « Les recherches ignorent la casse et les accents » ; S89 (un service se retire de la caisse et des ventes au lieu de s'archiver, reste sur ses documents et s'y remet ; ni stock ni achat).
- **Tests** :
  - prix de référence fixé par qui a l'autorisation, refusé aux autres ;
  - un service retiré n'est plus proposé et reste lisible sur ses documents ; il se remet ;
  - isolation : un service d'un établissement n'existe pas pour un autre ;
  - navigateur : chaque geste de 016, 038, 055 et 071.
- **Marques** : « À revoir après une étude : S89 ».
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
- **Règles appliquées** : `prix-et-tva.md`, « Taux de TVA », « Remises et prix dérogatoires », « Calcul d'une vente », « PU HT enregistré », « PU HT affiché », « Ventes exonérées et franchise », « Sommes enregistrées » ; S140 (la maquette suit ce calcul) ; S156 (aucun total ne recalcule la TVA).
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
- **Cas de référence** : familles `vente` et `pu_ht` dans `regles.json` (chaque exemple ci-dessus) et dans `maquette.json` dès que la maquette le produit.
- **Tests** :
  - chaque exemple, et des lignes de 1 à 10 000 articles : quantité × PU HT enregistré s'écarte du HT de la ligne de moins de deux centimes ;
  - remise : arrondie une fois ; remise à 0, remise égale au TTC ;
  - correction : trop haute, trop basse, égalités de TVA puis de TTC, puis ordre du document ;
  - taux : 20 %, 10 %, 5,5 %, 2,1 %, et les taux des territoires (8,5 %, 2,1 %) ;
  - tests de mutation prêts pour L85 (chaque branche du calcul a un test qui la tue).
- **Types d'activité (TA)** : une ligne exonérée, avec son motif, et une ligne d'un établissement de Guyane ou de Mayotte n'ont aucune TVA ; une ligne de débours est hors base de la TVA (TA, D7, D8, D11). Exemples : débours 2 976 et main-d'œuvre 12 000 TTC à 20 % : TVA 2 000, total 14 976 ; une vente de 10 000 à Cayenne : aucune TVA, total 10 000 ; un panier de légumes de 1 500 à 5,5 % : TVA 78, HT 1 422 (TA, D15). Les exemples de la restauration, de l'hébergement et des chantiers sont dans L30, L31 et L32. Cas de référence : famille `vente`.
- **Marques** : « À revoir après une étude : S13 (liste datée des taux par territoire), S14 (articles du CIBS dans les mentions) ».
- **Vérification de l'isolation** : aucune table nouvelle ; le calcul ne lit aucune donnée en base, il reçoit les lignes du document.
- **Fait** : CI verte.

#### L17 · Factures d'achat, produits et grand livre du stock

- **But** : la saisie et la validation d'une facture d'achat, la naissance des produits, le grand livre du stock en ajout seul et le coût moyen.
- **Dépend de** : L14, L16, L08.
- **Entrée** : `cahier/2`, parties 5 (`produits`) et 7 (`factures_achat`, `lignes_achat`, `taux_factures_achat`, `pieces_fournisseur`, `mouvements_stock`), validées ; les écarts 3 et 4 de `cahier/2` tranchés (3.2).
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
- **Règles appliquées** : `achats-et-stock.md`, « Achats et stock » et ses sous-puces 1 à 8, 10 à 12, 15 à 18 ; `prix-et-tva.md`, « Achats » ; `catalogue.md`, « Une référence produit est unique dans l'établissement », « Un produit se cherche aussi par son code-barres scanné » ; S148 ; S149.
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
  - isolation : un produit, un achat, un mouvement d'un établissement n'existent pas pour un autre ; un fournisseur d'une autre société est refusé par la clé composée ;
  - concurrence : deux validations de la même facture en même temps n'en font qu'une ; deux validations qui créent le même produit en même temps ne le créent qu'une fois ;
  - navigateur : chaque geste de 018, 057, 073, 015, 037, 054 ; ajouter un produit choisi une deuxième fois ajoute sa quantité (zéro requête s'il est déjà chargé).
- **Vérification de l'isolation** : rapprochement chaque nuit du stock, du coût moyen et du fournisseur de chaque produit avec son grand livre et ses achats ; un écart prévient l'éditeur et le propriétaire, sans rien bloquer.
- **Types d'activité (TA)** : l'article fabriqué ou préparé par l'entreprise (pain, plat, meuble, légumes) se crée au catalogue par qui gère le catalogue, se vend comme un bien et n'a jamais de stock suivi ; les produits suivis en stock naissent toujours d'une facture d'achat, d'un inventaire d'ouverture ou du livre de police (réponse de l'éditeur du 8 décembre 2026 ; TA, partie 3.2). Entrée : TA reporté dans `achats-et-stock.md`, `catalogue.md` et le rappel de `CLAUDE.md` (« Un produit naît seulement… », limité aux produits suivis en stock), et dans `cahier/2`, partie 5. Tests : un article fabriqué créé sans achat ; tout mouvement de stock d'un article fabriqué refusé par la base ; une facture d'achat refusée dans un établissement sans « Revente d'articles ».
- **Marques** : « Attend l'écran de la maquette : « Nouvel article fabriqué », à côté de « Nouveau produit » et « Nouveau service » (TA, partie 7.1) ». « À revoir après une étude : corrections S148, S149 ; anciennes maquettes n° 2 (doublon d'une facture d'achat) ».
- **Achats hors de France** (règles G du 09/12/2026, `achats-et-stock.md`, « Achats hors de France » ; colonnes écrites dans `cahier/2` au troisième contrôle du plan comptable ; plan, module 5) : `factures_achat.nature_achat`, `rattachee_a_id`, `taux_change` (× 10^8) et sa source, `total_ttc_devise`, la déclaration en douane, `tva_etrangere` et sa régularisation ; `taux_factures_achat.tva_autoliquidee` (acquisition : base × taux, arrondi une fois ; importation : recopiée) ; `factures_achat_achat_hors_de_france` ; la liste « Dédouanement à compléter » et la liste « TVA étrangère à régulariser » ; tests : une acquisition et une importation d'une société en franchise refusées avec le message de la règle ; une acquisition d'un fournisseur établi en France refusée ; la TVA autoliquidée d'une acquisition de 1 000,00 € HT à 20 % : 200,00 €, sans effet sur le coût du stock ; une importation validée avant sa déclaration (coût provisoire), puis sa déclaration (droits 100,00 € dans le coût, TVA 420,00 € recopiée) ; la déclaration refusée après un avoir fournisseur sur cet achat ; une facture en devise sans taux refusée à la validation, permise avec lui ; une source de taux bce pour une acquisition dont la TVA devient exigible le 01/01/2027 refusée, arrete_cibs permise, et l'inverse au 31/12/2026 ; les frais d'approche d'une facture de transport rattachée, 30,00 € HT répartis sur deux lignes de 100,00 € et 200,00 € : 10,00 € et 20,00 €, par cumul au centime ; rattachée à une facture d'un autre établissement, refusée (clé composée) ; une TVA étrangère sur un achat français refusée ; sa régularisation notée une fois, avec un motif pour « autre » ; au remboursement forfaitaire agricole et en activité exonérée, `tva_autoliquidee` à zéro et la phrase grise de la règle ; isolation : aucune facture d'une autre société ou d'un autre établissement rattachable ; navigateur : chaque geste ; les écritures de ces achats : L37 (cas 44 à 46).
- **Fait** : CI verte.

#### L18 · Avoirs fournisseur et modification d'un achat

- **But** : rendre au fournisseur, et corriger un achat validé saisi à la main.
- **Dépend de** : L17.
- **Entrée** : `cahier/2`, partie 7 (`avoirs_fournisseur`, `lignes_avoir_fournisseur`, `taux_avoirs_fournisseur`), validée ; les écarts 3 et 4 de `cahier/2` tranchés (3.2).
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
- **Règles appliquées** : `achats-et-stock.md`, « Un avoir fournisseur se crée à la main », « Un retour au fournisseur sort au coût de la ligne d'achat retournée », « Un produit se modifie ensuite » ; `prix-et-tva.md`, « Achats » (dernière sous-puce) ; S150 (un achat saisi à la main reste modifiable avec le droit de valider, sauf dès qu'un rachat ou un avoir le vise).
- **Calculs** : 20 en stock au coût moyen de 4,5000 € (valeur 9 000) ; retour de 5 articles d'une ligne achetée à 5,0000 € : sortie de 2 500, reste 15 pour 6 500, coût moyen 4,3333 € ; la valeur du stock ne descend jamais sous 0.
- **Cas de référence** : famille `achat` (retour au fournisseur).
- **Tests** :
  - lignes d'une facture validée seulement, dans la limite de ce qui reste retournable et en stock ;
  - n° de l'avoir du fournisseur manquant : avertissement, sans refus ;
  - TVA proposée : ce qui reste du taux, jamais plus que la TVA restante de la facture d'achat ;
  - une facture visée par un avoir ne se modifie plus ;
  - isolation : un avoir ne vise jamais la ligne d'achat d'un autre établissement (clé composée) ;
  - concurrence : deux avoirs en même temps sur la même ligne ne rendent jamais plus que la quantité restante ;
  - navigateur : chaque geste de 019 et 058 et de la fiche d'une facture d'achat.
- **Marques** : « À revoir après une étude : correction S150 ».
- **Fait** : CI verte.

#### L19 · Inventaire d'ouverture et prix de vente

- **But** : le stock du démarrage d'un établissement et le barème des prix de vente.
- **Dépend de** : L17.
- **Entrée** : `cahier/2`, partie 7 (`inventaires_ouverture`, `lignes_inventaire_ouverture`), validée ; l'écart 4 de `cahier/2` tranché (3.2).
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
- **Règles appliquées** : `achats-et-stock.md`, « Un inventaire d'ouverture se saisit et se valide jusqu'à la première vente », « Une facture d'achat et un inventaire d'ouverture n'ont qu'une ligne par produit » ; `prix-et-tva.md`, « Arrondi du prix de vente » ; S50 (une ligne d'inventaire peut être un objet d'occasion au régime de la marge, codée en L43).
- **Calculs** (S148) :
  - coût 18,7497 € HT, TVA 20 %, sans bénéfice : prix exact 22,49964 € ;
  - à l'euro le plus proche : 22,00 € ;
  - au multiple de 5 € le plus proche : 20,00 € ;
  - en 9 : un prix exact de 23,40 € donne 19,00 € (dizaine la plus proche 20 €, moins 1 €) ;
  - le milieu monte : 22,50 € exacts donnent 23,00 € à l'euro et 25,00 € au multiple de 5 € ;
  - « Arrondir le prix de vente » est décoché au départ : le prix de vente TTC est alors arrondi une fois au centime.
- **Cas de référence** : famille `bareme`.
- **Tests** :
  - inventaire validé avant la première vente ; refusé après (vérifié dès L21) ; validation par qui peut valider les achats et créer des produits ;
  - stock entré au coût saisi, sans TVA ni fournisseur ; journal d'audit ;
  - chaque formule, chaque milieu, chaque bord de dizaine ;
  - « Essayer le barème » montre le prix sans rien écrire : le calcul se fait dans la page, sans appel au serveur (zéro requête), et le test en navigateur rejoue sur cette page chaque cas de la famille `bareme` pour prouver qu'elle donne le même prix que le serveur ;
  - isolation : un inventaire ou un barème d'un établissement n'existe pas pour un autre ;
  - navigateur : chaque geste de 020, 059, 026 et 064.
- **Marques** : « À revoir après une étude : correction S148 (les écrans 026 et 064 doivent montrer les trois formules de la règle) ; anciennes maquettes n° 18 ».
- **Fait** : CI verte.

### 3.5 Ventes, caisse sécurisée et activités des établissements

#### L20 · Registre signé et journal des événements

- **But** : le cœur de la caisse sécurisée (art. 286 du CGI, puis L. 216-39 et L. 216-40 du CIBS), avant toute vente : chaque document de vente, chaque encaissement et chaque clôture s'y inscriront, signés et chaînés.
- **Dépend de** : L02, L05, L08, L11.
- **Entrée** : `cahier/2`, partie 6 (`tetes_registre_fiscal`, `enregistrements_fiscaux`, `traces_evenements`), validée.
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-caisse-charges-tableau.md`, `app-filament.md`, `app-http-console-et-autres.md`, `config-et-outillage.md`, `database.md`, `resources-public-lang.md`, `tests-browser.md`, `tests-feature-1.md`, `tests-unit-et-appuis.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 9 fichiers : `GenererCleFiscale.php`, `DeclenchementVerification.php`, `DonneeFiscaleInalterableException.php`, `ModuleFiscalNonConfigureException.php`, `RefusFiscalException.php` et 4 autres ;
  - reçoit de L01, déjà renommés, 25 fichiers, qu'il garde ensuite tels quels : `VerifierIntegriteFiscale.php`, `ExporterJournalDesEvenementsAction.php`, `VerifierIntegriteAction.php`, `HorodateSonEmission.php`, `ProtegeLesDonneesValidees.php` et 20 autres ;
  - adapte 9 fichiers : règles nouvelles (4 : `CodeEvenement.php`, `RegistreFiscal.php`, `VerificateurIntegrite.php`, `contenu-signe.blade.php`) ; écrans refaits comme la maquette (4 : `EnregistrementFiscalResource.php`, `ListEnregistrementsFiscaux.php`, `ViewEnregistrementFiscal.php`, `ConformiteApercu.php`) ; montants en centimes (2 : `JournaliseSesParametresDeConformite.php`, `VerificateurIntegrite.php`) ;
  - tests : 24 fichiers de tests existants (24 gardés avec toutes leurs assertions), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** : 013 et 052 « Caisse sécurisée » (`{"v":"m","t":"registre"}`), vus par `hperrin` et `mjoseph` : l'état de la chaîne, le journal des événements, la vérification.
- **Tables** : le registre signé et le journal des événements (JET) de chaque établissement (portée établissement, ajout seul) ; les clés de signature (portée technique, clé privée hors de la base).
- **Ce que le lot écrit** (`app/Domain/CaisseSecurisee/`) :
  - la signature Ed25519 (`sodium`) de chaque inscription, sur son contenu canonique et l'empreinte de l'inscription précédente de sa chaîne ;
  - une chaîne par établissement et par sorte d'inscription (ventes, avoirs, encaissements, clôtures, événements), les séquences sans trou ;
  - le contenu signé garde ses dates avec le décalage de leur calendrier et son horodatage en UTC ;
  - une opération horodatée avant le dernier verrou de son établissement est refusée ;
  - le JET : abandon d'une vente, ligne retirée, baisse du prix d'une ligne avant validation, clôture du jour avec son numéro et ses totaux ; jamais de JET 100 ni 105 ; l'événement 130 gardé (S12) ;
  - les commandes `caisse:generer-cle` (clé de signature, jamais affichée), `caisse:verifier` (relit et vérifie chaque chaîne d'un établissement, d'une société ou de tout le logiciel) ;
  - la garde en base qui refuse toute inscription au nom du propriétaire hors d'un établissement où sa case « Je vends moi-même ici » était cochée, ni au nom d'un compte d'un cabinet ou d'un expert-comptable déclaré chez un client (TA, parties 5 et 6.4).
- **Règles appliquées** : `caisse-et-clotures.md`, « Journal des événements », « Ticket Z » (deuxième sous-puce), « Mode d'entraînement de la caisse : aucun », « Conservation et effacements » ; `outillage.md`, « Le contenu signé garde ses dates », « Horloge des serveurs » ; S12, S17 ; S143.
- **Tests** :
  - une inscription modifiée, retirée ou déplacée en base est trouvée par `caisse:verifier`, qui nomme la chaîne et la séquence ;
  - ajout seul : mise à jour et suppression refusées par la base ;
  - deux inscriptions en même temps dans la même chaîne : séquence sans trou ni doublon (groupe `concurrence`) ;
  - horloge : une inscription plus ancienne que le dernier verrou est refusée ;
  - isolation : la chaîne d'un établissement ne cite jamais une inscription d'un autre ;
  - navigateur : chaque geste de 013 et 052 (déplier une inscription : zéro requête ; lancer la vérification : appel au serveur qui retient son résultat au journal des événements).
- **Vérification de l'isolation** : continuité de chaque chaîne du registre et du JET.
- **Marques** : « À revoir après une étude : S12, S17 (points de loi) ; correction S143 ».
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.

#### L21 · Factures et clôture du jour

- **But** : la première vente de PILIQI, la facture, avec tout ce que la loi attache à une vente dès la première : numérotation, mentions, PDF, registre signé, ticket Z de chaque jour.
- **Dépend de** : L13, L15, L16, L17, L20.
- **Entrée** : `cahier/2`, partie 6 (`factures`, `lignes_facture`, `preuves_operation`, `bordereaux_detaxe`, `visas_detaxe`, `clotures_caisse`) et `sequences_documents` de la partie 1, validées ; les écarts 3 et 4 de `cahier/2` tranchés (3.2).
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
- **Modèles, policies, autorisations** : `Facture`, `LigneDeFacture`, `ClotureDuJour` (`BelongsToEtablissement`) ; autorisations de vente (« Factures : créer », « Factures : émettre », « Factures : voir celles de toute l'équipe ») et « Clôturer la journée » ; la policy refuse toute vente au propriétaire hors des établissements où il a coché « Je vends moi-même ici », et toute vente d'un compte d'un cabinet ou de l'expert-comptable déclaré chez un client.
- **Gardes en base** : aucune vente au nom du propriétaire dans un établissement où « Je vends moi-même ici » n'était pas cochée au moment de la vente, ni au nom d'un compte d'un cabinet ou d'un expert-comptable de la société chez un client (TA, parties 5 et 6.4) ; aucune vente avant la validation de la société, avant le choix du régime de TVA, dans une société membre d'un assujetti unique, dans un établissement fermé ; une facture émise ne change plus ; un seul produit par ligne ; la numérotation sans trou ni doublon.
- **Règles appliquées** :
  - `documents-de-vente.md`, « Documents de vente » et ses sous-puces « Le client (nom, adresse, identifiants) et son type sont figés », « Échéance », « Une facture brouillon n'a pas de numéro », « Date de la livraison ou de la prestation », « Facture à un professionnel », « Identité imprimée », « PDF d'une facture, d'un ticket, d'un avoir ou d'un devis », « Une ligne par produit » ;
  - `caisse-et-clotures.md`, « Calendrier », « Clôture du jour », « Contenu d'une clôture », « Ticket Z », « Fiche d'une clôture », « Exercice », « Documents » ;
  - `comptes-et-equipe.md`, « Ventes » ; `tableau-de-bord.md`, « Vendeurs » ;
  - `prix-et-tva.md`, « Ventes exonérées et franchise », « Ventes hors de France » et ses sous-puces « Natures d'opération », « Preuves d'export et de livraison » ;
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
  - un ticket Z s'écrit une fois et ne se modifie ni ne se supprime ;
  - vente refusée : au propriétaire sans « Je vends moi-même ici » (permise avec), à un compte de cabinet chez un client, avant la validation, sans régime, établissement fermé (chacun avec son message) ;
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
  - Entrée : TA reporté dans `prix-et-tva.md`, `documents-de-vente.md`, `comptes-et-equipe.md`, `tableau-de-bord.md` et le rappel de `CLAUDE.md` sur le propriétaire, et dans `cahier/2`, partie 6 ;
  - calculs : 950 000 vendus à distance dans l'année, une commande de 80 000 refusée (1 030 000), une de 40 000 acceptée (990 000) ;
  - tests : de part et d'autre de 800 000 et de 1 000 000 ; deux ventes à distance en même temps qui franchissent ensemble 1 000 000 : l'une refusée (groupe `concurrence`) ; un motif non déclaré refusé par la base ; une facture de Cayenne sans TVA.
- **Marques** :
  - « Attend l'écran de la maquette : lignes de débours et lignes exonérées avec leur motif dans 067 et 066 (TA, partie 7.1) ».
  - « À revoir après une étude : corrections S141, S142, S146, S147 ; S14, S19, S20 (points de loi) ».
  - L'aperçu de l'e-reporting sur la fiche d'une clôture vient en L41.
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse et par le relecteur de l'isolation.

#### L22 · Paiements et crédit

- **But** : encaisser, corriger un encaissement, imputer le crédit d'avoir.
- **Dépend de** : L21.
- **Entrée** : `cahier/2`, partie 6 (`recus_paiement`, `paiements`, `paiement_allocations`, `lignes_recu_paiement`), validée ; les écarts 3 et 4 de `cahier/2` tranchés (3.2).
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
- **Règles appliquées** : `paiements-et-avoirs.md`, « Paiements et avoirs », « Modes de règlement », « Crédit d'avoir », « Correction d'un paiement », « Facture en retard » ; `documents-de-vente.md`, « Émission et règlements » ; `comptes-et-equipe.md`, « Caisse » ; `caisse-et-clotures.md`, « Contenu d'une clôture » (encaissements par mode, crédit d'avoir à part) ; S145 ; S20 (tout acompte s'enregistre dans la caisse, avec sa TVA exigible à l'encaissement, déduite de la facture finale).
- **Calculs** :
  - facture de 8 000, crédit d'avoir de 3 000 imputé d'office : le paiement se plafonne à 5 000 (S145) ;
  - un paiement compte dans la clôture du jour où il est enregistré, ou dans la suivante s'il l'est après la clôture de ce jour ;
  - le paiement est égal au total imputé.
- **Cas de référence** : famille `credit`.
- **Tests** :
  - un ou plusieurs modes ; le prélèvement n'est pas proposé à la caisse ; la somme ne dépasse jamais le restant dû ;
  - contre-passation liée et signée, puis bon paiement ; à la contre-passation, le crédit disponible s'impute aussitôt ;
  - facture en retard tant qu'un montant reste dû après l'échéance, plus après ;
  - aucun encaissement au nom du propriétaire sans sa case « Je vends moi-même ici », ni d'un compte d'un cabinet chez un client (garde en base) ;
  - isolation : un paiement ne vise jamais une facture d'un autre établissement (clé composée) ;
  - concurrence : deux paiements en même temps sur la même facture ne dépassent jamais le restant dû ; même jeton, un seul paiement ;
  - navigateur : chaque geste de 009, 035, 048, 069 et d'« Émettre et encaisser ».
- **Types d'activité (TA)** : titres-restaurant et chèques-vacances ajoutés aux modes de règlement de tout établissement, sans règle de TVA propre (TA, D4). Entrée : `paiements-et-avoirs.md`, « Modes de règlement », complété.
- **Marques** : « À revoir après une étude : correction S145 ; S20 (point de loi) ».
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.

#### L23 · Avoirs, retours et bons d'avoir

- **But** : corriger une vente par un avoir, sans jamais rembourser.
- **Dépend de** : L22.
- **Entrée** : `cahier/2`, partie 6 (`avoirs`, `lignes_avoir`, `avoir_allocations`), validée ; les écarts 3 et 4 de `cahier/2` tranchés (3.2).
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
- **Règles appliquées** : `prix-et-tva.md`, « Retours et avoirs » ; `paiements-et-avoirs.md`, « Retours », « Bon d'avoir » ; `documents-de-vente.md`, « Un avoir garde une ligne par ligne du document qu'il corrige » ; `achats-et-stock.md`, « Le grand livre du stock » (un avoir émis fait rentrer le stock).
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
  - isolation : un avoir ne corrige jamais une facture d'un autre établissement ;
  - concurrence : deux avoirs en même temps sur la même ligne ne rendent jamais plus que ce qui reste ;
  - navigateur : chaque geste de 008, 034, 047, 068.
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.

#### L24 · Caisse au comptoir

- **But** : la vente rapide au comptoir, les tickets, les caisses personnelles et leurs relevés.
- **Dépend de** : L23.
- **Entrée** : `cahier/2`, partie 6 (`clotures_caisse_personnelles`, `clotures_caisse_personnelles_factures`, `clotures_caisse_personnelles_paiements`, `paniers_caisse`), validée ; les écarts 3 et 4 de `cahier/2` tranchés (3.2).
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
  - `caisse-et-clotures.md`, « Caisse et clôtures : une seule caisse par établissement », « Clôture du jour » (caisses personnelles, « Fermer ma caisse » grisé avec sa bulle), « Menus » ;
  - `comptes-et-equipe.md`, « Caisse » ; `tableau-de-bord.md`, « Le relevé de caisse de chaque compte qui vend » ;
  - `paiements-et-avoirs.md`, « Modes de règlement » (à la caisse, les parts et le crédit égalent exactement le total ; seule la part en espèces rend la monnaie), « Bon d'avoir », « Retours » (détaxe) ;
  - `achats-et-stock.md`, « Une vente au-delà du stock disponible est refusée » ;
  - `catalogue.md`, « Le client comptoir », « Un produit se cherche aussi par son code-barres scanné » ;
  - `prix-et-tva.md`, « Détaxe » ; `isolation-et-lectures.md`, « Caisses » ;
  - S147 (détaxe des voyageurs : n° du bordereau, date du visa, attente dans « À faire », remboursement compté à part dans la clôture).
- **Calculs** : panier de 2 500 + 2 500 de deux articles : 5 000 TTC, 4 167 HT, 833 de TVA (L16) ; espèces 6 000 pour 5 000 : rendu 1 000 ; relevé : TTC vendu, encaissements par mode, crédit d'avoir utilisé, reste dû.
- **Tests** :
  - vente au-delà du stock refusée, permise à qui peut « vendre sans stock », avec un avertissement renouvelé si le stock a encore baissé, et une alerte de stock ;
  - un compte n'encaisse que dans un établissement à la fois ; un administrateur ferme sa caisse d'un établissement avant d'encaisser dans un autre ;
  - « Fermer ma caisse » grisé avec sa bulle quand rien n'est à fermer ; la clôture du jour ferme d'office une caisse personnelle, avec « fermée automatiquement » ;
  - JET : abandon d'une vente, ligne retirée, baisse du prix avant validation ;
  - détaxe : bordereau, visa, remboursement à part dans la clôture ;
  - isolation : 107 ne montre que les établissements de la portée de l'administrateur ; une caisse ne voit jamais le stock d'un autre établissement ;
  - concurrence : deux ventes simultanées du dernier article : l'une passe, l'autre est refusée ou avertie selon le droit, le stock reste cohérent ; même panier au même jeton, un seul ticket ;
  - navigateur : chaque geste de 004, 030, 043, 010, 049, 036, 107 ; ajouter un produit au panier, changer une quantité, calculer le rendu (zéro requête) ; douchette (saisie du code-barres).
- **Types d'activité (TA)** : le propriétaire qui a coché « Je vends moi-même ici » a sa caisse personnelle, ouverte dans un seul établissement à la fois ; ses ventes sont à son nom et comptent au tableau « Vendeurs » (TA, partie 6.4). Entrée : TA reporté dans `comptes-et-equipe.md`, « Caisse », et dans `achats-et-stock.md` (vendre sans stock et le propriétaire). Tests : le propriétaire encaisse dans un établissement où sa case est cochée, est refusé dans un autre ; sa caisse ouverte dans un établissement l'empêche d'encaisser ailleurs.
- **Marques** : « À revoir après une étude : correction S147 ; anciennes maquettes n° 17 (« Fermer ma caisse ») ».
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.

#### L25 · Devis

- **But** : le devis, sa réponse en ligne par le client et sa transformation en facture.
- **Dépend de** : L21.
- **Entrée** : `cahier/2`, partie 6 (`devis`, `lignes_devis`, `liens_des_devis`, `reponses_des_devis`), validée ; les écarts 3 et 4 de `cahier/2` tranchés (3.2).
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
- **Règles appliquées** : `documents-de-vente.md`, « Devis, états », « Réponse du client à un devis envoyé », « Devis de dépannage, réparation ou entretien à domicile », « Transformation d'un devis accepté » ; `isolation-et-lectures.md`, « Devis, avant qu'aucun établissement ne soit ouvert ».
- **Tests** :
  - chaque passage d'état permis, chaque passage refusé ; expiration automatique à l'échéance du calendrier de l'établissement ;
  - lien : valable jusqu'à la fin de la validité, caduc dès la réponse, la modification ou un nouvel envoi ; un second envoi du formulaire montre la confirmation, jamais « Ce lien n'est plus valable » ;
  - acceptation : cadre « Bon pour accord » avec « Accepté en ligne », date, heure, nom, référence ACC- et début de l'empreinte, jamais l'adresse IP ;
  - particulier : droit de rétractation de quatorze jours et formulaire ; professionnel : rien de cela ;
  - transformation : une seule fois, par un compte autorisé à vendre ; « Établie d'après le devis n° … » ; aucun stock réservé ;
  - isolation : la page publique ne révèle rien d'autre que ce devis ; un jeton d'un autre établissement ne mène à rien ;
  - concurrence : deux acceptations en même temps n'en enregistrent qu'une ; deux transformations, une seule facture ;
  - navigateur : chaque geste de 006, 032, 045, 066 et de la page publique.
- **Marques** : « À revoir après une étude : correction S147 ».
- **Fait** : CI verte.

#### L26 · Clôtures du mois et de l'exercice, archives et attestation

- **But** : la fin de la caisse sécurisée (étape 3) : clôtures mensuelles et d'exercice avec totaux perpétuels, archives signées, attestation de l'éditeur.
- **Dépend de** : L24.
- **Entrée** : `cahier/2`, parties 6 (`clotures_periodes`, `archives_fiscales`, `attestations_editeur`) et 2 (`changements_fin_exercice`), validées.
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-facturation.md`, `app-domain-tenancy.md`, `app-http-console-et-autres.md`, `database.md`, `tests-feature-1.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 3 fichiers : `ChangerLaFinDExercice.php`, `OrganeDeLaDecision.php`, `ChangementFinExercice.php` ;
  - reçoit de L01, déjà renommés, 5 fichiers, qu'il garde ensuite tels quels : `RetirerUnTicketZNonSigne.php`, `RetirerUnTicketZNonSigneAction.php`, `TicketZNonSigneException.php`, `ChangerFinExerciceAction.php`, `2026_10_02_100016_create_changements_fin_exercice_table.php` ;
  - adapte 1 fichier : règles nouvelles (1 : `DiagnostiquerCaisseSecurisee.php`) ;
  - tests : 2 fichiers de tests existants (2 gardés avec toutes leurs assertions), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tables nouvelles `clotures_periodes`, `archives_fiscales`, `attestations_editeur` (sans `operateur_editeur_id`, que L84 ajoute à sa migration de création avec sa clé ; jusque-là, l'opérateur qui délivre s'inscrit au journal d'audit), les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** : la liste et la fiche des clôtures mensuelle et d'exercice dans 011 et 050, avec le téléchargement de l'archive signée (S147) ; l'attestation de l'établissement et son volet 2.
- **Ce que le lot écrit** :
  - clôtures du mois et de l'exercice calculées depuis le registre, avec les grands totaux perpétuels ;
  - archives signées, qui embarquent la tête des chaînes du journal d'audit ; export indépendant du moteur de base ;
  - justificatifs et duplicatas produits depuis le contenu signé ;
  - fermeture temporaire, réouverture, fermeture définitive (clôtures et archive finales), résiliation de la société ;
  - rattrapage d'une clôture d'exercice dont la date est passée ; changement légal de la date de clôture par la procédure de l'éditeur (commande `editeur:changer-fin-exercice`, écran en L84) ;
  - retrait d'un ticket Z non signé par la procédure de l'éditeur (commande `editeur:retirer-ticket-z`) ;
  - `caisse:diagnostiquer` : fuseau de la base en UTC, horloge du serveur à l'heure (NTP), clé présente, chaînes saines ;
  - l'attestation de l'éditeur par établissement, son volet 2 signé dans l'application par le propriétaire qui a validé la société par le code du courrier, ou à la main.
- **Règles appliquées** : `caisse-et-clotures.md`, « Exercice », « Fermeture, réouverture, résiliation », « Conservation et effacements », « Attestation », « Ticket Z » (troisième sous-puce) ; `comptes-et-equipe.md`, « Attestations » ; S17.
- **Calculs** : les totaux d'un mois sont la somme des clôtures du jour du mois ; les grands totaux perpétuels après une clôture sont ceux de la précédente plus ce qu'elle compte.
- **Cas de référence** : famille `cloture` (mois et exercice).
- **Tests** :
  - clôture du mois au dernier minuit du mois du calendrier de l'établissement ; clôture de l'exercice au jour civil commun de la société ;
  - exercice raccourci seulement, terminé le dernier jour d'un mois ; jamais un exercice clos touché ;
  - réouverture : même registre, mêmes séries, mêmes grands totaux ;
  - archive : sa signature vérifiée ; une archive altérée est refusée ;
  - ticket Z non produit par sa clôture : la clôture s'arrête et l'éditeur est prévenu ;
  - isolation : une archive ne contient que son établissement ;
  - concurrence : la clôture automatique et un bouton en même temps ne font qu'une clôture ;
  - navigateur : chaque geste ajouté à 011 et 050.
- **Marques** : « À revoir après une étude : S17 (point de loi) ; correction S147 ».
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.

#### L27 · Envois et relances

- **But** : envoyer devis, factures, avoirs et reçus par e-mail ; relancer les factures impayées.
- **Dépend de** : L25, L26, L08.
- **Entrée** : `cahier/2`, partie 6 (`envois_documents`), validée.
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-facturation.md`, `app-filament.md`, `app-http-console-et-autres.md`, `database.md`, `resources-public-lang.md`, `tests-browser.md`, `tests-feature-2.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 2 fichiers : `EstEnvoyeParEmail.php`, `StatutEnvoi.php` ;
  - reçoit de L01, déjà renommés, 12 fichiers, qu'il garde ensuite tels quels : `MarquerFacturesEnRetard.php`, `RelancerFacturesImpayees.php`, `EnvoyerDocumentAction.php`, `DocumentEnvoyable.php`, `NatureEnvoi.php` et 7 autres ;
  - adapte 3 fichiers : écrans refaits comme la maquette (1 : `ParametresRelances.php`) ; tables changées comme `cahier/2` (1 : `2026_10_13_100002_create_envois_documents_table.php`) ; fabriques qui passent par les actions (1 : `EnvoiDocumentFactory.php`) ;
  - tests : 12 fichiers de tests existants (12 gardés avec toutes leurs assertions), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** : 027 et 065 « Relances » (`{"v":"m","t":"prel"}`), vus par `hperrin` et `mjoseph` ; « Envoyer par e-mail » et « Relancer » sur les fiches.
- **Règles appliquées** : `emails-audit-fichiers.md`, « E-mails », « Les relances partent dans l'ordre », « Les relances automatiques ne partent qu'aux clients professionnels » ; `catalogue.md`, « Les relances automatiques ne partent qu'aux clients professionnels » et ses sous-puces ; `comptes-et-equipe.md`, « Un e-mail demandé par une personne » ; `paiements-et-avoirs.md`, « Demandes répétées » (l'envoi porte un jeton).
- **Tests** :
  - relances dans l'ordre, pas avant leur délai, une par jour au plus ;
  - particulier : relance automatique seulement si « Relancer aussi les particuliers » est coché ; jamais de pénalités ni d'indemnité de 40 € ; client comptoir jamais relancé, même par une requête forgée ;
  - limites d'envoi (L08) ;
  - un e-mail ne part que si la personne a encore le droit au moment de l'envoi ;
  - isolation : une relance ne part jamais vers un client d'un autre établissement ;
  - concurrence : deux envois au même jeton, un seul e-mail ;
  - navigateur : chaque geste de 027, 065 et des boutons d'envoi.
- **Fait** : CI verte.

#### L28 · Téléchargement des documents par période

- **But** : préparer en arrière-plan un fichier des documents d'une période, pour qui en a la case.
- **Dépend de** : L26, L18.
- **Entrée** : `cahier/2`, partie 12 (`telechargements_documents`), validée.
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-facturation.md`, `app-domain-tenancy.md`, `app-filament.md`, `app-http-console-et-autres.md`, `database.md`, `resources-public-lang.md`, `tests-browser.md`, `tests-feature-2.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 5 fichiers : `FormatDuTelechargement.php`, `OrigineDesAchats.php`, `AucunePieceDeChargeAServirException.php`, `StatutDuTelechargement.php`, `indisponible.blade.php` ;
  - reçoit de L01, déjà renommés, 13 fichiers, qu'il garde ensuite tels quels : `EffacerTelechargementsDeDocuments.php`, `TypeDeDocumentTelechargeable.php`, `ArchiveDesDocuments.php`, `ChoixDesCharges.php`, `DocumentTrouve.php` et 8 autres ;
  - adapte 6 fichiers : règles nouvelles (2 : `TelechargementDeDocuments.php`, `vos-telechargements.blade.php`) ; écrans refaits comme la maquette (3 : `TelechargerLesDocuments.php`, `TelechargerLesDocuments.php`, `VosTelechargements.php`) ; tables changées comme `cahier/2` (1 : `2026_10_14_100006_create_telechargements_documents_table.php`) ;
  - tests : 5 fichiers de tests existants (5 gardés avec toutes leurs assertions), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** :
  - 014 et 053 « Télécharger les documents » (`{"v":"m","t":"dl"}`), vus par `hperrin` et `mjoseph`, s'ils ont la case ;
  - 108 « Télécharger les documents » de la société (`{"v":"s","t":"dl"}`), vu par `nlebrun`, `shaddad`, `lfontaine`, `jmasson`, `cferrand`, `lferrand`.
- **Règles appliquées** : `emails-audit-fichiers.md`, « Téléchargement des documents par période » et ses sous-puces ; `isolation-et-lectures.md`, « Téléchargement des documents par période » ; `caisse-et-clotures.md`, « Conservation et effacements » (fichier effacé 7 jours après la demande) ; S133 (la case ne vient que du propriétaire) ; S162 (exports CSV : trace et désamorçage des formules).
- **Tests** :
  - chacun ne reçoit que les documents qu'il peut voir ; chaque téléchargement au journal d'audit ;
  - la liste se relit d'elle-même tant qu'un fichier se prépare, puis s'arrête ;
  - effacement au 7e jour, pas au 6e ;
  - une cellule qui commence par `=`, `+`, `-` ou `@` est désamorcée ;
  - isolation : un administrateur d'une sélection ne reçoit aucun document hors de sa portée ;
  - navigateur : chaque geste de 014, 053, 108.
- **Types d'activité (TA)** : le livre des recettes et le registre des achats du micro-entrepreneur, produits par PILIQI depuis ses ventes et ses achats, par période, en PDF et en tableur (TA, D12) ; l'état de la taxe de séjour vient en L31. Entrée : `emails-audit-fichiers.md` complété (TA, partie 7.2). « Attend l'écran de la maquette : livre des recettes et registre des achats dans les téléchargements (TA, partie 7.1) ».
- **Marques** : « À revoir après une étude : corrections S133, S162 ».
- **Fait** : CI verte.

#### L29 · Tableau de bord de l'établissement

- **But** : le tableau de bord de chaque établissement, son « À faire », son « À surveiller », ses chiffres clés et ses dix-neuf graphiques.
- **Dépend de** : L19, L24, L25, L27.
- **Entrée** : `cahier/2`, partie 12 (`preferences_tableau_de_bord`), validée.
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-caisse-charges-tableau.md`, `app-domain-facturation.md`, `app-domain-tenancy.md`, `app-filament.md`, `database.md`, `resources-public-lang.md`, `tests-browser.md`, `tests-feature-2.md`, `tests-unit-et-appuis.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 10 fichiers : `TypeDeGraphique.php`, `PreferencesDuTableauDeBord.php`, `PreferencesDesGraphiques.php`, `CarteDuTableauDeBord.php`, `DessinDeLEcartDesPrixDAchat.php` et 5 autres ;
  - reçoit de L01, déjà renommés, 25 fichiers, qu'il garde ensuite tels quels : `ChiffreDAffaires.php`, `Graphique.php`, `PeriodeDuTableauDeBord.php`, `SourceDesGraphiques.php`, `AchatsDuTableauDeBord.php` et 20 autres ;
  - adapte 17 fichiers : règles nouvelles (9 : `EcranDuTableauDeBord.php`, `PerimetreDesGraphiques.php`, `TableauDeBordDeLaSociete.php`, `FicheDuClient.php` et 5 autres) ; écrans refaits comme la maquette (4 : `AFaireApercu.php`, `BienvenueApercu.php`, `FacturesApercu.php`, `GraphiquesDuMagasin.php`) ; tables changées comme `cahier/2` (1 : `2026_10_14_100009_create_preferences_tableau_de_bord_table.php`) ; montants en centimes (2 : `CalculDesSeries.php`, `EcritureDesEcarts.php`) ; renvois aux fichiers retirés ou remplacés (2 : `ClientDuCabinetResource.php`, `GrilleDesGraphiques.php`) ;
  - retire 2 fichiers, ce que `cabinets.md` condamne (ni le cabinet ni l'expert-comptable déclaré ne voient les graphiques ni les chiffres clés de leur client) : `GraphiquesDuClient.php`, `graphiques-du-client.blade.php` ;
  - tests : 33 fichiers de tests existants (28 gardés avec toutes leurs assertions, 5 adaptés comme le dit leur ligne, jamais affaiblis), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** : 001, 028 et 040 « Tableau de bord » (`{"v":"m","t":"dash"}`), vus par `hperrin`, `tgirard`, `mjoseph`.
- **Ce que le lot écrit** : au-dessus, les nouveautés de la maquette (Aujourd'hui avec le TTC en premier, raccourcis, dernières ventes, stock à surveiller) ; puis les quatre chiffres clés du mois, les filtres, « À faire » et « À surveiller » avec toutes leurs entrées, les dix-neuf graphiques (S153).
- **Règles appliquées** : `tableau-de-bord.md` en entier ; `isolation-et-lectures.md`, « Chiffres clés et graphiques du tableau de bord » ; S93 ; S153 ; S155 ; Q3 (ni le cabinet ni l'expert-comptable déclaré ne voient de graphiques).
- **Calculs** : chiffre d'affaires net des avoirs, en HT avec le TTC à côté, par somme des montants enregistrés en centimes.
- **Tests** :
  - chaque entrée de « À faire » et de « À surveiller », pour chaque rôle ; un clic mène à la fiche ou à la liste filtrée exacte ;
  - le propriétaire n'a les ventes qu'à surveiller ; le vendeur voit « Mes ventes » ;
  - graphiques : visibles seulement avec la case « voir les graphiques » ; choisir un mois, déplier, replier, ouvrir « Voir les chiffres », changer de forme : zéro requête ; changer la période ou l'établissement : appel au serveur, qui retient le choix du compte (protocole, point 8) et que le compte rendu du lot nomme ; changer l'ordre ou retirer un graphique : préférence retenue ;
  - isolation : aucun chiffre d'un autre établissement ; montants agrégés seulement là où la lecture permise le dit ;
  - navigateur : chaque geste de 001, 028, 040.
- **Types d'activité (TA)** : les ventes du propriétaire qui vend comptent au tableau « Vendeurs » (TA, partie 6.4). Entrée : `tableau-de-bord.md` réécrit (TA, partie 7.2).
- **Marques** : « À revoir après une étude : S93 ; corrections S153, S155 ; anciennes maquettes n° 15, 16 et 22 ».
- **Fait** : CI verte.

#### L30 · Restauration

- **But** : la case « Restauration » d'un établissement : « Sur place » ou « À emporter » sur chaque vente, deux taux par article (TA, D4).
- **Dépend de** : L17, L24.
- **Entrée** : TA, D4 et parties 3.2 et 7.2, reporté dans `prix-et-tva.md` et `catalogue.md` (deux taux en restauration) ; `cahier/2`, partie 5 (`produits`, `taux_a_emporter`) et partie 6 (`mode_consommation` des lignes de ticket et de facture), complétées d'après TA, partie 7.3, et validées.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L30) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : le choix « Sur place / À emporter » sur l'écran de la caisse et dans « Créer Facture » d'un établissement « Restauration » ; les deux taux sur la fiche d'un article et dans « Nouvel article fabriqué » (L17). Aucun n'est encore dans la maquette.
- **Tables** : `produits` et les lignes de ticket et de facture, colonnes de TA, partie 7.3 (portée établissement).
- **Ce que le lot écrit** :
  - dans un établissement « Restauration », chaque ticket et chaque facture porte « Sur place » ou « À emporter » ;
  - chaque article d'un tel établissement a deux taux ; PILIQI propose 10 % sur place pour tout plat et toute boisson sans alcool, 20 % pour toute boisson alcoolisée ; à emporter, 10 % pour un plat ou une boisson à consommer tout de suite, 5,5 % pour un produit alimentaire qui se conserve, 20 % pour l'alcool ; la société les confirme ;
  - la ligne prend le taux du choix fait sur la vente, puis se calcule par L16.
- **Gardes en base** : `mode_consommation` exigé dans un établissement « Restauration », refusé ailleurs (TA, partie 7.3).
- **Règles appliquées** : TA, D4, une fois reporté ; `prix-et-tva.md`, « Calcul d'une vente ».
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
- **Marques** : « Attend l'écran de la maquette : choix « Sur place / À emporter » à la caisse et dans « Créer Facture », deux taux sur la fiche d'un article (TA, partie 7.1) ».
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.

#### L31 · Hébergement et taxe de séjour

- **But** : la case « Hébergement » d'un établissement : les nuitées et la taxe de séjour au réel, avec ses tarifs, ses états et ses reversements (TA, D5).
- **Dépend de** : L30, L21, L24, L28.
- **Entrée** : TA, D5 et partie 7.2, reporté dans `documents-de-vente.md` (ligne de taxe de séjour), `caisse-et-clotures.md` (taxe de séjour montrée à part dans la clôture) et `emails-audit-fichiers.md` (état de la taxe de séjour dans les téléchargements) ; les autorisations de saisir les tarifs et de reverser, écrites dans `comptes-et-equipe.md` avec ce report ; `cahier/2`, partie 6, complétée de `tarifs_taxe_sejour`, `taxes_sejour` et `etats_taxe_sejour` (TA, partie 7.3), et validée.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L31) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : « Taxe de séjour » de l'établissement (tarifs par catégorie et par période, taxe collectée par jour, états et reversements) ; la nuitée dans 067 « Créer Facture ». Aucun n'est encore dans la maquette.
- **Tables** : `tarifs_taxe_sejour`, `taxes_sejour`, `etats_taxe_sejour` (portée établissement).
- **Ce que le lot écrit** :
  - la nuitée, au taux de 10 % ; le petit-déjeuner suit la restauration (L30) ;
  - la taxe de séjour au réel : le tarif voté par la commune ou l'intercommunalité pour la catégorie de l'établissement, additionnels compris, par personne et par nuit ; une ligne « Taxe de séjour » à part sur chaque facture ou ticket d'hébergement, hors TVA et hors chiffre d'affaires, calculée sur les personnes non exonérées, chaque exonération avec son motif (mineurs, saisonniers employés dans la commune, hébergement d'urgence ou relogement temporaire, loyer sous le montant fixé par la commune) ;
  - au forfait : rien sur la facture, la taxe est une charge de l'établissement (L34) ;
  - l'état de la période, son total et son reversement, avec la date et la référence ;
  - la fiche individuelle de police reste hors de PILIQI, limite dite à la création d'un établissement « Hébergement ».
- **Gardes en base** : les périodes d'un tarif ne se chevauchent pas dans une catégorie ; une taxe de séjour désigne une facture ou un ticket de son établissement par une clé composée, et son état par (`etablissement_id`, `etat_id`) ; un état reversé ne change plus.
- **Règles appliquées** : TA, D5, une fois reporté ; `caisse-et-clotures.md`, « Contenu d'une clôture » ; `prix-et-tva.md`, « Calcul d'une vente ».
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
- **Marques** : « Attend l'écran de la maquette : « Taxe de séjour » et la nuitée dans « Créer Facture » (TA, partie 7.1) ».
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse et par le relecteur de l'isolation.

#### L32 · Chantiers

- **But** : la case « Chantiers » d'un établissement : chantiers, factures de situation, retenue de garantie, autoliquidation de la sous-traitance, taux des travaux dans les logements, assurance obligatoire (TA, D6).
- **Dépend de** : L21, L22, L25, L27.
- **Entrée** : TA, D6 et partie 7.2, reporté dans `documents-de-vente.md` (situations, retenue de garantie, mention de certification du client, assurance obligatoire), `paiements-et-avoirs.md` (encaissement de la retenue de garantie) et `prix-et-tva.md` (autoliquidation de la sous-traitance, taux de 10 % et 5,5 % des travaux) ; ce qui se passe au-delà du devis initial (avenant, travaux supplémentaires), écrit dans `documents-de-vente.md` ; le texte exact de la mention de certification, recopié sur le modèle publié par l'administration (TA, D6, « Reste incertain ») ; `cahier/2`, partie 6, complétée de `chantiers`, `retenues_garantie` et des colonnes de chantier de `factures` (TA, partie 7.3), et validée.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L32) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : « Chantiers » (liste, fiche avec son devis, ses situations et ses retenues à encaisser) ; « Nouvelle situation » ; dans 067 « Créer Facture » et 066 « Créer Devis », l'autoliquidation, la retenue de garantie, la mention de certification du client et les mentions d'assurance. Aucun n'est encore dans la maquette.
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
- **Règles appliquées** : TA, D6, une fois reporté ; `documents-de-vente.md`, « Documents de vente » ; `paiements-et-avoirs.md`, « Paiements et avoirs » ; S19, S20.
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
- **Marques** : « Attend l'écran de la maquette : « Chantiers », « Nouvelle situation », et les lignes et mentions nouvelles de « Créer Facture » et « Créer Devis » (TA, partie 7.1) ».
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse et par le relecteur de l'isolation.

#### L33 · Location et dépôts de garantie

- **But** : la case « Location » d'un établissement : les contrats de location à durée et les dépôts de garantie reçus, rendus et gardés (TA, partie 3.2).
- **Dépend de** : L13, L22, L24.
- **Entrée** : TA, parties 3.2 et 7.2, reporté dans `paiements-et-avoirs.md` (un dépôt de garantie n'est ni une vente ni le paiement d'une facture), `caisse-et-clotures.md` (dépôts de garantie montrés à part dans la clôture) et `prix-et-tva.md` (la part gardée pour un dommage traitée comme une indemnité) ; `cahier/2`, partie 6, complétée de `depots_garantie` (TA, partie 7.3) et de la table des contrats de location à durée, que TA, partie 7.3, ne décrit pas, et validée.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L33) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : « Dépôts de garantie » (reçus, rendus, gardés) et le contrat de location. Aucun n'est encore dans la maquette.
- **Tables** : `depots_garantie` et la table des contrats (portée établissement).
- **Ce que le lot écrit** :
  - le dépôt reçu, rendu en tout ou en partie, ou gardé avec son motif ; hors chiffre d'affaires et hors TVA ;
  - la part gardée pour un dommage se traite comme une indemnité, comme le dit la règle reportée en entrée ;
  - le mouvement de caisse de chaque dépôt reçu ou rendu en espèces, par une clé composée (`etablissement_id`, …) ;
  - la location d'un logement nu, exonérée par son motif (TA, D7 ; L21).
- **Gardes en base** : un dépôt désigne son client par (`etablissement_id`, `client_id`) ; le rendu et le gardé ne dépassent jamais le reçu ; un dépôt soldé ne change plus.
- **Règles appliquées** : TA, partie 3.2, une fois reporté ; `caisse-et-clotures.md`, « Contenu d'une clôture ».
- **Calculs** : un dépôt de 50 000 reçu puis rendu : aucun chiffre d'affaires, aucune TVA ; 50 000 reçus, 38 000 rendus, 12 000 gardés pour un dommage.
- **Tests** :
  - rendu plus gardé au-delà du reçu refusé par la base ; un dépôt soldé ne se modifie plus ;
  - la clôture montre les dépôts à part et ne les compte pas dans les ventes ;
  - la case « Location » absente : aucun dépôt ;
  - isolation : un dépôt d'un établissement n'existe pas pour un autre ; un client d'un autre établissement refusé par la clé composée ;
  - concurrence : deux rendus du même dépôt en même temps ne dépassent jamais le reçu ;
  - navigateur : chaque geste de « Dépôts de garantie » et du contrat ; filtrer les dépôts déjà chargés (zéro requête).
- **Vérification de l'isolation** : les tables nouvelles et leurs clés composées.
- **Marques** : « Attend l'écran de la maquette : « Dépôts de garantie » et le contrat de location (TA, partie 7.1) ».
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.

#### CT1 · Campagne de tests initiale

- **But** : la campagne de l'étape « 1 bis », sur tout ce que L01 à L33 ont construit.
- **Dépend de** : L33.
- **Code existant** : aucun fichier de `cahier/8-reprise-du-code-existant/` n'est à la campagne ; elle relance les tests des lots faits, tests existants compris, tels que les décrivent leurs fichiers de `cahier/7-tests-de-piliqi/tests-existants/`.
- **Ce que la campagne fait** :
  - un environnement isolé, recréé au commit testé ;
  - des sociétés fictives : par société un propriétaire qui vend dans un établissement où il a coché « Je vends moi-même ici » et pas dans un autre, au moins un administrateur sans vente et un administrateur autorisé à vendre dans deux établissements ; par établissement au moins un responsable et deux vendeurs, dont une même personne avec un compte dans deux établissements ;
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
- **Entrée** : `cahier/2`, parties 10 (`types_de_charge_de_la_societe`, `charges`, `lignes_de_charge`, `pieces_de_charge`) et 12 (`actions_traitees_de_la_societe`), validées, au niveau société, établissement facultatif, et lien (S154).
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-caisse-charges-tableau.md`, `app-domain-tenancy.md`, `app-filament.md`, `database.md`, `resources-public-lang.md`, `tests-browser.md`, `tests-feature-1.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 18 fichiers : `GererLesTypesDeChargeAction.php`, `EtatDeLaCharge.php`, `FormatDeLEtat.php`, `NatureDeCharge.php`, `OrigineDeLaCharge.php` et 13 autres ;
  - reçoit de L01, déjà renommés, 26 fichiers, qu'il garde ensuite tels quels : `CorrigerUneChargeAction.php`, `DeposerUneChargeAction.php`, `RenvoyerUneChargeAction.php`, `SaisirUneChargeAction.php`, `SupprimerUneChargeAction.php` et 21 autres ;
  - adapte 9 fichiers : règles nouvelles (5 : `Charge.php`, `ChargesDeLaSociete.php`, `charges.css`, `charges.css` et 1 autre) ; écrans refaits comme la maquette (3 : `ChargesDuMagasin.php`, `PageDesCharges.php`, `Charges.php`) ; tables changées comme `cahier/2` (1 : `2026_10_15_100002_create_charges_table.php`) ; montants en centimes (1 : `PageDesCharges.php`) ;
  - tests : 11 fichiers de tests existants (11 gardés avec toutes leurs assertions), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** :
  - 080 « Charges » (`{"v":"fin","t":"charges"}`), vu par `jmorel`, `srenaud`, `nlebrun`, `shaddad`, `lfontaine`, `jmasson`, `cferrand`, `lferrand` ;
  - 002 et 041 « Charges de l'établissement » (`{"v":"m","t":"charges"}`), vus par `hperrin` et `mjoseph` ;
  - la fenêtre « Ajouter une charge » ; le téléchargement de l'état des charges (PDF et Excel, modèle E3).
- **Tables** : charges, leurs lignes par taux, leurs pièces, types de charge de la société (portée société, établissement facultatif par clé composée).
- **Modèles, policies, autorisations** : `Charge`, `LigneDeCharge`, `TypeDeCharge` (`BelongsToSociete`) ; « Charges : ajouter » (famille commune, jamais au vendeur ni à l'observateur) ; « Charges : voir, ajouter, saisir et valider » (cabinet lié et expert-comptable déclaré, L49 et L50).
- **Règles appliquées** : `charges-et-tva.md`, « Données et droits », « Page des charges », « Fenêtre « Ajouter une charge » », « Circuit d'une charge », « « À faire » », « Propositions, que le comptable corrige toujours », « Téléchargement de l'état des charges » ; `comptes-et-equipe.md`, « « Charges : ajouter » » ; `isolation-et-lectures.md`, « Charges de la société » ; S18 (TVA non récupérable) ; S94 ; S95 ; S154.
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
  - concurrence : deux validations de la même charge en même temps n'en font qu'une ;
  - société suspendue, résiliée, révoquée ou close (règles G du 09/12/2026 ; `charges_societe_active`, ajouté au troisième contrôle du plan comptable) : l'ajout, la validation, le renvoi, la correction et l'avoir d'un fournisseur refusés en base, par tout compte, cabinet lié compris ; permis après la levée de la suspension ; une charge d'un établissement fermé ou cédé d'une société active permise ;
  - navigateur : chaque geste de 080, 002, 041 et de la fenêtre ; cliquer une case du tableau filtre la liste déjà chargée (zéro requête) ; changer de mois quand la liste est déjà chargée (zéro requête).
- **Types d'activité (TA)** : une charge se marque « mixte » ; sa TVA déductible proposée applique le prorata de l'année précédente (TA, D3) ; les charges existent dans tout établissement, cabinet compris (TA, partie 7.2). Calcul : prorata 60 % ; électricité 24 000 TTC à 20 %, TVA 4 000, déductible proposée 2 400. Entrée : `charges-et-tva.md` complété. Tests : prorata de 0 %, 60 % et 100 % ; une charge non mixte garde toute sa TVA déductible proposée.
- **Marques** : « À revoir après une étude : S82, S94, S95 ; correction S154 ; S18 (point de loi) ; anciennes maquettes n° 2 (carburant), n° 4 (deux marques par charge, notes de frais, « À rembourser ») et n° 12 ».
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.

#### L35 · TVA de la société

- **But** : la TVA de chaque période, réelle et estimée, son report, le crédit de départ, et la page TVA.
- **Dépend de** : L34.
- **Entrée** : `cahier/2`, partie 10 (`credits_de_tva`, `remboursements_credit_tva`, `ca3_societe`), validée.
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-caisse-charges-tableau.md`, `database.md`, `resources-public-lang.md`, `tests-browser.md`, `tests-feature-1.md`, `tests-unit-et-appuis.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 16 fichiers : `ConfirmerUnCreditDeTvaAction.php`, `CorrigerUnCreditDeTvaAction.php`, `DeclarerUnCreditDeTvaAction.php`, `ModifierUnCreditDeTvaAction.php`, `VerifierLeSeuilDuTrimestrielAction.php` et 11 autres ;
  - reçoit de L01, déjà renommés, 6 fichiers, qu'il garde ensuite tels quels : `LectureDeLaTva.php`, `CreditsDeTva.php`, `MessagesDuCreditDeTva.php`, `SeuilDuTrimestriel.php`, `TvaDeLaPeriode.php` et 1 autre ;
  - adapte 1 fichier : règles nouvelles (1 : `message-du-credit.blade.php`) ;
  - tests : 5 fichiers de tests existants (5 gardés avec toutes leurs assertions), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tables nouvelles `remboursements_credit_tva` et `ca3_societe`, l'écran 081, qu'aucune ligne de `cahier/8` ne cite, les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** : 081 « TVA » (`{"v":"fin","t":"tva"}`), vu par `jmorel`, `srenaud`, `nlebrun`, `shaddad`, `lfontaine`, `jmasson`, `cferrand` ; le bloc du crédit de TVA sur cette page (S97) ; le message de la TVA au tableau de bord de la société.
- **Ce que le lot écrit** : `TvaDeLaPeriode`, la seule fonction qui donne la TVA d'une période à tous les écrans (S98) : l'estimation tant que la période n'est pas déclarée, puis le montant de la déclaration déposée, avec l'écart ; la chaîne du report du crédit ; le crédit de départ ; la demande de remboursement d'un crédit, née de la ligne 26 de sa déclaration, qui la suit à même ligne 26 et s'annule, sa décision gardée en historique, quand la ligne 26 change (corrections 4c et 4d du plan comptable), et la décision du service des impôts sur elle (`remboursement_credit_tva.noter_decision`, correction 4b du plan comptable), qui dit la période dont la CA3 reprend sur sa ligne 22 la part refusée en la forme (`report_periode`, correction 4d) ; le message de la TVA.
- **Règles appliquées** : `tva-exigible-et-regimes.md`, « TVA d'une période », « Répartition des encaissements », « Régime de TVA daté » ; `charges-et-tva.md`, « Report du crédit de TVA », « Crédit de TVA de départ », « Message de la TVA », « Tableau de bord et page des charges » ; `isolation-et-lectures.md`, « Déclarations du crédit de TVA de la société » ; S16 (arrondi à l'euro ligne par ligne sur la CA3 seulement) ; S19 (services exigibles à l'encaissement) ; S81 ; Q5 (la période de l'arrivée est estimée en partie).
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
  - isolation : la TVA d'une société ne compte jamais une ligne d'une autre ; un administrateur d'une sélection ne voit pas la page (S81) ;
  - navigateur : chaque geste de 081 ; « Voir les chiffres » et choisir un mois déjà chargé (zéro requête) ;
  - CA3 notées (`ca3_societe`, troisième contrôle, B1 ; plan, module 10) : `ca3.noter` et `ca3.corriger`, avec la double authentification et un jeton, au journal d'audit ; la note que nulle autre ne remplace déclare la période (`TvaDeLaPeriode`) et ancre la chaîne du crédit par sa ligne 27 ; la ligne 26 (remboursement demandé) se note comme la ligne 27, hors de la chaîne (colonne `ligne_26`, quatrième contrôle, D3 et Q1) ; une ligne 26 positive écrit sa demande de remboursement dans la transaction de la note, une correction de même ligne 26 la fait suivre, et une correction dont la ligne 26 change l'annule, avec sa décision si elle en a une, gardées en historique, puis en écrit une nouvelle, sans décision, quand la nouvelle ligne 26 est positive (corrections 4c et 4d du plan comptable) ; `credits_de_tva` ne garde que les crédits de départ ; permis : le propriétaire et l'expert-comptable déclaré qui voit la TVA, d'une société sans cabinet lié, une CA3 mensuelle sur un mois civil, trimestrielle sur un trimestre civil, une CA12A sur l'année, la CA12 de 2026, du 01/01/2026, ou du jour de la création de la société lu au répertoire Sirene (`societes.date_creation`, L09) s'il tombe en 2026, au 31/12/2026, ou à la veille du régime qui la suit s'il prend effet en 2026 (correction 4b du plan comptable ; `tva-exigible-et-regimes.md`, « Fin du régime simplifié ») : une société ancienne dont le premier exercice dans PILIQI s'ouvre le 15/03/2026, du 01/01/2026 permise, du 15/03/2026 refusée ; une société créée le 15/03/2026, du 15/03/2026 permise, du 14/03/2026 et du 16/03/2026 refusées ; une société sans date de création au répertoire, du 01/01/2026 permise, du 02/01/2026 refusée ; un régime daté du 01/10/2026, jusqu'au 30/09/2026 permise, jusqu'au 01/10/2026 refusée ; une CA12 qui finit en 2027, refusée en base ; une CA12E d'un exercice ouvert en 2026 et clos entre janvier et novembre 2027 (du 01/01/2026 au 31/03/2027 permise ; du 31/12/2025 refusée : quatrième contrôle, D6), une ligne 26 et une ligne 27 toutes deux non nulles ; refusés en base : une modification, un effacement, une seconde première note, deux corrections de la même note, une correction d'un autre formulaire ou d'une autre période ou sans motif, une ligne 27 et une TVA nette due toutes deux non nulles, une ligne 26 et une TVA nette due toutes deux non nulles, une ligne 26 négative, un montant qui n'est pas en euros entiers (100 centimes permis, 150 refusés, ligne 26 comprise), des acomptes sur une CA3, une date de dépôt le dernier jour de la période (refusée) ou le lendemain (permise), après le jour de la note, un accusé sans empreinte ou vide, un formulaire que le régime ne prévoit pas, une société sans établissement dans un territoire de la TVA, une note dans une société suspendue, résiliée, révoquée ou close (même pour une période antérieure), par un administrateur, un comptable, un vendeur, un compte d'un cabinet, ou dans une société qui a un cabinet lié, dont le cabinet télétransmet la CA3, que PILIQI copie à l'accusé (colonnes et tâche de la copie en L60 ; `charges-et-tva.md`) ; après la levée d'une suspension (règle réécrite le 09/12/2026, correction 4b du plan comptable), la note, même avec un cabinet lié, d'une période finie avant la levée que la société a déjà déclarée hors de PILIQI et qui n'a dans PILIQI ni CA3 déposée, ni note, ni copie, une transmission rejetée ne comptant pas comme une CA3 déposée, et la TVA des périodes qui suivent une période finie avant la levée encore ni déclarée dans PILIQI ni notée, jusqu'à la première déclarée ou notée, dont la ligne 27 ancre de nouveau la chaîne, estimation sans crédit reporté (correction 4c du plan comptable), en L83, qui crée `suspensions_societe` ; isolation : une note d'une autre société absente de LP-64, sa correction refusée (clé composée) ; concurrence (groupe `concurrence`) : deux corrections de la même note, une seule passe ; deux premières notes de la même période, une seule passe ; navigateur : noter, corriger, voir l'accusé.
  - décision sur un remboursement (`remboursements_credit_tva`, correction 4b du plan comptable ; `charges-et-tva.md`, « Report du crédit de TVA » ; plan, module 10) : `remboursement_credit_tva.noter_decision`, par le propriétaire ou l'expert-comptable déclaré qui voit la TVA, avec la double authentification et un jeton, au journal d'audit ; une demande de 1 000,00 €, née de la ligne 26 de la CA3 de janvier notée le 12/02 (corrections 4c et 4d du plan comptable : la demande naît de la ligne 26 positive de sa déclaration, note ou copie, une et une seule par déclaration, du même montant, et la suit tant que la ligne 26 ne change pas ; à une correction de 800 €, elle devient annulee, son montant gardé, et une nouvelle demande de 800,00 € naît ; à 0, annulee sans nouvelle demande, une décision sur elle refusée ; de nouveau à 1 000 €, une troisième demande, de 1 000,00 € ; après une décision, une correction de même ligne 26 permise, la demande la suit avec sa décision ; une correction d'une autre ligne 26 permise (le refus de la correction 4c retiré) : l'ancienne demande et sa décision restent lisibles, annulees, et la nouvelle n'a pas de décision ; refusées en base : une note de ligne 26 positive sans demande, une demande d'un autre montant, d'une autre période ou d'une déclaration remplacée, une seconde demande de la même déclaration, une seconde demande non annulee de la même période, une demande annulee changée, le montant d'une demande changé ; le geste `remboursement_credit_tva.demander` retiré), versée en entier (accordee), en partie (400,00 versés, 200,00 imputés sur `44551`, 300,00 refusés en la forme et 100,00 au fond : accordee_en_partie), refusée en entier en la forme ou au fond (refusee) : chacune permise ; une somme des parts de 999,99 € ou de 1 000,01 € refusée, de 1 000,00 € permise ; refusés en base : une part négative, un état qui ne suit pas ses montants, une part imputée sans compte de dette ou un compte de dette sans part imputée, un compte hors de `444`, `44551` et `447`, une décision sans l'une de ses parts ou sans son auteur, datée la veille de la demande (le jour de la demande permis) ou le lendemain du jour de la note (le jour même permis), changée ou notée deux fois, la demande changée hors du suivi de sa déclaration ; une décision dans une société suspendue, résiliée, révoquée ou close, ou par un administrateur, un comptable ou un compte d'un cabinet, refusée ; période du report (règle écrite le 09/12/2026, correction 4d du plan comptable ; les tests de la correction 4c, qui suivaient l'instant de la note, ses limites à 9 h 59 min 59 s et à 10 h 00 min 01 s comprises, remplacés) : la décision dit la période dont la CA3 reprend sur sa ligne 22 la part refusée en la forme (`report_periode`), exigée quand cette part est positive, refusée quand elle est nulle ; permises : une période déjà notée, dont la ligne 27 la comprend, sa note gardant les montants tapés, ou une période pas encore déclarée, dont la CA3 que PILIQI prépare la reprend ; refusées en base (`remboursements_credit_tva_decision_une_seule_fois`) : une période copiée, une période qui ne commence pas après celle de la demande (2026-01 refusée, 2026-02 permise), une période qui n'ouvre pas une déclaration du régime (au trimestriel, 2026-05 refusée, 2026-04 permise), et, depuis L37, une période notée dont l'écriture de liquidation est déjà générée ; l'écran propose d'office la première période pas encore déclarée après celle de la demande (avril quand février et mars sont notés) ; 300,00 € refusés en la forme par une décision datée du 15/03 : mars noté le 18/04 avec sa ligne 27 tapée avec les 300 € (1 300 €), la décision notée le 20/04 avec la période mars : la ligne 22 de mars porte les 300 € dès la note de la décision, sans écart, et avril ne les porte pas, sa ligne 22 étant la ligne 27 de mars ; la même décision notée le 16/03 avec la période mars, pas encore déclarée : la TVA de mars les porte sur sa ligne 22 ; mai ne les porte jamais : une seule fois ; l'instant de la note ne choisit aucune CA3, et une CA3 déjà déposée, notée ou copiée ne change jamais ; avec un cabinet lié, la CA3 que le cabinet prépare pour la période et sa préparation qui revient à reprendre, en L60 ; l'écriture de la décision datée du 15/03, la même quelle que soit la période choisie ; une demande de 500 € sous le seuil de 760 €, refusée en entier en la forme, revient de même sur la période choisie ; la part refusée au fond ne revient jamais ; une demande annulee après sa décision : sa part refusée en la forme ne revient plus sur aucune ligne 22 ; isolation : la demande d'une autre société introuvable, un `decision_par` d'une autre société refusé en base (clé composée), une copie ou une note de mars dans une autre société ne change rien au choix de mars ; concurrence (groupe `concurrence`) : deux décisions de la même demande, une seule passe ; navigateur : noter la décision, avec la période du report proposée d'office, son choix et son refus.
- **Types d'activité (TA)** : les cinq régimes de TA, D3 : au régime simplifié agricole, une déclaration annuelle et des acomptes ; à « Aucune TVA à déclarer », aucune déclaration ; au remboursement forfaitaire agricole, la liste des ventes à des assujettis ; le prorata de déduction de la société mixte (`prorata_deduction`), calculé chaque année depuis les ventes enregistrées de tous ses établissements, filtrées par `societe_id`, appliqué l'année suivante, puis montré définitif en fin d'année et confirmé par le cabinet lié ou l'expert-comptable déclaré. Calcul : 6 000 000 HT taxés et 4 000 000 HT exonérés : prorata 60 %. Entrée : `charges-et-tva.md` et `cahier/2`, partie 10, complétés (TA, partie 7.3). Tests : prorata aux bornes, 0 % et 100 % ; une année sans vente ; une société d'un autre régime n'a pas de prorata.
- **Marques** : « À revoir après une étude : S81, S96, S97, S98, S99, S100, S101 ; S15, S16, S18, S19 (points de loi) ; anciennes maquettes n° 1 ».
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.

#### L36 · Accueil, ventes, achats et trésorerie de la société

- **But** : l'accueil de l'espace de la société et ses vues d'ensemble.
- **Dépend de** : L29, L35.
- **Entrée** : `cahier/2`, partie 12, validée ; la règle de la trésorerie et d'« Aujourd'hui », nouveautés sans règle (`CONTRADICTIONS.md`, partie 8), écrite dans `tableau-de-bord.md`.
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-facturation.md`, `app-domain-tenancy.md`, `app-filament.md`, `resources-public-lang.md`, `tests-feature-2.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - reçoit de L01, déjà renommés, 2 fichiers, qu'il garde ensuite tels quels : `FacturesAEncaisserDeLaSociete.php`, `tableau-de-bord.blade.php` ;
  - adapte 2 fichiers : règles nouvelles (2 : `ChosesAFaireDeLaSociete.php`, `TableauDeBord.php`) ; écrans refaits comme la maquette (1 : `TableauDeBord.php`) ;
  - tests : 3 fichiers de tests existants (3 gardés avec toutes leurs assertions), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les écrans 082, 086, 087, qu'aucune ligne de `cahier/8` ne cite, les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** :
  - 075 « Bonjour » (`{"v":"acc"}`), vu par `jmorel`, `srenaud`, `drak`, `nlebrun`, `shaddad`, `lfontaine`, `hperrin`, `tgirard`, `jmasson`, `cferrand`, `lferrand`, `mjoseph`, chacun selon ses droits ;
  - 086 « Ventes » (`{"v":"ventes"}`) et 087 « Achats et dépenses » (`{"v":"achats"}`), vus par `jmorel`, `srenaud`, `drak` ;
  - 082 « Trésorerie » (`{"v":"fin","t":"treso"}`), vu par `jmorel`, `srenaud`, `drak`, `nlebrun`, `shaddad`, `lfontaine`, `jmasson`, `cferrand`.
- **Ce que le lot écrit** : chiffres clés et graphiques de la société, établissement par établissement, sans nom de client ; « À faire » de la société ; rapports exportables (étape 6 ; module 11 de la maquette, seconde partie) : chiffre d'affaires, marges, TVA, meilleurs produits, stock (dont « Stock à une date », au coût moyen pondéré) et impayés, sur la période et les établissements choisis, par les mêmes lectures que l'écran, en PDF et en XLSX (S112), formules désamorcées, chaque export au journal d'audit ; aucun pour un compte d'un cabinet ni pour l'expert-comptable déclaré (LP-65).
- **Règles appliquées** : `tableau-de-bord.md`, « Dans l'espace d'administration », « Le tableau de bord montre aussi, à qui voit les avoirs », « Graphiques du tableau de bord » ; `isolation-et-lectures.md`, « Chiffres clés et graphiques du tableau de bord », « Espace d'administration » ; S81 ; S112 ; Q3.
- **Tests** :
  - chaque compte ne voit que les établissements de sa portée ;
  - les montants additionnent les montants enregistrés, jamais une TVA recalculée ;
  - export : mêmes requêtes que l'écran, formules désamorcées ;
  - isolation : aucun chiffre d'une autre société ;
  - navigateur : chaque geste de 075, 086, 087, 082 ; choisir un mois, déplier : zéro requête.
- **Types d'activité (TA)** : 086 « Ventes » et 087 « Achats et dépenses » deviennent un résumé de tous les établissements de la portée du compte, chaque ligne menant au document dans son établissement ; les recettes arrivées par la banque sans document PILIQI restent dans « Recettes » ; `jmorel`, `srenaud` et `drak` ont chacun leur établissement (TA, partie 4). « Attend l'écran de la maquette : 086 et 087 en résumé des établissements, et ces trois comptes avec leurs établissements (TA, partie 7.1) ».
- **Marques** : « À revoir après une étude : S81, S112 ; anciennes maquettes n° 3 (trésorerie), n° 12 (« À payer »), n° 15, n° 16, n° 22 ».
- **Fait** : CI verte.

#### L37 · Écritures de la société et export comptable

- **But** : l'étape 5 côté société : les écritures générées depuis chaque document et chaque événement, les journaux par établissement et de la société, le plan de comptes de la société, le grand livre, la balance et l'export des écritures de gestion au format du FEC, produit et téléchargé par le propriétaire ou l'expert-comptable déclaré (S76). La comptabilité générale de la société (décision de l'éditeur du 9 décembre 2026) se code ensuite, avec les lots du cabinet qui ont le même sujet (L53, L55, L57 à L62, L64 à L67, « Part de la société ») : ce lot n'en écrit que les écritures générées.
- **Dépend de** : L26, L34, L35.
- **Entrée** : le module 11 de la maquette, seconde partie (`PLAN-BASE-DANS-LE-NAVIGATEUR.md`, ajoutée et corrigée le 9 décembre 2026), fini, son étude de complétude écrite (`en-cours/etude-module-11.md`), ses images acceptées : les écritures générées se calculent depuis les montants enregistrés des documents, à chaque lecture et à chaque export, sans table (décision D20) ; le plan de comptes est le PCG du 1er janvier 2026 et les subdivisions écrites de PILIQI, sans personnalisation à la mise en production (`PLAN-BASE-DANS-LE-NAVIGATEUR.md`, partie 5, QE8) ; `cahier/4`, CS1.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L37) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : l'export comptable dans 108 « Télécharger les documents », avec le rapport de son contrôle ; « Journaux et écritures » de l'espace de la société, avec le filtre par établissement et ses vues « Grand livre » et « Balance ».
- **Ce que le lot écrit** :
  - `base/calculs/ecritures.js` et son équivalent dans PILIQI : l'écriture de chaque ligne de l'inventaire du module 11 que les lots déjà faits permettent (facture, ticket, acompte, avoir, bon d'avoir, encaissement de chaque mode, contre-passation, utilisation d'un crédit resté au client, débours, taxe de séjour, TGCA, retenue et dépôt de garantie, ligne marquée « Cession d'un bien d'investissement de la société » en `757` (PCG, art. 1214-46 ; la facture du cas 28), facture d'achat, avoir fournisseur, charge et sa correction, régularisation du prorata définitif, TVA collectée sur un cadeau au-delà du seuil) ; les lots qui viennent après ajoutent les leurs : L42 à L44 (livre de police, cas 22 à 24), L57 (banque et remise d'espèces, cas 2, 18, et le versement du cas 14), L60 (CA3, cas 17), L78 (TVA à reverser, cas 25), L82 (paiement en ligne, cas 14) ;
  - les journaux `VT`, `AC` et de caisse par mode (`CA-ESP`, `CA-CB`, `CA-CHQ`, `CA-VIR`, `CA-TR`, `CA-DG`, `CA-EL`) de chaque établissement, suffixés de son code, et `CH` de la société ; aucun journal de banque dans ce lot (L57) ;
  - la TVA d'une prestation dont l'exigibilité suit l'encaissement en `44585…` (« TVA collectée en attente d'encaissement », subdivision de `4458` ; jamais `44588`, la terminaison 8 de la classe 4 étant réservée aux produits à recevoir et charges à payer, PCG art. 1131-3), chaque événement de la répartition des encaissements en déplaçant vers `44571…`, ou en ramenant, exactement la variation de TVA exigible qu'il a gardée (`tva-exigible-et-regimes.md`, « Répartition des encaissements ») ;
  - les dates : `EcritureDate` la date de l'événement ; `ValidDate` celle de l'inscription ; chaque mois figé d'office à la fin du mois suivant, au calendrier du siège ; un événement inscrit après le figement de son mois daté du premier jour de la première période non figée, avec « survenu le … » (PCG, art. 1031-4 ; BOI-CF-IOR-60-40-20, § 120) ; les numéros par journal et par exercice dans l'ordre de `EcritureDate`, puis de `ValidDate`, puis de l'id, définitifs au figement du mois (BOI-CF-IOR-60-40-20, § 40 et § 100), provisoires avant ;
  - le plan de comptes de la société : chaque compte du PCG du 1er janvier 2026 ou subdivision écrite de PILIQI avec son parent, revérifié contre `pcg_comptes` quand L54 le met en service ; un compte auxiliaire par client, fournisseur, vendeur ou déposant, avec `CompAuxLib`, le nom figé sur le document ;
  - le lettrage calculé des comptes des clients ; le grand livre et la balance ;
  - le format du FEC et son contrôle (colonnes, dates, équilibre, suite des numéros, totaux égaux à la balance), écrits dans ce lot et repris par L65 ; l'export des écritures de gestion au format du FEC (18 colonnes, et une 19e, `CodeEtbt`, pour une société qui en a plusieurs ; `Debit` et `Credit` toujours remplis, `0,00` du côté non mouvementé ; tout autre champ vide sans `0` ; nom `<SIREN>-ecritures-PILIQI-<AAAAMMJJ>-<AAAAMMJJ>.txt`, jamais le nom légal du FEC, que L65 donne au FEC d'un exercice en tenue « PILIQI ») avec son descriptif en PDF dans le même ZIP, contrôlé avant le téléchargement ; chaque export au journal d'audit ;
  - le signalement d'une société dont la clôture de caisse ne coïncide pas avec l'exercice déclaré.
- **Règles appliquées** : feuille de route, étape 5 ; `cahier/1` § 17 (M13, format du FEC) ; S45 ; S76 ; CS1.
- **Calculs** (en euros, calculés en centimes entiers) : un ticket de 9,99 € à 20 % donne `411` débit 9,99, `707` crédit 8,32, `4457111` crédit 1,67 ; son encaissement en espèces `530` débit 9,99, `411` crédit 9,99 ; une prestation de 1 200,00 € TTC à 20 %, TVA exigible à l'encaissement, donne `411` débit 1 200,00, `706` crédit 1 000,00, `4458511` crédit 200,00, et son encaissement de 600,00 € par carte `5115` débit 600,00, `411` crédit 600,00, `4458511` débit 100,00, `4457111` crédit 100,00 ; ou, à la place, trois encaissements de 100,01, 100,01 et 999,98 € sur cette prestation font passer 16,67, 16,67 et 166,66 € de `4458511` à `4457111` ; un avoir de toute la prestation impayée donne `706` débit 1 000,00, `4458511` débit 200,00, `411` crédit 1 200,00, sans TVA exigible ; la même prestation payée 600,00 €, puis un avoir de 1 200,00 € : 600,00 € restent au client et `4458511` garde 100,00 € au débit, la TVA du crédit, jusqu'à ce que ce crédit règle une autre prestation ; une écriture déséquilibrée est refusée.
- **Cas de référence** : famille `ecritures`, cas 1, 3 à 13, 6 bis, 15, 16, 19, 26, 27, 43 à 47 (règles G du 09/12/2026), 29 (détaxe : visa noté, `4457111` débit 200,00, `411` du client comptoir crédit 200,00 ; remboursement au voyageur, `411` débit, `530` crédit) et 30 (reçu d'acompte « RAC », `4191` et `4458511`) du module 11 ; la ligne de facture marquée « Cession d'un bien d'investissement de la société » en `757`, son avoir en débit (cas 28, avec L61) ; les autres avec leurs lots : 2, 14, 18 et 33 (L57, L82 pour le 14), 17 à 17 sexies, 31 et 32 (L60), 20, 21 et 35 à 41 (L62), 22 à 24 et 34 (L42 à L44), 25 (L78).
- **Tests** :
  - chaque sorte de document et d'événement donne son écriture, équilibrée au centime, sur ses cas de référence ;
  - `4458511` ne reçoit que la TVA exigible enregistrée de chaque événement ; il revient à zéro quand les encaissements soldent la facture et après l'avoir d'une prestation impayée ; après l'avoir d'une prestation payée en partie, il garde la TVA du crédit resté au client, et revient à zéro quand ce crédit sert ;
  - la racine de chaque compte (son plus long préfixe) est un compte du PCG du 1er janvier 2026, et chaque autre compte est dans la liste des subdivisions de PILIQI avec son parent ; aucune subdivision de la classe 4 ne finit par 8 ni par 9 ;
  - un encaissement reçu le 28/02 et inscrit le 20/03 porte `EcritureDate` 0228 et `ValidDate` 0320 ; reçu le 28/12/2026 et inscrit le 03/03/2027, décembre et janvier figés, il porte `EcritureDate` 20270201 et « survenu le 28/12/2026 » ; une facture d'achat du 02/03 inscrite le 10/03 et une du 05/03 inscrite le 06/03 portent, au figement de mars, les numéros dans l'ordre des dates ; aucun numéro d'un mois figé ne change quand un document est inscrit plus tard ;
  - l'export a ses 18 colonnes, une 19e `CodeEtbt` pour une société de deux établissements et pas pour une société d'un seul, `0,00` du côté non mouvementé, aucun `0` dans un autre champ vide, ses totaux égaux à la balance, son nom exact, son descriptif ; un fichier faussé échoue au contrôle et ne se télécharge pas ; deux exports d'un exercice dont toutes les périodes sont figées sont identiques octet pour octet ;
  - le lettrage d'une facture soldée par un encaissement et un avoir, aucun pour une facture en partie payée ;
  - seul le propriétaire ou l'expert-comptable déclaré l'exporte ; le cabinet lié ne l'exporte pas (il produit le sien, L65) ;
  - isolation : aucun document d'une autre société ; un administrateur d'une sélection n'exporte rien ;
  - navigateur : chaque geste ajouté à 108 et à « Journaux et écritures » ; afficher le grand livre ou la balance d'une période chargée : zéro requête ;
  - règles G du 09/12/2026 (plan, module 11, cas 43 à 47) : le ticket transformé en facture (avoir d'annulation, facture, imputation `411` comptoir contre `411` du client, TVA de la période inchangée, aucun mouvement de stock) ; l'acquisition intracommunautaire (`4452` et `44566` de la TVA autoliquidée, datés de son exigibilité, `4673` de la TVA étrangère) ; l'importation (`447` des droits et `44573`/`44566` de la TVA, datés de la déclaration en douane) ; la facture en devise (`Montantdevise`, `Idevise`) ; l'avoir d'un fournisseur sur une charge (`401` débit, la charge et `44566` crédit au prorata) ; aucune ligne `4452` ni `44573` au remboursement forfaitaire agricole ni en activité exonérée ;
  - CA3 notée (B1) : l'écriture de liquidation se lit de la ligne de `ca3_societe` que nulle autre ne remplace (la copie de la CA3 du cabinet lié y entre en L60) ; une correction génère à sa date l'extourne de l'écriture remplacée puis la sienne, et l'export d'un mois figé reste identique octet pour octet ; une liquidation attend ce dont elle dépend (correction 4d du plan comptable) : elle se génère une seule fois, quand chaque période d'avant est déclarée ou notée et que sa ligne 22 s'accorde à la chaîne, décisions de remboursement comprises (une période d'avant ni déclarée ni notée fait attendre chaque période qui la suit, même quand une période déclarée après elle ancre de nouveau la chaîne du crédit) ; d'ici là, ni écriture ni alerte d'écart, seulement l'« À faire » du propriétaire qui dit ce qui manque ; une fois générée, elle ne se recalcule jamais ; avril noté avant mars : avril attend, avec l'« À faire » « La CA3 de mars 2026 est à noter : la liquidation d'avril l'attend. » ; mars noté ensuite : l'écriture de mars, puis celle d'avril, générées une seule fois ; une correction de mars faite ensuite : l'extourne de mars et sa nouvelle écriture, celle d'avril jamais régénérée ; une correction d'avril pendant qu'il attend : rien à extourner ; après la levée d'une suspension, mars, finie avant la levée, ni déclarée ni notée, avril noté, qui ancre de nouveau la chaîne, et mai noté : avril et mai attendent tous deux mars, sans écriture ni alerte d'écart ; mars noté : les écritures de mars, d'avril et de mai se génèrent, une seule fois chacune ; une liquidation générée après le figement du mois de son dépôt : datée du premier jour de la première période non figée, avec « survenu le … » ; la branche de `remboursements_credit_tva_decision_une_seule_fois` qui refuse comme période du report une période notée dont la liquidation est déjà générée : mars noté sans la part et liquidé, la décision avec la période mars refusée, avril permise.
- **Marques** :
  - « Attend l'écran de la maquette : export comptable de la société dans 108, « Journaux et écritures », « Grand livre », « Balance » ».
  - « À revoir après une étude : S76, CS1 (point de loi) ».
  - « Attend le choix de l'éditeur : plan de comptes personnalisable (QE8) ; sans réponse, le PCG et les subdivisions de PILIQI ».
  - « Attend le choix de l'éditeur : la ligne de cession, qui la marque (QE14) ; sans réponse, tout compte qui prépare la facture ».
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.

#### L38 · Connexion SUPER PDP et annuaire

- **But** : relier chaque société à la plateforme agréée et donner son adresse de réception à chaque établissement.
- **Dépend de** : L11, L08.
- **Entrée** : `cahier/2`, partie 9 (`connexions_pdp`, `adresses_reception_pdp`), validée.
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
- **Règles appliquées** : `facture-electronique.md`, « Facture électronique (SUPER PDP) : chaque société a une seule connexion » ; `comptes-et-equipe.md`, « Gestes réservés au propriétaire » ; `isolation-et-lectures.md`, « à l'étape 2, sa connexion et ses factures reçues SUPER PDP » ; S90.
- **Tests** :
  - connexion par le propriétaire seul ; une seule connexion par société ; jeton d'accès gardé chiffré ;
  - retour OAuth : état vérifié, retour forgé refusé ;
  - isolation : la connexion d'une société ne sert jamais une autre ;
  - navigateur : chaque geste de l'écran de connexion (la plateforme est remplacée par sa fausse implémentation).
- **Marques** : « Attend l'écran de la maquette : connexion à la plateforme agréée et adresses de réception ». « À revoir après une étude : S90 ».
- **Fait** : CI verte.

#### L39 · Factures électroniques émises

- **But** : émettre factures et avoirs par la plateforme, en Factur-X, et suivre chaque dépôt.
- **Dépend de** : L38, L23.
- **Entrée** : `cahier/2`, partie 9 (`transmissions_pdp`, `evenements_transmission_pdp`), validée.
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-facturation.md`, `app-http-console-et-autres.md`, `database.md`, `tests-browser.md`, `tests-feature-2.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 3 fichiers : `ResultatSoumissionPdp.php`, `StatutTransmissionPdp.php`, `2026_10_03_100006_create_evenements_transmission_pdp_table.php` ;
  - reçoit de L01, déjà renommés, 7 fichiers, qu'il garde ensuite tels quels : `RelancerTransmissionsPdp.php`, `RelancerLaTransmissionAction.php`, `SubmitFactureToPdpJob.php`, `DeclencherTransmissionPdpApresEmissionFacture.php`, `TransmissionNonAboutie.php` et 2 autres ;
  - adapte 1 fichier : tables changées comme `cahier/2` (1 : `2026_10_03_100005_create_transmissions_pdp_table.php`) ;
  - tests : 2 fichiers de tests existants (2 gardés avec toutes leurs assertions), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** : l'état de transmission sur la fiche de chaque facture et de chaque avoir (déposé, accusé de réception, rejeté, non transmis : incident technique) ; le bouton qui transmet les factures émises avant la connexion.
- **Règles appliquées** : `facture-electronique.md`, « Les factures aux clients publics », « Le crédit d'avoir compte dans le montant déjà payé », « Une vente à 0 % se transmet avec la catégorie de son motif », « Le code de date d'exigibilité de la TVA », « Une facture rejetée est redéposée », « Une transmission interrompue par une panne » ; `prix-et-tva.md`, « PU HT enregistré » (celui de la facture électronique).
- **Tests** :
  - chaque catégorie de 0 % (G, K, O, E) et sa mention ;
  - client public et professionnel non assujetti : hors plateforme, avec le message ;
  - rejet : redépôt sous le même numéro ; panne : reprise sous la même référence, jamais deux dépôts ; « non transmis : incident technique » après la dernière tentative ;
  - Factur-X : le PDF porte le XML, PU HT à six décimales ;
  - isolation : une transmission ne porte jamais un document d'un autre établissement ;
  - concurrence : deux reprises en même temps ne déposent qu'une fois ;
  - navigateur : chaque geste ajouté aux fiches.
- **Types d'activité (TA)** : une ligne exonérée par les articles 261 à 261 E du CGI repris au CIBS (soins, enseignement, location de logement) n'entre ni dans la facture électronique ni dans le e-reporting, et reste dans la caisse, les clôtures et les relevés ; les ventes de Guyane et de Mayotte non plus ; l'export et la livraison intracommunautaire y entrent (TA, D2, D7, D11). Calcul : un kinésithérapeute vend 40 séances exonérées de 5 000 (200 000), hors e-reporting, et 3 paires de semelles de 6 000 TTC à 20 % (18 000, TVA 3 000), dans le e-reporting. Entrée : `facture-electronique.md` complété (TA, partie 7.2).
- **Marques** : « À revoir après une étude : correction S144 ».
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.

#### L40 · Factures électroniques reçues

- **But** : recevoir, attribuer à l'établissement, importer en brouillon d'achat ou en charge à valider.
- **Dépend de** : L38, L17, L34.
- **Entrée** : `cahier/2`, partie 9, validée.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L40) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : la liste « À attribuer » de la société ; les factures reçues de chaque établissement ; refuser ou contester.
- **Règles appliquées** : `facture-electronique.md`, « Attribution d'une facture reçue », « Import d'une facture reçue » ; `achats-et-stock.md`, « Une facture d'achat reçue automatiquement ne se modifie jamais », « Une facture d'achat et un inventaire d'ouverture n'ont qu'une ligne par produit » (deux lignes du même produit d'une facture reçue passent en saisie manuelle) ; feuille de route, étape 2 (une facture de frais devient une charge « à valider » déjà remplie, origine « plateforme agréée », qu'une clé unique (société, identifiant du fournisseur, numéro de pièce) empêche de saisir deux fois) ; S91.
- **Tests** :
  - attribution certaine par SIRET, adresse électronique ou code de routage ; incertaine : liste « À attribuer », propriétaire et administrateurs autorisés alertés ;
  - jamais importée dans deux établissements ;
  - marchandises dans une société qui a des articles : brouillon d'achat, fournisseur reconnu par son SIRET ; cas non gérés : saisie manuelle ;
  - frais ou société de services : charge « à valider », jamais de produit ni de stock ;
  - isolation : un établissement ne voit que ses factures attribuées ;
  - concurrence : deux réceptions de la même facture n'en gardent qu'une ;
  - navigateur : chaque geste de la liste et de la fiche.
- **Types d'activité (TA)** : toute entreprise reçoit les factures électroniques, type et activités confondus, même celle qui ne fait que des opérations exonérées (TA, D2).
- **Marques** : « Attend l'écran de la maquette : liste « À attribuer » et factures reçues ». « À revoir après une étude : S91 ».
- **Fait** : CI verte.

#### L41 · E-reporting

- **But** : déclarer les ventes aux particuliers et les encaissements des services.
- **Dépend de** : L39, L26.
- **Entrée** : `cahier/2`, partie 9, validée.
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-facturation.md`, `app-filament.md`, `tests-browser.md`, `tests-feature-2.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 3 fichiers : `CategorieEReporting.php`, `ApercuEReporting.php`, `EncaissementsDesPrestations.php` ;
  - reçoit de L01, déjà renommés, 1 fichier, qu'il garde ensuite tels quels : `EReportingDesParticuliers.php` ;
  - adapte 3 fichiers : écrans refaits comme la maquette (3 : `EReportingResource.php`, `ListEReporting.php`, `ViewEReporting.php`) ;
  - tests : 2 fichiers de tests existants (2 gardés avec toutes leurs assertions), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** : 012 et 051 « E-reporting » (`{"v":"m","t":"ereporting"}`), vus par `hperrin` et `mjoseph`, avec l'état réel de chaque envoi (déposé, accusé de réception, rejeté) ; l'aperçu de l'e-reporting sur la fiche d'une clôture (L21).
- **Règles appliquées** : `facture-electronique.md`, « Encaissement des services » et toutes ses sous-puces, « Les ventes aux particuliers sont déclarées par clôture journalière » ; `caisse-et-clotures.md`, « Fiche d'une clôture » ; feuille de route, étape 2 (cadence selon le régime à partir du 1er septembre 2027) ; S144 ; S19.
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
  - isolation : un envoi ne compte que son établissement ;
  - navigateur : chaque geste de 012 et 051.
- **Types d'activité (TA)** : une ligne exonérée par les articles 261 à 261 E du CGI repris au CIBS (soins, enseignement, location de logement) n'entre ni dans la facture électronique ni dans le e-reporting, et reste dans la caisse, les clôtures et les relevés ; les ventes de Guyane et de Mayotte non plus ; l'export et la livraison intracommunautaire y entrent (TA, D2, D7, D11). Calcul : un kinésithérapeute vend 40 séances exonérées de 5 000 (200 000), hors e-reporting, et 3 paires de semelles de 6 000 TTC à 20 % (18 000, TVA 3 000), dans le e-reporting. Entrée : `facture-electronique.md` complété (TA, partie 7.2).
- **Marques** : « À revoir après une étude : correction S144 ; S19 (point de loi) ».
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.

#### CT2 · Relance de la campagne après les étapes 2, 3 et 5

- **But** : relancer CT1 sur tout ce que L01 à L41 ont construit (étapes 2, 3 et 5 de la feuille de route).
- **Dépend de** : L41.
- **Code existant** : aucun fichier de `cahier/8-reprise-du-code-existant/` n'est à la campagne ; elle relance les tests des lots faits, tests existants compris, tels que les décrivent leurs fichiers de `cahier/7-tests-de-piliqi/tests-existants/`.
- **Ce que la campagne fait** : comme CT1, avec en plus la plateforme agréée remplacée par sa fausse implémentation, les clôtures du mois et de l'exercice, et l'export comptable.
- **Fait** : CI verte et rapport publié.

### 3.7 Occasion (étape 14) et guichet unique OSS

Selon S52, l'étape 14 se partage : le livre de police, les objets d'occasion et la vente sur la marge objet par objet (`cahier/2`, partie 8) en L42 et L43 ; le registre des objets, le dépôt-vente, la globalisation et son option en L44, dont `cahier/2` ne décrit pas encore les tables.

#### L42 · Livre de police et rachats

- **But** : le livre de police de chaque établissement, ses rachats à des particuliers et à des professionnels, et leur entrée en stock.
- **Dépend de** : L24, L17, L18.
- **Entrée** : `cahier/2`, partie 8 et `clotures_caisse_personnelles_rachats` de la partie 6, validées, avec les prix en centimes entiers (S151) et le lien entre rachat et achat de S48.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L42) ; le lot écrit tout ce qu'il décrit.
- **Écrans** :
  - 021 et 039 « Livre de police » (`{"v":"m","t":"police"}`), vus par `hperrin` et `tgirard` (vendeur autorisé) ;
  - 077 « Stock et occasions · Livre de police » (`{"v":"fin","t":"stock","x":"lp"}`), vu par `jmorel`, `srenaud`, `drak`, `nlebrun`, `shaddad`, `lfontaine`, `hperrin`, `tgirard`, `jmasson`, `cferrand`, `lferrand`, `mjoseph`, chacun selon ses droits : déclaration préalable, ouverture et clôture d'un livre, ancien livre papier, vendeurs autorisés, « Présenter le livre ».
- **Tables** : `declarations_prealables`, `pieces_declaration_prealable`, `livres_police`, `rachats`, `objets_rachetes`, `mentions_rachat`, `pieces_rachat`, `presentations_livre` (`cahier/2`, partie 8) ; le rachat d'un professionnel vise (`etablissement_id`, `ligne_achat_id`) ; la facture d'achat du livre vise (`etablissement_id`, `rachat_id`), unique (S48).
- **Modèles, policies, autorisations** : modèles des huit tables (`BelongsToEtablissement`, la déclaration préalable `BelongsToSociete`) ; « Livre de police : inscrire » (cochée par la société, S83, S86) ; « Livre de police : ouvrir et clore » (propriétaire et administrateurs de toute la société).
- **Règles appliquées** :
  - `cahier/1` § 4.7 en entier ; `cahier/4`, LP1 (le rachat est une pièce du journal des achats ; « Traitée » remplace « Marquer contrôlé » ; le ZIP porte les bons signés), LP2 (le produit naît du livre ; un rachat à un particulier donne une facture d'achat validée numérotée par le numéro d'ordre ; un lot d'un professionnel donne une ligne « Lot d'occasion »), LP3 (copie de la pièce facultative à l'inscription, obligatoire quand la pièce est complétée plus tard par une mention) ;
  - `achats-et-stock.md`, « Rachat à un particulier payé en espèces » (sortie de la caisse ouverte de la personne qui inscrit, comptée à la fermeture ; sans caisse ouverte, pas d'espèces) ; Q4 ;
  - S21, S22, S24, S25, S47, S48, S51, S85, S86, S87, S130, S151, S152.
- **Calculs** :
  - espèces : un rachat de 100 000 se paie en espèces ; un lot de 105 000 jamais, même si chaque objet vaut moins de 100 000 ; un lot inscrit en plusieurs fois au-delà de 100 000 jamais en espèces (S25) ; un achat de métaux jamais en espèces ;
  - partage d'un lot de 10 000 entre trois téléphones aux prix prévus de 9 000, 6 000 et 3 000, au plus fort reste : 5 000, 3 333 et 1 667 (S24) ; sans prix prévus, à parts égales : 3 333, 3 333 et 3 334 en somme 10 000 (S151) ;
  - IMEI : 15 chiffres et clé de Luhn juste (356938035643809 est juste) ; unique parmi les objets encore en stock de l'établissement (S152).
- **Cas de référence** : familles `rachat_partage` et `especes_rachat`.
- **Écritures de la société** (étape 5 ; module 12 de la maquette ; module 11, seconde partie ; D20 ; L37 écrit `ecritures.js`) : le rachat inscrit au livre, journal `AC`, à la date du rachat, `607` débit du prix d'achat, `401` crédit, auxiliaire `VP` et l'uuid court du rachat, `CompAuxLib` le nom du vendeur figé au livre, sans TVA ; son paiement, au journal de caisse du mode (`CA-ESP`, `CA-VIR`, `CA-CHQ`), `401` débit, compte du mode crédit (`530`, `5116`, `5112`) ; cas 22 de la famille `ecritures` : un rachat de 60,00 € payé en espèces, `607` débit 60,00, `401` (VP) crédit 60,00, puis `401` (VP) débit 60,00, `530` crédit 60,00 ; tests : le cas 22 équilibré au centime ; `CompAuxLib` est le nom du vendeur figé au livre, jamais lu ailleurs.
- **Tests** :
  - pas de livre sans récépissé ; pas de rachat sans livre ouvert ; un établissement sans « Objets d'occasion » n'a ni livre ni rachat (TA, D9 ; S87) ;
  - numéro d'ordre par établissement, sans trou ; une ligne inscrite ne se modifie ni ne s'efface ; une mention datée corrige ;
  - rachat sans pièce d'identité produite et notée : refusé ;
  - vendeur non autorisé : ni menu ni page ; cabinet : jamais un bouton d'écriture, et l'écriture forgée est refusée ;
  - lot : vingt objets au plus, la somme des parts égale le prix, figée à la validation ;
  - un produit naît du livre, avec sa facture d'achat validée ; une facture visée par un rachat ne se modifie plus ; la mention de correction crée une pièce de correction liée qui corrige le coût et justifie le mouvement de stock (S47) ;
  - rachat en espèces : sortie justifiée de la caisse ouverte de la personne, comptée à sa fermeture ; refus sans caisse ouverte ;
  - « Présenter le livre » : PDF daté, au journal d'audit ;
  - identité du vendeur effacée dix ans après la clôture de l'exercice de l'inscription, la ligne restant (S22) ;
  - isolation : un responsable ne voit pas le livre d'un autre établissement ; un même IMEI peut revenir dans un autre établissement, et le message ne cite jamais une ligne d'ailleurs ;
  - concurrence : deux rachats en même temps gardent une suite sans trou ; deux inscriptions du même IMEI en même temps n'en gardent qu'une ;
  - navigateur : chaque geste de 021, 039, 077, dont chaque refus de `cahier/1` § 4.7 (pièce manquante, IMEI faux ou déjà inscrit, espèces de plus de 1 000 €, vendeur non autorisé, cabinet qui tente d'écrire).
- **Vérification de l'isolation** : continuité des suites de numéros d'ordre ; chaque rachat dans le livre de son établissement.
- **Marques** : « À revoir après une étude : S83, S85, S86, S87 ; corrections S130, S151, S152 ; S21 (aucune copie de la pièce, contraire à LP3 sur la copie), S22, S24, S25 (points de loi) ».
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse et par le relecteur de l'isolation.

#### L43 · Objets d'occasion et TVA sur la marge

- **But** : vendre un objet d'occasion sur la marge, objet par objet, à la caisse et sur facture.
- **Dépend de** : L42, L35.
- **Entrée** : `cahier/2`, parties 5 (`produits`, leur origine et leur régime de TVA) et 8, validées.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L43) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : la vente sur la marge dans 004, 030, 043 et 067 ; 079 « Stock et occasions · TVA sur marge » (`{"v":"fin","t":"stock","x":"marge"}`), pour la part objet par objet ; la ligne d'inventaire d'ouverture d'un objet d'occasion (S50) dans 020 et 059.
- **Règles appliquées** : S10 (marge au taux du bien dans le territoire, 5,5 % pour un livre, jamais celui des objets d'art ; prix d'achat facturé sans frais de remise en état ; TVA arrondie une fois par ligne et enregistrée ; aucune TVA sur la facture ; mention « Régime particulier – Biens d'occasion ») ; `cahier/4`, LP2 ; S49, S50, S51 ; S24 (lot hétérogène) ; S88 (tout objet d'occasion vendu sur la marge passe par le livre, même acheté à un commerçant, seul ou en lot).
- **Calculs** (centimes) :
  - téléphone acheté 12 000, revendu 18 000 en métropole : marge 6 000, TVA 6 000 × 20 ÷ 120 = 1 000, HT de la marge 5 000, hors marge 12 000 ;
  - acheté 10 000, revendu 12 703 : marge 2 703, TVA 450,5 → 451, HT de la marge 2 252 ;
  - livre acheté 300, revendu 800 à 5,5 % : marge 500, TVA 26, HT de la marge 474 ;
  - à La Réunion, 12 000 → 18 000 à 8,5 % : TVA 470, HT de la marge 5 530 ;
  - acheté 5 000, revendu 4 000 : marge négative, TVA 0 ;
  - objet d'un lot hétérogène vendu 15 000 TTC à 20 % : prix d'achat réputé 15 000 ÷ 2,2 = 6 818, marge 8 182, TVA 1 364.
- **Cas de référence** : famille `marge`.
- **Écritures de la société** (étape 5 ; module 12 de la maquette ; module 11, seconde partie ; D20) : la vente sur la marge au journal `VT`, `411` débit du prix TTC, `707` crédit du prix moins la TVA sur la marge enregistrée, `44571…` crédit de cette TVA, au compte du territoire et du taux de la ligne ; une marge nulle ou négative ne donne aucune TVA ; cas 23 de la famille `ecritures` : l'objet racheté 60,00 € revendu 120,00 € en métropole, TVA 60,00 × 20 ÷ 120 = 10,00 €, `411` débit 120,00, `707` crédit 110,00, `4457111` crédit 10,00.
- **Tests** :
  - chaque exemple ; aucune TVA imprimée sur la facture ; la mention imprimée ;
  - écritures : le cas 23 équilibré au centime ; une marge négative n'écrit aucune TVA ;
  - la référence d'un objet a une forme réservée, refusée à la saisie manuelle (S51) ;
  - un objet vendu ne s'archive pas ; son stock à 0 le sort de la liste ;
  - option ligne par ligne pour la TVA normale ;
  - isolation : un objet d'un établissement ne se vend jamais dans un autre ;
  - navigateur : chaque geste ajouté à la caisse, à la facture, à 079 et à l'inventaire.
- **Marques** : « À revoir après une étude : S10, S24 (points de loi) ; S88 ».
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.

#### L44 · Registre des objets, dépôt-vente et globalisation

- **But** : le registre des objets, le dépôt-vente et la globalisation de la marge.
- **Dépend de** : L43.
- **Entrée** : les tables du registre des objets, du dépôt-vente, de la globalisation et de son option, que `cahier/2` ne décrit pas encore, écrites et validées.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L44) ; le lot écrit tout ce qu'il décrit.
- **Écrans** :
  - 076 « Stock et occasions · Registre des objets » (`{"v":"fin","t":"stock","x":"reg"}`) et 078 « Stock et occasions · Dépôt-vente » (`{"v":"fin","t":"stock","x":"dep"}`), vus par `jmorel`, `srenaud`, `drak`, `nlebrun`, `shaddad`, `lfontaine`, `hperrin`, `tgirard`, `jmasson`, `cferrand`, `lferrand`, `mjoseph`, chacun selon ses droits ;
  - 079 « Stock et occasions · TVA sur marge », pour la globalisation ;
  - 109 « Stock et occasions » (`{"v":"fin","t":"stock"}`), vu par `nlebrun`, `shaddad`, `lfontaine`, `jmasson`.
- **Règles appliquées** : S49 (le registre est une vue des produits d'occasion, de leurs lignes du livre et de leurs mouvements, pas un second stock ; « En atelier » et « Réservé » ne bougent pas le stock) ; S23 (dépôt-vente au livre, entrée par le contrat de dépôt, sortie d'un invendu par la restitution, marge = prix − somme due au déposant) ; S10 (globalisation en réglage daté) ; `cahier/1` § 12 (EF-M08-15).
- **Calculs** : objet déposé vendu 15 000, somme due au déposant 11 000 : marge 4 000, TVA 4 000 × 20 ÷ 120 = 666,67 → 667.
- **Cas de référence** : famille `marge` (dépôt-vente, globalisation).
- **Écritures de la société** (étape 5 ; module 12 de la maquette ; module 11, seconde partie ; D20) : à la vente d'un objet en dépôt, la vente sur la marge de L43 et, au journal `AC`, à la même date, `607` débit et `401` crédit (auxiliaire `DV` et l'uuid court de l'objet) de la somme nette due au déposant, connue à la vente ; son règlement, `401` débit, compte du mode crédit ; le dépôt et la restitution d'un invendu n'écrivent rien ; cas 24 de la famille `ecritures` : un objet en dépôt vendu 100,00 €, 70,00 € dus au déposant, marge 30,00 €, TVA 5,00 €, `411` débit 100,00, `707` crédit 95,00, `4457111` crédit 5,00, puis `607` débit 70,00, `401` (DV) crédit 70,00.
- **Tests** :
  - écritures : le cas 24 équilibré au centime ; la somme due au déposant entre au journal `AC` à la date de la vente, jamais à celle du dépôt ; un invendu restitué n'écrit rien ;
  - un contrat de dépôt fait entrer l'objet ; la restitution d'un invendu le fait sortir, chaque mouvement justifié par son document ;
  - le registre ne crée aucun mouvement ; « En atelier » et « Réservé » ne bougent pas le stock ;
  - globalisation : réglage daté, en ajout seul ;
  - isolation : le registre d'un établissement ne montre rien d'un autre ; un vendeur ne voit ni le registre ni les marges ;
  - navigateur : chaque geste de 076, 078, 079, 109 ; filtres sur la liste déjà chargée (zéro requête).
- **Marques** : « À revoir après une étude : S10, S23 (points de loi) ».
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.

#### L45 · Guichet unique OSS

- **But** : les ventes à distance aux particuliers des autres pays de l'Union au-delà de 10 000 € par année civile, à la TVA du pays de destination, déclarées par le guichet unique OSS (TA, D10 : « Un lot ajouté après l'étape 14 code l'OSS »).
- **Dépend de** : L44, L21, L35, L41.
- **Entrée** : les règles de l'OSS (taux de chaque pays, déclaration, paiement, mentions de la facture), cherchées sur les textes en vigueur (Légifrance, BOFiP, impots.gouv.fr) et écrites dans `prix-et-tva.md` et `charges-et-tva.md` ; leurs tables dans `cahier/2`, écrites et validées. Aucune n'existe à ce jour.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L45) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : la déclaration OSS de la société et le choix du pays de destination d'une vente à distance. Aucun n'est dans la maquette.
- **Ce que le lot écrit** : la levée du refus de L21 au-delà de 1 000 000 de ventes à distance dans l'année, remplacée par la TVA du pays de destination ; la déclaration du guichet unique, d'après les règles écrites en entrée.
- **Calculs** : ceux des règles écrites en entrée, avec leurs exemples chiffrés dans `regles.json`.
- **Tests** : chaque règle écrite en entrée, de part et d'autre de chaque seuil ; isolation : le total de l'année et la déclaration d'une société ne se lisent jamais d'une autre ; concurrence : deux ventes à distance qui franchissent ensemble le seuil ; navigateur : chaque geste des écrans du lot.
- **Vérification de l'isolation** : chaque table nouvelle, par société.
- **Marques** : « Attend l'écran de la maquette : déclaration OSS et pays de destination ».
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.

### 3.8 Cabinets et lien avec le client

Le cabinet n'entre jamais dans un établissement de son client : il lit les pièces dans le dossier de ce client, selon les huit cases (`cabinets.md`, « Nouveau PILIQI »). La production du cabinet est une donnée de la société du cabinet ; le client la lit par le lien (S40).

#### L46 · Inscription et vérification du cabinet

- **But** : un cabinet s'inscrit comme une société, de type « Cabinet d'expertise comptable », avec son établissement, et se fait vérifier.
- **Dépend de** : L09, L12.
- **Entrée** : `cahier/2`, partie 3 (`cabinets`), validée.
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
- **Règles appliquées** : `cabinets.md`, « Cabinets d'expertise comptable » et ses sous-puces sur l'inscription, le code 69.20Z, l'Ordre, l'arrivée, « Tant que le cabinet n'est pas validé », « Tant qu'il est suspendu », « Une correction de son SIREN », « Sa révocation » ; protocole, point 2 (refus « Ce SIREN ne peut pas être invité par votre cabinet. ») ; `isolation-et-lectures.md`, « Espace d'un cabinet d'expertise comptable vérifié et actif ».
- **Tests** :
  - codes d'activité 69.20Y et 69.20Z acceptés ; un autre refusé ; absent : contrôle par l'éditeur ;
  - tant que le cabinet n'est pas validé, contrôlé, vérifié et actif, il n'invite ni ne voit aucun client ;
  - correction du SIREN : contrôle et vérification à refaire, liens gardés sans accès ;
  - isolation : un cabinet ne voit rien d'un autre cabinet ;
  - navigateur : chaque geste de 211 et 212.
- **Marques** : « Entrée : TA reporté dans `cabinets.md` et `societe-et-etablissements.md` (69.20Y, établissement du cabinet) et dans la parenthèse sur 69.20Z de la troisième exception du protocole, point 2, que l'éditeur met à jour, avant le 01/01/2027 (TA, D14) ; dans `cahier/2`, la garde `etablissements_jamais_dans_un_cabinet` retirée ».
- **Fait** : CI verte ; relecture par le relecteur de l'isolation.

#### L47 · Équipe du cabinet

- **But** : les comptes du cabinet, créés par son propriétaire, avec leurs rôles.
- **Dépend de** : L46.
- **Entrée** : `cahier/2`, partie 3 (`equipes_dossier`, ancien `clients_confies`, qui porte le rôle de chaque personne sur un dossier), validée.
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-cabinets.md`, `app-filament.md`, `database.md`, `tests-feature-1.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - adapte 5 fichiers : règles nouvelles (1 : `CreerCollaborateurAction.php`) ; écrans refaits comme la maquette (3 : `CollaborateurResource.php`, `FicheDuCollaborateur.php`, `ListCollaborateurs.php`) ; tables changées comme `cahier/2` (1 : `2026_10_02_100025_create_clients_confies_table.php`) ; renommages (1 : `2026_10_02_100025_create_clients_confies_table.php`) ;
  - remplace `ConfierDesClientsAction.php` par `ComposerLEquipeDuDossierAction.php`, `ClientConfie.php` par `EquipeDossier.php` ;
  - tests : 2 fichiers de tests existants (1 gardé avec toutes ses assertions, 1 adapté comme le dit sa ligne, jamais affaibli), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** :
  - 210 « Collaborateurs » (`{"v":"c","t":"collab"}`), vu par `claire` ;
  - 219 « Équipe et droits » (`{"v":"team"}`), vu par `claire`, `paul`, `ines`, `sarah`, `marc`.
- **Ce que le lot écrit** : les rôles du cahier (`cahier/1` § 2, « Rôles », « Matrice des droits ») et les droits de `COMPTES.md` (production, EDI, signature, paie, juridique, inviter, publier le conseil, gérer l'équipe) ; chaque compte créé par le propriétaire seul, identifiant de 8 chiffres, premier mot de passe choisi en sa présence faute de poste reconnu ; clients confiés à chaque collaborateur ; transmission de la propriété du cabinet.
- **Règles appliquées** : `cabinets.md`, « Équipe du cabinet », « Un cabinet n'a ni établissement », que TA, partie 5, réécrit (le cabinet a ses établissements, où ses collaborateurs travaillent avec les autorisations que leur coche son propriétaire ; il n'a pas d'administrateur), « Le propriétaire du cabinet seul crée », « La propriété d'un cabinet se transmet », « Un compte d'un cabinet appartient au cabinet » ; `comptes-et-equipe.md`, « Les comptes d'un cabinet d'expertise comptable appartiennent au cabinet » ; `cahier/1` § 2 « Règles de gestion ».
- **Tests** :
  - le propriétaire seul crée, suspend, réactive, retire, réintègre ; chaque autre essai refusé ;
  - un collaborateur ne voit que les clients qui lui sont confiés ;
  - chaque rôle ouvre ses écrans et ses gestes, et seulement eux ;
  - double authentification obligatoire pour un compte du cabinet (S79, L07) ;
  - isolation : un compte du cabinet n'a jamais d'affectation ni de case dans la société d'un client ;
  - navigateur : chaque geste de 210 et 219.
- **Marques** : « À revoir après une étude : équipe et rôles du cabinet (Q2), dont le rôle des collaborateurs dans l'établissement du cabinet (TA, partie 5) ».
- **Fait** : CI verte ; relecture par le relecteur de l'isolation.

#### L48 · Dossiers, invitations et liens

- **But** : le cabinet tient un dossier par SIREN, lié ou non à une société PILIQI ; il invite, demande le rattachement, et le lien naît.
- **Dépend de** : L47.
- **Entrée** : `cahier/2`, partie 3 (`dossiers_cabinet`, `invitations_cabinet`, `liens_cabinet`), validée, d'après `en-cours/CLIENT-PAS-SUR-PILIQI.md`.
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-cabinets.md`, `app-filament.md`, `app-http-console-et-autres.md`, `database.md`, `resources-public-lang.md`, `tests-browser.md`, `tests-feature-1.md`, `tests-feature-2.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 24 fichiers : `ExpirerInvitationsDesCabinets.php`, `PurgerInvitationsDesCabinets.php`, `InviterUneEntrepriseAction.php`, `RefuserLInvitationAction.php`, `RefuserLaDemandeDeLienAction.php` et 19 autres ;
  - reçoit de L01, déjà renommés, 14 fichiers, qu'il garde ensuite tels quels : `AccepterLInvitationAction.php`, `AccepterLaDemandeDeLienAction.php`, `DesignerUnCabinetAction.php`, `LienCabinet.php`, `EnvoiDesLiensDesCabinets.php` et 9 autres ;
  - adapte 8 fichiers : règles nouvelles (4 : `TableauDeBordDuCabinet.php`, `AccepterLInvitationDuCabinetController.php`, `invitations-et-demandes.blade.php`, `cabinet-comptable.blade.php`) ; écrans refaits comme la maquette (4 : `InvitationsEtDemandes.php`, `TableauDeBordDuCabinet.php`, `CabinetComptable.php`, `RattachementDUnCabinet.php`) ; tables changées comme `cahier/2` (1 : `2026_10_02_100022_create_invitations_cabinet_table.php`) ;
  - remplace `ClientDuCabinetResource.php` par `DossierResource.php`, `ChargesDuClient.php` par `ChargesDuDossier.php`, `FicheDuClient.php` par `FicheDuDossier.php`, `ListClientsDuCabinet.php` par `ListDossiers.php`, `fiche-du-client.blade.php` par `fiche-du-dossier.blade.php` ;
  - tests : 8 fichiers de tests existants (7 gardés avec toutes leurs assertions, 1 adapté comme le dit sa ligne, jamais affaibli), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute la table nouvelle `dossiers_cabinet`, les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** :
  - 110 « Bonjour Claire » (`{"v":"home"}`) et 209 « Cabinet Exemple » (`{"v":"c","t":"dash"}`), vus par `claire`, `paul`, `ines`, `sarah`, `marc` ;
  - 213 « Clients » (`{"v":"c","t":"clients"}`), vu par `claire`, `paul`, `ines`, `marc` : « Nouveau client », « Inviter sur PILIQI », « Inviter par SIREN », invitations et demandes ;
  - 103 « Cabinet comptable » (`{"v":"s","t":"cab"}`), vu par `nlebrun`, `shaddad`, `jmasson`, `cferrand` (propriétaires) ;
  - 099 « Liaison et partage » (`{"v":"mc","t":"liaison"}`), vu par `jmorel`, `srenaud`, `drak`, `nlebrun`, `shaddad`, `lfontaine`, `jmasson`, `cferrand` ;
  - la page d'activation `/invitation-cabinet/{jeton}` et la page de rattachement.
- **Tables** : `dossiers_cabinet` (portée société du cabinet, unique (`societe_id`, `siren`), `lien_id` facultatif par (`societe_id`, `lien_id`) vers `liens_cabinet` (`cabinet_id`, `id`)), `invitations_cabinet`, `liens_cabinet`.
- **Règles appliquées** :
  - `cabinets.md`, « Un client est une société PILIQI », « Du côté du cabinet, seul son propriétaire », « Il invite uniquement par le SIREN », « Une invitation ou une demande sans réponse expire », « (a) Entreprise pas encore inscrite », « (b) Société déjà inscrite », « Le propriétaire d'une société inscrite peut aussi désigner », « Un rattachement ne valide jamais », « Le lien et les demandes d'une société non validée », « Du côté du client, seul son propriétaire », « Le propriétaire du client ou celui du cabinet met fin au lien », « Au plus 50 invitations et demandes » ;
  - protocole, point 2 (ce qu'apprend le cabinet d'un SIREN déjà inscrit) ;
  - `en-cours/CLIENT-PAS-SUR-PILIQI.md` (décisions de l'éditeur du 7 décembre 2026 : le cabinet travaille par le SIREN ; le comptable choisit tout, type d'activité compris ; le client n'ouvre que son compte, avec son adresse et son mot de passe ; les coordonnées se copient à l'activation, jamais partagées) ;
  - S42, S43, S44, S71, S72, S74, S75, S126, S127, S128, S129, S132.
- **Tests** :
  - dossier non lié : il ne contient que ce que le cabinet a saisi et ne lit rien d'une société inscrite ; le SIREN d'un dossier est unique dans le cabinet seulement ;
  - créer un dossier ne révèle jamais qu'un SIREN est inscrit (S126) ; seule l'invitation l'apprend, comme le protocole le permet ;
  - `dossier.creer` lit au répertoire Sirene la date de création de l'entreprise du dossier (`dossiers_cabinet.date_creation`, correction 4d du plan comptable), jamais copiée de la société cliente, et chaque relecture du répertoire pour ce dossier la relit : le répertoire donne le 15/03/2026, la date vaut le 15/03/2026 ; sans date au répertoire, nulle ; un SIREN inscrit dont la société a une autre date de création : la date du répertoire, et le même résultat que pour un SIREN libre ; un foyer fiscal : nulle ;
  - invitation d'un SIREN libre : contrôle au répertoire à l'invitation et à l'activation ; la société naît validée, identité lue au registre national des entreprises, de type « Entreprise » (TA, partie 5), avec les établissements qu'elle choisit sur la page de son invitation (TA, partie 4) ; une seule invitation ouverte par cabinet et par SIREN ;
  - adresse de l'invitation déjà celle d'un propriétaire : activation refusée, sans rien dire d'autre (S44) ;
  - SIREN d'un cabinet inscrit : refus exact du protocole ;
  - SIREN déjà inscrit : demande de rattachement ; jusqu'au lien, le cabinet ne connaît que le SIREN saisi ;
  - expiration à 7 jours ; 50 invitations et demandes par jour et par cabinet, la 51e refusée ;
  - un seul cabinet à la fois pour un client ; en lier un autre met fin au précédent ;
  - « Mon cabinet » n'existe pas pour une société non reliée (S127) ; 103 ne montre que l'équipe du dossier (S128) et n'est ouvert qu'au propriétaire (S129) ;
  - isolation : un client ne voit jamais un autre client du cabinet ; un collaborateur ne voit que ses clients confiés ;
  - concurrence : deux activations du même jeton, une seule société ; deux invitations du même SIREN en même temps, une seule ouverte ;
  - navigateur : chaque geste de 110, 209, 213, 103, 099 et des pages d'activation et de rattachement.
- **Types d'activité (TA)** : une société invitée est de type « Entreprise » et choisit ses établissements sur la page de son invitation, comme à l'inscription (TA, parties 4 et 5). Entrée : `cabinets.md` (type d'un client invité) et, dans `cahier/2`, la contrainte `invitations_cabinet_type_connu` réécrite pour ce seul type.
- **Marques** :
  - « Attend l'écran de la maquette : page d'activation du client invité et fenêtre « Inviter sur PILIQI » (`en-cours/CLIENT-PAS-SUR-PILIQI.md`, partie « Où en est la maquette ») ».
  - « À revoir après une étude : client pas sur PILIQI (en cours) ; S71, S72, S74, S75 ; corrections S126 à S129, S132 ».
- **Fait** : CI verte ; relecture par le relecteur de l'isolation et second contrôle.

#### L49 · Autorisations du lien et pièces du client

- **But** : ce que le client ouvre à son cabinet, et la lecture de ses pièces dans le dossier.
- **Dépend de** : L48, L34, L26, L18, L42.
- **Entrée** : `cahier/2`, parties 3 (`autorisations_cabinet`, `referentiel_autorisations_cabinet`, `partages_dossier`, `referentiel_partages_dossier`, `etablissements_cabinet`) et 4 (`suivis_pieces_cabinet`, `questions_pieces`), validées.
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-cabinets.md`, `app-filament.md`, `database.md`, `tests-feature-1.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - reçoit de L01, déjà renommés, 2 fichiers, qu'il garde ensuite tels quels : `ReglerLesAutorisationsDuCabinetAction.php`, `GardesDesCabinets.php` ;
  - adapte 5 fichiers : règles nouvelles (1 : `AccesDesCabinets.php`) ; écrans refaits comme la maquette (2 : `TelechargerLesDocuments.php`, `ChargesDuClient.php`) ; tables changées comme `cahier/2` (2 : `2026_10_02_100024_create_autorisations_cabinet_table.php`, `2026_10_02_100026_create_magasins_cabinet_table.php`) ;
  - tests : 7 fichiers de tests existants (6 gardés avec toutes leurs assertions, 1 adapté comme le dit sa ligne, jamais affaibli), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tables nouvelles `referentiel_autorisations_cabinet`, `partages_dossier`, `referentiel_partages_dossier`, `suivis_pieces_cabinet`, `questions_pieces`, les écrans 145, 151, 159, 165, 173, 179, 187, 197, 198, 199, 200, 201, 202, 203, 204, 205, 206, 207, 208, qu'aucune ligne de `cahier/8` ne cite, les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** :
  - les cases du lien dans 103 et 099 ;
  - « Ventes et achats » d'un dossier lié : 145, 159, 173, 187 (`{"v":"dos","t":"vach"}`), avec Journaux, Mois par mois, Suivi des pièces ;
  - « Charges » d'un dossier : 114, 126, 146, 160, 174, 188 (`{"v":"dos","t":"charges"}`) ;
  - « Stock et occasions » d'un dossier : 151, 165, 179 (`{"v":"dos","t":"stock"}`) et 197 à 208 (`x` : `reg`, `lp`, `dep`, `marge`) ;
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
- **Règles appliquées** : `cabinets.md`, « Nouveau PILIQI » ; `cahier/2`, parties 3 et 4, RG-BD-05 ; `isolation-et-lectures.md`, « Pour le propriétaire d'un cabinet », « Pour le propriétaire d'une société », « Liens entre cabinets et sociétés » ; `cahier/1` § 22 (EF-M18-01 à EF-M18-18, RG-M18-01 à RG-M18-07) ; S41, S59, S70, S73, S77, S78, S130, S131.
- **Tests** :
  - la base refuse toute autre clé que les huit pour un cabinet (clé étrangère) ;
  - aucun compte d'un cabinet n'ouvre le panneau d'un établissement : le serveur le refuse ;
  - une case retirée ferme sa lecture aussitôt ; un établissement non choisi n'est ni listé, ni ouvert, ni compté ;
  - chaque changement au journal d'audit du client, à celui du cabinet et au JET 130 de chaque établissement ajouté ou retiré ;
  - question : posée par le cabinet, répondue par un compte qui voit la pièce ; un compte ne voit que les questions des pièces qu'il voit ;
  - isolation : un cabinet ne lit jamais un établissement non ouvert, ni une pièce d'une case retirée, ni un autre client ; un collaborateur, seulement ses clients confiés ; test de chaque lecture par une adresse forgée ;
  - concurrence : retrait d'une case pendant une lecture : la lecture suivante est refusée ;
  - navigateur : chaque geste de chaque onglet et de 214 ; passer de Journaux à Mois par mois avec les données déjà chargées (zéro requête).
- **Vérification de l'isolation** : chaque ligne d'une table de lien a ses deux clés composées vers `liens_cabinet` ; aucune clé du cabinet vers une table d'établissement hors des tables de lien.
- **Types d'activité (TA)** : les autorisations d'achats et de stock du cabinet lié s'ouvrent dans les établissements « Revente d'articles », au lieu des clients « Commerce ou atelier » (TA, partie 5). Entrée : `cabinets.md` réécrit.
- **Marques** : « À revoir après une étude : S70, S73, S77, S78 ; corrections S130, S131 ; `cahier/4`, LP1 ».
- **Fait** : CI verte ; relecture par le relecteur de l'isolation et second contrôle.

#### L50 · Expert-comptable déclaré

- **But** : la société dont l'expert-comptable n'a pas encore d'espace le déclare et lui crée ses comptes.
- **Dépend de** : L49.
- **Entrée** : `cahier/2`, partie 3 (`comptes_expert_comptable`), validée.
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-cabinets.md`, `app-domain-caisse-charges-tableau.md`, `app-domain-facturation.md`, `app-domain-tenancy.md`, `app-filament.md`, `app-http-console-et-autres.md`, `database.md`, `resources-public-lang.md`, `tests-browser.md`, `tests-feature-1.md`, `tests-feature-2.md`, `tests-unit-et-appuis.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 17 fichiers : `RattacherLesExpertsComptables.php`, `AjouterUnExpertComptableAction.php`, `ChoisirLeMotDePasseDeLExpertComptableAction.php`, `CorrigerLAdresseDeLExpertComptableAction.php`, `InviterSonCabinetACreerSonEspaceAction.php` et 12 autres ;
  - reçoit de L01, déjà renommés, 9 fichiers, qu'il garde ensuite tels quels : `RattacherUneDeclarationAction.php`, `LienDuMotDePasseDeLExpertComptableMail.php`, `ExpertsComptablesDeclares.php`, `2026_10_02_100027_create_comptes_expert_comptable_table.php`, `lien-expert-comptable-invalide.blade.php` et 4 autres ;
  - adapte 23 fichiers : règles nouvelles (2 : `DeclarerSonExpertComptableAction.php`, `MenerUnCompteSansMagasin.php`) ; renvois aux fichiers retirés ou remplacés (21 : `CorrigerUneChargeAction.php`, `DeposerUneChargeAction.php`, `RenvoyerUneChargeAction.php`, `SaisirUneChargeAction.php` et 17 autres) ;
  - remplace `ChargesDeLaSociete.php` par `Charges.php` ;
  - retire 4 fichiers, ce que `cabinets.md` condamne (« Le cabinet hors des établissements de son client » : l'expert-comptable déclaré passe à l'espace de la société) : `AucunMagasin.php`, `TableauDeBordDeLaSociete.php`, `aucun-magasin.blade.php`, `tableau-de-bord-de-la-societe.blade.php` ;
  - tests : 19 fichiers de tests existants (4 gardés avec toutes leurs assertions, 15 adaptés comme le dit leur ligne, jamais affaiblis), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** : la déclaration dans 103 ; la page « Ventes et achats » de l'espace de la société, en lecture seule (S77) ; les pages Charges et TVA pour ses comptes ; le lien de 7 jours où la personne choisit son mot de passe.
- **Règles appliquées** : `cabinets.md`, « L'expert-comptable déclaré par une société », « Une société dont l'expert-comptable n'a pas encore d'espace », « Seul le propriétaire de la société déclare », « Le SIREN déclaré doit exister », « Le SIREN d'un cabinet déjà vérifié », « Déclarer remplace », « Pour chaque personne », « Ce compte n'a jamais son identifiant pour mot de passe », « PILIQI envoie à cette adresse un lien valable 7 jours », « Tant que la déclaration attend son cabinet », « La déclaration naît », « Le jour où un cabinet de ce SIREN est inscrit », « L'expert-comptable entre désormais », « Jusque-là, le cabinet n'apprend rien », « La déclaration prend fin aussi » ; `comptes-et-equipe.md`, « Expert-comptable de la société » ; protocole, point 2 (quatrième exception, et aucune unicité du SIREN déclaré hors de la société).
- **Tests** :
  - déclaration par le propriétaire seul, en redonnant son mot de passe ; SIREN inexistant ou inactif refusé ; SIREN d'un cabinet de code 69.20Y ou 69.20Z traité de même ; SIREN d'un cabinet vérifié : refus qui ne dit que ce que la recherche des cabinets montre déjà ;
  - deux sociétés déclarent le même SIREN : permis, sans rien apprendre l'une de l'autre ;
  - lien de 7 jours : valable, expiré, déjà utilisé ;
  - la page Ventes et achats : lecture seule, ni suivi des pièces, ni questions ;
  - jamais de vente ni d'encaissement (garde en base) ;
  - isolation : un expert-comptable déclaré ne voit que la société qui l'a déclaré ;
  - navigateur : chaque geste des écrans du lot.
- **Marques** : « Attend l'écran de la maquette : comptes de l'expert-comptable déclaré et sa page « Ventes et achats » (S139, `cabinets.md`, « Nouveau PILIQI ») ». « Entrée : le code 69.20Y avec 69.20Z, reporté dans `cabinets.md` (TA, D14) ». « À revoir après une étude : S77 ».
- **Fait** : CI verte ; relecture par le relecteur de l'isolation.

#### L51 · Journaux d'audit du cabinet et des dossiers

- **But** : qui lit quel journal d'audit, côté cabinet.
- **Dépend de** : L49.
- **Entrée** : `cahier/2`, parties 2 (`journal_audit`, `traces_audit`) et 12 (`telechargements_documents`), validées, pour le cabinet et ses dossiers.
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-cabinets.md`, `app-filament.md`, `tests-feature-2.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - reçoit de L01, déjà renommés, 1 fichier, qu'il garde ensuite tels quels : `IdentiteDansLeJournal.php` ;
  - adapte 3 fichiers : écrans refaits comme la maquette (3 : `JournalAuditDuCabinetResource.php`, `ListEntreesDuJournal.php`, `VoirEntreeDuJournal.php`) ;
  - tests : 1 fichier de tests existant (1 gardé avec toutes ses assertions), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** :
  - 215 « Journal d'audit » du cabinet entier (`{"v":"c","t":"audit"}`), vu par `claire` ;
  - 221 « Journal d'audit » des dossiers (`{"v":"audit"}`), vu par `claire`, `paul`, `ines`.
- **Règles appliquées** : `cabinets.md`, « Chaque action d'un compte du cabinet » ; `emails-audit-fichiers.md`, « Journal d'audit » ; S109, S110, S111.
- **Tests** :
  - le journal du cabinet entier : son propriétaire seul ;
  - le journal des dossiers : chaque compte n'y voit que les dossiers qui lui sont ouverts, avec ce qu'a fait le cabinet comme le client, et les événements de liaison ;
  - l'adresse IP des actions sensibles, à part, effacée au bout d'un an ;
  - isolation : aucun événement d'un dossier non ouvert ;
  - navigateur : chaque geste de 215 et 221.
- **Marques** : « À revoir après une étude : S109, S110, S111 ; anciennes maquettes n° 32 ».
- **Fait** : CI verte.

#### L52 · Messagerie et « Mon cabinet »

- **But** : les échanges entre le cabinet et son client, et la vue « Mon cabinet » de la société.
- **Dépend de** : L49.
- **Entrée** : `cahier/2`, partie 14 (`questions_dossier`, `demandes_documents`, `fils_messages`, `messages`), validée.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L52) ; le lot écrit tout ce qu'il décrit.
- **Écrans** :
  - 218 « Messagerie » (`{"v":"msgs"}`), vu par `claire`, `paul`, `ines`, `sarah`, `marc` ;
  - « Échanges » de chaque dossier : 122, 134, 141, 155, 169, 183, 196 (`{"v":"dos","t":"echanges"}`), vus par `claire`, `paul`, `ines`, `sarah`, `marc` ;
  - 088 « Vue d'ensemble » (`{"v":"mc","t":"over"}`), vu par `jmorel`, `srenaud`, `drak`, `nlebrun`, `shaddad`, `lfontaine`, `jmasson`, `cferrand` ;
  - 089 « À faire », 090 « Messages », 091 « Documents » (`{"v":"mc","t":"todo"}`, `msg`, `docs`), vus par `jmorel`, `srenaud`, `nlebrun`, `shaddad`, `lfontaine`, `jmasson`, `cferrand`.
- **Règles appliquées** : `cahier/1` § 22 (EF-M18) ; `emails-audit-fichiers.md`, « Fichiers reçus » (pièces jointes des messages, S114) ; S81 (« Mon cabinet » par la portée) ; S115 (60 e-mails par heure et par compte du cabinet, 200 par heure et par cabinet, une relance par jour et par question) ; S163 (un compte du cabinet ne voit que les fils des dossiers qui lui sont ouverts ; côté société, selon les droits sur « Mon cabinet ») ; S127.
- **Tests** :
  - fils : visibles seulement des comptes à qui le dossier est ouvert, et côté société selon « Mon cabinet » ;
  - limites d'e-mails du cabinet, aux deux bornes ;
  - « Mon cabinet » : propriétaire et administrateur de tous les établissements seulement ;
  - isolation : un client ne voit jamais un fil d'un autre client ;
  - navigateur : chaque geste de 218, des Échanges, de 088 à 091 ; ouvrir un fil déjà chargé (zéro requête).
- **Marques** : « Attend le choix de l'éditeur : réception des e-mails et adresse de collecte d'un dossier (S115, S116) ». « À revoir après une étude : S81, S115 ; corrections S127, S163 ».
- **Fait** : CI verte ; relecture par le relecteur de l'isolation.

### 3.9 Production comptable du cabinet (M01 à M18)

Ce qui vaut pour chaque lot de cette partie :

- **Entrée** : `cahier/2`, partie 13 « Production comptable du cabinet (M01 à M17) », validée, avec la partie 14 pour les pièces déposées et les documents remis, et la partie 16 pour le plan comptable général, les formulaires fiscaux et la liasse ; chaque table est de la société du cabinet (S40), avec ses clés vers `dossiers_cabinet` et `liens_cabinet`.
- **Écrans** : ceux de la maquette cités par le lot, vus par `claire`, `paul`, `ines`, `sarah` (et `marc` pour Synthèse, Fiche, Mission, Échanges), chacun selon ses rôles (L47) et ses dossiers ouverts. Un écran E-Mxx-nn du cahier que la maquette ne montre pas encore porte la marque « Attend l'écran de la maquette ».
- **Isolation** : chaque ligne appartient à la société du cabinet ; un dossier lié lit les pièces du client par `AccesDesCabinets` seulement (L49) ; un dossier non lié ne lit rien d'une société inscrite (S71) ; un collaborateur ne voit que ses dossiers ouverts ; jamais une donnée d'un client chez un autre.
- **Montants** : centimes entiers ; une écriture est équilibrée au centime ; une écriture validée ne se modifie plus et se corrige par contre-passation (R23).
- **Lois** : chaque calcul fiscal suit les textes en vigueur à la date de la période, cherchés sur Légifrance, le BOFiP et impots.gouv.fr, et la version des règles fiscales s'affiche (S106).
- **Recette** : les scénarios R01 à R37 de `cahier/1` § 33, sur le dossier fictif SAS Atelier Morel (SIREN fictif 001 234 566), passent au centime dans la famille `recette` des cas de référence.
- **Tests** : pour chaque exigence EF citée, un cas permis et un cas refusé ; pour chaque règle RG, ses limites de part et d'autre ; isolation entre deux cabinets, deux dossiers d'un même cabinet et deux collaborateurs ; concurrence sur chaque validation ; chaque geste de chaque écran en navigateur.
- **Vérification de l'isolation** : chaque table du lot entre dans `ReglesDIsolation` et dans `app:verifier-isolation`, avec ses clés composées et ses gardes (RG-BD-08).
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse pour tout calcul fiscal, et par le relecteur de l'isolation.
- **Marque commune** : « À revoir après une étude : équipe et rôles du cabinet (Q2) », pour chaque lot de L53 à L70, dont les gestes dépendent des rôles du dossier.

#### L53 · Dossiers et exercices (M01)

- **But** : le portefeuille des dossiers, la fiche en sept onglets, l'assistant de création, les exercices.
- **Dépend de** : L48, L49, L51.
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-filament.md`, `resources-public-lang.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - adapte 2 fichiers : écrans refaits comme la maquette (2 : `FicheDuClient.php`, `fiche-du-client.blade.php`) ;
  - ajoute les écrans 123, 135, 142, 156, 170, 184, qu'aucune ligne de `cahier/8` ne cite, les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** : « Synthèse » 111, 123, 135, 142, 156, 170, 184 (`{"v":"dos","t":"syn"}`) ; « Fiche » 112, 124, 136, 143, 157, 171, 185 (`{"v":"dos","t":"fiche"}`).
- **Exigences** : `cahier/1` § 5, EF-M01-01 à EF-M01-18, RG-M01-01 à RG-M01-06 ; E-M01-01 à E-M01-03.
- **Recette** : R21, pour les paramètres fiscaux datés du dossier repris (le calcul de la déclaration se rejoue en L60) : le dossier au régime simplifié jusqu'au 31/12/2026 se paramètre comme une société, `regime_tva` reel_normal daté du 01/01/2027 avec le rythme de sa CA3, trimestriel (`rythme_ca3`, daté et en ajout seul avec le régime, comme celui d'une société ; correction 4d du plan comptable ; recette réécrite, correction 4c ; `parametres_fiscaux_dossier_regime_tva_connu`, correction 4b, n'a pas de valeur pour le régime simplifié d'imposition) ; chaque changement du rythme ajoute une ligne `regime_tva` datée (`parametres_fiscaux_dossier.regler`).
- **Tests propres** : un dossier par SIREN dans le cabinet ; exercices consécutifs sans trou ; la fiche d'un dossier lié reprend les coordonnées copiées à l'activation, jamais lues en direct ; `parametres_fiscaux_dossier_regime_tva_connu` (correction 4b du plan comptable) : `regime_tva` à chacune des cinq valeurs du régime de TVA d'une société (reel_normal, franchise_en_base, simplifie_agricole, remboursement_forfaitaire_agricole, activite_exoneree) permis ; `reel_simplifie`, `franchise`, une valeur vide ou en majuscules refusés en base ; un autre paramètre à une valeur hors de cette liste permis ; un dossier au régime simplifié jusqu'au 31/12/2026 (R21, corrections 4c et 4d du plan comptable) : `regime_tva` reel_normal trimestriel daté du 01/01/2027 permis, `reel_simplifie` refusé, puis reel_normal mensuel daté du 01/04/2027 permis, la ligne du 01/01/2027 restant telle quelle ; un exercice du dossier ouvert le 01/04/2026 et clos le 31/03/2027 (EF-M01-03) : reel_normal daté du 01/04/2027, avec son rythme, permis ; `parametres_fiscaux_dossier_rythme_du_reel` (correction 4d du plan comptable) : reel_normal avec `rythme_ca3` mensuel ou trimestriel permis ; reel_normal sans rythme refusé ; un rythme sur une ligne `regime_tva` franchise_en_base ou simplifie_agricole, ou sur un autre paramètre (`imposition`), refusé ; `MENSUEL`, `annuel` ou une valeur vide refusés ; une modification ou un effacement d'une ligne refusés (ajout seul), une seconde ligne `regime_tva` à la même date refusée ; isolation : le paramètre d'un dossier d'un autre cabinet jamais lu ; navigateur : régler le régime de TVA du dossier avec le rythme de sa CA3.
- **Marques** : « Attend l'écran de la maquette : assistant de création (E-M01-03) ». « À revoir après une étude : client pas sur PILIQI (en cours) ».
- **Part de la société** (décision de l'éditeur du 9 décembre 2026, « Toute la comptabilité » ; module 11 de la maquette, seconde partie ; `cahier/4`, CS1 ; tables de la partie 11 de `cahier/2`) : `exercices_comptables`, un exercice par exercice de la société, ses dates tirées de sa date de clôture (`changements_fin_exercice`), et sa tenue (`comptabilite.md` : « Tenue dans PILIQI », « Tenue par mon cabinet », « Tenue hors de PILIQI par mon expert-comptable »), choisie par le propriétaire seul, depuis l'espace de sa société (`exercice_comptable.tenue`) ; `exercices_comptables_cabinet_lie_avec_les_acces_exiges` et les trois déclencheurs qui refusent le retrait d'un accès exigé sans la reprise (`liens_cabinet_tous_les_etablissements_d_un_exercice_tenu_par_le_cabinet`, `autorisations_cabinet_case_d_un_exercice_tenu_par_le_cabinet`, `partages_dossier_banque_d_un_exercice_tenu_par_le_cabinet`, sur les tables de L48 et L49) ; `lien_id`, `reprise_le`, `reprise_motif` et `exercice_comptable.reprendre` ; l'état « à reprendre » calculé depuis `liens_cabinet` ; `exercices_comptables_tenue_avant_la_premiere_saisie`, qui lit `ecritures_societe`, se code en L55, et ses branches qui lisent `documents_remis` en L67 ; tests : seul le propriétaire choisit la tenue ; « Tenue par mon cabinet » refusée pour un lien qui n'ouvre qu'une sélection d'établissements, pour chacune des sept cases décochée tour à tour, sans le partage de la banque, pour une déclaration ou un cabinet non vérifié, et acceptée avec tous les accès ; le retrait d'un accès exigé refusé sans la reprise par chacun des trois déclencheurs, accepté avec elle dans la même transaction ; la fin du lien du côté du cabinet rend l'exercice « à reprendre » sans écrire dans la société ; un exercice qui en chevauche un autre refusé ; un compte d'un cabinet, un administrateur, un comptable et un vendeur refusés. Le contrôle des accès exigés lit, en plus des tables du lien, le seul état de vérification et d'activité du cabinet lié, celui de « Mon cabinet » (LP-48), et aucune autre donnée d'une autre société (troisième contrôle, M2) ; test : un cabinet non vérifié, puis suspendu, refusé ; aucune requête du contrôle ne lit une autre colonne de la société du cabinet. `exercices_comptables.sans_comptabilite_anterieure` (troisième contrôle, A6) : le propriétaire seul déclare le premier exercice d'une société sans comptabilité antérieure (`exercices_comptables_premier_exercice_sans_comptabilite_anterieure`) ; tests : permis sur le premier exercice ; refusé sur un exercice qui en suit un autre, par un autre compte que le propriétaire, après la première étape de la clôture, ou dans un exercice qui a des à-nouveaux validés ; son retrait refusé après une écriture validée.

#### L54 · Plan comptable, tiers et journaux (M02)

- **But** : le plan de comptes du dossier, les fiches de tiers, la grille des journaux et des périodes.
- **Dépend de** : L53.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L54) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : « Comptes » 117, 129, 149, 163, 177, 191 (`{"v":"dos","t":"comptes"}`).
- **Exigences** : `cahier/1` § 6, EF-M02-01 à EF-M02-11, RG-M02-01 à RG-M02-04 ; E-M02-01 à E-M02-03.
- **Recette** : R22 et R23, scénarios de M02 (`cahier/1` § 6), se jouent en L55, dès que la saisie existe.
- **Tests propres** : un compte utilisé ne se supprime pas, il devient inactif ; une période clôturée refuse toute écriture.

#### L55 · Saisie des écritures (M04)

- **But** : la saisie au kilomètre, la saisie guidée, les modèles et abonnements, l'import.
- **Dépend de** : L54.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L55) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : « Écritures » 116, 128, 148, 162, 176, 190 (`{"v":"dos","t":"ecr"}`).
- **Exigences** : `cahier/1` § 8, EF-M04-01 à EF-M04-13, RG-M04-01 à RG-M04-07 ; E-M04-01 à E-M04-04.
- **Recette** : R08 (3 factures de 312 000, 18 650 et 300 000 HT à 20 % : débit = crédit = 756 780) ; R22 et R23, scénarios de M02 joués ici : R22 (facture du 15/09/2027 saisie le 01/12/2027, septembre clôturé : écriture au 01/10/2027, date de survenance 15/09/2027) ; R23 (écriture validée : modification refusée, contre-passation proposée et liée).
- **Tests propres** : une écriture déséquilibrée ne se valide pas ; totaux et écart en pied calculés dans la page sans appel au serveur.
- **Marques** : « Attend l'écran de la maquette : modèles et abonnements, import (E-M04-03, E-M04-04) ».
- **Part de la société** (décision de l'éditeur du 9 décembre 2026, « Toute la comptabilité » ; module 11 de la maquette, seconde partie ; `cahier/4`, CS1 ; tables de la partie 11 de `cahier/2`) : `ecritures_societe` et `lignes_ecriture_societe` : `ecriture_societe.saisir`, `ecriture_societe.valider`, `ecriture_societe.extourner`, journaux `OD`, `IN` et `AN`, par le même code que la saisie du dossier, par le propriétaire ou l'expert-comptable déclaré seuls ; tests : une écriture datée d'une période figée refusée ; une écriture déséquilibrée d'un centime refusée à la validation ; une écriture validée ni modifiée ni effacée ; un compte hors du PCG et des subdivisions de PILIQI refusé ; un compte de TVA de `4452` à `4458` refusé dans une écriture saisie ou d'inventaire, sauf `44586` et `44587` dans une écriture d'inventaire (la TVA déclarée ne naît que des documents, des charges et des déclarations de TVA) ; une écriture d'`OD` datée avant la dernière validée de son journal refusée ; une écriture dans un exercice tenu par le cabinet, hors de PILIQI ou « à reprendre » refusée, et acceptée dans un exercice repris ; le déclencheur `exercices_comptables_tenue_avant_la_premiere_saisie` (L53 crée sa table, ce lot le code ; L67 ajoute ses branches qui lisent `documents_remis`) : le passage de `piliqi` à une autre tenue refusé après la première écriture enregistrée validée autre que les à-nouveaux, accepté avec les seuls à-nouveaux, et accepté vers « Tenue par mon cabinet » pour un exercice copié au rattachement sans écriture validée depuis ; le passage de cabinet_lie à une autre tenue refusé hors de la reprise ; deux onglets qui valident dans le même journal donnent deux numéros qui se suivent (groupe `concurrence`).

#### L56 · Collecte et pré-comptabilisation (M03)

- **But** : la file des pièces à traiter, leur proposition d'écriture, les pièces manquantes ; les pièces de PILIQI d'un client lié arrivent d'elles-mêmes.
- **Dépend de** : L55, L49.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L56) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : « Pièces » 113, 125, 144, 158, 172, 186 (`{"v":"dos","t":"pieces"}`).
- **Exigences** : `cahier/1` § 7, EF-M03-01 à EF-M03-11, RG-M03-01 à RG-M03-04 ; E-M03-01 à E-M03-03.
- **Règles** : S45 (pour les ventes d'un établissement PILIQI, la CA3 reprend la répartition des encaissements de l'e-reporting ; le lettrage ne sert qu'aux ventes faites hors de PILIQI) ; S90 (le cabinet peut recevoir, pour ses dossiers non liés, les factures d'autres plateformes agréées) ; S113, S114.
- **Recette** : R26, scénario de M18 (`cahier/1` § 22) joué ici avec la file des pièces (facture d'achat de 22 380 TTC reçue dans l'espace société : dans la file du cabinet en moins d'une minute, badge « espace société », une seule pièce dans PILIQI).
- **Marques** : « Attend le choix de l'éditeur : service de lecture des pièces (OCR), plateformes agréées autres que SUPER PDP, réception des e-mails (S115, S116) ». « À revoir après une étude : S90, S113, S114 ».

#### L57 · Banque (M05)

- **But** : le flux bancaire, les règles d'affectation, le rapprochement.
- **Dépend de** : L56, L37.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L57) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : « Banque » 115, 127, 147, 161, 175, 189 (`{"v":"dos","t":"banque"}`) ; 092 « Banque » de la société (`{"v":"mc","t":"banque"}`), vu par `jmorel`, `srenaud`, `nlebrun`, `shaddad`, `lfontaine`, `jmasson`, `cferrand`, où la société dépose une pièce sur la ligne demandée.
- **Exigences** : `cahier/1` § 9, EF-M05-01 à EF-M05-11, RG-M05-01 à RG-M05-04 ; E-M05-01 à E-M05-03 ; formats CFONB, CAMT et OFX (`cahier/1` § 30).
- **Recette** : R10 (512, novembre 2027, ouverture 4 138 020 au débit : débits 1 653 000, crédits 4 186 940, solde 1 604 080 au débit) ; R11 (relevé 1 190 030, remise de 348 000 non créditée, prélèvements de 64 250 et 1 800 non comptabilisés : 1 538 030 des deux côtés, écart 0) ; R27, scénario de M18 joué ici avec l'écran Banque de la société (pièce du virement de 45 000 déposée par la société sur la ligne : demande passée à « reçu »).
- **Marques** : « Attend le choix de l'éditeur : agrégateur bancaire, EBICS ou DSP2 (S116) ». « À revoir après une étude : partage « banque en lecture seule » (S73) ».
- **Part de la société** (décision de l'éditeur du 9 décembre 2026, « Toute la comptabilité » ; module 11 de la maquette, seconde partie ; `cahier/4`, CS1 ; tables de la partie 11 de `cahier/2`) : `affectations_operations_bancaires` : `operation_bancaire.affecter`, en une ou plusieurs parts dont la somme égale l'opération, et `operation_bancaire.contre_passer_affectation` ; le journal de banque de la société (`BQ01`…, un par compte bancaire, PCG art. 1215-51), le lettrage des fournisseurs par l'affectation, la remise d'espèces par `58`, les remises de cartes et les versements des paiements en ligne avec leurs frais en `6278`, une opération sans document en `4711` ; l'acompte du régime simplifié agricole en `44581` ; l'état de la TGCA en `44572`, son paiement arrondi à l'euro avec l'écart d'au plus 0,50 € en `658` ou `758` ; cas 2 (la remise d'espèces, ses deux écritures : `512…` débit, `58` crédit au journal de banque ; `58` débit, `530` crédit au journal `CA-ESP` de l'établissement), 14 (le versement), 18, 31 (les acomptes) et 33 (la TGCA : `44572` débit 11,54, `658` débit 0,46, `512101` crédit 12,00) de la famille `ecritures` ; dépend aussi de L37 ; tests : la somme des parts égale l'opération ou elle est refusée ; une affectation se contre-passe et ne s'efface jamais ; une facture d'achat payée par une affectation est lettrée ; deux affectations de la même opération qui la dépasseraient : la seconde refusée (groupe `concurrence`) ; une opération non affectée reste hors du FEC et bloque la clôture. Règles G du 09/12/2026 : le règlement d'une facture d'achat en devise qui la solde porte l'écart de change en `656` ou `756` (cas 46 : 10,00 € de perte, 5,00 € de gain), jamais un règlement partiel ; le remboursement d'une TVA étrangère obtenu crédite `4673` ; les frais du prestataire de paiement en ligne s'écrivent une seule fois : en `6278` à l'affectation du versement, ou par le lettrage de `401` de sa facture de frais saisie en charge : l'affectation d'un versement dont les frais sont déjà dans une charge validée du prestataire lettre `401` de cette charge au lieu de porter `6278` (cas 14 ; test : chaque frais une seule fois dans le grand livre).

#### L58 · Lettrage et balance âgée (M06)

- **But** : lettrer les comptes de tiers, à la main et automatiquement, et la balance âgée.
- **Dépend de** : L57.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L58) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : dans « Comptes » (L54) ; la balance âgée.
- **Exigences** : `cahier/1` § 10, EF-M06-01 à EF-M06-10, RG-M06-01 à RG-M06-03 ; E-M06-01 à E-M06-03.
- **Recette** : R12 (client C0108, 3 factures, 3 règlements dont un acompte : lettres A et B soldées, c partiel, solde 328 000 au débit) ; R13 (5 clients au 30/11/2027 : total 2 196 200, plus de 90 jours 298 000).
- **Marques** : « Attend l'écran de la maquette : balance âgée et lettrage automatique (E-M06-02, E-M06-03) ». « Attend le choix de l'éditeur : la copie au rattachement limitée aux établissements de la déclaration et à la société sans établissement (QE17, plan, partie 5) ».
- **Part de la société** (décision de l'éditeur du 9 décembre 2026, « Toute la comptabilité » ; module 11 de la maquette, seconde partie ; `cahier/4`, CS1 ; tables de la partie 11 de `cahier/2`) : `lettrages_societe` et `lignes_lettrage_societe` : `lettrage_societe.faire` et `lettrage_societe.defaire` sur les lignes d'un même compte et d'un même auxiliaire, écritures générées comprises (désignées par leur document), à somme nulle ; tests : un lettrage déséquilibré d'un centime refusé ; une ligne dans deux lettrages actifs refusée ; un lettrage défait garde ses lignes. La copie au rattachement (LP-66 ; plan, module 16, dont ce lot est le dernier qui crée une table qu'elle lit, et module 17 pour ce qu'elle copie des lots L60 à L69) : dans la transaction du rattachement d'une déclaration à son cabinet, les exercices tenus dans PILIQI, leurs écritures, générées comprises, leurs lettrages et les charges de la société arrivent dans le dossier, limités aux établissements de la déclaration et à la société sans établissement (troisième contrôle, B2 ; en attente de la réponse de l'éditeur à Q1, QE17) ; tests, avec une déclaration qui n'ouvre que l'établissement A d'une société de deux établissements : une écriture générée d'une facture de B, et l'affectation bancaire de la société qui solde cette facture (`411` du client de B, son `CompAuxLib`), ne sont pas copiées ; un lettrage qui réunit une ligne de A et une ligne de B n'est pas copié, un lettrage des seules lignes de A l'est ; une charge de B n'est pas copiée, une charge de « Toute la société » l'est ; avec une déclaration de tous les établissements, tout est copié ; rien d'une autre société n'est lu et aucune ligne de la société ne change ; une copie qui échoue annule le rattachement ; une seconde copie de la même ligne refusée ; la part du module 17 (CA3 notées et crédits de TVA en L60, immobilisations en L61, clôtures en L64, FEC archivés en L65, liasse en L66, comptes annuels en L67) se code et se teste dans ces lots, qui créent leurs tables de destination, chacun avec le refus de ce qui cite B.

#### L59 · Éditions (M07)

- **But** : consultation de compte, journal, centralisateur, grand livre, balance, recherche d'écritures.
- **Dépend de** : L58.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L59) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : dans « Comptes » et « Écritures ».
- **Exigences** : `cahier/1` § 11, EF-M07-01 à EF-M07-08, RG-M07-01 à RG-M07-03 ; E-M07-01 à E-M07-03 ; exports PDF et XLSX (S112).
- **Recette** : R01 (balance 2026 à six colonnes : ouverture 24 460 000, mouvements 342 333 000, clôture 109 592 000, débit égal au crédit dans chaque paire) ; R02 (bénéfice 2026 de 9 815 000) ; R10, rejoué sur le grand livre du 512 (L57).
- **Marques** : « À revoir après une étude : S112 ».
- **Part de la société** (décision de l'éditeur du 9 décembre 2026, « Toute la comptabilité » ; module 11 de la maquette, seconde partie ; `cahier/4`, CS1 ; tables de la partie 11 de `cahier/2`) : les éditions de la société (journaux, grand livre, balance, balance âgée), par le même code que celles du dossier ; test : la balance de la société égale les totaux de son export.

#### L60 · TVA du dossier et déclarations (M08)

- **But** : la déclaration de TVA du dossier, son accord par le propriétaire du client, sa télétransmission, l'IS et l'échéancier fiscal.
- **Dépend de** : L59, L35, L41.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L60) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : « TVA » 118, 130, 150, 164, 178, 192 (`{"v":"dos","t":"tva"}`) ; 094 « Déclarations » de la société (`{"v":"mc","t":"decl"}`), vu par `jmorel`, `srenaud`, `nlebrun`, `shaddad`, `lfontaine`, `jmasson`, `cferrand` ; 217 « Échéancier » (`{"v":"ech"}`), vu par `claire`, `paul`, `ines`, `sarah`, `marc`.
- **Exigences** : `cahier/1` § 12, EF-M08-01 à EF-M08-21 (dont la marge EF-M08-15, la TVA estimée, les droits à déduction, OSS, DOM, recharges et dépôt-vente), RG-M08-01 à RG-M08-04 (RG-M08-01 : montants déclarés arrondis à l'euro, écart sur un compte paramétrable) ; E-M08-01 et E-M08-03 ; E-M08-02 (acomptes et solde d'IS) se code en L66, une fois le résultat fiscal calculé.
- **Règles** : S80 (le propriétaire seul donne l'accord sur la CA3 préparée par le cabinet, ou pose une question ; le cabinet télétransmet dès l'accord ; une société sans cabinet lié ne prépare pas sa CA3 dans PILIQI) ; S98, S99, S100 ; S15, S16 ; Q5.
- **Calculs** : arrondi à l'euro ligne par ligne sur la CA3 seulement (123 449 → 1 234 €, 49 centimes au compte d'arrondi) ; ligne 22 = ligne 27 de la déclaration déposée juste avant, ou le crédit de départ, plus la part refusée en la forme de chaque décision notée, lue par LP-68, dont la période du report est celle de la CA3 (`report_periode` ; L35 ; corrections 4c et 4d du plan comptable), que la demande soit portée par une CA3 que le cabinet a télétransmise ou par une note de la société, une seule fois, jamais selon l'instant de la note ni celui de la préparation, une demande annulee ne comptant pas ; une préparation de cette période pas encore télétransmise revient à reprendre (`declaration.reprendre_apres_decision`), une CA3 déjà télétransmise ne change pas ; la CA3 se prépare au rythme en vigueur pour sa période : celui de `parametres_fiscaux_dossier` (`rythme_ca3`) pour un dossier sans client lié, celui de la société lu par LP-37 pour un client lié (correction 4d du plan comptable).
- **Recette** : R09 (CA3 d'octobre 2027, encaissements 7 150 000 HT, déductible 698 200 : ligne 08 1 430 000, ligne 28 731 800 ; écriture 44571 débit 1 430 000, 44566 crédit 698 200, 44551 crédit 731 800) ; R21 (dossier au régime simplifié jusqu'au 31/12/2026, `regime_tva` reel_normal trimestriel daté du 01/01/2027, recette réécrite, corrections 4c et 4d du plan comptable ; chiffre d'affaires 2026 de 64 000 000 : CA3 trimestrielle dès le premier trimestre 2027, au rythme que dit le paramètre du dossier, dernière CA12 du 01/01/2026 au 31/12/2026, bornée comme pour une société par `declarations_fiscales_derniere_ca12_du_dossier`, déposée avant le 04/05/2027, aucun acompte en 2027).
- **Marques** : « Attend le choix de l'éditeur : partenaire EDI pour la télétransmission (`cahier/1` § 30, S116) ». « À revoir après une étude : S80, S98, S99, S100 ; S15, S16 (points de loi) ; anciennes maquettes n° 1 (coefficient de déduction, remboursement du crédit, arrondi de la CA3) et n° 8 (CA3 expliquée) ».
- **Part de la société** (décision de l'éditeur du 9 décembre 2026, « Toute la comptabilité » ; module 11 de la maquette, seconde partie ; `cahier/4`, CS1 ; tables de la partie 11 de `cahier/2`) : l'écriture de liquidation de chaque CA3 de la société au journal `TV`, ses montants lus de la TVA de la période (`TvaDeLaPeriode`), jamais des soldes : chaque `44571…` débit de la TVA collectée qu'elle déclare, retards compris, `44574`, `4452` et `44573` débit, `44562` et `44566` crédit, `44567` crédit du crédit reporté, `44551` crédit ou `44567` débit du crédit de la période (ligne 25), puis `44583` débit et `44567` crédit du remboursement demandé (ligne 26 notée ou copiée ; quatrième contrôle, D3 et Q1), écart d'arrondi en `658` ou `758` borné à 0,50 € par ligne arrondie plus l'excédent de la taxe portée à la base × le taux ; l'écriture se génère une seule fois, quand chaque période d'avant est déclarée ou notée et que sa ligne 22 s'accorde à la chaîne, décisions de remboursement comprises (une période d'avant ni déclarée ni notée fait attendre chaque période qui la suit, même quand une période déclarée après elle ancre de nouveau la chaîne du crédit) (correction 4d du plan comptable) : d'ici là, ni écriture ni alerte d'écart, seulement l'« À faire » du propriétaire qui dit ce qui manque, et la clôture bloquée ; un écart au-delà de la borne attend tant qu'une demande d'une période d'avant, non annulee, n'a pas de décision notée ; une fois générée, elle ne se recalcule jamais ; une CA3 notée au-delà de la borne quand rien ne lui manque, sans écriture, avec l'alerte et la clôture bloquée ; la déclaration annuelle du régime simplifié agricole (CA12A) et la dernière CA12 ou CA12E, notées, par la même écriture générée, `44581` crédit des acomptes imputés ; la demande de remboursement d'un crédit dans l'écriture de liquidation de sa déclaration (`44583` débit, `44567` crédit de la ligne 26), le remboursement reçu soldant `44583` par la banque ; l'écriture de la décision sur un remboursement (`remboursements_credit_tva`, L35 ; correction 4b du plan comptable), au journal `TV`, datée de la décision : la part imputée sur une dette fiscale au débit du compte de la dette réglée (`444`, `44551` ou `447`), la part refusée en la forme en `44567` débit, son montant revenant sur la ligne 22 de la période que dit la décision (`report_periode`, correction 4d du plan comptable), la part refusée au fond en `6352` « Taxe sur le chiffre d'affaires non récupérables » débit (PCG 2026, page 144), `44583` crédit de leur somme, la part versée soldant `44583` par l'opération bancaire affectée, une décision sans part imputée ni refusée sans écriture, une demande annulee gardant l'écriture déjà générée de sa décision ; cas 17, 17 bis (autoliquidation), 17 ter (crédit reporté), 17 quater (encaissement en retard), 17 quinquies (remboursement demandé), 17 sexies (décision sur le remboursement), 31 et 32 ; tests : chaque cas équilibré au centime ; après chaque CA3, le solde cumulé de chaque compte de TVA sur les écritures que les CA3 ont comptées revient à zéro, sauf `44585…`, `44567` et `44551` ; l'encaissement en retard du cas 17 quater : `4457111` créditeur de 100,00 entre les deux CA3, soldé par celle de mars ; une CA3 notée de 900 € pour 1 000,00 € calculés : aucune écriture, alerte, clôture refusée ; l'écart de 0,11 € du cas 17 accepté sous sa borne ; le cas 17 quinquies : 1 000 € demandés et 2 000 € reportés, `44583` débit 1 000,00, `44567` débiteur de 2 000,00 après la liquidation, `44583` soldé par le virement reçu ; sans sa ligne 26, la même note au-delà de la borne, sans écriture ; le cas 17 sexies : décision du 15/03, `44551` débit 200,00, `44567` débit 300,00, `6352` débit 100,00, `44583` crédit 600,00, puis le virement du 22/03, `512101` débit 400,00, `44583` crédit 400,00, `44583` soldé ; la décision notée le 16/03 avec la période de son report, mars, pas encore déclarée (correction 4d du plan comptable ; les tests de la correction 4c, qui suivaient l'instant de la note, remplacés) : la CA3 de février, notée le 15/03, ne porte pas les 300,00 sur sa ligne 22, et mars les porte ; la même décision notée le 20/04 avec la période mars, mars noté le 18/04 avec sa ligne 27 tapée avec les 300,00 : jusqu'au 20/04, la liquidation de mars attend, sans écriture ni alerte, avec l'« À faire » « Une décision sur le remboursement demandé pour janvier 2026 est à noter : la liquidation de mars l'attend. », puis se génère, une seule fois, sans écart, créditant `44567` de toute sa ligne 22 ; avril ne les porte pas ; le refus, comme période du report, d'une période notée déjà liquidée : la branche de `remboursements_credit_tva_decision_une_seule_fois` et son test en L37 ; une demande annulee après sa décision : l'écriture de sa décision reste, sa part refusée en la forme ne revient plus ; liquidation qui attend : avril noté avant mars, avril sans écriture ni alerte d'écart, avec l'« À faire » « La CA3 de mars 2026 est à noter : la liquidation d'avril l'attend. », clôture refusée ; mars noté ensuite : l'écriture de mars, puis celle d'avril, générées une seule fois ; une correction de mars faite ensuite : l'extourne de mars et sa nouvelle écriture, celle d'avril jamais régénérée ; après la levée d'une suspension, mars, finie avant la levée, ni déclarée ni notée, avril noté, qui ancre de nouveau la chaîne, et mai noté : avril et mai attendent tous deux mars, sans écriture ni alerte d'écart ; mars noté : les écritures de mars, d'avril et de mai se génèrent, une seule fois chacune ; une note au-delà de la borne quand la demande de janvier attend sa décision : attente sans alerte, puis, la décision notée sans rien changer à l'écart, l'alerte ; une décision versée en entier, sans écriture ; une part imputée sur `444`, puis sur `447`, chacune au débit de son compte. Copie au rattachement (LP-66, part du module 17 ; plan, module 17) : les CA3 notées de la société (`ca3_societe`, la note que nulle autre ne remplace, LP-64), ses crédits de départ (`credits_de_tva`, LP-35) et ses remboursements de crédit arrivent dans le dossier en `declarations_fiscales` (statut `deposee_par_la_societe`, `copie_source_uuid`) ; tests : chaque période copiée une fois, d'après sa dernière note, une note remplacée non copiée ; une seconde copie de la même note refusée (unicité (dossier_id, copie_source_uuid)) ; rien d'une autre société lu ; une copie de la CA3 d'un cabinet lié précédent (`source` deposee_par_le_cabinet) jamais copiée dans le dossier. Copie de la CA3 du cabinet lié dans la société (`charges-et-tva.md`, « Déclaration de TVA (CA3) » ; `cabinets.md`, fin du lien ; QE18 tranchée le 9 décembre 2026 ; plan, module 17) : les colonnes de la copie de `ca3_societe` (`source`, `lien_id`, `transmission_source_id`, `accuse_le`, `ca3_societe_source_et_auteur`, `ca3_societe_une_copie_par_transmission`, la clé composée vers `liens_cabinet`) et leurs branches de `ca3_societe_note_valable`, `ca3_societe_societe_active` et `ca3_societe_compte_qui_note` ; la tâche `declaration.accuse_recu` (origine `systeme`), jamais un geste du cabinet : à l'accusé d'une CA3 ou d'une déclaration annuelle acceptée, dans sa propre transaction, elle lit, par LP-67 seule (`isolation-et-lectures.md`, « Liens entre cabinets et sociétés »), la transmission, sa déclaration et ses cases dans la société du cabinet, filtrées par elle et par la transmission, et écrit la copie dans la société cliente du lien du dossier, filtrée par elle (formulaire, période, lignes 26 et 27 et TVA nette due des cases 26, 27 et 28, une case absente valant 0, acomptes imputés, date de dépôt de l'accusé, fichier de l'accusé copié) ; elle se rejoue sans doublon, rejoue un conflit d'unicité de la période, ne copie jamais un accusé antérieur à celui de la dernière copie de la période, sans alerte, et lève une alerte dans l'« À faire » du propriétaire et du chef de mission à tout autre refus ; la copie déclare la période, ancre la chaîne, génère son écriture de liquidation dans un exercice que tient la société (jamais en tenue cabinet_lie non repris) et reste à la société à la fin du lien ; `declaration.transmettre` refusé dès la suspension, la résiliation, la révocation ou la fermeture de la société cliente ; pendant la suspension, la préparation, la valeur, l'envoi au client et l'accord refusés de même, même pour une période antérieure ; après la levée (`charges-et-tva.md`, « Société suspendue, résiliée, révoquée ou close », règle réécrite le 09/12/2026 ; correction 4b du plan comptable), chaque période qui n'a dans PILIQI ni CA3 déposée, ni note, ni copie se prépare de nouveau comme avant la suspension, une période finie avant la levée comprise, et une période dont la transmission a été rejetée aussi, une transmission rejetée ne comptant pas comme une CA3 déposée ; une période déjà copiée ou déjà notée par la société est refusée à la préparation, à l'envoi au client et à la télétransmission, l'état de la société et le seul fait de la note lus par LP-68 (`isolation-et-lectures.md`, espace du cabinet ; correction 4c du plan comptable) ; la CA3 que le cabinet prépare reprend sur sa ligne 22 la part refusée en la forme de chaque décision lue par LP-68 dont la période du report est la sienne (voir « Calculs ») ; LP-68 rend chaque demande non annulee de la société, portée par une CA3 que ce cabinet a télétransmise ou par une note de la société, avec sa décision : la période et le montant de la demande, la date de la décision, l'instant de sa note, ses quatre parts et la période de son report (élargie à la correction 4d du plan comptable) ; la tâche `declaration.reprendre_apres_decision` (origine `systeme`, correction 4d), lancée après la note d'une décision qui a une part refusée en la forme dans une société qui a un lien actif, ramène à reprendre, dans le dossier du lien, la CA3 de la période du report préparée et pas encore télétransmise (statut en_preparation, accord effacé), et lève une alerte quand elle est déjà télétransmise ; `declaration.transmettre` refusé pour une CA3 dont la ligne 22 n'est plus celle que donnent la chaîne et les décisions lues par LP-68 ; la tâche `declaration.accuse_recu` écrit la demande de remboursement d'une copie dont la ligne 26 est positive, ou lui fait suivre celle de la ligne qu'elle remplace quand la ligne 26 est la même ; quand elle change, elle annule la demande de la ligne remplacée, avec sa décision, gardées en historique, et écrit la nouvelle, sans décision, quand la nouvelle ligne 26 est positive : la copie n'est jamais refusée pour une décision notée (correction 4d du plan comptable) ; la dernière CA12 et la dernière CA12E d'un dossier sans client lié sont bornées comme pour une société (`declarations_fiscales_derniere_ca12_du_dossier`, R21 et EF-M01-03 réécrites) ; tests : une CA3 acceptée copiée avec ses montants, sa date de dépôt et son accusé ; une CA3 qui demande un remboursement copiée avec sa ligne 26, et sa liquidation celle du cas 17 quinquies ; une CA12A acceptée copiée avec ses acomptes imputés ; rien sans accusé (envoyee, deposee, rejetee) ; l'écriture de la copie générée en tenue piliqi, aucune en tenue cabinet_lie non reprise, générée à la reprise ; une copie au-delà de la borne sans écriture, avec l'alerte et la clôture bloquée ; refusés en base : une copie sans lien, sans transmission ou sans instant d'accusé, une copie avec un auteur, une note sans auteur, une copie d'un lien jamais actif, une note d'une période copiée tant que le lien est actif, une copie qui remplacerait une copie d'accusé postérieur ; isolation : la copie ne s'écrit que dans la société cliente du lien, une copie qui citerait le lien d'une autre société refusée (clé composée), LP-67 ne lit que la transmission traitée et ses cases, filtrées par le cabinet qui l'a envoyée, jamais une transmission d'un autre cabinet, et aucun geste du cabinet ne l'appelle (appelée hors de la tâche `declaration.accuse_recu`, elle lève `Introuvable`), LP-64 la lit par qui voit la TVA de la société, jamais un compte du cabinet depuis l'espace de la société ; un accusé reçu après la suspension de la société cliente : copie permise ; une télétransmission après la suspension refusée ; reprise après la levée (correction 4b du plan comptable), société au mensuel suspendue le 15/03 et réactivée le 20/05 : le 19/05, la préparation, la valeur, l'envoi, l'accord et la télétransmission de mars, chacun refusé ; le 20/05, mars, finie avant la levée et sans CA3, préparée, envoyée, accordée et télétransmise : permis, et sa copie arrive à l'accusé ; mars déjà copiée : préparation refusée ; mars déjà notée par la société : préparation, envoi et télétransmission refusés (LP-68) ; une transmission rejetée : préparation de nouveau permise, et note de la société permise ; tant que mars n'est ni déclarée dans PILIQI ni notée et qu'avril ne l'est pas non plus, avril et mai sont des estimations sans crédit reporté ; avril copiée, mars toujours sans CA3 : mai part de la ligne 27 d'avril (correction 4c du plan comptable) ; une fois mars copiée, avril encore sans CA3, la ligne 22 d'avril est la ligne 27 de mars ; LP-68 : chaque lecture permise au collaborateur comptable et au chef de mission de l'équipe du dossier, refusée à un autre cabinet, par un lien terminé, à un membre hors de l'équipe, à un assistant ou à un membre en consultation, et aucun montant d'une CA3 notée rendu ; chaque demande non annulee rendue avec sa décision, qu'elle soit portée par une CA3 de ce cabinet ou par une note de la société, avec ses champs seuls (jamais `demandee_le`, le compte de la dette ni l'auteur), jamais une demande annulee ni celle de la copie d'un autre cabinet ; ligne 22 du cabinet (correction 4d du plan comptable ; les tests de la correction 4c, qui suivaient l'instant de la note et celui de la préparation, leurs limites à 9 h 59 et à 10 h 01 comprises, remplacés) : 300 € refusés en la forme, la décision notée par la société le 20/04 avec la période mars : la CA3 de mars, préparée le 19/04 et accordée le 19/04, revient à reprendre (statut en_preparation, accord effacé, l'« À faire » de l'équipe et celui du propriétaire de la société le disent), `declaration.transmettre` refusé d'ici là ; préparée de nouveau, elle porte les 300 € une seule fois, et sa copie se liquide sans écart ; avril ne les porte pas ; la même décision avec la période avril : mars ne change pas, avril les porte ; une demande portée par une note de la société : la CA3 du cabinet la porte de même ; une demande annulee : aucune CA3 ne la porte ; une CA3 de mars déjà télétransmise : elle ne change pas, et l'alerte se lève ; isolation : la tâche n'écrit que dans le dossier du lien de la société, jamais dans un autre dossier ou un autre cabinet, et une société sans lien actif n'a pas de tâche ; demande d'une copie : écrite avec la copie, ou suivie quand la copie remplace une note de même ligne 26 ; une copie dont la ligne 26 diffère de celle d'une demande décidée, permise, sans alerte (correction 4d du plan comptable : le refus de la correction 4c retiré) : l'ancienne demande et sa décision restent lisibles, annulees, et la nouvelle n'a pas de décision ; dernière CA12 et dernière CA12E d'un dossier (R21, EF-M01-03) : du 01/01/2026 au 31/12/2026 permise, du 02/01/2026 refusée, de la date de création de l'entreprise du dossier en 2026 permise, la veille ou le lendemain refusés, la CA12E sur les dates de l'exercice du dossier ouvert en 2026 permise, décalée d'un jour refusée ; rythme de la CA3 du dossier (R21, correction 4d du plan comptable) : la CA3 du premier trimestre 2027 préparée, une CA3 mensuelle de janvier 2027 refusée ; avec une ligne reel_normal mensuel datée du 01/04/2027, la CA3 d'avril 2027 permise, celle du deuxième trimestre 2027 refusée ; un client lié : le rythme de la société lu par LP-37, jamais le paramètre du dossier ; fin du lien : la copie reste, une note qui la corrige, avec un motif, permise ; le même accusé reçu deux fois : une seule copie ; concurrence (groupe `concurrence`) : deux accusés de la même période traités ensemble, puis dans un ordre, puis dans l'autre : la copie du dernier accusé est la dernière ligne de la période, sans alerte ; après la levée d'une suspension, pour une période finie avant la levée, une note et une copie de la même période lancées ensemble : une seule première ligne passe, et une seule demande, celle de la ligne qui reste ; navigateur : la CA3 télétransmise, son accusé et sa copie sur la page TVA de la société, marquée « déposée par le cabinet lié » ; la CA3 qui revient à reprendre après une décision notée par le client, son « À faire » et sa nouvelle préparation.

#### L61 · Immobilisations (M09)

- **But** : le fichier des immobilisations, les plans d'amortissement, les dotations.
- **Dépend de** : L59.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L61) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : le fichier, la fiche et la génération des dotations (E-M09-01 à E-M09-03).
- **Exigences** : `cahier/1` § 13, EF-M09-01 à EF-M09-12, RG-M09-01 à RG-M09-04.
- **Recette** : R14 (1 850 000 HT, mise en service le 01/04/2026, linéaire sur 7 ans : 2026 198 214 ; 2027 264 286 ; VNC au 31/12/2027 1 387 500 ; dernière annuité en 2033 66 070) ; R15 (dotations 2027 : 264 286 + 100 000 + 640 000 + 73 333 = 1 077 619).
- **Marques** : « Attend l'écran de la maquette : E-M09-01 à E-M09-03 ». « À revoir après une étude : anciennes maquettes n° 8 (immobilisations) ».
- **Part de la société** (décision de l'éditeur du 9 décembre 2026, « Toute la comptabilité » ; module 11 de la maquette, seconde partie ; `cahier/4`, CS1 ; tables de la partie 11 de `cahier/2`) : `immobilisations_societe` : `immobilisation_societe.ajouter` depuis une charge d'immobilisation validée ou saisie avec sa pièce, `immobilisation_societe.sortir`, qui écrit dans `ecritures_societe` l'écriture de sortie (dotation jusqu'à la date de sortie, amortissements cumulés, valeur nette comptable en `657`, valeur brute), le plan d'amortissement par `amortissement.calculer` du dossier ; cas 20 (dotation de 166,67 €) et 28 (mise au rebut : valeur nette 333,33 € ; cession à 400,00 € HT : la même sortie, le prix en `757` par la facture de L37) ; la cession désigne la ligne marquée « Cession d'un bien d'investissement de la société » (`lignes_facture.cession_immobilisation`, créée par L21 avec sa table) d'une facture émise du jour de la sortie, par la clé composée (etablissement_id, cession_ligne_facture_id), le prix de cession étant son hors-taxe (`immobilisations_societe_cession_de_sa_ligne`) ; qui marque la ligne : QE14 ; une créance de cession encore due à la clôture reclassée de `411` en `462` par un travail d'inventaire (L62) ; tests : une immobilisation figée après la dotation d'un exercice clos ; des immobilisations d'une charge au-delà du hors-taxe de ses lignes d'immobilisation refusées ; les tests « cession » du module 11 (ligne non marquée, facture brouillon, autre jour, autre établissement ou autre société, seconde sortie sur la même ligne : refusés). Copie au rattachement (LP-66, part du module 17 ; plan, module 17) : les immobilisations de la société sans établissement ou d'un établissement de la déclaration, avec leurs annuités, arrivent dans le dossier (`immobilisations`, `annuites_amortissement`) ; tests, avec une déclaration qui n'ouvre que l'établissement A d'une société de deux établissements (troisième contrôle, B2 ; en attente de la réponse de l'éditeur à Q1, QE17) : une immobilisation de B n'est pas copiée, une immobilisation de A ou sans établissement l'est ; avec une déclaration de tous les établissements, toutes le sont ; une seconde copie de la même immobilisation refusée.

#### L62 · Travaux d'inventaire (M10)

- **But** : charges et produits à rattacher, provisions, extournes.
- **Dépend de** : L61.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L62) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : dans « Écritures » et « Contrôles ».
- **Exigences** : `cahier/1` § 14, EF-M10-01 à EF-M10-09, RG-M10-01 à RG-M10-03.
- **Recette** : R16 (au 31/12/2027 : 418 débit 648 000, 486 débit 360 000, 487 crédit 200 000, extournes au 01/01/2028) ; R17 (créance de 298 000 TTC, risque 50 % : reclassement en 416 de 298 000, base HT 248 333, dotation 124 167).
- **Marques** : « Attend l'écran de la maquette : travaux d'inventaire ».
- **Dossier du cabinet** : `travaux_inventaire` avec les types (avoirs à recevoir et à établir compris), les comptes du PCG 2026, la variation par compte de stock, `montant_ouverture` (troisième contrôle, A2 : le cas 42 rejoué dans un dossier, ses refus et sa limite), la période et le prorata, la suite d'une provision et les deux déclencheurs nommés du module 17 (`travaux_inventaire_suite_de_l_exercice_precedent`, `travaux_inventaire_ecriture_de_son_travail`) ; le travail de stock lit, par LP-39, les stocks des établissements que le lien ouvre à la date de clôture (décision de l'éditeur du 9 décembre 2026) ; `inventaire.saisir` et `inventaire.valider` refusent un `montant_tva` non nul quand le client est en franchise en base, au remboursement forfaitaire agricole ou en activité exonérée au dernier jour de l'exercice (régime d'un client lié lu par LP-37, d'un dossier sans client lié dans `parametres_fiscaux_dossier` ; quatrième contrôle, D2 et Q3), un test par régime et par compte (`44586`, `44587`) ; `base/calculs/inventaire.js`, commun avec la société.
- **Part de la société** (décision de l'éditeur du 9 décembre 2026, « Toute la comptabilité » ; module 11 de la maquette, seconde partie, « Inventaire » ; `cahier/4`, CS1 ; tables de la partie 11 de `cahier/2`) : la table `travaux_inventaire_societe` (avec `montant_ouverture`, le solde d'ouverture d'une provision venue d'à-nouveaux extérieurs ; ses 6 déclencheurs nommés, ses clés composées vers l'exercice, l'établissement, le client et la facture de l'établissement, le fournisseur et la charge de la société, sa suite et son écriture) et `app:verifier-isolation` complétée de ses requêtes ; les gestes `inventaire_societe.saisir`, `inventaire_societe.valider`, `inventaire_societe.valider_stock`, `inventaire_societe.ecarter`, `inventaire_societe.annuler`, chacun avec son jeton ; ce que PILIQI propose (une ligne de stock `37` pour chaque établissement qui a suivi un stock pendant l'exercice, fermé ou cédé compris, à la valeur de « Stock à une date » au dernier jour ; aucune ligne `31` à `35`, saisies avec leur état d'inventaire, proposition de Q5, QE21 ; sans établissement qui a suivi un stock, la ligne `37` d'un compte `37` qui a un solde, saisie par `inventaire_societe.saisir` sur l'établissement que choisit le compte qui tient la comptabilité, avec l'état du stock en pièce, quatrième contrôle, D7, et son test ; la suite de chaque provision et dépréciation, sauf celle ramenée à zéro, proposition de Q6, QE22 ; le reclassement en `462` d'une créance de cession encore due) ; l'écriture de chaque type au journal `IN`, datée du dernier jour de l'exercice (factures non parvenues `408`/`44586` et à établir `418`/`44587`, leur montant au compte de charge étant le hors-taxe plus la TVA non déductible, `44586` la seule TVA déductible, et aucune TVA, ni `44586` ni `44587`, pour une société en franchise en base, au remboursement forfaitaire agricole ou en activité exonérée au dernier jour de l'exercice, ce que la base refuse (`travaux_inventaire_societe_pieces_de_son_travail` ; quatrième contrôle, D2 et Q3) ; avoirs à recevoir `4098`/`44586` et à établir `4198`/`44587` ; charges et produits constatés d'avance `486`/`487` au prorata, une charge sur le hors-taxe plus la TVA non déductible ; charges à payer (`4282`, `4284` avec `691`, `4286`, `4382`, `4386`, `44811`, `44812`, `4681`, `1688`), produits à recevoir (`2768`, `439`, `4482`, `4672`), comptes du PCG 2026 ou subdivisions de PILIQI avec leur parent ; provisions `15…` avec `68…`/`78…`, dépréciations `39…` et `491…` avec `6817`/`7817`, reclassements `416` ou `462` contre `411`, variation de chaque compte de stock avec son compte de variation, `31`/`6031`, `32`/`6032`, `33`/`7133`, `34`/`7134`, `35`/`7135`, `37`/`6037`, impôt `695`/`444`) ; l'annulation d'une ligne de stock annule toutes les lignes de stock de l'exercice, extourne leur écriture une fois et repropose les lignes (proposition de Q7, QE23) ; les « à extourner » extournées à la dernière étape de la clôture (L64) au journal `IN` de l'exercice suivant, datées de son premier jour même si ce mois est figé ; les provisions, dépréciations, stocks et impôt jamais extournés ; qui : QE15 (proposition : le propriétaire et l'expert-comptable déclaré) ; prorata : QE16 ; cas 20, 20 bis, 21, 35 à 41 et 48 à 51 ; tests : ceux du module 11 (« travaux d'inventaire », leurs refus, leur isolation, leur concurrence ; troisième contrôle : comptes du PCG 2026 et listes fermées, A1 et M4 ; hors-taxe et TVA non déductible, A5, et aucune TVA sous les trois régimes sans TVA, un test par régime et par compte, D2 ; stocks par compte, A4 ; annulation du stock, A10 ; suite d'une provision à zéro, M1), une écriture d'inventaire datée du 31/12 et validée le 15/03, avant la clôture, acceptée ; navigateur : chaque geste de l'écran « Inventaire ».

#### L63 · Révision et supervision (M11)

- **But** : le tableau de bord du dossier, les feuilles maîtresses, la revue analytique, la supervision, la file « À traiter ».
- **Dépend de** : L62.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L63) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : « Contrôles » 119, 131, 139, 152, 166, 180, 193 (`{"v":"dos","t":"ctrl"}`) ; 216 « À traiter » (`{"v":"queue"}`), vu par `claire`, `paul`, `ines`.
- **Exigences** : `cahier/1` § 15, EF-M11-01 à EF-M11-13, RG-M11-01 à RG-M11-03 ; E-M11-01 à E-M11-04.
- **Recette** : R19 (601000 : 28 600 000 en 2026 contre 25 100 000 en 2025, +13,9 %, au-dessus du seuil de 10 % : commentaire obligatoire) ; R20 (84 200 000 HT comptabilisés, 83 850 000 déclarés : écart de 350 000 expliqué par la hausse des créances de 420 000 TTC ÷ 1,2).
- **Marques** : « Attend l'écran de la maquette : revue analytique et supervision (E-M11-03, E-M11-04) ».

#### L64 · Clôture de l'exercice (M12)

- **But** : l'assistant de clôture, les à-nouveaux, l'affectation du résultat.
- **Dépend de** : L63.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L64) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : l'assistant de clôture (E-M12-01).
- **Exigences** : `cahier/1` § 16, EF-M12-01 à EF-M12-08, RG-M12-01 à RG-M12-04.
- **Recette** : R04 (120 crédité de 9 815 000, à-nouveaux 2027 équilibrés à 34 777 000) ; R05 (assemblée du 25/06/2027, dividendes de 4 000 000 : 120 débit 9 815 000, 457 crédit 4 000 000, 110 crédit 5 815 000, 1061 inchangé, déjà à 10 % du capital de 2 000 000) ; R24 (compte 471 à 45 000 : clôture refusée, motif affiché, lien vers l'opération en attente).
- **Tests propres** : une étape irréversible demande une confirmation et se trace ; les à-nouveaux sont équilibrés au centime.
- **Marques** : « Attend l'écran de la maquette : assistant de clôture (E-M12-01) ». « À revoir après une étude : anciennes maquettes n° 8 (clôture de l'exercice en six étapes) ».
- **Part de la société** (décision de l'éditeur du 9 décembre 2026, « Toute la comptabilité » ; module 11 de la maquette, seconde partie ; `cahier/4`, CS1 ; tables de la partie 11 de `cahier/2`) : la clôture de l'exercice de la société en six étapes (AM-7), bloquée par un brouillard, une période non figée, un journal déséquilibré, un numéro sauté, `4711` non soldé, une opération bancaire non affectée, une CA3 notée au-delà de sa borne, une liquidation qui attend ce dont elle dépend (correction 4d du plan comptable), une ligne de cession émise sans sortie d'immobilisation, un travail d'inventaire encore proposé, un exercice sans à-nouveaux validés dont l'exercice précédent n'a pas été clos dans PILIQI, sauf le premier exercice déclaré sans comptabilité antérieure (troisième contrôle, A6), un compte de stock qui a un solde sans ligne de stock validée, ou un établissement qui a suivi un stock, fermé ou cédé compris, sans ligne `37` validée (A3), une période sans CA3 déposée ou notée (note ou copie de `ca3_societe`), celles d'une suspension levée comprises : chaque période finie avant la levée se déclare de nouveau dans PILIQI ou se note après la levée, une transmission rejetée ne comptant pas (Q5 du quatrième contrôle ; correction 4b du plan comptable), si bien que l'exercice qui la couvre ne se clôture qu'après sa CA3 déposée, notée ou copiée ; aucune étape dans une société suspendue, résiliée, révoquée ou close, qui ne clôture plus d'exercice dans PILIQI, refusée aussi en base (`exercices_comptables_cloture_dans_l_ordre` ; `charges-et-tva.md`, « Société suspendue, résiliée, révoquée ou close ») ; l'exercice clos ne se rouvre jamais ; les à-nouveaux du suivant dans `AN`, premiers numéros de l'exercice, le résultat en `120` ou `129`, puis les extournes des écritures « à extourner » qui n'ont pas déjà d'extourne au journal `IN` de l'exercice suivant, datées de son premier jour, tant qu'il est tenu dans PILIQI (une écriture d'un travail annulé n'est pas extournée une seconde fois, A10) ; `exercices_comptables_cloture_dans_l_ordre`, dont la branche du FEC remis par le cabinet s'ajoute en L67 ; tests : chaque blocage ; une liquidation qui attend (avril noté avant mars) : clôture refusée, puis permise quand mars est noté et que les deux écritures sont générées ; la clôture permise quand tout est levé ; une période déposée par le cabinet lié, copiée à l'accusé : ne bloque pas ; une société résiliée, révoquée, close, puis suspendue : chaque étape refusée en base, tout le reste levé ; la même société réactivée : permise ; un exercice qui couvre une suspension levée (L83) : refusé tant qu'une période finie avant la levée n'a pas de CA3, même quand la période suivante, notée, ancre de nouveau la chaîne (correction 4c du plan comptable), permis après sa note, ou après sa copie quand le cabinet lié l'a préparée et télétransmise de nouveau après la levée, refusé encore après une transmission rejetée (correction 4b du plan comptable) ; une société dont les à-nouveaux portent un solde en `37` sans établissement qui a suivi un stock : refusé, puis permis après la ligne `37` saisie sur l'établissement choisi et validée (D7) ; le cas 49 (`37` ouvert à 3 100,00 €, l'établissement fermé : clôture refusée, puis permise après la ligne à zéro et `6037` débit 3 100,00) ; un exercice tenu dans PILIQI après un exercice tenu hors de PILIQI, sans à-nouveaux : refusé ; avec eux : permis ; le premier exercice déclaré sans comptabilité antérieure : permis sans eux ; la clôture après l'annulation d'un travail « à extourner » : permise, une seule extourne ; les à-nouveaux égaux aux soldes des comptes de bilan, datés du premier jour de l'exercice suivant et acceptés même quand ce mois est déjà figé ; `4711` soldé par une écriture d'inventaire datée du dernier jour, après le figement de décembre ; une écriture du journal `IN` de l'exercice suivant refusée avant la clôture et acceptée après, ses numéros suivant ceux des extournes. L'ouverture de chaque exercice (module 11, « Ouverture d'un exercice ») : à-nouveaux et extournes au premier jour par chacun des chemins de ce lot (clôture dans PILIQI, reprise, passage de `hors_piliqi` à `piliqi`, balance), `a_nouveaux_societe.valider` avec l'extourne d'ouverture (origine `extourne_ouverture`, `ecritures_societe_une_extourne_d_ouverture`) ; le chemin du FEC remis, qui lit `documents_remis`, son cas 42 et son test sont en L67, qui crée cette table (troisième contrôle, A8) ; depuis une balance, PILIQI propose le solde de chaque compte que ses écritures générées mouvementent, à la maille où elles le mouvementent (`411` et `4117` par auxiliaire, `4191`, `401`, `404` et `4216` par auxiliaire, `165`, `4671`, `4471`, `4673`, `44571…` et `44585…` par territoire et par taux, `44572`, `44582`, `4452`, `44573`, `44574`, `44562`, `44566`, `44567`, `44551`, `44581`, `44583`, `530`, `5112` et `5115` à `5118` par établissement, `58`), calculé au premier jour depuis ses documents, ses déclarations de TVA notées ou copiées, ses décisions sur un remboursement de crédit de TVA (correction 4b du plan comptable) et ses affectations bancaires, et refuse la validation tant qu'un de ces comptes diffère, une différence avec la balance allant en `471` avec son motif (A7 ; liste étendue par D1 du quatrième contrôle) ; `512…`, `4711`, `444`, `447` et les comptes d'immobilisations (`2…`) ne se rapprochent pas (le relevé de la banque, des écritures saisies ou enregistrées ; `444`, que la décision sur un remboursement débite aussi, ajouté par la correction 4b du plan comptable) ; comptes de rattachement : `408`, `44586`, `418`, `44587`, `4098`, `4198`, `486`, `487`, `4282`, `4284`, `4286`, `4382`, `4386`, `44811`, `44812`, `4681`, `1688`, `2768`, `439`, `4482`, `4672`, `416`, `462` ; tests : un par chemin, chacun laissant les comptes de rattachement à zéro au premier jour ; les refus de l'ordre du journal `IN` et d'une extourne qui ne solde pas au centime ; une provision venue d'une balance reprise sans suite depuis son solde d'ouverture ; une balance dont `411`, `4117`, `44585…` ou `530` diffère d'un centime des soldes proposés : refusée ; égale : permise ; `44571` saisi en un seul compte au lieu de `4457111` et `4457112`, `5116` saisi pour la société au lieu de chaque établissement, `44567` saisi à un autre montant que la ligne 27 de la dernière déclaration déposée : chacun refusé ; `44583` égal au remboursement demandé et pas encore soldé par sa décision ou par le virement reçu : permis ; `512101`, `4711`, `444`, `447` et `2183` à tout montant : permis ; la différence portée en `471` puis `4711` soldé avant la clôture ; le rattachement d'à-nouveaux d'une autre société impossible (clé composée). Copie au rattachement (LP-66, part du module 17 ; plan, module 17) : les clôtures de la société arrivent dans le dossier (`clotures_exercice_dossier`), un exercice clos dans la société arrivant clos ; tests : chaque clôture copiée une fois, une seconde copie refusée, rien d'une autre société lu.

#### L65 · FEC du dossier (M13)

- **But** : générer, contrôler et importer le FEC du dossier.
- **Dépend de** : L64.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L65) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : dans « Écritures » ou « Contrôles ».
- **Exigences** : `cahier/1` § 17 (format, 18 champs), EF-M13-01 à EF-M13-07, RG-M13-01 à RG-M13-02.
- **Recette** : R18 (FEC 2026 : fichier `001234566FEC20261231.txt`, 18 champs, totaux égaux à la balance, aucune anomalie avec l'outil Test Compta Demat).
- **Règles** : S76 (le cabinet lié produit son FEC dans son dossier).
- **Reprise** : le format du FEC et son contrôle, écrits en L37 pour l'export de la société, servent au FEC du dossier ; L65 y ajoute les à-nouveaux en tête, les écritures d'inventaire et l'import, sans second format ni second contrôle.
- **Part de la société** (décision de l'éditeur du 9 décembre 2026, « Toute la comptabilité » ; module 11 de la maquette, seconde partie ; `cahier/4`, CS1 ; tables de la partie 11 de `cahier/2`) : `fec_societe` : le FEC de la société en tenue « PILIQI », au nom légal `<SIREN>FEC<AAAAMMJJ>.txt`, à-nouveaux en tête, puis écritures générées, saisies et d'inventaire, avec son descriptif et son contrôle, archivé à la clôture avec son empreinte (`fec_societe.produire`) ; en « Tenue par mon cabinet », le FEC de l'exercice est celui du dossier, bâti depuis les pièces (L55), au nom de la société, et la société n'en produit aucun ; un exercice repris a le FEC de la société pour tout l'exercice, un seul fichier (`comptabilite.md` ; CS1) ; tests : le nom selon la tenue ; les à-nouveaux en tête ; le FEC du dossier d'un client en « Tenue par mon cabinet » ne contient que des écritures du dossier, chaque pièce une fois ; le FEC de la société refusé pour un exercice tenu par le cabinet ; le FEC d'un exercice repris égal à celui d'une société jumelle toujours tenue dans PILIQI ; un FEC définitif d'un exercice non clos refusé. Copie au rattachement (LP-66, part du module 17 ; plan, module 17) : le FEC archivé d'un exercice clos (`fec_societe`) arrive dans le dossier (`fec_generes`, motif `archive`, le fichier copié, son empreinte gardée), seulement quand la déclaration couvre tous les établissements de la société (troisième contrôle, B2 ; en attente de la réponse de l'éditeur à Q1, QE17) ; tests : avec une déclaration qui n'ouvre que l'établissement A d'une société de deux établissements, un FEC archivé dont la colonne `CodeEtbt` cite B n'est pas copié ; avec une déclaration de tous les établissements, il est copié, avec la même empreinte ; une seconde copie refusée.

#### L66 · Liasse fiscale, impôt sur les sociétés et EDI-TDFC (M14)

- **But** : le résultat fiscal, l'impôt sur les sociétés et ses acomptes, la liasse et les déclarations annuelles, leur télétransmission.
- **Dépend de** : L65.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L66) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : « Conseil et IS » 120, 132, 153, 167, 181, 194 (`{"v":"dos","t":"conseil"}`), pour l'IS, vus par `claire`, `paul`, `ines`, `sarah` ; la liasse (E-M14-01).
- **Exigences** : `cahier/1` § 18, EF-M14-01 à EF-M14-10, RG-M14-01 à RG-M14-02 ; E-M08-02 (acomptes et solde d'IS, `cahier/1` § 12).
- **Calculs** : IS au taux réduit de 15 % jusqu'au plafond de la loi, puis 25 %, d'après les textes en vigueur pour l'exercice.
- **Recette** : R03 (résultat fiscal 12 520 000, soit 9 815 000 plus l'IS réintégré : 637 500 à 15 % de 4 250 000 et 2 067 500 à 25 % de 8 270 000, IS 2 705 000) ; R06 (bilan 2026 : actif = passif = 28 792 000, capitaux propres 19 715 000).
- **Marques** : « Attend le choix de l'éditeur : partenaire EDI-TDFC (S116) ». « Attend l'écran de la maquette : liasse fiscale (E-M14-01) ».
- **Part de la société** (décision de l'éditeur du 9 décembre 2026, « Toute la comptabilité » ; module 11 de la maquette, seconde partie ; `cahier/4`, CS1 ; tables de la partie 11 de `cahier/2`) : `etats_annuels_societe` : la liasse du régime de la société, remplie depuis la balance par `correspondances_liasse`, figée, transmise par le canal EDI-TDFC de ce lot avec l'accord du propriétaire et la double authentification (`etats_annuels_societe.produire`) ; tests : des états d'un exercice non clos refusés ; des états figés ni modifiés ni effacés. Copie au rattachement (LP-66, part du module 17 ; plan, module 17) : la liasse de la société (`etats_annuels_societe`) arrive dans le dossier (`declarations_fiscales` avec `valeurs_declaration`), seulement quand la déclaration couvre tous les établissements de la société (troisième contrôle, B2 ; en attente de la réponse de l'éditeur à Q1, QE17) ; tests : avec une déclaration qui n'ouvre que l'établissement A d'une société de deux établissements, la liasse n'est pas copiée ; avec une déclaration de tous les établissements, elle l'est ; une seconde copie refusée.

#### L67 · Plaquette et attestation (M15)

- **But** : composer la plaquette et les états financiers, l'attestation, et les publier dans l'espace de la société.
- **Dépend de** : L66.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L67) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : E-M15-01, E-M15-02 ; la publication dans 091 « Documents » de la société.
- **Exigences** : `cahier/1` § 19, EF-M15-01 à EF-M15-09, RG-M15-01 à RG-M15-03.
- **Recette** : R07 (soldes intermédiaires 2026 : valeur ajoutée 49 850 000, 59,2 % ; EBE 14 880 000, 17,7 % ; résultat d'exploitation 12 735 000 ; résultat net 9 815 000, 11,7 % ; CAF 11 960 000). L'attestation de présentation (EF-M15-04) ne se signe qu'après le visa de la révision (RG-M15-02).
- **Règles** : S40 (un livrable remis au client se copie dans la société du client et lui reste à la fin du lien).
- **Marques** : « Attend l'écran de la maquette : E-M15-01 et E-M15-02 ». « Attend le choix de l'éditeur : signature électronique eIDAS (S116) ».
- **Part de la société** (décision de l'éditeur du 9 décembre 2026, « Toute la comptabilité » ; module 11 de la maquette, seconde partie ; `cahier/4`, CS1 ; tables de la partie 11 de `cahier/2`) : les comptes annuels de la société (bilan, compte de résultat, annexe aux modèles du PCG), en PDF, par le même code que la plaquette, gardés dans `etats_annuels_societe` ; aucune attestation d'expert-comptable pour une société sans cabinet lié. La remise du FEC du dossier d'un exercice en « Tenue par mon cabinet » à la sixième étape de la clôture du dossier, copié dans la société dans la même transaction (`documents_remis`, nature `fec`, un par exercice, `documents_remis_un_fec_par_exercice`), téléchargé par le propriétaire ou l'expert-comptable déclaré seuls ; les branches de `exercices_comptables_tenue_avant_la_premiere_saisie` et de `exercices_comptables_cloture_dans_l_ordre` qui lisent `documents_remis` ; le chemin du FEC remis de `a_nouveaux_societe.valider`, déplacé de L64 (troisième contrôle, A8) : PILIQI propose l'inverse de chacune de ses écritures datées du dernier jour de l'exercice précédent qui mouvemente un compte de rattachement, et rapproche les soldes des comptes que ses écritures générées mouvementent comme depuis une balance (la liste de L64, étendue par D1 du quatrième contrôle ; QE24) ; le cas 42 et son test, laissant `408`, `44586` et `486` à zéro au premier jour, la provision du cas 42 reprise sans suite depuis son solde d'ouverture ; le déclencheur `documents_remis_fec_d_un_exercice_tenu_par_le_cabinet` (A9), qui refuse un FEC remis pour un exercice qui n'est pas en tenue cabinet_lie par ce lien, ou qui est repris, sous le verrou de la ligne de `exercices_comptables` que prend la reprise ; tests : ceux du module 17 (« client en Tenue par mon cabinet ») : la remise dans la même transaction, un second FEC refusé, une remise pour un exercice repris refusée (en base, même sans le geste), une remise pour un exercice tenu dans PILIQI ou hors de PILIQI refusée, concurrence (groupe `concurrence`) : la reprise (`lien.terminer`, `partage.retirer`) et la remise du FEC lancées ensemble, une seule passe, jamais deux FEC pour un exercice, la tenue figée après la remise, l'exercice suivant clos seulement quand le FEC du précédent est remis, le FEC laissé à la société à la fin du lien. Copie au rattachement (LP-66, part du module 17 ; plan, module 17) : les comptes annuels de la société (`etats_annuels_societe`) arrivent dans le dossier (`plaquettes`, nature `comptes_annuels`, publiée), seulement quand la déclaration couvre tous les établissements de la société (troisième contrôle, B2 ; en attente de la réponse de l'éditeur à Q1, QE17) ; tests : avec une déclaration qui n'ouvre que l'établissement A d'une société de deux établissements, les comptes annuels ne sont pas copiés ; avec une déclaration de tous les établissements, ils le sont ; une seconde copie refusée.

#### L68 · Approbation et dépôt au greffe (M16)

- **But** : l'approbation des comptes et leur dépôt au greffe.
- **Dépend de** : L67.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L68) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : dans « Conseil et IS » et « Juridique ».
- **Exigences** : `cahier/1` § 20, EF-M16-01 à EF-M16-05, RG-M16-01 à RG-M16-02.
- **Marques** : « Attend le choix de l'éditeur : dépôt au guichet unique et au greffe, signature eIDAS (`cahier/1` § 30, S116) ». « Attend l'écran de la maquette : approbation et dépôt ».

#### L69 · Gestion interne du cabinet (M17)

- **But** : le portefeuille de production, l'échéancier du portefeuille, le temps, les lettres de mission et les honoraires, la veille.
- **Dépend de** : L68.
- **Entrée** : `cahier/2`, partie 13 (`lettres_mission`, `missions_dossier`, `vigilances_lcbft`, `temps_passes`, `honoraires_dossier`, `taches_dossier`) ; l'écart 1 de `cahier/2` (factures d'honoraires du cabinet), tranché par TA, partie 5, et `honoraires_a_facturer` (TA, partie 7.3) reportés dans `cahier/2` (3.2).
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L69) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : « Mission » 121, 133, 140, 154, 168, 182, 195 (`{"v":"dos","t":"mission"}`) ; 097 « Mission et honoraires » de la société (`{"v":"mc","t":"mission"}`), vu par `jmorel`, `srenaud`, `nlebrun`, `shaddad`, `lfontaine`, `jmasson`, `cferrand` ; 220 « Veille et mises à jour » (`{"v":"params"}`), vu par `claire`, `paul`, `ines`, `sarah`, `marc` ; le portefeuille de production complète 209.
- **Exigences** : `cahier/1` § 21, EF-M17-01 à EF-M17-09, RG-M17-01 à RG-M17-02 ; E-M17-01 à E-M17-03 ; la vigilance contre le blanchiment, jamais visible de la société (R29, joué en L70).
- **Règles** : `cabinets.md`, « L'abonnement d'un cabinet et la facturation des clients » (renvoi à L83) ; S106.
- **Types d'activité (TA)** : « Honoraires à facturer », dans l'espace du cabinet, prépare les factures ; la facture elle-même est une facture ordinaire de l'établissement du cabinet (numérotation, calcul ligne par ligne, avoirs, paiements, relances, caisse et clôtures, facture électronique) ; ses clients sont des fiches clients de son établissement, créées depuis la lettre de mission avec l'identité du client lié, ou tapées pour un client qui n'est pas sur PILIQI ; côté client, la facture arrive comme toute facture d'un fournisseur, par sa plateforme agréée, et 097 la montre comme une facture reçue ; aucune écriture ne passe d'une société à l'autre (TA, partie 5). `honoraires_a_facturer` reste une table de lien, avec les clés de TA, partie 7.3, et aucune clé vers un établissement du client (RG-BD-05). Tests : une facture d'honoraires émise dans l'établissement du cabinet, jamais dans celui d'un client ; isolation : un autre cabinet ne lit jamais ses honoraires.
- **Marques** : « Attend l'écran de la maquette : temps et facturation (E-M17-03) ; établissement du cabinet (factures d'honoraires, clients, caisse) et « Honoraires à facturer » (TA, partie 7.1) ». « Attend le choix de l'éditeur : signature électronique eIDAS des lettres de mission (S116) ».

#### L70 · Vue miroir et fin de liaison (M18)

- **But** : la société lit en lecture seule la production de son cabinet ; ce qui reste à chacun quand le lien s'arrête.
- **Dépend de** : L69.
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-cabinets.md`, `tests-feature-1.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - reçoit de L01, déjà renommés, 1 fichier, qu'il garde ensuite tels quels : `MettreFinAuLienAction.php` ;
  - tests : 1 fichier de tests existant (1 gardé avec toutes ses assertions), décrits méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ajoute les écrans 093, 098, qu'aucune ligne de `cahier/8` ne cite, les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** : 098 « SAS Atelier Morel », vue miroir (`{"v":"mir"}`), et 093 « Comptabilité » (`{"v":"mc","t":"compta"}`), vus par `jmorel`, `srenaud`, `nlebrun`, `shaddad`, `lfontaine`, `jmasson`, `cferrand`.
- **Exigences** : `cahier/1` § 22, EF-M18-01 à EF-M18-18, RG-M18-01 à RG-M18-07 ; `cahier/1` § 32 (réversibilité au départ) ; une nouvelle lecture permise, filtrée par le lien, ajoutée à `isolation-et-lectures.md` avant le code (S40).
- **Règles** : S11 (au départ, export sous 30 jours avec les archives signées ; puis, au choix du client, conservation en lecture seule jusqu'aux délais légaux ou effacement ; PILIQI ne garde que ses propres pièces) ; S40.
- **Recette** : R25 (liaison acceptée et tracée des deux côtés) ; R28 (fin de liaison : la société garde ses données, le cabinet garde en lecture son dossier de révision et ses livrables, plus aucune synchronisation) ; R29 (la société voit les écritures en brouillard marquées « en cours », la révision et le temps passé, sans rien modifier, ni la vigilance ni la rentabilité).
- **Entrée** : la lecture permise de S40 écrite dans `isolation-et-lectures.md` ; l'écart 2 de `cahier/2` (ce que la société garde à la fin du lien) tranché (3.2).
- **Marques** : « À revoir après une étude : S11 (point de loi) ; anciennes maquettes n° 8 ».

### 3.10 Autres missions du cabinet (M19 à M25)

Ce qui vaut pour chaque lot de cette partie : les mêmes règles qu'en 3.9 (entrée, écrans, isolation, montants, lois, recette, tests, fait), avec en plus :

- **Entrée** : `cahier/2`, partie 15 « Autres missions du cabinet (M19 à M25) » et partie 16 (`parametres_paie`, `conventions_collectives`), validées.
- **Confidentialité** : les données des salariés et le foyer fiscal du dirigeant ne se lisent, côté cabinet, que par les rôles habilités du dossier ; côté société, que par le propriétaire, par les comptes à qui il coche la case de société Paie et, pour son seul foyer, par le dirigeant concerné (S84 ; RG-DR-09 ; ENF-23). Chaque consultation se trace au journal d'audit.
- **Barèmes** : taux, plafonds et barèmes se mettent à jour avant leur date d'effet (EF-M19-03, RG-M25-02, ENF-21) ; chaque écran de calcul affiche la date des barèmes qu'il emploie (RG-M21-01, S106).

#### L71 · Social et paie (M19)

- **But** : la fiche salarié, les bulletins, la DSN, les entrées et sorties, les écritures de paie, la lecture par la société.
- **Dépend de** : L70.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L71) ; le lot écrit tout ce qu'il décrit.
- **Écrans** :
  - 222 « Atelier Morel · Paie et DSN » (`{"v":"dos","t":"paie"}`), vu par `paul`, `ines`, `sarah`, `marc` ;
  - 095 « Paie » de la société (`{"v":"mc","t":"paie"}`), vu par `jmorel` ;
  - 084 « Rémunérations » (`{"v":"fin","t":"remu"}`), vu par `jmorel`, `srenaud`.
- **Exigences** : `cahier/1` § 23, EF-M19-01 à EF-M19-14, RG-M19-01 à RG-M19-05 ; E-M19-01 à E-M19-04 ; reprise des salariés, des cumuls et des DSN déjà déposées (`cahier/1` § 32) ; ENF-24 (bulletins d'un dossier de 50 salariés en moins de 30 secondes).
- **Règles** : S84 ; `comptes-et-equipe.md` pour la case de société Paie.
- **Calculs** : le total des nets à payer du mois égale le virement des salaires en banque, sinon une alerte (RG-M19-04) ; le journal PA est équilibré.
- **Recette** : R30 (8 bulletins, brut total 2 805 000, cotisations patronales 729 300 : nets à payer 2 146 000, égaux au virement du 26/11/2027 rapproché en banque ; journal PA équilibré à 3 534 300 ; DSN prête, échéance le 15/12/2027) ; R31 (variables du 25/11 : arrêt de K. Diallo du 18 au 20/11 avec justificatif, prime de chantier de 15 000 pour T. Bernard, 6 heures supplémentaires de E. Masson ; fin du CDD de E. Masson le 30/11 : variables reprises sans ressaisie, certificat de travail, attestation France Travail et solde de tout compte produits, fin de contrat signalée par la DSN).
- **Tests propres** : un bulletin validé ne se modifie plus et se corrige sur le bulletin suivant ou par un bulletin rectificatif tracé (RG-M19-01) ; un compte sans la case Paie ne voit aucun salaire, ni dans la page, ni dans un export, ni dans une recherche ; un collaborateur sans rôle de paie dans le dossier non plus.
- **Marques** : « Attend le choix de l'éditeur : dépôt des DSN et DPAE sur net-entreprises.fr, coffre-fort électronique du salarié, import des logiciels de paie (`cahier/1` § 30, S116) ». « Attend l'écran de la maquette : fiche salarié, entrées et sorties (E-M19-02, E-M19-04) ». « À revoir après une étude : équipe et rôles du cabinet, dont le gestionnaire de paie (Q2) ; S84 ; anciennes maquettes n° 9 (dirigeant non salarié, Urssaf) ».

#### L72 · Juridique des sociétés (M20)

- **But** : le dossier juridique, les opérations par étapes jusqu'au Kbis, les registres, l'approbation annuelle.
- **Dépend de** : L71, L68.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L72) ; le lot écrit tout ce qu'il décrit.
- **Écrans** :
  - 223 à 228 « Juridique » des dossiers (`{"v":"dos","t":"juridique"}`), vus par `paul`, `ines`, `marc` (227 par `paul`, `ines`) ;
  - 229 « Juridique » du cabinet (`{"v":"jur"}`), vu par `marc` ;
  - 096 « Juridique » de la société (`{"v":"mc","t":"jur"}`), vu par `jmorel`, `srenaud`, `nlebrun`, `shaddad`, `lfontaine`, `jmasson`, `cferrand`.
- **Exigences** : `cahier/1` § 24, EF-M20-01 à EF-M20-11, RG-M20-01 à RG-M20-03 ; E-M20-01 à E-M20-03 ; reprise des associés, dirigeants et registres (`cahier/1` § 32).
- **Recette** : R32 (transfert du siège : décision signée par les deux associés le 29/10/2027, annonce publiée le 05/11, formalité déposée le 08/11 ; l'opération reste « en cours » tant que le Kbis n'est pas revenu ; à son retour, la nouvelle adresse entre dans la fiche du dossier et sur les factures).
- **Tests propres** : une opération ne passe « terminée » qu'au retour du Kbis (RG-M20-01) ; une écriture proposée reste en brouillard jusqu'à sa validation (RG-M20-03) ; un acte signé est archivé et visible de la société (RG-M20-02).
- **Marques** : « Attend le choix de l'éditeur : guichet unique, supports d'annonces légales, signature électronique eIDAS (`cahier/1` § 30, S116) ». « À revoir après une étude : client pas sur PILIQI (en cours), qui dit ce que la fiche du dossier change chez une société inscrite, dont l'adresse de ses factures (R32) ; équipe et rôles du cabinet, dont le juriste (Q2) ».

#### L73 · Conseil, prévisionnel et pilotage (M21)

- **But** : le prévisionnel, les simulations, le pilotage, les dossiers de financement, d'évaluation, de transmission et de prévention.
- **Dépend de** : L72.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L73) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : « Conseil et IS » 120, 132, 153, 167, 181, 194 (`{"v":"dos","t":"conseil"}`), pour le conseil, vus par `claire`, `paul`, `ines`, `sarah` ; la publication dans 091 « Documents » de la société.
- **Exigences** : `cahier/1` § 25, EF-M21-01 à EF-M21-10, RG-M21-01 à RG-M21-03 ; E-M21-01 à E-M21-04.
- **Recette** : R33 (prévisionnel 2028, trésorerie de 1 840 000 au 01/01/2028 : fin avril −1 100 000, mois en rouge et alerte ; fin juin 2 304 500 ; aucune écriture comptable créée).
- **Tests propres** : une simulation ne crée jamais d'écriture (RG-M21-02) ; changer une hypothèse déjà chargée recalcule le plan dans la page, sans appel au serveur (test en navigateur : zéro requête) ; enregistrer les hypothèses appelle le serveur et retient le prévisionnel.
- **Marques** : « Attend l'écran de la maquette : prévisionnel, simulations, pilotage, dossiers (E-M21-01 à E-M21-04) ».

#### L74 · Fiscalité personnelle du dirigeant (M22)

- **But** : le dossier « foyer fiscal » du dirigeant, à part de la société, les revenus repris de PILIQI, les annexes, la validation par le dirigeant.
- **Dépend de** : L73, L71.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L74) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : E-M22-01 à E-M22-03 ; dans l'espace de la société, « Ma déclaration de revenus », visible du seul dirigeant concerné (`cahier/1` § 4.4).
- **Exigences** : `cahier/1` § 26, EF-M22-01 à EF-M22-10, RG-M22-01 à RG-M22-03 ; reprise des déclarations N-1 des dirigeants (`cahier/1` § 32).
- **Isolation** : le foyer est un dossier du cabinet, à part de celui de la société ; il ne se lit que par le dirigeant concerné et les rôles habilités du cabinet ; les autres associés n'y ont pas accès (RG-M22-01) ; un montant repris garde le lien vers sa source et se corrige à la source (RG-M22-02).
- **Recette** : R34 (dividendes 2027 de J. Morel 3 200 000, prélèvement déjà versé 409 600, quote-part de la SCI Les Marronniers 742 000 : cases 2DC, 2CK et 4BA remplies avec leur source ; l'associée A. Perrin n'y a pas accès ; rien n'est envoyé sans la validation de J. Morel).
- **Tests propres** : l'associée d'une même société, le propriétaire d'une autre société et un collaborateur sans rôle sur le foyer sont chacun refusés, sans message qui révèle l'existence du foyer.
- **Marques** : « Attend le choix de l'éditeur : canal de transmission de la déclaration de revenus, à confirmer avec la DGFiP (`cahier/1` § 30, EF-M22-07) ». « Attend l'écran de la maquette : foyer fiscal (E-M22-01 à E-M22-03) ». « À revoir après une étude : S84 ».

#### L75 · Missions particulières (M23)

- **But** : les attestations particulières, l'assistance au contrôle fiscal et URSSAF, les missions d'assurance, chacune avec sa lettre de mission et son rapport.
- **Dépend de** : L74.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L75) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : dans « Mission » (L69) ; E-M23-01 à E-M23-03.
- **Exigences** : `cahier/1` § 27, EF-M23-01 à EF-M23-07, RG-M23-01 à RG-M23-03.
- **Recette** : R35 (attestation de chiffre d'affaires 2026, exercice clôturé définitivement : 84 200 000 repris des écritures validées, avec la date d'extraction ; une fois signée, l'attestation est figée et publiée dans l'espace de la société).
- **Tests propres** : une attestation ne reprend que des écritures validées (RG-M23-01) ; un rapport signé est figé, une nouvelle version porte une nouvelle date et garde la précédente (RG-M23-02) ; chaque remise de FEC à l'administration se trace avec sa date, sa version et l'empreinte du fichier (RG-M23-03).
- **Marques** : « Attend l'écran de la maquette : missions, attestation, contrôle fiscal (E-M23-01 à E-M23-03) ». « Attend le choix de l'éditeur : signature électronique eIDAS (S116) ».

#### L76 · Secteurs particuliers (M24)

- **But** : le référentiel de chaque dossier (PCG, BNC, SCI, LMNP, associations, agricole) et la consolidation.
- **Dépend de** : L75.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L76) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : 137 « Dr A. K. · Recettes et dépenses » (`{"v":"dos","t":"banque"}` du dossier en BNC) et 138 « Dr A. K. · Déclaration 2035 » (`{"v":"dos","t":"bnc"}`), vus par `claire`, `paul`, `ines`, `sarah`.
- **Exigences** : `cahier/1` § 28, EF-M24-01 à EF-M24-06, RG-M24-01 à RG-M24-02.
- **Règles** : S96 (régime « activité exonérée de TVA », traité comme la franchise en base : aucune TVA affichée ni crédit de TVA ; un dossier en BNC n'a pas de page Charges).
- **Recette** : R36 (SCI Les Marronniers en 2072 et Dr A. K. en 2035 : plan de comptes et formulaires chargés selon le référentiel ; quote-parts de la SCI reportées vers le foyer de chaque associé ; FEC de trésorerie pour le BNC).
- **Tests propres** : le référentiel ne change qu'au début d'un exercice, avec une table de passage des comptes (RG-M24-01) ; une filiale extérieure entre par un import, une filiale suivie dans PILIQI sans ressaisie (RG-M24-02).
- **Types d'activité (TA)** : le régime « Aucune TVA à déclarer : toutes nos opérations sont exonérées » (TA, D3) correspond au régime « activité exonérée de TVA » de S96 ; chaque ligne d'un tel dossier porte son motif (TA, D7).
- **Marques** : « À revoir après une étude : S96 ».

#### L77 · Déclarations complémentaires (M25)

- **But** : détecter, préparer et transmettre les déclarations moins courantes de chaque dossier, et les montrer à la société.
- **Dépend de** : L76.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L77) ; le lot écrit tout ce qu'il décrit.
- **Écrans** :
  - 083 « Impôts et taxes » (`{"v":"fin","t":"impots"}`), vu par `jmorel`, `srenaud`, `drak` : impôt sur les sociétés (L66), échéances fiscales, coût de la paie et déclarations sociales (L71) ;
  - 085 « Associés et dividendes » (`{"v":"fin","t":"assoc"}`), vu par `jmorel`, `srenaud` : capital et associés (L72), dividendes, déclaration 2035 (L76) ;
  - dans le dossier du cabinet, la liste des déclarations possibles, chacune à préparer, déposée ou « sans objet » (directive 28 de `cahier/1` § 4.5).
- **Exigences** : `cahier/1` § 29, EF-M25-01 à EF-M25-04, RG-M25-01 à RG-M25-02.
- **Recette** : R37 (dividendes de 4 000 000 versés le 09/07/2027, un fourgon utilitaire, aucune vente de biens dans l'Union, assujettie à la TVA : IFU dû avant le 15/02/2028 ; 2777 déposée le 05/08/2027 avec 512 000 de prélèvement forfaitaire non libératoire ; véhicules, EMEBI et taxe sur les salaires « sans objet » avec leur raison).
- **Tests propres** : une déclaration non due est marquée « sans objet » avec sa raison et jamais supprimée (RG-M25-01) ; la limite de chaque seuil, de part et d'autre.
- **Marques** : « Attend le choix de l'éditeur : partenaire EDI et portail de la douane (`cahier/1` § 30, S116) ». « Attend l'écran de la maquette : déclarations complémentaires du dossier (directive 28 de `cahier/1` § 4.5) ». « À revoir après une étude : anciennes maquettes n° 9 (associés, dividendes, 2777 et IFU) ».

### 3.11 Étapes 7 à 13 de la feuille de route

Les modules 19 à 25 de la maquette (`PLAN-BASE-DANS-LE-NAVIGATEUR.md`, ajoutés le 9 décembre 2026) conçoivent ces étapes, un module par lot, et `cahier/2` en décrit les 31 tables depuis le 9 décembre 2026. Tant que la maquette ne montre pas leurs écrans, hors l'inventaire d'ouverture (L19), chaque lot porte la marque « Attend l'écran de la maquette » ; la validation de ses tables par l'éditeur reste en « Entrée », comme pour tout lot (3.2).

#### L78 · Stock avancé (étape 7)

- **But** : l'inventaire de comptage, les fiches de comptage et de casse, les catégories, les unités, l'import d'un catalogue et d'un inventaire d'ouverture, et la sortie du stock d'un établissement cédé.
- **Dépend de** : L19, L77.
- **Entrée** : le module 19 de la maquette (`PLAN-BASE-DANS-LE-NAVIGATEUR.md`) fini, son étude de complétude écrite (`en-cours/etude-module-19.md`), ses images acceptées ; `cahier/2`, partie 7 (`fiches_stock`, `lignes_fiche_stock`, `categories_produits`, `unites_produits`, `imports_catalogue`, écrites le 9 décembre 2026), validée, avec le nettoyage du module 19 (`produits` et `services` : catégorie et unité ; `mouvements_stock` : sources `fiche_stock` et `periode_activite` ; `sequences_documents` : type `fiche_stock` ; `periodes_activite` : fermeture pour cession) ; la décision ST1 de `cahier/4` ; les règles d'`achats-et-stock.md`, de `catalogue.md` et de `societe-et-etablissements.md` que le module 19 propose, écrites.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L78) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : 020 et 059 « Inventaire » (`{"v":"m","t":"inventaire"}`, L19) gagnent le comptage ; la fiche produit gagne la catégorie et l'unité ; les fiches de casse, les catégories, les unités, l'import et la cession attendent leur image.
- **Ce que le lot écrit** :
  - la fiche de comptage et la fiche de casse : documents numérotés de l'établissement (séquence `fiche_stock`), avec un motif écrit, et, pour une casse, son motif (destruction, perte, vol) et, pour un vol, la référence de la plainte ; validées par le propriétaire, un responsable de l'établissement ou un compte à qui l'autorisation « ajuster le stock » est cochée ; un brouillon se supprime avec ses lignes, une fiche validée jamais ;
  - à la validation, avec son jeton : le grand livre lu à l'instant du comptage, chaque ligne figée (quantité au livre, écart, coût moyen, TVA réellement déduite par unité et TVA à reverser), un mouvement par ligne qui a un écart, qui désigne la fiche ; la garde en base qui refusait tout ajustement reste : elle refuse tout ajustement sans fiche validée ;
  - la TVA à reverser d'un manquant non marqué « Démarque inconnue », d'une perte ou d'un vol sans plainte (ST1 : quantité manquante × TVA réellement déduite par unité, moyenne pondérée calculée comme le coût moyen pondéré, 0 quand aucun achat n'a porté de TVA déductible ; la TVA entière, même dans une société mixte, dont le prorata ne touche pas les factures d'achat), arrondie une fois au centime par ligne ; aucune pour une démarque inconnue (BOI-TVA-DED-60-30, § 50), avec l'avertissement sur les proportions habituelles ; le taux de la TVA déduite des lignes d'inventaire d'ouverture (`lignes_inventaire_ouverture.taux_tva_deduite`) ; l'écriture `607` débit, `44574` crédit (cas 25 de la famille `ecritures`) ; la fiche en portant la somme ; la TVA de la période (L35) l'additionne, à la ligne « TVA antérieurement déduite à reverser » de la CA3 ;
  - les catégories et les unités, propres à l'établissement, archivées, jamais supprimées ; le code d'unité de la facture électronique (`C62` pour un produit sans unité), dans la liste fermée des unités qui se comptent en nombres entiers (`C62`, `H87`, `PR`, `SET`, `DZN`, `XBX`, `XPK`, `XBO`, `XRO`, `XSA`) : aucune unité de poids, de volume, de longueur ni de surface, les quantités étant toujours entières (`ecrans.md`) ;
  - l'import d'un catalogue et d'un inventaire d'ouverture par un fichier, pour la reprise d'un établissement par une autre société : le fichier contrôlé (type lu dans son contenu, taille, antivirus), ses lignes lues et le rapport des refus avant toute écriture, appliqué une seule fois ; le fichier se lit, jamais les données de l'ancienne société ;
  - la cession d'un établissement (propriétaire, mot de passe redemandé) : la sortie de tout son stock au coût moyen, dans la transaction de la fermeture pour cession, sa valeur hors taxe au journal d'audit, l'archive finale de sa caisse (L26) ; l'annulation de la cession par l'éditeur (L84) fait rentrer le même stock au même coût ;
  - le rappel de l'inventaire de fin d'exercice dans l'« À faire » d'un établissement suivi en stock sans fiche de comptage validée depuis douze mois (ST1).
- **Règles appliquées** : `achats-et-stock.md`, « Un ajustement du stock à la main », « Un produit naît seulement » et la règle du grand livre en ajout seul ; `catalogue.md`, « Une référence produit est unique dans l'établissement » ; `societe-et-etablissements.md`, la cession ; `ecrans.md`, quantités entières (S61) ; S70 (aucun compte d'un cabinet n'ouvre le panneau d'un établissement) ; ST1.
- **Calculs** : écart d'une ligne de comptage = quantité comptée moins quantité du grand livre à l'instant du comptage ; 7 comptés pour 9 au livre donnent un mouvement de −2, soit −5,00 € HT au coût moyen de 2,5000 € ; 9 comptés pour 9, aucun mouvement ; 10 articles achetés 25,00 € HT à 20 % : un manquant de 2 donne 1,00 € de TVA à reverser, et le même 1,00 € dans une société mixte au prorata de 80 % ; le même manquant en « Démarque inconnue », aucune ; les mêmes articles achetés en franchise, aucune ; 10 de plus à 25,00 € HT à 5,5 % : TVA déduite moyenne 0,3190 €, un manquant de 2 donne 0,64 € ; si 4 des 10 premiers étaient vendus avant : 0,2738 €, un manquant de 2 donne 0,55 € ; une casse « destruction » justifiée et un vol avec plainte, aucune ; la cession d'un stock de 10 à 2,5000 € sort 25,00 € HT ; la valeur du mouvement suit la règle du coût moyen pondéré d'`achats-et-stock.md`.
- **Cas de référence** : famille `stock_avance`.
- **Tests** :
  - fiche sans motif refusée ; casse sans motif de casse refusée ; plainte sur une casse qui n'est pas un vol refusée ;
  - validée par le propriétaire, par un responsable, par un compte autorisé ; refusée à un vendeur sans l'autorisation, à tout compte d'un cabinet et à l'expert-comptable déclaré ;
  - une fiche validée ne change plus et ne se supprime plus ; un brouillon se supprime avec ses lignes ;
  - quantité décimale refusée ; une unité hors de la liste fermée (`KGM`, `LTR`) refusée ; deux lignes du même produit refusées ; un article fabriqué ou un objet d'occasion refusé dans une fiche ; « Démarque inconnue » permise sur un comptage, refusée sur une casse ;
  - un mouvement sans fiche validée refusé par la base ;
  - TVA à reverser arrondie une fois, de part et d'autre d'un demi-centime ; comptée dans la période de la validation, jamais dans une autre ; aucune dans une société en franchise, en activité exonérée ou hors des territoires de la TVA ;
  - concurrence : deux fiches validées en même temps sur le même produit, une vente pendant la validation d'un comptage, une vente pendant la fermeture pour cession ;
  - import : un fichier dont le contenu n'est pas du type annoncé refusé, une référence en double sans tenir compte de la casse refusée, une ligne sans quantité refusée, un même fichier appliqué deux fois refusé ;
  - cession : stock sorti au coût moyen, valeur au journal d'audit, établissement jamais rouvert hors l'annulation par l'éditeur ; aucune facture, aucun paiement, aucune archive de la société qui cède ne bouge ;
  - le rappel de l'inventaire absent la veille des douze mois, présent le jour même ;
  - isolation : une fiche, une catégorie, une unité ou un import d'un autre établissement ou d'une autre société n'est jamais lu ni désigné ;
  - navigateur : chaque geste du comptage, de la casse, des catégories, des unités, de l'import et de la cession ; filtrer les lignes déjà chargées sans appel au serveur (zéro requête).
- **Vérification de l'isolation** : chaque nouvelle table, ses clés composées vers l'établissement, la garde du grand livre.
- **Types d'activité (TA)** : seuls les établissements « Revente d'articles » ont un stock ; un article fabriqué n'entre dans aucune fiche de comptage ni de casse (TA, parties 3.2 et 7.3).
- **Marques** : « Attend l'écran de la maquette : comptage, casse, catégories, unités, import, cession ». « À revoir après une étude : ST1 (point de loi) ». La phrase de la feuille de route (étape 7) qui laissait un compte du cabinet faire un inventaire de comptage est tranchée par l'éditeur le 9 décembre 2026 : aucun inventaire de comptage par un compte du cabinet (S70) ; `achats-et-stock.md` le disait déjà (« jamais par un compte d'un cabinet »).
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse ; étape 7 cochée.

#### L79 · Pièces jointes, contacts et coordonnées bancaires (étape 8)

- **But** : les pièces jointes isolées par établissement, les contacts des clients et des fournisseurs, les coordonnées bancaires des fournisseurs.
- **Dépend de** : L78, L13, L14.
- **Entrée** : le module 20 de la maquette (`PLAN-BASE-DANS-LE-NAVIGATEUR.md`) fini, son étude de complétude écrite (`en-cours/etude-module-20.md`), ses images acceptées ; `cahier/2`, partie 5 (`pieces_jointes`, `pieces_jointes_fournisseurs`, `contacts_clients`, `contacts_fournisseurs`, `rib_fournisseurs`, écrites le 9 décembre 2026), validée ; la taille maximale d'une pièce jointe et la confirmation d'un changement d'IBAN, choisies par l'éditeur (`PLAN-BASE-DANS-LE-NAVIGATEUR.md`, partie 5, QE10 et QE7) ; les règles de `catalogue.md` et d'`emails-audit-fichiers.md` que le module 20 propose, écrites.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L79) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : sur les fiches client (005, 031, 044) et fournisseur (017, 056), et sur les documents qui portent une pièce jointe ; ils attendent leur image.
- **Ce que le lot écrit** :
  - une pièce jointe appartient à l'établissement du document ou de la fiche qui la porte, un seul porteur par pièce ; une pièce jointe d'une fiche fournisseur appartient à la société ; une pièce justificative garde sa table (`pieces_de_charge`, `pieces_fournisseur`, `pieces_deposees`) : une pièce jointe ne la remplace jamais ;
  - chaque fichier contrôlé avant l'enregistrement (type lu dans son contenu, taille, antivirus), gardé octet pour octet avec son empreinte, sa copie nettoyée servant à l'affichage (S26) ; chaque téléchargement inscrit ;
  - les contacts d'un client dans son établissement, ceux d'un fournisseur dans la société (S123), un seul contact principal en cours par fiche ;
  - les coordonnées bancaires d'un fournisseur dans la société, l'IBAN contrôlé par sa clé (reste de la division par 97 égal à 1, norme ISO 13616), une seule ligne en cours, chaque changement une ligne nouvelle, avec la double authentification redemandée, un e-mail au propriétaire et une entrée au journal d'audit avec sa valeur avant et après (S111).
- **Règles appliquées** : `emails-audit-fichiers.md`, « Fichiers reçus » et toutes ses sous-puces ; `catalogue.md` ; S26 ; S111 ; S123 ; S70 (aucun compte d'un cabinet ni l'expert-comptable déclaré n'écrit une pièce, un contact ou un IBAN).
- **Tests** : fichier contrôlé avant l'enregistrement, refusé s'il est infecté, d'un type non permis ou trop grand ; une pièce d'un autre établissement ou d'une autre société jamais téléchargée, même par son identifiant ; une pièce d'une fiche fournisseur lue de la société, jamais d'une autre ; une pièce sur deux porteurs refusée par la base ; IBAN juste, clé fausse, pays inconnu ; un second contact principal refusé ; un contact d'une fiche archivée ; concurrence sur deux changements d'IBAN du même fournisseur ; navigateur : chaque geste.
- **Vérification de l'isolation** : chaque nouvelle table et ses clés composées.
- **Marques** : « Attend l'écran de la maquette : pièces jointes, contacts, coordonnées bancaires ». « Attend le choix de l'éditeur : taille maximale d'une pièce jointe (QE10), confirmation d'un changement d'IBAN (QE7) ». Le format HEIC (S60) est tranché par la règle : converti en JPEG à la réception par une bibliothèque libre, l'original gardé (`emails-audit-fichiers.md`, « Fichiers reçus » ; `outillage.md`, ajout de paquets, sans accord de l'éditeur pour une bibliothèque libre et maintenue).
- **Fait** : CI verte ; étape 8 cochée.

#### L80 · Données personnelles et conservation (étape 9)

- **But** : l'export et l'anonymisation des clients, les durées de conservation et leurs effacements, le sort des sociétés jamais validées, la démonstration publique sans traceur, l'analyse d'impact de la vérification par courrier.
- **Dépend de** : L79.
- **Entrée** : le module 21 de la maquette (`PLAN-BASE-DANS-LE-NAVIGATEUR.md`) fini, son étude de complétude écrite (`en-cours/etude-module-21.md`), ses images acceptées ; `cahier/2`, partie 5 (`demandes_donnees_personnelles`, écrite le 9 décembre 2026, et `clients.anonymise_le`), validée ; les décisions DP1 à DP3 de `cahier/4` ; la liste fermée des effacements de `caisse-et-clotures.md` complétée du fichier d'export d'une demande, des envois des webhooks, des journaux système et des données des comptes d'une inscription jamais validée, écrite avant le code.
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `config-et-outillage.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - garde tels quels 1 fichier : `conservation.php` ;
  - ajoute les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** : les demandes d'export et d'anonymisation d'une fiche client ; la page « Conservation » de l'espace de la société ; l'« À faire » d'une demande à moins de huit jours de son échéance et d'une fiche client sans document depuis trois ans ; ils attendent leur image.
- **Ce que le lot écrit** :
  - la demande d'un client, notée dans son établissement, avec son échéance d'un mois après sa réception (DP1) ;
  - l'export des données d'un client de l'établissement : sa fiche, ses contacts, les pièces jointes de sa fiche et la liste de ses documents émis avec leurs PDF, dans un ZIP gardé 7 jours ;
  - son anonymisation sur la fiche, refusée tant que le client a une facture due, un devis en cours ou un document en brouillon ; ses contacts et les fichiers des pièces jointes de sa fiche effacés ; les documents émis gardent leurs mentions, conservés à part comme documents légaux ;
  - l'alerte d'une fiche client sans aucun document depuis trois ans, qui propose l'anonymisation, sans rien effacer (DP2) ;
  - les effacements de la liste fermée, chacun à son échéance, par une commande planifiée qui filtre explicitement par établissement ou par société : traces techniques après un an ; copies de pièces de la vérification dès la décision ; jetons après 30 jours ; téléchargements par période 7 jours après leur demande ; fichier d'export d'une demande 7 jours après sa production ; envois des webhooks 30 jours après leur événement ; journaux système un an après leur écriture ; demandes d'inscription non confirmées ; données des comptes d'une inscription jamais validée 5 ans après sa clôture, la ligne de la société close gardée avec son SIREN et sa date de clôture (DP3) ; invitations d'un cabinet 48 heures après leur fin, 7 jours pour une invitation refusée ; entrées d'audit de gestion des accès après 5 ans ; vérifications d'une société 5 ans après la fin de la relation ; identité du vendeur d'une ligne du livre de police le lendemain du dixième anniversaire de la clôture de l'exercice de son inscription ; données d'une société ou d'un cabinet qui part, après la livraison de son export complet ;
  - la durée de conservation affichée : opérations 10 ans, journal des accès 5 ans, données de vérification 5 ans après la fin de la relation (S161) ;
  - le contrôle de la démonstration publique : le fichier de la maquette ne charge aucune ressource d'un autre site et sa politique de contenu interdit toute connexion et tout envoi de formulaire (`demonstration.md`) ;
  - l'analyse d'impact de la vérification des sociétés par courrier, tenue à jour dans le dépôt.
- **Règles appliquées** : `caisse-et-clotures.md`, « Conservation et effacements » et toutes ses sous-puces ; `emails-audit-fichiers.md` ; `catalogue.md`, la fiche anonymisée ; `societe-et-etablissements.md`, les inscriptions jamais validées ; `demonstration.md`, « Tout se passe dans le navigateur du visiteur » ; S11 ; S22 ; S161 ; DP1 à DP3.
- **Calculs** : échéances en jours du calendrier de l'établissement ; une ligne du livre de police d'un exercice clos le 2027-12-31 perd l'identité du vendeur le 2038-01-01, jamais le 2037-12-31 ; une demande reçue le 2027-01-31 a son échéance le 2027-02-28 ; une inscription close le 2027-03-01 perd les données de ses comptes le 2032-03-01.
- **Cas de référence** : famille `conservation`.
- **Tests** : chaque effacement la veille de son échéance (rien ne s'efface) et le jour même (l'effacement se fait) ; aucune autre suppression permise par la base ; une anonymisation refusée tant qu'une facture est due, permise après son dernier paiement ; un document émis jamais modifié par l'anonymisation de son client ; l'export comptable d'un exercice dont toutes les périodes sont figées, refait après l'anonymisation d'un client, identique octet pour octet au précédent (`CompAuxLib`, le nom figé sur le document ; module 21 de la maquette) ; un export qui ne contient que le client demandé, de son seul établissement ; l'alerte d'une fiche sans document absente à trois ans moins un jour, présente à trois ans, sans effacement ; un vendeur, un compte d'un cabinet et l'expert-comptable déclaré refusés sur chaque geste ; une demande d'un autre établissement jamais lue ni désignée ; concurrence entre un effacement et une lecture ; navigateur : chaque geste.
- **Vérification de l'isolation** : chaque commande planifiée filtre par établissement ou par société, et `app:verifier-isolation` le contrôle.
- **Marques** : « Attend l'écran de la maquette : demandes d'export et d'anonymisation d'un client, page « Conservation » ». « À revoir après une étude : S11, S22, DP1 à DP3 (points de loi), S161 ».
- **Fait** : CI verte ; étape 9 cochée après CT3.

#### CT3 · Relance de la campagne après l'étape 9

- **But** : relancer la campagne sur tout ce que L01 à L80 ont construit, comme le demande l'étape 9.
- **Dépend de** : L80.
- **Code existant** : aucun fichier de `cahier/8-reprise-du-code-existant/` n'est à la campagne ; elle relance les tests des lots faits, tests existants compris, tels que les décrivent leurs fichiers de `cahier/7-tests-de-piliqi/tests-existants/`.
- **Ce que la campagne fait** : comme CT1, avec en plus un cabinet d'expertise comptable vérifié, son propriétaire et deux collaborateurs, lié à deux des sociétés, chacun des collaborateurs avec un dossier ouvert ; un dossier d'un client qui n'est pas sur PILIQI ; l'isolation entre deux cabinets, entre deux dossiers d'un même cabinet et entre deux collaborateurs ; les effacements de L80 à leur échéance.
- **Marques** : « À revoir après une étude : équipe et rôles du cabinet (Q2) ; client pas sur PILIQI (en cours) ».
- **Fait** : CI verte et rapport publié.

#### L81 · API v1 et webhooks (étape 10)

- **But** : l'API publique, ses jetons, ses ressources, ses limites de débit, sa pagination, et les webhooks.
- **Dépend de** : CT3.
- **Entrée** : l'accord de l'éditeur sur l'API publique REST, ses webhooks et OAuth 2.0 (`outillage.md`, « chaque service extérieur du cahier »), sur les ressources de la version 1 et sur les événements des webhooks (`PLAN-BASE-DANS-LE-NAVIGATEUR.md`, partie 5, QE3 et QE9) ; le module 22 de la maquette fini, son étude de complétude écrite (`en-cours/etude-module-22.md`), ses images acceptées ; `cahier/2`, parties 1 (`jetons_api`, `autorisations_jetons_api`) et 2 (`adresses_webhooks`, `envois_webhooks`), écrites le 9 décembre 2026, validées.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L81) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : « API et webhooks » dans l'espace de la société et dans les paramètres d'un établissement ; la documentation de l'API v1 ; ils attendent leur image.
- **Ce que le lot écrit** :
  - les jetons, chacun lié à une seule société ou à un seul établissement, au compte qui le crée et aux seules autorisations cochées que ce compte a lui-même ; montré une seule fois, gardé par son empreinte, un an au plus ; un jeton ne lit et n'écrit que dans sa portée, et perd tout accès quand son compte perd la portée ;
  - les ressources de la version 1, chaque écriture par la même action que l'écran, avec sa validation, son jeton de demande (en-tête `Idempotency-Key`, lié au contenu) et sa relecture des fiches ;
  - la limitation de débit par jeton (60 demandes par minute par défaut, 600 au plus), la pagination par curseur (100 lignes au plus) ;
  - les webhooks signés (HMAC-SHA256), sans aucun `id` ni aucune colonne secrète dans leur corps, rejoués sans doublon après un échec (1, 5 et 30 minutes, puis 2, 6 et 24 heures ; l'adresse désactivée après dix échecs de suite, avec un e-mail au propriétaire), chacun inscrit au journal des échanges des interfaces (S111) et effacé 30 jours après son événement.
- **Règles appliquées** : `paiements-et-avoirs.md`, jetons uniques liés au contenu de la demande ; `achats-et-stock.md` (achats et avoirs reçus par l'API) ; `documents-de-vente.md` ; `catalogue.md` ; `emails-audit-fichiers.md`, « Fichiers reçus » ; `isolation-et-lectures.md` (un jeton n'ouvre que la portée de son compte).
- **Tests** : un jeton d'un établissement refusé dans un autre, avec la réponse 404 de toute ressource inconnue, sans dire que l'objet existe ; un jeton révoqué, expiré ou dont le compte a perdu la portée ; une autorisation non cochée ; un jeton d'un vendeur, d'un observateur, d'un compte d'un cabinet ou de l'expert-comptable déclaré refusé par la base ; la limite de débit atteinte et dépassée (429 avec `Retry-After`) ; une demande rejouée avec le même jeton de demande, et le même jeton avec un autre contenu ; la pagination qui rend chaque ligne une fois ; un webhook qui échoue puis réussit, sans doublon ; un événement d'un établissement jamais envoyé à une adresse d'un autre ; concurrence sur deux écritures du même objet.
- **Vérification de l'isolation** : les jetons et les webhooks, leurs portées.
- **Marques** : « Attend l'écran de la maquette : jetons de l'API et webhooks ». « Attend le choix de l'éditeur : accord sur l'API, ressources de la version 1, événements des webhooks (QE3, QE9) ».
- **Fait** : CI verte ; étape 10 cochée.

#### L82 · Intégrations externes (étape 11)

- **But** : la couche des intégrations, branchée sur les événements de PILIQI : paiement en ligne, outils comptables, outils du client.
- **Dépend de** : L81.
- **Entrée** : l'accord de l'éditeur sur chaque service (`outillage.md`) ; la règle du paiement reçu en ligne, tranchée par l'éditeur le 9 décembre 2026 et conçue au module 23 de la maquette (`PLAN-BASE-DANS-LE-NAVIGATEUR.md`), écrite dans `paiements-et-avoirs.md`, `caisse-et-clotures.md`, `documents-de-vente.md` et `comptes-et-equipe.md` avant le code : PILIQI l'enregistre seul, dès que le prestataire le confirme, au nom de l'établissement, sans vendeur, en mode « Paiement en ligne », jamais au nom d'un compte ; le module 23 fini, son étude de complétude écrite (`en-cours/etude-module-23.md`), ses images acceptées ; `cahier/2`, parties 2 (`connexions_integrations`) et 6 (`comptes_paiement_en_ligne`, `liens_paiement`, `paiements_en_ligne`), écrites le 9 décembre 2026, validées, avec le nettoyage du module 23 (`paiements`, `clotures_caisse`, `actions_traitees`, `envois_documents`) ; la décision PE1 de `cahier/4`.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L82) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : « Paiement en ligne » des paramètres de l'établissement ; le bouton « Lien de paiement » de la fiche facture ; la page publique de paiement ; « Intégrations » de l'espace de la société ; la ligne « Paiement en ligne » de la clôture du jour ; ils attendent leur image.
- **Ce que le lot écrit** :
  - une interface par service, sa fausse implémentation, son journal des échanges ;
  - le compte de l'établissement chez le prestataire, ouvert par le propriétaire seul, au nom de l'entreprise, qui reçoit l'argent directement ; les frais du prestataire restent à la charge de l'établissement, hors de PILIQI ;
  - le lien de paiement d'une facture émise, pour son reste dû, un seul ouvert par facture, envoyé par e-mail (L27) ; pour un devis, l'établissement le transforme d'abord en facture (L25) ;
  - chaque paiement reçu en ligne, sur la notification signée du prestataire, passe par l'action de paiement de L22, d'origine système, sans vendeur, avec la clé de rejeu de la notification pour jeton, dans la caisse sécurisée, avec sa TVA exigible répartie comme tout encaissement (S19) ; un surplus devient un crédit du client ; ses écritures (module 23 de la maquette ; cas 14 de la famille `ecritures`) : confirmation au journal `CA-EL`, `5118` débit, `411` crédit, et la TVA exigible gardée de `44585…` à `44571…` ; contestation, l'inverse ; le versement du prestataire s'affecte (L57) à `5118` et ses frais à `6278` ;
  - une contestation par la banque du client : une contre-passation (L22), la facture redevenue due, rien de remboursé ;
  - les outils comptables branchés par l'API et les webhooks de L81.
- **Règles appliquées** : `paiements-et-avoirs.md` ; `caisse-et-clotures.md` ; `documents-de-vente.md` ; `tva-exigible-et-regimes.md` ; S19 ; S20 ; S116 ; PE1.
- **Cas de référence** : famille `paiement_en_ligne`.
- **Tests** : un événement rejoué sans doublon ; un paiement en ligne d'un établissement jamais imputé dans un autre, même si la notification nomme une facture d'un autre établissement ; une notification du prestataire dont la signature est fausse, refusée sans rien écrire ; un lien sur une facture en brouillon ou payée refusé, un second lien ouvert refusé ; un compte de paiement ouvert par un autre compte que le propriétaire, ou dans une société suspendue, refusé ; un encaissement au comptoir sans compte refusé ; la contestation contre-passe et la facture redevient due ; concurrence entre un paiement en ligne et un paiement au comptoir sur la même facture : jamais deux fois le même dû ; TVA exigible au centime sur les cas de référence.
- **Vérification de l'isolation** : chaque nouvelle table, ses clés composées et le journal des échanges des interfaces ; la page publique de paiement ne lit que la facture de son lien.
- **Marques** : « Attend le choix de l'éditeur : prestataire de paiement en ligne, outils comptables, outils du client (`cahier/1` § 30, S116, QE4, QE5) ». « Attend l'écran de la maquette : paiement en ligne, intégrations ». « À revoir après une étude : PE1 (point de loi) ».
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse ; étape 11 cochée.

#### L83 · Abonnements (étape 12)

- **But** : les abonnements de chaque société pour ses établissements, leurs plans et limites, la facturation des sociétés par l'éditeur, l'abonnement d'un cabinet et la facturation des clients qu'il invite.
- **Dépend de** : L82.
- **Entrée** : les plans, leurs limites, leurs fonctionnalités et leurs prix, décidés par l'éditeur (`PLAN-BASE-DANS-LE-NAVIGATEUR.md`, partie 5, QE1) ; l'abonnement d'un cabinet et la facturation des clients qu'il invite ou qui le rejoignent par la déclaration de leur expert-comptable, décidés à cette étape (`cabinets.md`, « L'abonnement d'un cabinet » ; QE2) ; le prestataire qui encaisse les abonnements et la plateforme agréée des factures de l'éditeur (QE6) ; le module 24 de la maquette fini, son étude de complétude écrite (`en-cours/etude-module-24.md`), ses images acceptées ; `cahier/2`, parties 16 (`plans_abonnement`) et 1 (`periodes_abonnement`, `series_factures_editeur`, `factures_editeur`, `lignes_facture_editeur`, `paiements_factures_editeur`, `suspensions_societe`), écrites le 9 décembre 2026, validées ; la décision AB1 de `cahier/4` ; la ligne de `charges-et-tva.md` sur la société suspendue ou résiliée, réécrite d'après la réponse de l'éditeur du 9 décembre 2026.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L83) ; le lot écrit tout ce qu'il décrit.
- **Écrans** : « Abonnement » et « Factures de PILIQI » de l'espace de la société ; le choix d'un plan à la validation de la société ; le bandeau d'une société suspendue pour impayé ; « Abonnements payés pour mes clients » de l'espace du cabinet ; ils attendent leur image.
- **Ce que le lot écrit** :
  - les plans, dont un prix ne change jamais (un nouveau prix est un nouveau plan daté), les abonnements, leurs périodes, la suspension, la résiliation et la réactivation au niveau de la société ; une seule période en cours par société ;
  - l'abonnement d'un établissement s'arrête à sa fermeture et reprend à sa réouverture, d'après ses périodes d'activité (L11) ; une société non validée n'est jamais facturée ; toute société naît avec au moins un établissement, et l'établissement d'un cabinet compte comme celui de toute société (TA, parties 4 et 5) ;
  - la facture de l'éditeur, émise le premier jour du mois pour le mois écoulé, une ligne par établissement pour ses jours ouverts, dans la série propre à la société, figée à l'émission, déposée sur la plateforme agréée de l'éditeur ; une erreur se corrige par un avoir ; les factures de l'éditeur suivent les mêmes lois que celles des sociétés, facture électronique comprise (AB1) ;
  - le prélèvement et son rejet ; après 15 jours sans paiement, la suspension pour impayé ;
  - dans une société suspendue ou résiliée, la CA3 s'arrête et aucune charge ne se dépose ; les clôtures de caisse et l'e-reporting de ses établissements continuent ;
  - chaque suspension et sa levée (`suspensions_societe`, `suspensions_societe_seule_la_levee`) : ouverte dans la transaction de chaque geste qui suspend la société, levée dans celle de la réactivation, jamais par une résiliation, une révocation ou une fermeture ; après la levée (règle réécrite le 09/12/2026, correction 4b du plan comptable), chaque période qui n'a dans PILIQI ni CA3 déposée, ni note, ni copie se prépare de nouveau dans PILIQI comme avant la suspension (par le cabinet lié, L60, ou par la note sans cabinet lié, L35), et la société note, même avec un cabinet lié, chaque période finie avant la levée qu'elle a déjà déclarée hors de PILIQI (branche de la levée de `ca3_societe_compte_qui_note` : une période qui finit au plus tard la veille du jour de la dernière levée, au calendrier du siège, quelle que soit la date de son dépôt, jamais une période qui a une copie du cabinet ; Q5 du quatrième contrôle), une transmission rejetée ne comptant pas comme une CA3 déposée ; tant qu'une période finie avant la levée n'est ni déclarée dans PILIQI ni notée, les périodes qui la suivent, jusqu'à la première déclarée dans PILIQI ou notée, dont la ligne 27 ancre de nouveau la chaîne, sont des estimations sans crédit reporté (règle réécrite, correction 4c du plan comptable), et l'exercice qui couvre la période non déclarée ne se clôture pas (L64) ; le crédit de départ n'est pas la voie de la reprise (`charges-et-tva.md`, « Société suspendue, résiliée, révoquée ou close » ; QE25 tranchée le 9 décembre 2026) ;
  - les limites du plan : un compte ou un établissement au-delà, refusé avec le message du plan ; une fonctionnalité hors du plan, fermée avec le plan qui l'ouvre ;
  - le cabinet qui paie l'abonnement d'un client invité, accepté par le client : sa facture nomme le client, jamais le nombre de ses établissements.
- **Règles appliquées** : `societe-et-etablissements.md`, « Une société sans établissement ne vend rien et n'est jamais facturée », que TA, partie 4, rend sans objet, et les règles de l'abonnement que le module 24 propose ; `cabinets.md` ; `charges-et-tva.md` ; feuille de route, étape 12 ; AB1.
- **Calculs** : montant HT d'une ligne = prix mensuel × jours ouverts ÷ jours du mois, arrondi une fois au centime ; TVA de chaque ligne = HT × taux, arrondie une fois au centime, puis TTC = HT + TVA ; le taux selon le territoire du siège du client, figé sur la facture (AB1 ; `territoires-et-ventes-hors-de-france.md`) : 20 % en métropole et en Corse ; 8,5 % en Guadeloupe, en Martinique et à La Réunion, due par l'éditeur, sans mention d'autoliquidation ; aucune TVA, avec « TVA non applicable, art. L. 211-92 du CIBS », en Guyane, à Mayotte, à Saint-Martin, à Saint-Barthélemy, à Saint-Pierre-et-Miquelon et hors de l'Union ; aucune, avec « Autoliquidation », pour un assujetti d'un autre pays de l'Union ; 30,00 € HT d'un mois entier : 36,00 € TTC en métropole, 32,55 € à La Réunion, 30,00 € en Guyane ; 17 jours d'un mois de 31 : 16,45 € HT, TVA 3,29 € à 20 % et 1,40 € à 8,5 % ; deux établissements à 30,00 € HT, l'un fermé le 10 d'un mois de 30 jours : 39,00 € HT, TVA 7,80 €, TTC 46,80 € ; un établissement rouvert le 21 d'un mois de 31 jours : 10,65 € HT ; un établissement fermé tout le mois n'est pas facturé.
- **Cas de référence** : famille `abonnement` (valeurs fictives jusqu'au choix des prix par l'éditeur).
- **Tests** : société non validée, suspendue, résiliée, réactivée ; un établissement fermé puis rouvert dans la période ; une limite du plan atteinte et dépassée ; une facture émise qui ne change plus, un avoir qui la corrige, un numéro jamais redonné ; deux séries dont le préfixe ne dit rien de l'ordre des inscriptions ; aucune facture d'abonnement ne révèle un autre établissement à un compte qui ne le voit pas ; dans une société suspendue, une charge et une CA3 refusées, une clôture de caisse et un e-reporting faits ; concurrence entre une fermeture d'établissement et la facturation ; `suspensions_societe` : ouverte au geste qui suspend, une seconde ouverte refusée, une suspension d'une société non suspendue refusée, la levée posée par la réactivation, une levée avant la société active refusée, une levée, un motif ou un instant changé refusés, une ligne effacée refusée, une levée qui n'est pas après la suspension refusée, la suspension d'une société résiliée restée ouverte, le contrôle de la nuit qui relève une société suspendue sans suspension ouverte et une société active avec une suspension ouverte, deux suspensions lancées ensemble (groupe `concurrence`) dont une seule s'ouvre ; CA3 notées après la levée (plan, module 10 ; Q5 du quatrième contrôle), société au mensuel avec un cabinet lié, suspendue le 15/03 et réactivée le 20/05 : toute note refusée avant la levée ; la CA3 de février, déposée le 14/03, le 15/03, le 20/05 ou le 25/05, permise ; la CA3 de janvier sans copie, déposée le 25/05, permise ; une CA3 d'avril déposée le 25/05 permise, une CA3 de mai refusée ; réactivée le 01/05, avril permis, réactivée le 30/04, refusé ; suspendue le 05/03 et réactivée le 20/05, février déposé le 25/05 permis ; une période qui a une copie du cabinet refusée ; une note puis la copie de la même période à l'accusé : la copie remplace la note ; deux suspensions levées : la dernière levée compte ; une société suspendue puis résiliée : aucune note ; la suspension d'une autre société n'ouvre aucune note ; deux notes de la même période lancées ensemble, une seule passe ; chaîne (tests remis dans le sens de la règle réécrite, correction 4c du plan comptable) : février noté avec 500 € de ligne 27, mars et avril ni déclarés ni notés, la TVA d'avril et de mai sans crédit reporté ; avril déclaré hors de PILIQI et noté avec 1 200 € de ligne 27, mars pas encore noté : mai part de la ligne 27 d'avril, 1 200 € ; avril copié avec 800 € de ligne 27, mars sans CA3 : mai part de 800 € ; mars noté ensuite : avril et mai ne changent pas ; clôture de l'exercice qui couvre la suspension refusée tant que mars n'est pas noté, même avec avril et mai déclarés, permise après sa note ; reprise (correction 4b du plan comptable) : mars, finie avant la levée et sans CA3, préparée et télétransmise de nouveau par le cabinet lié le 20/05 permise, le 19/05 refusée (L60) ; mars déjà notée ou copiée : préparation refusée ; une transmission rejetée : préparation de nouveau permise, et note permise ; mars ni déclarée dans PILIQI ni notée : la TVA d'avril et de mai, estimation sans crédit reporté.
- **Vérification de l'isolation** : chaque nouvelle table ; les abonnements, les suspensions et les factures de l'éditeur, par société ; le contrôle de la nuit de `suspensions_societe` (une société suspendue a sa suspension ouverte, une société active n'en a aucune).
- **Marques** : « Attend le choix de l'éditeur : plans et prix (QE1), abonnement d'un cabinet (QE2), prestataire de paiement des abonnements (`outillage.md`, QE6), plateforme agréée des factures de l'éditeur (QE13) ». « Attend l'écran de la maquette : plans, abonnement, factures de l'éditeur ». « À revoir après une étude : AB1 (point de loi) ».
- **Fait** : CI verte ; relecture par le relecteur TVA et caisse ; étape 12 cochée.

#### L84 · Administration de l'éditeur (étape 13)

- **But** : les écrans de l'éditeur, qui reprennent ses commandes `editeur:*`, et ses statistiques.
- **Dépend de** : L83.
- **Entrée** : les lectures de l'éditeur, que le module 25 de la maquette (`PLAN-BASE-DANS-LE-NAVIGATEUR.md`) propose, dont l'accès aux données d'un établissement, explicite, borné et audité, ajoutées à `isolation-et-lectures.md` avant le code ; le module 25 fini, son étude de complétude écrite (`en-cours/etude-module-25.md`), ses images acceptées ; `cahier/2`, partie 2 (`operateurs_editeur`, `journal_editeur`, `ouvertures_editeur`, `recuperations_propriete`, `journaux_systeme`, écrites le 9 décembre 2026), validée, et la clé de `attestations_editeur` (partie 6) vers `operateurs_editeur` ; la décision AD1 de `cahier/4`.
- **Code existant** (`cahier/8-reprise-du-code-existant/` : `app-domain-tenancy.md`, `app-http-console-et-autres.md`, `config-et-outillage.md`, `tests-feature-1.md`) : le lot part du code existant, ligne par ligne comme `cahier/8` le dit.
  - reçoit de L09 2 fichiers, qu'il adapte : `RegistreDesOperateurs.php` (les opérateurs se lisent dans `operateurs_editeur`), `config/editeur.php` (la liste des opérateurs en sort) ;
  - reçoit de L01, déjà renommé, 1 fichier, qu'il adapte : `ProcedureDeLEditeur.php` (chaque procédure s'inscrit aussi à `journal_editeur`) ;
  - tests : 1 fichier de tests existants (`ProceduresTest.php`, adapté comme le dit sa ligne : sa préparation crée ses opérateurs par leur fabrique, toutes ses assertions gardées), décrit méthode par méthode dans `cahier/7-tests-de-piliqi/tests-existants/` ;
  - ses écrans appellent les actions des commandes `editeur:*` que L01, L09, L26 et L46 gardent (`app-http-console-et-autres.md`), sans les réécrire ;
  - ajoute les tables nouvelles de la partie 2, la colonne `operateur_editeur_id` de `attestations_editeur` et sa clé, dans la migration de création de L26 (la migration de `operateurs_editeur` datée avant elle), les tests de la liste du lot que les tests existants ne portent pas et tout ce que le lot décrit sans ligne dans `cahier/8`.
- **Écrans** : l'espace de l'éditeur (connexion, tableau de bord, sociétés, établissements, comptes, abonnements et factures, une page par procédure, récupération, ouvertures, journal de l'éditeur, journaux système, attestations) ; « Assistance de PILIQI » dans l'espace de la société ; ils attendent leur image.
- **Ce que le lot écrit** :
  - les comptes de l'éditeur, distincts de ceux des sociétés, et l'authentification de ses opérateurs (2.6) : identifiant, secret, double authentification ; au moins un administrateur actif ; un compte d'une société refusé sur chaque écran de l'éditeur, un opérateur refusé sur chaque écran d'une société ;
  - les écrans des sociétés, des établissements, des comptes, des abonnements et de la suspension d'une société ou d'un établissement, chacun par une lecture de l'éditeur filtrée et testée ; la suspension d'une société par l'éditeur ouvre sa ligne de `suspensions_societe` (motif editeur), et sa levée la lève, dans la transaction du geste (L83) ; test : une suspension par l'éditeur puis sa levée ouvrent et lèvent la ligne, et la société note ensuite les CA3 déposées pendant la suspension ;
  - les écrans des procédures exceptionnelles : clôture d'une inscription (refus ou type d'activité choisi par erreur), pièces, nouveaux courriers et traitement à la main d'un courrier non reçu, révocation d'une société qui a pris le SIREN d'un autre, libération d'un SIRET, vérification et refus de l'inscription d'un cabinet à l'Ordre, constat de sa radiation, examen et correction exceptionnelle d'un SIREN, changement légal de fin d'exercice, annulation d'une cession, retrait d'un ticket Z non signé ; chacune avec sa justification, sa pièce et, pour une procédure grave, un second opérateur, inscrite à `journal_editeur` ;
  - la récupération du compte d'un propriétaire et le transfert de propriété forcé : justificatif, code reçu par courrier recommandé à l'adresse officielle du siège lue au registre national des entreprises (à défaut, pour une association, au répertoire Sirene), comme à l'inscription, délai d'opposition de 7 jours, deux opérateurs distincts ;
  - l'accès d'un opérateur aux données d'un établissement : sur la demande du propriétaire, pour un incident ou pour une réquisition, motivé, 24 heures au plus, en lecture seule, chaque page lue inscrite à `journal_editeur`, visible du propriétaire, qui le ferme lui-même (AD1) ;
  - la délivrance de l'attestation de chaque établissement par l'écran (`attestations_editeur`, L26) ;
  - les statistiques, agrégées, sans nom, et les journaux du système, effacés un an après leur écriture.
- **Règles appliquées** : feuille de route, étape 13 ; `comptes-et-equipe.md` ; `societe-et-etablissements.md` ; `cabinets.md` ; `caisse-et-clotures.md` ; `isolation-et-lectures.md`, lectures de l'éditeur ; S17 ; AD1.
- **Tests** : chaque procédure permise et refusée (justification vide, pièce manquante, second opérateur absent ou le même) ; le délai d'opposition la veille et le jour de son terme ; un compte d'une société refusé sur chaque écran de l'éditeur ; un opérateur refusé sur chaque geste d'une société ; une ouverture de plus de 24 heures refusée ; une lecture d'un établissement hors d'une ouverture en cours refusée ; chaque accès de l'éditeur aux données d'un établissement inscrit au journal ; le dernier administrateur de l'éditeur jamais désactivé ; le journal de l'éditeur jamais modifié ni supprimé ; un journal système effacé au bout d'un an, jamais avant ; une seconde attestation pour la même version refusée ; concurrence entre deux opérateurs sur la même procédure ; navigateur : chaque geste.
- **Vérification de l'isolation** : les lectures de l'éditeur, chacune filtrée et testée ; `operateurs_editeur`, `journal_editeur` et `journaux_systeme`, de portée globale, jamais lus par un compte d'une société.
- **Marques** : « Attend l'écran de la maquette : administration de l'éditeur (S139) ». « À revoir après une étude : AD1 (point de loi) ».
- **Fait** : CI verte ; étape 13 cochée après CT4.

#### CT4 · Relance de la campagne après l'étape 13

- **But** : relancer la campagne sur tout ce que L01 à L84 ont construit, comme le demande l'étape 13.
- **Dépend de** : L84.
- **Code existant** : aucun fichier de `cahier/8-reprise-du-code-existant/` n'est à la campagne ; elle relance les tests des lots faits, tests existants compris, tels que les décrivent leurs fichiers de `cahier/7-tests-de-piliqi/tests-existants/`.
- **Ce que la campagne fait** : comme CT3, avec en plus l'API, les intégrations par leurs fausses implémentations, les abonnements et les procédures de l'éditeur.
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
- **Règles appliquées** : protocole, points 3 et 7 ; `outillage.md`.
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
  - la finition : version des écrans (S54), gris (S55), cartes sur téléphone (S102), clavier, chiffres alignés, états et confirmations (S107), palette Ctrl K (S108), bulles d'information (S104), pages « Cette page n'est pas ouverte à votre compte. » et « Page introuvable » (S105) ; clavier seul dans la saisie et les écrans de production (ENF-18) ; WCAG 2.1 niveau AA dans l'espace de la société et sur téléphone (ENF-19) ; Chromium, plus le petit groupe sous Firefox et WebKit (S58, ENF-20) ;
  - la double authentification des propriétaires et des administrateurs que demande l'étape 15, dans la forme de S79 codée en L07.
- **Règles appliquées** : `ecrans.md` en entier ; protocole, point 8 ; S54, S55, S58, S102, S104, S105, S107, S108 ; S79.
- **Tests** : la matrice elle-même, dans `tests/Browser`, groupe par panneau.
- **Vérification de l'isolation** : aucune table nouvelle ; la matrice prouve, compte par compte, qu'aucun écran ne montre un autre établissement ni une autre société.
- **Marques** : « À revoir après une étude : S79, S102, S104, S105, S107, S108 ; anciennes maquettes à intégrer ».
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
  - l'audit de sécurité interne selon l'OWASP ASVS 5.0.0, niveau 2, l'isolation des sociétés, des établissements et des clients d'un cabinet d'abord, sur une copie aux données fictives, avec son rapport dans une page privée ; le test d'intrusion extérieur si l'éditeur le commande (ENF-11) ;
  - la revue fiscale indépendante, qui relit les décisions de `cahier/4` sans qu'aucune n'en dépende ;
  - la mise à jour de tous les paquets à leur dernière version, version majeure comprise, tout testé ; Dependabot remis en route (`open-pull-requests-limit` retiré de `.github/dependabot.yml`) ; les paquets restent ensuite toujours à jour.
- **Règles appliquées** : feuille de route, étape 15 ; `outillage.md` ; `caisse-et-clotures.md` ; S117 (hébergement en France ou dans l'Union, chiffrement, sauvegardes et objectifs de reprise) ; ENF-01, ENF-02, ENF-09, ENF-12, ENF-13.
- **Tests** : groupe `protections` sous le compte de l'application : chaque UPDATE, DELETE et TRUNCATE refusé sur chaque table en ajout seul ; une restauration d'essai suivie de `caisse:verifier` ; le diagnostic refuse une configuration où APP_DEBUG est vrai, où les témoins ne sont pas sécurisés, où HTTPS manque.
- **Vérification de l'isolation** : `app:verifier-isolation` tourne chaque nuit en production, sous le compte de l'application, et prévient l'éditeur au moindre problème (protocole, point 6).
- **Marques** : « Attend le choix de l'éditeur : hébergeur en France ou dans l'Union, coffre des clés, second site des sauvegardes (S117) ». « À revoir après une étude : S117 ».
- **Fait** : CI verte, rapport d'audit publié.

#### CT5 · Campagne de tests finale

- **But** : la campagne finale sur une machine dédiée, au volume complet.
- **Dépend de** : L87.
- **Code existant** : aucun fichier de `cahier/8-reprise-du-code-existant/` n'est à la campagne ; elle relance les tests des lots faits, tests existants compris, tels que les décrivent leurs fichiers de `cahier/7-tests-de-piliqi/tests-existants/`.
- **Ce que la campagne fait** : comme CT4, au volume de `cahier/1` § 31 (1 000 dossiers par cabinet, un million de lignes par exercice et par dossier, ENF-07), avec les temps de réponse d'ENF-03 à ENF-06 et d'ENF-24 mesurés, et les protections sous le compte de l'application.
- **Marques** : « Attend le choix de l'éditeur : machine dédiée au volume complet (service payant, `outillage.md`) ».
- **Fait** : CI verte et rapport publié.

#### L88 · Mise en ligne et démonstration publique

- **But** : déployer PILIQI et mettre en ligne la démonstration publique.
- **Dépend de** : CT5.
- **Code existant** : aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L88) ; le lot écrit tout ce qu'il décrit.
- **Ce que le lot écrit** :
  - le déploiement, avec les caches de configuration et de routes refaits sur chaque serveur ;
  - la démonstration publique, construite depuis la version de la maquette que réalise entièrement le code mis en production ; cette version (le champ `version` du fichier des cas de référence) s'écrit dans ce plan, à cette ligne, au moment de la mise en ligne, et la démonstration se remplace à chaque mise en production ;
  - la démonstration servie comme un fichier statique, sur son propre domaine, jamais celui du site réel ni l'un de ses sous-domaines, avec `connect-src 'none'` et `form-action 'none'`, sans les annotations de travail ni l'administration de l'éditeur ;
  - le lien vers la démonstration depuis les pages publiques de PILIQI et depuis l'espace d'une société.
- **Règles appliquées** : `demonstration.md` en entier ; feuille de route, étape 15.
- **Tests** : le fichier publié ne charge aucune ressource d'un autre site ; ses en-têtes interdisent toute connexion et tout envoi de formulaire ; chaque document qu'il produit porte « Démonstration — sans valeur » ; les cas de référence de la version publiée sont ceux que les tests de PILIQI rejouent.
- **Vérification de l'isolation** : la commande tourne sur chaque serveur après le déploiement.
- **Types d'activité (TA)** : la démonstration montre le propriétaire qui vend, l'article fabriqué, `jmorel`, `srenaud` et `drak` avec leurs établissements, et le compte d'une personne seule qui vend, une boulangère micro-entrepreneuse (TA, partie 7.1). Entrée : `demonstration.md` réécrit (TA, partie 7.2).
- **Marques** : « Attend le choix de l'éditeur : domaine de la démonstration et hébergeur (S117) ».
- **Fait** : CI verte, PILIQI en ligne ; étape 15 cochée.

## 4. Tableaux de couverture

Ces tableaux se relisent à chaque changement de la maquette, du cahier ou des règles. Les tableaux 4.3 et 4.4 se tirent du texte des lots de la partie 3 ; le tableau 4.6, de `cahier/8-reprise-du-code-existant/`.

### 4.1 Étapes de la feuille de route

| Étape | Lots |
| --- | --- |
| 0 · Nouveau PILIQI, conçu dans la maquette et le cahier | condition de départ de L01 (« commence à créer le code ») ; ce plan. Le lot CIBS n'a pas de lot à part : la TVA au CIBS s'écrit dès L16 et L21 (S14), et chaque calcul suit la loi à sa date (1.3) |
| 1 · Corrections et architecture société, établissements, membres | L01 à L33 (L30 à L33 : activités des établissements, TA) |
| 1 bis · Campagne de tests initiale | CT1, relancée en CT2, CT3, CT4 et CT5 |
| 2 · Intégration SUPER PDP | L38 à L41 |
| 3 · Caisse sécurisée, fin | L20, L21, L24, L26 |
| 4 · Journal d'audit des actions importantes | L05, puis chaque lot qui ajoute une action importante ; L51 pour le cabinet |
| 5 · Comptabilité | L35, L37, L49 |
| 6 · Tableau de bord et rapports | L29, L36 |
| 7 · Stock | L78 |
| 8 · Pièces jointes, contacts, coordonnées bancaires | L79 |
| 9 · Données personnelles, puis relance de la campagne | L80, CT3 |
| 10 · API v1 et webhooks | L81 |
| 11 · Intégrations externes | L82 |
| 12 · Abonnements | L83 |
| 13 · Administration de l'éditeur, puis relance de la campagne | L84, CT4 |
| 14 · Achats auprès de particuliers | L42, L43, L44, puis L45, le guichet unique OSS, que TA, D10, place après l'étape 14 |
| 15 · Mise en production | L85, L86, L87, CT5, L88 |

### 4.2 Modules et sections du cahier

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
| § 18 · M14 Liasse fiscale et EDI-TDFC | L66 |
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
| § 30 · Interfaces et intégrations externes | L09 (Sirene), L38 (plateformes agréées), L56, L57, L60, L66, L68, L71, L72, L74, L77, L81, L82 ; liste en 5.9 |
| § 31 · Exigences non fonctionnelles | L05 (ENF-14), L49 (ENF-10, ENF-22), L71 (ENF-23, ENF-24), L85 à L88, CT5 |
| § 32 · Reprise de données et réversibilité | L65 (import du FEC), L70, L71, L72, L74, L80 |
| § 33 · Recette R01 à R37 | L53 à L77, famille `recette` des cas de référence |
| § 34 · Lotissement | remplacé par l'ordre de 3.1 : tout se code, P1 à P3, lot par lot |

### 4.3 Écrans de la maquette

Les 229 écrans d'`ECRANS.md`. Un écran cité par plusieurs lots se construit dans le premier ; chaque lot suivant y ajoute sa part.

| N° | Écran | Lots |
| --- | --- | --- |
| 001 | Tableau de bord · établissement MTR | L29 |
| 002 | Charges de l'établissement · établissement MTR | L34 |
| 003 | La société · établissement MTR | L11 |
| 004 | Caisse · établissement MTR | L24, L43 |
| 005 | Clients · établissement MTR | L13, L79 |
| 006 | Devis · établissement MTR | L25 |
| 007 | Factures · établissement MTR | L21 |
| 008 | Avoirs · établissement MTR | L23 |
| 009 | Paiements · établissement MTR | L22 |
| 010 | Les caisses · établissement MTR | L24 |
| 011 | Clôtures de caisse · établissement MTR | L21, L26 |
| 012 | E-reporting · établissement MTR | L41 |
| 013 | Caisse sécurisée · établissement MTR | L20 |
| 014 | Télécharger les documents · établissement MTR | L28 |
| 015 | Produits · établissement MTR | L17 |
| 016 | Services · établissement MTR | L15 |
| 017 | Fournisseurs · établissement MTR | L14, L79 |
| 018 | Factures d’achat · établissement MTR | L17 |
| 019 | Avoirs fournisseur · établissement MTR | L18 |
| 020 | Inventaire d’ouverture · établissement MTR | L19, L43, L78 |
| 021 | Livre de police · établissement MTR | L42 |
| 022 | Coordonnées · établissement MTR | L11 |
| 023 | Équipe de l'établissement · établissement MTR | L12 |
| 024 | Postes reconnus · établissement MTR | L07 |
| 025 | Factures et devis · établissement MTR | L21 |
| 026 | Prix de vente · établissement MTR | L19 |
| 027 | Relances · établissement MTR | L27 |
| 028 | Tableau de bord · établissement VIN | L29 |
| 029 | La société · établissement VIN | L11 |
| 030 | Caisse · établissement VIN | L24, L43 |
| 031 | Clients · établissement VIN | L13, L79 |
| 032 | Devis · établissement VIN | L25 |
| 033 | Factures · établissement VIN | L21 |
| 034 | Avoirs · établissement VIN | L23 |
| 035 | Paiements · établissement VIN | L22 |
| 036 | Ma caisse · établissement VIN | L24 |
| 037 | Produits · établissement VIN | L17 |
| 038 | Services · établissement VIN | L15 |
| 039 | Livre de police · établissement VIN | L42 |
| 040 | Tableau de bord · établissement LYO | L29 |
| 041 | Charges de l'établissement · établissement LYO | L34 |
| 042 | La société · établissement LYO | L11 |
| 043 | Caisse · établissement LYO | L24, L43 |
| 044 | Clients · établissement LYO | L13, L79 |
| 045 | Devis · établissement LYO | L25 |
| 046 | Factures · établissement LYO | L21 |
| 047 | Avoirs · établissement LYO | L23 |
| 048 | Paiements · établissement LYO | L22 |
| 049 | Les caisses · établissement LYO | L24 |
| 050 | Clôtures de caisse · établissement LYO | L21, L26 |
| 051 | E-reporting · établissement LYO | L41 |
| 052 | Caisse sécurisée · établissement LYO | L20 |
| 053 | Télécharger les documents · établissement LYO | L28 |
| 054 | Produits · établissement LYO | L17 |
| 055 | Services · établissement LYO | L15 |
| 056 | Fournisseurs · établissement LYO | L14, L79 |
| 057 | Factures d’achat · établissement LYO | L17 |
| 058 | Avoirs fournisseur · établissement LYO | L18 |
| 059 | Inventaire d’ouverture · établissement LYO | L19, L43, L78 |
| 060 | Coordonnées · établissement LYO | L11 |
| 061 | Équipe de l'établissement · établissement LYO | L12 |
| 062 | Postes reconnus · établissement LYO | L07 |
| 063 | Factures et devis · établissement LYO | L21 |
| 064 | Prix de vente · établissement LYO | L19 |
| 065 | Relances · établissement LYO | L27 |
| 066 | Créer Devis · établissement MTR | L25, L32 |
| 067 | Créer Facture · établissement MTR | L21, L22, L31, L32, L43 |
| 068 | Nouvel avoir · établissement MTR | L23 |
| 069 | Nouveau paiement · établissement MTR | L22 |
| 070 | Nouveau produit · établissement MTR | non codé (S148), décision écrite en L17 |
| 071 | Nouveau service · établissement MTR | L15 |
| 072 | Nouveau fournisseur · établissement MTR | L14 |
| 073 | Nouvelle facture d’achat · établissement MTR | L17 |
| 074 | Créer Client · établissement MTR | L13 |
| 075 | Bonjour J. Morel | L36 |
| 076 | Stock et occasions · Registre des objets | L44 |
| 077 | Stock et occasions · Livre de police | L42 |
| 078 | Stock et occasions · Dépôt-vente | L44 |
| 079 | Stock et occasions · TVA sur marge | L43, L44 |
| 080 | Charges | L34 |
| 081 | TVA | L35 |
| 082 | Trésorerie | L36 |
| 083 | Impôts et taxes | L77 |
| 084 | Rémunérations | L71 |
| 085 | Associés et dividendes | L77 |
| 086 | Ventes | L36 |
| 087 | Achats et dépenses | L36 |
| 088 | Vue d’ensemble | L52 |
| 089 | À faire | L52 |
| 090 | Messages | L52 |
| 091 | Documents | L52, L67, L73 |
| 092 | Banque | L57 |
| 093 | Comptabilité | L70 |
| 094 | Déclarations | L60 |
| 095 | Paie | L71 |
| 096 | Juridique | L72 |
| 097 | Mission et honoraires | L69 |
| 098 | SAS Atelier Morel | L70 |
| 099 | Liaison et partage | L48, L49 |
| 100 | Identité et paramètres fiscaux | L09, L10 |
| 101 | Comptes et rôles | L12 |
| 102 | Journal d’audit | L05 |
| 103 | Cabinet comptable | L48, L49, L50 |
| 104 | Vérification de la société | L09 |
| 105 | Établissements | L11 |
| 106 | Paramètres fiscaux de la société | L10 |
| 107 | Les caisses | L24 |
| 108 | Télécharger les documents | L28, L37 |
| 109 | Stock et occasions | L44 |
| 110 | Bonjour Claire | L48 |
| 111 | Atelier Morel · Synthèse | L53 |
| 112 | Atelier Morel · Fiche | L53 |
| 113 | Atelier Morel · Pièces | L56 |
| 114 | Atelier Morel · Charges | L49 |
| 115 | Atelier Morel · Banque | L57 |
| 116 | Atelier Morel · Écritures | L55 |
| 117 | Atelier Morel · Comptes | L54 |
| 118 | Atelier Morel · TVA | L60 |
| 119 | Atelier Morel · Contrôles | L63 |
| 120 | Atelier Morel · Conseil et IS | L66, L73 |
| 121 | Atelier Morel · Mission | L69 |
| 122 | Atelier Morel · Échanges | L52 |
| 123 | Hôtel des Tilleuls · Synthèse | L53 |
| 124 | Hôtel des Tilleuls · Fiche | L53 |
| 125 | Hôtel des Tilleuls · Pièces | L56 |
| 126 | Hôtel des Tilleuls · Charges | L49 |
| 127 | Hôtel des Tilleuls · Banque | L57 |
| 128 | Hôtel des Tilleuls · Écritures | L55 |
| 129 | Hôtel des Tilleuls · Comptes | L54 |
| 130 | Hôtel des Tilleuls · TVA | L60 |
| 131 | Hôtel des Tilleuls · Contrôles | L63 |
| 132 | Hôtel des Tilleuls · Conseil et IS | L66, L73 |
| 133 | Hôtel des Tilleuls · Mission | L69 |
| 134 | Hôtel des Tilleuls · Échanges | L52 |
| 135 | Dr A. K. · Synthèse | L53 |
| 136 | Dr A. K. · Fiche | L53 |
| 137 | Dr A. K. · Recettes et dépenses | L76 |
| 138 | Dr A. K. · Déclaration 2035 | L76 |
| 139 | Dr A. K. · Contrôles | L63 |
| 140 | Dr A. K. · Mission | L69 |
| 141 | Dr A. K. · Échanges | L52 |
| 142 | Lebrun Mobile · Synthèse | L53 |
| 143 | Lebrun Mobile · Fiche | L53 |
| 144 | Lebrun Mobile · Pièces | L56 |
| 145 | Lebrun Mobile · Ventes et achats | L49 |
| 146 | Lebrun Mobile · Charges | L49 |
| 147 | Lebrun Mobile · Banque | L57 |
| 148 | Lebrun Mobile · Écritures | L55 |
| 149 | Lebrun Mobile · Comptes | L54 |
| 150 | Lebrun Mobile · TVA | L60 |
| 151 | Lebrun Mobile · Stock et occasions | L49 |
| 152 | Lebrun Mobile · Contrôles | L63 |
| 153 | Lebrun Mobile · Conseil et IS | L66, L73 |
| 154 | Lebrun Mobile · Mission | L69 |
| 155 | Lebrun Mobile · Échanges | L52 |
| 156 | Mobile Express · Synthèse | L53 |
| 157 | Mobile Express · Fiche | L53 |
| 158 | Mobile Express · Pièces | L56 |
| 159 | Mobile Express · Ventes et achats | L49 |
| 160 | Mobile Express · Charges | L49 |
| 161 | Mobile Express · Banque | L57 |
| 162 | Mobile Express · Écritures | L55 |
| 163 | Mobile Express · Comptes | L54 |
| 164 | Mobile Express · TVA | L60 |
| 165 | Mobile Express · Stock et occasions | L49 |
| 166 | Mobile Express · Contrôles | L63 |
| 167 | Mobile Express · Conseil et IS | L66, L73 |
| 168 | Mobile Express · Mission | L69 |
| 169 | Mobile Express · Échanges | L52 |
| 170 | Troc Multimédia · Synthèse | L53 |
| 171 | Troc Multimédia · Fiche | L53 |
| 172 | Troc Multimédia · Pièces | L56 |
| 173 | Troc Multimédia · Ventes et achats | L49 |
| 174 | Troc Multimédia · Charges | L49 |
| 175 | Troc Multimédia · Banque | L57 |
| 176 | Troc Multimédia · Écritures | L55 |
| 177 | Troc Multimédia · Comptes | L54 |
| 178 | Troc Multimédia · TVA | L60 |
| 179 | Troc Multimédia · Stock et occasions | L49 |
| 180 | Troc Multimédia · Contrôles | L63 |
| 181 | Troc Multimédia · Conseil et IS | L66, L73 |
| 182 | Troc Multimédia · Mission | L69 |
| 183 | Troc Multimédia · Échanges | L52 |
| 184 | Maison Ferrand · Synthèse | L53 |
| 185 | Maison Ferrand · Fiche | L53 |
| 186 | Maison Ferrand · Pièces | L56 |
| 187 | Maison Ferrand · Ventes et achats | L49 |
| 188 | Maison Ferrand · Charges | L49 |
| 189 | Maison Ferrand · Banque | L57 |
| 190 | Maison Ferrand · Écritures | L55 |
| 191 | Maison Ferrand · Comptes | L54 |
| 192 | Maison Ferrand · TVA | L60 |
| 193 | Maison Ferrand · Contrôles | L63 |
| 194 | Maison Ferrand · Conseil et IS | L66, L73 |
| 195 | Maison Ferrand · Mission | L69 |
| 196 | Maison Ferrand · Échanges | L52 |
| 197 | Mobile Express · Stock et occasions · Registre des objets | L49 |
| 198 | Mobile Express · Stock et occasions · Livre de police | L49 |
| 199 | Mobile Express · Stock et occasions · Dépôt-vente | L49 |
| 200 | Mobile Express · Stock et occasions · TVA sur marge | L49 |
| 201 | Troc Multimédia · Stock et occasions · Registre des objets | L49 |
| 202 | Troc Multimédia · Stock et occasions · Livre de police | L49 |
| 203 | Troc Multimédia · Stock et occasions · Dépôt-vente | L49 |
| 204 | Troc Multimédia · Stock et occasions · TVA sur marge | L49 |
| 205 | Lebrun Mobile · Stock et occasions · Registre des objets | L49 |
| 206 | Lebrun Mobile · Stock et occasions · Livre de police | L49 |
| 207 | Lebrun Mobile · Stock et occasions · Dépôt-vente | L49 |
| 208 | Lebrun Mobile · Stock et occasions · TVA sur marge | L49 |
| 209 | Cabinet Exemple | L48, L69 |
| 210 | Collaborateurs | L47 |
| 211 | Vérification du cabinet | L46 |
| 212 | Identité du cabinet | L46 |
| 213 | Clients | L48 |
| 214 | Télécharger les documents | L49 |
| 215 | Journal d’audit | L51 |
| 216 | À traiter | L63 |
| 217 | Échéancier | L60 |
| 218 | Messagerie | L52 |
| 219 | Équipe et droits | L47 |
| 220 | Veille et mises à jour | L69 |
| 221 | Journal d’audit | L51 |
| 222 | Atelier Morel · Paie et DSN | L71 |
| 223 | Atelier Morel · Juridique | L72 |
| 224 | Hôtel des Tilleuls · Juridique | L72 |
| 225 | Lebrun Mobile · Juridique | L72 |
| 226 | Mobile Express · Juridique | L72 |
| 227 | Troc Multimédia · Juridique | L72 |
| 228 | Maison Ferrand · Juridique | L72 |
| 229 | Juridique | L72 |

### 4.4 Fichiers de règles

Le protocole et `ecrans.md` valent pour chaque lot (1.3) ; le tableau donne les lots qui citent chaque fichier.

| Fichier de `.claude/rules/` | Lots qui l'appliquent |
| --- | --- |
| `isolation-et-lectures.md` | L03, L06, L09, L10, L14, L24, L25, L28, L29, L34, L35, L36, L38, L46, L49, L70, L84 |
| `comptes-et-equipe.md` | L04, L07, L08, L09, L12, L21, L22, L24, L26, L27, L31, L34, L38, L47, L50, L71, L84 |
| `societe-et-etablissements.md` | L03, L09, L10, L11, L46, L83, L84 |
| `cabinets.md` | L04, L11, L29, L46, L47, L48, L49, L50, L51, L69, L83, L84 |
| `demonstration.md` | L01, L08, L80, L88 |
| `catalogue.md` | L13, L14, L15, L17, L24, L27, L30, L78, L79, L81 |
| `documents-de-vente.md` | L21, L22, L23, L25, L31, L32, L81 |
| `prix-et-tva.md` | L15, L16, L17, L18, L19, L21, L23, L24, L30, L31, L32, L33, L39, L45 |
| `paiements-et-avoirs.md` | L08, L22, L23, L24, L27, L32, L33, L81, L82 |
| `tableau-de-bord.md` | L04, L21, L24, L29, L36 |
| `achats-et-stock.md` | L17, L18, L19, L23, L24, L40, L42, L78, L81 |
| `charges-et-tva.md` | L10, L14, L34, L35, L45 |
| `caisse-et-clotures.md` | L08, L20, L21, L22, L24, L26, L28, L31, L33, L41, L80, L82, L84, L87 |
| `facture-electronique.md` | L38, L39, L40, L41 |
| `ecrans.md` | L06, L08, L13, L78, L86 |
| `emails-audit-fichiers.md` | L05, L08, L27, L28, L31, L51, L52, L79, L80, L81 |
| `outillage.md` | L01, L02, L05, L08, L20, L81, L82, L83, L85, L87, CT5 |

### 4.5 Ce que la couverture a trouvé, et ce que le plan en fait

- **Écrans** : aucun des 229 écrans n'est sans lot. Seul 070 « Nouveau produit » ne se code pas : un produit suivi en stock naît d'un achat, d'un inventaire d'ouverture ou du livre de police (S148) ; l'article fabriqué a son propre écran, qui attend la maquette (TA, partie 7.1) ; L17 le dit.
- **Étapes, modules, fichiers de règles** : aucun sans lot.
- **Écrans nécessaires que la maquette ne montre pas** : 44 lots portent « Attend l'écran de la maquette » : L07, L08, L09, L10, L11, L12, L14, L17, L21, L28, L30, L31, L32, L33, L36, L37, L38, L40, L45, L48, L50, L53, L55, L58, L61, L62, L63, L64, L66, L67, L68, L69, L71, L73, L74, L75, L77, L78, L79, L80, L81, L82, L83, L84. Aucun écran des étapes 7 à 13 n'est encore dans la maquette, ni aucun écran que TA ajoute ou change (TA, partie 7.1) ; les modules 19 à 25 conçoivent ceux des étapes 7 à 13.
- **Règles qui manquent**, mises en « Entrée » du lot qui en a besoin :
  - la lecture de la vue miroir par la société (S40), à écrire dans `isolation-et-lectures.md` : L70 ;
  - les lectures de l'éditeur, dont l'accès aux données d'un établissement, explicite, borné et audité, proposées par le module 25 de la maquette : L84 ;
  - le paiement reçu en ligne, enregistré par PILIQI seul, au nom de l'établissement, sans vendeur (réponse de l'éditeur du 9 décembre 2026, module 23 de la maquette), à écrire dans les règles : L82 ;
  - la trésorerie et « Aujourd'hui », nouveautés sans règle : L36 ;
  - les plans, leurs limites, leurs prix et le prix d'une période partielle, soumis à l'éditeur avec une proposition (`PLAN-BASE-DANS-LE-NAVIGATEUR.md`, partie 5, QE1) : L83.
- **Contradictions**, suivies comme le veut `nouveau-piliqi.md` (la maquette et le cahier priment sur une règle) et marquées :
  - `achats-et-stock.md` laisse un compte du cabinet faire un inventaire de comptage ; S70, que la maquette et le cahier confirment, ferme le panneau d'un établissement à tout compte d'un cabinet : L78 suit S70 ;
  - R32 met la nouvelle adresse « sur les factures », alors que `en-cours/CLIENT-PAS-SUR-PILIQI.md` copie les coordonnées à l'activation sans jamais les partager : L72 porte la marque ; le point se soumet à l'éditeur avec la fin de cette étude.
- **Scénarios de recette joués hors de leur module**, parce que leur calcul attend un lot suivant : R22 et R23 (M02) en L55 ; R26 et R27 (M18) en L56 et L57 ; R21 en L53 et L60 ; R10 en L57 et L59 ; R03 (M14) en L66 avec l'impôt sur les sociétés.
- **Services extérieurs** : `outillage.md` demande que ce plan en tienne la liste ; elle est en 5.9.
- **Étude des types d'activité (TA), acceptée par l'éditeur le 8 décembre 2026, pendant l'écriture de ce plan** : ses décisions n'avaient aucun lot. Ce plan les répartit (tableau de 5.1) :
  - quatre lots nouveaux, un par activité qui ouvre des documents nouveaux : L30 « Restauration », L31 « Hébergement et taxe de séjour », L32 « Chantiers », L33 « Location et dépôts de garantie » ;
  - un lot nouveau pour le guichet unique OSS, que TA, D10, place après l'étape 14 : L45 ;
  - le reste dans le lot qui tient déjà son domaine : types et inscription (L09), régimes et motifs (L10), activités et territoires (L11), propriétaire qui vend (L07, L12, L20, L21, L22, L24, L29), article fabriqué (L17), débours, exonérations et ventes à distance (L16, L21), titres-restaurant (L22), livre des recettes (L28), prorata (L34, L35), facture électronique (L39, L40, L41), livre de police (L42), cabinet et son établissement (L46 à L50, L69), stock (L78), abonnements (L83), démonstration (L88) ;
  - les règles, `cahier/1`, `cahier/2` et la maquette ne portent pas encore TA : chaque lot touché a leur report en « Entrée », et « Attend l'écran de la maquette » pour les écrans de TA, partie 7.1.
- **`cahier/2`** : réécrit le 8 décembre 2026, pendant l'écriture de ce plan, après l'acceptation de TA mais sans la porter encore (il garde `type_activite` « à revoir après l'étude des types d'activité ») ; 3.2 donne ses dix-huit parties et leurs lots, ce qu'il ne décrit pas encore (L08, L44) et ce qui y est tranché depuis le 9 décembre 2026 (L37, L78 à L84), ce que TA y ajoute, et ses quatre écarts : le premier tranché par TA, les trois autres sans décision, chacun en « Entrée » des lots qu'il touche.
- **Code existant** (décision de l'éditeur du 08/12/2026) : chaque fichier du dépôt, hors `maquette-et-cahier/`, `.claude/`, les notes et `CLAUDE.md`, a sa ligne dans `cahier/8-reprise-du-code-existant/`, avec son sort et son lot (C17) ; 4.6 en donne les totaux. Le semis se retire en L01 (sort « retirer », décision de l'éditeur du 08/12/2026, protocole, point 6). Les seuls fichiers retirés hors de l'ancien site de démonstration et du semis sont ceux que `cabinets.md` condamne, en L29 et L50 ; un test qui y renvoie reporte ses assertions sur ce qui les remplace, ou les change en refus, dans le même lot : aucune ne se perd. 4.4 compte aussi, pour chaque règle, les lots où la reprise l'applique.

### 4.6 Code existant

Les 2109 fichiers de la liste de référence de `cahier/8-reprise-du-code-existant/` : 555 à garder, 1301 à adapter, 14 à remplacer, 239 à retirer. Un fichier compte dans son lot principal ; la dernière colonne compte aussi les fichiers qu'un lot reçoit d'un autre (renommés par L01, ou qui perdent un renvoi). Un lot absent du tableau n'a aucun code existant.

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
| L09 | 78 | 61 | 17 | 0 | 0 | 131 |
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
| L47 | 8 | 0 | 6 | 2 | 0 | 9 |
| L48 | 39 | 25 | 9 | 5 | 0 | 59 |
| L49 | 5 | 0 | 5 | 0 | 0 | 14 |
| L50 | 27 | 17 | 5 | 1 | 4 | 73 |
| L51 | 3 | 0 | 3 | 0 | 0 | 5 |
| L53 | 0 | 0 | 0 | 0 | 0 | 2 |
| L70 | 0 | 0 | 0 | 0 | 0 | 2 |
| L80 | 1 | 1 | 0 | 0 | 0 | 1 |
| L84 | 0 | 0 | 0 | 0 | 0 | 4 |
| L86 | 2 | 2 | 0 | 0 | 0 | 10 |
| — | 29 | 29 | 0 | 0 | 0 | 29 |

## 5. Ce qui attend une étude en cours

Chaque lot se code comme le cahier et les règles le disent aujourd'hui, et porte la marque « À revoir après une étude » pour ce qu'une étude en cours peut changer (1.5). Ce plan ne donne le résultat d'aucune étude en cours : il dit seulement quels lots elle touche. Il applique le résultat d'une seule étude, celle des types d'activité, que l'éditeur a acceptée (5.1).

### 5.1 Types d'activité de toutes les entreprises et propriétaire qui vend (Q1) : étude acceptée

- **Réponse de l'éditeur (Q1, 7 décembre 2026)** : toute société, quel que soit son métier, doit pouvoir tout faire dans PILIQI, selon le type d'activité choisi à l'inscription, et PILIQI doit couvrir toutes les entreprises de France ; PILIQI dit « établissement », jamais « magasin ». Ce plan applique déjà ce vocabulaire.
- **Étude** : TA (`ETUDE-TYPES-D-ACTIVITE.md`), proposition de Claude du 7 décembre 2026, acceptée par l'éditeur le 8 décembre 2026, pendant l'écriture de ce plan (« Réponses de l'éditeur ») :
  - deux types, « Entreprise » et « Cabinet d'expertise comptable », et six activités cochées par établissement (TA, partie 3.2) ;
  - le propriétaire qui vend, choix B : il coche « Je vends moi-même ici » dans les établissements où il vend et y vend avec son propre compte (TA, partie 6.4) ;
  - les articles fabriqués ou préparés par l'entreprise, créés au catalogue et vendus comme des biens, sans stock suivi ; les produits suivis en stock naissent toujours d'une facture d'achat, d'un inventaire d'ouverture ou du livre de police ;
  - le reste de l'étude est une décision de Claude, appliquée telle quelle : D1 à D15, la société née avec au moins un établissement (partie 4), le cabinet avec son établissement (partie 5), le code 69.20Y avec 69.20Z (D14).
- **Ce qui manque encore** : les règles, `cahier/1`, `cahier/2` et la maquette ne portent pas encore ces décisions (TA, partie 7). Aucun lot ne garde donc de marque « À revoir » pour TA : chaque lot touché a en « Entrée » leur report dans ses règles et dans `cahier/2`, et « Attend l'écran de la maquette » pour les écrans de TA, partie 7.1.
- **Ce que TA ouvre, lot par lot** :

| Décision de TA | Lots |
| --- | --- |
| Deux types, « Entreprise » et « Cabinet d'expertise comptable » (partie 3.2) | L03, L09, L48 |
| Six activités de l'établissement (partie 3.2) | L03, L11 ; « Revente d'articles » : L17, L49, L78 ; « Objets d'occasion » : L42 ; « Restauration » : L30 ; « Hébergement » : L31 ; « Chantiers » : L32 ; « Location » : L33 |
| Article fabriqué ou préparé (partie 3.2, D15) | L17, L78, L88 |
| Société née avec au moins un établissement (partie 4) | L09, L11, L12, L14, L36, L48, L83 |
| Cabinet avec son établissement et ses honoraires (partie 5) | L21, L34, L46, L47, L69, L83 |
| Propriétaire qui vend, choix B (partie 6.4) | L03, L07, L12, L20, L21, L22, L24, L29, CT1, L82, L88 |
| D1 · Caisse sécurisée dans tout établissement | rien ne change : L20, L21, L26 |
| D2 · Facture électronique : réception pour tous, champ, quatre mentions | L21, L39, L40, L41 |
| D3 · Cinq régimes, société mixte et prorata | L10, L34, L35, L76 |
| D4 · Restauration ; titres-restaurant et chèques-vacances | L30 ; L22 |
| D5 · Hébergement et taxe de séjour | L31, L28 |
| D6 · Chantiers | L32 |
| D7 · Ventes exonérées et leurs motifs | L10, L16, L21, L33, L39, L41, L76 |
| D8 · Débours | L16, L21 |
| D9 · Objets d'occasion | L42 |
| D10 · Vente à distance ; guichet unique OSS | L21 ; L45 |
| D11 · Guyane, Mayotte, collectivités d'outre-mer | L11, L16, L21, L39, L41 |
| D12 · Livre des recettes et registre des achats | L28 |
| D13 · Formes juridiques, personnes publiques, assujetti unique | L09 |
| D14 · NAF 2025 et 69.20Y | L09, L46, L50 |
| D15 · Agriculture | L10, L16, L17, L35 |
| Partie 3.4 · Limites connues | L11 (dites à la création de l'établissement) |
| Partie 7.1 · Écrans à ajouter ou à changer | « Attend l'écran de la maquette » en L09, L10, L11, L12, L17, L21, L28, L30, L31, L32, L33, L36, L69 |
| Partie 7.2 · Règles à réécrire | « Entrée » de chaque lot ci-dessus |
| Partie 7.3 · Tables | 3.2, et « Entrée » de chaque lot ci-dessus |

- **Reste à étudier**, sans lot avant son étude : le tabac, les jeux d'argent, la presse, les timbres et les titres de transport vendus à un prix fixé par un tiers (TA, partie 3.4, « à étudier, avec les textes, dans un lot à part »). Restent aussi deux points que TA laisse aux lots : ce que l'API publique du répertoire rend pour un établissement en diffusion partielle (L09, avec l'implémentation factice) ; le texte exact de la mention de certification du client (L32). Le rôle des collaborateurs du cabinet dans son établissement suit Q2 (5.2).

### 5.2 Équipe et rôles du cabinet (Q2)

- **Réponse de l'éditeur (Q2, 7 décembre 2026)** : le propriétaire du cabinet crée chaque membre et lui donne ses rôles ; chacun travaille selon ses rôles. L47 l'applique (`cabinets.md`, « Le propriétaire du cabinet seul crée »).
- **Étude** : `ETUDE-EQUIPE-CABINET.md`, proposition de Claude, que l'éditeur n'a pas encore acceptée : les rôles du cabinet et du dossier, leurs gestes, et les contrôles de la loi que PILIQI applique de lui-même. Elle ne pose aucune question à l'éditeur.
- **Lots marqués** : L47, L53 à L70 (marque commune de 3.9), L71, L72, CT3.

### 5.3 Points de loi S10 à S26 (`LOIS-S10-S26.md`)

| Décision | Sujet | Lots | Dans ce plan |
| --- | --- | --- | --- |
| S10 | TVA sur la marge des biens d'occasion : taux, base, facture, totaux, globalisation | L43, L44 | marque « À revoir » en L43, L44 |
| S11 | Départ d'un cabinet ou d'une société : réversibilité et conservation | L70, L80 | marque « À revoir » en L70, L80 |
| S12 | Le journal des événements techniques (JET) d'un établissement et le cabinet | L20 | marque « À revoir » en L20 |
| S13 | Taux de TVA par territoire | L16 | marque « À revoir » en L16 ; TA, D11, remplace sa ligne qui laissait la Guyane et Mayotte hors de PILIQI (L11, L16, L21) |
| S14 | Les articles du CIBS dans les mentions et les aides | L16, L21 | marque « À revoir » en L16, L21 |
| S15 | Fin du régime simplifié et exercice décalé | L10, L35, L60 | marque « À revoir » en L10, L35, L60 |
| S16 | Rythme de la CA3 : seuils, passage d'office, arrondi à l'euro | L10, L35, L60 | marque « À revoir » en L10, L35, L60 |
| S17 | Caisse « certifiée » ou attestation de l'éditeur | L20, L26 | marque « À revoir » en L20, L26 |
| S18 | TVA non récupérable sur les charges | L34, L35 | marque « À revoir » en L34, L35 |
| S19 | TVA des prestations de services : exigible à l'encaissement | L21, L35, L41 | marque « À revoir » en L21, L35, L41 |
| S20 | Acomptes reçus avant la facture | L21, L22 | marque « À revoir » en L21, L22 |
| S21 | Rachat sans pièce d'identité | L42 | marque « À revoir » en L42 |
| S22 | Effacer l'identité du vendeur au bout de dix ans | L42, L80 | marque « À revoir » en L42, L80 |
| S23 | Dépôt-vente | L44 | marque « À revoir » en L44 |
| S24 | Partage du prix d'un lot entre ses objets | L42, L43 | marque « À revoir » en L42, L43 |
| S25 | Plafond des espèces d'un lot inscrit en plusieurs fois | L42 | marque « À revoir » en L42 |
| S26 | Garder l'original d'une pièce reçue | L08 | marque « À revoir » en L08 |

### 5.4 Anciennes maquettes à intégrer (`ANCIENNES-MAQUETTES.md`)

Treize maquettes s'intègrent en partie et une telle quelle. Les quinze « déjà couvertes » et les trois « dépassées » ne changent aucun lot. Les trois choix que la note soumettait à l'éditeur sont tranchés dans les règles : les trois formules du barème (`prix-et-tva.md`), la carte de notification du modèle A (`ecrans.md`), « Fermer ma caisse » grisé avec sa bulle.

| N° | Maquette | Écrans | Recommandation | Lots |
| --- | --- | --- | --- | --- |
| 1 | Page TVA révisée | 081, 118, 106 | en partie | L10, L35, L60 |
| 2 | Premiers choix des finances | 073, 106, 080 | en partie | L10, L17, L34 |
| 3 | Trésorerie et menus | 082 | en partie | L36 |
| 4 | Charges et dépenses avancées | 080, 002, 041 | en partie | L34 |
| 8 | Comptabilité de la société | 116, 117, 119, 120, 093 | en partie | L60, L61, L64, L70 |
| 9 | Rémunérations et dividendes | 084, 085, 222 | en partie | L71, L77 |
| 12 | À payer et tableau de bord | 087, 080, 075 | en partie | L34, L36 |
| 15 | Graphiques par période | 001, 040, 075 | en partie | L29, L36 |
| 16 | Noms longs des graphiques | 001, 040, 075 | telle quelle | L06, L29, L36 |
| 17 | Fermer la caisse | 036, 010, 049 | en partie | L24 |
| 18 | Arrondi du prix de vente | 026, 064 | en partie | L19 |
| 22 | Formes de graphiques | 001, 040, 075 | en partie | L29, L36 |
| 29 | Notification qui s'affiche | la cloche, sur tous les écrans | en partie | L08 |
| 32 | Lot T2 des horodatages | 102, 221 | en partie | L05, L51 |

L86 relit les quatorze avant la finition des écrans.

### 5.5 Règles à réécrire (`CONTRADICTIONS.md`, partie 5, S70 à S118)

Quarante-neuf règles. Chacune s'écrit dans son fichier de `.claude/rules/` avant le lot qui la code.

| Décision | Sujet | Lots | Dans ce plan |
| --- | --- | --- | --- |
| S70 | Le cabinet et l'expert-comptable déclaré hors des établissements, selon huit cases | L49, L78 | marque « À revoir » en L49, L78 |
| S71 | Des dossiers pour des clients qui ne sont pas sur PILIQI | L48 | marque « À revoir » en L48 |
| S72 | Ce que choisit le client invité | L48 | marque « À revoir » en L48 |
| S73 | Deux jeux d'autorisations du client | L49, L57 | marque « À revoir » en L49, L57 |
| S74 | Coordonnées saisies par le cabinet et registres | L48 | marque « À revoir » en L48 |
| S75 | Un cabinet pas encore vérifié et ses dossiers non liés | L48 | marque « À revoir » en L48 |
| S76 | L'export comptable de l'étape 5 | L37, L65 | marque « À revoir » en L37 |
| S77 | La page de l'expert-comptable déclaré est en lecture | L49, L50 | marque « À revoir » en L49, L50 |
| S78 | Qui répond aux questions du cabinet | L49 | marque « À revoir » en L49 |
| S79 | La double authentification | L07, L47, L86 | marque « À revoir » en L07, L86 |
| S80 | Accord du propriétaire sur chaque CA3 préparée par le cabinet | L60 | marque « À revoir » en L60 |
| S81 | Finances, TVA et « Mon cabinet » par la portée | L35, L36, L52 | marque « À revoir » en L35, L36, L52 |
| S82 | Le vendeur dépose ses propres notes de frais | L34 | marque « À revoir » en L34 |
| S83 | Le livre de police : qui choisit les vendeurs autorisés | L42 | marque « À revoir » en L42 |
| S84 | Paie et foyer fiscal du dirigeant | L71, L74 | marque « À revoir » en L71, L74 |
| S85 | Le livre de police, source de produits et d'achats | L42 | marque « À revoir » en L42 |
| S86 | Le vendeur qui inscrit un rachat | L42 | marque « À revoir » en L42 |
| S87 | Quelles sociétés tiennent un livre | L42 | marque « À revoir » en L42 ; TA, D9 : le livre suit la case « Objets d'occasion » de l'établissement |
| S88 | Objet d'occasion acheté à un commerçant | L43 | marque « À revoir » en L43 |
| S89 | Un service ne s'archive pas | L15 | marque « À revoir » en L15 |
| S90 | SUPER PDP et les autres plateformes | L38, L56 | marque « À revoir » en L38, L56 |
| S91 | Facture électronique reçue : totaux de la facture | L40 | marque « À revoir » en L40 |
| S92 | Des compteurs dans les listes | L13 | marque « À revoir » en L13 |
| S93 | « Aujourd'hui » met le TTC en premier | L29 | marque « À revoir » en L29 |
| S94 | Corriger une charge validée | L34 | marque « À revoir » en L34 |
| S95 | La page des charges | L34 | marque « À revoir » en L34 |
| S96 | Activité exonérée de TVA, dossier en BNC | L35, L76 | marque « À revoir » en L35, L76 |
| S97 | Le bloc du crédit de TVA sur la page TVA | L35 | marque « À revoir » en L35 |
| S98 | Une seule source pour la TVA d'une période | L35, L60 | marque « À revoir » en L35, L60 |
| S99 | Ligne 22 de la CA3 et crédit de départ | L35, L60 | marque « À revoir » en L35, L60 |
| S100 | Remboursement d'un crédit de TVA | L35, L60 | marque « À revoir » en L35, L60 |
| S101 | Un régime de TVA daté | L10, L35 | marque « À revoir » en L10, L35 |
| S102 | Sur téléphone, des cartes | L06, L86 | marque « À revoir » en L06, L86 |
| S103 | La cloche marque lue la notification ouverte | L08 | marque « À revoir » en L08 |
| S104 | Les bulles d'information | L06, L86 | marque « À revoir » en L06, L86 |
| S105 | La page d'un écran non ouvert et la page introuvable (décision de l'éditeur du 08/12/2026 : « Cette page n'est pas ouverte à votre compte. », jamais « Accès refusé ») | L06, L86 | marque « À revoir » en L06, L86 |
| S106 | La version des règles affichée | L06, L69 | marque « À revoir » en L06 |
| S107 | Clavier, chiffres alignés, états, confirmations | L06, L86 | marque « À revoir » en L06, L86 |
| S108 | La palette Ctrl K | L06, L86 | marque « À revoir » en L06, L86 |
| S109 | L'adresse IP des actions sensibles | L51 | marque « À revoir » en L51 |
| S110 | Qui lit quel journal d'audit | L51 | marque « À revoir » en L51 |
| S111 | De nouvelles entrées d'audit | L51, L79, L81 | marque « À revoir » en L51 |
| S112 | Des exports XLSX | L36, L59 | marque « À revoir » en L36, L59 |
| S113 | Une pièce reçue affichée dans la page | L08, L56 | marque « À revoir » en L08, L56 |
| S114 | De nouvelles sortes de pièces reçues | L08, L52, L56 | marque « À revoir » en L08, L56 |
| S115 | E-mails du cabinet et adresse de collecte | L52, L56 | marque « À revoir » en L52, L56 |
| S116 | Les services extérieurs du cahier | L52, L56, L57, L60, L66, L67, L68, L69, L71, L72, L75, L77, L82 | marque « À revoir » en L52, L56, L57, L60, L71, L72, L77 |
| S117 | Hébergement, chiffrement, sauvegardes | L87, L88 | marque « À revoir » en L87 |
| S118 | Les outils de la maquette | aucun : vise la maquette, pas PILIQI | sans objet pour le code |

### 5.6 Corrections de la maquette et du cahier (`CONTRADICTIONS.md`, partie 4, S120 à S163)

Quarante-quatre corrections. Celles que le protocole impose (semis supprimé, une seule migration de création par table, fournisseurs de la société, TVA calculée ligne par ligne depuis le TTC sans recalcul, montants en centimes) s'appliquent telles quelles. Les autres corrigent la maquette ou le cahier avant le lot qui code l'écran.

| Décision | Sujet | Lots | Dans ce plan |
| --- | --- | --- | --- |
| S120 | Semis et tests sur la machine | principes 1.2 et 1.3 (semis supprimé, aucun test sur le poste) | appliquée telle quelle : le protocole l’impose |
| S121 | Pas de migration de reprise | principe 1.3 (une seule migration de création par table) | appliquée telle quelle : le protocole l’impose |
| S122 | La liste fermée des unicités | L03 | le lot suit la correction, que la maquette ou le cahier reçoit avant le lot |
| S123 | Les fournisseurs sont de la société | L14, L79 | appliquée telle quelle : le protocole l’impose |
| S124 | Fournisseurs dans la maquette | L14 | marque « À revoir » en L14 |
| S125 | Quelle source prime | principe 1.1 (ce qui prime) | le lot suit la correction, que la maquette ou le cahier reçoit avant le lot |
| S126 | Un SIREN déjà inscrit ne se révèle pas à la création d'un dossier | L48 | marque « À revoir » en L48 |
| S127 | Une société non reliée ne voit pas le cabinet qui tient son dossier | L48, L52 | marque « À revoir » en L52 |
| S128 | L'écran « Cabinet comptable » du client ne montre que l'équipe du dossier | L48 | le lot suit la correction, que la maquette ou le cahier reçoit avant le lot |
| S129 | Qui décide du lien avec le cabinet, côté client | L48 | marque « À revoir » en L48 |
| S130 | Le livre de police vu par le cabinet | L42, L49 | marque « À revoir » en L42, L49 |
| S131 | La case des charges du cabinet et RG-M18-07 | L49 | marque « À revoir » en L49 |
| S132 | Où se rangent les invitations dans le menu du cabinet | L48 | marque « À revoir » en L48 |
| S133 | Les droits viennent des cases, pas du rôle | L04, L10, L12, L28 | marque « À revoir » en L12, L28 |
| S134 | L'observateur manque au cahier et aux rôles de la société | L12 | marque « À revoir » en L12 |
| S135 | Le type d'activité sur la page « La société » de l'établissement | L11 | marque « À revoir » en L11 |
| S136 | Le message à la création d'un compte | L12 | marque « À revoir » en L12 |
| S137 | Le journal d'audit reste au propriétaire | L05 | le lot suit la correction, que la maquette ou le cahier reçoit avant le lot |
| S138 | Une seule page Comptes | L12 | marque « À revoir » en L12 |
| S139 | Écrans de PILIQI que la maquette ne montre pas | L07, L08, L09, L12, L50, L84 | marque « À revoir » en L50 |
| S140 | Le calcul de la TVA des ventes | L16 | appliquée telle quelle : le protocole l’impose |
| S141 | Un ticket Z chaque jour, dimanche compris | L21 | marque « À revoir » en L21 |
| S142 | Le contenu d'une clôture | L21 | marque « À revoir » en L21 |
| S143 | Le journal des événements de la caisse | L20 | marque « À revoir » en L20 |
| S144 | E-reporting : état réel et calcul | L39, L41 | marque « À revoir » en L39, L41 |
| S145 | « Émettre et encaisser » | L22 | marque « À revoir » en L22 |
| S146 | Nature de l'opération et mentions du PDF | L21 | marque « À revoir » en L21 |
| S147 | Fonctions de vente absentes de la maquette | L21, L24, L25, L26 | marque « À revoir » en L21, L24, L25, L26 |
| S148 | Produits : naissance, fiche, archivage, barème | L17, L19 | 070 non codé et les trois formules de la règle codées ; marque « À revoir » pour les écrans 026 et 064 |
| S149 | Les montants d'un achat sont ceux de la facture du fournisseur | L17 | marque « À revoir » en L17 |
| S150 | Avoir fournisseur sur un lot, modification d'un achat validé | L18 | marque « À revoir » en L18 |
| S151 | Prix des rachats en centimes entiers | L42 | appliquée telle quelle : le protocole l’impose |
| S152 | Un même IMEI | L42 | marque « À revoir » en L42 |
| S153 | Le tableau de bord de l'établissement garde tout | L29 | marque « À revoir » en L29 |
| S154 | Les charges : niveau, types, suppression | L34 | marque « À revoir » en L34 |
| S155 | La phrase sur la TVA pour un responsable | L29 | marque « À revoir » en L29 |
| S156 | Des calculs de la maquette recalculent la TVA d'un total | L16, L21 | appliquée telle quelle : le protocole l’impose |
| S157 | Le style vient de la maquette, polices comprises | L06 | le lot suit la correction, que la maquette ou le cahier reçoit avant le lot |
| S158 | Pas de puce dans le menu | L06 | le lot suit la correction, que la maquette ou le cahier reçoit avant le lot |
| S159 | Après l'enregistrement, la liste | L13 | le lot suit la correction, que la maquette ou le cahier reçoit avant le lot |
| S160 | L'application Piliqi est le site sur téléphone | L06 | le lot suit la correction, que la maquette ou le cahier reçoit avant le lot |
| S161 | Durée de conservation affichée | L80 | marque « À revoir » en L80 |
| S162 | Exports CSV : trace et désamorçage | L28 | marque « À revoir » en L28 |
| S163 | La messagerie : qui voit les fils d'un dossier | L52 | marque « À revoir » en L52 |

### 5.7 Le client qui n'est pas sur PILIQI (`en-cours/CLIENT-PAS-SUR-PILIQI.md`)

- **Décisions de l'éditeur (7 décembre 2026)** : le cabinet travaille pour un client qui n'est pas sur PILIQI, par son SIREN ; le comptable choisit tout, type d'activité compris ; le client n'a qu'à ouvrir son compte, avec son adresse et son mot de passe ; l'export CSV d'un journal ne demande pas d'autorisation à part et s'écrit au journal d'audit du client.
- **En cours** : leur report dans la maquette, le cahier des charges et les règles ; `cahier/2` les tient déjà (`dossiers_cabinet`, `invitations_cabinet`).
- **Lots marqués** : L48, L53, L72, CT3.

### 5.8 Nouveautés sans règle (`CONTRADICTIONS.md`, partie 8)

Chaque nouveauté est rangée sous le fichier de règles où elle s'écrira. Le lot qui applique ce fichier (4.4) écrit d'abord sa règle, puis la code. La trésorerie et « Aujourd'hui » sont en « Entrée » de L36.

### 5.9 Services extérieurs soumis à l'éditeur

`outillage.md` demande que chaque service extérieur du cahier se soumette à l'éditeur, un par un, avant le début du code, et que ce plan en tienne la liste. Un service non accepté reste hors de PILIQI, simulé seulement dans la maquette. Chaque lot code l'interface et sa fausse implémentation ; l'adaptateur réel attend le choix.

| Service | Source | Lots |
| --- | --- | --- |
| Signature électronique eIDAS | `outillage.md` ; S116 ; `cahier/1` § 30 | L67, L68, L69, L72, L75 |
| Agrégateur bancaire, EBICS ou DSP2 | `outillage.md` ; S116 ; `cahier/1` § 30 | L57 |
| Lecture des pièces (OCR) | `outillage.md` ; S116 | L56 |
| Réception des e-mails et adresse de collecte d'un dossier | `outillage.md` ; S115 ; S116 | L52, L56 |
| Plateformes agréées autres que SUPER PDP | `outillage.md` ; S90 ; S116 | L56 |
| Authentification unique (SSO) | `outillage.md` ; S79 | aucun : pas de SSO tant que l'éditeur ne le demande pas |
| API publique REST, webhooks, OAuth 2.0 | `outillage.md` ; `PLAN-BASE-DANS-LE-NAVIGATEUR.md`, partie 5, QE3 et QE9 | L81 (« Entrée ») |
| Partenaire EDI (TVA, liasse, paiements) | `cahier/1` § 30 ; S116 | L60, L66, L77 |
| Guichet unique, greffe | `cahier/1` § 30 | L68, L72 |
| Supports d'annonces légales | `cahier/1` § 30 | L72 |
| net-entreprises.fr (DSN, DPAE), coffre-fort du salarié, import des logiciels de paie | `cahier/1` § 30 | L71 |
| Portail de la douane | `cahier/1` § 30 | L77 |
| Transmission de la déclaration de revenus du dirigeant | `cahier/1` § 30 ; EF-M22-07 | L74 |
| Paiement en ligne, outils comptables, outils du client | `cahier/1` § 30 ; feuille de route, étape 11 ; `PLAN-BASE-DANS-LE-NAVIGATEUR.md`, partie 5, QE4 et QE5 | L82 |
| Paiement des abonnements, plateforme agréée des factures de l'éditeur | feuille de route, étape 12 ; `PLAN-BASE-DANS-LE-NAVIGATEUR.md`, partie 5, QE6 et QE13 | L83 |
| Hébergeur, coffre des clés, second site des sauvegardes, domaine de la démonstration | S117 ; `demonstration.md` | L87, L88 |
| Machine dédiée au volume complet | feuille de route, étape 15 | CT5 |
| Guichet unique OSS des ventes à distance | TA, D10 | L45 (« Entrée ») |

Déjà choisis par les règles, derrière une interface et une fausse implémentation (`societe-et-etablissements.md`, « Chaque fournisseur externe ») : le répertoire Sirene (INSEE), le registre national des entreprises (INPI), l'envoi recommandé, l'annuaire de l'Ordre des experts-comptables, SUPER PDP et l'antivirus.
