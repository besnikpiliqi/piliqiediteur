# `job_batches`

- Partie : [17 · Tables techniques](partie-17-tables-techniques.md)
- Niveau : Technique
- Nom dans le code existant : `job_batches`
- Migration existante : `database/migrations/0001_01_01_000003_create_jobs_table.php`
- État : existe
- Ce qui change : —

## Description

- Ancien nom : `job_batches`
- Niveau : Technique · portée `TECHNIQUE`
- Modèle et scope : aucun
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | varchar(255) | non | — | clé primaire |
| `name` | varchar(255) | non | — |  |
| `total_jobs` | integer | non | — |  |
| `pending_jobs` | integer | non | — |  |
| `failed_jobs` | integer | non | — |  |
| `failed_job_ids` | text | non | — |  |
| `options` | text | oui | — |  |
| `cancelled_at` | integer | oui | — |  |
| `created_at` | integer | non | — |  |
| `finished_at` | integer | oui | — |  |

- Unicités : 
  - clé primaire (id)
- Clés étrangères : aucune
- Contraintes : aucune
- Déclencheurs : aucun
