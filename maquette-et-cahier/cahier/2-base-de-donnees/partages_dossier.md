# `partages_dossier`

- Partie : [3 · Cabinet, dossiers et lien avec le client](partie-03-cabinet-et-dossiers.md)
- Niveau : Lien (société cliente)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : S73 (deux jeux d'autorisations du client) ; EF-M18-02 ; section 4.2 du cahier

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Lien (société cliente) · portée `SOCIETE`
- Modèle et scope : aucun : lue par LienCabinet, société explicite
- État : nouvelle
- Source : S73 (deux jeux d'autorisations du client) ; EF-M18-02 ; section 4.2 du cahier
- Rôle : Le second jeu du client : ce que son dossier partage avec le cabinet lié, hors des pièces des établissements.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `societe_id` | bigint | non | — | société cliente |
| `lien_id` | bigint | non | — | lien avec le cabinet |
| `partage` | varchar(40) | non | — | clé du partage |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - clé primaire (lien_id, partage)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, lien_id) → liens_cabinet (societe_id, id)
  - partage → referentiel_partages_dossier (cle)
- Contraintes : aucune
- Déclencheurs : 
  - `partages_dossier_d_un_lien_actif`
  - `partages_dossier_banque_d_un_exercice_tenu_par_le_cabinet`
- partages_dossier_banque_d_un_exercice_tenu_par_le_cabinet : refuse de retirer le partage « banque en lecture seule » d'un lien dont un exercice de la société (`exercices_comptables`) est en tenue cabinet_lie sans FEC remis ; le geste du propriétaire fait d'abord la reprise de l'exercice, après sa confirmation, dans la même transaction (`comptabilite.md`).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'partages_dossier' where not exists (select 1 from pg_constraint c where c.conrelid = 'partages_dossier'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.lien_id, t.partage from partages_dossier t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.societe_id;
```
