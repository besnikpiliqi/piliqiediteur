
# cabinet/declaration
- « Préparer la nouvelle déclaration » (comptable 251) → declarations_fiscales, valeurs_declaration
  Déposer une rectificative Toute la période se redépose, marquée « Rect

# cabinet/dossiers
- « Accepter » (comptable 24, comptable 26) → invitations_cabinet, liens_cabinet, autorisations_cabinet, etablissements_cabinet, dossiers_cabinet, relations_dossier, enregistrements_fiscaux, tetes_registre_fiscal, traces_evenements, users, exercices, demandes_documents, questions_dossier, questions_pieces, fils_messages, telechargements_documents, honoraires_a_facturer
  Cabinet Exemple · Lyon 2e ; Cabinet Exemple · Lyon 7e

# cabinet/fiche
- « Mettre fin au lien » (comptable 53, comptable 49) → liens_cabinet, dossiers_cabinet, relations_dossier, enregistrements_fiscaux, tetes_registre_fiscal, traces_evenements, exercices, demandes_documents, questions_dossier, questions_pieces, fils_messages, telechargements_documents, honoraires_a_facturer
  Paiements : voir ; Avoirs : voir ; Factures d’achat : voir ; Avoirs fournisseur : voir ; Charges : voir, ajouter, saisir et valider

# cabinet/honoraires-a-facturer
- « Ajouter les honoraires » (comptable 465) → honoraires_a_facturer, pieces_dossier, place_documents
  select: Dossier lié ; Honoraire complémentaire lié à un résultat La loi interdit cet honorai

# cabinet/inviter-le-client
- « Envoyer pour signature » (comptable 28) → lettres_mission
  Mandat de télétransmission (EDI) sur impots.gouv ; Accès à l’espace professionnel (avis de CFE, compte fiscal) ; Mandat SEPA pour les honoraires
- « Envoyer l’invitation » (comptable 30, comptable 31) → invitations_cabinet
  Adresse e-mail du représentant ; Boulangerie des Quais · Lyon 2e SIRET 004 981 270 00012 · activité pri ; Revente d’articles ; Objets d’occasion ; Restauration ; Hébergement ; Chantiers ; Location ; Boulangerie des Quais · Villeurbanne SIRET 004 981 270 00020 · activit ; Cabinet Exemple · Lyon 2e ; Cabinet Exemple · Lyon 7e

# cabinet/mission
- « Signer la lettre » (societe 111, comptable 412) → lettres_mission, documents_remis
  J’ai lu la lettre de mission et je l’accepte au nom de SAS Atelier Mor
- « Préparer la lettre » (comptable 404, comptable 405) → lettres_mission, missions_dossier, honoraires_dossier
  Tenue de la comptabilité ; Présentation des comptes annuels ; Juridique annuel ; Partir de la version du 03/12/2027 Les textes déjà écrits dans la vers ; Repartir du modèle Les textes du modèle en vigueur y sont recopiés ; c
- « Déposer la lettre » (comptable 413) → pieces_dossier, place_documents
  Date de signature
- « Envoyer la réponse » (societe 111) → messages, demandes_documents, questions_dossier, pieces_deposees, fichiers_en_controle_societe, place_documents
  textarea: Votre réponse Voici l’avenant signé : le loyer passe à 412 € ; Joindre un fichier ; Joindre l’exemple « avenant-credit-bail-fourgon.pdf » ; Joindre des fichiers
- « Changer l’établissement » (comptable 401) → dossiers_cabinet, etablissements_facturation_dossier, clients
  Cabinet Exemple · Lyon 2e (actuel) ; Cabinet Exemple · Lyon 7e

# cabinet/verification
- « Valider » (comptable 533, comptable 534) → codes_confirmation, societes, users, sessions, sirets_etablissements, abonnements
  Code du courrier (XXXX-XXXX-XXXX)
- « Enregistrer mon choix » (comptable 548) → societes
  Garder jusqu’aux délais légaux Choix par défaut : chaque donnée reste  ; Effacer maintenant Votre instruction écrite, avec la double authentifi

# commun/cloche
- « Annuler la nomination » (connexion 137) → affectations, autorisations_affectations
  select: Ajouter un graphique ; select: Type du graphique

# commun/recherche
- « Annuler la nomination » (connexion 144) → affectations, autorisations_affectations
  select: Ajouter un graphique ; select: Type du graphique

# editeur/profil
- « Enregistrer » (editeur 198) → operateurs_editeur
  Adresse e-mail

# etablissement/caisse-securisee
- « Vérifier l’intégrité » (etablissement 561, etablissement 562) → alertes_editeur
  select: Chaîne ; select: Code de l’événement

# etablissement/chantiers
- « Émettre la facture de solde » (etablissement 607) → factures, lignes_facture, sequences_documents, enregistrements_fiscaux, tetes_registre_fiscal, totaux_ventes_jour, totaux_ventes_taux_jour, totaux_clients_jour, totaux_produits_jour, totaux_factures_jour, totaux_a_encaisser, totaux_micro_jour, totaux_ventes_union_mois, repartitions_encaissements, mouvements_stock, produits, totaux_stock_jour, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer, transmissions_pdp, totaux_pieces_jour, totaux_depots_jour, clotures_caisse_personnelles_paiements, recus_paiement
  Nouvel avancement de la ligne Salle de bains ; Nouvel avancement de la ligne Cuisine ; Nouvel avancement de la ligne Peinture des pièces
- « Émettre la situation » (etablissement 615, etablissement 608) → factures, lignes_facture, sequences_documents, enregistrements_fiscaux, tetes_registre_fiscal, totaux_ventes_jour, totaux_ventes_taux_jour, totaux_clients_jour, totaux_produits_jour, totaux_factures_jour, totaux_a_encaisser, totaux_micro_jour, totaux_ventes_union_mois, repartitions_encaissements, mouvements_stock, produits, totaux_stock_jour, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer, transmissions_pdp, totaux_pieces_jour, totaux_depots_jour, clotures_caisse_personnelles_paiements, recus_paiement
  Nouvel avancement de la ligne Cloisons et doublages ; Nouvel avancement de la ligne Plâtrerie et peinture

# etablissement/commandes-aux-fournisseurs
- « Enregistrer le brouillon » (etablissement 985, etablissement 986) → commandes_fournisseur, lignes_commande
  select: Ajouter un produit
- « Créer » (etablissement 993, etablissement 994) → factures_achat, lignes_achat, taux_factures_achat
  Escompte obtenu € HT, s’il figure sur la facture. ; Glissez-déposez vos fichiers ou Parcourir

# etablissement/factures
- « Créer » (etablissement 260, etablissement 261) → factures, lignes_facture
  select: Nature de l’opération * TVA française, quel que soit le client ; Scanner ou taper une référence ; Travaux d’urgence ; puht0 ; Adresse de livraison Reprise de la fiche du client, modifiable pour ce ; textarea: Adresse de livraison Atelier Nettoyage Pro Est 12 rue des En ; textarea: Adresse de facturation * SAS Nettoyage Pro Est 4 avenue de l ; Expédié par l’établissement ou pour son compte ; Enlevé par le client ou son transporteur ; Devis certifié Un devis certifié porte la mention ; sans lui, la factu ; Arrivée ; Numéro de déclaration du meublé Il s’imprime sur la facture et sur l’é ; select: Nature de l’opération * Des biens expédiés par l’établissement
- « Relancer » (etablissement 401, etablissement 401) → envois_documents, liens_paiement
  Joindre le lien de paiement en ligne
- « Émettre la sélection » (etablissement 352, etablissement 353) → factures, lignes_facture, sequences_documents, enregistrements_fiscaux, tetes_registre_fiscal, totaux_ventes_jour, totaux_ventes_taux_jour, totaux_clients_jour, totaux_produits_jour, totaux_factures_jour, totaux_a_encaisser, totaux_micro_jour, totaux_ventes_union_mois, repartitions_encaissements, mouvements_stock, produits, totaux_stock_jour, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer, transmissions_pdp, etats_preuve_facture, totaux_pieces_jour, totaux_depots_jour, clotures_caisse_personnelles_paiements, periodes_taxe_sejour, contrats_depot, factures_achat, lignes_achat, taux_factures_achat, totaux_achats_jour, recus_paiement
  Choisir ce brouillon
- « Annuler la preuve » (etablissement 377, etablissement 378) → preuves_operation, etats_preuve_facture
  Motif * Indiquez le motif de l’annulation.
- « Noter le visa » (etablissement 381, etablissement 389) → bordereaux_detaxe, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer
  Date du visa * Le visa devait être obtenu avant le 01/10 : la vente re
- « Noter l’annulation » (etablissement 380, etablissement 392) → bordereaux_detaxe
  N° du nouveau bordereau Si des articles restent à détaxer.
- « Redéposer sous le même numéro » (etablissement 413, etablissement 412) → transmissions_pdp, evenements_transmission_pdp, enregistrements_fiscaux, tetes_registre_fiscal, traces_evenements
  Code de routage du client

# etablissement/factures-d-achat
- « Créer » (etablissement 841, etablissement 843) → factures_achat, lignes_achat, taux_factures_achat, pieces_fournisseur, fichiers_en_controle, place_documents
  Escompte obtenu € HT, s’il figure sur la facture. ; Glissez-déposez vos fichiers ou Parcourir ; select: Motif de l’absence de TVA ; Glissez-déposez vos fichiers ou Parcourir PDF, JPEG, PNG ou photo d’iP ; C’est une facture papier la copie doit être complète, lisible et fidèl ; Date de livraison * Exigée pour une acquisition : elle décide du mois  ; Code-barres Scannez ou saisissez : la fiche trouvée s’ajoute à la fact ; Taux de change (USD en euros) * Huit décimales. ; Escompte obtenu € Déduit sur la facture : il baisse le coût d’entrée d
- « Remplacer » (etablissement 845, etablissement 898) → fichiers_en_controle, pieces_fournisseur, place_documents
  Date de la facture du fournisseur * ; textarea: Notes ; select: Ajouter un produit ; Description du lot ; Total du lot hors TVA € ; select: TVA sur sa facture
- « Envoyer la réponse » (etablissement 896) → questions_pieces, pieces_deposees, fichiers_en_controle_societe, place_documents
  Joindre des fichiers
- « Noter la régularisation » (etablissement 964, etablissement 965) → factures_achat, pieces_fournisseur, fichiers_en_controle, place_documents
  Facture rectificative reçue Le fournisseur a corrigé sa facture : joig ; Remboursement obtenu L’administration du pays a remboursé la TVA : ind ; Autre Un autre moyen : le motif est obligatoire.
- « Refuser la facture » (etablissement 940, etablissement 941) → transmissions_pdp, evenements_transmission_pdp
  textarea: Précision facultative
- « Ajouter une copie lisible » (etablissement 847, etablissement 882) → fichiers_en_controle, pieces_fournisseur, place_documents
  Échéance La date d’échéance écrite sur la facture du fournisseur, s’il
- « Émettre l’avoir » (etablissement 957) → avoirs_fournisseur, lignes_avoir_fournisseur, taux_factures_achat, pieces_fournisseur, sequences_documents, mouvements_stock, produits, totaux_stock_jour, factures_achat, totaux_a_payer, totaux_achats_jour, totaux_pieces_jour, mentions_rachat, place_documents, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer, fichiers_en_controle, livres_police
  Avoir sans retour (rabais, ristourne, escompte) Un montant HT remplace

# etablissement/factures-et-devis
- « Déposer un logo » (etablissement 1147, etablissement 1154) → pieces_fiche_stock, fichiers_en_controle
  Délai de paiement par défaut * jours L’échéance d’une facture est sa d ; Dépannage, réparation ou entretien à domicile ; Prix du devis € TTC Vide : le devis est gratuit. Sinon, ce prix est an ; Validité par défaut des devis jours Proposée sur chaque nouveau devis  ; textarea: Conditions de paiement par défaut Paiement par carte, vireme
- « Enregistrer » (etablissement 1147, etablissement 1148) → etablissements
  Délai de paiement par défaut * jours Entre professionnels, le délai de

# etablissement/les-caisses
- « Fermer ma caisse » (etablissement 508, etablissement 509) → clotures_caisse_personnelles
  Journée

# etablissement/produits
- « Créer » (etablissement 719, etablissement 720) → produits, prix_de_vente, sequences_documents
  Référence Laissez vide pour une référence générée automatiquement. ; select: Fournisseur Celui de sa dernière facture d’achat validée ; vou ; select: TGCA (%) * ; Formule à prix unique d’un hébergement
- « Sauvegarder les modifications » (etablissement 717, etablissement 718) → produits, prix_de_vente
  Référence La référence ne change plus après la création. ; select: Catégorie Les catégories non archivées de cet établissement. ; select: Unité de vente Une liste fermée d’unités entières ; « unité »  ; Quantité nette Facultative : sert seulement au prix au kilogramme, au  ; Suivre le stock ; select: Fournisseur Celui de sa dernière facture d’achat validée. Il c ; Code-barres Ce code-barres est déjà celui de Câble USB-C 1 m : vérifie
- « Enregistrer le brouillon » (etablissement 751, etablissement 752) → fiches_stock, lignes_fiche_stock
  Numéro Série CMP- de l’établissement, sans trou, donnée à la validatio ; Code-barres ou référence ; Numéro Série CAS- de l’établissement, sans trou. ; Récépissé Pièce jointe. ; Pas de plainte Le vol n’a pas fait l’objet d’une plainte.
- « Joindre une pièce » (etablissement 770, etablissement 761) → fichiers_en_controle, pieces_fiche_stock
  select: Motif ; Date de l’événement Jamais à venir. ; select: Raison de la destruction ; Bénéficiaire ; select: Type de bénéficiaire ; Référence de la plainte Plainte pour vol ou abus de confiance.
- « Enregistrer » (etablissement 781, etablissement 782) → produits, prix_de_vente, sequences_documents
  Je confirme ces deux taux PILIQI les propose d’après le territoire de  ; Menu à prix unique Il se compose d’articles vendus aussi à la carte ; 
- « Créer le modèle » (etablissement 748) → categories_produits
  Nom Unique dans l’établissement, sans tenir compte de la casse ni des  ; Référence

# etablissement/reglages-de-la-caisse
- « Enregistrer » (etablissement 1178, etablissement 1179) → etablissements, reglages_dates
  Espèces i Les espèces ont cours légal : elles ne se refusent pas, sauf ; Carte bancaire Encaissée par le terminal de l’établissement ; Chèque Remis à l’établissement ; Virement Crédité sur le compte de la société ; Titres-restaurant Avertissement au-delà du plafond journalier, le dima ; Chèques-vacances Ni plafond journalier ni jour exclu ; Page A4 Une page A4 en portrait.

# etablissement/sejours-en-cours
- « Annuler la ligne » (etablissement 627, etablissement 628) → lignes_sejour, enregistrements_fiscaux, tetes_registre_fiscal, traces_evenements
  Dîner · Sur place · 58,00 € ; Bar · 2 verres de vin · 14,00 € ; Nuitées · 330,00 € Se corrige en changeant le départ prévu, jamais en 

# etablissement/services
- « Créer » (etablissement 808, etablissement 809) → services
  Frais de livraison ou accessoires : port, emballage, assurance ; Lieu fixé par la loi : le lieu d’exécution, et non le siège du client ; Moyen de transport ; select: Hébergement vendu La nuitée porte la taxe de séjour de cet héb

# etablissement/taxe-de-sejour
- « Ajouter le tarif » (etablissement 646, etablissement 652) → tarifs_taxe_sejour
  Utiliser la limite du barème, 1,70 € Proposée : la loi applique cette  ; Confirmer mon tarif, 1,80 € Il garde la puce « Hors barème, confirmé » ; Utiliser la limite du barème, 0,50 € Proposée : la loi applique cette  ; Confirmer mon tarif, 0,40 € Il garde la puce « Hors barème, confirmé »
- « Enregistrer » (etablissement 634, etablissement 636) → etablissements
  Taxe au réel La taxe s’ajoute à chaque ticket et chaque facture d’hébe ; Taxe au forfait Rien ne s’ajoute à vos factures : la taxe est une char ; Commune sans taxe de séjour Aucune taxe ne s’ajoute aux documents ; au ; Reversement avant le

# site-public/conditions-generales
- « Accepter et continuer » (societe 920, societe 921) → users
  J’accepte les conditions générales d’utilisation de PILIQI, version du

# societe/abonnement
- « Enregistrer » (societe 1082, societe 200) → fonctions_societe, reglages_abonnement
  Devis en ligne · 8,00 € HT Envoi par e-mail, lien, acceptation et sign ; Charges · 8,00 € HT Chaque charge avec sa pièce et sa TVA déductible,  ; Chiffres clés · 5,00 € HT Chiffres clés, graphiques, marge brute et me ; Trésorerie · 5,00 € HT Banque, espèces, factures à encaisser, échéance ; Stockage · 5,00 € HT La place des documents déposés sans limite. ; Comptabilité · 15,00 € HT Comptabilité générale, clôture, comptes annu ; Votre comptable · 15,00 € HT Le lien avec votre cabinet d’expertise co ; À l’année, 15 % de moins
- « Confirmer » (societe 924) → rib_fournisseurs
  select: Ajouter un graphique ; select: Type du graphique
- « Accepter et continuer » (societe 925) → users
  J’accepte les conditions générales d’utilisation de PILIQI, version du
- « Quitter PILIQI » (comptable 577, comptable 580) → abonnements
  Aujourd’hui, 03/12/2027 Le départ prend effet ce soir. ; À une autre date : 31/12/2027 Le départ s’annule jusqu’à cette date. ; Retapez le nom du cabinet
- « Continuer sur la page de Prestataire d’encaissement (fictif) » (societe 953, societe 954) → moyens_paiement_abonnement, echanges_interfaces
  Prélèvement SEPA Vous signez un mandat sur la page de Prestataire d’en ; Par carte ou par prélèvement Vous réglez sur la page de Prestataire d’ ; Payer par virement Vous virez le montant à l’éditeur en indiquant la r
- « Confirmer la résiliation » (societe 960) → abonnements
  À la fin de l’année payée, le 05/02/2028 au soir Proposée d’office. ; Plus tôt, au jour de votre choix : 31/12/2027 Aujourd’hui ou plus tard ; Retapez le nom de la société

# societe/associes-et-dividendes
- « Déposer la décision » (societe 834) → decisions_associes, distributions, lignes_distribution, fichiers_en_controle_societe
  Réserve légale proposée ; Dividende de J. Masson · 100 % · proposé 10 000,00 € Changer le montan
- « Noter la formalité » (societe 838) → formalites, fichiers_en_controle_societe
  Formalité
- « Noter » (societe 835) → lignes_distribution, fichiers_en_controle_societe
  Paiement à J. Masson ; 2777 déposée le 2777 et paiement au plus tard le 15 du mois qui suit l ; Base Montants lus sur la 2777 déposée : PILIQI ne les calcule pas

# societe/cabinet-comptable
- « Envoyer un nouveau lien » (societe 78, societe 82) → users
  Tous les établissements, présents et futurs ; Seulement les établissements cochés ci-dessous ; Factures : voir toutes celles de l’établissement ; Paiements : voir ; Avoirs : voir ; Clôtures de caisse : voir toutes celles de l’établissement ; Factures d’achat : voir ; Avoirs fournisseur : voir ; Charges : voir, ajouter, saisir et valider ; Documents : télécharger les documents par période (ZIP ou CSV) ; Compte bancaire, en lecture seule ; Justificatifs déposés ; Factures électroniques ; Juridique
- « Enregistrer » (societe 78, societe 76) → autorisations_cabinet, etablissements_cabinet, liens_cabinet, enregistrements_fiscaux, tetes_registre_fiscal, traces_evenements, exercices, telechargements_documents
  Code de double authentification
- « Corriger et envoyer le lien » (societe 92) → users
  Adresse e-mail
- « Refuser l’invitation » (societe 103, societe 108) → invitations_cabinet
  Devis en ligne · 8,00 € HT Envoi par e-mail, lien, acceptation et sign ; TVA en temps réel · 8,00 € HT La page « TVA » : la TVA de chaque mois  ; Charges · 8,00 € HT Chaque charge avec sa pièce et sa TVA déductible,  ; Chiffres clés · 5,00 € HT Chiffres clés, graphiques, marge brute et me ; Trésorerie · 5,00 € HT Banque, espèces, factures à encaisser, échéance ; Stockage · 5,00 € HT La place des documents déposés sans limite. ; Comptabilité · 15,00 € HT Comptabilité générale, clôture, comptes annu ; Chaque mois ; À l’année, 15 % de moins ; J’accepte les conditions générales d’utilisation de PILIQI. Version du
- « Envoyer l’invitation » (societe 82) → 
  Adresse e-mail de votre expert-comptable

# societe/comptes
- « Envoyer la proposition » (societe 151, societe 173) → transmissions_propriete
  L. Fontaine l.fontaine@exemple.fr · administrateur de tous les établis ; K. Perrot Pas encore d’adresse e-mail : elle est exigée pour recevoir  ; K. Perrot Administrateur de tous les établissements Ce compte doit d’a ; M. Joly m.joly@exemple.fr · administrateur de Fort-de-France Ce compte ; N. Garnier s.haddad@exemple.fr · administrateur de tous les établissem
- « Créer l’administrateur » (societe 153) → users, affectations, autorisations_affectations, autorisations_societe
  Nom complet ; Tous les établissements, présents et futurs ; Une sélection d’établissements ; Montreuil · Croix-de-Chavaux ; Paris 11e · Oberkampf ; Vincennes · Château
- « Refuser la proposition » (societe 156, societe 176) → transmissions_propriete
  Je refuse la propriété de la société.

# societe/credit-de-tva-et-prorata
- « Noter la décision » (societe 633, societe 633) → remboursements_credit_tva, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer, fichiers_en_controle_societe, declarations_fiscales
  Versée
- « Enregistrer la correction » (societe 642) → prorata_deduction, tva_collectee_des_cadeaux, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer
  Prorata corrigé, en pourcentage

# societe/etablissements
- « Changer de SIRET » (societe 261, societe 236) → etablissements, sirets_etablissements, verifications_societe, echanges_interfaces, adresses_reception_pdp, enregistrements_fiscaux, tetes_registre_fiscal, traces_evenements
  Revente d’articles Stock, achats, inventaire Utilisée par des document ; Objets d’occasion Livre de police, rachats Avec Revente d’articles ; Restauration Sur place ou à emporter ; NIC de l’établissement Les 5 derniers chiffres du SIRET, après le SIRE ; Pays * ; Code de l’établissement Il figure déjà dans les numéros des documents  ; Revente d’articles Produits suivis en stock, achats de marchandises, f ; Objets d’occasion Livre de police, rachats, dépôt-vente, TVA sur la ma ; Restauration « Sur place » ou « À emporter » sur chaque vente, deux ta ; Chantiers Factures de situation, retenue de garantie, autoliquidation  ; Location Contrats de location à durée, dépôts de garantie reçus, rendu ; Cave Ferrand · 5 place des Terreaux, 69001 Lyon · SIRET 007 788 995 00 ; Sans enseigne · 12 avenue du Général de Gaulle, 97300 Cayenne · SIRET  ; Revente d’articles Stock, achats, inventaire
- « Céder l’établissement » (societe 261, societe 236) → etablissements, periodes_activite, mouvements_stock, produits, totaux_stock_jour, adresses_reception_pdp, clotures_caisse, lignes_cloture, clotures_periodes, clotures_caisse_personnelles, enregistrements_fiscaux, tetes_registre_fiscal, archives_fiscales, traces_evenements
  Retapez le nom de l’établissement : Vincennes · Château
- « Enregistrer » (societe 236, societe 238) → etablissements
  Location Contrats, dépôts de garantie ; Ajouter une référence

# societe/guichet-unique-oss
- « Noter l’inscription » (societe 665, societe 665) → inscriptions_oss, enregistrements_fiscaux, tetes_registre_fiscal, traces_evenements
  Le seuil de 10 000 € HT des ventes à distance est dépassé

# societe/integrations
- « Annuler la nomination » (societe 398) → affectations, autorisations_affectations
  select: Ajouter un graphique ; select: Type du graphique
- « Couper » (societe 405, societe 412) → comptes_paiement_en_ligne, liens_paiement
  Code à 6 chiffres
- « Ce n’est pas le bon compte » (societe 399, societe 400) → comptes_paiement_en_ligne
  Ce compte Stripe est celui de SAS Mobile Express, SIREN 005 569 900

# societe/recettes
- « Marquer » (societe 585) → operations_bancaires
  select: Origine de la recette

# societe/tableau-de-bord
- « Annuler la nomination » (societe 26, societe 28) → affectations, autorisations_affectations
  select: Ajouter un graphique ; select: Type du graphique
- « Enregistrer » (societe 58, societe 59) → fonctions_societe, reglages_abonnement
  Devis en ligne · 8,00 € HT Envoi par e-mail, lien, acceptation et sign ; Charges · 8,00 € HT Chaque charge avec sa pièce et sa TVA déductible,  ; Chiffres clés · 5,00 € HT Chiffres clés, graphiques, marge brute et me ; Trésorerie · 5,00 € HT Banque, espèces, factures à encaisser, échéance ; Stockage · 5,00 € HT La place des documents déposés sans limite. ; Comptabilité · 15,00 € HT Comptabilité générale, clôture, comptes annu ; Votre comptable · 15,00 € HT Le lien avec votre cabinet d’expertise co ; À l’année, 15 % de moins
