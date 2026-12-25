# ecritures

- Niveau : Société
- Partie : societe/ecritures
- Reprend : nouvelle
- Rôle : une écriture de la société, au brouillard ou validée, avec son journal, sa pièce et ses auteurs ; ses lignes sont dans `lignes_ecriture`.
- Règles : comptabilite.md:12-22,25-39,40-64,71-76, regime-micro-et-reel.md:26,28,35, comptabilite-cloture-banque-et-tresorerie.md:24-37, production-comptable-du-cabinet.md:15-26, methodes-du-cabinet.md:16-34, missions-du-cabinet.md:22,42, guichet-unique-oss.md:82, echanges-cabinet-client.md:28, emails-audit-fichiers.md:101, place-des-documents.md:14, demandes-repetees.md:20, vitesse-et-tables-de-totaux.md:71,73, isolation-espace-de-la-societe.md:54, conservation-et-effacements.md:18, tables-de-la-base-suite.md:27
- Droits : ajouter, modifier (exercice_id, journal_id, statut, numero, date_ecriture, piece_ref, piece_date, libelle, total_debit, total_credit, nombre_lignes, regle_le, mode_reglement, piece_etablissement_id, facture_id, avoir_id, paiement_id, allocation_id, facture_achat_id, avoir_fournisseur_id, fiche_stock_id, cloture_caisse_id, comptage_caisse_id, bordereau_detaxe_id, charge_id, regularisation_id, declaration_id, remboursement_credit_tva_id, operation_bancaire_id, piece_interne_id, piece_deposee_id, transmission_id, decision_associes_id, piece_paie_id, fichier_nom, fichier_type, fichier_taille, fichier_empreinte, fichier_chemin, fichier_analyse_le, modele_uuid, modifiee_le, modifiee_par_nom, validee_le, valide_par_id, valide_lien_id, valide_cabinet_id, valide_par_cabinet_id, valide_par_nom), supprimer
- Formulaire : journal_id, date_ecriture, piece_ref, piece_date, libelle, regle_le, mode_reglement, fichier_nom
- Conservation : dix ans depuis la clôture de l'exercice, sans effacement, son fichier joint compris
- Lecture : comptable
- Auteurs : saisie_par facultatif

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| exercice_id | → exercices | non | — | exercice de sa date, année au régime micro comprise |
| journal_id | → journaux | non | — | journal |
| origine | liste(generee, saisie) | non | — | générée, validée dès sa naissance, ou saisie, au brouillard d'abord ; la liquidation d'une CA3 à compléter est saisie |
| sorte | liste(document, acompte_impute, affectation, mise_en_attente, operation, inventaire, ouverture, a_nouveaux, extourne) | non | — | document : l'écriture que donne sa pièce ; affectation et mise en attente : d'une opération bancaire ; opération : opérations diverses ; ouverture : bilan d'ouverture |
| statut | liste(brouillard, validee) | non | brouillard | un brouillard n'entre ni dans un état ni dans le FEC |
| numero | entier(1,999999999) | oui | — | `EcritureNum` : rang dans son journal et son exercice, sans trou, donné à la validation |
| numero_brouillard | texte(12,14) | oui | — | « BRO-2027-011 » : année de la saisie, puis rang, un trou y étant permis ; vide pour une écriture générée |
| date_ecriture | jour | non | — | `EcritureDate`, au calendrier de l'établissement du journal, du siège pour un journal de la société ; premier jour du premier mois ouvert quand le mois de l'opération est figé |
| piece_ref | texte(1,100) | oui | — | `PieceRef` : numéro de la pièce, « Bilan d'ouverture » ou « À-nouveaux » ; vide : « Pièce à indiquer » |
| piece_date | jour | oui | — | `PieceDate` : date de la pièce, ou de survenance de l'opération |
| libelle | texte(1,255) | non | — | `EcritureLib`, avec « Opération du JJ/MM/AAAA » quand son mois est figé |
| total_debit | centimes(0,99999999999999) | non | 0 | somme des débits de ses lignes |
| total_credit | centimes(0,99999999999999) | non | 0 | somme des crédits de ses lignes |
| nombre_lignes | entier(0,99999) | non | 0 | nombre de ses lignes |
| regle_le | jour | oui | — | date du règlement, pour le FEC d'une comptabilité de trésorerie |
| mode_reglement | liste(virement, cheque, especes, carte_bancaire, prelevement, titres_restaurant, cheques_vacances, paiement_en_ligne, autre) | oui | — | mode du règlement, pour le même FEC |
| piece_etablissement_id | → etablissements | oui | — | établissement de la pièce, quand elle est celle d'un établissement |
| facture_id | → factures | oui | — | pièce : facture ; sa sorte « acompte_impute » impute l'acompte |
| avoir_id | → avoirs | oui | — | pièce : avoir |
| paiement_id | → paiements | oui | — | pièce : paiement, contre-passation, remboursement noté, dépôt de garantie, paiement d'un rachat, règlement d'un déposant ou reprise |
| allocation_id | → paiement_allocations | oui | — | pièce : crédit d'avoir utilisé, ou son annulation |
| facture_achat_id | → factures_achat | oui | — | pièce : facture d'achat |
| avoir_fournisseur_id | → avoirs_fournisseur | oui | — | pièce : avoir fournisseur |
| fiche_stock_id | → fiches_stock | oui | — | pièce : fiche de stock qui a une TVA à reverser |
| cloture_caisse_id | → clotures_caisse | oui | — | pièce : ticket Z de la clôture du jour |
| comptage_caisse_id | → clotures_caisse_personnelles | oui | — | pièce : caisse dont le comptage a un écart |
| bordereau_detaxe_id | → bordereaux_detaxe | oui | — | pièce : bordereau de détaxe visé |
| charge_id | → charges | oui | — | pièce : charge, note de frais ou indemnités kilométriques |
| regularisation_id | → tva_collectee_des_cadeaux | oui | — | pièce : TVA d'un cadeau, ou régularisation du prorata |
| declaration_id | → declarations_fiscales | oui | — | pièce : déclaration de TVA ou du guichet unique |
| remboursement_credit_tva_id | → remboursements_credit_tva | oui | — | pièce : décision sur un remboursement du crédit de TVA |
| operation_bancaire_id | → operations_bancaires | oui | — | pièce : opération bancaire |
| piece_interne_id | → pieces_internes | oui | — | pièce : pièce interne |
| piece_deposee_id | → pieces_deposees | oui | — | pièce : justificatif déposé |
| transmission_id | → transmissions_pdp | oui | — | pièce : facture électronique reçue |
| decision_associes_id | → decisions_associes | oui | — | pièce : décision des associés |
| piece_paie_id | → pieces_paie | oui | — | pièce : pièce de paie |
| fichier_nom | texte(1,255) | oui | — | pièce : fichier joint à l'écriture, nom nettoyé |
| fichier_type | liste(pdf, jpeg, png) | oui | — | type lu dans son contenu |
| fichier_taille | entier(1,10485760) | oui | — | taille en octets ; elle ne compte pas dans la place des documents |
| fichier_empreinte | texte(64,64) | oui | — | empreinte SHA-256 |
| fichier_chemin | texte(1,255) | oui | — | fichier gardé dans le stockage objet, clé tirée au hasard dans l'espace de la société |
| fichier_analyse_le | instant | oui | — | contrôle antivirus qui n'a rien trouvé, avant l'enregistrement |
| piece_sorte | calculé texte : `CASE WHEN facture_id IS NOT NULL THEN 'facture' WHEN avoir_id IS NOT NULL THEN 'avoir' WHEN paiement_id IS NOT NULL THEN 'paiement' WHEN allocation_id IS NOT NULL THEN 'allocation' WHEN facture_achat_id IS NOT NULL THEN 'facture_achat' WHEN avoir_fournisseur_id IS NOT NULL THEN 'avoir_fournisseur' WHEN fiche_stock_id IS NOT NULL THEN 'fiche_stock' WHEN cloture_caisse_id IS NOT NULL THEN 'cloture_caisse' WHEN comptage_caisse_id IS NOT NULL THEN 'comptage_caisse' WHEN bordereau_detaxe_id IS NOT NULL THEN 'bordereau_detaxe' WHEN charge_id IS NOT NULL THEN 'charge' WHEN regularisation_id IS NOT NULL THEN 'regularisation' WHEN declaration_id IS NOT NULL THEN 'declaration' WHEN remboursement_credit_tva_id IS NOT NULL THEN 'remboursement_credit_tva' WHEN operation_bancaire_id IS NOT NULL THEN 'operation_bancaire' WHEN piece_interne_id IS NOT NULL THEN 'piece_interne' WHEN piece_deposee_id IS NOT NULL THEN 'piece_deposee' WHEN transmission_id IS NOT NULL THEN 'transmission' WHEN decision_associes_id IS NOT NULL THEN 'decision_associes' WHEN piece_paie_id IS NOT NULL THEN 'piece_paie' WHEN fichier_chemin IS NOT NULL THEN 'fichier' END` | oui | — | sorte de la pièce ; vide sans pièce |
| piece_cible | calculé grand : `coalesce(facture_id, avoir_id, paiement_id, allocation_id, facture_achat_id, avoir_fournisseur_id, fiche_stock_id, cloture_caisse_id, comptage_caisse_id, bordereau_detaxe_id, charge_id, regularisation_id, declaration_id, remboursement_credit_tva_id, operation_bancaire_id, piece_interne_id, piece_deposee_id, transmission_id, decision_associes_id, piece_paie_id)` | oui | — | ligne visée par la pièce |
| modele_uuid | uuid | oui | — | version du modèle d'écriture ou de la règle d'affectation suivie |
| extourne_de_id | → ecritures | oui | — | écriture que celle-ci extourne ou contre-passe |
| saisie_par_nom | texte(1,500) | non | — | nom de qui la saisit ou fait le geste qui la génère, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société » ; « PILIQI » pour une tâche ou une notification |
| modifiee_le | instant | oui | — | dernière modification du brouillard |
| modifiee_par_nom | texte(1,500) | oui | — | « Modifié par » : nom de qui l'a faite, écrit de même |
| validee_le | instant | oui | — | `ValidDate` : validation, ou enregistrement d'une écriture générée ; heure lue une fois le verrou du journal pris |
| valide_par_id | → users | oui | — | propriétaire ou expert-comptable déclaré qui valide une écriture saisie |
| valide_lien_id | → liens_cabinet | oui | — | lien ou déclaration du comptable qui la valide ; vide pour le propriétaire |
| valide_cabinet_id | grand | oui | — | cabinet de ce lien |
| valide_par_cabinet_id | grand | oui | — | compte du cabinet qui la valide |
| valide_par_nom | texte(1,500) | oui | — | nom de qui la valide, écrit de même |

- Unique : (societe_id, exercice_id, journal_id, numero)
- Unique : (societe_id, numero_brouillard)
- Unique : `ecritures_une_par_piece_et_sorte` : (societe_id, piece_sorte, piece_cible, sorte) où `sorte IN ('document', 'acompte_impute')`
- Unique : `ecritures_une_ouverture` : (societe_id, exercice_id) où `sorte IN ('ouverture', 'a_nouveaux')`
- Unique : (societe_id, extourne_de_id)
- Clé : (piece_etablissement_id, facture_id) → factures (etablissement_id, id)
- Clé : (piece_etablissement_id, avoir_id) → avoirs (etablissement_id, id)
- Clé : (piece_etablissement_id, paiement_id) → paiements (etablissement_id, id)
- Clé : (piece_etablissement_id, allocation_id) → paiement_allocations (etablissement_id, id)
- Clé : (piece_etablissement_id, facture_achat_id) → factures_achat (etablissement_id, id)
- Clé : (piece_etablissement_id, avoir_fournisseur_id) → avoirs_fournisseur (etablissement_id, id)
- Clé : (piece_etablissement_id, fiche_stock_id) → fiches_stock (etablissement_id, id)
- Clé : (piece_etablissement_id, cloture_caisse_id) → clotures_caisse (etablissement_id, id)
- Clé : (piece_etablissement_id, comptage_caisse_id) → clotures_caisse_personnelles (etablissement_id, id)
- Clé : (piece_etablissement_id, bordereau_detaxe_id) → bordereaux_detaxe (etablissement_id, id)
- Clé : (societe_id, valide_lien_id) → liens_cabinet (societe_id, id)
- Clé : (societe_id, valide_lien_id, valide_cabinet_id) → liens_cabinet (societe_id, id, cabinet_id)
- Clé : (valide_cabinet_id, valide_par_cabinet_id) → users (societe_id, id)
- Contrôle : `ecritures_une_piece_au_plus` : `num_nonnulls(facture_id, avoir_id, paiement_id, allocation_id, facture_achat_id, avoir_fournisseur_id, fiche_stock_id, cloture_caisse_id, comptage_caisse_id, bordereau_detaxe_id, charge_id, regularisation_id, declaration_id, remboursement_credit_tva_id, operation_bancaire_id, piece_interne_id, piece_deposee_id, transmission_id, decision_associes_id, piece_paie_id, fichier_chemin) <= 1`
- Contrôle : `ecritures_piece_d_un_etablissement` : `(piece_etablissement_id IS NOT NULL) = (num_nonnulls(facture_id, avoir_id, paiement_id, allocation_id, facture_achat_id, avoir_fournisseur_id, fiche_stock_id, cloture_caisse_id, comptage_caisse_id, bordereau_detaxe_id) = 1)`
- Contrôle : `ecritures_piece_de_sa_sorte` : `CASE sorte WHEN 'document' THEN piece_cible IS NOT NULL WHEN 'acompte_impute' THEN facture_id IS NOT NULL WHEN 'affectation' THEN operation_bancaire_id IS NOT NULL WHEN 'mise_en_attente' THEN operation_bancaire_id IS NOT NULL WHEN 'ouverture' THEN piece_sorte IS NULL WHEN 'a_nouveaux' THEN piece_sorte IS NULL ELSE true END`
- Contrôle : `ecritures_validee_entiere` : `CASE statut WHEN 'validee' THEN num_nonnulls(numero, validee_le, piece_ref, piece_date) = 4 AND (piece_sorte IS NOT NULL OR sorte IN ('ouverture', 'a_nouveaux', 'extourne')) AND nombre_lignes >= 2 AND total_debit > 0 AND total_debit = total_credit ELSE num_nonnulls(numero, validee_le) = 0 END` — une écriture validée a son numéro, sa date, sa pièce, deux lignes au moins, et s'équilibre
- Contrôle : `ecritures_generee_validee` : `(origine = 'saisie' OR statut = 'validee') AND (origine = 'saisie') = (numero_brouillard IS NOT NULL)`
- Contrôle : `ecritures_saisie_par_quelqu_un` : `origine = 'generee' OR sorte = 'document' OR num_nonnulls(saisie_par_id, saisie_par_cabinet_id) = 1` — le brouillard d'une liquidation à compléter peut naître d'une tâche
- Contrôle : `ecritures_validateur` : `num_nonnulls(valide_par_id, valide_par_cabinet_id) = CASE WHEN origine = 'saisie' AND statut = 'validee' THEN 1 ELSE 0 END AND (valide_par_nom IS NOT NULL) = (origine = 'saisie' AND statut = 'validee')`
- Contrôle : `ecritures_valide_cabinet_exige` : `(valide_par_cabinet_id IS NULL) = (valide_cabinet_id IS NULL) AND (valide_cabinet_id IS NULL OR valide_lien_id IS NOT NULL) AND (valide_par_nom IS NOT NULL OR valide_lien_id IS NULL)`
- Contrôle : `ecritures_modifiee_nommee` : `(modifiee_le IS NULL) = (modifiee_par_nom IS NULL) AND (modifiee_le IS NULL OR origine = 'saisie')`
- Contrôle : `ecritures_reglement_entier` : `num_nonnulls(regle_le, mode_reglement) IN (0, 2)`
- Contrôle : `ecritures_extourne_liee` : `(sorte <> 'extourne' OR extourne_de_id IS NOT NULL) AND (extourne_de_id IS NULL OR extourne_de_id <> id)`
- Contrôle : `ecritures_fichier_entier` : `num_nonnulls(fichier_nom, fichier_type, fichier_taille, fichier_empreinte, fichier_chemin, fichier_analyse_le) IN (0, 6)`
- Contrôle : `ecritures_fichier_empreinte_lisible` : `fichier_empreinte IS NULL OR fichier_empreinte ~ '^[0-9a-f]{64}$'`
- Contrôle : `ecritures_brouillard_lisible` : `numero_brouillard IS NULL OR numero_brouillard ~ '^BRO-[0-9]{4}-[0-9]{3,5}$'`
- Index : (societe_id, journal_id, date_ecriture DESC, id DESC) — page « Écritures », un journal et un mois, par pages de 40 ; livre-journal édité
- Index : (societe_id, date_ecriture, id) où `statut = 'brouillard'` — brouillards à valider, « À faire » et mois à figer
- Index : (societe_id, exercice_id, validee_le, journal_id, numero) où `statut = 'validee'` — FEC dans l'ordre de validation, dernières écritures de la page « Comptabilité », contrôle de chaque nuit
- Figé : toujours : origine, numero_brouillard, extourne_de_id, sorte, saisie_par_id, saisie_par_cabinet_id, saisie_par_nom, lien_id, cabinet_id
- Figé : quand `statut = 'validee'` : toute la ligne — une écriture validée se corrige par une extourne liée
- Déclencheur : `ecritures_20_exercice_ouvert` : sous le verrou partagé de l'exercice, refuse une écriture dont la date sort de son exercice, d'un exercice clos, d'un exercice sans objet hors une écriture générée, d'un mois figé hors l'inventaire, le bilan d'ouverture et les à-nouveaux, ou, pour une écriture saisie, d'un mois verrouillé
- Déclencheur : `ecritures_20_numero_suivant` : sous le verrou du journal, pris après celui de l'exercice, refuse un numéro qui ne suit pas le dernier de ce journal et de cet exercice, et une validation datée avant la sienne
- Déclencheur : `ecritures_20_validation_permise` : refuse la validation d'une écriture saisie avant celle du bilan d'ouverture attendu, dans un exercice « Tenue hors de PILIQI », ou par un compte qui ne tient pas la comptabilité ou n'y valide pas
- Déclencheur : `ecritures_20_brouillard_d_un_autre` : refuse à un assistant de modifier ou de supprimer le brouillard d'un autre
- Déclencheur : `ecritures_20_journal_de_sa_piece` : refuse une écriture générée au journal d'un autre établissement que celui de sa pièce, et une écriture d'inventaire hors du journal « IN » ou d'un autre jour que le dernier de l'exercice
- Déclencheur : `ecritures_20_extourne_permise` : refuse d'extourner un brouillard
- Déclencheur : `ecritures_90_equilibre` : à la fin de la transaction, refuse une écriture dont les totaux et le nombre de lignes ne sont pas ceux de ses lignes, une écriture validée dont une ligne n'a pas sa date, et un brouillard dont une ligne l'a
- Déclencheur : `ecritures_90_extourne_conforme` : à la fin de la transaction, refuse une extourne dont les lignes ne sont pas l'inverse de celles de l'écriture qu'elle vise
- Déclencheur : `ecritures_90_operation_tenue` : à la fin de la transaction, refuse une affectation en vigueur que son opération bancaire ne désigne pas, et deux mises en attente en vigueur de la même opération
- Déclencheur : `ecritures_90_depot_utilise` : à la fin de la transaction, refuse pour pièce un justificatif retiré ou qui n'est pas marqué utilisé
