# `evenements_transmission_pdp`

- Partie : [9 · Facture électronique](partie-09-facture-electronique.md)
- Niveau : Dérivée
- Nom dans le code existant : `evenements_transmission_pdp`
- Migration existante : `database/migrations/2026_10_03_100006_create_evenements_transmission_pdp_table.php`
- État : existe
- Ce qui change : —

## Description

- Ancien nom : `evenements_transmission_pdp`
- Niveau : Dérivée · portée `DERIVEE`
- Modèle et scope : EvenementTransmissionPdp, sans scope (lu par sa transmission)
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `transmission_pdp_id` | bigint | non | — |  |
| `statut` | varchar(20) | non | — |  |
| `charge_utile` | json | oui | — |  |
| `survenu_le` | timestamptz | non | — |  |

- Unicités : aucune autre que la clé primaire
- Clés étrangères : 
  - transmission_pdp_id → transmissions_pdp (id) ; en cascade
- Contraintes : aucune
- Déclencheurs : aucun
