# `categories_produits`

- Partie : [7 · Achats et stock](partie-07-achats-et-stock.md)
- Niveau : Établissement
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Étape 7 (stock avancé, L78) ; module 19 de la maquette : catégories des produits et des services, propres à l'établissement

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : CategorieProduit · BelongsToEtablissement
- État : nouvelle
- Source : Étape 7 (stock avancé, L78) ; module 19 de la maquette : catégories des produits et des services, propres à l'établissement
- Rôle : Les catégories des produits et des services d'un établissement ; une catégorie ne se supprime pas, elle s'archive.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne la ligne hors de la base |
| `etablissement_id` | bigint | non | — | établissement de la ligne |
| `nom` | varchar(100) | non | — | nom affiché |
| `nom_normalise` | varchar(100) | non | — | nom sans casse ni accents (sans_casse_ni_accents), pour l'unicité |
| `archivee_le` | timestamptz | oui | — | instant de l'archivage |
| `created_at` | timestamptz | non | — | instant de l'inscription |
| `updated_at` | timestamptz | oui | — | instant de la dernière modification |

- Unicités : 
  - (uuid)
  - (etablissement_id, id)
  - (etablissement_id, nom_normalise)
- Clés étrangères : 
  - etablissement_id → etablissements (id)
- Contraintes : 
  - `categories_produits_nom_ecrit` : `nom ~ '\S'`
- Déclencheurs : 
  - `categories_produits_sans_suppression_delete`
  - `categories_produits_sans_suppression_truncate`
- produits reçoit categorie_id, clé (etablissement_id, categorie_id) → categories_produits (etablissement_id, id), au nettoyage du module 19 ; une catégorie archivée reste sur ses produits et ne se choisit plus.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'categories_produits' where not exists (select 1 from pg_constraint c where c.conrelid = 'categories_produits'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
```
