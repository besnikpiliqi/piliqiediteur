# `clotures_caisse_personnelles_factures`

- Partie : [6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- Niveau : Établissement
- Nom dans le code existant : `clotures_caisse_personnelles_factures`
- Migration existante : `database/migrations/2026_10_09_100001_create_clotures_caisse_personnelles_table.php`
- État : existe
- Ce qui change : —

## Description

- Ancien nom : `clotures_caisse_personnelles_factures`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : aucun : lue par ClotureCaissePersonnelle
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `etablissement_id` | bigint | non | — |  |
| `facture_id` | bigint | non | — | clé primaire |
| `cloture_caisse_personnelle_id` | bigint | non | — |  |

- Unicités : 
  - clé primaire (facture_id)
- Clés étrangères : 
  - etablissement_id → etablissements (id)
  - (etablissement_id, facture_id) → factures (etablissement_id, id)
  - (etablissement_id, cloture_caisse_personnelle_id) → clotures_caisse_personnelles (etablissement_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `clotures_caisse_personnelles_factures_ajout_seul_delete`
  - `clotures_caisse_personnelles_factures_ajout_seul_truncate`
  - `clotures_caisse_personnelles_factures_ajout_seul_update`
