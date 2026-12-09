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
| `tenue` | varchar(20) | non | piliqi | piliqi (« Tenue dans PILIQI »), cabinet_lie (« Tenue par mon cabinet » : le dossier du cabinet lié la tient) ou hors_piliqi (« Tenue hors de PILIQI par mon expert-comptable ») ; choisie par le propriétaire seul (`comptabilite.md`) |
| `tenue_choisie_par` | bigint | oui | — | propriétaire qui a choisi la tenue ou fait la reprise ; vide pour la tenue par défaut |
| `tenue_choisie_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `tenue_choisie_le` | timestamptz | oui | — |  |
| `lien_id` | bigint | oui | — | lien du cabinet qui tient l'exercice (tenue cabinet_lie) ; gardé après la reprise |
| `reprise_le` | timestamptz | oui | — | reprise de tout l'exercice dans PILIQI, quand le lien a pris fin avant la remise du FEC ou qu'un accès exigé a été retiré |
| `reprise_motif` | varchar(20) | oui | — | lien_termine ou acces_retire |
| `sans_comptabilite_anterieure` | boolean | non | false | vrai quand le propriétaire déclare que la société n'a tenu aucune comptabilité avant cet exercice, son premier : il se clôt sans à-nouveaux |
| `sans_comptabilite_declaree_par` | bigint | oui | — | propriétaire qui l'a déclaré |
| `sans_comptabilite_declaree_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `sans_comptabilite_declaree_le` | timestamptz | oui | — |  |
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
  - (societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (societe_id, clos_par) → users (societe_id, id)
  - (societe_id, sans_comptabilite_declaree_par) → users (societe_id, id)
- Contraintes : 
  - `exercices_comptables_tenue_connue` : `tenue IN ('piliqi', 'cabinet_lie', 'hors_piliqi')`
  - `exercices_comptables_statut_connu` : `statut IN ('ouvert', 'clos')`
  - `exercices_comptables_dates_dans_l_ordre` : `date_debut < date_fin`
  - `exercices_comptables_etape_connue` : `etape_cloture BETWEEN 0 AND 6`
  - `exercices_comptables_tenue_avec_son_auteur` : `(tenue_choisie_par IS NULL) = (tenue_choisie_le IS NULL) AND (tenue_choisie_par IS NULL) = (tenue_choisie_par_nom IS NULL) AND (tenue = 'piliqi' OR tenue_choisie_par IS NOT NULL)`
  - `exercices_comptables_lien_de_la_tenue_par_le_cabinet` : `(tenue <> 'cabinet_lie' OR lien_id IS NOT NULL) AND (lien_id IS NULL OR tenue = 'cabinet_lie' OR reprise_le IS NOT NULL)`
  - `exercices_comptables_reprise_entiere` : `(reprise_le IS NULL) = (reprise_motif IS NULL) AND (reprise_motif IS NULL OR reprise_motif IN ('lien_termine', 'acces_retire')) AND (reprise_le IS NULL OR (tenue = 'piliqi' AND lien_id IS NOT NULL AND tenue_choisie_par IS NOT NULL))`
  - `exercices_comptables_clos_avec_sa_cloture` : `(statut = 'clos') = (clos_le IS NOT NULL) AND (clos_le IS NULL) = (clos_par IS NULL) AND (clos_par IS NULL) = (clos_par_nom IS NULL) AND (statut <> 'clos' OR etape_cloture = 6)`
  - `exercices_comptables_cloture_de_la_tenue_piliqi` : `etape_cloture = 0 OR tenue = 'piliqi'`
  - `exercices_comptables_sans_comptabilite_avec_son_auteur` : `(sans_comptabilite_anterieure = TRUE) = (sans_comptabilite_declaree_par IS NOT NULL) AND (sans_comptabilite_declaree_par IS NULL) = (sans_comptabilite_declaree_le IS NULL) AND (sans_comptabilite_declaree_par IS NULL) = (sans_comptabilite_declaree_par_nom IS NULL)`
- Déclencheurs : 
  - `exercices_comptables_sans_suppression_delete`
  - `exercices_comptables_sans_suppression_truncate`
  - `exercices_comptables_clos_le_figee`
  - `exercices_comptables_sans_chevauchement`
  - `exercices_comptables_tenue_avant_la_premiere_saisie`
  - `exercices_comptables_cabinet_lie_avec_les_acces_exiges`
  - `exercices_comptables_cloture_dans_l_ordre`
  - `exercices_comptables_compte_qui_tient_la_comptabilite`
  - `exercices_comptables_premier_exercice_sans_comptabilite_anterieure`
- Ce que font ses déclencheurs : 
  - `exercices_comptables_sans_chevauchement` : refuse un exercice qui chevauche un autre exercice de la société, ou qui ne commence pas le lendemain de la fin du précédent ; refuse un changement de `date_debut` ou de `date_fin` après la première écriture validée de l'exercice.
  - `exercices_comptables_tenue_avant_la_premiere_saisie` : refuse tout changement de tenue d'un exercice clos, dont une étape de clôture est faite, ou en tenue cabinet_lie dont le FEC est remis (`documents_remis` de nature fec du lien, pour les dates de l'exercice) ; refuse le passage de piliqi à une autre tenue quand l'exercice a une écriture enregistrée validée (`ecritures_societe`) autre que ses à-nouveaux et leurs extournes (extournes de la clôture précédente, extourne d'ouverture), sauf le passage à cabinet_lie d'un exercice copié au rattachement de ce lien (lien né d'une déclaration rattachée, `liens_cabinet.origine` = declaration) dont aucune écriture enregistrée n'a été validée après `liens_cabinet.actif_depuis` ; refuse le passage de cabinet_lie à une autre tenue, sauf la reprise : tenue piliqi, `lien_id` gardé, `reprise_le` et `reprise_motif` posés, dans la transaction du geste de la société qui la fait ; codé par L55, qui crée `ecritures_societe`, et complété par L67, qui crée `documents_remis`, de sa branche du FEC remis.
  - `exercices_comptables_cabinet_lie_avec_les_acces_exiges` : au passage à cabinet_lie, refuse un `lien_id` qui n'est pas un lien actif de la société avec un cabinet vérifié et actif (jamais une déclaration), qui n'ouvre pas tous les établissements (`liens_cabinet.tous_les_etablissements`), auquel manque l'une des sept cases de `referentiel_autorisations_cabinet` autres que le téléchargement par période (factures, paiements, avoirs, clôtures de caisse, factures d'achat, avoirs fournisseur, charges) dans `autorisations_cabinet`, ou le partage « banque en lecture seule » dans `partages_dossier` ; ces lignes sont des tables du lien, données de la société ; le contrôle lit en plus le seul état de vérification et d'activité du cabinet lié, celui que la société voit dans « Mon cabinet » (LP-48), et aucune autre donnée d'une autre société.
  - `exercices_comptables_cloture_dans_l_ordre` : refuse une étape qui n'est pas la suivante de la précédente, toute étape d'un exercice clos, et le statut clos tant que l'exercice précédent de la société n'est ni clos, ni en tenue hors_piliqi, ni en tenue cabinet_lie avec son FEC remis ; refuse le statut clos d'un exercice dont l'exercice précédent n'est pas clos dans PILIQI et qui n'a ni à-nouveaux validés (`ecritures_societe`, origine a_nouveaux, venus d'un FEC remis ou d'une balance) ni `sans_comptabilite_anterieure` ; refuse le statut clos tant qu'un compte de stock (`31` à `35`, `37`) a un solde à l'ouverture ou dans l'exercice sans ligne de stock validée de l'exercice pour ce compte, ou qu'un établissement qui a suivi un stock pendant l'exercice, fermé ou cédé compris, n'a pas de ligne de stock `37` validée (`travaux_inventaire_societe`) ; refuse toute étape et le statut clos d'un exercice d'une société suspendue, résiliée, révoquée ou close (`societes.statut` autre que active, ou `close_le` posé) : une société résiliée, révoquée ou close ne clôture plus d'exercice dans PILIQI, et une société suspendue n'y écrit plus rien jusqu'à la levée (`charges-et-tva.md`, « Société suspendue, résiliée, révoquée ou close ») ; codé par L64, et complété par L67 de sa branche du FEC remis.
  - `exercices_comptables_premier_exercice_sans_comptabilite_anterieure` : refuse `sans_comptabilite_anterieure` vrai sur un exercice qui n'est pas le premier de la société (un autre exercice de la société commence avant lui), ou qui a des à-nouveaux validés ; refuse de le poser ou de le retirer après la première étape de la clôture, et de le retirer une fois posé dans un exercice qui a une écriture validée.
  - `exercices_comptables_compte_qui_tient_la_comptabilite` : refuse `tenue_choisie_par` et `sans_comptabilite_declaree_par` qui ne sont pas le propriétaire de la société, et `clos_par` qui n'est pas le propriétaire de la société ou son expert-comptable déclaré non retiré ; jamais un compte d'un cabinet, un administrateur, un comptable, un vendeur ni un observateur.
- L'exercice suit la date de clôture de la société ; un changement de date de clôture (`changements_fin_exercice`) change la fin de l'exercice en cours tant qu'il n'a aucune écriture validée, et sinon celle du suivant.
- Tenue « cabinet_lie » ou « hors_piliqi » : ni écriture saisie, ni clôture, ni FEC produit par la société ; l'export ne rend que les écritures de gestion, sans le nom légal du FEC (CS1). En cabinet_lie, le FEC de l'exercice est celui que le cabinet remet à la sixième étape de la clôture de son dossier (`documents_remis`, nature fec), que le propriétaire ou l'expert-comptable déclaré télécharge.
- Un exercice en cabinet_lie dont le lien n'est plus actif et dont le FEC n'est pas remis est « à reprendre » : cet état se calcule depuis `liens_cabinet` (ligne de la société), aucun geste du cabinet n'écrit cette table ; la saisie reste fermée jusqu'à la reprise, que fait le propriétaire (`exercice_comptable.reprendre`), ou le geste de la société qui retire un accès exigé ou met fin au lien, dans sa transaction.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'exercices_comptables' where not exists (select 1 from pg_constraint c where c.conrelid = 'exercices_comptables'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from exercices_comptables t join users u on u.id = t.tenue_choisie_par where u.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from exercices_comptables t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from exercices_comptables t join users u on u.id = t.clos_par where u.societe_id <> t.societe_id;
-- Compte cité
select t.id from exercices_comptables t join users u on u.id = t.sans_comptabilite_declaree_par where u.societe_id <> t.societe_id;
```
