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

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Tables dérivées et racine
-- evenements_transmission_pdp : sa transmission porte l'établissement
select v.id from evenements_transmission_pdp v left join transmissions_pdp t on t.id = v.transmission_pdp_id where t.id is null;
```
