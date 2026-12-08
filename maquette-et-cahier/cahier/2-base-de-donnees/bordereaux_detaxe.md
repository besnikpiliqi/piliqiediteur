# `bordereaux_detaxe`

- Partie : [6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- Niveau : Établissement
- Nom dans le code existant : `bordereaux_detaxe`
- Migration existante : `database/migrations/2026_10_03_100008_create_bordereaux_detaxe_table.php`
- État : existe
- Ce qui change : —

## Description

- Ancien nom : `bordereaux_detaxe`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : BordereauDetaxe · BelongsToEtablissement
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `facture_id` | bigint | non | — |  |
| `numero` | varchar(30) | non | — |  |
| `note_par` | bigint | oui | — |  |
| `note_par_nom` | varchar(255) | oui | — |  |
| `created_at` | timestamptz | non | — |  |

- Unicités : 
  - (etablissement_id, id)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, note_par) → users (societe_id, id)
  - (etablissement_id, facture_id) → factures (etablissement_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `bordereaux_detaxe_ajout_seul_delete`
  - `bordereaux_detaxe_ajout_seul_truncate`
  - `bordereaux_detaxe_ajout_seul_update`
