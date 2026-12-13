# `distributions`

- Partie : [15 · Autres missions du cabinet (M19 à M25)](partie-15-autres-missions-du-cabinet.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 18 : la distribution de dividendes notée avec la décision qui la prend, sa mise en paiement sous neuf mois, ligne de la société (D4, Q18.3, option recommandée ; C18.6)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : Distribution · BelongsToSociete
- État : nouvelle
- Source : étude de la partie 18 (D4, Q18.3, C18.6) ; `missions-du-cabinet.md`, « Dividendes »
- Rôle : Une distribution de dividendes ou un acompte sur dividende, notée avec la décision des associés qui la prend ; une seule par décision.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — |  |
| `societe_id` | bigint | non | — | société qui tient la ligne : la société cliente, ou la société du cabinet pour un dossier non lié |
| `dossier_id` | bigint | oui | — | dossier non lié du cabinet, quand la ligne est au cabinet ; vide pour une ligne de la société cliente |
| `decision_id` | bigint | non | — | décision des associés qui la prend |
| `nature` | varchar(25) | non | — | dividende ou acompte_sur_dividende |
| `exercice` | date | non | — | date de clôture de l'exercice dont le résultat est distribué |
| `montant_total` | bigint | non | — | centimes |
| `mise_en_paiement_avant` | date | non | — | neuf mois après la clôture (C. com., L. 232-13) |
| `mise_en_paiement_le` | date | non | — | date de mise en paiement décidée |
| `decision_justice_chemin` | varchar(255) | oui | — | décision de justice qui prolonge le délai, en pièce |
| `decision_justice_empreinte` | char(64) | oui | — |  |
| `cabinet_id` | bigint | oui | — | société du cabinet lié, quand un de ses membres écrit par le lien |
| `lien_id` | bigint | oui | — | lien entre le cabinet et la société cliente, quand un membre du cabinet écrit |
| `saisi_par` | bigint | oui | — | compte de la société qui tient la ligne : propriétaire ou expert-comptable déclaré de la société cliente, ou membre du cabinet pour un dossier non lié |
| `membre_id` | bigint | oui | — | membre du cabinet lié qui écrit par le lien actif |
| `auteur_nom` | varchar(255) | non | — | nom de l'auteur, figé |
| `auteur_qualite` | varchar(20) | non | — | proprietaire, expert_comptable, juriste ou signataire |
| `created_at` | timestamptz | non | — | instant de la note |

- Unicités : 
  - (societe_id, id)
  - (uuid)
  - distributions_une_par_decision : (societe_id, decision_id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, decision_id) → decisions_associes (societe_id, id)
  - (societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (cabinet_id, lien_id) → liens_cabinet (cabinet_id, id)
  - (societe_id, saisi_par) → users (societe_id, id)
  - (cabinet_id, membre_id) → users (societe_id, id)
  - cabinet_id → societes (id)
- Contraintes : 
  - `distributions_nature_connue` : `nature IN ('dividende', 'acompte_sur_dividende')`
  - `distributions_montant_positif` : `montant_total > 0`
  - `distributions_neuf_mois` : `mise_en_paiement_le <= mise_en_paiement_avant OR decision_justice_chemin IS NOT NULL`
  - `distributions_decision_de_justice_entiere` : `(decision_justice_chemin IS NULL) = (decision_justice_empreinte IS NULL)`
  - `distributions_un_auteur` : `(saisi_par IS NULL OR membre_id IS NULL) AND (membre_id IS NULL) = (lien_id IS NULL) AND (lien_id IS NULL) = (cabinet_id IS NULL) AND (dossier_id IS NULL OR lien_id IS NULL)`
  - `distributions_qualite_connue` : `(saisi_par IS NOT NULL OR membre_id IS NOT NULL) AND auteur_qualite IN ('proprietaire', 'expert_comptable', 'juriste', 'signataire') AND (dossier_id IS NOT NULL OR (membre_id IS NOT NULL) = (auteur_qualite IN ('juriste', 'signataire')))`
- Déclencheurs : 
  - `distributions_ajout_seul_update`
  - `distributions_ajout_seul_delete`
  - `distributions_ajout_seul_truncate`
  - `distributions_d_un_lien_actif`
- Ce que font ses déclencheurs :
  - `distributions_d_un_lien_actif` : refuse une distribution par un membre du cabinet quand son lien n'est pas actif, ou quand le partage « juridique » n'est pas accordé ; refuse aussi une ligne d'un établissement que le lien n'ouvre pas.
- Index : (societe_id, exercice), pour « Associés et dividendes » (`developpement.md`, « Paie et vie sociale de la société »).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'distributions' where not exists (select 1 from pg_constraint c where c.conrelid = 'distributions'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from distributions t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Société visée
select t.id from distributions t join societes r on r.id = t.societe_id where t.dossier_id is not null and r.type_activite <> 'cabinet';
-- Référence entre lignes
select t.id from distributions t join decisions_associes r on r.id = t.decision_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from distributions t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from distributions t join liens_cabinet r on r.id = t.lien_id where r.cabinet_id <> t.cabinet_id;
-- Compte cité
select t.id from distributions t join users r on r.id = t.saisi_par where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from distributions t join users r on r.id = t.membre_id where r.societe_id <> t.cabinet_id;
-- Société visée
select t.id from distributions t join societes r on r.id = t.cabinet_id where r.type_activite <> 'cabinet';
```
