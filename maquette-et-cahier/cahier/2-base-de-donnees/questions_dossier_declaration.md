# `questions_dossier_declaration`

- Partie : [14 · Échanges entre le cabinet et le client lié (M18)](partie-14-echanges-cabinet-client.md)
- Niveau : Lien (société cliente)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 15 : les questions du dossier de l'expert-comptable déclaré, données de la société, copiés dans le dossier du cabinet au rattachement (Q15.1, option recommandée ; M15.39)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Lien (société cliente) · portée `SOCIETE`
- Modèle et scope : QuestionDossierDeclaration · BelongsToSociete (société cliente)
- État : nouvelle
- Source : étude de la partie 15 (Q15.1, option recommandée ; M15.39)
- Rôle : Une question de l'expert-comptable déclaré sur la comptabilité de la société, et la réponse de la société.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique ; désigne la question dans les écrans |
| `societe_id` | bigint | non | — | société cliente |
| `lien_id` | bigint | non | — | déclaration de l'expert-comptable |
| `cible_type` | varchar(30) | oui | — | operation_bancaire, charge |
| `cible_id` | bigint | oui | — |  |
| `texte` | text | non | — |  |
| `nature` | varchar(10) | non | general | general ou paie ; « Paie » ne se retire jamais (D2 de l'étude de la partie 15) |
| `statut` | varchar(10) | non | posee | posee, repondue, close |
| `echeance` | date | oui | — | réponse attendue avant cette date, au calendrier du territoire du siège de la société |
| `relancee_le` | timestamptz | oui | — | une relance par jour au plus |
| `relances` | smallint | non | 0 | nombre de relances |
| `posee_par` | bigint | non | — | compte de l'expert-comptable déclaré |
| `posee_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `reponse` | text | oui | — |  |
| `repondue_par` | bigint | oui | — | compte de la société |
| `repondue_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `repondue_le` | timestamptz | oui | — |  |
| `close_le` | timestamptz | oui | — |  |
| `close_par` | bigint | oui | — | compte de l'expert-comptable déclaré |
| `close_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `piece_deposee_id` | bigint | oui | — | premier fichier joint à la réponse ; les autres fichiers du même envoi se lisent par `pieces_deposees.envoi` |
| `copie_le` | timestamptz | oui | — | instant de la copie dans le dossier du cabinet, au rattachement de la déclaration ; une seule fois |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (uuid)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (societe_id, posee_par) → users (societe_id, id)
  - (societe_id, repondue_par) → users (societe_id, id)
  - (societe_id, close_par) → users (societe_id, id)
  - (societe_id, piece_deposee_id) → pieces_deposees (societe_id, id)
- Contraintes : 
  - `questions_dossier_declaration_nature_connue` : `nature IN ('general', 'paie')`
  - `questions_dossier_declaration_statut_connu` : `statut IN ('posee', 'repondue', 'close')`
  - `questions_dossier_declaration_cible_entiere` : `(cible_type IS NULL) = (cible_id IS NULL)`
  - `questions_dossier_declaration_reponse_entiere` : `(reponse IS NULL) = (repondue_le IS NULL) AND (reponse IS NULL) = (repondue_par IS NULL)`
  - `questions_dossier_declaration_close_entiere` : `(statut = 'close') = (close_le IS NOT NULL) AND (close_le IS NULL) = (close_par IS NULL)`
  - `questions_dossier_declaration_relances_au_moins_0` : `relances >= 0`
- Déclencheurs : 
  - `questions_dossier_declaration_paie_jamais_retiree`
  - `questions_dossier_declaration_d_une_declaration`
- questions_dossier_declaration_paie_jamais_retiree : refuse le passage de nature de paie à general.
- questions_dossier_declaration_d_une_declaration : refuse une question dont le lien n'est pas une déclaration (`liens_cabinet` à l'état `declare`) au moment de son inscription, et un second `copie_le`.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'questions_dossier_declaration' where not exists (select 1 from pg_constraint c where c.conrelid = 'questions_dossier_declaration'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from questions_dossier_declaration t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from questions_dossier_declaration t join users r on r.id = t.posee_par where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from questions_dossier_declaration t join users r on r.id = t.repondue_par where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from questions_dossier_declaration t join users r on r.id = t.close_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from questions_dossier_declaration t join pieces_deposees r on r.id = t.piece_deposee_id where r.societe_id <> t.societe_id;
-- Références polymorphes
-- questions_dossier_declaration.cible : une ligne de la même société
select t.id from questions_dossier_declaration t where t.cible_type is not null and not exists (select 1 from operations_bancaires r where t.cible_type = 'operation_bancaire' and r.id = t.cible_id and r.societe_id = t.societe_id union all select 1 from charges r where t.cible_type = 'charge' and r.id = t.cible_id and r.societe_id = t.societe_id);
```
