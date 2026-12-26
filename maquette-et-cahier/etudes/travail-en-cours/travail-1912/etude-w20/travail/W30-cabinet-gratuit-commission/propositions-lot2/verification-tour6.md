# W30 · lot 2 · vérification du tour 6

Je suis un vérificateur indépendant et je ne corrige rien ici. Je travaille sur la copie des règles au commit 348f0bf0, restée propre : `git status` est vide et HEAD vaut 348f0bf0, avant comme après mon travail. Voici ce que j'ai relu :

- `reponses-tour6.md` : lu en entier.
- `proposition.json` (88 entrées) :
  - toutes les entrées sont contrôlées par script (§ 1) ;
  - j'ai lu en entier les lignes que change le tour 6 : `cabinets-suite.md` l. 48, 64 et 66, `tables-de-la-base-suite.md` l. 18 et 27, `isolation-cabinets.md` l. 39 et 81, `isolation-et-lectures.md` l. 51 (entrée 87, nouvelle) ;
  - j'ai lu en entier leurs voisines et les lignes qu'elles citent : `cabinets-suite.md` l. 18 à 23, 35, 43 à 53 et 57 à 68 ; `tables-de-la-base-suite.md` l. 14 à 26 ; `isolation-cabinets.md` l. 33, 41 à 44, 77 et 78 ; `isolation-et-lectures.md` l. 46 et 57 ; `cabinets.md` l. 34, 35, 41, 42 et 61 ; `equipe-du-cabinet.md` l. 61 et 72 ; la dernière puce de `production-comptable-du-cabinet.md` ; `abonnements.md` l. 81 ; `tables-de-la-base.md` l. 83 à 110 et 178 à 200 ;
  - j'ai lu en partie, ou cherché par `grep`, sans les lire en entier : `cabinets.md` l. 31, 32, 44 à 56, 69, 70, 77 et 95 ; `isolation-cabinets.md` l. 21 à 37, hors la l. 33 ; `abonnements.md` l. 91 ; `outillage.md` l. 66, pour la seule phrase citée ; `inscription-et-verification.md` l. 40 ; `demandes-repetees.md`, cherché par `grep` sur « verrou » ;
  - j'ai lu les parties « Tour 6 » des raisons des entrées 12, 16, 22 et 26, et la raison de l'entrée 87.
- `proposition.md` : contrôlé par script, comparé à sa copie d'avant le tour 6 ; j'ai lu « Corrections du tour 6 », le tableau des tailles et, dans « Tables et base » et « Tests », les puces que change le tour 6.
- `questions-lot2.md` : identique à sa copie d'avant le tour 6. `couverture-lot2.tsv` : comparé à sa copie d'avant le tour 6.
- Les mots de l'éditeur : les dernières sections de `decision-editeur-23-12-gratuit-et-commission.md` et, dans `decisions-de-claude.md`, la liste de l'option A à l'ordre des lots (K1 à K8, E3, E4, C1 à C23, PO, lignes à retirer, ordre).
- `verification-tour5.md`, § 4 à 6, pour ne pas relever de nouveau ce qui y est déjà tranché en remarque.

**Verdict : ok.** Aucun défaut n'est bloquant.

- Les six défauts du tour 6 sont fermés. Ce sont T6-1 à T6-6, c'est-à-dire V5-1 à V5-6 du tour 5. Chacun suit sa voie recommandée, et chaque écart déclaré à la lettre est fondé (§ 2).
- Je relève quatre défauts, tous non bloquants (§ 3) :
  - V6-1 : la place de la clause nouvelle de `isolation-et-lectures.md` l. 51 rend la ligne ambiguë, au détriment de l'expert-comptable déclaré ; deux « sa naissance » ambigus ; la liste de `isolation-cabinets.md` l. 44 ne nomme pas l'instant. Né du tour 6, sur la lettre que proposait V5-1 lui-même.
  - V6-2 : après une réactivation, la fenêtre reste ouverte hors de « chez ce client » : la production du dossier et un lien nouveau avec le même client. Résidu de V5-1, hors de sa lettre.
  - V6-3 : l'instant du passage « Résiliée » n'est protégé qu'à moitié. Né de T6-3, qui ferme V5-3 pour la naissance mais pas pour le passage.
  - V6-4 : entre la fin du jour d'effet et le passage de la tâche, le cabinet facture encore, après la date de fin qu'on annonce au client ; et `proposition.md` annonce un test absent des règles. Antérieur au tour 6, mais T6-2 le rend visible, et R1 des réponses invite à le juger.
- Les remarques, qui ne sont pas des défauts, sont au § 4. Les mots de l'éditeur sont relus au § 5, le droit, PostgreSQL et l'isolation au § 6.

## 1. Contrôles mécaniques refaits par mes propres scripts

Mes scripts sont dans `/tmp/claude-0/s/776445562285/scratchpad/verif-lot2-t6/outils/`. Je les ai écrits pour ce tour, et aucun n'écrit dans `regles-w30` :

- `appliquer6.py` : applique une proposition sur une copie des règles et contrôle chaque entrée ;
- `diff_json6.py`, `diff_lignes6.py` : comparent les deux propositions, entrée par entrée, puis les deux états, mot à mot ;
- `tailles6.py`, `typo6.py`, `interdits6.py`, `md6.py`.

- **Application des entrées.**
  - J'applique les 88 entrées du tour 6 sur une copie des règles (`etat-final/`), et les 87 d'avant le tour 6 sur une autre copie (`etat-avant/`). Les deux applications rendent 0 erreur.
  - Chaque entrée a les six clés, et ses questions sont une liste.
  - Chaque « avant » d'une ligne numérotée est la ligne du commit, mot pour mot, y compris celui de l'entrée 87 (`isolation-et-lectures.md` l. 51). Chaque « avant » d'une entrée « fin » ou « nouveau » est vide.
  - Il n'y a aucun doublon (fichier, ligne), aucune ligne vidée, aucune ligne vide remplie.
  - Aucun « apres » ne contient de saut de ligne, hors « nouveau » et les deux lignes du tableau de `CLAUDE.md`.
  - Chaque ligne remplacée garde son retrait et sa marque de liste, sans espace final.
- **Ce que change le tour 6.**
  - Dans le JSON, seuls changent `apres` et `raison`, dans les entrées 12 (`cabinets-suite.md`), 16 (`isolation-cabinets.md` l. 39), 22 (`isolation-cabinets.md` l. 81) et 26 (`tables-de-la-base-suite.md`) ; l'entrée 87 est ajoutée à la fin. Les « avant » des 87 entrées d'avant sont identiques.
  - `diff -rq` entre `etat-avant` et `etat-final` ne trouve que quatre fichiers : `cabinets-suite.md`, `tables-de-la-base-suite.md`, `isolation-cabinets.md` et `isolation-et-lectures.md`.
  - Mot à mot, les changements sont exactement ceux que dit `reponses-tour6.md` : `cabinets-suite.md` l. 48, 64 et 66 ; `tables-de-la-base-suite.md` l. 18 et 27 ; `isolation-cabinets.md` l. 39 et 81 ; `isolation-et-lectures.md` l. 51. Rien d'autre ne bouge.
- **Tailles** (`len()` du texte).
  - `cabinets-suite.md` passe de 22 632 à 23 877 ; `tables-de-la-base-suite.md` de 17 197 à 18 209 ; `isolation-cabinets.md` de 34 041 à 34 273 ; `isolation-et-lectures.md` de 30 010 à 30 282.
  - Ce sont les chiffres de `reponses-tour6.md` et du tableau de `proposition.md`, sans aucun écart.
  - Le plus grand fichier reste `tables-de-la-base.md`, à 39 991 et inchangé ; `cabinets.md` est à 39 989, inchangé au tour 6. Aucun fichier n'atteint 40 000.
- **Nombre de lignes.** Chaque fichier touché garde le sien, hors ses entrées « fin ». `cabinets-suite.md` a 68 lignes et `tables-de-la-base-suite.md` 27. Tous finissent par un saut de ligne.
- **Typographie des lignes changées et de leurs voisines** (`cabinets-suite.md` l. 47, 48, 52, 53, 64, 66 ; `tables-de-la-base-suite.md` l. 15, 18, 26, 27 ; `isolation-cabinets.md` l. 39, 81 ; `isolation-et-lectures.md` l. 51). Guillemets, accents graves et parenthèses sont équilibrés. Il n'y a ni double espace, ni guillemet collé, ni ponctuation haute collée, ni mot doublé, ni espace final, et chaque ligne finit par un point ou un point-virgule de liste.
- **Renvois.** « Tables de la base, suite » est le titre de `tables-de-la-base-suite.md` ; « Instants du départ d'un cabinet » y est à la l. 27, « Verrous d'un dossier » à la l. 18 ; « Verrous du départ » est à `cabinets-suite.md` l. 48. Les lignes citées par `reponses-tour6.md` sont exactes : `abonnements.md` l. 81 (« le jour même »), `cabinets.md` l. 35 (cabinet actif) et l. 42, `tables-de-la-base-suite.md` l. 15, `isolation-et-lectures.md` l. 46 et 57, `outillage.md` l. 66 (« toute attente liée au calendrier fige le temps à un instant écrit avec son fuseau »).
- **Interdits.** Je ne trouve aucune adresse e-mail ni aucun identifiant de modèle d'IA dans les « apres », les raisons, `proposition.md`, `reponses-tour6.md` et `questions-lot2.md`. Les « apres » ne contiennent ni prix chiffré, ni code de tour (Tn-m, Vn-m), ni TODO.
- **Restes.** Un `grep -rniE` sur tout l'état final ne trouve aucune forme retirée (« dossier non lié », « non lié(s) », « non liée », « Inviter sur PILIQI », « Je vends moi-même », « Je facture moi-même », « trois mois offerts », « crée et travaille », « liés ou non », « sa résiliation suspend », « transmet hors de PILIQI », « vous transmet »).
- **`proposition.md`.**
  - Chaque ligne de chaque « avant », de chaque « apres » et de chaque raison des 88 entrées s'y lit.
  - Comparé à sa copie d'avant, il ne change qu'aux endroits que dit `reponses-tour6.md` : le compte des entrées (88, dont 77 lignes remplacées), la couverture (670 « laissée »), la section « Corrections du tour 6 », les quatre tailles, la phrase qui explique les raisons, l'entrée nouvelle « Ligne 51 [correction du tour 6, hors plan] », une ligne du tableau des marques, et les puces « Verrous du départ », « Verrous d'un dossier », « Instants du départ d'un cabinet », « Départ et révocation du cabinet » et « Concurrence ». Chacune reprend la correction.
- **`couverture-lot2.tsv`.** Seules ses deux lignes de `isolation-et-lectures.md` l. 51 changent ; je compte 987 lignes de données, 670 « laissée », 5 « correction du tour 1 » et 2 « correction du tour 6 ».
- **Contrôle de l'étude.** En simple recoupement, `outils/controle.py proposition.json` rend « AUCUNE ERREUR ».

## 2. Les six corrections, une par une

### T6-1 · Un lien du départ fermé au cabinet réactivé : fait

- **Ce qui est écrit.** `cabinets-suite.md` l. 48 ajoute, après « un lien né après une réactivation n'est jamais touché », la phrase sur le lien né avant le dernier passage. `tables-de-la-base-suite.md` l. 27 dit la comparaison. `isolation-et-lectures.md` l. 51 (entrée 87) la fait faire à la relecture du lien par un compte du cabinet. Le test de la l. 64 est là.
- **Écart 1, l'ordre des mots de la l. 48 : fondé.** Placé juste après « un lien né après une réactivation n'est jamais touché », un « tant que la tâche ne l'a pas fini » en tête de phrase se serait d'abord rattaché à ce lien-là. Le sens de la relecture est gardé.
- **Écart 2, « ne précède pas … s'il y en a eu un » au lieu de « suit » : fondé.** Dans une condition SQL, une comparaison avec nul n'est jamais vraie. « Suit le dernier passage », pour un cabinet jamais parti (instant nul, l. 27), aurait fermé tous ses liens. « Ne précède pas » est aussi le complément exact du critère de la tâche (« précède ») : aucun lien n'est à la fois gardé par la tâche et fermé au cabinet, même à instants égaux.
- **Écart 3, l'autre côté de la limite dans le test : fondé** (protocole n° 3). Le lien d'un cabinet jamais parti est le cas que « s'il y en a eu un » protège.
- **La marque de la l. 51** suit la règle des marques : la partie nouvelle, technique et sans question, porte « décision de Claude ».
- **L'autre voie** (la réactivation finit elle-même les liens restants) est écartée avec une raison suffisante.
- **Ce qui reste.** La place de la clause à la l. 51 crée une ambiguïté (V6-1). La fenêtre reste ouverte pour la production du dossier et pour un lien nouveau avec le même client (V6-2).

### T6-2 · La naissance refusée depuis l'effet du départ : fait

- La l. 48 reprend la lettre de la relecture. « Jusqu'à la réactivation » est nécessaire : sans cette borne, le départ déjà effectif refuserait toute naissance après une réactivation, contre la fin de la l. 48 et le test de la réactivation (l. 66).
- L'avis de la l. 52 reste juste : avant une réactivation, toute naissance permise l'est avant l'effet.
- Le test de la l. 64 fixe l'autre côté de la limite (« au premier instant du lendemain du jour d'effet, la tâche pas encore passée, la naissance refusée par chaque chemin »), à côté de « le jour d'effet compris ».
- **Ce qui reste.** La même fenêtre vaut pour les factures du cabinet (V6-4). Le message de ce refus n'est pas nommé (R1, § 4).

### T6-3 · Contraintes et déclencheur des deux instants : fait, en partie

- La l. 27 nomme la contrainte qui exige l'instant de la naissance hors d'une déclaration et l'interdit sur une déclaration, le déclencheur qui refuse de le changer, et la contrainte qui interdit l'instant du passage hors d'un cabinet. Les tests sont à la fin de la ligne, avec un lien né par chaque chemin, rattachement par la tâche de chaque heure compris.
- **Écart 1, la place de la clause : fondé.** Placée après « distinct de son `created_at` », elle aurait pris pour elle le « chacun en `timestamptz` à la microseconde » qui suit, dit des deux instants.
- **Écart 2, la phrase des tests : fondé.** « Ces contraintes, ce déclencheur et ces comparaisons » dit de quoi il s'agit, et le lien d'un cabinet jamais parti est l'autre côté de la limite.
- **Ce qui reste.** L'instant du passage n'est pas exigé sur un cabinet « Résiliée », ni gardé contre un effacement : c'est la même panne silencieuse que V5-3, sur l'autre colonne (V6-3).

### T6-4 · L'instant nommé parmi les champs lus : fait

- **Écart, l'instant dans la liste « (identifiant, client, état, origine …) » de `isolation-cabinets.md` l. 81 : fondé.** Placé comme le proposait la relecture, l'ajout aurait détaché la liste des champs des liens, qui ne se serait plus lue que pour les demandes. La ligne aurait perdu une limite de sa règle.
- **L'ajout à la l. 39 (garde « client lié ») : fondé.** La garde se fait dans un établissement du cabinet, que `isolation-et-lectures.md` l. 51 ne couvre pas. Depuis T6-1, `verrouiller_lien_actif` lit l'instant, et la l. 57 veut que chaque champ lu hors portée soit nommé. L'instant du passage est sur la ligne du cabinet, lue dans son propre contexte : aucune lecture hors portée.
- **Ce qui reste.** « L'instant de sa naissance » est ambigu à la l. 39, et la liste de la l. 44 ne nomme pas l'instant (V6-1).

### T6-5 · L'invitation et la demande dans l'ordre des verrous : fait

- La l. 18 et la paire de la l. 66 (« sans interblocage ») reprennent la lettre de la relecture.
- J'ai relu chaque geste qui verrouille une invitation ou une demande : `cabinets.md` l. 42, 52 et 54 ; `inscription-et-verification.md` l. 40 ; `demandes-repetees.md` ; `cabinets-suite.md` l. 48. Aucune règle ne verrouille l'invitation ou la demande avant une société.
- L'invitation rendue caduque à la création d'une société met à jour une ligne qui vise la société du cabinet. Sa vérification de clé (`FOR KEY SHARE`) passe le `FOR NO KEY UPDATE` de la tâche (T5-1) : il n'y a aucun cycle.

### T6-6 · Les deux tests qui distinguent `now()` de `clock_timestamp()` : fait

J'ai rejoué les deux tests avec chacune des deux fonctions.
- **Premier test.**
  - La transaction de la tâche commence à T1. Celle de la naissance commence à T2, plus tard, et prend le verrou partagé avant la tâche.
  - Avec `now()`, la naissance porte T2 et le passage T1. Le lien ne précède pas le passage et reste ouvert : le test échoue.
  - Avec `clock_timestamp()`, l'instant de la naissance est pris sous son verrou, avant celui du passage, qui attend ce verrou. Le lien est fini : le test passe.
- **Second test.**
  - La naissance commence à T0, avant le passage, et n'obtient le verrou partagé qu'après la réactivation.
  - Avec `now()`, elle porterait T0 et la tâche, qui tourne encore, finirait ce lien neuf : le test échoue.
  - Avec `clock_timestamp()`, elle porte un instant postérieur au passage, et le lien est gardé : le test passe.
  - T6-2 la laisse passer, puisqu'elle naît après la réactivation.
- **Écart, « jugée au dernier instant du jour d'effet » : fondé.**
  - Sans lui, T6-2 refuserait toute naissance dont la transaction commence après celle de la tâche, qui ne commence qu'après l'effet. Le premier test ne pourrait alors jamais arriver.
  - Le cas reste réel : l'application juge l'effet à son horloge, et les instants se prennent à l'horloge de la base.
  - Figer l'heure de l'application suit `outillage.md` l. 66.
- **Le test du tour 5** n'est pas affaibli : le premier test nouveau le contient, avec l'ordre des transactions en plus.

## 3. Défauts relevés

### V6-1 · Lignes d'isolation ambiguës ou incomplètes (non bloquant)

**Fichiers.** `isolation-et-lectures.md` l. 51 (entrée 87), `isolation-cabinets.md` l. 39 (entrée 16) et l. 44 (dans aucune entrée).

**Défaut.**
- **L. 51, portée de la clause.** La ligne écrit maintenant : « vérifie qu'il est actif et, pour un compte du cabinet, que l'instant de sa naissance ne précède pas […] (voir …), que la case ou le partage est encore accordé, que le lien ouvre encore l'établissement visé et que le rôle du compte l'autorise encore ».
  - « Pour un compte du cabinet » précède toute la suite des « que ». On peut donc le lire comme portant aussi sur la case ou le partage, l'établissement et le rôle.
  - Lue ainsi, la ligne ne fait plus vérifier ces trois points pour l'expert-comptable déclaré. Ils valent pourtant pour lui comme pour le cabinet : la base n'accepte pour l'un et l'autre que les huit cases de leur référentiel (`cabinets.md` l. 61).
  - Cette ligne est une règle d'isolation, et la ligne qu'on change doit garder toute sa règle.
  - La place vient de la correction que proposait V5-1 lui-même (« Après « vérifie qu'il est actif », ajouter »). Le correcteur l'a suivie à la lettre.
- **L. 51, « sa naissance ».** Juste après « pour un compte du cabinet », ce mot peut se lire comme la naissance du compte.
- **`isolation-cabinets.md` l. 39.** « Le seul état du lien du dossier de la fiche et l'instant de sa naissance » : « sa » peut viser la fiche, le dossier ou le lien. Seul le renvoi lève le doute.
- **`isolation-cabinets.md` l. 44.** La liste des liens actifs du propriétaire du cabinet, « pour y mettre fin », est une lecture hors portée limitée à « (dénomination, SIREN, date du lien) ».
  - Depuis T6-1, « la liste de ses clients liés » tient pour fini un lien né avant le dernier passage. Pour cela, elle lit l'instant de la naissance, que cette liste ne nomme pas.
  - C'est la raison même de T6-4 (`isolation-et-lectures.md` l. 57).

**Correction.**
1. Entrée 87, à remplacer en entier :
   `  - Tout geste d'un compte du cabinet ou de l'expert-comptable déclaré qui lit ou écrit chez le client relit, dans sa transaction, la ligne du lien, verrouillée en partage, et vérifie qu'il est actif, que la case ou le partage est encore accordé, que le lien ouvre encore l'établissement visé et que le rôle du compte l'autorise encore, et, pour un compte du cabinet, que l'instant de la naissance du lien ne précède pas le dernier passage « Résiliée » de la société du cabinet, s'il y en a eu un (voir « Tables de la base, suite », « Instants du départ d'un cabinet ») ; la fin du lien, le retrait d'une case, d'un partage ou d'un établissement et le changement d'un rôle verrouillent la ligne du lien en écriture ; chaque paire a son test du groupe `concurrence` (décision de Claude, option recommandée ; instant de la naissance : décision de Claude).`
2. Entrée 16 : « et l'instant de sa naissance » devient « et l'instant de la naissance de ce lien ».
3. Entrée nouvelle, sur place, pour `isolation-cabinets.md` l. 44 : « (dénomination, SIREN, date du lien) » devient « (dénomination, SIREN, date du lien et instant de la naissance du lien, voir « Tables de la base, suite », « Instants du départ d'un cabinet ») ». Le fichier a la place (34 273 caractères). Sa ligne de `couverture-lot2.tsv` cite alors la correction.

Décision de Claude, technique : aucune question.

### V6-2 · Après une réactivation, la fenêtre reste ouverte hors de « chez ce client » (non bloquant)

**Fichiers.** `tables-de-la-base-suite.md` l. 16 et 17, `cabinets-suite.md` l. 48, 64 et 66 ; voir aussi `cabinets.md` l. 41 et 42 et `equipe-du-cabinet.md` l. 61.

**Défaut.** T6-1 ferme au cabinet réactivé un lien du départ que la tâche n'a pas encore fini, pour trois choses : `verrouiller_lien_actif`, la relecture du lien de ce qu'il fait « chez ce client », et la liste de ses clients liés. Le dossier de ce lien reste pourtant « lié » jusqu'au passage de la tâche. Deux voies restent ouvertes :
- **La production du dossier.**
  - Le déclencheur « Dossier au lien terminé » (l. 16) ne regarde que l'état du dossier.
  - Le cabinet réactivé peut donc encore écrire, dans ses propres tables, la production de ce dossier : révision, échéances, lignes d'« Honoraires à facturer », livrables, lettres de mission, écritures du dossier. Une requête forgée y suffit, puisque l'écran tient le dossier pour fini.
  - C'est contraire à la l. 53 (« un cabinet réactivé ne retrouve aucun lien ») et à `equipe-du-cabinet.md` l. 72 (« s'y refusent tout geste de production, toute échéance nouvelle, toute ligne d'« Honoraires à facturer » »).
- **Un lien nouveau avec le même client.**
  - Comme la liste tient ce client pour non lié, le cabinet réactivé peut l'inviter. L'invitation devient une demande de rattachement (`cabinets.md` l. 53).
  - Si le client accepte avant le passage de la tâche, deux unicités s'y opposent : l'index unique partiel « au plus un lien actif » (`cabinets.md` l. 42) et l'unicité (societe_id, siren) des dossiers (l. 17).
  - Le dossier encore « lié » n'est pas « au lien terminé », et rien ne le relie (`equipe-du-cabinet.md` l. 61 ne relie qu'un dossier au lien terminé).
  - `cabinets.md` l. 41 dit qu'en lier « un autre met fin au précédent », et `cabinets-suite.md` l. 35 compte « le lien ou la déclaration d'un autre cabinet » parmi les causes de fin. Rien ne le dit d'un lien nouveau avec le même cabinet. Le cas finit donc en erreur technique, contre `ecrans.md`.
  - La fenêtre dure le temps que la tâche atteigne ce lien. Elle s'allonge si la tâche s'arrête, cas que le test de la l. 64 prévoit (« la tâche arrêtée puis reprise »).

**Correction (voie recommandée, dans la ligne du tour 6).**
1. `tables-de-la-base-suite.md` l. 16 : avant la marque, ajouter « ; il refuse de même ces écritures pour un dossier encore lié dont le lien est né avant le dernier passage « Résiliée » de la société du cabinet (ci-dessous, « Instants du départ d'un cabinet ») ». La phrase va à la fin, pour ne pas couper « du dossier et du foyer fiscal qui lui est rattaché ».
   - Pour éviter une lecture hors portée de plus, le dossier recopie l'instant de la naissance de son lien. La copie s'écrit dans la transaction du lien et à sa reliaison, et le déclencheur de la l. 27 la garde de même.
   - Sinon, la lecture de cet instant par le déclencheur se nomme à `isolation-cabinets.md`, comme à la l. 39.
2. `cabinets-suite.md` l. 48, après « le tient pour fini » : ajouter « ; la naissance d'un lien nouveau entre ce cabinet et ce client met d'abord fin à ce lien dans sa propre transaction, comme le ferait la tâche, avec les effets d'une fin décidée du côté du cabinet, puis relie son dossier ».
   - C'est la règle de `cabinets.md` l. 41 (« en lier […] un autre met fin au précédent »), étendue au même cabinet quand le lien précédent est né avant son dernier passage « Résiliée ».
   - Les verrous suivent l'ordre de `tables-de-la-base-suite.md` l. 18 : société cliente, société du cabinet, invitation ou demande, lien, dossier.
   - L'autre voie : la naissance est refusée tant que la tâche n'a pas fini ce lien. Il faut alors deux messages :
     - au cabinet : « Le lien précédent avec ce client se termine : réessayez dans quelques minutes. » ;
     - au client : « Le lien précédent avec ce cabinet se termine : réessayez dans quelques minutes. ».
3. Tests :
   - l. 64 : « entre la réactivation et la reprise, une écriture de production et une ligne d'« Honoraires à facturer » sur le dossier d'un lien du départ refusées, même par une requête forgée, et un lien nouveau avec le même client qui met d'abord fin au lien du départ, puis relie son dossier, sans erreur technique » ;
   - l. 66 : « réactivation, puis naissance d'un lien nouveau avec un client dont le lien du départ n'est pas encore fini, et tâche du départ, ce lien fini une seule fois, sans interblocage ».

Décision de Claude, technique : aucune question.

### V6-3 · L'instant du passage n'est protégé qu'à moitié (non bloquant)

**Fichier.** `tables-de-la-base-suite.md` l. 27.

**Défaut.**
- T6-3 interdit l'instant du passage sur une société qui n'est pas un cabinet. Rien n'exige pourtant cet instant quand un cabinet passe « Résiliée », et rien n'empêche de l'effacer ou de le changer hors d'un passage.
- Depuis T6-1, un instant nul veut dire « jamais parti » (« s'il y en a eu un »).
- Un passage écrit sans son instant, ou un instant effacé à la réactivation, a donc deux effets, sans aucune erreur :
  - la tâche ne finit aucun lien (« précède » un instant nul n'est jamais vrai) ;
  - après la réactivation, tous les liens du départ se rouvrent au cabinet.
- C'est la panne que V5-3 décrivait pour l'instant de la naissance, sur l'autre colonne. Elle est contraire à K5 et à la l. 53.
- Les règles générales ne la couvrent pas :
  - `tables-de-la-base.md` l. 84 et ses sous-puces (l. 85 à 89) veulent une contrainte là où une valeur peut être fausse : montants, états et leurs valeurs permises, taux, « dates et périodes cohérentes », formes. Aucune ne lie un état à l'instant qui le date ;
  - la l. 178 et ses sous-puces ne gardent que ce qui est figé après l'enregistrement. Cet instant ne l'est pas, puisqu'un passage suivant le remplace.

**Correction.** À la l. 27, après « interdit l'instant du passage sur une société qui n'est pas un cabinet », ajouter « , un déclencheur nommé refuse qu'un cabinet passe « Résiliée » sans que l'instant de ce passage soit écrit dans la même transaction, et refuse d'effacer cet instant ou de le changer hors d'un tel passage ».
- C'est un déclencheur, et non une contrainte de contrôle : `tables-de-la-base.md` l. 90 veut qu'une contrainte de contrôle ne lise jamais une autre ligne, et l'état de l'abonnement peut vivre dans une autre table que `societes` (`abonnements.md` l. 91 lit « les abonnements en cours (société, état) »).
- Si l'état est sur la ligne de `societes`, une contrainte de contrôle nommée suffit pour la première moitié.
- Aux tests de la même ligne, ajouter « , un passage « Résiliée » sans son instant refusé, et l'instant gardé, ni effacé ni changé, à la réactivation ».

Décision de Claude, technique : aucune question.

### V6-4 · Le cabinet facture encore entre la fin du jour d'effet et le passage de la tâche (non bloquant)

**Fichiers.** `cabinets-suite.md` l. 48, 64 et 66 (voir aussi l. 21, 22, 59 et 63) ; `proposition.md`, partie « Tests », puce « Concurrence ».

**Défaut.**
- **La date de fin annoncée.** Le départ prend effet « à la fin du jour choisi » (l. 47). Le client lit qu'il prendra fin « ce jour-là », puis qu'il « a pris fin le JJ/MM/AAAA » (l. 52). La date de fin annoncée est donc le jour d'effet, et la relation prend fin à cette date (l. 51).
- **Le cabinet encore actif.** La société du cabinet n'est pourtant écrite « Résiliée », et mise en lecture seule, que par la tâche, qui passe après (l. 48). T6-2 ferme la naissance dans cet intervalle, mais pas le reste : `verrouiller_lien_actif` rend encore le lien, et le cabinet, encore actif, émet une facture.
- **Une facture après la fin.** Cette facture est datée du lendemain, après la date de fin annoncée. Elle est contraire à E1, version stricte (« aucune facture après la fin du lien »), et à la l. 50 (« au jour où le départ prend effet, sa société passe en lecture seule »).
- **Le test annoncé.** Depuis sa première version, `proposition.md` annonce le test « départ et facture au jour d'effet » dans la puce « Concurrence ». Il n'est dans aucune règle : ni à `cabinets-suite.md` l. 66, ni ailleurs.
- **Origine.** Ce défaut est antérieur au tour 6. T6-2 le rend visible, et R1 de `reponses-tour6.md` invite une relecture à le juger.

- **Les tests.** `cabinets-suite.md` l. 63 teste déjà « les limites du jour d'effet d'une résiliation et d'un départ : dernier instant du jour et premier du lendemain », sans dire ce qui est refusé avant que la tâche passe. La l. 59 teste une « facture refusée […] au cabinet qui n'est pas actif ».

**Correction (une seule définition, d'où tout découle).**
- Le serveur exige déjà, pour toute fiche et toute facture, « un cabinet actif et vérifié » (l. 21), et `cabinets.md` l. 35 exige « un cabinet actif » pour toute lecture et tout geste chez le client. La l. 22 donne déjà le message (« le refus dit son propre état »).
- Il suffit donc de dire, une seule fois, qu'un cabinet dont le départ a pris effet n'est plus actif. La naissance, les factures, les lectures et les gestes chez le client en découlent, sans toucher à `tables-de-la-base-suite.md` l. 27 ni à `isolation-et-lectures.md` l. 51, qui disent la comparaison des instants après une réactivation.

1. `cabinets-suite.md` l. 48 : « la naissance étant refusée depuis l'effet d'un départ jusqu'à la réactivation, même avant que la tâche passe la société « Résiliée » » devient « un cabinet dont le départ a pris effet n'étant plus actif (voir `cabinets.md`), même avant que la tâche passe sa société « Résiliée », jusqu'à sa réactivation ».
   - La naissance, qui « relit qu'il est actif », reste refusée dans cet intervalle, comme le veut T6-2, et le test de T6-2 à la l. 64 reste juste.
2. Test au départ (l. 64), après « la naissance refusée par chaque chemin » : « , et une facture du cabinet permise au dernier instant du jour d'effet et refusée au premier instant du lendemain, la tâche pas encore passée, avec le message de son propre état ».
3. l. 66 : ajouter « départ et facture au jour d'effet », pour que la puce de `proposition.md` ait sa règle. Sinon, la phrase se retire de `proposition.md`.

Décision de Claude, technique : aucune question. Le cas, plus général, des autres causes qu'applique une tâche est en remarque (R2).

## 4. Remarques (pas des défauts)

- **R1 · Le message du refus de T6-2.** Entre l'effet et le passage de la tâche, une invitation ou une demande est encore ouverte. Son acceptation est refusée sans message nommé. Le cas du cabinet suspendu (`cabinets.md` l. 32) n'en a pas non plus, et le texte de la page de l'invitation attend son image (`nouveau-piliqi.md` l. 43). Le lot qui dessine ces écrans le nomme. Si V6-2 est pris, son message peut servir.
- **R2 · Les autres causes qu'applique une tâche.**
  - La résiliation de la société cliente, la résolution de son contrat et la fin de son abonnement par l'éditeur prennent effet, elles aussi, « dans la transaction de la tâche qui l'applique » (l. 35).
  - Le cabinet peut donc facturer ce client entre la fin du jour d'effet et la tâche, après la date de fin que lui annonce le message de la l. 39.
  - Ces causes sont bien dans le lot 2 (K1, `cabinets-suite.md` l. 35). Mais les fermer comme le départ demanderait que la garde du cabinet lise, chez le client, la date d'effet de sa résiliation : ce serait une lecture hors portée nouvelle, à nommer et à peser. Pour le départ, la date est sur la propre ligne du cabinet, d'où V6-4.
  - Je ne le relève donc pas comme défaut. Le lot qui code la tâche des causes le relit, avec le test « facture au premier instant du lendemain du jour d'effet, la tâche pas encore passée ».
- **R3 · Le client pendant la fenêtre.** Tant que la tâche n'a pas fini un lien du départ, le client le voit actif et peut écrire au cabinet, qui ne le lit plus. Ce qu'il écrit entre dans la copie des échanges remise à la fin du lien (`isolation-cabinets.md` l. 78). Rien ne se perd.
- **R4 · Une horloge qui avance** (R2 du tour 5, toujours vraie). Le premier test de T6-6 fige l'heure de l'application, jamais celle de la base. Le lot qui écrit le README des essais sous faketime garde une horloge de la base qui avance.
- **R5 · Le lot 1 bis.** `cabinets-suite.md` l. 31 dit encore « hors une commission de [prix] HT ». Le lot qui se commite le second écrit « [prix] TTC » dans cette seule mention.

## 5. Mots de l'éditeur

- **Gratuité, paiement.** Le tour 6 n'ajoute aucun prix, aucun seuil, aucune condition, aucun moyen de paiement (C13). Il ne touche ni à la commission ni au paiement noté sans opération de banque.
- **Seulement ses clients liés (option A).** Le tour 6 ne fait naître ni dossier, ni fiche, ni facture hors d'un lien actif. Il retire seulement au cabinet réactivé des liens qui devaient avoir fini. V6-2 et V6-4 vont dans le même sens.
- **K5 et E4.** K5 dit : « au départ, tous ses liens finissent, clients prévenus, le jour où le départ prend effet ».
  - T6-1 tient « tous ses liens » face à une réactivation.
  - T6-2 tient « clients prévenus ».
  - V6-2 et V6-4 ferment les deux fenêtres qui restent : après la réactivation, et avant le passage de la tâche.
- **E1 et K7, version stricte.** « Aucune facture après la fin du lien. » T6-1 ferme la facture du cabinet réactivé. V6-4 ferme celle de l'intervalle qui précède le passage.
- **Marques.**
  - La l. 51 porte « (décision de Claude, option recommandée ; instant de la naissance : décision de Claude) ». La l. 27 garde « (décision de Claude) ».
  - Les ajouts des l. 18, 39, 48, 64, 66 et 81 sont sous des marques déjà en place.
  - Aucune règle ne reprend la discussion, ne cite l'éditeur ni ne date une décision.
- Aucune question nouvelle n'est posée, et aucune n'est nécessaire. Les quatre défauts sont techniques, sans argent ni droit d'un tiers.

## 6. Droit, base et isolation

- **Droit.**
  - Aucune règle nouvelle du tour 6 ne touche au droit de la profession, à la conservation ou au RGPD. Je n'ai donc pas refait de recherche.
  - La citation du RGPD (art. 28, § 3, g) à la l. 53 ne change pas, et T6-1 la fait tenir pendant la fenêtre qui suit une réactivation.
  - Aucune règle ne repose sur une source non officielle seule, et aucun prix n'est écrit.
- **PostgreSQL** (documentation officielle de la version 18, relue au tour 5, § 6).
  - `FOR SHARE` entre en conflit avec `FOR NO KEY UPDATE`, et `FOR KEY SHARE` non : T6-5 s'appuie sur ce point à juste titre.
  - `now()` donne l'heure du début de la transaction, et `clock_timestamp()` l'heure réelle : T6-6 s'appuie sur ce point à juste titre.
  - Une comparaison avec nul n'est jamais vraie dans une condition : c'est ce qui fonde l'écart de T6-1, et ce qui fait V6-3.
  - Une contrainte de contrôle dont l'expression vaut nul est satisfaite. La contrainte de T6-3 suppose donc une colonne de nature du lien non nulle, ce que `tables-de-la-base.md` l. 83 exige déjà.
- **Base.**
  - Les deux instants ont leur contrainte et leur déclencheur pour la naissance. Pour le passage, il manque l'exigence et la garde (V6-3).
  - L'ordre des verrous est complet pour les gestes du départ et de la naissance d'un lien (T6-5).
  - Une naissance nouvelle avec le même client pendant la fenêtre se heurte à deux unicités (V6-2).
- **Isolation.**
  - Le tour 6 n'ajoute aucune lecture d'une autre société, hors l'instant de la naissance d'un lien, sur une ligne de la société cliente (`isolation-et-lectures.md` l. 46). Il est nommé à `isolation-cabinets.md` l. 39 et 81 et à `isolation-et-lectures.md` l. 51. La liste de la l. 44 ne le nomme pas encore (V6-1).
  - La liste des dossiers et l'accueil du cabinet (`isolation-cabinets.md` l. 33) lisent le client « par le lien actif ». Cette relecture est celle de `isolation-et-lectures.md` l. 51, qui nomme l'instant.
  - L'instant du passage est sur la ligne de la société du cabinet, lue dans son propre contexte.
  - Aucun écran ni aucun message ne montre ces instants, et aucun refus ne révèle un autre établissement ni une autre société : le refus de la garde garde son message unique (`cabinets-suite.md` l. 22).
