# jobs

- Niveau : Technique
- Partie : commun/outillage
- Reprend : `database/migrations/0001_01_01_000003_create_jobs_table.php`
- Rôle : les tâches de fond en attente ou en cours.
- Règles : tables-de-la-base.md:32,44,134, developpement.md:43
- Droits : ajouter, modifier, supprimer
- Formulaire : aucune
- Conservation : jusqu'à la fin de la tâche ; en échec, elle passe dans `failed_jobs`

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| queue | texte(1,255) | non | — | file de la tâche |
| payload | texte(1,10000000) | non | — | charge de la tâche : sa classe, ses données et le contexte où elle écrit (société, établissement et compte), par des `id` et des uuid seulement, sans aucune donnée d'une personne |
| attempts | petit(0,32767) | non | — | nombre d'essais déjà faits |
| reserved_at | grand(0,9223372036854775807) | oui | — | prise par un travailleur, en secondes depuis 1970, UTC ; vide en attente |
| available_at | grand(0,9223372036854775807) | non | — | instant à partir duquel elle part, écrit de même |
| created_at | grand(0,9223372036854775807) | non | — | mise en file, écrite de même |

- Index : (queue, id) — travailleur qui prend la plus ancienne tâche de sa file, et nombre des tâches en attente
