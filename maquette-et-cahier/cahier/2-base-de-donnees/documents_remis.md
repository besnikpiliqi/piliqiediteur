# `documents_remis`

- Partie : [14 · Échanges entre le cabinet et le client lié (M18)](partie-14-echanges-cabinet-client.md)
- Niveau : Lien (société cliente)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : S40 ; RG-LI-07 ; EF-M15-07 ; EF-M18-06 ; EF-M25-04 ; étude de la partie 15 : copie figée des échanges à la fin du lien, écrite par PILIQI (Q15.4, option recommandée) ; étude de la partie 17 : natures comptes_annuels et fec, uuid, livrable remplacé, date de la première ouverture (D6, C17.5, C17.6) ; étude de la partie 18 : natures estimation_is, decision_associes et note_conseil ; bulletin_paie et dsn lus par le propriétaire et les seuls comptes « Paie » de tous les établissements (IL18.2, IL18.3, Q18.6, option recommandée ; C18.6)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Lien (société cliente) · portée `SOCIETE`
- Modèle et scope : DocumentRemis · BelongsToSociete (société cliente)
- État : nouvelle
- Source : S40 ; RG-LI-07 ; EF-M15-07 ; EF-M18-06 ; EF-M25-04 ; étude de la partie 15 (Q15.4, option recommandée) ; étude de la partie 17 (D6, C17.5, C17.6)
- Rôle : La copie d'un livrable remis au client, figée, qui lui reste à la fin du lien.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — |  |
| `societe_id` | bigint | non | — | société cliente |
| `cabinet_id` | bigint | non | — | société du cabinet du lien |
| `lien_id` | bigint | non | — | lien entre le cabinet et le client |
| `nature` | varchar(30) | non | — | declaration, accuse, liasse, comptes_annuels, plaquette, fec, lettre_mission, proces_verbal, attestation, rapport, bulletin_paie, dsn, acte, echanges, echanges_paie, estimation_is, decision_associes, note_conseil ; accuse comprend l'accusé ou le récépissé d'un dépôt noté ; echanges_paie ne se lit que par les comptes qui lisent la paie ; bulletin_paie et dsn ne se lisent que par le propriétaire et les comptes qui ont l'autorisation « Paie » et l'accès à tous les établissements ; decision_associes est le projet que prépare le cabinet, la décision signée se déposant dans `decisions_associes` |
| `titre` | varchar(255) | non | — |  |
| `periode` | varchar(20) | oui | — | période ou exercice |
| `source_nature` | varchar(40) | non | — | table du livrable dans la société du cabinet, pour mémoire |
| `source_id` | bigint | non | — | sa ligne, pour mémoire : aucune clé vers la société du cabinet |
| `chemin` | varchar(255) | non | — | copie du fichier dans la société du client |
| `taille` | bigint | non | — |  |
| `empreinte` | char(64) | non | — |  |
| `remis_le` | timestamptz | non | — |  |
| `remplace_id` | bigint | oui | — | livrable remis que celui-ci remplace, qui reste lisible |
| `remis_par` | bigint | oui | — | compte du cabinet ; vide pour la copie figée des échanges, écrite par une tâche de PILIQI à la fin du lien (une par lien et par nature, par l'unicité de sa source) |
| `remis_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `lu_le` | timestamptz | oui | — | accusé de lecture : date de la première ouverture par un compte de la société, lue par l'équipe du dossier |
| `lu_par` | bigint | oui | — | compte du client |
| `lu_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
  - (uuid)
  - (lien_id, source_nature, source_id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (cabinet_id, lien_id) → liens_cabinet (cabinet_id, id)
  - (societe_id, remplace_id) → documents_remis (societe_id, id)
  - (cabinet_id, remis_par) → users (societe_id, id)
  - (societe_id, lu_par) → users (societe_id, id)
  - cabinet_id → societes (id)
- Contraintes : 
  - `documents_remis_remis_par_entier` : `(remis_par IS NULL) = (remis_par_nom IS NULL) AND (remis_par IS NOT NULL OR nature IN ('echanges', 'echanges_paie'))`
- Déclencheurs : 
  - `documents_remis_seule_la_lecture`
  - `documents_remis_sans_suppression_delete`
  - `documents_remis_sans_suppression_truncate`
- documents_remis_seule_la_lecture : seuls lu_le et lu_par se posent, une fois.
- « Remettre au client » est le seul geste qui écrit ici un livrable du cabinet (`production-comptable-du-cabinet.md`, « Livrables de fin d'exercice ») ; une correction est une nouvelle ligne qui cite celle qu'elle remplace.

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
-- Référence entre lignes
select t.id from documents_remis t join documents_remis r on r.id = t.remplace_id where r.societe_id <> t.societe_id or r.lien_id <> t.lien_id;
```
