# `tetes_registre_fiscal`

- Partie : [6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- Niveau : Établissement
- Nom dans le code existant : `tetes_registre_fiscal`
- Migration existante : `database/migrations/2026_10_14_100001_create_tetes_registre_fiscal_table.php`
- État : existe
- Ce qui change : —

## Description

- Ancien nom : `tetes_registre_fiscal`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : TeteRegistreFiscal · BelongsToEtablissement
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — | unique |
| `dernier_horodatage` | timestamptz | oui | — |  |
| `chaines` | json | oui | — |  |
| `version_module` | varchar(10) | oui | — |  |
| `cle_id` | char(64) | oui | — |  |
| `derniere_journee_cloturee` | date | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (etablissement_id)
- Clés étrangères : 
  - etablissement_id → etablissements (id)
- Contraintes : aucune
- Déclencheurs : aucun

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'tetes_registre_fiscal' where not exists (select 1 from pg_constraint c where c.conrelid = 'tetes_registre_fiscal'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Chaînes
-- tetes_registre_fiscal : la tête de chaque chaîne est son dernier maillon, dans son établissement
select t.id from tetes_registre_fiscal t cross join lateral jsonb_each(coalesce(t.chaines::jsonb, '{}'::jsonb)) as c(key, value) where (c.value ->> 'sequence')::bigint > 0 and not exists (select 1 from enregistrements_fiscaux e where e.etablissement_id = t.etablissement_id and e.chaine = c.key and e.sequence = (c.value ->> 'sequence')::bigint and e.signature = c.value ->> 'signature');
```
