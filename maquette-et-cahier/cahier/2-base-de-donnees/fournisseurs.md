# `fournisseurs`

- Partie : [5 · Clients, produits, services, fournisseurs](partie-05-clients-produits-fournisseurs.md)
- Niveau : Société
- Nom dans le code existant : `fournisseurs`
- Migration existante : `database/migrations/2026_10_02_200002_create_fournisseurs_table.php`
- État : à changer
- Ce qui change : la garde des établissements ouverts à l'expert-comptable disparaît ; fournisseurs_jamais_ecrits_par_un_comptable refuse toute écriture d'un compte d'un cabinet ou d'un expert-comptable déclaré (RG-M18-07) ; étude de la partie 20 : un contact (nom et fonction), effacé trois ans après l'archivage (D3, Q20.3 a, M20.45)
- Voir aussi : [Du livre au stock : facture d'achat, lot et produit](partie-08-livre-de-police.md) ; [Revue des tables qui ouvraient les établissements au cabinet et à l'expert-comptable](partie-03-cabinet-et-dossiers.md)

## Description

- Ancien nom : `fournisseurs`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : Fournisseur · BelongsToSociete
- État : à changer : la garde des établissements ouverts à l'expert-comptable disparaît ; fournisseurs_jamais_ecrits_par_un_comptable refuse toute écriture d'un compte d'un cabinet ou d'un expert-comptable déclaré (RG-M18-07) ; étude de la partie 20 : un contact (nom et fonction), effacé trois ans après l'archivage (D3, Q20.3 a, M20.45)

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
| `contact_nom` | varchar(100) | oui | — | nom du contact chez le fournisseur ; effacé trois ans après l'archivage de la fiche (R322) |
| `contact_fonction` | varchar(100) | oui | — | fonction du contact ; effacée avec son nom |
| `contact_efface_le` | timestamptz | oui | — | instant de l'effacement du contact par la tâche de nuit, filtrée par société |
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
- Contraintes : 
  - `fournisseurs_contact_efface` : `contact_efface_le IS NULL OR (contact_nom IS NULL AND contact_fonction IS NULL)` (un contact saisi après un effacement remet `contact_efface_le` à nul)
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
- Étude de la partie 20 : le contact est une donnée personnelle (R322) ; son changement s'inscrit au journal d'audit sans sa valeur. Le compte bancaire de la fiche est dans `rib_fournisseurs`, ses documents (RIB reçu, attestation, conditions générales, catalogue) dans `pieces_jointes_fournisseurs` ; `contacts_fournisseurs` et `contacts_clients` du plan à 26 modules ne se créent pas (C20.2). La table n'a pas de colonne `uuid`, alors que l'espace de la société désigne une fiche dans ses gestes (compte bancaire, documents) : écart de la partie 5, signalé sans être corrigé ici.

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
