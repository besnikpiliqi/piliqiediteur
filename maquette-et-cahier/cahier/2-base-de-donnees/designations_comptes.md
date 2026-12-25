# designations_comptes

- Niveau : Société
- Partie : societe/tenue-de-l-exercice
- Reprend : nouvelle
- Rôle : le compte que prennent, à partir d'une date, les écritures générées d'un compte de PILIQI.
- Règles : comptabilite-cloture-banque-et-tresorerie.md:58-59,61, tables-de-la-base-suite.md:27
- Droits : ajout seul
- Formulaire : compte_id, effet_le
- Conservation : dix ans, sans effacement
- Lecture : comptable
- Auteurs : designe_par

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| numero | texte(1,12) | non | — | numéro du compte de PILIQI |
| compte_id | → comptes | non | — | subdivision désignée, ou de nouveau le compte de PILIQI lui-même |
| effet_le | jour | non | — | premier jour des écritures qui le prennent, jamais avant le jour de l'ajout |
| designe_par_nom | texte(1,500) | non | — | nom de qui la désigne, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société » |

- Contrôle : `designations_comptes_numero_en_chiffres` : `numero ~ '^[0-9]{1,12}$'`
- Index : (societe_id, numero, id DESC) — compte d'une écriture générée : la dernière désignation ajoutée dont la date la précède ou l'égale ; page « Plan de comptes »
- Déclencheur : `designations_comptes_20_permise` : refuse une date d'avant le jour de l'ajout au calendrier du siège, un numéro hors de la liste de PILIQI en vigueur, un compte archivé, et un compte qui n'est ni ce compte de PILIQI ni une de ses subdivisions
