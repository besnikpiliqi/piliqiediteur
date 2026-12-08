# `postes_reconnus`

- Partie : [6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- Niveau : Établissement
- Nom dans le code existant : `postes_reconnus`
- Migration existante : `database/migrations/2026_10_02_200007_create_postes_reconnus_table.php`
- État : existe
- Ce qui change : —

## Description

- Ancien nom : `postes_reconnus`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : PosteReconnu · BelongsToEtablissement
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `nom` | varchar(100) | non | — |  |
| `jeton_hache` | char(64) | non | — | unique |
| `reconnu_par` | bigint | non | — |  |
| `reconnu_par_nom` | varchar(255) | non | — |  |
| `retire_par` | bigint | oui | — |  |
| `retire_par_nom` | varchar(255) | oui | — |  |
| `retire_le` | timestamptz | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (jeton_hache)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, reconnu_par) → users (societe_id, id)
  - (societe_id, retire_par) → users (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun
