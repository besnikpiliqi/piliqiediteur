# `feuilles_travail`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M11-05 ; EF-M11-11 ; EF-M11-12 ; RG-M18-05

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : FeuilleTravail · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M11-05 ; EF-M11-11 ; EF-M11-12 ; RG-M18-05
- Rôle : Une feuille de travail de la révision.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `revision_cycle_id` | bigint | non | — |  |
| `titre` | varchar(150) | non | — |  |
| `note` | text | oui | — |  |
| `interne` | boolean | non | false | note interne, privée au cabinet (RG-M18-05) |
| `piece_dossier_id` | bigint | oui | — |  |
| `redigee_par` | bigint | non | — | compte auteur |
| `redigee_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, redigee_par) → users (societe_id, id)
  - (societe_id, revision_cycle_id) → revisions_cycle (societe_id, id)
  - (societe_id, piece_dossier_id) → pieces_dossier (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun
