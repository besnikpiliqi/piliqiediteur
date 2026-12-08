# `clotures_caisse`

- Partie : [6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- Niveau : Établissement
- Nom dans le code existant : `clotures_caisse`
- Migration existante : `database/migrations/2026_10_03_000002_create_clotures_caisse_table.php`
- État : à changer
- Ce qui change : totaux en centimes

## Description

- Ancien nom : `clotures_caisse`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : ClotureCaisse · BelongsToEtablissement
- État : à changer : totaux en centimes

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `cree_par` | bigint | oui | — |  |
| `cree_par_nom` | varchar(255) | oui | — |  |
| `numero` | varchar(40) | non | — |  |
| `date_cloture` | date | non | — |  |
| `nombre_ventes` | integer | non | 0 |  |
| `nombre_avoirs` | integer | non | 0 |  |
| `total_ht` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `total_tva` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `total_ttc` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `recapitulatif` | json | non | — |  |
| `derniere_sequence_vente` | bigint | oui | — |  |
| `derniere_sequence_encaissement` | bigint | oui | — |  |
| `cloturee_a` | timestamptz | non | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (etablissement_id, date_cloture)
  - (etablissement_id, numero)
  - (etablissement_id, id)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, cree_par) → users (societe_id, id)
- Contraintes : 
  - `clotures_caisse_nombre_ventes_au_moins_0` : `nombre_ventes >= 0`
  - `clotures_caisse_nombre_avoirs_au_moins_0` : `nombre_avoirs >= 0`
- Déclencheurs : 
  - `clotures_caisse_ajout_seul_delete`
  - `clotures_caisse_ajout_seul_truncate`
  - `clotures_caisse_ajout_seul_update`
  - `clotures_caisse_signee`
