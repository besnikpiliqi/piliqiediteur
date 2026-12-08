# Corrections du troisième contrôle de l'isolation du module 1 (08/12/2026)

Copie de travail : `/tmp/claude-0/s/776445562285/scratchpad/maquette` (branche `claude/sauvegarde-maquette-cahier`, tête `c14d34cf`), rien de commité ni de poussé. Chemins relatifs à `maquette-et-cahier/`.

Avant les corrections : 2420 tests de la base verts ; sondes t02 = 3 écarts, t05 = 2, t09 = 1, les autres à 0.

Outil de mutation : `/tmp/claude-0/s/776445562285/scratchpad/correction-troisieme/muter.py`. Il copie le fichier octet pour octet, applique la mutation, lance les tests, puis remet l'original, sans jamais passer par git. Les mutations se trouvent dans `mutations-*.json`, dans le même dossier.

## 1. LP-01 et Lire : `mot_de_passe_est_l_identifiant` (sonde t09)

Règle appliquée : `comptes-et-equipe.md`, ligne 84. « Son profil le lui rappelle et la liste de l'équipe l'indique au propriétaire et, pour un vendeur ou un observateur, au responsable de son établissement. »

**Changements**

- `cahier/2-base-de-donnees.md`
  - Nouvelle convention « Vue de l'équipe », juste après « Vue de la société ».
  - Le rôle de `users.mot_de_passe_est_l_identifiant` commence désormais par « vue de l'équipe ».
- `maquette/outils/generer_schema.py`
  - Le préfixe « vue de l'équipe » donne le marqueur `vue_de_l_equipe: true`.
  - Il est refusé hors de la table `users`, et sur `id`, `uuid` et toute colonne `*_id`.
- `maquette/demo/base/schema.js` : régénéré. Seuls changent le marqueur et la version.
- `maquette/demo/base/lire.js`
  - Nouvelle sorte de projection `vue_de_l_equipe`, appliquée par `voitLEquipe(memo, compte)`. La valeur est rendue :
    - au compte lui-même ;
    - au propriétaire, dans tout espace ;
    - dans le panneau d'un établissement, au responsable de cet établissement, pour un compte qui y est vendeur ou observateur.
  - Tout autre lecteur reçoit `null`.
  - Le contexte de l'appel est gardé une seule fois dans le mémo (`contexteDe`). `voitTouteLaSociete` s'en sert aussi.
- `maquette/demo/base/lectures-permises.js` : dans LP-01, `voitLEquipe` ne vaut vrai que pour le propriétaire. Un administrateur, de tous les établissements ou d'une sélection, lit `null` pour chaque membre.
- `Session`, `Demonstration.comptes()` et `__piliqi` : relus, aucun ne sort cette colonne.

**Tests ajoutés**

- `tests/base/lectures-permises.test.js`
  - « Lire : mot_de_passe_est_l_identifiant ne sort qu'au compte lui-même… ». Le test parcourt une matrice de 23 sessions, `public` et `MC@C2` compris, contre chaque compte visible, par `ici` et par `parUuid`.
    - Il crée un second responsable de A1, `respBis`, et donne l'identifiant pour mot de passe à chaque compte qui peut l'avoir.
    - Les couples permis sont écrits un à un, et tout autre couple doit lire `null`.
    - Des contrôles de couverture vérifient que chaque couple permis est bien lu, et que chaque lecteur voit au moins les comptes attendus.
    - Cas explicites : `AT@societe` lisant `vendA1`, `AS@A1` lisant `obsA1`, `R@A1` lisant `respBis` (un autre responsable), `AT@A1` lisant `respA1`.
  - « LP-01 : … ne sort qu'au propriétaire ».
    - `P@societe` lit `true` pour chaque administrateur et chaque membre.
    - `AT@societe` et `AS@societe` lisent `null` pour chaque membre.
    - `PV@societe` lit sa propre société.
    - `R@A1`, `V@A1`, `O@A1`, `EC@societe`, `MC@cabinet`, `CP@cabinet`, `AT@A1` et `public` n'ouvrent pas LP-01.
- `tests/base/isolation.test.js` : « cahier/2 : la vue de l'équipe passe dans le schéma, seulement dans users… ». Le générateur refuse le préfixe sur `etablissements` et sur `users.societe_id`.

**Test existant changé**

- `tests/base/isolation.test.js`, fonction `projectionAttendue` et test « lectures : ${type} ».
  - La projection attendue, recalculée depuis le schéma, connaît désormais le marqueur `vue_de_l_equipe`, par un prédicat `lecteurDeLEquipe(type)` écrit d'après la règle, sans le code de la page.
  - Règle qui l'impose : `comptes-et-equipe.md`, ligne 84, et la nouvelle convention de `cahier/2`. Sans ce changement, le test attendrait la valeur brute pour un administrateur.

**Sonde t09** : 0 écart (1 avant).

**Mutations : 8 sur 8 tuées**

| Mutation | Tuée par |
| --- | --- |
| LP01-M1 : LP-01 rend la valeur à tout lecteur | le nouveau test LP-01 |
| LP01-M2 : LP-01 vide la valeur pour le propriétaire | le nouveau test LP-01 et « LP-01, propriétaire » |
| LP01-M3 : un responsable lit tout compte de son établissement | le nouveau test Lire |
| LP01-M4 : tout compte du panneau lit les vendeurs et les observateurs | le nouveau test Lire, « lectures : AS@A1 / AT@A1 / AT@A2 » |
| LP01-M5 : le compte lui-même ne lit pas son état | le nouveau test Lire, et 13 tests « lectures : … » |
| LP01-M6 : la colonne est recopiée comme une valeur | le nouveau test Lire, « lectures : AS/AT… » |
| LP01-M7 : le propriétaire ne lit plus l'état | le nouveau test Lire, « lectures : P…, PV…, CP… » |
| LP01-M8 : le générateur accepte le préfixe dans toute table | le nouveau test du générateur |

**Point à signaler** : le compte lui-même reçoit la valeur par `Lire`, car son profil la lui rappelle. LP-01 ne liste jamais son lecteur, et ne la donne donc qu'au propriétaire. Aucun écran de la maquette ne lit encore cette colonne par la base.


## 2. E3 : un rejeu n'écrit jamais

**Changements**

- `maquette/demo/base/moteur.js`, `interfaceDe`
  - État `lectureSeule` de la transaction.
  - Enveloppe `ecrire(nom, operation)` autour de `inserer`, `modifier`, `supprimer`, `vider`, `verrouiller`, `numeroSuivant`, `tirer` et `uuid`. En lecture seule, chacune lève `ErreurTechnique` (`motif: 'lecture_seule'`) avant d'agir : aucun compteur, aucune séquence ni aucun tirage n'avance.
  - Nouvelle méthode `tx.enLectureSeule(fn)`, imbriquable : elle remet l'état d'avant en sortie.
  - Une écriture refusée met la transaction en échec, comme PostgreSQL, même si l'erreur est rattrapée dans `fn`.
- `maquette/demo/base/serveur.js`
  - `controler(tx, definition, geste, demande)`, nouvelle : la session relue, l'espace, l'autorisation, la cible et la lecture de la trace du jeton. `executer` l'appelle dans `tx.enLectureSeule(...)`.
  - Le rejeu, puis sa réponse (`repondre(...)`), tournent aussi dans `tx.enLectureSeule(...)`. Une transaction que la cible aurait laissée au rejeu ne peut donc rien écrire.
  - `donneesSeules(valeur)`, nouvelle : la cible ne rend que des données (null, texte, nombre fini, booléen, tableau ou objet simple, sans accesseur, sans symbole, sans cycle). Sinon, `ErreurTechnique` (« la cible ne rend que des données »), avant toute écriture.
  - Effet : un objet qui porte une fonction (transaction, lecteur) ne passe jamais de la cible au rejeu.
- `maquette/demo/base/gestes.js` : documentation de `cible` et de `rejouer`.
- `PLAN-BASE-DANS-LE-NAVIGATEUR.md`, 1.4 et 1.9.

**Tests ajoutés**

- `tests/base/moteur.test.js`
  - « enLectureSeule (troisième contrôle, E3) : comme READ ONLY, toute écriture et tout tirage lèvent avant d'agir… » : chaque opération d'écriture, la séquence, le tirage et l'uuid. Le test vérifie aussi qu'aucun compteur n'avance et que la transaction est en échec.
  - « enLectureSeule : la lecture reste ; l'écriture revient après, même imbriquée ; fn est une fonction ».
- `tests/base/jetons.test.js`
  - « E3 : les contrôles et la cible se font en lecture seule… » : une cible, ou une autorisation par fonction, qui écrit, numérote ou tire est refusée. Rien ne s'écrit et rien n'avance.
  - « E3 : le rejeu n'écrit jamais, même par la transaction que la cible lui a laissée… ».
  - « E3 : la cible ne rend que des données… » : transaction, fonction, méthode, lecteur, `Date` (objet non simple), accesseur, symbole et nombre infini sont refusés ; des lignes lues, des listes, des nombres et null passent.
  - « E3 (sonde t02) : une transaction passée au rejeu par la cible est refusée dès la cible… » (cas E3 de t02, porté).

**Sonde t02, cas E3** : OK. La première demande est refusée (`refus.base.structure`), car la cible rend `{ tx }`. Aucune trace ne s'écrit, et la photo de la base reste identique.

Le second appel au même jeton est donc une demande neuve, pas un rejeu. Le chemin du rejeu qui écrirait est couvert par les tests « E3 : le rejeu n'écrit jamais… » et « E3 : les contrôles et la cible… ». Ces deux tests font passer une écriture par le rejeu sans passer par la cible, et la voient refusée.

**Mutations : 7 sur 7 tuées**

| Mutation | Tuée par |
| --- | --- |
| E3-M1 : la lecture seule ne refuse rien | les 2 tests du moteur, les 2 tests E3 du serveur |
| E3-M2 : `tirer` passe en lecture seule | « enLectureSeule (E3)… », « E3 : le rejeu n'écrit jamais… » |
| E3-M3 : l'imbrication rend l'écriture | « enLectureSeule : … même imbriquée… » |
| E3-M4 : contrôles et cible hors de la lecture seule | « E3 : les contrôles et la cible… » |
| E3-M5 : rejeu hors de la lecture seule | « E3 : le rejeu n'écrit jamais… » |
| E3-M6 : la cible rend n'importe quoi | « E3 : la cible ne rend que des données… », « E3 (sonde t02)… » |
| E3-M7 : un accesseur se lit comme une donnée | « E3 : la cible ne rend que des données… » |

Le premier E3-M7 (retirer `Object.prototype.hasOwnProperty.call(propriete, 'value') && `) a survécu : il était équivalent. Un accesseur n'a pas de `value` dans sa description, donc `donneesSeules(undefined)` rend déjà faux.

Suivant `CLAUDE.md` (« si le code touché peut être réduit… on le réécrit »), la clause redondante est retirée. La ligne devient `donneesSeules(Object.getOwnPropertyDescriptor(valeur, cle).value, …)`, et la documentation dit pourquoi un accesseur reste refusé. La mutation de la forme réduite (`valeur[cle]`, qui lirait le getter) est tuée.

## 3. E2 : chaque geste à jeton déclare la forme de sa réponse

**Changements**

- `maquette/demo/base/gestes.js`
  - `CHAMPS` reçoit `reponse`.
  - `CHAMPS_DU_SERVEUR` (`type`, `id`, `uuid`, `session`).
  - `aUnUuid(table)` : une table du schéma désignée par un uuid.
  - `formeDeLaReponse(nom, reponse)` contrôle la forme et la gèle (copie gelée de chaque référence). Elle refuse :
    - un objet mal fait ;
    - un nom de champ hors de `^[a-z][a-z0-9_]*$` ;
    - un champ du serveur, ou qui finit par `_id` ;
    - une sorte autre que `'valeur'` ou `{ reference: '<table à uuid>' }`.
  - Dans `declarer` :
    - un geste à jeton sans `reponse` est refusé ;
    - un geste sans jeton qui en déclare une est refusé ;
    - la définition gelée porte `reponse` (null sans jeton).
  - En-tête documenté.
- `maquette/demo/base/serveur.js`
  - `champsDeLaForme(definition, geste, champs, lecteur)`, une liste blanche. Elle s'applique à la demande neuve comme au rejeu, par `publier(tx, definition, geste, resultat, rejoue, lecteur)` :
    - un champ hors de la forme donne `ErreurTechnique` ;
    - un champ `'valeur'` doit passer `donneesSeules` ;
    - une référence est `null`, ou un texte relu par `lecteur.parUuid` (la portée de la session). Sinon, `Introuvable`, qui donne `page.introuvable` sans rien de la ligne.
  - `repondre(...)` est commun à la demande neuve et au rejeu.
  - La trace du jeton s'insère avant `repondre`. Une erreur de forme à la demande neuve annule donc la transaction, jeton compris : le jeton reste libre. Seul l'identifiant de la trace (`actions_traitees`) est consommé, comme une séquence PostgreSQL.
- `maquette/demo/base/gestes/m01.js`
  - `compte.creer` : `reponse: { identifiant: 'valeur', role: 'valeur', nom: 'valeur', etablissement: { reference: 'etablissements' } }`.
  - `administrateur.creer` : `reponse: { identifiant: 'valeur', nom: 'valeur' }`.
- `PLAN-BASE-DANS-LE-NAVIGATEUR.md`, 1.9 (bloc de déclaration, puce « reponse », étape 6).

**Tests ajoutés** (`tests/base/jetons.test.js`)

- « E2 : un geste à jeton déclare la forme de sa réponse, et lui seul… ». Il vérifie 21 refus de déclaration, dont un geste à jeton sans forme, et la forme gardée copiée et gelée.
- « E2 : chaque geste à jeton du catalogue déclare la forme de sa réponse, et aucun autre ».
- « E2 : seuls les champs de la forme sortent, à la demande neuve comme au rejeu… ». Un champ non déclaré est refusé (`refus.base.structure`) sans rien écrire, et le jeton reste libre. Une valeur qui n'est pas des données est refusée.
- « E2 : une référence de la réponse se relit dans la portée de la session… ». Une référence vers une ligne invisible donne `page.introuvable`, à la demande neuve comme au rejeu, sans l'uuid.
- « E2 (sonde t02) : au rejeu, un champ annexe tiré d'une ligne que l'auteur ne voit pas ne sort pas » (cas E2 de t02, porté).

**Sonde t02, cas E2** : OK. La copie adaptée déclare `reponse: { autre: { reference: 'users' }, nom_autre: 'valeur' }`. Le rejeu rend `page.introuvable`, sans l'uuid de `vendA2` ni son nom.

**Mutations : 8 sur 8 tuées**

| Mutation | Tuée par |
| --- | --- |
| E2-M1 : un geste à jeton sans forme se déclare | « E2 : un geste à jeton déclare la forme… » |
| E2-M2 : une forme sans jeton se déclare | idem |
| E2-M3 : un champ hors de la forme sort | « E2 : seuls les champs de la forme sortent… » |
| E2-M4 : la forme ne tient que le rejeu | « E2 : seuls les champs… », « E2 : une référence… » |
| E2-M5 : une référence ne se relit pas dans la portée | « E2 : une référence… » |
| E2-M6 : une valeur n'est pas contrôlée | « E2 : seuls les champs… » |
| E2-M7 : la forme déclare `type`, `id`, `uuid`, `session` ou `*_id` | « E2 : un geste à jeton déclare la forme… » |
| E2-M8 : la forme gardée n'est ni copiée ni gelée | idem |

## 4. E1 : aucun contrôle de l'auteur dans l'action

**Changements**

- `maquette/demo/base/serveur.js` (R1, à l'exécution)
  - `TABLES_DES_DROITS` : `affectations`, `autorisations_affectations` et `autorisations_societe`.
  - `sansLesDroitsDeLAuteur` lève quand une lecture rend une ligne d'un droit de l'auteur. Le message est « l'action d'un geste à jeton lit un droit de son auteur (table) : ce contrôle va dans la cible, que le rejeu refait ».
  - `transactionDeLAction(tx, auteurId)` couvre `lire` et `un`.
  - `lecturesDeLAction(lire, tx, auteurId)` couvre `ici`, `un`, `parUuid`, `ou` et `compter`.
  - L'action d'un geste à jeton reçoit ces deux enveloppes. Un geste sans jeton (sans rejeu) reçoit la transaction telle quelle.
- `maquette/outils/verifier.py` (C9, statique)
  - `AUTEUR_DANS_UN_APPEL`, `marqueurs_de_l_auteur`, `fonctions_locales`, `proprietes_de_premier_niveau` et `c9_controles_dans_l_action`, appelée par `c9_gestes`.
  - Dans l'action d'un geste à jeton, C9 refuse, directement ou par une fonction du même fichier suivie de proche en proche :
    - `RefusAutorisation` ;
    - `__base.droits.peut`, `.dans` et `.deLaSociete`, et `__base.comptes.roleDans` et `.affectationDans`, par leurs alias, appelés avec `auteur`, `moi` ou `outils.moi` ;
    - `__base.session.`, `Session.` et `Autorisations.`.
  - C9 refuse aussi une définition de geste qui n'est pas un objet littéral : sans cela, C9 ne lirait pas son action.
- `tests/base/jetons.test.js`, `REJEUX_DE_CHAQUE_GESTE_A_JETON`
  - Chaque scénario dit le droit qu'il retire (`droit`).
  - Nouveau scénario : « administrateur d'une sélection privé du droit de nommer » (`AS@societe`, `refus.autorisation`).
  - Test de couverture : les droits qu'exige la cible se lisent dans son texte et dans celui des fonctions des fichiers des gestes qu'elle appelle. Ce sont les clés de `RefusAutorisation` et de `D.peut`, et les refus `refus.autorisations.*`.
  - Chacun de ces droits doit être retiré par un scénario, hors `proprietaire` : aucun geste du module 1 ne retire la propriété.
- `PLAN-BASE-DANS-LE-NAVIGATEUR.md`, 1.9 (puces E1 et R1/C9) et 1.16 (ligne C9).

**Tests ajoutés**

- `tests/base/jetons.test.js`
  - « E1 : chaque droit qu'exige la cible d'un geste à jeton a son scénario de rejeu qui le retire ».
  - Le scénario nouveau, un test généré : « rejeu de compte.creer, administrateur d'une sélection privé du droit de nommer… ».
  - « E1 : l'action d'un geste à jeton ne lit aucun droit de son auteur… ».
    - Il vérifie la levée par `tx.lire` et `tx.un` (affectation), par `tx.lire` (cases), et par `outils.lire.ici`, `.un`, `.compter`, `.parUuid` et `.ou` (affectation). Rien ne s'écrit.
    - Les droits d'un autre compte, et ceux de l'auteur lus par la cible, restent permis.
    - L'autorisation de société de l'auteur, lue par `tx.lire`, est couverte par « E1 (sonde t02)… ».
  - « E1 : sans jeton, l'action lit les droits de son auteur (elle n'a pas de rejeu) ».
  - « E1 (sonde t02) : le droit de l'auteur contrôlé dans l'action lève dès qu'il l'a ; perdu, le même jeton et un jeton neuf reçoivent la même réponse » (cas E1 de t02, porté).
- `tests/base/verifier.test.js`, « C9 (E1) : l'action d'un geste à jeton ne contrôle jamais son auteur… ». Un faux `gestes/m99.js` doit donner exactement les 10 échecs attendus : chaque marqueur, un alias, une fonction suivie de proche en proche, une définition non littérale. Les cas permis sont la cible, un geste sans jeton et la lecture d'un autre compte. La vraie maquette passe.

**Sonde t02, cas E1** : OK, avec la réponse `[false, "refus.autorisation", "refus.autorisation"]`.

- Pendant que l'auteur a le droit, la première demande lève (R1). Aucune trace ne s'écrit, donc aucun rejeu ne peut ensuite rendre un succès sans contrôle.
- Une fois le droit perdu, la lecture rend une liste vide : R1 ne lève pas, et le refus de l'action donne `refus.autorisation`. La demande au même jeton est donc une demande neuve, avec la même réponse qu'un jeton neuf.
- Ce cas, où l'auteur n'a pas le droit, n'est attrapé que statiquement, par C9.

**Mutations : 12 sur 12 tuées**

E1-M9 à E1-M12 ont été ajoutées au deuxième passage, en même temps que les cas `parUuid` et `ou` du test. Avant ces cas, aucun cas du test n'exerçait `parUuid` ni `ou` : c'est lu, non mesuré (les mutants n'ont pas été lancés contre le test d'avant).

| Mutation | Tuée par |
| --- | --- |
| E1-M1 : `lire` de l'action sans garde | « E1 (sonde t02)… », « E1 : l'action… ne lit aucun droit… » |
| E1-M2 : `outils.lire.ici` sans garde | « E1 : l'action… ne lit aucun droit… » |
| E1-M3 : les cases de l'auteur passent | idem |
| E1-M4 : l'action reçoit la transaction nue | « E1 (sonde t02)… », « E1 : l'action… » |
| E1-M5 : `outils.lire.un` sans garde | « E1 : l'action… » |
| E1-M6 : C9 ne voit plus `RefusAutorisation` | « C9 (E1)… » |
| E1-M7 : C9 ne suit pas les fonctions de proche en proche | « C9 (E1)… » |
| E1-M8 : C9 ne lit plus `dans` ni `deLaSociete` | « C9 (E1)… » |
| E1-M9 : `outils.lire.parUuid` sans garde | « E1 : l'action… ne lit aucun droit… » |
| E1-M10 : `outils.lire.ou` sans garde | idem |
| E1-M11 : `outils.lire.compter` sans garde | idem |
| E1-M12 : `tx.un` sans garde | idem |

## 5. N2 : la session avant la validation (sonde t05, cas a et c)

**Changements**

- `maquette/demo/base/session.js`
  - `enAttente = { avant }` : pendant qu'une écriture attend, `lireBrute()`, et donc `Session.courante()`, `Lire`, `Autorisations` et `plume.brute()`, lisent la session d'avant.
  - Marque `annulee` : quand elle est posée, `lireBrute()` rend null.
  - `effacer()` :
    - pendant une écriture en attente, il oublie la session d'avant ;
    - sinon, il efface le stockage et lève la marque ;
    - si le stockage refuse, il pose la marque, au lieu de taire l'erreur.
  - `prendreLaPlume().remplacer(session)`
    - Il refuse une seconde écriture en attente.
    - Il lit `avant`, qui vaut null quand la marque est posée, puis écrit.
    - Il rend `{ valider, annuler }`, chacun ne comptant qu'une fois :
      - `valider` rend lisible la session écrite et lève la marque ;
      - `annuler` remet la session d'avant. Si le stockage refuse, il l'efface ; s'il refuse encore, il pose la marque.
- `maquette/demo/base/serveur.js`, `traiter` : la transaction préparée d'un geste qui change la session est enveloppée.
  - `valider()` valide la transaction, puis l'écriture de la session.
  - `jeter()` jette la transaction, puis annule l'écriture.
  - Une erreur de la porte annule aussi l'écriture.
- `PLAN-BASE-DANS-LE-NAVIGATEUR.md`, 1.6 (paragraphe de la session) et 1.9 (étape 7).

**Tests ajoutés** (`tests/base/session.test.js`)

- « N2 a : tant que sa transaction n'est pas validée, la session écrite ne se lit pas ; IndexedDB plein, la connexion est refusée et la session d'avant revient ». Il porte t05 a : les lectures de `Session.courante()` sont relevées pendant l'écriture.
- « N2 c : le stockage refuse de remettre puis d'effacer la session d'un geste annulé ; l'onglet n'en lit plus aucune, jusqu'à la prochaine écriture réussie ». Il porte t05 c, avec le même stockage que la sonde.
- « N2 c : une session qui ne tient plus et que le stockage refuse d'effacer ne se lit plus, jusqu'à la prochaine écriture réussie ».

**Sonde t05** : 0 écart (2 avant).

- a : pendant l'écriture, seule la session de `pA` se lit (avant : `pA`, puis `vendA2`).
- b : inchangé, OK.
- c : `Session.courante()` ne lit aucune session. Le stockage brut garde `vendA2`, que le stockage de la sonde refuse de remettre comme d'effacer.

**Mutations : 6 sur 6 tuées**

| Mutation | Tuée par |
| --- | --- |
| N2-M1 : l'onglet lit la session écrite avant la validation | « N2 a… » |
| N2-M2 : l'effacement refusé ne marque rien | les deux « N2 c… » |
| N2-M3 : la lecture ignore la marque | les deux « N2 c… » |
| N2-M4 : la validation ne lève pas la marque | « N2 c : une session qui ne tient plus… » |
| N2-M5 : un geste suivant remet la session annulée (`avant` lu sans la marque) | « N2 c : le stockage refuse… » |
| N2-M6 : la remise refusée n'efface ni ne marque | « N2 c : le stockage refuse… » |

## 6. Le compteur en lecture seule

**Changements**

- `maquette/demo/base/serveur.js`
  - Le tableau `appels` est interne et `globalThis.__appelsServeur` n'existe plus.
  - `serveur.appels()` rend une copie gelée de lignes gelées.
  - `serveur.remettreLeCompteur()` reste sur le serveur complet. Seul `window.__piliqi.compteur.remettre`, en mode test de la page de travail (`demonstration.js`, inchangé), l'appelle.
  - `rattraper()` rend désormais la promesse de `porte.rattraper()`, qui rejette en cas d'échec. Voir « Tests existants changés » pour la raison.
- `maquette/demo/build.py` : façade gelée `SERVEUR_DES_ECRANS`, qui n'expose que l'appel et `appels`, sans remise à zéro, et dictionnaire `FACADES`. En-tête et commentaire des `NOMS_PUBLICS` documentés.
- `maquette/outils/verifier.py`, C7 : les écrans ne nomment ni `__appelsServeur`, ni `remettreLeCompteur`, ni `serveur.appels`.
- `PLAN-BASE-DANS-LE-NAVIGATEUR.md`, 1.6 (Interdits), 1.9 (étape 1 et paragraphe « Compteur ») et 1.17 (`affichage-zero-appel` lit `__piliqi.compteur.lire()`).

**Tests ajoutés**

- `tests/base/serveur.test.js`, « le compteur se lit en copie gelée, que rien ne change ; aucun compteur global ».
- `tests/publique.js`, 9 vérifications :
  - pour chaque page et chaque adresse, la lecture en copie gelée, sans remise ni global ;
  - pour chaque page et chaque adresse, la remise seulement par `__piliqi`, en mode test de la page de travail ;
  - une fois, « la page de travail remet le compteur par window.__piliqi.compteur.remettre en mode test ».
  - Les vérifications existantes ne changent pas : 43 avant (chiffre du second contrôle), 52 après.
- `tests/base/verifier.test.js` : les noms du compteur figurent parmi les contournements de C7.

**Sonde t06b** (avec son second argument `vide.html`) : les propriétés ajoutées à la fenêtre hors des noms des écrans passent de `["__appelsServeur"]` à `[]`, sur les deux pages.

**Mutations : 3 sur 3 tuées**

| Mutation | Tuée par |
| --- | --- |
| CPT-M1 : le compteur se lit en direct | « le compteur se lit en copie gelée… » |
| CPT-M2 : le rattrapage tait son échec | « deux onglets : un rattrapage qui échoue garde son erreur… », « les branchements… » |
| CPT-M3 : la façade des écrans donne `remettreLeCompteur` | `tests/publique.js` : 4 échecs, 48 OK |

## 7. F4/C7 : `eval`, `import(`, `this`, `'use strict'` (sondes t08, t08b)

**Changements**

- `maquette/outils/verifier.py`
  - `INTERDITS_DE_C7_AUX_ECRANS` reçoit cinq motifs :
    - `eval` pris comme une valeur, `eval\b(?!\s*\()`, qui couvre `(0, eval)(…)` ;
    - `import\s*\(` ;
    - `this\b` ;
    - `__appelsServeur` et `remettreLeCompteur` ;
    - `serveur.appels`.
  - `MODE_STRICT_EN_TETE` et `c7_mode_strict` : chaque `app-*.js` commence par `'use strict';`, et seuls des commentaires peuvent le précéder. `c7_mode_strict` est ajoutée à la liste des contrôles de `verifier()`.
  - Commentaire de C7 mis à jour.
- `maquette/demo/app-*.js`
  - `'use strict';` en première ligne des 28 fichiers qui ne l'avaient pas. `app-core.js` l'avait déjà.
  - Trois lignes utilisaient `this` :
    - `app-cabr2.js:429`, `fn.apply(this, a)` devient `fn(...a)` ;
    - `app-compta.js:382`, `renderAvantCompta.apply(this, arguments)` devient `renderAvantCompta(...a)` ;
    - `app-refonte.js:149`, `renderAvantRefonte.apply(this, arguments)` devient `renderAvantRefonte(...a)`.
  - Aucun écran n'utilise plus `this`, puisque C7 le refuse et que la page se construit. Le `this` transmis était donc inutile, et les parcours en navigateur de `run-all.sh` passent.
- `PLAN-BASE-DANS-LE-NAVIGATEUR.md`, 1.6 (Interdits) et 1.16 (ligne C7).

**Tests ajoutés** (`tests/base/verifier.test.js`)

- « C7 (sonde t08) : chaque contournement de la sonde, seul dans un faux app-essai.js strict, échoue sous son nom ; un écran permis passe ». `CONTOURNEMENTS_DE_T08` compte 34 entrées : chaque essai de t08, ses variantes et les noms du compteur.
- « C7 : chaque app-*.js commence par 'use strict', que seuls des commentaires précèdent ».
- « C7 (sonde t08b) : le script des écrans, et chaque app-*.js seul, se lit en mode strict… ». Chaque fichier se compile en mode strict, et une sonde par `vm` montre qu'une fonction n'y reçoit jamais la fenêtre pour `this`.

**Sonde t08** (copie sans changement, déplacée pour que son dossier jetable se crée hors des sondes d'origine) : C7 voit les 25 essais interdits, et `Lire (permis)` passe. Avant, 5 essais interdits passaient : `this` ×2, `Object.getOwnPropertyDescriptor(this, …)`, `(0, eval)` et `import()`.

**Sonde t08b**

- Adaptation : la sonde d'origine lançait son code par `page.evaluate`, hors des écrans. La copie l'insère à la fin du script des écrans d'une copie de la page publique.
- Résultat : `{"this":"undefined","atteint":false}`. Lancée sur la page construite à `c14d34cf` (`tete/`), la copie donne le même résultat.
- Le script concaténé des écrans était donc déjà strict avant ce correctif, `app-core.js` l'ouvrant par `'use strict'`. La règle par fichier, prouvée par `c7_mode_strict` et la mutation C7-M6, le garantit quel que soit l'ordre de `APP_JS`.
- `this` reste la fenêtre au premier niveau d'un script, même strict. C'est pourquoi C7 refuse `this` partout dans les écrans (mutation C7-M1).
- Résidu inhérent : du code hors des écrans, la console du navigateur par exemple, lit toujours la base IndexedDB de l'origine, `meta.secret` compris. La sonde d'origine le montre, et c'est une limite de toute page sans serveur.

**Mutations : 6 sur 6 tuées**

| Mutation | Tuée par |
| --- | --- |
| C7-M1 : `this` passe | « C7 (sonde t08)… » |
| C7-M2 : `eval` pris comme une valeur passe | idem |
| C7-M3 : `import(` passe | idem |
| C7-M4 : le mode strict n'est plus exigé | « C7 : chaque app-*.js commence par 'use strict'… » |
| C7-M5 : les noms du compteur passent | « C7 (sonde t08)… » |
| C7-M6 : `app-zip.js` sans `'use strict'` | « C7 : … 'use strict'… », « C7 (sonde t08b)… » |

## Sondes relancées sur ce travail

Toutes ont été lancées sur la copie de travail. Sorties dans `/tmp/claude-0/s/776445562285/scratchpad/correction-troisieme/sorties/`, copies adaptées dans `/tmp/claude-0/s/776445562285/scratchpad/correction-troisieme/sondes-adaptees/`.

| Sonde | Avant | Après | Comment |
| --- | --- | --- | --- |
| t01 | 0 | 0 | telle quelle |
| t02 | 3 | 0 | copie adaptée : `reponse` déclaré sur ses 4 gestes d'essai (`{}`, `{ autre: { reference: 'users' }, nom_autre: 'valeur' }`, `{}`, `{ nombre: 'valeur', a_tx: 'valeur' }`), attentes inchangées |
| t04 | 0 | 0 | telle quelle |
| t05 | 2 | 0 | copie adaptée, cas c seulement : la session laissée se lit par `Session.courante()` et non dans le stockage brut, que le stockage de la sonde refuse de remettre comme d'effacer ; même condition `r.ok \|\| apres === avant \|\| apres === null` |
| t06 | 0 | 0 | telle quelle |
| t06b | `__appelsServeur` | `[]` | telle quelle (pas de décompte d'écarts) |
| t07 | 0 | 0 | telle quelle |
| t08 | 5 interdits passent | 0 passe | copie sans changement d'essai ni d'attente |
| t08b | `atteint` (par `page.evaluate`) | `atteint: false` | copie adaptée : le code de la sonde est inséré dans le script des écrans (même résultat sur `c14d34cf`, voir le point 7) |
| t09 | 1 | 0 | telle quelle |
| t10 | 0 | 0 | copie adaptée : `reponse: {}` sur ses 2 gestes d'essai, que la déclaration refuse sans forme (E2) ; attentes inchangées |

## Tests existants changés, avec la règle qui l'impose

- `tests/base/isolation.test.js`, `projectionAttendue` et « lectures : ${type} » : LP-01, `comptes-et-equipe.md` ligne 84, et la convention « vue de l'équipe » de `cahier/2` (voir le point 1).
- `tests/base/jetons.test.js`
  - `REJEUX_DE_CHAQUE_GESTE_A_JETON` : chaque scénario reçoit la clé `droit`, et un scénario s'ajoute. Règle : la demande E1, « un scénario par droit qu'exige chaque geste ». Les assertions du test générique ne changent pas, et l'en-tête est documenté.
  - Ces tests déclarent maintenant `reponse`, avec les mêmes assertions. Règle : E2, « un geste à jeton sans forme est refusé ».
    - `gesteSurUnCompte(page, rejouer, reponse = {})` ;
    - « le rejeu ne reçoit jamais la ligne d'une trace que l'auteur ne lit plus… » : `{ nom_du_compte_vise: 'valeur' }`, le champ que son rejeu rend ;
    - « la cible se contrôle au rejeu comme pour une demande neuve… » : `reponse: {}` ;
    - `pageAvecUnGesteDEtablissement` : `reponse: {}`.
  - « ecritsParLaDemande ne rend que les lignes que cette demande a écrites… » : son geste d'essai `essai.compte_de_l_etablissement` appelait `creer.cible`, qui contrôle l'auteur, dans son action. L'appel passe dans sa cible, et l'action appelle `creer.action`. Les assertions ne changent pas.
    - Règle : plan 1.9 et `gestes.js`, « aucun contrôle qui porte sur l'auteur ne va dans l'action », que R1 fait maintenant respecter (E1).
- `tests/base/serveur.test.js`
  - Ces tests déclarent `reponse` (E2), avec les mêmes assertions :
    - `AVEC_JETON` : `reponse: {}` ;
    - « avant : son résultat s'ajoute aux données… » : `reponse: { societe: { reference: 'societes' } }` ;
    - « les outils de l'action… » : `reponse: { etablissements, empreinte, jeton_recu, cible: 'valeur' }`, les champs que son action rend.
  - « les branchements : porte, annonce et console se contrôlent… »
    - Avant, `serveurInterne.rattraper()` résolvait `null` et écrivait « rattrapage impossible » à la console. Il rejette désormais, avec l'erreur de la porte (« disque illisible »), et la console n'a plus cette ligne.
    - Enchaînement :
      1. Le point 6 retire `__appelsServeur`, que `persistance.test.js` remplaçait pour provoquer l'échec du rattrapage.
      2. Ce test doit donc provoquer un échec réel de la porte.
      3. Ce faisant, il a montré que `serveur.rattraper` taisait cet échec : `Onglets.rattraper` ne recevait jamais d'erreur, contre son contrat documenté (`onglets.js` : « rend … null quand le rattrapage a échoué (l'erreur reste dans Onglets.erreur()) »), et contre le titre même du test « un rattrapage qui échoue garde son erreur ».
    - `Onglets.rattraper` est le seul appelant de `serveur.rattraper` (vérifié par recherche dans `demo/`). Il rattrape l'erreur, et aucune promesse ne reste rejetée sans être traitée, ce que le test de persistance surveille (`unhandledRejection`).
- `tests/base/persistance.test.js`, « deux onglets : un rattrapage qui échoue garde son erreur… »
  - L'échec se provoque par le faux IndexedDB (`disque.regler({ lecture: 'leve' })`, puis `'normale'`) au lieu de remplacer `__appelsServeur`.
  - Le message attendu devient celui de l'erreur réelle : « Persistance : transaction impossible », au lieu de « compteur indisponible ».
  - Toutes les autres assertions restent : une seule ligne de console « le rattrapage des onglets a échoué », rien de rattrapé, puis le rattrapage suivant qui réussit.
  - Règle : le point 6, le compteur en lecture seule et hors de la fenêtre.
- `tests/base/faux-navigateur.js` (outil des tests) : nouveau réglage `lecture: 'normale' | 'leve'`, normale par défaut, donc aucun comportement existant ne change.
- En-têtes seulement, sans changer aucune assertion :
  - `tests/base/session.test.js` ;
  - `tests/base/verifier.test.js` ;
  - `tests/publique.js`, qui ne fait qu'ajouter ses vérifications du compteur.

## Comptes

- Tests Node de la base : 2420 → 2447, tous verts.
  - jetons 41 → 55 ;
  - moteur 39 → 41 ;
  - serveur 35 → 36 ;
  - session 40 → 43 ;
  - verifier 9 → 13 ;
  - isolation 580 → 581 ;
  - lectures-permises 18 → 20.
- `tests/publique.js` : 43 → 52. Le 43 est le chiffre noté au second contrôle dans `MODULE-1.md`.
- Mutations : 50 mutants, 50 tués (8 pour LP-01, 42 pour les autres points). Le premier E3-M7 était équivalent, et la clause redondante a été retirée.
  - Résultats dans `resultats-mutations-correction.txt` (premier passage de 38), `resultats-mutation-e3-m7.txt` et `resultats-mutations-e1-lecteurs.txt`.
  - Liste complète : `mutations-correction.json`, tous dans `/tmp/claude-0/s/776445562285/scratchpad/correction-troisieme/`.
- `python3 -B maquette/demo/build.py`, avec et sans `--publique` : les deux pages s'écrivent, aucun échec de C0 à C15.
- `bash maquette/run-all.sh` : « TOUT EST VERT », 2447 tests de la base. Voir `run-all-3.txt`, la course finale après la dernière modification (le cas `parUuid` et `ou` du test E1). `run-all-2.txt` est la course d'avant ce cas.
- Après les mutations, aucun fichier `*.avant-mutation` ne reste. Les deux pages ont été reconstruites et ne contiennent pas `remettreLeCompteur` dans la façade.

## Fichiers modifiés (non commités)

Tous sous `maquette-et-cahier/`.

- Documents
  - `PLAN-BASE-DANS-LE-NAVIGATEUR.md`
  - `cahier/2-base-de-donnees.md` (LP-01)
  - `en-cours/MODULE-1.md`, liste « Corrections » ajoutée juste avant « ### Fin du module ». Les 14 lignes non commitées déjà présentes restent intactes.
- Code de la base et outils
  - `maquette/demo/base/gestes.js`
  - `maquette/demo/base/gestes/m01.js`
  - `maquette/demo/base/lectures-permises.js` (LP-01)
  - `maquette/demo/base/lire.js` (LP-01)
  - `maquette/demo/base/moteur.js`
  - `maquette/demo/base/schema.js` (LP-01, régénéré)
  - `maquette/demo/base/serveur.js`
  - `maquette/demo/base/session.js`
  - `maquette/demo/build.py`
  - `maquette/outils/generer_schema.py` (LP-01)
  - `maquette/outils/verifier.py`
- Écrans : `maquette/demo/app-*.js`, les 28 fichiers autres que `app-core.js`
  - `app-auts`, `app-cab`, `app-cab2`, `app-cabcli`, `app-cabr`, `app-cabr2`, `app-clients`, `app-compta`, `app-dash`, `app-etab`, `app-etab2`, `app-fin`, `app-fin2`, `app-fin3`, `app-fin4`, `app-init`, `app-listes`, `app-livre`, `app-occasion`, `app-real`, `app-real2`, `app-real3`, `app-real4`, `app-refonte`, `app-soc`, `app-ui`, `app-vente`, `app-zip`.
- Pages reconstruites : `maquette/piliqi-demo.html`, `maquette/piliqi-demo-publique.html`.
- Tests
  - `maquette/tests/base/faux-navigateur.js`
  - `maquette/tests/base/isolation.test.js`
  - `maquette/tests/base/jetons.test.js`
  - `maquette/tests/base/lectures-permises.test.js`
  - `maquette/tests/base/moteur.test.js`
  - `maquette/tests/base/persistance.test.js`
  - `maquette/tests/base/serveur.test.js`
  - `maquette/tests/base/session.test.js`
  - `maquette/tests/base/verifier.test.js`
  - `maquette/tests/publique.js`

Non touchés :

- `CLAUDE.md`, `.claude/rules/`, `cahier/1`, `cahier/5` ;
- `en-cours/images-module-1/` et `en-cours/images-module-1-premiere-proposition/`, l'autre agent ;
- `maquette/demo/demonstration.js` ;
- le dépôt `/home/user/piliqiediteur`, seulement lu.

Le dossier `maquette/outils/__pycache__/`, que `run-all.sh` et la sonde t08 créent en appelant `python3` sans `-B`, a été supprimé après la dernière course. Tête inchangée : `c14d34cf`, rien de commité ni de poussé.

Toutes les sondes ont été relancées une dernière fois sur l'état final, après la dernière modification du code (`donneesSeules`) et des tests : mêmes résultats que dans le tableau ci-dessus.

## Ce qui est prouvé, et ce qui n'a été que lu

- **Prouvé par les tests, les sondes et les mutations** : chaque point ci-dessus, aux limites que disent ses tests.
- **Seulement lu** :
  - les appelants de `serveur.rattraper` (`Onglets.rattraper`, seul) ;
  - le fait que `demonstration.js` appelle `serveur.remettreLeCompteur` pour `__piliqi.compteur.remettre` (le test de `publique.js` l'exerce en navigateur) ;
  - l'équivalence du premier E3-M7 (raisonnement sur la description d'un accesseur, confirmé par la survie de la mutation) ;
  - le fait que retirer le `this` transmis par les trois écrans est sans effet. C7 refuse `this` et la construction passe, donc aucun écran appelé ne lit `this`. Les parcours en navigateur passent, mais ne prouvent pas chaque chemin de ces trois enveloppes.

## Questions et résidus (recommandations)

1. **R1 ne voit que les lectures des tables de droits.**
   - Une action qui décide sur le rôle de l'auteur lu ailleurs (`outils.moi`, un champ de `outils.cible`) n'est pas arrêtée à l'exécution. Une action qui lit une ligne de droits vide parce que l'auteur ne l'a plus ne l'est pas non plus.
   - C9 l'arrête statiquement pour les formes connues (`RefusAutorisation`, `droits.peut/dans/deLaSociete` et `comptes.roleDans/affectationDans` avec `auteur`, `moi` ou `outils.moi`, `Session.`, `Autorisations.`).
   - Recommandation : garder ces conventions de nommage dans les modules suivants, et les écrire au plan (déjà fait en 1.9). Un contrôleur qui ne lit pas le texte demanderait d'exécuter l'action deux fois, ce que le plan ne prévoit pas.
2. **C9 repose sur les noms `auteur`, `moi` et `outils.moi`.** Un alias local du compte de l'auteur (`const a = outils.moi`) lui échappe. Recommandation : même convention, revue à chaque module.
3. **Un champ `'valeur'` peut porter un texte hors de la portée.** La forme `'valeur'` contrôle la nature (des données), pas l'origine. Recommandation : une revue de chaque forme déclarée, et préférer `{ reference }` dès qu'un champ désigne une ligne.
4. **`reponse` est interdit aux gestes sans jeton.** Leur résultat n'est publié qu'à la demande neuve et passe déjà par `__base.sortie.verifier`. Recommandation : garder ainsi. L'étendre à tous les gestes serait une décision de produit, à trancher par le coordinateur.
5. **La marque « session annulée » vit en mémoire seulement.**
   - La session vit dans `sessionStorage`, propre à chaque onglet (plan 1.6) : aucun autre onglet ne la partage.
   - Deux cas seulement font relire la session du geste annulé que le stockage garde : le rechargement du même onglet (`sessionStorage` survit au rechargement), et la duplication de l'onglet (le navigateur copie son `sessionStorage`). C'est le cas c de t05, poussé à un stockage qui refuse tout.
   - La session relue est toujours revalidée sur les tables par le serveur et par `Lire` : une session qui ne tient plus ne lit rien. Mais une session valide d'un geste annulé, celle de `connexion.demonstration`, reviendrait.
   - Recommandation : accepter ce résidu. Il demande un stockage qui accepte l'écriture, puis refuse à la fois la remise et l'effacement.
6. **`proprietaire` est exclu du test de couverture des scénarios** (`DROITS_QUI_NE_SE_PERDENT_PAS`), car aucun geste du module 1 ne transmet la propriété. Le module qui ajoutera la transmission de la propriété devra ajouter le scénario. Le test le rappellera seulement si l'exclusion est retirée. Recommandation : noter ce point au plan du module de la transmission.
7. **R1 lève même quand la ligne de droits de l'auteur est lue parmi d'autres** (une liste de toute l'équipe, par exemple). C'est voulu, et cela pousse ces lectures dans la cible. Si un module a besoin, dans l'action, de lire toutes les affectations d'un établissement, il devra le faire par la cible. Recommandation : garder.
8. **Le compte lui-même lit `mot_de_passe_est_l_identifiant` par `Lire`**, car son profil le lui rappelle, alors que LP-01 ne la rend qu'au propriétaire (voir le point 1). Aucune question : c'est la règle de `comptes-et-equipe.md`.
