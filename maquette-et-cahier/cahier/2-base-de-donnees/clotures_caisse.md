# `clotures_caisse`

- Partie : [6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- Niveau : Établissement
- Nom dans le code existant : `clotures_caisse`
- Migration existante : `database/migrations/2026_10_03_000002_create_clotures_caisse_table.php`
- État : à changer
- Ce qui change : totaux en centimes ; seule exception à l'ajout seul : le retrait d'un ticket Z qui n'a pas été produit par la clôture de sa journée, par la procédure de l'éditeur (G5)

## Description

- Ancien nom : `clotures_caisse`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : ClotureCaisse · BelongsToEtablissement
- État : à changer : totaux en centimes ; seule exception à l'ajout seul : le retrait d'un ticket Z qui n'a pas été produit par la clôture de sa journée, par la procédure de l'éditeur (G5)

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `cree_par` | bigint | oui | — |  |
| `cree_par_nom` | varchar(255) | oui | — |  |
| `numero` | varchar(40) | non | — |  |
| `date_cloture` | date | non | — |  |
| `nombre_ventes` | integer | non | 0 |  |
| `nombre_avoirs` | integer | non | 0 |  |
| `total_ht` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `total_tva` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `total_ttc` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `recapitulatif` | json | non | — |  |
| `derniere_sequence_vente` | bigint | oui | — |  |
| `derniere_sequence_encaissement` | bigint | oui | — |  |
| `cloturee_a` | timestamptz | non | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (etablissement_id, date_cloture)
  - (etablissement_id, numero)
  - (etablissement_id, id)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, cree_par) → users (societe_id, id)
- Contraintes : 
  - `clotures_caisse_nombre_ventes_au_moins_0` : `nombre_ventes >= 0`
  - `clotures_caisse_nombre_avoirs_au_moins_0` : `nombre_avoirs >= 0`
- Déclencheurs : 
  - `clotures_caisse_ajout_seul_delete`
  - `clotures_caisse_ajout_seul_truncate`
  - `clotures_caisse_ajout_seul_update`
  - `clotures_caisse_signee`
- clotures_caisse_ajout_seul_delete laisse passer le seul retrait d'un ticket Z qui n'a pas été produit par la clôture de sa journée, par la procédure de l'éditeur, une seule fonction, inscrite au journal d'audit et au journal des événements de l'établissement, qui s'ajoute à la liste fermée des effacements (G5, `caisse-et-clotures.md`, « Ticket Z » et « Conservation et effacements ») ; le vrai ticket Z de la journée est produit ensuite.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'clotures_caisse' where not exists (select 1 from pg_constraint c where c.conrelid = 'clotures_caisse'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from clotures_caisse t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.cree_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from clotures_caisse t join affectations a on a.user_id = t.cree_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from clotures_caisse t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```
