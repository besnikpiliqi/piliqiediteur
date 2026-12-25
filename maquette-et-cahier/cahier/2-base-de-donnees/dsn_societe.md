# dsn_societe

- Niveau : Société et établissement
- Partie : societe/remunerations
- Reprend : nouvelle
- Rôle : la DSN d'un mois et d'un établissement employeur, son échéance et la note de son dépôt.
- Règles : missions-du-cabinet.md:18,27-29,31, tableau-de-bord.md:52, vitesse-et-tables-de-totaux.md:76, cabinets.md:84, comptes-et-equipe.md:70,71, conservation-et-effacements.md:19, demandes-repetees.md:27, tables-de-la-base.md:48-55
- Lecture : hors établissement
- Droits : ajouter, modifier (etat, depose_le, compte_rendu_id, motif_rejet, derniere, note_par_id, note_par_cabinet_id, lien_id, cabinet_id, note_par_nom, note_par_qualite, signataire_nom, signataire_qualite)
- Auteurs : note_par facultatif
- Formulaire : depose_le, etat, motif_rejet, derniere
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| mois | jour | non | — | premier jour du mois déclaré |
| due_le | jour | non | — | échéance, le 5 ou le 15 du mois suivant d'après les réglages de la paie, ou le jour ouvrable d'après |
| etat | liste(a_deposer, deposee, rejetee) | non | a_deposer | à déposer, déposée ou rejetée ; une DSN rejetée est de nouveau à déposer |
| depose_le | jour | oui | — | date du dernier dépôt, fait hors de PILIQI |
| compte_rendu_id | → pieces_paie | oui | — | son compte rendu |
| motif_rejet | texte(1,1000) | oui | — | motif du rejet |
| derniere | booléen | non | false | compte de l'employeur radié : aucune DSN ne suit |
| note_par_nom | texte(1,255) | oui | — | auteur de la dernière note, son nom à cet instant |
| note_par_qualite | liste(proprietaire, expert_comptable, gestionnaire_paie, signataire) | oui | — | sa qualité |
| signataire_nom | texte(1,255) | oui | — | signataire du cabinet au titre du mandat duquel la note est faite |
| signataire_qualite | texte(1,150) | oui | — | sa qualité |

- Unique : `dsn_societe_une_par_mois` : (societe_id, etablissement_id, mois)
- Clé : (societe_id, etablissement_id, mois, compte_rendu_id) → pieces_paie (societe_id, etablissement_id, mois, id)
- Contrôle : `dsn_societe_d_un_employeur` : `etablissement_id IS NOT NULL`
- Contrôle : `dsn_societe_premier_du_mois` : `extract(day from mois) = 1`
- Contrôle : `dsn_societe_echeance_du_mois_suivant` : `due_le BETWEEN (mois + interval '1 month')::date + 4 AND (mois + interval '1 month')::date + 24`
- Contrôle : `dsn_societe_note_entiere` : `num_nonnulls(depose_le, compte_rendu_id, note_par_nom, note_par_qualite) = CASE etat WHEN 'a_deposer' THEN 0 ELSE 4 END AND (note_par_nom IS NOT NULL) = (num_nonnulls(note_par_id, note_par_cabinet_id) = 1)`
- Contrôle : `dsn_societe_rejet_motive` : `(etat = 'rejetee') = (motif_rejet IS NOT NULL) AND (motif_rejet IS NULL OR motif_rejet ~ '\S')`
- Contrôle : `dsn_societe_mandat_du_signataire` : `num_nonnulls(signataire_nom, signataire_qualite) = CASE WHEN note_par_cabinet_id IS NULL THEN 0 ELSE 2 END` — le cabinet note au titre du mandat de son signataire
- Contrôle : `dsn_societe_qualite_de_l_auteur` : `note_par_qualite IS NULL OR (note_par_cabinet_id IS NOT NULL) = (note_par_qualite IN ('gestionnaire_paie', 'signataire'))`
- Index : (societe_id, due_le) où `etat <> 'deposee'` — « À faire », DSN à déposer, passée ou rejetée
- Figé : toujours : mois, due_le
- Déclencheur : `dsn_societe_20_etats_suivis` : refuse un retour à « à déposer », le rejet d'une DSN déjà rejetée, et un compte rendu qui n'en est pas un
- Déclencheur : `dsn_societe_20_auteur_permis` : refuse une note d'un comptable hors d'un lien actif ou d'une déclaration en cours qui a le partage « paie » et ouvre l'établissement, et d'un cabinet sans signataire valable au dossier
