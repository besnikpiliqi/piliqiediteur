# Rapport : suites de la reprise (semis, C17 figé, territoires, flows)

Copie de travail : `/tmp/claude-0/s/776445562285/scratchpad/suites-reprise/copie` (branche `travail-suites-reprise`, partie de 49b11394). Rien n'est commité ni poussé. `CLAUDE.md` et `.claude/rules/` ne sont pas touchés. Tout est dans `maquette-et-cahier/`.

## Fichiers touchés

- `cahier/8-reprise-du-code-existant/` : `0-index.md`, les fichiers de partie (`app-domain-*.md`, `app-filament.md`, `database.md`, `tests-*.md`, les fichiers d'outillage), et le nouveau `0-liste-de-reference.txt`.
- `cahier/7-tests-de-piliqi/tests-existants/` : `0-index.md`, `Feature/DatabaseSeederTest.md`, `Feature/SemisCompletTest.md`, `Feature/SemisAchatDUnMoisAVenirTest.md`, `Browser/Parcours/DonneesSemeesTest.md`, `Feature/Calendrier/PlanificateurTest.md`, `SemeSansTransaction.md`.
- `cahier/7-tests-de-piliqi/tests-generaux.md` (nouvelle entrée `test_aucun_semis`) et `registre.md` (puce 6).
- `cahier/5-plan-de-construction.md`, `cahier/3-realisation.md`, `README.md`, `ETAT.md`, `PLAN-BASE-DANS-LE-NAVIGATEUR.md` (ligne C17 de 1.16).
- `maquette/outils/verifier.py` (C17), `maquette/tests/base/verifier.test.js` (tests C17), `maquette/tests/flows.js`.
- `ETUDE-EQUIPE-CABINET.md` : rien à faire, la phrase dit déjà « le plan part du code existant, décision de l'éditeur du 08/12/2026 » (ligne 398). `CONTRADICTIONS.md` laissé tel quel (voir réserves).

## Totaux avant et après

cahier/8 (2109 fichiers dans les deux cas) :

| | garder | adapter | remplacer | retirer |
| --- | ---: | ---: | ---: | ---: |
| avant | 586 | 1298 | 14 | 211 |
| après | 557 | 1299 | 14 | 239 |

Lot L01 : 1268 fichiers (98 / 965 / 0 / 205), 1491 lignes citant L01, devient 1297 fichiers (98 / 966 / 0 / 233), 1520 lignes. La ligne « — » (29 fichiers) du tableau par lot disparaît. L11 : 59 lignes devient 62 (trois renvois ajoutés, voir territoires).

Écart avec la consigne : 28 fichiers deviennent « retirer, L01 », pas 29. `tests/SemeSansTransaction.php` devient « adapter, L01 » : `EcartDesPrixDAchatVolumeDeLaPageTest`, qui n'est pas un test du semis, l'emploie encore ; la ligne garde le trait.

Tests existants (miroir cahier/7) : 5626 tests et 52436 assertions avant et après.

| | garder | adapter | remplacer | retirer |
| --- | ---: | ---: | ---: | ---: |
| avant (tests / assertions) | 892 / 5013 | 4448 / 44394 | 8 / 34 | 278 / 2995 |
| après (tests / assertions) | 884 / 4970 | 4445 / 43956 | 8 / 34 | 289 / 3476 |

Onze tests passent à « retirer » (R6 « semis supprimé », nouvelle règle de `0-index.md`) : les 7 de `DatabaseSeederTest`, ceux de `SemisCompletTest`, `SemisAchatDUnMoisAVenirTest`, `DonneesSemeesTest`, plus `test_aucune_tache_planifiee_ne_part_pendant_le_semis` de `PlanificateurTest`. Chaque entrée retirée porte sa raison, son module « tests généraux » et la clé « — » (C18 vert, C16 vert).

## Mentions du semis corrigées (une ligne chacune)

- cahier/8 : 28 lignes passent à retirer/L01 avec « semis supprimé (décision de l'éditeur du 08/12/2026, `CLAUDE.md` point 6) » (`database/seeders/DatabaseSeeder.php`, les 22 fichiers de `database/seeders/Semis/`, `app/Console/SemisEnCours.php`, les quatre tests du semis, etc.).
- cahier/8 : `tests/SemeSansTransaction.php` adapter/L01, trait conservé pour `EcartDesPrixDAchatVolumeDeLaPageTest`.
- cahier/8 : `bootstrap/app.php`, `composer.json`, `config/piliqi.php`, `.env.example`, `README.md`, `phpunit.xml`, `matrice-des-decisions.php`, `inventaire-des-actions.php`, `FournisseursExternesServiceProvider.php`, `FauxRepertoireSirene.php` : une clause L01 retire ce qui servait au semis (autoload `Database\Seeders\`, groupe `semis`, réglages, renvois).
- cahier/8 : `tests.yml` retire la tâche « Semis complet » ; `PlanificateurTest` retire un test ; `database.md` : titre « (migrations, fabriques) ».
- cahier/8 `0-index.md` : intro, méthode, sort « retirer » (cite la règle), puce « Lot — » supprimée, totaux et tableau par lot.
- cahier/7 tests-existants `0-index.md` : règle R6, sort retirer, totaux, compte des entrées à créer (255).
- cahier/5 : en-tête, 1.2, 1.3 « Semis : supprimé », 1.4, 2.1 (CI sans « Semis complet »), 2.9, L01 (le retrait du semis a son étape et son commit « Retrait du semis »), 4.6, lignes S120, phrase « — ».
- cahier/5 1.3 et L01 : plus aucune phrase ne dit que le semis reste ou s'arrête ; le test du dépôt vérifie aussi « aucun semis ».
- cahier/3 : ligne 5 (« la fabrique »), ligne « Semis » du socle devient « Fabriques », étape 11 « La fabrique », étape 12 « `migrate:fresh`, Pint et Larastan sur la machine ; tests et `app:verifier-isolation` dans la CI », « après chaque semis » devient « en production comme en développement ».
- `README.md` (étapes 11 et 12) et `ETAT.md` (étapes 6 à 12) : même correction.
- `tests-generaux.md` : nouvelle entrée `tests/Unit/Qualite/SemisAbsentTest` · `test_aucun_semis` (lot L01 ; absence de `database/seeders/`, de l'autoload `Database\Seeders\`, du groupe `semis`, de la tâche « Semis complet », de `db:seed` et `--seed`, de `SemisEnCours` et `semis_mot_de_passe` ; les fabriques restent).
- `registre.md` : puce 6 devient « L01 ; L03 ; CT1 ».

## C17

- Liste figée : `cahier/8-reprise-du-code-existant/0-liste-de-reference.txt`, 4 lignes d'en-tête (commit `860014ae` de `claude/saas-invoice-editor-architecture-q6eizh`) et 2109 chemins triés, identiques au `git ls-files` courant.
- Contrôle (`maquette/outils/verifier.py`, `c17_reprise_du_code_existant`) : liste présente et bien formée (en-tête, triée, sans doublon) ; chaque chemin de la liste a exactement une ligne dans cahier/8 (omission et doublon refusés) ; chaque chemin cité par cahier/8 est dans la liste ; tant que `LE_CODE_A_COMMENCE` est `False`, `git ls-files` (hors `maquette-et-cahier/`, `.claude/`, `notes/`, `CLAUDE.md`) égale la liste, dans les deux sens.
- Quand L01 passe `LE_CODE_A_COMMENCE` à `True`, la comparaison au dépôt s'arrête (une note le dit) et chaque lot coche dans cahier/8 les fichiers qu'il a traités. cahier/5 L01 le dit.
- Test (`maquette/tests/base/verifier.test.js`) : trois tests ajoutés. Liste correcte ; omission ; doublon ; chemin hors liste ; liste absente ; comparaison à un vrai dépôt git temporaire dans les deux sens, interrupteur, échec hors dépôt ; dépôt réel (2109 chemins, commit de l'en-tête). 2789 tests de base passent, 0 échec.
- Ligne C17 de 1.16 de `PLAN-BASE-DANS-LE-NAVIGATEUR.md` réécrite.

## Territoires (L02 et L11)

- **L02** (`Territoire` et `Calendrier`) : les dix territoires de la règle, soit métropole, Corse, Guadeloupe, Martinique et La Réunion (territoires de la TVA), Guyane, Mayotte, Saint-Martin, Saint-Barthélemy et Saint-Pierre-et-Miquelon (hors TVA), avec leurs fuseaux (`America/Cayenne`, `Indian/Mayotte`, `America/Marigot`, `America/St_Barthelemy`, `America/Miquelon`). Calculs de référence ajoutés, dont les deux changements d'heure de Saint-Pierre-et-Miquelon (le 2027-03-14, jour de 23 heures ; le 2027-11-07, jour de 25 heures) ; aucun autre territoire d'outre-mer ne change d'heure. Test de la commune vers le territoire : codes 971 à 978 et Corse, rien pour une autre collectivité ni un pays étranger. Règles citées : `territoires-et-ventes-hors-de-france.md`, « Territoires » et `societe-et-etablissements.md`, « Territoires ».
- **L11** (`CreerEtablissementAction`) : accepte les dix territoires, plus de refus de la Guyane, de Mayotte ni des collectivités ; seule une autre collectivité d'outre-mer ou un pays étranger est refusé ; `Territoire::estPrisEnCharge()` disparaît avec ses renvois (`CreerEtablissementAction`, `ControleSirene`, `ReverificationSirene`, `TerritoireTva`). Marque de l'écran : choix du territoire parmi les dix.
- **cahier/8, mis d'accord avec cahier/5** : `Territoire.php` (dix territoires, fuseaux, communes 975 / 977 / 978 ; garde `estPrisEnCharge()` jusqu'à L11), `CreerEtablissementAction.php`, `ControleSirene.php`, `ReverificationSirene.php` (app-domain-tenancy.md) et `TerritoireTva.php` (app-domain-facturation.md) portent la clause L11 correspondante. Les sorts et les lots ne changent pas.

## `flows.js`

- Aides ajoutées : `attendre` (`waitForSelector`, 4 s par défaut), `click` qui attend maintenant sa cible (4 s, ou 0,7 s si l'élément est facultatif) et garde le même message « absent : … », `submitSiModal` (attend 0,7 s une fenêtre à valider). Aucun contrôle n'est retiré ni affaibli : une absence réelle échoue toujours, après le délai.
- Étapes rendues robustes : 4.1 (attend `accept` ou `askinv` avant de choisir, la cause de l'échec vu), 1.2 (attend `bkok` ou `bkman`), 1.1 (attend le formulaire de réponse), 3.1 (attend l'interrupteur « banque »), 2.1 (fenêtre `tvaok2`), 5.2 (attend l'action de paie), 11.2 (attend la case, le bouton `onbdo`/`onbfec` ; erreur nette si absent), 7.0 et 7.1 (`ouvrirLaCaseDe` attend les cases), et toutes les validations de fenêtre (0.1 à 11.x) via `submitSiModal`. Le motif de reprise de 0.0 est conservé tel quel.

## Dernière ligne des deux `run-all.sh`

- Course 1 : `== TOUT EST VERT : reconstruction, base et 36 tests en navigateur` (sortie 0 ; `Parcours : 36/36 · échecs 0 · erreurs 0`).
- Course 2 : `== TOUT EST VERT : reconstruction, base et 36 tests en navigateur` (sortie 0 ; `Parcours : 36/36 · échecs 0 · erreurs 0`).
- Avant ces courses : `build.py` et `build.py --publique` réussis (C0 à C18 verts).

## Réserves

- cahier/5 L16, L21, L31 et L34 ne portent pas encore la TGCA de Saint-Martin, la taxe de séjour ni l'état de la TGCA que la règle des territoires décrit : hors périmètre de la consigne, à reprendre.
- `CONTRADICTIONS.md` (S120) dit que l'étape 11 « semis » se retire de cahier/3 et du README ; j'en ai fait l'étape « La fabrique » (les fabriques restent, protocole point 6, et chaque table en a besoin pour ses tests) et ai gardé douze étapes. Si l'éditeur préfère la retirer, il faut renuméroter (« étapes 6 à 12 » de `ETAT.md`). Le fichier n'est pas modifié.
