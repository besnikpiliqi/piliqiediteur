# W30 · lot 2 · réponses au tour 6 de la relecture

Les six défauts de la relecture du tour 6 sont numérotés ici T6-1 à T6-6, dans l'ordre de sa liste ; ce sont V5-1 à V5-6 de `verification-tour5.md`. Tous sont non bloquants, et aucun n'est jugé faux. Chacun est corrigé par sa voie recommandée dans `proposition.json`, puis repris dans `proposition.md`. La copie d'avant est dans `avant-correction-tour6/`.

Plusieurs points s'écartent de la lettre de la correction proposée, sans en changer le sens. Chacun est dit à son défaut, avec sa preuve :
- T6-1 : « ne précède pas … s'il y en a eu un » au lieu de « suit », la phrase de la l. 48 qui commence par le lien qu'elle vise, et l'autre côté de la limite dans les tests ;
- T6-3 : la place de la clause des contraintes, et la phrase des tests ;
- T6-4 : l'instant mis dans la liste des champs, au lieu d'être mis devant elle ; et la même lecture nommée à `isolation-cabinets.md` l. 39, que la relecture ne citait pas ;
- T6-6 : la naissance du premier test « jugée au dernier instant du jour d'effet », sans quoi T6-2 la refuserait.

## Contrôle et tailles

- `python3 -I outils/controle.py proposition.json` répond « AUCUNE ERREUR » (sortie dans `travail/sortie-controle-tour6.txt`), avant et après la nouvelle écriture de `proposition.md`.
- **La proposition passe de 87 à 88 entrées.** `isolation-et-lectures.md` l. 51 n'était dans aucune entrée : T6-1 et T6-4 la changent, et elle est remplacée sur place par une entrée nouvelle, ajoutée à la fin de la liste (indice 87), pour que les indices des 87 autres ne bougent pas.
  - Changent seulement, dans leur `apres` et leur `raison` : les entrées 12 (`cabinets-suite.md`), 16 (`isolation-cabinets.md` l. 39), 22 (`isolation-cabinets.md` l. 81) et 26 (`tables-de-la-base-suite.md`). Chaque « avant » des 87 entrées d'avant est identique.
  - Dans les fichiers nouveaux, ne changent que `cabinets-suite.md` l. 48, 64 et 66, et `tables-de-la-base-suite.md` l. 18 et 27. Chacun garde son nombre de lignes (68 et 27).
- **`couverture-lot2.tsv`.** Ses deux lignes de `isolation-et-lectures.md` l. 51 disaient « laissée » ; elles citent maintenant la correction du tour 6 (T6-1, T6-4), le verrou partagé de la ligne du lien, sur lequel s'appuie la garde « client lié », restant. Aucune autre ligne ne change : 670 lignes « laissée », 310 lignes qui citent un point du plan, 5 « correction du tour 1 » et 2 « correction du tour 6 ».
- `questions-lot2.md` ne change pas : aucune question nouvelle (voir chaque défaut).
- Tailles après le lot, mesurées par `len()` :

  | Fichier | Avant le tour 6 | Après le tour 6 |
  |---|---|---|
  | `cabinets-suite.md` | 22 632 | 23 877 |
  | `tables-de-la-base-suite.md` | 17 197 | 18 209 |
  | `isolation-cabinets.md` | 34 041 | 34 273 |
  | `isolation-et-lectures.md` | 30 010 | 30 282 |

  Aucun autre fichier ne change, et aucun n'atteint 40 000.
- **Pour refaire les corrections**, depuis la copie d'avant :
  1. `travail/corriger_tour6.py` ;
  2. `travail/corriger_couverture_tour6.py` ;
  3. `travail/corriger_textes_tour6.py`, qui récrit `travail/textes_proposition.py` et `travail/ecrire_proposition_md.py` depuis leurs copies d'avant ;
  4. `travail/ecrire_proposition_md.py travail/sortie-controle-tour6.txt`, qui lit aussi `travail/textes_tour6.py`.

  Relancer un script d'un tour précédent perdrait ces corrections.

## T6-1 · Un lien du départ ne s'ouvre plus au cabinet, même avant que la tâche l'ait fini (voie recommandée)

### Ce qui est vrai dans le défaut

- La tâche passe la société du cabinet « Résiliée » dans sa première transaction, puis finit les liens un par un, chacun dans sa transaction (`cabinets-suite.md` l. 48).
- Dès ce passage, le propriétaire peut réactiver le jour même (`abonnements.md` l. 81), et le cabinet redevient actif (`cabinets.md` l. 35).
- Tant que la tâche n'avait pas atteint un lien du départ, `verrouiller_lien_actif` le rendait (`tables-de-la-base-suite.md` l. 15) et la relecture du lien le trouvait actif (`isolation-et-lectures.md` l. 51). Le cabinet réactivé pouvait donc lire chez ce client, y écrire et lui facturer après le jour où ce lien devait finir, contre K5, la l. 53 (« un cabinet réactivé ne retrouve aucun lien ») et E1, version stricte.

### Ce qui est écrit

- **`cabinets-suite.md` l. 48.** Après « un lien né après une réactivation n'est jamais touché » : « ; un lien né avant le dernier passage « Résiliée » de son cabinet ne s'ouvre plus au cabinet, même avant que la tâche l'ait fini : `verrouiller_lien_actif` ne le rend pas, et la relecture du lien de toute lecture et de tout geste du cabinet chez ce client, la liste de ses clients liés comprise, le tient pour fini ».
  - **Écart de la lettre : l'ordre des mots.** La relecture commençait par « tant que la tâche ne l'a pas fini, un lien né avant… ». Placé juste après « un lien né après une réactivation n'est jamais touché », ce « l' » se serait d'abord rattaché à ce lien-là, celui que la tâche ne touche jamais. La phrase commence donc par le lien qu'elle vise, et « même avant que la tâche l'ait fini » le suit. Le texte reste celui de la relecture.
- **`tables-de-la-base-suite.md` l. 27.** « la tâche du départ ne finit que les liens actifs dont l'instant de naissance précède celui du passage, et, pour le cabinet, `verrouiller_lien_actif` et la relecture du lien de toute lecture et de tout geste du cabinet chez son client comparent l'instant de la naissance du lien à celui du dernier passage « Résiliée » de la société du cabinet, s'il y en a eu un, ligne du cabinet lue dans son propre contexte, et tiennent pour fini un lien né avant ce passage, même avant que la tâche l'ait fini ».
- **`isolation-et-lectures.md` l. 51 (entrée nouvelle).** Après « vérifie qu'il est actif » : « et, pour un compte du cabinet, que l'instant de sa naissance ne précède pas le dernier passage « Résiliée » de la société du cabinet, s'il y en a eu un (voir « Tables de la base, suite », « Instants du départ d'un cabinet ») ».
  - **Écart de la lettre : « ne précède pas … s'il y en a eu un » au lieu de « suit ».** L'instant du passage est nul pour tout cabinet qui n'est jamais parti (l. 27 : « nul si elle n'est jamais passée « Résiliée » »). Écrite « suit le dernier passage », la comparaison se ferait avec nul ; en SQL, elle ne serait jamais vraie, et elle fermerait tous les liens de tous les cabinets. « Ne précède pas » est aussi le complément exact du critère de la tâche (« précède ») : aucun lien n'est à la fois gardé par la tâche et fermé au cabinet, ni l'inverse, même à instants égaux.
  - « relit, dans sa transaction, la ligne du lien », que cite `tables-de-la-base-suite.md` l. 18, reste mot pour mot.
  - **La marque.** La ligne portait « (décision de Claude, option recommandée) ». La partie nouvelle est une décision technique, sans question : la marque devient « (décision de Claude, option recommandée ; instant de la naissance : décision de Claude) ».
  - L'expert-comptable déclaré, qui n'a pas de société de cabinet, ne change pas : « pour un compte du cabinet ».
- **Ce qui ne change pas.** La tâche, qui verrouille le lien en écriture, et les gestes du client trouvent toujours le lien actif jusqu'à ce que la tâche le finisse. Seuls la fonction de verrou et la relecture des gestes du cabinet changent.
- **Test au départ (l. 64).** « et, entre la réactivation et la reprise, une facture, un message, un dépôt et une lecture du cabinet sur un lien du départ que la tâche n'a pas encore fini refusés avec le message d'un lien fini, puis ce lien fini par la tâche, un lien né après la réactivation et ceux d'un cabinet jamais passé « Résiliée » restant ouverts au cabinet ».
  - **Écart de la lettre : l'autre côté de la limite.** Le lien né après la réactivation et les liens d'un cabinet jamais parti, qui restent ouverts, sont l'autre côté de la limite que veut le protocole n° 3. Le second est le cas que « s'il y en a eu un » protège.
- **La garde « client lié » (`isolation-cabinets.md` l. 39) : voir T6-4.**

### L'autre voie

La réactivation d'un cabinet parti finirait elle-même les liens du départ qui restent, chacun dans sa transaction, avant de rendre le cabinet actif. Elle n'est pas prise :
- elle allonge la réactivation et touche à « le jour même » (`abonnements.md` l. 81, décision de l'éditeur précisée par Claude) ;
- la voie prise ne change aucune décision de l'éditeur et ne touche ni à l'argent ni au droit d'un tiers : elle retire seulement au cabinet réactivé des liens qui devaient avoir fini.

Aucune question n'est donc posée.

## T6-2 · La naissance refusée depuis l'effet d'un départ jusqu'à la réactivation (voie recommandée)

### Ce qui est vrai dans le défaut

- Le départ prend effet « à la fin du jour choisi » (l. 47), mais la société n'est écrite « Résiliée » que par la tâche, qui passe après (l. 48).
- Lue sur l'état écrit, la naissance passait dans cet intervalle : depuis T5-3, elle ne relit plus la date, le départ ayant pris effet, et le client ne recevait aucun avis ; la tâche finissait ensuite ce lien, né avant le passage, et écrivait au client une date de fin antérieure à sa naissance. C'est contraire à K5 (« clients prévenus ») et à la l. 53.
- Le test de T5-3 ne fixait la limite que d'un côté (« le jour d'effet compris »).

### Ce qui est écrit

- **L. 48**, à la lettre : « et relit qu'il est actif et la date de son départ s'il est confirmé et n'a pas encore pris effet, la naissance étant refusée depuis l'effet d'un départ jusqu'à la réactivation, même avant que la tâche passe la société « Résiliée » ».
- **« Jusqu'à la réactivation »** : sans cette borne, un départ déjà effectif refuserait toute naissance après une réactivation, contre la fin de la l. 48 et le test de la l. 66.
- **L'avis de la l. 52** reste juste : avant une réactivation, toute naissance permise l'est avant l'effet.
- **Test au départ (l. 64)**, à la lettre : « et, au premier instant du lendemain du jour d'effet, la tâche pas encore passée, la naissance refusée par chaque chemin ».

Aucune question : décision technique, sans argent ni droit d'un tiers.

## T6-3 · Les deux instants ont leurs contraintes et leur déclencheur nommés (voie recommandée)

### Ce qui est vrai dans le défaut

- La l. 27 disait l'instant de la naissance « nul tant que la ligne n'est qu'une déclaration » et « écrit une seule fois », sans nommer ce qui le tient, alors que chaque autre puce du fichier nomme sa contrainte et son déclencheur.
- Un lien actif dont l'instant resterait nul ne serait jamais fini par la tâche, sans erreur : « nul < instant du passage » n'est jamais vrai en SQL. Un instant récrit plus tard ferait de même.
- La l. 26 précède la l. 27 et ne la couvre pas.

### Ce qui est écrit

- **L. 27** : « une contrainte de contrôle nommée exige l'instant de la naissance sur toute ligne de `liens_cabinet` qui n'est pas une déclaration et l'interdit sur une déclaration, un déclencheur nommé refuse de le changer une fois écrit, et une contrainte de contrôle nommée interdit l'instant du passage sur une société qui n'est pas un cabinet ».
  - **Écart de la lettre : la place de la clause.** La relecture la mettait juste après « distinct de son `created_at` ». La phrase suivante commence par « chacun en `timestamptz` à la microseconde » : ce « chacun » se serait alors rattaché aux contraintes, et non plus aux deux instants. La clause suit donc « donne l'ordre des deux instants », juste avant le critère de la tâche. « L'instant de la naissance » et « de `liens_cabinet` » sont nommés, puisque la clause ne suit plus la phrase du lien.
- **Fin de la l. 27, avant la marque** : « ces contraintes, ce déclencheur et ces comparaisons ont leurs tests, dont un lien né par chaque chemin, rattachement par la tâche de chaque heure compris, qui porte son instant, et le lien d'un cabinet jamais passé « Résiliée », qui reste ouvert ».
  - **Écart de la lettre.** « Chacun a ses tests » ne disait pas de quoi il s'agit, après une phrase sur `verrouiller_lien_actif` (T6-1). Les comparaisons de T6-1 y sont aussi, et le lien d'un cabinet jamais parti en est l'autre côté de la limite (protocole n° 3).
- La marque reste « (décision de Claude) ». Aucune question.

## T6-4 · L'instant de la naissance est nommé parmi les champs lus (voie recommandée)

### Ce qui est vrai dans le défaut

- La ligne d'un lien appartient à la société cliente (`isolation-et-lectures.md` l. 46).
- La tâche du départ lit l'instant de la naissance de chaque lien pour choisir ceux qu'elle finit, et `isolation-et-lectures.md` l. 57 veut chaque lecture hors portée « limitée aux champs nécessaires ». L'instant n'était nommé nulle part.

### Ce qui est écrit

- **`isolation-cabinets.md` l. 81** : « ses liens actifs et, à sa révocation ou à son départ, ses demandes de lien en cours (identifiant, client, état, origine et, au départ, l'instant de la naissance de chaque lien ; voir « Tables de la base, suite », « Instants du départ d'un cabinet ») ».
  - **Écart de la lettre : l'instant dans la liste des champs.** La relecture écrivait « ses liens actifs, avec, au départ, l'instant de leur naissance (…), et, à sa révocation ou à son départ, ses demandes de lien en cours (identifiant, client, état, origine) ». Ainsi placé, l'ajout détachait des liens la liste « (identifiant, client, état, origine) », qui ne se serait plus lue que pour les demandes : la ligne aurait perdu la limite des champs des liens, alors qu'une ligne qu'on change garde toute sa règle. L'instant est donc ajouté dans cette liste, pour les seuls liens et au seul départ. Le sens que veut la relecture est gardé.
- **`isolation-et-lectures.md` l. 51** : la relecture du lien par un compte du cabinet le nomme (T6-1).
- **`isolation-cabinets.md` l. 39 : ce qui découle de T6-1 et T6-4, que la relecture ne citait pas.**
  - Depuis T6-1, `verrouiller_lien_actif`, que la garde « client lié » appelle (`tables-de-la-base-suite.md` l. 15), lit aussi l'instant de la naissance du lien.
  - La l. 39 nomme ce que la garde lit de la ligne du lien : « le seul état du lien du dossier de la fiche ». La garde se fait dans un établissement du cabinet, et non chez le client : `isolation-et-lectures.md` l. 51 ne la couvre pas.
  - Par la raison même de T6-4 (l. 57), l'instant y est nommé : « le seul état du lien du dossier de la fiche et l'instant de sa naissance (voir « Tables de la base, suite », « Instants du départ d'un cabinet »), relus dans le cabinet sous verrou partagé dans la transaction de l'écriture ». Ce n'est pas une règle nouvelle : c'est la lecture que fait déjà T6-1, nommée là où la liste l'exige.
  - L'instant du passage est sur la ligne de la société du cabinet, lue dans son propre contexte : aucune lecture hors portée.

Aucune question : décision technique.

## T6-5 · L'invitation et la demande de lien dans l'ordre des verrous (voie recommandée)

### Ce qui est vrai dans le défaut

- La tâche du départ tient la société du cabinet en `FOR NO KEY UPDATE`, puis attend chaque invitation et demande ouverte (l. 48).
- Une acceptation, ou l'ajout de « Votre comptable » sur une invitation « En attente », verrouille la société cliente (`cabinets.md` l. 42), puis la société du cabinet en `FOR SHARE`, qui entre en conflit avec `FOR NO KEY UPDATE` (documentation de PostgreSQL, « Explicit Locking », table « Conflicting Row-Level Locks ») : T5-1 ne réglait rien ici.
- Une acceptation qui verrouillerait l'invitation avant la société du cabinet tiendrait l'invitation en attendant la société du cabinet, pendant que la tâche tiendrait la société du cabinet en attendant l'invitation.

### Ce qui est écrit

- **`tables-de-la-base-suite.md` l. 18**, à la lettre : « un geste qui verrouille plusieurs lignes parmi la société cliente, la société du cabinet, l'invitation ou la demande de lien, le lien et le dossier les verrouille dans cet ordre ».
- **`cabinets-suite.md` l. 66**, à la lettre : « départ et naissance d'un lien (acceptation d'une invitation ou d'une demande, rattachement d'une déclaration, ajout de « Votre comptable » sur une invitation « En attente »), sans interblocage ».
- **L'ordre tient pour les autres gestes.** La tâche du départ (société du cabinet, puis invitations et demandes) le suit. L'invitation rendue caduque à la création d'une société la verrouille après la ligne de cette société, qui vient de naître. Le retrait d'une invitation et le refus d'une demande par le cabinet ne verrouillent, d'après les règles, aucune autre ligne de la liste ; leur vérification de clé (`FOR KEY SHARE`) passe le `FOR NO KEY UPDATE` de la tâche (T5-1).

Aucune question : décision technique.

## T6-6 · Deux tests qui fixent l'ordre où commencent les deux transactions (voie recommandée)

### Ce qui est vrai dans le défaut

- `now()` est l'heure du début de la transaction, et `clock_timestamp()` l'heure réelle de l'appel (documentation de PostgreSQL, « Date/Time Functions », « Current Date/Time »). Seul l'ordre où commencent les deux transactions distingue les deux fonctions.
- Le test de la course grave passait aussi avec `now()` si la transaction de la naissance commençait la première, et la course inverse n'avait aucun test.

### Ce qui est écrit

À la l. 66, le test du tour 5 (« tâche du départ et naissance d'un lien qui tient déjà le verrou partagé de la société du cabinet, ce lien fini par la tâche ») est remplacé par les deux tests :
- « tâche du départ, dont la transaction commence avant celle de la naissance, et naissance d'un lien, jugée au dernier instant du jour d'effet, qui tient déjà le verrou partagé de la société du cabinet, ce lien fini par la tâche » ;
- « naissance d'un lien dont la transaction commence avant celle du passage « Résiliée » et qui n'obtient le verrou partagé de la société du cabinet qu'après une réactivation, ce lien gardé par la tâche qui tourne encore ».

Le test du tour 5 n'est pas affaibli : le premier test nouveau le contient, avec l'ordre des transactions en plus.

**Écart de la lettre : « jugée au dernier instant du jour d'effet ».** C'est la conséquence de T6-2, pris au même tour.
- La tâche ne commence qu'après l'effet du départ. Une naissance dont la transaction commence après la sienne commence donc elle aussi après l'effet, et, depuis T6-2, elle est refusée : à la lettre, « ce lien fini par la tâche » ne pourrait jamais arriver.
- Le cas reste réel. La naissance juge l'effet du départ à l'heure de son geste, celle du serveur de l'application, alors que les deux instants se prennent à l'horloge de la base. Un serveur de l'application un peu en retard sur la base laisse passer une naissance jugée avant la fin du jour d'effet, dans une transaction qui commence après celle de la tâche. C'est cet écart d'horloge entre serveurs que `clock_timestamp()` rend sans effet (`reponses-tour5.md`, T5-2).
- Le test fige l'heure de l'application de la naissance au dernier instant du jour d'effet, comme le veut `outillage.md` l. 66 (« toute attente liée au calendrier fige le temps à un instant écrit avec son fuseau »), pendant que l'ordre des transactions est celui de la base. Avec `now()`, ce lien né après le début de la transaction de la tâche porterait un instant plus tard que le passage et resterait : le test échoue.
- Le second test n'a pas ce problème : la naissance y obtient le verrou après la réactivation, et T6-2 la laisse passer (« jusqu'à la réactivation »). Avec `now()`, son instant précéderait le passage, et la tâche qui tourne encore finirait ce lien neuf : le test échoue.

Aucune question : décision technique.

## Remarques (pas des défauts, rien d'ajouté)

- **R1 · Les autres gestes entre l'effet et le passage de la tâche.** T6-2 ferme la naissance d'un lien entre la fin du jour d'effet et le passage « Résiliée ». Les autres gestes du cabinet sur un lien encore actif dans ce même intervalle (une facture, par exemple) suivent la règle générale de toute cause appliquée par une tâche (`cabinets-suite.md` l. 35, « dans la transaction de la tâche qui l'applique »), comme la résiliation d'une société cliente. La relecture ne le relève pas, et la tâche ne demande aucune règle au-delà des défauts : rien n'est ajouté. Le lot qui code le départ relira ce point, et une nouvelle relecture pourra le relever si elle le juge nécessaire.
- **R2 · L'horloge qui avance** (remarque R2 du tour 5). Le premier test de T6-6 fige l'heure de l'application, jamais celle de la base. L'ordre des deux instants suppose toujours une horloge de la base qui avance, que le lot qui écrit le README des essais sous faketime y garde.
- **R3 · Le lot 1 bis.** `cabinets-suite.md` l. 31 dit encore « hors une commission de [prix] HT ». Le lot qui se commite le second écrit « [prix] TTC » dans cette seule mention.

## `proposition.md`

- Une section « Corrections du tour 6 » est ajoutée.
- « Comment lire ce document » dit 88 entrées, et que l'entrée de `isolation-et-lectures.md` l. 51 est ajoutée par le tour 6, hors plan ; son point est « correction du tour 6, hors plan ».
- « Couverture » dit les 670 lignes « laissée » et les 2 lignes « correction du tour 6 ».
- La partie « Tables et base » est reprise : « Verrous du départ », « Verrous d'un dossier » (l'invitation ou la demande de lien dans l'ordre) et « Instants du départ d'un cabinet ».
- La partie « Tests » est reprise : « Départ et révocation du cabinet » et « Concurrence ».
- La phrase qui explique les raisons nomme « Tour 6 : … » (défauts T6-1 à T6-6).
- Les tailles et les lignes changées sont recalculées par `travail/ecrire_proposition_md.py`.
