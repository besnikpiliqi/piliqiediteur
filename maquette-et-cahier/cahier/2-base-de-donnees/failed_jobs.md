# `failed_jobs`

- Partie : [17 · Tables techniques](partie-17-tables-techniques.md)
- Niveau : Technique
- Nom dans le code existant : `failed_jobs`
- Migration existante : `database/migrations/0001_01_01_000003_create_jobs_table.php`
- État : existe
- Ce qui change : —

## Description

- Ancien nom : `failed_jobs`
- Niveau : Technique · portée `TECHNIQUE`
- Modèle et scope : aucun
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | varchar(255) | non | — | unique |
| `connection` | varchar(255) | non | — |  |
| `queue` | varchar(255) | non | — |  |
| `payload` | text | non | — |  |
| `exception` | text | non | — |  |
| `failed_at` | timestamptz | non | — |  |

- Unicités : 
  - (uuid)
- Clés étrangères : aucune
- Contraintes : aucune
- Déclencheurs : aucun
