# `unites_produits`

- Partie : [7 · Achats et stock](partie-07-achats-et-stock.md)
- Niveau : Établissement
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Étape 7 (stock avancé, L78) ; module 19 de la maquette : unités des produits, propres à l'établissement, avec leur code de la facture électronique

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : UniteProduit · BelongsToEtablissement
- État : nouvelle
- Source : Étape 7 (stock avancé, L78) ; module 19 de la maquette : unités des produits, propres à l'établissement, avec leur code de la facture électronique
- Rôle : Les unités de vente et de stock d'un établissement (pièce, carton, bouteille…), chacune avec son code UN/CEFACT que porte la facture électronique ; les quantités restent entières.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne la ligne hors de la base |
| `etablissement_id` | bigint | non | — | établissement de la ligne |
| `nom` | varchar(50) | non | — | nom affiché |
| `nom_normalise` | varchar(50) | non | — | nom sans casse ni accents, pour l'unicité |
| `code_unece` | varchar(3) | non | — | code d'une unité qui se compte en nombres entiers, de la liste des codes d'unité de la norme EN 16931 (recommandations 20 et 21 de l'UN/CEFACT ; BT-130 de la facture électronique) : C62 (unité), H87 (pièce), PR (paire), SET (lot), DZN (douzaine), XBX (boîte), XPK (paquet), XBO (bouteille), XRO (rouleau), XSA (sac) ; aucune unité de poids, de volume, de longueur ou de surface, les quantités de PILIQI étant toujours entières (`ecrans.md`) |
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
  - `unites_produits_nom_ecrit` : `nom ~ '\S'`
  - `unites_produits_code_unece_lisible` : `code_unece IN ('C62', 'H87', 'PR', 'SET', 'DZN', 'XBX', 'XPK', 'XBO', 'XRO', 'XSA')`
- Déclencheurs : 
  - `unites_produits_sans_suppression_delete`
  - `unites_produits_sans_suppression_truncate`
- produits reçoit unite_id, clé (etablissement_id, unite_id) → unites_produits (etablissement_id, id), au nettoyage du module 19 ; un produit sans unité porte le code C62 (« unité ») dans la facture électronique.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'unites_produits' where not exists (select 1 from pg_constraint c where c.conrelid = 'unites_produits'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
```
