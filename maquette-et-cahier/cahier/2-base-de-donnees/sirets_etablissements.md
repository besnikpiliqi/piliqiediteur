# `sirets_etablissements`

- Partie : [1 · Socle : sociétés, établissements, comptes](partie-01-socle.md)
- Niveau : Société
- Nom dans le code existant : `sirets_magasins`
- Migration existante : `database/migrations/2026_10_02_100003_create_sirets_magasins_table.php`
- État : existe
- Ce qui change : Renommage seul.

## Description

- Ancien nom : `sirets_magasins`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : SiretEtablissement, sans scope (lu par la vérification des SIRET)
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — |  |
| `etablissement_id` | bigint | non | — |  |
| `siret` | varchar(14) | non | — |  |
| `reserve_le` | timestamptz | non | — |  |
| `retire_le` | timestamptz | oui | — |  |
| `libere_le` | timestamptz | oui | — |  |
| `motif_liberation` | varchar(200) | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - sirets_etablissements_siret_reserve : (siret) où libere_le IS NULL
  - sirets_etablissements_un_actuel : (etablissement_id) où retire_le IS NULL AND libere_le IS NULL
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `sirets_etablissements_sans_suppression_delete`
  - `sirets_etablissements_sans_suppression_truncate`
- sirets_etablissements_siret_reserve est l'unicité « SIRET réservé » de la liste fermée.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'sirets_etablissements' where not exists (select 1 from pg_constraint c where c.conrelid = 'sirets_etablissements'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Établissement dans la société de la ligne
select t.id from sirets_etablissements t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```
