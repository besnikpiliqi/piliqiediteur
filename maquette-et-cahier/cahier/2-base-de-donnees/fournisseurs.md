# `fournisseurs`

- Partie : [5 · Clients, produits, services, fournisseurs](partie-05-clients-produits-fournisseurs.md)
- Niveau : Société
- Nom dans le code existant : `fournisseurs`
- Migration existante : `database/migrations/2026_10_02_200002_create_fournisseurs_table.php`
- État : à changer
- Ce qui change : la garde des établissements ouverts à l'expert-comptable disparaît ; fournisseurs_jamais_ecrits_par_un_comptable refuse toute écriture d'un compte d'un cabinet ou d'un expert-comptable déclaré (RG-M18-07)
- Voir aussi : [Du livre au stock : facture d'achat, lot et produit](partie-08-livre-de-police.md) ; [Revue des tables qui ouvraient les établissements au cabinet et à l'expert-comptable](partie-03-cabinet-et-dossiers.md)

## Description

- Ancien nom : `fournisseurs`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : Fournisseur · BelongsToSociete
- État : à changer : la garde des établissements ouverts à l'expert-comptable disparaît ; fournisseurs_jamais_ecrits_par_un_comptable refuse toute écriture d'un compte d'un cabinet ou d'un expert-comptable déclaré (RG-M18-07)

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — |  |
| `nom` | varchar(150) | non | — |  |
| `siret` | varchar(14) | oui | — |  |
| `numero_tva` | varchar(20) | oui | — |  |
| `adresse` | varchar(255) | oui | — |  |
| `complement_adresse` | varchar(255) | oui | — |  |
| `code_postal` | varchar(10) | oui | — |  |
| `ville` | varchar(100) | oui | — |  |
| `pays` | varchar(2) | non | FR |  |
| `telephone` | varchar(30) | oui | — |  |
| `email` | varchar(150) | oui | — |  |
| `cree_par` | bigint | oui | — |  |
| `cree_par_nom` | varchar(255) | oui | — |  |
| `cree_dans_etablissement_id` | bigint | oui | — |  |
| `modifie_par` | bigint | oui | — |  |
| `modifie_par_nom` | varchar(255) | oui | — |  |
| `modifie_dans_etablissement_id` | bigint | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |
| `deleted_at` | timestamptz | oui | — | archivage |

- Unicités : 
  - (societe_id, siret)
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, cree_par) → users (societe_id, id)
  - (societe_id, modifie_par) → users (societe_id, id)
  - (societe_id, cree_dans_etablissement_id) → etablissements (societe_id, id)
  - (societe_id, modifie_dans_etablissement_id) → etablissements (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `fournisseurs_archives_par_la_societe`
  - `fournisseurs_created_at_figee`
  - `fournisseurs_cree_dans_etablissement_id_figee`
  - `fournisseurs_cree_par_figee`
  - `fournisseurs_cree_par_nom_figee`
  - `fournisseurs_ecrits_hors_d_un_etablissement`
  - `fournisseurs_sans_suppression_delete`
  - `fournisseurs_sans_suppression_truncate`
  - `fournisseurs_societe_id_figee`
  - `fournisseurs_jamais_ecrits_par_un_comptable`
- Le cabinet n'ouvre pas la liste des fournisseurs ; un nom n'apparaît que tel qu'il est écrit sur la pièce (RG-M18-07).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'fournisseurs' where not exists (select 1 from pg_constraint c where c.conrelid = 'fournisseurs'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from fournisseurs t join users u on u.id = t.cree_par where (u.societe_id <> t.societe_id or u.role_societe = 'expert_comptable');
-- Compte cité
select t.id from fournisseurs t join users u on u.id = t.modifie_par where (u.societe_id <> t.societe_id or u.role_societe = 'expert_comptable');
-- Établissement dans la société de la ligne
select t.id from fournisseurs t join etablissements r on r.id = t.cree_dans_etablissement_id where r.societe_id <> t.societe_id;
-- Établissement dans la société de la ligne
select t.id from fournisseurs t join etablissements r on r.id = t.modifie_dans_etablissement_id where r.societe_id <> t.societe_id;
```
