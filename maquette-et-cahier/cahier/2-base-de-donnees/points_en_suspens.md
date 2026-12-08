# `points_en_suspens`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M11-06

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : PointEnSuspens · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M11-06
- Rôle : Un point en suspens, reporté sur l'exercice suivant s'il reste ouvert.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `exercice_id` | bigint | non | — |  |
| `revision_cycle_id` | bigint | oui | — |  |
| `texte` | text | non | — |  |
| `statut` | varchar(15) | non | ouvert | ouvert, resolu, reporte |
| `reporte_vers_exercice_id` | bigint | oui | — |  |
| `question_id` | bigint | oui | — | question posée au client |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, exercice_id) → exercices_dossier (societe_id, id)
  - (societe_id, revision_cycle_id) → revisions_cycle (societe_id, id)
  - (societe_id, reporte_vers_exercice_id) → exercices_dossier (societe_id, id)
  - (societe_id, question_id) → questions_dossier (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'points_en_suspens' where not exists (select 1 from pg_constraint c where c.conrelid = 'points_en_suspens'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from points_en_suspens t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from points_en_suspens t join exercices_dossier r on r.id = t.exercice_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from points_en_suspens t join revisions_cycle r on r.id = t.revision_cycle_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from points_en_suspens t join exercices_dossier r on r.id = t.reporte_vers_exercice_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from points_en_suspens t join questions_dossier r on r.id = t.question_id where r.societe_id <> t.societe_id;
```
