# `revisions_cycle`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M11-02 ; EF-M11-08 ; EF-M11-09 ; EF-M11-13

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : RevisionCycle · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M11-02 ; EF-M11-08 ; EF-M11-09 ; EF-M11-13
- Rôle : La feuille maîtresse d'un cycle pour un exercice.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `exercice_id` | bigint | non | — |  |
| `cycle_id` | bigint | non | — |  |
| `statut` | varchar(20) | non | a_faire | a_faire, en_cours, a_superviser, vise |
| `seuil_signification` | bigint | oui | — | centimes |
| `justification` | text | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (exercice_id, cycle_id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, exercice_id) → exercices_dossier (societe_id, id)
  - (societe_id, cycle_id) → cycles_revision (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun
