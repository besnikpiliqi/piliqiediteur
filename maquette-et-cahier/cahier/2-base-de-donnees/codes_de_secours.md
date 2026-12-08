# `codes_de_secours`

- Partie : [1 · Socle : sociétés, établissements, comptes](partie-01-socle.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : S79

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : CodeDeSecours · BelongsToSociete
- État : nouvelle
- Source : S79
- Rôle : Les codes de secours de la double authentification, hachés, chacun utilisable une fois.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société de la ligne |
| `user_id` | bigint | non | — | compte du code |
| `empreinte` | char(64) | non | — | code haché |
| `utilise_le` | timestamptz | oui | — | vide tant qu'il n'a pas servi |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
  - (user_id, empreinte)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, user_id) → users (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `codes_de_secours_utilise_le_figee`

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'codes_de_secours' where not exists (select 1 from pg_constraint c where c.conrelid = 'codes_de_secours'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from codes_de_secours t join users r on r.id = t.user_id where r.societe_id <> t.societe_id;
```
