# `postes_reconnus`

- Partie : [6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- Niveau : Établissement
- Nom dans le code existant : `postes_reconnus`
- Migration existante : `database/migrations/2026_10_02_200007_create_postes_reconnus_table.php`
- État : à changer
- Ce qui change : étude de la partie 23 (C23.2) : le témoin porte l'uuid public de sa ligne et un secret ; `jeton_hache` garde l'empreinte SHA-256 du secret, comparée en temps constant, sans unicité dans tout le logiciel

## Description

- Ancien nom : `postes_reconnus`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : PosteReconnu · BelongsToEtablissement
- État : à changer : uuid public du témoin, empreinte sans unicité (C23.2)

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : uuid public que porte le témoin du poste (`<uuid>.<secret>`) ; désigne la ligne |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `nom` | varchar(100) | non | — |  |
| `jeton_hache` | char(64) | non | — | secret : SHA-256 du secret du témoin, en hexadécimal, comparée en temps constant ; sans unicité (C23.2) |
| `reconnu_par` | bigint | non | — |  |
| `reconnu_par_nom` | varchar(255) | non | — |  |
| `retire_par` | bigint | oui | — |  |
| `retire_par_nom` | varchar(255) | oui | — |  |
| `retire_le` | timestamptz | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (uuid)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, reconnu_par) → users (societe_id, id)
  - (societe_id, retire_par) → users (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

- Aucune unicité sur `jeton_hache` (C23.2 de l'étude de la partie 23, comme C22.2) : l'uuid public, tiré au hasard, désigne la ligne comme tout uuid (RG-BD-06) ; le secret se compare à son empreinte en temps constant ; un témoin inconnu, faux, retiré ou d'une autre société reçoit la même réponse.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'postes_reconnus' where not exists (select 1 from pg_constraint c where c.conrelid = 'postes_reconnus'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from postes_reconnus t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.reconnu_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from postes_reconnus t join affectations a on a.user_id = t.reconnu_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Compte cité
select t.id from postes_reconnus t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.retire_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from postes_reconnus t join affectations a on a.user_id = t.retire_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from postes_reconnus t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```
