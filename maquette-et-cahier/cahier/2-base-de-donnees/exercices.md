# exercices

- Niveau : Société
- Partie : societe/tenue-de-l-exercice
- Reprend : nouvelle
- Rôle : un exercice de la société, ses dates, qui le tient et sa clôture.
- Règles : comptabilite.md:15-19,21, comptabilite-cloture-banque-et-tresorerie.md:29,40, caisse-et-clotures.md:91-96, regime-micro-et-reel.md:13,25-29,32-35, tva-exigible-et-regimes.md:90,96, declaration-de-tva.md:55, demandes-repetees.md:20, vitesse-et-tables-de-totaux.md:80, equipe-du-cabinet.md:29, methodes-du-cabinet.md:54, conservation-et-effacements.md:18, tables-de-la-base-suite.md:27
- Droits : ajouter, modifier (fin, fin_confirmee_le, fin_confirmee_par_id, fin_confirmee_par_nom, tenue, etat, clos_le, clos_par_nom, donnees_effacees_le, lien_id, cabinet_id, clos_par_id, clos_par_cabinet_id)
- Formulaire : fin, tenue
- Conservation : dix ans depuis la clôture de l'exercice, sans effacement
- Lecture : comptable
- Auteurs : clos_par facultatif

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| debut | jour | non | — | premier jour, au calendrier de chaque établissement |
| fin | jour | non | — | dernier jour ; d'office le dernier jour du mois de fin d'exercice |
| fin_confirmee_le | instant | oui | — | date de clôture saisie ou confirmée par la société : premier exercice, et exercice ouvert en 2026 |
| fin_confirmee_par_id | → users | oui | — | propriétaire ou administrateur autorisé qui l'a confirmée |
| fin_confirmee_par_nom | texte(1,255) | oui | — | son nom à cet instant |
| tenue | liste(dans_piliqi, par_expert_comptable, hors_de_piliqi) | non | — | « Tenue dans PILIQI », « Tenue par mon expert-comptable » ou « Tenue hors de PILIQI » ; sans « Comptabilité » et au régime micro, hors de PILIQI |
| etat | liste(ouvert, clos, sans_objet) | non | ouvert | sans objet : exercice déjà ouvert d'une année revenue au régime micro |
| clos_le | instant | oui | — | clôture définitive |
| clos_par_nom | texte(1,500) | oui | — | nom de qui a clôturé, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société » |
| donnees_effacees_le | instant | oui | — | données dont le terme est passé effacées, sur l'accord du propriétaire, dix ans après sa fin ; un exercice gardé se repropose chaque année |

- Contrôle : `exercices_dates_dans_l_ordre` : `debut <= fin`
- Contrôle : `exercices_fin_confirmee_entiere` : `num_nonnulls(fin_confirmee_le, fin_confirmee_par_id, fin_confirmee_par_nom) IN (0, 3)`
- Contrôle : `exercices_cloture_entiere` : `(etat = 'clos') = (clos_le IS NOT NULL) AND (clos_le IS NULL) = (clos_par_nom IS NULL) AND (clos_le IS NULL) = (num_nonnulls(clos_par_id, clos_par_cabinet_id) = 0)` — une clôture a sa date et son auteur
- Contrôle : `exercices_effacement_apres_dix_ans` : `donnees_effacees_le IS NULL OR (donnees_effacees_le AT TIME ZONE 'UTC')::date >= (fin + interval '10 years')::date`
- Contrôle : `exercices_cloture_tenue_dans_piliqi` : `etat <> 'clos' OR tenue <> 'hors_de_piliqi'` — un exercice tenu hors de PILIQI ne s'y clôture pas
- Sans chevauchement : (societe_id) de debut à fin où `etat <> 'sans_objet'` — un jour appartient à un seul exercice
- Index : (societe_id, fin DESC, id DESC) — liste des exercices, exercice d'une date, et exercices clos depuis dix ans
- Figé : toujours : debut — un exercice garde son premier jour
- Figé : quand `etat <> 'ouvert'` : fin, fin_confirmee_le, fin_confirmee_par_id, fin_confirmee_par_nom, tenue, etat, clos_le, clos_par_nom, lien_id, cabinet_id, clos_par_id, clos_par_cabinet_id — un exercice clos ou sans objet ne change plus et ne se rouvre pas
- Figé : quand `donnees_effacees_le IS NOT NULL` : donnees_effacees_le — l'effacement se note une seule fois
- Déclencheur : `exercices_20_suite_sans_trou` : refuse un exercice qui ne commence pas le lendemain du précédent, hors le premier exercice et celui qui suit une année au régime micro
- Déclencheur : `exercices_20_fin_permise` : refuse de changer la date de fin après la première vente d'un établissement de la société, hors la confirmation de l'exercice ouvert en 2026, la procédure de l'éditeur avec sa ligne de `changements_fin_exercice`, et le retour au régime micro, qui le finit le 31 décembre ; refuse une fin d'avant la dernière clôture d'exercice de la caisse
- Déclencheur : `exercices_20_tenue_permise` : refuse « Tenue dans PILIQI » et « Tenue par mon expert-comptable » sans la fonction « Comptabilité » ou au régime micro, et « Tenue par mon expert-comptable » sans un cabinet lié ou un expert-comptable déclaré qui a les accès voulus, ou dans un cabinet
- Déclencheur : `exercices_20_cloture_permise` : refuse la clôture avant la fin de l'exercice, avant celle du précédent, sauf s'il est « Tenue hors de PILIQI » ou sans objet, avant l'arrêté des comptes, avec un travail d'inventaire encore proposé, avec un solde au compte 4711, avec une période de TVA de l'exercice ni déclarée ni notée, pour une société résiliée, révoquée ou close, par un compte qui ne tient pas la comptabilité de l'exercice, par un compte du cabinet lié autre que le signataire valable du dossier, par un membre de l'expert-comptable déclaré ; le geste du cabinet lié lit d'abord, dans le contexte du cabinet, la lettre de mission signée et le visa de niveau 3, et refuse lui-même la clôture qui attend ce visa
