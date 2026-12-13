# `cache`

- Partie : [17 · Tables techniques](partie-17-tables-techniques.md)
- Niveau : Technique
- Nom dans le code existant : `cache`
- Migration existante : `database/migrations/0001_01_01_000002_create_cache_table.php`
- État : existe
- Ce qui change : —

## Description

- Ancien nom : `cache`
- Niveau : Technique · portée `TECHNIQUE`
- Modèle et scope : aucun
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `key` | varchar(255) | non | — | clé primaire |
| `value` | text | non | — |  |
| `expiration` | bigint | non | — |  |

- Unicités : 
  - clé primaire (key)
- Clés étrangères : aucune
- Contraintes : aucune
- Déclencheurs : aucun
- Étude de la partie 22, si l'API est acceptée (Q22.1, ouverte) : les compteurs des limites de l'API (par jeton, par établissement, par société) et ceux du plafond contre les abus (par adresse IP) y vivent, chaque clé préfixée par sa portée (`api:jeton:<uuid>`, `api:etablissement:<uuid>`, `api:societe:<uuid>`, `api:ip:<adresse>`), jamais une table de la base ; aucun compteur ne se lit depuis une autre portée, et aucun en-tête ne montre à un jeton d'un établissement un compte de toute la société (C22.7).
