# totaux_temps_jour

- Niveau : Cabinet
- Sans uuid
- Partie : cabinet/mon-temps
- Reprend : nouvelle
- Rôle : minutes saisies par un membre sur une mission d'un dossier un jour, tenues dans la transaction de chaque saisie, correction ou retrait d'un temps passé, et recomptées chaque nuit.
- Règles : vitesse-et-tables-de-totaux.md:18,39,42, equipe-du-cabinet.md:43,45,46, tableau-de-bord.md:50, isolation-et-lectures.md:48,49
- Droits : ajouter, modifier (minutes)
- Formulaire : aucune
- Conservation : dix ans, sans purge, même après la fin du lien ; « Effacer maintenant » d'un cabinet parti l'efface par la fonction des effacements

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| dossier_id | → dossiers_cabinet | non | — | dossier |
| jour | jour | non | — | jour du travail |
| mission_id | → missions_dossier | oui | — | mission ; vide pour un temps saisi sans mission |
| user_id | → users | non | — | membre |
| minutes | entier(0,1000000) | non | 0 | minutes saisies, corrigées et retirées déduites |

- Unique : (societe_id, dossier_id, jour, mission_id, user_id) nuls égaux
- Clé : (societe_id, dossier_id, mission_id) → missions_dossier (societe_id, dossier_id, id)
- Figé : toujours : dossier_id, jour, mission_id, user_id — une ligne garde sa clé
