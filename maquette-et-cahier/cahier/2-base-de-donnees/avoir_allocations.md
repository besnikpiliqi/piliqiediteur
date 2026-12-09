# `avoir_allocations`

- Partie : [6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- Niveau : Établissement
- Nom dans le code existant : `avoir_allocations`
- Migration existante : `database/migrations/2026_10_12_100001_create_avoir_allocations_table.php`
- État : à changer
- Ce qui change : montant en centimes ; le crédit de l'avoir d'annulation d'un ticket transformé ne s'impute que sur la facture née de ce ticket (G1)

## Description

- Ancien nom : `avoir_allocations`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : AvoirAllocation · BelongsToEtablissement
- État : à changer : montant en centimes ; le crédit de l'avoir d'annulation d'un ticket transformé ne s'impute que sur la facture née de ce ticket (G1)

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `avoir_id` | bigint | non | — |  |
| `facture_id` | bigint | non | — |  |
| `paiement_id` | bigint | oui | — |  |
| `montant_alloue` | bigint | non | — | centimes ; était decimal(12,2) |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (avoir_id, facture_id, paiement_id)
  - avoir_allocations_emission_unique : (avoir_id, facture_id) où paiement_id IS NULL
- Clés étrangères : 
  - etablissement_id → etablissements (id)
  - (etablissement_id, avoir_id) → avoirs (etablissement_id, id)
  - (etablissement_id, facture_id) → factures (etablissement_id, id)
  - (etablissement_id, paiement_id) → paiements (etablissement_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `avoir_allocations_ajout_seul_delete`
  - `avoir_allocations_ajout_seul_truncate`
  - `avoir_allocations_ajout_seul_update`
  - `avoir_allocations_annulation_sur_sa_facture`
- Ce que font ses déclencheurs :
  - `avoir_allocations_annulation_sur_sa_facture` : refuse d'imputer le crédit d'un avoir dont `ticket_annule_id` est rempli ailleurs que sur la facture dont `ticket_transforme_id` désigne le même ticket (G1, `paiements-et-avoirs.md`) ; cette imputation n'est jamais un encaissement.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'avoir_allocations' where not exists (select 1 from pg_constraint c where c.conrelid = 'avoir_allocations'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from avoir_allocations t join avoirs r on r.id = t.avoir_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from avoir_allocations t join factures r on r.id = t.facture_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from avoir_allocations t join paiements r on r.id = t.paiement_id where r.etablissement_id <> t.etablissement_id;
-- Crédit d'un avoir d'annulation imputé ailleurs que sur la facture née de son ticket (G1)
select t.id from avoir_allocations t join avoirs a on a.id = t.avoir_id join factures f on f.id = t.facture_id where a.ticket_annule_id is not null and f.ticket_transforme_id is distinct from a.ticket_annule_id;
```
