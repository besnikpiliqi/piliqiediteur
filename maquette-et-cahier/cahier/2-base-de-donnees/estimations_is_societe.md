# `estimations_is_societe`

- Partie : [15 · Autres missions du cabinet (M19 à M25)](partie-15-autres-missions-du-cabinet.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 18 : l'estimation de l'impôt sur les sociétés que lit la société sous « Impôts et taxes », copiée à la remise du cabinet lié ou notée par l'expert-comptable déclaré (D5, LR18.12, IL18.3 ; C18.6)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : EstimationIsSociete · BelongsToSociete
- État : nouvelle
- Source : étude de la partie 18 (D5, LR18.12, IL18.3, C18.6) ; `comptabilite.md`, « Trésorerie, impôts et taxes » ; `isolation-cabinets.md`
- Rôle : Une estimation de l'impôt sur les sociétés de la société, copiée à la remise du cabinet lié ou notée par l'expert-comptable déclaré ; la dernière en vigueur d'un exercice se lit sous « Impôts et taxes », les précédentes restant lisibles ; PILIQI ne l'établit jamais pour la société.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — |  |
| `societe_id` | bigint | non | — | société de la ligne |
| `exercice` | date | non | — | date de clôture de l'exercice estimé |
| `origine` | varchar(10) | non | — | copiee ou notee |
| `etat` | varchar(12) | non | en_vigueur | en_vigueur ou remplacee |
| `remplace_id` | bigint | oui | — | estimation du même exercice que celle-ci remplace |
| `impot` | bigint | non | — | centimes |
| `acomptes_verses` | bigint | non | — | centimes |
| `solde` | bigint | non | — | centimes |
| `solde_le` | date | non | — |  |
| `etablie_le` | date | non | — | date de l'estimation |
| `auteur_nom` | varchar(255) | non | — | pour une copie : dénomination du cabinet lié ; pour une note : nom de l'expert-comptable déclaré, figés |
| `document_remis_id` | bigint | oui | — | pour une copie : son PDF dans `documents_remis` |
| `cabinet_id` | bigint | oui | — | société du cabinet lié, pour une copie |
| `lien_id` | bigint | oui | — | lien, pour une copie |
| `source_estimation_id` | bigint | oui | — | estimation du dossier copiée, pour mémoire : aucune clé vers la société du cabinet |
| `saisi_par` | bigint | oui | — | pour une note : compte de l'expert-comptable déclaré |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
  - (uuid)
  - (lien_id, source_estimation_id)
  - estimations_is_societe_une_en_vigueur : (societe_id, exercice) où etat = 'en_vigueur'
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, remplace_id) → estimations_is_societe (societe_id, id)
  - (societe_id, document_remis_id) → documents_remis (societe_id, id)
  - (societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (cabinet_id, lien_id) → liens_cabinet (cabinet_id, id)
  - (societe_id, saisi_par) → users (societe_id, id)
  - cabinet_id → societes (id)
- Contraintes : 
  - `estimations_is_societe_origine_connue` : `origine IN ('copiee', 'notee')`
  - `estimations_is_societe_etat_connu` : `etat IN ('en_vigueur', 'remplacee')`
  - `estimations_is_societe_copie_entiere` : `(origine = 'copiee') = (cabinet_id IS NOT NULL AND lien_id IS NOT NULL AND source_estimation_id IS NOT NULL AND document_remis_id IS NOT NULL AND saisi_par IS NULL)`
  - `estimations_is_societe_note_entiere` : `(origine = 'notee') = (saisi_par IS NOT NULL AND cabinet_id IS NULL AND lien_id IS NULL)`
- Déclencheurs : 
  - `estimations_is_societe_seul_l_etat_change`
  - `estimations_is_societe_sans_suppression_delete`
  - `estimations_is_societe_sans_suppression_truncate`
- Ce que font ses déclencheurs :
  - `estimations_is_societe_seul_l_etat_change` : une ligne ne change plus, hors son état, qui passe une fois de en_vigueur à remplacee quand une estimation du même exercice la remplace, dans la même transaction ; une note se refuse d'un compte qui n'est pas l'expert-comptable déclaré de la société.
- Index : (societe_id, exercice), pour « Impôts et taxes » (`comptabilite.md`, « Trésorerie, impôts et taxes »).
- La copie s'écrit depuis le contexte de la société, par une tâche de PILIQI, à la remise (`isolation-cabinets.md`) ; son jeton est l'unicité de sa source (`paiements-et-avoirs.md`).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'estimations_is_societe' where not exists (select 1 from pg_constraint c where c.conrelid = 'estimations_is_societe'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from estimations_is_societe t join estimations_is_societe r on r.id = t.remplace_id where r.societe_id <> t.societe_id or r.exercice <> t.exercice;
-- Référence entre lignes
select t.id from estimations_is_societe t join documents_remis r on r.id = t.document_remis_id where r.societe_id <> t.societe_id or r.lien_id is distinct from t.lien_id;
-- Référence entre lignes
select t.id from estimations_is_societe t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from estimations_is_societe t join liens_cabinet r on r.id = t.lien_id where r.cabinet_id <> t.cabinet_id;
-- Compte cité
select t.id from estimations_is_societe t join users r on r.id = t.saisi_par where r.societe_id <> t.societe_id;
-- Société visée
select t.id from estimations_is_societe t join societes r on r.id = t.cabinet_id where r.type_activite <> 'cabinet';
```
