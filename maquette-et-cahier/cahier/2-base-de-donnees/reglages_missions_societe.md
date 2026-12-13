# `reglages_missions_societe`

- Partie : [15 · Autres missions du cabinet (M19 à M25)](partie-15-autres-missions-du-cabinet.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 18 : les réglages de la paie (effectif, jour de paie) et de la vie sociale (associé unique, dirigeant associé unique, délai des statuts, consultation écrite prévue), datés, ligne de la société (D2, D3, Q18.3, option recommandée ; C18.6)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : ReglageMissionsSociete · BelongsToSociete
- État : nouvelle
- Source : étude de la partie 18 (D2, D3, Q18.3, C18.6) ; `missions-du-cabinet.md`, « DSN », « Approbation des comptes et décisions des associés »
- Rôle : Un réglage de la paie ou de la vie sociale de la société, en ajout seul ; le réglage en vigueur d'un domaine est sa dernière ligne.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — |  |
| `societe_id` | bigint | non | — | société qui tient la ligne : la société cliente, ou la société du cabinet pour un dossier non lié |
| `dossier_id` | bigint | oui | — | dossier non lié du cabinet, quand la ligne est au cabinet ; vide pour une ligne de la société cliente |
| `domaine` | varchar(10) | non | — | paie ou juridique |
| `effectif_50_au_moins` | boolean | oui | — | paie : effectif d'au moins cinquante salariés |
| `paie_dans_le_mois` | boolean | oui | — | paie : paie versée dans le mois du travail |
| `associe_unique` | boolean | oui | — | juridique |
| `dirigeant_associe_unique` | boolean | oui | — | juridique : l'associé unique, personne physique, est le seul gérant ou le président |
| `delai_approbation_mois` | smallint | oui | — | juridique : délai d'approbation des statuts d'une autre société par actions simplifiée ; vide : « six mois, à vérifier dans vos statuts » |
| `consultation_ecrite_prevue` | boolean | oui | — | juridique : consultation écrite ou acte de tous les associés prévus par les statuts |
| `cabinet_id` | bigint | oui | — | société du cabinet lié, quand un de ses membres écrit par le lien |
| `lien_id` | bigint | oui | — | lien entre le cabinet et la société cliente, quand un membre du cabinet écrit |
| `saisi_par` | bigint | oui | — | compte de la société qui tient la ligne : propriétaire ou expert-comptable déclaré de la société cliente, ou membre du cabinet pour un dossier non lié |
| `membre_id` | bigint | oui | — | membre du cabinet lié qui écrit par le lien actif |
| `auteur_nom` | varchar(255) | non | — | nom de l'auteur, figé |
| `auteur_qualite` | varchar(20) | non | — | proprietaire, expert_comptable, gestionnaire_paie, juriste ou signataire |
| `created_at` | timestamptz | non | — | instant du réglage |

- Unicités : 
  - (societe_id, id)
  - (uuid)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (cabinet_id, lien_id) → liens_cabinet (cabinet_id, id)
  - (societe_id, saisi_par) → users (societe_id, id)
  - (cabinet_id, membre_id) → users (societe_id, id)
  - cabinet_id → societes (id)
- Contraintes : 
  - `reglages_missions_societe_domaine_connu` : `domaine IN ('paie', 'juridique')`
  - `reglages_missions_societe_paie_entiere` : `(domaine = 'paie') = (effectif_50_au_moins IS NOT NULL AND paie_dans_le_mois IS NOT NULL) AND (domaine = 'paie' OR (effectif_50_au_moins IS NULL AND paie_dans_le_mois IS NULL))`
  - `reglages_missions_societe_juridique_entier` : `(domaine = 'juridique') = (associe_unique IS NOT NULL AND dirigeant_associe_unique IS NOT NULL AND consultation_ecrite_prevue IS NOT NULL) AND (domaine = 'juridique' OR (associe_unique IS NULL AND dirigeant_associe_unique IS NULL AND delai_approbation_mois IS NULL AND consultation_ecrite_prevue IS NULL))`
  - `reglages_missions_societe_dirigeant_associe_unique` : `dirigeant_associe_unique IS NOT TRUE OR associe_unique`
  - `reglages_missions_societe_delai_positif` : `delai_approbation_mois IS NULL OR delai_approbation_mois > 0`
  - `reglages_missions_societe_un_auteur` : `(saisi_par IS NULL OR membre_id IS NULL) AND (membre_id IS NULL) = (lien_id IS NULL) AND (lien_id IS NULL) = (cabinet_id IS NULL) AND (dossier_id IS NULL OR lien_id IS NULL)`
  - `reglages_missions_societe_qualite_connue` : `(saisi_par IS NOT NULL OR membre_id IS NOT NULL) AND auteur_qualite IN ('proprietaire', 'expert_comptable', 'gestionnaire_paie', 'juriste', 'signataire') AND (dossier_id IS NOT NULL OR (membre_id IS NOT NULL) = (auteur_qualite IN ('gestionnaire_paie', 'juriste', 'signataire'))) AND (domaine = 'paie' OR auteur_qualite <> 'gestionnaire_paie') AND (domaine = 'juridique' OR auteur_qualite <> 'juriste')`
- Déclencheurs : 
  - `reglages_missions_societe_ajout_seul_update`
  - `reglages_missions_societe_ajout_seul_delete`
  - `reglages_missions_societe_ajout_seul_truncate`
  - `reglages_missions_societe_d_un_lien_actif`
- Ce que font ses déclencheurs :
  - `reglages_missions_societe_d_un_lien_actif` : refuse un réglage écrit par un membre du cabinet quand son lien n'est pas actif, ou quand le partage de son domaine (« paie » ou « juridique ») n'est pas accordé.
- Index : (societe_id, domaine, created_at), pour le réglage en vigueur de chaque domaine.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'reglages_missions_societe' where not exists (select 1 from pg_constraint c where c.conrelid = 'reglages_missions_societe'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from reglages_missions_societe t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Société visée
select t.id from reglages_missions_societe t join societes r on r.id = t.societe_id where t.dossier_id is not null and r.type_activite <> 'cabinet';
-- Référence entre lignes
select t.id from reglages_missions_societe t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from reglages_missions_societe t join liens_cabinet r on r.id = t.lien_id where r.cabinet_id <> t.cabinet_id;
-- Compte cité
select t.id from reglages_missions_societe t join users r on r.id = t.saisi_par where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from reglages_missions_societe t join users r on r.id = t.membre_id where r.societe_id <> t.cabinet_id;
-- Société visée
select t.id from reglages_missions_societe t join societes r on r.id = t.cabinet_id where r.type_activite <> 'cabinet';
```
