# `traces_evenements`

- Partie : [6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- Niveau : Établissement
- Nom dans le code existant : `traces_evenements`
- Migration existante : `database/migrations/2026_10_14_100004_create_traces_evenements_table.php`
- État : existe
- Ce qui change : —

## Description

- Ancien nom : `traces_evenements`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : TraceEvenement · BelongsToEtablissement
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `enregistrement_fiscal_id` | bigint | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `ip` | varchar(45) | oui | — |  |
| `agent_utilisateur` | varchar(255) | oui | — |  |
| `expire_le` | timestamptz | non | — |  |
| `created_at` | timestamptz | non | — |  |

- Unicités : 
  - clé primaire (enregistrement_fiscal_id)
- Clés étrangères : 
  - etablissement_id → etablissements (id)
  - (etablissement_id, enregistrement_fiscal_id) → enregistrements_fiscaux (etablissement_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `traces_evenements_effacement_apres_expiration_delete`
  - `traces_evenements_effacement_apres_expiration_truncate`
  - `traces_evenements_effacement_apres_expiration_update`

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'traces_evenements' where not exists (select 1 from pg_constraint c where c.conrelid = 'traces_evenements'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.enregistrement_fiscal_id from traces_evenements t join enregistrements_fiscaux r on r.id = t.enregistrement_fiscal_id where r.etablissement_id <> t.etablissement_id;
```
