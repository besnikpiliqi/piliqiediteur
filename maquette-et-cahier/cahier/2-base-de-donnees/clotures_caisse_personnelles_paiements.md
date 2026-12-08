# `clotures_caisse_personnelles_paiements`

- Partie : [6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- Niveau : Établissement
- Nom dans le code existant : `clotures_caisse_personnelles_paiements`
- Migration existante : `database/migrations/2026_10_09_100001_create_clotures_caisse_personnelles_table.php`
- État : existe
- Ce qui change : —

## Description

- Ancien nom : `clotures_caisse_personnelles_paiements`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : aucun : lue par ClotureCaissePersonnelle
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `etablissement_id` | bigint | non | — |  |
| `paiement_id` | bigint | non | — | clé primaire |
| `cloture_caisse_personnelle_id` | bigint | non | — |  |

- Unicités : 
  - clé primaire (paiement_id)
- Clés étrangères : 
  - etablissement_id → etablissements (id)
  - (etablissement_id, paiement_id) → paiements (etablissement_id, id)
  - (etablissement_id, cloture_caisse_personnelle_id) → clotures_caisse_personnelles (etablissement_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `clotures_caisse_personnelles_paiements_ajout_seul_delete`
  - `clotures_caisse_personnelles_paiements_ajout_seul_truncate`
  - `clotures_caisse_personnelles_paiements_ajout_seul_update`

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'clotures_caisse_personnelles_paiements' where not exists (select 1 from pg_constraint c where c.conrelid = 'clotures_caisse_personnelles_paiements'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.paiement_id from clotures_caisse_personnelles_paiements t join paiements r on r.id = t.paiement_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.paiement_id from clotures_caisse_personnelles_paiements t join clotures_caisse_personnelles r on r.id = t.cloture_caisse_personnelle_id where r.etablissement_id <> t.etablissement_id;
```
