# `reponses_des_devis`

- Partie : [6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- Niveau : Établissement
- Nom dans le code existant : `reponses_des_devis`
- Migration existante : `database/migrations/2026_10_14_100008_create_reponses_des_devis_table.php`
- État : existe
- Ce qui change : —

## Description

- Ancien nom : `reponses_des_devis`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : ReponseDuDevis · BelongsToEtablissement
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `devis_id` | bigint | non | — |  |
| `lien_du_devis_id` | bigint | non | — | unique |
| `reponse` | varchar(20) | non | — |  |
| `signataire` | varchar(150) | oui | — |  |
| `motif` | varchar(1000) | oui | — |  |
| `reference` | varchar(40) | oui | — |  |
| `debut_avant_la_fin_du_delai` | boolean | oui | — |  |
| `empreinte_du_devis` | char(64) | non | — |  |
| `created_at` | timestamptz | non | — |  |

- Unicités : 
  - (lien_du_devis_id)
  - (etablissement_id, id)
  - (etablissement_id, reference)
- Clés étrangères : 
  - etablissement_id → etablissements (id)
  - (etablissement_id, devis_id) → devis (etablissement_id, id)
  - (etablissement_id, lien_du_devis_id) → liens_des_devis (etablissement_id, id)
- Contraintes : 
  - `reponses_des_devis_reponse` : `(reponse = 'acceptation' AND signataire IS NOT NULL AND motif IS NULL AND reference IS NOT NULL) OR (reponse = 'refus' AND signataire IS NULL AND reference IS NULL AND debut_avant_la_fin_du_delai IS NULL)`
- Déclencheurs : 
  - `reponses_des_devis_ajout_seul_delete`
  - `reponses_des_devis_ajout_seul_truncate`
  - `reponses_des_devis_ajout_seul_update`

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'reponses_des_devis' where not exists (select 1 from pg_constraint c where c.conrelid = 'reponses_des_devis'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from reponses_des_devis t join devis r on r.id = t.devis_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from reponses_des_devis t join liens_des_devis r on r.id = t.lien_du_devis_id where r.etablissement_id <> t.etablissement_id;
```
