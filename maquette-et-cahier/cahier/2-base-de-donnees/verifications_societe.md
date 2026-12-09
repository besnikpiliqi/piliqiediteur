# `verifications_societe`

- Partie : [2 · Vérification de la société et journal d'audit](partie-02-verification-et-audit.md)
- Niveau : Société
- Nom dans le code existant : `verifications_societe`
- Migration existante : `database/migrations/2026_10_02_100011_create_verifications_societe_table.php`
- État : existe
- Ce qui change : —

## Description

- Ancien nom : `verifications_societe`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : VerificationSociete · BelongsToSociete
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — |  |
| `etablissement_id` | bigint | oui | — |  |
| `type` | varchar(30) | non | — |  |
| `resultat` | varchar(20) | non | — |  |
| `fournisseur` | varchar(30) | oui | — |  |
| `reference` | varchar(100) | oui | — |  |
| `details` | json | oui | — |  |
| `auteur_id` | bigint | oui | — |  |
| `auteur_nom` | varchar(255) | oui | — |  |
| `operateur` | json | oui | — |  |
| `expire_le` | timestamptz | oui | — |  |
| `created_at` | timestamptz | non | — |  |

- Unicités : aucune autre que la clé primaire
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, auteur_id) → users (societe_id, id)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `verifications_societe_effacement_apres_expiration_delete`
  - `verifications_societe_effacement_apres_expiration_truncate`
  - `verifications_societe_effacement_apres_expiration_update`

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'verifications_societe' where not exists (select 1 from pg_constraint c where c.conrelid = 'verifications_societe'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from verifications_societe t join users u on u.id = t.auteur_id where u.societe_id <> t.societe_id;
-- Établissement dans la société de la ligne
select t.id from verifications_societe t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```
