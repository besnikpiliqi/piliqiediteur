# `liens_des_devis`

- Partie : [6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- Niveau : Établissement
- Nom dans le code existant : `liens_des_devis`
- Migration existante : `database/migrations/2026_10_14_100007_create_liens_des_devis_table.php`
- État : existe
- Ce qui change : —

## Description

- Ancien nom : `liens_des_devis`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : LienDuDevis · BelongsToEtablissement
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `devis_id` | bigint | non | — |  |
| `envoi_document_id` | bigint | non | — |  |
| `jeton_hache` | char(64) | non | — | unique |
| `retire_le` | timestamptz | oui | — |  |
| `retire_par` | bigint | oui | — |  |
| `retire_par_nom` | varchar(255) | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (jeton_hache)
  - (envoi_document_id)
  - (etablissement_id, id)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, retire_par) → users (societe_id, id)
  - (etablissement_id, devis_id) → devis (etablissement_id, id)
  - (etablissement_id, envoi_document_id) → envois_documents (etablissement_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'liens_des_devis' where not exists (select 1 from pg_constraint c where c.conrelid = 'liens_des_devis'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from liens_des_devis t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.retire_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from liens_des_devis t join affectations a on a.user_id = t.retire_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from liens_des_devis t join devis r on r.id = t.devis_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from liens_des_devis t join envois_documents r on r.id = t.envoi_document_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from liens_des_devis t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```
