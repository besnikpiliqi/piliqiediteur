# `liens_des_devis`

- Partie : [6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- Niveau : Établissement
- Nom dans le code existant : `liens_des_devis`
- Migration existante : `database/migrations/2026_10_14_100007_create_liens_des_devis_table.php`
- État : existe
- Ce qui change : —

## Description

- Ancien nom : `liens_des_devis`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : LienDuDevis · BelongsToEtablissement
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `devis_id` | bigint | non | — |  |
| `envoi_document_id` | bigint | non | — |  |
| `jeton_hache` | char(64) | non | — | unique |
| `retire_le` | timestamptz | oui | — |  |
| `retire_par` | bigint | oui | — |  |
| `retire_par_nom` | varchar(255) | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (jeton_hache)
  - (envoi_document_id)
  - (etablissement_id, id)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, retire_par) → users (societe_id, id)
  - (etablissement_id, devis_id) → devis (etablissement_id, id)
  - (etablissement_id, envoi_document_id) → envois_documents (etablissement_id, id)
- Contraintes : aucune
- Déclencheurs : aucun
