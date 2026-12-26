# W30 · lot 2 · réponses au tour 5 de la relecture

Les trois défauts de la relecture du tour 5 sont numérotés ici T5-1 à T5-3, dans l'ordre de sa liste ; ce sont V4-1 à V4-3 de `verification-tour4.md`. Tous sont non bloquants, et aucun n'est jugé faux. Chacun est corrigé par sa voie recommandée dans `proposition.json`, puis repris dans `proposition.md`. La copie d'avant est dans `avant-correction-tour5/`.

Trois points s'écartent de la lettre de la correction proposée, sans en changer le sens. Ils sont dits à leur défaut :
- T5-2 : la place de la clause des instants dans la l. 48 ;
- T5-3 : « avant que le départ prenne effet » au lieu de « avant le jour d'effet » ;
- T5-1 : une paire de concurrence de plus, celle que la relecture nomme sans la mettre dans sa correction.

## Contrôle et tailles

- `python3 -I outils/controle.py proposition.json` répond « AUCUNE ERREUR » (sortie dans `travail/sortie-controle-tour5.txt`), avant et après la nouvelle écriture de `proposition.md`.
- La proposition garde ses 87 entrées. Seules deux entrées changent, toutes deux des fichiers nouveaux, et seulement dans leur `apres` et leur `raison` : chaque « avant » est identique. `couverture-lot2.tsv` ne change donc pas.
- `questions-lot2.md` ne change pas : aucune question nouvelle (voir plus bas).
- Tailles après le lot, mesurées par `len()` :

  | Fichier | Avant le tour 5 | Après le tour 5 |
  |---|---|---|
  | `cabinets-suite.md` | 21 752 | 22 632 |
  | `tables-de-la-base-suite.md` | 15 838 | 17 197 |

  Aucun autre fichier ne change.
- **Pour refaire les corrections**, depuis la copie d'avant :
  1. `travail/corriger_tour5.py` ;
  2. `travail/corriger_textes_tour5.py`, qui récrit `travail/textes_proposition.py` et `travail/ecrire_proposition_md.py` depuis leurs copies d'avant ;
  3. `travail/ecrire_proposition_md.py travail/sortie-controle-tour5.txt`, qui lit aussi `travail/textes_tour5.py`.

  Relancer un script d'un tour précédent perdrait ces corrections.

## T5-1 · La ligne de la société du cabinet verrouillée en écriture se prend en `FOR NO KEY UPDATE` (voie recommandée)

### Ce qui est vrai dans le défaut

- Une table de niveau Cabinet porte la clé (societe_id, type_societe) → societes (id, type) (`tables-de-la-base.md` l. 39), et le journal d'audit de la société est une table de la société (`emails-audit-fichiers.md` l. 38). Une ligne écrite dans l'une d'elles vérifie sa clé en `FOR KEY SHARE` sur la ligne de la société du cabinet.
- Dans la documentation de PostgreSQL (« Explicit Locking », table « Conflicting Row-Level Locks »), `FOR KEY SHARE` n'entre en conflit qu'avec `FOR UPDATE`.
- « Verrous du départ » (l. 48) et la l. 24 de `tables-de-la-base-suite.md` disent « en écriture » sans mode, et la phrase de T4-1 ne fixe le mode que pour la société cliente.
- Pris en `FOR UPDATE`, ce verrou laisse ouvertes les courses que décrit la relecture :
  - la réactivation, ou la levée de la suspension, tient la société du cabinet puis attend chaque dossier ;
  - une transaction de la tâche du départ, ou une fin de lien décidée du côté du client, tient la société cliente, le lien et le dossier, puis écrit une ligne qui vise la société du cabinet ;
  - la tâche du départ tient la société du cabinet, puis attend les invitations et demandes ouvertes, pendant qu'un retrait d'invitation ou un refus de demande par le cabinet tient l'une d'elles, puis écrit une ligne qui vise la société du cabinet.

### Ce qui est écrit

- **`tables-de-la-base-suite.md`, « Verrous d'un dossier » (l. 18).** Après la phrase de T4-1, et avant « ; le dossier, table de niveau Cabinet », le texte recommandé : « de même, la ligne de la société du cabinet que verrouillent en écriture « Quitter PILIQI », son annulation, la tâche qui applique le départ ou la révocation, la levée de sa suspension et sa réactivation (voir `cabinets-suite.md`, « Verrous du départ ») se prend en `FOR NO KEY UPDATE`, aucun de ces gestes ne changeant son `id` ni son `type` ».
- **Ce qui reste exclu.** `FOR NO KEY UPDATE` entre en conflit avec `FOR SHARE`, `FOR NO KEY UPDATE` et `FOR UPDATE`. Ces gestes excluent donc toujours :
  - le `FOR SHARE` de la naissance d'un lien (l. 48) ;
  - celui de l'envoi, qui relit le cabinet actif sous verrou (l. 18) ;
  - le verrou partagé de la vente du propriétaire ;
  - et ils s'excluent encore entre eux.
- **`cabinets-suite.md`, concurrence (l. 66).**
  - Le test de la réactivation pendant la tâche du départ dit désormais « sans interblocage ni écart à la nuit ».
  - La paire « tâche du départ et retrait d'une invitation ou refus d'une demande par le cabinet », sans interblocage, est ajoutée.
  - **Écart de la lettre : une paire de plus.** « Levée de la suspension du cabinet et fin d'un lien décidée du côté du client », sans interblocage, est aussi ajoutée. La relecture nomme cette course dans sa description (« La même course existe entre la levée de la suspension et une fin de lien décidée par le client »), sans la mettre dans sa correction. Le protocole n° 3 veut un test de concurrence pour chaque cas, et c'est la même règle qui la ferme. Ce n'est donc pas une règle nouvelle.
- **Raison des deux entrées.** Elle dit que c'est T4-1 étendu à la société du cabinet, puis décrit les courses, le mode et ce qu'il exclut.

### L'autre voie

Elle écrirait une seule règle : « toute ligne de `societes` qu'un geste verrouille en écriture, sans changer son `id` ni son `type`, se prend en `FOR NO KEY UPDATE` ». Elle n'est pas prise :
- elle couvre aussi la transmission de la propriété (`comptes-et-equipe.md`) et une correction du SIREN qui prendrait un `FOR UPDATE` explicite, ce qui déborde le lot 2 ;
- elle est purement technique et ne touche ni à l'argent ni au droit d'un tiers.

Aucune question n'est donc posée.

## T5-2 · Deux instants durables portent le critère des liens du départ (voie recommandée)

### Ce qui est vrai dans le défaut

- Le critère du tour 4 (« liens nés avant que la société du cabinet passe « Résiliée » ») demande deux données durables : l'instant de la naissance de chaque lien et celui du passage, gardé après une réactivation. Aucune règle ne les fixait.
- Avec `now()`, l'heure du début de la transaction (documentation de PostgreSQL, « Date/Time Functions », « Current Date/Time »), les deux courses de la relecture se rejouent :
  - **La plus grave.** Une naissance qui tient déjà le verrou partagé de la société du cabinet quand la tâche commence porte un instant plus tard que le passage, et la tâche ne finit jamais ce lien. C'est contraire à K5 et à « un cabinet réactivé ne retrouve aucun lien » (l. 53).
  - **L'inverse.** Une naissance qui n'obtient ce verrou qu'après une réactivation porte un instant plus tôt que le passage, et la tâche, si elle tourne encore, finit ce lien neuf.

### Ce qui est écrit

- **`cabinets-suite.md`, « Verrous du départ » (l. 48).** Une clause est ajoutée : « l'instant de la naissance d'un lien et celui du passage « Résiliée » se prennent à l'horloge de la base (`clock_timestamp()`), chacun après le verrou de la ligne de la société du cabinet, et celui du passage reste gardé après une réactivation (voir « Tables de la base, suite », « Instants du départ d'un cabinet ») ».
  - **Écart de la lettre : la place de la clause.** La relecture la mettait juste après « aux seuls liens nés avant que la société du cabinet passe « Résiliée » ». Mise là, elle aurait précédé « , chacun dans sa propre transaction, qui verrouille la société cliente… ». Ce « chacun » se serait alors rattaché aux deux instants, et non plus aux liens, le piège évité au tour 4. Elle suit donc « un lien né après une réactivation n'est jamais touché », comme une clause à part. Le texte reste celui de la relecture, au temps près (« se prennent », « reste »).
- **`tables-de-la-base-suite.md`, « Instants du départ d'un cabinet ».** C'est la colonne que demande la relecture, déclarée avec celle de la naissance, qu'elle dit aussi manquante. La puce est ajoutée à la fin du fichier, pour que les numéros de ligne cités ailleurs (l. 18, 24, 26) ne bougent pas. Elle dit :
  - sur la ligne de la société d'un cabinet dans `societes`, l'instant de son dernier passage « Résiliée » : nul si elle n'est jamais passée « Résiliée », gardé à sa réactivation, remplacé par un passage suivant ;
  - sur `liens_cabinet`, l'instant où le lien est né, celui de son rattachement quand il vient d'une déclaration : nul tant que la ligne n'est qu'une déclaration, écrit une seule fois, et distinct de `created_at` ;
  - chacun est en `timestamptz` à la microseconde, écrit par le geste lui-même, sans heure par défaut en base, à l'horloge de la base (`clock_timestamp()`) ;
  - chacun est pris après le verrou de la ligne de la société du cabinet, en partage pour la naissance et en écriture pour le passage ;
  - la tâche du départ ne finit que les liens actifs dont l'instant de naissance précède celui du passage.
- **Pourquoi ces précisions.**
  - **`clock_timestamp()`.** Elle rend l'heure réelle au moment de l'appel, et non celle du début de la transaction (documentation de PostgreSQL, même section). Pris après le verrou, l'instant de la naissance précède la validation de la naissance, et celui du passage la suit, puisque les deux verrous s'excluent. Une seule horloge, celle de la base, sert aux deux instants : aucun écart entre serveurs de l'application ne peut les inverser.
  - **La microseconde.** `tables-de-la-base.md` l. 78 veut que la fiche de chaque table dise la précision de ses instants. À la seconde, une naissance et un passage de la même seconde seraient égaux, et le lien né juste avant le passage ne serait pas fini : c'est la course grave qui reviendrait.
  - **Distinct de `created_at`.** L'application remplit `created_at` à son heure, et non à celle de la base.
  - **Le rattachement d'une déclaration.** Une déclaration en cours partage la table des liens : `cabinets.md` dit « au plus un lien actif ou une déclaration en cours, ce que garantit un index unique partiel sur la table des liens », et « la déclaration devient d'elle-même son lien ». L'instant est donc celui du rattachement, écrit une seule fois, et la ligne d'une simple déclaration n'en porte aucun. Daté de la déclaration, un lien rattaché après une réactivation paraîtrait né avant le passage, et la tâche le finirait : c'est la course inverse.
  - **La société d'un cabinet seulement.** Seul le départ d'un cabinet lit l'instant du passage, et il se prend après le verrou de la ligne de la société du cabinet ; la règle ne vise donc pas la société cliente.
  - **Sans heure par défaut en base.** `outillage.md` l. 42 le veut : le geste écrit lui-même la valeur.
  - **Les tests.** `outillage.md` l. 66 interdit qu'un test dépende de l'heure réelle. Ces tests ne comparent que l'ordre de deux instants de la base, que fixe l'ordre des verrous, et non leur valeur.
  - **Un second départ.** Un passage suivant remplace l'instant. Un second départ, après une réactivation, finit donc tous les liens nés avant lui.
- **Tests.**
  - En concurrence (l. 66) : la tâche du départ et une naissance de lien qui tient déjà le verrou partagé de la société du cabinet, ce lien fini par la tâche.
  - Au départ (l. 64), ce n'est pas un cas de concurrence : la tâche arrêtée puis reprise après une réactivation, qui ne finit que les liens nés avant le passage « Résiliée ».

### L'autre voie

La transaction du passage noterait elle-même les liens du départ, et cette note resterait après une réactivation. Elle n'est pas prise :
- elle ajoute, dans cette transaction, une écriture sur chaque lien, prise à rebours de l'ordre de « Verrous d'un dossier » (société cliente, société du cabinet, lien) ;
- elle est purement technique et ne touche ni à l'argent ni au droit d'un tiers.

Aucune question n'est donc posée.

## T5-3 · L'avis à la naissance d'un lien, borné au départ qui n'a pas encore pris effet

### Ce qui est vrai dans le défaut

- `reponses-tour4.md` disait que la l. 52 « suit la l. 48 » pour l'avis du départ. C'était faux pour l'avis à la naissance : le renvoi de la l. 52 à « Verrous du départ » ne vaut que pour l'avis du jour d'effet.
- À la lettre, un client lié après la réactivation d'un cabinet parti était « lié après la confirmation » et lisait l'avis d'un départ passé, contre le test de la l. 66.
- La raison de l'entrée du tour 4 le disait aussi. Elle est corrigée sur place (« l. 48 et 52 : voir Tour 5, T5-3 »), et la raison du tour 5 dit l'erreur.

### Ce qui est écrit

- **L. 48.** « la date de son départ s'il est confirmé et n'a pas encore pris effet », comme le demande la relecture.
- **L. 52.** « le propriétaire de tout client lié après la confirmation et avant que le départ prenne effet lit le premier de ces avis à la naissance du lien ».
  - **Écart de la lettre.** La relecture proposait « et avant le jour d'effet ». Ce texte serait faux d'un jour, et il contredirait la l. 48 :
    - le départ prend effet « à la fin du jour choisi, aujourd'hui ou plus tard » (l. 47) ;
    - un client lié pendant ce jour-là verrait son lien finir le soir même, sans aucun avis à la naissance ;
    - les pages qui disent la date le font « jusqu'au jour d'effet », ce jour compris ;
    - la l. 48 borne la relecture de la date à un départ qui « n'a pas encore pris effet ».
  - « Avant que le départ prenne effet » reprend la borne de la l. 48. Le sens que veut la relecture, aucun avis pour un départ passé, est gardé.
- **Test au départ (l. 64).** « un client lié après la confirmation et avant que le départ prenne effet, le jour d'effet compris, par chaque chemin, prévenu à la naissance du lien ». C'est la limite de part et d'autre que veut le protocole n° 3. L'autre côté, le client d'un lien né après une réactivation sans aucun avis du départ, est déjà à la l. 66.
- **Raison.** T4-2 et l'accord avec le test de la l. 66, comme le dit la relecture.

## `proposition.md`

- Une section « Corrections du tour 5 » est ajoutée.
- La partie « Tables et base » est reprise :
  - « Verrous du départ » : la date relue si le départ n'a pas encore pris effet, `FOR NO KEY UPDATE`, les deux instants ;
  - « Verrous d'un dossier » : la phrase de T5-1 ;
  - une puce « Instants du départ d'un cabinet » est ajoutée.
- La partie « Tests » est reprise : départ et révocation du cabinet, concurrence.
- La phrase qui explique les raisons nomme « Tour 5 : … » (défauts T5-1 à T5-3).
- Les tailles et les lignes changées sont recalculées par `travail/ecrire_proposition_md.py`.
