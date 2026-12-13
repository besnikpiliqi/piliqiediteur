# `lignes_distribution`

- Partie : [15 · Autres missions du cabinet (M19 à M25)](partie-15-autres-missions-du-cabinet.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 18 : le montant de chaque associé d'une distribution, son paiement, sa dispense de prélèvement et les montants de la 2777 déposée, notés, jamais calculés (D4, Q18.3, option recommandée ; C18.6)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : LigneDistribution · BelongsToSociete
- État : nouvelle
- Source : étude de la partie 18 (D4, Q18.3, C18.6) ; `missions-du-cabinet.md`, « Dividendes »
- Rôle : Le montant d'un associé dans une distribution, proposé au prorata de ses titres, puis son paiement et sa 2777 notés ; PILIQI ne calcule ni le prélèvement ni les prélèvements sociaux.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — |  |
| `societe_id` | bigint | non | — | société qui tient la distribution |
| `distribution_id` | bigint | non | — |  |
| `associe_id` | bigint | non | — |  |
| `montant` | bigint | non | — | centimes |
| `motif_hors_prorata` | text | oui | — | motif quand le montant n'est pas celui du prorata des titres |
| `personne_physique_en_france` | boolean | non | — | associé personne physique domicilié en France, figé : rappel de la 2777 et de l'IFU |
| `dispense_demandee_le` | date | oui | — | date de la demande de dispense de prélèvement (CGI, art. 242 quater) |
| `paye_le` | date | oui | — |  |
| `declaration_2777_le` | date | oui | — | date de dépôt de la 2777, notée |
| `base_2777` | bigint | oui | — | centimes : base déclarée sur la 2777 |
| `prelevement_2777` | bigint | oui | — | centimes : prélèvement déclaré |
| `prelevements_sociaux_2777` | bigint | oui | — | centimes : prélèvements sociaux déclarés |
| `piece_2777_chemin` | varchar(255) | oui | — |  |
| `piece_2777_empreinte` | char(64) | oui | — |  |
| `cabinet_id` | bigint | oui | — | société du cabinet lié, pour la dernière note d'un de ses membres |
| `lien_id` | bigint | oui | — |  |
| `saisi_par` | bigint | oui | — | compte de la société qui tient la ligne, auteur de la dernière note |
| `membre_id` | bigint | oui | — | membre du cabinet lié, auteur de la dernière note |
| `auteur_nom` | varchar(255) | non | — | nom de l'auteur de la dernière note, figé |
| `created_at` | timestamptz | non | — | création, avec la distribution |
| `updated_at` | timestamptz | oui | — | dernière note |

- Unicités : 
  - (societe_id, id)
  - (uuid)
  - (societe_id, distribution_id, associe_id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, distribution_id) → distributions (societe_id, id)
  - (societe_id, associe_id) → associes (societe_id, id)
  - (societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (cabinet_id, lien_id) → liens_cabinet (cabinet_id, id)
  - (societe_id, saisi_par) → users (societe_id, id)
  - (cabinet_id, membre_id) → users (societe_id, id)
  - cabinet_id → societes (id)
- Contraintes : 
  - `lignes_distribution_montant_positif` : `montant > 0`
  - `lignes_distribution_2777_entiere` : `(declaration_2777_le IS NULL) = (base_2777 IS NULL) AND (base_2777 IS NULL) = (prelevement_2777 IS NULL) AND (prelevement_2777 IS NULL) = (prelevements_sociaux_2777 IS NULL) AND (prelevements_sociaux_2777 IS NULL) = (piece_2777_chemin IS NULL) AND (piece_2777_chemin IS NULL) = (piece_2777_empreinte IS NULL)`
  - `lignes_distribution_2777_apres_paiement` : `declaration_2777_le IS NULL OR paye_le IS NOT NULL`
  - `lignes_distribution_2777_positive` : `base_2777 IS NULL OR (base_2777 >= 0 AND prelevement_2777 >= 0 AND prelevements_sociaux_2777 >= 0)`
  - `lignes_distribution_un_auteur` : `(saisi_par IS NULL) <> (membre_id IS NULL) AND (membre_id IS NULL) = (lien_id IS NULL) AND (lien_id IS NULL) = (cabinet_id IS NULL)`
- Déclencheurs : 
  - `lignes_distribution_notes_seules`
  - `lignes_distribution_sans_suppression_delete`
  - `lignes_distribution_sans_suppression_truncate`
  - `lignes_distribution_d_un_lien_actif`
- Ce que font ses déclencheurs :
  - `lignes_distribution_notes_seules` : une ligne ne change plus, hors la dispense, le paiement et la 2777, chacun posé une fois, et l'auteur de la dernière note.
  - `lignes_distribution_d_un_lien_actif` : refuse une note par un membre du cabinet quand son lien n'est pas actif, ou quand le partage « juridique » n'est pas accordé ; refuse aussi une ligne d'un établissement que le lien n'ouvre pas.
- Index : (societe_id, distribution_id).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'lignes_distribution' where not exists (select 1 from pg_constraint c where c.conrelid = 'lignes_distribution'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from lignes_distribution t join distributions r on r.id = t.distribution_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from lignes_distribution t join associes r on r.id = t.associe_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from lignes_distribution t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from lignes_distribution t join liens_cabinet r on r.id = t.lien_id where r.cabinet_id <> t.cabinet_id;
-- Compte cité
select t.id from lignes_distribution t join users r on r.id = t.saisi_par where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from lignes_distribution t join users r on r.id = t.membre_id where r.societe_id <> t.cabinet_id;
-- Société visée
select t.id from lignes_distribution t join societes r on r.id = t.cabinet_id where r.type_activite <> 'cabinet';
```
