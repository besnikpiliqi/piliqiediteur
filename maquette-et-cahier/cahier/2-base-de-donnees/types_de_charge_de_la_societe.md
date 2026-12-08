# `types_de_charge_de_la_societe`

- Partie : [10 · Charges et TVA](partie-10-charges-et-tva.md)
- Niveau : Société
- Nom dans le code existant : `types_de_charge_de_la_societe`
- Migration existante : `database/migrations/2026_10_15_100001_create_types_de_charge_de_la_societe_table.php`
- État : existe
- Ce qui change : —

## Description

- Ancien nom : `types_de_charge_de_la_societe`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : TypeDeChargeDeLaSociete · BelongsToSociete
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique |
| `societe_id` | bigint | non | — |  |
| `nom` | varchar(80) | non | — |  |
| `nom_cle` | varchar(80) | non | — |  |
| `nature` | varchar(20) | non | — |  |
| `archive_le` | timestamptz | oui | — |  |
| `cree_par` | bigint | non | — |  |
| `cree_par_nom` | varchar(255) | non | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (uuid)
  - (societe_id, id)
  - (societe_id, nom_cle)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, cree_par) → users (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun
- Les types de charge restent à la société : le comptable ne les gère pas (S154).
