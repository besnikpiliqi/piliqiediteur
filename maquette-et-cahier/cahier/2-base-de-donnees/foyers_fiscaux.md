# `foyers_fiscaux`

- Partie : [15 · Autres missions du cabinet (M19 à M25)](partie-15-autres-missions-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M22-01 ; S84 ; RG-DR-09

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : FoyerFiscal · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M22-01 ; S84 ; RG-DR-09
- Rôle : Le foyer fiscal d'un dirigeant, dossier à part de la société.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `client_societe_id` | bigint | oui | — | pont vers la société du dirigeant |
| `lien_id` | bigint | oui | — |  |
| `dirigeant_id` | bigint | oui | — | compte du dirigeant, seul à le voir côté société |
| `situation` | varchar(30) | non | — |  |
| `parts` | integer | non | — | centièmes de part |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (dossier_id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (client_societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (societe_id, lien_id) → liens_cabinet (cabinet_id, id)
  - (client_societe_id, dirigeant_id) → users (societe_id, id)
- Contraintes : 
  - `foyers_fiscaux_pont_entier` : `dirigeant_id IS NULL OR (client_societe_id IS NOT NULL AND lien_id IS NOT NULL)`
- Déclencheurs : 
  - `foyers_fiscaux_d_un_dossier_foyer`
