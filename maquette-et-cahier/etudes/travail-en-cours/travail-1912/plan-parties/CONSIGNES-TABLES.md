# Fiches des tables : consignes

La base de PILIQI est faite de fiches courtes, une par table : `plan-parties/tables/<table>.md`. Le programme `outils/tables_sql.py` les lit, les contrôle et fabrique toute la base en SQL, essayée sur PostgreSQL 18 en trois secondes. La liste fermée des 295 tables est `donnees/tables-canon.tsv` : aucune table ne s'ajoute, ne se retire ni ne change de nom.

## Ce que fait un agent

Il reçoit un groupe de tables. Chaque fiche est un brouillon tiré du cahier (`Reprend : …`) ou vide (`nouvelle`). Il la rend juste et finie :

1. Il lit les lignes de règles citées par la fiche, `/home/user/piliqiediteur/.claude/rules/tables-de-la-base.md` (lignes 1 à 112), la partie de « Vitesse et tables de totaux » qui parle de ses écrans, et rien d'inutile. La règle prime sur le brouillon.
2. Il applique la ligne « À faire » (une table réunie apporte ici ses colonnes utiles), corrige les colonnes, puis enlève les lignes « À faire », « Index à écrire » et « Note ».
3. Il garde simple : chaque colonne sert à une règle ou à un écran ; ni colonne calculable de deux façons, ni donnée recopiée sans règle qui la fige, ni colonne « pour plus tard ».
4. Il lance `TABLES_OUT=/dev/shm/tables-<groupe> python3 -I outils/tables_sql.py --essai <groupe>` jusqu'à zéro défaut et zéro erreur de création sur ses tables. Les erreurs des tables des autres groupes ne le regardent pas. L'essai du programme suffit : il n'écrit aucun essai à part.

Il n'écrit que ses fiches. Il commence par `python3 -I outils/tables_demandes.py <groupe>`, qui donne ce que les autres groupes demandent à ses tables : il l'ajoute quand une règle le veut. Ce qui manque dans une table d'un autre groupe (une colonne, une unicité) s'écrit dans `tables-demandes/<groupe>.tsv` : table, colonne ou clé, pourquoi. Un point qu'aucune règle ne tranche : il prend le plus simple qui protège les données et l'écrit dans `tables-demandes/<groupe>.questions.md`, une ligne par point.

Une fiche dit ce qui est, jamais ce qui a changé, ce qui a été enlevé, ni qui l'a demandé. Elle ne cite que des règles (`fichier.md:ligne`), jamais une étude, le cahier, une question ni un numéro d'écran. En français.

## Forme d'une fiche

```
### factures_exemple

- Niveau : Établissement
- Partie : etablissement/factures
- Reprend : `database/migrations/…php` | nouvelle
- Rôle : une phrase.
- Règles : DOC16, PAI30
- Droits : ajouter, modifier (statut, paye_le), supprimer
- Formulaire : client_id, notes
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| client_id | → clients | oui | — | client ; vide pour une vente au comptoir |
| statut | liste(brouillon, emise, payee) | non | brouillon | état |
| numero | texte(1,40) | oui | — | numéro, donné à l'émission |
| total_ttc | centimes(0,99999999999) | non | — | total TTC |

- Unique : (etablissement_id, numero) où `numero IS NOT NULL`
- Clé : (etablissement_id, a_id, b_id) → autre_table (etablissement_id, a_id, id)
- Contrôle : `factures_exemple_emise_complete` : `(statut = 'brouillon') = (numero IS NULL)` — une facture émise a son numéro
- Index : (etablissement_id, statut, created_at DESC, id DESC) — liste des factures, filtre « Statut »
- Index : (etablissement_id, created_at) où `statut = 'brouillon'` — compteur des brouillons
- Figé : quand `statut <> 'brouillon'` : numero, client_id, total_ttc — une facture émise ne change plus
- Sans chevauchement : (etablissement_id, nature) de du à au où `retire_le IS NULL` — un seul tarif par jour
- Déclencheur : `factures_exemple_20_client_actif` : ce qu'il refuse, en une phrase
```

- Niveau, Partie : ceux de `tables-canon.tsv`, sans les changer. « Société et établissement » s'écrit pour une table dont `etablissement_id` peut être vide.
- **Jamais écrites** (le programme les met) : `id`, `uuid`, `societe_id`, `etablissement_id`, `type_societe`, `created_at`, `updated_at` ; `lien_id` d'une table du niveau Lien ; les unicités, clés et index de portée ; l'index de chaque clé étrangère ; les politiques, droits et déclencheurs communs.
- Types : `texte(n)`, `texte(min,max)`, `liste(a, b)`, `centimes(min,max)`, `taux(min,max)` (centièmes de point), `entier(min,max)`, `petit(min,max)`, `grand`, `instant`, `jour`, `heure`, `booléen`, `uuid`, `json`, `octets`, `→ table`, `liste de texte` ; `clé(colonne)` : colonne de recherche sans casse ni accents ; `compacte(colonne)` : lettres et chiffres seuls ; `calculé type : \`expression\``, le type étant `texte`, `jour`, `instant`, `booléen`, `centimes`, `entier`, `petit` ou `grand`. Pas de `texte` sans longueur ; pas de `décimal`.
- `→ table` fait seul la clé composée de sa portée. Une ligne « Clé » ne s'écrit que pour une clé de trois colonnes ou une clé hors de cette forme.
- Défaut : `—`, un nombre, `true`, `false`, ou le mot de la liste.
- Droits : `ajouter`, `modifier (colonnes)`, `supprimer` ; `ajout seul` (ni modification ni suppression) ; `lecture seule` (écrite par une migration seulement). Une table du site qu'une commande de l'éditeur remplit est en `ajout seul`. `modifier` sans parenthèses ouvre toutes les colonnes ; nommer les colonnes dès qu'une ligne est en partie figée.
- `- Lecture : comptable` : table de la société que le cabinet lié lit aussi par son lien (comptabilité, déclarations, échéances). Une table du niveau « Lien » est fermée au panneau d'un établissement, hors `questions_pieces` et `pieces_deposees` de cet établissement. `- Lecture : liens précédents` : table du niveau « Lien » dont le comptable actif lit toutes les lignes de la société, celles de ses prédécesseurs comprises. `- Lecture : liens terminés` : la même, que le cabinet relit aussi après la fin de son lien, pour les seules lignes de ce lien (« liens terminés où `condition` » pour une partie d'entre elles). `- Lecture : hors établissement` : table de la société qui ne se lit ni ne s'écrit jamais depuis le panneau d'un établissement. Au niveau « Société et établissement », la société où écrire et les établissements lisibles suffisent pour écrire : le comptable y note la paie d'un établissement sans qu'aucune table de cet établissement lui soit ouverte. `- Lecture : hors société` : table du site lue et écrite seulement quand aucune société n'est active (inscription).
- `- Lecture : société où …` (« société où `condition` ») : table de la société, aux niveaux « Société » et « Société et établissement », tenue par l'espace de l'éditeur, dont une ligne reste cachée à la société. Comme « hors établissement », elle ne se lit ni ne s'écrit depuis le panneau d'un établissement ; en plus, la société n'y lit que les lignes de la condition, un opérateur dans le contexte de cette société les lisant toutes. Une tâche sans opérateur ne voit pas une ligne cachée : elle passe par la fonction de son geste.
- `- Auteurs : valide_par` : met les colonnes `valide_par_id` et `valide_par_cabinet_id` (avec `lien_id` et `cabinet_id`) d'un geste que fait la société ou son cabinet ; `- Auteurs : valide_par facultatif` si le geste peut manquer. Un geste que seule la société fait : une colonne `valide_par_id | → users`.
- `- Sans uuid` : table qu'aucun écran, geste ni fichier ne désigne ligne par ligne (table de totaux, table de liaison).
- `- Clé primaire : a, b` : seulement si `id` ne convient pas.
- Unique : `où \`condition\`` pour une unicité partielle ; `nuls égaux` si deux vides se valent.
- Index : `trigrammes` après la parenthèse pour une recherche « contient ». Chaque index dit après « — » l'écran, le compteur ou la tâche qui le lit. Aucun index sans lecture.
- Figé : `quand \`condition\` : colonnes`, `toujours : colonnes`, ou `quand \`condition\` : toute la ligne`.
- « Figé quand » refuse aussi la suppression de la ligne ; « Figé toujours » ne refuse que le changement des colonnes nommées. `supprimer` ne s'écrit donc que si une règle le veut.
- Sans chevauchement : deux lignes de mêmes colonnes ne couvrent jamais le même jour (deux `jour`, bornes comprises) ou le même instant (deux `instant`, fin exclue). Une borne vide vaut « sans fin ».
- Déclencheur : seulement pour ce qu'une contrainte, une clé, « Sans chevauchement » ou « Figé » ne peut pas garder. Le programme en tient la liste ; il s'écrit et s'essaie avec le lot. Son nom commence par `<table>_20_`.
- Un nom de contrainte ou de déclencheur tient en 63 octets.
