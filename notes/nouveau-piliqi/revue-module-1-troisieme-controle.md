# Troisième contrôle de l'isolation de la maquette, après le correctif `c14d34cf`

## Cadre

- **Correctif contrôlé** : `c14d34cf` de la branche `claude/sauvegarde-maquette-cahier`, comparé à `bd288edf`.
- **Points de départ** : F1-a, F1-b, F1-c, F4, N1, N2, N3 et N4 de `/tmp/claude-0/s/776445562285/scratchpad/second-controle/rapport.md`.
- **Règles qui font foi** : dans `/home/user/piliqiediteur/.claude/rules/`, les fichiers suivants, lus avant de juger :
  - `isolation-et-lectures.md` ;
  - `paiements-et-avoirs.md`, partie « Demandes répétées » ;
  - `comptes-et-equipe.md` ;
  - `demonstration.md`.
- **Copie de travail** : `/tmp/claude-0/s/776445562285/scratchpad/troisieme-controle/copie`, une copie détachée de `c14d34cf`.
  - Les pages y ont été reconstruites (`build.py`, puis `build.py --publique`). `git status` est resté vide : les pages publiées sont bien le code relu.
  - Les mutations y ont été défaites par `git checkout -- .`.
  - Aucun fichier du dépôt n'a été modifié. Rien n'a été commité ni poussé.
- **Nettoyage** : la copie a été retirée (`git worktree remove --force`, puis `git worktree prune`).
  - `git worktree list` ne montre plus que `/home/user/piliqiediteur`, `/tmp/claude-0/s/776445562285/scratchpad/maquette` (`c14d34cf`) et `/tmp/claude-0/s/776445562285/scratchpad/notes`.
  - `git status --short` du dépôt de la maquette ne montre plus que ces deux lignes :
    - `?? maquette-et-cahier/en-cours/images-module-1-premiere-proposition/`
    - `?? maquette-et-cahier/en-cours/images-module-1/`
- **Point de départ** : `node --test 'tests/base/*.test.js'` donne 2420 tests réussis et 0 échec.
- **Sondes** : dans `/tmp/claude-0/s/776445562285/scratchpad/troisieme-controle/sondes/`.
  - Leurs sorties sont dans le sous-dossier `sorties/`.
  - Les sondes du second contrôle, copiées et relancées, sont dans `second/` ; leurs sorties s'appellent `sorties/second-*.txt`.
  - Pour relancer une sonde, recréer la copie, puis lancer `node <sonde> <copie>/maquette-et-cahier/maquette`.
  - Exceptions :
    - `t06*` et `t08b` se lancent avec `NODE_PATH=/opt/node22/lib/node_modules` (Playwright) ;
    - `t08-c7.py` se lance par `python3 -I`.

## Synthèse

| Point | Verdict | Gravité de ce qui reste | Preuve principale |
|---|---|---|---|
| F1-a Rejeu d'un administrateur | **Fermé** | — | `second/s01`, `t01` (A5 à A9, A11), `t07` |
| F1-b Contrôle `au_dela_des_siennes` sauté au rejeu | **Fermé** | — | `second/s02`, `t01` (B4), mutation T13 |
| F1-c Cadre du rejeu | **En partie fermé** (préventif) : la ligne de la trace et la ligne rendue sont relues ; trois résidus du cadre restent ouverts | Mineur, préventif | `t10`, `t02`, mutations T1 et T2 |
| F4 Lectures sans portée depuis les écrans | Noms internes : **fermé** (prouvé à l'exécution). Base enregistrée : **ouvert**, lisible par IndexedDB quand un écran contourne C7 (trois familles de contournement) | Mineur | `t06`, `t06b`, `t08`, `t08b` |
| N1 `est_etablissement_principal` | **Fermé** | — | `t04` (21 sessions), mutations T4 et T5 |
| N2 Écriture validée derrière un refus | **Fermé** pour les cas du second contrôle et pour IndexedDB plein ; deux résidus | Mineur | `t03`, `t05`, mutations T3 et T10 |
| N3 Uuid invisibles dans le json et dans LP-16 | **Fermé** | — | `t04` (896 uuid), `second/s11`, `second/s05`, `t07`, mutations T6, T7 et T9 |
| N4 `Demonstration.comptes()` | **Fermé** | — | `t06`, sur les quatre variantes de page |
| Nouvelles fuites dues à la correction | **Aucune** | — | `t07`, `t04`, `t06`, `t05`, mutation T8 |
| Point 3 : rejeu après une perte ou sans changement | **Tenu** | — | `t01` (34 OK, 0 écart), `t07` |

**Hors des huit points.** Un écart antérieur au correctif est noté à la fin du rapport (mineur, entre comptes d'une même société). Ce n'est pas une fuite entre sociétés ni entre établissements.

## Les huit points

### F1-a · Fermé

**Ce qui est prouvé par sonde.**
- `second/s01-rejeu-administrateur.js` (`sorties/second-s01-rejeu-administrateur.txt`) : 0 écart.
  - AT, administrateur de tous les établissements à qui le propriétaire a coché « nommer », crée « Rita Resp », responsable de A2.
  - Son rejeu sans changement rend `ok`, `rejoue: true`, le même uuid et le même identifiant.
  - Il en va de même dans le panneau de A1.
- `t01-rejeu-matrice.js`, cas A5 à A9 et A11 : pour AT@societe, AT@A1, AT@A2, AS@societe et AS@A1, le rejeu est exactement la première réponse.
  - Cela vaut aussi pour une création faite en AT@A1 et rejouée en AT@societe.
  - Rien n'est écrit, et l'identifiant est compris dans la réponse.
- `t07-ecrits-par-la-demande.js` : deux administrateurs envoient la même demande (même empreinte) avec deux jetons.
  - Chacun retrouve son propre compte et son propre identifiant.
  - Le rejeu croisé reçoit `refus.jeton.autre_demande`, sans rien de l'autre demande.

**Ce qui est seulement lu.**
- `m01.js`, `identifiantDuRejeu` : un administrateur relit l'identifiant par `outils.ecritsParLaDemande('identifiants')`, filtré sur le compte relu par le serveur. Le propriétaire et le responsable le relisent par `outils.lire`.
- Cela suit la règle de `paiements-et-avoirs.md` : « l'administrateur qui l'a créé tant que le compte reste dans sa portée ».

### F1-b · Fermé

**Ce qui est prouvé par sonde.**
- `second/s02` : 0 écart. Le rejeu reçoit `refus.autorisations.au_dela_des_siennes`, exactement comme la demande neuve, et rien n'est écrit.
- `t01`, cas B4 : même résultat.
- Mutation T13 : le contrôle `au_dela_des_siennes` de `verifierLesCasesDeLAuteur` est retiré de la cible. Elle est tuée par 2 échecs, dont « rejeu de compte.creer, responsable privé d'une case qu'il a donnée ».

**Ce qui est seulement lu.** Le contrôle a quitté l'action pour la cible : c'est `verifierLesCasesDeLAuteur`, appelé dans `cible` de `compte.creer`.

### F1-c · En partie fermé (préventif) · Mineur

**Ce que demandait la correction, et ce qui est prouvé.**
- **La ligne de la trace se relit dans la portée avant le rejeu.**
  - `t10-session-relue-et-cadre.js` reprend le geste d'essai du second contrôle (`cible: () => null`, un rejeu qui rend `trace.resultat_id`) : le rejeu reçoit `page.introuvable`, sans l'uuid de vendA1.
  - Mutation T1 (lecture sans portée) : tuée.
- **La ligne que rend le rejeu se relit aussi.**
  - Dans `t10`, un rejeu qui rend vendA2, invisible de l'auteur, reçoit `page.introuvable` sans son uuid.
  - Mutation T2 : tuée.
- **Le rejeu ne reçoit plus la transaction.**
  - Dans `t02`, cas E4, un rejeu déclaré par `(...elements)` (ce qui passe le contrôle `length > 4`) reçoit 4 arguments, et aucun n'est la transaction.
- **Un test générique couvre chaque geste à jeton.**
  - Lu dans `jetons.test.js` : `REJEUX_DE_CHAQUE_GESTE_A_JETON` (retiré, suspendu, hors de portée, privé du droit ou d'une case).
  - Le test « chaque geste à jeton du catalogue a ses scénarios de rejeu » échoue si un geste à jeton n'y figure pas.

**Résidus, prouvés par `t02-cadre-du-rejeu.js` (3 écarts, tous sur des gestes d'essai).** E2 est le constat d'origine de F1-c sous une forme plus étroite, et E3 contredit le commentaire du serveur, qui dit que le rejeu n'écrit rien.

**Gravité : mineur, préventif.** Le second contrôle classait F1-c « Important ». Je le classe mineur pour trois raisons :
- La ligne de la trace et la ligne rendue sont désormais relues.
- Il faut un geste fautif pour passer par E2 ou E3.
- Aucun geste du module 1 n'en est un : `compte.creer` et `administrateur.creer` sont sûrs (`t01`).
1. **E1 · Un contrôle de l'auteur peut encore rester dans l'action.**
   - Scénario : `cible: () => null`, et l'action vérifie `societe.responsables.nommer`. Le propriétaire décoche ce droit à AT.
   - Résultat : le rejeu rend `ok`, alors que la demande neuve reçoit `refus.autorisation`.
   - La règle « aucun contrôle de l'auteur dans l'action » n'est qu'écrite (`gestes.js`). Seul le test générique la tient, et seulement si le scénario de chaque geste couvre ce droit.
2. **E2 · Les champs annexes du résultat rejoué ne se relisent pas.**
   - Scénario : un rejeu ajoute au résultat visible `autre: <uuid de vendA2>`, lu par la cible sur `tx`.
   - Résultat : cet uuid sort à R@A1, qui ne voit pas vendA2.
3. **E3 · Un rejeu peut écrire.**
   - Scénario : une cible rend `{ tx }`, et le rejeu écrit par `outils.cible.tx.modifier(…)`.
   - Résultat : la réponse est `ok`, `rejoue: true`, et le téléphone de A1 est changé.
   - Le serveur ne vérifie pas qu'un rejeu n'a rien écrit.

**Correction proposée**, dans `demo/base/serveur.js`, chemin du rejeu de `executer` :
- **Pour E3.** Compter les changements de la transaction avant et après `rejouer`, et lever une `ErreurTechnique` s'il y en a. Refuser aussi une cible qui rend une fonction ou un objet qui porte `inserer`/`modifier`.
- **Pour E2.** Dans `publier`, quand on publie un rejeu, relire chaque valeur au format uuid du résultat par `outils.lire` (au moins une table), ou n'admettre au rejeu que les champs que le geste déclare.
- **Pour E1.** Ajouter au test générique, pour chaque geste à jeton, un scénario par clé d'autorisation que nomme le geste. Écrire la règle dans `cahier/5` (plan, 1.9).

### F4 · Noms internes : fermé · Base enregistrée lisible par IndexedDB en contournant C7 : ouvert, mineur

**Ce qui est prouvé dans un vrai navigateur.**
- **`t06-base-fermee.js`** (`sorties/t06-base-fermee.txt`, 0 écart). Il couvre la page de travail sans paramètre et avec `?test=1`, et la page publique sans paramètre et avec `?test=1`.
  - Aucun des noms internes n'est atteignable, ni par `(0, eval)("typeof …")` ni par `Function("return typeof …")()`. Ces noms sont : `__base`, `Moteur`, `SCHEMA`, `FICTIF`, `Persistance`, `DECLENCHEURS`, `Empreinte`, `Onglets`, `SqlPredicat`, `Numeros`, `REFERENTIELS`, `MESSAGES_FR`, `TABLES_EN_SERVICE`, `NUMEROS_FICTIFS`, `plume`, `D`, `C` et `O`. Le contournement `Function("return __base")()` du second contrôle est donc fermé.
  - `window.__piliqi` n'existe que sur la page de travail avec `?test=1`.
  - `GESTES.declarer` lève `gestes_scelles` partout.
  - `Horloge.avancer` est refusé hors du mode test.
  - `Session.prendreLaPlume` et `Session.brancherStockage` sont déjà pris.
  - Un parcours sur deux niveaux des 14 objets publics ne trouve aucun objet qui ressemble au moteur ou à la base (`lignes`, `preparer`, `moteur`, `definir`, `inserer`).
- **`t06b-globaux.js`.**
  - Des noms de premier niveau relevés dans base/, fictif/ et `demonstration.js`, seuls les 14 `NOMS_PUBLICS` restent des noms globaux. Aucun n'est une propriété de la fenêtre.
  - La page ajoute 705 propriétés non natives à la fenêtre, comparée à une page `file://` vide. Une fois retirés les noms de premier niveau des `app-*.js`, il ne reste que `__appelsServeur`, sur les deux pages.
- **`t08-c7.py`** : les 14 contournements du second contrôle sont désormais vus par C7, y compris l'alias, la déstructuration, `?.`, `Function(`, `eval(`, `self[…]`, `Reflect.` et `defaultView`.

**Ce qui reste, prouvé par `t08-c7.py` et `t08b-indexeddb.js`.**
- C7 laisse encore passer, dans un `app-*.js`, trois familles de contournement :
  - `this` pris comme fenêtre dans une fonction non stricte : `(function () { return this; })()["indexed" + "DB"]`, ou `Object.getOwnPropertyDescriptor(…this…)` ;
  - l'`eval` indirect : `(0, eval)(…)` ;
  - l'`import(…)` dynamique.
- À l'exécution (`t08b`, page publique), le premier ouvre IndexedDB `piliqi-demonstration` et lit sa méta (`secret`, `compteurs`, `n`…) et son journal.
- La base fermée ne peut pas couvrir ce chemin : IndexedDB et sessionStorage appartiennent à l'origine.

**Gravité : mineur**, comme au second contrôle.
- C7 reste un garde-fou de relecture, pas une frontière.
- Les données sont celles du visiteur, dans son propre navigateur.
- Aucun nom interne n'est plus atteignable : il ne reste que le stockage de l'origine.

**Correction proposée.**
- Dans C7 :
  - refuser l'identifiant `eval` partout (`(?<![\w$.])eval\b`) et `import\s*\(` ;
  - exiger `'use strict'` en tête de chaque `app-*.js`, ce qui donne `this === undefined` dans une fonction appelée seule. À défaut, refuser `this` hors d'une méthode.
- Un faux `app-essai.js` par contournement de `t08` doit faire échouer C7.

### N1 · Fermé

**Ce qui est prouvé par sonde.**
- `t04-balayage-uuid.js`, partie N1 (21 sessions, 0 écart) :
  - P, PV, AT (société et panneaux) et CP lisent un booléen, par Lire comme par LP-01.
  - AS@societe, AS@A1, R, V, O, VB, MC et EC lisent `null` partout.
  - Dans ce scénario, V2 a été retiré et ne lit plus rien. `second/s04` relancé montre V2@A2 et VB@B1 à `null` tous les deux.
- `second/s12` montre AS avec la sélection {A2} à `null`, par LP-01 comme par Lire. Son « ÉCART » est un faux positif : son assertion date du temps où la valeur était un booléen.
- Mutations T4 (Lire) et T5 (LP-01) : tuées, la première par 28 échecs.

**Ce qui est seulement lu.**
- `Lire.ici` filtre après la projection : un filtre `{ est_etablissement_principal: false }` ne sert donc pas d'oracle.
- Un administrateur d'une sélection {A1, A2} qui n'a pas « tous » lit `null`. C'est conforme : la règle dit « un administrateur qui a accès à tous les établissements ».

### N2 · Fermé pour les cas du second contrôle ; deux résidus (mineurs)

**Ce qui est prouvé par sonde.**
- `t03-ecriture-puis-refus.js` (s03 adapté, 0 écart). Dans chacun des trois cas, la réponse est un refus et la base est inchangée :
  - une confirmation qui porte `etablissement_id` ;
  - une confirmation qui lève ;
  - une plume qui refuse d'écrire, où il ne reste en plus aucune session.
- Le geste suivant passe : la file n'est pas bloquée.
- `t05-session-avant-validation.js`, cas a (faux IndexedDB plein) : `refus.base.quota`, la session d'avant est remise et la base est inchangée.
- Cas b : la déconnexion n'écrit rien dans IndexedDB. Le quota ne la touche donc pas : elle réussit et la session s'efface. Ce cas ne prouve pas la remise d'une session nulle ; la remise est prouvée par le cas a et par la mutation T3.
- Mutations T3 (pas de remise de la session) et T10 (pas de `jeter`) : tuées.
- Lu dans `moteur.js` : `preparee.valider()` ne peut pas lever, car les contrôles différés se font à la préparation. Il n'y a donc pas de promesse bloquée dans `oncomplete`.

**Résidus.**
1. **Pendant l'écriture IndexedDB, les écrans lisent déjà la nouvelle session.**
   - Prouvé par `t05` (cas a) : entre la préparation et la validation, `Session.courante()` rend successivement pA, puis vendA2. Lire aussi, puisqu'il passe par la session.
   - Quand la transaction avorte ensuite, l'onglet a montré un instant la vue d'un compte dont la connexion est refusée.
   - Cette session a été validée dans la transaction : rien n'est montré hors de ce que ce compte verrait.
   - Préventif : un geste de session qui créerait son compte dans la même transaction (une inscription) verrait sa session effacée par `courante()` pendant cette fenêtre, car le compte n'existe pas encore dans le moteur validé.
   - **Mineur.**
2. **La remise peut échouer.**
   - Prouvé par `t05` (cas c) : le stockage accepte la nouvelle session, puis refuse `setItem` et `removeItem`, et IndexedDB est plein.
   - La réponse est `refus.base.quota` et la base est inchangée, mais la session de vendA2 reste ouverte : `Session.courante()` rend vendA2.
   - C'est le contraire de ce que dit `session.js`, `remplacer` : « la session s'efface, pour qu'aucune session d'un geste annulé ne reste ouverte ». En effet, `effacer()` avale l'erreur de `removeItem`.
   - La connexion n'est pas inscrite au journal d'audit.
   - **Mineur** : il faut un stockage qui tombe en panne au milieu d'un geste.

**Correction proposée**, dans `demo/base/session.js`, la plume :
- Garder en mémoire la session d'avant tant qu'une écriture est en attente, et la donner à `courante()` jusqu'à la validation.
- Quand la remise et l'effacement échouent tous deux, poser un marqueur en mémoire « session annulée » que `lireBrute` respecte (rendre `null`) jusqu'à la prochaine écriture réussie.
- Tests à écrire : les deux cas de `t05`.

### N3 · Fermé

**Ce qui est prouvé par sonde.**
- `t04-balayage-uuid.js` : 896 chaînes au format uuid examinées, pour 21 sessions, dans :
  - Lire (chaque table qui a une politique) ;
  - LP-01 ;
  - LP-16 (chaque événement) ;
  - `Session.courante`, `Session.portee`, `Autorisations.dans` et `Autorisations.deLaSociete` ;
  - les réponses du serveur du scénario.
- Chacun de ces uuid désigne une ligne que `Lire.parUuid` de la même session rend (0 écart).
- Le scénario écrit du json : AS nomme obsA1, P garde puis rétrograde, puis AT le renomme.
  - En valeur brute dans le moteur, `avant_la_nomination.nomme_par` vaut l'uuid de AS.
  - Ce que chaque session lit (imprimé par `t04`, vérification « N3 : nomme_par », OK) :
    - l'uuid de AS pour P@societe, P@A1, AS@societe et AS@A1, qui voient AS (AS@A1 se voit lui-même) ;
    - `null` pour AT@societe, AT@A1, R@A1 et O@A1 (obsA1, devenu responsable) ;
    - rien pour les autres sessions, qui ne lisent pas cette affectation.
  - La projection ne met donc pas tout à `null` : elle garde la référence pour qui voit le compte.
- `second/s11` : 0 écart.
- `second/s05` : LP-16 rend `[{"destinataire":"proprietaire"}]` à V@A1, et `Introuvable` pareil pour A2, B1, un uuid absent, un nombre ou une valeur vide.
- `t07` : le journal d'audit garde des uuid dans `portee` et `etablissement`, que la projection filtre.
- Mutations T6 (référence simple), T7 (liste) et T9 (LP-16 qui rend l'uuid) : tuées.

**Ce qui est seulement lu.**
- Les seules colonnes json en service qui portent une référence sont déclarées : `affectations.avant_la_nomination` ; `journal_audit.anciennes_valeurs` et `nouvelles_valeurs`.
- `notifications.data` ne porte que des noms.

### N4 · Fermé

**Ce qui est prouvé par sonde.** `t06`, sur les quatre variantes de page : `Demonstration.comptes()` ne rend que les champs suivants, sans identifiant ni état du mot de passe :
- `etablissements` ;
- `nom` ;
- `raison_sociale` ;
- `role_societe` ;
- `societe` ;
- `statut` ;
- `type_societe` ;
- `uuid`.

**Ce qui est seulement lu.** Aucun écran n'appelle encore `Demonstration.comptes()`. Le « Qui regarde » de `app-fin2.js` lit `whoOptions()`, c'est-à-dire l'ancien état des écrans. On ne peut donc pas encore vérifier que chaque champ rendu (le statut, par exemple) est bien affiché. C'est à revoir quand le sélecteur sera rebranché.

## Nouvelles fuites possibles dues à la correction

### `outils.ecritsParLaDemande` · aucune fuite

**Ce qui est prouvé par sonde.**
- `t07` :
  - deux auteurs, même empreinte, deux jetons : chacun ne retrouve que sa ligne ;
  - le jeton d'AT rejoué par un autre administrateur : `refus.jeton.autre_demande` ;
  - le même jeton dans la société B : A1 est introuvable, et rien de la demande d'AT ne sort.
- Mutation T8 (sans la portée du jeton) : tuée.
- T11 et T12 survivent, mais ce sont des mutants équivalents. L'unicité `identifiants_societe_id_jeton_de_creation_unique` (`schema.js:2709`) ne laisse qu'une ligne par jeton dans une société.

**Ce qui est seulement lu.**
- La fonction lit par `tx`, sans la portée de la session, mais avec quatre garde-fous :
  - seulement les lignes au jeton et à l'empreinte de la trace ;
  - dans la portée de son jeton (société ou établissement) ;
  - pour une trace dont `user_id` est l'auteur de la session ;
  - dans une table qui garde `jeton_de_creation` et `empreinte_de_creation`, aujourd'hui `identifiants` seulement.
- L'empreinte contient le nom du geste. Deux demandes ne partagent donc jeton et empreinte que si c'est la même trace.
- Dans `m01.js`, elle ne sert qu'à l'identifiant du compte que le serveur a déjà relu dans la portée.
- Préventif, de la même famille que E2 : un geste à venir pourrait rendre par elle une ligne d'un établissement que l'auteur ne voit plus. La relecture proposée pour E2 la couvrirait.

### Fermeture de la base · aucune fuite d'un nom interne

Voir F4. Il reste deux points de fond, à noter :
- `__appelsServeur` est global et modifiable.
- `serveur.remettreLeCompteur` est public.

Un écran peut donc fausser le compteur « zéro requête » des tests. Ce n'est pas une donnée de la base. Mineur, hors isolation.

### Session écrite avant la validation, et sa remise

Voir N2 : c'est fermé pour les cas prouvés, avec les deux résidus mineurs décrits.

### Références json et mot `proprietaire` de LP-16

Voir N3 : c'est fermé.

### `Demonstration.comptes()`

Voir N4 : c'est fermé.

## Point 3 · Rejeu : tenu

**Ce qui est prouvé par sonde** : `t01-rejeu-matrice.js` (`sorties/t01-rejeu-matrice.txt`), 34 OK et 0 écart. Dans chaque cas, la photo de toutes les tables est la même avant et après le rejeu.

**Sans changement.** Le rejeu rend exactement la première réponse, avec `rejoue: true` et l'identifiant compris :
- A1 et A2 : le propriétaire (P@societe, P@A1), pour un vendeur ;
- A3 et A4 : le responsable R@A1, pour un vendeur et pour un observateur ;
- A5 à A9 : AT et AS, pour un responsable, en société comme en panneau ;
- A10 : P, avec `administrateur.creer` ;
- A11 : une création en AT@A1, rejouée en AT@societe ;
- A12 : une création en P@societe, rejouée en P@A1.

**L'auteur a perdu quelque chose.** Le rejeu est identique, octet pour octet, à la demande neuve qui suit, et ne contient ni l'uuid ni l'identifiant du compte créé :

| Cas | Ce que l'auteur a perdu | Réponse |
|---|---|---|
| A13 | Création pour A1 rejouée en AT@A2 | `page.introuvable` |
| A14 | Jeton de R rejoué par V | `refus.autorisation` |
| B1, B1b | AT passe de tous à {A1} | `page.introuvable` |
| B2 | AS passe de {A1} à {A2} | `page.introuvable` |
| B3, B3b | Plus le droit de nommer (AT, AS en panneau) | `refus.autorisation` |
| B4 | Une case qu'il a donnée | `au_dela_des_siennes` |
| B5 | R devient vendeur | `refus.autorisation` |
| B6, B6b | AT devient vendeur de A1 | `page.introuvable` en société, `refus.autorisation` en panneau |
| B7, B8 | R suspendu, puis retiré | `page.introuvable` |
| B9, B10 | AT suspendu, puis retiré | `page.introuvable` |
| B11 | AS@A1 sorti de A1 | `page.introuvable` |
| B12 | R devient administrateur de A1 | `refus.autorisation` |

**Ce que la demande a rendu n'est plus visible.** Le rejeu répond comme une donnée absente (`page.introuvable`), sans rien rendre et sans rien écrire :
- C1 : le vendeur de R a été nommé responsable ;
- C2 : le responsable d'AT est devenu administrateur.

**Cas qui départagent** (C3 à C5) : le responsable créé par AT est ensuite suspendu, retiré, ou rétrogradé vendeur de A2. Le compte reste dans LP-01 et dans Lire pour AT, et le rejeu d'AT rend l'identifiant. Le rejeu suit donc ce qu'AT voit, ce qui est cohérent avec « tant que le compte reste dans sa portée ».

**Ce qui est seulement lu.** Les tests du correctif tiennent les mêmes familles : `jetons.test.js:327`, `:358`, et `REJEUX_DE_CHAQUE_GESTE_A_JETON`.

## Hors des huit points : un écart antérieur au correctif (mineur)

**Ce qui se passe.** LP-01 donne à un administrateur `mot_de_passe_est_l_identifiant` pour chaque membre de sa portée.
- Lu dans `demo/base/lectures-permises.js` : le champ n'est soumis à aucune condition, dans la liste des membres.
- Prouvé par `t09-lp01-mot-de-passe.js` : AT@societe lit cet état pour les 4 membres de la société A.

**Règle enfreinte.** `comptes-et-equipe.md` : « la liste de l'équipe l'indique au propriétaire et, pour un vendeur ou un observateur, au responsable de son établissement ».

**Gravité.** Ce n'est pas une fuite entre sociétés ni entre établissements, puisque la portée est respectée. Mineur.

**Correction proposée.** Projeter ce champ à `null` pour tout autre lecteur que le propriétaire, et écrire le test correspondant.

## Ce qui est prouvé, et ce qui est seulement lu

**Prouvé par sonde ou par mutation :**
- F1-a : `second/s01`, `t01`, `t07`.
- F1-b : `second/s02`, `t01` (B4), mutation T13.
- F1-c : `t10`, `t02` (E4), mutations T1 et T2 ; ses résidus : `t02` (E1, E2, E3).
- F4 : `t06`, `t06b`, `t08` ; ses résidus : `t08`, `t08b`.
- N1 : `t04`, `second/s04`, `second/s12` (valeur `null`), mutations T4 et T5.
- N2 : `t03`, `t05` (a, b), mutations T3 et T10 ; ses résidus : `t05` (a, c).
- N3 : `t04`, `second/s11`, `second/s05`, `t07`, mutations T6, T7 et T9.
- N4 : `t06`.
- `ecritsParLaDemande` : `t07`, mutation T8.
- Point 3 : `t01`, `t07`.
- LP-01 et l'état du mot de passe : `t09`.
- La reconstruction est reproductible : `git status` est resté vide après `build.py` et `build.py --publique`.

**Seulement lu :**
- `valider()` du moteur ne lève pas (`moteur.js:875-925`).
- `ecritsParLaDemande` ne sert qu'à `identifiantDuRejeu`, et l'unicité `(societe_id, jeton_de_creation)` le borne.
- Les colonnes json en service et leurs références déclarées ; `notifications.data` ne porte que des noms.
- Aucun écran n'appelle encore `Demonstration.comptes()`.
- La place des contrôles de `compte.creer` : celui de l'auteur est dans `cible`, ceux des données dans l'action.
- Le test générique des gestes à jeton existe dans `jetons.test.js`.

## Fichiers

- Rapport : `/tmp/claude-0/s/776445562285/scratchpad/troisieme-controle/rapport.md`
- Sondes du troisième contrôle :
  - `/tmp/claude-0/s/776445562285/scratchpad/troisieme-controle/sondes/commun.js`
  - `/tmp/claude-0/s/776445562285/scratchpad/troisieme-controle/sondes/t01-rejeu-matrice.js`
  - `/tmp/claude-0/s/776445562285/scratchpad/troisieme-controle/sondes/t02-cadre-du-rejeu.js`
  - `/tmp/claude-0/s/776445562285/scratchpad/troisieme-controle/sondes/t03-ecriture-puis-refus.js`
  - `/tmp/claude-0/s/776445562285/scratchpad/troisieme-controle/sondes/t04-balayage-uuid.js`
  - `/tmp/claude-0/s/776445562285/scratchpad/troisieme-controle/sondes/t05-session-avant-validation.js`
  - `/tmp/claude-0/s/776445562285/scratchpad/troisieme-controle/sondes/t06-base-fermee.js`
  - `/tmp/claude-0/s/776445562285/scratchpad/troisieme-controle/sondes/t06b-globaux.js`, avec `/tmp/claude-0/s/776445562285/scratchpad/troisieme-controle/sondes/vide.html`
  - `/tmp/claude-0/s/776445562285/scratchpad/troisieme-controle/sondes/t07-ecrits-par-la-demande.js`
  - `/tmp/claude-0/s/776445562285/scratchpad/troisieme-controle/sondes/t08-c7.py`
  - `/tmp/claude-0/s/776445562285/scratchpad/troisieme-controle/sondes/t08b-indexeddb.js`
  - `/tmp/claude-0/s/776445562285/scratchpad/troisieme-controle/sondes/t09-lp01-mot-de-passe.js`
  - `/tmp/claude-0/s/776445562285/scratchpad/troisieme-controle/sondes/t10-session-relue-et-cadre.js`
- Sondes du second contrôle relancées : `/tmp/claude-0/s/776445562285/scratchpad/troisieme-controle/sondes/second/s01-rejeu-administrateur.js`, `/tmp/claude-0/s/776445562285/scratchpad/troisieme-controle/sondes/second/s02-rejeu-controle-de-l-action.js`, `/tmp/claude-0/s/776445562285/scratchpad/troisieme-controle/sondes/second/s04-panneau-colonnes.js`, `/tmp/claude-0/s/776445562285/scratchpad/troisieme-controle/sondes/second/s05-lp16-et-code.js`, `/tmp/claude-0/s/776445562285/scratchpad/troisieme-controle/sondes/second/s09-rejeu-variantes.js`, `/tmp/claude-0/s/776445562285/scratchpad/troisieme-controle/sondes/second/s11-uuid-dans-les-json.js`, `/tmp/claude-0/s/776445562285/scratchpad/troisieme-controle/sondes/second/s12-principal-dans-lp01.js`.
  - `s03` et `s10` y sont aussi, mais ils ne passent plus le catalogue scellé.
  - Leurs versions adaptées sont `/tmp/claude-0/s/776445562285/scratchpad/troisieme-controle/sondes/t03-ecriture-puis-refus.js` et `/tmp/claude-0/s/776445562285/scratchpad/troisieme-controle/sondes/t10-session-relue-et-cadre.js`.
- Sorties (un fichier `.txt` par sonde, du même nom) :
  - `/tmp/claude-0/s/776445562285/scratchpad/troisieme-controle/sondes/sorties/t01-rejeu-matrice.txt`
  - `/tmp/claude-0/s/776445562285/scratchpad/troisieme-controle/sondes/sorties/t02-cadre-du-rejeu.txt`
  - `/tmp/claude-0/s/776445562285/scratchpad/troisieme-controle/sondes/sorties/t03-ecriture-puis-refus.txt`
  - `/tmp/claude-0/s/776445562285/scratchpad/troisieme-controle/sondes/sorties/t04-balayage-uuid.txt`
  - `/tmp/claude-0/s/776445562285/scratchpad/troisieme-controle/sondes/sorties/t05-session-avant-validation.txt`
  - `/tmp/claude-0/s/776445562285/scratchpad/troisieme-controle/sondes/sorties/t06-base-fermee.txt`
  - `/tmp/claude-0/s/776445562285/scratchpad/troisieme-controle/sondes/sorties/t06b-globaux.txt`
  - `/tmp/claude-0/s/776445562285/scratchpad/troisieme-controle/sondes/sorties/t07-ecrits-par-la-demande.txt`
  - `/tmp/claude-0/s/776445562285/scratchpad/troisieme-controle/sondes/sorties/t08-c7.txt`
  - `/tmp/claude-0/s/776445562285/scratchpad/troisieme-controle/sondes/sorties/t08b-indexeddb.txt`
  - `/tmp/claude-0/s/776445562285/scratchpad/troisieme-controle/sondes/sorties/t09-lp01-mot-de-passe.txt`
  - `/tmp/claude-0/s/776445562285/scratchpad/troisieme-controle/sondes/sorties/t10-session-relue-et-cadre.txt`
  - pour le second contrôle, `/tmp/claude-0/s/776445562285/scratchpad/troisieme-controle/sondes/sorties/second-s01-rejeu-administrateur.txt`, et de même pour s02, s04, s05, s09, s11 et s12
- Mutations (T1 à T13) :
  - liste : `/tmp/claude-0/s/776445562285/scratchpad/troisieme-controle/sondes/mutations.json`
  - script : `/tmp/claude-0/s/776445562285/scratchpad/troisieme-controle/sondes/muter.py`
  - résultats : `/tmp/claude-0/s/776445562285/scratchpad/troisieme-controle/sondes/resultats-mutations.txt`, aussi copiés dans `/tmp/claude-0/s/776445562285/scratchpad/troisieme-controle/sondes/sorties/resultats-mutations.txt`
