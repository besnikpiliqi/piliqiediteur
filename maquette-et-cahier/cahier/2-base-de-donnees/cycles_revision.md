# `cycles_revision`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M11-01

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : CycleRevision · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M11-01
- Rôle : Un cycle de révision paramétré par le cabinet.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `code` | varchar(20) | non | — |  |
| `libelle` | varchar(150) | non | — |  |
| `ordre` | smallint | non | 0 |  |
| `actif` | boolean | non | true |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (societe_id, code)
- Clés étrangères : 
  - societe_id → societes (id)
- Contraintes : aucune
- Déclencheurs : aucun

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'cycles_revision' where not exists (select 1 from pg_constraint c where c.conrelid = 'cycles_revision'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
```
