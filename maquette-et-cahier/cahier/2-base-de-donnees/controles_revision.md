# `controles_revision`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M11-03 ; EF-M11-04 ; EF-M11-10

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : ControleRevision · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M11-03 ; EF-M11-04 ; EF-M11-10
- Rôle : Le résultat d'un contrôle automatique.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `revision_cycle_id` | bigint | non | — |  |
| `code` | varchar(40) | non | — |  |
| `resultat` | varchar(15) | non | — | ok, anomalie, sans_objet |
| `detail` | text | oui | — |  |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, revision_cycle_id) → revisions_cycle (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun
