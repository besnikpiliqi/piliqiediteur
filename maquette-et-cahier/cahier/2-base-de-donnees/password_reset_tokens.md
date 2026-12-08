# `password_reset_tokens`

- Partie : [17 · Tables techniques](partie-17-tables-techniques.md)
- Niveau : Technique
- Nom dans le code existant : `password_reset_tokens`
- Migration existante : `database/migrations/0001_01_01_000001_create_users_table.php`
- État : existe
- Ce qui change : —

## Description

- Ancien nom : `password_reset_tokens`
- Niveau : Technique · portée `TECHNIQUE`
- Modèle et scope : aucun
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `email` | varchar(255) | non | — | clé primaire |
| `token` | varchar(255) | non | — |  |
| `created_at` | timestamptz | oui | — |  |

- Unicités : 
  - clé primaire (email)
- Clés étrangères : aucune
- Contraintes : aucune
- Déclencheurs : aucun
