# `sessions`

- Partie : [17 · Tables techniques](partie-17-tables-techniques.md)
- Niveau : Technique
- Nom dans le code existant : `sessions`
- Migration existante : `database/migrations/0001_01_01_000001_create_users_table.php`
- État : existe
- Ce qui change : —

## Description

- Ancien nom : `sessions`
- Niveau : Technique · portée `TECHNIQUE`
- Modèle et scope : aucun
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | varchar(255) | non | — | clé primaire |
| `user_id` | bigint | oui | — |  |
| `ip_address` | varchar(45) | oui | — |  |
| `user_agent` | text | oui | — |  |
| `payload` | text | non | — |  |
| `last_activity` | integer | non | — |  |

- Unicités : 
  - clé primaire (id)
- Clés étrangères : aucune
- Contraintes : aucune
- Déclencheurs : aucun
