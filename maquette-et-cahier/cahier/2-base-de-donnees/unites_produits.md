# `unites_produits`

- Partie : [7 · Achats et stock](partie-07-achats-et-stock.md)
- Niveau : Établissement
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 19 : les unités de vente des produits et des articles fabriqués, propres à l'établissement, chacune avec son code de la facture électronique, d'une liste fermée d'unités qui se comptent en nombres entiers (M19.34 à M19.36, M19.50 ; Q19.1, option recommandée)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : UniteProduit · BelongsToEtablissement
- État : nouvelle
- Source : étude de la partie 19 (M19.34 à M19.36, M19.50, Q19.1) ; `catalogue.md`, « Catégories et unités »
- Rôle : Les unités de vente et de stock d'un établissement (pièce, carton, bouteille…), chacune avec son code UN/CEFACT que porte la facture électronique ; les quantités restent entières.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne la ligne hors de la base |
| `etablissement_id` | bigint | non | — | établissement de l'unité |
| `nom` | varchar(50) | non | — | nom affiché |
| `nom_normalise` | varchar(50) | non | — | nom sans casse ni accents (sans_casse_ni_accents), pour l'unicité |
| `code_unece` | varchar(3) | non | — | code d'une unité qui se compte en nombres entiers, de la liste des codes d'unité de la norme EN 16931 (recommandations 20 et 21 de l'UN/CEFACT ; BT-130 de la facture électronique) : C62 (unité), H87 (pièce), PR (paire), SET (lot), DZN (douzaine), XBX (boîte), XPK (paquet), XBO (bouteille), XRO (rouleau), XSA (sac) ; aucune unité de poids, de volume, de longueur ou de surface, les quantités de PILIQI étant toujours entières (`ecrans.md`) |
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
  - `unites_produits_nom_ecrit` : `nom ~ '\S'`
  - `unites_produits_code_unece_lisible` : `code_unece IN ('C62', 'H87', 'PR', 'SET', 'DZN', 'XBX', 'XPK', 'XBO', 'XRO', 'XSA')`
- Déclencheurs : 
  - `unites_produits_sans_suppression_delete`
  - `unites_produits_sans_suppression_truncate`
  - `unites_produits_code_garde_par_ses_lignes`
- Ce que font ses déclencheurs : 
  - `unites_produits_code_garde_par_ses_lignes` : refuse de changer code_unece d'une unité qu'un produit porte : une autre unité se crée et se choisit, chaque ligne de vente et d'achat déjà enregistrée gardant l'unité qu'elle a recopiée.
- produits les vise par (etablissement_id, unite_id) → unites_produits (etablissement_id, id) ; l'unité d'un article fabriqué s'ajoute à sa table quand elle s'écrit ; un produit sans unité porte le code C62 (« unité ») dans la facture électronique.
- Chaque ligne de vente et d'achat (lignes_devis, lignes_facture, lignes_avoir, lignes_achat, lignes_avoir_fournisseur) recopie le nom et le code de l'unité de son produit à son enregistrement, figés : un changement d'unité ne touche aucun document enregistré (M19.35) ; une ligne d'un service porte C62.
- La gèrent qui crée et modifie les produits ; sa création est protégée par l'unicité de son nom dans l'établissement, son archivage par son état ; la création, le renommage et l'archivage s'inscrivent au journal d'audit de la société.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'unites_produits' where not exists (select 1 from pg_constraint c where c.conrelid = 'unites_produits'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
```
