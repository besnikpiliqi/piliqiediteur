# `lignes_avoir_fournisseur`

- Partie : [7 · Achats et stock](partie-07-achats-et-stock.md)
- Niveau : Établissement
- Nom dans le code existant : `lignes_avoir_fournisseur`
- Migration existante : `database/migrations/2026_10_07_100004_create_lignes_avoir_fournisseur_table.php`
- État : à changer
- Ce qui change : montants en centimes, taux et remise en centièmes de point ; étude de la partie 19 : nom et code de l'unité recopiés du produit, figés (M19.35)

## Description

- Ancien nom : `lignes_avoir_fournisseur`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : LigneAvoirFournisseur · BelongsToEtablissement
- État : à changer : montants en centimes, taux et remise en centièmes de point ; étude de la partie 19 : nom et code de l'unité recopiés du produit, figés (M19.35)

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `avoir_fournisseur_id` | bigint | non | — |  |
| `ligne_achat_id` | bigint | non | — |  |
| `produit_id` | bigint | non | — |  |
| `description` | varchar(255) | non | — |  |
| `reference` | varchar(60) | oui | — |  |
| `quantite` | integer | non | — |  |
| `unite_nom` | varchar(50) | oui | — | nom de l'unité du produit, recopié à l'enregistrement de la ligne, figé ; vide : « unité » |
| `unite_code` | varchar(3) | oui | — | code de l'unité (BT-130 de la facture électronique), recopié du produit à l'enregistrement de la ligne, figé ; vide : C62 (« unité »), le code d'une ligne de service ou de débours |
| `prix_unitaire_ht` | bigint | non | — | millionièmes d'euro, précision à trancher (voir « Écarts sans décision ») ; était decimal(18,6) |
| `taux_tva` | smallint | non | — | centièmes de point (2000 = 20 %) ; était decimal(5,2) |
| `remise_pourcentage` | smallint | non | 0 | centièmes de point (2000 = 20 %) ; était decimal(5,2) |
| `montant_ht_saisi` | bigint | oui | — | centimes ; était decimal(12,2) |
| `montant_ht` | bigint | non | — | centimes ; était decimal(12,2) |
| `montant_tva` | bigint | non | — | centimes ; était decimal(12,2) |
| `montant_ttc` | bigint | non | — | centimes ; était decimal(12,2) |
| `ordre` | smallint | non | 0 |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : aucune autre que la clé primaire
- Clés étrangères : 
  - etablissement_id → etablissements (id)
  - (etablissement_id, avoir_fournisseur_id) → avoirs_fournisseur (etablissement_id, id) ; en cascade
  - (etablissement_id, ligne_achat_id) → lignes_achat (etablissement_id, id)
  - (etablissement_id, produit_id) → produits (etablissement_id, id)
- Contraintes : 
  - `lignes_avoir_fournisseur_quantite_au_moins_1` : `quantite >= 1`
  - `lignes_avoir_fournisseur_unite_code_lisible` : `unite_code IS NULL OR unite_code IN ('C62', 'H87', 'PR', 'SET', 'DZN', 'XBX', 'XPK', 'XBO', 'XRO', 'XSA')`
- Déclencheurs : aucun

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'lignes_avoir_fournisseur' where not exists (select 1 from pg_constraint c where c.conrelid = 'lignes_avoir_fournisseur'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from lignes_avoir_fournisseur t join avoirs_fournisseur r on r.id = t.avoir_fournisseur_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from lignes_avoir_fournisseur t join lignes_achat r on r.id = t.ligne_achat_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from lignes_avoir_fournisseur t join produits r on r.id = t.produit_id where r.etablissement_id <> t.etablissement_id;
```
