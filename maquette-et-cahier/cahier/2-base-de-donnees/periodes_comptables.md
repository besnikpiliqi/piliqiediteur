# `periodes_comptables`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M02-08 ; EF-M02-10 ; étude de la partie 16 : clé au dossier (M16.44), plus de clôture provisoire, verrou de travail (C16.7)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : PeriodeComptable · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M02-08 ; EF-M02-10 ; étude de la partie 16 (M16.44)
- Rôle : Le figement d'une période, définitif.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `exercice_id` | bigint | non | — |  |
| `journal_id` | bigint | oui | — | vide : tous les journaux |
| `mois` | char(7) | non | — | AAAA-MM |
| `etat` | varchar(20) | non | ouverte | ouverte ou cloturee ; une période clôturée l'est pour toujours (C16.7 de l'étude de la partie 16) |
| `verrou_travail` | boolean | non | false | verrou que le cabinet pose et lève avant le figement ; jamais une clôture |
| `cloturee_le` | timestamptz | oui | — |  |
| `cloturee_par` | bigint | oui | — | chef de mission ; vide quand le mois se fige de lui-même, au plus tard le dernier jour du mois qui le suit |
| `cloturee_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (societe_id, dossier_id, id)
  - (dossier_id, exercice_id, journal_id, mois) NULLS NOT DISTINCT
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, cloturee_par) → users (societe_id, id)
  - (societe_id, dossier_id, exercice_id) → exercices_dossier (societe_id, dossier_id, id)
  - (societe_id, dossier_id, journal_id) → journaux_dossier (societe_id, dossier_id, id)
- Contraintes : 
  - `periodes_comptables_etat_connu` : `etat IN ('ouverte', 'cloturee')`
- Déclencheurs : 
  - `periodes_comptables_cloture_definitive_figee`

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'periodes_comptables' where not exists (select 1 from pg_constraint c where c.conrelid = 'periodes_comptables'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from periodes_comptables t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from periodes_comptables t join users r on r.id = t.cloturee_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from periodes_comptables t join exercices_dossier r on r.id = t.exercice_id where r.societe_id <> t.societe_id or r.dossier_id <> t.dossier_id;
-- Référence entre lignes
select t.id from periodes_comptables t join journaux_dossier r on r.id = t.journal_id where r.societe_id <> t.societe_id or r.dossier_id <> t.dossier_id;
```
