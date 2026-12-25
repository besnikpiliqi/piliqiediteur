# regimes_tva_societe

- Niveau : Société
- Partie : societe/parametres-fiscaux
- Reprend : nouvelle
- Rôle : les réglages fiscaux datés de la société, une ligne par réglage et par date d'effet ; une saisie fausse s'annule par une ligne d'annulation.
- Règles : tables-de-la-base.md:34, societe-et-etablissements.md:56, societe-et-etablissements.md:59, societe-et-etablissements.md:61, societe-et-etablissements.md:69, societe-et-etablissements.md:72, societe-et-etablissements.md:73, societe-et-etablissements.md:75, societe-et-etablissements.md:76, societe-et-etablissements.md:82, societe-et-etablissements.md:88, societe-et-etablissements.md:90, societe-et-etablissements.md:93, tva-exigible-et-regimes.md:60, tva-exigible-et-regimes.md:69, tva-exigible-et-regimes.md:70, tva-exigible-et-regimes.md:71, tva-exigible-et-regimes.md:73, tva-exigible-et-regimes.md:75, tva-exigible-et-regimes.md:90, tva-sur-la-marge.md:42, prix-et-tva.md:133, regime-micro-et-reel.md:25, territoires-et-ventes-hors-de-france.md:30,71, facture-electronique.md:17
- Droits : ajout seul
- Formulaire : reglage, objet, valeur, date_effet, raison, motif_annulation, piece_nom
- Conservation : dix ans, sans effacement avant celui de la société
- Lecture : comptable

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| reglage | liste(regime_tva, rythme_ca3, option_debits, motif_exoneration, franchise_certifiee, franchise_depassee, profession_franchise, assujetti_unique, imposition_benefices, taille_entreprise, emission_anticipee, exigibilite_tgca, rythme_tgca, marge_globalisee, seuil_distance_depasse, territoire_siege) | non | — | réglage que la ligne pose |
| objet | texte(1,60) | oui | — | clé du motif d'exonération déclaré ou retiré ; vide pour tout autre réglage |
| valeur | texte(1,60) | oui | — | valeur du réglage à partir de sa date ; vide pour une annulation |
| date_effet | jour | non | — | premier jour civil où la valeur s'applique, à minuit local de chaque établissement |
| raison | liste(premier_choix, choix, option, plafond_depasse, administration, repertoire, office) | oui | — | origine de la valeur ; repertoire et office sont écrits par PILIQI ; vide pour une annulation |
| saisi_par_id | → users | oui | — | propriétaire ou administrateur autorisé ; vide pour une ligne écrite par PILIQI |
| saisi_par_nom | texte(1,255) | oui | — | son nom à cet instant |
| annule_id | → regimes_tva_societe | oui | — | ligne que celle-ci annule |
| motif_annulation | texte(1,500) | oui | — | raison de l'annulation |
| piece_nom | texte(1,255) | oui | — | nom de la pièce jointe (demande au service des impôts, ou sa réponse) |
| piece_type | liste(pdf, jpeg, png) | oui | — | type lu dans son contenu |
| piece_taille | entier(1,10485760) | oui | — | taille en octets |
| piece_empreinte | texte(64,64) | oui | — | empreinte SHA-256 |
| piece_chemin | texte(1,255) | oui | — | clé tirée au hasard dans l'espace de la société |
| piece_analysee_le | instant | oui | — | contrôle antivirus qui n'a rien trouvé, avant l'enregistrement |

- Unique : `regimes_tva_societe_une_annulation` : (societe_id, annule_id) où `annule_id IS NOT NULL`
- Clé : (societe_id, annule_id, reglage, date_effet) → regimes_tva_societe (societe_id, id, reglage, date_effet)
- Contrôle : `regimes_tva_societe_valeur_du_reglage` : `CASE WHEN annule_id IS NOT NULL THEN valeur IS NULL WHEN valeur IS NULL THEN false WHEN reglage = 'regime_tva' THEN valeur IN ('reel_normal', 'franchise_en_base', 'simplifie_agricole', 'remboursement_forfaitaire_agricole', 'activite_exoneree', 'simplifie_jusqu_a_la_cloture') WHEN reglage IN ('rythme_ca3', 'rythme_tgca') THEN valeur IN ('mensuel', 'trimestriel') WHEN reglage IN ('option_debits', 'motif_exoneration', 'assujetti_unique', 'marge_globalisee') THEN valeur IN ('oui', 'non') WHEN reglage IN ('franchise_certifiee', 'emission_anticipee', 'seuil_distance_depasse') THEN valeur = 'oui' WHEN reglage = 'franchise_depassee' THEN valeur IN ('annee_en_cours', 'annee_precedente') WHEN reglage = 'profession_franchise' THEN valeur IN ('aucune', 'avocat', 'auteur', 'artiste_interprete') WHEN reglage = 'imposition_benefices' THEN valeur IN ('micro_bic', 'micro_bnc', 'reel_simplifie_bic', 'reel_normal_bic', 'declaration_controlee_bnc') WHEN reglage = 'taille_entreprise' THEN valeur IN ('grande_ou_eti', 'pme_ou_micro') WHEN reglage = 'exigibilite_tgca' THEN valeur IN ('encaissements', 'debits') WHEN reglage = 'territoire_siege' THEN valeur IN ('metropole', 'corse', 'guadeloupe', 'martinique', 'reunion', 'guyane', 'mayotte', 'saint_martin', 'saint_barthelemy', 'saint_pierre_et_miquelon') ELSE false END` — chaque réglage a sa liste de valeurs
- Contrôle : `regimes_tva_societe_objet_d_un_motif` : `(reglage = 'motif_exoneration' AND annule_id IS NULL) = (objet IS NOT NULL)` — seul un motif d'exonération a un objet
- Contrôle : `regimes_tva_societe_annulation_entiere` : `(annule_id IS NULL) = (motif_annulation IS NULL) AND (annule_id IS NULL) = (raison IS NOT NULL) AND (annule_id IS NULL OR saisi_par_id IS NOT NULL)` — une annulation a son motif et son auteur
- Contrôle : `regimes_tva_societe_auteur` : `(saisi_par_id IS NULL) = (saisi_par_nom IS NULL) AND (saisi_par_id IS NULL) = (raison IS NOT NULL AND raison IN ('repertoire', 'office'))` — toute autre ligne a son auteur
- Contrôle : `regimes_tva_societe_lignes_de_piliqi` : `(reglage = 'territoire_siege') = (raison IS NOT NULL AND raison = 'repertoire') AND (valeur IS NULL OR valeur <> 'simplifie_jusqu_a_la_cloture' OR (raison = 'office' AND date_effet = DATE '2027-01-01'))` — le territoire du siège vient du répertoire Sirene, et le régime simplifié finissant de PILIQI
- Contrôle : `regimes_tva_societe_premier_du_mois` : `valeur IS NULL OR raison IN ('administration', 'premier_choix') OR reglage NOT IN ('option_debits', 'marge_globalisee', 'exigibilite_tgca', 'rythme_tgca') OR EXTRACT(day FROM date_effet) = 1` — ces réglages prennent effet un premier du mois
- Contrôle : `regimes_tva_societe_entree_assujetti_unique` : `valeur IS NULL OR reglage <> 'assujetti_unique' OR valeur = 'non' OR raison = 'administration' OR EXTRACT(doy FROM date_effet) = 1` — l'entrée dans un assujetti unique est au 1er janvier, sauf date de l'administration
- Contrôle : `regimes_tva_societe_piece_entiere` : `num_nonnulls(piece_nom, piece_type, piece_taille, piece_empreinte, piece_chemin, piece_analysee_le) IN (0, 6)` — une pièce est entière ou absente
- Contrôle : `regimes_tva_societe_piece_empreinte_lisible` : `piece_empreinte IS NULL OR piece_empreinte ~ '^[0-9a-f]{64}$'` — empreinte en hexadécimal
- Index : (societe_id, reglage, date_effet DESC, id DESC) — valeur en vigueur à une date, et « Historique des réglages fiscaux » filtré par réglage
- Index : (societe_id, date_effet DESC, id DESC) — « Historique des réglages fiscaux », tous les réglages
- Déclencheur : `regimes_tva_societe_20_une_valeur_par_date` : verrouille la ligne de la société, puis refuse une seconde ligne non annulée du même réglage et du même objet à la même date
- Déclencheur : `regimes_tva_societe_20_annulation_permise` : refuse d'annuler une annulation, une ligne écrite par PILIQI, et une ligne passée qu'un document émis ou une période déclarée a déjà lue
- Déclencheur : `regimes_tva_societe_20_date_permise` : refuse un choix dont la date d'effet n'est pas après la dernière émission d'un document d'un établissement concerné, hors un fait légal daté en arrière (fin de la franchise, option d'une société en franchise pour payer la TVA, date de l'administration, entrée dans un assujetti unique, seuil des ventes à distance dépassé), et refuse toute ligne dans une période dont la CA3 est déposée ou notée ; le territoire du siège prend toujours la date que donne le répertoire
- Déclencheur : `regimes_tva_societe_20_reglages_coherents` : refuse le rythme hors du réel normal, l'option pour les débits hors du réel normal et du simplifié agricole, l'activité exonérée sans motif déclaré, et le régime d'imposition des bénéfices hors d'une entreprise individuelle
