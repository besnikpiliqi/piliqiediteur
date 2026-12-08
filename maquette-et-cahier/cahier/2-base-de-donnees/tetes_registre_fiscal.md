# `tetes_registre_fiscal`

- Partie : [6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- Niveau : Établissement
- Nom dans le code existant : `tetes_registre_fiscal`
- Migration existante : `database/migrations/2026_10_14_100001_create_tetes_registre_fiscal_table.php`
- État : existe
- Ce qui change : —

## Description

- Ancien nom : `tetes_registre_fiscal`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : TeteRegistreFiscal · BelongsToEtablissement
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — | unique |
| `dernier_horodatage` | timestamptz | oui | — |  |
| `chaines` | json | oui | — |  |
| `version_module` | varchar(10) | oui | — |  |
| `cle_id` | char(64) | oui | — |  |
| `derniere_journee_cloturee` | date | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (etablissement_id)
- Clés étrangères : 
  - etablissement_id → etablissements (id)
- Contraintes : aucune
- Déclencheurs : aucun
