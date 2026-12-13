# `questions_dossier`

- Partie : [14 · Échanges entre le cabinet et le client lié (M18)](partie-14-echanges-cabinet-client.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M03-09 ; EF-M05-07 ; EF-M11-06 ; EF-M18-04 ; RG-M18-02 ; étude de la partie 15 : uuid, état, date attendue, relances, nature « Paie », réponse par clé composée (M15.31, M15.32, M15.38, D2)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : QuestionDossier · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M03-09 ; EF-M05-07 ; EF-M11-06 ; EF-M18-04 ; RG-M18-02 ; étude de la partie 15 (M15.31, M15.32, M15.38, D2)
- Rôle : Une question du cabinet sur son dossier et la réponse du client.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique ; désigne la question dans les écrans |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `cible_type` | varchar(30) | non | — | piece, operation_bancaire, ecriture, revision |
| `cible_id` | bigint | non | — |  |
| `texte` | text | non | — |  |
| `nature` | varchar(10) | non | general | general ou paie ; « Paie » ne se retire jamais (D2 de l'étude de la partie 15) |
| `statut` | varchar(10) | non | posee | posee, repondue, close |
| `echeance` | date | oui | — | réponse attendue avant cette date, au calendrier du territoire du siège de la société cliente |
| `relancee_le` | timestamptz | oui | — | une relance par jour au plus (Q15.3 de l'étude de la partie 15) |
| `relances` | smallint | non | 0 | nombre de relances |
| `posee_par` | bigint | non | — | compte auteur |
| `posee_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `reponse` | text | oui | — |  |
| `repondue_par` | bigint | oui | — | compte de la société cliente |
| `repondue_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `repondue_le` | timestamptz | oui | — |  |
| `close_le` | timestamptz | oui | — |  |
| `close_par` | bigint | oui | — | compte du cabinet |
| `close_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `client_societe_id` | bigint | non | — | pont vers la société cliente |
| `lien_id` | bigint | non | — |  |
| `piece_deposee_id` | bigint | oui | — | premier fichier joint à la réponse ; les autres fichiers du même envoi se lisent par `pieces_deposees.envoi` |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (uuid)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, posee_par) → users (societe_id, id)
  - (client_societe_id, repondue_par) → users (societe_id, id)
  - (societe_id, close_par) → users (societe_id, id)
  - (client_societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (societe_id, lien_id) → liens_cabinet (cabinet_id, id)
  - (client_societe_id, piece_deposee_id) → pieces_deposees (societe_id, id)
- Contraintes : 
  - `questions_dossier_nature_connue` : `nature IN ('general', 'paie')`
  - `questions_dossier_statut_connu` : `statut IN ('posee', 'repondue', 'close')`
  - `questions_dossier_reponse_entiere` : `(reponse IS NULL) = (repondue_le IS NULL) AND (reponse IS NULL) = (repondue_par IS NULL)`
  - `questions_dossier_close_entiere` : `(statut = 'close') = (close_le IS NOT NULL) AND (close_le IS NULL) = (close_par IS NULL)`
  - `questions_dossier_relances_au_moins_0` : `relances >= 0`
- Déclencheurs : 
  - `questions_dossier_paie_jamais_retiree`
- questions_dossier_paie_jamais_retiree : refuse le passage de nature de paie à general.
- La réponse vise le compte de la société cliente par sa clé composée ; la clé simple `repondue_par` et sa garde `questions_dossier_reponse_du_client_lie` disparaissent (étude de la partie 15, C15.5, M15.32).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'questions_dossier' where not exists (select 1 from pg_constraint c where c.conrelid = 'questions_dossier'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from questions_dossier t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from questions_dossier t join users r on r.id = t.posee_par where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from questions_dossier t join users r on r.id = t.repondue_par where r.societe_id is distinct from t.client_societe_id;
-- Compte cité
select t.id from questions_dossier t join users r on r.id = t.close_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from questions_dossier t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.client_societe_id;
-- Référence entre lignes
select t.id from questions_dossier t join liens_cabinet r on r.id = t.lien_id where r.cabinet_id <> t.societe_id;
-- Référence entre lignes
select t.id from questions_dossier t join pieces_deposees r on r.id = t.piece_deposee_id where r.societe_id <> t.client_societe_id;
-- Références polymorphes
-- questions_dossier.cible : une ligne du même dossier du cabinet
select t.id from questions_dossier t where not exists (select 1 from pieces_dossier r where t.cible_type = 'piece' and r.id = t.cible_id and r.societe_id = t.societe_id and r.dossier_id = t.dossier_id union all select 1 from operations_bancaires_dossier r where t.cible_type = 'operation_bancaire' and r.id = t.cible_id and r.societe_id = t.societe_id and r.dossier_id = t.dossier_id union all select 1 from ecritures r where t.cible_type = 'ecriture' and r.id = t.cible_id and r.societe_id = t.societe_id and r.dossier_id = t.dossier_id union all select 1 from revisions_cycle r where t.cible_type = 'revision' and r.id = t.cible_id and r.societe_id = t.societe_id and r.dossier_id = t.dossier_id);
```
