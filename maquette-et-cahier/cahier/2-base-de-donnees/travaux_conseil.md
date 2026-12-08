# `travaux_conseil`

- Partie : [15 · Autres missions du cabinet (M19 à M25)](partie-15-autres-missions-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M21-01 à EF-M21-10 ; EF-M15-09

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : TravailConseil · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M21-01 à EF-M21-10 ; EF-M15-09
- Rôle : Un travail de conseil, publié dans l'espace société.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `nature` | varchar(30) | non | — | previsionnel, budget, simulation_statut, simulation_remuneration, indicateurs, financement, evaluation, transmission, prevention, rapport |
| `titre` | varchar(150) | non | — |  |
| `horizon_mois` | smallint | oui | — |  |
| `donnees` | jsonb | non | — | hypothèses et résultats, montants en centimes |
| `statut` | varchar(15) | non | brouillon | brouillon, publie |
| `publie_le` | timestamptz | oui | — |  |
| `redige_par` | bigint | non | — | compte auteur |
| `redige_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, redige_par) → users (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun
