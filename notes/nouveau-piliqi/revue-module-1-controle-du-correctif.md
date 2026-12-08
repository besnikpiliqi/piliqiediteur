# Contrôle du correctif 53bc2739 : isolation de la maquette (08/12/2026)

Objet : `git diff c14d34cf 53bc2739`, 54 fichiers, tous sous `maquette-et-cahier/`. Contrôle indépendant : je n'ai rien corrigé, rien commité, rien poussé.

Fichiers : ce rapport est `/tmp/claude-0/s/776445562285/scratchpad/controle-correctif/rapport.md`. Les sondes sont dans `/tmp/claude-0/s/776445562285/scratchpad/controle-correctif/sondes/` et leurs sorties dans `/tmp/claude-0/s/776445562285/scratchpad/controle-correctif/sorties/`. Les chemins `sondes/…` et `sorties/…` du rapport partent de `controle-correctif/`.

## Verdict

- **Aucune faille.** Aucune donnée d'une autre société, d'un autre établissement ou réservée à un autre rôle ne sort par un geste du module 1, dans aucune des sondes.
- **Aucune régression.**
  - 2447 tests de la base, tous verts (`sorties/tests-base.txt`).
  - `run-all.sh` : « TOUT EST VERT » (`sorties/run-all.txt`).
  - Les sondes du contrôle précédent sont relancées, en version d'origine et en version adaptée.
- **Points fermés.** E3, E2 (pour les références), N2 a et c, LP-01, le compteur et F4/C7 (pour les familles visées) sont fermés. E1 n'est fermé que pour les formes directes ; il reste des contournements, tous préventifs.
- **Aucun constat important.** Aucun correctif inopérant, aucune régression.
- **Mineur : 3 constats.**
  - Deux mutants du correctif survivent à toute la suite du dépôt : O4 (la réponse du rejeu hors de la lecture seule) et O2 (l'effacement pendant l'écriture en attente). Il leur manque un test.
  - Le garde « seconde écriture en attente » n'a pas de test (O1). Il n'est pas atteignable aujourd'hui.
- **Hors compte** : le quatrième mutant survivant, O10 (`donneesSeules` sans contrôle de cycle), est quasi équivalent ; il n'est compté dans aucune gravité (§ 5.2).
- **Préventif : 5 constats**, tous sans effet sur un geste existant. Les 3 premiers sont dans le code du diff :
  - E2 : un champ `'valeur'` ne contrôle pas l'origine de ce qu'il porte ;
  - E2 : un champ à clé symbole échappe à la forme (constat nouveau) ;
  - E1 : trois contournements simples de R1 et de C9 ;
  - un geste `session` à jeton n'est encadré par rien ;
  - C7 laisse passer le texte exécuté par le DOM (antérieur au diff).

## 1. Méthode

- **Copie de travail** : `git worktree add --detach …/controle-correctif/copie 53bc2739`. J'y ai fait tout le travail ; la copie principale n'a pas été touchée.
- **Tests du dépôt** :
  - `node --test 'tests/base/*.test.js'` : 2447 réussis, 0 échec ;
  - `bash maquette/run-all.sh` : TOUT EST VERT.
- **Sondes du contrôle précédent** : copiées dans `sondes/originales/`, et leurs versions adaptées par l'agent dans `sondes/adaptees/`. Chacune est relancée sur la copie (`sorties/orig-*.txt`, `sorties/adapt-*.txt`).
- **Mes sondes**, dans `sondes/`, avec leurs sorties dans `sorties/c0*.txt` :

  | Sonde | Ce qu'elle éprouve |
  |---|---|
  | `c01-lecture-seule.js` | Les chemins d'écriture pendant les contrôles, la cible et le rejeu |
  | `c02-forme-de-la-reponse.js` | La forme de la réponse, neuve et rejouée, les champs `'valeur'` et symbole, l'erreur de forme |
  | `c03-r1-c9.js` | Les contournements de R1 et de C9 |
  | `c04-session-navigateur.js` | La session dans Chromium, avec le vrai IndexedDB et un piège sur `put` |
  | `c05-c7-texte-par-le-dom.py` | Le code passé par le DOM, face à C7 |
  | `c06-mode-strict.js` | Le mode strict des pages construites à `c14d34cf` et à `53bc2739` |
  | `c07-vue-de-l-equipe.js` | LP-01 et Lire : l'attendu calculé d'après la règle sur les tables brutes, pour 57 couples (lecteur, compte) |

- **Mutations** : `sondes/muter.py`, la copie du muter de l'agent, avec la racine passée par `MAQUETTE`. L'original pointait en dur vers la copie principale, et je ne l'ai pas utilisé.
  - 21 mutants de l'agent : 20 tirés de `mutations-*.json`, plus CPT-M3.
  - 13 mutants à moi (`sondes/mutations-controle.json`).
  - Chacun est lancé contre toute la suite de la base, ou contre `publique.js` pour CPT-M3.

## 2. Tableau point par point

| Point | État | Gravité du reste | Preuve |
|---|---|---|---|
| **E3** : un rejeu n'écrit jamais. Les contrôles, la cible et la réponse du rejeu sont en lecture seule. | **Fermé** | — (un test manque : O4, mineur) | **c01** : 8 familles de chemins, 0 écart. Toute écriture au rejeu est refusée (`refus.base.structure`, motif `lecture_seule`), par la tx de la cible, par celle d'une action passée, par `numeroSuivant`, `auditer`, `tirer`, `uuid` ou `verrouiller`, par une confirmation qui écrit, ou par une autorisation par fonction. La photo de toutes les tables reste inchangée. Les lignes lues sont gelées (`TypeError`), et le moteur refuse la transaction imbriquée. **t02 adaptée** : 0 écart. **Mutants tués** : E3-M1, M4, M5, M6, O8, O9, O11. |
| **E2** : la réponse neuve et la réponse rejouée ont la même forme ; une référence se relit dans la portée. | **Fermé pour les références** | Préventif : un champ `'valeur'` et un champ à clé symbole (§ 3.1, 3.2) | **c02 a** : `compte.creer` (P@societe, P@A1, R@A1, un responsable de A2 par P) et `administrateur.creer` donnent les mêmes clés, dans le même ordre, avec les mêmes valeurs, `rejoue` mis à part. **c02 d** : une erreur de forme n'écrit rien. **t10 adaptée** : 0 écart. **Mutants tués** : E2-M3, M4, M5, O5, O12, O13. |
| **E1** : l'action ne contrôle pas son auteur. R1 opère à l'exécution, C9 sur le texte. | **Fermé pour les formes directes** | Préventif, mineur : 3 contournements (§ 3.3) | Formes directes arrêtées : t02 adaptée, mutants E1-M1, M4 et M6 tués. Contournements : **c03**, 4 écarts. |
| **N2 a** : la session écrite ne se lit pas avant la validation. | **Fermé** | — | **c04 b** (Chromium) : pendant l'écriture, seule la session d'avant se lit. **t05 adaptée** : 0 écart. **Mutants tués** : N2-M1, O3. |
| **N2 c** : aucune session d'un geste annulé ne reste ouverte. | **Fermé** | Résidu au rechargement, que l'agent accepte (son n° 5). Mineur : O2 et O1 sans test (§ 5.2). | **c04 a** : une exception après la plume, dans le gestionnaire d'IndexedDB, donne `refus.base.structure` ; la session d'avant se lit, et le geste de session suivant passe. **t05 adaptée, cas c** : `Session.courante()` = aucune. **Mutants tués** : N2-M2, M5. |
| **LP-01 et Lire** : `mot_de_passe_est_l_identifiant` | **Fermé** | — | **t09** : 0 écart. **c07** : 0 écart sur 57 couples, avant et après un changement d'état. LP-01 : seul le propriétaire lit l'état. Un responsable suspendu, puis retiré, ne lit rien. Le mémo ne passe pas d'un appel à l'autre. Ni le filtre, ni `ou`, ni `compter` ne servent d'oracle. **Mutants tués** : LP01-M1, M3, M6, O6, O7. |
| **Compteur** `__appelsServeur` | **Fermé** | — | **t06** et **t06b** : 0 écart. `__piliqi` n'existe que sur la page de travail en `?test=1`. Les clés publiques du serveur des écrans se réduisent à `["appels"]`. **`publique.js`** : 52 OK. **Mutants tués** : CPT-M1, M2, M3. |
| **F4/C7** : `eval`, `import(`, `this`, `'use strict'` | **Fermé pour les familles visées** | Préventif, antérieur au diff : le texte par le DOM (§ 9) | **t08 adaptée** : les 25 contournements sont vus ; Lire (permis) passe. **t08b adaptée** : `this` vaut undefined, `atteint:false`. **Mutants tués** : C7-M1, M4. |
| **t01** : le rejeu suit ce que l'auteur voit | Tient | — | 0 écart, dont l'identifiant au rejeu (« à qui pourrait encore le voir par cette création ») |
| t03, t04, t07 | Tiennent | — | 0 écart chacune |

## 3. Écarts trouvés, avec leur scénario exact (aucune faille)

### 3.1 E2 : un champ `'valeur'` porte une donnée hors de la portée (préventif, dans le diff)

- **Scénario (c02 b)**.
  1. Un geste d'essai à jeton déclare `reponse: { type: 'valeur', uuid: {reference:'users'}, autre: 'valeur' }`.
  2. R@A1 le fait une première fois.
  3. Au rejeu, `rejouer` met dans `autre` l'uuid de vendA2 (`8002d5d0-…`), que R@A1 ne voit pas, ou son nom « Valentin Vend ».
  4. Le serveur publie : `{"ok":true,"resultat":{…,"autre":"8002d5d0-139b-4a4f-aee4-14c44c1aa768"},"rejoue":true}`.
- **Portée** : la forme `'valeur'` contrôle la nature de ce qu'elle porte (une donnée), pas son origine. L'agent le reconnaît (son résidu n° 3).
- **Aucun geste existant n'est touché.**
  - `compte.creer` (`m01.js`, ligne 419) déclare `{ identifiant: 'valeur', role: 'valeur', nom: 'valeur', etablissement: { reference: 'etablissements' } }`. Au rejeu, le nom est relu sur le compte créé, et l'établissement est une référence relue dans la portée.
  - `administrateur.creer` (ligne 1020) déclare `{ identifiant: 'valeur', nom: 'valeur' }`.
  - Pour les deux gestes, la réponse rejouée est identique à la neuve (c02 a), et l'identifiant au rejeu suit la règle (t01).

### 3.2 E2 : un champ à clé symbole échappe à la forme (préventif, dans le diff, constat nouveau)

- **Scénario (c02 c)**.
  1. Le `rejouer` d'un geste d'essai rend `{ type, uuid, [Symbol.for('piliqi.essai.autre')]: <uuid de vendA2> }`.
  2. `formeDeLaReponse` et `champsDeLaForme` parcourent la réponse par `Object.entries`, qui ignore les clés symbole.
  3. L'objet rest les copie, et `__base.sortie.verifier` ne les voit pas non plus.
  4. L'écran lit `resultat[Symbol.for('piliqi.essai.autre')]` et obtient `8002d5d0-139b-4a4f-aee4-14c44c1aa768`.
- **Ce qui le borne** : `donneesSeules` refuse déjà les symboles dans ce que rend la cible (le mutant O11 est tué). La faille n'existe que dans `publier`, pour un `action` ou un `rejouer` écrit ainsi. Aucun geste du module 1 ne le fait.

### 3.3 E1 : trois contournements de R1 et de C9 (préventif, mineur, dans le diff)

Les essais se font sur un faux `M99`, chargé dans la page puis lu par C9 (c03).

- **`essai.capture`**.
  - L'action appelle `tx.lire('autorisations_societe', filtre)`. Le filtre note le droit de l'auteur, puis rend `false`.
  - R1 ne voit aucune ligne rendue : il reste muet.
  - L'action lève ensuite `RefusMetier('refus.autorisation')` d'après la note.
  - Résultat : la première demande passe (« ok ») ; le droit est retiré ; le rejeu répond « ok » ; une demande neuve est refusée (`refus.autorisation`).
- **`essai.ou`** : le même, par `outils.lire.ou`, avec le même résultat.
- **`essai.portee`**.
  - L'action appelle `outils.lire.parUuid('etablissements', …)`, qui rend null hors de la portée, puis lève `Introuvable`.
  - La table `etablissements` n'est pas une table de droits, donc R1 ne la regarde pas.
  - Résultat : la portée de l'auteur passe de {A1} à {A2} ; le rejeu répond « ok » ; une demande neuve donne `page.introuvable`.
- **C9 sur `m99.js`** : `[]`. Aucune de ces trois formes n'appelle `RefusAutorisation`, `droits.*`, `comptes.*` avec `auteur`, `moi` ou `outils.moi`, ni `Session.` ou `Autorisations.`.
- **Effet** : le rejeu ne contrôle plus l'auteur, et donne une réponse qu'une demande neuve n'aurait pas eue. Aucune donnée ne sort : la réponse vaut « ok », et l'écriture faite à la première demande reste légitime.
- **Aucun geste du module 1 n'est touché.** Les seuls gestes à jeton sont `compte.creer` et `administrateur.creer`.
  - Leurs `action` ne lisent ni par un filtre qui observe, ni par `ou` ou `compter`, ni par `parUuid` suivi d'`Introuvable`. Elles ne lèvent ni `RefusMetier('refus.autorisation')` ni `RefusAutorisation`.
  - Tous leurs contrôles de l'auteur sont dans la cible, qui se refait avant le rejeu (`exigerProprietaireOuResponsable`, `D.peut`, `verifierLesCasesDeLAuteur`, `exigerLeProprietaire`, `etablissementVise`, `porteeSaisie`).
  - Un relevé ciblé des corps le confirme (§ 8, « seulement lu »).
- **Ce que l'agent reconnaît** : le n° 1, « R1 ne voit que les lectures des tables de droits », couvre `essai.portee`. Le n° 2, « l'alias de `outils.moi` », est voisin. La capture par le filtre est une forme qu'il ne nomme pas.

### 3.4 Un geste `session` à jeton (préventif, lu, non éprouvé)

- `gestes.js` permet `session: true` avec un jeton. Le rejeu d'un tel geste rendrait `session` hors de la forme, et la plume l'écrirait.
- Aucun geste à jeton n'a `session` aujourd'hui : seuls `connexion.demonstration`, `espace.ouvrir` et `deconnexion` l'ont, et ils sont sans jeton.
- Voir « À reprendre plus tard ».

## 4. Réponses aux questions du point 2

### 4.1 Lecture seule (`tx.enLectureSeule`, `interfaceDe`, `ecrire`)

- **Les chemins éprouvés n'écrivent pas.** Je n'ai trouvé aucun chemin d'écriture qui échappe à l'enveloppe pendant les contrôles, la cible ou le rejeu (c01, 0 écart). Les chemins éprouvés :
  - `inserer`, `modifier`, `supprimer`, `vider`, `verrouiller`, `numeroSuivant`, `tirer`, `uuid` et `outils.auditer` lèvent avant d'agir, avec le motif `lecture_seule` (c01 cas 6). `vider` et `verrouiller` sont aussi couverts par O8 et O9, tués.
  - Une tx capturée par la cible, ou gardée d'une action passée, est refusée au rejeu (cas 1 et 2).
  - Les lignes de `tx.un` et `tx.lire`, ainsi que `outils.resultat`, les lignes de `outils.lire` et celles de `ecritsParLaDemande`, sont gelées : la modification en place lève `TypeError` (cas 3 et 4).
  - `__base.moteur().transaction` et `.appliquer` sont refusés pendant le geste (« une transaction est déjà ouverte : pas de transaction imbriquée », cas 5).
  - La confirmation du rejeu (`repondre`) est en lecture seule (cas 7), tout comme une autorisation par fonction (cas 8).
- **La trace du jeton** s'écrit à la demande neuve, hors de la lecture seule, avant `repondre`. Une erreur de forme jette toute la transaction, trace comprise (c02 d).
- **Ce qui est lu, sans sonde** : `enLectureSeule` est imbriquable et rend l'état d'avant dans un `finally`. Le test `moteur.test.js` (« la lecture reste ; l'écriture revient après, même imbriquée ») le tient, et O9 le touche.

### 4.2 Forme de la réponse (`reponse`, `champsDeLaForme`, `publier`)

- **La réponse neuve et la réponse rejouée sont identiques** pour les deux gestes existants : mêmes clés, dans le même ordre, avec les mêmes valeurs (c02 a).
- **Les champs `'valeur'` de `compte.creer` et `administrateur.creer` ne portent rien hors de la portée** : voir le § 3.1, dernier point. Le cas général n'est pas tenu (§ 3.1, préventif).
- **L'identifiant au rejeu suit la règle.** `identifiantDuRejeu` est inchangé par le diff : un administrateur lit par `ecritsParLaDemande`, les autres par `outils.lire.ici`. t01 le confirme sur toute la matrice, rétrogradation C5 comprise.
- **Une erreur de forme ne laisse aucun état incohérent (c02 d).**
  - À la demande neuve, rien n'est écrit et aucune trace ne reste. Le jeton reste libre : deux demandes au même jeton reçoivent la même réponse, `refus.base.structure`.
  - Le geste de session suivant passe, et la session de R tient.
  - Seul le compteur d'identité de `actions_traitees_de_la_societe` avance (13009 → 13011), comme une séquence PostgreSQL après un ROLLBACK. Ce n'est pas un défaut.

### 4.3 R1 et C9

- **Aucun refus à tort dans le module 1.** Toutes les actions existantes passent (2447 tests, t01). Le rapport de l'agent (n° 7) dit que R1 lève même quand la ligne de l'auteur est lue parmi d'autres : c'est voulu, et cela comptera plus tard (§ 9).
- **Les contournements simples passent** : voir le § 3.3 (préventif, mineur).
- **Ce que R1 vérifie** : il enveloppe `lire` et `un` de la tx, ainsi que `ici`, `un`, `parUuid`, `ou` et `compter` de `outils.lire`. Il refuse les lignes rendues qui sont celles de l'auteur, dans les trois tables de droits. Les mutants E1-M1 et E1-M4 sont tués.

### 4.4 Session (`enAttente`, marque `annulee`, `traiter`)

- **`enAttente` ne peut pas rester posé à demeure.** Tous les chemins sont lus, et le chemin critique est prouvé (c04 a, dans Chromium).
  - **Si `plume.remplacer` lève**, il n'a rien posé : `preparee.jeter()` est appelé, puis l'exception est relancée.
  - **Si l'écriture dans IndexedDB échoue après la plume**, l'abandon de la transaction déclenche `onabort`. `jeter()` appelle alors `preparee.jeter()` puis, dans un `finally`, `ecriture.annuler()`. Le `catch` de `traiter` appelle aussi `annuler`, qui ne compte qu'une fois.
  - **c04 a** : le piège lève dans `put`, après la plume. La réponse est `refus.base.structure`, la session d'avant se lit, et le geste de session suivant passe.
  - **Si `preparee.valider()` levait dans `oncomplete`**, la promesse ne se résoudrait jamais et la file de l'onglet resterait bloquée. C'était déjà le cas à `c14d34cf`, et `valider` ne lève que si la transaction a déjà été finie. Ce n'est pas un effet du diff.
- **Deux onglets (c04 d)** : chacun garde sa session, et les gestes de session passent dans les deux.
- **Déconnexion (c04 c)** : elle n'écrit rien dans IndexedDB, réussit et efface la session.
- **La marque `annulee` n'empêche pas une connexion légitime.**
  - `remplacer` lit alors `avant` comme null, écrit la nouvelle session, et `valider` remet la marque à faux.
  - Le test « N2 c » (`session.test.js`, lignes 356 à 400) le vérifie : « la prochaine écriture réussie se lit ».
  - Si le stockage refuse aussi `setItem`, la connexion est refusée, ce qui est juste : le stockage ne peut pas garder la session.

### 4.5 LP-01 et Lire (`vue_de_l_equipe`, `voitLEquipe`, `contexteDe`)

- **Résultats de c07 pour LP-01**, en nombre d'états lus ou en refus :
  - P@societe lit 7 états. PV@societe, le propriétaire d'une autre société, en lit 1, dans sa propre société.
  - Les administrateurs AT@societe et AS@societe en lisent 0.
  - L'expert-comptable EC@societe reçoit `RefusAutorisation`.
  - Toutes les autres sessions reçoivent `Introuvable` : les comptes du cabinet (CP, MC), tout panneau d'établissement, et le public.
- **Lire**, sur 57 couples (lecteur, compte) :
  - Lire rend la valeur exactement au compte lui-même, au propriétaire, et au responsable pour un vendeur ou un observateur de son établissement.
  - Lire ne la rend jamais à un administrateur, au responsable d'un autre établissement, à un responsable pour un autre responsable, au cabinet, à l'expert-comptable, ni à un compte retiré ou suspendu (c07 b : 0 compte lu).
  - Le résultat est identique avant et après un changement d'état.
- **Le mémo `contexteDe`** naît à chaque appel public de `ici` et de `parUuid`. Il ne passe pas d'un appel à l'autre (c07 c ; le mutant O7, un mémo partagé, est tué).
- **Pas d'oracle** : le filtre s'applique après la projection, et ni `ou` ni `compter` ne servent d'oracle (c07 c : AT obtient 0 par chacun, une fois son propre compte exclu).

### 4.6 Compteur et façade

- **La façade du serveur des écrans** se construit ainsi, dans `build.py` : `Object.freeze(Object.assign((g,d,o)=>serveur(g,d,o), {appels: serveur.appels}))`.
- **`appels()`** rend une copie gelée. Un `push` sur cette copie ne change pas le compteur, et `remettreLeCompteur` n'est pas atteignable depuis les écrans (`publique.js`, CPT-M1 et CPT-M3 tués).
- **`__piliqi`** n'existe que sur la page de travail en `?test=1` (t06, `publique.js`).
- **C7** refuse `__appelsServeur`, `remettreLeCompteur` et `serveur.appels` dans un `app-*.js`.

### 4.7 `'use strict'` et les trois `this` retirés

- **`build.py`** concatène `APP_JS` dans un seul `<script>`. `app-core.js`, le premier, commence déjà par `'use strict'` à `c14d34cf` : le script des écrans était donc déjà strict.
- **Preuve (c06)** : `render`, `reprendreLaMarque` et `cptRedirige` sont stricts sur les pages construites aux deux commits (lire `.caller` lève). La directive ajoutée en tête de chaque fichier ne change rien à l'exécution de la page. Aucune nouvelle erreur stricte n'est donc possible.
- **Les trois enveloppes** `fn(...a)` / `renderAvant*(...a)` remplacent `fn.apply(this, a)`.
  - En mode strict, au premier niveau, `this` valait undefined. L'appel est donc équivalent, sauf si une fonction enveloppée lisait `this`.
  - Aucun `this` ne reste dans les `app-*.js`, et C7 le refuse désormais.
  - Ce point est lu et non éprouvé par un test dédié. `run-all.sh` passe sur ces écrans.

### 4.8 `rattraper()` qui rejette

- Son seul appelant, `Onglets.rattraper` (`onglets.js`), enchaîne `.then(…).catch(…)` : il garde `derniereErreur`, écrit à la console et rend null. La file du serveur continue, puisque `file = promesse.then(() => undefined, () => undefined)`.
- Le mutant CPT-M2 (le rattrapage tait son échec) est tué.
- `serveur.test.js` vérifie le rejet (`assert.rejects(…, {message:'disque illisible'})`).

## 5. Mutations

### 5.1 Échantillon des mutants de l'agent : 21 lancés, 21 tués

| Mutant | Résultat |
|---|---|
| E3-M1 la lecture seule ne refuse rien | TUÉ |
| E3-M4 les contrôles et la cible hors de la lecture seule | TUÉ |
| E3-M5 le rejeu hors de la lecture seule | TUÉ |
| E3-M6 la cible rend n'importe quoi | TUÉ |
| E2-M3 un champ hors de la forme sort | TUÉ |
| E2-M4 la forme ne tient que le rejeu | TUÉ |
| E2-M5 une référence ne se relit pas dans la portée | TUÉ |
| E1-M1 l'action lit les droits de l'auteur par tx.lire | TUÉ |
| E1-M4 l'action reçoit la transaction sans garde | TUÉ |
| E1-M6 C9 ne voit plus RefusAutorisation | TUÉ |
| N2-M1 l'onglet lit la session écrite avant la validation | TUÉ |
| N2-M2 l'effacement refusé ne marque rien | TUÉ |
| N2-M5 un geste suivant remet la session annulée | TUÉ |
| CPT-M1 le compteur se lit en direct | TUÉ |
| CPT-M2 le rattrapage tait son échec | TUÉ |
| CPT-M3 les écrans remettent le compteur (`publique.js` : 48 OK, 4 échecs) | TUÉ |
| C7-M1 this passe | TUÉ |
| C7-M4 le mode strict n'est plus exigé | TUÉ |
| LP01-M1 LP-01 rend la valeur à tout lecteur | TUÉ |
| LP01-M3 Lire : le responsable lit tout compte de son établissement | TUÉ |
| LP01-M6 Lire : la vue de l'équipe recopiée comme une valeur | TUÉ |

Après CPT-M3, les deux pages ont été reconstruites. `publique.js` donne alors 52 OK, et le `git status` de la copie est propre.

### 5.2 Mes mutants : 13 lancés, 9 tués, 4 survivants

| Mutant | Fichier | Résultat | Lecture |
|---|---|---|---|
| O1 une seconde écriture de la session en attente est acceptée | `session.js` | **SURVIT** | Inatteignable : la file de l'onglet sérialise les gestes, donc deux `remplacer` ne se chevauchent jamais. Équivalent en pratique ; le garde reste sans test. Mineur. |
| O2 effacer pendant l'écriture en attente efface le stockage, au lieu d'oublier la session d'avant | `session.js` | **SURVIT** | Scénario raisonné, non éprouvé. Un autre onglet ferme la session d'avant, et `rattraperDans` l'applique dans la même transaction IndexedDB, juste avant la plume. Pendant l'écriture, un écran lit `Session.courante()`. La session d'avant ne tient plus, d'où `effacer()`. Avec le mutant, la nouvelle session, déjà écrite dans le stockage, est perdue après la validation : l'utilisateur se retrouve déconnecté. C'est une perte de disponibilité, pas une fuite. Mineur : test manquant. |
| O3 la validation du geste ne valide pas l'écriture de la session | `serveur.js` | TUÉ | |
| O4 la réponse du rejeu (confirmation comprise) hors de la lecture seule | `serveur.js` | **SURVIT** | Ma sonde c01, cas 7, le tue : sous le mutant, le rejeu écrit le téléphone « 07 07… ». Aucun test du dépôt ne le tue. Mineur : test manquant. |
| O5 une référence null de la forme est refusée | `serveur.js` | TUÉ | |
| O6 Lire : tout compte de la société lit la vue de l'équipe | `lire.js` | TUÉ | |
| O7 Lire : le mémo d'un appel est partagé entre les appels | `lire.js` | TUÉ | |
| O8 verrouiller passe en lecture seule | `moteur.js` | TUÉ | |
| O9 vider passe en lecture seule | `moteur.js` | TUÉ | |
| O10 donneesSeules sans contrôle de cycle | `serveur.js` | **SURVIT** | Quasi équivalent : un cycle donne une `RangeError`, donc de toute façon `refus.base.structure`, et rien n'est écrit. Seul le message technique change. |
| O11 donneesSeules accepte les symboles | `serveur.js` | TUÉ | |
| O12 une référence vise une table sans uuid | `gestes.js` | TUÉ | |
| O13 le rejeu publie une ligne que l'auteur ne voit pas | `serveur.js` | TUÉ | |

## 6. Sondes adaptées comparées aux originales : aucune attente affaiblie

- **t02.**
  - L'originale lève `ErreurTechnique` : « un geste à jeton déclare la forme de sa réponse ». C'est l'effet voulu d'E2.
  - L'adaptée ajoute `reponse` et déclare `autre` en `{reference:'users'}`, ce qui ferme le cas. Ses attentes sont inchangées.
  - Déclaré en `'valeur'`, le même champ fuit : c'est c02 b (§ 3.1).
  - E3 est désormais refusé dès la cible, si bien que le rejeu qui écrit n'est plus éprouvé par t02. c01 comble ce manque.
- **t05.**
  - Originale, cas c : 1 écart. Le stockage brut garde vendA2, parce que le stockage de la sonde refuse tout.
  - Adaptée : l'attente porte sur `Session.courante()` (aucune) et non plus sur le stockage brut. C'est conforme au correctif : l'onglet ne lit plus la session annulée.
  - Le résidu au rechargement demeure. L'agent l'accepte (son n° 5).
- **t08.** Le texte de l'adaptée ne change que le dossier jetable et l'en-tête. Les essais et les attentes sont les mêmes : les 25 contournements sont vus, et Lire (permis) passe.
- **t08b.**
  - L'originale passe par `page.evaluate`, qui atteint IndexedDB hors des écrans : c'est le résidu de la console, inhérent à une page sans serveur, que l'agent reconnaît.
  - L'adaptée insère le code dans le script des écrans, le vrai périmètre de F4 : `this` vaut undefined et `atteint:false`. Le changement est légitime.
- **t10.** L'originale lève la même `ErreurTechnique` qu'en t02. L'adaptée ajoute `reponse: {}`, sans effet sur les attentes : 0 écart.

## 7. Tests existants changés : aucun affaibli

J'ai lu chaque ligne retirée du diff des tests. Sur les 10 fichiers de tests (`tests/base/*.js` et `tests/publique.js`), 39 lignes sont retirées et 1076 ajoutées. Avec `outils/verifier.py` et `outils/generer_schema.py`, cela fait 46 lignes retirées et 1215 ajoutées.

| Fichier | Lignes retirées | Ce qui change |
|---|---|---|
| `isolation.test.js` | 6 | `projectionAttendue` reçoit `lecteurDeLEquipe`. C'est un renforcement vers la règle de LP-01, sans assertion retirée. |
| `persistance.test.js` | 4 | Le vrai échec de la porte (faux IndexedDB, `lecture:'leve'`) remplace le faux `__appelsServeur`. Les assertions sont les mêmes, avec le message « Persistance : transaction impossible ». |
| `serveur.test.js` | 4 | `assert.rejects(serveurInterne.rattraper(), {message:'disque illisible'})` remplace l'attente de `null` et d'une ligne de console. Le contrat change, et ce changement est voulu (§ 4.8). |
| `jetons.test.js` | 18 | `droit:` s'ajoute à chaque scénario de `REJEUX_DE_CHAQUE_GESTE_A_JETON`, plus un scénario neuf. `reponse:` s'ajoute aux gestes d'essai. Le geste d'essai de `ecritsParLaDemande` passe ses contrôles de l'auteur dans la cible. Aucune assertion retirée. |
| `faux-navigateur.js` | 2 | Un réglage neuf, `lecture`, normal par défaut. |
| `session.test.js` | 2 | Commentaire d'en-tête seul. |
| `verifier.test.js` | 1 | Commentaire d'en-tête seul. |
| `publique.js` | 2 | Commentaire d'en-tête seul ; 4 vérifications ajoutées. |
| `verifier.py` | — | Le commentaire est réécrit. La liste des contrôles garde tous les anciens et ajoute `c7_mode_strict`. Aucun motif de C7 ni de C9 n'est retiré. |

## 8. Ce qui est prouvé, et ce qui n'est que lu

**Prouvé**, par une sonde exécutée, un test du dépôt ou une mutation tuée :
- E3 sur toutes les familles de chemins d'écriture : c01, avec 7 mutants tués.
- L'identité des réponses neuve et rejouée des deux gestes existants, l'erreur de forme sans état incohérent, et les deux fuites préventives d'E2 : c02.
- Les trois contournements de R1 et de C9 : c03.
- La session dans un vrai navigateur, avec le vrai IndexedDB : exception après la plume, lecture pendant l'écriture, déconnexion, deux onglets (c04).
- LP-01 et Lire, couple par couple, contre un attendu calculé d'après la règle : c07, avec 5 mutants tués.
- Le compteur et la façade : t06, t06b et `publique.js`, avec CPT-M1, M2 et M3 tués.
- Le mode strict déjà présent à `c14d34cf` : c06.
- La fuite par le DOM de C7 : c05.
- La reprise de la marque `annulee` par une connexion légitime : test N2 c du dépôt, et N2-M5 tué.

**Seulement lu** :
- L'équivalence des trois enveloppes `fn(...a)`, déduite de l'absence de `this` et du mode strict.
- Le scénario d'O2.
- L'inatteignabilité d'O1, déduite de la file de l'onglet.
- Le geste `session` à jeton (§ 3.4).
- `preparee.valider()` qui lèverait dans `oncomplete`, antérieur au diff.
- `enLectureSeule` imbriquée, rendue dans un `finally` (tenue par un test du dépôt, sans sonde à moi).
- **Aucun geste à jeton du module 1 ne contrôle son auteur dans l'action.** J'ai relu les corps `action` et `rejouer` de `compte.creer` (`m01.js`, lignes 371 à 418) et de `administrateur.creer` (lignes 983 à 1018), avec les aides qu'ils appellent : `verifierLaSocieteEntreprise`, `verifierEtablissementOuvert`, `verifierLesCasesDUnMembre`, `poserLaPortee`, `poserLesCasesDeSociete`, `cocherLesCases`, `identifiantDuRejeu` et `roleDuRejeu`.
  - J'y ai cherché les motifs `parUuid(`, `Introuvable`, `.ou(`, `compter(`, un filtre fonction passé à `lire`, `RefusMetier`, `RefusAutorisation`, `refus.autorisation`, `role_societe`, `outils.cible.`, `D.peut`, `roleDans` et `affectationDans`.
  - Aucun résultat n'est un contrôle de l'auteur que le rejeu sauterait. Les `role_societe` trouvés dans les `action` sont des valeurs insérées dans le compte créé, sauf un. Ce branchement `auteur.role_societe === 'administrateur'` de `compte.creer` ne décide que de prévenir le propriétaire. `outils.cible.etablissement.uuid` est une référence relue. `identifiantDuRejeu` et `roleDuRejeu` lèvent `Introuvable`, mais ils sont dans `rejouer`, qui tourne à chaque rejeu.
  - Les lectures de `autorisations_societe` et `affectations` de ces aides portent sur le compte créé, jamais sur l'auteur.
  - E1 reste donc préventif.
- Ce que la maquette ne peut pas prouver (le vrai refus de PostgreSQL et la concurrence entre de vrais postes) reste hors de ce contrôle.

## 9. À reprendre plus tard

| Défaut préventif | Où il comptera |
|---|---|
| **Forme `'valeur'`.** Elle n'éprouve pas l'origine de ce qu'elle porte (§ 3.1). Il faudrait au moins refuser une valeur au format uuid dans un champ `'valeur'`, et revoir chaque forme déclarée. | Tout module qui ajoute un geste à jeton : ventes, caisse, documents, achats |
| **Clés symbole dans `publier` et `__base.sortie.verifier`** (§ 3.2). Il faudrait les refuser, comme `donneesSeules` le fait déjà. | Même périmètre ; correction courte, dans le code du diff |
| **R1 et C9 contournables** par un filtre qui observe puis rend false, par `ou`, ou par une portée lue hors des tables de droits (§ 3.3). | Tout geste à jeton dont l'action lit les droits ou la portée : ventes et caisse (vendeur et case « Je vends moi-même ici »), transmission de la propriété |
| **R1 lève même quand la ligne de l'auteur est lue parmi d'autres** (n° 7 de l'agent). Une action légitime qui lit toutes les affectations d'un établissement où l'auteur figure serait refusée à tort, et devrait passer par la cible. | Ventes et caisse (liste des vendeurs), notifications de l'équipe |
| **Gestes `session: true` à jeton** : aucune politique ne les encadre (§ 3.4). | Inscription, double authentification, changement d'espace d'un cabinet |
| **C7 et le texte exécuté par le DOM** (c05, antérieur au diff) : un élément `script` créé, un attribut de gestionnaire, `innerHTML` avec `onerror`, une adresse `javascript:`. Les quatre passent C7. | Tout module d'écrans ; à traiter avec F4 |
| **Tests manquants pour O4, O2 et O1** (§ 5.2). | Session et rejeu, dès le prochain lot sur `serveur.js` ou `session.js` |
| **Session relue après un rechargement**, quand le stockage refuse tout (n° 5 de l'agent, accepté). | Connexion, et un éventuel passage de la session hors de `sessionStorage` |

## 10. Copie retirée et état du dépôt

- **Copie retirée.** J'ai lancé `git -C …/scratchpad/maquette worktree remove --force …/controle-correctif/copie`, puis `git worktree prune`. `test -e …/controle-correctif/copie` répond : absente.
- **`git status --short` du dépôt identique à celui d'avant** (`diff status-avant.txt status-apres.txt` : aucune différence). Il ne liste que les deux dossiers non suivis :
  ```
  ?? maquette-et-cahier/en-cours/images-module-1-premiere-proposition/
  ?? maquette-et-cahier/en-cours/images-module-1/
  ```
- **`git worktree list` identique à celui d'avant** (`diff worktrees-avant.txt worktrees-apres.txt` : aucune différence) :
  ```
  /home/user/piliqiediteur                          336e3106 [claude/saas-invoice-editor-architecture-q6eizh]
  /tmp/claude-0/s/776445562285/scratchpad/maquette  53bc2739 [claude/sauvegarde-maquette-cahier]
  /tmp/claude-0/s/776445562285/scratchpad/notes     4932b28f [claude/pilotage-reprise]
  ```
- **Tête du dépôt inchangée** : `53bc2739a069da96ef0317ce8620f28f56590d84`, branche `claude/sauvegarde-maquette-cahier`.
- **Rien d'autre n'a bougé** : aucun commit, aucun envoi. Les dossiers `en-cours/` n'ont pas été touchés.
