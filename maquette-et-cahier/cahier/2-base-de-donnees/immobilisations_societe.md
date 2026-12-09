# `immobilisations_societe`

- Partie : [11 · Banque et comptabilité de la société](partie-11-banque-de-la-societe.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Plan, module 11, seconde partie (étape 5) ; décision de l'éditeur du 09/12/2026 (toute la comptabilité) ; cahier/4, CS1

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : ImmobilisationSociete · BelongsToSociete
- État : nouvelle
- Source : Plan, module 11, seconde partie (étape 5) ; décision de l'éditeur du 09/12/2026 (toute la comptabilité) ; cahier/4, CS1
- Rôle : Une immobilisation de la société, avec son plan d'amortissement calculé et sa sortie.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | désigne la ligne hors de la base (jamais son id) |
| `societe_id` | bigint | non | — | société de la ligne |
| `etablissement_id` | bigint | oui | — | établissement où le bien sert, et qui facture sa cession ; vide pour un bien de la société, rempli alors à sa cession par l'établissement qui la facture |
| `charge_id` | bigint | oui | — | charge validée de nature immobilisation d'où elle naît ; vide pour une immobilisation saisie avec sa pièce |
| `libelle` | varchar(255) | non | — |  |
| `compte_num` | varchar(20) | non | — | compte de la classe 2 (`2183` pour un ordinateur) |
| `compte_amortissement_num` | varchar(20) | oui | — | compte `28…` des amortissements ; vide pour un bien non amortissable |
| `piece_ref` | varchar(60) | non | — |  |
| `date_acquisition` | date | non | — |  |
| `date_mise_en_service` | date | non | — | point de départ de l'amortissement linéaire |
| `valeur_ht` | bigint | non | — | centimes : coût d'acquisition hors TVA déductible |
| `mode` | varchar(20) | non | — | lineaire, degressif ou non_amortissable |
| `duree_mois` | smallint | oui | — | durée d'usage, en mois |
| `coefficient_degressif` | smallint | oui | — | centièmes (125, 175 ou 225) |
| `sortie_le` | date | oui | — |  |
| `sortie_nature` | varchar(20) | oui | — | cession ou mise_au_rebut |
| `prix_cession` | bigint | oui | — | centimes HT : le hors-taxe de la ligne de cession |
| `cession_ligne_facture_id` | bigint | oui | — | ligne de facture marquée « Cession d'un bien d'investissement de la société » qui facture le prix de cession |
| `ajoutee_par` | bigint | non | — | compte auteur |
| `ajoutee_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `sortie_par` | bigint | oui | — |  |
| `sortie_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (uuid)
  - (societe_id, id)
  - immobilisations_societe_une_sortie_par_ligne_de_cession : (etablissement_id, cession_ligne_facture_id) où cession_ligne_facture_id IS NOT NULL
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (etablissement_id, cession_ligne_facture_id) → lignes_facture (etablissement_id, id)
  - (societe_id, charge_id) → charges (societe_id, id)
  - (societe_id, ajoutee_par) → users (societe_id, id)
  - (societe_id, sortie_par) → users (societe_id, id)
- Contraintes : 
  - `immobilisations_societe_mode_connu` : `mode IN ('lineaire', 'degressif', 'non_amortissable')`
  - `immobilisations_societe_duree_de_son_mode` : `(mode = 'non_amortissable') = (duree_mois IS NULL) AND (duree_mois IS NULL OR duree_mois >= 12)`
  - `immobilisations_societe_coefficient_du_degressif` : `(mode = 'degressif') = (coefficient_degressif IS NOT NULL) AND (coefficient_degressif IS NULL OR coefficient_degressif IN (125, 175, 225))`
  - `immobilisations_societe_comptes_de_classe_2` : `compte_num ~ '^2[0-7][0-9]{1,18}$' AND (compte_amortissement_num IS NULL OR compte_amortissement_num ~ '^28[0-9]{1,18}$') AND (mode = 'non_amortissable') = (compte_amortissement_num IS NULL)`
  - `immobilisations_societe_valeur_positive` : `valeur_ht > 0`
  - `immobilisations_societe_dates_dans_l_ordre` : `date_acquisition <= date_mise_en_service`
  - `immobilisations_societe_sortie_entiere` : `(sortie_le IS NULL) = (sortie_nature IS NULL) AND (sortie_le IS NULL) = (sortie_par IS NULL) AND (sortie_par IS NULL) = (sortie_par_nom IS NULL) AND (sortie_nature IS NULL OR sortie_nature IN ('cession', 'mise_au_rebut')) AND (prix_cession IS NULL OR (sortie_nature = 'cession' AND prix_cession >= 0)) AND (sortie_le IS NULL OR sortie_le >= date_mise_en_service)`
  - `immobilisations_societe_cession_par_sa_ligne` : `(cession_ligne_facture_id IS NULL OR etablissement_id IS NOT NULL) AND (cession_ligne_facture_id IS NULL) = (prix_cession IS NULL) AND (cession_ligne_facture_id IS NULL OR sortie_nature = 'cession') AND (sortie_nature IS NULL OR sortie_nature <> 'cession' OR cession_ligne_facture_id IS NOT NULL)`
- Déclencheurs : 
  - `immobilisations_societe_sans_suppression_delete`
  - `immobilisations_societe_sans_suppression_truncate`
  - `immobilisations_societe_sortie_le_figee`
  - `immobilisations_societe_figee_apres_sa_premiere_dotation`
  - `immobilisations_societe_de_sa_charge`
  - `immobilisations_societe_cession_de_sa_ligne`
  - `immobilisations_societe_compte_qui_tient_la_comptabilite`
- Ce que font ses déclencheurs : 
  - `immobilisations_societe_figee_apres_sa_premiere_dotation` : refuse tout changement du compte, des dates, de la valeur, du mode, de la durée ou du coefficient quand un exercice clos porte une dotation de l'immobilisation.
  - `immobilisations_societe_de_sa_charge` : refuse une charge non validée ou dont aucune ligne n'est de nature immobilisation, et des immobilisations d'une même charge dont la somme des valeurs dépasse le hors-taxe de ses lignes d'immobilisation.
  - `immobilisations_societe_cession_de_sa_ligne` : refuse une ligne qui n'est pas marquée `cession_immobilisation`, dont la facture n'est pas émise, ou datée d'un autre jour que `sortie_le`, et un `prix_cession` différent du `montant_ht` de la ligne ; refuse tout changement de `etablissement_id`, sauf son remplissage, à la sortie par cession, pour un bien de la société.
  - `immobilisations_societe_compte_qui_tient_la_comptabilite` : refuse `ajoutee_par` et `sortie_par` qui ne sont pas le propriétaire de la société ou son expert-comptable déclaré non retiré ; jamais un compte d'un cabinet, un administrateur, un comptable, un vendeur ni un observateur.
- Le plan d'amortissement ne s'enregistre pas : `amortissement.calculer` (module 17) le calcule depuis cette ligne ; la dotation de l'exercice s'enregistre à la clôture, en écriture d'inventaire (`ecritures_societe`, journal IN).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'immobilisations_societe' where not exists (select 1 from pg_constraint c where c.conrelid = 'immobilisations_societe'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Établissement dans la société de la ligne
select t.id from immobilisations_societe t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from immobilisations_societe t join charges r on r.id = t.charge_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from immobilisations_societe t join lignes_facture r on r.id = t.cession_ligne_facture_id where r.etablissement_id is distinct from t.etablissement_id;
-- Compte cité
select t.id from immobilisations_societe t join users u on u.id = t.ajoutee_par where u.societe_id <> t.societe_id;
-- Compte cité
select t.id from immobilisations_societe t join users u on u.id = t.sortie_par where u.societe_id <> t.societe_id;
```
