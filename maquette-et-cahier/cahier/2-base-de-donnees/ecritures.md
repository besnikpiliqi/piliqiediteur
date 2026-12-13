# `ecritures`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M02-05, EF-M02-06, EF-M02-07, EF-M02-09 ; EF-M04 ; EF-M10-06 ; étude de la partie 16 : clé au dossier (M16.44), uuid (M16.45), pièce exigée à la validation et pièce interne (D1), contrôles de la validation (D5), index des brouillards (M16.49)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : Ecriture · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M02-05, EF-M02-06, EF-M02-07, EF-M02-09 ; EF-M04 ; EF-M10-06 ; étude de la partie 16 (M16.44, M16.45)
- Rôle : Une écriture comptable du dossier.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique ; désigne l'écriture dans les écrans |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `exercice_id` | bigint | non | — |  |
| `journal_id` | bigint | non | — |  |
| `numero` | bigint | oui | — | définitif, donné à la validation, sans trou par journal et par exercice |
| `date_ecriture` | date | non | — |  |
| `date_survenance` | date | oui | — | opération d'une période close, datée du premier jour ouvert |
| `libelle` | varchar(255) | non | — |  |
| `piece_ref` | varchar(60) | oui | — | référence de la pièce, remplie à la validation |
| `piece_date` | date | oui | — | date de la pièce, remplie à la validation |
| `piece_interne_numero` | varchar(20) | oui | — | pièce interne « PI-AAAA-0001 », sans trou par dossier et par exercice |
| `piece_interne_calcul` | text | oui | — | libellé et calcul de la pièce interne |
| `piece_dossier_id` | bigint | oui | — |  |
| `statut` | varchar(20) | non | brouillard | brouillard ou validee |
| `validee_le` | timestamptz | oui | — |  |
| `validee_par` | bigint | oui | — | compte auteur |
| `validee_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `contre_passe_ecriture_id` | bigint | oui | — | écriture validée qu'elle contre-passe |
| `extourne_de_id` | bigint | oui | — | écriture qu'elle extourne |
| `origine` | varchar(20) | non | — | saisie, proposition, import, paie, immobilisations, inventaire, cloture, a_nouveaux, modele |
| `saisie_par` | bigint | non | — | compte auteur |
| `saisie_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (societe_id, dossier_id, id)
  - (uuid)
  - ecritures_numero : (dossier_id, journal_id, exercice_id, numero) où numero IS NOT NULL
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, validee_par) → users (societe_id, id)
  - (societe_id, saisie_par) → users (societe_id, id)
  - (societe_id, dossier_id, exercice_id) → exercices_dossier (societe_id, dossier_id, id)
  - (societe_id, dossier_id, journal_id) → journaux_dossier (societe_id, dossier_id, id)
  - (societe_id, dossier_id, piece_dossier_id) → pieces_dossier (societe_id, dossier_id, id)
  - (societe_id, dossier_id, contre_passe_ecriture_id) → ecritures (societe_id, dossier_id, id)
  - (societe_id, dossier_id, extourne_de_id) → ecritures (societe_id, dossier_id, id)
- Contraintes : 
  - `ecritures_statut_connu` : `statut IN ('brouillard', 'validee')`
  - `ecritures_validee_numerotee` : `(statut = 'validee') = (numero IS NOT NULL AND validee_le IS NOT NULL)`
  - `ecritures_validee_avec_piece` : `statut <> 'validee' OR (piece_ref IS NOT NULL AND piece_date IS NOT NULL)`
  - `ecritures_piece_interne_entiere` : `(piece_interne_numero IS NULL) = (piece_interne_calcul IS NULL)`
- Déclencheurs : 
  - `ecritures_validee_figee`
  - `ecritures_numerotation_sans_trou`
  - `ecritures_periode_ouverte`
  - `ecritures_equilibree_a_la_validation` : au moins deux lignes, chacune d'un seul côté et non nulle, débit égal au crédit, un compte auxiliaire sur chaque ligne d'un compte de tiers (D5)
  - `ecritures_pieces_internes_sans_trou`
- Une écriture validée ne se modifie plus : elle se contre-passe (EF-M02-07). Le journal d'audit inscrit chaque écriture (S111).
- Un brouillard s'enregistre sans pièce ou déséquilibré ; son auteur et qui peut le valider le modifient (D1, D5, Q16.6 de l'étude de la partie 16). Index partiel (societe_id, dossier_id, exercice_id) où statut = 'brouillard' (M16.49).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'ecritures' where not exists (select 1 from pg_constraint c where c.conrelid = 'ecritures'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from ecritures t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from ecritures t join users r on r.id = t.validee_par where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from ecritures t join users r on r.id = t.saisie_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from ecritures t join exercices_dossier r on r.id = t.exercice_id where r.societe_id <> t.societe_id or r.dossier_id <> t.dossier_id;
-- Référence entre lignes
select t.id from ecritures t join journaux_dossier r on r.id = t.journal_id where r.societe_id <> t.societe_id or r.dossier_id <> t.dossier_id;
-- Référence entre lignes
select t.id from ecritures t join pieces_dossier r on r.id = t.piece_dossier_id where r.societe_id <> t.societe_id or r.dossier_id <> t.dossier_id;
-- Référence entre lignes
select t.id from ecritures t join ecritures r on r.id = t.contre_passe_ecriture_id where r.societe_id <> t.societe_id or r.dossier_id <> t.dossier_id;
-- Référence entre lignes
select t.id from ecritures t join ecritures r on r.id = t.extourne_de_id where r.societe_id <> t.societe_id or r.dossier_id <> t.dossier_id;
-- Chaînes
-- ecritures : numéros sans trou par dossier, journal et exercice (EF-M02-08)
select t.id from ecritures t where t.statut = 'validee' and t.numero > 1 and not exists (select 1 from ecritures p where p.societe_id = t.societe_id and p.dossier_id = t.dossier_id and p.journal_id = t.journal_id and p.exercice_id = t.exercice_id and p.numero = t.numero - 1);
```
