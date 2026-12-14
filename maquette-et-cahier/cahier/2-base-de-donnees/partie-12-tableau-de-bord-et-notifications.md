# Partie 12 · Tableau de bord, téléchargements, notifications

Ni le cabinet ni l'expert-comptable déclaré ne voient les graphiques du client (Q3 B) : leurs écrans de tableau de bord disparaissent. Le téléchargement par période est une des huit cases ; le ZIP du mois depuis « Ventes et achats » passe par la même préparation (S59).

| Table | Niveau | État | Rôle |
| --- | --- | --- | --- |
| [`preferences_tableau_de_bord`](preferences_tableau_de_bord.md) | Société | à changer | les écrans cabinet et expert_comptable disparaissent de la liste (Q3 B) |
| [`actions_traitees_de_la_societe`](actions_traitees_de_la_societe.md) | Société | existe | ActionTraiteeDeLaSociete · BelongsToSociete |
| [`telechargements_documents`](telechargements_documents.md) | Société | à changer | un téléchargement demandé par le cabinet lié ou l'expert-comptable déclaré vise son lien et passe par la case « téléchargement par période » ; origine ventes_et_achats pour le ZIP du mois (S59) |
| [`notifications`](notifications.md) | Société | à changer | Notification de Laravel, lue par son compte dans l'espace où elle se lit : sa société et, pour un établissement, cet établissement, par des clés composées (étude de la partie 26) |
