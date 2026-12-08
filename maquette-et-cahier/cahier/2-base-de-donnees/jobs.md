# `jobs`

- Partie : [17 · Tables techniques](partie-17-tables-techniques.md)
- Niveau : Technique
- Nom dans le code existant : `jobs`
- Migration existante : `database/migrations/0001_01_01_000003_create_jobs_table.php`
- État : existe
- Ce qui change : —

## Description

- Ancien nom : `jobs`
- Niveau : Technique · portée `TECHNIQUE`
- Modèle et scope : aucun
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `queue` | varchar(255) | non | — |  |
| `payload` | text | non | — |  |
| `attempts` | smallint | non | — |  |
| `reserved_at` | integer | oui | — |  |
| `available_at` | integer | non | — |  |
| `created_at` | integer | non | — |  |

- Unicités : aucune autre que la clé primaire
- Clés étrangères : aucune
- Contraintes : aucune
- Déclencheurs : aucun
