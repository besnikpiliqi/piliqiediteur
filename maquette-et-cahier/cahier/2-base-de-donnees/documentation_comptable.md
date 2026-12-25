# documentation_comptable

- Niveau : Société
- Partie : societe/tenue-de-l-exercice
- Reprend : nouvelle
- Rôle : la description de la comptabilité tenue par PILIQI, dans chaque version qui vaut pour un exercice de la société.
- Règles : comptabilite.md:77, conservation-et-effacements.md:18, tables-de-la-base-suite.md:27
- Droits : ajout seul
- Formulaire : aucune
- Conservation : dix ans depuis la clôture de l'exercice, comme les documents qu'elle décrit
- Lecture : comptable

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| exercice_id | → exercices | non | — | exercice |
| version | entier(1,99999) | non | — | version de PILIQI, une par changement de ses règles de génération |
| effet_le | jour | non | — | premier jour où cette version vaut dans l'exercice |
| chemin | texte(1,255) | non | — | PDF « Comptabilité tenue par PILIQI · description », gardé dans le stockage objet |
| empreinte | texte(64,64) | non | — | empreinte SHA-256 du PDF |

- Unique : (societe_id, exercice_id, version)
- Contrôle : `documentation_comptable_empreinte_lisible` : `empreinte ~ '^[0-9a-f]{64}$'`
- Déclencheur : `documentation_comptable_20_exercice_ouvert` : refuse un exercice clos, une date hors de l'exercice et une version d'avant la dernière de l'exercice
