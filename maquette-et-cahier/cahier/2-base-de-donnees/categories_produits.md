# `categories_produits`

- Partie : [7 · Achats et stock](partie-07-achats-et-stock.md)
- Niveau : Établissement
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 19 : les catégories des produits, des services et des articles fabriqués, propres à l'établissement, archivées et jamais supprimées (M19.33, M19.36, M19.50)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : CategorieProduit · BelongsToEtablissement
- État : nouvelle
- Source : étude de la partie 19 (M19.33, M19.36, M19.50) ; `catalogue.md`, « Catégories et unités »
- Rôle : Les catégories d'un établissement, pour ses produits, ses services et ses articles fabriqués ; elles filtrent les listes, regroupent l'état du stock et bornent un comptage partiel ; une catégorie ne se supprime pas, elle s'archive.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne la ligne hors de la base |
| `etablissement_id` | bigint | non | — | établissement de la catégorie |
| `nom` | varchar(100) | non | — | nom affiché |
| `nom_normalise` | varchar(100) | non | — | nom sans casse ni accents (sans_casse_ni_accents), pour l'unicité |
| `archivee_le` | timestamptz | oui | — | instant de l'archivage : elle reste sur ses fiches et ne se choisit plus |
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
- produits, services et fiches_stock la visent par (etablissement_id, categorie_id) → categories_produits (etablissement_id, id) ; la catégorie d'un article fabriqué s'ajoute à sa table quand elle s'écrit ; une catégorie archivée reste sur ses fiches et ne se choisit plus (`produits_categorie_et_unite_choisissables`, `services_categorie_choisissable`, `fiches_stock_categorie_choisissable`).
- La gèrent qui crée et modifie les fiches qu'elle classe ; sa création est protégée par l'unicité de son nom dans l'établissement, son archivage par son état ; la création, le renommage et l'archivage s'inscrivent au journal d'audit de la société.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'categories_produits' where not exists (select 1 from pg_constraint c where c.conrelid = 'categories_produits'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
```
