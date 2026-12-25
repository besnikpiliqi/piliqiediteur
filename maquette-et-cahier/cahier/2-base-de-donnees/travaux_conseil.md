# travaux_conseil

- Niveau : Cabinet
- Partie : cabinet/conseil-et-is
- Reprend : nouvelle
- Rôle : une note de conseil du cabinet dans un dossier ; elle se remet au client comme pièce jointe d'un échange.
- Règles : missions-du-cabinet.md:15,18,48, equipe-du-cabinet.md:42,72,74, isolation-et-lectures.md:49, tables-de-la-base.md:47, tables-de-la-base-suite.md:16
- Droits : ajouter, modifier (titre, texte)
- Formulaire : titre, texte
- Conservation : dix ans, sans purge, même après la fin du lien ; « Effacer maintenant » d'un cabinet parti l'efface par la fonction des effacements

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| dossier_id | → dossiers_cabinet | non | — | dossier |
| titre | texte(1,150) | non | — | objet de la note |
| texte | texte(1,20000) | non | — | note |
| redigee_par_id | → users | non | — | auteur |
| redigee_par_nom | texte(1,255) | non | — | son nom à cet instant |

- Index : (societe_id, dossier_id, id DESC) — onglet « Conseil et IS », notes de conseil
- Figé : toujours : dossier_id, redigee_par_id, redigee_par_nom
- Déclencheur : `travaux_conseil_20_equipe_et_dossier_lie` : refuse toute écriture d'un compte sans rôle qui tient la comptabilité du client, ou dans un dossier au lien terminé
