# Correction du contrôle du correctif 53bc2739 : isolation de la maquette (08/12/2026)

Copie de travail : `/tmp/claude-0/s/776445562285/scratchpad/maquette`, branche `claude/sauvegarde-maquette-cahier`, tête `53bc2739`. Rien n'est commité ni poussé. Les chemins sont relatifs à `maquette-et-cahier/`.

Rapport qui motive ce travail : `/tmp/claude-0/s/776445562285/scratchpad/controle-correctif/rapport.md`, § 3.1, 3.2, 3.4 et 5.2.

Sorties : `/tmp/claude-0/s/776445562285/scratchpad/correction-du-controle/sorties/`. Mutations : `/tmp/claude-0/s/776445562285/scratchpad/correction-du-controle/mutations-correction.json`, lancées par `/tmp/claude-0/s/776445562285/scratchpad/correction-du-controle/muter.py`. Cet outil accepte plusieurs changements par mutation, pour annuler d'un coup une correction en deux couches ; il remet chaque fichier octet pour octet, jamais par git.

## Verdict

- Les quatre points demandés sont faits, chacun avec ses tests.
- Chaque correction, annulée, fait échouer au moins un test du dépôt. O1, O2 et O4 sont tués.
- Mutations : 14 lancées, 14 tuées.
- Tests de la base : 2447 avant, 2454 après, tous verts.
- `run-all.sh` : « TOUT EST VERT ».
- Sondes : c01 et t01 à 0 écart ; c02 b (variante uuid) et c02 c refusés.
- **Une question à l'éditeur** (§ 2.2) : un nom de compte saisi au format uuid rend désormais `refus.base.structure`.

## 1. Clés symbole dans une réponse (§ 3.2 du contrôle)

**Changements**

- `maquette/demo/base/serveur.js`, `publier` : un résultat qui porte une clé symbole au premier niveau est refusé, avant la déstructuration.
  - Message : `<geste> : le résultat porte une clé symbole, que la forme de la réponse ne lirait pas` (motif `gestes`).
  - Il vaut à la demande neuve comme au rejeu, avec ou sans jeton : le reste `{ type, id, session, ...autres }` recopiait la clé symbole, et `champsDeLaForme` ne la voyait pas.
- `maquette/demo/base/lire.js`, `__base.sortie.verifier` : à chaque objet et à chaque liste parcourus, une clé symbole propre, énumérable ou non, est refusée.
  - Message : `<où> : la clé symbole <chemin>[Symbol(…)] ne sort jamais de la base (aucune vérification ne la verrait)` (motif `sortie`).
  - Elle vaut pour tout ce que `verifier` contrôle : le résultat publié (`publier`), la réponse entière, confirmation comprise (`repondre`), le refus (`reponseDeRefus`), `Lire` et les lectures permises (LP-01, LP-16). Elle couvre donc les gestes sans jeton.
- Plus bas que le premier niveau d'un champ `'valeur'`, `donneesSeules` refusait déjà une clé symbole (« n'est pas une valeur de données ») ; un champ `{ reference }` est un texte.
- Les deux couches ont chacune leur message, et chaque test les vérifie : retirer une couche fait échouer un test, même quand l'autre attrape encore le cas.

**Tests ajoutés**

- `tests/base/jetons.test.js`, « E2 (sonde c02, cas c) : une clé symbole du résultat d'un geste à jeton ne sort jamais, à la demande neuve comme au rejeu, à aucune profondeur… ».
  - Le cas c de c02 est porté : le rejeu met `Symbol.for('piliqi.essai.autre')` → uuid de vendA2. La réponse brute de la page (`page.serveur`, ce que lirait un écran) n'a pas de résultat ni de clé symbole, et ne contient pas l'uuid ; rien n'est écrit.
  - À la demande neuve : un symbole au premier niveau, avec ou sans champ de la forme ; un symbole dans un champ `'valeur'`, énumérable ou non, en profondeur. Chacun rend `refus.base.structure`, n'écrit rien, laisse le jeton libre, avec le message attendu.
- `tests/base/serveur.test.js`, « une clé symbole ne sort jamais, même d'un geste sans jeton… ».
  - Cinq gestes sans jeton qui écrivent avant de rendre : symbole au premier niveau, plus bas, sur une liste, non énumérable, et dans les paramètres de la confirmation. Chacun rend `refus.base.structure`, rien n'est écrit (photo et téléphone inchangés), et la console reçoit le message et le motif exacts de la couche qui l'arrête.
  - `__base.sortie.verifier` appelée directement : un symbole au premier niveau, un symbole sur une liste imbriquée (messages exacts) ; une valeur sans symbole passe telle quelle.

## 2. Un uuid dans un champ `'valeur'` (§ 3.1 du contrôle)

### 2.1 Le contrôle

**Changements** (`maquette/demo/base/serveur.js`)

- `UUID_DANS_UN_TEXTE` : `/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/iu`.
- `porteUnUuid(valeur)` : vrai quand des données portent un uuid, dans un texte ou dans une clé, à toute profondeur.
- `champsDeLaForme` : dans la branche `'valeur'`, après `donneesSeules` (qui garantit l'absence de cycle), un uuid lève `ErreurTechnique` : `<geste> : le champ <champ> de la réponse porte un uuid, que jamais un champ 'valeur' ne porte : une ligne se désigne par { reference }` (motif `gestes`). Le message ne cite jamais l'uuid.
- Le contrôle ne va que dans la branche `'valeur'` : la cible porte légitimement des lignes et leurs uuid, et `donneesSeules` n'est pas touché.

**Deux choix, au-delà de la lettre de la demande** (« un texte au format uuid »)

- **Majuscules comprises** : PostgreSQL lit `8002D5D0-…` comme le même uuid ; un écran n'aurait qu'à le remettre en minuscules.
- **Un uuid au milieu d'un texte** (`voir 8002d5d0-….`), et dans une clé : un simple préfixe passait autrement le contrôle d'un texte qui *est* un uuid.
- Ce qui n'est pas attrapé, et ne peut pas l'être par un motif : un uuid encodé autrement (sans tirets, en base 64, découpé). Le contrôle arrête la forme naturelle ; l'origine d'une valeur reste un point de revue (voir § 7, la variante « nom » de c02, et § 12).

**Tests ajoutés**

- `tests/base/jetons.test.js`, « E2 (sonde c02, cas b) : un champ 'valeur' ne porte jamais un uuid, ni dans un texte ni dans une clé, à aucune profondeur, en minuscules comme en majuscules… ».
  - Le cas b de c02 (variante uuid) est porté : au rejeu, `autre` reçoit l'uuid de vendA2, invisible de R@A1. Réponse `refus.base.structure`, sans l'uuid, avec le message exact, rien d'écrit.
  - À la demande neuve, sept formes, chacune refusée sans rien écrire, jeton libre : l'uuid invisible ; l'uuid d'un compte que l'auteur voit (une ligne se désigne par `{ reference }`, même visible) ; en majuscules ; au milieu d'un texte ; en profondeur dans une liste et un objet ; en clé ; en clé en majuscules dans une liste.
  - Des valeurs sans uuid passent, à la demande neuve comme au rejeu : identifiant à 8 chiffres, empreinte hexadécimale de 64 caractères, code, `2031-0001`, `0000-0000-0000`, nombre, booléen, null, liste.

### 2.2 Les valeurs rendues par `compte.creer` et `administrateur.creer`

- **`identifiant` n'a jamais ce format.** `tirerIdentifiant` (`gestes.js`) le tire par `String(10000000 + n % 90000000)` : 8 chiffres. La base le garantit aussi : `identifiants.identifiant` est un `char(8)` avec le contrôle `identifiants_forme`, `identifiant ~ '^[1-9][0-9]{7}$'`. Au rejeu, il est relu dans cette table (`identifiantDuRejeu`).
- **`role` non plus** : `C.ROLES_D_ETABLISSEMENT` (responsable, vendeur, observateur) à la création ; au rejeu, `roleDuRejeu` rend ce rôle ou `role_societe` (une liste fermée).
- **`etablissement`** est une `{ reference }`, hors de ce contrôle.
- **`nom`, si.** Il passe par `O.texteObligatoire(donnees.nom, 255, …)`, qui accepte tout texte de 1 à 255 caractères. Aucun geste du module 1 ne renomme un compte ensuite.
  - Sonde jetable `/tmp/claude-0/s/776445562285/scratchpad/correction-du-controle/sondes/nom-au-format-uuid.js` (hors du dépôt, aucun test ne fige ce refus) :

    | Nom saisi | Avec le point 2 | Point 2 annulé |
    |---|---|---|
    | `8002d5d0-139b-4a4f-aee4-14c44c1aa768` | `refus.base.structure` (les deux gestes) | ok |
    | `Jean 8002D5D0-139B-4A4F-AEE4-14C44C1AA768` | `refus.base.structure` (les deux gestes) | ok |
    | `Jean Dupont` | ok | ok |

  - Rien n'est écrit, et le refus dit vrai (« Rien n'a été modifié »). Mais c'est une erreur technique en réponse à une saisie que rien n'interdit, alors que la règle veut « jamais en erreur technique » pour une erreur métier.

**Question à l'éditeur (décision de produit, non tranchée ici)** : un nom de compte au format uuid, ou qui en contient un.
- **Recommandation** : un refus de saisie métier, en français, à la création du compte, par exemple « Le nom ne peut pas contenir un identifiant technique. ». Il se place dans l'action, avec `nom_obligatoire`, et passe par le catalogue des messages.
- **Autre voie, technique** : une troisième sorte de la forme, `{ colonne: '<colonne de la ligne du résultat>' }`, que le serveur lirait lui-même sur la ligne relue dans la portée. Le nom sortirait alors sans contrôle de format, mais il faudrait refuser les colonnes secrètes et tenir les vues de la société et de l'équipe. C'est plus lourd, pour un cas rare.
- **À ne pas faire** : un refus qui dépendrait de l'existence de la ligne que l'uuid désigne. Ce serait un oracle d'existence entre sociétés.
- En attendant la décision, le code applique la règle décidée par le coordinateur, et le nom au format uuid rend `refus.base.structure`.

## 3. Un geste à jeton ne change jamais la session (§ 3.4 du contrôle)

**Changements**

- `maquette/demo/base/gestes.js`, `declarer` : `jeton !== null && definition.session === true` lève `GESTES : <nom> : un geste à jeton ne change jamais la session (son rejeu n'écrit rien, la session non plus)` (motif `gestes`).
- En-tête de `gestes.js`, puce `session`.

**Test ajouté** : `tests/base/jetons.test.js`, « un geste à jeton ne change jamais la session : session: true avec un jeton ne se déclare pas… ».
- `session: true` avec un jeton de société et avec un jeton d'établissement est refusé (message exact), et le geste n'entre pas au catalogue.
- Un geste à jeton avec `session: false`, et un geste de session sans jeton, se déclarent.
- Les gestes de session du catalogue sont exactement `connexion.demonstration`, `deconnexion` et `espace.ouvrir`, tous sans jeton.

## 4. Les tests qui manquaient (§ 5.2 du contrôle)

- **O4** : `tests/base/jetons.test.js`, « E3 (sonde c01, cas 7) : la réponse du rejeu, confirmation comprise, se calcule en lecture seule… ».
  - Le cas 7 de c01 est porté : la cible garde la transaction ; au rejeu, la confirmation écrit par elle.
  - Attendu : `refus.base.structure`, motif `lecture_seule`, aucune ligne écrite, aucun compteur avancé, téléphone inchangé. Le test vérifie que le rejeu, puis la confirmation, ont bien tourné.
- **O2** : `tests/base/session.test.js`, « N2 (contrôle du correctif, O2) : un autre onglet ferme la session d'avant pendant l'écriture de la nouvelle… ».
  - C'est le scénario du contrôle, rejoué dans deux onglets sur le même faux IndexedDB, sans canal : le propriétaire suspend obsA1 ; l'onglet d'obsA1, qui ne l'a pas encore rattrapé, se connecte en vendA1. Le rattrapage applique la suspension dans la transaction du geste, juste avant la plume.
  - Pendant l'écriture, l'onglet lit obsA1 puis plus aucune session (`effacer()` pendant l'attente) ; la session de vendA1 est déjà dans le stockage.
  - Une fois validée, le stockage garde vendA1, qui se lit (`Session.courante()` et `__base.session.courante()`).
- **O1** : `tests/base/session.test.js`, « N2 (contrôle du correctif, O1) : une seconde écriture de la session pendant qu'une autre attend sa validation est refusée… ».
  - La file de l'onglet rend ce cas inatteignable. Une porte d'essai (`__base.serveur.brancherPorte`) prépare donc deux fois `connexion.demonstration` : la seconde sur un faux moteur, qui ne rouvre pas de transaction et mène tout droit à la plume.
  - Attendu : la seconde écriture lève `une écriture de la session attend déjà la validation de sa transaction` (motif `session`) ; la porte jette la première ; la réponse est `refus.base.structure`, la session d'avant (pA) revient, rien n'est écrit.
  - Sous O1, la seconde écriture passe et remplace l'attente ; le `jeter` de la première annule alors la seconde et remet dans le stockage la session de vendA2, celle d'un geste jeté.

## 5. Test existant changé, avec la règle qui l'impose

- `tests/base/serveur.test.js`, « les outils de l'action : lectures dans la portée, le compte connecté, l'empreinte et le jeton ».
  - Le jeton reçu par l'action (`uuidFictif(24)`, un uuid) sortait dans un champ `'valeur'`, `jeton_recu`, de la réponse : le point 2 le refuse.
  - Le jeton se relève désormais dans une variable du test, depuis l'action (`jetonRecu = outils.jeton`), et `jeton_recu` quitte la forme et la réponse. L'assertion est la même : `jetonRecu === uuidFictif(24)`. Les autres assertions ne changent pas.
  - Règle : un champ `'valeur'` ne porte jamais un uuid (décision du coordinateur, point 2).
- Aucun autre test existant ne change, ni aucune aide de test : l'O4 étend `gesteDEssai` par `{ ...gesteDEssai({…}), confirmation }`, sans toucher à l'aide.

## 6. Mutations

Lancées contre toute la suite de la base (`node --test tests/base/*.test.js`). Sorties : `sorties/mutations-o1-o2-o4.txt` et `sorties/mutations-correction.txt`.

| Mutant | Résultat | Tué par |
|---|---|---|
| O1 une seconde écriture de la session en attente est acceptée (contrôle) | TUÉ | « N2 (contrôle du correctif, O1)… » |
| O2 effacer pendant l'écriture efface le stockage (contrôle) | TUÉ | « N2 (contrôle du correctif, O2)… » |
| O4 la réponse du rejeu hors de la lecture seule (contrôle) | TUÉ | « E3 (sonde c01, cas 7)… » |
| P1-ANNUL point 1 annulé : ni `publier` ni `sortie.verifier` ne refusent une clé symbole | TUÉ | « E2 (sonde c02, cas c)… », « une clé symbole ne sort jamais… » |
| P1-M1 `publier` accepte une clé symbole au premier niveau | TUÉ | les deux mêmes (message de la couche) |
| P1-M2 `sortie.verifier` ne voit aucune clé symbole | TUÉ | « une clé symbole ne sort jamais… » |
| P1-M3 `sortie.verifier` ne regarde pas les clés symbole d'une liste | TUÉ | idem |
| P2-ANNUL point 2 annulé : un champ `'valeur'` porte un uuid | TUÉ | « E2 (sonde c02, cas b)… » |
| P2-M1 l'uuid en majuscules passe | TUÉ | idem |
| P2-M2 seul un texte qui est exactement un uuid est refusé | TUÉ | idem |
| P2-M3 les clés ne sont pas lues | TUÉ | idem |
| P2-M4 un seul niveau de profondeur | TUÉ | idem |
| P3-ANNUL point 3 annulé : un geste à jeton déclare `session: true` | TUÉ | « un geste à jeton ne change jamais la session… » |
| P3-M1 seul le jeton d'établissement est refusé avec `session: true` | TUÉ | idem |

Après chaque lot, `git status` ne montre que les fichiers de ce travail : chaque fichier muté est remis.

## 7. Sondes relancées

| Sonde | Résultat | Sortie |
|---|---|---|
| `c01-lecture-seule.js` | 0 écart (le cas 7 : rejeu refusé, rien d'écrit) | `sorties/c01.txt` |
| `c02-forme-de-la-reponse.js` | a : 5 OK ; **b uuid : OK, refusé** (`refus.base.structure`) ; **c : OK, refusé** (aucune clé symbole) ; d : 4 OK. **1 écart attendu** : b, variante « nom » (`nom_autre: 'Valentin Vend'` sort au rejeu par un champ `'valeur'`). Ce n'est pas un uuid ; c'est le risque de revue déjà noté, que ce travail ne ferme pas. | `sorties/c02.txt` |
| `t01-rejeu-matrice.js` | 0 écart | `sorties/t01.txt` |

## 8. Compteurs

- Tests de la base (`node --test 'tests/base/*.test.js'`) : **2447 avant, 2454 après** (7 tests ajoutés), 0 échec (`sorties/tests-base-avant.txt`, `sorties/tests-base-apres.txt`).
- `bash maquette/run-all.sh` : « TOUT EST VERT » (`sorties/run-all.txt`).
- `python3 -B maquette/demo/build.py` et `--publique` : passent ; les deux pages sont reconstruites.

## 9. Fichiers modifiés (liste exacte)

- `maquette/demo/base/serveur.js` : `UUID_DANS_UN_TEXTE`, `porteUnUuid` (nouvelle), `champsDeLaForme`, `publier`, en-tête (étapes 6 et 9).
- `maquette/demo/base/lire.js` : `__base.sortie.verifier` (parcours réécrit : le test `null`/objet en tête, puis les symboles, puis liste ou clés) et son commentaire.
- `maquette/demo/base/gestes.js` : `declarer` (refus de `session: true` avec un jeton), en-tête (puces `session` et `reponse`).
- `maquette/tests/base/jetons.test.js` : 4 tests ajoutés.
- `maquette/tests/base/serveur.test.js` : 1 test ajouté, 1 test changé (§ 5).
- `maquette/tests/base/session.test.js` : 2 tests ajoutés.
- `maquette/piliqi-demo.html` et `maquette/piliqi-demo-publique.html` : reconstruites.
- `PLAN-BASE-DANS-LE-NAVIGATEUR.md`, 1.9 : la forme de la réponse (uuid dans `'valeur'`, clé symbole), la désignation d'une ligne, la réponse vérifiée, les gestes à jeton sans session.
- `en-cours/MODULE-1.md` : sous-liste « Corrections » à la fin de « Contrôle du correctif (08/12/2026) », avant « ### Fin du module ».

Hors du dépôt : ce rapport, `muter.py`, `mutations-correction.json`, `sondes/nom-au-format-uuid.js`, `sondes/sonde-sans-le-point-2.json` et `sorties/`, tous sous `/tmp/claude-0/s/776445562285/scratchpad/correction-du-controle/`.

Non touchés : `CLAUDE.md`, `.claude/rules/`, `en-cours/images-module-1/`, `en-cours/images-module-1-premiere-proposition/`. Aucun commit, aucun envoi, ni `git clean`, `checkout` ou `stash`. `maquette/outils/__pycache__/` : jamais créé (§ 11).

## 10. Ce qui est prouvé, et ce qui n'est que lu

**Prouvé** (test du dépôt, mutation tuée ou sonde exécutée) :
- les deux couches du refus des clés symbole, chacune seule (P1-M1, P1-M2, P1-M3), au rejeu et à la demande neuve, avec et sans jeton, confirmation comprise ; c02 c refusé ;
- le refus d'un uuid dans un champ `'valeur'`, en majuscules, dans un texte, en clé, en profondeur (P2-ANNUL à P2-M4) ; c02 b (uuid) refusé ;
- le refus de `session: true` avec un jeton (P3-ANNUL, P3-M1) ;
- O1, O2 et O4 tués par leur test ; c01 et t01 à 0 écart ;
- un nom au format uuid rend `refus.base.structure`, et passait avant (sonde jetable, avec et sans le point 2).

**Seulement lu** :
- l'identifiant ne prend jamais le format uuid : lu dans `tirerIdentifiant` et le contrôle `identifiants_forme` du schéma (aucun tirage n'a été énuméré) ;
- le rôle rendu ne prend jamais ce format : lu dans `C.ROLES_D_ETABLISSEMENT` et `roleDuRejeu` ;
- aucun geste du module 1 ne renomme un compte : lu dans `m01.js` (`name:` n'est écrit qu'à la création) ;
- aucune ligne de `Lire` ni des lectures permises ne porte de clé symbole : lu (lignes projetées, objets construits), et la suite entière passe avec le nouveau `sortie.verifier` ;
- l'inatteignabilité d'O1 par la file de l'onglet (le test passe par une porte d'essai) ;
- les formes d'uuid que le motif ne voit pas (sans tirets, encodé) : raisonné, non éprouvé.

## 11. État final du dépôt

- `run-all.sh` (6 min 28 s) : parcours 36/36, `publique.js` 52 OK (inchangé), contraste 36 OK, « TOUT EST VERT ».
- `maquette/outils/__pycache__/` : `run-all.sh` ne l'a pas créé (absent après la course), rien à supprimer.
- `git status --short` : les 10 fichiers du § 9, plus les deux dossiers non suivis d'avant (`en-cours/images-module-1/`, `en-cours/images-module-1-premiere-proposition/`), non touchés. Tête inchangée : `53bc2739`.

## 12. Constat préventif, hors du périmètre (seulement lu, rien corrigé)

- La confirmation d'un geste à jeton échappe à la forme de la réponse : seul `__base.sortie.verifier` la contrôle (clés `id`, `*_id`, colonnes secrètes et, désormais, clés symbole), sans liste blanche de champs ni contrôle d'uuid.
- Une confirmation qui garde, par fermeture, la transaction que la cible a reçue peut la lire au rejeu, car la lecture seule laisse lire. Elle pourrait ainsi mettre l'uuid ou le nom d'une ligne invisible dans ses `parametres`. C'est le même mécanisme de capture que le cas 7 de c01, en lecture au lieu d'écriture.
- Aucun geste du module 1 ne le fait : les confirmations de `compte.creer` et `administrateur.creer` ne lisent que le résultat publié (`resultat.role`, `resultat.nom`, `resultat.identifiant`).
- Il complète le § 3.1 du contrôle. À reprendre avec la forme `'valeur'`, dans tout module qui ajoute un geste à jeton avec une confirmation.
