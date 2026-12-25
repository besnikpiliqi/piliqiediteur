# foyers_fiscaux

- Niveau : Cabinet
- Partie : cabinet/foyer-fiscal
- Reprend : nouvelle
- Rôle : le dossier du foyer fiscal d'un dirigeant, rattaché au dossier d'un client lié ; ses pièces sont dans `pieces_dossier`, ses notes et ses échéances dans `echeances_foyer`, son équipe dans `membres_foyer`.
- Règles : missions-du-cabinet.md:46,47, tables-de-la-base-suite.md:16,22, equipe-du-cabinet.md:72,74, isolation-cabinets.md:54, demandes-repetees.md:27, emails-audit-fichiers.md:41
- Droits : ajouter, modifier (dossier_id, dirigeant)
- Formulaire : dirigeant
- Conservation : dix ans, sans purge, même après la fin du lien ; « Effacer maintenant » d'un cabinet parti l'efface par la fonction des effacements

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| dossier_id | → dossiers_cabinet | non | — | dossier de rattachement, dont le foyer suit le lien |
| dirigeant | texte(1,255) | non | — | nom du dirigeant dont c'est le foyer |
| cree_par_id | → users | non | — | qui l'a créé |
| cree_par_nom | texte(1,255) | non | — | son nom à cet instant |

- Index : (societe_id, dossier_id, id) — foyers rattachés à un dossier
- Figé : toujours : cree_par_id, cree_par_nom
- Déclencheur : `foyers_fiscaux_20_dossier_lie` : refuse qu'un foyer naisse sur un dossier au lien terminé ou y passe, et, quand le lien de son dossier a pris fin, tout changement autre que son rattachement à un dossier lié
- Déclencheur : `foyers_fiscaux_20_rattachement_par_le_proprietaire` : refuse un changement du dossier de rattachement par un autre que le propriétaire du cabinet
