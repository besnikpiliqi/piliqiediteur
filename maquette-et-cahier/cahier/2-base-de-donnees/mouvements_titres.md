# `mouvements_titres`

- Partie : [15 · Autres missions du cabinet (M19 à M25)](partie-15-autres-missions-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M20-04 ; EF-M20-08 ; étude de la partie 18 : ne se crée pas : PILIQI ne tient pas les registres légaux et ne fait signer aucun procès-verbal (D3 ; C. com., R. 221-3)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : MouvementTitres · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M20-04 ; EF-M20-08
- Rôle : Un mouvement de titres.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `operation_id` | bigint | oui | — |  |
| `cedant_id` | bigint | oui | — |  |
| `cessionnaire_id` | bigint | oui | — |  |
| `nombre_titres` | integer | non | — |  |
| `prix` | bigint | oui | — | centimes |
| `date_mouvement` | date | non | — |  |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, operation_id) → operations_juridiques (societe_id, id)
  - (societe_id, cedant_id) → associes (societe_id, id)
  - (societe_id, cessionnaire_id) → associes (societe_id, id)
- Contraintes : 
  - `mouvements_titres_nombre` : `nombre_titres > 0`
- Déclencheurs : 
  - `mouvements_titres_ajout_seul_delete`
  - `mouvements_titres_ajout_seul_truncate`
  - `mouvements_titres_ajout_seul_update`

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'mouvements_titres' where not exists (select 1 from pg_constraint c where c.conrelid = 'mouvements_titres'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from mouvements_titres t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from mouvements_titres t join operations_juridiques r on r.id = t.operation_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from mouvements_titres t join associes r on r.id = t.cedant_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from mouvements_titres t join associes r on r.id = t.cessionnaire_id where r.societe_id <> t.societe_id;
```
