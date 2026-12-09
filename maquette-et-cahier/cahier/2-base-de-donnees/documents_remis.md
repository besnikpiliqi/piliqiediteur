# `documents_remis`

- Partie : [14 · Échanges entre le cabinet et le client lié (M18)](partie-14-echanges-cabinet-client.md)
- Niveau : Lien (société cliente)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : S40 ; RG-LI-07 ; EF-M15-07 ; EF-M18-06 ; EF-M25-04

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Lien (société cliente) · portée `SOCIETE`
- Modèle et scope : DocumentRemis · BelongsToSociete (société cliente)
- État : nouvelle
- Source : S40 ; RG-LI-07 ; EF-M15-07 ; EF-M18-06 ; EF-M25-04
- Rôle : La copie d'un livrable remis au client, figée, qui lui reste à la fin du lien.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société cliente |
| `cabinet_id` | bigint | non | — | société du cabinet du lien |
| `lien_id` | bigint | non | — | lien entre le cabinet et le client |
| `nature` | varchar(30) | non | — | declaration, accuse, liasse, plaquette, lettre_mission, proces_verbal, attestation, rapport, bulletin_paie, dsn, acte, fec (le FEC d'un exercice en tenue « Tenue par mon cabinet », remis à la sixième étape de la clôture du dossier) |
| `titre` | varchar(255) | non | — |  |
| `periode` | varchar(20) | oui | — | période ou exercice ; pour un FEC, `AAAAMMJJ-AAAAMMJJ`, les dates de l'exercice |
| `source_nature` | varchar(40) | non | — | table du livrable dans la société du cabinet, pour mémoire |
| `source_id` | bigint | non | — | sa ligne, pour mémoire : aucune clé vers la société du cabinet |
| `chemin` | varchar(255) | non | — | copie du fichier dans la société du client |
| `taille` | bigint | non | — |  |
| `empreinte` | char(64) | non | — |  |
| `remis_le` | timestamptz | non | — |  |
| `remis_par` | bigint | non | — | compte du cabinet |
| `remis_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `lu_le` | timestamptz | oui | — | accusé de lecture |
| `lu_par` | bigint | oui | — | compte du client |
| `lu_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
  - (lien_id, source_nature, source_id)
  - documents_remis_un_fec_par_exercice : (societe_id, periode) où nature = 'fec'
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (cabinet_id, lien_id) → liens_cabinet (cabinet_id, id)
  - (cabinet_id, remis_par) → users (societe_id, id)
  - (societe_id, lu_par) → users (societe_id, id)
  - cabinet_id → societes (id)
- Contraintes : aucune
- Déclencheurs : 
  - `documents_remis_seule_la_lecture`
  - `documents_remis_sans_suppression_delete`
  - `documents_remis_sans_suppression_truncate`
  - `documents_remis_fec_d_un_exercice_tenu_par_le_cabinet`
- documents_remis_seule_la_lecture : seuls lu_le et lu_par se posent, une fois.
- documents_remis_fec_d_un_exercice_tenu_par_le_cabinet : refuse un document de nature fec dont la période n'est pas celle d'un exercice de la société en tenue cabinet_lie par ce lien et non repris (`exercices_comptables.reprise_le` vide) ; il prend le verrou de cette ligne de `exercices_comptables`, celui que prend la reprise (`exercice_comptable.reprendre`, ou le geste qui retire un accès exigé ou met fin au lien), si bien qu'un FEC remis et la reprise du même exercice ne passent jamais tous les deux : le second attend le premier, puis est refusé.
- Le FEC remis d'un exercice en tenue cabinet_lie est le FEC de la société pour cet exercice : le propriétaire ou l'expert-comptable déclaré le télécharge ; la société n'en produit aucun (`comptabilite.md`).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'documents_remis' where not exists (select 1 from pg_constraint c where c.conrelid = 'documents_remis'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from documents_remis t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from documents_remis t join liens_cabinet r on r.id = t.lien_id where r.cabinet_id <> t.cabinet_id;
-- Compte cité
select t.id from documents_remis t join users r on r.id = t.remis_par where r.societe_id <> t.cabinet_id;
-- Compte cité
select t.id from documents_remis t join users r on r.id = t.lu_par where r.societe_id <> t.societe_id;
-- Société visée
select t.id from documents_remis t join societes r on r.id = t.cabinet_id where r.type_activite <> 'cabinet';
```
