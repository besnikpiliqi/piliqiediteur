# `recus_paiement`

- Partie : [6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- Niveau : Établissement
- Nom dans le code existant : `recus_paiement`
- Migration existante : `database/migrations/2026_10_04_100000_create_recus_paiement_table.php`
- État : existe
- Ce qui change : —

## Description

- Ancien nom : `recus_paiement`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : RecuPaiement · BelongsToEtablissement
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `client_id` | bigint | non | — |  |
| `numero` | varchar(40) | non | — |  |
| `nature` | varchar(20) | non | — |  |
| `recu_le` | date | non | — |  |
| `emetteur` | json | non | — |  |
| `cree_par` | bigint | oui | — |  |
| `cree_par_nom` | varchar(255) | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (etablissement_id, numero)
  - (etablissement_id, id)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, cree_par) → users (societe_id, id)
  - (etablissement_id, client_id) → clients (etablissement_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `recus_paiement_ajout_seul_delete`
  - `recus_paiement_ajout_seul_truncate`
  - `recus_paiement_ajout_seul_update`
