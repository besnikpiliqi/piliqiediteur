# `exercices_comptables`

- Partie : [11 · Banque et comptabilité de la société](partie-11-banque-de-la-societe.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Plan, module 11, seconde partie (étape 5) ; décision de l'éditeur du 09/12/2026 (toute la comptabilité) ; cahier/4, CS1

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : ExerciceComptable · BelongsToSociete
- État : nouvelle
- Source : Plan, module 11, seconde partie (étape 5) ; décision de l'éditeur du 09/12/2026 (toute la comptabilité) ; cahier/4, CS1
- Rôle : Un exercice comptable de la société, avec sa tenue (qui tient sa comptabilité) et l'étape de sa clôture.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | désigne la ligne hors de la base (jamais son id) |
| `societe_id` | bigint | non | — | société de la ligne |
| `date_debut` | date | non | — | premier jour de l'exercice |
| `date_fin` | date | non | — | dernier jour, la date de clôture de la société en vigueur (`changements_fin_exercice`) |
| `tenue` | varchar(20) | non | piliqi | piliqi (PILIQI tient la comptabilité générale), cabinet_lie (le dossier du cabinet lié la tient) ou hors_piliqi (un expert-comptable la tient dans son logiciel) |
| `tenue_choisie_par` | bigint | oui | — | propriétaire qui a choisi la tenue ; vide pour la tenue par défaut |
| `tenue_choisie_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `tenue_choisie_le` | timestamptz | oui | — |  |
| `etape_cloture` | smallint | non | 0 | dernière des six étapes de la clôture faite (AM-7), 0 avant la première |
| `statut` | varchar(20) | non | ouvert | ouvert ou clos ; un exercice clos ne se rouvre jamais |
| `clos_le` | timestamptz | oui | — |  |
| `clos_par` | bigint | oui | — | compte qui a fait la sixième étape |
| `clos_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (uuid)
  - (societe_id, id)
  - exercices_comptables_un_par_debut : (societe_id, date_debut)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, tenue_choisie_par) → users (societe_id, id)
  - (societe_id, clos_par) → users (societe_id, id)
- Contraintes : 
  - `exercices_comptables_tenue_connue` : `tenue IN ('piliqi', 'cabinet_lie', 'hors_piliqi')`
  - `exercices_comptables_statut_connu` : `statut IN ('ouvert', 'clos')`
  - `exercices_comptables_dates_dans_l_ordre` : `date_debut < date_fin`
  - `exercices_comptables_etape_connue` : `etape_cloture BETWEEN 0 AND 6`
  - `exercices_comptables_tenue_avec_son_auteur` : `(tenue_choisie_par IS NULL) = (tenue_choisie_le IS NULL) AND (tenue_choisie_par IS NULL) = (tenue_choisie_par_nom IS NULL)`
  - `exercices_comptables_clos_avec_sa_cloture` : `(statut = 'clos') = (clos_le IS NOT NULL) AND (clos_le IS NULL) = (clos_par IS NULL) AND (clos_par IS NULL) = (clos_par_nom IS NULL) AND (statut <> 'clos' OR etape_cloture = 6)`
  - `exercices_comptables_cloture_de_la_tenue_piliqi` : `etape_cloture = 0 OR tenue = 'piliqi'`
- Déclencheurs : 
  - `exercices_comptables_sans_suppression_delete`
  - `exercices_comptables_sans_suppression_truncate`
  - `exercices_comptables_clos_le_figee`
  - `exercices_comptables_sans_chevauchement`
  - `exercices_comptables_tenue_avant_la_premiere_saisie`
  - `exercices_comptables_cloture_dans_l_ordre`
  - `exercices_comptables_compte_qui_tient_la_comptabilite`
- Ce que font ses déclencheurs : 
  - `exercices_comptables_sans_chevauchement` : refuse un exercice qui chevauche un autre exercice de la société, ou qui ne commence pas le lendemain de la fin du précédent ; refuse un changement de `date_debut` ou de `date_fin` après la première écriture validée de l'exercice.
  - `exercices_comptables_tenue_avant_la_premiere_saisie` : refuse un changement de tenue quand l'exercice a une écriture saisie (`ecritures_societe`) ou une étape de clôture ; seuls passent, dans la même transaction que leur geste, le passage à cabinet_lie quand le cabinet lié ouvre l'exercice dans son dossier (reprise EF-M01-15) et le retour à piliqi à la fin du lien, avec les à-nouveaux de reprise.
  - `exercices_comptables_cloture_dans_l_ordre` : refuse une étape qui n'est pas la suivante de la précédente, toute étape d'un exercice clos, et le statut clos tant que l'exercice précédent de la société n'est pas clos.
  - `exercices_comptables_compte_qui_tient_la_comptabilite` : refuse `tenue_choisie_par` qui n'est pas le propriétaire de la société, et `clos_par` qui n'est pas le propriétaire de la société ou son expert-comptable déclaré non retiré ; jamais un compte d'un cabinet, un administrateur, un comptable, un vendeur ni un observateur.
- L'exercice suit la date de clôture de la société ; un changement de date de clôture (`changements_fin_exercice`) change la fin de l'exercice en cours tant qu'il n'a aucune écriture validée, et sinon celle du suivant.
- Tenue « cabinet_lie » ou « hors_piliqi » : ni écriture saisie, ni clôture, ni FEC de la société ; l'export ne rend que les écritures de gestion, sans le nom légal du FEC (CS1).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'exercices_comptables' where not exists (select 1 from pg_constraint c where c.conrelid = 'exercices_comptables'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from exercices_comptables t join users u on u.id = t.tenue_choisie_par where u.societe_id <> t.societe_id;
-- Compte cité
select t.id from exercices_comptables t join users u on u.id = t.clos_par where u.societe_id <> t.societe_id;
```
