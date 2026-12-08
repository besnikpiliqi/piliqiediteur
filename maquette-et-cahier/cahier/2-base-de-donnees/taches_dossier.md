# `taches_dossier`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M17-08

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : TacheDossier · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M17-08
- Rôle : Une tâche du dossier.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `titre` | varchar(150) | non | — |  |
| `statut` | varchar(15) | non | a_faire | a_faire, en_cours, a_superviser, faite |
| `assignee_a` | bigint | oui | — |  |
| `echeance` | date | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, assignee_a) → users (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'taches_dossier' where not exists (select 1 from pg_constraint c where c.conrelid = 'taches_dossier'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from taches_dossier t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from taches_dossier t join users r on r.id = t.assignee_a where r.societe_id <> t.societe_id;
```
