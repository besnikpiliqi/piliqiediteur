# `lignes_avoir_fournisseur`

- Partie : [7 · Achats et stock](partie-07-achats-et-stock.md)
- Niveau : Établissement
- Nom dans le code existant : `lignes_avoir_fournisseur`
- Migration existante : `database/migrations/2026_10_07_100004_create_lignes_avoir_fournisseur_table.php`
- État : à changer
- Ce qui change : montants en centimes, taux et remise en centièmes de point

## Description

- Ancien nom : `lignes_avoir_fournisseur`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : LigneAvoirFournisseur · BelongsToEtablissement
- État : à changer : montants en centimes, taux et remise en centièmes de point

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
- Déclencheurs : aucun
