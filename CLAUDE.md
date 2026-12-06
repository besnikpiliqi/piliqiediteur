# Protocole de rigueur (prioritaire sur toutes les autres règles)

1. Jamais de raccourci : pas de `// ...`, de « reste inchangé », de TODO, de fonction vide ni de code incomplet. Chaque fichier écrit est complet.
2. À chaque modification, vérifier l'isolation des sociétés et des magasins : tout modèle de données d'un magasin utilise `BelongsToMagasin`, tout modèle de données propre à une société `BelongsToSociete` ; toute requête qui contourne `MagasinScope` ou `SocieteScope` (`withoutGlobalScopes`, `DB::table`, requête brute, job, commande planifiée, route hors panneau) filtre explicitement par magasin ou par société ; toute règle `unique`/`exists` est limitée au magasin ou à la société, sauf les unicités voulues dans tout le logiciel (SIREN, SIRET réservé, identifiant de connexion, adresse e-mail de connexion d'un propriétaire, référence d'une demande de démonstration, adresse de la copie dans le registre du site de démonstration, jamais affichée), qu'aucun écran ni aucun message ne révèle à un tiers, hors le refus d'inscrire un SIREN déjà pris, qui ne dit rien d'autre, et, à l'invitation d'un cabinet d'expertise comptable, le fait que le SIREN invité est déjà inscrit, appris par ce cabinet et par la personne qui reçoit le lien de sa demande de rattachement, sans rien d'autre de la société tant que son propriétaire n'a pas accepté, ou, quand ce SIREN est celui d'une société inscrite comme cabinet d'expertise comptable, le refus de l'inviter (« Ce SIREN ne peut pas être invité par votre cabinet. »), qui apprend au cabinet qui invite que ce SIREN est celui d'un cabinet inscrit, et rien d'autre (le code d'activité 69.20Z de toute entreprise est public au répertoire Sirene) ; et, à la déclaration de l'expert-comptable d'une société, le seul fait que le SIREN déclaré est celui d'un cabinet vérifié, que la recherche des cabinets montre déjà, jamais celui d'un cabinet inscrit qui ne l'est pas. Aucune règle d'unicité ne porte, hors de la société qui le déclare, sur le SIREN qu'une société déclare pour son expert-comptable. En base, toute référence d'une table d'un magasin vers une autre table d'un magasin est une clé composée (magasin_id, …) vers une unicité (magasin_id, id) ; une action qui reçoit une fiche déjà chargée (client, fournisseur, produit) la relit dans le magasin actif avant toute écriture.
3. Pendant le travail, lancer les tests ciblés (`php artisan test --compact <fichier>`). Larastan (réglages de `phpstan.neon`), `php tests/Qualite/qualite.php seuils` et Psalm ne se lancent ni pendant le travail ni avant le commit : seule la CI les passe, après chaque envoi, et ce qu'ils y trouvent se répare au début du lot suivant, comme une CI rouge de tests (décision de l'éditeur du 14/11/2026, vers 18 h 45 UTC). Avant son commit, un lot ne lance pas la suite complète ; il lance, chaque fois sur l'arbre exact du commit et avec son code de sortie contrôlé à 0 juste après (`echo $?`), car le résumé affiché peut indiquer « passed » alors qu'un avertissement PHPUnit fait échouer la suite : 1) les tests liés à son travail, soit les fichiers de tests des classes, écrans, actions, vues et migrations qu'il a touchés et ceux qui les utilisent, cherchés par `git grep` des noms des classes et des méthodes changées ; 2) les tests en navigateur des écrans et des actions qu'il a créés ou changés (les fichiers de `tests/Browser` qui les nomment, trouvés par `git grep`), plus toujours `tests/Browser/InventaireDesActionsTest.php` et, pour un lot qui touche un écran, `tests/Browser/Balayage/ContrasteDesDeuxModesTest.php`, jamais tout `tests/Browser` ; 3) toujours le groupe de concurrence (`DB_PASSWORD="$PILIQI_PG_MOT_DE_PASSE" php artisan test --parallel --group=concurrence`) ; une migration changée impose `php artisan migrate:fresh` avant. La CI passe la suite complète après l'envoi, et le lot suivant répare d'abord une CI rouge (décisions de l'éditeur du 11/11/2026 et du 14/11/2026, vers 19 h 05 UTC). Exception : un lot qui touche les calculs d'argent (montants, TVA, arrondis, paiements, avoirs, imputation du crédit), la caisse sécurisée (registre, signature, chaînage, clôtures, journal des événements) ou l'isolation des sociétés, des magasins et des clients d'un cabinet (scopes, gardes de la base, droits, accès d'un cabinet) lance encore, une seule fois juste avant son commit, toute la suite sur PostgreSQL (base de test décrite dans le README, dont `phpunit.xml` porte les réglages) : `DB_PASSWORD="$PILIQI_PG_MOT_DE_PASSE" php artisan test --parallel`, code de sortie 0. La correction d'une relecture se vérifie par ses tests ciblés, plus les tests en navigateur des écrans qu'elle touche et le groupe de concurrence si elle touche un verrou. La CI d'un envoi finissant souvent après le début du lot suivant, chaque lot relit la CI de la tête poussée (toutes ses courses) à son début et de nouveau juste avant son commit ; rouge, il prend la liste de tous ses échecs (tâches, tests, erreurs de Larastan ou de Psalm), reproduit chacun, corrige sa cause (jamais un test affaibli, sauté ni supprimé), le vérifie par ces tests au code 0, et en fait un commit à part, « Réparation de la CI rouge de <commit> », avant le commit du lot, les deux partant ensemble à l'envoi (décision de l'éditeur du 14/11/2026) ; avant la mise en production, l'échec de la tâche « Audit des dépendances » (faille connue d'un paquet) ne se répare pas et ne bloque pas le lot, qui le signale en une ligne de son compte rendu (décision de l'éditeur du 06/12/2026, voir `outillage.md`). Psalm au niveau 1 (types), la couverture et les tests de mutation ne se lancent pas pendant les lots : ils passent une seule fois sur tout le code à l'étape 15.
4. Si un test échoue, corriger soi-même la cause et relancer jusqu'à ce que tout soit vert. Ne jamais supprimer, affaiblir ou réécrire un test pour le faire passer. Si l'échec révèle une règle métier à trancher (calcul, arrondi, obligation légale), la soumettre à l'utilisateur au lieu de choisir.
5. Avant chaque commit, lancer `vendor/bin/pint --dirty --format agent`.
6. Données semées complètes (décision de l'éditeur du 15/11/2026, prioritaire et permanente) : `php artisan migrate:fresh --seed` remplit, par les vraies actions et les fournisseurs factices, toutes les tables de la base (hors tables techniques du cadre : migrations, jobs, job_batches, failed_jobs, cache, cache_locks, sessions, password_reset_tokens), avec beaucoup de données, sur au moins treize mois, et tous les cas du logiciel : chaque état de chaque document et de chaque fiche, chaque type d'activité, chaque territoire, chaque rôle et chaque compte avec ses propres données (ses ventes, sa caisse, ses relevés, ses notifications, son « À faire », ses préférences), afin que chaque écran, vu par chaque compte, montre des données réelles. Le semis ne laisse aucun cas à l'inconnu (précision de l'éditeur du 15/11/2026, vers 15 h 20 à Paris) : avec des données vraisemblables (noms, adresses, montants et dates réalistes, jamais « test » ni « lorem »), chaque règle qui a un effet visible (alerte, ligne de l'« À faire » ou de « À surveiller », notification, refus montré, seuil, marque, pastille, phrase grise, mention imprimée, état d'un document) a au moins une donnée qui la déclenche et une qui ne la déclenche pas, de part et d'autre de sa limite quand elle en a une ; chaque société qui a vendu a un régime de TVA choisi ; chaque lot écrit dans son compte rendu les données qu'il a ajoutées au semis et le compte qui les voit, et l'éditeur n'a jamais à demander qu'un cas soit semé. Chaque lot qui crée ou change une table, une colonne, un état, un écran ou un cas met le semis à jour dans le même commit, et le test du semis le prouve ; un lot qui ne le fait pas n'est pas terminé. Le semis se termine par la vérification de l'isolation de toute la base (sociétés, magasins, comptes, cabinet, comptables), par Laravel et par SQL (`php artisan app:verifier-isolation`), qui doit trouver zéro problème ; le même contrôle passe sur chaque base modèle du site de démonstration après sa reconstruction, et une base modèle qui a un problème n'est pas mise en service ; ce contrôle tourne aussi chaque nuit, en production comme en développement, et prévient l'éditeur au moindre problème. Le même semis, réparti selon les trois types d'activité, remplit chaque nuit les trois bases modèles du site de démonstration (voir « Copie de démonstration ») : chaque nouveauté semée paraît d'elle-même dans les démonstrations.
7. Types : jamais de `@var`, `@phpstan-var` ni `@psalm-var` ailleurs que devant la déclaration d'une propriété ou d'une constante, jamais de `@phpstan-ignore` ni de `ignoreErrors` : `php tests/Qualite/qualite.php seuils` les refuse et la CI échoue (« type donné en ligne par un commentaire »). Un type se donne par le PHPDoc de la méthode, de la propriété ou de la constante (`@param`, `@return`, formes de tableau, `@phpstan-type` sur la classe), ou se vérifie dans le code (`instanceof`, `is_string`, une exception) ; une variable locale initialisée à `[]` n'a pas besoin de commentaire, PHPStan déduit son type de ce qu'on y met. Après une modification, `vendor/bin/phpstan analyse --no-progress --memory-limit=3G` et `php tests/Qualite/qualite.php seuils` se lancent à la main avant l'envoi (quelques secondes) : ils ne font pas partie des tests d'un lot (point 3), mais une CI rouge pour une règle de types coûte plus qu'eux.
8. Écrans et gestes (constat de l'éditeur du 23/11/2026 : un clic sur un mois de la carte « Écart des prix d'achat » appelait le serveur et recalculait tout le tableau de bord, alors que la maquette qu'il avait validée n'en appelait aucun) : un écran fait ce que fait sa maquette validée, geste par geste, et le lot le prouve avant son envoi. Un geste qui ne change que l'affichage de données déjà présentes dans la page (choisir un mois, déplier, replier, ouvrir « Voir les chiffres ») n'appelle jamais le serveur, et un test en navigateur compte les requêtes réseau pendant ce geste (zéro attendu) ; tout geste qui appelle le serveur change des données retenues, et le compte rendu du lot le dit. Un lot qui livre un écran ne dit « fait » qu'après avoir cliqué lui-même chaque geste dans un navigateur (Playwright) ; quand un geste demande une action sur le poste de l'éditeur (`git pull`, une commande), il demande la sortie de la commande de contrôle (`git log -1 --format=%h`) avant de conclure que cela marche.
9. Modèles des agents (décisions de l'éditeur du 28/11/2026, permanentes : il n'a pas à les redire) : chaque tâche ou lot prend le modèle le plus simple qui la fait correctement, et l'effort le plus bas qui suffit. Haiku pour les gestes mécaniques (lancer des commandes et des suites de tests et en rapporter le résultat, relever, compter, recopier, mettre à jour des textes et le document de l'éditeur, une mise à jour de paquet sans changement de code, les maquettes rapides) ; Sonnet pour le travail courant (écrans, code qui ne touche ni l'argent ni l'isolation, mises à jour de versions et leurs corrections, analyses et relevés) ; Opus seulement là où une erreur coûterait cher : les plans et cahiers des lots, le code, les relectures et les corrections de la TVA, de l'argent, de la caisse sécurisée et de l'isolation, et les points de droit. Avant un lot qui crée un grand écran, une maquette rapide (Haiku, un seul agent, sans relecture) montre à l'éditeur l'aspect de l'écran ; le code ne l'attend pas, et l'écran suit la variante que Claude conseille tant que l'éditeur n'en choisit pas une autre.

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
Les décisions de l'éditeur sont écrites mot pour mot dans `.claude/rules/`, un fichier par thème (tableau ci-dessous). Chaque fichier se charge de lui-même dès que Claude lit, écrit ou modifie un fichier de son domaine ; avant tout travail sur un thème (plan d'un lot, code, test, relecture, question de droit), lire aussi son fichier en entier, même si aucun fichier du domaine n'est encore ouvert, et le relire après un compactage. Le texte de ces fichiers prime sur les rappels de ce fichier-ci. Il ne se reformule, ne se raccourcit ni ne se résume jamais : une nouvelle décision de l'éditeur s'écrit dans le fichier de son thème, et dans les rappels ci-dessous si elle vaut partout ; un fichier de règles reste sous 40 000 caractères, sinon il se partage en deux, le tableau et ses chemins (`paths`) mis à jour.

| Thème | Fichier de `.claude/rules/` |
|---|---|
| Isolation : seules lectures permises hors du magasin ou de la société, échanges entre le site réel et le site de démonstration | `isolation-et-lectures.md` |
| Comptes et équipe : rôles, autorisations, connexion, mots de passe, transmission de la propriété | `comptes-et-equipe.md` |
| Société et magasins : SIREN et SIRET, régime de TVA, vérification par courrier, type d'activité, suspension, fermeture, cession | `societe-et-magasins.md` |
| Cabinets d'expertise comptable et expert-comptable déclaré | `cabinets.md` |
| Copie de démonstration | `demonstration.md` |
| Clients, produits, fournisseurs | `catalogue.md` |
| Documents de vente : mentions, PDF, devis, date de la livraison ou de la prestation | `documents-de-vente.md` |
| Prix et TVA des ventes et des achats, ventes hors de France | `prix-et-tva.md` |
| Paiements et avoirs, demandes répétées | `paiements-et-avoirs.md` |
| Vendeurs, « À faire », graphiques du tableau de bord | `tableau-de-bord.md` |
| Achats et stock | `achats-et-stock.md` |
| Charges, TVA à payer, crédit de TVA | `charges-et-tva.md` |
| Caisse sécurisée et clôtures, conservation et effacements | `caisse-et-clotures.md` |
| Facture électronique et e-reporting (SUPER PDP) | `facture-electronique.md` |
| Écrans | `ecrans.md` |
| E-mails, journal d'audit, téléchargement des documents par période, fichiers reçus | `emails-audit-fichiers.md` |
| Outillage : paquets, versions, base PostgreSQL, heures et fuseaux, tests | `outillage.md` |
## Développement : toujours repartir de zéro
- Le logiciel est encore en développement et aucune donnée réelle n'existe : on ne garde aucune trace d'un état antérieur, mais on code tout comme pour la production.
- Chaque table est définie par UNE seule migration de création qui contient directement son schéma final. Pour changer une table, on modifie sa migration de création (jamais de migration `add_x_to_y`, de renommage de colonne ni de reprise de données), puis on recrée la base avec `php artisan migrate:fresh`.
- Il n'y a qu'une version du logiciel, pour le site réel et pour le site de démonstration, déployée ensemble sur les deux, le site réel d'abord. Avant la mise en production, il n'y a que le poste de l'éditeur : chaque mise à jour qui recrée la base réelle efface aussi les copies de démonstration et leur registre, liens compris (`demonstration:tout-effacer`, refusée en production), et on recrée sa démonstration ; une mise à jour qui ne recrée pas la base réelle refait chaque copie depuis le nouveau modèle de son type (`demonstration:refaire-les-copies`), avec la même référence, le même lien et la même date de fin, et un message qui le dit ; après la mise en production, `demonstration:migrer-les-copies` passe les migrations nouvelles sur chaque copie, et refait celle qu'elles ne passent pas. Toute copie supprimée ou refaite laisse d'abord l'archive signée de sa caisse (voir « Copie de démonstration »).
- Aucun code, cast, règle de validation, commentaire ou test qui n'existe que pour gérer des données enregistrées avant un changement.
- À chaque modification ou ajout, si le code touché peut être réduit ou rendu plus lisible, on le réécrit proprement, même si cela supprime ou change ce qui existait déjà. On ne crée jamais une fonction, une classe, une table, une colonne ou quoi que ce soit d'autre uniquement pour éviter de supprimer ou de modifier l'existant : si réécrire donne un code plus simple, on réécrit. Les fonctions, colonnes, tests et commentaires devenus inutiles sont supprimés.
- Seulement une fois le logiciel en production, on écrira le code de façon à ne rien casser ni entrer en conflit avec ce qui existe déjà.
## Produit
- Logiciel indépendant (SaaS) vendu à des entreprises — sociétés ou entrepreneurs individuels, un SIREN chacune, appelées « sociétés » dans le logiciel — pour leurs magasins (établissements, un SIRET chacun), chacune avec le type d'activité choisi à son inscription : son créateur en est l'éditeur, il n'a ni société ni magasin. Un cabinet d'expertise comptable y est une société de type « Cabinet d'expertise comptable », sans magasin, qui suit ses clients (voir « Cabinets d'expertise comptable »).
- Chaque société est strictement isolée des autres, et dans une société chaque magasin est strictement isolé (`BelongsToMagasin` + `MagasinScope` ; pour les données propres à une société, `BelongsToSociete` + `SocieteScope`) ; les seules lectures hors du magasin ou de la société courants (explicites, filtrées, limitées aux champs nécessaires et testées) et les seuls échanges entre le site réel et le site de démonstration sont ceux de `isolation-et-lectures.md`, à relire avant toute requête qui contourne un scope.
- Aucun écran ni aucun message du panneau d'un magasin ne laisse deviner qu'il existe d'autres magasins de la société ni d'autres sociétés : ni nom, ni nombre, ni identifiant, ni refus qui révélerait qu'une donnée appartient à un autre magasin ou à une autre société. Seule exception, sur le site de démonstration seulement : le bandeau « Vous êtes : » d'une copie range les comptes de la société de la copie par magasin, puisqu'une seule personne s'entraîne derrière tous ses comptes ; il ne nomme jamais une autre société.
## Décisions de l'éditeur
Règles métier tranchées par l'éditeur : elles s'appliquent à tout le code.
- Règles légales et réglementaires : chaque point reçoit une décision de Claude, écrite dans l'onglet « À faire vérifier par un professionnel » du document de pilotage, que PILIQI applique sans attendre ; aucun code, écran, mention ni règle n'attend l'avis d'un expert-comptable ou d'un professionnel ; une réponse d'un professionnel écrite dans cet onglet, même après la mise en production, prime et se reporte dans le code (décision de l'éditeur du 12/11/2026, D76).
### Rappels qui valent partout (le texte du thème prime)
- Le propriétaire ne vend dans aucun magasin (ni ticket, ni facture, ni encaissement, ni bon d'avoir, ni caisse) ; la base refuse toute vente et tout encaissement au nom du propriétaire, d'un compte d'un cabinet ou d'un expert-comptable de la société (`comptes-et-equipe.md`, `cabinets.md`).
- Une facture émise ne change plus jamais et se corrige par un avoir ; rien n'est jamais remboursé : un retour donne un crédit ; une société et un magasin ne se suppriment jamais ; une fiche ne se supprime pas, elle s'archive (`documents-de-vente.md`, `paiements-et-avoirs.md`, `societe-et-magasins.md`, `catalogue.md`).
- Toute vente (ticket, facture, avoir ou devis) se calcule une seule fois, à son enregistrement, depuis les prix TTC, ligne par ligne : la TVA d'une ligne est son TTC × taux ÷ (1 + taux), arrondie une fois au centime le plus proche (un demi-centime exact au centime supérieur), son HT est son TTC moins cette TVA, et la TVA de chaque taux est celle du TTC de ses lignes, l'écart se corrigeant d'un centime par ligne au plus (`prix-et-tva.md`).
- Les montants se calculent en centimes entiers, et aucun total ne s'obtient par une somme que la base de données ferait sur une colonne décimale ; ensuite plus rien ne s'arrondit ni ne se recalcule : une clôture, un relevé, un tableau de bord ou une déclaration additionne les montants enregistrés, sans jamais recalculer la TVA d'un total ; un achat garde les montants qu'écrit la facture du fournisseur, seule TVA déductible (`prix-et-tva.md`).
- Un produit naît seulement de la validation d'une facture d'achat ou d'un inventaire d'ouverture ; le grand livre du stock est en ajout seul, chaque mouvement désigne le document de son magasin qui le justifie, et la base refuse tout autre mouvement et toute autre écriture du stock, tout ajustement sans document compris (`achats-et-stock.md`).
- Aucune opération commerciale réelle avant la validation de la société, ni tant que son régime de TVA n'est pas choisi, ni dans une société membre d'un assujetti unique ; aucune TVA ne s'affiche en franchise en base (pas même zéro) ni avant le choix du régime (`societe-et-magasins.md`, `charges-et-tva.md`).
- Le calendrier d'un magasin est celui de son territoire, et minuit est son minuit ; un ticket Z est produit chaque jour du calendrier à partir de la première vente du magasin, même à zéro, tant que le magasin n'est pas fermé, s'écrit en une seule fois, numéroté, et ne se modifie ni ne se supprime ; documents, registres et journaux se conservent 10 ans, sans aucune purge, hors les effacements listés (`caisse-et-clotures.md`).
- Chaque émission, vente à la caisse, émission de devis, paiement, contre-passation, avoir, envoi, fermeture de caisse, clôture du jour et validation d'achat porte un jeton unique, lié au contenu de la demande (`paiements-et-avoirs.md`).
- Une erreur métier s'affiche partout en alerte claire, en français, qui dit pourquoi le geste est refusé, jamais en erreur technique ; les quantités s'affichent et se saisissent entières ; chaque écran se lit aussi bien en mode clair qu'en mode sombre (`ecrans.md`).
- Les instants s'enregistrent, se comparent et se calculent en UTC, un jour est une date « AAAA-MM-JJ » de son calendrier, et seule la classe Calendrier connaît un fuseau ; aucun test ne dépend du hasard ni de la date ou de l'heure réelles ; PHP 8.5 et PostgreSQL 18 partout, aucun autre moteur ni aucune autre version ; le poste de l'éditeur est sous Windows (XAMPP) : aucun code ni aucune commande n'y exige un programme Unix (`outillage.md`).
## Feuille de route
Le développeur (Claude) mène le projet en autonomie jusqu'à un logiciel prêt pour la production. Chaque étape suit le protocole de rigueur, puis : relecture adversariale, commit, push, CI verte. Cocher une étape seulement quand elle est terminée.
Les étapes dans leur ordre, avec ce qui est fait, sont dans `.claude/feuille-de-route.md` : à lire au début de chaque lot ; c'est là qu'une étape se coche.
Les notes de pilotage (reprise, décisions datées de l'éditeur, cahiers des lots, installation de la machine) sont sur la branche `claude/pilotage-reprise`, dossier `notes/`, hors du code : une session lit d'abord `notes/REPRISE-2026-11-23.md`, puis seulement le dossier ou le cahier du lot en cours (`git show origin/claude/pilotage-reprise:notes/<chemin>`), jamais tout le dossier. Rien ne reste seulement sur la machine (décision de l'éditeur du 05/12/2026) : à la fin de chaque tour, après chaque cahier, chaque étape d'un lot et chaque décision de l'éditeur, et au moins toutes les heures pendant qu'un lot tourne, `notes/installation/sauvegarder.sh` pousse tout le dossier des notes, sans liste, et le travail en cours de chaque copie de travail `lot/<nom>`, non commité compris, sur `claude/sauvegarde-<nom>` (« [skip ci] »), supprimée quand le lot est fusionné ; la note de reprise dit, pour chaque lot en cours, sa branche de sauvegarde et son étape, avec les lots en attente et les questions à l'éditeur, et chaque reprise compare la note aux branches de GitHub et dit aussitôt ce qui manque.
</projet-piliqiediteur>
