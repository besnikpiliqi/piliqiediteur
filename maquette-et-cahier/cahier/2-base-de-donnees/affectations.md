# affectations

- Niveau : Société et établissement
- Partie : etablissement/equipe-de-l-etablissement
- Reprend : `database/migrations/2026_10_02_100005_create_affectations_table.php`
- Rôle : l'accès d'un compte à un établissement, ou à tous (établissement vide), avec le rôle d'un compte de membre ; ses cases sont dans autorisations_affectations.
- Règles : tables-de-la-base.md:35, comptes-et-equipe.md:37, comptes-et-equipe.md:41, comptes-et-equipe.md:43, comptes-et-equipe.md:44, comptes-et-equipe.md:49, comptes-et-equipe.md:53, comptes-et-equipe.md:72, comptes-et-equipe.md:75, comptes-et-equipe.md:77
- Droits : ajouter, modifier (role, nomme_par_id, nomme_le, avant_la_nomination), supprimer
- Formulaire : role
- Conservation : supprimée au changement de portée d'un administrateur ou au changement de rôle ; celle d'un compte retiré reste ; chaque geste est au journal d'audit

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| user_id | → users | non | — | compte affecté |
| role | liste(responsable, vendeur, observateur) | oui | — | rôle d'un compte de membre ; vide pour un administrateur ou un membre d'un cabinet |
| nomme_par_id | → users | oui | — | auteur de la nomination d'un responsable : le propriétaire, ou un administrateur autorisé |
| nomme_le | instant | oui | — | instant de cette nomination |
| avant_la_nomination | json | oui | — | rôle et cases d'avant, tant que le propriétaire peut annuler la nomination faite par un administrateur ; vidé quand il la garde ou l'annule |

- Unique : `affectations_un_acces_par_etablissement` : (societe_id, user_id, etablissement_id) où `etablissement_id IS NOT NULL`
- Unique : `affectations_un_acces_a_tous` : (societe_id, user_id) où `etablissement_id IS NULL`
- Unique : `affectations_un_etablissement_par_membre` : (societe_id, user_id) où `role IS NOT NULL`
- Contrôle : `affectations_membre_dans_un_etablissement` : `role IS NULL OR etablissement_id IS NOT NULL` — un membre n'a jamais accès à tous les établissements
- Contrôle : `affectations_nomination_d_un_responsable` : `(nomme_par_id IS NOT NULL) = (role IS NOT NULL AND role = 'responsable') AND (nomme_par_id IS NULL) = (nomme_le IS NULL) AND (avant_la_nomination IS NULL OR nomme_par_id IS NOT NULL)` — un responsable, et lui seul, a l'auteur et l'instant de sa nomination
- Contrôle : `affectations_avant_la_nomination_objet` : `avant_la_nomination IS NULL OR jsonb_typeof(avant_la_nomination) = 'object'` — rôle et cases d'avant
- Index : (societe_id, etablissement_id, role, id) — « Équipe de l'établissement »
- Index : (societe_id, id) où `avant_la_nomination IS NOT NULL` — nominations à garder ou à annuler, « À faire » du propriétaire
- Figé : toujours : user_id — une affectation reste celle de son compte
- Déclencheur : `affectations_20_role_du_compte` : refuse une affectation du propriétaire ou d'un expert-comptable, une affectation sans rôle hors d'un administrateur ou d'un membre d'un cabinet, une avec rôle hors d'un compte de membre ou hors de l'établissement de son compte, une à tous les établissements hors d'un administrateur, et une sélection à côté de l'accès à tous
- Déclencheur : `affectations_20_cases_du_role` : refuse un changement de rôle qui laisse à l'affectation une case que son nouveau rôle ne peut pas avoir
- Déclencheur : `affectations_20_equipe_d_un_etablissement_ouvert` : refuse d'ajouter ou de supprimer une affectation avec rôle, et de changer son rôle, dans un établissement fermé ou suspendu
- Déclencheur : `affectations_90_portee_de_l_administrateur` : différé à la fin de la transaction, refuse un administrateur resté sans affectation, ou qui garde « Paramètres de la société » sans l'accès à tous les établissements
