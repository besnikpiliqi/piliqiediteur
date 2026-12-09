# `contacts_clients`

- Partie : [5 · Clients, produits, services, fournisseurs](partie-05-clients-produits-fournisseurs.md)
- Niveau : Établissement
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Étape 8 (L79) ; module 20 de la maquette : contacts d'un client, dans son établissement

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : ContactClient · BelongsToEtablissement
- État : nouvelle
- Source : Étape 8 (L79) ; module 20 de la maquette : contacts d'un client, dans son établissement
- Rôle : Les personnes à joindre chez un client de l'établissement ; un seul contact principal par client ; un contact s'archive, et s'efface à l'anonymisation de son client (DP1).

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne la ligne hors de la base |
| `etablissement_id` | bigint | non | — | établissement de la ligne |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `client_id` | bigint | non | — | client du contact |
| `prenom` | varchar(100) | oui | — |  |
| `nom` | varchar(100) | non | — | « Contact effacé » après l'anonymisation |
| `fonction` | varchar(100) | oui | — |  |
| `email` | varchar(255) | oui | — |  |
| `telephone` | varchar(30) | oui | — |  |
| `est_principal` | boolean | non | false | contact principal du client |
| `archive_le` | timestamptz | oui | — | instant de l'archivage |
| `efface_le` | timestamptz | oui | — | instant de l'effacement, à l'anonymisation du client (DP1) |
| `cree_par` | bigint | non | — | compte qui écrit le contact |
| `cree_par_nom` | varchar(255) | non | — | nom du compte, figé au moment de l'acte |
| `created_at` | timestamptz | non | — | instant de l'inscription |
| `updated_at` | timestamptz | oui | — | instant de la dernière modification |

- Unicités : 
  - (uuid)
  - (etablissement_id, id)
  - contacts_clients_un_principal : (client_id) où est_principal = TRUE AND archive_le IS NULL
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (etablissement_id, client_id) → clients (etablissement_id, id)
  - (societe_id, cree_par) → users (societe_id, id)
- Contraintes : 
  - `contacts_clients_nom_ecrit` : `nom ~ '\S'`
  - `contacts_clients_efface_vide` : `efface_le IS NULL OR (prenom IS NULL AND fonction IS NULL AND email IS NULL AND telephone IS NULL)`
- Déclencheurs : 
  - `contacts_clients_sans_suppression_delete`
  - `contacts_clients_sans_suppression_truncate`
  - `contacts_clients_efface_le_figee`
  - `contacts_clients_auteur_de_l_etablissement`
- Ce que font ses déclencheurs : 
  - `contacts_clients_auteur_de_l_etablissement` : refuse un auteur qui n'est pas un compte de la société de l'établissement, ou qui est un compte d'un cabinet ou un expert-comptable déclaré.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'contacts_clients' where not exists (select 1 from pg_constraint c where c.conrelid = 'contacts_clients'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from contacts_clients t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.cree_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from contacts_clients t join affectations a on a.user_id = t.cree_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from contacts_clients t join clients r on r.id = t.client_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from contacts_clients t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```
