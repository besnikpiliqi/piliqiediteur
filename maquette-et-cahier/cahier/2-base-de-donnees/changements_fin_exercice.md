# `changements_fin_exercice`

- Partie : [2 · Vérification de la société et journal d'audit](partie-02-verification-et-audit.md)
- Niveau : Société
- Nom dans le code existant : `changements_fin_exercice`
- Migration existante : `database/migrations/2026_10_02_100016_create_changements_fin_exercice_table.php`
- État : existe
- Ce qui change : —

## Description

- Ancien nom : `changements_fin_exercice`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : ChangementFinExercice · BelongsToSociete
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — |  |
| `ancien_mois` | smallint | non | — |  |
| `nouveau_mois` | smallint | non | — |  |
| `debut_exercice_en_cours` | date | non | — |  |
| `fin_exercice_en_cours_avant` | date | non | — |  |
| `fin_exercice_en_cours_apres` | date | non | — |  |
| `decision_du` | date | non | — |  |
| `organe_de_la_decision` | varchar(40) | non | — |  |
| `piece_reference` | varchar(100) | non | — |  |
| `depot_au_registre` | varchar(100) | oui | — |  |
| `duree_validee_par` | varchar(150) | oui | — |  |
| `justification` | text | non | — |  |
| `operateur` | json | non | — |  |
| `created_at` | timestamptz | non | — |  |

- Unicités : aucune autre que la clé primaire
- Clés étrangères : 
  - societe_id → societes (id)
- Contraintes : aucune
- Déclencheurs : 
  - `changements_fin_exercice_ajout_seul_delete`
  - `changements_fin_exercice_ajout_seul_truncate`
  - `changements_fin_exercice_ajout_seul_update`

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'changements_fin_exercice' where not exists (select 1 from pg_constraint c where c.conrelid = 'changements_fin_exercice'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
```
