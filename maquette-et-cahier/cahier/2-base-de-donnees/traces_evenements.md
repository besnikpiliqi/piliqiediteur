# `traces_evenements`

- Partie : [6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- Niveau : Établissement
- Nom dans le code existant : `traces_evenements`
- Migration existante : `database/migrations/2026_10_14_100004_create_traces_evenements_table.php`
- État : existe
- Ce qui change : —

## Description

- Ancien nom : `traces_evenements`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : TraceEvenement · BelongsToEtablissement
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `enregistrement_fiscal_id` | bigint | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `ip` | varchar(45) | oui | — |  |
| `agent_utilisateur` | varchar(255) | oui | — |  |
| `expire_le` | timestamptz | non | — |  |
| `created_at` | timestamptz | non | — |  |

- Unicités : 
  - clé primaire (enregistrement_fiscal_id)
- Clés étrangères : 
  - etablissement_id → etablissements (id)
  - (etablissement_id, enregistrement_fiscal_id) → enregistrements_fiscaux (etablissement_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `traces_evenements_effacement_apres_expiration_delete`
  - `traces_evenements_effacement_apres_expiration_truncate`
  - `traces_evenements_effacement_apres_expiration_update`
