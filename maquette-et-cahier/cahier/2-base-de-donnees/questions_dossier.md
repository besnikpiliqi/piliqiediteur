# questions_dossier

- Niveau : Lien
- Partie : cabinet/echanges
- Reprend : nouvelle
- Rôle : une question du comptable à la société sur son dossier, hors des pièces de « Ventes et achats », et sa réponse.
- Règles : echanges-cabinet-client.md:17-25,27,29, tables-de-la-base-suite.md:27, tables-de-la-base.md:48-55, isolation-cabinets.md:31,57,58,67,78, vitesse-et-tables-de-totaux.md:43,44, emails-audit-fichiers.md:33, demandes-repetees.md:25
- Lecture : liens terminés
- Droits : ajouter, modifier (paie, statut, relancee_le, reponse, repondue_le, repondue_par_id, repondue_par_nom, close_le)
- Formulaire : texte, paie, operation_bancaire_id, ecriture_id, echeance, reponse
- Conservation : dix ans depuis son écriture, puis effacée par la fonction unique des effacements
- Auteurs : posee_par

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| texte | texte(1,5000) | non | — | question |
| paie | booléen | non | false | marque « Paie », qui ne s'enlève jamais |
| operation_bancaire_id | → operations_bancaires | oui | — | opération de banque visée |
| ecriture_id | → ecritures | oui | — | écriture visée |
| statut | liste(posee, repondue, close, close_lien_termine) | non | posee | « Posée », « Répondue », « Close » ou « Close, lien terminé » |
| echeance | jour | non | — | date attendue, au calendrier du territoire du siège de la société |
| relancee_le | instant | oui | — | dernière relance, une par jour au plus |
| reponse | texte(1,5000) | oui | — | réponse de la société ; vide quand elle répond par une pièce jointe seule |
| repondue_le | instant | oui | — | instant de la réponse |
| repondue_par_id | → users | oui | — | propriétaire qui a répondu |
| repondue_par_nom | texte(1,255) | oui | — | son nom à cet instant |
| posee_par_nom | texte(1,500) | non | — | nom de l'auteur à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société » |
| close_le | instant | oui | — | close par le comptable, ou à la fin du lien |

- Contrôle : `questions_dossier_texte_ecrit` : `texte ~ '\S' AND (reponse IS NULL OR reponse ~ '\S')` — jamais des espaces seuls
- Contrôle : `questions_dossier_une_cible_au_plus` : `num_nonnulls(operation_bancaire_id, ecriture_id) <= 1` — une opération, une écriture, ou le dossier
- Contrôle : `questions_dossier_cabinet_de_l_auteur` : `(cabinet_id IS NOT NULL) = (posee_par_cabinet_id IS NOT NULL)` — le cabinet n'est nommé que pour une question d'un de ses comptes
- Contrôle : `questions_dossier_reponse_entiere` : `num_nonnulls(repondue_le, repondue_par_id, repondue_par_nom) IN (0, 3) AND (reponse IS NULL OR repondue_le IS NOT NULL) AND (statut <> 'repondue' OR repondue_le IS NOT NULL) AND (statut <> 'posee' OR repondue_le IS NULL)` — une réponse a son auteur et sa date
- Contrôle : `questions_dossier_cloture_datee` : `(statut IN ('close', 'close_lien_termine')) = (close_le IS NOT NULL)`
- Index : (societe_id, statut, echeance, id) où `close_le IS NULL` — questions ouvertes, réponses reçues et retards, « À faire » de la société et accueil du comptable
- Index : (societe_id, created_at DESC, id DESC) — « Échanges », toutes les questions du dossier
- Index : (societe_id, lien_id, created_at DESC, id DESC) — questions d'un lien, terminé compris
- Figé : toujours : lien_id, cabinet_id, texte, operation_bancaire_id, ecriture_id, echeance, posee_par_id, posee_par_cabinet_id, posee_par_nom — une question posée ne change plus
- Figé : quand `paie` : paie — la marque « Paie » ne s'enlève jamais
- Figé : quand `repondue_le IS NOT NULL` : reponse, repondue_le, repondue_par_id, repondue_par_nom — une réponse donnée ne change plus
- Figé : quand `close_le IS NOT NULL` : statut, relancee_le, reponse, repondue_le, repondue_par_id, repondue_par_nom, close_le — une question close ne se rouvre pas
- Déclencheur : `questions_dossier_20_etats_dans_l_ordre` : refuse une réponse sans texte ni pièce jointe, et une relance le même jour qu'une autre
- Déclencheur : `questions_dossier_20_auteur_permis` : refuse un auteur de la société autre que l'expert-comptable déclaré, une réponse d'un autre que le propriétaire, tout geste d'un compte hors d'un lien actif ou d'une déclaration en cours, relu sous verrou, et tout geste du comptable sur une question « Paie » sans le partage « paie » ; PILIQI seul écrit « Close, lien terminé », dans la transaction de la fin du lien
