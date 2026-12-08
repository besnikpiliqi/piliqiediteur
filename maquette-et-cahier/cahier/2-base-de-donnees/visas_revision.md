# `visas_revision`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M11-07

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : VisaRevision · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M11-07
- Étude : à revoir après l'étude de l'équipe du cabinet
- Rôle : Un visa daté et commenté.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `revision_cycle_id` | bigint | non | — |  |
| `niveau` | smallint | non | — | 1 collaborateur, 2 chef de mission, 3 expert-comptable |
| `commentaire` | text | oui | — |  |
| `vise_par` | bigint | non | — | compte auteur |
| `vise_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `vise_le` | timestamptz | non | — |  |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
  - (revision_cycle_id, niveau)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, vise_par) → users (societe_id, id)
  - (societe_id, revision_cycle_id) → revisions_cycle (societe_id, id)
- Contraintes : 
  - `visas_revision_niveau` : `niveau BETWEEN 1 AND 3`
- Déclencheurs : 
  - `visas_revision_ajout_seul_delete`
  - `visas_revision_ajout_seul_truncate`
  - `visas_revision_ajout_seul_update`

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'visas_revision' where not exists (select 1 from pg_constraint c where c.conrelid = 'visas_revision'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from visas_revision t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from visas_revision t join users r on r.id = t.vise_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from visas_revision t join revisions_cycle r on r.id = t.revision_cycle_id where r.societe_id <> t.societe_id;
```
