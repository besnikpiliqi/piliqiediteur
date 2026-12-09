# `lignes_facture_editeur`

- Partie : [1 · Socle : sociétés, établissements, comptes](partie-01-socle.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Étape 12 (L83) ; module 24 de la maquette : lignes des factures de l'éditeur

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : LigneFactureEditeur · BelongsToSociete
- État : nouvelle
- Source : Étape 12 (L83) ; module 24 de la maquette : lignes des factures de l'éditeur
- Rôle : Une ligne d'une facture ou d'un avoir de l'éditeur : un établissement ou un client du cabinet facturé, pour ses jours actifs de la période, calculée une fois depuis son hors-taxe : HT arrondi au centime, puis TVA arrondie au centime, puis TTC (AB1).

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société de la ligne |
| `facture_editeur_id` | bigint | non | — | facture de la ligne |
| `position` | smallint | non | — |  |
| `libelle` | varchar(255) | non | — | plan, établissement ou client du cabinet, et période |
| `periode_abonnement_id` | bigint | oui | — | période d'abonnement facturée (plan et dates) |
| `etablissement_id` | bigint | oui | — | établissement facturé, s'il y en a un |
| `jours_factures` | smallint | oui | — | jours actifs de la période (périodes d'activité) |
| `montant_ttc` | bigint | non | — | centimes |
| `taux_tva` | smallint | oui | — | centièmes de point : 2000 pour un client dont le siège est en métropole ou en Corse, 850 en Guadeloupe, en Martinique ou à La Réunion, où l'éditeur doit la TVA française (CIBS, L. 211-92, L. 215-4, L. 215-5) ; vide sans TVA française : siège en Guyane, à Mayotte, à Saint-Martin, à Saint-Barthélemy, à Saint-Pierre-et-Miquelon ou hors de France (AB1) |
| `montant_tva` | bigint | non | 0 | centimes, arrondie une fois |
| `montant_ht` | bigint | non | — | centimes |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
  - (facture_editeur_id, position)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, facture_editeur_id) → factures_editeur (societe_id, id)
  - (societe_id, periode_abonnement_id) → periodes_abonnement (societe_id, id)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
- Contraintes : 
  - `lignes_facture_editeur_montants_justes` : `montant_ttc >= 0 AND montant_tva >= 0 AND montant_ht = montant_ttc - montant_tva`
  - `lignes_facture_editeur_taux_connu` : `taux_tva IS NULL OR taux_tva IN (2000, 850)`
  - `lignes_facture_editeur_sans_taux_sans_tva` : `taux_tva IS NOT NULL OR montant_tva = 0`
  - `lignes_facture_editeur_jours_permis` : `jours_factures IS NULL OR jours_factures BETWEEN 0 AND 31`
- Déclencheurs : 
  - `lignes_facture_editeur_ajout_seul_delete`
  - `lignes_facture_editeur_ajout_seul_truncate`
  - `lignes_facture_editeur_ajout_seul_update`
  - `lignes_facture_editeur_taux_du_territoire_du_siege`
- Ce que font ses déclencheurs : 
  - `lignes_facture_editeur_taux_du_territoire_du_siege` : refuse, à l'inscription, un taux autre que 2000 pour une société dont le siège est en métropole ou en Corse, autre que 850 pour un siège en Guadeloupe, en Martinique ou à La Réunion, et tout taux pour un siège d'un autre territoire (Guyane, Mayotte, collectivités d'outre-mer), le territoire étant celui de l'établissement siège à la date de la facture.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'lignes_facture_editeur' where not exists (select 1 from pg_constraint c where c.conrelid = 'lignes_facture_editeur'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from lignes_facture_editeur t join factures_editeur r on r.id = t.facture_editeur_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from lignes_facture_editeur t join periodes_abonnement r on r.id = t.periode_abonnement_id where r.societe_id <> t.societe_id;
-- Établissement dans la société de la ligne
select t.id from lignes_facture_editeur t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```
