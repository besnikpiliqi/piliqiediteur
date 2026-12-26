# W30 · lot 2 · vérification du tour 7

Je suis un vérificateur indépendant et je ne corrige rien ici. Je travaille sur la copie des règles au commit 348f0bf0. Elle est restée propre : `git status` est vide et HEAD vaut 348f0bf0, avant comme après mon travail. Voici ce que j'ai relu :

- `reponses-tour7.md` : lu en entier.
- `proposition.json` (89 entrées) :
  - toutes les entrées sont contrôlées par script (§ 1) ;
  - j'ai lu en entier les lignes que change le tour 7 : `cabinets-suite.md` l. 48, 64 et 66 ; `tables-de-la-base-suite.md` l. 16 et 27 ; `isolation-cabinets.md` l. 39, 44 (entrée 88, nouvelle) et 81 ; `isolation-et-lectures.md` l. 51 ;
  - j'ai lu en entier les deux fichiers nouveaux et les lignes que citent les réponses :
    - `cabinets.md` l. 33 à 42 ;
    - `isolation-cabinets.md` l. 30 à 50 et 58 à 83 ;
    - `isolation-et-lectures.md` l. 46 et 57 ;
    - `equipe-du-cabinet.md` l. 61 et 72 ;
    - `tables-de-la-base.md` l. 90 ;
    - `abonnements.md` l. 72, 78 et 91 ;
  - j'ai lu en partie `isolation-cabinets.md` l. 1 à 29 et 51 à 57, et cherché par `grep`, dans les deux fichiers d'isolation, « vérifié et actif », « cabinet vérifié », « cabinet actif » et « état » ;
  - j'ai lu les parties « Tour 7 » des raisons des entrées 12, 16, 22, 26 et 87, et la raison de l'entrée 88.
- `proposition.md` : contrôlé par script ; j'ai lu « Comment lire ce document », « Couverture » et « Corrections du tour 7 ».
- `questions-lot2.md` : identique, octet pour octet, à sa copie d'avant le tour 7. `couverture-lot2.tsv` : comparé à sa copie d'avant le tour 7.
- Les mots de l'éditeur :
  - les quatre dernières sections de `decision-editeur-23-12-gratuit-et-commission.md`, à partir de « Nouvelle proposition de l'éditeur (23/12) : gratuit, mais seulement avec les clients déjà sur PILIQI » ;
  - dans `decisions-de-claude.md`, K5 à K8, E3 et E4, lus en entier.
- `verification-tour6.md` : sa forme, l'échelle de gravité de ses défauts et ses remarques (§ 4), pour ne pas relever de nouveau ce qui y est déjà tranché.

**Verdict : ok.** Aucun défaut n'est bloquant.

- Les quatre corrections du tour 7 sont faites, chacune par sa voie recommandée. Ce sont T7-1 à T7-4, c'est-à-dire V6-1 à V6-4 du tour 6. Chaque écart déclaré à la lettre est fondé (§ 2).
- Je relève cinq défauts, tous non bloquants (§ 3) :
  - **V7-1** : la clause nouvelle du déclencheur « Dossier au lien terminé » vise un dossier encore lié, mais elle reprend des exceptions écrites pour un dossier déjà terminé. Lue à la lettre, elle refuse le passage du dossier « au lien terminé » par la tâche du départ, et donc tout départ. Elle refuse aussi la recopie d'un SIREN corrigé. Son « hors celles » est ambigu. Né de T7-2.
  - **V7-2** : entre l'effet du départ et le passage de la tâche, le cabinet n'est plus actif, mais sa société n'est pas encore en lecture seule. L'avoir, le paiement noté et, sur un dossier au lien déjà terminé, la note de la répartition restent donc permis. Résidu de V6-4, hors de sa lettre.
  - **V7-3** : la base ne garantit pas que la copie de l'instant sur le dossier égale l'instant du lien. Un second passage « Résiliée » qui garde l'instant du premier n'a pas de test. Né de T7-2 et T7-3.
  - **V7-4** : la date du départ, que lit une naissance faite depuis le contexte du client après l'effet du départ, n'est pas nommée parmi les lectures permises. Antérieur au tour 7 (T6-2), mais T7-4 en fait le seul signe que le cabinet n'est plus actif.
  - **V7-5** : quand la naissance d'un lien nouveau finit le lien du départ « comme le ferait la tâche », le client reçoit l'avis du jour d'effet (« a quitté PILIQI… se règle avec lui hors de PILIQI ») au moment même où il se relie au même cabinet. Né de T7-2.
- Les remarques, qui ne sont pas des défauts, sont au § 4. Les mots de l'éditeur sont relus au § 5, et le droit, la base et l'isolation au § 6.

## 1. Contrôles mécaniques refaits par mes propres scripts

Mes scripts sont dans `/tmp/claude-0/s/776445562285/scratchpad/verif7/`. Je les ai écrits pour ce tour, et aucun n'écrit dans `regles-w30` :
- `appliquer.py` et `appliquer_avant.py` appliquent une proposition sur une copie des règles et contrôlent chaque entrée ;
- `diff_entries.py` compare les deux propositions, entrée par entrée ;
- `controles2.py` contrôle l'historique, les adresses e-mail, les modèles d'IA, les questions, le nombre de lignes et les tailles ;
- `typo_refs.py` contrôle la typographie et les renvois.

- **Application des entrées.**
  - J'applique les 89 entrées du tour 7 sur une copie (`apres/`), et les 88 d'avant le tour 7 sur une autre (`avant7/`).
  - Chaque entrée a les six clés. Chaque « avant » d'une ligne numérotée est la ligne du commit, mot pour mot, y compris celui de l'entrée 88 (`isolation-cabinets.md` l. 44). Chaque « avant » d'une entrée « fin » ou « nouveau » est vide.
  - Il n'y a aucun doublon (fichier, ligne), aucune ligne vidée et aucun « apres » égal à son « avant ».
  - Chaque ligne remplacée garde son retrait et sa marque de liste.
  - Seuls deux « apres » contiennent un saut de ligne : les deux lignes du tableau de `CLAUDE.md` (entrées 32 et 33). La règle « aucune ligne ajoutée au milieu » ne vise que `.claude/rules/`. Ce n'est donc pas un défaut.
- **Ce que change le tour 7.**
  - Dans le JSON, seuls changent `apres` et `raison`, dans les entrées 12, 16, 22, 26 et 87 ; l'entrée 88 est ajoutée à la fin. Les « avant » des 88 entrées d'avant sont identiques.
  - `diff -rq` entre `avant7/` et `apres/` ne trouve que quatre fichiers : `cabinets-suite.md` (l. 48, 64 et 66), `tables-de-la-base-suite.md` (l. 16 et 27), `isolation-cabinets.md` (l. 39, 44 et 81) et `isolation-et-lectures.md` (l. 51). C'est exactement ce que dit `reponses-tour7.md`.
  - `cabinets-suite.md` garde ses 68 lignes et `tables-de-la-base-suite.md` ses 27.
- **Lettre des corrections demandées.**
  - L'« apres » de l'entrée 87 est, au caractère près, le texte que demandait V6-1, son retrait « - » compris.
  - L'entrée 16 dit « l'instant de la naissance de ce lien », et plus « l'instant de sa naissance ».
  - L'entrée 88 contient « (dénomination, SIREN, date du lien et instant de la naissance du lien, voir « Tables de la base, suite », « Instants du départ d'un cabinet ») ».
  - À `cabinets-suite.md` l. 48, l'ancienne phrase « la naissance étant refusée depuis l'effet » a disparu ; la nouvelle y est mot pour mot. Les ajouts des l. 64 et 66 y sont aussi mot pour mot.
- **Tailles** (`len()` du texte).
  - `cabinets-suite.md` passe à 25 121, `tables-de-la-base-suite.md` à 19 257, `isolation-cabinets.md` à 34 824 et `isolation-et-lectures.md` à 30 291. Ce sont les chiffres des réponses et du tableau de `proposition.md`.
  - `cabinets.md` reste à 39 989 et `vitesse-et-tables-de-totaux.md` à 39 907. Aucun des fichiers `.md` de `.claude/rules/` n'atteint 40 000.
- **Typographie des neuf lignes changées.** Guillemets, parenthèses et accents graves sont équilibrés. Il n'y a ni double espace, ni guillemet collé, ni mot doublé, ni espace final, et chaque ligne finit par un point ou un point-virgule.
- **Renvois.** « Instants du départ d'un cabinet », « Verrous d'un dossier » et « Dossier au lien terminé » sont des puces de `tables-de-la-base-suite.md`. « Verrous du départ » et « Seulement ses clients liés » sont dans `cabinets-suite.md`. « Un cabinet validé » ouvre `cabinets.md` l. 31.
- **Interdits.**
  - Il n'y a ni adresse e-mail ni identifiant de modèle d'IA dans les « apres », `proposition.md`, `reponses-tour7.md`, `questions-lot2.md` et `couverture-lot2.tsv`.
  - Les « apres » ne contiennent ni code de tour (Tn-m, Vn-m), ni date de décision. Deux mots relevés par mon script ne sont pas des défauts :
    - « relecture » est ici le mot technique (« la relecture du lien ») ;
    - « 24/12/2026 », dans `lois-a-relire-suite.md`, est la date de la version d'une loi lue, et non celle d'une décision.
  - Chaque question citée a sa section dans `questions-lot2.md`.
- **Restes.** Je bâtis l'état final complet (`etat-complet/`) : la copie des règles au commit (`CLAUDE.md`, `.claude/rules/`, `.claude/feuille-de-route.md`), puis les 31 fichiers touchés par-dessus, soit 61 fichiers de règles. Un `grep -rniE` n'y trouve aucune forme retirée : « dossier non lié », « non liée », « non liés », « Inviter sur PILIQI », « Je vends moi-même », « Je facture moi-même », « trois mois offerts », « liés ou non », « crée et travaille ».
- **`proposition.md`.**
  - Chaque « avant » et chaque « apres » des 89 entrées s'y lit. Pour les deux lignes du tableau de `CLAUDE.md`, je l'ai vérifié ligne par ligne.
  - Il dit 89 entrées, 988 lignes de couverture et la section « Corrections du tour 7 ».
- **`couverture-lot2.tsv`.**
  - Il y a 988 lignes de données : 670 « laissée », 310 qui citent le plan, 5 « correction du tour 1 », 2 « correction du tour 6 » et 1 « correction du tour 7 ».
  - Seules changent les deux lignes de `isolation-et-lectures.md` l. 51. La seule ajoutée cite `isolation-cabinets.md` l. 44.
- **Contrôle de l'étude.** En simple recoupement, `outils/controle.py proposition.json` rend « AUCUNE ERREUR ».

## 2. Les corrections du tour 7

### T7-1 (V6-1) · fermé

- **`isolation-et-lectures.md` l. 51 : à la lettre.**
  - Les trois vérifications communes, case ou partage, établissement visé et rôle, viennent avant « et, pour un compte du cabinet ». Elles valent donc pour l'expert-comptable déclaré.
  - « L'instant de la naissance du lien » ne peut plus se lire comme celle du compte.
  - La phrase que cite `tables-de-la-base-suite.md` (« relit, dans sa transaction, la ligne du lien ») est gardée.
- **`isolation-cabinets.md` l. 39 : à la lettre.**
- **`isolation-cabinets.md` l. 44 : entrée nouvelle, fondée.**
  - La liste lit l'instant de la naissance, sur une ligne de la société cliente (l. 46), pour tenir pour fini un lien du départ. La l. 57 veut ce champ nommé.
  - La marque ajoutée suit l'usage du tour 6 : la partie nouvelle porte la sienne.
  - Une ligne de couverture nouvelle la cite, sans déplacer aucune ligne.

### T7-2 (V6-2) · fermé sur les deux points, mais avec un défaut nouveau (V7-1)

- **(a) La production d'un dossier du départ est refusée au cabinet réactivé.** C'est fait par la clause nouvelle de la l. 16 et par la copie de l'instant sur le dossier (l. 27), première voie de la correction.
- **(b) Un lien nouveau avec le même client.** Il met d'abord fin au lien du départ, dans la même transaction. C'est `cabinets.md` l. 41, étendu au même cabinet.
  - L'ordre des verrous est celui de la l. 18 : société cliente, puis société du cabinet en partage, puis invitation ou demande, puis lien, puis dossier.
  - La tâche, par lien, verrouille d'abord la société cliente. Les deux gestes s'y sérialisent : pas d'interblocage, et le lien finit une seule fois.
  - La reliaison trouve un dossier « au lien terminé », comme le veut `equipe-du-cabinet.md` l. 61.
- **Les écarts déclarés à la lettre.**
  - « Avec les mêmes exceptions » : fondé. Sans elles, la tâche ne pourrait passer « Close » les honoraires à facturer ni tenir le montant à régler. Ces exceptions ne suffisent pourtant pas : voir V7-1.
  - « Hors celles d'un compte de la société cliente » : fondé sur le fond. Le client écrit dans des tables du dossier (`isolation-cabinets.md` l. 58 à 60), avec un auteur de sa société (`isolation-et-lectures.md` l. 46), et trouve le lien actif jusqu'à la tâche. Mais la tournure est ambiguë : voir V7-1, point (c).
  - La copie placée dans « Instants du départ d'un cabinet » : fondé.
  - « La même valeur, jamais un second appel de l'horloge » : fondé, car `clock_timestamp()` change à chaque appel. La base ne garde pourtant pas cette égalité : voir V7-3.
  - « Dans la transaction de cette naissance » : fondé. La fin et la naissance doivent se faire ensemble, à cause de l'index « au plus un lien actif ».
  - Les deux instants nommés à `isolation-cabinets.md` l. 81 : fondé, par la l. 57.
  - « Une réponse du client acceptée tant que ce lien n'est pas fini », dans les tests : fondé.
- **L'autre voie (refuser la naissance) n'est pas prise.** Le choix est raisonné, et ne touche ni à l'argent ni au droit d'un tiers : aucune question n'est due.

### T7-3 (V6-3) · fermé, avec un complément de garde et de test (V7-3, point b)

- Le déclencheur, et non une contrainte de contrôle, est le bon outil. `tables-de-la-base.md` l. 90 interdit qu'une contrainte de contrôle lise une autre ligne, et l'état peut être tenu ailleurs que sur `societes`.
- La place de la clause et « ainsi que » au lieu d'un second « et » : fondés, sans changement de sens.
- Les tests gagnent les deux cas demandés.

### T7-4 (V6-4) · fermé pour la facture, la fiche, les gestes chez le client et la naissance ; résidu en V7-2

- « Un cabinet dont le départ a pris effet n'étant plus actif » est à la lettre.
- Le renvoi « (voir `cabinets.md`) » se tient : `cabinets.md` l. 35 compte le cabinet résilié parmi ceux qui ne sont pas actifs, et « Quitter PILIQI » remplace pour lui « Résilier » (`cabinets-suite.md` l. 47).
- Le test de la l. 64 est à la lettre.
- La paire de concurrence « départ et facture au jour d'effet, la facture émise ou refusée selon l'ordre » est un écart fondé. Deux cas se présentent :
  - si la tâche a écrit le passage avant que la facture appelle `verrouiller_lien_actif`, celle-ci ne rend plus le lien, et la facture est refusée ;
  - sinon, la facture tient le lien en partage, et la tâche attend qu'elle soit écrite pour le verrouiller en écriture.

## 3. Défauts relevés

### V7-1 · Le déclencheur « Dossier au lien terminé », étendu au dossier encore lié, refuse le passage « au lien terminé » et la recopie d'un SIREN (non bloquant)

- **Fichier :** `tables-de-la-base-suite.md` l. 16 (entrée 26). Voir aussi `cabinets-suite.md` l. 35 et 48, `tables-de-la-base-suite.md` l. 20 et `isolation-cabinets.md` l. 77.
- **Description.**
  - Avant le tour 7, le déclencheur ne visait qu'un dossier déjà « au lien terminé ». La fin du lien elle-même échappait donc à sa portée, puisque le dossier était encore « lié » quand il passait « au lien terminé ». Ses exceptions ne nomment que ce qui suit ce passage : le passage « Close » des honoraires à facturer, la tenue du montant à régler et la reliaison.
  - La clause nouvelle vise un dossier **encore lié**, « avec les mêmes exceptions, hors celles d'un compte de la société cliente ».
  - Le déclencheur couvre bien la ligne du dossier elle-même. Ses exceptions nomment en effet des écritures sur cette ligne : la colonne du montant à régler (l. 24) et la reliaison (l. 17). Il n'aurait pas à les excepter s'il ne la couvrait pas.
  - Trois écritures légitimes manquent donc :
    - **(a) Le passage du dossier « au lien terminé », dans la transaction qui finit son lien.**
      - Dès que la tâche du départ écrit le passage « Résiliée », tous les liens du cabinet sont nés avant lui. Chaque transaction de la tâche, qui « met fin aux seuls liens nés avant [ce passage] … puis le dossier » (`cabinets-suite.md` l. 48), écrit donc sur un dossier que vise la clause nouvelle, sans aucun compte de la société cliente. Lue à la lettre, la règle refuse chaque fin de lien de la tâche, et donc **tout départ**, pas seulement après une réactivation.
      - La voie de T7-2 tombe de même quand la naissance est l'acceptation d'une demande par le cabinet, qui n'est pas un compte du client.
      - Tombe aussi, dans cette fenêtre, une fin « née d'une cause qui touche sa société » appliquée par une tâche ou par l'éditeur (`cabinets-suite.md` l. 35, `isolation-cabinets.md` l. 77).
      - Les tests de `cabinets-suite.md` l. 64 (« chaque lien fini dans sa propre transaction ») échoueraient : la règle du déclencheur contredit alors celle de la tâche.
    - **(b) La recopie du SIREN corrigé** (`tables-de-la-base-suite.md` l. 20). La procédure de l'éditeur le recopie « dans le dossier dont le lien avec cette société n'a pas pris fin ». Dans la base, le lien du départ est encore actif jusqu'à la tâche. La procédure n'est pas un compte du client : elle est refusée, en erreur technique.
    - **(c) La tournure.** Dans « avec les mêmes exceptions, hors celles d'un compte de la société cliente », « celles » suit immédiatement « exceptions ». Le lecteur doit deviner qu'il désigne les « écritures ».
- **Correction.**
  1. À la l. 16, remplacer la clause ajoutée par :

     « ; il refuse de même ces écritures pour un dossier encore lié dont le lien est né avant le dernier passage « Résiliée » de la société du cabinet, d'après l'instant de la naissance de ce lien que le dossier recopie (ci-dessous, « Instants du départ d'un cabinet »), sauf celles d'un compte de la société cliente et, outre les mêmes exceptions, le passage de ce dossier « au lien terminé » dans la transaction de la fin de son lien et la recopie du SIREN corrigé de sa société (ci-dessous) »

     La marque ne change pas.
  2. Ajouter aux tests de `cabinets-suite.md` l. 64, après « sans erreur technique » :

     « , le déclencheur en place : la tâche du départ qui finit un lien né avant le passage, son dossier passé « au lien terminé » sans erreur, la naissance par l'acceptation d'une demande par le cabinet, une cause qui touche la société cliente appliquée par sa tâche et la correction du SIREN de ce client, chacune sans erreur technique »

  - Autre voie : réserver la clause nouvelle aux écritures d'un compte du cabinet (« il refuse de même les écritures d'un compte du cabinet dans ces tables… »). Elle exclut d'un coup les tâches, l'éditeur et le client. Le lot qui crée le déclencheur doit alors porter le compte dans le contexte de la transaction.
  - Décision de Claude, technique : aucune question.
- **Gravité.** Non bloquant, à l'échelle du tour 6 (V6-2, une erreur technique, et V6-3, des liens rouverts sans bruit, l'étaient). L'intention est explicite à `cabinets-suite.md` l. 48 et 52, une seule clause la rétablit, et les tests de la l. 64 l'auraient révélée à la CI.

### V7-2 · Entre l'effet du départ et la tâche, la société du cabinet n'est pas encore en lecture seule (non bloquant)

- **Fichier :** `cabinets-suite.md` l. 48. Voir aussi les l. 23, 49, 50 et 53 de ce fichier, `cabinets.md` l. 35, et la l. 23 de `tables-de-la-base-suite.md`.
- **Description.**
  - T7-4 rend le cabinet « plus actif » dès l'effet du départ. Mais `cabinets.md` l. 35 et `cabinets-suite.md` l. 23 laissent à un cabinet qui n'est pas actif les gestes permis le lien fini : avoir, paiement noté, lien de paiement, relance, note de la répartition, avoir d'acompte, imputation et remboursement noté d'un crédit. Ces gestes ne sont bornés que par « tant que sa société et l'établissement de la facture ne sont pas en lecture seule ».
  - Or la société ne devient « Résiliée », et donc en lecture seule, que par la tâche (l. 53). Le déclencheur de la répartition (`tables-de-la-base-suite.md` l. 23) lit lui aussi la lecture seule.
  - Entre la fin du jour d'effet et le passage de la tâche, un paiement peut donc se noter, et un avoir s'émettre daté du lendemain. La note de la répartition le peut aussi, sur un dossier dont le lien a déjà pris fin avant le départ : sur un dossier encore lié, la l. 23 la refuse déjà, puisque le lien n'a pas pris fin. Cela contredit :
    - la l. 49 : « le paiement d'une facture encore due après la date d'effet ne se note plus dans PILIQI » ;
    - la l. 50 : « au jour où le départ prend effet, sa société passe en lecture seule ».
  - C'est le défaut de V6-4, sur les gestes que T7-4 ne couvre pas.
- **Correction.**
  1. À la l. 48, remplacer « un cabinet dont le départ a pris effet n'étant plus actif (voir `cabinets.md`), même avant que la tâche passe sa société « Résiliée », jusqu'à sa réactivation » par :

     « un cabinet dont le départ a pris effet n'étant plus actif (voir `cabinets.md`), et sa société étant dès cet effet en lecture seule, même avant que la tâche la passe « Résiliée », jusqu'à sa réactivation »

  2. À `tables-de-la-base-suite.md` l. 23, après « est en lecture seule », ajouter :

     « , départ de la société du cabinet ayant pris effet compris »

     C'est un déclencheur, qui peut lire la date.
  3. Ajouter aux tests de la l. 64 :

     « un paiement noté, un avoir et, sur un dossier au lien déjà terminé, une note de la répartition permis au dernier instant du jour d'effet et refusés au premier instant du lendemain, la tâche pas encore passée »

  - Décision de Claude, technique : aucune question.

### V7-3 · La copie de l'instant sur le dossier et le second passage « Résiliée » ne sont pas gardés par la base (non bloquant)

- **Fichier :** `tables-de-la-base-suite.md` l. 27 (voir l. 16 et 17).
- **Description.**
  - **(a) La copie.** Que la copie égale l'instant du lien (« la même valeur ») n'est garanti que par le code et par un test. La base n'exige que deux choses : une colonne jamais nulle, et aucun changement hors d'une reliaison.
    - Une copie fausse passe sans bruit : un second appel de l'horloge, cas que décrit `reponses-tour7.md` lui-même, `now()`, ou une reliaison qui oublie la copie.
    - Le déclencheur de la l. 16 juge alors mal le dossier. Une copie plus tardive rouvre au cabinet réactivé la production d'un dossier du départ. Une copie plus ancienne bloque un dossier dont le lien est né après la réactivation.
    - C'est le défaut de V6-3, sur une autre colonne.
  - **(b) Le second passage.** Après une réactivation, la colonne porte déjà l'instant du premier passage. Un déclencheur qui ne vérifierait qu'un instant non nul laisserait passer un second passage qui garde l'ancien instant. La tâche ne finirait alors pas les liens nés entre la réactivation et le second départ, contre K5. La règle dit « l'instant de ce passage soit écrit », mais ses tests ne nomment que le passage sans instant.
- **Correction.**
  1. À la l. 27, après « dans une colonne jamais nulle », ajouter :

     « , que garde la clé du dossier vers son lien, étendue à cette copie (voir « Dossiers du cabinet ») »

     Et, à la l. 17, la clé du dossier vers son lien, « (societe_id, lien_id, client_societe_id) → liens_cabinet (cabinet_id, id, societe_id) », est remplacée par :

     « (societe_id, lien_id, client_societe_id, copie de l'instant de la naissance) → liens_cabinet (cabinet_id, id, societe_id, instant de la naissance), vers l'unicité de ces quatre colonnes, que porte la table des liens en plus de (cabinet_id, id, societe_id) »

     - La clé à quatre colonnes remplace celle à trois du dossier, qu'elle contient ; les autres tables qui visent un lien gardent l'unicité (cabinet_id, id, societe_id).
     - L'instant du lien ne change jamais une fois écrit : la clé tient à la naissance comme à chaque reliaison.
     - Autre voie, qui laisse la l. 17 telle quelle : un déclencheur qui compare la copie à l'instant du lien, à la naissance du dossier et à chaque reliaison.
  2. Dans la même ligne, remplacer « sans que l'instant de ce passage soit écrit dans la même transaction » par :

     « sans qu'un instant nouveau, postérieur au précédent s'il y en a un, soit écrit dans la même transaction »

  3. Ajouter aux tests de la même ligne :

     « une copie qui diffère d'une microseconde de l'instant de son lien refusée, et un second passage « Résiliée », après une réactivation, qui garde l'instant du premier refusé »

  - Décision de Claude, technique : aucune question.

### V7-4 · La date du départ, lue par une naissance après l'effet, n'est pas nommée (non bloquant)

- **Fichier :** `isolation-cabinets.md` l. 81 (entrée 22). Voir aussi `cabinets-suite.md` l. 48 et `isolation-et-lectures.md` l. 57.
- **Description.**
  - Une naissance peut venir d'un geste du client : acceptation d'une invitation, ajout de « Votre comptable » sur une invitation « En attente », acceptation par la société d'une demande ou désignation d'un cabinet.
  - Elle relit alors, depuis le contexte du client et sous verrou partagé, la ligne du cabinet : « qu'il est actif et la date de son départ » (`cabinets-suite.md` l. 48).
  - Depuis T7-4, entre l'effet du départ et le passage de la tâche, seule cette date dit que le cabinet n'est plus actif.
  - Or la l. 81 ne nomme cette date que « entre la confirmation et l'effet du départ », pour les pages et pour l'avis à la naissance du lien. La lecture de la date après l'effet, qui sert à refuser la naissance, n'y est pas nommée, et je ne la trouve dans aucune autre ligne des deux fichiers d'isolation. L'état de vérification du cabinet, lui, est nommé (l. 47) ; je ne relève que la date.
  - La l. 57 veut chaque lecture hors portée nommée et limitée. C'est le même raisonnement que V6-1 pour la l. 44.
  - Antérieur au tour 7 (T6-2).
- **Correction.** À la l. 81, après « pour le prévenir à la naissance du lien », ajouter :

  « ; à la naissance d'un lien par un geste de la société, la date du départ confirmé du cabinet, même après son effet et jusqu'au passage « Résiliée », pour la refuser à un cabinet qui n'est plus actif (voir `cabinets-suite.md`, « Verrous du départ ») »

  - Le fichier est à 34 824 caractères.
  - La marque gagne « lectures de la naissance : décision de Claude ».
  - Décision de Claude, technique : aucune question.

### V7-5 · Le client relié au même cabinet reçoit l'avis du départ (non bloquant)

- **Fichier :** `cabinets-suite.md` l. 48 (voir l. 52 et 64).
- **Description.**
  - La naissance d'un lien nouveau met fin au lien du départ « comme le ferait la tâche, avec les effets d'une fin décidée du côté du cabinet ».
  - La l. 52 dit, à part de ces effets, que la tâche prévient chaque client au jour d'effet : « Votre cabinet [dénomination] a quitté PILIQI : votre lien avec lui a pris fin le JJ/MM/AAAA. … ce qu'il ne vous a pas encore remis se règle avec lui hors de PILIQI. » C'est « comme le ferait la tâche » qui emporte cet avis.
  - Le client le lit au moment même où il se relie à ce cabinet, revenu sur PILIQI, et où son dossier est relié avec ses travaux. L'avis est faux sur deux points : le cabinet n'a pas quitté PILIQI, et ce qui reste se règle dans PILIQI.
  - Le test de la l. 64 ne dit que « sans erreur technique ».
- **Correction.** Le client reste prévenu de la fin du lien précédent, que la l. 52 fonde sur le décret n° 2012-432, art. 156, mais par un avis vrai.
  1. À la l. 48, après « avec les effets d'une fin décidée du côté du cabinet », ajouter :

     « , le propriétaire du client lisant alors dans son « À faire » et par e-mail, au lieu de l'avis du jour d'effet, « Votre lien précédent avec [dénomination] a pris fin le JJ/MM/AAAA ; un nouveau lien avec lui est né. », la date étant le jour d'effet du départ »

  2. Au test de la l. 64, après « puis relie son dossier », ajouter :

     « , le client prévenu par l'avis du lien précédent et non par celui du jour d'effet »

  - La vigilance n'est pas touchée : la relation, sans fin notée, est reprise par la nouvelle (`tables-de-la-base-suite.md` l. 19).
  - Décision de Claude (message) : aucune question.

## 4. Remarques (pas des défauts)

- **R1 · Le tableau de `CLAUDE.md`.** La ligne de « Tables de la base, suite » (entrée 32) dit « lectures de la fin du lien et du départ d'un cabinet », sans nommer les instants du départ ni la copie de l'instant sur le dossier. On pourrait y ajouter « instants du départ d'un cabinet ». Ce n'est pas exigé.
- **R2 · La vérification « dans la même transaction » (T7-3).** J'approuve la remarque R2 des réponses. Si l'état est tenu hors de `societes`, il faudra un déclencheur de contrainte différé ; la fiche de la table le dira.
- **R3 · Une facture à cheval sur minuit.** Le test de T7-4 fige l'horloge. En marche réelle, le contrôle « actif » et la date de la facture doivent venir du même instant de la transaction. Sinon, une facture jugée au dernier instant du jour d'effet pourrait porter la date du lendemain. C'est à dire dans la fiche du geste, pas dans les règles.
- **R4 · Le lot 1 bis.** La remarque R1 des réponses (« [prix] HT » à `cabinets-suite.md` l. 31) reste ouverte, pour le lot qui se commite le second.

## 5. Les mots de l'éditeur

- Rien du tour 7 ne touche à la gratuité du cabinet, à la commission, ni à la place : le lot 1 n'est pas réécrit.
- Le cabinet ne travaille et ne facture qu'avec ses clients liés. T7-2 et T7-4 le renforcent : un cabinet parti, même réactivé, ne retrouve aucun lien (K5) et n'émet plus rien après le jour d'effet (E1, version stricte ; K7).
- « Un dépôt du cabinet ne se refuse jamais, même place pleine » (précision du 24/12). Le refus d'un dépôt du cabinet sur le dossier d'un lien du départ ne tient pas à la place mais à la fin du lien (`isolation-cabinets.md` l. 79). Il n'y a pas de contradiction.
- « PILIQI note seulement le paiement d'une facture. » V7-2 demande justement que ce geste suive la date d'effet du départ (`cabinets-suite.md` l. 49).
- Aucune question nouvelle n'est due. QW30-6 à QW30-13 et E1 à E4 ne changent pas.

## 6. Droit, base, isolation

- **Vigilance (CMF, L. 561-12).**
  - Le départ ne note pas la fin de la relation : la date de la fin du lien n'en tient lieu que pour l'effacement (`cabinets-suite.md` l. 51 ; test de la l. 64, « relation sans fin notée »).
  - La voie de T7-2 relie le dossier. La relation, sans fin notée, est « reprise par la nouvelle relation » (`tables-de-la-base-suite.md` l. 19), et ses pièces passent à la nouvelle.
  - Aucune pièce n'est donc effacée trop tôt.
- **RGPD, art. 28, § 3, g.** Le cabinet réactivé ne lit rien d'un lien du départ. Le lien nouveau ne naît qu'après la fin de l'ancien, dans la même transaction.
- **PostgreSQL.**
  - `clock_timestamp()` est le bon choix pour ordonner deux instants pris sous des verrous qui s'excluent.
  - `FOR NO KEY UPDATE` laisse passer `FOR KEY SHARE`.
  - Les ordres de verrous ne forment aucun cycle :
    - naissance : société cliente, société du cabinet en partage, invitation, ancien lien, dossier ;
    - tâche du départ, par lien : société cliente, lien, dossier ;
    - réactivation : société du cabinet en écriture, puis dossiers.
  - La contrainte de contrôle ne lit pas d'autre ligne (l. 90). Les gardes qui en lisent une sont des déclencheurs.
  - Les défauts de la base relevés ici sont V7-1 et V7-3.
- **Isolation.**
  - Le déclencheur de la l. 16 ne lit que le dossier et la ligne de la société du cabinet, dans son propre contexte : il ne fait aucune lecture hors portée nouvelle.
  - Les lectures de la naissance de T7-2 sont nommées à la l. 81 ; celle de la date du départ après l'effet ne l'est pas (V7-4).
  - Aucun écran ni message du panneau d'un établissement ne révèle un autre établissement ou une autre société.
