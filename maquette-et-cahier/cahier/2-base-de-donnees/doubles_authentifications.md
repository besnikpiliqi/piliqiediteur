# `doubles_authentifications`

- Partie : [1 · Socle : sociétés, établissements, comptes](partie-01-socle.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : S79 ; RG-DR-02 ; RG-M18-03

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : DoubleAuthentification · BelongsToSociete
- État : nouvelle
- Source : S79 ; RG-DR-02 ; RG-M18-03
- Étude : à revoir après l'étude de l'équipe du cabinet
- Rôle : Le secret de l'application d'authentification d'un compte (codes à six chiffres).

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société de la ligne |
| `user_id` | bigint | non | — | compte protégé |
| `secret_chiffre` | text | non | — | secret chiffré par la clé de l'application, jamais en clair |
| `activee_le` | timestamptz | oui | — | vide tant que le premier code n'est pas confirmé |
| `dernier_pas` | bigint | oui | — | dernier pas de 30 secondes accepté : un code ne sert qu'une fois |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (user_id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, user_id) → users (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun
- Obligatoire pour tout compte d'un cabinet, proposée à tout compte d'une société, exigée pour donner l'accord sur une déclaration de TVA et pour gérer le lien avec un cabinet (S79).
- Un accès perdu suit les règles de l'accès redonné (users.acces_redonne_*).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'doubles_authentifications' where not exists (select 1 from pg_constraint c where c.conrelid = 'doubles_authentifications'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from doubles_authentifications t join users r on r.id = t.user_id where r.societe_id <> t.societe_id;
```
