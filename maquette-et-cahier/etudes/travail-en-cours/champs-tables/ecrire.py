import sys,os
T='/tmp/claude-0/s/776445562285/scratchpad/plan-parties/tables/'
ops={}
def r(t,a,b): ops.setdefault(t,[]).append((a,b))
def apres(t,ligne_debut,nouvelles):
    """insère après la seule ligne qui commence par ligne_debut"""
    ops.setdefault(t,[]).append((('L',ligne_debut),nouvelles))
def droits(t,apres_col,cols): ops.setdefault(t,[]).append((('D',apres_col),cols))
def form(t,apres_col,cols): ops.setdefault(t,[]).append((('F',apres_col),cols))
def fige(t,cond,apres_col,cols): ops.setdefault(t,[]).append((('G',cond,apres_col),cols))

# 19 sejours
t='sejours'
r(t,"de son arrivée au document qui le facture, sans valeur fiscale tant qu'il est en cours.","de son arrivée au document qui le facture, sans valeur fiscale tant qu'il est en cours ; celui d'une facture faite sans séjour ouvert naît et change avec son brouillon, et se ferme à l'émission.")
r(t,"- Droits : ajouter, modifier (hebergement_id, client_id, chambre, arrivee_le, depart_prevu_le, personnes, plateforme,","- Droits : ajouter, modifier (hebergement_id, client_id, chambre, arrivee_le, depart_prevu_le, personnes, mineurs, saisonniers, hebergement_urgence, loyer_sous_seuil, domicilies, plateforme,")
r(t,"numero_declaration, depart_sans_paiement_le)","numero_declaration, depart_sans_paiement_le), supprimer")
r(t,"- Formulaire : hebergement_id, client_id, chambre, arrivee_le, depart_prevu_le, personnes, plateforme, exoneration","- Formulaire : hebergement_id, client_id, chambre, arrivee_le, depart_prevu_le, personnes, mineurs, saisonniers, hebergement_urgence, loyer_sous_seuil, domicilies, plateforme, exoneration, numero_declaration")
r(t,"- Conservation : dix ans, sans effacement","- Conservation : dix ans, sans effacement ; celui d'une facture au brouillon se supprime avec elle")
r(t,"| personnes | petit(1,9999) | non | — | personnes annoncées à l'arrivée ; chaque ligne de nuitées porte les siennes |","""| personnes | petit(1,9999) | non | — | personnes annoncées à l'arrivée ou à la facturation ; chaque ligne de nuitées porte les siennes |
| mineurs | petit(0,9999) | non | 0 | dont mineurs, exonérés ; chaque ligne de nuitées porte les siens, comme les quatre nombres qui suivent |
| saisonniers | petit(0,9999) | non | 0 | dont saisonniers employés dans la commune, exonérés |
| hebergement_urgence | petit(0,9999) | non | 0 | dont personnes en hébergement d'urgence ou en relogement temporaire, exonérées |
| loyer_sous_seuil | petit(0,9999) | non | 0 | dont personnes au loyer sous le montant fixé par la commune, exonérées |
| domicilies | petit(0,9999) | non | 0 | dont personnes domiciliées dans la commune, non assujetties |""")
r(t,"écrit dans la transaction de chaque ligne |","écrit dans la transaction de chaque ligne ; 0 tant que sa facture est au brouillon |")
r(t,"| fermeture du séjour ; vide : il est en cours |","| fermeture du séjour ; vide : il est en cours, ou sa facture est au brouillon |")
r(t,"| ticket ou facture qui facture le séjour ; vide pour un séjour en cours, ou fermé sans aucune somme |","| ticket ou facture qui facture le séjour, ou facture au brouillon qui le porte ; vide pour un séjour en cours, ou fermé sans aucune somme |")
r(t,"| numéro de déclaration du meublé, figé à la facturation ; vide : le meublé n'en a pas, ce que l'état signale |","| numéro de déclaration du meublé, proposé depuis la fiche de l'hébergement et saisi sur la facture, figé à la facturation ; vide : le meublé n'en a pas, ce que l'état signale |")
r(t,"- Contrôle : `sejours_facture_ferme` : `facture_id IS NULL OR ferme_le IS NOT NULL`\n","- Contrôle : `sejours_exonerees_parmi_les_personnes` : `mineurs + saisonniers + hebergement_urgence + loyer_sous_seuil + domicilies <= personnes`\n")
r(t,"`num_nonnulls(facture_id, hebergement_libelle, hebergement_adresse) IN (0, 3) AND (numero_declaration IS NULL OR facture_id IS NOT NULL)`","`num_nonnulls(hebergement_libelle, hebergement_adresse) = CASE WHEN facture_id IS NOT NULL AND ferme_le IS NOT NULL THEN 2 ELSE 0 END AND (numero_declaration IS NULL OR facture_id IS NOT NULL)`")
r(t,"`depart_sans_paiement_le IS NULL OR facture_id IS NOT NULL`","`depart_sans_paiement_le IS NULL OR (facture_id IS NOT NULL AND ferme_le IS NOT NULL)`")
r(t,"- Index : (etablissement_id, arrivee_le DESC, id DESC) — liste des séjours, filtre « Tous »","- Index : (etablissement_id, arrivee_le DESC, id DESC) où `facture_id IS NULL OR ferme_le IS NOT NULL` — liste des séjours, filtre « Tous », sans celui d'une facture au brouillon")
r(t,"où `facture_id IS NOT NULL` — liste des séjours, filtre « Facturés »","où `facture_id IS NOT NULL AND ferme_le IS NOT NULL` — liste des séjours, filtre « Facturés »")
r(t,"où `ferme_le IS NULL` — filtres « En cours »","où `ferme_le IS NULL AND facture_id IS NULL` — filtres « En cours »")
r(t,"- Figé : quand `ferme_le IS NOT NULL` : hebergement_id, client_id, chambre, arrivee_le, depart_prevu_le, personnes, plateforme,","- Figé : quand `ferme_le IS NOT NULL` : hebergement_id, client_id, chambre, arrivee_le, depart_prevu_le, personnes, mineurs, saisonniers, hebergement_urgence, loyer_sous_seuil, domicilies, plateforme,")
apres(t,"- Figé : quand `depart_sans_paiement_le","""- Déclencheur : `sejours_20_facture_au_brouillon` : refuse de rattacher un séjour en cours à une facture au brouillon, de détacher le séjour d'une facture au brouillon ou de le passer à une autre, et de supprimer un séjour hors de celui d'une facture au brouillon
- Déclencheur : `sejours_90_ferme_a_l_emission` : différé à la fin de la transaction, refuse un séjour fermé dont la facture est au brouillon, et un séjour ouvert dont la facture est émise""")
r('lignes_sejour',"refuse une ligne d'un séjour fermé, et l'annulation d'une annulation","refuse une ligne d'un séjour fermé ou dont la facture est au brouillon, et l'annulation d'une annulation")
r('lignes_sejour',"- Rôle : ligne de la note d'un séjour : des nuitées, une consommation, ou l'annulation d'une ligne.","- Rôle : ligne de la note d'un séjour : des nuitées, une consommation, ou l'annulation d'une ligne ; celles du séjour d'une facture au brouillon s'écrivent à son émission.")
apres('factures',"- Déclencheur : `factures_20_provision_repartie`","- Déclencheur : `factures_90_sejour_ferme` : différé à la fin de la transaction, refuse une facture émise dont le séjour est encore ouvert")

# 1 echeances_foyer
t='echeances_foyer'
r(t,"modifier (texte, due_le, faite_le, faite_par_id, faite_par_nom)","modifier (texte, due_le, faite_le, motif_sans_objet, piece_id, faite_par_id, faite_par_nom)")
r(t,"- Formulaire : nature, texte, due_le","- Formulaire : nature, texte, due_le, motif_sans_objet, piece_id")
r(t,"| échéance marquée faite |","""| échéance notée faite ou sans objet |
| motif_sans_objet | texte(1,500) | oui | — | motif d'une échéance sans objet ; vide : l'échéance est faite, ou reste à faire |
| piece_id | → pieces_dossier | oui | — | pièce du même foyer qui prouve l'échéance faite |""")
r(t,"| qui l'a marquée |","| qui l'a notée |")
apres(t,"- Contrôle : `echeances_foyer_faite_signee`","""- Contrôle : `echeances_foyer_faite_ou_sans_objet` : `num_nonnulls(motif_sans_objet, piece_id) <= CASE WHEN faite_le IS NULL THEN 0 ELSE 1 END AND (motif_sans_objet IS NULL OR motif_sans_objet ~ '\\S')` — faite avec sa pièce, ou sans objet avec son motif, jamais les deux""")
r(t,"- Contrôle : `echeances_foyer_datee`","- Clé : (societe_id, foyer_id, piece_id) → pieces_dossier (societe_id, foyer_id, id)\n- Contrôle : `echeances_foyer_datee`")

# 2 devis
t='devis'
ops[t]=[(('ALL',' date_validite, date_prevue, delai_execution_jours,',3),' date_validite, date_prevue_debut, date_prevue, delai_execution_jours,')]
r(t,"| date_prevue | jour | oui | — | date prévue de la livraison ou de la prestation |","""| date_prevue_debut | jour | oui | — | premier jour d'une prestation de plusieurs jours |
| date_prevue | jour | oui | — | date prévue de la livraison ou de la prestation, ou dernier jour d'une prestation de plusieurs jours |""")
apres(t,"- Contrôle : `devis_dates_apres_l_emission`","- Contrôle : `devis_periode_prevue` : `date_prevue_debut IS NULL OR (date_prevue IS NOT NULL AND date_prevue_debut < date_prevue)` — une prestation de plusieurs jours a son premier et son dernier jour")

# 3 inventaires_ouverture
t='inventaires_ouverture'
r(t,"modifier (statut, numero, valeur_ht,","modifier (statut, numero, date_comptage, note, valeur_ht,")
r(t,"- Formulaire : aucune","- Formulaire : date_comptage, note")
r(t,"| valeur_ht | centimes","""| date_comptage | jour | non | — | date du comptage dans le calendrier de l'établissement, jamais à venir ; pour un brouillon importé, le jour de l'import, qui se corrige jusqu'à la validation |
| note | texte(1,1000) | oui | — | note libre sur le comptage |
| valeur_ht | centimes""")
apres(t,"- Déclencheur : `inventaires_ouverture_20_import_applique`","- Déclencheur : `inventaires_ouverture_20_date_du_comptage` : refuse une date de comptage à venir dans le calendrier de l'établissement")

# 4 pieces_rachat
t='pieces_rachat'
r(t,"- Formulaire : nature, objet_rachete_id, declaree_le","- Formulaire : nature, objet_rachete_id, declaree_le, declaration_lieu, declaration_service, declaration_recepisse_numero")
apres(t,"| declaree_le |","""| declaration_lieu | liste(commissariat, mairie) | oui | — | où un déménagement est déclaré |
| declaration_service | texte(1,150) | oui | — | nom du commissariat ou de la mairie |
| declaration_recepisse_numero | texte(1,60) | oui | — | numéro du récépissé de cette déclaration |""")
apres(t,"- Contrôle : `pieces_rachat_ligne_ou_livre`","- Contrôle : `pieces_rachat_declaration_entiere` : `num_nonnulls(declaration_lieu, declaration_service, declaration_recepisse_numero) = CASE WHEN nature = 'declaration_demenagement' THEN 3 ELSE 0 END` — une déclaration dit son lieu et son récépissé")

# 5 estimations_is
t='estimations_is'
r(t,"modifier (resultat, resultat_saisi, reintegrations,","modifier (resultat, resultat_saisi, resultat_mois_restants, amortissements, reintegrations,")
r(t,"etat, enregistree_le, etablie_par_nom, lien_id","message_client, etat, enregistree_le, etablie_par_nom, lien_id")
r(t,"- Formulaire : exercice_id, resultat, resultat_saisi, reintegrations,","- Formulaire : exercice_id, resultat, resultat_saisi, resultat_mois_restants, amortissements, reintegrations,")
r(t,"impot_precedent, acomptes_verses\n","impot_precedent, acomptes_verses, message_client\n")
r(t,"| résultat comptable, lu dans la comptabilité ou saisi |","| résultat comptable des mois tenus, lu dans la comptabilité, ou résultat saisi |")
apres(t,"| resultat_saisi |","""| resultat_mois_restants | centimes(-999999999999,999999999999) | oui | — | part estimée du résultat des mois pas encore tenus ; vide quand tout l'exercice est tenu |
| amortissements | centimes(0,999999999999) | non | 0 | amortissements de l'exercice pas encore comptés dans ce résultat, qui le baissent |""")
r(t,"| etat | liste(brouillon, enregistree)","| message_client | texte(1,4000) | oui | — | message du comptable à la société, lu avec l'estimation enregistrée ; jamais quand le propriétaire la prépare |\n| etat | liste(brouillon, enregistree)")
r(t,"le propriétaire de la société ; refuse l'enregistrement,","le propriétaire de la société ; refuse un message à la société sur l'estimation que prépare son propriétaire ; refuse l'enregistrement,")

# 6 relations_dossier
t='relations_dossier'
r(t,"modifier (lien_termine_le, issue, fin_le,","modifier (lien_termine_le, issue, motif_refus, fin_le,")
r(t,"- Formulaire : issue, fin_le","- Formulaire : issue, motif_refus, fin_le")
r(t,"| fin_le | jour |","| motif_refus | texte(1,1000) | oui | — | motif du refus de la mission, gardé au cabinet et jamais montré à la société |\n| fin_le | jour |")
apres(t,"- Contrôle : `relations_dossier_dates_de_l_issue`","- Contrôle : `relations_dossier_motif_d_un_refus` : `motif_refus IS NULL OR (issue IS NOT DISTINCT FROM 'refus' AND motif_refus ~ '\\S')` — un motif ne s'écrit que pour une mission refusée")
r(t,": issue, fin_le, choix_le, note_par_id, note_par_nom — une fin",": issue, motif_refus, fin_le, choix_le, note_par_id, note_par_nom — une fin")

# 7 demandes_documents
t='demandes_documents'
r(t,"motif_sans_document, motif_redemande, repondue_le, repondue_par_id, repondue_par_nom, fermee_le)","reponse, motif_sans_document, motif_redemande, repondue_le, repondue_par_id, repondue_par_nom, fermee_le)")
r(t,"echeance, motif_sans_document, motif_redemande\n","echeance, reponse, motif_sans_document, motif_redemande\n")
r(t,"« Reçue » quand un dépôt y répond ;","« Reçue » quand un texte ou un dépôt y répond ;")
r(t,"| motif_sans_document | texte(1,1000)","| reponse | texte(1,10000) | oui | — | texte de la dernière réponse de la société, datée par `repondue_le` ; vide quand elle répond par des fichiers seuls |\n| motif_sans_document | texte(1,1000)")
r(t,"`objet ~ '\\S' AND texte ~ '\\S'`","`objet ~ '\\S' AND texte ~ '\\S' AND (reponse IS NULL OR reponse ~ '\\S')`")
r(t,"IN (0, 3) AND (statut NOT IN ('recue', 'sans_document')","IN (0, 3) AND (reponse IS NULL OR repondue_le IS NOT NULL) AND (statut NOT IN ('recue', 'sans_document')")
r(t,": statut, relancee_le, motif_sans_document,",": statut, relancee_le, reponse, motif_sans_document,")
r(t,"refuse « Reçue » sans dépôt gardé qui y réponde,","refuse « Reçue » sans texte de réponse ni dépôt gardé qui y réponde,")

# 8 etablissements
t='etablissements'
ops[t]=[(('ALL',' textes_relance, retenue_taux_defaut',2),' textes_relance, texte_relance_cheque_rejete, texte_relance_entite_publique, retenue_taux_defaut')]
apres(t,"| textes_relance |","""| texte_relance_cheque_rejete | texte(1,1000) | oui | — | texte de la relance d'une facture dont le dernier événement est un chèque impayé, à la place de celui de son délai ; vide, celui que PILIQI propose |
| texte_relance_entite_publique | texte(1,1000) | oui | — | texte de la relance d'une entité publique ; vide, celui que PILIQI propose |""")

# 9 avoirs_fournisseur
t='avoirs_fournisseur'
r(t,"- Rôle : avoir d'un fournisseur sur une facture d'achat validée : il sort du stock ce qui est retourné et baisse la TVA déductible au mois de la note d'avoir.","- Rôle : avoir d'un fournisseur sur une facture d'achat validée : il sort du stock ce qui est retourné, ou rend un montant sans retour, et baisse la TVA déductible au mois de la note d'avoir.")
r(t,"modifier (statut, numero, date_retour,","modifier (statut, numero, sans_retour, date_retour,")
r(t,"- Formulaire : date_retour,","- Formulaire : sans_retour, date_retour,")
r(t,"| date_retour | jour | non | — | jour du retour, jamais à venir, qui date son mouvement de stock |","""| sans_retour | booléen | non | false | « Avoir sans retour (rabais, ristourne, escompte) » : ses lignes rendent un montant HT, aucune quantité, et rien ne sort du stock |
| date_retour | jour | non | — | jour du retour, ou date d'un avoir sans retour, jamais à venir, qui date son mouvement de stock |""")
r(t,"| motif du retour |","| motif du retour, ou de l'avoir sans retour |")
r(t,"« Note d'avoir à recevoir » : le stock est sorti, aucune TVA ne baisse encore","« Note d'avoir à recevoir » : le stock rendu est sorti, aucune TVA ne baisse encore")
r(t,"`source <> 'depot_vente' OR (NOT note_a_recevoir AND","`source <> 'depot_vente' OR (NOT sans_retour AND NOT note_a_recevoir AND")
r(t,": statut, numero, date_retour, motif, emis_le",": statut, numero, sans_retour, date_retour, motif, emis_le")
r(t,"les sommes de ses lignes et de ses taux, et un avoir du dépôt-vente","les sommes de ses lignes et de ses taux, un avoir émis sans retour dont une ligne porte une quantité ou n'a pas de montant HT, un avoir émis avec retour dont une ligne de produit ou d'objet n'a pas sa quantité, et un avoir du dépôt-vente")
t='lignes_avoir_fournisseur'
r(t,"- Rôle : ce qu'un avoir fournisseur rend d'une ligne d'achat : une quantité,","- Rôle : ce qu'un avoir fournisseur rend d'une ligne d'achat : une quantité, un montant HT sans retour,")
r(t,"| quantité retournée ; vide pour la part d'un lot pas encore inscrite et pour des frais |","| quantité retournée ; vide pour la part d'un lot pas encore inscrite, pour des frais et sur un avoir sans retour |")
r(t,"un objet d'un autre lot, vendu ou déjà rendu, sous le verrou de la ligne d'achat","un objet d'un autre lot, vendu ou déjà rendu, et, sur un avoir sans retour, un montant HT au-delà du HT restant de la ligne d'achat, ses autres avoirs avec et sans retour déduits, sous le verrou de la ligne d'achat")
r(t,"refuse une ligne de produit ou d'objet sans quantité, et une quantité sur des frais ou sur la part d'un lot pas encore inscrite","refuse, sur un avoir avec retour, une ligne de produit ou d'objet sans quantité, et une quantité sur des frais ou sur la part d'un lot pas encore inscrite ; sur un avoir sans retour, une quantité, un objet désigné et une ligne sans montant HT")
r('mouvements_stock',"ou la facture de frais qui lui est rattachée |","ou la facture de frais qui lui est rattachée, ou l'achat dont un avoir sans retour baisse le coût de ce qui reste en stock |")

# 10 factures_achat
t='factures_achat'
r(t,"regularisation_tva_etrangere, regularisation_motif, regularisee_le, regularisee_par_id, escompte_ht,","regularisation_tva_etrangere, regularisation_motif, tva_etrangere_remboursee_le, regularisee_le, regularisee_par_id, escompte_ht,")
r(t,"doublon_verifie_par_id, valide_le, valide_par_id), supprimer","doublon_verifie_par_id, notes, valide_le, valide_par_id), supprimer")
r(t,"regularisation_tva_etrangere, regularisation_motif, escompte_ht, date_echeance, payee_le, paiement_note_mode\n","regularisation_tva_etrangere, regularisation_motif, tva_etrangere_remboursee_le, escompte_ht, date_echeance, payee_le, paiement_note_mode, notes\n")
apres(t,"| regularisation_motif |","| tva_etrangere_remboursee_le | jour | oui | — | date où un remboursement est obtenu, jamais à venir |")
r(t,"| cree_par_id | → users","| notes | texte(1,2000) | oui | — | notes libres sur l'achat, modifiables après sa validation |\n| cree_par_id | → users")
r(t,"= (regularisation_tva_etrangere IS NOT DISTINCT FROM 'autre')`","= (regularisation_tva_etrangere IS NOT DISTINCT FROM 'autre') AND (tva_etrangere_remboursee_le IS NOT NULL) = (regularisation_tva_etrangere IS NOT DISTINCT FROM 'remboursement')`")
r(t,"quand `regularisee_le IS NOT NULL` : regularisation_tva_etrangere, regularisation_motif, regularisee_le,","quand `regularisee_le IS NOT NULL` : regularisation_tva_etrangere, regularisation_motif, tva_etrangere_remboursee_le, regularisee_le,")
apres(t,"- Déclencheur : `factures_achat_20_paiement_confirme`","- Déclencheur : `factures_achat_20_remboursement_obtenu` : refuse une date de remboursement de la TVA étrangère à venir dans le calendrier de l'établissement, ou d'avant la facture")

# 11 operations_bancaires
t='operations_bancaires'
r(t,"paiement_oss_id, recette, piece_deposee_id,","paiement_oss_id, recette, origine_recette, piece_deposee_id,")
r(t,"- Formulaire : motif_attente, recette, poste","- Formulaire : motif_attente, recette, origine_recette, poste")
apres(t,"| recette | booléen","| origine_recette | liste(assurance_maladie, plateforme_reservation, autre) | oui | — | origine d'une recette sans document de PILIQI |")
apres(t,"- Contrôle : `operations_bancaires_recette_entrante`","- Contrôle : `operations_bancaires_origine_d_une_recette` : `recette = (origine_recette IS NOT NULL)` — une recette sans document dit son origine")

# 12 categories_produits
t='categories_produits'
r(t,"modifier (nom, archive_le)","modifier (nom, reference, categorie_id, archive_le)")
r(t,"- Formulaire : nom","- Formulaire : nom, reference, categorie_id")
apres(t,"| nom_cle |","""| reference | texte(1,60) | oui | — | référence d'un modèle |
| categorie_id | → categories_produits | oui | — | catégorie d'un modèle, de sorte « catégorie » |""")
apres(t,"- Contrôle : `categories_produits_nom_ecrit`","""- Contrôle : `categories_produits_du_seul_modele` : `sorte = 'modele' OR num_nonnulls(reference, categorie_id) = 0` — une catégorie n'a ni référence ni catégorie
- Contrôle : `categories_produits_pas_elle_meme` : `categorie_id IS NULL OR categorie_id <> id`""")
apres(t,"- Figé : toujours : sorte","- Déclencheur : `categories_produits_20_categorie_d_un_modele` : refuse, quand elle change, une catégorie archivée ou de sorte « modèle »")

# 13 services
t='services'
r(t,"HCL30,88, SOC83","HCL30,88,111, TER59, SOC83")
ops[t].append((('ALL',' lieu_taxation, service_electronique,',2),' lieu_taxation, hebergement_id, moyen_de_transport, service_electronique,'))
apres(t,"| lieu_taxation |","""| hebergement_id | → hebergements | oui | — | hébergement que loue un service de nuitée, qui donne sa nature, sa commune et son numéro de déclaration |
| moyen_de_transport | booléen | non | false | « Moyen de transport » : sa location longue à un client établi hors de France est refusée ; le contrat en porte la durée |""")
apres(t,"- Contrôle : `services_formule_d_un_hebergement`","- Contrôle : `services_hebergement_d_une_nuitee` : `hebergement_id IS NULL OR lieu_taxation = 'hebergement'`")
r(t,"refuse, quand elle change, une catégorie archivée ou de sorte « modèle », et une case","refuse, quand elle change, une catégorie archivée ou de sorte « modèle », un hébergement retiré, et une case")

# 14 transmissions_pdp
t='transmissions_pdp'
r(t,"- Formulaire : motif_code, motif_texte, motif_classement","- Formulaire : code_routage_client, motif_code, motif_texte, motif_classement")
apres(t,"| reprend_id |","| code_routage_client | texte(1,100) | oui | — | code de routage du client, saisi en redéposant une facture, hors du document signé ; vide : l'adresse que donne l'annuaire |")
apres(t,"- Contrôle : `transmissions_pdp_classement_motive`","- Contrôle : `transmissions_pdp_routage_d_une_facture_emise` : `code_routage_client IS NULL OR (nature = 'document' AND facture_id IS NOT NULL AND code_routage_client ~ '^[A-Za-z0-9_/+-]+$')`")
r(t,"echeance_le, reprend_id, type_recu,","echeance_le, reprend_id, code_routage_client, type_recu,")

# 15 remboursements_credit_tva
t='remboursements_credit_tva'
r(t,"modifier (etat, decidee_le, accorde, refuse_forme,","modifier (etat, decidee_le, accorde, impute, refuse_forme,")
r(t,"- Formulaire : decidee_le, accorde, refuse_forme,","- Formulaire : decidee_le, accorde, impute, refuse_forme,")
r(t,"| part accordée, imputée sur une dette fiscale comprise |","""| part accordée : versée, ou imputée sur une dette fiscale |
| impute | centimes(0,999999999999) | oui | — | dont imputée sur une dette fiscale de la société ; la part versée est l'accordée moins elle |""")
r(t,"`num_nonnulls(decidee_le, accorde, refuse_forme, refuse_fond, decide_par_nom) IN (0, 5)","`num_nonnulls(decidee_le, accorde, impute, refuse_forme, refuse_fond, decide_par_nom) IN (0, 6)")
r(t,"(accorde + refuse_forme + refuse_fond = montant AND decidee_le","(accorde + refuse_forme + refuse_fond = montant AND impute <= accorde AND decidee_le")
r(t,"quand `decidee_le IS NOT NULL` : decidee_le, accorde, refuse_forme,","quand `decidee_le IS NOT NULL` : decidee_le, accorde, impute, refuse_forme,")

# 16 transmissions_propriete
t='transmissions_propriete'
r(t,"modifier (annulee_le, acceptee_le, jeton_hache)","modifier (annulee_le, refusee_le, acceptee_le, jeton_hache)")
r(t,"son usage, son annulation ou sa fin","son usage, son annulation, son refus ou sa fin")
r(t,"| acceptee_le | instant","| refusee_le | instant | oui | — | refus par la personne choisie : rien ne change et le propriétaire est prévenu |\n| acceptee_le | instant")
r(t,"où `annulee_le IS NULL AND acceptee_le IS NULL`","où `annulee_le IS NULL AND refusee_le IS NULL AND acceptee_le IS NULL`")
r(t,"`num_nonnulls(annulee_le, acceptee_le) <= 1` — annulée ou acceptée","`num_nonnulls(annulee_le, refusee_le, acceptee_le) <= 1` — annulée, refusée ou acceptée")
r(t,"quand `annulee_le IS NOT NULL OR acceptee_le IS NOT NULL` : annulee_le, acceptee_le","quand `annulee_le IS NOT NULL OR refusee_le IS NOT NULL OR acceptee_le IS NOT NULL` : annulee_le, refusee_le, acceptee_le")

# 17 dossiers_cabinet
t='dossiers_cabinet'
r(t,"etablissement_facturation_id, a_regler)","etablissement_facturation_id, acces_espace_pro_le, mandat_sepa_honoraires_le, a_regler)")
r(t,"- Formulaire : etablissement_facturation_id","- Formulaire : etablissement_facturation_id, acces_espace_pro_le, mandat_sepa_honoraires_le")
apres(t,"| etablissement_facturation_id |","""| acces_espace_pro_le | jour | oui | — | case « Accès à l'espace professionnel (avis de CFE, compte fiscal) » : jour où elle est cochée ; vide : elle ne l'est pas |
| mandat_sepa_honoraires_le | jour | oui | — | case « Mandat SEPA pour les honoraires » : jour où elle est cochée ; vide : elle ne l'est pas |""")

# 18 paniers_caisse
r('paniers_caisse',"lignes saisies : uuid de chaque fiche, quantité, mode et remise, et pour","lignes saisies : uuid de chaque fiche, quantité, mode, remise, prix que le vendeur a saisi à la main et choix « TVA sur le prix total » d'un article d'occasion, et pour")
r('paniers_caisse',"le prix d'une fiche se relit sur elle |","le prix d'une fiche que personne n'a changé se relit sur elle |")

sec='--essai' in sys.argv
mauvais=0
res={}
for t,l in ops.items():
    p=T+t+'.md'; s=open(p,encoding='utf-8').read()
    for a,b in l:
        if isinstance(a,tuple) and a[0]=='L':
            ls=s.split('\n'); k=[i for i,x in enumerate(ls) if x.startswith(a[1])]
            if len(k)!=1: print('LIGNE',t,len(k),a[1]); mauvais+=1; continue
            ls[k[0]]+='\n'+b; s='\n'.join(ls)
        elif isinstance(a,tuple) and a[0]=='ALL':
            if s.count(a[1])!=a[2]: print('NOMBRE',t,s.count(a[1]),a[1]); mauvais+=1; continue
            s=s.replace(a[1],b)
        else:
            if s.count(a)!=1: print('TEXTE',t,s.count(a),a[:110]); mauvais+=1; continue
            s=s.replace(a,b)
    res[p]=s
print(len(res),'fiches',mauvais,'défauts')
if not mauvais and not sec:
    for p,s in res.items(): open(p,'w',encoding='utf-8').write(s)
    print('écrit')
