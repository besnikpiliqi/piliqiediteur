# W30 · lot 2 · vérification du tour 5

Je suis un vérificateur indépendant et je ne corrige rien ici. Je travaille sur la copie des règles au commit 348f0bf0, restée propre : `git status` est vide et HEAD vaut 348f0bf0. Voici ce que j'ai relu :

- `reponses-tour5.md` : lu en entier.
- `proposition.json` (87 entrées) :
  - toutes les entrées sont contrôlées par script (§ 1) ;
  - j'ai lu en entier les lignes que change le tour 5 : `tables-de-la-base-suite.md` l. 18 et 27, `cabinets-suite.md` l. 48, 52, 64 et 66 ;
  - j'ai lu aussi leurs voisines : `tables-de-la-base-suite.md` l. 14 à 26, `cabinets-suite.md` l. 43 à 53 ;
  - j'ai lu les parties « Tour 5 » des raisons des entrées 12 et 26.
- `proposition.md` :
  - contrôlé par script : chaque ligne de chaque entrée s'y lit, et j'ai comparé son tableau des tailles à mes mesures ;
  - comparé à sa copie d'avant le tour 5 ;
  - j'ai lu « Corrections du tour 5 » et le tableau des tailles ;
  - j'ai lu aussi, dans « Tables et base » et « Tests », les puces que change le tour 5 : « Verrous du départ », « Verrous d'un dossier », « Instants du départ d'un cabinet », « Départ et révocation du cabinet » et « Concurrence ».
- `questions-lot2.md` et `couverture-lot2.tsv` : seulement comparés à leur copie d'avant le tour 5. Ils sont identiques.

**Verdict : ok.** Aucun défaut n'est bloquant.

- Les trois défauts du tour 5 sont fermés. Ce sont T5-1 à T5-3, c'est-à-dire V4-1 à V4-3 du tour 4. Chacun suit sa voie recommandée, et les trois écarts déclarés à la lettre sont fondés (§ 2).
- Je relève six défauts nouveaux, tous non bloquants (§ 3).
  - Défauts nés du tour 5, ou que le tour 5 rend visibles :
    - V5-1 : après une réactivation, le cabinet garde l'usage des liens du départ que la tâche n'a pas encore finis.
    - V5-2 : une naissance de lien entre la fin du jour d'effet et le passage « Résiliée » par la tâche.
    - V5-3 : les deux instants n'ont ni contrainte ni déclencheur nommés.
    - V5-4 : `isolation-cabinets.md` l. 81 ne nomme pas l'instant que lit la tâche.
    - V5-6 : les tests ne distinguent pas `now()` de `clock_timestamp()`.
  - Défaut antérieur au tour 5, mais voisin de T5-1 : V5-5, l'ordre des verrous d'une invitation ou d'une demande.
- Les remarques, qui ne sont pas des défauts, sont au § 4. Les mots de l'éditeur sont relus au § 5, le droit, PostgreSQL et l'isolation au § 6.

## 1. Contrôles mécaniques refaits par mes propres scripts

Mes scripts sont dans `/tmp/claude-0/s/776445562285/scratchpad/verif-lot2-t5/outils/`. Je les ai écrits pour ce tour, et aucun n'écrit dans `regles-w30` :

- `appliquer5.py`, `diff_json.py`, `diff_lignes.py` ;
- `tailles5.py`, `tableau5.py`, `typo5.py` ;
- `interdits5.py`, `md5check.py`.

- **Application des entrées.**
  - J'applique les 87 entrées du tour 5 sur une copie des règles (`etat-final/`), et celles d'avant le tour 5 sur une autre copie (`etat-avant/`). Les deux applications rendent 0 erreur.
  - Chaque entrée a les six clés.
  - Chaque « avant » d'une ligne numérotée est la ligne du commit, mot pour mot. Chaque « avant » d'une entrée « fin » ou « nouveau » est vide.
  - Il n'y a aucun doublon (fichier, ligne), aucune ligne vidée, aucune ligne vide remplie.
  - Aucun « apres » ne contient de saut de ligne, hors « nouveau », « fin » et le tableau de `CLAUDE.md`.
  - Chaque ligne remplacée garde son retrait et sa marque de liste, sans espace final.
- **Ce que change le tour 5.**
  - Dans le JSON, seuls changent `apres` et `raison`, et seulement dans les entrées 12 (`cabinets-suite.md`) et 26 (`tables-de-la-base-suite.md`).
  - `diff -rq` entre `etat-avant` et `etat-final` ne trouve que ces deux fichiers.
  - Mot à mot, les changements sont :
    - `tables-de-la-base-suite.md` l. 18 : la phrase de T5-1 ;
    - `tables-de-la-base-suite.md` l. 27 : une puce nouvelle, à la fin ;
    - `cabinets-suite.md` l. 48, 52, 64 et 66.
- **Tailles** (`len()` du texte).
  - `cabinets-suite.md` passe de 21 752 à 22 632.
  - `tables-de-la-base-suite.md` passe de 15 838 à 17 197.
  - Les 31 lignes du tableau de `proposition.md` sont exactes (avant, après, marge), sans aucun écart.
  - Le plus grand fichier reste `tables-de-la-base.md`, à 39 991 et inchangé. Aucun fichier n'atteint 40 000.
- **Nombre de lignes.** Chaque fichier touché garde le sien, hors ses entrées « fin ». `tables-de-la-base-suite.md` a 27 lignes et `cabinets-suite.md` 68. Les deux finissent par un saut de ligne.
- **Typographie des lignes changées et de leurs voisines** (l. 18, 24, 26 et 27, puis l. 48, 52, 53, 64 et 66). Guillemets, accents graves et parenthèses sont équilibrés. Il n'y a ni double espace, ni guillemet collé, ni espace final, et chaque ligne finit par un point.
- **Renvois des lignes changées.**
  - `cabinets-suite.md`, « Verrous du départ » : l. 48.
  - « Tables de la base, suite » : c'est le titre de `tables-de-la-base-suite.md`, et « Instants du départ d'un cabinet » y est à la l. 27.
  - Les citations de `reponses-tour5.md` sont exactes. J'ai relu chaque ligne citée :
    - `tables-de-la-base.md` l. 39 (clé (societe_id, type_societe) → societes (id, type)) et l. 78 (« la fiche disant leur précision ») ;
    - `outillage.md` l. 42 (« sans aucune heure par défaut en base ») et l. 66 ;
    - `emails-audit-fichiers.md` l. 38 (le journal d'audit est celui de la société) ;
    - `cabinets.md` l. 42 (« au plus un lien actif ou une déclaration en cours ») et l. 89 (« la déclaration devient d'elle-même son lien »).
- **Interdits.** Je ne trouve aucune adresse e-mail ni aucun identifiant de modèle d'IA dans les « apres », les raisons, `proposition.md`, `reponses-tour5.md` et `questions-lot2.md`. Les « apres » ne contiennent ni prix chiffré, ni code de tour (Tn-m, Vn-m), ni TODO.
- **Restes.** Un `grep -rniE` sur tout l'état final ne trouve aucune forme retirée :
  - « dossier non lié », « non lié(s) », « non liée » ;
  - « Inviter sur PILIQI », « Je vends moi-même », « Je facture moi-même » ;
  - « trois mois offerts », « crée et travaille », « liés ou non » ;
  - « sa résiliation suspend », « transmet hors de PILIQI », « vous transmet ».
- **`proposition.md`.**
  - Chaque ligne de chaque « avant », de chaque « apres » et de chaque raison s'y lit.
  - Comparé à sa copie d'avant, il ne change, en plus des lignes des entrées 12 et 26, que ces endroits :
    - la section « Corrections du tour 5 » ;
    - les deux tailles ;
    - la phrase qui explique les raisons, qui nomme « Tour 5 : … » ;
    - une ligne du tableau des marques, pour la l. 27 de `tables-de-la-base-suite.md` ;
    - les puces « Verrous du départ », « Verrous d'un dossier », « Instants du départ d'un cabinet », « Départ et révocation du cabinet » et « Concurrence ».
  - J'ai lu ces cinq puces en entier. Chacune reprend la correction du tour 5.
- **Contrôle de l'étude.** En simple recoupement, `outils/controle.py` rend « AUCUNE ERREUR ».

## 2. Les trois corrections, une par une

### T5-1 · `FOR NO KEY UPDATE` pour la ligne de la société du cabinet : fait

**Ce qui est écrit.** La phrase est à la l. 18, à la suite de celle de T4-1. Elle reprend le texte recommandé, au possessif près (« sa suspension », « sa réactivation », « son `id` ni son `type` »), et sa coupe est juste : « ; le dossier, table de niveau Cabinet… » suit sans changement.

**Le cycle se ferme.** Je l'ai rejoué sur la table « Conflicting Row-Level Locks » (§ 6).
- La réactivation, ou la levée de la suspension, tient la société du cabinet en `FOR NO KEY UPDATE`, puis attend chaque dossier.
- Une transaction de la tâche, ou une fin de lien du côté du client, tient la société cliente, le lien et le dossier, puis écrit une ligne qui vise la société du cabinet. Sa vérification `FOR KEY SHARE` passe, et la transaction valide.
- Il n'y a donc plus de cycle. Il en va de même pour un retrait d'invitation ou un refus de demande face à la tâche.

**Ce qui reste exclu.** Ces gestes excluent toujours trois verrous, et s'excluent encore entre eux :
- le `FOR SHARE` de la naissance d'un lien (l. 48) ;
- celui de l'envoi (l. 18) ;
- le verrou partagé de la vente du propriétaire (`comptes-et-equipe.md` l. 103).

**Tests (l. 66).**
- « sans interblocage ni écart à la nuit » est ajouté au test de la réactivation.
- La paire du retrait d'une invitation ou du refus d'une demande est ajoutée.
- L'écart déclaré est fondé : la paire « levée de la suspension et fin d'un lien décidée du côté du client » est celle que nomme la description du défaut. Le protocole n° 3 veut ce test.

**L'autre voie.** Elle n'est pas prise, à bon droit : elle viserait la transmission de la propriété et la correction du SIREN, hors du lot 2.

**Ce qui reste.** L'acceptation d'une invitation ou d'une demande face à la tâche n'est pas couverte par T5-1, parce que son verrou est `FOR SHARE`. C'est V5-5, un défaut antérieur au tour 5.

### T5-2 · Deux instants durables, pris à `clock_timestamp()` : fait

**L. 48.** La clause est ajoutée après « un lien né après une réactivation n'est jamais touché ». L'écart de place est fondé : mise juste après « Résiliée », elle aurait rattaché « chacun dans sa propre transaction, qui verrouille la société cliente… » aux deux instants. À sa place, « chacun » reste attaché aux liens. La marque « (décision de Claude, option recommandée) » est déjà en place.

**L. 27 de `tables-de-la-base-suite.md`.** Elle déclare les deux colonnes :
- sur `societes`, le dernier passage « Résiliée », gardé à la réactivation et remplacé par un passage suivant ;
- sur `liens_cabinet`, la naissance, ou le rattachement d'une déclaration, nul pour une simple déclaration ;
- chacune en `timestamptz` à la microseconde, à l'horloge de la base, sans heure par défaut en base, après le verrou de la société du cabinet.

Elle est ajoutée à la fin, pour ne pas changer les numéros cités, et marquée « (décision de Claude) ».

**L'argument tient.**
- La naissance prend `FOR SHARE` et le passage `FOR NO KEY UPDATE` : ils s'excluent.
- Chaque instant est pris après son verrou. Celui de la naissance précède donc la validation de la naissance, et celui du passage suit la sienne.
- `clock_timestamp()` rend « the actual current time », et `now()` l'heure du début de la transaction (§ 6).
- La seule hypothèse est une horloge de la base qui avance : voir la remarque R2.

**Tests.** Les deux tests demandés sont là : l. 66 pour la concurrence, et l. 64 pour la tâche arrêtée puis reprise. Ils ne distinguent pas sûrement `now()` de `clock_timestamp()` : c'est V5-6.

**Ce que le tour 5 laisse ouvert.**
- V5-3 : ni contrainte ni déclencheur nommés.
- V5-4 : le champ n'est pas nommé dans la lecture permise.
- V5-1 : la fenêtre après une réactivation, que le test de la l. 64 décrit lui-même.

### T5-3 · L'avis à la naissance, borné au départ qui n'a pas encore pris effet : fait

**Ce qui est écrit.**
- L. 48 : « s'il est confirmé et n'a pas encore pris effet ».
- L. 52 : « lié après la confirmation et avant que le départ prenne effet ».
- L. 64 : « le jour d'effet compris ».

**L'écart de la lettre est fondé.** La formule de la relecture (« avant le jour d'effet ») était fausse d'un jour.
- Le départ prend effet « à la fin du jour choisi » (l. 47).
- Un client lié ce jour-là doit être prévenu, comme les pages le disent « jusqu'au jour d'effet ».
- La borne retenue est celle de la l. 48.

**La raison.** Celle de l'entrée 12 corrige sur place l'affirmation fausse du tour 4.

**Ce qui reste.** La borne rend visible l'autre côté de la limite, une naissance entre l'effet et le passage de la tâche, que rien ne tranche : c'est V5-2.

## 3. Défauts nouveaux (tous non bloquants)

### V5-1 · Après une réactivation, le cabinet garde l'usage des liens du départ que la tâche n'a pas encore finis

**Où.**
- `cabinets-suite.md` l. 48, 53 et 64.
- `tables-de-la-base-suite.md` l. 15 et 27.
- `isolation-et-lectures.md` l. 51.

**Le défaut.**
- La tâche passe la société du cabinet « Résiliée » dans sa première transaction, puis finit les liens du départ un par un, chacun dans sa transaction (l. 48).
- Dès ce passage, le propriétaire peut réactiver le jour même (`abonnements.md` l. 81). Le cabinet est alors de nouveau actif (`cabinets.md` l. 35).
- Tant que la tâche n'a pas atteint un lien du départ, ce lien reste actif :
  - `verrouiller_lien_actif` le rend (l. 15) ;
  - la relecture de tout geste du cabinet chez son client le trouve actif (`isolation-et-lectures.md` l. 51).
- Le cabinet réactivé lit donc chez ce client, y écrit, et peut lui émettre une facture, après le jour où ce lien devait finir.
- C'est contraire à trois règles :
  - K5 : « au départ, tous ses liens finissent, clients prévenus, le jour où le départ prend effet » ;
  - la l. 53 : « un cabinet réactivé ne retrouve aucun lien (RGPD, art. 28, § 3, g) » ;
  - E1, version stricte : la facture porte sur un lien qui devait avoir fini.
- La fenêtre n'a rien de théorique. Le test du tour 5 (l. 64, « la tâche arrêtée puis reprise après une réactivation ») la décrit : elle dure jusqu'à la reprise de la tâche, par exemple l'heure suivante.
- Le défaut est né au tour 4 (T4-2), sans être relevé alors. Les instants du tour 5 le rendent simple à fermer.
- **Pourquoi il ne bloque pas.**
  - La l. 53 dit déjà le bon résultat.
  - La fenêtre est passagère : elle se ferme quand la tâche finit le lien.
  - Le défaut vient du tour 4.
  - La correction est technique.

**Correction recommandée.**
- **`cabinets-suite.md` l. 48.** Après « un lien né après une réactivation n'est jamais touché », ajouter : « ; tant que la tâche ne l'a pas fini, un lien né avant le dernier passage « Résiliée » de son cabinet ne s'ouvre plus au cabinet : `verrouiller_lien_actif` ne le rend pas, et la relecture du lien de toute lecture et de tout geste du cabinet chez ce client, la liste de ses clients liés comprise, le tient pour fini ».
- **`tables-de-la-base-suite.md` l. 27.** Ajouter que `verrouiller_lien_actif` et cette relecture comparent l'instant de la naissance du lien à celui du dernier passage « Résiliée » de la société du cabinet. Cette ligne est lue dans le contexte du cabinet : c'est sa propre ligne.
- **`isolation-et-lectures.md` l. 51.** C'est la ligne de la relecture elle-même, et elle n'est pas encore dans la proposition : il faut une entrée nouvelle, qui la remplace sur place. Après « vérifie qu'il est actif », ajouter : « et, pour un compte du cabinet, que l'instant de sa naissance suit le dernier passage « Résiliée » de la société du cabinet (voir « Tables de la base, suite », « Instants du départ d'un cabinet ») ». `isolation-et-lectures.md` a 30 010 caractères : la place y est.
- **Test au départ (l. 64).**
  - Une réactivation intervient avant que la tâche passe sur un lien du départ.
  - Une facture, un message, un dépôt et une lecture du cabinet sur ce lien sont refusés, avec le message d'un lien fini.
  - La tâche finit ensuite ce lien.
- **Raison.** K5 et l. 53. C'est une décision de Claude, technique, qui ne change aucune décision de l'éditeur : aucune question.

**Autre voie.**
- Laisser la réactivation d'un cabinet parti finir elle-même les liens du départ qui restent, chacun dans sa transaction et dans l'ordre de la l. 18, avant de rendre le cabinet actif.
- Elle allonge la réactivation et touche à « le jour même » (`abonnements.md` l. 81, décision de l'éditeur précisée par Claude). Je ne la recommande pas.

### V5-2 · Une naissance de lien entre la fin du jour d'effet et le passage « Résiliée » par la tâche

**Où.** `cabinets-suite.md` l. 47, 48, 52, 53, 63 et 64.

**Le défaut.**
- **Le trou.**
  - Le départ prend effet « à la fin du jour choisi » (l. 47). La société du cabinet n'est pourtant écrite « Résiliée » que par la tâche (l. 48), qui passe après, au plus tard au tour suivant du planificateur.
  - La naissance « relit qu'il est actif » (l. 48). « Actif » veut dire « ni suspendu, ni résilié… » (`cabinets.md` l. 35).
  - Aucune règle ne dit si un cabinet dont le départ a pris effet, mais que la tâche n'a pas encore passé « Résiliée », est actif. La l. 53 (« Après son effet, la société du cabinet est « Résiliée » ») penche pour non. La l. 48, où la tâche écrit ce passage, penche pour un état écrit.
- **Lu sur l'état écrit, une naissance passe dans cet intervalle.**
  - Le départ a pris effet. Depuis T5-3, la naissance ne relit donc plus la date, et le client ne reçoit aucun avis.
  - La tâche passe ensuite, avec t_naissance < t_passage. Elle finit ce lien quelques minutes après sa naissance.
  - Elle écrit au client « a quitté PILIQI : votre lien avec lui a pris fin le JJ/MM/AAAA », une date antérieure à la naissance du lien.
  - C'est contraire à K5 (« clients prévenus », liens finis « le jour où le départ prend effet ») et à la l. 53. Avant T5-3, ce client lisait au moins l'avis, avec une date passée.
- **La limite n'est testée que d'un côté.** Le test de T5-3 (l. 64) vérifie « le jour d'effet compris ». L'autre côté n'est pas fixé : le premier instant du lendemain, avant le passage de la tâche. Le protocole n° 3 veut les limites de part et d'autre, et la l. 63 ne fixe ces limites que pour le jour d'effet, sans dire ce qu'on attend de la naissance.

**Correction recommandée.**
- **`cabinets-suite.md` l. 48.** Remplacer « et relit qu'il est actif et la date de son départ s'il est confirmé et n'a pas encore pris effet » par « et relit qu'il est actif et la date de son départ s'il est confirmé et n'a pas encore pris effet, la naissance étant refusée depuis l'effet d'un départ jusqu'à la réactivation, même avant que la tâche passe la société « Résiliée » ».
- **Pourquoi « jusqu'à la réactivation ».** Sans cette borne, un départ qui a pris effet refuserait toute naissance après une réactivation. On reviendrait alors au défaut V4-3, en pire, contre la fin de la l. 48 et le test de la l. 66.
- **Pourquoi la suite tient.** L'avis de la l. 52 reste juste : avant une réactivation, toute naissance permise l'est avant l'effet.
- **Test au départ (l. 64).** Au premier instant du lendemain du jour d'effet, la tâche pas encore passée, la naissance est refusée par chaque chemin.
- **Raison.** K5 et l. 53. C'est une décision de Claude : aucune question.

### V5-3 · `tables-de-la-base-suite.md` l. 27 : les instants n'ont ni contrainte ni déclencheur nommés

**Où.** `tables-de-la-base-suite.md` l. 26 et 27.

**Le défaut.**
- **Ce qui manque.**
  - La l. 27 dit que l'instant de la naissance est « nul tant que la ligne n'est qu'une déclaration » et « écrit une seule fois ».
  - Elle ne nomme ni la contrainte de contrôle ni le déclencheur qui le tiennent. Les autres puces du même fichier les nomment chaque fois, avec « une contrainte de contrôle nommée » et « un déclencheur nommé ».
  - La l. 26 (« `app:verifier-isolation` contrôle chacune de ces clés, contraintes… », « chaque clé, contrainte, déclencheur et index a ses tests ») précède la l. 27 et ne la couvre pas.
- **Ce qui casse.**
  - Un lien actif dont l'instant reste nul, par un chemin de naissance qui l'oublie (le rattachement par la tâche de chaque heure, par exemple), n'est jamais fini par la tâche.
  - Il n'y a ni erreur ni alerte : « nul < instant du passage » n'est jamais vrai en SQL. C'est contraire à K5.
  - Un instant récrit plus tard ferait de même passer un lien du départ après le passage.
- **Les règles générales ne suffisent pas.** `tables-de-la-base.md` l. 83-84 (colonne `NOT NULL` sauf absence qui a un sens, contrainte « là où une valeur peut être fausse ») et l. 178 (« Ce que les règles disent figé… gardé par un déclencheur nommé ») le couvrent en partie. Elles ne disent ni la condition, ni le test.
- **Côté `societes`.** La colonne du passage n'est pas dite nulle pour une société qui n'est pas un cabinet.

**Correction recommandée.**
- À la l. 27, après « distinct de son `created_at` », écrire : « ; une contrainte de contrôle nommée exige cet instant sur toute ligne qui n'est pas une déclaration et l'interdit sur une déclaration, et un déclencheur nommé refuse de le changer une fois écrit ; une contrainte de contrôle nommée interdit l'instant du passage sur une société qui n'est pas un cabinet ».
- À la fin de la l. 27, avant la marque, écrire : « ; chacun a ses tests, dont un lien né par chaque chemin, rattachement par la tâche de chaque heure compris, qui porte son instant ».
- C'est une décision de Claude : aucune question.

### V5-4 · `isolation-cabinets.md` l. 81 ne nomme pas l'instant que lit la tâche

**Où.** `isolation-cabinets.md` l. 81 (entrée 22), et `isolation-et-lectures.md` l. 57.

**Le défaut.**
- La ligne d'un lien appartient à la société cliente (`isolation-et-lectures.md` l. 46).
- La tâche du départ lit les liens actifs du cabinet comme une lecture permise hors portée, « (identifiant, client, état, origine) » (l. 81). Depuis T5-2, elle lit aussi l'instant de la naissance de chaque lien pour choisir ceux qu'elle finit.
- `isolation-et-lectures.md` l. 57 veut chaque lecture hors portée « explicite, filtrée, limitée aux champs nécessaires et testée ». L'instant n'est nommé nulle part, quelle que soit la portée de la parenthèse.
- `isolation-cabinets.md` a 34 041 caractères : la place y est.

**Correction recommandée.**
- À la l. 81, écrire « ses liens actifs, avec, au départ, l'instant de leur naissance (voir « Tables de la base, suite », « Instants du départ d'un cabinet »), et, à sa révocation ou à son départ, ses demandes de lien en cours (identifiant, client, état, origine) ».
- Si V5-1 est pris, la relecture du lien par un geste du cabinet lit aussi cet instant. Il est alors nommé à `isolation-et-lectures.md` l. 51, par la correction de V5-1.
- Raison : T5-2, et `isolation-et-lectures.md` l. 57.

### V5-5 · L'ordre des verrous ne place pas l'invitation ni la demande de lien (défaut antérieur au tour 5)

**Où.**
- `tables-de-la-base-suite.md` l. 18.
- `cabinets-suite.md` l. 48 et 66.
- `cabinets.md` l. 42.

**Le défaut.**
- **Les deux gestes.**
  - La tâche du départ tient la ligne de la société du cabinet en `FOR NO KEY UPDATE`, puis attend chaque invitation et demande ouverte pour la passer « Close » (l. 48).
  - Une naissance verrouille d'abord la société cliente (`cabinets.md` l. 42), puis la société du cabinet en `FOR SHARE` (l. 48). C'est vrai de l'acceptation d'une invitation ou d'une demande, comme de l'ajout de « Votre comptable » sur une invitation « En attente ». Ce `FOR SHARE` entre en conflit avec `FOR NO KEY UPDATE` : T5-1 ne change rien ici.
- **L'ordre n'est pas fixé.** La l. 18 ne nomme que la société cliente, la société du cabinet, le lien et le dossier. Aucune règle ne place l'invitation ni la demande.
- **L'interblocage.** Une acceptation qui verrouille son invitation, pour relire qu'elle est « En attente », avant la société du cabinet se bloque ainsi :
  - elle tient l'invitation et attend la société du cabinet ;
  - la tâche tient la société du cabinet et attend l'invitation.

  PostgreSQL rend alors une erreur technique.
- **Le test.** La paire existe déjà à la l. 66 (« départ et naissance d'un lien (acceptation d'une invitation ou d'une demande… »), mais elle ne dit pas « sans interblocage ».
- **L'origine.** Le défaut est né avec les verrous du départ, et non au tour 5.

**Correction recommandée.**
- À la l. 18, écrire « un geste qui verrouille plusieurs lignes parmi la société cliente, la société du cabinet, l'invitation ou la demande de lien, le lien et le dossier les verrouille dans cet ordre ».
- À la l. 66, ajouter « sans interblocage » à la paire qui existe déjà : « départ et naissance d'un lien (acceptation d'une invitation ou d'une demande, rattachement d'une déclaration, ajout de « Votre comptable » sur une invitation « En attente »), sans interblocage ».
- C'est une décision de Claude, technique : aucune question.

### V5-6 · Les tests de T5-2 ne distinguent pas `now()` de `clock_timestamp()`

**Où.** `cabinets-suite.md` l. 64 et 66.

**Le défaut.**
- T5-2 choisit `clock_timestamp()` contre `now()`, l'heure du début de la transaction. Aucun des tests ne fait échouer `now()` à coup sûr.
- **Ce qui compte.** `now()` est l'heure du début de la transaction. Ce qui distingue les deux fonctions est donc l'ordre où les deux transactions commencent, et non le moment où la naissance prend son instant.
- **Course grave** (l. 66, « la tâche du départ et une naissance de lien qui tient déjà le verrou partagé »).
  - Si la transaction de la naissance commence la première, `now()` des deux côtés passe aussi le test.
  - Seule une tâche dont la transaction commence avant celle de la naissance fait échouer `now()`.
- **Course inverse.** Il s'agit d'une naissance commencée avant le passage, qui n'obtient le verrou partagé qu'après une réactivation. Elle n'a aucun test. Celui de la réactivation (l. 66, « réactivation… puis naissance d'un lien ») commence la naissance après la réactivation, et `now()` le passe aussi.

**Correction recommandée.** À la l. 66, écrire deux tests :
- « tâche du départ, dont la transaction commence avant celle de la naissance, et naissance d'un lien qui tient déjà le verrou partagé de la société du cabinet, ce lien fini par la tâche » ;
- « naissance dont la transaction commence avant celle du passage « Résiliée » et qui n'obtient le verrou partagé de la société du cabinet qu'après une réactivation, ce lien gardé par la tâche qui tourne encore ».

Raison : T5-2 et le protocole n° 3.

## 4. Remarques (pas des défauts)

- **R1 · Renvoi de la l. 18.** Le renvoi « (voir `cabinets-suite.md`, « Verrous du départ ») » ne couvre que « Quitter PILIQI », son annulation et la tâche du départ. La levée de la suspension et la réactivation sont à la l. 24 du même fichier. La règle se suffit à elle-même : rien à corriger.
- **R2 · Une horloge qui avance.**
  - L'ordre des deux instants suppose que l'horloge du serveur de base avance.
  - `outillage.md` l. 67 fait passer toute la suite « sous faketime ». Si ce passage figeait l'horloge du serveur de base, la naissance et le passage porteraient le même instant. Le lien né juste avant ne serait pas fini, et le test de concurrence de T5-2 échouerait.
  - Le lot qui écrit le README des essais sous faketime y garde une horloge qui avance depuis l'instant donné. Ce n'est pas une règle à changer.
- **R3 · Le lot 1 bis.** Je reprends la remarque des tours 2 à 4, toujours vraie : `cabinets-suite.md` l. 31 dit encore « hors une commission de [prix] HT ». Le lot qui se commite le second écrit « [prix] TTC » dans cette seule mention.

## 5. Mots de l'éditeur

J'ai relu deux textes :
- les dernières sections de `decision-editeur-23-12-gratuit-et-commission.md` : nouvelle proposition, « tout est gratuit », membres et place, dépôts du cabinet ;
- dans `decisions-de-claude.md`, la liste qui va de l'option A à l'ordre des lots : K1 à K8, E3, E4, C1 à C23, PO, les lignes à retirer. E1 y est traité par K7.

- **Gratuité et paiement.** Le cabinet a tout gratuit, sans condition ni limite. Le tour 5 n'ajoute aucun prix, aucun seuil, aucune condition, aucun moyen de paiement (C13). Il ne touche pas au paiement noté sans opération de banque.
- **Clients liés seulement.** Le cabinet ne travaille qu'avec ses clients liés : ni dossier, ni fiche, ni facture hors d'eux. Le tour 5 n'ouvre aucune écriture hors d'un lien actif ou d'une déclaration, et un mode de verrou ou un instant ne change aucun droit. V5-1 va dans le même sens : il retire au cabinet réactivé des liens qui devaient avoir fini.
- **K5 et E4 (« Quitter PILIQI »).** K5 dit : « au départ, tous ses liens finissent, clients prévenus, le jour où le départ prend effet ».
  - T5-2 tient « tous ses liens » face aux courses.
  - T5-3 tient « clients prévenus ».
  - V5-1 et V5-2 ferment deux trous qui restent : un lien du départ encore ouvert au cabinet réactivé, et un lien né après l'effet sans avis.
- **E1 et K7, version stricte.** Aucune facture après la fin du lien. Le tour 5 n'y change rien. V5-1 ferme la seule voie par laquelle une facture pourrait suivre le jour d'effet.
- **Marques.**
  - La l. 27 est marquée « (décision de Claude) ». Elle répond à un défaut technique, pas à une question.
  - Les ajouts des l. 18 et 48 sont sous des marques déjà en place.
  - Aucune règle ne reprend la discussion, ne cite l'éditeur ni ne date une décision.

## 6. Droit, base et isolation

- **PostgreSQL.** J'ai relu la documentation officielle de la version 18.
  - **« Explicit Locking », table « Conflicting Row-Level Locks ».**
    - `FOR KEY SHARE` n'entre en conflit qu'avec `FOR UPDATE`.
    - `FOR SHARE` entre en conflit avec `FOR NO KEY UPDATE` et `FOR UPDATE`.
    - `FOR NO KEY UPDATE` entre en conflit avec `FOR SHARE`, `FOR NO KEY UPDATE` et `FOR UPDATE`.
    - `FOR NO KEY UPDATE` « will not block `SELECT FOR KEY SHARE` ». Tout `UPDATE` qui ne prend pas `FOR UPDATE` le prend.
    - Un `UPDATE` ne prend `FOR UPDATE` que s'il change une colonne qui porte un index unique utilisable par une clé étrangère, « so partial indexes and expressional indexes are not considered ».
  - **« Date/Time Functions », « Current Date/Time ».** `now()` équivaut à `transaction_timestamp()`, l'heure du début de la transaction. `clock_timestamp()` « returns the actual current time, and therefore its value changes even within a single SQL statement ».
  - **Conclusion.** `reponses-tour5.md` cite ces deux pages exactement, et T5-1 et T5-2 s'appuient sur elles à juste titre.
- **Base.**
  - Les deux colonnes nouvelles suivent `outillage.md` l. 42 : UTC, aucune heure par défaut en base.
  - Elles suivent aussi `tables-de-la-base.md` l. 78, qui veut la précision dite.
  - Leur contrainte et leur déclencheur manquent : c'est V5-3.
  - L'ordre des verrous est complet pour les gestes du tour 5, hors l'invitation et la demande : c'est V5-5.
- **Isolation.**
  - Le tour 5 n'ajoute aucune lecture d'une autre société, à un point près : l'instant de la naissance que lit la tâche du départ, qui doit être nommé (V5-4).
  - L'instant du passage est sur la ligne de la société du cabinet. La tâche et les gestes du cabinet la lisent depuis le contexte de cette société.
  - Aucun écran ni aucun message ne montre ces instants.
- **Droit.**
  - Aucune règle nouvelle du tour 5 ne touche au droit de la profession.
  - La citation du RGPD (art. 28, § 3, g) à la l. 53 ne change pas. V5-1 la fait tenir aussi pendant la fenêtre qui suit une réactivation.
  - Aucune règle ne repose sur une source non officielle seule, et aucun prix n'est écrit.
