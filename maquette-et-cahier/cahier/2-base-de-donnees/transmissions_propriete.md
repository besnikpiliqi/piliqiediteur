# `transmissions_propriete`

- Partie : [1 · Socle : sociétés, établissements, comptes](partie-01-socle.md)
- Niveau : Société
- Nom dans le code existant : `transmissions_propriete`
- Migration existante : `database/migrations/2026_10_02_100020_create_transmissions_propriete_table.php`
- État : à changer
- Ce qui change : étude de la partie 23 (C23.2) : le lien porte l'uuid public de sa ligne et un secret ; `jeton_hache` garde l'empreinte SHA-256 du secret, comparée en temps constant, sans unicité dans tout le logiciel ; étude de la partie 25 : `demandee_par` devient facultatif et `recuperation_id` cite le transfert forcé qui l'a créée, l'une des deux exactement (D4, Q25.8, M25.41)

## Description

- Ancien nom : `transmissions_propriete`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : TransmissionPropriete · BelongsToSociete
- État : à changer : uuid public du lien, empreinte sans unicité (C23.2) ; demandée par le propriétaire ou née d'un transfert forcé (étude de la partie 25)

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : uuid public que porte le lien de la transmission (`<uuid>.<secret>`) ; désigne la ligne |
| `societe_id` | bigint | non | — |  |
| `demandee_par` | bigint | oui | — | propriétaire qui la demande ; vide pour une transmission née d'un transfert forcé |
| `recuperation_id` | bigint | oui | — | transfert forcé qui l'a créée, décidé par deux opérateurs de l'éditeur |
| `destinataire_id` | bigint | non | — |  |
| `adresse` | varchar(255) | non | — |  |
| `jeton_hache` | char(64) | non | — | secret : SHA-256 du secret du lien, en hexadécimal, comparée en temps constant ; sans unicité (C23.2) |
| `expire_le` | timestamptz | non | — |  |
| `annulee_le` | timestamptz | oui | — |  |
| `acceptee_le` | timestamptz | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (uuid)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, demandee_par) → users (societe_id, id)
  - (societe_id, destinataire_id) → users (societe_id, id)
  - (societe_id, recuperation_id) → recuperations_propriete (societe_id, id)
- Contraintes : 
  - `transmissions_propriete_une_origine` : `(demandee_par IS NULL) <> (recuperation_id IS NULL)`
- Déclencheurs : aucun

- Aucune unicité sur `jeton_hache` (C23.2 de l'étude de la partie 23, comme C22.2) : l'uuid public, tiré au hasard, désigne la ligne comme tout uuid (RG-BD-06) ; le secret se compare à son empreinte en temps constant ; un lien inconnu, faux, expiré ou d'une autre société reçoit la même réponse.
- Étude de la partie 25 : une transmission née d'un transfert forcé s'accepte comme les autres, par le compte qu'elle vise, avec son propre mot de passe, différent de son identifiant, sa double authentification en service et son adresse contrôlée par le message unique de `comptes-et-equipe.md` ; l'ancien propriétaire devient administrateur.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'transmissions_propriete' where not exists (select 1 from pg_constraint c where c.conrelid = 'transmissions_propriete'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from transmissions_propriete t join users r on r.id = t.demandee_par where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from transmissions_propriete t join users r on r.id = t.destinataire_id where r.societe_id <> t.societe_id;
-- Transfert forcé dans la société de la ligne
select t.id from transmissions_propriete t join recuperations_propriete r on r.id = t.recuperation_id where r.societe_id <> t.societe_id;
```
