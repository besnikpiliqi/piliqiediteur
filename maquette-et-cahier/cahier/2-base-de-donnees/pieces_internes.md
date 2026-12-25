# pieces_internes

- Niveau : Société
- Partie : societe/ecritures
- Reprend : nouvelle
- Rôle : la pièce interne qui justifie une écriture saisie, avec son libellé et son calcul.
- Règles : comptabilite.md:30, comptabilite-cloture-banque-et-tresorerie.md:32, demandes-repetees.md:20, tables-de-la-base-suite.md:27
- Droits : ajout seul
- Formulaire : date_piece, libelle, calcul
- Conservation : dix ans depuis la clôture de l'exercice, sans effacement
- Lecture : comptable
- Auteurs : ecrite_par

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| exercice_id | → exercices | non | — | exercice de l'écriture qu'elle justifie |
| rang | entier(1,999999) | non | — | rang dans l'exercice, sans trou |
| numero | texte(12,14) | non | — | « PI-2027-0001 » : année du dernier jour de l'exercice, puis rang ; il devient `PieceRef` |
| date_piece | jour | non | — | date de la pièce ; elle devient `PieceDate` |
| libelle | texte(1,255) | non | — | libellé |
| calcul | texte(1,5000) | non | — | calcul ou explication qui justifie l'écriture |
| ecrite_par_nom | texte(1,500) | non | — | nom de qui l'écrit, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société » |

- Unique : (societe_id, exercice_id, rang)
- Contrôle : `pieces_internes_numero_lisible` : `numero ~ '^PI-[0-9]{4}-[0-9]{4,6}$'`
- Déclencheur : `pieces_internes_20_rang_suivant` : sous le verrou de l'exercice, refuse un rang qui ne suit pas le dernier de l'exercice, un numéro qui n'est pas celui de ce rang, et un exercice clos
