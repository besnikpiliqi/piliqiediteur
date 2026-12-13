# `journaux_dossier`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M02-04 ; étude de la partie 16 : clé au dossier (M16.44)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : JournalDossier · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M02-04 ; étude de la partie 16 (M16.44)
- Rôle : Un journal du dossier.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `code` | varchar(6) | non | — | AN, HA, VT, BQ1, CA, OD, PA, EXT, SIT |
| `libelle` | varchar(100) | non | — |  |
| `type` | varchar(20) | non | — | achats, ventes, banque, caisse, od, paie, a_nouveaux, extournes, situation |
| `compte_contrepartie` | varchar(10) | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (societe_id, dossier_id, id)
  - (dossier_id, code)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'journaux_dossier' where not exists (select 1 from pg_constraint c where c.conrelid = 'journaux_dossier'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from journaux_dossier t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
```
