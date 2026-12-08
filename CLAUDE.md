# Protocole de rigueur (prioritaire sur toutes les autres règles)

1. Jamais de raccourci : pas de `// ...`, de « reste inchangé », de TODO, de fonction vide ni de code incomplet. Chaque fichier écrit est complet.
2. À chaque modification, vérifier l'isolation des sociétés et des établissements.
   - Modèles : tout modèle de données d'un établissement utilise `BelongsToEtablissement`, tout modèle de données propre à une société `BelongsToSociete`.
   - Requêtes : toute requête qui contourne `EtablissementScope` ou `SocieteScope` (`withoutGlobalScopes`, `DB::table`, requête brute, job, commande planifiée, route hors panneau) filtre explicitement par établissement ou par société.
   - Règles `unique`/`exists` : limitées à l'établissement ou à la société, sauf les unicités voulues dans tout le logiciel (SIREN, SIRET réservé, identifiant de connexion, adresse e-mail de connexion d'un propriétaire). Aucun écran ni aucun message ne les révèle à un tiers, hors les quatre exceptions suivantes :
     - Le refus d'inscrire un SIREN déjà pris, qui ne dit rien d'autre.
     - À l'invitation d'un cabinet d'expertise comptable, le fait que le SIREN invité est déjà inscrit, appris par ce cabinet et par la personne qui reçoit le lien de sa demande de rattachement, sans rien d'autre de la société tant que son propriétaire n'a pas accepté.
     - À cette même invitation, quand ce SIREN est celui d'une société inscrite comme cabinet d'expertise comptable, à la place, le refus de l'inviter (« Ce SIREN ne peut pas être invité par votre cabinet. »), qui apprend au cabinet qui invite que ce SIREN est celui d'un cabinet inscrit, et rien d'autre (le code d'activité 69.20Y ou 69.20Z de toute entreprise est public au répertoire Sirene).
     - À la déclaration de l'expert-comptable d'une société, le seul fait que le SIREN déclaré est celui d'un cabinet vérifié, que la recherche des cabinets montre déjà, jamais celui d'un cabinet inscrit qui ne l'est pas.
   - Aucune règle d'unicité ne porte, hors de la société qui le déclare, sur le SIREN qu'une société déclare pour son expert-comptable.
   - Clés : en base, toute référence d'une table d'un établissement vers une autre table d'un établissement est une clé composée (etablissement_id, …) vers une unicité (etablissement_id, id) ; vers une fiche de sa société (un fournisseur), une clé composée (societe_id, …) vers une unicité (societe_id, id).
   - Fiches : une action qui reçoit une fiche déjà chargée la relit avant toute écriture, un client ou un produit dans l'établissement actif, un fournisseur dans la société active.
3. Tests : Claude ne lance aucun test sur sa machine. Chaque lot écrit les tests ciblés de tous les cas possibles de son travail : cas permis et refusés, limites de part et d'autre, isolation de chaque donnée et de chaque saisie (sociétés, établissements, comptes, clients d'un cabinet), concurrence (groupe `concurrence`) et chaque geste de chaque écran en navigateur (`tests/Browser`). La CI de GitHub les passe tous, complets et obligatoires, à chaque envoi. Avant le commit, seuls Pint (`vendor/bin/pint --dirty --format agent`) et Larastan (`vendor/bin/phpstan analyse --no-progress --memory-limit=3G`) se lancent. Un lot n'est fait que quand sa CI est verte. Chaque lot relit la CI de la tête poussée (toutes ses courses) à son début et avant son commit ; rouge à cause du code de PILIQI, il corrige la cause de chaque échec d'après le rapport de la CI (jamais un test affaibli, sauté ni supprimé), dans un commit à part, « Réparation de la CI rouge de <commit> », envoyé avec le lot. Avant la mise en production, l'échec de la tâche « Audit des dépendances » ne se répare pas et ne bloque rien : le compte rendu le signale en une ligne. Psalm au niveau 1, la couverture et les tests de mutation passent une seule fois, à l'étape 15.
4. Si un test échoue dans la CI, corriger soi-même la cause et renvoyer jusqu'à ce que la CI soit verte. Ne jamais supprimer, affaiblir ou réécrire un test pour le faire passer. Si l'échec révèle une règle métier à trancher (calcul, arrondi, obligation légale), la soumettre à l'utilisateur au lieu de choisir.
5. Avant chaque commit, lancer `vendor/bin/pint --dirty --format agent`.
6. Semis : supprimé (décision de l'éditeur du 08/12/2026). Le premier lot du code retire tout le semis (`database/seeders/`, `SemisComplet`, ses tests du groupe `semis`, la tâche « Semis complet » de la CI) ; aucun lot n'en recrée. Les fabriques des modèles (`database/factories/`) restent, pour les tests. La vérification de l'isolation de toute la base (`php artisan app:verifier-isolation`), par Laravel et par SQL, reste : chaque lot qui crée ou change une table la tient à jour ; elle tourne chaque nuit, en production comme en développement, et prévient l'éditeur au moindre problème.
7. Types : jamais de `@var`, `@phpstan-var` ni `@psalm-var` ailleurs que devant la déclaration d'une propriété ou d'une constante, jamais de `@phpstan-ignore` ni de `ignoreErrors` : `php tests/Qualite/qualite.php seuils` les refuse et la CI échoue (« type donné en ligne par un commentaire »). Un type se donne par le PHPDoc de la méthode, de la propriété ou de la constante (`@param`, `@return`, formes de tableau, `@phpstan-type` sur la classe), ou se vérifie dans le code (`instanceof`, `is_string`, une exception) ; une variable locale initialisée à `[]` n'a pas besoin de commentaire, PHPStan déduit son type de ce qu'on y met. Avant l'envoi, Larastan se lance (point 3) ; `php tests/Qualite/qualite.php seuils` est laissé à la CI.
8. Écrans et gestes : pas de maquette, hors la maquette du nouveau PILIQI, dont les écrans sont acceptés (`ecrans.md`). Claude propose une image de chaque écran, conçu de la façon la plus performante pour ses besoins ; l'éditeur décide si elle est bonne ; l'écran ne se code qu'une fois son image acceptée, et comme elle. Un geste qui ne change que l'affichage de données déjà présentes dans la page (choisir un mois, déplier, replier, ouvrir « Voir les chiffres ») n'appelle jamais le serveur, et un test en navigateur compte les requêtes réseau pendant ce geste (zéro attendu) ; tout geste qui appelle le serveur change des données retenues, et le compte rendu du lot le dit. Chaque geste de chaque écran a son test en navigateur. Quand un geste demande une action sur le poste de l'éditeur (`git pull`, une commande), Claude demande la sortie de `git log -1 --format=%h` avant de conclure que cela marche.
9. Modèles des agents (paramètres `model` et `effort` de chaque agent) : planification et architecture de chaque nouveau travail, de A à Z : Opus 5.5, xhigh ; développement : Sonnet 5.5, high ; revue indépendante : Opus 5.5, xhigh ; corrections simples : Sonnet 5.5, high ; corrections critiques (argent, TVA, caisse sécurisée, isolation) : Opus 5.5, xhigh ; relecteur TVA et caisse, relecteur sécurité de l'isolation et second contrôle après la correction d'une faille : Opus 5.5, xhigh ; tout le reste : Sonnet 5.5, high. Le plan couvre tout, de la façon la plus performante, assez précis pour que Sonnet le code sans erreur, et strict sur l'isolation de chaque donnée et de chaque saisie. Fiscalité, finances et TVA : le code suit les lois en vigueur, cherchées sur Internet (Légifrance, BOFiP, impots.gouv.fr), et applique d'elles-mêmes, à leur date, les lois à venir déjà publiées. Démonstrations (montrer PILIQI qui tourne) : seulement à la demande de l'éditeur. Ultracode et l'outil Workflow : désactivés.

<laravel-boost-guidelines>
=== foundation rules ===

# Laravel Boost Guidelines

## Foundational Context

This application is a Laravel application running on PHP 8.5. Always use the APIs that match the installed major version of each package — do not assume a version.

Before relying on a package's API, confirm its installed version:
- PHP packages: run `composer show --direct` to list direct dependencies with versions, or `composer show <vendor/package>` for a single package.

## Skills Activation

This project has domain-specific skills available in `**/skills/**`. You MUST activate the relevant skill whenever you work in that domain—don't wait until you're stuck.

## Conventions

- You must follow all existing code conventions used in this application. When creating or editing a file, check sibling files for the correct structure, approach, and naming.
- Use descriptive names for variables and methods. For example, `isRegisteredForDiscounts`, not `discount()`.
- Check for existing components to reuse before writing a new one.

## Verification Scripts

- Do not create verification scripts or tinker when tests cover that functionality and prove they work. Unit and feature tests are more important.

## Application Structure & Architecture

- Stick to existing directory structure; don't create new base folders without approval.
- Do not change the application's dependencies without approval.

## Documentation Files

- You must only create documentation files if explicitly requested by the user.

=== boost rules ===

# Laravel Boost

## Project Rules

- This project contains committed, area-grouped rules in `.ai/rules` when that directory exists, including path-scoped framework guidelines under `.ai/rules/boost`. Before you enter plan mode or create/edit any file, you MUST first: open @.ai/rules/index.md (it maps file globs to rule files), read every rule file whose globs cover the path(s) in scope, and run `grep -rin 'keyword' .ai/rules` to catch what a path match alone misses. Do not write code until you have read and are following every matching rule. If `.ai/rules` does not exist, continue without it.

## Artisan

- Run Artisan commands directly via the command line (e.g., `php artisan route:list`). Use `php artisan list` to discover available commands and `php artisan [command] --help` to check parameters.
- Inspect routes with `php artisan route:list`. Filter with: `--method=GET`, `--name=users`, `--path=api`, `--except-vendor`, `--only-vendor`.
- Read configuration values using dot notation: `php artisan config:show app.name`, `php artisan config:show database.default`. Or read config files directly from the `config/` directory.

## Tinker

- Execute PHP in app context for debugging and testing code. Do not create models without user approval, prefer tests with factories instead. Prefer existing Artisan commands over custom tinker code.
- Always use single quotes to prevent shell expansion: `php artisan tinker --execute 'Your::code();'`
  - Double quotes for PHP strings inside: `php artisan tinker --execute 'User::where("active", true)->count();'`

=== php rules ===

# PHP

- Always use curly braces for control structures, even for single-line bodies.
- Use PHP 8 constructor property promotion: `public function __construct(public GitHub $github) { }`. Do not leave empty zero-parameter `__construct()` methods unless the constructor is private.
- Use explicit return type declarations and type hints for all method parameters: `function isAccessible(User $user, ?string $path = null): bool`
- Use TitleCase for Enum keys: `FavoritePerson`, `BestLake`, `Monthly`.
- Prefer PHPDoc blocks over inline comments. Only add inline comments for exceptionally complex logic.
- Use array shape type definitions in PHPDoc blocks.

=== deployments rules ===

# Deployment

- Laravel can be deployed using [Laravel Cloud](https://cloud.laravel.com/), which is the fastest way to deploy and scale production Laravel applications.
- Activate the `deploying-to-cloud` skill whenever deploying to Laravel Cloud, configuring Cloud environments or resources, using the Cloud CLI, or troubleshooting Cloud deployments.

=== tests rules ===

# Test Enforcement

- Add or update tests for behavior and logic changes when a test provides meaningful regression coverage.
- Pure copy, styling, and layout-only changes do not require new or updated tests.
- When test coverage applies, run the affected tests and ensure they pass.
- Test the changed behavior and its important failure modes, but do not add tests beyond them.
- Read the `testing-best-practices` skill before writing tests.

=== laravel/core rules ===

# Do Things the Laravel Way

- Use `php artisan make:` commands to create new files (i.e. migrations, controllers, models, etc.). You can list available Artisan commands using `php artisan list` and check their parameters with `php artisan [command] --help`.
- If you're creating a generic PHP class, use `php artisan make:class`.
- Pass `--no-interaction` to all Artisan commands to ensure they work without user input. You should also pass the correct `--options` to ensure correct behavior.

### Model Creation

- When creating new models, create useful factories and seeders for them too. Ask the user if they need any other things, using `php artisan make:model --help` to check the available options.

## APIs & Eloquent Resources

- For APIs, default to using Eloquent API Resources and API versioning unless existing API routes do not, then you should follow existing application convention.

## URL Generation

- When generating links to other pages, prefer named routes and the `route()` function.

## Testing

- When creating models for tests, use the factories for the models. Check if the factory has custom states that can be used before manually setting up the model.
- Faker: Use methods such as `$this->faker->word()` or `fake()->randomDigit()`. Follow existing conventions whether to use `$this->faker` or `fake()`.
- When creating tests, make use of `php artisan make:test [options] {name}` to create a feature test, and pass `--unit` to create a unit test. Most tests should be feature tests.

=== pint/core rules ===

# Laravel Pint Code Formatter

- If you have modified any PHP files, you must run `vendor/bin/pint --dirty --format agent` before finalizing changes to ensure your code matches the project's expected style.
- Do not run `vendor/bin/pint --test --format agent`, simply run `vendor/bin/pint --format agent` to fix any formatting issues.

=== phpunit/core rules ===

# PHPUnit

- This project uses PHPUnit. Create tests with `php artisan make:test --phpunit {name}`.
- Do not include the test suite directory in `{name}`. Use `SomeFeatureTest`, not `Feature/SomeFeatureTest`.
- Read the `testing-best-practices` skill for guidance on coverage, naming, structure, dependency isolation, and review.

## Running Tests

- Run the narrowest set of tests that covers the change. Pass a file path or `--filter=testName` to `php artisan test --compact`.
- Rerun a test after each change to it.
- Run `vendor/bin/phpunit` to call the test runner directly. It accepts the same file path and `--filter=testName` arguments.

</laravel-boost-guidelines>

<projet-piliqiediteur>
# Règles du projet
## Où sont les règles
Les décisions de l'éditeur sont dans `.claude/rules/`, un fichier par thème (tableau ci-dessous), chargé de lui-même quand Claude lit, écrit ou modifie un fichier de son domaine.
- Avant tout travail sur un thème (plan d'un lot, code, test, relecture, question de droit), lire aussi son fichier en entier, même si aucun fichier du domaine n'est encore ouvert, et le relire après un compactage. Son texte prime sur les rappels de ce fichier-ci.
- Une règle s'y écrit courte et claire : la décision seule, sans la discussion qui l'a amenée (ni citation, ni heure, ni explication inutile), sans jamais perdre une règle. Une nouvelle décision de l'éditeur s'écrit dans le fichier de son thème, et dans les rappels ci-dessous si elle vaut partout.
- Un fichier de règles reste sous 40 000 caractères, sinon il se partage en deux, le tableau et ses chemins (`paths`) mis à jour.

| Thème | Fichier de `.claude/rules/` |
|---|---|
| Isolation : seules lectures permises hors de l'établissement ou de la société | `isolation-et-lectures.md` |
| Comptes et équipe : rôles, autorisations, connexion, mots de passe, transmission de la propriété | `comptes-et-equipe.md` |
| Société et établissements : SIREN et SIRET, régime de TVA, vérification par courrier, type d'activité, suspension, fermeture, cession | `societe-et-etablissements.md` |
| Cabinets d'expertise comptable et expert-comptable déclaré | `cabinets.md` |
| Démonstration publique : la maquette | `demonstration.md` |
| Clients, produits, fournisseurs | `catalogue.md` |
| Documents de vente : mentions, PDF, devis, date de la livraison ou de la prestation | `documents-de-vente.md` |
| Prix et TVA des ventes et des achats | `prix-et-tva.md` |
| Territoires (DOM, Guyane, Mayotte, Saint-Martin et sa TGCA, Saint-Barthélemy, Saint-Pierre-et-Miquelon) et ventes hors de France | `territoires-et-ventes-hors-de-france.md` |
| Paiements et avoirs, demandes répétées | `paiements-et-avoirs.md` |
| Vendeurs, « À faire », graphiques du tableau de bord | `tableau-de-bord.md` |
| Achats et stock | `achats-et-stock.md` |
| Charges, prorata, report et crédit de TVA, CA3 | `charges-et-tva.md` |
| TVA d'une période, exigibilité et répartition des encaissements, régimes de TVA, rythme de la CA3, fin du régime simplifié | `tva-exigible-et-regimes.md` |
| Caisse sécurisée et clôtures, conservation et effacements | `caisse-et-clotures.md` |
| Facture électronique et e-reporting (SUPER PDP) | `facture-electronique.md` |
| Écrans | `ecrans.md` |
| E-mails, journal d'audit, téléchargement des documents par période, fichiers reçus | `emails-audit-fichiers.md` |
| Outillage : paquets, versions, base PostgreSQL, heures et fuseaux, tests | `outillage.md` |
## Développement : toujours repartir de zéro
- Le logiciel est encore en développement et aucune donnée réelle n'existe : on ne garde aucune trace d'un état antérieur, mais on code tout comme pour la production.
- Chaque table est définie par UNE seule migration de création qui contient directement son schéma final. Pour changer une table, on modifie sa migration de création (jamais de migration `add_x_to_y`, de renommage de colonne ni de reprise de données), puis on recrée la base avec `php artisan migrate:fresh`.
- Il n'y a qu'une version du logiciel ; avant la mise en production, elle ne tourne que sur le poste de l'éditeur. Sa démonstration est la maquette, une page à part qui ne touche à aucune base sur un serveur : sa base vit dans le navigateur de chaque visiteur (`demonstration.md`).
- Aucun code, cast, règle de validation, commentaire ou test qui n'existe que pour gérer des données enregistrées avant un changement.
- À chaque modification ou ajout, si le code touché peut être réduit ou rendu plus lisible, on le réécrit proprement, même si cela supprime ou change ce qui existait déjà. On ne crée jamais une fonction, une classe, une table, une colonne ou quoi que ce soit d'autre uniquement pour éviter de supprimer ou de modifier l'existant : si réécrire donne un code plus simple, on réécrit. Les fonctions, colonnes, tests et commentaires devenus inutiles sont supprimés.
- Seulement une fois le logiciel en production, on écrira le code de façon à ne rien casser ni entrer en conflit avec ce qui existe déjà.
## Produit
- Logiciel indépendant (SaaS) vendu à des entreprises — sociétés ou entrepreneurs individuels, un SIREN chacune, appelées « sociétés » dans le logiciel — pour leurs établissements (un SIRET chacun), chacune du type choisi à son inscription, « Entreprise » ou « Cabinet d'expertise comptable », chacun de ses établissements avec les activités qu'il coche : son créateur en est l'éditeur, il n'a ni société ni établissement. Un cabinet d'expertise comptable y est une société de type « Cabinet d'expertise comptable », qui a, comme toute société, au moins un établissement, où il facture ses honoraires, et qui suit ses clients sans jamais ouvrir leurs établissements (voir « Cabinets d'expertise comptable »).
- Chaque société est strictement isolée des autres, et dans une société chaque établissement est strictement isolé (`BelongsToEtablissement` + `EtablissementScope` ; pour les données propres à une société, `BelongsToSociete` + `SocieteScope`). Les seules lectures hors de l'établissement ou de la société courants (explicites, filtrées, limitées aux champs nécessaires et testées) sont celles de `isolation-et-lectures.md`, à relire avant toute requête qui contourne un scope.
- Aucun écran ni aucun message du panneau d'un établissement ne laisse deviner qu'il existe d'autres établissements de la société ni d'autres sociétés : ni nom, ni nombre, ni identifiant, ni refus qui révélerait qu'une donnée appartient à un autre établissement ou à une autre société ; une ligne ne s'y désigne jamais par son `id`, seulement par son uuid (`isolation-et-lectures.md`).
## Décisions de l'éditeur
Règles métier tranchées par l'éditeur : elles s'appliquent à tout le code.
- Règles légales et réglementaires : chaque point reçoit une décision de Claude, que PILIQI applique sans attendre.
  - La décision s'écrit dans l'onglet « À faire vérifier par un professionnel » du document de pilotage.
  - Aucun code, écran, mention ni règle n'attend l'avis d'un expert-comptable ou d'un professionnel.
  - Une réponse d'un professionnel écrite dans cet onglet, même après la mise en production, prime et se reporte dans le code.
### Rappels qui valent partout (le texte du thème prime)
- Vocabulaire (décision du 07/12/2026) : PILIQI parle d'établissements, jamais de magasins, partout (écrans, textes, PDF, e-mails, tables, colonnes, classes, tests, titres) ; un établissement est un SIRET de la société, quel que soit son métier, et toute société fait tout dans ses établissements, selon les activités que chacun coche (`societe-et-etablissements.md`).
- Le propriétaire ne vend que dans les établissements où il a coché « Je vends moi-même ici » ; la base refuse toute vente et tout encaissement du propriétaire dans un établissement où la case n'était pas cochée au moment de la vente, d'un compte d'un cabinet dans un établissement d'un client et d'un expert-comptable de la société ; aucun compte d'un cabinet ni de l'expert-comptable déclaré n'ouvre un établissement d'un client (`comptes-et-equipe.md`, `cabinets.md`).
- Une facture émise ne change plus jamais et se corrige par un avoir ; rien n'est jamais remboursé : un retour donne un crédit ; une société et un établissement ne se suppriment jamais ; une fiche ne se supprime pas, elle s'archive (`documents-de-vente.md`, `paiements-et-avoirs.md`, `societe-et-etablissements.md`, `catalogue.md`).
- Toute vente (ticket, facture, avoir ou devis) se calcule une seule fois, à son enregistrement, depuis les prix TTC, ligne par ligne : la TVA d'une ligne est son TTC × taux ÷ (1 + taux) (sa marge × taux ÷ (1 + taux) pour une ligne sur la marge, totalisée à part, hors de l'ajustement), arrondie une fois au centime le plus proche (un demi-centime exact au centime supérieur), son HT est son TTC moins cette TVA (sa marge moins cette TVA pour une ligne sur la marge), et la TVA de chaque taux est celle du TTC de ses lignes au régime général, l'écart se corrigeant d'un centime par ligne au plus ; la TGCA de Saint-Martin se calcule exactement de même (`prix-et-tva.md`, `territoires-et-ventes-hors-de-france.md`).
- Les montants se calculent en centimes entiers, et aucun total ne s'obtient par une somme que la base de données ferait sur une colonne décimale ; ensuite plus rien ne s'arrondit ni ne se recalcule : une clôture, un relevé, un tableau de bord ou une déclaration additionne les montants enregistrés, sans jamais recalculer la TVA d'un total, hors le relevé de la marge globale d'une période, et la CA3 et l'état de la TGCA, arrondis à l'euro, la taxe de chaque ligne prise au plus haut de la taxe enregistrée et de la base × le taux, chacun fait une seule fois (`charges-et-tva.md`, `territoires-et-ventes-hors-de-france.md`) ; la TVA exigible d'un encaissement se calcule une fois, à son enregistrement, par la répartition des encaissements, et se garde (`tva-exigible-et-regimes.md`) ; un achat garde les montants qu'écrit la facture du fournisseur, seule TVA déductible (`prix-et-tva.md`).
- Une ligne « Sur place » d'un établissement « Restauration » est une prestation de services ; une livraison de biens a sa TVA exigible à sa livraison, une prestation de services à ses encaissements, sauf option pour les débits (`prix-et-tva.md`, `tva-exigible-et-regimes.md`).
- Un produit suivi en stock naît seulement de la validation d'une facture d'achat ou d'un inventaire d'ouverture, ou d'un objet d'occasion inscrit au livre de police, dans un établissement qui a coché « Revente d'articles » ; un article fabriqué ou préparé par l'entreprise n'a jamais de stock ; le grand livre du stock est en ajout seul, chaque mouvement désigne le document de son établissement qui le justifie, et la base refuse tout autre mouvement et toute autre écriture du stock, tout ajustement sans document compris (`achats-et-stock.md`).
- Aucune opération commerciale réelle avant la validation de la société, ni dans une société membre d'un assujetti unique, ni, dans un établissement d'un territoire de la TVA (métropole, Corse comprise, Guadeloupe, Martinique, La Réunion), tant que le régime de TVA de la société n'est pas choisi ; une société sans aucun établissement dans un territoire de la TVA n'en choisit pas ; aucune TVA ne s'affiche en franchise en base, au remboursement forfaitaire agricole, en activité exonérée de TVA ni hors des territoires de la TVA (pas même zéro), ni avant le choix du régime (`societe-et-etablissements.md`, `tva-exigible-et-regimes.md`, `territoires-et-ventes-hors-de-france.md`).
- Le calendrier d'un établissement est celui de son territoire, et minuit est son minuit ; un ticket Z est produit chaque jour du calendrier à partir de la première vente de l'établissement, même à zéro, tant que l'établissement n'est pas fermé, s'écrit en une seule fois, numéroté, et ne se modifie ni ne se supprime ; documents, registres et journaux se conservent 10 ans, sans aucune purge, hors les effacements listés (`caisse-et-clotures.md`).
- Chaque émission, vente à la caisse, émission de devis, paiement, contre-passation, avoir, envoi, fermeture de caisse, clôture du jour, validation d'achat, dépôt de garantie reçu, rendu ou gardé (reçu d'indemnité compris), visa et remboursement d'un bordereau de détaxe, prorata prévisionnel et CA3 notée porte un jeton unique, lié au contenu de la demande (`paiements-et-avoirs.md`).
- Une erreur métier s'affiche partout en alerte claire, en français, qui dit pourquoi le geste est refusé, jamais en erreur technique ; les quantités s'affichent et se saisissent entières ; chaque écran se lit aussi bien en mode clair qu'en mode sombre (`ecrans.md`).
- Les instants s'enregistrent, se comparent et se calculent en UTC, un jour est une date « AAAA-MM-JJ » de son calendrier, et seule la classe Calendrier connaît un fuseau ; aucun test ne dépend du hasard ni de la date ou de l'heure réelles ; PHP 8.5 et PostgreSQL 18 partout, aucun autre moteur ni aucune autre version ; le poste de l'éditeur est sous Windows (XAMPP) : aucun code ni aucune commande n'y exige un programme Unix (`outillage.md`).
## Feuille de route
Le développeur (Claude) mène le projet en autonomie jusqu'à un logiciel prêt pour la production. Chaque étape suit le protocole de rigueur, puis : relecture adversariale, commit, push, CI verte. Cocher une étape seulement quand elle est terminée.
- Les étapes dans leur ordre, avec ce qui est fait, sont dans `.claude/feuille-de-route.md` : à lire au début de chaque lot ; c'est là qu'une étape se coche.
- Le nouveau PILIQI (décisions de l'éditeur du 07/12/2026) : il se conçoit d'abord dans la maquette, puis se code d'après elle, pour toujours : même après la mise en production, toute nouveauté passe d'abord par la maquette.
  - La maquette conçoit tout PILIQI, de A à Z, avec les étapes 1 à 14 de la feuille de route. Tout ce qu'elle montre suit les lois en vigueur, avec des données fictives aux formats réels ; SUPER PDP et les autres services extérieurs y sont simulés. Elle se comporte comme PILIQI en production, avec sa base dans le navigateur (décision du 08/12/2026, `demonstration.md`) : les tables de `cahier/2`, l'isolation par la session, les règles de la base appliquées par un seul moteur, les autorisations de chaque compte et les mêmes messages. Ce qu'elle ne peut pas prouver (le refus de PostgreSQL lui-même, la sécurité du serveur, la concurrence entre de vrais postes, la vraie signature de la caisse, étape 15) s'écrit dans le cahier, le plan et le tableau de correspondance.
  - Ses calculs écrivent un fichier de cas de référence (ventes, TVA ligne par ligne, totaux, clôtures, écritures comptables), que les tests de PILIQI rejouent au centime près.
  - Elle est aussi la démonstration publique de PILIQI (`demonstration.md`).
  - La maquette et le cahier des charges se travaillent dans le dossier `maquette-et-cahier/` de la branche `claude/sauvegarde-maquette-cahier`. Les fichiers du cahier dans le dépôt font foi ; le document publié sur claude.ai ne se met à jour qu'à la demande de l'éditeur.
  - Chaque changement de la maquette se reconstruit, passe les tests de la maquette (`maquette/run-all.sh`, qui se lancent sur la machine, à la différence de ceux de PILIQI) et se republie au même lien.
  - Dans le même envoi, Claude écrit ce que le changement implique : les règles (`.claude/rules/`), les tables et leur isolation (« Base de données »), la procédure de construction (« Réalisation ») et le plan de construction, dans l'ordre des lots.
  - La base de données du cahier (dossier `cahier/2-base-de-donnees/`, décision du 08/12/2026) tient toutes les tables de PILIQI, un fichier de description par table, comme une migration de Laravel : ses colonnes, ses clés, ses contraintes, ses déclencheurs et son isolation, son nom et sa migration dans le code existant, et ce qui change. Toutes les tables du code existant y restent, modifiées ou complétées quand la maquette le demande ; aucune ne s'abandonne, hors celles de l'ancien site de démonstration, que la maquette remplace. Un index les liste ; chaque changement de la maquette les met à jour.
  - Le tableau de correspondance (`cahier/6-correspondance-base-maquette.md`, décision du 08/12/2026) relie chaque règle que la base garantit (clé, unicité, contrainte, déclencheur, refus) à la réaction de la maquette (le geste refusé et son message, ou le calcul), au test de la maquette qui la vérifie et au test de PILIQI qui vérifiera le refus de la vraie base. Une règle de la base sans réaction dans la maquette, ou un refus de la maquette sans règle dans la base, est une correction à faire. Chaque changement de la maquette ou de la base le met à jour.
  - Le cahier des tests (dossier `cahier/7-tests-de-piliqi/`, décision du 08/12/2026) décrit en entier, avant tout code, chaque test de PILIQI, pour qu'aucun ne s'oublie : son fichier et son nom, son lot, ses données de départ, le geste tenté, le résultat attendu (refus et message, ou montants du fichier des cas de référence), et ses variantes d'isolation (autre société, autre établissement, autre compte, client d'un cabinet). Un registre y relie chaque règle de l'éditeur au module qui décrit son test ; les tests généraux (schéma réel de PostgreSQL, vérification de nuit, concurrence, cas de référence) y sont décrits d'avance ; chaque module de la maquette y écrit son fichier quand il est conçu (règles de la base et clés, gestes, écrans, calculs). Le nom d'un test de PILIQI dans `cahier/6` est sa clé dans `cahier/7`. Chaque changement de la maquette, de la base ou des règles le met à jour ; chaque lot du plan commence par écrire ses tests tels qu'il les décrit.
  - Le plan de construction (`cahier/5-plan-de-construction.md`, décision du 08/12/2026) part du code existant de PILIQI, là où il s'est arrêté, jamais d'un projet vide : ce qui est fait et suit la maquette se garde, avec ses tests ; ce qui diffère s'adapte à la maquette (écrans refaits comme elle, « établissement » partout, organisation société → établissements → membres, règles nouvelles) ; ce qui manque s'ajoute.
  - Le dossier `maquette-et-cahier/` reprend tout le vrai PILIQI (son `CLAUDE.md`, ses règles, sa feuille de route, son code : migrations, modèles, écrans, commandes, tests) adapté à la maquette, et dit pour chaque partie du code existant, dans l'ordre des lots, ce qui se garde, ce qui s'adapte et comment, et ce qui s'ajoute : quand le code commence, tout y est pour finir le logiciel. Le sort de chaque fichier du code existant (garder, adapter, remplacer, retirer) et son lot sont dans `cahier/8-reprise-du-code-existant/`. Chaque test existant se reprend avec toutes ses assertions (`cahier/7-tests-de-piliqi/tests-existants/`) ; un test d'une règle qui a changé s'adapte à la règle nouvelle, jamais en s'affaiblissant.
  - Aucun code de PILIQI ne s'écrit avant que la maquette soit finie et que l'éditeur dise « commence à créer le code ». Le code suit alors le plan noté, lot par lot, sans rien redemander à l'éditeur : toute question se tranche avant, dans la maquette.
  - La maquette et le cahier priment sur une règle de `.claude/rules/` qu'ils contredisent, et cette règle se réécrit avec le changement. Le protocole de rigueur prime sur eux : semis supprimé, une seule migration de création par table, fournisseurs de la société, montants en centimes.
  - Une contradiction entre la maquette et le cahier, ou un point qu'aucun des deux ne tranche, se soumet à l'éditeur.
- Les notes de pilotage (reprise, décisions datées de l'éditeur, cahiers des lots, installation de la machine) sont sur la branche `claude/pilotage-reprise`, dossier `notes/`, hors du code : une session lit d'abord `notes/REPRISE-2026-11-23.md`, puis seulement le dossier ou le cahier du lot en cours (`git show origin/claude/pilotage-reprise:notes/<chemin>`), jamais tout le dossier.
- Rien ne reste seulement sur la machine : à la fin de chaque tour, après chaque cahier, chaque étape d'un lot et chaque décision de l'éditeur, et au moins toutes les heures pendant qu'un lot tourne, `notes/installation/sauvegarder.sh` pousse tout le dossier des notes, sans liste, et le travail en cours de chaque copie de travail `lot/<nom>`, non commité compris, sur `claude/sauvegarde-<nom>` (« [skip ci] »), supprimée quand le lot est fusionné.
- La note de reprise dit, pour chaque lot en cours, sa branche de sauvegarde et son étape, avec les lots en attente et les questions à l'éditeur ; chaque reprise compare la note aux branches de GitHub et dit aussitôt ce qui manque.
</projet-piliqiediteur>
