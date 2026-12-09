# `identifiants`

- Partie : [1 · Socle : sociétés, établissements, comptes](partie-01-socle.md)
- Niveau : Société
- Nom dans le code existant : `identifiants`
- Migration existante : `database/migrations/2026_10_02_100002_create_identifiants_table.php`
- État : existe
- Ce qui change : —

## Description

- Ancien nom : `identifiants`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : Identifiant · BelongsToSociete
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `identifiant` | char(8) | non | — | unique |
| `societe_id` | bigint | non | — |  |
| `user_id` | bigint | non | — | unique |
| `etablissement_id` | bigint | oui | — | établissement d'un compte de membre, qu'il ne quitte jamais : posé la première fois que le compte devient membre, définitif ensuite |
| `jeton_de_creation` | uuid | oui | — | secret : jeton de la demande de création |
| `empreinte_de_creation` | char(64) | oui | — | secret : empreinte de la demande de création |
| `created_at` | timestamptz | oui | — |  |

- Unicités :
  - (identifiant)
  - (user_id)
  - (societe_id, jeton_de_creation)
- Clés étrangères :
  - societe_id → societes (id)
  - (societe_id, user_id) → users (societe_id, id)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
- Contraintes :
  - `identifiants_forme` : `identifiant ~ '^[1-9][0-9]{7}$'`
- Déclencheurs :
  - `garde_identifiants`
  - `garde_identifiants_vidage`
- Ce que font ses déclencheurs :
  - `garde_identifiants` : refuse toute suppression, et toute modification autre que la pose de etablissement_id, de vide à un établissement, une seule fois ; id, identifiant, societe_id, user_id, jeton_de_creation, empreinte_de_creation et created_at ne changent jamais.
  - `garde_identifiants_vidage` : refuse le vidage de la table (TRUNCATE).
- identifiant est l'unicité « identifiant de connexion » de la liste fermée (RG-BD-06) : 8 chiffres tirés au hasard, jamais redonnés, même après le retrait du compte.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'identifiants' where not exists (select 1 from pg_constraint c where c.conrelid = 'identifiants'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from identifiants t join users r on r.id = t.user_id where r.societe_id <> t.societe_id;
-- Établissement dans la société de la ligne
select t.id from identifiants t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```
