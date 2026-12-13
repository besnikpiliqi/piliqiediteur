# `dsn_societe`

- Partie : [15 · Autres missions du cabinet (M19 à M25)](partie-15-autres-missions-du-cabinet.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 18 : la DSN d'un mois et d'un établissement employeur, son échéance, son état et son dépôt noté, ligne de la société ; remplace `declarations_sociales` (D2, Q18.3, option recommandée ; C18.6) ; le canal de la DSN reste ouvert (Q18.2)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : DsnSociete · BelongsToSociete
- État : nouvelle
- Source : étude de la partie 18 (D2, Q18.3, C18.6) ; `missions-du-cabinet.md`, « DSN » ; `tableau-de-bord.md`, « Autres missions, dans l'« À faire » »
- Rôle : La DSN d'un mois pour un établissement employeur : son échéance, « à déposer », « déposée » ou « rejetée », et le dépôt fait hors de PILIQI, noté avec sa date et son compte rendu ; aucune DSN ne part de PILIQI tant que l'éditeur n'en a pas choisi le canal.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — |  |
| `societe_id` | bigint | non | — | société qui tient la ligne : la société cliente, ou la société du cabinet pour un dossier non lié |
| `dossier_id` | bigint | oui | — | dossier non lié du cabinet, quand la ligne est au cabinet ; vide pour une ligne de la société cliente |
| `etablissement_id` | bigint | oui | — | établissement employeur de la société cliente ; vide pour un dossier non lié |
| `siret` | varchar(14) | non | — | SIRET de l'établissement employeur, figé |
| `mois` | char(7) | non | — | mois déclaré, AAAA-MM |
| `effectif_50_au_moins` | boolean | non | — | réglage de la société à la création de la ligne, figé : effectif d'au moins cinquante salariés |
| `paie_dans_le_mois` | boolean | non | — | réglage de la société à la création de la ligne, figé : paie versée dans le mois du travail |
| `due_le` | date | non | — | le 5 ou le 15 du mois suivant, reporté au jour ouvrable suivant (code de la sécurité sociale, R. 133-14 et R. 243-6) |
| `etat` | varchar(12) | non | a_deposer | a_deposer, deposee ou rejetee |
| `derniere` | boolean | non | false | compte de l'employeur radié, noté : aucune DSN ne suit |
| `depose_le` | date | oui | — | date du dépôt fait hors de PILIQI |
| `compte_rendu_chemin` | varchar(255) | oui | — | compte rendu du dépôt, en pièce |
| `compte_rendu_empreinte` | char(64) | oui | — |  |
| `motif_rejet` | text | oui | — | motif d'une DSN rejetée |
| `au_titre_de` | varchar(255) | oui | — | pour une note d'un membre du cabinet : nom et qualité du signataire au titre du mandat duquel le dépôt est noté, figés |
| `cabinet_id` | bigint | oui | — | société du cabinet lié, quand un de ses membres écrit par le lien |
| `lien_id` | bigint | oui | — | lien entre le cabinet et la société cliente, quand un membre du cabinet écrit |
| `saisi_par` | bigint | oui | — | compte de la société qui tient la ligne : propriétaire ou expert-comptable déclaré de la société cliente, ou membre du cabinet pour un dossier non lié |
| `membre_id` | bigint | oui | — | membre du cabinet lié qui écrit par le lien actif |
| `auteur_nom` | varchar(255) | oui | — | nom de l'auteur, figé |
| `auteur_qualite` | varchar(20) | oui | — | proprietaire, expert_comptable, gestionnaire_paie ou signataire ; vide tant que rien n'est noté |
| `created_at` | timestamptz | non | — | création, par une tâche de PILIQI |
| `updated_at` | timestamptz | oui | — | dernière note |

- Unicités : 
  - (societe_id, id)
  - (uuid)
  - dsn_societe_une_par_mois : (societe_id, siret, mois)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (cabinet_id, lien_id) → liens_cabinet (cabinet_id, id)
  - (societe_id, saisi_par) → users (societe_id, id)
  - (cabinet_id, membre_id) → users (societe_id, id)
  - cabinet_id → societes (id)
- Contraintes : 
  - `dsn_societe_mois_lisible` : `mois ~ '^[0-9]{4}-(0[1-9]|1[0-2])$'`
  - `dsn_societe_siret_lisible` : `siret ~ '^[0-9]{14}$'`
  - `dsn_societe_dossier_non_lie` : `(dossier_id IS NULL) = (etablissement_id IS NOT NULL)`
  - `dsn_societe_etat_connu` : `etat IN ('a_deposer', 'deposee', 'rejetee')`
  - `dsn_societe_depot_entier` : `etat = 'a_deposer' OR (depose_le IS NOT NULL AND compte_rendu_chemin IS NOT NULL AND compte_rendu_empreinte IS NOT NULL AND auteur_nom IS NOT NULL)`
  - `dsn_societe_rejet_motive` : `etat <> 'rejetee' OR motif_rejet IS NOT NULL`
  - `dsn_societe_mandat_du_signataire` : `membre_id IS NULL OR au_titre_de IS NOT NULL`
  - `dsn_societe_un_auteur` : `(saisi_par IS NULL OR membre_id IS NULL) AND (membre_id IS NULL) = (lien_id IS NULL) AND (lien_id IS NULL) = (cabinet_id IS NULL) AND (dossier_id IS NULL OR lien_id IS NULL)`
  - `dsn_societe_qualite_connue` : `(auteur_nom IS NULL) = (auteur_qualite IS NULL) AND (auteur_nom IS NULL OR saisi_par IS NOT NULL OR membre_id IS NOT NULL) AND (auteur_qualite IS NULL OR (auteur_qualite IN ('proprietaire', 'expert_comptable', 'gestionnaire_paie', 'signataire') AND (dossier_id IS NOT NULL OR (membre_id IS NOT NULL) = (auteur_qualite IN ('gestionnaire_paie', 'signataire')))))`
- Déclencheurs : 
  - `dsn_societe_etats_permis`
  - `dsn_societe_sans_suppression_delete`
  - `dsn_societe_sans_suppression_truncate`
  - `dsn_societe_d_un_lien_actif`
- Ce que font ses déclencheurs :
  - `dsn_societe_etats_permis` : refuse tout passage d'état autre que a_deposer vers deposee, deposee vers rejetee et rejetee vers a_deposer, et tout changement de l'établissement, du SIRET, du mois, des deux réglages figés et de l'échéance ; une note d'un membre du cabinet refuse un dossier sans signataire valable.
  - `dsn_societe_d_un_lien_actif` : refuse une note par un membre du cabinet quand son lien n'est pas actif, ou quand le partage « paie » n'est pas accordé ; refuse aussi une ligne d'un établissement que le lien n'ouvre pas.
- Index : (societe_id, etablissement_id, mois), pour les DSN des douze derniers mois ; index partiel (societe_id, due_le) où etat <> 'deposee', pour l'« À faire » (`developpement.md`, « Paie et vie sociale de la société »).
- Une tâche de PILIQI crée « à déposer », le premier jour de chaque mois, la DSN du mois écoulé de chaque établissement employeur qui avait une DSN le mois d'avant, sauf la dernière ; elle filtre explicitement par société. Le premier dépôt de pièces de paie d'un établissement crée sa première DSN, dans sa transaction.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'dsn_societe' where not exists (select 1 from pg_constraint c where c.conrelid = 'dsn_societe'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from dsn_societe t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Société visée
select t.id from dsn_societe t join societes r on r.id = t.societe_id where t.dossier_id is not null and r.type_activite <> 'cabinet';
-- Référence entre lignes
select t.id from dsn_societe t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id or r.siret <> t.siret;
-- Référence entre lignes
select t.id from dsn_societe t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from dsn_societe t join liens_cabinet r on r.id = t.lien_id where r.cabinet_id <> t.cabinet_id;
-- Compte cité
select t.id from dsn_societe t join users r on r.id = t.saisi_par where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from dsn_societe t join users r on r.id = t.membre_id where r.societe_id <> t.cabinet_id;
-- Société visée
select t.id from dsn_societe t join societes r on r.id = t.cabinet_id where r.type_activite <> 'cabinet';
```
