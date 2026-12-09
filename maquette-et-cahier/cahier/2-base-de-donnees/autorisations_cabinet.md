# `autorisations_cabinet`

- Partie : [3 · Cabinet, dossiers et lien avec le client](partie-03-cabinet-et-dossiers.md)
- Niveau : Lien (société cliente)
- Nom dans le code existant : `autorisations_cabinet`
- Migration existante : `database/migrations/2026_10_02_100024_create_autorisations_cabinet_table.php`
- État : à changer
- Ce qui change : la clé autorisation vise referentiel_autorisations_cabinet (huit clés) ; les gardes des paires et des autorisations permises disparaissent, la clé étrangère refuse toute autre valeur

## Description

- Ancien nom : `autorisations_cabinet`
- Niveau : Lien (société cliente) · portée `SOCIETE`
- Modèle et scope : aucun : lue par LienCabinet, société explicite
- État : à changer : la clé autorisation vise referentiel_autorisations_cabinet (huit clés) ; les gardes des paires et des autorisations permises disparaissent, la clé étrangère refuse toute autre valeur

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `societe_id` | bigint | non | — |  |
| `lien_id` | bigint | non | — |  |
| `autorisation` | varchar(60) | non | — |  |

- Unicités : 
  - clé primaire (lien_id, autorisation)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, lien_id) → liens_cabinet (societe_id, id)
  - autorisation → referentiel_autorisations_cabinet (cle)
- Contraintes : aucune
- Déclencheurs : 
  - `autorisations_cabinet_case_d_un_exercice_tenu_par_le_cabinet`
- autorisations_cabinet_case_d_un_exercice_tenu_par_le_cabinet : refuse de retirer l'une des sept cases exigées par la tenue par le cabinet (toutes sauf le téléchargement par période) d'un lien dont un exercice de la société (`exercices_comptables`) est en tenue cabinet_lie sans FEC remis ; le geste du propriétaire fait d'abord la reprise de l'exercice, après sa confirmation, dans la même transaction (`comptabilite.md`).
- Toutes cochées par défaut sauf le téléchargement par période (S70) ; le propriétaire seul les règle (S129).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'autorisations_cabinet' where not exists (select 1 from pg_constraint c where c.conrelid = 'autorisations_cabinet'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.lien_id, t.autorisation from autorisations_cabinet t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.societe_id;
```
