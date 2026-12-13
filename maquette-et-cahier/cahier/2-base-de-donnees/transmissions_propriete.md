# `transmissions_propriete`

- Partie : [1 · Socle : sociétés, établissements, comptes](partie-01-socle.md)
- Niveau : Société
- Nom dans le code existant : `transmissions_propriete`
- Migration existante : `database/migrations/2026_10_02_100020_create_transmissions_propriete_table.php`
- État : à changer
- Ce qui change : étude de la partie 23 (C23.2) : le lien porte l'uuid public de sa ligne et un secret ; `jeton_hache` garde l'empreinte SHA-256 du secret, comparée en temps constant, sans unicité dans tout le logiciel

## Description

- Ancien nom : `transmissions_propriete`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : TransmissionPropriete · BelongsToSociete
- État : à changer : uuid public du lien, empreinte sans unicité (C23.2)

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : uuid public que porte le lien de la transmission (`<uuid>.<secret>`) ; désigne la ligne |
| `societe_id` | bigint | non | — |  |
| `demandee_par` | bigint | non | — |  |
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
- Contraintes : aucune
- Déclencheurs : aucun

- Aucune unicité sur `jeton_hache` (C23.2 de l'étude de la partie 23, comme C22.2) : l'uuid public, tiré au hasard, désigne la ligne comme tout uuid (RG-BD-06) ; le secret se compare à son empreinte en temps constant ; un lien inconnu, faux, expiré ou d'une autre société reçoit la même réponse.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'transmissions_propriete' where not exists (select 1 from pg_constraint c where c.conrelid = 'transmissions_propriete'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from transmissions_propriete t join users r on r.id = t.demandee_par where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from transmissions_propriete t join users r on r.id = t.destinataire_id where r.societe_id <> t.societe_id;
```
