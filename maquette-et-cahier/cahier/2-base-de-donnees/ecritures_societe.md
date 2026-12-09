# `ecritures_societe`

- Partie : [11 · Banque et comptabilité de la société](partie-11-banque-de-la-societe.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Plan, module 11, seconde partie (étape 5) ; décision de l'éditeur du 09/12/2026 (toute la comptabilité) ; cahier/4, CS1

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : EcritureSociete · BelongsToSociete
- État : nouvelle
- Source : Plan, module 11, seconde partie (étape 5) ; décision de l'éditeur du 09/12/2026 (toute la comptabilité) ; cahier/4, CS1
- Rôle : Une écriture enregistrée de la comptabilité de la société : saisie, d'inventaire ou à-nouveaux ; les écritures générées depuis les documents ne s'enregistrent pas (D20).

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | désigne la ligne hors de la base (jamais son id) |
| `societe_id` | bigint | non | — | société de la ligne |
| `exercice_id` | bigint | non | — |  |
| `etablissement_id` | bigint | oui | — | établissement de l'écriture ; vide pour une écriture de la société, dont le `CodeEtbt` est celui du siège |
| `journal` | varchar(10) | non | — | OD (opérations diverses), IN (inventaire) ou AN (à-nouveaux) |
| `numero` | bigint | oui | — | donné à la validation, le suivant de son journal dans son exercice, sans trou |
| `date_ecriture` | date | non | — | `EcritureDate` : la date de l'événement, ou le premier jour de la première période non figée (PCG, art. 1031-4) |
| `date_survenance` | date | oui | — | date de l'événement quand l'écriture est datée du premier jour ouvert ; écrite « survenu le … » dans le libellé |
| `libelle` | varchar(255) | non | — |  |
| `piece_ref` | varchar(60) | non | — | référence de la pièce justificative (PCG, art. 1032-1) |
| `piece_date` | date | non | — |  |
| `origine` | varchar(20) | non | — | saisie, inventaire, extourne_ouverture (extourne des soldes de rattachement d'à-nouveaux venus d'un FEC remis ou d'une balance, journal `IN`, datée du premier jour de l'exercice) ou a_nouveaux (générés à la clôture de l'exercice précédent, ou validés par le propriétaire depuis le FEC remis de l'exercice précédent tenu par le cabinet, ou depuis la balance d'un exercice tenu hors de PILIQI) |
| `a_extourner` | boolean | non | false | écriture d'inventaire extournée d'elle-même au premier jour de l'exercice suivant |
| `extourne_de_id` | bigint | oui | — | écriture qu'elle extourne |
| `statut` | varchar(20) | non | brouillard | brouillard ou validee ; un brouillard ne compte dans aucun état et n'entre pas dans le FEC |
| `validee_le` | timestamptz | oui | — | `ValidDate` |
| `validee_par` | bigint | oui | — | compte qui l'a validée |
| `validee_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `saisie_par` | bigint | non | — | compte auteur |
| `saisie_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (uuid)
  - (societe_id, id)
  - ecritures_societe_numero : (societe_id, exercice_id, journal, numero) où numero IS NOT NULL
  - ecritures_societe_une_extourne : (societe_id, extourne_de_id) où extourne_de_id IS NOT NULL
  - ecritures_societe_une_extourne_d_ouverture : (societe_id, exercice_id) où origine = 'extourne_ouverture'
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, exercice_id) → exercices_comptables (societe_id, id)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, extourne_de_id) → ecritures_societe (societe_id, id)
  - (societe_id, validee_par) → users (societe_id, id)
  - (societe_id, saisie_par) → users (societe_id, id)
- Contraintes : 
  - `ecritures_societe_journal_connu` : `journal IN ('OD', 'IN', 'AN')`
  - `ecritures_societe_origine_connue` : `origine IN ('saisie', 'inventaire', 'extourne_ouverture', 'a_nouveaux')`
  - `ecritures_societe_statut_connu` : `statut IN ('brouillard', 'validee')`
  - `ecritures_societe_validee_numerotee` : `(statut = 'validee') = (numero IS NOT NULL) AND (numero IS NULL) = (validee_le IS NULL) AND (validee_le IS NULL) = (validee_par IS NULL) AND (validee_par IS NULL) = (validee_par_nom IS NULL)`
  - `ecritures_societe_numero_positif` : `numero IS NULL OR numero >= 1`
  - `ecritures_societe_journal_de_son_origine` : `((origine = 'a_nouveaux') = (journal = 'AN')) AND (origine <> 'inventaire' OR journal = 'IN') AND (origine <> 'extourne_ouverture' OR (journal = 'IN' AND extourne_de_id IS NULL AND NOT a_extourner))`
  - `ecritures_societe_extourne_d_inventaire` : `NOT a_extourner OR (origine = 'inventaire' AND extourne_de_id IS NULL)`
  - `ecritures_societe_survenance_anterieure` : `date_survenance IS NULL OR date_survenance < date_ecriture`
- Déclencheurs : 
  - `ecritures_societe_validee_ni_changee_ni_effacee`
  - `ecritures_societe_numerotation_sans_trou`
  - `ecritures_societe_periode_non_figee`
  - `ecritures_societe_equilibree_a_la_validation`
  - `ecritures_societe_de_la_tenue_piliqi`
  - `ecritures_societe_compte_qui_tient_la_comptabilite`
- Ce que font ses déclencheurs : 
  - `ecritures_societe_validee_ni_changee_ni_effacee` : refuse toute modification et tout effacement d'une écriture validée (PCG, art. 1031-3) ; une erreur se corrige par une extourne ; un brouillard s'efface avec ses lignes, dans la même transaction.
  - `ecritures_societe_numerotation_sans_trou` : refuse un numéro qui n'est pas le suivant du dernier de son journal dans son exercice, pris sous verrou, dans l'ordre des validations, et une écriture validée dont `date_ecriture` est antérieure à celle de la dernière écriture validée de son journal dans son exercice (pas d'inversion des dates, BOI-CF-IOR-60-40-20, § 40).
  - `ecritures_societe_periode_non_figee` : refuse une date d'écriture avant le début ou après la fin de son exercice, et dans une période figée (un mois l'est à la fin du mois suivant, au calendrier du siège) ; seules passent une écriture d'inventaire datée du dernier jour d'un exercice non clos, son extourne au journal `IN` de l'exercice suivant datée du premier jour de celui-ci, l'extourne d'ouverture datée du premier jour de son exercice, et les à-nouveaux datés de son premier jour ; refuse une extourne d'ouverture datée d'un autre jour ; refuse aussi la validation d'une écriture du journal `IN` d'un exercice dont l'exercice précédent, tenu dans PILIQI, n'est pas clos, hors les extournes de sa clôture, et toute autre écriture `IN` avant l'extourne d'ouverture d'un exercice qui en a une ; refuse des à-nouveaux dans un exercice dont le journal `IN` a déjà une écriture validée autre que ces extournes : les extournes, datées du premier jour, prennent ainsi les premiers numéros du journal `IN`, sans inversion des dates (plan, module 11, « Ouverture d'un exercice »).
  - `ecritures_societe_equilibree_a_la_validation` : refuse la validation d'une écriture de moins de deux lignes, ou dont la somme des débits n'égale pas, au centime, celle des crédits ; refuse la validation d'une extourne d'ouverture hors de la transaction de ses à-nouveaux, ou après laquelle un compte de rattachement (`408`, `44586`, `418`, `44587`, `4098`, `4198`, `486`, `487`, `4282`, `4284`, `4286`, `4382`, `4386`, `44811`, `44812`, `4681`, `1688`, `2768`, `439`, `4482`, `4672`, `416`, `462`), à-nouveaux et extourne ensemble, ne revient pas à zéro au centime.
  - `ecritures_societe_de_la_tenue_piliqi` : refuse une écriture dans un exercice dont la tenue n'est pas piliqi, ou qui est clos ; un exercice repris (`reprise_le`) est en tenue piliqi et reçoit les écritures de la société dès sa reprise ; les à-nouveaux d'un exercice s'écrivent dans cet exercice, ouvert.
  - `ecritures_societe_compte_qui_tient_la_comptabilite` : refuse `saisie_par` et `validee_par` qui ne sont pas le propriétaire de la société ou son expert-comptable déclaré non retiré ; jamais un compte d'un cabinet, un administrateur, un comptable, un vendeur ni un observateur.
- Le FEC numérote chaque journal, dans chaque exercice, dans l'ordre de `EcritureDate`, puis de `ValidDate`, puis de l'id du document, de l'événement ou de l'écriture (plan, module 11 ; CS1) : les écritures générées (`base/calculs/ecritures.js`) reçoivent leurs numéros définitifs au figement de leur mois ; une écriture de cette table prend à sa validation le numéro suivant de son journal, sa date n'étant jamais antérieure à celle de la dernière validée de ce journal (`ecritures_societe_numerotation_sans_trou`), si bien que les deux ordres coïncident.
- À la dernière étape de la clôture, seules s'extournent les écritures `a_extourner` validées de l'exercice qui n'ont pas encore d'extourne : l'écriture d'un travail d'inventaire annulé, déjà extournée le jour de l'annulation, ne l'est pas une seconde fois (`ecritures_societe_une_extourne`).
- Le journal d'audit de la société inscrit chaque validation et chaque extourne, catégorie « opérations ».

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'ecritures_societe' where not exists (select 1 from pg_constraint c where c.conrelid = 'ecritures_societe'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from ecritures_societe t join exercices_comptables r on r.id = t.exercice_id where r.societe_id <> t.societe_id;
-- Établissement dans la société de la ligne
select t.id from ecritures_societe t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from ecritures_societe t join ecritures_societe r on r.id = t.extourne_de_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from ecritures_societe t join users u on u.id = t.validee_par where u.societe_id <> t.societe_id;
-- Compte cité
select t.id from ecritures_societe t join users u on u.id = t.saisie_par where u.societe_id <> t.societe_id;
-- Chaînes
-- ecritures_societe : numéros sans trou par journal et par exercice (PCG, art. 1031-3 ; BOI-CF-IOR-60-40-20, § 100)
select t.id from ecritures_societe t where t.statut = 'validee' and t.numero > 1 and not exists (select 1 from ecritures_societe p where p.societe_id = t.societe_id and p.exercice_id = t.exercice_id and p.journal = t.journal and p.numero = t.numero - 1);
-- ecritures_societe : écritures validées équilibrées au centime
select e.id from ecritures_societe e join lignes_ecriture_societe l on l.societe_id = e.societe_id and l.ecriture_id = e.id where e.statut = 'validee' group by e.id having sum(l.debit) <> sum(l.credit) or count(*) < 2;
```
