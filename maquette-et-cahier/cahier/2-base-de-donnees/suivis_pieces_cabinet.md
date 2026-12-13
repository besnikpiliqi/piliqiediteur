# `suivis_pieces_cabinet`

- Partie : [4 · Ventes et achats vus par le cabinet](partie-04-ventes-et-achats-vus-par-le-cabinet.md)
- Niveau : Lien et établissement (société cliente)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M18-18 ; S41 ; S130 ; cahier, partie 3 de la version du 6 décembre 2026
- Voir aussi : [Revue des tables qui ouvraient les établissements au cabinet et à l'expert-comptable](partie-03-cabinet-et-dossiers.md)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Lien et établissement (société cliente) · portée `SOCIETE`
- Modèle et scope : SuiviPieceCabinet · BelongsToSociete (société cliente), lecture filtrée par les établissements ouverts au lien
- État : nouvelle
- Source : EF-M18-18 ; S41 ; S130 ; cahier, partie 3 de la version du 6 décembre 2026
- Rôle : Le suivi d'une pièce par le cabinet lié ou par l'expert-comptable déclaré de la société : à traiter, question au client, traitée.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société cliente |
| `cabinet_id` | bigint | oui | — | société du cabinet du lien ; vide pour une déclaration |
| `lien_id` | bigint | non | — | lien entre le cabinet et le client, ou déclaration de l'expert-comptable (`liens_cabinet` à l'état `declare`) |
| `etablissement_id` | bigint | non | — | établissement de la ligne |
| `jour_piece` | date | non | — | jour de la pièce, au calendrier de l'établissement ; borne les comptes du mois |
| `facture_id` | bigint | oui | — | facture ou ticket de vente |
| `avoir_id` | bigint | oui | — |  |
| `paiement_id` | bigint | oui | — |  |
| `cloture_caisse_id` | bigint | oui | — |  |
| `facture_achat_id` | bigint | oui | — | dont un rachat au livre de police |
| `avoir_fournisseur_id` | bigint | oui | — |  |
| `statut` | varchar(20) | non | a_traiter | a_traiter, question ou traitee |
| `traitee_par` | bigint | oui | — | compte du cabinet qui l'a marquée traitée, pour un lien |
| `traitee_par_expert` | bigint | oui | — | compte de l'expert-comptable de la société qui l'a marquée traitée, pour une déclaration |
| `traitee_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `traitee_le` | timestamptz | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (cabinet_id, id)
  - suivis_pieces_cabinet_une_par_piece : (lien_id, etablissement_id, facture_id, avoir_id, paiement_id, cloture_caisse_id, facture_achat_id, avoir_fournisseur_id) NULLS NOT DISTINCT
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (cabinet_id, lien_id) → liens_cabinet (cabinet_id, id)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (etablissement_id, facture_id) → factures (etablissement_id, id)
  - (etablissement_id, avoir_id) → avoirs (etablissement_id, id)
  - (etablissement_id, paiement_id) → paiements (etablissement_id, id)
  - (etablissement_id, cloture_caisse_id) → clotures_caisse (etablissement_id, id)
  - (etablissement_id, facture_achat_id) → factures_achat (etablissement_id, id)
  - (etablissement_id, avoir_fournisseur_id) → avoirs_fournisseur (etablissement_id, id)
  - (cabinet_id, traitee_par) → users (societe_id, id)
  - (societe_id, traitee_par_expert) → users (societe_id, id)
  - cabinet_id → societes (id)
- Contraintes : 
  - `suivis_pieces_cabinet_une_seule_piece` : `num_nonnulls(facture_id, avoir_id, paiement_id, cloture_caisse_id, facture_achat_id, avoir_fournisseur_id) = 1`
  - `suivis_pieces_cabinet_statut_connu` : `statut IN ('a_traiter', 'question', 'traitee')`
  - `suivis_pieces_cabinet_traitee_datee` : `(statut = 'traitee') = (traitee_le IS NOT NULL AND num_nonnulls(traitee_par, traitee_par_expert) = 1)`
  - `suivis_pieces_cabinet_auteur_de_son_cote` : `(traitee_par IS NULL OR cabinet_id IS NOT NULL) AND (traitee_par_expert IS NULL OR cabinet_id IS NULL)`
- Index : (lien_id, etablissement_id, jour_piece, statut), qui compte « Question » et « Traitée » d'un mois (`developpement.md`, « Vitesse »)
- Déclencheurs : 
  - `suivis_pieces_cabinet_lien_actif_et_case_cochee`
- suivis_pieces_cabinet_lien_actif_et_case_cochee refuse une ligne quand le lien n'est ni actif ni une déclaration (`declare`), quand `cabinet_id` n'est pas celui du lien (vide pour une déclaration), l'établissement pas ouvert au lien ou la case de la pièce pas cochée ; `traitee_par_expert` doit être un compte de l'expert-comptable de la déclaration (`comptes_expert_comptable`).
- Les tickets d'une journée et les encaissements d'un jour se suivent pièce par pièce : l'écran les regroupe, la base non.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'suivis_pieces_cabinet' where not exists (select 1 from pg_constraint c where c.conrelid = 'suivis_pieces_cabinet'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from suivis_pieces_cabinet t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from suivis_pieces_cabinet t join liens_cabinet r on r.id = t.lien_id where r.cabinet_id is distinct from t.cabinet_id;
-- Établissement dans la société de la ligne
select t.id from suivis_pieces_cabinet t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from suivis_pieces_cabinet t join factures r on r.id = t.facture_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from suivis_pieces_cabinet t join avoirs r on r.id = t.avoir_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from suivis_pieces_cabinet t join paiements r on r.id = t.paiement_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from suivis_pieces_cabinet t join clotures_caisse r on r.id = t.cloture_caisse_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from suivis_pieces_cabinet t join factures_achat r on r.id = t.facture_achat_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from suivis_pieces_cabinet t join avoirs_fournisseur r on r.id = t.avoir_fournisseur_id where r.etablissement_id <> t.etablissement_id;
-- Compte cité
select t.id from suivis_pieces_cabinet t join users r on r.id = t.traitee_par where t.cabinet_id is null or r.societe_id <> t.cabinet_id;
-- Compte cité
select t.id from suivis_pieces_cabinet t join users r on r.id = t.traitee_par_expert where t.cabinet_id is not null or r.societe_id <> t.societe_id;
-- Société visée
select t.id from suivis_pieces_cabinet t join societes r on r.id = t.cabinet_id where r.type_activite <> 'cabinet';
-- Lien et pont
-- suivis_pieces_cabinet : l'établissement de la pièce est ouvert au lien
select t.id from suivis_pieces_cabinet t join liens_cabinet l on l.id = t.lien_id where not (l.tous_les_etablissements or exists (select 1 from etablissements_cabinet o where o.lien_id = t.lien_id and o.etablissement_id = t.etablissement_id));
```
