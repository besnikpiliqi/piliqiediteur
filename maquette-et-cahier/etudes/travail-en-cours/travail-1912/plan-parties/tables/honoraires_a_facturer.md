### honoraires_a_facturer

- Niveau : Cabinet
- Partie : cabinet/honoraires-a-facturer
- Reprend : nouvelle
- Rôle : une ligne d'« Honoraires à facturer » : ce qu'une lettre signée des deux côtés permet de facturer pour une période, ou ce qu'« Ajouter des honoraires » y met ; la facture ou le reçu d'acompte qui la reprend la vise.
- Règles : PRO28,29,41,42, EQC43,46,68,72,77, CBS20, DRE26, VIT42, ISO49, TAB47,53, TBS16
- Droits : ajouter, modifier (etat, motif, minutes, montant_ttc)
- Formulaire : mission_id, nature, periode_du, periode_au, objet, montant_ttc, piece_dossier_id, motif
- Conservation : dix ans, sans purge, même après la fin du lien ; « Effacer maintenant » d'un cabinet parti l'efface par la fonction des effacements

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| dossier_id | → dossiers_cabinet | non | — | dossier |
| lettre_mission_id | → lettres_mission | non | — | lettre signée des deux côtés qui la fonde |
| mission_id | → missions_dossier | oui | — | mission de cette lettre ; vide : toutes ses missions |
| nature | liste(forfait, provision, temps, travail_en_plus, resultat) | non | — | nature de l'honoraire, dite par la ligne de la facture |
| periode_du | jour | non | — | premier jour de la période facturée ; date d'une provision ou d'un travail |
| periode_au | jour | non | — | dernier jour |
| objet | texte(1,500) | oui | — | travail en plus, ou résultat obtenu |
| taux_horaire | centimes(1,99999999) | oui | — | temps passé : taux horaire TTC de la lettre |
| minutes | entier(1,10000000) | oui | — | temps passé : minutes confirmées, lues dans les saisies de la période ; vide « À préciser » |
| montant_ttc | centimes(1,99999999999) | oui | — | prix TTC, PU TTC de la ligne de la facture ; vide « À préciser » |
| etat | liste(a_emettre, a_preciser, mise_de_cote, emise, close) | non | a_emettre | à émettre, « À préciser » pour un temps passé, « Mises de côté », émise, ou « Close » quand la dernière facture après la fin du lien ne la reprend pas |
| motif | texte(1,500) | oui | — | motif de « Mettre de côté » |
| piece_dossier_id | → pieces_dossier | oui | — | accord écrit du client, avec sa date, pour un travail en plus ou un résultat |
| ajoutee_par_id | → users | oui | — | qui l'a saisie par « Ajouter des honoraires » ; vide : proposée par PILIQI |
| ajoutee_par_nom | texte(1,255) | oui | — | son nom à cet instant |

- Unique : `honoraires_a_facturer_une_par_periode` : (societe_id, lettre_mission_id, mission_id, nature, periode_du) nuls égaux où `nature IN ('forfait', 'provision', 'temps')`
- Clé : (societe_id, dossier_id, lettre_mission_id) → lettres_mission (societe_id, dossier_id, id)
- Clé : (societe_id, dossier_id, lettre_mission_id, mission_id) → missions_dossier (societe_id, dossier_id, lettre_mission_id, id)
- Clé : (societe_id, dossier_id, piece_dossier_id) → pieces_dossier (societe_id, dossier_id, id)
- Contrôle : `honoraires_a_facturer_periode` : `periode_du <= periode_au`
- Contrôle : `honoraires_a_facturer_temps_au_taux` : `CASE WHEN nature = 'temps' THEN taux_horaire IS NOT NULL AND num_nonnulls(minutes, montant_ttc) IN (0, 2) AND (minutes IS NULL OR montant_ttc = (minutes::bigint * taux_horaire + 30) / 60) ELSE num_nonnulls(taux_horaire, minutes) = 0 AND montant_ttc IS NOT NULL END` — heures × taux, arrondi une fois au centime, un demi-centime au supérieur
- Contrôle : `honoraires_a_facturer_montant_de_l_etat` : `(etat <> 'a_preciser' OR (nature = 'temps' AND montant_ttc IS NULL)) AND (etat NOT IN ('a_emettre', 'emise') OR montant_ttc IS NOT NULL)` — seul un temps passé se précise
- Contrôle : `honoraires_a_facturer_motif` : `CASE etat WHEN 'mise_de_cote' THEN motif IS NOT NULL WHEN 'close' THEN true ELSE motif IS NULL END`
- Contrôle : `honoraires_a_facturer_accord_ecrit` : `num_nonnulls(objet, piece_dossier_id, ajoutee_par_id, ajoutee_par_nom) = CASE WHEN nature IN ('travail_en_plus', 'resultat') THEN 4 ELSE 0 END` — ce qui se saisit a son objet, son accord écrit et son auteur
- Contrôle : `honoraires_a_facturer_resultat_d_une_mission` : `nature <> 'resultat' OR mission_id IS NOT NULL`
- Index : (societe_id, dossier_id, periode_du, id) où `etat IN ('a_emettre', 'a_preciser')` — lignes à émettre d'un dossier
- Index : (societe_id, etat, periode_du, id) où `etat IN ('a_emettre', 'a_preciser', 'mise_de_cote')` — « Honoraires à facturer », ses onglets et leur nombre
- Figé : toujours : dossier_id, lettre_mission_id, mission_id, nature, periode_du, periode_au, objet, taux_horaire, piece_dossier_id, ajoutee_par_id, ajoutee_par_nom
- Figé : quand `nature <> 'temps'` : montant_ttc
- Figé : quand `etat IN ('emise', 'close')` : toute la ligne
- Déclencheur : `honoraires_a_facturer_20_de_la_lettre` : refuse une lettre qui n'est pas signée des deux côtés, un forfait, une provision, un temps ou un résultat que la lettre ne prévoit pas, un montant, un taux ou une période qui n'est pas le sien, une période qui commence à la prise d'effet de la lettre suivante signée des deux côtés ou après, et une pièce qui n'est pas un accord d'honoraires
- Déclencheur : `honoraires_a_facturer_20_resultat_permis` : refuse un honoraire lié à un résultat sur une mission autre que juridique ou de conseil
- Déclencheur : `honoraires_a_facturer_20_auteur_permis` : refuse une saisie d'un autre que le propriétaire du cabinet, le signataire ou le chef de mission du dossier
- Déclencheur : `honoraires_a_facturer_20_etats_dans_l_ordre` : refuse « Émise » sans la facture ou le reçu d'acompte émis qui la reprend dans la même transaction, « Close » hors de l'émission de la dernière facture après la fin du lien, et des minutes qui ne sont pas la somme des temps de la période à l'émission, que la même transaction y rattache
- Déclencheur : `honoraires_a_facturer_20_dossier_lie` : au lien terminé, refuse toute nouvelle ligne, et, une fois la dernière facture émise, tout changement ; d'ici là, une ligne se précise, se met de côté, se remet à facturer, s'émet sur cette facture ou passe « Close » à son émission
