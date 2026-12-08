# `pieces_de_charge`

- Partie : [10 · Charges et TVA](partie-10-charges-et-tva.md)
- Niveau : Société
- Nom dans le code existant : `pieces_de_charge`
- Migration existante : `database/migrations/2026_10_15_100004_create_pieces_de_charge_table.php`
- État : existe
- Ce qui change : —
- Voir aussi : [Revue des tables qui ouvraient les établissements au cabinet et à l'expert-comptable](partie-03-cabinet-et-dossiers.md)

## Description

- Ancien nom : `pieces_de_charge`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : PieceDeCharge · BelongsToSociete
- État : existe
- Étude : à revoir après l'étude des points de loi S10 à S26

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique |
| `societe_id` | bigint | non | — |  |
| `charge_id` | bigint | non | — | unique |
| `nom` | varchar(255) | non | — |  |
| `type_mime` | varchar(30) | non | — |  |
| `taille` | integer | non | — |  |
| `empreinte` | varchar(64) | non | — |  |
| `chemin` | varchar(255) | non | — |  |
| `analysee_le` | timestamptz | non | — |  |
| `bloquee_le` | timestamptz | oui | — |  |
| `menace` | varchar(255) | oui | — |  |
| `ajoutee_par` | bigint | non | — |  |
| `ajoutee_par_nom` | varchar(255) | non | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (uuid)
  - (charge_id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, ajoutee_par) → users (societe_id, id)
  - (societe_id, charge_id) → charges (societe_id, id)
- Contraintes : 
  - `pieces_de_charge_taille_au_moins_0` : `taille >= 0`
- Déclencheurs : 
  - `charges_coherente_pieces`
  - `pieces_de_charge_effacees_avant_la_validation`
  - `pieces_de_charge_jamais_modifiees`
- S26 : garder l'original tel qu'il est reçu est à revoir après l'étude des points de loi.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'pieces_de_charge' where not exists (select 1 from pg_constraint c where c.conrelid = 'pieces_de_charge'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from pieces_de_charge t join users u on u.id = t.ajoutee_par where u.societe_id <> t.societe_id and not exists (select 1 from liens_cabinet l where l.societe_id = t.societe_id and l.cabinet_id = u.societe_id);
-- Référence entre lignes
select t.id from pieces_de_charge t join charges r on r.id = t.charge_id where r.societe_id <> t.societe_id;
```
