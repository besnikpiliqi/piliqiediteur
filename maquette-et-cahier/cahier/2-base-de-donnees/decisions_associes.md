# `decisions_associes`

- Partie : [15 · Autres missions du cabinet (M19 à M25)](partie-15-autres-missions-du-cabinet.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 18 : la décision signée des associés, déposée en PDF avec sa date, sa forme et l'affectation du résultat, ligne de la société ; PILIQI ne tient pas les registres (D3, Q18.3, option recommandée ; C18.6)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : DecisionAssocies · BelongsToSociete
- État : nouvelle
- Source : étude de la partie 18 (D3, D4, Q18.3, C18.6) ; `missions-du-cabinet.md`, « Approbation des comptes et décisions des associés »
- Rôle : Une décision des associés signée hors de PILIQI (procès-verbal, décision de l'associé unique, acte), déposée en PDF sous « Juridique » ; une correction est un nouveau dépôt qui cite celui qu'il remplace.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — |  |
| `societe_id` | bigint | non | — | société qui tient la ligne : la société cliente, ou la société du cabinet pour un dossier non lié |
| `dossier_id` | bigint | oui | — | dossier non lié du cabinet, quand la ligne est au cabinet ; vide pour une ligne de la société cliente |
| `exercice` | date | oui | — | date de clôture de l'exercice dont les comptes sont approuvés ; vide pour une autre décision |
| `nature` | varchar(25) | non | — | approbation_comptes ou autre |
| `forme` | varchar(30) | non | — | assemblee, consultation_ecrite, acte_unanime ou decision_associe_unique |
| `decidee_le` | date | non | — |  |
| `affectation` | jsonb | oui | — | pour une approbation : affectation du résultat, montants en centimes (réserve légale, autres réserves, report à nouveau, dividendes) |
| `remplace_id` | bigint | oui | — | décision déposée que celle-ci corrige, qui reste lisible |
| `chemin` | varchar(255) | non | — | PDF signé |
| `taille` | bigint | non | — |  |
| `empreinte` | char(64) | non | — |  |
| `cabinet_id` | bigint | oui | — | société du cabinet lié, quand un de ses membres écrit par le lien |
| `lien_id` | bigint | oui | — | lien entre le cabinet et la société cliente, quand un membre du cabinet écrit |
| `saisi_par` | bigint | oui | — | compte de la société qui tient la ligne : propriétaire ou expert-comptable déclaré de la société cliente, ou membre du cabinet pour un dossier non lié |
| `membre_id` | bigint | oui | — | membre du cabinet lié qui écrit par le lien actif |
| `auteur_nom` | varchar(255) | non | — | nom de l'auteur, figé |
| `auteur_qualite` | varchar(20) | non | — | proprietaire, expert_comptable, juriste ou signataire |
| `created_at` | timestamptz | non | — | instant du dépôt |

- Unicités : 
  - (societe_id, id)
  - (uuid)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, remplace_id) → decisions_associes (societe_id, id)
  - (societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (cabinet_id, lien_id) → liens_cabinet (cabinet_id, id)
  - (societe_id, saisi_par) → users (societe_id, id)
  - (cabinet_id, membre_id) → users (societe_id, id)
  - cabinet_id → societes (id)
- Contraintes : 
  - `decisions_associes_nature_connue` : `nature IN ('approbation_comptes', 'autre')`
  - `decisions_associes_forme_connue` : `forme IN ('assemblee', 'consultation_ecrite', 'acte_unanime', 'decision_associe_unique')`
  - `decisions_associes_approbation_entiere` : `(nature = 'approbation_comptes') = (exercice IS NOT NULL) AND (affectation IS NULL OR nature = 'approbation_comptes')`
  - `decisions_associes_un_auteur` : `(saisi_par IS NULL OR membre_id IS NULL) AND (membre_id IS NULL) = (lien_id IS NULL) AND (lien_id IS NULL) = (cabinet_id IS NULL) AND (dossier_id IS NULL OR lien_id IS NULL)`
  - `decisions_associes_qualite_connue` : `(saisi_par IS NOT NULL OR membre_id IS NOT NULL) AND auteur_qualite IN ('proprietaire', 'expert_comptable', 'juriste', 'signataire') AND (dossier_id IS NOT NULL OR (membre_id IS NOT NULL) = (auteur_qualite IN ('juriste', 'signataire')))`
- Déclencheurs : 
  - `decisions_associes_ajout_seul_update`
  - `decisions_associes_ajout_seul_delete`
  - `decisions_associes_ajout_seul_truncate`
  - `decisions_associes_d_un_lien_actif`
- Ce que font ses déclencheurs :
  - `decisions_associes_d_un_lien_actif` : refuse un dépôt par un membre du cabinet quand son lien n'est pas actif, ou quand le partage « juridique » n'est pas accordé ; refuse aussi une ligne d'un établissement que le lien n'ouvre pas.
- Index : (societe_id, exercice), pour le rappel d'approbation et la liste de « Juridique ».
- La consultation écrite et l'acte de tous les associés ne se proposent que si le réglage juridique en vigueur les dit prévus par les statuts ; le projet que prépare le cabinet reste sa production, remis en copie dans `documents_remis` (nature decision_associes).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'decisions_associes' where not exists (select 1 from pg_constraint c where c.conrelid = 'decisions_associes'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from decisions_associes t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Société visée
select t.id from decisions_associes t join societes r on r.id = t.societe_id where t.dossier_id is not null and r.type_activite <> 'cabinet';
-- Référence entre lignes
select t.id from decisions_associes t join decisions_associes r on r.id = t.remplace_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from decisions_associes t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from decisions_associes t join liens_cabinet r on r.id = t.lien_id where r.cabinet_id <> t.cabinet_id;
-- Compte cité
select t.id from decisions_associes t join users r on r.id = t.saisi_par where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from decisions_associes t join users r on r.id = t.membre_id where r.societe_id <> t.cabinet_id;
-- Société visée
select t.id from decisions_associes t join societes r on r.id = t.cabinet_id where r.type_activite <> 'cabinet';
```
