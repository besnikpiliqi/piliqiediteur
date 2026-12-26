
# acces/connexion
- « Se connecter » (connexion 37, connexion 38) → sessions, users, postes_reconnus, notifications
  Identifiant ou adresse e-mail
- « Accepter et continuer » (connexion 45, connexion 46) → users
  J’accepte les conditions générales d’utilisation de PILIQI, version du
- « Vérifier » (connexion 47, connexion 49) → users, sessions, codes_de_secours, appareils_de_confiance
  Code de secours
- « Envoyer le lien » (connexion 69, connexion 71) → users
  Adresse e-mail de connexion
- « Générer de nouveaux codes » (connexion 84, connexion 85) → codes_de_secours
  Nom
- « Terminer » (comptable 585) → codes_de_secours
  J’ai gardé ces codes en lieu sûr.

# acces/inscription
- « Recevoir le lien d’inscription » (connexion 2, connexion 5) → demandes_inscription
  Votre adresse e-mail ; J’accepte les conditions générales d’utilisation de PILIQI. Version du ; Je déclare agir pour cette entreprise. 14 jours gratuits. Un courrier 

# cabinet/ecritures
- « Créer le brouillard » (comptable 189, comptable 190) → ecritures, lignes_ecriture, comptes
  Montant à saisir

# cabinet/foyer-fiscal
- « Noter l’échéance » (comptable 393) → echeances_foyer
  Motif (échéance sans objet) ; Pièce (PDF, échéance faite)
- « Rattacher » (comptable 395) → foyers_fiscaux
  0655 · SARL Troc Multimédia Rattachement actuel · J. Masson, gérant · 

# cabinet/methodes-du-cabinet
- « Désigner ce compte » (comptable 493) → reglages_cabinet
  select: Nouveau compte des propositions
- « Enregistrer la règle » (comptable 495, comptable 503) → regles_affectation
  Libellé de l’écriture (facultatif)

# cabinet/pieces
- « Joindre la pièce » (comptable 77, comptable 78) → ecritures, operations_bancaires, pieces_deposees
  Écriture du 29/11/2027 · Honoraires juridiques : contrat de dépôt-vent ; Écriture du 26/11/2027 · Régularisation du loyer de novembre ; Opération du 01/12/2027 · PRLV SEPA LAMBERT AVOCATS ; Opération du 26/11/2027 · CB FOURNITURES BUREAU NANTES ; Opération du 18/11/2027 · VIR SEPA LOYER NOVEMBRE

# commun/coquille-des-ecrans
- « Annuler la nomination » (connexion 153, connexion 156) → affectations, autorisations_affectations
  select: Ajouter un graphique ; select: Type du graphique

# editeur/abonnements
- « Retirer ma préparation » (editeur 88) → gestes_a_deux
  Remboursement choisi
- « Préparer le remboursement » (editeur 93) → gestes_a_deux, paiements_factures_editeur, factures_editeur
  Date du remboursement

# editeur/maintenances
- « Se connecter » (editeur 157) → sessions, users, postes_reconnus, notifications
  Identifiant ou adresse e-mail
- « Annuler la nomination » (societe 24) → affectations, autorisations_affectations
  select: Ajouter un graphique ; select: Type du graphique

# editeur/ouvertures
- « Produire l’export » (editeur 122, editeur 122) → ouvertures_editeur
  select: Données désignées par l’autorité ; Numéro ; Total ; Client

# editeur/recuperations
- « Valider » (editeur 150) → codes_confirmation, recuperations_propriete
  Code du courrier (XXXX-XXXX-XXXX)

# etablissement/contrats-de-location
- « Rendre » (etablissement 669, etablissement 670) → paiements, enregistrements_fiscaux, tetes_registre_fiscal, contrats_location, totaux_encaissements_jour, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer, totaux_pieces_jour, clotures_caisse_personnelles_paiements
  Montant à rendre (€)
- « Émettre la sélection (1) » (etablissement 657) → factures, lignes_facture, sequences_documents, enregistrements_fiscaux, tetes_registre_fiscal, totaux_ventes_jour, totaux_ventes_taux_jour, totaux_clients_jour, totaux_produits_jour, totaux_factures_jour, totaux_a_encaisser, totaux_micro_jour, totaux_ventes_union_mois, repartitions_encaissements, mouvements_stock, produits, totaux_stock_jour, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer, transmissions_pdp, totaux_pieces_jour, totaux_depots_jour, clotures_caisse_personnelles_paiements, recus_paiement
  Brouillon · Loyer de décembre 2027
- « Noter la signature » (etablissement 668) → contrats_location, sequences_documents
  Date de la signature

# etablissement/devis
- « Noter le refus » (etablissement 187, etablissement 202) → devis, liens_des_devis
  textarea: Motif (facultatif) Le client a trouvé moins cher ailleurs.
- « Envoyer » (etablissement 200, etablissement 200) → devis, sequences_documents, liens_des_devis, envois_documents
  textarea: Message (facultatif) Bonjour, voici le devis pour la réparat
- « Créer » (etablissement 207, etablissement 208) → devis, lignes_devis
  Valide jusqu’au ; select: Nature de l’opération * TVA française, quel que soit le client ; Premier jour de la prestation Seulement pour une prestation de plusieu ; Intervention urgente demandée par le client (pièces et travaux stricte ; Scanner ou taper une référence ; Valide jusqu’au Proposée d’après « Validité par défaut des devis » des ; select: Motif * Le motif se choisit dans la liste ; il s’imprime avec 

# etablissement/inventaire-d-ouverture
- « Enregistrer le brouillon » (etablissement 998, etablissement 1010) → inventaires_ouverture, lignes_inventaire_ouverture
  Date du comptage ; Note facultatif ; Quantité de Câble USB-C 1 m ; Quantité de Chargeur USB-C 20 W ; Quantité de Écouteurs Bluetooth ; Quantité de Smartphone Galaxy A15 128 Go

# etablissement/lien-du-devis
- « Refuser le devis » (etablissement 235, etablissement 236) → liens_des_devis, devis
  Bon pour accord Je valide le devis ci-dessus aux conditions indiquées.
- « Confirmer la rétractation » (etablissement 242, etablissement 245) → liens_des_devis, devis, envois_documents
  Devis concerné

# etablissement/paiement-en-ligne
- « Continuer vers Stripe » (etablissement 449) → connexions_stripe_en_cours
  J’accepte que Stripe retienne pour PILIQI, sur chaque paiement réussi 

# etablissement/tableau-de-bord
- « Anonymiser les fiches cochées » (etablissement 43) → clients
  Inès Marchand Dernière activité 14/02/2024 · 3 documents ; Rémi Dupuy Dernière activité 03/05/2024 · 1 document ; Sonia Lefort Dernière activité 21/09/2024 · 2 documents ; Bastien Roche Dernière activité 30/11/2024 · Aucun document

# etablissement/telecharger-les-documents
- « Télécharger » (etablissement 681, etablissement 682) → telechargements_documents
  Ventes (factures et tickets) ; Avoirs des clients ; Clôtures du jour (tickets Z) ; Relevé des encaissements une ligne par remboursement, en négatif, avec ; État du stock à une date ; Saisie manuelle ; Reçues automatiquement ; Seulement ceux dont la pièce du fournisseur manque ; Toutes les charges, quel que soit leur état ; Choisir ACH-LYO-2027-000084 ; Choisir FAC-LYO-2027-000389 ; Choisir LOY-11-LYO ; Choisir TK-LYO-2027-007309 ; Choisir TK-LYO-2027-007310 ; Choisir TK-LYO-2027-007311 ; Choisir TK-LYO-2027-007312 ; Choisir TK-LYO-2027-007313 ; Choisir TK-LYO-2027-007314 ; Choisir TK-LYO-2027-007315 ; Choisir TK-LYO-2027-007316 ; Choisir TK-LYO-2027-007317 ; Choisir TK-LYO-2027-007318 ; Choisir TK-LYO-2027-007319 ; Choisir TK-LYO-2027-007320 ; Choisir TK-LYO-2027-007321 ; Choisir TK-LYO-2027-007322 ; Choisir TK-LYO-2027-007323 ; Choisir TK-LYO-2027-007324 ; Choisir TK-LYO-2027-007325 ; Choisir TK-LYO-2027-007326 ; Choisir TK-LYO-2027-007327 ; Choisir TK-LYO-2027-007328 ; Choisir TK-LYO-2027-007329 ; Choisir TK-LYO-2027-007330 ; Choisir ACH-MTR-2027-000087 ; Choisir LOY-11-MTR ; Choisir TK-MTR-2027-007736 ; Choisir TK-MTR-2027-007737 ; Choisir TK-MTR-2027-007738 ; Choisir TK-MTR-2027-007739 ; Choisir TK-MTR-2027-007740 ; Choisir TK-MTR-2027-007741 ; Choisir TK-MTR-2027-007742 ; Choisir TK-MTR-2027-007743 ; Choisir TK-MTR-2027-007744 ; Choisir TK-MTR-2027-007745 ; Choisir TK-MTR-2027-007746 ; Choisir TK-MTR-2027-007747 ; Choisir Z-MTR-2027-000227 ; Choisir TK-MTR-2027-007748 ; Choisir TK-MTR-2027-007749 ; Choisir TK-MTR-2027-007750 ; Choisir TK-MTR-2027-007751 ; Choisir TK-MTR-2027-007752 ; Choisir TK-MTR-2027-007753 ; Choisir TK-MTR-2027-007754 ; Choisir TK-MTR-2027-007755 ; Choisir TK-MTR-2027-007756 ; Choisir TK-MTR-2027-007757 ; État de la taxe de séjour ; Paris 11e · Oberkampf (PAR) ; Montreuil · Croix-de-Chavaux (MTR) ; Vincennes · Château (VIN) ; Choisir ACH-PAR-2027-000085 ; Choisir ACH-VIN-2027-000083 ; Choisir LOY-11-PAR ; Choisir LOY-11-VIN ; Choisir TK-PAR-2027-008929 ; Choisir TK-PAR-2027-008930 ; Choisir TK-PAR-2027-008931 ; Choisir TK-PAR-2027-008932 ; Choisir TK-PAR-2027-008933 ; Choisir TK-PAR-2027-008934 ; Choisir TK-PAR-2027-008935 ; Fiches de stock chaque fiche de comptage et de casse validée de la pér ; Relevé des encaissements ; Choisir ACH-MTR-2027-000079 ; Joindre les pièces originales des fournisseurs Les PDF et photos des f ; Date de l’état ; Situations de chantier ; Retenues de garantie ; Choisir ACH-RRN-2027-000087 ; Choisir TK-RRN-2027-007736 ; Choisir TK-RRN-2027-007737 ; Choisir TK-RRN-2027-007738 ; Choisir TK-RRN-2027-007739 ; Choisir TK-RRN-2027-007740 ; Choisir TK-RRN-2027-007741 ; États de la taxe de séjour ; Reversements de la taxe de séjour ; Choisir ACH-VGO-2027-000087 ; Choisir TK-VGO-2027-004736 ; Choisir TK-VGO-2027-004737 ; Choisir TK-VGO-2027-004738 ; Choisir TK-VGO-2027-004739 ; Choisir TK-VGO-2027-004740 ; Choisir TK-VGO-2027-004741 ; Contrats de location ; Mouvements des dépôts de garantie ; Choisir ACH-LOR-2027-000087 ; Choisir TK-LOR-2027-007736 ; Choisir TK-LOR-2027-007737 ; Choisir TK-LOR-2027-007738 ; Choisir TK-LOR-2027-007739 ; Choisir TK-LOR-2027-007740 ; Choisir TK-LOR-2027-007741 ; Factures reçues par la plateforme (fichiers) ; Factures émises : fichiers convertis et rapports de validation ; Statuts et accusés des factures ; Journées d’e-reporting déposées ; Choisir ER-MTR-2027-0051 ; Choisir FAC-MTR-2027-000394 ; Choisir DM-2027-118452 ; Périodes d’e-reporting et leurs accusés ; Choisir TR-005569900-20271120-T1 ; Atelier Lemoine · Lyon 3e (ATL) ; Choisir FAC-ATL-2027-000041 ; Choisir TK-ATL-2027-000112 ; Choisir TK-ATL-2027-000113 ; Choisir TK-ATL-2027-000114 ; Choisir TK-ATL-2027-000115 ; Choisir TK-ATL-2027-000116 ; Choisir TK-ATL-2027-000117 ; Choisir TK-ATL-2027-000118 ; Choisir ACH-ATL-2027-000031 ; Choisir FAC-ATL-2027-000042 ; Choisir ACH-ATL-2027-000032 ; Choisir FAC-ATL-2027-000043 ; Choisir AV-ATL-2027-000004 ; Choisir AVF-ATL-2027-000002 ; Choisir TK-ATL-2027-000119 ; Choisir TK-ATL-2027-000120 ; Choisir TK-ATL-2027-000121 ; Choisir TK-ATL-2027-000122 ; Choisir TK-ATL-2027-000123 ; Choisir FAC-ATL-2027-000044 ; Choisir ACH-ATL-2027-000033 ; Choisir CHG-2027-00018 ; Choisir FAC-ATL-2027-000045 ; Atelier Colin · Tours (TOU) ; Choisir FAC-TOU-2027-000212 ; Choisir ACH-TOU-2027-000141 ; Choisir FAC-TOU-2027-000213 ; Choisir LOY-11-TOU ; Choisir FAC-TOU-2027-000214 ; Choisir ACH-TOU-2027-000142 ; Atelier Rey (REY) ; Choisir LOY-11-REY ; Choisir ACH-REY-2027-000009 ; Choisir FAC-REY-2027-000031 ; Choisir FAC-REY-2027-000032 ; Choisir FAC-REY-2027-000033 ; Choisir AV-REY-2027-000002 ; Choisir ACH-REY-2027-000010 ; Choisir FAC-REY-2027-000034 ; Studio Marchal (STU) ; Choisir FAC-STU-2027-000029 ; Choisir CHG-2027-00012 ; Choisir FAC-STU-2027-000030 ; Choisir TZ-STU-2027-000019 ; Choisir CHG-2027-00013 ; Choisir TK-VIN-2027-005201 ; Choisir TK-VIN-2027-005202 ; Choisir TK-VIN-2027-005203 ; Choisir TK-VIN-2027-005204 ; Choisir TK-VIN-2027-005205 ; Choisir TK-VIN-2027-005206 ; Choisir TK-VIN-2027-005207 ; Choisir TK-VIN-2027-005208 ; Choisir TK-VIN-2027-005209
- « Préparer le téléchargement » (comptable 570, comptable 572) → telechargements_documents
  select: Client ; Factures d’achat avec bons de rachat et contrats de dépôt, lus avec la ; Charges (pièces) celles des mois que la période touche ; À la date du Un jour, jamais dans le futur.

# societe/donnees-personnelles
- « Limiter » (societe 1032, societe 1016) → clients
  Choisir cette fiche ; Traitement illicite dont la personne refuse l’effacement
- « Anonymiser les fiches cochées » (societe 1032) → clients, demandes_personnes
  Fiche client · Camille Roux · Montreuil · Croix-de-Chavaux ; Fiche client · Camille Roux · Paris 11e · Oberkampf
- « Préparer le ZIP » (societe 1025, societe 1029) → exports_personnes
  Fiche client · Camille Roux · Montreuil · Croix-de-Chavaux · 6 documen ; Fiche client · Camille Roux · Paris 11e · Oberkampf · 2 documents

# societe/ecritures
- « Enregistrer au brouillard » (societe 726, societe 727) → ecritures, lignes_ecriture, pieces_internes, fichiers_en_controle_societe, pieces_deposees
  Intitulé
- « Ouvrir ce compte » (societe 730) → comptes
  select: Journal ; Pièce

# societe/facture-electronique
- « Déconnecter » (societe 367, societe 358) → connexions_pdp, adresses_reception_pdp, echanges_interfaces, enregistrements_fiscaux, tetes_registre_fiscal, traces_evenements
  Retapez le nom de la société

# societe/immobilisations
- « Enregistrer » (societe 811, societe 807) → immobilisations
  select: Mode
- « Enregistrer la cession » (societe 810) → immobilisations, annuites_amortissement, ecritures, lignes_ecriture, pieces_internes
  Cession Le prix se compte en produit (compte 757) et se facture avec l

# societe/impots-et-taxes
- « Noter l’échéance » (societe 673) → echeances, fichiers_en_controle_societe
  Titre

# societe/tenue-de-l-exercice
- « Choisir cette tenue » (societe 710, societe 693) → exercices
  Tenue dans PILIQI Les écritures se génèrent, se saisissent, se clôture ; Tenue hors de PILIQI PILIQI ne produit aucun FEC de cet exercice et ne
- « Recommencer » (societe 700, societe 701) → bilans_ouverture, ecritures, lignes_ecriture, immobilisations
  FEC de l’exercice précédent PILIQI en lit les soldes des classes 1 à 5
- « Valider le bilan d’ouverture » (societe 700, societe 707) → bilans_ouverture, comptes, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer
  Désignation ; Valeur d’origine (€) ; Mise en service ; Durée (années) ; Amortissements déjà faits (€)

# societe/tva
- « Donner mon accord » (societe 592, societe 610) → declarations_fiscales
  Compte courant · •••• 4821 Aucun nouveau prélèvement : la rectificativ
