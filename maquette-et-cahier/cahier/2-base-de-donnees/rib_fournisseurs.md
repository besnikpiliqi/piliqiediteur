# `rib_fournisseurs`

- Partie : [5 · Clients, produits, services, fournisseurs](partie-05-clients-produits-fournisseurs.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Étape 8 (L79) ; module 20 de la maquette : coordonnées bancaires d'un fournisseur, dans la société, chaque changement gardé

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : RibFournisseur · BelongsToSociete
- État : nouvelle
- Source : Étape 8 (L79) ; module 20 de la maquette : coordonnées bancaires d'un fournisseur, dans la société, chaque changement gardé
- Rôle : Les coordonnées bancaires d'un fournisseur de la société : une ligne en cours par fournisseur, chaque changement une nouvelle ligne qui remplace la précédente, au journal d'audit avec sa valeur avant et après (S111).

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne la ligne hors de la base |
| `societe_id` | bigint | non | — | société de la ligne |
| `fournisseur_id` | bigint | non | — | fournisseur des coordonnées |
| `titulaire` | varchar(150) | non | — | titulaire du compte, tel qu'écrit sur le RIB |
| `iban` | varchar(34) | non | — | sans espace, en majuscules ; clé contrôlée (ISO 13616) |
| `bic` | varchar(11) | oui | — |  |
| `piece_jointe_fournisseur_id` | bigint | oui | — | RIB déposé en pièce jointe |
| `remplacee_le` | timestamptz | oui | — | instant où une nouvelle ligne la remplace |
| `remplacee_par` | bigint | oui | — | compte qui la remplace |
| `cree_par` | bigint | non | — | compte qui écrit les coordonnées |
| `cree_par_nom` | varchar(255) | non | — | nom du compte, figé au moment de l'acte |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (uuid)
  - (societe_id, id)
  - rib_fournisseurs_un_en_cours : (fournisseur_id) où remplacee_le IS NULL
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, fournisseur_id) → fournisseurs (societe_id, id)
  - (societe_id, piece_jointe_fournisseur_id) → pieces_jointes_fournisseurs (societe_id, id)
  - (societe_id, remplacee_par) → users (societe_id, id)
  - (societe_id, cree_par) → users (societe_id, id)
- Contraintes : 
  - `rib_fournisseurs_iban_lisible` : `iban ~ '^[A-Z]{2}[0-9]{2}[A-Z0-9]{11,30}$'`
  - `rib_fournisseurs_bic_lisible` : `bic IS NULL OR bic ~ '^[A-Z]{6}[A-Z0-9]{2}([A-Z0-9]{3})?$'`
  - `rib_fournisseurs_remplacement_complet` : `(remplacee_le IS NULL) = (remplacee_par IS NULL)`
  - `rib_fournisseurs_titulaire_ecrit` : `titulaire ~ '\S'`
- Déclencheurs : 
  - `rib_fournisseurs_sans_suppression_delete`
  - `rib_fournisseurs_sans_suppression_truncate`
  - `rib_fournisseurs_remplacee_le_figee`
  - `rib_fournisseurs_seul_le_remplacement`
  - `rib_fournisseurs_cle_iban_juste`
  - `rib_fournisseurs_jamais_ecrits_par_un_comptable`
- Ce que font ses déclencheurs : 
  - `rib_fournisseurs_seul_le_remplacement` : refuse toute modification hors la pose unique de remplacee_le et remplacee_par : un changement d'IBAN est une nouvelle ligne.
  - `rib_fournisseurs_cle_iban_juste` : refuse un IBAN dont le pays n'est pas un code ISO 3166 de la liste SEPA ou dont la clé est fausse (reste de la division par 97 du nombre formé différent de 1, ISO 13616).
  - `rib_fournisseurs_jamais_ecrits_par_un_comptable` : refuse toute écriture d'un compte d'un cabinet ou d'un expert-comptable déclaré (RG-M18-07).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'rib_fournisseurs' where not exists (select 1 from pg_constraint c where c.conrelid = 'rib_fournisseurs'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from rib_fournisseurs t join users u on u.id = t.remplacee_par where (u.societe_id <> t.societe_id or u.role_societe = 'expert_comptable');
-- Compte cité
select t.id from rib_fournisseurs t join users u on u.id = t.cree_par where (u.societe_id <> t.societe_id or u.role_societe = 'expert_comptable');
-- Référence entre lignes
select t.id from rib_fournisseurs t join fournisseurs r on r.id = t.fournisseur_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from rib_fournisseurs t join pieces_jointes_fournisseurs r on r.id = t.piece_jointe_fournisseur_id where r.societe_id <> t.societe_id;
```
