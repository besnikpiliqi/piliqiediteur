# `demandes_documents`

- Partie : [14 · Échanges entre le cabinet et le client lié (M18)](partie-14-echanges-cabinet-client.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : RG-M18-06 ; EF-M18-13 ; EF-M03-07 ; S115 ; étude de la partie 15 : uuid, texte, date attendue, période, états « Sans document », « Annulée » et « Close, lien terminé », relances, « Redemander », nature « Paie », fil (M15.31, M15.37, D2)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : DemandeDocument · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : RG-M18-06 ; EF-M18-13 ; EF-M03-07 ; S115 ; étude de la partie 15 (M15.31, M15.37, D2)
- Rôle : Un document demandé au client, à l'endroit qu'il concerne.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique ; désigne la demande dans les écrans |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `cible_type` | varchar(30) | oui | — | operation_bancaire, piece_manquante, question_revision, ecriture ; vide pour une période |
| `cible_id` | bigint | oui | — |  |
| `periode_du` | date | oui | — | début de la période visée |
| `periode_au` | date | oui | — | fin de la période visée |
| `objet` | varchar(255) | non | — |  |
| `texte` | text | oui | — |  |
| `nature` | varchar(10) | non | general | general ou paie ; « Paie » ne se retire jamais (D2 de l'étude de la partie 15) |
| `statut` | varchar(20) | non | demandee | demandee, recue, sans_document, traitee, annulee, close_lien_termine |
| `echeance` | date | oui | — | réponse attendue avant cette date, au calendrier du territoire du siège de la société cliente |
| `relancee_le` | timestamptz | oui | — | une relance par jour au plus (S115 ; Q15.3 de l'étude de la partie 15) |
| `relances` | smallint | non | 0 | nombre de relances |
| `motif_sans_document` | text | oui | — | mot obligatoire de « Je n'ai pas ce document » |
| `motif_redemande` | text | oui | — | mot obligatoire de « Redemander » |
| `annulee_par` | bigint | oui | — | compte du cabinet : l'auteur, le chef de mission ou le signataire |
| `annulee_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `fil_id` | bigint | oui | — | fil où la demande se discute |
| `client_societe_id` | bigint | non | — | pont vers la société cliente |
| `lien_id` | bigint | non | — |  |
| `piece_deposee_id` | bigint | oui | — | premier fichier déposé à l'endroit de la demande ; les autres fichiers du même envoi se lisent par `pieces_deposees.envoi` |
| `demandee_par` | bigint | non | — | compte auteur |
| `demandee_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (uuid)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, demandee_par) → users (societe_id, id)
  - (societe_id, annulee_par) → users (societe_id, id)
  - (societe_id, fil_id) → fils_messages (societe_id, id)
  - (client_societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (societe_id, lien_id) → liens_cabinet (cabinet_id, id)
  - (client_societe_id, piece_deposee_id) → pieces_deposees (societe_id, id)
- Contraintes : 
  - `demandes_documents_nature_connue` : `nature IN ('general', 'paie')`
  - `demandes_documents_statut_connu` : `statut IN ('demandee', 'recue', 'sans_document', 'traitee', 'annulee', 'close_lien_termine')`
  - `demandes_documents_cible_ou_periode` : `(cible_type IS NULL) = (cible_id IS NULL) AND (cible_type IS NOT NULL OR (periode_du IS NOT NULL AND periode_au IS NOT NULL AND periode_du <= periode_au))`
  - `demandes_documents_recue_avec_sa_piece` : `(statut <> 'recue' OR piece_deposee_id IS NOT NULL) AND (statut <> 'demandee' OR piece_deposee_id IS NULL)`
  - `demandes_documents_sans_document_avec_son_mot` : `statut <> 'sans_document' OR motif_sans_document IS NOT NULL`
  - `demandes_documents_annulee_entiere` : `(statut = 'annulee') = (annulee_par IS NOT NULL) AND (annulee_par IS NULL) = (annulee_par_nom IS NULL)`
  - `demandes_documents_relances_au_moins_0` : `relances >= 0`
- Déclencheurs : 
  - `demandes_documents_paie_jamais_retiree`
- demandes_documents_paie_jamais_retiree : refuse le passage de nature de paie à general.
- « Redemander » remet la demande à `demandee`, vide `piece_deposee_id` et garde son mot ; le dépôt refusé reste dans `pieces_deposees` (étude de la partie 15, M15.9, M15.37).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'demandes_documents' where not exists (select 1 from pg_constraint c where c.conrelid = 'demandes_documents'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from demandes_documents t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from demandes_documents t join users r on r.id = t.demandee_par where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from demandes_documents t join users r on r.id = t.annulee_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from demandes_documents t join fils_messages r on r.id = t.fil_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from demandes_documents t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.client_societe_id;
-- Référence entre lignes
select t.id from demandes_documents t join liens_cabinet r on r.id = t.lien_id where r.cabinet_id <> t.societe_id;
-- Référence entre lignes
select t.id from demandes_documents t join pieces_deposees r on r.id = t.piece_deposee_id where r.societe_id <> t.client_societe_id;
-- Références polymorphes
-- demandes_documents.cible : une ligne du même dossier du cabinet
select t.id from demandes_documents t where t.cible_type is not null and not exists (select 1 from operations_bancaires_dossier r where t.cible_type = 'operation_bancaire' and r.id = t.cible_id and r.societe_id = t.societe_id and r.dossier_id = t.dossier_id union all select 1 from pieces_dossier r where t.cible_type = 'piece_manquante' and r.id = t.cible_id and r.societe_id = t.societe_id and r.dossier_id = t.dossier_id union all select 1 from points_en_suspens r where t.cible_type = 'question_revision' and r.id = t.cible_id and r.societe_id = t.societe_id and r.dossier_id = t.dossier_id union all select 1 from ecritures r where t.cible_type = 'ecriture' and r.id = t.cible_id and r.societe_id = t.societe_id and r.dossier_id = t.dossier_id);
```
