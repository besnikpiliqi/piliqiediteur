# `biens_immobiliers`

- Partie : [15 · Autres missions du cabinet (M19 à M25)](partie-15-autres-missions-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M24-03 ; EF-M22-04 ; EF-M22-05

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : BienImmobilier · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M24-03 ; EF-M22-04 ; EF-M22-05
- Rôle : Un bien suivi par immeuble.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `nature` | varchar(10) | non | — | sci, lmnp, foncier |
| `adresse` | varchar(255) | non | — |  |
| `acquis_le` | date | oui | — |  |
| `valeur` | bigint | oui | — | centimes |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun
