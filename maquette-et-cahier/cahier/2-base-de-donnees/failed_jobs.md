# failed_jobs

- Niveau : Technique
- Partie : commun/outillage
- Reprend : `database/migrations/0001_01_01_000003_create_jobs_table.php`
- Rôle : les tâches de fond en échec, à relancer ou à comprendre.
- Règles : tables-de-la-base.md:32,44,134, conservation-et-effacements.md:51
- Droits : ajouter, modifier, supprimer
- Formulaire : aucune
- Conservation : trente jours après l'échec, puis supprimée par une tâche planifiée

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| uuid | uuid | non | — | uuid que Laravel a donné à la tâche, et qui la désigne pour la relancer |
| connection | texte(1,255) | non | — | connexion de la file |
| queue | texte(1,255) | non | — | file de la tâche |
| payload | texte(1,10000000) | non | — | charge de la tâche, contexte compris : des `id` et des uuid seulement |
| exception | texte(1,10000000) | non | — | classe de l'exception et sa trace, sans son message, qui peut citer des valeurs |
| failed_at | instant | non | now() | instant de l'échec |

- Unique : (uuid)
- Index : (connection, queue, failed_at) — tâches en échec d'une file, commandes de Laravel
- Index : (failed_at) — tâche planifiée qui supprime les échecs de plus de trente jours
