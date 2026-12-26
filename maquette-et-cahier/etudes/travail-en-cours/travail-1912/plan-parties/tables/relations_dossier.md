### relations_dossier

- Niveau : Cabinet
- Partie : cabinet/identification-du-client
- Reprend : nouvelle
- Rôle : une relation d'affaires du cabinet avec le client d'un dossier, une par lien, née avec lui ; sa fin date la conservation de la vigilance.
- Règles : TBS19, EQC76, CBS37,51, CSE34
- Droits : ajouter, modifier (lien_termine_le, issue, motif_refus, fin_le, choix_le, note_par_id, note_par_nom)
- Formulaire : issue, motif_refus, fin_le
- Conservation : cinq ans après la fin de la relation ou le refus de la mission, avec sa vigilance, puis supprimée par la fonction des effacements

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| dossier_id | → dossiers_cabinet | non | — | dossier |
| lien_id | → liens_cabinet | non | — | lien qui ouvre la relation |
| client_societe_id | → societes | non | — | société cliente de ce lien |
| lien_termine_le | instant | oui | — | fin du lien ; vide tant qu'il est actif |
| issue | liste(finie, refus, continue, reprise) | oui | — | relation finie, mission refusée, relation qui continue hors de PILIQI, ou reprise par la nouvelle relation du dossier |
| motif_refus | texte(1,1000) | oui | — | motif du refus de la mission, gardé au cabinet et jamais montré à la société |
| fin_le | jour | oui | — | fin de la relation ou refus de la mission ; au départ et à la révocation du cabinet, jour de la fin du lien |
| choix_le | jour | oui | — | dernier choix « La relation continue hors de PILIQI », redemandé chaque année |
| note_par_id | → users | oui | — | propriétaire ou signataire qui a noté l'issue ; vide quand PILIQI l'écrit |
| note_par_nom | texte(1,255) | oui | — | son nom à cet instant |

- Unique : (societe_id, dossier_id, lien_id)
- Unique : (societe_id, lien_id)
- Unique : `relations_dossier_une_ouverte_par_dossier` : (societe_id, dossier_id) où `lien_termine_le IS NULL`
- Clé : (societe_id, lien_id, client_societe_id) → liens_cabinet (cabinet_id, id, societe_id)
- Contrôle : `relations_dossier_issue_apres_le_lien` : `issue IS NULL OR lien_termine_le IS NOT NULL` — une issue se note à la fin du lien
- Contrôle : `relations_dossier_dates_de_l_issue` : `(fin_le IS NOT NULL) = (issue IS NOT NULL AND issue IN ('finie', 'refus')) AND (choix_le IS NOT NULL) = (issue IS NOT NULL AND issue = 'continue')` — chaque issue a sa seule date
- Contrôle : `relations_dossier_motif_d_un_refus` : `motif_refus IS NULL OR (issue IS NOT DISTINCT FROM 'refus' AND motif_refus ~ '\S')` — un motif ne s'écrit que pour une mission refusée
- Contrôle : `relations_dossier_auteur_de_l_issue` : `(note_par_id IS NULL) = (note_par_nom IS NULL) AND (issue IS NULL OR issue IN ('finie', 'reprise') OR note_par_id IS NOT NULL)` — un refus et un choix ont leur auteur
- Index : (societe_id) où `lien_termine_le IS NOT NULL AND issue IS NULL` — « À faire » : fin de la relation à noter
- Index : (societe_id, choix_le) où `issue = 'continue'` — rappel de chaque année
- Index : (societe_id, fin_le) où `fin_le IS NOT NULL` — vigilance à effacer cinq ans après
- Figé : toujours : dossier_id, lien_id, client_societe_id
- Figé : quand `lien_termine_le IS NOT NULL` : lien_termine_le
- Figé : quand `issue IN ('finie', 'refus', 'reprise')` : issue, motif_refus, fin_le, choix_le, note_par_id, note_par_nom — une fin notée ne change plus
- Déclencheur : `relations_dossier_20_lien_et_auteur` : refuse une relation qui naît hors du lien actif du dossier, une fin de lien tant que le lien est actif, une date à venir, un auteur qui n'est ni le propriétaire ni le signataire du dossier, et une « reprise » sans nouveau lien
