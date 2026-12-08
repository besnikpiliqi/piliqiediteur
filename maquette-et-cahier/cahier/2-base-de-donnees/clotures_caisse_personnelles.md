# `clotures_caisse_personnelles`

- Partie : [6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- Niveau : Établissement
- Nom dans le code existant : `clotures_caisse_personnelles`
- Migration existante : `database/migrations/2026_10_09_100001_create_clotures_caisse_personnelles_table.php`
- État : à changer
- Ce qui change : montants en centimes ; les rachats payés en espèces sortent de la caisse et se comptent à la fermeture (Q4 A)

## Description

- Ancien nom : `clotures_caisse_personnelles`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : ClotureCaissePersonnelle · BelongsToEtablissement
- État : à changer : montants en centimes ; les rachats payés en espèces sortent de la caisse et se comptent à la fermeture (Q4 A)

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `vendeur_id` | bigint | non | — |  |
| `vendeur_nom` | varchar(255) | non | — |  |
| `mode_fermeture` | varchar(20) | non | — |  |
| `fermee_par` | bigint | oui | — |  |
| `fermee_par_nom` | varchar(255) | oui | — |  |
| `periode_debut` | timestamptz | non | — |  |
| `jusqu_au` | timestamptz | non | — |  |
| `cloturee_a` | timestamptz | non | — |  |
| `nombre_ventes` | integer | non | 0 |  |
| `total_ht` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `total_tva` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `total_ttc` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `encaissements` | json | non | — |  |
| `credit_avoir` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `reste_du` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `total_rachats_especes` | bigint | non | 0 | centimes : rachats payés en espèces sortis de cette caisse (Q4 A) |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (etablissement_id, id)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, vendeur_id) → users (societe_id, id)
  - (societe_id, fermee_par) → users (societe_id, id)
- Contraintes : 
  - `ccp_auteur_selon_le_mode` : `(mode_fermeture = 'automatique') = (fermee_par IS NULL)`
  - `clotures_caisse_personnelles_nombre_ventes_au_moins_0` : `nombre_ventes >= 0`
  - `clotures_caisse_personnelles_rachats_especes_positifs` : `total_rachats_especes >= 0`
- Déclencheurs : 
  - `clotures_caisse_personnelles_ajout_seul_delete`
  - `clotures_caisse_personnelles_ajout_seul_truncate`
  - `clotures_caisse_personnelles_ajout_seul_update`
