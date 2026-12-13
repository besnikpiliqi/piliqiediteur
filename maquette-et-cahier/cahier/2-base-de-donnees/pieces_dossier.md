# `pieces_dossier`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M03-01, EF-M03-02, EF-M03-03, EF-M03-10, EF-M03-11 ; S90 ; RG-LI-03, RG-LI-05 ; étude de la partie 16 : clé au dossier (M16.44), uuid (M16.45), motif de classement (Q16.3), index partiel (M16.50)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : PieceDossier · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M03-01, EF-M03-02, EF-M03-03, EF-M03-10, EF-M03-11 ; S90 ; RG-LI-03, RG-LI-05 ; étude de la partie 16 (M16.44, M16.45)
- Étude : à revoir après l'étude des points de loi S10 à S26
- Rôle : Une pièce dans la file de pré-comptabilisation du dossier.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique ; désigne la pièce dans les écrans |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `origine` | varchar(20) | non | — | depot_cabinet, espace_societe, application, email, plateforme_agreee, ventes_et_achats, charge |
| `nature` | varchar(20) | non | — | facture_achat, facture_vente, justificatif, releve, contrat, statuts, proces_verbal |
| `nom` | varchar(255) | oui | — | fichier déposé par le cabinet |
| `type_mime` | varchar(30) | oui | — |  |
| `taille` | integer | oui | — |  |
| `empreinte` | char(64) | oui | — |  |
| `chemin` | varchar(255) | oui | — |  |
| `client_societe_id` | bigint | oui | — | pont vers la société cliente |
| `lien_id` | bigint | oui | — |  |
| `piece_deposee_id` | bigint | oui | — | justificatif déposé par le client |
| `suivi_piece_id` | bigint | oui | — | pièce d'un établissement, par son suivi |
| `charge_id` | bigint | oui | — | charge de la société cliente |
| `statut` | varchar(20) | non | a_traiter | a_traiter, proposee, comptabilisee, doublon, classee |
| `motif_classement` | varchar(255) | oui | — | motif écrit d'une pièce classée sans écriture |
| `lecture` | jsonb | oui | — | lecture automatique : fournisseur, numéro, dates, montants, score |
| `deposee_par` | bigint | oui | — | compte auteur |
| `deposee_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (societe_id, dossier_id, id)
  - (uuid)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, deposee_par) → users (societe_id, id)
  - (client_societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (societe_id, lien_id) → liens_cabinet (cabinet_id, id)
  - (client_societe_id, piece_deposee_id) → pieces_deposees (societe_id, id)
  - (societe_id, suivi_piece_id) → suivis_pieces_cabinet (cabinet_id, id)
  - (client_societe_id, charge_id) → charges (societe_id, id)
- Contraintes : 
  - `pieces_dossier_une_source` : `num_nonnulls(chemin, piece_deposee_id, suivi_piece_id, charge_id) = 1`
  - `pieces_dossier_pont_entier` : `(piece_deposee_id IS NULL AND charge_id IS NULL) OR (client_societe_id IS NOT NULL AND lien_id IS NOT NULL)`
  - `pieces_dossier_statut_connu` : `statut IN ('a_traiter', 'proposee', 'comptabilisee', 'doublon', 'classee')`
  - `pieces_dossier_classee_motivee` : `statut <> 'classee' OR motif_classement IS NOT NULL`
- Déclencheurs : 
  - `pieces_dossier_jamais_effacee_une_fois_comptabilisee`
- Un document n'est enregistré qu'une fois (RG-LI-03) : une pièce du client se vise par le pont, jamais copiée.
- Les factures électroniques d'autres plateformes agréées, pour un dossier non lié (S90), arrivent avec origine plateforme_agreee.
- S26 (original gardé) est à revoir après l'étude des points de loi.
- Index partiel (societe_id, dossier_id, created_at) où statut IN ('a_traiter', 'proposee') (M16.50 de l'étude de la partie 16).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'pieces_dossier' where not exists (select 1 from pg_constraint c where c.conrelid = 'pieces_dossier'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from pieces_dossier t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from pieces_dossier t join users r on r.id = t.deposee_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from pieces_dossier t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.client_societe_id;
-- Référence entre lignes
select t.id from pieces_dossier t join liens_cabinet r on r.id = t.lien_id where r.cabinet_id <> t.societe_id;
-- Référence entre lignes
select t.id from pieces_dossier t join pieces_deposees r on r.id = t.piece_deposee_id where r.societe_id <> t.client_societe_id;
-- Référence entre lignes
select t.id from pieces_dossier t join suivis_pieces_cabinet r on r.id = t.suivi_piece_id where r.cabinet_id <> t.societe_id;
-- Référence entre lignes
select t.id from pieces_dossier t join charges r on r.id = t.charge_id where r.societe_id <> t.client_societe_id;
```
