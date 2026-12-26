
# acces/connexion
- « Générer de nouveaux codes » [codes_de_secours] (N, 1) : Nom
- « Me déconnecter » [sessions] (D, 1) : Votre nouveau mot de passe ; Confirmez-le

# acces/inscription
- « Recevoir le lien d’inscription » [demandes_inscription] (A, 3) : Confirmez-le

# acces/profil
- « Générer de nouveaux codes » [codes_de_secours] (N, 2) : Nom ; Adresse e-mail professionnelle ; Mot de passe actuel ; Adresse e-mail de contact (facultative)

# cabinet/conseil-et-is
- « Enregistrer le dépôt » [echeances, fichiers_en_controle_societe] (N, 1) : Code de votre application d’authentification
- « Enregistrer les notes » [travaux_conseil] (N, 1) : Chiffre d’affaires de l’exercice, ramené à douze mois, d’au plus 10 millions d’e ; Capital entièrement libéré ; Capital détenu de manière continue pour 75 % au moins par des personnes physique
- « Remettre 3 livrables » [plaquettes, attestations, documents_remis] (N, 1) : FEC 2027 Pas encore produit

# cabinet/controles
- « Clôturer l’exercice » [exercices, ecritures, lignes_ecriture, soldes_comptes_jour] (N, 1) : Code de votre application d’authentification

# cabinet/declaration
- « Enregistrer le dépôt » [echeances, fichiers_en_controle_societe] (R, 1) : Code de votre application d’authentification

# cabinet/echanges
- « Je n’ai pas ce document » [demandes_documents] (E, 1) : Joindre l’exemple « avenant-credit-bail-fourgon.pdf » ; C’est une facture papier

# cabinet/ecritures
- « Produire et remettre le FEC » [fec_generes] (N, 1) : Code de votre application d’authentification

# cabinet/foyer-fiscal
- « Noter l’échéance » [echeances_foyer] (N, 1) : select: État

# cabinet/identification-du-client
- « Donner mon accord » [vigilances_lcbft] (R, 9) : Mandat de télétransmission (EDI) sur impots.gouv ; Accès à l’espace professionnel (avis de CFE, compte fiscal) ; Mandat SEPA pour les honoraires
- « Désigner » [cabinets] (R, 1) : Faible (mois) ; Moyen (mois) ; Élevé (mois)

# cabinet/inviter-le-client
- « Envoyer l’invitation » [invitations_cabinet] (R, 1) : Revente d’articles ; Objets d’occasion ; Restauration ; Hébergement ; Chantiers ; Location ; Votre mot de passe

# cabinet/juridique
- « Noter la distribution » [distributions, lignes_distribution] (R, 1) : S. Renaud · 60 % · proposé 12 000,00 € ; M. Renaud · 40 % · proposé 8 000,00 €

# cabinet/mission
- « Je n’ai pas ce document » [demandes_documents] (N, 1) : Joindre l’exemple « avenant-credit-bail-fourgon.pdf »

# cabinet/mon-temps
- « Ajouter le temps » [temps_passes, totaux_temps_jour] (N, 1) : Date ; Durée

# cabinet/paie-et-dsn
- « Envoyer la demande » [demandes_documents] (N, 1) : Message

# cabinet/ventes-et-achats
- « Remettre à traiter » [suivis_pieces_cabinet] (E, 2) : Sélectionner TK-NTE-2027-008041 ; Sélectionner F-2027-1011 ; Sélectionner DV-NTE-2027-0031 ; Sélectionner RB-NTE-2027-0415 ; Sélectionner F-2027-0988 ; Sélectionner RB-NTE-2027-0412

# commun/cloche
- « Annuler la nomination » [affectations, autorisations_affectations] (N, 2) : Comparer avec l’année précédente

# commun/coquille-des-ecrans
- « Annuler la nomination » [affectations, autorisations_affectations] (N, 2) : Comparer avec l’année précédente

# commun/menu-du-compte
- « Annuler la nomination » [affectations, autorisations_affectations] (E, 2) : Comparer avec l’année précédente
- « Déconnexion » [sessions] (E, 2) : select: Période

# commun/recherche
- « Annuler la nomination » [affectations, autorisations_affectations] (N, 2) : Comparer avec l’année précédente

# editeur/a-traiter
- « Refuser » [gestes_a_deux] (N, 2) : Code de votre application d’authentification

# editeur/attestations
- « Signer le modèle » [modeles_attestation_editeur] (N, 2) : Code de votre application d’authentification

# editeur/connexion
- « Retirer » [cles_securite_editeur] (N, 2) : Adresse e-mail

# editeur/maintenances
- « Annuler la nomination » [affectations, autorisations_affectations] (N, 2) : Comparer avec l’année précédente

# editeur/ouvertures
- « Produire l’export » [ouvertures_editeur] (N, 2) : Numéro ; Total ; Client
- « Noter la prolongation » [ouvertures_editeur] (N, 2) : Code de votre application d’authentification

# editeur/societes
- « Préparer » [gestes_a_deux, suspensions_societe, tarifs_propres, societes, etablissements] (N, 2) : Trésorerie

# etablissement/caisse-securisee
- « Signer le volet 2 » [attestations_editeur] (E, 2) : Votre mot de passe
- « Vérifier l’intégrité » [alertes_editeur] (E, 2) : select: Code de l’événement

# etablissement/caisse
- « Ajouter un produit » [paniers_caisse] (C, 8) : Scanner ou taper une référence ; puht0 ; PU TTC ; TVA % ; puht1
- « Valider le séjour » [paniers_caisse] (C, 8) : Départ ; Mineurs ; Saisonniers employés dans la commune ; Loyer sous le seuil de la commune ; Domicilié dans la commune
- « Choisir Marron » [paniers_caisse] (N, 1) : Noir · 6 CCU-IP15-NOI 29,90 € ; Marron · 4 CCU-IP15-MAR 29,90 € ; Bleu · 3 CCU-IP15-BLE 29,90 €
- « Choisir cette déclinaison » [paniers_caisse] (N, 1) : Chercher un produit
- « Envoyer par e-mail » [envois_documents] (N, 6) : Montant TTC (€)

# etablissement/equipe-de-l-etablissement
- « Enregistrer » [affectations, autorisations_affectations] (B, ,) : Facturer : créer et émettre une facture, enregistrer un encaissement

# etablissement/factures-d-achat
- « Remplacer » [fichiers_en_controle, pieces_fournisseur, place_documents] (E, 2) : textarea: Notes ; Description du lot
- « Refuser la facture » [transmissions_pdp, evenements_transmission_pdp] (N, 9) : textarea: Précision facultative

# etablissement/factures-et-devis
- « Déposer un logo » [pieces_fiche_stock, fichiers_en_controle] (E, 7) : Dépannage, réparation ou entretien à domicile

# etablissement/factures
- « Créer » [factures, lignes_facture] (C, 8) : puht0 ; Arrivée
- « Créer le modèle » [modeles_repetes, lignes_modele_repete] (N, 6) : select: Jour du mois

# etablissement/inventaire-d-ouverture
- « Enregistrer le brouillon » [inventaires_ouverture, lignes_inventaire_ouverture] (E, 1) : Note facultatif

# etablissement/les-caisses
- « Fermer ma caisse » [clotures_caisse_personnelles] (E, 2) : Journée

# etablissement/livre-de-police
- « Présenter le livre » [presentations_livre, consultations_livre] (C, 1) : C. Guérin
- « Télécharger en CSV » [consultations_livre] (E, 1) : select: Année
- « Inscrire le rachat » [rachats, objets_rachetes, contrats_depot, livres_police, factures_achat, lignes_achat, sequences_documents, produits, mouvements_stock, totaux_stock_jour, totaux_achats_jour, totaux_pieces_jour, totaux_depots_jour, paiements, enregistrements_fiscaux, tetes_registre_fiscal, clotures_caisse_personnelles_paiements, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer, totaux_a_payer, taux_factures_achat, prix_de_vente] (E, 1) : Écran rayé ; Batterie usée ; Traces d’oxydation
- « Noter la déclaration » [fichiers_en_controle, pieces_rachat, livres_police] (E, 1) : Commissariat ou mairie

# etablissement/prix-de-vente
- « Enregistrer » [reglages_dates] (E, 5) : select: TVA

# etablissement/produits
- « Créer » [produits, prix_de_vente, sequences_documents] (E, 3) : select: TGCA (%) *
- « Joindre une pièce » [fichiers_en_controle, pieces_fiche_stock] (N, 1) : Bénéficiaire
- « Créer le modèle » [categories_produits] (N, 1) : Référence

# etablissement/relances
- « Enregistrer » [etablissements] (E, 2) : Palier 1 ; Palier 2 ; Palier 3

# etablissement/sejours-en-cours
- « Annuler la ligne » [lignes_sejour, enregistrements_fiscaux, tetes_registre_fiscal, traces_evenements] (N, 8) : Bar · 2 verres de vin · 14,00 €

# etablissement/telecharger-les-documents
- « Télécharger » [telechargements_documents] (E, 1) : Clôtures du jour (tickets Z) ; Relevé des encaissements une ligne par remboursement, en négatif, avec son mode  ; Reçues automatiquement ; Paris 11e · Oberkampf (PAR) ; Montreuil · Croix-de-Chavaux (MTR) ; Vincennes · Château (VIN) ; Relevé des encaissements ; Situations de chantier ; Retenues de garantie ; Reversements de la taxe de séjour ; Mouvements des dépôts de garantie ; Atelier Lemoine · Lyon 3e (ATL) ; Atelier Colin · Tours (TOU) ; Atelier Rey (REY) ; Studio Marchal (STU)
- « Préparer le téléchargement » [telechargements_documents] (R, 1) : select: Client

# societe/abonnement
- « Confirmer » [rib_fournisseurs] (E, 2) : select: Période
- « Annuler la nomination » [affectations, autorisations_affectations] (E, 2) : Comparer avec l’année précédente
- « Revenir au paiement chaque mois » [reglages_abonnement] (N, 2) : Code de votre application d’authentification
- « Confirmer la résiliation » [abonnements] (N, 2) : Plus tôt, au jour de votre choix : 31/12/2027 Aujourd’hui ou plus tard ; les jou

# societe/assistance
- « Ouvrir l’accès » [ouvertures_editeur] (N, 2) : Code de votre application d’authentification

# societe/banque
- « Affecter » [operations_bancaires, comptes_bancaires_societe, paiements, versements_prestataire, factures_achat, totaux_a_payer, lettrages, lignes_lettrage, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer] (E, 2) : select: ?
- « Partager » [autorisations_cabinet] (N, 1) : Code de votre application d’authentification

# societe/cabinet-comptable
- « Envoyer un nouveau lien » [users] (E, 1) : Paiements : voir ; Avoirs : voir ; Factures d’achat : voir ; Avoirs fournisseur : voir ; Justificatifs déposés ; Factures électroniques ; Juridique
- « Enregistrer » [autorisations_cabinet, etablissements_cabinet, liens_cabinet, enregistrements_fiscaux, tetes_registre_fiscal, traces_evenements, exercices, telechargements_documents] (E, 1) : Paie
- « Refuser l’invitation » [invitations_cabinet] (N, 1) : Votre mot de passe ; Confirmez-le ; TVA en temps réel · 8,00 € HT La page « TVA » : la TVA de chaque mois estimée, l ; Charges · 8,00 € HT Chaque charge avec sa pièce et sa TVA déductible, notes de f ; Stockage · 5,00 € HT La place des documents déposés sans limite.
- « Envoyer l’invitation » [] (E, 1) : Adresse e-mail de votre expert-comptable

# societe/charges
- « Ajouter un type » [types_de_charge_de_la_societe] (C, 1) : select: Période ; select: Vue ; select: Établissement ; select: Mois
- « Remplacer » [vehicules_personnels, fichiers_en_controle_societe] (N, 1) : Adresse e-mail de contact (facultative)

# societe/cloture-de-l-exercice
- « Clôturer l’exercice » [exercices, ecritures, lignes_ecriture, soldes_comptes_jour] (N, 1) : Code de votre application d’authentification

# societe/comptes
- « Créer l’administrateur » [users, affectations, autorisations_affectations, autorisations_societe] (N, 9) : Paris 11e · Oberkampf ; Vincennes · Château

# societe/credit-de-tva-et-prorata
- « Noter la décision » [remboursements_credit_tva, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer, fichiers_en_controle_societe, declarations_fiscales] (N, 1) : Versée ; Code de votre application d’authentification

# societe/declaration-ca3
- « Poser une question » [declarations_fiscales] (N, 1) : Code de votre application d’authentification

# societe/ecritures
- « Enregistrer au brouillard » [ecritures, lignes_ecriture, pieces_internes, fichiers_en_controle_societe, pieces_deposees] (F, 1) : Intitulé
- « Ouvrir ce compte » [comptes] (N, 1) : select: Journal ; Pièce

# societe/etablissements
- « Changer de SIRET » [etablissements, sirets_etablissements, verifications_societe, echanges_interfaces, adresses_reception_pdp, enregistrements_fiscaux, tetes_registre_fiscal, traces_evenements] (A, ,) : Pays *

# societe/facture-electronique
- « Déconnecter » [connexions_pdp, adresses_reception_pdp, echanges_interfaces, enregistrements_fiscaux, tetes_registre_fiscal, traces_evenements] (N, 9) : Votre mot de passe

# societe/fichier-des-ecritures
- « Produire le FEC » [fec_generes] (N, 1) : Code de votre application d’authentification

# societe/fournisseurs
- « Archiver » [fournisseurs] (C, 2) : select: Par page

# societe/guichet-unique-oss
- « Noter le paiement » [paiements_oss] (N, 7) : Code de votre application d’authentification

# societe/identite
- « Déposer l’attestation » [attestations_assurance, attestations_assurance_etablissements, fichiers_en_controle_societe] (N, 8) : Rennes · Rénovation ; Brest · Rénovation

# societe/immobilisations
- « Enregistrer » [immobilisations] (N, 1) : select: Mode

# societe/impots-et-taxes
- « Enregistrer le dépôt » [echeances, fichiers_en_controle_societe] (N, 1) : select: ? ; Code de votre application d’authentification
- « Noter l’échéance » [echeances, fichiers_en_controle_societe] (E, 1) : Titre

# societe/integrations
- « Annuler la nomination » [affectations, autorisations_affectations] (E, 2) : Comparer avec l’année précédente

# societe/parametres-fiscaux
- « Enregistrer la sortie » [regimes_tva_societe, enregistrements_fiscaux, tetes_registre_fiscal, traces_evenements] (N, 3) : Sortie le
- « Confirmer la date » [societes, enregistrements_fiscaux, tetes_registre_fiscal, traces_evenements, exercices] (E, 3) : Option pour les débits

# societe/stock-et-occasions
- « Mettre en atelier » [produits] (E, 1) : select: Mois
- « Présenter le livre » [presentations_livre, consultations_livre] (E, 1) : A. Morin ; B. Lemaire ; S. Petit

# societe/tableau-de-bord
- « Annuler la nomination » [affectations, autorisations_affectations] (E, 1) : Comparer avec l’année précédente

# societe/tenue-de-l-exercice
- « Choisir cette tenue » [exercices] (C, 1) : Code de votre application d’authentification
- « Recommencer » [bilans_ouverture, ecritures, lignes_ecriture, immobilisations] (N, 1) : select: Ranger sur
- « Valider le bilan d’ouverture » [bilans_ouverture, comptes, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer] (N, 1) : Amortissements déjà faits (€)

# societe/tva
- « Donner mon accord » [declarations_fiscales] (E, 1) : Code de votre application d’authentification
