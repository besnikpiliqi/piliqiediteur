# `lignes_achat`

- Partie : [7 · Achats et stock](partie-07-achats-et-stock.md)
- Niveau : Établissement
- Nom dans le code existant : `lignes_achat`
- Migration existante : `database/migrations/2026_10_07_100002_create_lignes_achat_table.php`
- État : à changer
- Ce qui change : montants en centimes, taux et remise en centièmes de point ; une ligne est un produit, un lot d'occasion ou un objet du livre (cahier, partie 4 du 6 décembre 2026) ; étude de la partie 19 : nom et code de l'unité recopiés du produit, figés (M19.35)
- Voir aussi : [Du livre au stock : facture d'achat, lot et produit](partie-08-livre-de-police.md)

## Description

- Ancien nom : `lignes_achat`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : LigneAchat · BelongsToEtablissement
- État : à changer : montants en centimes, taux et remise en centièmes de point ; une ligne est un produit, un lot d'occasion ou un objet du livre (cahier, partie 4 du 6 décembre 2026) ; étude de la partie 19 : nom et code de l'unité recopiés du produit, figés (M19.35)

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `facture_achat_id` | bigint | non | — |  |
| `produit_id` | bigint | oui | — |  |
| `nouveau_produit` | json | oui | — |  |
| `type` | varchar(20) | non | produit | produit, lot_occasion ou objet_occasion |
| `objet_rachete_id` | bigint | oui | — | objet inscrit au livre, pour une ligne objet_occasion |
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

- Unicités : 
  - (etablissement_id, id)
  - (objet_rachete_id)
- Clés étrangères : 
  - etablissement_id → etablissements (id)
  - (etablissement_id, facture_achat_id) → factures_achat (etablissement_id, id) ; en cascade
  - (etablissement_id, produit_id) → produits (etablissement_id, id)
  - (etablissement_id, objet_rachete_id) → objets_rachetes (etablissement_id, id)
- Contraintes : 
  - `lignes_achat_quantite_au_moins_1` : `quantite >= 1`
  - `lignes_achat_type_connu` : `type IN ('produit', 'lot_occasion', 'objet_occasion')`
  - `lignes_achat_lot` : `type <> 'lot_occasion' OR (quantite = 1 AND produit_id IS NULL AND reference IS NULL AND nouveau_produit IS NULL)`
  - `lignes_achat_objet` : `(type = 'objet_occasion') = (objet_rachete_id IS NOT NULL) AND (type <> 'objet_occasion' OR taux_tva = 0)`
  - `lignes_achat_unite_code_lisible` : `unite_code IS NULL OR unite_code IN ('C62', 'H87', 'PR', 'SET', 'DZN', 'XBX', 'XPK', 'XBO', 'XRO', 'XSA')`
- Déclencheurs : 
  - `lignes_achat_stock_coherent`
- Seule une ligne produit fait entrer du stock à la validation ; l'objet d'occasion entre une fois, par son inscription au livre (RG-OCC-01).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'lignes_achat' where not exists (select 1 from pg_constraint c where c.conrelid = 'lignes_achat'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from lignes_achat t join factures_achat r on r.id = t.facture_achat_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from lignes_achat t join produits r on r.id = t.produit_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from lignes_achat t join objets_rachetes r on r.id = t.objet_rachete_id where r.etablissement_id <> t.etablissement_id;
```
