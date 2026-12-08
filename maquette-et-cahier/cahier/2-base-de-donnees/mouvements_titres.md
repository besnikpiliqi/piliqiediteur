# `mouvements_titres`

- Partie : [15 · Autres missions du cabinet (M19 à M25)](partie-15-autres-missions-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M20-04 ; EF-M20-08

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : MouvementTitres · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M20-04 ; EF-M20-08
- Rôle : Un mouvement de titres.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `operation_id` | bigint | oui | — |  |
| `cedant_id` | bigint | oui | — |  |
| `cessionnaire_id` | bigint | oui | — |  |
| `nombre_titres` | integer | non | — |  |
| `prix` | bigint | oui | — | centimes |
| `date_mouvement` | date | non | — |  |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, operation_id) → operations_juridiques (societe_id, id)
  - (societe_id, cedant_id) → associes (societe_id, id)
  - (societe_id, cessionnaire_id) → associes (societe_id, id)
- Contraintes : 
  - `mouvements_titres_nombre` : `nombre_titres > 0`
- Déclencheurs : 
  - `mouvements_titres_ajout_seul_delete`
  - `mouvements_titres_ajout_seul_truncate`
  - `mouvements_titres_ajout_seul_update`
