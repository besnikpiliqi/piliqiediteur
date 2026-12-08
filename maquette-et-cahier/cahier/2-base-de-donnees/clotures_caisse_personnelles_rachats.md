# `clotures_caisse_personnelles_rachats`

- Partie : [6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- Niveau : Établissement
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Q4 A (réponse de l'éditeur du 7 décembre 2026)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : aucun : lue par ClotureCaissePersonnelle
- État : nouvelle
- Source : Q4 A (réponse de l'éditeur du 7 décembre 2026)
- Rôle : Le rachat payé en espèces que compte une fermeture de caisse.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `etablissement_id` | bigint | non | — | établissement de la ligne |
| `rachat_id` | bigint | non | — | clé primaire : un rachat sort d'une seule caisse |
| `cloture_caisse_personnelle_id` | bigint | non | — | fermeture qui le compte |

- Unicités : 
  - clé primaire (rachat_id)
- Clés étrangères : 
  - etablissement_id → etablissements (id)
  - (etablissement_id, rachat_id) → rachats (etablissement_id, id)
  - (etablissement_id, cloture_caisse_personnelle_id) → clotures_caisse_personnelles (etablissement_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `clotures_caisse_personnelles_rachats_ajout_seul_delete`
  - `clotures_caisse_personnelles_rachats_ajout_seul_truncate`
  - `clotures_caisse_personnelles_rachats_ajout_seul_update`
  - `clotures_caisse_personnelles_rachats_en_especes`
- clotures_caisse_personnelles_rachats_en_especes : le rachat est payé en espèces et inscrit par le vendeur de la caisse.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'clotures_caisse_personnelles_rachats' where not exists (select 1 from pg_constraint c where c.conrelid = 'clotures_caisse_personnelles_rachats'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.rachat_id from clotures_caisse_personnelles_rachats t join rachats r on r.id = t.rachat_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.rachat_id from clotures_caisse_personnelles_rachats t join clotures_caisse_personnelles r on r.id = t.cloture_caisse_personnelle_id where r.etablissement_id <> t.etablissement_id;
```
