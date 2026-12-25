# suivis_pieces_cabinet

- Niveau : Lien et établissement
- Partie : cabinet/ventes-et-achats
- Reprend : nouvelle
- Rôle : l'état d'une pièce d'un établissement pour le comptable de la société, « À traiter », « Question » ou « Traitée », une ligne par pièce quel que soit le comptable ; une pièce sans ligne est « À traiter ».
- Règles : cabinet-hors-des-etablissements.md:19,20,23,29-32,35, isolation-et-lectures.md:44-47, isolation-cabinets.md:34,71, tables-de-la-base.md:48-55, tables-de-la-base-suite.md:27, vitesse-et-tables-de-totaux.md:38,51, equipe-du-cabinet.md:36-40, demandes-repetees.md:24
- Droits : ajouter, modifier (statut, retour, traitee_le, traitee_par_nom, lien_id, cabinet_id, traitee_par_id, traitee_par_cabinet_id)
- Formulaire : statut
- Conservation : dix ans, sans purge ; la fin d'un lien n'efface rien, le comptable suivant la reprend telle qu'elle est
- Auteurs : traitee_par facultatif

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| facture_id | → factures | oui | — | facture ; un ticket n'a pas d'état à lui, la clôture de sa journée le porte |
| avoir_id | → avoirs | oui | — | avoir d'un client |
| paiement_id | → paiements | oui | — | encaissement, paiement d'un rachat ou règlement d'un déposant |
| cloture_caisse_id | → clotures_caisse | oui | — | clôture de caisse, avec les ventes au comptoir de sa journée |
| facture_achat_id | → factures_achat | oui | — | facture d'achat, rachat à un particulier et facture du dépôt-vente compris |
| avoir_fournisseur_id | → avoirs_fournisseur | oui | — | avoir d'un fournisseur |
| jour_piece | jour | non | — | jour de la pièce, au calendrier de l'établissement |
| statut | liste(a_traiter, question, traitee) | non | a_traiter | état ; « Question » dure jusqu'à « Traitée », même après la réponse |
| retour | liste(mois_deja_traite, fichier_ajoute, correction, remise) | oui | — | pourquoi la pièce est « À traiter » : née dans un mois déjà traité, fichier ajouté, mention de correction sur un rachat, ou remise à la main |
| traitee_le | instant | oui | — | instant du marquage « Traitée » |
| traitee_par_nom | texte(1,500) | oui | — | nom de qui l'a marquée, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société » |

- Unique : `suivis_pieces_cabinet_une_par_piece` : (etablissement_id, facture_id, avoir_id, paiement_id, cloture_caisse_id, facture_achat_id, avoir_fournisseur_id) nuls égaux
- Contrôle : `suivis_pieces_cabinet_une_seule_piece` : `num_nonnulls(facture_id, avoir_id, paiement_id, cloture_caisse_id, facture_achat_id, avoir_fournisseur_id) = 1`
- Contrôle : `suivis_pieces_cabinet_traitee_signee` : `num_nonnulls(traitee_le, traitee_par_nom) = CASE WHEN statut = 'traitee' THEN 2 ELSE 0 END AND num_nonnulls(traitee_par_id, traitee_par_cabinet_id) = CASE WHEN statut = 'traitee' THEN 1 ELSE 0 END` — une pièce traitée a son auteur
- Contrôle : `suivis_pieces_cabinet_retour_a_traiter` : `retour IS NULL OR statut = 'a_traiter'`
- Index : (etablissement_id, jour_piece, statut, id) — nombre des pièces « Question » et « Traitée » d'un mois, et « Suivi des pièces »
- Index : (etablissement_id, retour, jour_piece) où `retour IN ('mois_deja_traite', 'correction')` — « À faire » : pièces nouvelles d'un mois déjà traité, corrections sur un rachat
- Figé : toujours : facture_id, avoir_id, paiement_id, cloture_caisse_id, facture_achat_id, avoir_fournisseur_id, jour_piece
- Déclencheur : `suivis_pieces_cabinet_20_comptable_et_case` : refuse un geste hors du lien actif ou de la déclaration en cours, relu sous verrou, sur un établissement ou sous une case qu'il n'ouvre pas, ou d'un compte qui n'est ni l'expert-comptable déclaré, ni collaborateur comptable, chef de mission ou signataire du dossier, l'assistant pouvant seulement faire naître le suivi d'une pièce et le passer à « Question » ; PILIQI seul écrit un retour né d'un geste de la société, dans sa transaction
- Déclencheur : `suivis_pieces_cabinet_20_piece_suivie` : refuse un ticket, un document en brouillon et un autre jour que celui de la pièce
- Déclencheur : `suivis_pieces_cabinet_20_questions_closes` : au marquage « Traitée », clôt les questions ouvertes de la pièce, et refuse « Question » sans question ouverte ou répondue
