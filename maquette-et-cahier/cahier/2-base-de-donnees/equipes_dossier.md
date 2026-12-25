# equipes_dossier

- Niveau : Cabinet
- Partie : cabinet/equipe
- Reprend : `database/migrations/2026_10_02_100025_create_clients_confies_table.php` (`clients_confies`)
- Rôle : les rôles d'un compte du cabinet dans un dossier, une ligne par période ; un changement clôt la ligne et en ouvre une autre. Le comptable déclaré et ses membres n'y sont pas : ce sont des comptes de la société.
- Règles : equipe-du-cabinet.md:15,16,21,25-27,47,48,54,56,57,62,72,74, cabinets.md:38,40,65, isolation-et-lectures.md:49, vitesse-et-tables-de-totaux.md:40, demandes-repetees.md:25
- Droits : ajouter, modifier (retire_le, retire_par_id, retire_par_nom)
- Formulaire : role, gestionnaire_paie, juriste
- Conservation : dix ans, sans purge, même après la fin du lien ou le retrait du membre ; « Effacer maintenant » d'un cabinet parti l'efface par la fonction des effacements

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| dossier_id | → dossiers_cabinet | non | — | dossier |
| user_id | → users | non | — | propriétaire ou membre du cabinet |
| role | liste(signataire, chef_de_mission, collaborateur_comptable, assistant, consultation) | oui | — | rôle du dossier, un seul par personne ; vide pour qui n'a que la paie ou le juridique |
| gestionnaire_paie | booléen | non | false | gestionnaire de paie, en plus ou seul |
| juriste | booléen | non | false | juriste, en plus ou seul |
| confie_par_id | → users | non | — | propriétaire qui a donné ces rôles |
| confie_par_nom | texte(1,255) | non | — | son nom à cet instant |
| retire_le | instant | oui | — | fin de ces rôles : changement, retrait du dossier, du compte ou de la qualité |
| retire_par_id | → users | oui | — | propriétaire qui les a retirés ; vide quand PILIQI les retire avec la qualité |
| retire_par_nom | texte(1,255) | oui | — | son nom à cet instant |

- Unique : `equipes_dossier_un_role_par_compte` : (societe_id, dossier_id, user_id) où `retire_le IS NULL`
- Unique : `equipes_dossier_un_signataire` : (societe_id, dossier_id) où `role = 'signataire' AND retire_le IS NULL`
- Unique : `equipes_dossier_un_chef_de_mission` : (societe_id, dossier_id) où `role = 'chef_de_mission' AND retire_le IS NULL`
- Contrôle : `equipes_dossier_au_moins_un_role` : `role IS NOT NULL OR gestionnaire_paie OR juriste` — une ligne donne au moins un rôle
- Contrôle : `equipes_dossier_retrait_signe` : `(retire_par_id IS NULL) = (retire_par_nom IS NULL) AND (retire_par_id IS NULL OR retire_le IS NOT NULL)` — un retrait a son auteur, hors celui de PILIQI
- Index : (societe_id, user_id, dossier_id) où `retire_le IS NULL` — « Mes dossiers », et dossiers que lit un membre
- Index : (societe_id, dossier_id, created_at DESC, id DESC) — équipe d'un dossier et son historique
- Figé : toujours : dossier_id, user_id, role, gestionnaire_paie, juriste, confie_par_id, confie_par_nom — un rôle donné ne se réécrit pas
- Figé : quand `retire_le IS NOT NULL` : toute la ligne — une période finie ne se rouvre pas
- Déclencheur : `equipes_dossier_20_compte_du_cabinet` : refuse un compte qui n'est ni le propriétaire ni un membre du cabinet, ou qui est retiré
- Déclencheur : `equipes_dossier_20_signataire_verifie` : refuse un signataire dont la qualité d'expert-comptable inscrit ou de salarié autorisé n'est pas vérifiée et en cours
- Déclencheur : `equipes_dossier_20_dossier_lie` : refuse de donner dans un dossier au lien terminé un autre rôle que la consultation, que reçoit l'ancien propriétaire à la transmission de la propriété
