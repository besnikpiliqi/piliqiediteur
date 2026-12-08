# `demandes_documents`

- Partie : [14 · Échanges entre le cabinet et le client lié (M18)](partie-14-echanges-cabinet-client.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : RG-M18-06 ; EF-M18-13 ; EF-M03-07 ; S115

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : DemandeDocument · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : RG-M18-06 ; EF-M18-13 ; EF-M03-07 ; S115
- Rôle : Un document demandé au client, à l'endroit qu'il concerne.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `cible_type` | varchar(30) | non | — | operation_bancaire, piece_manquante, question_revision, ecriture |
| `cible_id` | bigint | non | — |  |
| `objet` | varchar(255) | non | — |  |
| `statut` | varchar(15) | non | demandee | demandee, recue, traitee |
| `relancee_le` | timestamptz | oui | — | une relance par jour au plus (S115) |
| `client_societe_id` | bigint | oui | — | pont vers la société cliente |
| `lien_id` | bigint | oui | — |  |
| `piece_deposee_id` | bigint | oui | — | document déposé à l'endroit de la demande |
| `demandee_par` | bigint | non | — | compte auteur |
| `demandee_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, demandee_par) → users (societe_id, id)
  - (client_societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (societe_id, lien_id) → liens_cabinet (cabinet_id, id)
  - (client_societe_id, piece_deposee_id) → pieces_deposees (societe_id, id)
- Contraintes : 
  - `demandes_documents_statut_connu` : `statut IN ('demandee', 'recue', 'traitee')`
  - `demandes_documents_recue_avec_sa_piece` : `(statut = 'demandee') = (piece_deposee_id IS NULL)`
- Déclencheurs : aucun

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'demandes_documents' where not exists (select 1 from pg_constraint c where c.conrelid = 'demandes_documents'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from demandes_documents t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from demandes_documents t join users r on r.id = t.demandee_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from demandes_documents t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.client_societe_id;
-- Référence entre lignes
select t.id from demandes_documents t join liens_cabinet r on r.id = t.lien_id where r.cabinet_id <> t.societe_id;
-- Référence entre lignes
select t.id from demandes_documents t join pieces_deposees r on r.id = t.piece_deposee_id where r.societe_id <> t.client_societe_id;
-- Références polymorphes
-- demandes_documents.cible : une ligne du même dossier du cabinet
select t.id from demandes_documents t where not exists (select 1 from operations_bancaires_dossier r where t.cible_type = 'operation_bancaire' and r.id = t.cible_id and r.societe_id = t.societe_id and r.dossier_id = t.dossier_id union all select 1 from pieces_dossier r where t.cible_type = 'piece_manquante' and r.id = t.cible_id and r.societe_id = t.societe_id and r.dossier_id = t.dossier_id union all select 1 from points_en_suspens r where t.cible_type = 'question_revision' and r.id = t.cible_id and r.societe_id = t.societe_id and r.dossier_id = t.dossier_id union all select 1 from ecritures r where t.cible_type = 'ecriture' and r.id = t.cible_id and r.societe_id = t.societe_id and r.dossier_id = t.dossier_id);
```
