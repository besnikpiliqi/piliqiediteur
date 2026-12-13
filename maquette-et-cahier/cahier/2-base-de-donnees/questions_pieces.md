# `questions_pieces`

- Partie : [4 · Ventes et achats vus par le cabinet](partie-04-ventes-et-achats-vus-par-le-cabinet.md)
- Niveau : Lien (société cliente)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M18-04 ; EF-M18-18 ; S78 ; cahier, partie 3 de la version du 6 décembre 2026 ; étude de la partie 15 : uuid, état, date attendue, relances (M15.31, M15.38)
- Voir aussi : [Revue des tables qui ouvraient les établissements au cabinet et à l'expert-comptable](partie-03-cabinet-et-dossiers.md)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Lien (société cliente) · portée `SOCIETE`
- Modèle et scope : QuestionPiece · BelongsToSociete (société cliente)
- État : nouvelle
- Source : EF-M18-04 ; EF-M18-18 ; S78 ; cahier, partie 3 de la version du 6 décembre 2026 ; étude de la partie 15 (M15.31, M15.38)
- Rôle : Une question du cabinet lié ou de l'expert-comptable déclaré sur une pièce suivie, et la réponse du client.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique ; désigne la question dans les écrans |
| `societe_id` | bigint | non | — | société cliente |
| `cabinet_id` | bigint | oui | — | société du cabinet du lien ; vide pour une déclaration |
| `lien_id` | bigint | non | — | lien entre le cabinet et le client, ou déclaration de l'expert-comptable (`liens_cabinet` à l'état `declare`) |
| `suivi_piece_id` | bigint | non | — | pièce suivie |
| `texte` | text | non | — | question du cabinet |
| `posee_par` | bigint | oui | — | compte du cabinet, pour un lien |
| `posee_par_expert` | bigint | oui | — | compte de l'expert-comptable de la société, pour une déclaration |
| `posee_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `posee_le` | timestamptz | non | — |  |
| `statut` | varchar(10) | non | posee | posee, repondue, close ; close quand sa pièce est marquée « Traitée » (`cabinets.md`) |
| `echeance` | date | oui | — | réponse attendue avant cette date, au calendrier du territoire du siège de la société |
| `relancee_le` | timestamptz | oui | — | une relance par jour au plus |
| `relances` | smallint | non | 0 | nombre de relances |
| `reponse` | text | oui | — |  |
| `repondue_par` | bigint | oui | — | compte du client qui voit la pièce (S78) |
| `repondue_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `repondue_le` | timestamptz | oui | — |  |
| `piece_deposee_id` | bigint | oui | — | pièce jointe à la réponse |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (cabinet_id, id)
  - (uuid)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (cabinet_id, lien_id) → liens_cabinet (cabinet_id, id)
  - (societe_id, suivi_piece_id) → suivis_pieces_cabinet (societe_id, id)
  - (cabinet_id, posee_par) → users (societe_id, id)
  - (societe_id, posee_par_expert) → users (societe_id, id)
  - (societe_id, repondue_par) → users (societe_id, id)
  - (societe_id, piece_deposee_id) → pieces_deposees (societe_id, id)
  - cabinet_id → societes (id)
- Contraintes : 
  - `questions_pieces_reponse_entiere` : `(reponse IS NULL) = (repondue_le IS NULL) AND (reponse IS NULL) = (repondue_par IS NULL)`
  - `questions_pieces_statut_connu` : `statut IN ('posee', 'repondue', 'close')`
  - `questions_pieces_relances_au_moins_0` : `relances >= 0`
  - `questions_pieces_un_auteur_de_son_cote` : `(cabinet_id IS NOT NULL) = (posee_par IS NOT NULL) AND (cabinet_id IS NULL) = (posee_par_expert IS NOT NULL)`
- Déclencheurs : 
  - `questions_pieces_reponse_d_un_compte_qui_voit_la_piece`
  - `questions_pieces_texte_fige`
- Répond tout compte de la société qui voit la pièce visée ; un compte ne voit que les questions des pièces qu'il voit (S78).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'questions_pieces' where not exists (select 1 from pg_constraint c where c.conrelid = 'questions_pieces'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from questions_pieces t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from questions_pieces t join liens_cabinet r on r.id = t.lien_id where r.cabinet_id is distinct from t.cabinet_id;
-- Référence entre lignes
select t.id from questions_pieces t join suivis_pieces_cabinet r on r.id = t.suivi_piece_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from questions_pieces t join users r on r.id = t.posee_par where t.cabinet_id is null or r.societe_id <> t.cabinet_id;
-- Compte cité
select t.id from questions_pieces t join users r on r.id = t.posee_par_expert where t.cabinet_id is not null or r.societe_id <> t.societe_id;
-- Compte cité
select t.id from questions_pieces t join users r on r.id = t.repondue_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from questions_pieces t join pieces_deposees r on r.id = t.piece_deposee_id where r.societe_id <> t.societe_id;
-- Société visée
select t.id from questions_pieces t join societes r on r.id = t.cabinet_id where r.type_activite <> 'cabinet';
```
