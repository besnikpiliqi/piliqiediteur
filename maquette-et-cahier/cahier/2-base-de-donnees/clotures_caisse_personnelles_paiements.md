# `clotures_caisse_personnelles_paiements`

- Partie : [6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- Niveau : Établissement
- Nom dans le code existant : `clotures_caisse_personnelles_paiements`
- Migration existante : `database/migrations/2026_10_09_100001_create_clotures_caisse_personnelles_table.php`
- État : à changer
- Ce qui change : un paiement en ligne et sa contre-passation n'y ont jamais de ligne (G2)

## Description

- Ancien nom : `clotures_caisse_personnelles_paiements`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : aucun : lue par ClotureCaissePersonnelle
- État : à changer : un paiement en ligne et sa contre-passation n'y ont jamais de ligne (G2)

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
- Un paiement en ligne et sa contre-passation, enregistrés par PILIQI sans vendeur, n'entrent dans aucune caisse personnelle, seulement dans la clôture du jour de l'établissement, mode « Paiement en ligne » (G2, `caisse-et-clotures.md`) : la fermeture de caisse ne les lit pas, et le contrôle de la nuit le vérifie.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'clotures_caisse_personnelles_paiements' where not exists (select 1 from pg_constraint c where c.conrelid = 'clotures_caisse_personnelles_paiements'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.paiement_id from clotures_caisse_personnelles_paiements t join paiements r on r.id = t.paiement_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.paiement_id from clotures_caisse_personnelles_paiements t join clotures_caisse_personnelles r on r.id = t.cloture_caisse_personnelle_id where r.etablissement_id <> t.etablissement_id;
-- Paiement en ligne, ou sa contre-passation, dans une caisse personnelle (G2)
select t.paiement_id from clotures_caisse_personnelles_paiements t join paiements p on p.id = t.paiement_id where p.mode_paiement = 'paiement_en_ligne';
```
