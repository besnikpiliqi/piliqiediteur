# Second contrôle de l'isolation de la maquette après le correctif `bd288edf`

## Cadre

- **Correctif contrôlé** : `bd288edf`, branche `claude/sauvegarde-maquette-cahier`, comparé à `bdef59b3`.
- **Constats de départ** : F1 à F9 de `/tmp/claude-0/s/776445562285/scratchpad/revue-module-1/isolation.md`.
- **Règles qui font foi** : dans `/home/user/piliqiediteur/.claude/rules/`, les fichiers `isolation-et-lectures.md`, `comptes-et-equipe.md`, `paiements-et-avoirs.md` (« Demandes répétées »), `societe-et-etablissements.md` et `demonstration.md`.
- **Copie de travail** : `/tmp/claude-0/s/776445562285/scratchpad/second-controle/copie`, une copie détachée de `bd288edf`, retirée à la fin.
  - Les mutations y ont été appliquées une à une, puis défaites par `git checkout -- .`.
  - Aucun fichier du dépôt n'a été modifié. Rien n'a été commité ni poussé.
- **Point de départ** : `node --test 'tests/base/*.test.js'` donne 2389 tests réussis et 0 échec sur `bd288edf`.
- **Sondes**
  - Dossier : `/tmp/claude-0/s/776445562285/scratchpad/second-controle/sondes/`.
  - Sorties : `/tmp/claude-0/s/776445562285/scratchpad/second-controle/sondes/sorties/`.
  - Pour relancer une sonde, recréer la copie (`git worktree add --detach <dossier> bd288edf`), puis `node <sonde> <dossier>/maquette-et-cahier/maquette`.
  - La sonde C7 se lance par `python3 -I s08-c7.py <dossier>/maquette-et-cahier/maquette`.
- **Mutations**
  - Liste : `/tmp/claude-0/s/776445562285/scratchpad/second-controle/sondes/mutations.json`.
  - Script : `muter.py`, qui lance toute la suite de la base sous chaque mutation.
  - Résultats : `resultats-mutations.txt`.
- **Nettoyage** : la copie a été retirée (`git worktree remove --force`). `git status --short` du dépôt de la maquette ne montre plus que `?? maquette-et-cahier/en-cours/images-module-1-premiere-proposition/` et `?? maquette-et-cahier/en-cours/images-module-1/`.

## Synthèse

| Point | Verdict | Gravité si ouvert | Preuve principale |
|---|---|---|---|
| F1 Rejeu d'un jeton, confidentialité | **Fermé** | — | s09, s14, s10 (première partie), mutations R1 et R3, `tests/base/jetons.test.js` |
| F1-a Rejeu d'un administrateur : jamais le résultat, puis un second compte | **Ouvert** | Important, à soumettre à l'éditeur | s01 |
| F1-b Rejeu sans le contrôle `au_dela_des_siennes` | **Ouvert** | Mineur | s02 |
| F1-c Le cadre du serveur ne vérifie pas ce qu'un rejeu rend | **Ouvert** | Important (préventif) | s10 (partie « cadre ») |
| F2 LP-16, oracle d'existence | **Fermé** | — | s05, mutation F2 |
| F3 Code d'établissement, oracle | **Fermé** | — | s05, mutation F3 |
| F4 C7 | **En partie fermé** | Mineur | s08, `s08-c7-execution.txt` |
| F5 `id` qui sortent | **Fermé** | — | s06, s07, mutations F5 et P3 |
| F6 Identifiant prévisible | **Fermé** | — | s06, s13, `jetons.test.js` |
| F7 `?test=1` sur la page publique | **Fermé** | — | `tests/publique.js` (23 OK), `sorties/publique.txt` |
| F8 Noms polymorphes | **Fermé** | — | s07, s14, s14b, s14c |
| F9 M03, M04, M28 sans test | **Fermé** | — | mutations M03, M04, M28 tuées |
| N1 `est_etablissement_principal`, oracle d'existence | **Ouvert** (antérieur au correctif) | Important | s04, s12 |
| N2 Écriture validée derrière un refus « Rien n'a été modifié » | **Ouvert** | Important | s03 |
| N3 Uuid de comptes invisibles dans les colonnes JSON et par LP-16 | **Ouvert** | Mineur | s11, s05 |
| N4 `Demonstration.comptes()` rend l'identifiant de chaque compte | **Ouvert**, lu seulement | Mineur | lecture de `demo/demonstration.js:79-104` |

Aucun point ne donne le contenu d'une ligne d'une autre société ou d'un autre établissement. N1 est en revanche un oracle d'existence : la règle l'interdit tout autant. Les trois points ouverts les plus sérieux sont les suivants :
- N1 dit à un compte du panneau, ou à un administrateur d'une sélection, qu'un autre établissement de la société existe.
- N2 laisse une écriture validée derrière un message « Rien n'a été modifié ».
- F1-c laisse au cadre du serveur la possibilité de refaire F1 dans un module à venir.

## F1 · Rejeu d'un jeton

### Verdict : fermé pour la confidentialité

Ce qui a été prouvé par sonde (`s09-rejeu-variantes.js`, `sorties/s09-rejeu-variantes.txt`, 0 écart) :

| Cas | Demande neuve | Rejeu | Identifiant dans la réponse | Écriture |
|---|---|---|---|---|
| 1. Auteur retiré | `page.introuvable` | `page.introuvable` | non | aucune |
| 2. Responsable devenu administrateur | `refus.autorisation` « Gérer les vendeurs… » | identique | non | aucune |
| 3. Administrateur privé de « nommer les responsables » | `refus.autorisation` « Responsables… » | identique | non | aucune |
| 4a. Le vendeur rejoue le jeton du propriétaire | `refus.autorisation` | identique | non | aucune |
| 4b. Le responsable rejoue le jeton du propriétaire | — | `refus.jeton.autre_demande` | non | aucune |
| 5a. Le propriétaire rejoue depuis le panneau de A2 une création de A1 | `page.introuvable` | identique | non | aucune |
| 5b. Le propriétaire rejoue depuis le panneau de A1 | `ok` | `ok`, `rejoue: true` | oui, et c'est permis : le propriétaire lit tous les identifiants | aucune |

Rejeu de `administrateur.creer` (`s14-traces-et-rejeu-administrateur.js`, `sorties/s14-traces-et-rejeu-administrateur.txt`, 0 écart). Sa `cible` n'admet que le propriétaire (`exigerLeProprietaire`), et son espace n'est que celui de la société (`m01.js:960-1009`, lu). Les variantes atteignables sont donc les suivantes :

| Cas | Demande neuve | Rejeu | Identifiant dans la réponse | Écriture |
|---|---|---|---|---|
| a. AT, administrateur de tous, rejoue le jeton du propriétaire | `refus.autorisation` « Propriétaire de la société » | identique | non | aucune |
| b. AS, administrateur d'une sélection, rejoue le jeton du propriétaire | identique à a | identique | non | aucune |
| c. Le propriétaire rejoue depuis le panneau de A1 | `page.pas_ouverte` | identique | non | aucune |
| d. Le vendeur de A1 rejoue le jeton du propriétaire | `page.pas_ouverte` | identique | non | aucune |
| e. Le propriétaire rejoue après la suspension de l'administrateur créé | — | le résultat enregistré, `rejoue: true` | oui, et c'est permis : le propriétaire lit tous les identifiants | aucune |
| f. Le propriétaire rejoue après le retrait de l'administrateur créé | — | identique à e | oui, permis | aucune |

D'autres cas sont tenus par les tests du correctif, que j'ai lus et relancés dans la suite complète (`tests/base/jetons.test.js:206-300`) :
- la suspension de l'auteur, puis sa réactivation ;
- le compte créé qui a été nommé responsable depuis ;
- le compte créé qui est devenu administrateur depuis.

La session est relue à chaque appel (s10, première partie, 0 écart) :
- Un changement de rôle se voit aussitôt dans `Lire` et dans `Autorisations`.
- Une suspension ferme `Lire`, `Autorisations`, `Session` et LP-16 (qui répond `Introuvable`).
- Un administrateur dont la sélection perd A1 n'a plus de session dans le panneau de A1.

Mutations (`resultats-mutations.txt`) :
- **R1**, la cible n'est plus contrôlée au rejeu : tuée par « rejeu après la perte du droit ».
- **R3**, l'identifiant est lu sans portée au rejeu : tuée par « rejeu d'un compte que l'auteur ne lit plus ».
- **R2, R4 et R5** survivent. Ce sont le compte, le rôle et l'établissement lus sans portée au rejeu. Ces trois lectures sont redondantes : si l'identifiant est lisible dans la portée (R3), le compte, son rôle et son établissement le sont aussi. Ce n'est pas une fuite, mais ces lignes ne sont tenues par aucun test.
- Le test « rejeu après la perte de la portée » (`jetons.test.js:206`) ne prouve pas que la portée est recontrôlée. Deux preuves le montrent :
  - La mutation R1, qui supprime tout contrôle de la cible au rejeu, n'est tuée que par « rejeu après la perte du droit ». « Rejeu après la perte de la portée » passe sous R1.
  - La sonde s01 montre que le rejeu d'un administrateur rend `page.introuvable` même quand rien n'a changé (voir F1-a).

Ce qui a été seulement lu :
- Seuls `compte.creer` (`demo/base/gestes/m01.js:329`) et `administrateur.creer` (`m01.js:960`) portent un jeton dans le module 1. Les gestes `transition.*` (`demo/base/gestes/transitions.js`) n'en portent pas.
- `GESTES.declarer` exige `cible` et `rejouer` dès qu'un geste déclare un jeton (`demo/base/gestes.js`).

### F1-a · Ouvert · Important, à soumettre à l'éditeur

**Ce qui se passe.** Le rejeu d'un administrateur ne rend jamais le résultat enregistré, et la demande neuve qui suit crée un second compte.

**Scénario prouvé** (`s01-rejeu-administrateur.js`, `sorties/s01-rejeu-administrateur.txt`, 2 écarts) :
1. Le propriétaire coche « nommer les responsables » à AT, administrateur de tous les établissements.
2. AT crée « Rita Resp », responsable de A2, avec un jeton J. La réponse est `ok` et donne l'identifiant.
3. AT rejoue J, sans que rien n'ait changé. La réponse est `page.introuvable` et rien n'est écrit.
4. AT, qui croit sa demande perdue, la refait avec un jeton neuf. Un second compte est créé : il y a alors 2 comptes « Rita Resp ».
5. Le même résultat s'obtient dans le panneau de A1.

**Cause.**
- `rejouer` de `compte.creer` lit l'identifiant par `outils.lire.ici('identifiants', …)`.
- La politique de lecture ne donne jamais `identifiants` à un administrateur (`comptes-et-equipe.md:20` : à un administrateur, l'identifiant ne se montre que par un geste inscrit au journal d'audit).
- `identifiantDuRejeu` lève donc `Introuvable`.

**Règles en tension.**
- `paiements-et-avoirs.md:60` dit qu'une demande répétée « renvoie le résultat déjà enregistré, sans doublon ».
- `comptes-et-equipe.md` dit : « Une demande de création répétée après une réponse perdue ne crée jamais un second compte. »
- La même règle (`paiements-et-avoirs.md:60`) autorise aussi la réponse « donnée absente » quand ce que la demande avait rendu n'est plus visible. L'identifiant ne l'a jamais été pour un administrateur.
- Le rejeu ne fuit rien, mais le geste n'atteint pas son but et pousse au doublon.

**Correction proposée.** C'est un point qu'aucune règle ne tranche seule ; je propose de le soumettre à l'éditeur, avec la solution (1) par défaut.
1. Pour un auteur qui ne lit pas les identifiants, le rejeu rend le compte enregistré (uuid, nom, rôle, établissement), sans l'identifiant.
   - L'écran propose aussitôt « Voir l'identifiant » ou « Redonner l'accès ». Ce sont les gestes inscrits au journal que `comptes-et-equipe.md:20` prévoit ; « voir l'identifiant » n'existe pas encore dans `m01.js`.
   - Rien n'est écrit, il n'y a pas de doublon, et l'identifiant ne sort pas d'un rejeu.
2. Ou bien le rejeu, vu comme « la création d'un compte qu'il fait », rend l'identifiant et s'inscrit au journal d'audit. Mais un rejeu qui écrit contredit « sans rien écrire ».

**Tests à écrire.**
- AT crée, puis rejoue sans changement : `ok`, `rejoue: true`, pas d'identifiant, photo inchangée.
- La demande neuve qui suit sous le même jeton reste un rejeu.
- Le test « perte de la portée » doit comparer avec ce rejeu sans changement, pour prouver que c'est bien la portée qui refuse.

### F1-b · Ouvert · Mineur

**Ce qui se passe.** Le rejeu saute le contrôle `au_dela_des_siennes`.

**Scénario prouvé** (`s02-rejeu-controle-de-l-action.js`, `sorties/s02-rejeu-controle-de-l-action.txt`, 1 écart) :
1. respA1 crée un vendeur avec la case `documents.telecharger`.
2. Le propriétaire décoche cette case à respA1.
3. Une demande neuve est refusée par `refus.autorisations.au_dela_des_siennes`.
4. Le rejeu rend `ok` avec le compte et son identifiant, que respA1 lit encore légitimement.

Il n'y a pas de fuite et rien n'est écrit. Mais la règle veut que le compte qui « n'a plus le droit » reçoive exactement la réponse d'une demande neuve.

**Correction proposée.**
- Déplacer le contrôle `au_dela_des_siennes` (et tout contrôle d'autorisation qui dépend de l'auteur) de `action` vers `cible` de `compte.creer`.
- Règle générale à écrire dans `gestes.js` : `action` ne contient que des contrôles d'état de la donnée ; tout contrôle sur l'auteur va dans `cible`.
- Le test de s02 est à ajouter à `jetons.test.js`.

### F1-c · Ouvert · Important (préventif)

**Ce qui se passe.** Le cadre du serveur ne vérifie pas que ce qu'un rejeu rend est encore visible de son auteur.

**Scénario prouvé** (`s10-session-relue-et-rejeu-generique.js`, partie « cadre », 1 écart) :
1. On déclare un geste d'essai à jeton avec `cible: () => null` et un `rejouer` qui rend `{ type: 'users', id: trace.resultat_id }`. C'est exactement ce que `jetons.test.js:315-327` fait pour son geste d'essai `essai.jeton_d_etablissement`, présenté « comme la vente du module 6 » : le modèle qu'offrent les tests est précisément celui qui ne contrôle rien au rejeu.
2. R@A1 l'appelle sur vendA1.
3. Le propriétaire fait de respA1 un vendeur, et R ne lit plus vendA1.
4. Le rejeu rend `ok` avec l'uuid de vendA1.

**Pourquoi c'est important.** Le module 1 est sûr parce que `rejouer` de `compte.creer` relit tout par `outils.lire`. Mais le serveur :
- passe aussi `tx` à `rejouer` ;
- publie ce que `rejouer` rend sans demander si la ligne est visible ;
- n'oblige aucune `cible` à contrôler quoi que ce soit.

Chaque geste à jeton des modules à venir (émission, paiement, avoir, caisse, clôture, CA3…) devra donc refaire seul ce que F1 a corrigé, et un oubli rouvre F1.

**Correction proposée**, dans `demo/base/serveur.js` (chemin du rejeu de `executer`) :
- `rejouer` ne reçoit plus `tx`, seulement `(trace, donnees, session, outils)`.
- Le serveur relit lui-même `outils.lire.un(trace.resultat_type, trace.resultat_id)`. S'il rend `null`, le serveur lève `Introuvable` avant d'appeler `rejouer`. Il fait de même pour la ligne que `rejouer` rend.
- `GESTES.declarer` refuse une `cible` absente pour un geste à jeton. C'est déjà le cas, mais une `cible` qui rend `null` sans rien lire passe encore. Il faut au minimum un test générique : pour chaque geste à jeton du catalogue, le rejeu par un compte retiré, suspendu ou hors de portée rend la réponse de la demande neuve.

**Test à écrire.** Le geste d'essai de s10 doit recevoir `page.introuvable`, sans uuid.

## F2 · LP-16 oracle d'existence des établissements : fermé

Prouvé par sonde (`s05-lp16-et-code.js`, `sorties/s05-lp16-et-code.txt`, 0 écart) :
- Pour V@A1, l'établissement A2 (hors de sa portée), B1 (autre société), un uuid absent, un nombre et une valeur vide donnent tous la même réponse : `{"erreur":"Introuvable","message":"introuvable","cle":null}`.
- Une demande sans établissement donne la même erreur.
- Mutation **F2** (l'établissement cherché sans portée) : tuée, par 2 tests.

## F3 · Code d'établissement oracle : fermé

Prouvé par sonde (s05) :
- AS, administrateur d'une sélection qui a la case « gérer les établissements », reçoit exactement le même refus pour un code pris (« A2 »), libre (« ZZ9 ») ou invalide (« ! ») : `refus.autorisation` « Accès à tous les établissements de la société ». Rien n'est écrit.
- AT, administrateur de tous les établissements, reçoit bien le refus d'unicité `etablissements_societe_id_code_unique`. C'est permis : il voit tous les établissements.
- Le nom n'a aucune unicité. AS renomme A1 « Boutique A2 » sans refus, et la liste des unicités de `etablissements` qui portent sur `nom` est vide.
- Mutation **F3** : tuée.

Lu seulement : la règle est écrite dans `societe-et-etablissements.md`, et le contrôle se trouve dans `m01.js:1354` (`exigerLaGestionDesEtablissements(…, champs.includes('code'))`).

## F4 · C7 : en partie fermé · Mineur

Prouvé par sonde (`s08-c7.py`, `sorties/s08-c7.txt`, `s08-c7-execution.txt`).

**Ce qui est corrigé.** C7 refuse désormais dans `app-*.js` :
- `Demonstration.comptes` et `Demonstration[` ;
- `__piliqi`, `FICTIF`, `Persistance`, `Moteur`, `DECLENCHEURS` ;
- `GESTES.declarer` ;
- `sessionStorage`, `indexedDB`, `Session.brancherStockage` ;
- `globalThis[` et `window[`.

Il contrôle aussi `moteur` dans `demonstration.js`, en dehors de `comptes()` et de `__piliqi.lire` (`outils/verifier.py:465-514`). Les deux références directes essayées (`Demonstration.comptes()` et `__base.moteur()`) sont vues.

**Ce qui passe encore C7** (0 échec chacun) :
- `const D = Demonstration; D.comptes()` ;
- `const { comptes } = Demonstration` ;
- `Demonstration?.comptes()` ;
- `const G = GESTES; G.declarer(…)` ;
- `const { declarer } = GESTES` ;
- `Function("return __ba" + "se")()` ;
- `eval("__ba" + "se")` ;
- `self["__pi" + "liqi"]` ;
- `Reflect.get(window, "__pi" + "liqi")` ;
- `document.defaultView["sessionStor" + "age"]`.

**Confirmé à l'exécution** dans la page chargée (`s08-c7-execution.txt`) :
- `Function("return __base")()` rend la base sans portée. `__base` n'est pas une propriété de `globalThis`, mais une liaison globale de script, qui reste atteignable par son nom.
- Un alias de `GESTES` donne `declarer`.

**Gravité : mineur.** La première revue classait F4 « Important ». Je le classe mineur pour ce qui reste ouvert : les correctifs qu'elle demandait (sa liste de noms) sont faits, et il ne reste que les contournements par alias ou par calcul.
- C7 est un garde-fou de relecture du code des écrans, pas une frontière à l'exécution.
- Le visiteur a déjà toute sa base dans son navigateur, et aucune donnée d'un autre visiteur n'y est.
- Le risque est qu'un écran rebranché contourne `Lire` sans que la vérification le voie.
- Un écran qui déclarerait un geste par un alias de `GESTES` aurait un geste sans contrôle de portée.

**Correction proposée.**
1. **Structure.** Ne laisser aux écrans aucun nom qui ouvre la base sans portée.
   - `__base`, `Moteur`, `FICTIF`, `Persistance` et `DECLENCHEURS` vivent dans une fermeture et ne sont pas des liaisons globales.
   - `GESTES.declarer` se scelle après le chargement du catalogue (`GESTES.sceller()` ; tout appel ensuite lève).
   - `Demonstration.comptes()` ne rend que ce que le sélecteur « Qui regarde » affiche (voir N4).
2. **C7.** Refuser dans `app-*.js` :
   - le nom nu `Demonstration` et le nom nu `GESTES`, sauf suivis d'un membre d'une liste permise (par exemple `(?<![\w$.])GESTES\b(?!\s*\.\s*(appeler|…)\b)`) ;
   - `Function(`, `eval(`, `Reflect.`, `defaultView` ;
   - `self`, `globalThis`, `window`, `top`, `parent` et `frames` employés comme valeurs (affectés ou déstructurés).
3. **Test.** Chaque ligne de s08 en faux `app-essai.js` attend un échec C7, et la sonde d'exécution attend que `Function("return __base")()` lève `ReferenceError`.

## F5 · Aucun `id` ne sort : fermé

Prouvé par sonde :
- `s06-aucun-id-ne-sort.js` (`sorties/s06-aucun-id-ne-sort.txt`, 0 écart) :
  - Il fait 462 lectures (`Lire.ici` de chaque table qui a une politique, `Session.courante`, `Session.portee`, `Autorisations.dans`, `Autorisations.deLaSociete`, LP-01 et LP-16) pour chaque session de `SESSIONS`.
  - Aucune clé `id`, aucune clé `*_id` et aucune colonne secrète n'y apparaît, et aucune lecture ne lève d'erreur technique.
  - Il examine aussi 286 réponses du serveur (13 gestes pour chaque session) : aucune clé interdite, aucun `refus.base.structure` et aucune consigne « sortie ».
- `s07-donnees-fictives.js` (`sorties/s07-donnees-fictives.txt`, 0 écart) fait 756 lectures sur les données fictives de chacun des deux jours d'ancrage (2027-12-03 et 2028-03-15) : aucune clé interdite, aucune erreur.
- Mutations :
  - « Lire : colonnes secrètes » est tuée, par 291 échecs.
  - « P3 : le résultat n'est plus vérifié dans la transaction » est tuée.

Lu seulement : `__base.sortie.verifier` refuse une clé `id`, une clé `*_id` et les colonnes `empreinte_de_creation`, `empreinte_demande`, `jeton`, `jeton_acces_redonne`, `jeton_de_creation`, `nouvelle_adresse_jeton_hache`, `password`, `remember_token` et `secret_chiffre`.

## F6 · Identifiant de connexion prévisible : fermé

Prouvé par sonde :
- s06 : avec le même `id` interne (4014) et deux secrets différents, on obtient deux uuid différents et deux identifiants différents (`74924624` et `87612617`).
- s06 : 20 identifiants tirés de suite, en alternant les sociétés A et B, ne se suivent pas.
- s13 (`s13-secret-du-jeu.js`, `sorties/s13-secret-du-jeu.txt`, 0 écart) : le secret du jeu de données (la graine des uuid et des identifiants) n'apparaît, ni entier ni par moitié, dans aucun des 551 textes examinés. Ces textes sont :
  - `Demonstration.comptes()` ;
  - `Session`, `Autorisations`, LP-01, LP-16 et `Lire` de chaque table, pour chaque session ;
  - les réponses de 4 gestes, pour chaque session.
- Le test « l'identifiant de connexion se tire du secret de la base, jamais de la demande » (`jetons.test.js:155`) passe.

Lu seulement :
- `tirerIdentifiant(tx)` ne prend rien de la demande. Il boucle sur `tx.tirer()`, qui vaut `Empreinte.tirage(secret, 'moteur', n)`.
- Les uuid se tirent de la même façon (`demo/demonstration.js:166`).

## F7 · `?test=1` sur la page publique : fermé

Prouvé : `NODE_PATH=/opt/node22/lib/node_modules node tests/publique.js` donne « publique : 23 OK, 0 échecs » (`sorties/publique.txt`). Ce test (Playwright) ouvre la page publique avec `?test=1` et vérifie qu'elle n'a ni `window.__piliqi` ni l'horloge de test.

Lu seulement :
- `build.py` écrit `const PUBLIQUE = true|false`, et `demonstration.js` calcule `modeTest = !pagePublique() && parametres.get('test') === '1'`.
- La construction est reproductible : la reconstruire n'a rien changé à `git status` de la copie.

## F8 · Noms polymorphes : fermé

Prouvé par sonde :
- s07 (0 écart). Aux deux jours d'ancrage, les seules valeurs écrites sont :
  - `notifications.notifiable_type` = `utilisateur` ;
  - `journal_audit.cible_type` = `utilisateur` ou `etablissement`.
- s14 (0 écart). Les traces des demandes à jeton, lues dans le moteur, gardent :
  - `actions_traitees_de_la_societe.resultat_type` = `utilisateur`, après `compte.creer` et `administrateur.creer` ;
  - `actions_traitees.resultat_type` = `etablissement`, après le geste d'essai `essai.jeton_d_etablissement` de `jetons.test.js:315`, qui rend pourtant le type `'etablissements'`. Le serveur traduit donc ce type avant de l'écrire.
- La seule autre valeur trouvée est `null`, et c'est permis :
  - s14b et s14c montrent qu'il s'agit d'une trace fictive par table (`equipe.inviter` et `vente`), sans résultat, avec `resultat_id` à `null` aussi ;
  - la colonne est nullable dans `cahier/2` (lignes 3205 et 4736).

Ce sont les noms de `NomsPolymorphes` de `cahier/2`.

## F9 · M03, M04, M28 : fermé

Prouvé par mutation (`resultats-mutations.txt`) :
- **M03**, les affectations sans filtre d'établissement dans le panneau : tuée, par 6 échecs.
- **M04**, un membre du cabinet qui voit tous les établissements du cabinet : tuée, par 9 échecs.
- **M28**, `droits.peut` sans portée : tuée, par 2 échecs.

Lu seulement : les gestes concernés figurent dans les SONDES de `tests/base/isolation.test.js`.

## Nouveaux points

### N1 · Ouvert · Important

**Ce qui se passe.** `est_etablissement_principal` dit à un compte du panneau, ou à un administrateur d'une sélection, qu'un autre établissement existe. Ce défaut est antérieur au correctif : la première revue l'avait noté « non vérifié », `isolation.md:257`.

**Scénarios prouvés.**
- `s04-panneau-colonnes.js` (`sorties/s04-panneau-colonnes.txt`, 1 écart) :
  - V2@A2, seul établissement visible pour lui, lit `est_etablissement_principal: false`.
  - VB@B1, dans une société à un seul établissement, lit `true`.
  - V2 sait donc que sa société a un autre établissement, le principal.
- `s12-principal-dans-lp01.js` (`sorties/s12-principal-dans-lp01.txt`, 1 écart) : AS, dont la sélection n'est que {A2}, lit `principal: false` pour A2, par LP-01 comme par `Lire.ici('etablissements')`.

**Règle enfreinte.** `isolation-et-lectures.md` et `CLAUDE.md` : aucun écran ni aucun message du panneau ne laisse deviner qu'il existe d'autres établissements de la société, « ni nom, ni nombre, ni identifiant ».

Lu seulement : aucun `app-*.js` ne lit encore cette colonne par `Lire`. La colonne « Principal » de `demo/app-real4.js:372` vient des données propres à l'écran. La fuite est au niveau de la base et apparaîtra dès qu'un écran sera rebranché.

**Correction proposée.**
- Dans `demo/base/lire.js` (POLITIQUES de `etablissements`) et dans LP-01, `est_etablissement_principal` ne se donne qu'au propriétaire et à un administrateur qui a accès à tous les établissements.
- Pour tout autre lecteur, la colonne se projette à `null`, quel que soit l'établissement. Il ne faut pas laisser `false` d'un côté et `null` de l'autre.
- La règle est à écrire dans `isolation-et-lectures.md`, et la ligne correspondante dans `cahier/6`.

**Test à écrire.** V@A1, V2@A2, VB@B1, R@A1, AS avec la sélection {A1} et AS avec la sélection {A2} lisent la même valeur. P et AT lisent `true` ou `false`.

### N2 · Ouvert · Important

**Ce qui se passe.** Une écriture validée peut recevoir la réponse « Cette opération n'a pas pu être enregistrée. Rien n'a été modifié. ».

**Scénarios prouvés** (`s03-ecriture-puis-refus.js`, `sorties/s03-ecriture-puis-refus.txt`, 3 écarts) :
1. Un geste d'essai, déclaré comme le fait `jetons.test.js`, écrit le téléphone de A1, avec une confirmation dont les paramètres portent `etablissement_id`.
   - La réponse est `refus.base.structure`, avec le texte « Rien n'a été modifié ».
   - Pourtant le téléphone de A1 est passé de `null` à `01 02 03 04 05`.
2. Le même geste avec une confirmation qui lève : même refus, même écriture validée.
3. `connexion.demonstration` sur un onglet dont `sessionStorage.setItem` lève (stockage plein ou bloqué).
   - La réponse est `refus.base.structure`.
   - Pourtant `journal_audit` est passé de 5 à 7 entrées et `derniere_connexion_le` a été écrit.

**Cause** (lue dans `demo/base/serveur.js`). Le résultat est vérifié dans la transaction (`publier`, ligne 216). Mais les étapes suivantes viennent après la validation :
- `plume.ecrire(nouvelleSession)` ;
- `annonce(ecrit.n)` ;
- `definition.confirmation(publie, donnees)` ;
- `reponse()`, qui vérifie toute la réponse et change tout échec en `refus.base.structure`.

**Gravité.**
- Aujourd'hui, seule la plume, sur un stockage qui refuse d'écrire, y mène un vrai geste du module 1. Dans s06, aucune des 286 réponses n'est un `refus.base.structure`.
- Mais la garantie demandée (« jamais une écriture validée derrière un refus qui tromperait son auteur ») ne tient pas.
- Une confirmation d'un module à venir qui porterait une clé `*_id` ferait écrire puis afficher « Rien n'a été modifié ».
- Sans jeton, l'auteur refait le geste, et l'écriture se fait deux fois.

**Correction proposée**, dans `demo/base/serveur.js` :
- Calculer la confirmation et vérifier toute la réponse (`resultat`, `confirmation`, nouvelle session) dans `executer`, avant la validation. Un échec lève alors dans la transaction et rien n'est écrit.
- Écrire la session de l'onglet avant de valider, puis remettre l'ancienne valeur si la validation échoue. Ou bien, si l'écriture de la session échoue après une validation, répondre `ok` avec un avertissement « Votre session n'a pas pu être gardée dans cet onglet », jamais « Rien n'a été modifié ».
- Mettre `annonce` dans un `try`/`catch` : elle prévient les autres onglets et ne doit jamais changer la réponse.
- Règle de cadre : après la validation, aucune étape ne change un succès en refus.

**Tests à écrire.** Les trois cas de s03 :
- dans les deux premiers, `refus.base.structure` et la photo de la base inchangée ;
- dans le troisième, ou bien la photo inchangée et un refus, ou bien `ok` et un avertissement.

### N3 · Ouvert · Mineur

**Ce qui se passe.** Des uuid de comptes que le lecteur ne voit pas sortent par les colonnes JSON et par LP-16.

**Scénarios prouvés.**
- `s11-uuid-dans-les-json.js` (`sorties/s11-uuid-dans-les-json.txt`, 1 écart) :
  - AT nomme vendA1 responsable.
  - R@A1 lit l'affectation et y trouve `avant_la_nomination.nomme_par` = l'uuid du propriétaire pA, que R ne lit pas par `Lire`.
  - La colonne simple `nomme_par` est projetée à `null` pour qui ne voit pas la cible, mais le contenu JSON n'est pas projeté.
- s05 : LP-16 rend au vendeur V@A1 `[{"compte": <uuid du propriétaire>}]`. La sonde l'a marqué « OK », mais c'est une observation, pas une conformité.

**Gravité.** Un uuid est tiré au hasard et ne dit rien d'autre que l'existence d'un compte. Le propriétaire existe toujours, et rien n'en révèle un autre établissement. Mais c'est une incohérence de la projection : une référence vers une ligne invisible devient `null` dans une colonne, et reste l'uuid dans un JSON. Si `nomme_par` désigne un administrateur d'une sélection qui n'inclut pas l'établissement, l'uuid d'un compte d'ailleurs sort.

**Correction proposée.**
- Déclarer dans le schéma les références contenues dans les colonnes JSON (`affectations.avant_la_nomination.nomme_par` vers `users`), et les projeter comme les colonnes : l'uuid si la ligne est visible, `null` sinon.
- Ou bien n'y garder qu'un nom affiché (comme `saisi_par_nom`).
- LP-16 : rendre un marqueur (`{ destinataire: 'proprietaire' }`) plutôt que l'uuid du compte, puisque la page n'en a pas l'usage.

**Test à écrire.** Pour chaque session, aucune chaîne au format uuid lue par `Lire` ou par une LP ne désigne une ligne que `Lire.parUuid` de la même session rend `null`.

### N4 · Ouvert, lu seulement · Mineur

**Ce qui se passe.** `Demonstration.comptes()` (`demo/demonstration.js:79-104`) rend, pour chaque compte de chaque société :
- l'uuid, le nom, le rôle, le statut, l'uuid et la raison sociale de la société, les codes de ses établissements ;
- `identifiant` et `mot_de_passe_est_l_identifiant`.

**Pourquoi c'est mineur.** C'est le sélecteur « Qui regarde » permis par `demonstration.md:25`, et aucun `app-*.js` ne l'appelle aujourd'hui (lu). Mais l'identifiant est aussi le premier mot de passe. Par un alias, C7 ne l'empêcherait pas (F4).

**Correction proposée.**
- Ne rendre que ce que le sélecteur affiche. Si l'identifiant n'y est pas affiché, le retirer.
- Si l'éditeur veut l'afficher dans la démonstration, l'écrire comme exception voulue dans `demonstration.md`.

## Contrôles demandés au point 3 de la mission

| Contrôle | Verdict | Preuve |
|---|---|---|
| Aucun `id`, aucune clé `*_id` et aucune colonne secrète ne sort de `serveur`, LP, `Lire`, `Autorisations`, `Session` ni `Demonstration.comptes()` | Tenu | s06, s07, s13 (sondes) ; `Demonstration.comptes()` lu, sans `id` ni `*_id` |
| Uuid et identifiants ni devinables depuis la demande ni séquentiels | Tenu | s06, s13, `jetons.test.js:155` |
| Page publique sans accès de test, même avec `?test=1` | Tenu | `tests/publique.js`, 23 OK |
| La vérification de la réponse après la transaction ne laisse jamais une écriture validée derrière un refus trompeur | **Non tenu** | N2, s03 |
| Portée de la session relue à chaque appel | Tenu | s10, première partie |

Lu seulement : les paramètres des `RefusBase` portent seulement un motif, une table ou une colonne, jamais une donnée d'une autre société ou d'un autre établissement.

## Ce qui est prouvé, et ce qui est seulement lu

**Prouvé par sonde ou par mutation :**
- F1 et ses variantes : s09, s14, R1, R3.
- F1-a : s01.
- F1-b : s02.
- F1-c : s10.
- F2 et F3 : s05, et les mutations F2 et F3.
- Les contournements de C7 : s08, avec la confirmation à l'exécution.
- F5 : s06, s07, et les mutations F5 et P3.
- F6 : s06 et s13.
- F7 : `tests/publique.js`.
- F8 : s07, s14, s14b, s14c.
- F9 : les mutations M03, M04 et M28.
- N1 : s04 et s12.
- N2 : s03.
- N3 : s11 et s05.
- La relecture de la session : s10.

**Seulement lu :**
- la liste des gestes à jeton du module 1, et la `cible` de `administrateur.creer` (le propriétaire seul, espace société) ;
- l'emplacement des contrôles dans `serveur.js` (ligne 166 pour `cible`, ligne 216 pour `publier`, et les étapes d'après la validation) ;
- la liste des colonnes secrètes ;
- le contenu des paramètres des `RefusBase` ;
- N4 ;
- l'absence de lecture de `est_etablissement_principal` par les écrans ;
- `build.py` et `PUBLIQUE` ;
- la règle du code d'établissement dans `societe-et-etablissements.md`.

## Fichiers

- Rapport : `/tmp/claude-0/s/776445562285/scratchpad/second-controle/rapport.md`
- Sondes : `/tmp/claude-0/s/776445562285/scratchpad/second-controle/sondes/`
  - `commun.js`, `s00-secretes.js`
  - `s01-rejeu-administrateur.js`, `s02-rejeu-controle-de-l-action.js`, `s03-ecriture-puis-refus.js`, `s04-panneau-colonnes.js`
  - `s05-lp16-et-code.js`, `s06-aucun-id-ne-sort.js`, `s07-donnees-fictives.js`
  - `s08-c7.py`, `s08-c7-execution.txt`
  - `s09-rejeu-variantes.js`, `s10-session-relue-et-rejeu-generique.js`, `s11-uuid-dans-les-json.js`, `s12-principal-dans-lp01.js`, `s13-secret-du-jeu.js`
  - `s14-traces-et-rejeu-administrateur.js`, `s14b-traces-nulles.js`, `s14c-trace-fictive.js`
- Sorties : `/tmp/claude-0/s/776445562285/scratchpad/second-controle/sondes/sorties/` (un fichier `.txt` par sonde, plus `publique.txt`)
- Mutations :
  - `/tmp/claude-0/s/776445562285/scratchpad/second-controle/sondes/mutations.json`
  - `/tmp/claude-0/s/776445562285/scratchpad/second-controle/sondes/muter.py`
  - `/tmp/claude-0/s/776445562285/scratchpad/second-controle/sondes/resultats-mutations.txt`
