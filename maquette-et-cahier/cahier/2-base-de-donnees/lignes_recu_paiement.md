# `lignes_recu_paiement`

- Partie : [6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- Niveau : Établissement
- Nom dans le code existant : `lignes_recu_paiement`
- Migration existante : `database/migrations/2026_10_04_100003_create_lignes_recu_paiement_table.php`
- État : à changer
- Ce qui change : montants en centimes

## Description

- Ancien nom : `lignes_recu_paiement`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : LigneRecuPaiement · BelongsToEtablissement
- État : à changer : montants en centimes

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `recu_paiement_id` | bigint | non | — |  |
| `facture_id` | bigint | non | — |  |
| `montant` | bigint | non | — | centimes ; était decimal(12,2) |
| `credit` | bigint | non | — | centimes ; était decimal(12,2) |
| `reste_du` | bigint | non | — | centimes ; était decimal(12,2) |
| `ordre` | smallint | non | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (recu_paiement_id, facture_id)
- Clés étrangères : 
  - etablissement_id → etablissements (id)
  - (etablissement_id, recu_paiement_id) → recus_paiement (etablissement_id, id)
  - (etablissement_id, facture_id) → factures (etablissement_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `lignes_recu_paiement_ajout_seul_delete`
  - `lignes_recu_paiement_ajout_seul_truncate`
  - `lignes_recu_paiement_ajout_seul_update`

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'lignes_recu_paiement' where not exists (select 1 from pg_constraint c where c.conrelid = 'lignes_recu_paiement'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from lignes_recu_paiement t join recus_paiement r on r.id = t.recu_paiement_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from lignes_recu_paiement t join factures r on r.id = t.facture_id where r.etablissement_id <> t.etablissement_id;
```
