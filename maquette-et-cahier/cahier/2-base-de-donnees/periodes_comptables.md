# `periodes_comptables`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M02-08 ; EF-M02-10

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : PeriodeComptable · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M02-08 ; EF-M02-10
- Rôle : La clôture d'une période, provisoire ou définitive.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `exercice_id` | bigint | non | — |  |
| `journal_id` | bigint | oui | — | vide : tous les journaux |
| `mois` | char(7) | non | — | AAAA-MM |
| `etat` | varchar(20) | non | ouverte | ouverte, cloture_provisoire, cloturee |
| `cloturee_le` | timestamptz | oui | — |  |
| `cloturee_par` | bigint | oui | — | chef de mission ou expert-comptable |
| `cloturee_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (dossier_id, exercice_id, journal_id, mois) NULLS NOT DISTINCT
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, cloturee_par) → users (societe_id, id)
  - (societe_id, exercice_id) → exercices_dossier (societe_id, id)
  - (societe_id, journal_id) → journaux_dossier (societe_id, id)
- Contraintes : 
  - `periodes_comptables_etat_connu` : `etat IN ('ouverte', 'cloture_provisoire', 'cloturee')`
- Déclencheurs : 
  - `periodes_comptables_cloture_definitive_figee`
