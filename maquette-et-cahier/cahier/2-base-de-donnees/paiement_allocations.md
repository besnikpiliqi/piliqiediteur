# `paiement_allocations`

- Partie : [6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- Niveau : Établissement
- Nom dans le code existant : `paiement_allocations`
- Migration existante : `database/migrations/2026_10_04_100002_create_paiement_allocations_table.php`
- État : à changer
- Ce qui change : montant en centimes

## Description

- Ancien nom : `paiement_allocations`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : PaiementAllocation · BelongsToEtablissement
- État : à changer : montant en centimes

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `paiement_id` | bigint | non | — |  |
| `facture_id` | bigint | non | — |  |
| `montant_alloue` | bigint | non | — | centimes ; était decimal(12,2) |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (paiement_id, facture_id)
- Clés étrangères : 
  - etablissement_id → etablissements (id)
  - (etablissement_id, paiement_id) → paiements (etablissement_id, id)
  - (etablissement_id, facture_id) → factures (etablissement_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `paiement_allocations_ajout_seul_delete`
  - `paiement_allocations_ajout_seul_truncate`
  - `paiement_allocations_ajout_seul_update`

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'paiement_allocations' where not exists (select 1 from pg_constraint c where c.conrelid = 'paiement_allocations'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from paiement_allocations t join paiements r on r.id = t.paiement_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from paiement_allocations t join factures r on r.id = t.facture_id where r.etablissement_id <> t.etablissement_id;
```
