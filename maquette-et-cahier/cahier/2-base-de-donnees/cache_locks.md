# `cache_locks`

- Partie : [17 · Tables techniques](partie-17-tables-techniques.md)
- Niveau : Technique
- Nom dans le code existant : `cache_locks`
- Migration existante : `database/migrations/0001_01_01_000002_create_cache_table.php`
- État : existe
- Ce qui change : —

## Description

- Ancien nom : `cache_locks`
- Niveau : Technique · portée `TECHNIQUE`
- Modèle et scope : aucun
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `key` | varchar(255) | non | — | clé primaire |
| `owner` | varchar(255) | non | — |  |
| `expiration` | bigint | non | — |  |

- Unicités : 
  - clé primaire (key)
- Clés étrangères : aucune
- Contraintes : aucune
- Déclencheurs : aucun
