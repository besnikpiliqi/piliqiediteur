# `correspondances_liasse_cabinet`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M14-01

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : CorrespondanceLiasseCabinet · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M14-01
- Rôle : L'adaptation par le cabinet d'une correspondance compte vers case, tracée.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `millesime` | smallint | non | — |  |
| `formulaire` | varchar(20) | non | — |  |
| `case_code` | varchar(20) | non | — |  |
| `comptes` | varchar(255) | non | — | plages de comptes |
| `date_effet` | timestamptz | non | — | adaptation tracée |
| `adaptee_par` | bigint | non | — | compte auteur |
| `adaptee_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
  - (societe_id, millesime, formulaire, case_code, date_effet)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, adaptee_par) → users (societe_id, id)
  - (millesime, formulaire, case_code) → correspondances_liasse (millesime, formulaire, case_code)
- Contraintes : aucune
- Déclencheurs : 
  - `correspondances_liasse_cabinet_ajout_seul_delete`
  - `correspondances_liasse_cabinet_ajout_seul_truncate`
  - `correspondances_liasse_cabinet_ajout_seul_update`

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'correspondances_liasse_cabinet' where not exists (select 1 from pg_constraint c where c.conrelid = 'correspondances_liasse_cabinet'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from correspondances_liasse_cabinet t join users r on r.id = t.adaptee_par where r.societe_id <> t.societe_id;
```
