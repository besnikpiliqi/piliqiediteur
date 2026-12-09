# `contacts_fournisseurs`

- Partie : [5 · Clients, produits, services, fournisseurs](partie-05-clients-produits-fournisseurs.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Étape 8 (L79) ; module 20 de la maquette : contacts d'un fournisseur, dans la société (S123)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : ContactFournisseur · BelongsToSociete
- État : nouvelle
- Source : Étape 8 (L79) ; module 20 de la maquette : contacts d'un fournisseur, dans la société (S123)
- Rôle : Les personnes à joindre chez un fournisseur de la société ; un seul contact principal par fournisseur ; un contact s'archive.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne la ligne hors de la base |
| `societe_id` | bigint | non | — | société de la ligne |
| `fournisseur_id` | bigint | non | — | fournisseur du contact |
| `prenom` | varchar(100) | oui | — |  |
| `nom` | varchar(100) | non | — |  |
| `fonction` | varchar(100) | oui | — |  |
| `email` | varchar(255) | oui | — |  |
| `telephone` | varchar(30) | oui | — |  |
| `est_principal` | boolean | non | false | contact principal du fournisseur |
| `archive_le` | timestamptz | oui | — | instant de l'archivage |
| `cree_par` | bigint | non | — | compte qui écrit le contact |
| `cree_par_nom` | varchar(255) | non | — | nom du compte, figé au moment de l'acte |
| `created_at` | timestamptz | non | — | instant de l'inscription |
| `updated_at` | timestamptz | oui | — | instant de la dernière modification |

- Unicités : 
  - (uuid)
  - (societe_id, id)
  - contacts_fournisseurs_un_principal : (fournisseur_id) où est_principal = TRUE AND archive_le IS NULL
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, fournisseur_id) → fournisseurs (societe_id, id)
  - (societe_id, cree_par) → users (societe_id, id)
- Contraintes : 
  - `contacts_fournisseurs_nom_ecrit` : `nom ~ '\S'`
- Déclencheurs : 
  - `contacts_fournisseurs_sans_suppression_delete`
  - `contacts_fournisseurs_sans_suppression_truncate`
  - `contacts_fournisseurs_jamais_ecrits_par_un_comptable`
- Ce que font ses déclencheurs : 
  - `contacts_fournisseurs_jamais_ecrits_par_un_comptable` : refuse toute écriture d'un compte d'un cabinet ou d'un expert-comptable déclaré (RG-M18-07).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'contacts_fournisseurs' where not exists (select 1 from pg_constraint c where c.conrelid = 'contacts_fournisseurs'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from contacts_fournisseurs t join users u on u.id = t.cree_par where (u.societe_id <> t.societe_id or u.role_societe = 'expert_comptable');
-- Référence entre lignes
select t.id from contacts_fournisseurs t join fournisseurs r on r.id = t.fournisseur_id where r.societe_id <> t.societe_id;
```
