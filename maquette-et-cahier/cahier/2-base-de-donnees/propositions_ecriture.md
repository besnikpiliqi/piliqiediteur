# `propositions_ecriture`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M03-04 ; EF-M03-06 ; EF-M03-08

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : PropositionEcriture · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M03-04 ; EF-M03-06 ; EF-M03-08
- Rôle : L'écriture proposée pour une pièce.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `piece_dossier_id` | bigint | non | — |  |
| `journal_id` | bigint | non | — |  |
| `tiers_id` | bigint | oui | — |  |
| `lignes` | jsonb | non | — | écriture proposée |
| `confiance` | smallint | non | — | centièmes de point |
| `raison` | varchar(255) | non | — | pourquoi cette proposition |
| `statut` | varchar(20) | non | proposee | proposee, validee, rejetee |
| `ecriture_id` | bigint | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, piece_dossier_id) → pieces_dossier (societe_id, id)
  - (societe_id, journal_id) → journaux_dossier (societe_id, id)
  - (societe_id, tiers_id) → tiers_dossier (societe_id, id)
  - (societe_id, ecriture_id) → ecritures (societe_id, id)
- Contraintes : 
  - `propositions_ecriture_confiance` : `confiance BETWEEN 0 AND 10000`
- Déclencheurs : aucun
