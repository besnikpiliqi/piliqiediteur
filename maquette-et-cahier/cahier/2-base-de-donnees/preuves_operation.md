# `preuves_operation`

- Partie : [6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- Niveau : Établissement
- Nom dans le code existant : `preuves_operation`
- Migration existante : `database/migrations/2026_10_03_100007_create_preuves_operation_table.php`
- État : existe
- Ce qui change : —

## Description

- Ancien nom : `preuves_operation`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : PreuveOperation · BelongsToEtablissement
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `facture_id` | bigint | non | — |  |
| `type` | varchar(30) | non | — |  |
| `reference` | varchar(100) | non | — |  |
| `date_document` | date | oui | — |  |
| `emetteur` | varchar(150) | oui | — |  |
| `note_par` | bigint | oui | — |  |
| `note_par_nom` | varchar(255) | oui | — |  |
| `created_at` | timestamptz | non | — |  |

- Unicités : aucune autre que la clé primaire
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, note_par) → users (societe_id, id)
  - (etablissement_id, facture_id) → factures (etablissement_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `preuves_operation_ajout_seul_delete`
  - `preuves_operation_ajout_seul_truncate`
  - `preuves_operation_ajout_seul_update`
