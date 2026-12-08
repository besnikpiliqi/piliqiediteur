# `avoirs`

- Partie : [6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- Niveau : Établissement
- Nom dans le code existant : `avoirs`
- Migration existante : `database/migrations/2026_10_05_100001_create_avoirs_table.php`
- État : à changer
- Ce qui change : totaux en centimes

## Description

- Ancien nom : `avoirs`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : Avoir · BelongsToEtablissement
- État : à changer : totaux en centimes

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `client_id` | bigint | non | — |  |
| `type_client` | varchar(20) | non | — |  |
| `franchise_en_base` | boolean | non | false |  |
| `nature_operation` | varchar(40) | non | vente_france |  |
| `motif_regularisation` | varchar(30) | oui | — |  |
| `client_nom` | varchar(150) | oui | — |  |
| `client_adresse` | varchar(255) | oui | — |  |
| `client_complement_adresse` | varchar(255) | oui | — |  |
| `client_code_postal` | varchar(10) | oui | — |  |
| `client_ville` | varchar(100) | oui | — |  |
| `client_pays` | varchar(2) | oui | — |  |
| `client_siren` | varchar(9) | oui | — |  |
| `client_siret` | varchar(14) | oui | — |  |
| `client_numero_tva` | varchar(20) | oui | — |  |
| `client_identifiant_etranger` | varchar(50) | oui | — |  |
| `client_etabli_en_france` | boolean | oui | — |  |
| `cloture_caisse_id` | bigint | oui | — |  |
| `cree_par` | bigint | oui | — |  |
| `cree_par_nom` | varchar(255) | oui | — |  |
| `numero` | varchar(40) | oui | — |  |
| `statut` | varchar(20) | non | brouillon |  |
| `date_emission` | timestamptz | oui | — |  |
| `devise` | varchar(3) | non | EUR |  |
| `motif` | text | oui | — |  |
| `total_ht` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `total_tva` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `total_ttc` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (etablissement_id, numero)
  - (etablissement_id, id)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, cree_par) → users (societe_id, id)
  - (etablissement_id, client_id) → clients (etablissement_id, id)
  - (etablissement_id, cloture_caisse_id) → clotures_caisse (etablissement_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `avoirs_cloture_caisse_id_figee`
  - `garde_documents_emis_avoirs`
