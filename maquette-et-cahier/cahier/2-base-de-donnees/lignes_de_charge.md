# `lignes_de_charge`

- Partie : [10 · Charges et TVA](partie-10-charges-et-tva.md)
- Niveau : Société
- Nom dans le code existant : `lignes_de_charge`
- Migration existante : `database/migrations/2026_10_15_100003_create_lignes_de_charge_table.php`
- État : existe
- Ce qui change : —
- Voir aussi : [Revue des tables qui ouvraient les établissements au cabinet et à l'expert-comptable](partie-03-cabinet-et-dossiers.md)

## Description

- Ancien nom : `lignes_de_charge`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : LigneDeCharge · BelongsToSociete
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — |  |
| `charge_id` | bigint | non | — |  |
| `version` | integer | non | 0 |  |
| `rang` | smallint | non | — |  |
| `taux` | smallint | non | — |  |
| `ht` | bigint | non | — |  |
| `tva` | bigint | non | — |  |
| `ttc` | bigint | non | — |  |
| `tva_deductible` | bigint | non | — |  |
| `tva_a_verifier` | boolean | non | false |  |

- Unicités : 
  - (charge_id, version, taux)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, charge_id) → charges (societe_id, id)
- Contraintes : 
  - `lignes_de_charge_montants` : `ht >= 0 AND tva >= 0 AND ttc >= 0 AND tva_deductible >= 0 AND tva_deductible <= tva`
  - `lignes_de_charge_taux_connu` : `taux IN (2000, 1000, 850, 550, 210, 0)`
- Déclencheurs : 
  - `charges_coherente_lignes`
  - `lignes_de_charge_d_une_charge_validee`

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'lignes_de_charge' where not exists (select 1 from pg_constraint c where c.conrelid = 'lignes_de_charge'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from lignes_de_charge t join charges r on r.id = t.charge_id where r.societe_id <> t.societe_id;
```
