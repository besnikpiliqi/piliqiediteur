### taches_dossier

- Niveau : Cabinet
- Partie : cabinet/echeancier
- Reprend : nouvelle
- Rôle : une échéance ou une note du foyer fiscal d'un dirigeant, ou une tâche que l'équipe se note dans un dossier ; les échéances du client sont des lignes de la société, dans `echeances`.
- Règles : missions-du-cabinet.md:46,47, tables-de-la-base-suite.md:16, isolation-et-lectures.md:49, vitesse-et-tables-de-totaux.md:41, equipe-du-cabinet.md:72,74, cabinet-hors-des-etablissements.md:39, demandes-repetees.md:27
- Droits : ajouter, modifier (texte, due_le, faite_le, faite_par_id, faite_par_nom)
- Formulaire : nature, texte, due_le
- Conservation : dix ans, sans purge, même après la fin du lien

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| dossier_id | → dossiers_cabinet | oui | — | dossier d'une tâche |
| foyer_id | → foyers_fiscaux | oui | — | foyer fiscal d'une échéance ou d'une note |
| nature | liste(tache, declaration_revenus, ifi, note) | non | — | tâche d'un dossier ; déclaration de revenus, impôt sur la fortune immobilière ou note d'un foyer |
| texte | texte(1,2000) | non | — | intitulé, ou texte de la note |
| due_le | jour | oui | — | date limite, celle du calendrier fiscal pour une déclaration ; vide pour une note |
| faite_le | instant | oui | — | marquée faite |
| faite_par_id | → users | oui | — | qui l'a marquée |
| faite_par_nom | texte(1,255) | oui | — | son nom à cet instant |
| ajoutee_par_id | → users | non | — | auteur |
| ajoutee_par_nom | texte(1,255) | non | — | son nom à cet instant |

- Contrôle : `taches_dossier_dossier_ou_foyer` : `(nature = 'tache') = (dossier_id IS NOT NULL) AND (nature = 'tache') = (foyer_id IS NULL)` — un dossier ou un foyer, jamais les deux
- Contrôle : `taches_dossier_datee` : `(nature = 'note') = (due_le IS NULL) AND (nature <> 'note' OR faite_le IS NULL)`
- Contrôle : `taches_dossier_faite_signee` : `num_nonnulls(faite_le, faite_par_id, faite_par_nom) IN (0, 3)`
- Index : (societe_id, due_le, id) où `faite_le IS NULL AND due_le IS NOT NULL` — « Échéancier », ce qui reste à faire
- Index : (societe_id, dossier_id, due_le, id) où `dossier_id IS NOT NULL` — tâches d'un dossier
- Index : (societe_id, foyer_id, due_le, id) où `foyer_id IS NOT NULL` — échéances et notes d'un foyer
- Figé : toujours : dossier_id, foyer_id, nature, ajoutee_par_id, ajoutee_par_nom
- Figé : quand `faite_le IS NOT NULL` : toute la ligne
- Déclencheur : `taches_dossier_20_equipe_et_dossier_lie` : refuse toute écriture dans un dossier, ou un foyer rattaché à un dossier, au lien terminé, ou d'un compte sans rôle dans l'équipe du dossier ou du foyer, ou à la consultation
