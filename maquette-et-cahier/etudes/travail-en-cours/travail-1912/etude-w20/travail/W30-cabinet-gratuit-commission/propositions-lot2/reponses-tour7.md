# W30 · lot 2 · réponses au tour 7 de la relecture

Les quatre défauts de la relecture du tour 7 sont numérotés ici T7-1 à T7-4, dans l'ordre de sa liste ; ce sont V6-1 à V6-4 de `verification-tour6.md`. Tous sont non bloquants, et aucun n'est jugé faux. Chacun est corrigé par sa voie recommandée dans `proposition.json`, puis repris dans `proposition.md`. La copie d'avant est dans `avant-correction-tour7/`.

Plusieurs points s'écartent de la lettre de la correction proposée, sans en changer le sens. Chacun est dit à son défaut, avec sa preuve :
- T7-2 : « avec les mêmes exceptions » et « hors celles d'un compte de la société cliente » dans le déclencheur ; la copie de l'instant placée dans « Instants du départ d'un cabinet » ; « dans la transaction de cette naissance » ; les deux instants que lit la naissance, nommés à `isolation-cabinets.md` l. 81 ; une réponse du client acceptée, dans les tests ;
- T7-3 : la place de la clause et la phrase des tests ;
- T7-4 : la paire de concurrence « départ et facture au jour d'effet » dit son issue.

## Contrôle et tailles

- `python3 -I outils/controle.py proposition.json` répond « AUCUNE ERREUR » (sortie dans `travail/sortie-controle-tour7.txt`), avant et après la nouvelle écriture de `proposition.md`.
- **La proposition passe de 88 à 89 entrées.** `isolation-cabinets.md` l. 44 n'était dans aucune entrée : T7-1 la change, et elle est remplacée sur place par une entrée nouvelle, ajoutée à la fin de la liste (indice 88), pour que les indices des 88 autres ne bougent pas.
  - Changent seulement, dans leur `apres` et leur `raison` : les entrées 12 (`cabinets-suite.md`), 16 (`isolation-cabinets.md` l. 39), 22 (`isolation-cabinets.md` l. 81), 26 (`tables-de-la-base-suite.md`) et 87 (`isolation-et-lectures.md` l. 51). Chaque « avant » des 88 entrées d'avant est identique.
  - Dans les fichiers nouveaux, ne changent que `cabinets-suite.md` l. 48, 64 et 66, et `tables-de-la-base-suite.md` l. 16 et 27. Chacun garde son nombre de lignes (68 et 27).
- **`couverture-lot2.tsv`.** Aucune de ses lignes ne citait `isolation-cabinets.md` l. 44 : une ligne « correction du tour 7 » est ajoutée à la fin, et le fichier passe de 987 à 988 lignes, en-tête non compté. Les deux lignes de `isolation-et-lectures.md` l. 51 disent « l'instant de la naissance du lien » au lieu de « l'instant de sa naissance », comme la ligne qu'elles citent. Aucune autre ligne ne change : 670 lignes « laissée », 310 lignes qui citent un point du plan, 5 « correction du tour 1 », 2 « correction du tour 6 » et 1 « correction du tour 7 ».
- `questions-lot2.md` ne change pas : aucune question nouvelle (voir chaque défaut).
- Tailles après le lot, mesurées par `len()` :

  | Fichier | Avant le tour 7 | Après le tour 7 |
  |---|---|---|
  | `cabinets-suite.md` | 23 877 | 25 121 |
  | `tables-de-la-base-suite.md` | 18 209 | 19 257 |
  | `isolation-cabinets.md` | 34 273 | 34 824 |
  | `isolation-et-lectures.md` | 30 282 | 30 291 |

  Aucun autre fichier ne change, et aucun n'atteint 40 000. `cabinets.md` (39 989 après le lot) n'est pas touché.
- **Pour refaire les corrections**, depuis la copie d'avant :
  1. `travail/corriger_tour7.py` ;
  2. `travail/corriger_couverture_tour7.py` ;
  3. `travail/corriger_textes_tour7.py`, qui récrit `travail/textes_proposition.py` et `travail/ecrire_proposition_md.py` depuis leurs copies d'avant ;
  4. `travail/ecrire_proposition_md.py travail/sortie-controle-tour7.txt`, qui lit aussi `travail/textes_tour7.py`.

  Relancer un script d'un tour précédent perdrait ces corrections.

## T7-1 · Trois lignes d'isolation dites sans ambiguïté (voie recommandée)

### Ce qui est vrai dans le défaut

- À `isolation-et-lectures.md` l. 51, « pour un compte du cabinet » venait juste après « vérifie qu'il est actif et » et avant la suite des « que ». On pouvait le lire comme portant aussi sur la case ou le partage, l'établissement visé et le rôle, qui valent pour l'expert-comptable déclaré comme pour le cabinet (`cabinets.md` l. 61).
- « L'instant de sa naissance », juste après « un compte du cabinet », pouvait se lire comme la naissance du compte ; à `isolation-cabinets.md` l. 39, « sa » pouvait viser la fiche, le dossier ou le lien.
- `isolation-cabinets.md` l. 44 nomme les champs de la liste des liens actifs du propriétaire d'un cabinet, « (dénomination, SIREN, date du lien) ». Depuis T6-1, la liste des clients liés tient pour fini un lien né avant le dernier passage « Résiliée » (`cabinets-suite.md`, « Verrous du départ ») : elle lit donc l'instant de la naissance du lien, sur une ligne de la société cliente (`isolation-et-lectures.md` l. 46), et `isolation-et-lectures.md` l. 57 veut chaque lecture hors portée « limitée aux champs nécessaires ».

### Ce qui est écrit

- **`isolation-et-lectures.md` l. 51**, à la lettre de la correction : les trois vérifications communes d'abord, puis « et, pour un compte du cabinet, que l'instant de la naissance du lien ne précède pas le dernier passage « Résiliée » de la société du cabinet, s'il y en a eu un ». La ligne garde son retrait « - » à deux espaces, sa phrase « relit, dans sa transaction, la ligne du lien », que cite `tables-de-la-base-suite.md`, et sa marque.
- **`isolation-cabinets.md` l. 39** : « et l'instant de la naissance de ce lien ».
- **`isolation-cabinets.md` l. 44** (entrée nouvelle) : « (dénomination, SIREN, date du lien et instant de la naissance du lien, voir « Tables de la base, suite », « Instants du départ d'un cabinet ») ».
  - La ligne portait « (décision de Claude, option recommandée) ». Comme à la l. 51 au tour 6, la partie nouvelle, décision technique sans question, porte sa marque : « (décision de Claude, option recommandée ; instant de la naissance : décision de Claude) ».
  - L'instant du passage est sur la ligne de la société du cabinet, lue dans son propre contexte : rien d'autre à nommer.

Aucune question : décision technique.

## T7-2 · Le cabinet réactivé ne touche plus au dossier d'un lien du départ (voie recommandée)

### Ce qui est vrai dans le défaut

- T6-1 ferme au cabinet réactivé un lien du départ que la tâche n'a pas encore fini, mais seulement pour `verrouiller_lien_actif`, la relecture du lien chez le client et la liste de ses clients liés. Le dossier reste « lié » jusqu'au passage de la tâche.
- **(a)** Le déclencheur « Dossier au lien terminé » (`tables-de-la-base-suite.md` l. 16) ne regardait que l'état du dossier : une requête forgée du cabinet réactivé pouvait encore écrire la production de ce dossier dans ses propres tables, contre `cabinets-suite.md` l. 53 (« un cabinet réactivé ne retrouve aucun lien ») et `equipe-du-cabinet.md` l. 72.
- **(b)** La liste tenant ce client pour non lié, le cabinet pouvait l'inviter, l'invitation devenant une demande de rattachement. Si le client acceptait avant la tâche, l'index unique partiel « au plus un lien actif » (`cabinets.md` l. 42) et l'unicité (societe_id, siren) des dossiers (`tables-de-la-base-suite.md` l. 17) s'y opposaient ; le dossier encore « lié » n'était pas relié (`equipe-du-cabinet.md` l. 61), et `cabinets.md` l. 41 ne fait finir le lien précédent que par le lien d'un autre cabinet : erreur technique.

### Ce qui est écrit

- **`tables-de-la-base-suite.md` l. 16**, avant la marque : « ; il refuse de même ces écritures, avec les mêmes exceptions, hors celles d'un compte de la société cliente, pour un dossier encore lié dont le lien est né avant le dernier passage « Résiliée » de la société du cabinet, d'après l'instant de la naissance de ce lien que le dossier recopie (ci-dessous, « Instants du départ d'un cabinet ») ». La marque devient « (décision de Claude, option recommandée ; dossier d'un lien du départ : décision de Claude) ».
  - **Écart de la lettre : « avec les mêmes exceptions ».** « Ces écritures » seul pouvait se lire sans les exceptions de la ligne. Or la tâche du départ passe « Close » les honoraires à facturer de ce dossier dans la transaction de la fin du lien et tient son montant à régler, et la naissance d'un lien nouveau (ci-dessous) relie ce dossier : sans les exceptions, le déclencheur aurait refusé la tâche elle-même et la reliaison.
  - **Écart de la lettre : « hors celles d'un compte de la société cliente ».** Le client écrit dans des tables du dossier, depuis son contexte : ses messages et ses réponses aux demandes et aux questions, son accord sur une CA3 et la signature de la lettre de mission (`isolation-cabinets.md` l. 58 à 60), chaque ligne portant son auteur, compte du cabinet ou compte de la société du lien (l. 58 : « la base exigeant exactement un auteur »). Ses gestes trouvent le lien actif jusqu'à ce que la tâche le finisse : T6-1 ne change que les gestes du cabinet. À la lettre, un geste du client admis par l'application aurait buté sur le déclencheur, en erreur technique, ce que `ecrans.md` refuse. Le défaut ne vise d'ailleurs que le cabinet réactivé. De l'autre côté de la limite, le test au départ (l. 64) accepte une réponse du client.
- **`tables-de-la-base-suite.md` l. 27 : la copie de l'instant sur le dossier.** « le dossier recopie l'instant de la naissance de son lien, la même valeur, jamais un second appel de l'horloge, dans la transaction de ce lien et à chaque reliaison, dans une colonne jamais nulle », et « un déclencheur nommé refuse de changer la copie du dossier hors d'une reliaison ».
  - C'est la première voie de la correction : le déclencheur ne lit que le dossier et la ligne de la société du cabinet, dans son propre contexte, sans lecture nouvelle de la ligne du lien, qui appartient à la société cliente.
  - **Écart de la lettre : la place.** La correction disait « gardé comme à la l. 27 » sans dire où l'écrire ; la l. 16 renvoie à « Instants du départ d'un cabinet », qui dit déjà les instants, leur garde et leurs tests : la copie y est écrite.
  - **« La même valeur, jamais un second appel de l'horloge »** : `clock_timestamp()` change à chaque appel, si bien qu'un second appel donnerait au dossier un instant un peu plus tard que celui du lien ; un lien né juste avant le passage pourrait alors être fini par la tâche sans que son dossier soit tenu pour celui d'un lien du départ.
  - **Le test** (même ligne) : un lien né par chaque chemin, rattachement par la tâche de chaque heure compris, « son dossier, relié compris, portant la même valeur ».
- **`cabinets-suite.md` l. 48**, après « le tient pour fini » : « ; la naissance d'un lien nouveau entre ce cabinet et ce client met d'abord fin à ce lien du départ, dans la transaction de cette naissance, comme le ferait la tâche, avec les effets d'une fin décidée du côté du cabinet, puis relie le dossier de ce client au lien nouveau, dans l'ordre des verrous (voir « Tables de la base, suite », « Verrous d'un dossier ») ».
  - C'est `cabinets.md` l. 41 étendu au même cabinet. Les verrous suivent l'ordre de `tables-de-la-base-suite.md` l. 18 : société cliente, société du cabinet, invitation ou demande, lien, dossier. La tâche, qui ne finit que les liens actifs et relit l'état sous le verrou de la société cliente, passe ensuite ce lien sans y toucher : il ne finit qu'une fois.
  - **Écart de la lettre : « dans la transaction de cette naissance »** au lieu de « dans sa propre transaction ». La même ligne emploie « chacun dans sa propre transaction » pour la transaction de chaque lien de la tâche ; « sa » aurait pu viser le lien du départ, et donc une transaction à part, alors que la fin et la naissance doivent se faire ensemble pour l'index « au plus un lien actif ».
  - **« Ce lien du départ »** et **« le dossier de ce client au lien nouveau »** au lieu de « ce lien » et « son dossier » : la phrase suit « un lien né après une réactivation » et « la relecture du lien », et « son » pouvait viser le cabinet.
- **`isolation-cabinets.md` l. 81 : ce qui découle de T7-2, que la relecture ne citait pas.** Pour reconnaître le lien du départ, la naissance compare l'instant de sa naissance, sur la ligne du lien, qui appartient à la société cliente (`isolation-et-lectures.md` l. 46), à l'instant du dernier passage « Résiliée », sur la ligne de la société du cabinet. L'une des deux est hors de la portée de qui fait le geste : le client qui accepte une invitation ou une demande, ou le cabinet qui accepte une demande. Par la raison de T6-4 et de T7-1 (`isolation-et-lectures.md` l. 57), la ligne des lectures du départ les nomme : « après la réactivation du cabinet, à la naissance d'un lien nouveau avec un client dont le lien du départ n'est pas encore fini, l'instant du dernier passage « Résiliée » du cabinet et celui de la naissance du lien du départ, pour mettre d'abord fin à ce lien du départ ». « Le lien du départ » est nommé deux fois, pour que ni l'instant lu ni le lien fini ne se lisent comme ceux du lien nouveau. Ce n'est pas une règle nouvelle : c'est la lecture que fait la correction, nommée là où la liste l'exige. La marque gagne « instants à la naissance d'un lien nouveau : décision de Claude ».
- **Tests.**
  - Au départ (l. 64) : « une écriture de production et une ligne d'« Honoraires à facturer » du cabinet sur le dossier d'un lien du départ que la tâche n'a pas encore fini refusées, même par une requête forgée, une réponse du client à une question de ce dossier acceptée tant que ce lien n'est pas fini, et un lien nouveau avec ce client qui met d'abord fin au lien du départ, puis relie son dossier, sans erreur technique ». Ces tests suivent « puis ce lien fini par la tâche » : sans « que la tâche n'a pas encore fini » et « tant que ce lien n'est pas fini », ils se seraient lus sur un lien déjà fini, où l'ancienne règle refusait déjà l'écriture du cabinet et où la réponse du client est refusée (`equipe-du-cabinet.md` l. 72).
  - De concurrence (l. 66), sous la forme des autres paires de la ligne : « réactivation d'un cabinet parti, puis naissance d'un lien nouveau avec un client dont le lien du départ n'est pas encore fini, et tâche du départ, le lien du départ fini une seule fois, sans interblocage » (« le lien du départ » au lieu de « ce lien », le lien nouveau étant nommé juste avant).

### L'autre voie

Refuser la naissance, avec un message au cabinet et un au client (« réessayez dans quelques minutes »). Elle n'est pas prise :
- elle laisse au client et au cabinet un geste à refaire, sans rien gagner ;
- la voie prise ne fait que ce que la tâche aurait fait quelques minutes plus tard, avec les mêmes effets et les mêmes messages : elle ne change aucune décision de l'éditeur et ne touche ni à l'argent ni au droit d'un tiers.

Aucune question n'est donc posée.

## T7-3 · L'instant du passage « Résiliée » gardé des deux côtés (voie recommandée)

### Ce qui est vrai dans le défaut

- Depuis T6-1, un instant du passage nul veut dire « jamais parti ». T6-3 l'interdisait sur une société qui n'est pas un cabinet, mais rien ne l'exigeait quand un cabinet passe « Résiliée », et rien n'empêchait de l'effacer ou de le changer hors d'un passage.
- Un passage écrit sans son instant, ou un instant effacé à la réactivation, laissait la tâche ne finir aucun lien et rouvrait au cabinet réactivé tous les liens du départ, sans erreur, contre K5 et `cabinets-suite.md` l. 53.
- `tables-de-la-base.md` l. 84 à 89 ne lient aucun état à l'instant qui le date, et la l. 178 ne garde que ce qui est figé.

### Ce qui est écrit

- **L. 27** : « une contrainte de contrôle nommée interdit l'instant du passage sur une société qui n'est pas un cabinet, et un déclencheur nommé refuse qu'un cabinet passe « Résiliée » sans que l'instant de ce passage soit écrit dans la même transaction, ainsi que l'effacement de cet instant ou son changement hors d'un tel passage ».
  - Un déclencheur, et non une contrainte de contrôle : `tables-de-la-base.md` l. 90 interdit qu'une contrainte de contrôle lise une autre ligne, et l'état peut être tenu ailleurs que sur la ligne de `societes` (`abonnements.md` l. 91 lit « les abonnements en cours (société, état) »). La règle garde « dans la même transaction », sans fixer comment le déclencheur le vérifie : le lot qui crée la table le choisit, selon la table qui tient l'état.
  - **Écart de la lettre : la place.** La correction plaçait l'ajout juste après « interdit l'instant du passage sur une société qui n'est pas un cabinet ». Dans l'énumération, le « et » qui précédait cette dernière contrainte passe devant le déclencheur nouveau, qui devient le dernier élément ; « , et refuse d'effacer » devient « , ainsi que l'effacement », pour ne pas mettre deux « et » de suite.
  - La copie du dossier (T7-2) et son déclencheur prennent place dans la même énumération.
- **Les tests (même ligne).** « Ce déclencheur » devient « ces déclencheurs », puisque la ligne en a maintenant trois, et la phrase gagne, à la lettre, « un passage « Résiliée » sans son instant refusé, et l'instant du passage gardé, ni effacé ni changé, à la réactivation » (« l'instant du passage » au lieu de « l'instant », qui suivait « son dossier » et le lien).

Aucune question : décision technique.

## T7-4 · Un cabinet dont le départ a pris effet n'est plus actif (voie recommandée)

### Ce qui est vrai dans le défaut

- La date de fin annoncée au client est le jour d'effet (`cabinets-suite.md` l. 52 : « prendra fin ce jour-là », puis « a pris fin le JJ/MM/AAAA »), mais la société du cabinet n'est écrite « Résiliée » que par la tâche, qui passe après ; T6-2 ne fermait que la naissance d'un lien.
- Le cabinet, encore actif dans cet intervalle, pouvait émettre une facture datée du lendemain, après la fin annoncée, contre E1, version stricte, et la l. 50 (« au jour où le départ prend effet, sa société passe en lecture seule »).
- `proposition.md` annonçait le test « départ et facture au jour d'effet », qui n'était dans aucune règle.
- C'est la remarque R1 de `reponses-tour6.md`, qui laissait ce point à une relecture : il est réglé ici.

### Ce qui est écrit

- **`cabinets-suite.md` l. 48**, à la lettre : « la naissance étant refusée depuis l'effet d'un départ jusqu'à la réactivation, même avant que la tâche passe la société « Résiliée » » devient « un cabinet dont le départ a pris effet n'étant plus actif (voir `cabinets.md`), même avant que la tâche passe sa société « Résiliée », jusqu'à sa réactivation ».
  - Tout en découle : le serveur exige déjà un cabinet actif et vérifié pour toute fiche et toute facture (l. 21), `cabinets.md` l. 35 un cabinet actif pour toute lecture et tout geste chez le client, et la l. 22 dit le message (« au cabinet qui n'est pas actif ou pas vérifié, le refus dit son propre état ») ; la naissance, qui « relit qu'il est actif », reste refusée.
  - `cabinets.md` l. 35 n'est pas touché : il compte un cabinet résilié parmi ceux qui ne sont pas actifs, et pour un cabinet « Quitter PILIQI » remplace « Résilier » (l. 47). `tables-de-la-base-suite.md` l. 27 et `isolation-et-lectures.md` l. 51 ne changent pas pour ce défaut.
- **Test au départ (l. 64)**, à la lettre : « , et une facture du cabinet permise au dernier instant du jour d'effet et refusée au premier instant du lendemain, la tâche pas encore passée, avec le message de son propre état ».
- **Test de concurrence (l. 66)** : « départ et facture au jour d'effet, la facture émise ou refusée selon l'ordre ».
  - **Écart de la lettre : l'issue de la paire.** Chaque paire de la ligne dit ce qu'on attend quand le résultat n'est pas évident (« l'envoi accepté ou refusé selon l'ordre »). Une facture jugée au jour d'effet appelle `verrouiller_lien_actif`, qui la refuse dès que la tâche a écrit le passage « Résiliée » (T6-1), avant même que la tâche verrouille ce lien : selon qu'elle vient avant ou après ce passage, la facture est émise, datée du jour d'effet, ou refusée. Avant le passage, la facture tient le lien en partage, et la tâche, qui le verrouille en écriture pour le finir, attend qu'elle soit écrite.
  - `proposition.md` garde sa phrase, qui a maintenant sa règle, avec la même issue.

Aucune question : décision technique, sans argent ni droit d'un tiers.

## Remarques (pas des défauts, rien d'ajouté)

- **R1 · Le lot 1 bis.** `cabinets-suite.md` l. 31 dit encore « hors une commission de [prix] HT ». Le lot qui se commite le second écrit « [prix] TTC » dans cette seule mention (remarque R3 du tour 6, toujours ouverte).
- **R2 · La vérification « dans la même transaction » (T7-3).** Si l'état « Résiliée » est tenu hors de `societes`, le déclencheur ne peut le constater qu'une fois les deux lignes écrites : un déclencheur de contrainte différé à la fin de la transaction, ou un ordre fixe des deux écritures. La règle ne fixe pas le moyen ; la fiche de la table le dira.

## `proposition.md`

- Une section « Corrections du tour 7 » est ajoutée.
- « Comment lire ce document » dit 89 entrées, et que l'entrée de `isolation-cabinets.md` l. 44 est ajoutée par le tour 7, hors plan ; son point est « correction du tour 7, hors plan ».
- « Couverture » dit les 988 lignes et la ligne « correction du tour 7 ».
- La partie « Tables et base » est reprise : « Dossier au lien terminé », « Verrous du départ » et « Instants du départ d'un cabinet ».
- La partie « Tests » est reprise : « Départ et révocation du cabinet » et « Concurrence ».
- La phrase qui explique les raisons nomme « Tour 7 : … » (défauts T7-1 à T7-4).
- Les tailles et les lignes changées sont recalculées par `travail/ecrire_proposition_md.py`.
