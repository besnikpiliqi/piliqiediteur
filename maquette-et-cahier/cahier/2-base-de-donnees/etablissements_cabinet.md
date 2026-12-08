# `etablissements_cabinet`

- Partie : [3 · Cabinet, dossiers et lien avec le client](partie-03-cabinet-et-dossiers.md)
- Niveau : Lien (société cliente)
- Nom dans le code existant : `magasins_cabinet`
- Migration existante : `database/migrations/2026_10_02_100026_create_magasins_cabinet_table.php`
- État : existe
- Ce qui change : Renommage seul.

## Description

- Ancien nom : `magasins_cabinet`
- Niveau : Lien (société cliente) · portée `SOCIETE`
- Modèle et scope : aucun : lue par LienCabinet, société explicite
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `societe_id` | bigint | non | — |  |
| `lien_id` | bigint | non | — |  |
| `etablissement_id` | bigint | non | — |  |

- Unicités : 
  - clé primaire (lien_id, etablissement_id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `liens_cabinet_tous_les_etablissements_ou_une_selection_etablissements`
  - `etablissements_cabinet_d_un_lien_actif`
- Gardée : elle choisit de quels établissements les pièces entrent sous les huit cases quand le lien n'ouvre pas tous les établissements ; elle n'ouvre plus aucun écran.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'etablissements_cabinet' where not exists (select 1 from pg_constraint c where c.conrelid = 'etablissements_cabinet'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.lien_id, t.etablissement_id from etablissements_cabinet t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.societe_id;
-- Établissement dans la société de la ligne
select t.lien_id, t.etablissement_id from etablissements_cabinet t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```
