# `lignes_avoir`

- Partie : [6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- Niveau : Établissement
- Nom dans le code existant : `lignes_avoir`
- Migration existante : `database/migrations/2026_10_05_100002_create_lignes_avoir_table.php`
- État : à changer
- Ce qui change : montants en centimes, taux et remise en centièmes de point ; un avoir rend la marge de sa ligne (S10) ; étude de la partie 19 : nom et code de l'unité recopiés du produit, figés (M19.35)

## Description

- Ancien nom : `lignes_avoir`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : LigneAvoir · BelongsToEtablissement
- État : à changer : montants en centimes, taux et remise en centièmes de point ; un avoir rend la marge de sa ligne (S10) ; étude de la partie 19 : nom et code de l'unité recopiés du produit, figés (M19.35)
- Étude : à revoir après l'étude des points de loi S10 à S26

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `avoir_id` | bigint | non | — |  |
| `ligne_facture_id` | bigint | oui | — |  |
| `produit_id` | bigint | oui | — |  |
| `nature` | varchar(10) | non | — |  |
| `description` | varchar(255) | non | — |  |
| `reference` | varchar(60) | oui | — |  |
| `quantite` | integer | non | — |  |
| `unite_nom` | varchar(50) | oui | — | nom de l'unité du produit, recopié à l'enregistrement de la ligne, figé ; vide : « unité » |
| `unite_code` | varchar(3) | oui | — | code de l'unité (BT-130 de la facture électronique), recopié du produit à l'enregistrement de la ligne, figé ; vide : C62 (« unité »), le code d'une ligne de service ou de débours |
| `prix_unitaire_ht` | bigint | non | — | millionièmes d'euro, précision à trancher (voir « Écarts sans décision ») ; était decimal(18,6) |
| `prix_unitaire_ttc` | bigint | non | — | centimes ; était decimal(12,2) |
| `taux_tva` | smallint | non | — | centièmes de point (2000 = 20 %) ; était decimal(5,2) |
| `taux_tva_du_prix` | smallint | non | — | centièmes de point (2000 = 20 %) ; était decimal(5,2) |
| `remise_pourcentage` | smallint | non | 0 | centièmes de point (2000 = 20 %) ; était decimal(5,2) |
| `montant_ht` | bigint | non | — | centimes ; était decimal(12,2) |
| `montant_tva` | bigint | non | — | centimes ; était decimal(12,2) |
| `montant_ttc` | bigint | non | — | centimes ; était decimal(12,2) |
| `regime_tva` | varchar(10) | non | normal | normal ou marge, repris de la ligne de facture |
| `prix_achat_objet` | bigint | oui | — | centimes, repris de la ligne de facture |
| `montant_marge` | bigint | oui | — | centimes : la marge que l'avoir rend |
| `ordre` | smallint | non | 0 |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : aucune autre que la clé primaire
- Clés étrangères : 
  - etablissement_id → etablissements (id)
  - (etablissement_id, avoir_id) → avoirs (etablissement_id, id) ; en cascade
  - (etablissement_id, ligne_facture_id) → lignes_facture (etablissement_id, id)
  - (etablissement_id, produit_id) → produits (etablissement_id, id)
- Contraintes : 
  - `lignes_avoir_quantite_au_moins_1` : `quantite >= 1`
  - `lignes_avoir_regime_connu` : `regime_tva IN ('normal', 'marge')`
  - `lignes_avoir_marge_d_un_objet` : `(regime_tva = 'marge') = (prix_achat_objet IS NOT NULL AND montant_marge IS NOT NULL)`
  - `lignes_avoir_unite_code_lisible` : `unite_code IS NULL OR unite_code IN ('C62', 'H87', 'PR', 'SET', 'DZN', 'XBX', 'XPK', 'XBO', 'XRO', 'XSA')`
- Déclencheurs : 
  - `garde_documents_emis_lignes_avoir`

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'lignes_avoir' where not exists (select 1 from pg_constraint c where c.conrelid = 'lignes_avoir'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from lignes_avoir t join avoirs r on r.id = t.avoir_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from lignes_avoir t join lignes_facture r on r.id = t.ligne_facture_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from lignes_avoir t join produits r on r.id = t.produit_id where r.etablissement_id <> t.etablissement_id;
```
