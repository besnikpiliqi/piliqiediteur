# Correction de la régression du nom au format uuid : `{ colonne }` et confirmation sur la réponse mise en forme (08/12/2026)

Copie de travail : `/tmp/claude-0/s/776445562285/scratchpad/maquette` (branche `claude/sauvegarde-maquette-cahier`, tête `81432ab8`, inchangée). Rien n'est commité ni poussé. Les chemins sont relatifs à `maquette-et-cahier/`.

Sorties : `/tmp/claude-0/s/776445562285/scratchpad/correction-colonne/sorties/`. Mutations : `/tmp/claude-0/s/776445562285/scratchpad/correction-colonne/mutations-colonne.json`, lancées par `/tmp/claude-0/s/776445562285/scratchpad/correction-colonne/muter.py` (copie de l'outil du contrôle précédent : il remet chaque fichier octet pour octet, jamais par git).

## Verdict

- La régression est corrigée : un nom qui porte un uuid crée le compte, par `compte.creer` et par `administrateur.creer`. La sonde `nom-au-format-uuid.js` donne « ok » pour les trois noms et les deux gestes (avant : `refus.base.structure` pour les deux premiers noms).
- Le contrôle des uuid des champs `'valeur'` reste en place. Le mutant qui le retire est tué.
- Tests de la base : 2454 avant, 2459 après, tous verts.
- Mutations : 24 lancées, 24 tuées.
- Sondes : t01, t04, c01 et c07 à 0 écart. c02 a 1 écart, attendu : la variante « nom » de b (voir § 5).
- `python3 -B maquette/demo/build.py` et `--publique` passent. `bash maquette/run-all.sh` finit sur « TOUT EST VERT ».

## 1. Ce qui a changé

### `maquette/demo/base/lire.js`

- Nouvelle constante `SORTES_D_UNE_VALEUR_DE_LA_LIGNE` (`valeur`, `vue_de_la_societe`, `vue_de_l_equipe`).
- Nouvelle fonction `valeurDeLaLigne(table, colonne)`, exportée par `__base.lectures`. Elle est vraie seulement quand trois conditions tiennent :
  - la table a une politique de lecture ;
  - la colonne est dans la projection de `Lire` avec l'une de ces trois sortes ;
  - la colonne n'est pas de type uuid.
- Ce que `valeurDeLaLigne` refuse, et par quelle condition :
  - `id` : une désignation, ou omise de la projection ;
  - toute colonne `*_id` et toute autre référence (`cree_par`, `statut_change_par`, `nomme_par`) : sorte `reference` ou `polymorphe` ;
  - un json qui déclare des références : sorte `json` ;
  - `uuid` et toute colonne de type uuid : par le type ;
  - une colonne secrète : omise de la projection ;
  - une colonne d'une autre table, ou une table sans politique.
- J'avais d'abord écrit dans `valeurDeLaLigne` des contrôles explicites sur les noms (`id`, `uuid`, `*_id`, type de la valeur). Ils doublaient ces règles, et leurs mutants auraient survécu comme équivalents ; je les ai retirés (`CLAUDE.md` : code réduit). Le test 5 montre que chacun de ces noms reste refusé.

### `maquette/demo/base/gestes.js`

- `CHAMPS` reçoit `resultat`. La définition gelée porte `resultat`, qui vaut `null` sans `{ colonne }`.
- `sorteA(sorte, cle)` (nouvelle) : un objet simple dont la seule clé est `cle`.
- `tableDuResultat(nom, definition, reponse)` (nouvelle) contrôle `resultat`, la table de la ligne du résultat :
  - une forme qui lit une colonne exige `resultat` ;
  - `resultat` sans `{ colonne }` est refusé, et sans jeton aussi ;
  - `resultat` doit être une table du schéma désignée par un uuid, avec une politique de lecture.
- `formeDeLaReponse(nom, reponse, resultat)` accepte une troisième sorte, `{ colonne: '<colonne>' }`, contrôlée par `__base.lectures.valeurDeLaLigne(resultat, colonne)`, puis copiée et gelée.
  - Le message général garde la phrase « vaut 'valeur' ou { reference » : l'ancien test E2 et ses 21 refus ne changent pas.
- Choix de la déclaration de la table : la table du résultat se déclare au niveau du geste (`resultat`), et seulement avec `{ colonne }`.
  - Ainsi la colonne d'une autre table se refuse dès la déclaration.
  - Les gestes d'essai des sondes, qui n'ont pas de `{ colonne }`, se déclarent toujours.
  - À l'exécution, le serveur refuse un résultat d'une autre table.
- En-tête : les puces `reponse` (les trois sortes et la convention du texte tapé), `resultat` (nouvelle) et `confirmation`.

### `maquette/demo/base/serveur.js`

- `lecturesDeLaReponse(tx, session, lire)` (nouvelle) donne deux lectures, sur la transaction et pour la session validée par `controler` :
  - `dansLaPortee` : les lignes entières, `outils.lire` ;
  - `commeLire` : `__base.lectures.publique(...)`, c'est-à-dire les lignes projetées comme `Lire` les montre.
  - Le `Lire` global n'aurait pas convenu : il lit le moteur validé et ne voit pas la ligne que la transaction vient d'insérer.
- `executer` construit ces lectures une fois et les passe à `repondre`, à la demande neuve comme au rejeu.
- `repondre` :
  - la confirmation d'un geste à jeton est `definition.confirmation(publie)`, où `publie` est la réponse mise en forme, exactement ce qui sort ;
  - celle d'un geste sans jeton reste `confirmation(publie, donnees)`, sans changement (voir « Gestes sans jeton », plus bas).
  - L'ordre ne change pas : résultat, forme, confirmation, `__base.sortie.verifier`, puis la validation.
- `estUneColonne`, `valeurRendue`, `ligneCommeLire` sont nouvelles ; `champsDeLaForme` est réécrite :
  - **Un champ que la forme ne déclare pas, ou un champ `{ colonne }` que l'action ou le rejeu rend** : `ErreurTechnique`.
  - **Le type du résultat** doit être `definition.resultat`, sinon `ErreurTechnique`.
  - **La ligne du résultat** se relit par `commeLire.parUuid(type, uuid)`, et par rien d'autre. Seule cette ligne se lit, projetée : une colonne masquée sort `null`. Si la session ne la voit pas, la réponse est `Introuvable`, dès la demande neuve, comme pour `{ reference }`.
  - **L'ordre des champs** est celui de la forme, à la demande neuve comme au rejeu.
  - **`valeurRendue`** garde les contrôles d'avant : les données, l'uuid dans un `'valeur'`, la référence relue dans la portée.
- `publier` passe `{ type, uuid }`, la ligne du résultat, à `champsDeLaForme`.
- En-tête, étape 6.

**Gestes sans jeton** : ils n'ont pas de forme et gardent le comportement d'avant. Tous les champs du résultat sortent, puis `__base.sortie.verifier` et la confirmation `confirmation(resultat publié, donnees)`. Le test existant « la réponse : ok, résultat sans session, rejoue, confirmation calculée sur le résultat publié » (`serveur.test.js`) le tient toujours.

### `maquette/demo/base/gestes/m01.js`

- `compte.creer` :
  - `reponse: { identifiant: 'valeur', role: 'valeur', nom: { colonne: 'name' }, etablissement: { reference: 'etablissements' } }` et `resultat: 'users'` ;
  - l'action et le rejeu ne rendent plus `nom` ;
  - la confirmation est `(reponse) => … reponse.nom …`.
- `administrateur.creer` :
  - `reponse: { identifiant: 'valeur', nom: { colonne: 'name' } }` et `resultat: 'users'` ;
  - l'action et le rejeu ne rendent plus `nom` ;
  - la confirmation est `(reponse) => …`.
- La colonne s'appelle bien `users.name` (`schema.js` : `name: { type: 'varchar', longueur: 255 }`).
- Le catalogue n'a pas d'autre geste à jeton : `jeton: '` n'apparaît que deux fois dans `gestes/`. `identifiant` (8 chiffres) et `role` (liste fermée) ne sont pas du texte tapé, et restent `'valeur'`.

### Documents

- `PLAN-BASE-DANS-LE-NAVIGATEUR.md`, 1.9 :
  - le bloc de déclaration (exemple `client_nom: { colonne: 'client_nom' }`, `resultat`, `confirmation(reponse)`) ;
  - la puce `reponse`, avec ses trois sortes ;
  - la **convention** : un texte libre tapé ne sort jamais dans un champ `'valeur'`, mais par `{ colonne }` ou relu par `{ reference }`. Elle se vérifie à la revue, car le serveur ne reconnaît pas un texte tapé ;
  - la puce de la confirmation ;
  - l'étape 6 ;
  - au rejeu, la colonne se lit sur la ligne telle qu'elle est alors.
- 1.2 : la ligne de `base/gestes.js` du tableau des fichiers nomme la forme de la réponse et la table du résultat. Hors de 1.9, aucun texte du plan ne décrivait encore deux sortes de champs ni l'ancienne confirmation d'un geste à jeton (recherche faite). Les sections datées de `MODULE-1.md` qui le disent sont un journal, laissé tel quel.
- `en-cours/MODULE-1.md` : la sous-liste « Corrections » se place après le paragraphe « Régression relevée par le coordinateur… », que je n'ai pas touché, et avant « ### Fin du module ».

## 2. Tests ajoutés (5, `maquette/tests/base/jetons.test.js`)

1. « un nom qui porte un uuid crée le compte, par compte.creer (propriétaire, responsable) et par administrateur.creer ; la réponse rejouée est la réponse neuve, nom compris, dans le même ordre ; la confirmation porte le nom ».
   - Cinq noms : l'uuid exact, en majuscules, au milieu d'un texte, l'uuid de vendA2 (invisible de R@A1) et celui de vendB1 (une autre société), en majuscules dans un texte. Trois auteurs : P@societe `compte.creer`, R@A1 `compte.creer`, P@societe `administrateur.creer`.
   - Pour chacun :
     - la demande neuve passe, avec les clés dans l'ordre de la forme ;
     - le compte porte le nom tapé, et la confirmation porte `{ nom, identifiant }`, son texte compris ;
     - la réponse rejouée est la réponse neuve en `JSON.stringify`, donc dans le même ordre ;
     - rien n'est écrit au rejeu, aucun compteur n'avance, et la console reste vide.
   - Le succès ne dépend pas de l'existence de la ligne que l'uuid désigne : aucun oracle.
2. « rejeu d'un compte au nom qui porte un uuid, que l'auteur ne voit plus : introuvable… ».
   - R@A1 crée un vendeur nommé `Jean <uuid de vendA2> …`. Le propriétaire le nomme responsable, ou le fait administrateur.
   - Le rejeu de R@A1 rend `page.introuvable`, sans le nom, l'uuid de vendA2, l'identifiant ni l'uuid du compte. Rien n'est écrit, et la console reste vide.
3. « { colonne } : une colonne « vue de l'équipe » sort comme Lire la montre… ».
   - Le geste d'essai lit `name` et `mot_de_passe_est_l_identifiant` sur vendA1, le seul compte à `true`. Le test vérifie que les auteurs sont à `false`.
   - Valeur `true` pour P@societe, P@A1, R@A1 et V@A1 (le compte lui-même). Valeur `null` pour AT@societe, AT@A1, AS@societe et AS@A1. C'est d'abord vérifié contre `Lire`, puis à la demande neuve et au rejeu (même JSON).
   - La confirmation est appelée une fois par réponse, avec un seul argument, gelé. Ses clés sont exactement `type, uuid, nom, provisoire` (ni `id` ni données), et l'argument égale la réponse.
4. « { colonne } : seule la ligne du résultat se lit… ».
   - Une ligne de résultat invisible (vendA2 pour R@A1) rend `page.introuvable` dès la demande neuve, sans « Valentin » ni l'uuid. Rien n'est écrit, aucune trace.
   - Trois cas donnent `refus.base.structure`, avec le message exact, rien d'écrit et le jeton libre :
     - l'action rend `nom` ;
     - l'action rend `nom: null` ;
     - un résultat `etablissements` au lieu de `users`.
   - Au rejeu, les deux premiers cas sont refusés, avec le message exact et rien d'écrit.
5. « { colonne } : … se refusent à la déclaration » : 27 refus, chacun avec son message, et le geste n'entre pas au catalogue.
   - Colonnes : `id`, `uuid`, `societe_id`, `compte_id`, `cree_par`, `statut_change_par`, `password`, `jeton_acces_redonne`, une colonne inexistante, `nom` et `est_etablissement_principal` sur `users`, `name` sur `etablissements`, `avant_la_nomination` et `nomme_par` sur `affectations`, `Name`, `12`, `null`.
   - `resultat` : absent, `null`, sans `{ colonne }`, sans jeton, une table sans politique (`charges`, trouvée dans le schéma), `identifiants`, `actions_traitees`, une table inconnue.
   - Sorte à clé en plus : `{ colonne, aussi }` et `{ colonne, reference }`.
   - Ce qui se déclare :
     - `name` et `mot_de_passe_est_l_identifiant` sur `users`, la forme gardée étant copiée et gelée ;
     - `est_etablissement_principal` (« vue de la société ») et `nom` sur `etablissements` ;
     - une forme sans `{ colonne }`, avec `resultat` à `null`.

## 3. Test existant changé

- `jetons.test.js`, « E2 : chaque geste à jeton du catalogue déclare la forme de sa réponse, et aucun autre » attend maintenant `nom: { colonne: 'name' }` et `resultat: 'users'` pour les deux gestes.
  - Règle : la décision du coordinateur. Un texte libre tapé ne sort jamais dans un champ `'valeur'` ; il sort par `{ colonne }`, lu par le serveur.
- Aucun test existant n'attendait le refus d'un nom au format uuid : je l'ai vérifié par recherche dans `tests/`, et le rapport précédent le disait déjà. Aucun ne passe donc du refus au succès.
- Aucun autre test ni aucune aide de test ne change.

## 4. Mutations : 24 sur 24 tuées

Lancées contre toute la suite de la base. Sortie : `sorties/mutations-colonne.txt`.

| Mutant | Tué par |
|---|---|
| COL-a1 : la colonne lue brute dans la transaction (`tx.lire(table, { uuid })`) au lieu de `Lire` | test 3 (AT lit `true`), test 4 |
| COL-a2 : la colonne lue par le lecteur de la portée, sans la projection | test 3 |
| COL-b : la colonne lue sur une autre ligne que celle du résultat | tests 1, 2, 3, 4 |
| COL-c : la confirmation d'un geste à jeton construite sur le résultat brut | test 1, test 3, matrice et scénarios de `gestes.test.js` (11 tests) |
| COL-c2 : la confirmation d'un geste à jeton reçoit aussi les données | test 3 |
| COL-d : le contrôle des uuid des champs `'valeur'` retiré | « E2 (sonde c02, cas b) » |
| COL-e1 : le rejeu de `compte.creer` rend lui-même `nom` | 21 tests (rejeux, test 1) |
| COL-e2 : le rejeu de `administrateur.creer` rend lui-même `nom` | 3 tests, dont le test 1 |
| COL-e3 : l'action de `compte.creer` rend elle-même `nom` | 50 tests |
| COL-f : un champ `{ colonne }` rendu par l'action ou le rejeu est accepté, et ignoré | test 4 |
| COL-f2 : ce champ rendu sort à la place de la colonne lue | test 4 |
| COL-g : un résultat d'une autre table que `resultat` passe | test 4 |
| COL-h : une ligne du résultat invisible donne des colonnes vides au lieu d'`Introuvable` | test 4 |
| COL-i : la déclaration accepte une référence (`cree_par`) | test 5 |
| COL-i2 : la déclaration accepte un json à références | test 5 |
| COL-i3 : la déclaration accepte une colonne de type uuid (`uuid`) | test 5 |
| COL-i4 : la déclaration lit le schéma au lieu de la projection (colonne secrète acceptée) | test 5 |
| COL-i5 : la déclaration refuse une colonne « vue de l'équipe » | tests 3 et 5 |
| COL-j : la déclaration accepte une table sans politique | test 5 |
| COL-k : `{ colonne }` sans `resultat` se déclare | test 5 |
| COL-l : `resultat` sans `{ colonne }` se déclare | test 5 |
| COL-m : la forme gardée ne copie ni ne gèle `{ colonne }` | test 5 |
| COL-n : le résultat suit l'ordre de l'action, la colonne lue venant en dernier | test 1 |
| COL-o : retour à `nom: 'valeur'` (le nom rendu par l'action et le rejeu) | test E2 du catalogue, tests 1 et 2 |

Les mutations (a) à (e) demandées sont COL-a1/a2, COL-b, COL-c, COL-d et COL-e1/e2. Après le lot, `git status` ne montre que les fichiers de ce travail, et les chaînes d'origine sont toutes de nouveau présentes.

## 5. Sondes relancées (`node <sonde> …/maquette-et-cahier/maquette`)

| Sonde | Résultat | Sortie |
|---|---|---|
| `correction-du-controle/sondes/nom-au-format-uuid.js` | **0 écart**. Les trois noms donnent `ok` pour `compte.creer` et pour `administrateur.creer`. Avant : `refus.base.structure` pour les deux noms qui portent un uuid. | `sorties/nom-au-format-uuid.txt` |
| `troisieme-controle/sondes/t01-rejeu-matrice.js` | 0 écart | `sorties/t01-rejeu-matrice.txt` |
| `troisieme-controle/sondes/t04-balayage-uuid.js` | 0 écart | `sorties/t04-balayage-uuid.txt` |
| `controle-correctif/sondes/c01-lecture-seule.js` | 0 écart | `sorties/c01-lecture-seule.txt` |
| `controle-correctif/sondes/c02-forme-de-la-reponse.js` | 1 écart, attendu (détail ci-dessous) | `sorties/c02-forme-de-la-reponse.txt` |
| `controle-correctif/sondes/c07-vue-de-l-equipe.js` | 0 écart | `sorties/c07-vue-de-l-equipe.txt` |

Détail de c02 :

- **a** : 5 OK. La réponse rejouée est la réponse neuve en `JSON.stringify`, clés dans le même ordre (`type, uuid, identifiant, role, nom, etablissement` ; `type, uuid, identifiant, nom`).
- **b, variante uuid** : OK, le rejeu est refusé.
- **b, variante « nom »** : écart, comme avant.
  - Son geste d'essai déclare `nom_autre: 'valeur'`. Son rejeu y met le nom de vendA2, une autre ligne, invisible de R@A1 : « Valentin Vend » sort.
  - C'est exactement ce que la nouvelle convention interdit : un texte libre tapé, d'une autre ligne, dans un `'valeur'`. Le serveur ne peut pas le reconnaître, car ce n'est pas un uuid.
  - Avec `{ colonne: 'name' }`, ce geste ne pourrait lire que la ligne de son résultat. Avec `{ reference: 'users' }`, il rendrait `page.introuvable` (tests 3 et 4, mutation COL-b).
- **c** : OK.
- **d** : 4 OK.

## 6. Compteurs et constructions

- Tests de la base (`node --test 'tests/base/*.test.js'`) : **2454 avant, 2459 après**, 0 échec (`sorties/tests-base-avant.txt`, `sorties/tests-base-apres.txt`). `jetons.test.js` passe de 59 à 64 tests.
- `python3 -B maquette/demo/build.py` et `--publique` : code 0. Les deux pages sont reconstruites sur l'état final (`sorties/build.txt`).
- `bash maquette/run-all.sh` : « == TOUT EST VERT », en 6 min 22 s, avec `# fail 0` aux tests Node et 0 échec à chaque étape des écrans (`sorties/run-all.txt`).
- Après la dernière retouche du plan, la vérification (`python3 -B maquette/outils/verifier.py`) rend le code 0, et les deux pages se reconstruisent octet pour octet identiques (`sorties/verifier-final.txt`).
- `maquette/outils/__pycache__/` : absent (aucune course n'en a créé ; vérifié après `run-all.sh` et après une reconstruction de contrôle, dont les deux pages sortent octet pour octet identiques).

## 7. Fichiers modifiés (liste exacte, tous sous `maquette-et-cahier/`)

- `maquette/demo/base/lire.js` : `SORTES_D_UNE_VALEUR_DE_LA_LIGNE`, `valeurDeLaLigne`, export.
- `maquette/demo/base/gestes.js` :
  - `CHAMPS`, `sorteA`, `tableDuResultat`, `formeDeLaReponse` ;
  - dans `declarer` : `resultat`, et la définition gelée ;
  - l'en-tête.
- `maquette/demo/base/serveur.js` :
  - `executer`, `lecturesDeLaReponse`, `repondre` ;
  - `estUneColonne`, `valeurRendue`, `ligneCommeLire`, `champsDeLaForme`, `publier` ;
  - l'en-tête, étape 6.
- `maquette/demo/base/gestes/m01.js` : `compte.creer` et `administrateur.creer`.
- `maquette/tests/base/jetons.test.js` : 5 tests ajoutés, 1 test changé.
- `maquette/piliqi-demo.html`, `maquette/piliqi-demo-publique.html` : reconstruites.
- `PLAN-BASE-DANS-LE-NAVIGATEUR.md` : 1.9, et la ligne de `base/gestes.js` dans le tableau des fichiers de 1.2 (« forme de la réponse et table du résultat »).
- `en-cours/MODULE-1.md` : sous-liste « Corrections », ajoutée après le paragraphe non commité du coordinateur, que je n'ai pas touché.

Hors du dépôt : ce rapport, `muter.py`, `mutations-colonne.json` et `sorties/`, tous sous `/tmp/claude-0/s/776445562285/scratchpad/correction-colonne/`.

Non touchés : `CLAUDE.md`, `.claude/rules/`, `en-cours/images-module-1/`, `en-cours/images-module-1-premiere-proposition/`, `cahier/`, les sondes. Aucun commit, aucun envoi, ni `git clean`, `checkout` ou `stash`.

## 8. Ce qui est prouvé, et ce qui n'est que lu

**Prouvé** (tests du dépôt, mutation tuée ou sonde exécutée) :
- un nom qui porte un uuid crée le compte par les deux gestes, et la réponse rejouée est la neuve, nom compris et dans le même ordre, quand la ligne n'a pas changé entre les deux demandes (voir § 9, point 4) ;
- la colonne se lit par `Lire` et non brute (COL-a1, COL-a2), sur la seule ligne du résultat (COL-b) ;
- la colonne masquée sort `null` aux administrateurs et sa valeur aux lecteurs que la règle nomme ;
- la confirmation ne voit que la réponse mise en forme (COL-c, COL-c2) ;
- le contrôle des uuid des `'valeur'` reste en place (COL-d) ;
- l'action ou le rejeu qui rend `nom` est refusé (COL-e1 à e3, COL-f, COL-f2) ;
- chaque refus de déclaration est tenu (COL-i à COL-m) ;
- la sonde `nom-au-format-uuid` passe.

**Seulement lu** :
- Le catalogue n'a pas d'autre geste à jeton que ces deux-là, et aucune confirmation de geste à jeton ne lisait `donnees`. Lu dans `gestes/m01.js` ; les tests de catalogue (« chaque geste à jeton… a ses scénarios ») le confirment.
- Aucun écran (`demo/app-*.js`) n'appelle encore `compte.creer` ni `administrateur.creer` (recherche dans `demo/*.js`). La réponse garde de toute façon `nom`.
- Tout `*_id`, `id` et toute référence se refusent par leur sorte de projection, et non par leur nom. C'est raisonné sur `projectionDe` (une colonne `*_id` y est toujours `reference`, `polymorphe` ou omise ; `id`, une désignation ou omise). Les tests de refus l'éprouvent sur `users` et `affectations`, pas sur chaque table.
- À une demande neuve, une ligne de résultat invisible rend `Introuvable` seulement quand la forme lit une colonne. Sans `{ colonne }`, le comportement d'avant reste : la ligne du résultat d'une demande neuve ne se relit pas dans la portée. C'est hors de ce travail : aucun geste du module 1 ne rend une ligne invisible de son auteur.

## 9. Questions et résidus

1. **La convention ne s'applique pas d'elle-même.** Un champ `'valeur'` qui porte un texte tapé (sans uuid), ou le texte d'une autre ligne, passe toujours ; c'est l'écart de c02, b, variante « nom ».
   - Recommandation : relire chaque forme déclarée à la revue de chaque module. Un contrôle statique (C9) qui suivrait l'origine d'une valeur serait heuristique.
2. **La question à l'éditeur** du contrôle précédent (« un nom de compte saisi au format uuid ») est tranchée par la décision du coordinateur. La ligne « Question à l'éditeur » de la section commitée « Contrôle du correctif » de `MODULE-1.md` reste telle quelle ; la sous-liste « Corrections » dit la décision appliquée.
   - Recommandation : retirer cette ligne au prochain commit, ou la marquer « tranchée ».
3. **Le résidu du § 12 du rapport précédent reste ouvert.** Une confirmation peut garder par fermeture la transaction que la cible a reçue, et la lire au rejeu. Elle ne reçoit plus que la réponse mise en forme, mais une fermeture échappe à ce contrôle. Aucun geste du module 1 ne le fait.
4. **Au rejeu, `{ colonne }` lit la ligne telle qu'elle est au moment du rejeu**, comme la décision le demande (« la ligne telle que `Lire` la relit »), et non la valeur de la demande neuve.
   - Un nom changé entre les deux demandes sort changé au rejeu. `mot_de_passe_est_l_identifiant` aussi, s'il bascule quand le mot de passe change.
   - Les tests prouvent l'égalité de la réponse rejouée et de la neuve seulement quand la ligne n'a pas changé. Le cas d'une ligne changée est lu, non testé.
   - Je l'ai écrit dans le plan (1.9) et dans `MODULE-1.md`.
   - Si l'éditeur veut au rejeu la valeur de la demande neuve, elle devrait se garder dans la trace du jeton. Ce serait un autre choix que la décision appliquée ici.
