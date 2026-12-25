# questions_pieces

- Niveau : Lien
- Partie : cabinet/ventes-et-achats
- Reprend : nouvelle
- Rôle : une question du comptable à la société sur une pièce d'un établissement, et sa réponse ; les fichiers de la réponse sont dans `pieces_deposees`.
- Règles : echanges-cabinet-client.md:17-20,23,24,26,27,29, cabinet-hors-des-etablissements.md:23,29,31,32,35,36, isolation-et-lectures.md:44-46, isolation-cabinets.md:31,78,83, tables-de-la-base.md:48-55, tables-de-la-base-suite.md:27, vitesse-et-tables-de-totaux.md:45, demandes-repetees.md:24
- Lecture : liens terminés
- Droits : ajouter, modifier (statut, relancee_le, reponse, repondue_le, repondue_par_id, repondue_par_nom, close_le)
- Formulaire : texte, echeance, reponse
- Conservation : dix ans depuis son écriture, puis effacée par la fonction unique des effacements
- Auteurs : posee_par

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| etablissement_id | → etablissements | non | — | établissement de la pièce, copié de son suivi ; toute lecture se filtre par lui |
| suivi_piece_id | → suivis_pieces_cabinet | non | — | pièce visée, par son suivi |
| piece_nom | texte(1,255) | non | — | nature, numéro et date de la pièce, que lit encore l'équipe d'un dossier au lien terminé |
| texte | texte(1,5000) | non | — | question |
| statut | liste(posee, repondue, close, close_lien_termine) | non | posee | « Posée », « Répondue », « Close » quand sa pièce est marquée « Traitée », ou « Close, lien terminé » |
| echeance | jour | non | — | date attendue, au calendrier du territoire du siège de la société |
| relancee_le | instant | oui | — | dernière relance, une par jour au plus |
| reponse | texte(1,5000) | oui | — | réponse de la société ; vide quand elle répond par une pièce jointe seule |
| repondue_le | instant | oui | — | instant de la réponse |
| repondue_par_id | → users | oui | — | compte de la société qui a répondu |
| repondue_par_nom | texte(1,255) | oui | — | son nom à cet instant |
| posee_par_nom | texte(1,500) | non | — | nom de l'auteur à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société » |
| close_le | instant | oui | — | close avec le marquage de sa pièce, ou à la fin du lien |

- Clé : (societe_id, etablissement_id, suivi_piece_id) → suivis_pieces_cabinet (societe_id, etablissement_id, id)
- Contrôle : `questions_pieces_texte_ecrit` : `texte ~ '\S' AND (reponse IS NULL OR reponse ~ '\S')` — jamais des espaces seuls
- Contrôle : `questions_pieces_cabinet_de_l_auteur` : `(cabinet_id IS NOT NULL) = (posee_par_cabinet_id IS NOT NULL)` — le cabinet n'est nommé que pour une question d'un de ses comptes
- Contrôle : `questions_pieces_reponse_entiere` : `num_nonnulls(repondue_le, repondue_par_id, repondue_par_nom) IN (0, 3) AND (reponse IS NULL OR repondue_le IS NOT NULL) AND (statut <> 'repondue' OR repondue_le IS NOT NULL) AND (statut <> 'posee' OR repondue_le IS NULL)` — une réponse a son auteur et sa date
- Contrôle : `questions_pieces_cloture_datee` : `(statut IN ('close', 'close_lien_termine')) = (close_le IS NOT NULL)`
- Index : (societe_id, lien_id, etablissement_id, statut, echeance, id) où `close_le IS NULL` — questions ouvertes, réponses reçues et retards, « À faire » du comptable
- Index : (societe_id, etablissement_id, statut, echeance, id) où `close_le IS NULL` — « À faire » d'un établissement
- Index : (societe_id, suivi_piece_id, id) — fil des questions d'une pièce
- Index : (societe_id, lien_id, created_at DESC, id DESC) — questions d'un lien, terminé compris
- Figé : toujours : lien_id, cabinet_id, etablissement_id, suivi_piece_id, piece_nom, texte, echeance, posee_par_id, posee_par_cabinet_id, posee_par_nom — une question posée ne change plus
- Figé : quand `repondue_le IS NOT NULL` : reponse, repondue_le, repondue_par_id, repondue_par_nom — une réponse donnée ne change plus
- Figé : quand `close_le IS NOT NULL` : statut, relancee_le, reponse, repondue_le, repondue_par_id, repondue_par_nom, close_le — une question close ne se rouvre pas
- Déclencheur : `questions_pieces_20_etats_dans_l_ordre` : refuse une réponse sans texte ni pièce jointe, une relance le même jour qu'une autre, et une question close autrement que par le marquage « Traitée » de sa pièce ou la fin du lien, que PILIQI seul écrit dans leur transaction
- Déclencheur : `questions_pieces_20_auteur_permis` : refuse une question d'un autre que l'expert-comptable déclaré ou le signataire, le chef de mission, le collaborateur comptable ou l'assistant du dossier, ou sur un établissement ou sous une case qui n'est plus ouverte, une réponse d'un compte qui ne voit pas la pièce, et tout geste hors d'un lien actif ou d'une déclaration en cours, relu sous verrou ; une question ouverte dont la case s'est fermée se répond encore
