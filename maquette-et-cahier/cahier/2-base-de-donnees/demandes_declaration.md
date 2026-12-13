# `demandes_declaration`

- Partie : [14 · Échanges entre le cabinet et le client lié (M18)](partie-14-echanges-cabinet-client.md)
- Niveau : Lien (société cliente)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 15 : les demandes de documents de l'expert-comptable déclaré, données de la société, copiés dans le dossier du cabinet au rattachement (Q15.1, option recommandée ; M15.39)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Lien (société cliente) · portée `SOCIETE`
- Modèle et scope : DemandeDeclaration · BelongsToSociete (société cliente)
- État : nouvelle
- Source : étude de la partie 15 (Q15.1, option recommandée ; M15.39)
- Rôle : Un document que l'expert-comptable déclaré demande à la société, à l'endroit qu'il concerne ou pour une période.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique ; désigne la demande dans les écrans |
| `societe_id` | bigint | non | — | société cliente |
| `lien_id` | bigint | non | — | déclaration de l'expert-comptable |
| `cible_type` | varchar(30) | oui | — | operation_bancaire, charge ; vide pour une période |
| `cible_id` | bigint | oui | — |  |
| `periode_du` | date | oui | — | début de la période visée |
| `periode_au` | date | oui | — | fin de la période visée |
| `objet` | varchar(255) | non | — |  |
| `texte` | text | oui | — |  |
| `nature` | varchar(10) | non | general | general ou paie ; « Paie » ne se retire jamais (D2 de l'étude de la partie 15) |
| `statut` | varchar(20) | non | demandee | demandee, recue, sans_document, traitee, annulee, close_lien_termine |
| `echeance` | date | oui | — | réponse attendue avant cette date, au calendrier du territoire du siège de la société |
| `relancee_le` | timestamptz | oui | — | une relance par jour au plus |
| `relances` | smallint | non | 0 | nombre de relances |
| `motif_sans_document` | text | oui | — | mot obligatoire de « Je n'ai pas ce document » |
| `motif_redemande` | text | oui | — | mot obligatoire de « Redemander » |
| `annulee_par` | bigint | oui | — | compte de l'expert-comptable déclaré |
| `annulee_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `fil_id` | bigint | oui | — | fil où la demande se discute |
| `piece_deposee_id` | bigint | oui | — | premier fichier déposé à l'endroit de la demande ; les autres fichiers du même envoi se lisent par `pieces_deposees.envoi` |
| `demandee_par` | bigint | non | — | compte de l'expert-comptable déclaré |
| `demandee_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `copie_le` | timestamptz | oui | — | instant de la copie dans le dossier du cabinet, au rattachement de la déclaration ; une seule fois |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (uuid)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (societe_id, demandee_par) → users (societe_id, id)
  - (societe_id, annulee_par) → users (societe_id, id)
  - (societe_id, fil_id) → fils_declaration (societe_id, id)
  - (societe_id, piece_deposee_id) → pieces_deposees (societe_id, id)
- Contraintes : 
  - `demandes_declaration_nature_connue` : `nature IN ('general', 'paie')`
  - `demandes_declaration_statut_connu` : `statut IN ('demandee', 'recue', 'sans_document', 'traitee', 'annulee', 'close_lien_termine')`
  - `demandes_declaration_cible_ou_periode` : `(cible_type IS NULL) = (cible_id IS NULL) AND (cible_type IS NOT NULL OR (periode_du IS NOT NULL AND periode_au IS NOT NULL AND periode_du <= periode_au))`
  - `demandes_declaration_recue_avec_sa_piece` : `(statut <> 'recue' OR piece_deposee_id IS NOT NULL) AND (statut <> 'demandee' OR piece_deposee_id IS NULL)`
  - `demandes_declaration_sans_document_avec_son_mot` : `statut <> 'sans_document' OR motif_sans_document IS NOT NULL`
  - `demandes_declaration_annulee_entiere` : `(statut = 'annulee') = (annulee_par IS NOT NULL) AND (annulee_par IS NULL) = (annulee_par_nom IS NULL)`
  - `demandes_declaration_relances_au_moins_0` : `relances >= 0`
- Déclencheurs : 
  - `demandes_declaration_paie_jamais_retiree`
  - `demandes_declaration_d_une_declaration`
- demandes_declaration_paie_jamais_retiree : refuse le passage de nature de paie à general.
- demandes_declaration_d_une_declaration : refuse une demande dont le lien n'est pas une déclaration (`liens_cabinet` à l'état `declare`) au moment de son inscription, et un second `copie_le`.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'demandes_declaration' where not exists (select 1 from pg_constraint c where c.conrelid = 'demandes_declaration'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from demandes_declaration t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from demandes_declaration t join users r on r.id = t.demandee_par where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from demandes_declaration t join users r on r.id = t.annulee_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from demandes_declaration t join fils_declaration r on r.id = t.fil_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from demandes_declaration t join pieces_deposees r on r.id = t.piece_deposee_id where r.societe_id <> t.societe_id;
-- Références polymorphes
-- demandes_declaration.cible : une ligne de la même société
select t.id from demandes_declaration t where t.cible_type is not null and not exists (select 1 from operations_bancaires r where t.cible_type = 'operation_bancaire' and r.id = t.cible_id and r.societe_id = t.societe_id union all select 1 from charges r where t.cible_type = 'charge' and r.id = t.cible_id and r.societe_id = t.societe_id);
```
