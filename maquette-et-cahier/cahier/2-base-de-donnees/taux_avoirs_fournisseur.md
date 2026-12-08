# `taux_avoirs_fournisseur`

- Partie : [7 · Achats et stock](partie-07-achats-et-stock.md)
- Niveau : Établissement
- Nom dans le code existant : `taux_avoirs_fournisseur`
- Migration existante : `database/migrations/2026_10_07_100008_create_taux_avoirs_fournisseur_table.php`
- État : à changer
- Ce qui change : montants en centimes, taux en centièmes de point

## Description

- Ancien nom : `taux_avoirs_fournisseur`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : TauxAvoirFournisseur · BelongsToEtablissement (par EstUnTauxDuFournisseur)
- État : à changer : montants en centimes, taux en centièmes de point

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `avoir_fournisseur_id` | bigint | non | — |  |
| `taux_tva` | smallint | non | — | centièmes de point (2000 = 20 %) ; était decimal(5,2) |
| `base_ht` | bigint | non | — | centimes ; était decimal(12,2) |
| `montant_tva` | bigint | non | — | centimes ; était decimal(12,2) |
| `montant_tva_calcule` | bigint | non | — | centimes ; était decimal(12,2) |
| `montant_tva_saisi` | bigint | oui | — | centimes ; était decimal(12,2) |
| `ecart_confirme_par` | bigint | oui | — |  |
| `ecart_confirme_par_nom` | varchar(255) | oui | — |  |
| `ecart_confirme_le` | timestamptz | oui | — |  |
| `ecart_confirme_empreinte` | char(64) | oui | — |  |
| `ordre` | smallint | non | 0 |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (avoir_fournisseur_id, taux_tva)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, ecart_confirme_par) → users (societe_id, id)
  - (etablissement_id, avoir_fournisseur_id) → avoirs_fournisseur (etablissement_id, id) ; en cascade
- Contraintes : aucune
- Déclencheurs : aucun
