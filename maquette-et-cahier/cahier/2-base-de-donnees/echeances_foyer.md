# echeances_foyer

- Niveau : Cabinet
- Partie : cabinet/foyer-fiscal
- Reprend : nouvelle
- Rôle : une échéance ou une note du foyer fiscal d'un dirigeant ; les échéances de la société cliente sont dans `echeances`.
- Règles : missions-du-cabinet.md:46,47, tables-de-la-base-suite.md:16, isolation-et-lectures.md:49, vitesse-et-tables-de-totaux.md:41, equipe-du-cabinet.md:72,74, demandes-repetees.md:27
- Droits : ajouter, modifier (texte, due_le, faite_le, faite_par_id, faite_par_nom)
- Formulaire : nature, texte, due_le
- Conservation : dix ans, sans purge, même après la fin du lien ; « Effacer maintenant » d'un cabinet parti l'efface par la fonction des effacements

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| foyer_id | → foyers_fiscaux | non | — | foyer fiscal |
| nature | liste(declaration_revenus, ifi, note) | non | — | échéance de la déclaration de revenus ou de l'impôt sur la fortune immobilière, ou note |
| texte | texte(1,2000) | non | — | intitulé de l'échéance, ou texte de la note |
| due_le | jour | oui | — | date limite, proposée par le calendrier fiscal ; vide pour une note |
| faite_le | instant | oui | — | échéance marquée faite |
| faite_par_id | → users | oui | — | qui l'a marquée |
| faite_par_nom | texte(1,255) | oui | — | son nom à cet instant |
| ajoutee_par_id | → users | non | — | auteur |
| ajoutee_par_nom | texte(1,255) | non | — | son nom à cet instant |

- Contrôle : `echeances_foyer_datee` : `(nature = 'note') = (due_le IS NULL) AND (nature <> 'note' OR faite_le IS NULL)` — une échéance a sa date, une note n'en a pas
- Contrôle : `echeances_foyer_faite_signee` : `num_nonnulls(faite_le, faite_par_id, faite_par_nom) IN (0, 3)`
- Index : (societe_id, due_le, id) où `faite_le IS NULL AND due_le IS NOT NULL` — « Échéancier », ce qui reste à faire
- Index : (societe_id, foyer_id, due_le, id) — échéances et notes d'un foyer
- Figé : toujours : foyer_id, nature, ajoutee_par_id, ajoutee_par_nom
- Figé : quand `faite_le IS NOT NULL` : toute la ligne
- Déclencheur : `echeances_foyer_20_equipe_et_dossier_lie` : refuse toute écriture dans un foyer rattaché à un dossier au lien terminé, ou d'un compte sans rôle dans l'équipe du foyer, ou à la consultation
