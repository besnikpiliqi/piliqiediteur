# membres_foyer

- Niveau : Cabinet
- Partie : cabinet/foyer-fiscal
- Reprend : nouvelle
- Rôle : l'équipe du dossier d'un foyer fiscal : le rôle d'un compte du cabinet, une ligne par période ; un changement clôt la ligne et en ouvre une autre, et l'équipe du dossier de rattachement n'y entre pas.
- Règles : missions-du-cabinet.md:46, equipe-du-cabinet.md:25-27,72,74, tables-de-la-base-suite.md:16, isolation-et-lectures.md:48, demandes-repetees.md:23
- Droits : ajouter, modifier (retire_le, retire_par_id, retire_par_nom)
- Formulaire : role
- Conservation : dix ans, sans purge, même après la fin du lien ou le retrait du membre ; « Effacer maintenant » d'un cabinet parti l'efface par la fonction des effacements

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| foyer_id | → foyers_fiscaux | non | — | foyer fiscal |
| user_id | → users | non | — | propriétaire ou membre du cabinet |
| role | liste(signataire, chef_de_mission, collaborateur_comptable, assistant, consultation) | non | — | rôle dans ce foyer, un seul par personne |
| confie_par_id | → users | non | — | propriétaire qui a donné ce rôle |
| confie_par_nom | texte(1,255) | non | — | son nom à cet instant |
| retire_le | instant | oui | — | fin de ce rôle : changement, retrait du foyer, du compte ou de la qualité |
| retire_par_id | → users | oui | — | propriétaire qui l'a retiré ; vide quand PILIQI le retire avec la qualité |
| retire_par_nom | texte(1,255) | oui | — | son nom à cet instant |

- Unique : `membres_foyer_un_role_par_compte` : (societe_id, foyer_id, user_id) où `retire_le IS NULL`
- Unique : `membres_foyer_un_signataire` : (societe_id, foyer_id) où `role = 'signataire' AND retire_le IS NULL`
- Unique : `membres_foyer_un_chef_de_mission` : (societe_id, foyer_id) où `role = 'chef_de_mission' AND retire_le IS NULL`
- Contrôle : `membres_foyer_retrait_signe` : `(retire_par_id IS NULL) = (retire_par_nom IS NULL) AND (retire_par_id IS NULL OR retire_le IS NOT NULL)`
- Index : (societe_id, user_id, foyer_id) où `retire_le IS NULL` — foyers que lit un membre
- Index : (societe_id, foyer_id, id DESC) — équipe d'un foyer et son historique
- Figé : toujours : foyer_id, user_id, role, confie_par_id, confie_par_nom — un rôle donné ne se réécrit pas
- Figé : quand `retire_le IS NOT NULL` : toute la ligne — une période finie ne se rouvre pas
- Déclencheur : `membres_foyer_20_compte_du_cabinet` : refuse un compte qui n'est ni le propriétaire ni un membre du cabinet, ou qui est retiré, et un signataire dont la qualité n'est pas vérifiée et en cours
- Déclencheur : `membres_foyer_20_dossier_lie` : refuse de donner un rôle autre que la consultation quand le dossier de rattachement est au lien terminé
