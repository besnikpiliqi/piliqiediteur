# `paniers_caisse`

- Partie : [6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- Niveau : Établissement
- Nom dans le code existant : `paniers_caisse`
- Migration existante : `database/migrations/2026_10_14_100003_create_paniers_caisse_table.php`
- État : existe
- Ce qui change : —

## Description

- Ancien nom : `paniers_caisse`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : PanierCaisse · BelongsToEtablissement
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `user_id` | bigint | non | — |  |
| `client_id` | bigint | oui | — |  |
| `jeton` | uuid | non | — |  |
| `lignes` | json | non | — |  |
| `prix_arretes` | json | non | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (etablissement_id, user_id)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, user_id) → users (societe_id, id)
  - (etablissement_id, client_id) → clients (etablissement_id, id)
- Contraintes : aucune
- Déclencheurs : aucun
