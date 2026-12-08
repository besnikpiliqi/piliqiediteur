# `membres_foyer`

- Partie : [15 · Autres missions du cabinet (M19 à M25)](partie-15-autres-missions-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M22-01

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : MembreFoyer · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M22-01
- Rôle : Un membre du foyer fiscal.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `foyer_id` | bigint | non | — |  |
| `nom` | varchar(150) | non | — |  |
| `prenoms` | varchar(150) | non | — |  |
| `lien_parente` | varchar(20) | non | — |  |
| `date_naissance` | date | non | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, foyer_id) → foyers_fiscaux (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun
