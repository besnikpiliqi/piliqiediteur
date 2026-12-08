# `paniers_caisse`

- Partie : [6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- Niveau : Établissement
- Nom dans le code existant : `paniers_caisse`
- Migration existante : `database/migrations/2026_10_14_100003_create_paniers_caisse_table.php`
- État : existe
- Ce qui change : —

## Description

- Ancien nom : `paniers_caisse`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : PanierCaisse · BelongsToEtablissement
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `user_id` | bigint | non | — |  |
| `client_id` | bigint | oui | — |  |
| `jeton` | uuid | non | — |  |
| `lignes` | json | non | — |  |
| `prix_arretes` | json | non | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (etablissement_id, user_id)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, user_id) → users (societe_id, id)
  - (etablissement_id, client_id) → clients (etablissement_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'paniers_caisse' where not exists (select 1 from pg_constraint c where c.conrelid = 'paniers_caisse'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from paniers_caisse t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.user_id where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from paniers_caisse t join affectations a on a.user_id = t.user_id and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from paniers_caisse t join clients r on r.id = t.client_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from paniers_caisse t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```
