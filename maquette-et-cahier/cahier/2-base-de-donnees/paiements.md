# `paiements`

- Partie : [6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- Niveau : Établissement
- Nom dans le code existant : `paiements`
- Migration existante : `database/migrations/2026_10_04_100001_create_paiements_table.php`
- État : à changer
- Ce qui change : montant en centimes

## Description

- Ancien nom : `paiements`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : Paiement · BelongsToEtablissement
- État : à changer : montant en centimes
- Étude : à revoir après l'étude des points de loi S10 à S26

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `client_id` | bigint | non | — |  |
| `mode_paiement` | varchar(20) | non | — |  |
| `montant` | bigint | non | — | centimes ; était decimal(12,2) |
| `reference` | varchar(100) | oui | — |  |
| `notes` | text | oui | — |  |
| `recu_le` | date | non | — |  |
| `cree_par` | bigint | oui | — |  |
| `cree_par_nom` | varchar(255) | oui | — |  |
| `contre_passe_paiement_id` | bigint | oui | — | unique |
| `recu_paiement_id` | bigint | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (contre_passe_paiement_id)
  - (etablissement_id, id)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, cree_par) → users (societe_id, id)
  - (etablissement_id, client_id) → clients (etablissement_id, id)
  - (etablissement_id, contre_passe_paiement_id) → paiements (etablissement_id, id)
  - (etablissement_id, recu_paiement_id) → recus_paiement (etablissement_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `garde_vente_paiements`
  - `paiements_ajout_seul_delete`
  - `paiements_ajout_seul_truncate`
  - `paiements_ajout_seul_update`
- Les acomptes reçus avant la facture (S20) sont à revoir après l'étude des points de loi ; aucune table ne les porte aujourd'hui.
