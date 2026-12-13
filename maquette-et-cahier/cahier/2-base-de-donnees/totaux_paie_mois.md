# `totaux_paie_mois`

- Partie : [15 · Autres missions du cabinet (M19 à M25)](partie-15-autres-missions-du-cabinet.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 18 : le dépôt du journal de paie d'un mois pour un établissement employeur et ses totaux, ligne de la société, jamais recalculés (D1, Q18.1 et Q18.3, options recommandées ; C18.6 ; LR18.11)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : TotauxPaieMois · BelongsToSociete
- État : nouvelle
- Source : étude de la partie 18 (D1, Q18.1, Q18.3, C18.6, LR18.11) ; `missions-du-cabinet.md`, « Paie » ; `developpement.md`, « Paie et vie sociale de la société »
- Rôle : Un dépôt des pièces de paie d'un mois pour un établissement employeur, avec ses totaux, établis au dépôt depuis ses lignes, dans sa transaction, et gardés avec lui comme une clôture garde les siens ; un dépôt du même mois et du même établissement remplace le précédent, qui reste lisible ; la ligne en vigueur vaut. Ce n'est pas une table de totaux d'un établissement : aucun geste du comptable n'écrit dans une table d'un établissement du client.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — |  |
| `societe_id` | bigint | non | — | société qui tient la ligne : la société cliente, ou la société du cabinet pour un dossier non lié |
| `dossier_id` | bigint | oui | — | dossier non lié du cabinet, quand la ligne est au cabinet ; vide pour une ligne de la société cliente |
| `etablissement_id` | bigint | oui | — | établissement employeur de la société cliente ; vide pour un dossier non lié |
| `siret` | varchar(14) | non | — | SIRET de l'établissement employeur, figé |
| `mois` | char(7) | non | — | mois de la paie, AAAA-MM |
| `etat` | varchar(12) | non | en_vigueur | en_vigueur ou remplace |
| `remplace_id` | bigint | oui | — | dépôt du même mois et du même établissement que celui-ci remplace |
| `effectif` | integer | non | — | nombre de salariés du dépôt, égal au nombre de ses lignes |
| `brut` | bigint | non | — | centimes : somme des bruts de ses lignes |
| `cotisations_salariales` | bigint | non | — | centimes : somme de ses lignes |
| `cotisations_patronales` | bigint | non | — | centimes : total du journal de paie |
| `prelevement_source` | bigint | non | — | centimes : somme de ses lignes |
| `net` | bigint | non | — | centimes : somme de ses lignes |
| `cabinet_id` | bigint | oui | — | société du cabinet lié, quand un de ses membres écrit par le lien |
| `lien_id` | bigint | oui | — | lien entre le cabinet et la société cliente, quand un membre du cabinet écrit |
| `saisi_par` | bigint | oui | — | compte de la société qui tient la ligne : propriétaire ou expert-comptable déclaré de la société cliente, ou membre du cabinet pour un dossier non lié |
| `membre_id` | bigint | oui | — | membre du cabinet lié qui écrit par le lien actif |
| `auteur_nom` | varchar(255) | non | — | nom de l'auteur, figé |
| `auteur_qualite` | varchar(20) | non | — | proprietaire, expert_comptable, gestionnaire_paie ou signataire |
| `created_at` | timestamptz | non | — | instant du dépôt |

- Unicités : 
  - (societe_id, id)
  - (uuid)
  - (societe_id, id, siret, mois)
  - totaux_paie_mois_un_en_vigueur : (societe_id, siret, mois) où etat = 'en_vigueur'
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, remplace_id) → totaux_paie_mois (societe_id, id)
  - (societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (cabinet_id, lien_id) → liens_cabinet (cabinet_id, id)
  - (societe_id, saisi_par) → users (societe_id, id)
  - (cabinet_id, membre_id) → users (societe_id, id)
  - cabinet_id → societes (id)
- Contraintes : 
  - `totaux_paie_mois_mois_lisible` : `mois ~ '^[0-9]{4}-(0[1-9]|1[0-2])$'`
  - `totaux_paie_mois_siret_lisible` : `siret ~ '^[0-9]{14}$'`
  - `totaux_paie_mois_dossier_non_lie` : `(dossier_id IS NULL) = (etablissement_id IS NOT NULL)`
  - `totaux_paie_mois_etat_connu` : `etat IN ('en_vigueur', 'remplace')`
  - `totaux_paie_mois_montants_positifs` : `effectif >= 0 AND brut >= 0 AND cotisations_salariales >= 0 AND cotisations_patronales >= 0 AND prelevement_source >= 0 AND net >= 0`
  - `totaux_paie_mois_un_auteur` : `(saisi_par IS NULL OR membre_id IS NULL) AND (membre_id IS NULL) = (lien_id IS NULL) AND (lien_id IS NULL) = (cabinet_id IS NULL) AND (dossier_id IS NULL OR lien_id IS NULL)`
  - `totaux_paie_mois_qualite_connue` : `(saisi_par IS NOT NULL OR membre_id IS NOT NULL) AND auteur_qualite IN ('proprietaire', 'expert_comptable', 'gestionnaire_paie', 'signataire') AND (dossier_id IS NOT NULL OR (membre_id IS NOT NULL) = (auteur_qualite IN ('gestionnaire_paie', 'signataire')))`
- Déclencheurs : 
  - `totaux_paie_mois_seul_l_etat_change`
  - `totaux_paie_mois_sans_suppression_delete`
  - `totaux_paie_mois_sans_suppression_truncate`
  - `totaux_paie_mois_d_un_lien_actif`
  - `totaux_paie_mois_egaux_a_ses_lignes`
- Ce que font ses déclencheurs :
  - `totaux_paie_mois_seul_l_etat_change` : une ligne ne change plus, hors son état, qui passe une fois de en_vigueur à remplace quand un dépôt du même mois et du même établissement la remplace, dans la même transaction.
  - `totaux_paie_mois_d_un_lien_actif` : refuse un dépôt par un membre du cabinet quand son lien n'est pas actif, ou quand le partage « paie » n'est pas accordé ; refuse aussi une ligne d'un établissement que le lien n'ouvre pas.
  - `totaux_paie_mois_egaux_a_ses_lignes` : différé à la fin de la transaction (CONSTRAINT TRIGGER … DEFERRABLE INITIALLY DEFERRED) : refuse un dépôt dont l'effectif n'est pas le nombre de ses lignes de `lignes_paie_mois`, ou dont le brut, les cotisations salariales, le prélèvement à la source ou le net ne sont pas la somme de ses lignes, et un dépôt sans journal de paie dans `pieces_paie`.
- Index : (societe_id, etablissement_id, mois), filtré par les établissements employeurs que le lecteur voit, pour les tuiles du mois et l'historique (`developpement.md`, « Paie et vie sociale de la société »).
- Le dépôt, ses lignes et ses pièces s'écrivent dans une seule transaction, avec son jeton (`paiements-et-avoirs.md`) ; un dépôt d'un membre du cabinet ou de l'expert-comptable déclaré se refuse pour un établissement que son lien ou sa déclaration n'ouvre pas, ou après leur fin (`isolation-cabinets.md`).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'totaux_paie_mois' where not exists (select 1 from pg_constraint c where c.conrelid = 'totaux_paie_mois'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from totaux_paie_mois t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Société visée
select t.id from totaux_paie_mois t join societes r on r.id = t.societe_id where t.dossier_id is not null and r.type_activite <> 'cabinet';
-- Référence entre lignes
select t.id from totaux_paie_mois t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id or r.siret <> t.siret;
-- Référence entre lignes
select t.id from totaux_paie_mois t join totaux_paie_mois r on r.id = t.remplace_id where r.societe_id <> t.societe_id or r.siret <> t.siret or r.mois <> t.mois;
-- Référence entre lignes
select t.id from totaux_paie_mois t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from totaux_paie_mois t join liens_cabinet r on r.id = t.lien_id where r.cabinet_id <> t.cabinet_id;
-- Compte cité
select t.id from totaux_paie_mois t join users r on r.id = t.saisi_par where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from totaux_paie_mois t join users r on r.id = t.membre_id where r.societe_id <> t.cabinet_id;
-- Société visée
select t.id from totaux_paie_mois t join societes r on r.id = t.cabinet_id where r.type_activite <> 'cabinet';
```
