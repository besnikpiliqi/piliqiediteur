
# cabinet/controles

## « Viser au niveau 1 » (comptable 292, comptable 287, comptable 298)
fait : Le collaborateur comptable vise la feuille maîtresse, figée dans une version.
tables : visas_revision, revisions_cycle
champs : textarea: Conclusion du cycle

## « Enregistrer la justification » (comptable 292, comptable 298, comptable 293)
fait : Enregistre la justification d’une ligne de la feuille, avec ses pièces jointes.
tables : feuilles_travail, pieces_dossier, place_documents
champs : textarea: Justification ; champ: Pièces jointes (facultatif) ; case: État de rapprochement arrêté · État au 30/11/2027, écart 0,00 € ; case: Balance âgée du 03/12/2027 ; case: Contrôle · Opérations bancaires à affecter

## « Rouvrir la feuille » (comptable 294, comptable 299, comptable 295)
fait : Rouvre la feuille visée, avec un motif écrit : ses visas cessent de compter.
tables : visas_revision
champs : textarea: Motif (exigé)

## « Enregistrer la conclusion » (comptable 292, comptable 287, comptable 298)
fait : Enregistre la conclusion de la feuille maîtresse.
tables : revisions_cycle
champs : textarea: Conclusion du cycle

## « Fixer le seuil » (comptable 303, comptable 303, comptable 302)
fait : Fixe le seuil de signification de l’exercice, avec sa base et son calcul.
tables : feuilles_travail
champs : champ: Montant retenu (en euros et centimes) ; textarea: Motif (exigé si le montant diffère de la proposition) ; textarea: Motif (exigé : le montant diffère de la proposition)

## « Viser la révision au niveau 3 » (comptable 309, comptable 310, comptable 311)
fait : Le signataire vise toute la révision, avec sa note de synthèse.
tables : visas_revision
champs : textarea: Note de synthèse (exigée)

## « Faite » (comptable 292, comptable 287, comptable 298)
fait : Marque une diligence « Faite ».
tables : feuilles_travail
champs : textarea: Conclusion du cycle

## « Sans objet » (comptable 292, comptable 287, comptable 298)
fait : Marque une diligence « Sans objet », avec un motif.
tables : feuilles_travail
champs : textarea: Conclusion du cycle

## « Expliquer » (comptable 292, comptable 287, comptable 298)
fait : Enregistre l’explication d’un contrôle en anomalie.
tables : controles_revision
champs : textarea: Conclusion du cycle

## « Ajouter le travail » (comptable 280)
fait : Ajoute un travail d’inventaire que PILIQI ne propose pas, avec son écriture au brouillard.
tables : travaux_inventaire, ecritures, lignes_ecriture
champs : champ: Travail ; champ: Date de l’écriture ; champ: Compte ; champ: Libellé ; champ: Débit ; champ: Crédit

# cabinet/declaration

## « Enregistrer le dépôt » (comptable 250)
fait : Note le dépôt de la 2035 fait hors de PILIQI : l’échéance passe « faite ».
tables : echeances, fichiers_en_controle_societe
champs : champ: Nature ; champ: Date du dépôt

## « Préparer la nouvelle déclaration » (comptable 251)
fait : Dans la fenêtre « Corriger la déclaration », prépare la CA3 qui remplace ou rectifie celle déposée, à renvoyer pour accord.
tables : declarations_fiscales, valeurs_declaration
champs : case: Remplacer le dépôt Un nouveau dépôt remplace le précédent jusqu’au 18/12/2027 en ; case: Déposer une rectificative Toute la période se redépose, marquée « Rectificative 

# cabinet/paie-et-dsn

## « Noter le dépôt » (comptable 335, comptable 334)
fait : Note le dépôt de la DSN, avec sa date et son compte rendu.
tables : dsn_societe, pieces_paie, fichiers_en_controle_societe
champs : champ: Mois ; champ: Établissement employeur ; champ: Date du dépôt ; champ: Compte rendu (pièce jointe) ; champ: État

## « Envoyer la demande » (comptable 336)
fait : Demande à la société les variables du mois par un échange « Paie ».
tables : demandes_documents
champs : champ: Date limite de réponse ; champ: Message

## « Déposer » (comptable 329, comptable 330)
fait : Dépose les pièces de paie du mois d’un établissement, avec les montants de chaque salarié.
tables : pieces_paie, lignes_paie_mois, totaux_paie_mois, dsn_societe, fichiers_en_controle_societe
champs : champ: Établissement employeur ; champ: Mois ; champ: Bulletins de paie (PDF) ; champ: Journal de paie (PDF) ; champ: Fichier de la DSN ; champ: Compte rendu de la DSN ; champ: Cotisations patronales du mois (€)

## « Déposer en remplaçant le précédent » (comptable 331, comptable 320)
fait : Dépose des pièces de paie à la place de celles du mois.
tables : pieces_paie, lignes_paie_mois, totaux_paie_mois, dsn_societe, fichiers_en_controle_societe
champs : champ: Établissement employeur ; champ: Mois ; champ: Bulletins de paie (PDF) ; champ: Journal de paie (PDF) ; champ: Fichier de la DSN ; champ: Compte rendu de la DSN ; champ: Cotisations patronales du mois (€)

## « Noter le rejet » (comptable 333)
fait : Note le rejet de la DSN avec son motif : elle revient « à déposer ».
tables : dsn_societe
champs : champ: Mois ; champ: Établissement employeur ; champ: Date du dépôt ; champ: Compte rendu (pièce jointe) ; champ: État ; champ: Motif du rejet

# cabinet/pieces

## « Classer sans écriture » (comptable 77, comptable 78, comptable 75)
fait : Classe la pièce sans écriture, avec un motif écrit.
tables : pieces_deposees, transmissions_pdp
champs : textarea: Motif *

## « Joindre la pièce » (comptable 77, comptable 78)
fait : Joint la pièce à l’écriture ou à l’opération de banque choisie.
tables : ecritures, operations_bancaires, pieces_deposees
champs : case: Écriture du 29/11/2027 · Honoraires juridiques : contrat de dépôt-vente ; case: Écriture du 26/11/2027 · Régularisation du loyer de novembre ; case: Opération du 01/12/2027 · PRLV SEPA LAMBERT AVOCATS ; case: Opération du 26/11/2027 · CB FOURNITURES BUREAU NANTES ; case: Opération du 18/11/2027 · VIR SEPA LOYER NOVEMBRE

# cabinet/ventes-et-achats

## « Remettre à traiter » (comptable 121, comptable 102, comptable 104)
fait : Remet la pièce « À traiter », avec son motif.
tables : suivis_pieces_cabinet
champs : select: Motif de la question ; champ: Votre question ; case: Sélectionner TK-NTE-2027-008041 ; case: Sélectionner F-2027-1011 ; case: Sélectionner DV-NTE-2027-0031 ; case: Sélectionner RB-NTE-2027-0415 ; case: Sélectionner F-2027-0988 ; case: Sélectionner RB-NTE-2027-0412

## « Marquer traitée » (comptable 121, comptable 103, comptable 105)
fait : Marque la pièce « Traitée ».
tables : suivis_pieces_cabinet
champs : select: Motif de la question ; champ: Votre question

## « Marquer traitées » (comptable 104, comptable 108, comptable 110)
fait : Marque « Traitées » les pièces choisies.
tables : suivis_pieces_cabinet
champs : case: Sélectionner TK-NTE-2027-008041 ; case: Sélectionner F-2027-1011 ; case: Sélectionner DV-NTE-2027-0031 ; case: Sélectionner RB-NTE-2027-0415 ; case: Sélectionner F-2027-0988 ; case: Sélectionner RB-NTE-2027-0412

## « Envoyer la question » (comptable 110, comptable 111, comptable 112)
fait : Pose au client la question sur la pièce ou les pièces choisies, qui passent « Question ».
tables : questions_pieces, suivis_pieces_cabinet
champs : textarea: Votre question *

# commun/fichiers-recus-et-place

## « Joindre la facture » (connexion 162, connexion 162)
fait : Fenêtre de la page de l’achat : joint la facture, recopie son numéro, sa date et ses montants, corrige le coût et compte sa place ; sans place, rien ne s’enregistre (action de `etablissement/factures-d-achat`).
tables : factures_achat, lignes_achat, taux_factures_achat, pieces_fournisseur, mouvements_stock, produits, totaux_stock_jour, totaux_achats_jour, totaux_a_payer, totaux_pieces_jour, place_documents, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer
champs : champ: N° de la facture du fournisseur ; champ: Date de la facture du fournisseur ; champ: Échéance ; champ: Total HT de la facture ; champ: Total TVA de la facture

# editeur/societes

## « Préparer » (editeur 65, editeur 66, editeur 69)
fait : Prépare la mise en demeure, la suspension d’une société ou d’un établissement, sa levée, ou un forfait propre ; à l’approbation d’un second opérateur, le geste s’écrit.
tables : gestes_a_deux, suspensions_societe, tarifs_propres, societes, etablissements
champs : case: Sans préavis. Réservé à la sécurité, à une décision d’une autorité qui l’ordonne ; case: TVA en temps réel ; case: Charges ; case: Chiffres clés ; case: Trésorerie ; case: Stockage ; case: Devis en ligne ; case: Comptabilité ; case: Votre comptable

# etablissement/avoirs

## « Noter le remboursement » (etablissement 472, etablissement 473, etablissement 474)
fait : Note le remboursement du crédit de l’avoir, dans le mode choisi, avec son reçu quand il est noté après l’avoir.
tables : paiements, recus_paiement, lignes_recu_paiement, sequences_documents, enregistrements_fiscaux, tetes_registre_fiscal, totaux_avoirs_ouverts, totaux_encaissements_jour, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer, totaux_pieces_jour, clotures_caisse_personnelles_paiements, avoirs, totaux_ventes_taux_jour, repartitions_encaissements, totaux_micro_jour
champs : champ: Montant (€) ; select: Mode ; champ: Date du remboursement ; champ: Référence facultatif ; case: Accord exprès du client pour un autre moyen Demandée pour une rétractation ou un

## « Émettre l’avoir » (etablissement 460, etablissement 461, etablissement 462)
fait : Émet l’avoir, impute son crédit sur ce qui reste dû, remet en stock ce qui revient et note le remboursement quand il est choisi.
tables : avoirs, lignes_avoir, sequences_documents, enregistrements_fiscaux, tetes_registre_fiscal, totaux_avoirs_ouverts, paiement_allocations, totaux_ventes_jour, totaux_ventes_taux_jour, totaux_clients_jour, totaux_produits_jour, totaux_a_encaisser, totaux_micro_jour, totaux_ventes_union_mois, repartitions_encaissements, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer, transmissions_pdp, mouvements_stock, produits, totaux_stock_jour, paiements, totaux_pieces_jour, totaux_depots_jour, clotures_caisse_personnelles_paiements, factures, totaux_encaissements_jour, liens_paiement, periodes_taxe_sejour, avoirs_fournisseur, lignes_avoir_fournisseur, taux_factures_achat, contrats_depot, totaux_achats_jour
champs : champ: Numéro du ticket ou de la facture Le numéro imprimé sur le ticket ou la facture, ; champ: Quantité à créditer ; select: Pour le crédit qui reste au client Avoir : le crédit s’impute sur les autres fac ; select: Motif de l’avoir * ; champ: Montant à créditer ; select: Mode du remboursement ; champ: Référence Facultative : PILIQI ne fait aucune opération de banque et note seulem ; textarea: Précisez le motif * Remplacement offert après une erreur d’étiquette.

# etablissement/inventaire-d-ouverture

## « Enregistrer le brouillon » (etablissement 998, etablissement 1010, etablissement 1012)
fait : Enregistre l’inventaire en brouillon avec ses lignes.
tables : inventaires_ouverture, lignes_inventaire_ouverture
champs : champ: Numéro ; champ: Date du comptage ; champ: Note facultatif ; champ: Quantité de Câble USB-C 1 m ; champ: Taux de TVA déduite à l’achat ; champ: Quantité de Chargeur USB-C 20 W ; champ: Quantité de Écouteurs Bluetooth ; champ: Quantité de Smartphone Galaxy A15 128 Go ; champ: Nom du produit ; select: Catégorie ; select: Unité ; champ: Quantité

## « Valider l’inventaire » (etablissement 998, etablissement 1010, etablissement 1012)
fait : Confirmé, numérote l’inventaire, crée ses produits et entre leur stock au coût saisi.
tables : inventaires_ouverture, lignes_inventaire_ouverture, produits, prix_de_vente, mouvements_stock, totaux_stock_jour, sequences_documents
champs : champ: Numéro ; champ: Date du comptage ; champ: Note facultatif ; champ: Quantité de Câble USB-C 1 m ; champ: Taux de TVA déduite à l’achat ; champ: Quantité de Chargeur USB-C 20 W ; champ: Quantité de Écouteurs Bluetooth ; champ: Quantité de Smartphone Galaxy A15 128 Go ; champ: Nom du produit ; select: Catégorie ; select: Unité ; champ: Quantité

## « Supprimer le brouillon » (etablissement 998, etablissement 1010, etablissement 1012)
fait : Confirmé, supprime le brouillon et ses lignes.
tables : inventaires_ouverture, lignes_inventaire_ouverture
champs : champ: Numéro ; champ: Date du comptage ; champ: Note facultatif ; champ: Quantité de Câble USB-C 1 m ; champ: Taux de TVA déduite à l’achat ; champ: Quantité de Chargeur USB-C 20 W ; champ: Quantité de Écouteurs Bluetooth ; champ: Quantité de Smartphone Galaxy A15 128 Go ; champ: Nom du produit ; select: Catégorie ; select: Unité ; champ: Quantité

# etablissement/les-caisses

## « Fermer ma caisse » (etablissement 508, etablissement 509, etablissement 510)
fait : Confirmé, ferme sa caisse et fige les montants de son relevé.
tables : clotures_caisse_personnelles
champs : champ: Journée

## « Fermer la caisse d’un vendeur » (etablissement 508, etablissement 510, etablissement 511)
fait : Confirmé, ferme la caisse d’un vendeur et fige les montants de son relevé.
tables : clotures_caisse_personnelles
champs : champ: Journée

## « Enregistrer le comptage » (etablissement 506, etablissement 507)
fait : Ferme la caisse avec les espèces comptées, la note et l’écart, inscrits au journal des événements.
tables : clotures_caisse_personnelles, enregistrements_fiscaux, tetes_registre_fiscal, traces_evenements
champs : champ: Espèces comptées (€) ; champ: Note facultatif

## « Fermer sans compter » (etablissement 506, etablissement 507)
fait : Ferme la caisse sans comptage des espèces.
tables : clotures_caisse_personnelles
champs : champ: Espèces comptées (€) ; champ: Note facultatif

# etablissement/livre-de-police

## « Présenter le livre » (etablissement 1057, etablissement 1058, etablissement 1097)
fait : Produit le PDF du livre pour la période choisie et inscrit la présentation.
tables : presentations_livre, consultations_livre
champs : case: C. Guérin

## « Télécharger en CSV » (etablissement 1087)
fait : Télécharge les lignes et inscrit la consultation.
tables : consultations_livre
champs : select: Année

## « Télécharger en PDF » (etablissement 1087)
fait : Télécharge les lignes et inscrit la consultation.
tables : consultations_livre
champs : select: Année

## « Inscrire le rachat » (etablissement 1088, etablissement 1089, etablissement 1090)
fait : Inscrit la ligne et ses objets, crée leurs produits d’occasion et, pour un particulier, la facture d’achat ; le paiement noté s’inscrit.
tables : rachats, objets_rachetes, contrats_depot, livres_police, factures_achat, lignes_achat, sequences_documents, produits, mouvements_stock, totaux_stock_jour, totaux_achats_jour, totaux_pieces_jour, totaux_depots_jour, paiements, enregistrements_fiscaux, tetes_registre_fiscal, clotures_caisse_personnelles_paiements, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer, totaux_a_payer, taux_factures_achat, prix_de_vente
champs : case: Achat ; case: Reprise sur une vente ; case: Échange ; case: Don ; case: Dépôt ; case: Particulier ; case: Professionnel ; champ: Nom ; champ: Prénoms ; champ: Domicile ; select: Nature ; champ: Numéro ; champ: Délivrée le ; champ: Par ; case: La personne qui vend est majeure, ou mineure émancipée ; champ: Nature et description ; champ: IMEI ou numéro de série · facultatif (hors service) ; champ: Estimation de la valeur vénale (€) ; case: Comme neuf ; case: Très bon état ; case: Bon état ; case: État correct ; case: Hors service ; case: Écran rayé ; case: Écran cassé ; case: Dos cassé ; case: Batterie usée ; case: Traces d’oxydation ; champ: Précisions sur l’état ; champ: Ajouter des photos de l’objet ; champ: Provenance déclarée par le vendeur ; champ: Prix de vente convenu TTC (€) ; champ: Prix minimum (€) facultatif Jusqu’où l’établissement peut baisser le prix. ; case: En pourcentage du prix de vente ; case: En montant ; champ: Pourcentage (%) ; champ: Somme due au prix convenu Calculée une fois, à la vente, au centime le plus proc ; champ: Durée du dépôt (jours) ; champ: Fin du dépôt ; case: Rendre l’objet ; case: Baisser le prix de [x] % ; case: L’objet revient à l’établissement ; champ: Estimation de la valeur vénale (€) Indiquez une estimation de la valeur de l’obj ; champ: Sa part du prix (€) ; champ: Prix de revente prévu (€) facultatif ; case: Achat pour la matière ; champ: Mesure de protection (code du patrimoine) facultatif ; champ: Prix d’achat (€) ; select: Mode de règlement Au-delà de 1 000 €, tout le prix se paie par virement ou chèqu ; case: Le vendeur a signé le bon de rachat ; champ: Bon de rachat signé : photo ou PDF ; case: Neuf, jamais utilisé ; select: Matière ; champ: Poids (g) ; champ: Titre (‰) facultatif ; champ: Nom du père, de la mère ou du tuteur ; champ: Qualité ; select: Nature de sa pièce d’identité ; select: Vente à régler ; champ: Prix de reprise convenu (€) ; champ: Estimation de la valeur de l’objet (€)

## « Ajouter la mention » (etablissement 1086)
fait : Ajoute sous la ligne une mention datée : complément, numéro, bon signé ou pièce de correction du prix ou de l’objet.
tables : mentions_rachat, livres_police, produits, mouvements_stock, totaux_stock_jour, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer, totaux_achats_jour
champs : case: Correction du prix ; case: Correction de l’objet ; case: Bon signé joint ; case: Numéro de série ; case: Autre ; champ: Prix payé à la personne (€) ; champ: Prix corrigé (€) ; champ: Motif de la correction

## « Noter la déclaration » (etablissement 1082)
fait : Note la déclaration du déménagement et joint son récépissé.
tables : fichiers_en_controle, pieces_rachat, livres_police
champs : select: Lieu de la déclaration ; champ: Date de la déclaration ; champ: Commissariat ou mairie ; champ: N° du récépissé

## « Joindre le récépissé » (etablissement 1088, etablissement 1089, etablissement 1076)
fait : Joint le fichier du récépissé à la déclaration préalable de la société.
tables : declarations_prealables, fichiers_en_controle_societe
champs : case: C. Guérin

## « Changer » (etablissement 1088, etablissement 1089, etablissement 1076)
fait : Saisit un nouveau récépissé, l’ancien restant dans l’historique.
tables : declarations_prealables, fichiers_en_controle_societe
champs : case: C. Guérin

## « Modifier » (etablissement 1088, etablissement 1089, etablissement 1076)
fait : Note l’ancien livre papier, une seule fois, avec sa clôture et le lieu où il est rangé.
tables : livres_police
champs : case: C. Guérin

## « Rendre l’objet » (etablissement 1060, etablissement 1059, etablissement 1061)
fait : Confirmé, numérote la restitution, inscrit la mention et sort l’objet du stock.
tables : contrats_depot, mentions_rachat, livres_police, sequences_documents, mouvements_stock, produits, totaux_depots_jour
champs : champ: Date de la restitution ; champ: Objet rendu

## « Noter le règlement » (etablissement 1064, etablissement 1065)
fait : Note le paiement de la somme due au déposant ; en espèces, il sort de la caisse ouverte.
tables : paiements, contrats_depot, mentions_rachat, livres_police, totaux_depots_jour, totaux_pieces_jour, enregistrements_fiscaux, tetes_registre_fiscal, clotures_caisse_personnelles_paiements, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer
champs : champ: Montant payé (€) Au plus 105,00 € : la somme due. ; select: Mode de règlement ; champ: Date du règlement ; champ: Référence ; champ: Montant payé (€) Le règlement ne peut pas dépasser la somme due : 105,00 €.

## « Prolonger le dépôt » (etablissement 1063)
fait : Ajoute la mention de la nouvelle date de fin ou du nouveau prix.
tables : mentions_rachat, contrats_depot, livres_police, produits, prix_de_vente
champs : champ: Nouvelle date de fin ; champ: Nouveau prix de vente convenu (€) Pas au-dessous du prix minimum du contrat, s’i

## « Contre-passer le règlement » (etablissement 1060, etablissement 1059, etablissement 1061)
fait : Corrige un règlement noté par erreur, par une contre-passation liée, avec son motif : la somme redevient due.
tables : paiements, contrats_depot, mentions_rachat, livres_police, totaux_depots_jour, totaux_pieces_jour, enregistrements_fiscaux, tetes_registre_fiscal, traces_evenements, clotures_caisse_personnelles_paiements, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer
champs : textarea: Motif (obligatoire) Règlement noté par erreur : le déposant n’a pas été payé.

# etablissement/paiement-en-ligne

## « Continuer vers Stripe » (etablissement 449)
fait : Garde l’accord sur la commission et ouvre chez Stripe la connexion du compte de l’établissement.
tables : connexions_stripe_en_cours
champs : case: J’accepte que Stripe retienne pour PILIQI, sur chaque paiement réussi par un lie

# etablissement/prix-de-vente

## « Enregistrer » (etablissement 1159, etablissement 1160, etablissement 1161)
fait : Enregistre le barème, ses paliers avec leurs mots-clés, l’arrondi et la remise de fidélité, à compter de leur date.
tables : reglages_dates
champs : case: Calculer automatiquement le prix de vente ; champ: Prix d’achat HT inférieur à, ligne 1 ; champ: Bénéfice ajouté, ligne 1 ; champ: Mots-clés, ligne 1 ; champ: Prix d’achat HT inférieur à, ligne 2 ; champ: Bénéfice ajouté, ligne 2 ; champ: Mots-clés, ligne 2 ; champ: Prix d’achat HT inférieur à, ligne 3 ; champ: Bénéfice ajouté, ligne 3 ; champ: Mots-clés, ligne 3 ; champ: Prix d’achat HT inférieur à, ligne 4 ; champ: Bénéfice ajouté, ligne 4 ; champ: Mots-clés, ligne 4 ; champ: Prix d’achat HT inférieur à, ligne 5 ; champ: Bénéfice ajouté, ligne 5 ; champ: Mots-clés, ligne 5 ; champ: Prix d’achat HT inférieur à, ligne 6 ; champ: Bénéfice ajouté, ligne 6 ; champ: Mots-clés, ligne 6 ; champ: Prix d’achat HT inférieur à, ligne 7 ; champ: Bénéfice ajouté, ligne 7 ; champ: Mots-clés, ligne 7 ; champ: Prix d’achat HT inférieur à, ligne 8 ; champ: Bénéfice ajouté, ligne 8 ; champ: Mots-clés, ligne 8 ; champ: Prix d’achat HT inférieur à, ligne 9 ; champ: Bénéfice ajouté, ligne 9 ; champ: Mots-clés, ligne 9 ; champ: Bénéfice au-delà de la dernière ligne ; case: Arrondir le prix de vente ; case: Un prix en 9 77,60 € 79 € 74,00 € 69 € 134,40 € 129 € ; case: L’euro le plus proche 18,40 € 18 € 18,50 € 19 € 24,60 € 25 € ; case: Le multiple de 5 € le plus proche 11,00 € 10 € 12,50 € 15 € 23,00 € 25 € ; champ: Nom du produit ; champ: Prix d’achat HT € ; select: TVA ; champ: Seuil € HT ; champ: Remise %

# etablissement/relances

## « Enregistrer » (etablissement 1173, etablissement 1165, etablissement 1163)
fait : Enregistre les relances automatiques, leurs délais, leurs textes et la relance des particuliers.
tables : etablissements
champs : case: Relancer automatiquement les factures impayées ; case: Relancer aussi les particuliers ; champ: Palier 1 ; champ: Palier 2 ; champ: Palier 3 ; textarea: Relance 1 · 7 jours après l’échéance Bonjour, la facture n° [numéro] du [date],  ; textarea: Après un chèque rejeté Bonjour, votre chèque n° [numéro] a été rejeté le [date]  ; textarea: Client « Entité publique » Bonjour, la facture n° [numéro] reste à régler : rest ; textarea: Relance 2 · 15 jours après l’échéance Bonjour, malgré notre premier message, la  ; textarea: Relance 3 · 30 jours après l’échéance Bonjour, la facture n° [numéro] reste impa

# etablissement/retenues-a-encaisser

## « Enregistrer l’encaissement » (etablissement 586, etablissement 587)
fait : Dans la fenêtre d’« Encaisser », enregistre l’encaissement de la retenue, avec son reçu.
tables : paiements, paiement_allocations, recus_paiement, lignes_recu_paiement, sequences_documents, enregistrements_fiscaux, tetes_registre_fiscal, totaux_encaissements_jour, totaux_a_encaisser, repartitions_encaissements, totaux_micro_jour, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer, liens_paiement, totaux_pieces_jour, clotures_caisse_personnelles_paiements, factures, totaux_ventes_taux_jour, chantiers
champs : case: Client M. et Mme Guéguen ; case: Consignataire Seulement si la retenue est consignée ; champ: Date de l’encaissement ; select: Mode de paiement ; case: Client SARL Bati Ouest ; case: Consignataire Étude notariale Prigent, Rennes

# societe/banque

## « Affecter » (societe 769, societe 769, societe 770)
fait : Affecte l’opération à ses parts (facture, charge, achat, CA3, versement, remboursement), avec son écriture et son lettrage.
tables : operations_bancaires, comptes_bancaires_societe, paiements, versements_prestataire, factures_achat, totaux_a_payer, lettrages, lignes_lettrage, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer
champs : champ: ? ; select: ? ; champ: Choisir un versement ; textarea: Motif de la mise en attente ; textarea: Explication de l’écart (obligatoire)

## « Contre-passer l’affectation » (societe 769, societe 770, societe 771)
fait : Défait l’affectation : extourne son écriture, annule le lettrage et le paiement noté qu’elle confirmait.
tables : operations_bancaires, paiements, versements_prestataire, factures_achat, totaux_a_payer, lettrages, lignes_lettrage, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer
champs : champ: Motif ; textarea: Explication de l’écart (obligatoire)

## « Mettre en attente » (societe 769, societe 795)
fait : Met l’opération au compte d’attente `4711`, avec un motif écrit.
tables : operations_bancaires, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer
champs : champ: ? ; textarea: Motif de la mise en attente

## « Importer » (societe 777, societe 778, societe 780)
fait : Enregistre le relevé et ses opérations, une fois le fichier contrôlé ; un relevé déjà importé est refusé.
tables : comptes_bancaires_societe, releves_bancaires, operations_bancaires, fichiers_en_controle_societe
champs : select: Compte

## « Arrêter l’état au 02/12 » (societe 782)
fait : Arrête l’état de rapprochement à la date de fin du relevé, avec son écart expliqué et le nom de qui l’arrête.
tables : rapprochements_bancaires
champs : textarea: Explication de l’écart (obligatoire)

# societe/facture-electronique

## « Importer en charge » (societe 391)
fait : Confirmé, crée la charge « à valider » depuis la facture reçue, jointe comme pièce, qui passe « Importée en charge ».
tables : charges, lignes_de_charge, pieces_de_charge, transmissions_pdp, evenements_transmission_pdp
champs : select: Type de la charge

## « Déconnecter » (societe 367, societe 358, societe 359)
fait : Par le propriétaire seul, le nom de la société retapé et le mot de passe redemandé, déconnecte la société de la plateforme agréée : PILIQI n’envoie plus rien par elle.
tables : connexions_pdp, adresses_reception_pdp, echanges_interfaces, enregistrements_fiscaux, tetes_registre_fiscal, traces_evenements
champs : champ: Retapez le nom de la société

## « Ajouter le code » (societe 367)
fait : Ajoute un code de routage à l’adresse d’un établissement dans l’annuaire.
tables : adresses_reception_pdp, echanges_interfaces, enregistrements_fiscaux, tetes_registre_fiscal, traces_evenements
champs : champ: Établissement ; champ: Code de routage

## « Déclarer » (societe 370)
fait : Enregistre la taille de l’entreprise, datée, qui fixe la date de l’obligation d’émettre.
tables : regimes_tva_societe
champs : select: Taille de l’entreprise

## « Attribuer » (societe 373)
fait : Confirmé, attribue la facture reçue à l’établissement choisi.
tables : transmissions_pdp, evenements_transmission_pdp, enregistrements_fiscaux, tetes_registre_fiscal, traces_evenements
champs : select: Attribuer à l’établissement

# societe/grand-livre-et-balance

## « Désigner » (societe 747)
fait : Désigne la subdivision qui reçoit, à partir d’une date, les écritures générées d’un compte de PILIQI.
tables : designations_comptes, comptes
champs : select: Subdivision ; champ: À partir du

## « Ouvrir ce compte » (societe 748)
fait : Ouvre une subdivision du plan de la société, sous son compte parent.
tables : comptes
champs : champ: Numéro ; champ: Intitulé

# societe/impots-et-taxes

## « Enregistrer le dépôt » (societe 670)
fait : Note sur l’échéance le dépôt fait hors de PILIQI, avec son accusé : elle devient « faite ».
tables : echeances, fichiers_en_controle_societe
champs : select: ? ; champ: Date du dépôt

## « Noter l’échéance » (societe 673)
fait : Ajoute, avec la double authentification, une échéance suivie par la société, avec son titre, sa date, son montant s’il est connu et sa pièce.
tables : echeances, fichiers_en_controle_societe
champs : champ: Titre ; champ: Date ; champ: Montant facultatif

# societe/tva

## « Donner mon accord » (societe 592, societe 610)
fait : La fenêtre, avec la double authentification, donne l’accord du propriétaire sur la CA3 préparée, avec le compte et le montant de chaque télérèglement.
tables : declarations_fiscales
champs : case: Compte courant · •••• 4821 Aucun nouveau prélèvement : la rectificative baisse l

## « Poser une question » (societe 592, societe 610)
fait : La fenêtre pose au comptable une question à la place de l’accord, avec la double authentification.
tables : declarations_fiscales
champs : case: Compte courant · •••• 4821 Aucun nouveau prélèvement : la rectificative baisse l

## « Enregistrer la correction » (comptable 246)
fait : Corrige le crédit de TVA de départ, avec un motif.
tables : credits_de_tva
champs : champ: Déclaration ; champ: Solde de la déclaration (€) ; textarea: Motif de la correction

## « Enregistrer la note » (comptable 245)
fait : Note la CA3 déposée hors de PILIQI et passe son écriture de liquidation.
tables : declarations_fiscales, valeurs_declaration, remboursements_credit_tva, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer, fichiers_en_controle_societe
champs : champ: Période ; champ: Date du dépôt ; champ: Remboursement demandé (ligne 26) ; champ: Crédit à reporter (ligne 27) ; champ: TVA nette due (ligne 28)


=== COLONNES DES TABLES ===
adresses_reception_pdp : une adresse de l'annuaire de la facture électronique qui mène à un établissement : son adresse SIREN_SIRET ou un de ses codes de routage.
  formulaire : code_routage
  connexion_id [→ connexions_pdp, obligatoire] connexion qui l'inscrit
  siret [texte, obligatoire] SIRET de l'établissement à l'inscription
  code_routage [texte] code de routage ; vide pour l'adresse SIREN_SIRET
  statut [liste(demandee, active, retiree)] en cours, inscrite ou retirée
  active_le [instant] inscription à l'annuaire
  retiree_le [instant] retrait
  retrait_cause [liste(cession, siret_ferme, changement_siret, code_retire, deconnexion)] cause du retrait

avoirs : avoir émis, qui corrige des lignes de factures ou de tickets et donne un crédit au client ; celui du client comptoir est un bon d'avoir.
  formulaire : client_id, sorte, motif, rembourser_avant, autre_moyen_accepte
  sorte [liste(retour, retractation, non_conformite, annulation_ticket, acompte, regularisation, interne), obligatoire] retour ou geste ordinaire, rétractation d'un particulier, résolution pour défaut de conformité, annulation d'u
  client_id [→ clients, obligatoire] client, celui des factures corrigées
  vendeur_id [→ users, obligatoire] compte à qui l'avoir compte
  vendeur_nom [texte, obligatoire] son nom à l'émission
  facture_annulee_id [→ factures] ticket transformé ou facture refaite que cet avoir annule en entier
  recu_acompte_id [→ recus_paiement] reçu d'acompte d'un particulier que cet avoir rend
  bordereau_detaxe_id [→ bordereaux_detaxe] bordereau visé du ticket corrigé : l'avoir rend le prix sans TVA
  motif [texte, obligatoire] motif imprimé
  client_statut [liste(particulier, assujetti, non_assujetti, entite_publique), obligatoire] statut du client, copié de sa fiche : particulier, entreprise assujettie, professionnel non assujetti ou entit
  client_nom [texte] nom ou dénomination du client, copié à l'émission
  client_adresse [texte] numéro et voie du client
  client_complement_adresse [texte] complément d'adresse
  client_code_postal [texte] code postal ; il peut manquer hors de France
  client_ville [texte] ville
  client_pays [texte] code du pays ou du territoire
  client_siren [texte] SIREN d'un professionnel établi en France
  client_siret [texte] SIRET, exigé pour une entité publique
  client_numero_tva [texte] numéro de TVA intracommunautaire
  client_identifiant_etranger [texte] identifiant d'un professionnel établi hors de France
  client_numero_tgca [texte] numéro d'identification TGCA d'un client de Saint-Martin
  emetteur_nom [texte] nom de l'établissement, copié à l'émission comme toute l'identité imprimée
  emetteur_adresse [texte] numéro et voie de l'établissement
  emetteur_complement_adresse [texte] complément d'adresse
  emetteur_code_postal [texte] code postal
  emetteur_ville [texte] ville
  emetteur_siret [texte] SIRET de l'établissement
  emetteur_email [texte] adresse e-mail imprimée
  emetteur_telephone [texte] téléphone imprimé
  emetteur_exploitation [liste(propre, location_gerance, gerance_mandat)] exploitation du fonds, imprimée après l'adresse quand elle n'est pas en propre
  emetteur_denomination [texte] dénomination de la société, ou nom de l'entrepreneur individuel
  emetteur_identite [texte] suite imprimée de la dénomination : forme, capital, liquidation, immatriculation et siège
  emetteur_numero_tva [texte] numéro de TVA de la société
  emetteur_numero_tgca [texte] numéro d'identification TGCA de la société
  emetteur_assurance [texte] assurance professionnelle : assureur, adresse, contrat et couverture
  numero [texte, obligatoire] numéro de la série « AV »
  emis_le [instant, obligatoire] instant de l'émission ; un avoir naît émis, avec ses lignes, dans une seule transaction
  date_emission [jour, obligatoire] date du document, au calendrier de l'établissement
  total_ht [centimes, obligatoire] somme des HT des lignes de biens et de services au régime général, en positif
  total_tva [centimes, obligatoire] somme des TVA de ces mêmes lignes
  total_ttc_marge [centimes, obligatoire] somme des TTC des lignes sur la marge
  total_ttc [calculé centimes : `total_ht + total_tva + total_ttc_marge`, obligatoire] TTC des ventes rendues
  total_debours [centimes] débours rendus, hors vente
  total_taxe_sejour [centimes] taxe de séjour rendue, hors vente
  total_rendu [calculé centimes : `total_ht + total_tva + total_ttc_marge + total_debours + total_taxe_sejour`, obligatoire] crédit que donne l'avoir
  credit_restant [centimes, obligatoire] crédit ni imputé ni remboursé, changé dans la transaction de chaque imputation, remboursement noté et contre-p
  rembourser_avant [jour] dernier jour du remboursement, quatorze jours après la rétractation reçue ou le bien rendu
  autre_moyen_accepte [booléen] case « Accord exprès du client pour un autre moyen »
  code_controle [texte] code de contrôle de huit caractères d'un bon d'avoir, chiffré par l'application ; vide : l'avoir n'est pas un 
  codes_faux [petit] codes faux de suite présentés pour ce bon
  bloque_jusqu_au [jour] jour où un bon bloqué par cinq codes faux s'utilise de nouveau
  periode_taxe_sejour_id [→ periodes_taxe_sejour] période de la date de l'avoir, où sa taxe de séjour se déduit
  cloture_caisse_id [→ clotures_caisse] clôture du jour qui compte l'avoir
  pdf_chemin [texte] PDF archivé à l'émission, clé tirée au hasard dans l'espace de l'établissement
  pdf_empreinte [texte] empreinte SHA-256 de ce PDF

avoirs_fournisseur : avoir d'un fournisseur sur une facture d'achat validée : il sort du stock ce qui est retourné et baisse la TVA déductible au mois de la note d'avoir.
  formulaire : date_retour, motif, note_a_recevoir, numero_fournisseur, date_note
  facture_achat_id [→ factures_achat, obligatoire] facture d'achat validée, dont il reprend l'identité du fournisseur
  source [liste(manuel, facture_recue, depot_vente)] saisi à la main, reçu par la plateforme agréée, ou « Créé par le dépôt-vente »
  avoir_id [→ avoirs] avoir du client qui annule la vente d'un objet déposé, dont la somme due s'annule
  statut [liste(brouillon, emis)] état ; un avoir du dépôt-vente naît brouillon, reçoit ses lignes et s'émet dans la même transaction
  numero [texte] numéro de la série des avoirs fournisseur, donné à l'émission
  date_retour [jour, obligatoire] jour du retour, jamais à venir, qui date son mouvement de stock
  motif [texte] motif du retour
  note_a_recevoir [booléen] « Note d'avoir à recevoir » : le stock est sorti, aucune TVA ne baisse encore
  numero_fournisseur [texte] numéro de la note d'avoir du fournisseur, tel que saisi ; son absence avertit sans refuser
  numero_fournisseur_cle [calculé texte : `lower(btrim(numero_fournisseur))`] numéro comparé sans la casse ni les espaces de tête et de fin
  date_note [jour] date de la note d'avoir, jamais à venir ; mois de sa TVA
  total_ht [centimes] HT rendu
  total_tva [centimes] TVA facturée rendue
  tva_autoliquidee [centimes] TVA autoliquidée qui se réduit avec lui
  total_ttc [centimes] total rendu, qui baisse le restant à payer de l'achat
  tva_a_verifier [booléen] montants acceptés au-delà de la tolérance
  piece_manquante [booléen] « Pièce du fournisseur manquante », posée à l'émission et levée par la première pièce
  cree_par_id [→ users, obligatoire] compte qui a créé l'avoir
  emis_le [instant] instant de l'émission
  emis_par_id [→ users] compte qui l'a émis

chantiers : chantier d'un client, né d'un devis accepté, avec sa retenue de garantie, sa réception et l'opposition sur la retenue.
  formulaire : devis_id, adresse, complement_adresse, code_postal, ville, ouvert_le, garantie, retenue_taux, caution_banque, caution_reference, consignataire, receptionne_le, reserves, reserves_levees_le, opposition_notifiee_le, opposition_motif, opposition_levee_le
  client_id [→ clients, obligatoire] client du chantier, celui de son devis
  devis_id [→ devis, obligatoire] devis accepté dont le chantier est né ; un avenant est un autre devis, qui vise le chantier
  adresse [texte, obligatoire] adresse des travaux
  complement_adresse [texte] complément de l'adresse
  code_postal [texte, obligatoire] code postal des travaux
  ville [texte, obligatoire] ville des travaux
  ouvert_le [jour, obligatoire] ouverture du chantier ; elle désigne l'attestation d'assurance jointe aux situations
  garantie [liste(aucune, retenue, caution, consignation), obligatoire] retenue de garantie déduite de chaque situation, ou la caution bancaire ou la consignation qui la remplace
  retenue_taux [taux(1,500)] taux de la retenue, 5 % au plus ; vide sans garantie
  caution_banque [texte] banque de la caution
  caution_reference [texte] référence de la caution
  consignataire [texte] qui détient la retenue consignée
  receptionne_le [jour] réception des travaux
  reserves [texte] réserves en clair ; vide pour une réception sans réserves
  reserves_levees_le [jour] levée des réserves ; l'échéance de la retenue ne change pas
  retenue_echeance_le [calculé jour : `(receptionne_le + interval '1 year')::date`] un an après la réception, le 28 février pour un 29 février
  opposition_notifiee_le [jour] notification de l'opposition en cours, ou de la dernière
  opposition_motif [texte] inexécution des obligations de l'entreprise, en clair
  opposition_levee_le [jour] levée de l'opposition ; vide : elle est ouverte
  solde_le [jour] jour où tout le chantier est facturé et encaissé, retenue comprise, écrit dans la transaction du paiement ; un
  statut [calculé texte : `CASE WHEN opposition_notifiee_le IS NOT NULL AND opposition_levee_le IS NULL THEN 'opposition, obligatoire] état montré par la liste

charges : une charge de toute la société ou d'un établissement, note de frais et trajet compris, avec son avoir et son extourne ; ceux-ci portent leurs montants en négati
  formulaire : type, type_de_la_societe_id, objet, fournisseur, fournisseur_id, numero_piece, date_piece, date_paiement, date_livraison, mois_tva, option_debits, autoliquidation, note, total_ttc, tgca_ht, tgca_taxe, motif_correction, motif_renvoi
  portee [calculé grand : `coalesce(etablissement_id, 0)`, obligatoire] établissement de la charge, ou 0 pour « Toute la société » : ses lignes, ses fichiers, son trajet, ses envois 
  nature [liste(charge, avoir, extourne)] charge, avoir d'un fournisseur sur une charge validée, ou extourne que crée « Corriger »
  avoir_de_id [→ charges] charge validée que l'avoir réduit ; l'extourne d'un avoir la reprend
  corrige_id [→ charges] charge ou avoir validé que « Corriger » a repris, sur l'extourne et sur la charge nouvelle
  motif_correction [texte] motif de la correction
  etat [liste(piece_sans_chiffres, a_valider, renvoyee, validee)] état
  note_de_frais_de_id [→ users] compte de la société dont c'est la note de frais ou le trajet ; vide pour toute autre charge
  objet [texte] objet d'une note de frais
  facture_de_piliqi [booléen] née d'une facture de PILIQI : sa pièce ne se lit que par qui voit tous les établissements de la société
  type [liste(matieres_premieres, autres_approvisionnements, sous_traitance, fournitures, electricite, gaz, eau, carbu] type de PILIQI, qui donne le compte à la date de la pièce ; vide tant que personne ne l'a choisi
  type_de_la_societe_id [→ types_de_charge_de_la_societe] type de la société qui le précise
  fournisseur [texte] nom du fournisseur, écrit librement ou copié de sa fiche
  fournisseur_cle [clé(fournisseur)] ce nom sans casse ni accents
  fournisseur_id [→ fournisseurs] fiche du fournisseur
  fournisseur_siren [texte] SIREN du fournisseur, copié de sa fiche ou de la facture reçue
  numero_piece [texte] numéro de la pièce
  numero_piece_cle [compacte(numero_piece)] ce numéro, lettres et chiffres seuls
  date_piece [jour, obligatoire] date de la pièce ou du trajet ; jour du dépôt tant qu'une pièce n'a pas ses chiffres
  date_paiement [jour] date du paiement, passée ou prévue
  date_livraison [jour] date de la livraison d'un bien expédié d'un autre pays de l'Union
  mois_tva [jour, obligatoire] premier jour du mois de TVA, proposé puis fixé par qui valide
  mois_tva_fixe [booléen] quelqu'un a changé le mois proposé : il ne suit plus les dates
  option_debits [booléen] « Fournisseur qui a opté pour les débits »
  autoliquidation [liste(service_hors_france, bien_union, non_etabli_en_france, sous_traitance_travaux)] cas d'autoliquidation ; vide sans elle
  note [texte] note libre
  total_ht [centimes] somme du HT des lignes ; pour une note de frais sans ligne, son TTC
  total_tva [centimes] somme de la TVA que facturent les lignes
  total_ttc [centimes] somme du TTC des lignes ; pour une note de frais sans ligne, le montant saisi ; pour un trajet, son montant, c
  total_tva_deductible [centimes] somme de la TVA déductible des lignes
  tgca_ht [centimes] HT de la pièce d'une charge d'un établissement de Saint-Martin, pour le seul état de la TGCA
  tgca_taxe [centimes] taxe de cette pièce, pour le même état
  deposee_par_nom [texte, obligatoire] nom de qui l'a déposée, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société »
  traitee_par_id [→ users] compte de la société qui l'a validée ou renvoyée : son propriétaire, ou l'expert-comptable déclaré, avec sa dé
  traitee_lien_id [→ liens_cabinet] lien ou déclaration du comptable qui l'a validée ou renvoyée ; vide pour le propriétaire
  traitee_cabinet_id [grand] cabinet de ce lien
  traitee_par_cabinet_id [grand] compte du cabinet qui l'a validée ou renvoyée
  traitee_par_nom [texte] nom de qui l'a validée ou renvoyée, écrit de même
  traitee_le [instant] instant de la validation ou du renvoi
  motif_renvoi [texte] mot du comptable qui la renvoie

clotures_caisse_personnelles : caisse d'un compte qui vend, de son ouverture à sa fermeture ; ses montants se calculent une seule fois, à la fermeture, depuis ses pièces, et font son relevé.
  formulaire : especes_comptees, note
  vendeur_id [→ users, obligatoire] compte qui tient la caisse
  vendeur_nom [texte, obligatoire] son nom à cet instant
  ouverte_le [instant, obligatoire] ouverture
  fermee_le [instant] fermeture ; vide tant que la caisse est ouverte
  mode_fermeture [liste(vendeur, responsable, automatique)] qui l'a fermée ; « automatique » imprime « fermée automatiquement »
  fermee_par_id [→ users] compte qui l'a fermée ; vide pour une fermeture automatique
  fermee_par_nom [texte] son nom à cet instant
  nombre_ventes [entier] tickets et factures de la caisse
  total_ttc [centimes] TTC vendu
  credit_avoir [centimes] crédit d'avoir utilisé
  reste_du [centimes] ce qui restait dû de ses ventes à la fermeture
  encaisse_especes [centimes] encaissé en espèces, contre-passations déduites, comme pour chaque mode
  encaisse_carte_bancaire [centimes] encaissé par carte
  encaisse_cheque [centimes] encaissé par chèque
  encaisse_virement [centimes] encaissé par virement
  encaisse_titres_restaurant [centimes] encaissé en titres-restaurant
  encaisse_cheques_vacances [centimes] encaissé en chèques-vacances
  encaisse_reprise [centimes] réglé par la reprise d'un objet, sans espèces
  encaisse_depot_garantie [centimes] factures réglées par un dépôt gardé, sans espèces
  rachats_especes [centimes] espèces sorties pour payer des rachats, contre-passations déduites
  deposants_especes [centimes] espèces sorties pour régler des déposants
  depots_recus [centimes] dépôts de garantie reçus, tous modes
  depots_recus_especes [centimes] dont en espèces
  depots_rendus [centimes] dépôts de garantie rendus, tous modes
  depots_rendus_especes [centimes] dont en espèces
  indemnites [centimes] parts de dépôts gardées pour un dommage
  remboursements [centimes] remboursements notés, tous modes
  remboursements_especes [centimes] dont en espèces
  detaxe [centimes] TVA rendue à des voyageurs, tous modes
  detaxe_especes [centimes] dont en espèces
  fond_de_caisse [centimes] fond de caisse en vigueur à l'ouverture
  especes_attendues [calculé centimes : `fond_de_caisse + encaisse_especes + depots_recus_especes - rachats_especes - deposants_esp, obligatoire] espèces attendues au comptage
  especes_comptees [centimes] espèces comptées ; vide sans comptage, qui est facultatif
  ecart [calculé centimes : `especes_comptees - (fond_de_caisse + encaisse_especes + depots_recus_especes - rachats_esp] espèces comptées moins espèces attendues ; vide sans comptage
  note [texte] note du comptage

clotures_caisse_personnelles_paiements : pièce d'une caisse personnelle, écrite dans la transaction de cette pièce : une vente ou un paiement de toute sorte ; chaque pièce n'est que dans une caisse.
  formulaire : aucune
  cloture_caisse_personnelle_id [→ clotures_caisse_personnelles, obligatoire] caisse
  facture_id [→ factures] ticket ou facture vendu
  paiement_id [→ paiements] encaissement, contre-passation, remboursement, dépôt, indemnité, paiement d'un rachat ou règlement d'un déposa

comptes : les comptes que visent les écritures de la société : ses subdivisions, et chaque compte de PILIQI dès qu'une écriture, une subdivision ou une désignation l'empl
  formulaire : numero, libelle
  numero [texte, obligatoire] numéro, chiffres seulement
  origine [liste(piliqi, societe), obligatoire] compte de la liste de PILIQI, ou subdivision propre à la société
  libelle [texte] intitulé d'une subdivision ; celui d'un compte de PILIQI se lit dans `pcg_comptes`, à la date voulue
  parent_id [→ comptes] compte que la subdivision prolonge
  compte_de_tiers [booléen] chaque ligne y porte un compte auxiliaire ; repris du compte de PILIQI
  lettrable [booléen] ses lignes se lettrent ; repris du compte de PILIQI
  archive_le [instant] archivage : le compte ne reçoit plus d'écriture et reste aux éditions
  ouvert_par_nom [texte] nom de qui a ouvert la subdivision, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par 

comptes_bancaires_societe : un compte bancaire de la société, dont elle importe les relevés, avec son compte du plan dès qu'une opération s'y affecte.
  formulaire : nom, banque, compte_id, ferme_le
  rang [entier, obligatoire] rang dans la société ; il fait le code du journal, « BQ01 »
  nom [texte, obligatoire] nom donné au compte
  banque [texte, obligatoire] nom de la banque
  iban_chiffre [texte, obligatoire] IBAN chiffré par la clé de l'application, sa clé contrôlée avant
  iban_fin [texte, obligatoire] quatre derniers caractères de l'IBAN, seuls montrés
  iban_empreinte [texte, obligatoire] empreinte de l'IBAN par une clé propre à la société, qui sert seule à le comparer
  compte_id [→ comptes] `512` ou sa subdivision, propre à ce compte bancaire ; vide tant que rien ne s'y affecte
  ferme_le [jour] fermeture : aucun relevé qui commence après elle ne s'importe
  ajoute_par_nom [texte, obligatoire] nom de qui l'ajoute, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société »

connexions_pdp : une connexion de la société à la plateforme agréée SUPER PDP, avec l'accord formel que celle-ci rend ; une reconnexion est une autre ligne.
  formulaire : aucune
  statut [liste(en_attente_accord, active, deconnectee)] en attente de l'accord formel, connectée ou déconnectée
  connectee_par_id [→ users, obligatoire] propriétaire qui a commencé la connexion
  connectee_par_nom [texte, obligatoire] son nom à cet instant
  entreprise_externe_id [texte] identifiant de la société chez SUPER PDP
  jeton_acces_chiffre [texte] jeton d'accès, chiffré par la clé de l'application
  jeton_renouvellement_chiffre [texte] jeton de renouvellement, chiffré de même
  jeton_expire_le [instant] expiration du jeton d'accès
  accord_numero [texte] numéro de l'accord formel
  accord_date [jour] date de l'accord
  signataire_nom [texte] nom de qui l'a signé
  signataire_qualite [texte] sa qualité : représentant légal ou mandataire
  adresses_accordees [liste de texte] périmètre : adresses que l'accord couvre
  active_le [instant] instant où la connexion a commencé à servir
  deconnectee_le [instant] instant de la déconnexion
  deconnectee_par_id [→ users] propriétaire qui a déconnecté ; vide quand PILIQI coupe la connexion à la fin de la relation
  deconnectee_par_nom [texte] son nom à cet instant

connexions_stripe_en_cours : connexion d'un compte Stripe commencée par le propriétaire et attendue au retour de Stripe, pour la société ou, quand la ligne en porte un, pour un seul établis
  formulaire : aucune
  empreinte_secret [texte, obligatoire] secret : empreinte SHA-256 du secret de 32 octets confié à Stripe, comparée en temps constant, sans unicité
  proprietaire_id [→ users, obligatoire] propriétaire qui connecte ; un autre compte ne la termine pas
  empreinte_session [texte, obligatoire] empreinte de sa session ; une autre session ne la termine pas
  expire_le [instant, obligatoire] dix minutes après son départ
  utilise_le [instant] retour de Stripe accepté

consultations_livre : journal des consultations du livre de police : qui a lu quoi, à l'instant où la ligne se crée, et sur quel poste ; écrit par une fonction de la base à chaque le
  formulaire : aucune
  livre_id [→ livres_police, obligatoire] livre consulté
  auteur_id [→ users, obligatoire] compte qui a lu
  objet [liste(livre, ligne, fiche_rachat, fiche_depot, recherche, telechargement, presentation), obligatoire] ce qui a été lu
  rachat_id [→ rachats] ligne lue, dite par son uuid
  recherche [texte] recherche faite
  periode_du [jour] premier jour téléchargé ou présenté
  periode_au [jour] dernier jour téléchargé ou présenté
  poste [texte, obligatoire] poste reconnu ou appareil, tel que montré à l'écran

contrats_depot : contrat d'un dépôt inscrit au livre de police : ses conditions, figées et chaînées, puis l'état courant du dépôt, que tiennent la vente, l'avoir, le règlement, 
  formulaire : fin_convenue, a_la_fin, baisse_pourcentage
  livre_id [→ livres_police, obligatoire] livre de la ligne
  rachat_id [→ rachats, obligatoire] inscription de nature « Dépôt »
  fin_convenue [jour, obligatoire] date de fin écrite au contrat
  a_la_fin [liste(rendre, baisser_le_prix, revient_a_l_etablissement)] ce que le contrat prévoit à la date de fin
  baisse_pourcentage [taux(1,9999)] baisse de « Baisser le prix de [x] % »
  rang [entier, obligatoire] rang dans la chaîne du livre
  empreinte [texte, obligatoire] empreinte SHA-256 des conditions du contrat et de l'empreinte précédente du livre, sans l'état courant
  date_fin [jour, obligatoire] date de fin courante : celle du contrat, puis celle de la dernière prolongation
  objets_en_depot [petit, obligatoire] objets encore en dépôt, ni vendus, ni rendus, ni revenus à l'établissement, ni sortis par une fiche de casse
  somme_due [centimes] somme due au déposant pour les objets vendus, avoirs déduits
  somme_reglee [centimes] somme réglée au déposant, contre-passations déduites
  derniere_vente_le [instant] dernière vente d'un de ses objets

controles_revision : le résultat de chaque contrôle de PILIQI sur la feuille maîtresse de son cycle, avec la date de son calcul et l'explication d'une anomalie.
  formulaire : explication
  dossier_id [→ dossiers_cabinet, obligatoire] dossier
  revision_cycle_id [→ revisions_cycle, obligatoire] feuille maîtresse du cycle où se range le contrôle
  code [texte, obligatoire] contrôle, dans le référentiel de PILIQI
  resultat [liste(ok, anomalie, sans_objet), obligatoire] résultat du dernier calcul
  detail [texte] ce que le contrôle a trouvé
  calcule_le [instant, obligatoire] instant du dernier calcul, sur les soldes de ce moment
  explication [texte] explication écrite de l'anomalie
  expliquee_le [instant] instant de l'explication
  expliquee_par_id [→ users] son auteur
  expliquee_par_nom [texte] son nom à cet instant

credits_de_tva : le crédit de TVA de départ, lu sur une déclaration que la société a déposée, d'où part la chaîne du report.
  formulaire : declaration, periode_du, periode_au, solde, motif
  declaration [liste(ca3, ca12, ca12e, ca12a), obligatoire] déclaration déposée où il se lit
  periode_du [jour, obligatoire] premier jour de sa période
  periode_au [jour, obligatoire] dernier jour de sa période ; la chaîne part du lendemain
  solde [centimes, obligatoire] négatif pour un crédit, zéro sans crédit
  saisi_le [instant, obligatoire] dernière saisie
  saisi_comme [liste(proprietaire, cabinet, expert_comptable), obligatoire] qualité de qui l'a saisi en dernier
  saisi_par_nom [texte, obligatoire] son nom à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société »
  verifie_le [instant] confirmé, corrigé ou saisi par le comptable ; vide quand le propriétaire le change
  verifie_par_nom [texte] nom du comptable, écrit de même
  motif [texte] motif de la correction du comptable

declarations_fiscales : les déclarations de TVA de la société, une ligne par version d'une période, préparée puis télétransmise, ou déposée hors de PILIQI et notée ; la CA3, la déclara
  formulaire : periode_du, periode_au, motif, ligne_26, ligne_27, montant_du, numero_reference, depose_le, piece_nom, question, telereglement_1_compte_id, telereglement_1_montant, telereglement_2_compte_id, telereglement_2_montant, telereglement_3_compte_id, telereglement_3_montant
  formulaire [liste(ca3, ca12a, oss), obligatoire] CA3, déclaration annuelle du régime simplifié agricole, ou déclaration du guichet unique (OSS)
  periode_du [jour, obligatoire] premier jour de la période
  periode_au [jour, obligatoire] dernier jour de la période
  statut [liste(en_preparation, preparee, a_accorder, question, accordee, transmise, acceptee, rejetee, notee, remplacee] étape du circuit ; acceptée ou notée, la période est déclarée
  depot [liste(initial, substitution, rectificatif, nouvelle_note)] premier dépôt, dépôt qui remplace le précédent, rectificative complète, ou note qui en corrige une autre
  remplace_id [→ declarations_fiscales] déclaration de la même période que celle-ci remplace ou corrige
  motif [texte] motif d'une nouvelle note
  ligne_22 [centimes] crédit reporté de la période d'avant
  ligne_26 [centimes] remboursement de crédit demandé
  ligne_27 [centimes] crédit à reporter, qui ancre la chaîne du crédit
  montant_du [centimes] TVA nette due, ligne 28 ; au guichet unique, total à payer déclaré
  total_a_payer [centimes] ligne 32 d'une déclaration préparée, taxes assimilées comprises
  numero_reference [texte] numéro de référence unique de la déclaration du guichet unique
  envoyee_le [instant] validée et envoyée au client pour accord
  envoyee_par_nom [texte] nom de qui l'a validée, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société »
  question [texte] question que le propriétaire pose à la place de son accord
  derniere_relance_le [jour] dernière relance de l'accord, une par jour au plus
  accord_le [instant] accord de la société ; il tombe à un rejet et à un recalcul
  accord_par_id [→ users] propriétaire qui l'a donné
  accord_par_nom [texte] son nom à cet instant
  telereglement_1_compte_id [→ comptes_paiement_impots] compte du premier télérèglement choisi dans l'accord
  telereglement_1_fin [texte] quatre derniers caractères de son IBAN, seuls lus par le comptable
  telereglement_1_montant [centimes] montant que la DGFiP prélève sur ce compte à l'échéance
  telereglement_2_compte_id [→ comptes_paiement_impots] compte du deuxième télérèglement choisi dans l'accord
  telereglement_2_fin [texte] quatre derniers caractères de son IBAN, seuls lus par le comptable
  telereglement_2_montant [centimes] montant que la DGFiP prélève sur ce compte à l'échéance
  telereglement_3_compte_id [→ comptes_paiement_impots] compte du troisième télérèglement choisi dans l'accord
  telereglement_3_fin [texte] quatre derniers caractères de son IBAN, seuls lus par le comptable
  telereglement_3_montant [centimes] montant que la DGFiP prélève sur ce compte à l'échéance
  transmise_le [instant] télétransmission par le cabinet lié
  partenaire_edi [texte] partenaire EDI qui l'a transmise
  mandat_nom [texte] signataire au titre du mandat de qui elle part
  mandat_qualite [texte] sa qualité vérifiée
  rejetee_le [jour] dernier rejet du partenaire EDI ou de la DGFiP
  motif_rejet [texte] motif de ce rejet
  depose_le [jour] date de dépôt, écrite à l'accusé de la DGFiP ou notée ; date de l'écriture de liquidation
  piece_nom [texte] accusé de la DGFiP, compte rendu du partenaire EDI compris, ou attestation de dépôt du guichet unique : nom du
  saisie_par_nom [texte, obligatoire] nom de qui l'a préparée ou notée, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la

declarations_prealables : déclaration préalable de la société à la préfecture, avec son récépissé, exigée avant d'ouvrir un premier livre de police ; un nouveau récépissé remplace l'anci
  formulaire : numero_recepisse, date_recepisse, prefecture
  numero_recepisse [texte, obligatoire] numéro du récépissé
  date_recepisse [jour, obligatoire] date du récépissé, jamais à venir
  prefecture [texte, obligatoire] préfecture ou sous-préfecture
  nom_fichier [texte] nom du fichier reçu, réécrit avec l'extension de son type ; vide tant que le récépissé n'est pas joint
  format [liste(pdf, jpeg, png, heic)] type lu dans le contenu de l'original
  taille [grand(1,10485760)] taille de l'original en octets ; elle ne compte pas dans la place des documents
  empreinte [texte] empreinte SHA-256 de l'original
  chemin [texte] original gardé octet pour octet dans le stockage objet
  chemin_affichage [texte] copie nettoyée d'une photo ; vide pour un PDF
  saisie_par_id [→ users, obligatoire] compte qui l'a saisie
  remplacee_le [instant] instant où un nouveau récépissé la remplace ; vide : en vigueur

demandes_documents : un document que le comptable demande à la société, pour une pièce, une opération de banque ou une période ; les fichiers reçus sont dans `pieces_deposees`.
  formulaire : objet, texte, paie, suivi_piece_id, operation_bancaire_id, periode_du, periode_au, echeance, motif_sans_document, motif_redemande
  objet [texte, obligatoire] document demandé
  objet_cle [clé(objet), obligatoire] objet sans casse ni accents
  texte [texte, obligatoire] texte de la demande
  paie [booléen] marque « Paie », qui ne s'enlève jamais
  suivi_piece_id [→ suivis_pieces_cabinet] pièce d'un établissement, visée par son suivi
  operation_bancaire_id [→ operations_bancaires] opération de banque
  periode_du [jour] premier jour de la période
  periode_au [jour] dernier jour de la période
  statut [liste(demandee, recue, sans_document, traitee, annulee, close_lien_termine)] « Reçue » quand un dépôt y répond ; « Sans document » : « Je n'ai pas ce document »
  echeance [jour, obligatoire] date attendue, au calendrier du territoire du siège de la société
  relancee_le [instant] dernière relance, une par jour au plus
  motif_sans_document [texte] mot de « Je n'ai pas ce document »
  motif_redemande [texte] mot du dernier « Redemander »
  repondue_le [instant] dernière réponse de la société
  repondue_par_id [→ users] propriétaire qui a répondu
  repondue_par_nom [texte] son nom à cet instant
  demandee_par_nom [texte, obligatoire] nom de l'auteur à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société »
  fermee_le [instant] traitée, annulée, ou close à la fin du lien

designations_comptes : le compte que prennent, à partir d'une date, les écritures générées d'un compte de PILIQI.
  formulaire : compte_id, effet_le
  numero [texte, obligatoire] numéro du compte de PILIQI
  compte_id [→ comptes, obligatoire] subdivision désignée, ou de nouveau le compte de PILIQI lui-même
  effet_le [jour, obligatoire] premier jour des écritures qui le prennent, jamais avant le jour de l'ajout
  designe_par_nom [texte, obligatoire] nom de qui la désigne, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société »

dsn_societe : la DSN d'un mois et d'un établissement employeur, son échéance et la note de son dépôt.
  formulaire : depose_le, etat, motif_rejet, derniere
  mois [jour, obligatoire] premier jour du mois déclaré
  due_le [jour, obligatoire] échéance, le 5 ou le 15 du mois suivant d'après les réglages de la paie, ou le jour ouvrable d'après
  etat [liste(a_deposer, deposee, rejetee)] à déposer, déposée ou rejetée ; une DSN rejetée est de nouveau à déposer
  depose_le [jour] date du dernier dépôt, fait hors de PILIQI
  compte_rendu_id [→ pieces_paie] son compte rendu
  motif_rejet [texte] motif du rejet
  derniere [booléen] compte de l'employeur radié : aucune DSN ne suit
  note_par_nom [texte] auteur de la dernière note, son nom à cet instant
  note_par_qualite [liste(proprietaire, expert_comptable, gestionnaire_paie, signataire)] sa qualité
  signataire_nom [texte] signataire du cabinet au titre du mandat duquel la note est faite
  signataire_qualite [texte] sa qualité

echanges_interfaces : un échange avec un service extérieur, appel de PILIQI ou notification reçue, avec sa réponse.
  formulaire : aucune
  interface [liste(sirene, rne, la_poste, annuaire_ordre, plateforme_agreee, edi, paiement_en_ligne, encaissement_editeur, , obligatoire] service : INSEE, INPI, La Poste, annuaire de l'Ordre, SUPER PDP, partenaire EDI, Stripe des paiements en ligne
  sens [liste(envoi, reception), obligatoire] appel de PILIQI, ou notification reçue
  type [texte, obligatoire] appel fait, ou type de la notification
  compte_paiement_en_ligne_id [→ comptes_paiement_en_ligne] compte Stripe de la notification ; vide pour un autre service et pour le compte de la plateforme
  cle_de_rejeu [texte, obligatoire] identifiant de l'événement reçu, ou empreinte de l'appel et du geste ou du jour qui le fait : un échange rejou
  survenu_le [instant, obligatoire] instant de l'échange
  statut [liste(a_traiter, reussi, refuse, en_erreur, gardee)] à traiter ou à rejouer, réussi, refusé par le service, en erreur, ou gardée sans rien enregistrer dans un étab
  reference_externe [texte] numéro donné par le service
  contenu_envoye [texte] ce que PILIQI a envoyé, sans clé, jeton ni secret
  reponse [texte] réponse reçue ; pour Stripe, ses seuls type, références, montant, état et dates, jamais le corps
  expire_le [instant, obligatoire] fin de sa conservation

echeances : les échéances fiscales et juridiques de la société, à faire, faites ou sans objet, avec le dépôt noté et son accusé.
  formulaire : nature, libelle, montant, exercice_id, due_le, motif_sans_objet, depose_le, piece_nom
  nature [liste(ca3, ca12a, oss, resultat_is, resultat_bic, resultat_bnc, acompte_is, solde_is, approbation_comptes, dep, obligatoire] déclaration ou formalité ; `autre` est ajoutée à la main
  libelle [texte, obligatoire] intitulé montré
  montant [centimes] montant saisi par qui l'ajoute ; celui d'une déclaration ou d'une estimation se lit dans la sienne
  exercice_id [→ exercices] exercice dont elle est née, ou qu'elle regarde
  periode_du [jour] premier jour de la période déclarée
  periode_au [jour] dernier jour de la période déclarée
  rang [petit] rang d'un acompte de l'impôt sur les sociétés
  due_le [jour] date limite, lue au calendrier fiscal, saisie pour une échéance ajoutée ; vide pour une déclaration de TVA san
  a_confirmer [booléen] date légale, le calendrier fiscal de l'année n'étant pas publié
  statut [liste(a_faire, faite, sans_objet)] état ; en retard, elle est encore à faire après sa date
  motif_sans_objet [texte] motif écrit
  declaration_id [→ declarations_fiscales] déclaration de TVA préparée ou déposée, dont le montant se montre
  depose_le [jour] date du dépôt
  piece_nom [texte] accusé ou récépissé : nom du fichier
  notee_par_nom [texte] nom de qui l'a ajoutée ou notée en dernier, à cet instant, suivi de son cabinet, ou de « expert-comptable décl

ecritures : une écriture de la société, au brouillard ou validée, avec son journal, sa pièce et ses auteurs ; ses lignes sont dans `lignes_ecriture`.
  formulaire : journal_id, date_ecriture, piece_ref, piece_date, libelle, regle_le, mode_reglement, fichier_nom
  exercice_id [→ exercices, obligatoire] exercice de sa date, année au régime micro comprise
  journal_id [→ journaux, obligatoire] journal
  origine [liste(generee, saisie), obligatoire] générée, validée dès sa naissance, ou saisie, au brouillard d'abord ; la liquidation d'une CA3 à compléter est
  sorte [liste(document, acompte_impute, affectation, mise_en_attente, operation, inventaire, ouverture, a_nouveaux, ex, obligatoire] document : l'écriture que donne sa pièce ; affectation et mise en attente : d'une opération bancaire ; opérati
  statut [liste(brouillard, validee)] un brouillard n'entre ni dans un état ni dans le FEC
  numero [entier] `EcritureNum` : rang dans son journal et son exercice, sans trou, donné à la validation
  numero_brouillard [texte] « BRO-2027-011 » : année de la saisie, puis rang, un trou y étant permis ; vide pour une écriture générée
  date_ecriture [jour, obligatoire] `EcritureDate`, au calendrier de l'établissement du journal, du siège pour un journal de la société ; premier 
  piece_ref [texte] `PieceRef` : numéro de la pièce, « Bilan d'ouverture » ou « À-nouveaux » ; vide : « Pièce à indiquer »
  piece_date [jour] `PieceDate` : date de la pièce, ou de survenance de l'opération
  libelle [texte, obligatoire] `EcritureLib`, avec « Opération du JJ/MM/AAAA » quand son mois est figé
  total_debit [centimes] somme des débits de ses lignes
  total_credit [centimes] somme des crédits de ses lignes
  nombre_lignes [entier] nombre de ses lignes
  regle_le [jour] date du règlement, pour le FEC d'une comptabilité de trésorerie
  mode_reglement [liste(virement, cheque, especes, carte_bancaire, prelevement, titres_restaurant, cheques_vacances, paiement_en] mode du règlement, pour le même FEC
  piece_etablissement_id [→ etablissements] établissement de la pièce, quand elle est celle d'un établissement
  facture_id [→ factures] pièce : facture ; sa sorte « acompte_impute » impute l'acompte
  avoir_id [→ avoirs] pièce : avoir
  paiement_id [→ paiements] pièce : paiement, contre-passation, remboursement noté, dépôt de garantie, paiement d'un rachat, règlement d'u
  allocation_id [→ paiement_allocations] pièce : crédit d'avoir utilisé, ou son annulation
  facture_achat_id [→ factures_achat] pièce : facture d'achat
  avoir_fournisseur_id [→ avoirs_fournisseur] pièce : avoir fournisseur
  fiche_stock_id [→ fiches_stock] pièce : fiche de stock qui a une TVA à reverser
  cloture_caisse_id [→ clotures_caisse] pièce : ticket Z de la clôture du jour
  comptage_caisse_id [→ clotures_caisse_personnelles] pièce : caisse dont le comptage a un écart
  bordereau_detaxe_id [→ bordereaux_detaxe] pièce : bordereau de détaxe visé
  charge_id [→ charges] pièce : charge, note de frais ou indemnités kilométriques
  regularisation_id [→ tva_collectee_des_cadeaux] pièce : TVA d'un cadeau, ou régularisation du prorata
  declaration_id [→ declarations_fiscales] pièce : déclaration de TVA ou du guichet unique
  remboursement_credit_tva_id [→ remboursements_credit_tva] pièce : décision sur un remboursement du crédit de TVA
  operation_bancaire_id [→ operations_bancaires] pièce : opération bancaire
  piece_interne_id [→ pieces_internes] pièce : pièce interne
  piece_deposee_id [→ pieces_deposees] pièce : justificatif déposé
  transmission_id [→ transmissions_pdp] pièce : facture électronique reçue
  decision_associes_id [→ decisions_associes] pièce : décision des associés
  piece_paie_id [→ pieces_paie] pièce : pièce de paie
  fichier_nom [texte] pièce : fichier joint à l'écriture, nom nettoyé
  fichier_analyse_le [instant] contrôle antivirus qui n'a rien trouvé, avant l'enregistrement
  piece_sorte [calculé texte : `CASE WHEN facture_id IS NOT NULL THEN 'facture' WHEN avoir_id IS NOT NULL THEN 'avoir' WHEN p] sorte de la pièce ; vide sans pièce
  piece_cible [calculé grand : `coalesce(facture_id, avoir_id, paiement_id, allocation_id, facture_achat_id, avoir_fournisseu] ligne visée par la pièce
  modele_uuid [uuid] version du modèle d'écriture ou de la règle d'affectation suivie
  extourne_de_id [→ ecritures] écriture que celle-ci extourne ou contre-passe
  saisie_par_nom [texte, obligatoire] nom de qui la saisit ou fait le geste qui la génère, à cet instant, suivi de son cabinet, ou de « expert-compt
  modifiee_le [instant] dernière modification du brouillard
  modifiee_par_nom [texte] « Modifié par » : nom de qui l'a faite, écrit de même
  validee_le [instant] `ValidDate` : validation, ou enregistrement d'une écriture générée ; heure lue une fois le verrou du journal p
  valide_par_id [→ users] propriétaire ou expert-comptable déclaré qui valide une écriture saisie
  valide_lien_id [→ liens_cabinet] lien ou déclaration du comptable qui la valide ; vide pour le propriétaire
  valide_cabinet_id [grand] cabinet de ce lien
  valide_par_cabinet_id [grand] compte du cabinet qui la valide
  valide_par_nom [texte] nom de qui la valide, écrit de même

enregistrements_fiscaux : une ligne du registre signé de l'établissement, numérotée et chaînée dans sa suite.
  formulaire : aucune
  suite [liste(tickets, factures, avoirs, paiements, clotures, evenements), obligatoire] suite de la ligne
  sequence [grand(1,9223372036854775807), obligatoire] rang dans la suite, sans trou
  code_evenement [petit] code du journal des événements ; vide dans les cinq autres suites
  facture_id [→ factures] ticket ou facture signé, ou document d'un événement
  avoir_id [→ avoirs] avoir signé, ou document d'un événement
  paiement_id [→ paiements] paiement, contre-passation, remboursement, dépôt, indemnité, paiement d'un rachat ou règlement d'un déposant
  paiement_allocation_id [→ paiement_allocations] crédit d'avoir utilisé
  cloture_caisse_id [→ clotures_caisse] ticket Z
  cloture_periode_id [→ clotures_periodes] clôture du mois ou de l'exercice
  operateur_id [→ users] compte qui a fait le geste ; vide pour PILIQI, l'éditeur ou le comptable de la société
  operateur_nom [texte] opérateur tel qu'il s'affiche ; vide une fois la ligne vidée
  horodatage [instant, obligatoire] heure de l'opération
  contenu [texte] texte exact signé : le document ou la clôture entière, montants par taux et grands totaux compris, ou l'événem
  empreinte_contenu [texte, obligatoire] SHA-256 du contenu
  empreinte_precedente [texte] empreinte de la ligne d'avant dans la suite ; vide pour la première
  empreinte [texte, obligatoire] SHA-256 de l'empreinte précédente, de celle du contenu, du rang et de l'horodatage
  signature [texte, obligatoire] signature de l'empreinte
  algorithme [texte, obligatoire] algorithme de la signature
  cle_id [texte, obligatoire] nom de la clé de signature, gardée hors de la base
  version_module [texte, obligatoire] version du module de caisse
  videe_le [instant] instant où la fonction des effacements a vidé la ligne

etablissements : un établissement d'une société (un SIRET), avec son adresse, ses activités et ses paramètres locaux ; la ligne naît par `creer_une_societe` ou `creer_un_etablis
  formulaire : nom, code, siret, adresse, complement_adresse, code_postal, revente_articles, objets_occasion, restauration, hebergement, chantiers, location, cantine, numero_enregistrement_hebergeur, email, telephone, exploitation, references_acheteur, est_etablissement_principal, taxe_sejour_mode, taxe_sejour_perception, taxe_sejour_jour_reversement, taxe_sejour_beneficiaire, moyens_refuses, ticket_format, comptage_propose, validite_devis_jours, relances_automatiques, delais_relance, relancer_aussi_les_particuliers, delai_paiement_jours, mention_penalites_retard, mention_indemnite_recouvrement, mention_escompte, depannage_a_domicile, prix_du_devis_de_depannage, fin_de_mois, conditions_paiement_devis, textes_relance, retenue_taux_defaut, retenue_mode_defaut, plateformes_habilitees
  nom [texte, obligatoire] nom de l'établissement, imprimé en tête de ses documents
  code [texte, obligatoire] code court inséré dans les numéros de ses documents, définitif dès le premier
  siret [texte, obligatoire] SIRET actuel, du SIREN de la société
  siret_verifie_le [instant] dernière lecture concluante de ce SIRET, actif, au répertoire Sirene
  adresse [texte] numéro et voie, du répertoire Sirene, ou tapés en diffusion partielle
  complement_adresse [texte] complément d'adresse
  code_postal [texte] code postal
  ville [texte] ville, du répertoire Sirene
  code_commune [texte] code officiel géographique de la commune, du répertoire Sirene ; il donne le territoire
  diffusion_partielle [booléen] le répertoire Sirene ne diffuse que la commune et le code d'activité : la voie, le complément et le code posta
  territoire [liste(metropole, corse, guadeloupe, martinique, reunion, guyane, mayotte, saint_martin, saint_barthelemy, sain] territoire fixé par le premier contrôle concluant ; il donne les taxes, l'heure et le calendrier
  code_activite [texte] code d'activité de l'établissement, tel que le répertoire Sirene le donne
  nomenclature_activite [liste(naf_rev2, naf_2025)] nomenclature de ce code
  revente_articles [booléen] activité « Revente d'articles »
  objets_occasion [booléen] activité « Objets d'occasion »
  restauration [booléen] activité « Restauration »
  hebergement [booléen] activité « Hébergement »
  chantiers [booléen] activité « Chantiers »
  location [booléen] activité « Location »
  cantine [booléen] cantine d'entreprise ou administrative, dont les repas ont leur propre taux
  numero_enregistrement_hebergeur [texte] numéro d'enregistrement d'un meublé de tourisme ou d'une chambre d'hôtes
  email [texte] adresse e-mail imprimée et adresse de réponse
  telephone [texte] téléphone imprimé
  exploitation [liste(propre, location_gerance, gerance_mandat)] exploitation du fonds, imprimée après l'adresse quand elle n'est pas en propre
  references_acheteur [liste de texte] références d'acheteur données aux fournisseurs, qui attribuent une facture reçue à l'établissement
  est_siege [booléen] établissement siège, lu au répertoire Sirene ; l'établissement compris du forfait en dépend
  est_etablissement_principal [booléen] indication que la société choisit, distincte du siège ; ne se montre qu'au propriétaire et à l'administrateur 
  statut [liste(actif, suspendu, ferme)] état de l'établissement
  motif_fermeture [liste(temporaire, cessation, cession)] raison de la fermeture
  suspendu_le [instant] début de la suspension par l'éditeur ; une fermeture et une réouverture ne la lèvent pas
  taxe_sejour_mode [liste(reel, forfait, sans)] taxe de séjour d'un établissement « Hébergement » : au réel, au forfait, ou commune qui n'en a pas ; vide tant
  taxe_sejour_perception [liste(mensuelle, trimestrielle, annuelle)] période de perception que fixe la délibération
  taxe_sejour_jour_reversement [petit] jour du reversement dans le mois qui suit la période, selon la délibération
  taxe_sejour_beneficiaire [texte] commune ou intercommunalité proposée au reversement
  plateformes_habilitees [liste de texte] plateformes que l'établissement a habilitées à collecter la taxe de séjour, proposées sur le séjour
  moyens_refuses [liste de texte] moyens de paiement que la caisse de l'établissement ne propose pas ; jamais les espèces
  ticket_format [liste(ticket, a4)] ticket de 80 mm ou page A4, à l'impression d'un ticket de vente
  comptage_propose [booléen] le comptage, facultatif, se propose à la fermeture d'une caisse personnelle
  validite_devis_jours [petit] « Validité par défaut des devis », en jours, que chaque devis change
  conditions_paiement_devis [texte] « Conditions de paiement par défaut », que chaque devis change
  relances_automatiques [booléen] relances automatiques des factures échues
  delais_relance [liste de petit, obligatoire] jours après l'échéance où part chaque relance, dans l'ordre
  textes_relance [liste de texte] texte de chaque relance, dans l'ordre des délais ; vide, ceux que PILIQI propose
  relancer_aussi_les_particuliers [booléen] les relances automatiques partent aussi aux particuliers
  delai_paiement_jours [petit] échéance proposée, en jours après l'émission
  fin_de_mois [booléen] échéance au dernier jour du mois où tombe l'émission plus le délai
  mention_penalites_retard [texte, obligatoire] mention des pénalités de retard
  mention_indemnite_recouvrement [texte, obligatoire] mention de l'indemnité forfaitaire de recouvrement
  mention_escompte [texte, obligatoire] mention de l'escompte
  depannage_a_domicile [booléen] dépannage, réparation ou entretien à domicile : le devis porte ses mentions propres
  prix_du_devis_de_depannage [centimes] prix TTC du devis de dépannage ; vide, le devis est gratuit
  retenue_taux_defaut [taux(1,500)] taux de retenue de garantie proposé à chaque nouveau chantier, 5 % au plus
  retenue_mode_defaut [liste(retenue, caution, consignation)] retenue déduite, caution bancaire ou consignation proposée à chaque nouveau chantier

evenements_transmission_pdp : un statut reçu de la plateforme agréée ou envoyé par PILIQI, un rapport de validation, un accusé ou un incident d'une transmission.
  formulaire : aucune
  transmission_pdp_id [→ transmissions_pdp, obligatoire] transmission
  nature [liste(statut_recu, statut_envoye, rapport, accuse, incident), obligatoire] ce qui est arrivé
  statut_code [petit] code du statut : 200, 205, 207, 210, 212, 213, 251, 300, 301 ou un statut facultatif
  motif_code [texte] code du motif
  motif_texte [texte] son texte
  paiement_allocation_id [→ paiement_allocations] paiement imputé dont le statut 212 « Encaissée » part ; ses montants par taux se lisent dans `repartitions_enc
  evenement_externe_id [texte] identifiant chez SUPER PDP
  chemin [texte] clé du rapport ou de l'accusé dans le stockage
  taille [grand(1,9223372036854775807)] octets
  empreinte [texte] SHA-256 du fichier
  auteur_id [→ users] compte qui a refusé, contesté ou retransmis ; vide pour PILIQI et la plateforme
  auteur_nom [texte] son nom à cet instant
  survenu_le [instant, obligatoire] instant de l'événement

factures : ticket ou facture de l'établissement, du brouillon à l'émission, avec l'identité, les mentions et les totaux que l'émission fige.
  formulaire : client_id, livraison_adresse, livraison_complement, livraison_code_postal, livraison_ville, livraison_pays, transport_par, livraison_corse, facturation_adresse, facturation_complement, facturation_code_postal, facturation_ville, facturation_pays, reference_client, numero_engagement, code_service, nature_operation, date_operation_debut, date_operation_fin, lieu_intervention, conditions_paiement, notes, date_echeance, remise_totale_pourcentage, remise_totale_montant
  sorte [liste(ticket, facture, acompte, situation, solde, reservation)] ticket de caisse, facture, facture d'acompte, facture de situation ou de solde d'un chantier, facture d'une ré
  statut [liste(brouillon, emise)] un ticket naît brouillon, reçoit ses lignes et s'émet dans la même transaction ; réglée, en retard ou soldée p
  client_id [→ clients, obligatoire] client ; la fiche du client comptoir pour une vente sans client identifié
  vendeur_id [→ users, obligatoire] compte à qui la vente compte
  vendeur_nom [texte, obligatoire] son nom à l'émission
  devis_id [→ devis] devis accepté dont la facture reprend les lignes, ou devis que paie l'acompte
  facture_rectifiee_id [→ factures] facture annulée que celle-ci refait ; elle garde la sorte, la situation ou l'échéance de loyer de l'originale
  ticket_transforme_id [→ factures] ticket que cette facture remplace, payée par le crédit de l'avoir qui l'annule
  chantier_id [→ chantiers] chantier auquel la facture se rattache
  numero_situation [petit] numéro de la situation dans son chantier
  contrat_location_id [→ contrats_location] contrat dont la facture porte un loyer, ou la part taxable d'un versement
  echeance_loyer [jour] échéance du loyer facturé
  lettre_mission_id [→ lettres_mission] lettre de mission signée que désigne une provision sur honoraires, dans un établissement d'un cabinet
  preparation_modele_repete_id [→ preparations_modele_repete] préparation d'un modèle répété dont le brouillon est né
  client_statut [liste(particulier, assujetti, non_assujetti, entite_publique), obligatoire] statut du client, copié de sa fiche : particulier, entreprise assujettie, professionnel non assujetti ou entit
  client_nom [texte] nom ou dénomination du client, copié à l'émission
  client_adresse [texte] numéro et voie du client
  client_complement_adresse [texte] complément d'adresse
  client_code_postal [texte] code postal ; il peut manquer hors de France
  client_ville [texte] ville
  client_pays [texte] code du pays ou du territoire
  client_siren [texte] SIREN d'un professionnel établi en France
  client_siret [texte] SIRET, exigé pour une entité publique
  client_numero_tva [texte] numéro de TVA intracommunautaire
  client_identifiant_etranger [texte] identifiant d'un professionnel établi hors de France
  client_numero_tgca [texte] numéro d'identification TGCA d'un client de Saint-Martin
  livraison_adresse [texte] adresse de livraison, quand elle diffère de celle du client
  livraison_complement [texte] complément de l'adresse de livraison
  livraison_code_postal [texte] code postal de livraison
  livraison_ville [texte] ville de livraison
  livraison_pays [texte] pays ou territoire de livraison
  transport_par [liste(etablissement, client)] qui transporte ou fait transporter le bien livré hors de France
  livraison_corse [booléen] bien livré en Corse, aux taux de la Corse
  facturation_adresse [texte] adresse de facturation, quand elle diffère de celle du client
  facturation_complement [texte] complément de cette adresse
  facturation_code_postal [texte] code postal de facturation
  facturation_ville [texte] ville de facturation
  facturation_pays [texte] pays ou territoire de facturation
  reference_client [texte] référence donnée par le client, dont son bon de commande
  numero_engagement [texte] numéro d'engagement d'une entité publique
  code_service [texte] code service d'une entité publique
  nature_operation [liste(vente_france, export, livraison_territoire_francais, livraison_intracommunautaire, vente_a_distance, pre] nature de l'opération, qui décide de la TVA et des mentions
  franchise_en_base [booléen] société en franchise en base à la date du document
  option_debits [booléen] option pour la TVA d'après les débits en vigueur à l'émission, imprimée
  consultation_vies_id [→ consultations_vies] consultation VIES qui a permis l'exonération
  date_operation_debut [jour] date de la livraison ou de la prestation, ou premier jour de sa période
  date_operation_fin [jour] dernier jour de la période ; vide pour un seul jour
  lieu_intervention [texte] lieu de l'intervention ou adresse des travaux
  mention_taux_intermediaire [texte] certification du client pour les travaux au taux intermédiaire, ou mention qui en tient lieu, mot pour mot
  mention_taux_intermediaire_reference [texte] référence imprimée sous cette mention
  mention_taux_reduit [texte] même mention pour les travaux au taux réduit
  mention_taux_reduit_reference [texte] référence imprimée sous cette mention
  attestation_assurance_id [→ attestations_assurance] attestation d'assurance décennale jointe, celle en vigueur à la date que disent les règles des chantiers
  garantie [liste(retenue, caution, consignation)] garantie de la situation, copiée du chantier à l'émission ; vide sans garantie
  retenue_taux [taux(1,500)] taux de la garantie, 5 % au plus
  retenue_montant [centimes] somme retenue ou consignée, déduite du net à payer et dernière part du dû ; vide avec une caution
  caution_banque [texte] banque de la caution
  caution_reference [texte] référence de la caution
  consignataire [texte] qui détient la retenue consignée
  periode_taxe_sejour_id [→ periodes_taxe_sejour] période où compte la taxe de séjour du document, posée à l'émission
  emetteur_nom [texte] nom de l'établissement, copié à l'émission comme toute l'identité imprimée
  emetteur_adresse [texte] numéro et voie de l'établissement
  emetteur_complement_adresse [texte] complément d'adresse
  emetteur_code_postal [texte] code postal
  emetteur_ville [texte] ville
  emetteur_siret [texte] SIRET de l'établissement
  emetteur_email [texte] adresse e-mail imprimée
  emetteur_telephone [texte] téléphone imprimé
  emetteur_exploitation [liste(propre, location_gerance, gerance_mandat)] exploitation du fonds, imprimée après l'adresse quand elle n'est pas en propre
  emetteur_denomination [texte] dénomination de la société, ou nom de l'entrepreneur individuel
  emetteur_identite [texte] suite imprimée de la dénomination : forme, capital, liquidation, immatriculation et siège
  emetteur_numero_tva [texte] numéro de TVA de la société
  emetteur_numero_tgca [texte] numéro d'identification TGCA de la société
  emetteur_assurance [texte] assurance professionnelle : assureur, adresse, contrat et couverture
  mention_penalites_retard [texte] mention des pénalités de retard, copiée des réglages de l'établissement
  mention_indemnite_recouvrement [texte] mention de l'indemnité forfaitaire de recouvrement
  mention_escompte [texte] mention de l'escompte
  conditions_paiement [texte] conditions de paiement
  notes [texte] texte libre imprimé
  numero [texte] numéro de la série « FAC » ou « TK », pris à l'émission
  emise_le [instant] instant de l'émission
  date_emission [jour] date du document, au calendrier de l'établissement
  date_echeance [jour] échéance unique ; saisie sur le brouillon, ou proposée à l'émission
  acompte_verse_le [jour] date de versement de l'acompte, quand ce n'est pas le jour de l'émission
  remise_totale_pourcentage [taux(1,10000)] remise sur le total saisie en pourcentage, répartie sur les lignes de vente
  remise_totale_montant [centimes] remise sur le total saisie en euros, répartie de même
  remise_fidelite [booléen] la remise sur le total est la remise de fidélité
  total_ht [centimes] somme des HT des lignes de biens et de services au régime général ; ni ligne sur la marge, ni débours, ni taxe
  total_tva [centimes] somme des TVA de ces mêmes lignes
  total_ttc_marge [centimes] somme des TTC des lignes sur la marge, imprimée sans HT ni TVA
  total_ttc [calculé centimes : `total_ht + total_tva + total_ttc_marge`, obligatoire] TTC des ventes du document, avant les acomptes déduits
  total_debours [centimes] somme des lignes de débours, hors vente
  total_taxe_sejour [centimes] somme des lignes de taxe de séjour, hors vente
  acomptes_deduits [centimes] somme des lignes « acompte », gardées en positif et déduites du net à payer
  net_a_payer [calculé centimes : `total_ht + total_tva + total_ttc_marge + total_debours + total_taxe_sejour - acomptes_dedu, obligatoire] net à payer imprimé, retenue de garantie déduite
  reste_du [centimes] reste dû, retenue de garantie comprise, changé dans la transaction de chaque paiement, contre-passation et imp
  contre_passation_le [instant] dernière contre-passation d'un paiement de cette facture ; vidée quand elle est réglée
  acompte_non_impute [centimes] part encaissée d'une facture d'acompte pas encore imputée sur une facture ni rendue par un avoir ; une contre-
  provision_repartie_le [jour] date où la répartition de la provision non imputée se note à la fin du lien du cabinet ; elle ne s'impute plus
  provision_gardee [centimes] part gardée par le cabinet de cette provision
  remise_du_ticket [liste(imprime, email, aucun)] choix du client pour la remise de son ticket
  ticket_imprime_le [instant] première impression du ticket ; toute suivante porte « Duplicata »
  cloture_caisse_id [→ clotures_caisse] clôture du jour qui compte le document
  pdf_chemin [texte] PDF archivé à l'émission, clé tirée au hasard dans l'espace de l'établissement
  pdf_empreinte [texte] empreinte SHA-256 de ce PDF

factures_achat : facture d'achat de marchandises de l'établissement, saisie, importée d'une facture reçue, ou née du livre de police ou d'un dépôt vendu ; sa validation entre le
  formulaire : fournisseur_id, frais_de_facture_achat_id, numero_fournisseur, numero_bon_commande, date_facture, a_recevoir, bon_livraison_numero, bon_livraison_date, nature_achat, motif_autoliquidation, date_livraison, devise, taux_change, total_ttc_monnaie, declaration_douane_numero, declaration_douane_date, droits_douane, tva_etrangere, regularisation_tva_etrangere, regularisation_motif, escompte_ht, date_echeance, payee_le, paiement_note_mode
  source [liste(manuelle, facture_recue, livre_de_police, depot_vente)] saisie à la main, importée d'une facture reçue, « Créée par le livre de police » ou « Créée par le dépôt-vente
  statut [liste(brouillon, validee)] état ; une facture du livre ou du dépôt-vente naît brouillon, reçoit ses lignes et se valide dans la même tran
  fournisseur_id [→ fournisseurs] fournisseur de la société ; vide pour une facture du livre de police ou du dépôt-vente, et sur un brouillon im
  fournisseur_nom [texte] nom figé à la validation ; nom de la personne qui vend ou qui dépose, écrit sur la pièce, pour une facture du 
  fournisseur_siren [texte] SIREN figé à la validation
  fournisseur_siret [texte] SIRET figé à la validation
  fournisseur_numero_tva [texte] n° de TVA figé à la validation
  fournisseur_adresse [texte] adresse figée à la validation
  fournisseur_complement_adresse [texte] complément figé à la validation
  fournisseur_code_postal [texte] code postal figé à la validation
  fournisseur_ville [texte] ville figée à la validation
  fournisseur_pays [texte] pays figé à la validation
  rachat_id [→ rachats] rachat à un particulier, ou dépôt, dont la facture est née
  vente_id [→ factures] ticket ou facture qui a vendu l'objet déposé
  frais_de_facture_achat_id [→ factures_achat] achat de marchandises dont cette facture d'un transporteur ou d'un transitaire porte les frais d'approche
  numero [texte] numéro de la série des factures d'achat, donné à la validation
  numero_fournisseur [texte] numéro de la facture du fournisseur, tel que saisi ; les numéros d'ordre du livre, « premier à dernier » pour 
  numero_fournisseur_cle [calculé texte : `lower(btrim(numero_fournisseur))`] numéro comparé sans la casse ni les espaces de tête et de fin, qui refuse un doublon
  numero_fournisseur_compact [compacte(numero_fournisseur)] numéro sans espace, tiret, point ni barre, qui avertit d'une ressemblance
  numero_bon_commande [texte] numéro du bon de commande de la société
  date_facture [jour] date de la facture du fournisseur, jamais à venir ; jour du rachat ou de la vente pour une facture du livre ou
  a_recevoir [booléen] « Facture à recevoir » : validée sur le bon de livraison, aux prix attendus, sans TVA à déduire
  bon_livraison_numero [texte] numéro du bon de livraison
  bon_livraison_date [jour] date du bon de livraison
  date_piece [calculé jour : `coalesce(date_facture, bon_livraison_date)`] date de l'achat dans les listes et les journaux
  nature_achat [liste(france, acquisition_intracommunautaire, importation, autoliquidation)] achat en France ou à Monaco ; biens expédiés d'un autre État membre ; importation ; autre TVA autoliquidée, sa
  motif_autoliquidation [texte] motif d'une TVA autoliquidée saisie à la main
  date_livraison [jour] livraison d'une acquisition intracommunautaire
  jour_tva [calculé jour : `CASE nature_achat WHEN 'importation' THEN declaration_douane_date WHEN 'acquisition_intracommu] jour où la TVA devient déductible ou exigible : date de la facture ; pour une acquisition, au plus tard le 15 
  devise [texte] monnaie de la facture
  taux_change [grand(1,999999999999999)] unités de la monnaie pour un euro, en cent-millionièmes ; vide en euros
  source_taux_change [liste(banque_centrale_europeenne, arrete, douane)] taux publié par la Banque centrale européenne, taux de l'arrêté du CIBS, ou taux de la déclaration en douane
  total_ttc_monnaie [centimes] total que demande la facture, dans sa monnaie ; vide en euros
  declaration_douane_numero [texte] numéro de la déclaration en douane
  declaration_douane_date [jour] date de la déclaration en douane
  droits_douane [centimes] droits recopiés de la déclaration, répartis dans le coût des lignes
  tva_etrangere [centimes] TVA d'un autre État membre écrite sur la facture : ni déductible, ni dans le coût
  regularisation_tva_etrangere [liste(facture_rectificative, remboursement, autre)] comment cette TVA est régularisée ; vide tant qu'elle reste à régulariser
  regularisation_motif [texte] motif d'une régularisation « autre »
  regularisee_le [instant] instant où la régularisation est notée
  regularisee_par_id [→ users] compte qui l'a notée
  escompte_ht [centimes] « Escompte déduit sur la facture », réparti entre les lignes
  total_ht [centimes] total HT en euros, escompte déduit
  total_tva [centimes] TVA française écrite sur la facture
  tva_autoliquidee [centimes] TVA due par la société : calculée pour une acquisition, recopiée de la déclaration en douane, ou saisie
  total_ttc [centimes] total que demande la facture, en euros
  tva_a_verifier [booléen] montants acceptés au-delà de la tolérance
  piece_manquante [booléen] « Pièce du fournisseur manquante », posée à la validation et levée par la première pièce ; pour une facture du
  date_echeance [jour] échéance écrite sur la facture
  restant_a_payer [centimes] total demandé moins les avoirs fournisseur, les opérations de banque affectées et, pour le lot d'un profession
  payee_le [jour] jour du paiement noté, ou du règlement au livre de police ou de l'opération de banque qui solde l'achat
  paiement_note_mode [liste(virement, prelevement, cheque, carte_bancaire)] mode donné par « Noter le paiement » ; vide pour un achat soldé par la banque ou au livre de police
  paiement_note_par_id [→ users] compte qui a noté le paiement
  doublon_verifie_le [instant] « C'est vérifié » : la carte « Achats à vérifier » ne montre plus de paire avec cet achat
  doublon_verifie_par_id [→ users] compte qui l'a vérifié
  cree_par_id [→ users, obligatoire] compte qui a créé la facture
  valide_le [instant] instant de la validation
  valide_par_id [→ users] compte qui a validé

feuilles_travail : ce que l'équipe écrit dans la révision d'un exercice, une ligne par geste, la dernière valant : seuil de signification de l'exercice, justification d'un compte,
  formulaire : compte, texte, etat_rapprochement_uuid, balance_agee, controle_revision_id, diligence, etat, seuil
  dossier_id [→ dossiers_cabinet, obligatoire] dossier
  exercice_clos_le [jour, obligatoire] date de clôture de l'exercice révisé
  revision_cycle_id [→ revisions_cycle] feuille maîtresse ; vide pour le seuil, qui vaut pour tout l'exercice
  nature [liste(seuil, compte, diligence), obligatoire] ce que dit la ligne
  compte [texte] numéro du compte justifié
  texte [texte] justification du compte, motif d'une diligence sans objet, ou motif d'un seuil autre que la proposition
  etat_rapprochement_uuid [uuid] renvoi facultatif à un état de rapprochement arrêté du client
  lien_id [→ liens_cabinet] lien par lequel cet état se lit
  client_societe_id [→ societes] société cliente de ce lien
  balance_agee [booléen] renvoi à la balance âgée
  controle_revision_id [→ controles_revision] renvoi à un contrôle de la révision
  diligence [texte] diligence du programme de travail, telle qu'écrite dans le réglage
  etat [liste(faite, sans_objet)] marque de la diligence
  seuil [centimes] seuil de signification fixé
  seuil_reglage_id [→ reglages_cabinet] pourcentages du cabinet dont vient la proposition ; vide quand le cabinet n'en a réglé aucun
  seuil_base [liste(chiffre_affaires, total_bilan, resultat)] base qui donne le plus petit produit
  seuil_base_montant [centimes] montant de cette base, lu dans les comptes de l'exercice, sans son signe
  seuil_taux [taux(10,10000)] son pourcentage
  seuil_propose [centimes] produit proposé
  ecrite_par_id [→ users, obligatoire] auteur du geste
  ecrite_par_nom [texte, obligatoire] son nom à cet instant

fichiers_en_controle : fichier envoyé dans un établissement, tenu hors de toute pièce, lisible par personne, jusqu'à la fin de ses contrôles, puis jusqu'à ce qu'il rejoigne sa pièce.
  formulaire : destination, libelle, nature_piece, objet_rachete_id, une_seule_piece, facture_papier
  destination [liste(piece_achat, document_joint, piece_rachat, piece_livre, autre), obligatoire] où il se range une fois accepté : pièce ou document joint d'un achat ou d'un avoir fournisseur, bon, contrat o
  facture_achat_id [→ factures_achat] facture d'achat déjà enregistrée qui l'attend ; se vide quand ce brouillon se supprime
  avoir_fournisseur_id [→ avoirs_fournisseur] avoir fournisseur déjà enregistré qui l'attend ; se vide de même
  rachat_id [→ rachats] rachat ou dépôt déjà inscrit qui l'attend
  nature_piece [liste(photo_objet, bon_signe, contrat_depot, restitution_signee)] ce qu'est une pièce d'une ligne du livre de police
  objet_rachete_id [→ objets_rachetes] objet d'une photo, sur un rachat déjà inscrit
  mention_rachat_id [→ mentions_rachat] restitution que signe le fichier
  fiche_stock_id [→ fiches_stock] fiche de stock déjà enregistrée qui l'attend ; se vide de même
  libelle [liste(bon_de_commande, bon_de_livraison, proces_verbal_reception, echange_fournisseur)] ce qu'est un document joint
  envoi [uuid, obligatoire] fichiers d'un même envoi
  ordre [petit, obligatoire] rang dans l'envoi, dix fichiers au plus
  une_seule_piece [booléen] « Une seule pièce » : les photos de l'envoi se rangent aussi dans un PDF
  facture_papier [booléen] « C'est une facture papier »
  nom_fichier [texte, obligatoire] nom du fichier reçu, réécrit sans caractère invisible
  taille [grand(1,10485760), obligatoire] taille mesurée par le serveur, en octets
  format [liste(pdf, jpeg, png, heic)] type lu dans le contenu
  empreinte [texte] empreinte SHA-256, calculée par le contrôle
  chemin [texte] fichier dans le compartiment sans verrou ; vide une fois refusé, ou rangé dans sa pièce
  etat [liste(en_controle, accepte, refuse)] état
  raison_refus [liste(type, taille, nombre, pdf_dangereux, antivirus, controle_indisponible, heic_non_converti, fichier_en_dou] raison du refus
  termine_le [instant] instant de l'acceptation ou du refus
  depose_par_id [→ users, obligatoire] compte qui a envoyé le fichier, seul à suivre son envoi

fichiers_en_controle_societe : fichier envoyé pour une charge, un échange avec le comptable, une fiche, la banque ou la comptabilité de la société, tenu hors de toute pièce, lisible par perso
  formulaire : destination, nature, usage, une_seule_piece, facture_papier
  destination [liste(piece_de_charge, document_fournisseur, piece_echange, carte_grise, recepisse_prefecture, releve_bancaire, obligatoire] où il se range une fois accepté : pièce d'une charge, document d'une fiche de fournisseur, pièce d'un échange 
  charge_id [→ charges] charge déjà enregistrée qui l'attend ; se vide quand elle se supprime ; le fichier porte son établissement, vi
  portee [calculé grand : `coalesce(etablissement_id, 0)`, obligatoire] établissement de la ligne, ou 0 quand il est vide ; toujours celle de la charge qui l'attend
  fournisseur_id [→ fournisseurs] fiche déjà enregistrée qui l'attend
  vehicule_id [→ vehicules_personnels] véhicule déjà enregistré qui l'attend
  declaration_prealable_id [→ declarations_prealables] déclaration préalable déjà enregistrée qui l'attend
  message_id [→ messages] message auquel il se joint
  demande_id [→ demandes_documents] demande de documents à laquelle il répond
  question_id [→ questions_dossier] question du dossier à laquelle il se joint ou répond
  question_piece_id [→ questions_pieces] question sur une pièce à laquelle il répond
  compte_bancaire_id [→ comptes_bancaires_societe] compte bancaire du relevé
  usage [liste(banque, recettes_et_depenses)] usage du relevé
  exercice_id [→ exercices] exercice que le bilan importé ouvre
  ecriture_id [→ ecritures] brouillard déjà enregistré qui l'attend ; se vide quand il se supprime
  nature [liste(rib, attestation, conditions_generales, catalogue, autre)] ce qu'est un document d'une fiche
  compte_dans_la_place [booléen, obligatoire] compte dans la place des documents, d'après le geste et la charge enregistrée à la réception
  envoi [uuid, obligatoire] fichiers d'un même envoi
  ordre [petit, obligatoire] rang dans l'envoi, dix fichiers au plus
  une_seule_piece [booléen] « Une seule pièce » : les photos de l'envoi se rangent aussi dans un PDF
  facture_papier [booléen] « C'est une facture papier »
  nom_fichier [texte, obligatoire] nom du fichier reçu, réécrit sans caractère invisible
  taille [grand(1,10485760), obligatoire] taille mesurée par le serveur, en octets
  format [liste(pdf, jpeg, png, heic, camt053, ofx, cfonb120, csv, fec, balance)] type lu dans le contenu
  empreinte [texte] empreinte SHA-256, calculée par le contrôle
  chemin [texte] fichier dans le compartiment sans verrou ; vide une fois refusé, ou rangé dans sa pièce
  etat [liste(en_controle, accepte, refuse)] état
  raison_refus [liste(type, taille, nombre, pdf_dangereux, antivirus, controle_indisponible, heic_non_converti, fichier_en_dou] raison du refus
  termine_le [instant] instant de l'acceptation ou du refus

gestes_a_deux : un geste grave qu'un opérateur prépare et qu'un autre approuve ou refuse dans les 24 heures ; la tâche qui le fait échoir, sans opérateur, passe par sa fonction
  formulaire : justification, motif_refus
  action [liste(revocation_societe, correction_siren, liberation_siret, retrait_ticket_z, changement_fin_exercice, corre, obligatoire] geste demandé, de la liste des gestes à deux personnes
  societe_id [→ societes] société visée ; vide pour un geste sur l'espace de l'éditeur
  etablissement_id [→ etablissements] établissement visé, de cette société
  contenu [json] ce que l'opérateur a saisi ; références json : compte → users, operateur → operateurs_editeur, recuperation → 
  apercu [json] ce que l'écran a montré : avant, après, et ce que verra la société
  justification [texte] justification de l'opérateur qui prépare, jamais envoyée à la société
  piece_nom [texte] nom du fichier de la pièce
  prepare_par_id [→ operateurs_editeur, obligatoire] opérateur qui prépare
  statut [liste(prepare, fait, refuse, echoue, retire, echu)] préparé ; approuvé et fait ; refusé par le second opérateur ; approuvé mais refusé par un contrôle refait ; re
  decide_par_id [→ operateurs_editeur] autre opérateur, qui approuve ou refuse depuis sa propre session
  fini_le [instant] instant de la décision, du retrait ou de l'échéance
  motif_refus [texte] motif du second opérateur, ou contrôle qui refuse
  videe_le [instant] instant où la fonction des effacements a vidé le geste

inventaires_ouverture : stock existant au démarrage d'un établissement, avec son coût, sans TVA ni fournisseur ; sa validation crée ses produits et entre leur stock.
  formulaire : aucune
  import_fichier_id [→ imports_fichiers] import qui a créé ce brouillon
  statut [liste(brouillon, valide)] état
  numero [texte] numéro de la série des inventaires d'ouverture, donné à la validation
  valeur_ht [centimes] somme des valeurs de ses lignes
  cree_par_id [→ users, obligatoire] compte qui l'a saisi ou importé
  valide_le [instant] instant de la validation
  valide_par_id [→ users] compte qui a validé

lettrages : un lettrage de lignes d'un même compte et d'un même compte auxiliaire, ou le délettrage qui l'annule.
  formulaire : aucune
  nature [liste(total, partiel, annulation), obligatoire] total : chaque ligne est soldée ; partiel : une ligne garde un restant ; annulation : délettrage
  compte_id [→ comptes, obligatoire] compte
  tiers_id [→ tiers] compte auxiliaire
  code [texte] `EcritureLet`, en majuscules pour un lettrage total, en minuscules pour un partiel, jamais repris dans le même
  annule_lettrage_id [→ lettrages] lettrage que l'annulation défait
  auteur_nom [texte, obligatoire] nom de qui lettre ou délettre, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la so

liens_paiement : lien public par lequel le client paie une facture en ligne, de sa création à sa fermeture ; une facture n'a qu'un lien ouvert.
  formulaire : aucune
  facture_id [→ factures, obligatoire] facture à payer
  empreinte_secret [texte, obligatoire] secret : empreinte SHA-256 du secret de 32 octets de l'adresse, comparée en temps constant, sans unicité
  secret_chiffre [texte] secret : celui de l'adresse, chiffré par la clé de la configuration, pour montrer et renvoyer le lien ouvert ;
  statut [liste(ouvert, paye, reglee_autrement, expire, retire, ferme)] état ; « ferme » suit la coupure du compte Stripe ou la fermeture de l'établissement
  expire_le [instant, obligatoire] un an après sa création
  ferme_le [instant] instant où il a cessé d'être ouvert
  auteur_id [→ users, obligatoire] compte qui l'a créé
  auteur_nom [texte, obligatoire] son nom à cet instant
  retire_par_id [→ users] compte qui l'a retiré, d'un geste ou par « Nouveau lien »
  retire_par_nom [texte] son nom à cet instant

lignes_a_lettrer : chaque ligne validée d'un compte lettrable qu'aucun lettrage total ne solde, avec ce qu'il en reste.
  formulaire : aucune
  ligne_ecriture_id [→ lignes_ecriture, obligatoire] ligne validée, hors les à-nouveaux que donne la clôture : les lignes d'origine restent à lettrer
  compte_id [→ comptes, obligatoire] son compte
  tiers_id [→ tiers] son compte auxiliaire
  date_ecriture [jour, obligatoire] sa date
  restant [centimes, obligatoire] montant qui reste à lettrer, positif au débit, négatif au crédit

lignes_achat : ligne d'une facture d'achat : produit suivi en stock, connu ou à créer à la validation, objet d'occasion du livre de police, lot d'occasion d'un professionnel, 
  formulaire : type, produit_id, ligne_commande_id, description, reference, nom, code_barres, taille, couleur, modele_id, categorie_id, unite_id, prix_vente_ttc, taux_tva_vente, denree_alimentaire, prix_impose, quantite, prix_unitaire_ht, remise_pourcentage, taux_tva, montant_ht, montant_tva, montant_ttc, motif_sans_tva, mention_marge
  facture_achat_id [→ factures_achat, obligatoire] facture d'achat
  ordre [petit, obligatoire] rang dans la facture
  type [liste(produit, objet_occasion, lot_occasion, frais)] produit suivi en stock ; objet d'une facture du livre ou du dépôt-vente ; « Lot d'occasion » d'un professionne
  produit_id [→ produits] produit acheté ; vide pour un produit à créer, jusqu'à la validation, et toujours pour un lot ou des frais
  ligne_commande_id [→ lignes_commande] ligne de la commande au fournisseur que cet achat reçoit
  description [texte, obligatoire] désignation, telle que l'écrit la facture
  reference [texte] référence du produit ; numéro de l'objet au livre
  nom [texte] nom d'un produit à créer
  code_barres [texte] code-barres d'un produit à créer
  taille [texte] taille d'un produit à créer
  couleur [texte] couleur d'un produit à créer
  modele_id [→ categories_produits] modèle d'un produit à créer
  categorie_id [→ categories_produits] catégorie d'un produit à créer
  unite_id [→ unites_produits] unité d'un produit à créer
  prix_vente_ttc [centimes] prix de vente d'un produit à créer, saisi ou proposé par le barème
  taux_tva_vente [taux(0,2000)] taux de TVA de la vente d'un produit à créer
  denree_alimentaire [booléen] « Denrée alimentaire ou aliment pour animaux de compagnie revendu en l'état au consommateur »
  prix_impose [booléen] « Prix imposé (livre) »
  quantite [entier] quantité, toujours entière
  unite_nom [texte] nom de l'unité, copié du produit ; vide : « unité »
  unite_code [liste(C62, H87, PR, SET, DZN, XBX, XPK, XBO, XRO, XSA)] code de l'unité, copié du produit
  prix_unitaire_ht [grand(0,999999999990000)] PU HT dans la monnaie de la facture, en millionièmes ; vide pour un lot, dont la facture n'écrit que les monta
  remise_pourcentage [taux(0,10000)] remise de la ligne
  taux_tva [taux(0,2700), obligatoire] taux de TVA de l'achat
  montant_ht_monnaie [centimes] HT de la ligne dans la monnaie de la facture ; vide en euros
  montant_ht [centimes] HT de la ligne en euros, remise déduite, tel que l'écrit la facture
  montant_tva [centimes] part de la TVA facturée de son taux ; 0 pour une TVA autoliquidée
  montant_ttc [centimes] TTC de la ligne ; pour un lot, prix que les rachats se partagent
  part_escompte_ht [centimes] part de l'escompte déduit sur la facture
  part_frais_ht [centimes] part des frais d'approche et des droits de douane
  tva_non_recuperable [centimes] part de la TVA que la société ne récupère pas, comprise dans le coût
  cout_entree_ht [calculé centimes : `montant_ht - part_escompte_ht + part_frais_ht + tva_non_recuperable`, obligatoire] coût d'entrée de la ligne
  cout_unitaire_ht [calculé grand : `((montant_ht - part_escompte_ht + part_frais_ht + tva_non_recuperable) * 200 + quantite) / (2, obligatoire] coût d'une unité en dix-millièmes d'euro, au plus proche, un demi au-dessus
  motif_sans_tva [liste(marge_fournisseur, non_redevable)] « Régime de la marge du fournisseur » ou « Fournisseur non redevable de la TVA », pour un lot sans TVA
  mention_marge [booléen] « La facture porte la mention du régime de la marge »

lignes_avoir : ligne d'un avoir : ce qu'il rend d'une ligne de facture ou de ticket, ou d'un reçu d'acompte.
  formulaire : quantite, avancement_ramene, remis_en_stock
  avoir_id [→ avoirs, obligatoire] avoir de la ligne
  ordre [petit, obligatoire] place de la ligne sur l'avoir
  ligne_facture_id [→ lignes_facture] ligne corrigée, qui garde l'article, le prix, le motif et le pays ; vide pour l'avoir d'un reçu d'acompte
  nature [liste(bien, service, debours, taxe_sejour), obligatoire] nature de la ligne corrigée
  description [texte] texte imprimé de l'acompte rendu, sans ligne corrigée
  quantite [entier] quantité rendue ; vide pour une situation et pour un acompte, rendu en somme
  avancement_ramene [taux(0,10000)] avancement cumulé auquel l'avoir ramène la ligne d'une situation
  taux_tva [taux(0,2700)] taux de la ligne corrigée, ou 0 après le visa d'une détaxe ; vide pour un débours et la taxe de séjour
  regime_tva [liste(normal, marge, marge_globale)] régime de la ligne corrigée
  prix_achat [centimes] prix d'achat de l'objet, rendu à l'identique
  montant_ttc [centimes, obligatoire] TTC rendu, en positif ; la part d'un acompte peut valoir 0 € ou − 0,01 €
  montant_tva [centimes, obligatoire] TVA rendue ; sur la marge, celle de la ligne, à l'identique
  montant_ht [centimes, obligatoire] HT rendu ; sur la marge, celui de la ligne, à l'identique
  chiffre_affaires [calculé centimes : `CASE WHEN nature IN ('bien', 'service') THEN montant_ttc - montant_tva ELSE 0 END`, obligatoire] chiffre d'affaires hors taxe rendu, part hors marge comprise
  hors_marge [calculé centimes : `CASE WHEN regime_tva = 'marge' THEN montant_ttc - montant_ht - montant_tva ELSE 0 END`, obligatoire] part hors marge rendue
  remis_en_stock [booléen] l'article rendu revient en stock
  part_communale [centimes] part de la commune dans la taxe de séjour rendue
  departementale [centimes] taxe additionnelle du département ou de la métropole de Lyon rendue
  idf_grands_projets [centimes] taxe additionnelle d'Île-de-France de L. 2531-17 rendue
  idf_mobilites [centimes] taxe additionnelle d'Île-de-France de L. 2531-18 rendue
  lignes_nouvelles [centimes] taxe additionnelle de L. 4332-4, L. 4332-5 ou L. 4332-6 rendue

lignes_avoir_fournisseur : ce qu'un avoir fournisseur rend d'une ligne d'achat : une quantité, la part d'un lot pas encore inscrite au livre, ou un objet de ce lot ; la désignation, l'uni
  formulaire : ligne_achat_id, objet_rachete_id, quantite, montant_ht, montant_tva
  avoir_fournisseur_id [→ avoirs_fournisseur, obligatoire] avoir fournisseur
  ordre [petit, obligatoire] rang dans l'avoir
  ligne_achat_id [→ lignes_achat, obligatoire] ligne de la facture d'achat
  objet_rachete_id [→ objets_rachetes] objet inscrit au livre que l'avoir rend, sur une ligne « Lot d'occasion »
  quantite [entier] quantité retournée ; vide pour la part d'un lot pas encore inscrite et pour des frais
  montant_ht [centimes, obligatoire] HT rendu
  montant_tva [centimes, obligatoire] TVA rendue
  montant_ttc [centimes, obligatoire] TTC rendu

lignes_de_charge : une ligne d'une charge, d'un taux et d'une nature, avec sa TVA déductible ; celles d'un avoir et d'une extourne portent le signe de leur charge.
  formulaire : nature, affectation, taux, ht, tva, ttc, pourcentage, tva_deductible, immobilisation, immeuble, duree_mois, mise_en_service_le, beneficiaire, nature_article
  charge_id [→ charges, obligatoire] charge, dont la ligne porte l'établissement, vide pour « Toute la société »
  portee [calculé grand : `coalesce(etablissement_id, 0)`, obligatoire] établissement de la ligne, ou 0 quand il est vide ; toujours celle de sa charge
  rang [petit, obligatoire] rang dans la charge
  nature [liste(toute_nature, vehicule_tourisme, vehicule_tourisme_excepte, vehicule_utilitaire, carburant_gazole_essenc] nature, qui donne la part déductible proposée, que propose le type de la charge ; vide : à choisir, exigée pou
  affectation [liste(taxees, exonerees, mixte)] ventes auxquelles la ligne sert, dans une société mixte seulement ; vide sans TVA ou à 0 %
  taux [taux(0,2000)] taux de TVA en vigueur à la date de la pièce ; vide : « sans TVA »
  ht [centimes, obligatoire] HT de la pièce ; sans TVA, montant entier de la ligne
  tva [centimes] TVA que la pièce facture ; 0 pour une ligne autoliquidée
  tva_autoliquidee [centimes] TVA que la société doit elle-même, HT × taux, arrondie une fois
  ttc [centimes, obligatoire] TTC de la pièce
  pourcentage [petit] part déductible de la nature, que qui valide corrige ; vide sans TVA, à 0 % ou sans nature
  prorata [petit] prorata de déduction appliqué à une ligne mixte, copié à la validation
  tva_deductible [centimes] TVA × pourcentage × prorata, arrondie une seule fois, ou montant corrigé par qui valide
  tva_a_verifier [booléen] « TVA à vérifier » : montant confirmé à plus d'un centime du calcul
  immobilisation [booléen] « Immobilisation », que qui valide confirme
  immeuble [booléen] « Immeuble »
  duree_mois [petit] durée d'amortissement proposée à la fiche d'immobilisation
  mise_en_service_le [jour] date de mise en service, pour la même fiche
  beneficiaire [texte] bénéficiaire d'un cadeau, exigé pour valider
  beneficiaire_cle [clé(beneficiaire)] ce nom sans casse ni accents
  nature_article [texte] nature d'article d'un cadeau, exigée pour valider
  nature_article_cle [clé(nature_article)] cette nature sans casse ni accents

lignes_ecriture : une ligne d'une écriture : son compte, son compte auxiliaire, son débit ou son crédit.
  formulaire : compte_id, tiers_id, libelle, debit, credit
  ecriture_id [→ ecritures, obligatoire] écriture
  ordre [entier, obligatoire] rang dans l'écriture
  compte_id [→ comptes, obligatoire] compte
  tiers_id [→ tiers] compte auxiliaire, sur chaque ligne d'un compte de tiers
  libelle [texte] libellé propre à la ligne ; vide : celui de l'écriture
  debit [centimes] débit
  credit [centimes] crédit
  date_ecriture [jour] date de l'écriture, écrite à sa validation ; vide au brouillard, qui n'entre dans aucun état
  journal_id [grand] journal de l'écriture, écrit de même

lignes_inventaire_ouverture : produit suivi en stock à créer par un inventaire d'ouverture, avec sa quantité et son coût ; dans un établissement « Objets d'occasion », objet déjà en stock av
  formulaire : nom, reference, code_barres, taille, couleur, modele_id, categorie_id, unite_id, prix_vente_ttc, taux_tva, seuil_alerte, denree_alimentaire, prix_impose, quantite, cout_unitaire_ht, taux_tva_deduite, regime_tva, numero_ancien_livre
  inventaire_ouverture_id [→ inventaires_ouverture, obligatoire] inventaire d'ouverture
  ordre [petit, obligatoire] rang dans l'inventaire
  produit_id [→ produits] produit créé par la validation ; vide dans un brouillon
  nom [texte, obligatoire] nom du produit
  reference [texte] référence ; vide, PILIQI la donne à la validation
  code_barres [texte] code-barres
  taille [texte] taille
  couleur [texte] couleur
  modele_id [→ categories_produits] modèle
  categorie_id [→ categories_produits] catégorie
  unite_id [→ unites_produits] unité
  prix_vente_ttc [centimes] prix de vente, saisi ou proposé par le barème
  taux_tva [taux(0,2000), obligatoire] taux de TVA de la vente ; pour un objet sur la marge, celui du bien neuf
  seuil_alerte [entier] seuil du stock bas
  denree_alimentaire [booléen] « Denrée alimentaire ou aliment pour animaux de compagnie revendu en l'état au consommateur »
  prix_impose [booléen] « Prix imposé (livre) »
  quantite [entier] quantité en stock
  cout_unitaire_ht [grand(0,99999999999999), obligatoire] coût d'une unité en dix-millièmes d'euro ; prix d'achat d'un objet sur la marge
  valeur_ht [calculé centimes : `(quantite::bigint * cout_unitaire_ht + 50) / 100`, obligatoire] valeur de la ligne, au centime le plus proche, un demi-centime au centime supérieur
  taux_tva_deduite [taux(0,2000), obligatoire] taux de la TVA déduite à l'achat, qui ne sert qu'à la TVA à reverser d'une fiche de stock
  regime_tva [liste(normal, marge)] régime de revente ; « marge » pour un objet d'occasion
  numero_ancien_livre [texte] numéro de l'objet dans l'ancien livre de police

lignes_lettrage : une ligne d'écriture réunie par un lettrage, avec le montant qu'il en solde.
  formulaire : aucune
  lettrage_id [→ lettrages, obligatoire] lettrage
  ligne_ecriture_id [→ lignes_ecriture, obligatoire] ligne validée
  montant [centimes, obligatoire] montant lettré, positif au débit, négatif au crédit

lignes_paie_mois : les montants d'un salarié dans un dépôt de paie, repris du journal de paie.
  formulaire : salarie_nom, poste, brut, cotisations_salariales, prelevement_source, net
  depot_id [→ totaux_paie_mois, obligatoire] dépôt
  mois [jour, obligatoire] mois du dépôt
  salarie_nom [texte, obligatoire] nom et prénoms du salarié
  poste [texte] poste
  brut [centimes, obligatoire] brut
  cotisations_salariales [centimes, obligatoire] cotisations salariales
  prelevement_source [centimes, obligatoire] prélèvement à la source
  net [centimes, obligatoire] net versé

lignes_recu_paiement : ligne imprimée d'un reçu : une facture réglée, avec ce qui en restait dû ce jour-là, ou, sur un reçu d'acompte, une part par nature, taux et régime avec sa TVA.
  formulaire : aucune
  recu_paiement_id [→ recus_paiement, obligatoire] reçu
  rang [petit, obligatoire] place de la ligne sur le reçu
  facture_id [→ factures] facture ou ticket réglé
  montant [centimes, obligatoire] part du paiement imputée sur la facture, ou montant TTC de la part de l'acompte, qui peut valoir − 0,01 €
  credit [centimes] crédit d'avoir imputé sur la facture dans le même geste
  reste_du [centimes] restant dû de la facture après ce geste
  nature [liste(bien, service)] nature de la part de l'acompte
  taux_tva [taux(0,2700)] taux de la part de l'acompte ; 0 pour une vente sans TVA
  regime_tva [liste(normal, marge, marge_globale)] régime de la part de l'acompte
  tva [centimes] TVA comprise dans la part de l'acompte, calculée une fois ; pour une part sur la marge, sa part de la TVA de l

livres_police : livre de police d'un établissement « Objets d'occasion », ouvert à la création de la ligne, avec la tête de sa chaîne d'empreintes ; clos, il ne reçoit plus de 
  formulaire : papier_clos_le, papier_lieu
  declaration_prealable_id [→ declarations_prealables, obligatoire] déclaration préalable en vigueur à l'ouverture
  ouvert_par_id [→ users, obligatoire] compte qui l'a ouvert
  papier_clos_le [jour] clôture de l'ancien livre papier, au plus tard le jour de l'ouverture de celui-ci
  papier_lieu [texte] lieu où l'ancien livre papier est rangé
  papier_note_par_id [→ users] compte qui l'a noté
  clos_le [instant] instant de la clôture ; vide : ouvert
  clos_par_id [→ users] compte qui l'a clos
  dernier_rang [entier] rang du dernier maillon de la chaîne : ligne, objet, contrat ou mention
  derniere_empreinte [texte] empreinte de ce maillon, que reprend le suivant

mentions_rachat : mention datée sous une ligne du livre de police : complément, pièce de correction, ou geste qui touche l'objet ou le dépôt ; elle est la seule façon de compléte
  formulaire : nature, objet_rachete_id, texte, imei, numero_serie, prix_corrige, date_fin, prix_convenu_ttc
  livre_id [→ livres_police, obligatoire] livre de la ligne
  rachat_id [→ rachats, obligatoire] ligne du livre
  objet_rachete_id [→ objets_rachetes] objet visé
  nature [liste(complement, correction, prolongation, restitution, acquisition, reglement, sortie_stock, retour_fourniss, obligatoire] complément ; pièce de correction du prix ou de l'objet ; nouvelle date de fin ou nouveau prix d'un dépôt ; obj
  texte [texte] texte de la mention, motif d'une correction, ou motif et plainte d'une sortie du stock ; jamais l'identité d'u
  imei [texte] IMEI ajouté à un objet inscrit hors service
  numero_serie [texte] numéro de série ajouté de même
  prix_corrige [centimes] correction du prix : nouveau prix d'achat de l'objet, base de sa marge et de son coût
  date_fin [jour] prolongation : nouvelle date de fin du dépôt
  prix_convenu_ttc [centimes] prolongation : nouveau prix de vente de l'objet
  restitution_numero [texte] numéro du document de restitution, le même pour les objets rendus ensemble
  paiement_id [→ paiements] règlement du déposant, ou sa contre-passation
  fiche_stock_id [→ fiches_stock] fiche de casse qui sort l'objet du stock
  avoir_fournisseur_id [→ avoirs_fournisseur] avoir qui rend l'objet d'un lot
  auteur_id [→ users, obligatoire] compte qui l'a écrite
  rang [entier, obligatoire] rang dans la chaîne du livre
  empreinte [texte, obligatoire] empreinte SHA-256 de son contenu et de l'empreinte précédente du livre

mouvements_stock : grand livre du stock : chaque entrée, sortie ou correction de coût d'un produit, le document qui la justifie, et la quantité, la valeur et le coût moyen du prod
  formulaire : aucune
  produit_id [→ produits, obligatoire] produit suivi en stock
  produit_nom [texte, obligatoire] son nom ce jour-là, pour l'état du stock à une date
  sorte [liste(vente, retour_client, achat, correction_achat, retour_fournisseur, inventaire_ouverture, rachat, correct, obligatoire] ce que fait le mouvement ; une correction ne change que le coût
  survenu_le [instant, obligatoire] instant du mouvement, pris sous le verrou du produit ; pour un retour au fournisseur daté d'un jour passé, la 
  quantite [entier, obligatoire] unités entrées, ou sorties en négatif ; 0 pour une correction de coût
  cout_unitaire_ht [grand(0,99999999999999), obligatoire] coût d'une unité en dix-millièmes d'euro : coût d'entrée, coût moyen d'une sortie, ou coût de la ligne d'achat
  valeur_ht [centimes, obligatoire] valeur entrée, sortie en négatif, ou corrigée
  quantite_apres [entier, obligatoire] stock du produit après le mouvement
  valeur_apres_ht [centimes, obligatoire] valeur de ce stock, jamais sous 0 €
  cout_moyen_apres_ht [grand(0,99999999999999), obligatoire] coût moyen pondéré après le mouvement, en dix-millièmes d'euro
  tva_deduite_apres [grand(0,99999999999999)] TVA déduite moyenne d'une unité après le mouvement, en dix-millièmes d'euro, tenue comme le coût moyen
  facture_id [→ factures] ticket ou facture d'une vente
  avoir_id [→ avoirs] avoir d'un retour du client
  facture_achat_id [→ factures_achat] facture d'achat qui entre le stock ; pour une correction de coût, l'achat dont la facture ou la déclaration en
  avoir_fournisseur_id [→ avoirs_fournisseur] avoir d'un retour au fournisseur
  inventaire_ouverture_id [→ inventaires_ouverture] inventaire d'ouverture validé
  objet_rachete_id [→ objets_rachetes] objet inscrit au livre de police
  mention_rachat_id [→ mentions_rachat] mention qui corrige le coût d'un rachat, ou qui note la restitution d'un invendu
  contrat_depot_id [→ contrats_depot] contrat de dépôt de l'objet reçu
  fiche_stock_id [→ fiches_stock] fiche de comptage ou de casse validée
  periode_activite_id [→ periodes_activite] période de l'établissement close par sa cession
  auteur_id [→ users, obligatoire] compte qui a fait le document

objets_rachetes : objet d'une inscription au livre de police, avec son numéro d'ordre, sa description, sa part du prix et, pour un dépôt, ses conditions de vente ; il ne change j
  formulaire : description, etat, etat_precisions, imei, numero_serie, estimation, part_prix, matiere, poids, titre, prix_convenu_ttc, prix_minimum_ttc, somme_due_montant, somme_due_pourcentage
  livre_id [→ livres_police, obligatoire] livre du rachat
  rachat_id [→ rachats, obligatoire] inscription de l'objet
  numero [entier, obligatoire] numéro d'ordre, sans trou dans l'établissement, d'un livre à l'autre ; reporté sur l'objet et repris par la ré
  description [texte, obligatoire] nature et description qui permettent de le reconnaître
  description_cle [clé(description), obligatoire] description sans casse ni accents
  etat [liste(neuf_jamais_utilise, comme_neuf, tres_bon, bon, correct, hors_service), obligatoire] état ; « Hors service » admet un numéro illisible, ajouté plus tard par une mention
  etat_precisions [texte] défauts et précisions sur l'état
  imei [texte] IMEI d'un téléphone
  numero_serie [texte] numéro de série d'un autre objet
  estimation [centimes] valeur vénale d'un objet échangé, donné ou déposé
  part_prix [centimes] sa part du prix du rachat ; vide pour un dépôt et pour l'objet d'un lot hétérogène au prix d'achat réputé
  part_ht [centimes] sa part du HT d'un lot facturé avec TVA, qui est alors son coût
  matiere [liste(or, argent, platine, autre_metal_precieux, metaux_ferreux_et_non_ferreux)] « Achat pour la matière » : matière de l'objet, au régime général pour toujours
  poids [entier] poids en centigrammes
  titre [petit] titre en millièmes
  prix_convenu_ttc [centimes] dépôt : prix de vente convenu ; un nouveau prix se note par une mention
  prix_minimum_ttc [centimes] dépôt : prix jusqu'où l'établissement peut baisser
  somme_due_montant [centimes] dépôt : somme nette due au déposant, en montant
  somme_due_pourcentage [taux(0,10000)] dépôt : la même en pourcentage du prix de vente, calculée une fois à la vente
  rang [entier, obligatoire] rang dans la chaîne du livre
  empreinte [texte, obligatoire] empreinte SHA-256 de son contenu et de l'empreinte précédente du livre

operations_bancaires : une opération d'un relevé importé, son affectation ou sa mise en attente, et son classement dans « Recettes et dépenses ».
  formulaire : motif_attente, recette, poste
  releve_id [→ releves_bancaires, obligatoire] relevé
  compte_bancaire_id [→ comptes_bancaires_societe, obligatoire] compte bancaire du relevé
  usage [liste(banque, recettes_et_depenses), obligatoire] usage du relevé
  rang [entier, obligatoire] rang dans le relevé
  date_operation [jour, obligatoire] date de l'opération
  date_valeur [jour] date de valeur, quand le fichier la donne
  libelle [texte] libellé de la banque ; jamais enregistré pour un crédit d'un relevé de « Recettes et dépenses »
  mode [liste(virement, prelevement, cheque, carte_bancaire, especes, frais, autre)] mode, quand le fichier le donne
  montant [centimes, obligatoire] positif pour une entrée, négatif pour une sortie
  reference_banque [texte] identifiant unique donné par la banque, en CAMT.053 et en OFX ; il écarte l'opération déjà reçue par un autre 
  etat [liste(a_affecter, en_attente, affectee)] en attente : au compte `4711` par « Mettre en attente »
  motif_attente [texte] motif écrit de la mise en attente, gardé une fois l'opération affectée : elle y revient si l'affectation se dé
  ecriture_id [→ ecritures] écriture qui l'affecte ou la met en attente, ou son brouillard ; revient à celle d'avant quand l'affectation s
  paiement_oss_id [→ paiements_oss] paiement noté du guichet unique (OSS) que l'opération solde ; vidé quand l'affectation se défait
  recette [booléen] recette sans document de PILIQI, montrée dans « Recettes »
  piece_deposee_id [→ pieces_deposees] justificatif joint à l'opération
  transmission_id [→ transmissions_pdp] facture électronique reçue jointe à l'opération
  poste [texte] poste de la déclaration de résultats, validé dans « Recettes et dépenses » ; la proposition de PILIQI se calcu
  classee_le [instant] validation de ce poste
  classee_par_nom [texte] nom de qui l'a validé, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société »

paiement_allocations : part d'un paiement ou d'un crédit d'avoir imputée sur une facture ou un ticket ; ce qui s'annule s'écrit par une ligne opposée.
  formulaire : facture_id, montant
  paiement_id [→ paiements] paiement imputé, ou sa contre-passation ; avec un avoir, la part payée qui signe l'emploi d'un bon d'avoir, ou
  avoir_id [→ avoirs] avoir dont le crédit s'impute ; vide pour un paiement
  facture_id [→ factures, obligatoire] facture ou ticket réglé
  montant [centimes, obligatoire] part imputée ; négative quand elle s'annule
  auteur_id [→ users] compte qui a fait le geste ; vide pour un paiement en ligne et ce qui suit de sa contre-passation
  auteur_nom [texte] son nom à cet instant

paiements : chaque somme reçue ou rendue par l'établissement, signée et chaînée : encaissement, remboursement noté, remboursement d'une détaxe, dépôt de garantie reçu, rend
  formulaire : client_id, mode, montant, recu_le, reference, notes, motif, motif_texte, non_resident, payeur
  sorte [liste(encaissement, remboursement, remboursement_detaxe, depot_recu, depot_rendu, indemnite, paiement_rachat, ] nature de l'opération, que chaque lecture filtre ; seul un encaissement règle une facture ou un acompte
  client_id [→ clients] client, client comptoir compris ; vide pour le paiement d'un rachat et le règlement d'un déposant : le livre d
  mode [liste(virement, cheque, especes, carte_bancaire, prelevement, titres_restaurant, cheques_vacances, paiement_en, obligatoire] mode ; un crédit d'avoir n'est jamais un paiement
  montant [centimes, obligatoire] montant reçu ou rendu, positif dans les deux cas ; négatif pour une contre-passation
  recu_le [jour, obligatoire] jour où la somme est reçue ou rendue, ou jour du rejet pour une contre-passation ; il fixe le mois de la TVA
  reference [texte] numéro du chèque, du virement ou de l'opération
  reference_cle [clé(reference)] référence comparée sans casse ni accents
  notes [texte] notes de qui l'enregistre
  vendeur_id [→ users] compte qui l'enregistre, à son nom ; vide pour un paiement en ligne et sa contre-passation
  vendeur_nom [texte] son nom à cet instant
  hors_caisse [booléen] noté hors de toute caisse personnelle, montré dans « Hors des caisses »
  cloture_caisse_id [→ clotures_caisse] clôture du jour qui le compte ; vide jusqu'à elle
  recu_paiement_id [→ recus_paiement] reçu remis au client, ou reçu d'acompte ou d'indemnité que la somme règle
  contre_passe_paiement_id [→ paiements] paiement que cette ligne contre-passe
  motif [liste(cheque_impaye, carte_contestee, virement_rejete, erreur_saisie, paiement_en_ligne_conteste, autre)] motif d'une contre-passation
  motif_texte [texte] texte du motif « Autre », ou motif d'une indemnité
  avoir_id [→ avoirs] avoir que rend un remboursement
  trop_percu_paiement_id [→ paiements] paiement en ligne dont un remboursement rend le trop-perçu
  bordereau_detaxe_id [→ bordereaux_detaxe] bordereau dont la TVA est rendue au voyageur
  contrat_location_id [→ contrats_location] contrat du dépôt de garantie reçu, rendu ou gardé
  rachat_id [→ rachats] inscription du livre de police reprise en paiement, payée au vendeur, ou dont le déposant est réglé
  evenement_stripe [texte] événement de Stripe qui a fait la ligne ; il tient lieu de jeton de demande répétée
  operation_bancaire_id [→ operations_bancaires] opération de banque qui paie un remboursement par carte, chèque ou virement ; vidée quand son affectation se d
  non_resident [booléen] payeur qui a justifié de son domicile fiscal hors de France, sous le plafond d'espèces plus haut
  payeur [liste(client, consignataire)] qui paie ; le consignataire d'une retenue de garantie
  credit_restant [centimes] part d'un trop-perçu en ligne ni imputée ni remboursée, crédit du client ; changée dans la transaction de chaq

periodes_taxe_sejour : période de perception de la taxe de séjour au profit d'une commune, avec ses totaux par taxe, son état et son reversement.
  formulaire : reverse_le, reverse_montant, reverse_reference, beneficiaire, interet_retard
  code_commune [texte, obligatoire] commune des hébergements de la période
  debut [jour, obligatoire] premier jour de la période, selon la délibération
  fin [jour, obligatoire] dernier jour de la période
  reverser_avant [jour, obligatoire] date de reversement que fixe la délibération
  part_communale [centimes] part de la commune collectée, avoirs déduits, écrite dans la transaction de chaque document ; à Saint-Barthéle
  departementale [centimes] taxe du département ou de la métropole de Lyon collectée, avoirs déduits
  idf_grands_projets [centimes] taxe d'Île-de-France de L. 2531-17 collectée, avoirs déduits
  idf_mobilites [centimes] taxe d'Île-de-France de L. 2531-18 collectée, avoirs déduits
  lignes_nouvelles [centimes] taxe de L. 4332-4, L. 4332-5 ou L. 4332-6 collectée, avoirs déduits
  total [calculé centimes : `part_communale + departementale + idf_grands_projets + idf_mobilites + lignes_nouvelles`, obligatoire] taxe à reverser
  etabli_le [instant] établissement de l'état ; un document émis ensuite entre dans la période suivante
  reverse_le [jour] date du reversement
  reverse_montant [centimes] montant reversé
  reverse_reference [texte] référence du reversement
  beneficiaire [texte] commune ou intercommunalité qui le reçoit
  interet_retard [centimes] intérêt de retard, saisi à part

pieces_de_charge : un fichier de la pièce d'une charge, reçu, fait par PILIQI ou lu dans la facture électronique reçue.
  formulaire : aucune — un fichier accepté par ses contrôles devient une ligne
  charge_id [→ charges, obligatoire] charge, dont le fichier porte l'établissement, vide pour « Toute la société »
  portee [calculé grand : `coalesce(etablissement_id, 0)`, obligatoire] établissement de la ligne, ou 0 quand il est vide ; toujours celle de sa charge
  sorte [liste(recu, pdf_des_photos, etat_du_trajet, facture_electronique)] fichier reçu, PDF que PILIQI fait des photos de l'envoi, état d'un trajet que PILIQI établit, ou facture élect
  transmission_pdp_id [→ transmissions_pdp] facture électronique reçue, dont le fichier reste celui de la plateforme
  compte_dans_la_place [booléen, obligatoire] compte dans la place des documents, d'après le geste et la charge enregistrée à la réception ; un fichier que 
  facture_papier [booléen] « C'est une facture papier », pour le PDF des photos
  ordre [petit, obligatoire] rang dans la pièce
  envoi [uuid, obligatoire] fichiers d'un même envoi, dix au plus
  nom_fichier [texte] nom du fichier reçu, réécrit avec l'extension de son type ; vide, comme les colonnes qui suivent, pour une fac
  format [liste(pdf, jpeg, png, heic)] type lu dans le contenu de l'original
  taille [grand(1,99999999999)] taille de l'original, en octets
  empreinte [texte] empreinte SHA-256 de l'original
  chemin [texte] original gardé octet pour octet dans le stockage objet
  chemin_affichage [texte] copie nettoyée d'une photo, en JPEG pour un HEIC ; vide pour un PDF
  recu_le [instant, obligatoire] instant de la réception
  depose_par_nom [texte, obligatoire] nom de qui l'a joint, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société »
  retire_le [instant] retrait ou remplacement avant la validation ; le fichier reste gardé et marqué
  retire_par_nom [texte] nom de qui l'a retiré ou remplacé, écrit de même
  remplace_par_id [→ pieces_de_charge] fichier de la même charge qui le remplace

pieces_deposees : un fichier d'un échange entre la société et son comptable : joint à un message, à une réponse ou à une question, ou déposé hors d'une demande.
  formulaire : motif_classement
  message_id [→ messages] message auquel il se joint
  demande_id [→ demandes_documents] demande de documents à laquelle il répond
  question_id [→ questions_dossier] question du dossier à laquelle il se joint ou répond
  question_piece_id [→ questions_pieces] question sur une pièce à laquelle il répond
  etablissement_id [→ etablissements] établissement que vise le justificatif, ou celui de la pièce pour une réponse à sa question ; vide pour toute 
  sorte [liste(recu, pdf_des_photos)] fichier reçu, ou PDF que PILIQI fait des photos d'un envoi « Une seule pièce »
  facture_papier [booléen] « C'est une facture papier », pour le PDF des photos
  compte_dans_la_place [booléen, obligatoire] compte dans la place des documents de la société, fixé à la réception
  envoi [uuid, obligatoire] fichiers d'un même envoi, dix au plus
  ordre [petit, obligatoire] rang dans l'envoi ; 0 pour le PDF des photos
  nom_fichier [texte, obligatoire] nom du fichier reçu, réécrit avec l'extension de son type
  format [liste(pdf, jpeg, png, heic), obligatoire] type lu dans le contenu de l'original
  taille [grand(1,99999999999), obligatoire] taille de l'original, en octets
  empreinte [texte, obligatoire] empreinte SHA-256 de l'original
  chemin [texte, obligatoire] original gardé octet pour octet dans le stockage objet
  chemin_affichage [texte] copie nettoyée d'une photo, en JPEG pour un HEIC ; vide pour un PDF
  depose_par_nom [texte, obligatoire] nom de l'auteur à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société »
  utilisee_le [instant] première suite que le comptable lui donne, écrite dans la transaction de la charge, de la pièce interne, du ra
  motif_classement [texte] motif écrit de « Classer sans écriture »
  retiree_le [instant] « Retirer », tant que le comptable n'en a rien fait
  retiree_par_id [→ users] propriétaire qui l'a retiré
  retiree_par_nom [texte] son nom à cet instant

pieces_dossier : un fichier du cabinet dans un dossier ou dans le foyer fiscal qui lui est rattaché : élément de vigilance, ancienne lettre de mission papier, pièce jointe d'une
  formulaire : nature, date_piece
  dossier_id [→ dossiers_cabinet] dossier ; vide pour une pièce d'un foyer fiscal
  foyer_id [→ foyers_fiscaux] foyer fiscal, dont le dossier de rattachement peut changer
  nature [liste(vigilance, lettre_papier, feuille, accord_honoraires, paiement_sous_mandat, foyer), obligatoire] ce qu'est la pièce
  lien_id [→ relations_dossier] lien de la relation où se range une pièce de la vigilance ; à la reliaison, elle passe à la nouvelle relation 
  feuille_travail_id [→ feuilles_travail] ligne d'une feuille maîtresse que la pièce justifie
  date_piece [jour] date de l'ancienne lettre papier, ou de l'accord écrit du client
  nom_fichier [texte, obligatoire] nom du fichier reçu, réécrit avec l'extension de son type
  format [liste(pdf, jpeg, png, heic), obligatoire] type lu dans le contenu de l'original
  taille [entier, obligatoire] taille de l'original, en octets
  empreinte [texte, obligatoire] empreinte SHA-256 de l'original
  chemin [texte, obligatoire] original gardé octet pour octet dans l'espace du cabinet
  chemin_affichage [texte] copie nettoyée d'une photo, en JPEG pour un HEIC ; vide pour un PDF
  deposee_par_id [→ users, obligatoire] compte du cabinet qui l'a déposée
  deposee_par_nom [texte, obligatoire] son nom à cet instant

pieces_fournisseur : fichier de la pièce d'une facture d'achat ou d'un avoir fournisseur, ou document joint à côté d'elle.
  formulaire : role, libelle
  facture_achat_id [→ factures_achat] facture d'achat du fichier
  avoir_fournisseur_id [→ avoirs_fournisseur] avoir fournisseur du fichier
  role [liste(piece, document_joint)] fichier de la pièce du fournisseur, ou document à côté d'elle, jamais à sa place
  libelle [liste(bon_de_commande, bon_de_livraison, proces_verbal_reception, echange_fournisseur)] ce qu'est un document joint
  ordre [petit, obligatoire] rang dans la pièce ou parmi les documents joints
  envoi [uuid, obligatoire] fichiers d'un même envoi, dix au plus
  pdf_des_photos [booléen] PDF que PILIQI a fait des photos de l'envoi, gardé à côté d'elles ; il ne compte pas dans la place des documen
  facture_papier [booléen] « C'est une facture papier », pour ce PDF
  copie_lisible [booléen] page oubliée ou copie lisible, ajoutée après la validation
  nom_fichier [texte, obligatoire] nom du fichier reçu, réécrit avec l'extension de son type
  format [liste(pdf, jpeg, png, heic), obligatoire] type lu dans le contenu de l'original
  taille [grand(1,99999999999), obligatoire] taille de l'original en octets, comptée dans la place des documents
  empreinte [texte, obligatoire] empreinte SHA-256 de l'original
  chemin [texte, obligatoire] original gardé octet pour octet dans le stockage objet
  chemin_affichage [texte] copie nettoyée d'une photo ; vide pour un PDF
  recu_le [instant, obligatoire] instant de la réception
  depose_par_id [→ users, obligatoire] compte qui a joint le fichier
  retire_le [instant] retrait ou remplacement dans un brouillon ; le fichier reste gardé et marqué
  retire_par_id [→ users] compte qui l'a retiré ou remplacé
  remplace_par_id [→ pieces_fournisseur] fichier qui le remplace

pieces_paie : un fichier de paie d'un mois et d'un établissement employeur : bulletin, journal de paie, fichier de la DSN ou son compte rendu.
  formulaire : nature, salarie_nom
  depot_id [→ totaux_paie_mois] dépôt de paie ; vide pour une pièce de la DSN jointe à part
  mois [jour, obligatoire] premier jour du mois de la paie
  nature [liste(bulletin, journal_paie, fichier_dsn, compte_rendu_dsn), obligatoire] nature de la pièce
  salarie_nom [texte] salarié d'un bulletin ; vide quand un seul fichier les réunit
  salarie_cle [clé(salarie_nom)] son nom, sans casse ni accents
  nom_fichier [texte, obligatoire] nom du fichier reçu
  chemin [texte, obligatoire] clé du fichier dans le stockage
  taille [grand(1,9223372036854775807), obligatoire] octets
  empreinte [texte, obligatoire] SHA-256 du fichier
  depose_par_nom [texte, obligatoire] auteur du dépôt, son nom à cet instant
  depose_par_qualite [liste(proprietaire, expert_comptable, gestionnaire_paie, signataire), obligatoire] sa qualité

pieces_rachat : fichier joint à une ligne du livre de police (photo d'un objet, bon de rachat, contrat de dépôt ou restitution signés) ou au livre (récépissé de la déclaration 
  formulaire : nature, objet_rachete_id, declaree_le
  nature [liste(photo_objet, bon_signe, contrat_depot, restitution_signee, declaration_demenagement), obligatoire] ce qu'est le fichier
  rachat_id [→ rachats] ligne du livre ; vide pour une pièce du livre
  livre_id [→ livres_police] livre dont le changement de SIRET a été déclaré
  mention_id [→ mentions_rachat] mention qui joint le fichier après l'inscription, ou restitution qu'il signe
  objet_rachete_id [→ objets_rachetes] objet d'une photo
  declaree_le [jour] « Déclaration faite le … », pour un déménagement
  nom_fichier [texte, obligatoire] nom du fichier reçu, réécrit avec l'extension de son type
  format [liste(pdf, jpeg, png, heic), obligatoire] type lu dans le contenu de l'original
  taille [grand(1,10485760), obligatoire] taille de l'original en octets ; elle ne compte pas dans la place des documents
  empreinte [texte, obligatoire] empreinte SHA-256 de l'original, hors de la chaîne du livre
  chemin [texte] original gardé octet pour octet dans le stockage objet ; vide une fois effacé
  chemin_affichage [texte] copie nettoyée d'une photo ; vide pour un PDF ou une fois effacée
  depose_par_id [→ users, obligatoire] compte qui a joint le fichier
  efface_le [instant] effacement du fichier

place_documents : place utilisée par les documents déposés d'une société, et état de ses deux alertes ; la ligne naît avec la société et ne se change que par trois fonctions de l
  formulaire : aucune
  place_utilisee [grand(0,9223372036854775807)] place utilisée, en octets
  seuil_80_le [instant] instant où la place a atteint 80 % de la place comprise ; vidé, et l'alerte prête à repartir, quand elle repas
  seuil_plein_le [instant] instant où la place a été dite pleine ; vidé de même
  seuil_plein_cause [liste(envoi_refuse, envoi_du_comptable, fin_de_stockage)] ce qui l'a dite pleine, dont dépend le texte de l'alerte

presentations_livre : présentation du livre de police à l'autorité, avec le PDF remis et le résultat du contrôle de sa chaîne ; écrite par une fonction de la base, même dans une soci
  formulaire : aucune
  livre_id [→ livres_police, obligatoire] livre présenté
  periode_du [jour, obligatoire] premier jour présenté
  periode_au [jour, obligatoire] dernier jour présenté
  rupture_rang [entier] premier rang où la chaîne des empreintes est rompue ; vide : intacte
  pdf_chemin [texte] PDF remis, dans le stockage objet ; vide une fois effacé
  pdf_efface_le [instant] effacement du PDF
  pdf_empreinte [texte, obligatoire] empreinte SHA-256 du PDF
  auteur_id [→ users, obligatoire] compte qui a présenté le livre

prix_de_vente : chaque prix de vente qu'un produit, un article fabriqué ou un objet d'occasion a eu, avec sa date, son auteur et son origine.
  formulaire : aucune
  produit_id [→ produits, obligatoire] produit de ce prix
  prix_ttc [centimes, obligatoire] prix de vente TTC, en vigueur jusqu'au prix suivant
  origine [liste(achat, inventaire, livre_de_police, fiche), obligatoire] validation d'un achat ou d'un inventaire d'ouverture, livre de police, ou fiche du produit
  auteur_id [→ users, obligatoire] compte qui a fixé ce prix

produits : fiche d'un produit acheté pour la revente, d'un article fabriqué ou préparé par l'entreprise, ou d'un objet d'occasion, avec son prix, son stock et son coût moy
  formulaire : reference, code_barres, nom, taille, couleur, categorie_id, modele_id, unite_id, quantite_nette, unite_mesure, prix_vente_ttc, taux_tva, taux_tva_sur_place, menu, composants_noms, composants_prix_ttc, composants_taux, composants_taux_sur_place, eco_contribution, copie_privee, garantie_legale, denree_alimentaire, prix_impose, pain_ou_riz, premiere_necessite, operation_metier, renove_motif, suivi_stock, seuil_alerte
  sorte [liste(achete, fabrique, occasion), obligatoire] produit né d'un achat ou d'un inventaire d'ouverture, article fabriqué ou préparé, ou objet d'occasion né du l
  reference [texte, obligatoire] référence telle que saisie, ou tirée de la séquence de l'établissement (« P000123 »)
  reference_cle [clé(reference), obligatoire] référence sans casse ni accents
  code_barres [texte] code-barres, que plusieurs produits peuvent partager ; l'IMEI ou le numéro de série d'un objet d'occasion
  nom [texte, obligatoire] nom
  nom_cle [clé(nom), obligatoire] nom sans casse ni accents
  taille [texte] taille
  taille_cle [clé(taille)] taille sans casse ni accents
  couleur [texte] couleur
  couleur_cle [clé(couleur)] couleur sans casse ni accents
  categorie_id [→ categories_produits] catégorie, de sorte « catégorie »
  modele_id [→ categories_produits] modèle qui regroupe ses tailles et ses couleurs, de sorte « modèle »
  unite_id [→ unites_produits] unité de vente ; vide : « unité » (C62)
  quantite_nette [entier] quantité nette du conditionnement, pour le seul prix à l'unité de mesure des étiquettes
  unite_mesure [liste(g, ml, mm)] grammes, millilitres ou millimètres de la quantité nette
  fournisseur_id [→ fournisseurs] fournisseur du dernier achat validé ; vide sans achat ou pour un objet acheté à un particulier
  prix_vente_ttc [centimes] prix de vente TTC ; vide pour un objet d'occasion tant qu'il n'est pas fixé
  prix_a_revoir [booléen] puce « Prix à revoir » : le barème donnerait un autre prix depuis le dernier achat
  taux_tva [taux(0,2000), obligatoire] taux de TVA de la vente ; à emporter dans un établissement « Restauration »
  taux_tva_sur_place [taux(0,2000)] taux sur place, dans un établissement « Restauration » ; vide tant qu'il n'est pas confirmé
  menu [booléen] menu à prix unique ; il ne se vend pas sans ses composants
  composants_noms [liste de texte] noms des composants du menu, dans leur ordre
  composants_prix_ttc [liste de grand] prix TTC à la carte de chacun, en centimes, dans le même ordre
  composants_taux [liste de petit] taux de TVA à emporter de chacun, en centièmes de point
  composants_taux_sur_place [liste de petit] taux de TVA sur place de chacun, en centièmes de point
  eco_contribution [centimes] éco-contribution DEEE TTC d'une unité, comprise dans le prix
  copie_privee [centimes] copie privée TTC d'une unité, comprise dans le prix
  garantie_legale [booléen] « Garantie légale de conformité à mentionner »
  denree_alimentaire [booléen] « Denrée alimentaire ou aliment pour animaux de compagnie revendu en l'état »
  prix_impose [booléen] « Prix imposé (livre) » : jamais tarifé par le barème
  pain_ou_riz [booléen] « Pain ou riz », exonéré d'office en Guadeloupe, en Martinique et à La Réunion
  premiere_necessite [booléen] « Produit de première nécessité (liste de l'art. 50 duodecies) »
  operation_metier [booléen] « Opération métier (CIBS L. 233-11) » d'un article fabriqué
  regime_tva [liste(normal, marge)] régime de revente d'un objet d'occasion
  renove_motif [texte] motif de « Rénové ou transformé : n'est plus un bien d'occasion » ; vide : la case est décochée
  objet_rachete_id [→ objets_rachetes] objet du livre de police dont le produit est né
  en_depot [booléen] objet en dépôt-vente, hors de la valeur du stock
  etat_registre [liste(en_atelier, reserve)] état d'un objet d'occasion au registre des objets, sans effet sur le stock ; vide quand il est en vente
  suivi_stock [booléen, obligatoire] stock suivi : jamais pour un article fabriqué, toujours pour un objet d'occasion
  stock_quantite [entier] somme du grand livre du stock, écrite par ses seuls mouvements
  cout_moyen_ht [grand(0,99999999999999)] coût moyen pondéré HT en dix-millièmes d'euro, écrit par les seuls mouvements ; le prix d'achat d'un objet d'o
  cout_dernier_achat_ht [grand(0,99999999999999)] coût d'entrée unitaire du dernier achat validé, à défaut de l'inventaire d'ouverture, en dix-millièmes d'euro 
  seuil_alerte [entier] stock auquel l'alerte part
  dernier_comptage_le [jour] date de la dernière fiche de comptage validée qui l'a compté
  derniere_vente_le [instant] sa dernière vente émise
  marge_ht [calculé centimes : `CASE WHEN regime_tva = 'marge' AND prix_vente_ttc * 100 > cout_moyen_ht THEN round((prix_v] marge HT d'une unité ; vide sans prix ou sans coût
  marge_sans_tva [calculé centimes : `prix_vente_ttc - round(cout_moyen_ht / 100.0)`] la même quand la société vend sans TVA
  archive_le [instant] archivage : il n'est plus proposé et se restaure

questions_pieces : une question du comptable à la société sur une pièce d'un établissement, et sa réponse ; les fichiers de la réponse sont dans `pieces_deposees`.
  formulaire : texte, echeance, reponse
  etablissement_id [→ etablissements, obligatoire] établissement de la pièce, copié de son suivi ; toute lecture se filtre par lui
  suivi_piece_id [→ suivis_pieces_cabinet, obligatoire] pièce visée, par son suivi
  piece_nom [texte, obligatoire] nature, numéro et date de la pièce, que lit encore l'équipe d'un dossier au lien terminé
  texte [texte, obligatoire] question
  statut [liste(posee, repondue, close, close_lien_termine)] « Posée », « Répondue », « Close » quand sa pièce est marquée « Traitée », ou « Close, lien terminé »
  echeance [jour, obligatoire] date attendue, au calendrier du territoire du siège de la société
  relancee_le [instant] dernière relance, une par jour au plus
  reponse [texte] réponse de la société ; vide quand elle répond par une pièce jointe seule
  repondue_le [instant] instant de la réponse
  repondue_par_id [→ users] compte de la société qui a répondu
  repondue_par_nom [texte] son nom à cet instant
  posee_par_nom [texte, obligatoire] nom de l'auteur à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société »
  close_le [instant] close avec le marquage de sa pièce, ou à la fin du lien

rachats : inscription au livre de police, au moment où la ligne se crée : achat, reprise, échange, don ou dépôt d'un à vingt objets, avec l'identité de la personne qui ve
  formulaire : nature, premier_rachat_id, ligne_achat_id, vendeur_qualite, vendeur_denomination, vendeur_siege, vendeur_nom, vendeur_prenoms, vendeur_domicile, representant_qualite, piece_nature, piece_numero, piece_delivree_le, piece_autorite, majeur, consentant_nom, consentant_prenoms, consentant_qualite, consentant_piece_nature, consentant_piece_numero, consentant_piece_delivree_le, consentant_piece_autorite, mesure_protection, provenance, prix, estimation, lot_heterogene, mode_reglement, titulaire_compte
  livre_id [→ livres_police, obligatoire] livre de l'établissement
  nature [liste(achat, reprise, echange, don, depot)] nature de l'opération
  premier_rachat_id [→ rachats] première inscription du lot dont celle-ci est la suite
  ligne_achat_id [→ lignes_achat] ligne « Lot d'occasion » de la facture d'un entrepreneur individuel ou d'une personne morale, son fournisseur
  vendeur_qualite [liste(particulier, entrepreneur_individuel, personne_morale), obligatoire] qualité de la personne qui vend ou qui dépose
  vendeur_denomination [texte] dénomination d'une personne morale
  vendeur_siege [texte] siège d'une personne morale
  vendeur_nom [texte] nom de la personne, ou du représentant présent d'une personne morale
  vendeur_prenoms [texte] ses prénoms
  vendeur_domicile [texte] son domicile
  representant_qualite [texte] qualité du représentant d'une personne morale
  piece_nature [liste(carte_identite, passeport, titre_sejour, permis_conduire)] nature de la pièce d'identité produite
  piece_numero [texte] son numéro
  piece_delivree_le [jour] sa date de délivrance
  piece_autorite [texte] autorité qui l'a établie
  majeur [booléen] « La personne qui vend est majeure, ou mineure émancipée » ; vide pour un professionnel qui ne dépose pas
  consentant_nom [texte] nom du père, de la mère ou du tuteur qui consent pour un mineur
  consentant_prenoms [texte] ses prénoms
  consentant_qualite [liste(pere, mere, tuteur)] sa qualité
  consentant_piece_nature [liste(carte_identite, passeport, titre_sejour, permis_conduire)] nature de sa pièce d'identité
  consentant_piece_numero [texte] son numéro
  consentant_piece_delivree_le [jour] sa date de délivrance
  consentant_piece_autorite [texte] autorité qui l'a établie
  titulaire_compte [texte] titulaire du compte crédité, exigé pour un achat pour la matière payé par virement
  vendeur_cle [calculé texte : `public.sans_casse_ni_accents(coalesce(vendeur_denomination || ' ', '') || coalesce(vendeur_no, obligatoire] nom cherché, sans casse ni accents
  empreinte_identite [texte] empreinte SHA-256 de l'identité, à part de la chaîne, effacée avec elle
  identite_effacee_le [instant] effacement de l'identité, de celle de qui consent et du titulaire du compte
  mesure_protection [texte] « Mesure de protection (code du patrimoine) »
  provenance [texte] provenance déclarée par la personne qui vend
  prix [centimes] prix de l'inscription, reprise comprise ; 0 pour un don, un échange sans vente de PILIQI et un dépôt
  prix_ht [centimes] sa part du HT d'un lot facturé avec TVA ; vide sinon
  estimation [centimes] valeur vénale du lot d'un échange ou d'un don, quand elle n'est pas donnée objet par objet
  lot_heterogene [booléen] lot dont la nature des objets était inconnue à l'achat : un objet peut y prendre un prix d'achat réputé à sa v
  mode_reglement [liste(especes, cheque, virement, reprise)] mode de règlement convenu ; les règlements faits se notent dans les paiements ; vide sans prix
  inscrit_par_id [→ users, obligatoire] compte qui a inscrit
  rang [entier, obligatoire] rang dans la chaîne du livre
  empreinte [texte, obligatoire] empreinte SHA-256 de ce qui reste après l'effacement et de l'empreinte précédente du livre

rapprochements_bancaires : un état de rapprochement arrêté d'un compte bancaire, à la date de fin d'un relevé.
  formulaire : explication
  releve_id [→ releves_bancaires, obligatoire] relevé
  compte_bancaire_id [→ comptes_bancaires_societe, obligatoire] compte bancaire du relevé
  arrete_au [jour, obligatoire] date de fin du relevé
  solde_releve [centimes, obligatoire] solde du relevé, positif quand la banque doit à la société
  operations_non_affectees [centimes, obligatoire] somme des opérations du relevé pas encore affectées, entrées moins sorties
  ecritures_absentes [centimes, obligatoire] somme des écritures du compte de banque absentes du relevé, débits moins crédits
  solde_comptable [centimes, obligatoire] solde du compte de banque, débits moins crédits
  ecart [calculé centimes : `(solde_releve - operations_non_affectees) - (solde_comptable - ecritures_absentes)`, obligatoire] écart
  explication [texte] explication écrite, exigée quand l'écart n'est pas nul
  arrete_par_nom [texte, obligatoire] nom de qui l'arrête, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société »

recus_paiement : reçu numéroté remis au client pour un paiement, une contre-passation, un remboursement, un acompte ou une indemnité gardée sur un dépôt ; un reçu d'acompte suit
  formulaire : aucune
  numero [texte, obligatoire] numéro de la série de sa nature : « RP », « RR », « RAC » ou « IND »
  nature [liste(paiement, remboursement, acompte, indemnite), obligatoire] nature du reçu, qui donne sa série
  client_id [→ clients, obligatoire] client
  emis_le [jour, obligatoire] jour de l'émission, au calendrier de l'établissement
  montant [centimes, obligatoire] montant du reçu, TTC pour un acompte ; négatif pour une contre-passation
  auteur_id [→ users] compte qui l'a émis ; vide pour un paiement en ligne et sa contre-passation
  auteur_nom [texte] son nom à cet instant
  devis_id [→ devis] devis dont le reçu est l'acompte
  lettre_mission_id [→ lettres_mission] lettre de mission dont le reçu est la provision sur honoraires, dans un établissement d'un cabinet
  honoraire_a_facturer_id [→ honoraires_a_facturer] provision d'« Honoraires à facturer » que le reçu constate
  contrat_location_id [→ contrats_location] contrat dont le reçu est la part taxable d'un versement, ou l'indemnité
  acompte_non_impute [centimes] part encaissée d'un acompte encore ni déduite d'une facture ni constatée par un avoir d'acompte ; une contre-p
  reste_du [centimes] part déjà déduite d'une facture dont l'encaissement a été contre-passé, encore due par le client
  provision_repartie_le [jour] répartition d'une provision notée à la fin du lien avec le client
  provision_gardee [centimes] part de cette provision gardée par le cabinet, qui ne s'impute jamais
  pdf_chemin [texte] PDF archivé du reçu, clé tirée au hasard dans l'espace de l'établissement ; il garde l'identité imprimée
  pdf_empreinte [texte] empreinte SHA-256 de ce PDF

regimes_tva_societe : les réglages fiscaux datés de la société, une ligne par réglage et par date d'effet ; une saisie fausse s'annule par une ligne d'annulation.
  formulaire : reglage, objet, valeur, date_effet, raison, motif_annulation, piece_nom
  reglage [liste(regime_tva, rythme_ca3, option_debits, motif_exoneration, franchise_certifiee, franchise_depassee, profe, obligatoire] réglage que la ligne pose
  objet [texte] clé du motif d'exonération déclaré ou retiré ; vide pour tout autre réglage
  valeur [texte] valeur du réglage à partir de sa date ; vide pour une annulation
  date_effet [jour, obligatoire] premier jour civil où la valeur s'applique, à minuit local de chaque établissement
  raison [liste(premier_choix, choix, option, plafond_depasse, administration, repertoire, office)] origine de la valeur ; repertoire et office sont écrits par PILIQI ; vide pour une annulation
  saisi_par_id [→ users] propriétaire ou administrateur autorisé ; vide pour une ligne écrite par PILIQI
  saisi_par_nom [texte] son nom à cet instant
  annule_id [→ regimes_tva_societe] ligne que celle-ci annule
  motif_annulation [texte] raison de l'annulation
  piece_nom [texte] nom de la pièce jointe (demande au service des impôts, ou sa réponse)

reglages_dates : valeur datée d'un réglage de l'établissement (fond de caisse, remise de fidélité, barème du prix de vente, ses paliers et leurs mots-clés) ; la valeur en vigueu
  formulaire : valeur, effet_le, bareme_automatique, bareme_arrondi, borne, mots_cles
  cle [liste(fond_de_caisse, fidelite_seuil_ht, fidelite_taux, bareme, bareme_palier), obligatoire] réglage
  valeur [grand(0,99999999999)] centimes pour le fond de caisse et le seuil de fidélité, centièmes de point pour le taux de la remise de fidél
  bareme_automatique [booléen] le barème calcule le prix de vente ; rempli pour un barème seul
  bareme_arrondi [liste(aucun, prix_en_9, euro, multiple_de_5)] formule d'arrondi du prix de vente ; remplie pour un barème seul
  bareme_id [→ reglages_dates] barème du palier
  borne [centimes] prix d'achat HT que le palier n'atteint pas
  mots_cles [liste de texte] mots-clés du palier, tels que saisis, de 2 à 60 caractères chacun ; vide, le palier vaut pour tous les produit
  effet_le [jour, obligatoire] premier jour où la valeur vaut
  auteur_id [→ users, obligatoire] compte qui l'a enregistrée
  auteur_nom [texte, obligatoire] son nom à cet instant

releves_bancaires : un relevé importé d'un compte bancaire, avec son fichier ; un relevé importé pour « Recettes et dépenses » ne nourrit ni la banque ni le rapprochement.
  formulaire : compte_bancaire_id, nom_fichier
  compte_bancaire_id [→ comptes_bancaires_societe, obligatoire] compte bancaire
  usage [liste(banque, recettes_et_depenses)] banque de la société, ou seul outil « Recettes et dépenses » du comptable
  format [liste(camt053, ofx, cfonb120, csv), obligatoire] format lu dans son contenu
  periode_du [jour, obligatoire] premier jour
  periode_au [jour, obligatoire] dernier jour
  solde_debut [centimes] solde au premier jour, positif quand la banque doit à la société ; vide quand le fichier n'en donne pas
  solde_fin [centimes] solde au dernier jour, de même signe ; vide quand le fichier n'en donne pas
  nombre_operations [entier, obligatoire] opérations du fichier
  nom_fichier [texte, obligatoire] nom du fichier reçu, nettoyé
  taille [entier, obligatoire] taille en octets ; elle ne compte pas dans la place des documents
  empreinte [texte, obligatoire] empreinte SHA-256 du fichier
  chemin [texte, obligatoire] fichier gardé dans le stockage objet, clé tirée au hasard dans l'espace de la société
  analysee_le [instant, obligatoire] contrôle antivirus qui n'a rien trouvé, avant l'enregistrement
  importe_par_nom [texte, obligatoire] nom de qui l'importe, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société »

remboursements_credit_tva : la demande de remboursement d'un crédit de TVA que porte la ligne 26 d'une déclaration, et la décision du service des impôts.
  formulaire : decidee_le, accorde, refuse_forme, refuse_fond, reprise_du, reprise_au, piece_nom
  declaration_id [→ declarations_fiscales, obligatoire] déclaration dont la ligne 26 porte la demande
  periode_du [jour, obligatoire] premier jour de sa période
  periode_au [jour, obligatoire] dernier jour de sa période
  montant [centimes, obligatoire] remboursement demandé, sorti de la chaîne du report
  demandee_le [jour, obligatoire] date de dépôt de la déclaration
  etat [liste(demandee, accordee, refusee, annulee)] accordée en tout ou en partie, refusée en entier, ou annulée quand la ligne 26 de la période change
  decidee_le [jour] date de la décision du service des impôts
  accorde [centimes] part accordée, imputée sur une dette fiscale comprise
  refuse_forme [centimes] part refusée pour irrecevabilité en la forme, qui revient au crédit à reporter
  refuse_fond [centimes] part refusée au fond, qui ne revient pas
  reprise_du [jour] premier jour de la période dont la CA3 reprend la part refusée en la forme
  reprise_au [jour] dernier jour de cette période
  piece_nom [texte] nom de la réponse de l'administration jointe
  annulee_le [instant] annulation de la demande, sa décision gardée
  decide_par_nom [texte] nom de qui a noté la décision, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la so

repartitions_encaissements : ce que chaque événement encaisse ou déplace d'une facture, d'un ticket ou d'un acompte, par part et par taux, calculé une fois et gardé.
  formulaire : aucune
  facture_id [→ factures] facture ou ticket dont les parts bougent ; pour l'emploi d'un crédit, une ligne sur le document qu'il règle et
  recu_paiement_id [→ recus_paiement] reçu d'un acompte, avant sa facture finale
  paiement_allocation_id [→ paiement_allocations] événement : imputation d'un paiement, sa contre-passation, ou emploi d'un crédit d'avoir après son émission
  avoir_id [→ avoirs] événement : émission d'un avoir, avec ce qu'elle impute aussitôt
  facture_finale_id [→ factures] événement : émission de la facture finale, qui répartit de nouveau ses acomptes et les régularise
  paiement_id [→ paiements] événement sans imputation : encaissement d'un acompte sur son reçu, sa contre-passation, ou remboursement noté
  part [liste(service, marge, bien, service_sans_tva, bien_sans_tva, debours, taxe_sejour), obligatoire] part du document, dans l'ordre de la répartition
  sans_droit_a_deduction [booléen] service ou bien exonéré par un motif sans droit à déduction, ce que dit le motif ; il suit ceux qui ouvrent ce
  territoire [liste(metropole, corse, guadeloupe, martinique, reunion, guyane, mayotte, saint_martin, saint_barthelemy, sain, obligatoire] territoire dont les taux s'appliquent à la part
  taux_tva [taux(0,2700), obligatoire] taux de TVA, de TGCA ou du pays du client ; pour la marge, taux du bien neuf
  pays_oss [texte] pays du client d'une part du guichet unique
  ttc [centimes, obligatoire] part encaissée cumulée après l'événement, moins celle gardée à l'événement précédent
  tva [centimes, obligatoire] TVA cumulée après l'événement, moins celle gardée à l'événement précédent ; pour la marge, celle de la marge
  base [calculé centimes : `ttc - tva`] base hors taxe
  jour [jour, obligatoire] jour de l'événement, au calendrier de l'établissement : réception du paiement, émission de l'avoir ou de la fa
  exigible_le [jour] jour où cette TVA devient exigible, ou se minore, celui de l'événement ; pour un service ou un bien sans TVA, 

revisions_cycle : la feuille maîtresse d'un cycle dans la révision d'un exercice d'un dossier : la version du réglage qu'elle suit et sa conclusion ; ses soldes se lisent chez le
  formulaire : conclusion
  dossier_id [→ dossiers_cabinet, obligatoire] dossier
  exercice_clos_le [jour, obligatoire] date de clôture de l'exercice révisé, qui le désigne chez le client
  code [texte, obligatoire] repère du cycle dans le réglage du cabinet
  cycle_revision_id [→ cycles_revision] version du cycle, fixée au premier visa de l'exercice ; vide, le réglage en vigueur vaut
  revue_analytique_id [→ reglages_cabinet] pourcentage de la revue analytique, fixé au même visa ; vide quand le cabinet n'en a réglé aucun
  conclusion [texte] conclusion du cycle
  conclue_le [instant] dernière écriture de la conclusion
  conclue_par_id [→ users] son auteur
  conclue_par_nom [texte] son nom à cet instant

sequences_documents : dernier numéro donné de chaque série de numérotation de l'établissement, année par année, sans trou.
  formulaire : aucune
  serie [liste(fac, tk, av, dev, rp, rr, rac, ind, acc, ctr, bc, z, clm, cle, ach, avf, inv, res, cmp, cas, produit, oc, obligatoire] série : facture, ticket, avoir, devis, reçus de paiement, de remboursement, d'acompte et d'indemnité, acceptat
  annee [petit] année civile de la série au calendrier de l'établissement ; vide pour les références de produits et les numéro
  dernier_numero [entier] dernier numéro donné, verrouillé et avancé dans la transaction qui émet le document

societes : une ligne par inscription d'un SIREN, entreprise ou cabinet d'expertise comptable ; toutes les données d'une société s'y rattachent.
  formulaire : jour_depot_ca3, raison_sociale, forme_juridique, forme_juridique_autre, societe_commerciale, capital_social, capital_variable, en_liquidation, liquidateurs, immatriculation, numero_tva, numero_tgca, siege_adresse, siege_complement_adresse, siege_code_postal, siege_ville, representant_legal, mediateur_nom, mediateur_site, assurance_assureur, assurance_adresse, assurance_contrat, assurance_couverture, mois_fin_exercice
  siren [texte, obligatoire] numéro SIREN ; seule la procédure de l'éditeur corrige un SIREN erroné ou usurpé
  type [liste(entreprise, cabinet), obligatoire] entreprise, ou cabinet d'expertise comptable ; choisi à l'inscription, définitif
  statut [liste(active, suspendue, resiliee, revoquee)] état de la société ; la lecture seule vient de tout état autre que active
  code_activite [texte] code d'activité de l'entreprise, tel que le répertoire Sirene le donne
  nomenclature_activite [liste(naf_rev2, naf_2025)] nomenclature de ce code
  raison_sociale [texte] dénomination, ou nom de l'entrepreneur individuel
  raison_sociale_cle [clé(raison_sociale)] dénomination sans casse ni accents, pour la recherche
  forme_juridique [liste(sarl, eurl, sas, sasu, sa, sca, se, snc, scs, sel, scp, scm, sci, gie, cooperative, association, indivis] forme juridique ; elle ne change que les mentions d'identité des documents
  forme_juridique_autre [texte] nom de la forme, quand elle est « autre »
  societe_commerciale [booléen] une forme « autre » est-elle une société commerciale, dont les documents portent le capital
  categorie_juridique_insee [texte] catégorie juridique que donne le répertoire Sirene
  capital_social [centimes] capital social
  capital_variable [booléen] capital variable, imprimé après le capital
  en_liquidation [booléen] mention « Société en liquidation », ou « En liquidation judiciaire » pour un entrepreneur individuel, imprimée
  liquidateurs [texte] nom du ou des liquidateurs, imprimé après la mention
  immatriculation [texte] registre et ville d'immatriculation
  numero_tva [texte] numéro de TVA intracommunautaire
  numero_tgca [texte] numéro d'identification TGCA, exigé avant la première vente d'un établissement de Saint-Martin
  debut_activite_le [jour] jour du début d'activité que donne le répertoire Sirene ; il ramène à l'année les plafonds de la première anné
  siege_adresse [texte] voie du siège, ou de l'entreprise pour un entrepreneur individuel
  siege_complement_adresse [texte] complément de cette adresse
  siege_code_postal [texte] code postal du siège
  siege_ville [texte] ville du siège
  representant_legal [texte] nom du représentant légal
  mediateur_nom [texte] médiateur de la consommation, imprimé au pied d'un devis à un particulier
  mediateur_site [texte] adresse du site du médiateur
  assurance_assureur [texte] assureur de l'assurance professionnelle
  assurance_adresse [texte] adresse de l'assureur
  assurance_contrat [texte] numéro du contrat
  assurance_couverture [texte] couverture géographique
  mois_fin_exercice [petit] mois de fin d'exercice ; après la première vente, seule la procédure de l'éditeur le change
  types_de_charge_habituels [json] clés des types de charge de PILIQI que la société coche « habituels »
  jour_depot_ca3 [petit] jour habituel de dépôt de la CA3, que la société lit dans son espace professionnel et saisit si elle le veut
  essai_fini_le [jour] dernier jour de l'essai gratuit, le quatorzième après la création, au calendrier du siège ; vide pour une soci
  siren_pris_le [instant] instant où la société prend son SIREN : son premier paiement réussi, la demande du courrier par un cabinet, ou
  validee_le [instant] instant de la validation, qui ouvre les opérations commerciales
  close_le [instant] instant de la clôture d'une inscription jamais validée, qui libère le SIREN
  motif_cloture [liste(delai_expire, depart, refus, type_errone)] raison de cette clôture
  verification_conservee_jusqu_au [instant] terme de garde des preuves de la vérification, cinq ans après la fin de la relation
  export_complet_livre_le [instant] livraison de l'export complet de la société qui part
  instruction_depart [liste(effacer_maintenant, garder_jusqu_aux_delais)] choix du propriétaire après l'export complet ; vide vaut la garde jusqu'aux délais légaux
  instruction_depart_le [instant] instant de ce choix
  instruction_depart_par_id [→ users] propriétaire qui a choisi
  instruction_depart_par_nom [texte] son nom à cet instant
  effacee_le [instant] instant de l'effacement des données de la société, posé par la fonction unique des effacements

soldes_comptes_jour : débit et crédit des lignes validées d'un jour, par compte, compte auxiliaire et journal ; écrits par une fonction de la base dans la transaction de chaque valid
  formulaire : aucune
  exercice_id [→ exercices, obligatoire] exercice
  compte_id [→ comptes, obligatoire] compte
  tiers_id [→ tiers] compte auxiliaire ; vide pour un compte qui n'en a pas
  journal_id [→ journaux, obligatoire] journal ; l'établissement de la ligne est le sien, le siège pour un journal de la société
  jour [jour, obligatoire] date des écritures
  debit [centimes] somme des débits
  credit [centimes] somme des crédits

suivis_pieces_cabinet : l'état d'une pièce d'un établissement pour le comptable de la société, « À traiter », « Question » ou « Traitée », une ligne par pièce quel que soit le comptabl
  formulaire : statut
  facture_id [→ factures] facture ; un ticket n'a pas d'état à lui, la clôture de sa journée le porte
  avoir_id [→ avoirs] avoir d'un client
  paiement_id [→ paiements] encaissement, paiement d'un rachat ou règlement d'un déposant
  cloture_caisse_id [→ clotures_caisse] clôture de caisse, avec les ventes au comptoir de sa journée
  facture_achat_id [→ factures_achat] facture d'achat, rachat à un particulier et facture du dépôt-vente compris
  avoir_fournisseur_id [→ avoirs_fournisseur] avoir d'un fournisseur
  jour_piece [jour, obligatoire] jour de la pièce, au calendrier de l'établissement
  statut [liste(a_traiter, question, traitee)] état ; « Question » dure jusqu'à « Traitée », même après la réponse
  retour [liste(mois_deja_traite, fichier_ajoute, correction, remise)] pourquoi la pièce est « À traiter » : née dans un mois déjà traité, fichier ajouté, mention de correction sur 
  traitee_le [instant] instant du marquage « Traitée »
  traitee_par_nom [texte] nom de qui l'a marquée, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société »

suspensions_societe : suspension d'une société, pour impayé ou par l'éditeur, ou d'un seul de ses établissements par l'éditeur, avec la mise en demeure qui la précède ; un jour suspe
  formulaire : aucune
  motif [liste(impaye, securite, fraude, autorite, demande_representant), obligatoire] impayé, ou, par l'éditeur, sécurité, fraude ou usage contraire aux conditions, décision d'une autorité ou de j
  facture_editeur_id [→ factures_editeur] facture de PILIQI restée due, pour un impayé ; sa mise en demeure est dans relances_factures_editeur
  mise_en_demeure_le [instant] mise en demeure de huit jours envoyée par l'éditeur ; vide pour un impayé, et pour une suspension sans préavis
  debut_le [instant] début de la suspension ; vide pendant la mise en demeure
  levee_le [instant] levée, ou fin de la mise en demeure restée sans suite
  motif_levee [liste(paiement, editeur, resolution, revocation, sans_suite)] reste dû des factures échues payé, levée par l'éditeur, contrat résolu, société révoquée, ou mise en demeure c

tarifs_propres : forfait propre d'une société, que l'éditeur lui accorde par un accord écrit : ses prix datés, à la place des prix publics ; ses fonctions restent au prix public
  formulaire : aucune
  debut [jour, obligatoire] premier jour, celui que dit l'accord
  fin [jour] dernier jour ; vide tant que rien ne l'arrête ; un jour à venir est un retrait qui s'annule encore
  accord_le [jour] jour de l'accord écrit avec la société ; vide pour un prix que l'éditeur change de lui-même et annonce trois m
  prix_forfait_ht [centimes, obligatoire] prix HT du forfait par mois
  plafond_ht [centimes, obligatoire] le plus que coûtent par mois le forfait et les fonctions
  factures_comprises [entier, obligatoire] factures comprises par mois
  place_comprise_octets [grand(0,1125899906842624), obligatoire] place comprise des documents déposés, en octets
  prix_facture_au_dela_ht [centimes, obligatoire] prix HT d'une facture au-delà
  prix_etablissement_ht [centimes, obligatoire] prix HT d'un établissement en plus par mois
  prix_compte_ht [centimes, obligatoire] prix HT d'un compte en plus par mois
  prix_commission_ttc [centimes, obligatoire] prix TTC de la commission d'un paiement en ligne, somme que Stripe retient ; zéro : aucune commission
  quitte_par_id [→ users] propriétaire qui revient au forfait public ; vide quand l'éditeur l'arrête ou qu'un autre accord le remplace

taux_factures_achat : base et TVA de chaque taux d'une facture d'achat ou d'un avoir fournisseur, telles que les écrit la pièce.
  formulaire : taux_tva, base_ht, montant_tva
  facture_achat_id [→ factures_achat] facture d'achat
  avoir_fournisseur_id [→ avoirs_fournisseur] avoir fournisseur
  taux_tva [taux(0,2700), obligatoire] taux de TVA
  base_ht [centimes, obligatoire] HT du taux, escompte déduit
  montant_tva [centimes, obligatoire] TVA retenue : celle de la pièce, ou celle que la société autoliquide
  tva_proposee [centimes, obligatoire] TVA que PILIQI a proposée ; l'écart avec la TVA retenue se compare à la tolérance
  tva_deductible [centimes] part déductible : toute la TVA retenue, ou rien quand elle ne se récupère pas
  ecart_confirme_le [instant] instant où un écart au-delà de la tolérance est confirmé
  ecart_confirme_par_id [→ users] compte qui l'a confirmé

tetes_registre_fiscal : la dernière ligne de chaque suite du registre signé d'un établissement, ligne que verrouille le geste qui en ajoute une.
  formulaire : aucune
  sequence_tickets [grand(0,9223372036854775807)] rang de la dernière ligne des tickets ; 0 avant la première
  empreinte_tickets [texte] son empreinte
  sequence_factures [grand(0,9223372036854775807)] rang de la dernière ligne des factures ; 0 avant la première
  empreinte_factures [texte] son empreinte
  sequence_avoirs [grand(0,9223372036854775807)] rang de la dernière ligne des avoirs ; 0 avant la première
  empreinte_avoirs [texte] son empreinte
  sequence_paiements [grand(0,9223372036854775807)] rang de la dernière ligne des paiements ; 0 avant la première
  empreinte_paiements [texte] son empreinte
  sequence_clotures [grand(0,9223372036854775807)] rang de la dernière ligne des clôtures ; 0 avant la première
  empreinte_clotures [texte] son empreinte
  sequence_evenements [grand(0,9223372036854775807)] rang de la dernière ligne des événements ; 0 avant la première
  empreinte_evenements [texte] son empreinte
  dernier_horodatage [instant] heure de la dernière ligne, toutes suites ; aucune opération ne s'horodate avant elle
  derniere_journee [jour] dernière journée clôturée

totaux_a_encaisser : total des factures, et des acomptes redevenus dus sur leur reçu, à encaisser d'un établissement, par vendeur, jour d'échéance et nature, tenu dans la transactio
  formulaire : aucune
  vendeur_id [→ users, obligatoire] vendeur des factures
  jour_echeance [jour] échéance, ou jour de la contre-passation pour un reçu d'acompte ; vide pour une retenue de garantie dont l'éch
  nature [liste(facture, retenue), obligatoire] restant dû de la facture ou du reçu d'acompte, ou la retenue de garantie de la facture, comptée à part
  nombre [entier] factures et reçus d'acompte qui ont un restant dû
  restant_du [centimes] leur restant dû
  nombre_contre_passe [entier] dont ceux qui ont un paiement contre-passé
  restant_du_contre_passe [centimes] dont restant dû de celles-ci

totaux_a_payer : total des achats à payer d'un établissement par jour d'échéance, tenu dans la transaction de chaque validation, avoir, affectation d'une opération de banque, pa
  formulaire : aucune
  jour_echeance [jour] échéance ; vide pour un achat sans échéance
  nombre [entier] achats à payer
  restant_a_payer [centimes] leur restant à payer

totaux_achats_jour : achats validés et avoirs fournisseur émis d'un jour par fournisseur, leur TVA déductible par taux, et le prix d'achat des objets entrés sur la marge, ou retirés
  formulaire : aucune
  jour [jour, obligatoire] date de l'achat ou du retour ; pour la TVA, jour où elle devient déductible ou se réduit ; pour la marge, jour
  fournisseur_id [→ fournisseurs] fournisseur ; vide pour une personne qui vend ou un déposant
  nature [liste(document, tva, marge), obligatoire] documents du jour, TVA d'un taux, ou objets sur la marge d'un taux
  taux_tva [taux(0,2700)] taux de la TVA déductible, ou du bien neuf ; vide pour les documents
  achats [entier] achats validés
  achats_ht [centimes] leur HT
  avoirs [entier] avoirs fournisseur émis
  avoirs_ht [centimes] leur HT, en positif
  tva_deductible [centimes] TVA déductible du taux, avoirs déduits
  prix_achat_marge [centimes] prix d'achat des objets entrés sur la marge, corrections et avoirs déduits
  prix_achat_retire [centimes] prix d'achat des objets exportés ou vendus « TVA sur le prix total », que la marge globale retire des achats, 

totaux_avoirs_ouverts : crédit d'avoir qui reste à utiliser, par bon d'avoir et par client, écrit dans la transaction de chaque avoir, utilisation et remboursement.
  formulaire : aucune
  avoir_id [→ avoirs] bon d'avoir du client comptoir
  client_id [→ clients] client dont le total réunit les crédits
  nombre [entier] avoirs au crédit restant non nul
  montant [centimes] crédit restant

totaux_clients_jour : ventes à un client en un jour, avoirs déduits, écrites à l'émission.
  formulaire : aucune
  jour [jour, obligatoire] jour au calendrier de l'établissement
  client_id [→ clients, obligatoire] client
  ht [centimes] HT net

totaux_depots_jour : mouvements et état du dépôt-vente d'un établissement pour un jour, tenus dans la transaction de chaque réception, vente, avoir, règlement, restitution, casse et
  formulaire : aucune
  jour [jour, obligatoire] jour, dans le calendrier de l'établissement
  recus [entier] objets reçus en dépôt ce jour
  vendus [entier] objets vendus ce jour, avoirs déduits
  rendus [entier] objets rendus à leur déposant ce jour
  en_depot [entier, obligatoire] objets en dépôt à la fin du jour
  estimation_en_depot [centimes, obligatoire] leur estimation
  somme_due [centimes, obligatoire] somme due aux déposants à la fin du jour, pas encore réglée
  somme_reglee [centimes] somme réglée ce jour, contre-passations déduites

totaux_encaissements_jour : encaissements d'un établissement par jour, vendeur et mode, chaque sorte à part, tenus dans la transaction de chaque paiement, contre-passation, imputation d'un
  formulaire : aucune
  jour [jour, obligatoire] jour de l'enregistrement, au calendrier de l'établissement
  vendeur_id [→ users] compte qui a enregistré ; vide pour un paiement en ligne
  mode [liste(virement, cheque, especes, carte_bancaire, prelevement, titres_restaurant, cheques_vacances, paiement_en, obligatoire] mode du paiement ; « avoir » pour le crédit d'avoir utilisé
  encaisse [centimes] encaissements, sans déduire les contre-passations
  contre_passe [centimes] encaissements contre-passés ce jour-là, en positif
  credit_avoir_utilise [centimes] crédit d'avoir utilisé, moins celui qu'une contre-passation rend
  rembourse [centimes] remboursements notés, moins ceux contre-passés ce jour-là
  depots_recus [centimes] dépôts de garantie reçus, contre-passations déduites
  depots_rendus [centimes] dépôts rendus, de même
  depots_gardes [centimes] parts de dépôts gardées en indemnité, de même ; celle qui règle une facture est un encaissement du mode « Dépô

totaux_micro_jour : cumuls d'un jour des ventes et des recettes d'une entreprise individuelle, au régime micro comme au réel, que l'année civile additionne et compare aux plafonds 
  formulaire : aucune
  jour [jour, obligatoire] jour du document pour les ventes, de l'encaissement ou du remboursement pour les recettes, au calendrier de l'
  ventes_ht [centimes] micro-BIC : HT de toutes les ventes émises, avoirs déduits ; une ligne sur la marge y compte pour son chiffre 
  services_ht [centimes] part des services, hors la restauration sur place et la nuitée d'un hôtel de tourisme
  meubles_ht [centimes] part des nuitées d'un meublé de tourisme « non classé » ou « en attente de classement »
  recettes_ht [centimes] micro-BNC : base HT encaissée, prise dans `repartitions_encaissements`, contre-passations et remboursements no

totaux_paie_mois : un dépôt des pièces de paie d'un mois pour un établissement employeur, avec ses totaux établis au dépôt et jamais recalculés.
  formulaire : mois, cotisations_patronales
  mois [jour, obligatoire] premier jour du mois de la paie
  remplace_id [→ totaux_paie_mois] dépôt du même mois que celui-ci remplace
  remplace_le [instant] instant où un autre dépôt l'a remplacé ; vide tant qu'il vaut
  effectif [entier, obligatoire] salariés du dépôt
  brut [centimes, obligatoire] somme des bruts de ses lignes
  cotisations_salariales [centimes, obligatoire] somme de ses lignes
  cotisations_patronales [centimes, obligatoire] total du journal de paie
  prelevement_source [centimes, obligatoire] somme de ses lignes
  net [centimes, obligatoire] somme de ses lignes
  depose_par_nom [texte, obligatoire] auteur du dépôt, son nom à cet instant
  depose_par_qualite [liste(proprietaire, expert_comptable, gestionnaire_paie, signataire), obligatoire] sa qualité

totaux_pieces_jour : nombre de pièces comptables d'un jour par nature, et de celles sans leur fichier, pour l'indicateur « À vérifier » du comptable ; tenus dans la transaction qui 
  formulaire : aucune
  jour [jour, obligatoire] jour de la pièce
  nature [liste(vente, paiement, avoir, cloture_caisse, facture_achat, avoir_fournisseur, paiement_rachat), obligatoire] facture ou ticket, paiement, avoir, clôture de caisse, facture d'achat, avoir fournisseur, paiement d'un racha
  nombre [entier] pièces
  sans_fichier [entier] dont pièces sans leur fichier : achat ou avoir sans pièce jointe, facture du livre de police sans bon signé, f

totaux_produits_jour : ventes d'un produit en un jour, avoirs déduits, écrites à l'émission.
  formulaire : aucune
  jour [jour, obligatoire] jour au calendrier de l'établissement
  produit_id [→ produits, obligatoire] produit
  quantite [entier] quantité vendue nette
  ht [centimes] HT net
  cout [centimes] coût de sortie net

totaux_stock_jour : valeur du stock de l'établissement à la fin de chaque jour qui a un mouvement, et ses objets d'occasion, tenus dans la transaction de chaque mouvement et recomp
  formulaire : aucune
  jour [jour, obligatoire] jour du mouvement, dans le calendrier de l'établissement
  valeur_ht [centimes, obligatoire] valeur HT du stock à la fin du jour, au coût que chaque mouvement a gardé, objets en dépôt exclus ; un retour 
  objets_occasion [entier] objets d'occasion en stock, objets en dépôt exclus
  valeur_occasion [centimes] leur valeur au prix d'achat

totaux_ventes_jour : ventes d'un vendeur en un jour, avoirs déduits, écrites dans la transaction qui émet chaque ticket, facture et avoir.
  formulaire : aucune
  jour [jour, obligatoire] jour au calendrier de l'établissement
  vendeur_id [→ users, obligatoire] vendeur à qui les ventes comptent
  ht [centimes] chiffre d'affaires hors taxe net des avoirs, sans débours, taxe de séjour ni dépôt ; une ligne sur la marge y 
  ttc [centimes] TTC net des avoirs, de même
  tickets [entier] tickets émis
  factures [entier] factures émises ; une facture d'acompte n'y compte pas, sa vente comptant à la facture finale
  avoirs [entier] avoirs émis, hors avoirs d'acompte
  avoirs_ht [centimes] HT des avoirs, en positif
  avoirs_ttc [centimes] TTC des avoirs, en positif
  particuliers_ht [centimes] HT net vendu à des particuliers
  professionnels_ht [centimes] HT net vendu à des professionnels et à des entités publiques
  articles_ht [centimes] HT net des biens
  services_ht [centimes] HT net des services
  articles_suivis_ht [centimes] HT net des articles suivis en stock
  articles_suivis_cout [centimes] leur coût de sortie ; le prix d'achat pour un objet sur la marge

totaux_ventes_taux_jour : bases et TVA des ventes d'un jour par territoire, taux et nature, avoirs déduits, avec les encaissements des services ; le prorata de déduction s'y lit.
  formulaire : aucune
  jour [jour, obligatoire] jour du document ; pour le guichet unique, jour où la TVA devient exigible
  territoire [liste(metropole, corse, guadeloupe, martinique, reunion, guyane, mayotte, saint_martin, saint_barthelemy, sain, obligatoire] territoire dont les taux s'appliquent
  taux_tva [taux(0,2700), obligatoire] taux de TVA, de TGCA ou du pays du client ; pour la marge, taux du bien neuf
  nature [liste(bien, service, marge, marge_globale, oss, export, livraison_territoire_francais, livraison_intracommunau, obligatoire] nature des ventes ; bien et service sont les ventes ordinaires au taux dit ; bien_exonere et service_exonere, 
  sans_droit_a_deduction [booléen] vente exonérée par un motif sans droit à déduction, ce que dit le motif : elle ne compte qu'au total du prorat
  pays [texte] pays du client du guichet unique
  type_oss [liste(biens, services)] type d'opération du guichet unique
  trimestre_corrige [jour] premier jour du trimestre que corrige un avoir du guichet unique émis plus tard
  ttc [centimes] TTC net des avoirs
  base [centimes] base HT nette ; pour la marge, base de la marge, TVA comprise
  tva [centimes] TVA nette ; pour la marge, celle de la marge
  marge_ht [centimes] HT de la marge
  hors_marge [centimes] part hors marge des lignes sur la marge
  objets [entier] objets vendus sur la marge, avoirs déduits
  encaisse_ht [centimes] HT exigible par un encaissement de ce jour, contre-passations déduites, somme des lignes datées de `repartitio
  encaisse_tva [centimes] TVA de ces encaissements

totaux_ventes_union_mois : totaux d'un mois des ventes dans l'Union, par liste et par numéro de TVA du client, tenus à chaque émission, pour la page « Ventes dans l'Union » de la société.
  formulaire : aucune
  mois [jour, obligatoire] premier jour du mois où la taxe devient exigible dans l'État du client
  liste [liste(livraison, service), obligatoire] « Livraisons intracommunautaires » ou « Services autoliquidés par le client »
  numero_tva [texte, obligatoire] numéro de TVA du client, tel qu'il est écrit sur les documents
  ht [centimes] montant HT du mois, avoirs non déduits
  regularisations [centimes] régularisations des avoirs émis dans le mois, en négatif

traces_evenements : l'adresse IP et le navigateur d'un événement du registre signé, rangés à part de son contenu signé.
  formulaire : aucune
  enregistrement_fiscal_id [→ enregistrements_fiscaux, obligatoire] événement du registre
  ip [texte] adresse IP
  agent_utilisateur [texte] navigateur, tel qu'il se nomme

transmissions_pdp : un dépôt à la plateforme agréée (document, opération internationale, journée ou période d'e-reporting), dont l'uuid est la référence, ou une facture reçue d'ell
  formulaire : motif_code, motif_texte, motif_classement
  nature [liste(document, international, journee, periode, recue), obligatoire] facture ou avoir émis ; opération internationale entre professionnels ; journée d'e-reporting d'un établisseme
  facture_id [→ factures] facture émise ; son type (380, 384 ou 386) se lit de sa sorte et de la facture qu'elle rectifie
  avoir_id [→ avoirs] avoir émis ; son type (381 ou 503) se lit de sa sorte
  facture_achat_id [→ factures_achat] achat où la facture reçue s'importe, ou acquisition intracommunautaire déclarée ; se vide quand ce brouillon s
  avoir_fournisseur_id [→ avoirs_fournisseur] avoir fournisseur né de l'avoir reçu, ou déclaré ; se vide de même
  charge_id [→ charges] charge née de la facture reçue, ou service étranger déclaré ; se vide quand cette charge, qui n'est pas validé
  flux [liste(transactions, paiements)] e-reporting des ventes ou des encaissements
  du [jour] journée, ou premier jour de la période
  au [jour] la même journée, ou dernier jour de la période
  echeance_le [jour] échéance de la période, d'après le régime en vigueur à son premier jour
  periode_id [→ transmissions_pdp] période du SIREN qui a pris la journée
  reprend_id [→ transmissions_pdp] dépôt que celui-ci reprend : refus de la conversion, erreur de routage, ou période qu'il rectifie
  statut [liste(a_rattraper, en_preparation, refusee_conversion, envoyee, deposee, transmise, rejetee, refusee, en_litig, obligatoire] état ; « a_rattraper » attend « Tout transmettre » ou « Tout rattraper », « envoyee » attend la réponse, « tra
  statut_maj_le [instant, obligatoire] instant de cet état
  motif_code [texte] code du refus, du rejet ou du litige
  motif_texte [texte] son texte
  transmission_externe_id [texte] identifiant chez SUPER PDP
  format [liste(factur_x, ubl, cii, e_reporting)] format du fichier
  chemin [texte] clé du fichier envoyé ou reçu, dans le stockage
  taille [grand(1,9223372036854775807)] octets
  empreinte [texte] SHA-256 du fichier
  close_le [instant] instant où le dépôt sort du suivi, repris par un autre, son document annulé par un avoir interne, ou classé sa
  type_recu [texte] code du type du document reçu
  numero [texte] numéro donné par le vendeur
  date_facture [jour] date de la facture reçue
  vendeur_nom [texte] vendeur, tel qu'écrit
  vendeur_siren [texte] son SIREN
  vendeur_siret [texte] son SIRET
  total_ht [centimes] HT de la facture reçue
  total_tva [centimes] sa TVA
  total_ttc [centimes] son TTC
  destinataire_adresse [texte] adresse électronique qui l'a reçue
  destinataire_siret [texte] SIRET destinataire écrit sur la facture
  incertitude [liste(siren_seul, routage_inconnu, adresse_retiree, contradiction)] pourquoi elle est entrée dans « À attribuer »
  rib_fournisseur_id [→ rib_fournisseurs] compte en cours du fournisseur, comparé à la réception
  compte_recu_fin [texte] quatre derniers caractères du compte de paiement reçu
  compte_recu_different [booléen] le compte reçu diffère du compte en cours
  compte_verifie_le [instant] instant de « Vérifié »
  compte_verifie_par_id [→ users] qui l'a vérifié
  motif_classement [texte] motif écrit de « Classer sans écriture » d'une facture reçue par qui tient la comptabilité, avec `close_le`

travaux_inventaire : les travaux d'inventaire d'un exercice, proposés par PILIQI ou saisis, puis validés par leur écriture, ou dits « Sans objet ».
  formulaire : sorte, stock_etablissement_id, objet, montant, motif_sans_objet
  exercice_id [→ exercices, obligatoire] exercice à clôturer
  sorte [liste(stock_marchandises, stock_matieres, stock_approvisionnements, amortissements, charges_constatees_avance,, obligatoire] nature du travail ; PILIQI ne calcule que le stock de marchandises et les amortissements
  stock_etablissement_id [→ etablissements] établissement dont le stock de marchandises est constaté
  objet [texte, obligatoire] ce que constate le travail
  montant [centimes] montant proposé, puis validé ou corrigé ; stock final pour un stock
  statut [liste(propose, valide, sans_objet)] un travail encore proposé empêche l'arrêté des comptes et la clôture
  motif_sans_objet [texte] motif écrit d'un travail sans objet
  ecriture_id [→ ecritures] écriture au journal « IN », datée du dernier jour de l'exercice
  extourne_id [→ ecritures] extourne de cette écriture dans l'exercice suivant
  decide_le [instant] validation, ou « Sans objet »
  decide_par_nom [texte] nom de qui l'a décidé, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société »

valeurs_declaration : les lignes d'une déclaration de TVA, ou les cases des comptes annuels et de la liasse d'un exercice.
  formulaire : valeur, texte
  declaration_id [→ declarations_fiscales] déclaration dont c'est une ligne
  comptes_annuels_id [→ comptes_annuels] comptes annuels ou liasse dont c'est une case
  case_code [texte, obligatoire] code de la case, précédé de son formulaire et d'un tiret, comme dans `cases_formulaires` ; `oss_ligne` ou `oss
  exercice_precedent [booléen] colonne de l'exercice précédent
  pays [texte] pays du client du guichet unique
  type_oss [liste(biens, services)] type d'une ligne du guichet unique
  taux_tva [taux(0,2700)] taux d'une ligne du guichet unique
  trimestre_corrige [jour] premier jour du trimestre que corrige une correction du guichet unique
  valeur [centimes] montant de la case ; au guichet unique, TVA du portail d'une ligne, ou montant de la correction
  texte [texte] contenu d'une case qui n'est pas un montant
  base [centimes] base hors taxe d'une ligne du guichet unique
  tva_enregistree [centimes] TVA enregistrée des documents d'une ligne du guichet unique
  origine [texte] d'où vient le montant : comptes de la case, ou documents comptés
  saisie_manuelle [booléen] case saisie, que PILIQI ne sait pas remplir ou qu'une personne a corrigée

versements_prestataire : versement de Stripe à la banque de la société, avec ce qu'il porte, jusqu'à son rapprochement d'une opération de banque ; la ligne porte l'établissement quand l
  formulaire : aucune
  compte_id [→ comptes_paiement_en_ligne, obligatoire] compte Stripe qui verse
  reference_stripe [texte, obligatoire] référence du versement chez Stripe (`po_…`)
  verse_le [jour, obligatoire] jour d'arrivée à la banque que donne Stripe
  montant_net [centimes, obligatoire] montant versé, comparé à l'opération de banque ; négatif quand Stripe reprend plus qu'il ne verse
  paiements [centimes] paiements qu'il porte
  remboursements [centimes] remboursements qu'il déduit
  contestations [centimes] contestations qu'il déduit, moins celles que Stripe rend
  frais [centimes] frais que Stripe retient, moins ceux qu'il rend
  commissions [centimes] commissions de PILIQI retenues sur ses paiements
  commissions_remboursees [centimes] commissions remboursées par l'éditeur qu'il ajoute
  echoue_le [instant] échec annoncé par Stripe ; ses paiements redeviennent « pas encore versés »
  operation_bancaire_id [→ operations_bancaires] opération de banque affectée au versement ; vidée quand l'affectation se défait

visas_revision : les visas de la révision d'un exercice, chacun avec la version figée de ce qu'il vise : une feuille maîtresse aux niveaux 1 et 2, toute la révision au niveau 3.
  formulaire : note_synthese, rouverte_motif
  dossier_id [→ dossiers_cabinet, obligatoire] dossier
  exercice_clos_le [jour, obligatoire] date de clôture de l'exercice révisé
  revision_cycle_id [→ revisions_cycle] feuille visée ; vide au niveau 3
  niveau [petit, obligatoire] 1 collaborateur comptable, 2 chef de mission, 3 signataire
  version [entier, obligatoire] version de la feuille, ou de la révision, à ce niveau
  contenu [json, obligatoire] références json : `ligne` → `feuilles_travail`, `controle` → `controles_revision`, `point` → `points_en_suspen
  note_synthese [texte] note de synthèse du niveau 3
  au_titre_de [liste(collaborateur_comptable, chef_de_mission, signataire), obligatoire] rôle de qui vise ; au-dessus du niveau quand le dossier n'a pas son titulaire, ce que dit la feuille
  vise_par_id [→ users, obligatoire] qui vise
  vise_par_nom [texte, obligatoire] son nom à cet instant
  tombe_le [instant] instant où le visa ne compte plus ; il reste à l'historique
  chute [liste(a_revoir, rouverte)] feuille à revoir, constatée par PILIQI, ou feuille rouverte
  rouverte_motif [texte] motif écrit de la réouverture
  rouverte_par_id [→ users] chef de mission ou signataire qui rouvre
  rouverte_par_nom [texte] son nom à cet instant

Tables sans saisie, dont les colonnes viennent du calcul : 
