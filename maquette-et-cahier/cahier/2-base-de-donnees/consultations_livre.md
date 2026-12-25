# consultations_livre

- Niveau : Établissement
- Partie : etablissement/livre-de-police
- Reprend : nouvelle
- Rôle : journal des consultations du livre de police : qui a lu quoi, à l'instant où la ligne se crée, et sur quel poste ; écrit par une fonction de la base à chaque lecture, même en lecture seule.
- Règles : livre-de-police-et-occasion.md:21-23, conservation-et-effacements.md:49, isolation-espace-de-la-societe.md:45, tables-de-la-base.md:162
- Droits : lecture seule
- Formulaire : aucune
- Conservation : effacée un an après la consultation, par la fonction des effacements

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| livre_id | → livres_police | non | — | livre consulté |
| auteur_id | → users | non | — | compte qui a lu |
| objet | liste(livre, ligne, fiche_rachat, fiche_depot, recherche, telechargement, presentation) | non | — | ce qui a été lu |
| rachat_id | → rachats | oui | — | ligne lue, dite par son uuid |
| recherche | texte(1,200) | oui | — | recherche faite |
| periode_du | jour | oui | — | premier jour téléchargé ou présenté |
| periode_au | jour | oui | — | dernier jour téléchargé ou présenté |
| poste | texte(1,100) | non | — | poste reconnu ou appareil, tel que montré à l'écran |

- Clé : (etablissement_id, livre_id, rachat_id) → rachats (etablissement_id, livre_id, id)
- Contrôle : `consultations_livre_detail_de_son_objet` : `(rachat_id IS NOT NULL) = (objet IN ('ligne', 'fiche_rachat', 'fiche_depot')) AND (recherche IS NOT NULL) = (objet = 'recherche') AND num_nonnulls(periode_du, periode_au) = CASE WHEN objet IN ('telechargement', 'presentation') THEN 2 ELSE 0 END`
- Contrôle : `consultations_livre_periode_dans_l_ordre` : `periode_du <= periode_au`
- Index : (etablissement_id, livre_id, created_at DESC, id DESC) — journal d'un livre pour une période, cinquante lignes par page
- Index : (etablissement_id, created_at) — tâche qui efface les consultations au bout d'un an
- Figé : toujours : toute la ligne — une consultation ne change jamais ; la fonction des effacements seule la supprime
