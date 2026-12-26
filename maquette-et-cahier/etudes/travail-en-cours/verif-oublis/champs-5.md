
# acces/inscription

## « Commencer l’essai gratuit » (connexion 30, connexion 31, connexion 32)
fait : Crée la société avec sa place à zéro, ses établissements et le compte du propriétaire, note le dernier jour de l’essai et consomme la demande ; aucun courrier ne part et le SIREN n’est pas pris.
tables : societes, etablissements, periodes_activite, users, cabinets, demandes_inscription, place_documents, verifications_societe, echanges_interfaces
champs : case: Entreprise ; case: Cabinet d’expertise comptable ; case: J’ai compris que ce type d’activité ne pourra plus changer.

## « Recevoir le lien d’inscription » (connexion 2, connexion 5, connexion 3)
fait : Garde la demande avec la version des conditions acceptée et envoie à l’adresse un lien de 24 heures.
tables : demandes_inscription
champs : champ: Votre adresse e-mail ; champ: Confirmez-le ; case: J’accepte les conditions générales d’utilisation de PILIQI. Version du 03/12/202 ; case: Je déclare agir pour cette entreprise. 14 jours gratuits. Un courrier recommandé

# cabinet/echanges

## « Envoyer la réponse » (societe 129, societe 130, societe 123)
fait : La société répond à une demande ou à une question, par un texte ou des fichiers.
tables : messages, demandes_documents, questions_dossier, questions_pieces, pieces_deposees, fichiers_en_controle_societe, place_documents
champs : textarea: Votre réponse Voici l’avenant signé : le loyer passe à 412 € HT par mois depuis  ; champ: Joindre un fichier ; case: Joindre l’exemple « avenant-credit-bail-fourgon.pdf » ; textarea: Votre réponse ; champ: Joindre des fichiers ; case: Une seule pièce ; case: C’est une facture papier ; textarea: Un mot pour dire pourquoi (obligatoire)

## « Redemander » (comptable 441, comptable 442, comptable 443)
fait : Redemande le document de la demande répondue.
tables : demandes_documents
champs : textarea: Mot au client (obligatoire)

## « Je n’ai pas ce document » (societe 129, societe 123, societe 118)
fait : La société répond qu’elle n’a pas le document, avec un mot obligatoire.
tables : demandes_documents
champs : textarea: Votre réponse Voici l’avenant signé : le loyer passe à 412 € HT par mois depuis  ; champ: Joindre un fichier ; case: Joindre l’exemple « avenant-credit-bail-fourgon.pdf » ; textarea: Votre réponse ; champ: Joindre des fichiers ; case: Une seule pièce ; case: C’est une facture papier ; textarea: Un mot pour dire pourquoi (obligatoire)

## « Créer le fil » (societe 117, comptable 423, comptable 424)
fait : Ouvre un fil sur un sujet, avec son premier message.
tables : fils_messages, messages, pieces_deposees, fichiers_en_controle_societe, place_documents
champs : champ: Sujet ; textarea: Premier message ; champ: Joindre des fichiers ; case: Concerne la paie La marque « Paie » ne s’enlève jamais. Dans votre société, seul ; case: Concerne la paie La marque « Paie » ne s’enlève jamais. Seuls le gestionnaire de ; case: Concerne la paie Offerte au gestionnaire de paie et au signataire du dossier ; l

## « Envoyer les variables de décembre » (societe 127)
fait : La société envoie les variables de paie du mois par un échange « Paie ».
tables : variables_paie, demandes_documents, messages
champs : champ: Prime de Hugo B. ; champ: Heures supplémentaires de Hugo B. ; select: Nature de l’absence de Hugo B. ; champ: Prime de Lucie D. ; champ: Heures supplémentaires de Lucie D. ; champ: Prime de Amine K. ; champ: Heures supplémentaires de Amine K. ; select: Nature de l’absence de Amine K. ; champ: Message

# cabinet/foyer-fiscal

## « Noter l’échéance » (comptable 393)
fait : Note une échéance du foyer.
tables : echeances_foyer
champs : champ: Échéance ; select: État ; champ: Motif (échéance sans objet) ; champ: Pièce (PDF, échéance faite)

## « Enregistrer les notes » (comptable 388)
fait : Enregistre les notes du foyer.
tables : echeances_foyer
champs : textarea: Notes

## « Déposer la pièce » (comptable 394)
fait : Dépose la pièce au dossier du foyer.
tables : pieces_dossier, place_documents
champs : champ: Pièce (PDF) ; champ: Nature ; champ: Date

## « Rattacher » (comptable 395)
fait : Rattache le foyer à un autre dossier lié.
tables : foyers_fiscaux
champs : case: 0655 · SARL Troc Multimédia Rattachement actuel · J. Masson, gérant · lié

## « Ajouter le foyer fiscal » (comptable 392)
fait : Crée le foyer fiscal rattaché au dossier, et son équipe.
tables : foyers_fiscaux, membres_foyer
champs : champ: Dirigeant

# cabinet/membres-et-equipes

## « Suspendre » (comptable 526, comptable 527, comptable 523)
fait : Suspend le compte du membre, qui garde ses rôles sans accès.
tables : users, telechargements_documents
champs : case: Lyon 2e (siège) Accès à l’établissement du cabinet · jamais coché d’avance ; case: Lyon 7e Accès à l’établissement du cabinet · jamais coché d’avance

## « Redonner l’accès » (comptable 526, comptable 527, comptable 527)
fait : Le membre choisit un nouveau mot de passe en présence du propriétaire.
tables : users
champs : case: Lyon 2e (siège) Accès à l’établissement du cabinet · jamais coché d’avance ; case: Lyon 7e Accès à l’établissement du cabinet · jamais coché d’avance

## « Retirer du cabinet » (comptable 526, comptable 527, comptable 523)
fait : Retire le membre et ses rôles, avec ses remplaçants nommés dans le même geste.
tables : users, equipes_dossier, qualites_membres_cabinet, telechargements_documents
champs : case: Lyon 2e (siège) Accès à l’établissement du cabinet · jamais coché d’avance ; case: Lyon 7e Accès à l’établissement du cabinet · jamais coché d’avance

## « Déclarer » (comptable 526)
fait : Déclare la qualité du membre, avec son n° d’inscription et son conseil régional.
tables : qualites_membres_cabinet
champs : champ: N° d’inscription ; champ: Conseil régional

## « Enregistrer l’équipe » (comptable 511, comptable 512, comptable 513)
fait : Donne et retire les rôles du dossier, sur les dossiers d’un cabinet lié, ou sur les comptes de ses membres pour l’expert-comptable déclaré.
tables : equipes_dossier, users
champs : case: Sarah V., gestionnaire de paie ; case: Marc L., juriste

## « Créer le membre » (comptable 519)
fait : Crée le compte du membre, qui choisit son mot de passe en présence du propriétaire.
tables : users
champs : champ: Nom complet

# editeur/maintenances

## « Se connecter » (editeur 157)
fait : Bouton de la page du fond (connexion sous le bandeau) : ouvre la session du compte (action de `acces/connexion`).
tables : sessions, users, postes_reconnus, notifications
champs : champ: Identifiant ou adresse e-mail ; case: Rester connecté Compte du propriétaire seulement, sur un appareil personnel, pen

## « Annuler la nomination » (societe 24)
fait : Bouton de la page du fond (tableau de bord de la société) : annule la nomination d’un responsable, qui retrouve son rôle et ses cases d’avant (action de `societe/comptes`).
tables : affectations, autorisations_affectations
champs : select: Période ; select: Établissement ; case: Comparer avec l’année précédente ; select: Ajouter un graphique ; select: Type du graphique

## « Garder » (societe 24)
fait : Bouton de la page du fond (tableau de bord de la société) : garde la nomination d’un responsable (action de `societe/comptes`).
tables : affectations
champs : select: Période ; select: Établissement ; case: Comparer avec l’année précédente ; select: Ajouter un graphique ; select: Type du graphique

# editeur/recuperations

## « Valider » (editeur 150)
fait : Le code juste du courrier est noté, l’opposition de sept jours s’ouvre et la société est prévenue ; il ne connecte personne.
tables : codes_confirmation, recuperations_propriete
champs : champ: SIREN ; champ: Code du courrier (XXXX-XXXX-XXXX)

# etablissement/caisse-securisee

## « Vérifier l’intégrité » (etablissement 561, etablissement 562, etablissement 563)
fait : Recalcule empreintes et signatures et n’écrit que l’alerte d’une rupture.
tables : alertes_editeur
champs : select: Chaîne ; champ: Du ; champ: Au ; select: Code de l’événement

# etablissement/clotures-de-caisse

## « Clôturer la journée » (etablissement 521, etablissement 522, etablissement 526)
fait : Confirmé, produit le ticket Z, ferme les caisses restées ouvertes, abandonne les paniers et les tables en attente et refuse toute vente jusqu’à minuit.
tables : clotures_caisse, lignes_cloture, sequences_documents, clotures_caisse_personnelles, paniers_caisse, enregistrements_fiscaux, tetes_registre_fiscal, traces_evenements, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer, totaux_pieces_jour, factures, avoirs, paiements
champs : select: Clôturée ; select: Période ; select: Par page

# etablissement/contrats-de-location

## « Rendre » (etablissement 669, etablissement 670, etablissement 666)
fait : Note le dépôt rendu au client, dans son mode.
tables : paiements, enregistrements_fiscaux, tetes_registre_fiscal, contrats_location, totaux_encaissements_jour, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer, totaux_pieces_jour, clotures_caisse_personnelles_paiements
champs : champ: Montant à rendre (€) ; select: Mode

## « Émettre la sélection (1) » (etablissement 657)
fait : Émet chaque facture de loyer cochée, numérotée et signée.
tables : factures, lignes_facture, sequences_documents, enregistrements_fiscaux, tetes_registre_fiscal, totaux_ventes_jour, totaux_ventes_taux_jour, totaux_clients_jour, totaux_produits_jour, totaux_factures_jour, totaux_a_encaisser, totaux_micro_jour, totaux_ventes_union_mois, repartitions_encaissements, mouvements_stock, produits, totaux_stock_jour, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer, transmissions_pdp, totaux_pieces_jour, totaux_depots_jour, clotures_caisse_personnelles_paiements, recus_paiement
champs : case: Brouillon · Loyer de décembre 2027

## « Enregistrer le brouillon » (etablissement 663, etablissement 665)
fait : Enregistre le contrat en brouillon, sans numéro.
tables : contrats_location
champs : select: Client ; champ: Objet de la location ; champ: Début ; champ: Fin ; champ: Prix TTC (€) ; select: Périodicité ; case: Moyen de transport Véhicule, remorque, bateau : la durée de la location se saisi ; champ: Dépôt prévu (€) ; champ: Numéro ; champ: Durée de la location (jours)

## « Garder » (etablissement 669, etablissement 670, etablissement 671)
fait : Garde une part du dépôt, avec son motif : indemnité avec son reçu pour un dommage, ou paiement d’une facture restée due.
tables : paiements, recus_paiement, lignes_recu_paiement, sequences_documents, paiement_allocations, enregistrements_fiscaux, tetes_registre_fiscal, contrats_location, totaux_encaissements_jour, totaux_a_encaisser, repartitions_encaissements, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer, totaux_pieces_jour, clotures_caisse_personnelles_paiements, factures, totaux_ventes_taux_jour, liens_paiement, totaux_micro_jour
champs : select: Motif ; champ: Montant gardé (€) ; select: Facture due du même client

## « Recevoir » (etablissement 674, etablissement 675, etablissement 676)
fait : Note le dépôt de garantie reçu et, pour la part taxable, un acompte du contrat avec son reçu.
tables : paiements, recus_paiement, lignes_recu_paiement, sequences_documents, enregistrements_fiscaux, tetes_registre_fiscal, contrats_location, totaux_encaissements_jour, repartitions_encaissements, totaux_micro_jour, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer, totaux_pieces_jour, clotures_caisse_personnelles_paiements, totaux_ventes_taux_jour, factures, lignes_facture, paiement_allocations, transmissions_pdp
champs : champ: Dépôt reçu (€) ; select: Mode ; champ: Part taxable dès l’encaissement (€) i La part d’un versement qui dépasse ce que 

## « Envoyer » (etablissement 667, etablissement 667, etablissement 668)
fait : Envoie au client le contrat et son lien de réponse.
tables : contrats_location, envois_documents
champs : champ: Adresse e-mail du client ; champ: Objet ; textarea: Message (facultatif) ; case: M’envoyer une copie

## « Noter la signature » (etablissement 668)
fait : Note le jour de la signature sur papier : le contrat devient signé et prend son numéro de la série « CTR ».
tables : contrats_location, sequences_documents
champs : champ: Date de la signature

# etablissement/devis

## « Nouvelle version » (etablissement 187, etablissement 225, etablissement 202)
fait : La confirmation fait un brouillon qui reprend les lignes du devis et s’inscrit au journal des événements.
tables : devis, lignes_devis, enregistrements_fiscaux, tetes_registre_fiscal, traces_evenements
champs : textarea: Motif (facultatif)

## « Noter l’acceptation » (etablissement 187, etablissement 202, etablissement 206)
fait : Note l’accord du client, sa forme, sa date, son signataire et le document signé ; le lien de réponse ne vaut plus.
tables : devis, liens_des_devis, fichiers_en_controle
champs : select: Forme * ; champ: Date de l’acceptation * Au plus tôt la date d’émission du devis, au plus tard au ; champ: Nom du signataire * Celui du client, jamais celui du membre qui note. ; champ: Date de l’acceptation * Pour un devis signé hors de l’établissement, c’est la da ; champ: Date de l’acceptation *

## « Noter le refus » (etablissement 187, etablissement 202, etablissement 206)
fait : Note le refus du client, sa date et son motif ; le lien de réponse ne vaut plus.
tables : devis, liens_des_devis
champs : champ: Date du refus * Au plus tôt la date d’émission du devis, au plus tard aujourd’hu ; textarea: Motif (facultatif) Le client a trouvé moins cher ailleurs.

## « Envoyer » (etablissement 200, etablissement 200, etablissement 201)
fait : Numérote le devis à son premier envoi, l’envoie au client avec un lien secret et retire le lien précédent.
tables : devis, sequences_documents, liens_des_devis, envois_documents
champs : champ: Adresse e-mail du client * ; champ: Objet ; textarea: Message (facultatif) Ajouté au texte de l’e-mail, avant votre signature. ; case: M’envoyer une copie ; textarea: Message (facultatif) Bonjour, voici le devis pour la réparation. voici le devis 

## « Noter la rétractation » (etablissement 203)
fait : Note la rétractation reçue, sa date et sa pièce : le devis devient « Rétracté ».
tables : devis, liens_des_devis, fichiers_en_controle
champs : champ: Date de réception * Au plus tôt le jour de l’acceptation (03/12/2027), au plus t

## « Rappeler » (etablissement 204)
fait : Envoie au client le rappel du devis, avec le même lien.
tables : envois_documents
champs : champ: Adresse e-mail du client * ; textarea: Message (facultatif) Ajouté au texte de l’e-mail, avant votre signature.

## « Créer » (etablissement 207, etablissement 208, etablissement 209)
fait : Enregistre le devis en brouillon, sans numéro.
tables : devis, lignes_devis
champs : champ: Valide jusqu’au ; select: Nature de l’opération * TVA française, quel que soit le client : tickets, remise ; champ: Date prévue de la livraison ou de la prestation Facultative : imprimée sur le de ; champ: Premier jour de la prestation Seulement pour une prestation de plusieurs jours : ; textarea: Conditions de paiement ; case: Signé hors de l’établissement (chez le client) ; case: Intervention urgente demandée par le client (pièces et travaux strictement néces ; textarea: Notes ; champ: Scanner ou taper une référence ; champ: Valide jusqu’au Proposée d’après « Validité par défaut des devis » des réglages  ; champ: Délai après l’acceptation jours Un particulier exige l’un des deux : la date pré ; champ: Date prévue de la livraison ou de la prestation Indiquez une date prévue ou un d ; case: Pas de droit de rétractation ; select: Motif * Le motif se choisit dans la liste ; il s’imprime avec la phrase. ; champ: ? ; champ: Quantité ; champ: PU TTC ; select: Avenant au chantier Le devis d’avenant se rattache au chantier ; accepté, ses li ; select: Retenue de garantie Au plus 5 % du TTC de chaque situation ; une caution remplac ; champ: Adresse du chantier ; case: Travaux dans un logement ; select: Nature de l’opération * Mention : « Exonération de TVA, art. L. 213-12, 2° et L. ; champ: Lieu de l’intervention * Prérempli avec l’adresse du client ; que celle d’un aut

## « Créer & Ajouter un autre » (etablissement 207, etablissement 208, etablissement 209)
fait : Enregistre le devis en brouillon et rouvre un formulaire vide.
tables : devis, lignes_devis
champs : champ: Valide jusqu’au ; select: Nature de l’opération * TVA française, quel que soit le client : tickets, remise ; champ: Date prévue de la livraison ou de la prestation Facultative : imprimée sur le de ; champ: Premier jour de la prestation Seulement pour une prestation de plusieurs jours : ; textarea: Conditions de paiement ; case: Signé hors de l’établissement (chez le client) ; case: Intervention urgente demandée par le client (pièces et travaux strictement néces ; textarea: Notes ; champ: Scanner ou taper une référence ; champ: Valide jusqu’au Proposée d’après « Validité par défaut des devis » des réglages  ; champ: Délai après l’acceptation jours Un particulier exige l’un des deux : la date pré ; champ: Date prévue de la livraison ou de la prestation Indiquez une date prévue ou un d ; case: Pas de droit de rétractation ; select: Motif * Le motif se choisit dans la liste ; il s’imprime avec la phrase. ; champ: ? ; champ: Quantité ; champ: PU TTC ; select: Avenant au chantier Le devis d’avenant se rattache au chantier ; accepté, ses li ; select: Retenue de garantie Au plus 5 % du TTC de chaque situation ; une caution remplac ; champ: Adresse du chantier ; case: Travaux dans un logement ; select: Nature de l’opération * Mention : « Exonération de TVA, art. L. 213-12, 2° et L. ; champ: Lieu de l’intervention * Prérempli avec l’adresse du client ; que celle d’un aut

# etablissement/equipe-de-l-etablissement

## « Enregistrer » (etablissement 1128)
fait : Enregistre le rôle et les cases cochées du compte.
tables : affectations, autorisations_affectations
champs : case: Facturer : créer et émettre une facture, enregistrer un encaissement

## « Créer le compte » (etablissement 1120)
fait : Crée le compte de l’établissement, avec son identifiant, son rôle et ses cases.
tables : users, affectations, autorisations_affectations
champs : champ: Nom complet ; case: Vendeur Vend et encaisse · 17 précochées ; case: Observateur Consulte · 8 précochées ; case: Responsable Tous les droits ici

# etablissement/factures-d-achat

## « Créer » (etablissement 841, etablissement 843, etablissement 842)
fait : Enregistre la facture d’achat saisie en brouillon ; rien n’entre en stock.
tables : factures_achat, lignes_achat, taux_factures_achat, pieces_fournisseur, fichiers_en_controle, place_documents
champs : select: Fournisseur * ; champ: N° de facture du fournisseur * ; champ: Date de la facture du fournisseur * ; champ: Escompte obtenu € HT, s’il figure sur la facture. ; textarea: Notes ; champ: Glissez-déposez vos fichiers ou Parcourir ; select: Ajouter un produit ; champ: Description du lot ; champ: Total du lot hors TVA € ; select: TVA sur sa facture ; select: Motif de l’absence de TVA ; case: La facture porte la mention du régime de la marge ; champ: Glissez-déposez vos fichiers ou Parcourir PDF, JPEG, PNG ou photo d’iPhone, 10 M ; champ: N° de votre bon de commande facultatif 35 caractères au plus, s’il y en a un. ; case: Une seule pièce les photos se rangent dans leur ordre dans un seul PDF ; chaque  ; case: C’est une facture papier la copie doit être complète, lisible et fidèle avant de ; champ: ? ; select: Monnaie * ; champ: Date de livraison * Exigée pour une acquisition : elle décide du mois de la TVA. ; select: Nature de l’achat * ; champ: N° du bon de commande ; champ: Échéance La date d’échéance écrite sur la facture du fournisseur, s’il en a une. ; champ: Code-barres Scannez ou saisissez : la fiche trouvée s’ajoute à la facture. ; champ: Escompte déduit sur la facture i L’escompte que la facture du fournisseur a déjà ; case: Facture à recevoir La marchandise est là, la facture n’est pas encore arrivée. ; champ: N° du bon de livraison * ; champ: Date du bon de livraison * ; select: Source du taux * Pour une importation, le taux est celui de la déclaration en do ; champ: Taux de change (USD en euros) * Huit décimales. ; champ: N° de facture du fournisseur * i Les mentions dont dépend la déduction de la TVA ; case: Je confirme les montants de la facture du fournisseur Le document sera marqué «  ; case: Saisir la TVA à la main Pour une TVA autoliquidée que PILIQI ne sait pas calcule ; champ: Base HT autoliquidée ; champ: TVA saisie ; champ: Motif ; champ: Escompte obtenu € Déduit sur la facture : il baisse le coût d’entrée des lignes.

## « Remplacer » (etablissement 845, etablissement 898, etablissement 905)
fait : Met un autre fichier à la place d’un fichier du brouillon, l’ancien gardé et marqué.
tables : fichiers_en_controle, pieces_fournisseur, place_documents
champs : select: Fournisseur * ; champ: N° de facture du fournisseur * ; champ: N° de votre bon de commande facultatif 35 caractères au plus, s’il y en a un. ; champ: Date de la facture du fournisseur * ; champ: Escompte obtenu € HT, s’il figure sur la facture. ; textarea: Notes ; champ: Glissez-déposez vos fichiers ou Parcourir ; case: Une seule pièce les photos se rangent dans leur ordre dans un seul PDF ; chaque  ; case: C’est une facture papier la copie doit être complète, lisible et fidèle avant de ; select: Ajouter un produit ; champ: Description du lot ; champ: Total du lot hors TVA € ; select: TVA sur sa facture ; champ: ? ; case: Bon de commande ; case: Bon de livraison ; case: Procès-verbal de réception ; case: Autre

## « Noter le paiement » (etablissement 878, etablissement 881, etablissement 883)
fait : Confirmé avec la date et le mode, dit la facture payée, sans écriture.
tables : factures_achat, totaux_a_payer
champs : champ: Date du paiement ; select: Mode ; case: Virement ; case: Prélèvement ; case: Chèque ; case: Carte

## « Joindre la facture » (etablissement 879, etablissement 886, etablissement 886)
fait : Sur un achat « Facture à recevoir », joint la facture, recopie son numéro, sa date et ses montants et corrige le coût.
tables : factures_achat, lignes_achat, taux_factures_achat, pieces_fournisseur, mouvements_stock, produits, totaux_stock_jour, totaux_achats_jour, totaux_a_payer, totaux_pieces_jour, place_documents, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer, fichiers_en_controle
champs : champ: N° de la facture du fournisseur ; champ: Date de la facture du fournisseur ; champ: Échéance ; champ: Total HT de la facture ; champ: Total TVA de la facture

## « Envoyer la réponse » (etablissement 896)
fait : Enregistre la réponse à la question du comptable sur la pièce, avec ses fichiers.
tables : questions_pieces, pieces_deposees, fichiers_en_controle_societe, place_documents
champs : textarea: Votre réponse ; champ: Joindre des fichiers

## « Enregistrer la déclaration » (etablissement 961, etablissement 962)
fait : Recopie la déclaration en douane d’une importation validée et corrige le coût du stock.
tables : factures_achat, lignes_achat, taux_factures_achat, fichiers_en_controle, pieces_fournisseur, mouvements_stock, produits, totaux_stock_jour, totaux_achats_jour, place_documents, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer
champs : champ: N° de la déclaration ; champ: Date de la déclaration ; champ: Taux de change de la déclaration ; champ: Droits de douane (€)

## « Rattacher » (etablissement 922, etablissement 923, etablissement 924)
fait : Enregistre la facture de frais saisie comme achat rattaché à celui-ci et répartit son HT dans le coût de ses lignes.
tables : factures_achat, lignes_achat, taux_factures_achat, pieces_fournisseur, mouvements_stock, produits, totaux_stock_jour, totaux_achats_jour, totaux_a_payer, totaux_pieces_jour, place_documents, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer, fichiers_en_controle
champs : champ: Fournisseur (transporteur, transitaire) ; champ: N° de la facture de frais ; champ: Date de la facture ; champ: Total HT (€)

## « Noter la régularisation » (etablissement 964, etablissement 965)
fait : Note la régularisation de la TVA étrangère : facture rectificative, remboursement ou autre motif.
tables : factures_achat, pieces_fournisseur, fichiers_en_controle, place_documents
champs : case: Facture rectificative reçue Le fournisseur a corrigé sa facture : joignez la fac ; case: Remboursement obtenu L’administration du pays a remboursé la TVA : indiquez la d ; case: Autre Un autre moyen : le motif est obligatoire. ; champ: Motif

## « Contester la facture » (etablissement 938)
fait : Envoie au fournisseur le statut « En litige ».
tables : transmissions_pdp, evenements_transmission_pdp
champs : textarea: Ce qui ne va pas, pour le fournisseur (facultatif)

## « Importer en charge » (etablissement 933, etablissement 939, etablissement 939)
fait : Confirmé avec son type, crée une charge « à valider » de l’établissement, la facture reçue pour pièce.
tables : charges, lignes_de_charge, pieces_de_charge, transmissions_pdp
champs : select: Type de la charge

## « Refuser la facture » (etablissement 940, etablissement 941, etablissement 952)
fait : Envoie le statut « Refusée » avec son motif ; la facture ne se valide plus.
tables : transmissions_pdp, evenements_transmission_pdp
champs : select: Motif du refus ; textarea: Précision facultative

## « Ajouter une copie lisible » (etablissement 847, etablissement 882, etablissement 908)
fait : Ajoute une copie lisible à la pièce d’un achat validé, l’original gardé.
tables : fichiers_en_controle, pieces_fournisseur, place_documents
champs : select: Fournisseur * ; champ: N° de facture du fournisseur * ; champ: N° du bon de commande ; champ: Date de la facture du fournisseur * ; champ: Échéance La date d’échéance écrite sur la facture du fournisseur, s’il en a une. ; champ: Escompte obtenu € HT, s’il figure sur la facture. ; textarea: Notes ; select: Ajouter un produit ; champ: ?

## « Émettre l’avoir » (etablissement 957)
fait : Émet l’avoir sur cet achat ; sans numéro de note, il attend la note du fournisseur.
tables : avoirs_fournisseur, lignes_avoir_fournisseur, taux_factures_achat, pieces_fournisseur, sequences_documents, mouvements_stock, produits, totaux_stock_jour, factures_achat, totaux_a_payer, totaux_achats_jour, totaux_pieces_jour, mentions_rachat, place_documents, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer, fichiers_en_controle, livres_police
champs : champ: Date du retour ; select: Motif ; case: Avoir sans retour (rabais, ristourne, escompte) Un montant HT remplace la quanti ; champ: Quantité retournée ; champ: N° de la note facultatif ; champ: Date de la note facultatif

## « Je n’ai pas ce document » (etablissement 896)
fait : Répond à la question du comptable que le document manque.
tables : questions_pieces
champs : textarea: Votre réponse ; champ: Joindre des fichiers

## « Envoyer 3 fichiers » (etablissement 898)
fait : Envoie les fichiers au contrôle, puis les joint à la pièce.
tables : fichiers_en_controle, pieces_fournisseur, totaux_pieces_jour, place_documents
champs : case: Une seule pièce les photos se rangent dans leur ordre dans un seul PDF ; chaque  ; case: C’est une facture papier la copie doit être complète, lisible et fidèle avant de

## « Envoyer 1 fichier » (etablissement 902, etablissement 906)
fait : Envoie le fichier au contrôle, puis le joint à la pièce.
tables : fichiers_en_controle, pieces_fournisseur, totaux_pieces_jour, place_documents
champs : case: Une seule pièce les photos se rangent dans leur ordre dans un seul PDF ; chaque  ; case: C’est une facture papier la copie doit être complète, lisible et fidèle avant de

## « Joindre 3 fichiers » (etablissement 905)
fait : Joint les documents, avec leur libellé, à côté de la pièce.
tables : fichiers_en_controle, pieces_fournisseur, totaux_pieces_jour, place_documents
champs : case: Bon de commande ; case: Bon de livraison ; case: Procès-verbal de réception ; case: Autre

# site-public/aide-et-contact

## « Envoyer la demande » (site-public 17)
fait : Enregistre la demande de récupération ou de transfert et ses pièces chiffrées (action de `editeur/recuperations`), avec la même réponse, que le SIREN soit inscrit ou non.
tables : demandes_recuperation, pieces_demande_recuperation
champs : champ: Votre nom ; champ: Votre adresse e-mail ; champ: SIREN de la société ; select: Nature de la demande ; select: Compte désigné (transfert) Pour un transfert : le propriétaire sera un administr

# societe/associes-et-dividendes

## « Saisir au brouillard » (societe 833)
fait : Saisit au brouillard l’écriture d’affectation et de distribution proposée, avec la décision pour pièce.
tables : ecritures, lignes_ecriture
champs : champ: Pièce ; champ: Date de l’écriture

## « Enregistrer les réglages » (societe 840, comptable 363)
fait : Enregistre les associés et les réglages juridiques de la société.
tables : reglages_missions_societe, associes
champs : case: Associé unique ; case: L’associé unique est le seul dirigeant (président ou gérant) ; case: La consultation écrite ou l’acte signé de tous les associés est prévu par les st ; champ: Délai d’approbation des statuts (autre SAS)

## « Déposer la décision » (societe 834)
fait : Dépose la décision signée en PDF, avec l’affectation du résultat et la distribution qu’elle prend.
tables : decisions_associes, distributions, lignes_distribution, fichiers_en_controle_societe
champs : champ: Exercice ; champ: Nature Approbation des comptes, ou autre ; champ: Date de la décision ; champ: Forme Assemblée ; consultation écrite ou acte signé de tous (si prévu par les st ; champ: Décision signée (PDF) ; champ: Bilan certifié (PDF) Un acompte sur dividende se décide sur un bilan certifié ; champ: Réserve légale proposée ; champ: Dividende de J. Masson · 100 % · proposé 10 000,00 € Changer le montant demande  ; champ: Date de mise en paiement Mise en paiement avant le 30/09/2028 (neuf mois après l

## « Noter la formalité » (societe 838)
fait : Note une formalité faite sur le guichet unique, avec son récépissé.
tables : formalites, fichiers_en_controle_societe
champs : champ: Formalité ; champ: Date du dépôt ; champ: Récépissé (PDF)

## « Noter » (societe 835)
fait : Note le paiement d’une distribution et la déclaration 2777 déposée, avec ses montants.
tables : lignes_distribution, fichiers_en_controle_societe
champs : champ: Paiement à J. Masson ; champ: Dispense de prélèvement demandée le La dispense se note avec la date de sa deman ; champ: 2777 déposée le 2777 et paiement au plus tard le 15 du mois qui suit le paiement ; champ: Base Montants lus sur la 2777 déposée : PILIQI ne les calcule pas ; champ: Prélèvement ; champ: Prélèvements sociaux ; champ: Pièce (PDF)

# societe/charges

## « Ajouter un type » (societe 520, societe 521, societe 471)
fait : La fenêtre crée un type de la société sous un type de PILIQI, par « Ajouter le type ».
tables : types_de_charge_de_la_societe
champs : select: Période ; select: Vue ; select: Établissement ; select: Mois ; case: Loyer ; case: Électricité ; case: Gaz ; case: Eau ; case: Téléphone et internet ; case: Assurances ; case: Honoraires ; case: Entretien et réparations ; case: Fournitures ; case: Carburant ; case: Location d’un véhicule de tourisme ; case: Entretien d’un véhicule de tourisme ; case: Hébergement ; case: Repas et réceptions ; case: Cadeaux ; case: Transport de personnes ; case: Frais bancaires ; case: Publicité ; case: Transport de marchandises ; case: Sous-traitance ; case: Location de matériel ; case: Formation ; case: Abonnements et logiciels ; case: Autres ; select: Type

## « Supprimer un type » (societe 520, societe 521, societe 471)
fait : La fenêtre supprime un type qu’aucune charge ne porte, ou archive un type qui sert.
tables : types_de_charge_de_la_societe
champs : select: Période ; select: Vue ; select: Établissement ; select: Mois ; case: Loyer ; case: Électricité ; case: Gaz ; case: Eau ; case: Téléphone et internet ; case: Assurances ; case: Honoraires ; case: Entretien et réparations ; case: Fournitures ; case: Carburant ; case: Location d’un véhicule de tourisme ; case: Entretien d’un véhicule de tourisme ; case: Hébergement ; case: Repas et réceptions ; case: Cadeaux ; case: Transport de personnes ; case: Frais bancaires ; case: Publicité ; case: Transport de marchandises ; case: Sous-traitance ; case: Location de matériel ; case: Formation ; case: Abonnements et logiciels ; case: Autres ; select: Type

## « Enregistrer (à valider par le comptable) » (societe 520, societe 521, societe 471)
fait : Crée la charge, « à valider » ou « pièce sans chiffres », avec ses lignes et sa pièce.
tables : charges, lignes_de_charge, pieces_de_charge, fichiers_en_controle_societe, place_documents
champs : champ: Glissez-déposez vos fichiers ou Parcourir ; select: Type de charge * ; champ: Fournisseur Texte libre, ou un fournisseur de vos établissements ou de vos charg ; champ: N° de la pièce Facultatif pour un ticket. ; champ: Date de la pièce * ; champ: Date de paiement ; champ: Mois de TVA proposé Calculé par défaut depuis les dates ; le comptable fixe le m ; select: Établissement concerné ; champ: HT de la pièce ; champ: Taxe de la pièce (TGCA) ; case: Véhicule utilitaire (100 %) ; select: Taux * ; champ: HT ; champ: TVA ; champ: TTC ; champ: TVA déductible proposée Sans TVA : établissement hors des territoires de la TVA, ; textarea: Note ; champ: Glissez-déposez vos fichiers ou Parcourir 10 Mo au plus par fichier, dix fichier ; select: Autoliquidation Autoliquidation : la ligne se saisit HT ; sa TVA est due en enti ; case: Fournisseur qui a opté pour les débits ; champ: TVA déductible proposée Toute la TVA de la ligne : service situé en France, auto ; select: Nature de la ligne ; champ: Date de la livraison * Une acquisition intracommunautaire prend le mois de TVA d ; champ: TVA déductible proposée Toute la TVA de la ligne : acquisition intracommunautair ; champ: Bénéficiaire du cadeau * Le seuil de 73 € TTC se cumule par bénéficiaire et par  ; champ: TVA déductible proposée Aucune TVA déductible : le cumul de ce bénéficiaire (90, ; champ: TVA déductible proposée 80 % de la TVA : gazole d’un véhicule de tourisme. ; champ: TVA déductible proposée 100 % de la TVA : électricité de recharge. ; champ: TVA déductible proposée Toute la TVA de la ligne : immobilisation, ligne 19 de l ; case: Immobilisation ; case: Immeuble ; champ: TVA déductible proposée Part des tiers : 1 personne sur 2 est un client, la moit ; champ: TVA déductible proposée Mixte : 40,00 € de TVA × prorata de 92 % (celui de 2026) ; champ: TVA déductible proposée Toute la TVA de la ligne : logiciel d’un prestataire hor ; champ: TVA déductible proposée Toute la TVA de la ligne : travaux sous-traités, autoliq ; case: Fournisseur établi hors de France ; champ: TVA déductible proposée

## « Déposer la pièce » (societe 501)
fait : Joint sa pièce à une charge qui n’en a pas, une fois les contrôles du fichier passés.
tables : pieces_de_charge, fichiers_en_controle_societe, place_documents
champs : select: Période ; select: Vue ; select: Établissement

## « Valider » (societe 501, comptable 122, comptable 124)
fait : Valide la charge et écrit ce qu’elle entraîne : écriture, fiche d’immobilisation, TVA d’un cadeau, calcul d’un trajet.
tables : charges, trajets, tva_collectee_des_cadeaux, immobilisations, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer, lignes_de_charge, pieces_de_charge
champs : select: Période ; select: Vue ; select: Établissement ; select: Mois

## « Corriger » (etablissement 1051, societe 508, comptable 122)
fait : Crée l’extourne et la charge nouvelle d’une charge validée, avec le motif, sans la modifier.
tables : charges, lignes_de_charge, pieces_de_charge, fichiers_en_controle_societe, trajets, tva_collectee_des_cadeaux, immobilisations, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer
champs : textarea: Motif * Le loyer de novembre comprenait une régularisation de charges de 2026. O ; select: Période ; select: Vue ; select: Établissement ; select: Mois ; textarea: Motif obligatoire ; textarea: Motif * Le loyer de novembre est de 2 000,00 € HT : la pièce portait une régular ; select: Type de charge * ; champ: Fournisseur ; champ: N° de la pièce ; champ: Date de la pièce * ; champ: Mois de TVA Celui de la charge corrigée. ; select: Établissement concerné ; select: Taux * ; champ: HT ; champ: TVA ; champ: TTC ; champ: TVA déductible proposée Toute la TVA de la ligne : un loyer de locaux profession

## « Ajouter un avoir » (societe 467, societe 505, societe 502)
fait : La fenêtre crée l’avoir du fournisseur, rattaché à la charge validée, à valider comme une charge.
tables : charges, lignes_de_charge, pieces_de_charge, fichiers_en_controle_societe
champs : select: Période ; select: Vue ; select: Établissement ; select: Mois

## « Reprendre » (societe 505)
fait : Crée au mois choisi une charge « à valider » avec le type, le fournisseur, l’établissement et les lignes, sans pièce.
tables : charges, lignes_de_charge
champs : select: Mois de la nouvelle charge

## « Remplacer la pièce » (etablissement 1031, etablissement 1032, etablissement 1032)
fait : Remplace la pièce de la note de frais, l’ancienne restant gardée et marquée.
tables : charges, pieces_de_charge, fichiers_en_controle_societe, place_documents
champs : champ: Date ; champ: Montant TTC ; champ: Objet

## « Déposer la note » (etablissement 1031, etablissement 1033, etablissement 1035)
fait : Crée la note de frais du compte, « à valider », avec sa pièce.
tables : charges, pieces_de_charge, fichiers_en_controle_societe, place_documents
champs : champ: Date ; champ: Montant TTC ; champ: Objet

## « Déposer le trajet » (etablissement 1034, etablissement 1052, etablissement 1053)
fait : Crée le trajet et sa charge « à valider », avec l’état du trajet pour pièce, et les kilomètres déjà indemnisés de l’année.
tables : trajets, charges, pieces_de_charge
champs : select: Véhicule ; champ: Date du trajet ; champ: Kilomètres ; champ: Départ ; champ: Arrivée ; champ: Motif ; case: Aller et retour ; champ: Kilomètres déjà indemnisés cette année hors de PILIQI

## « Remplacer » (etablissement 1042, etablissement 1038, etablissement 1043)
fait : Remplace la carte grise d’un véhicule qui ne porte aucun trajet validé.
tables : vehicules_personnels, fichiers_en_controle_societe
champs : champ: Nom ; champ: Adresse e-mail de contact (facultative)

## « Renvoyer au client » (comptable 142)
fait : Renvoie la charge au client, « renvoyée », avec un mot obligatoire.
tables : charges
champs : textarea: Un mot pour le client

## « Enregistrer les chiffres » (etablissement 1049)
fait : Écrit les lignes d’une charge sans chiffres, qui passe « à valider ».
tables : charges, lignes_de_charge
champs : select: Taux * ; champ: HT € ; champ: TVA € ; champ: TTC €

## « Ajouter la charge » (comptable 136, comptable 138)
fait : Crée la charge avec ses chiffres et sa pièce, née validée quand qui l’ajoute peut valider.
tables : charges, lignes_de_charge, pieces_de_charge, fichiers_en_controle_societe, tva_collectee_des_cadeaux, immobilisations, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer, place_documents
champs : champ: facture-rpr-2027-1187.pdf Glissez-déposez vos fichiers ou Parcourir ; select: Type de charge * ; champ: Fournisseur Texte libre, ou un fournisseur de la société ou de ses charges ; auc ; champ: N° de la pièce Facultatif pour un ticket. ; champ: Date de la pièce * ; champ: Date de paiement ; champ: Mois de TVA Proposé depuis les dates, à confirmer au paiement ; vous fixez le mo ; select: Établissement concerné ; case: Fournisseur établi hors de France ; select: Taux * ; champ: HT ; champ: TVA ; champ: TTC ; champ: TVA déductible Proposée selon la nature de la ligne : toute la TVA d’une publici ; textarea: Note Campagne d’affichage de novembre, centre-ville de Lyon. ; champ: fe-27-4502.pdf Glissez-déposez vos fichiers ou Parcourir ; champ: TVA déductible Proposée selon la nature de la ligne : toute la TVA d’un transpor ; textarea: Note Livraison de marchandises du 22 novembre.

## « Enregistrer (à valider par le cabinet) » (comptable 137, comptable 143)
fait : Crée la charge « à valider », saisie par un membre de l’équipe qui ne valide pas.
tables : charges, lignes_de_charge, pieces_de_charge, fichiers_en_controle_societe, place_documents
champs : champ: cdj-2711-0427.pdf Glissez-déposez vos fichiers ou Parcourir ; select: Type de charge * ; champ: Fournisseur Texte libre, ou un fournisseur de la société ou de ses charges ; auc ; champ: N° de la pièce Facultatif pour un ticket. ; champ: Date de la pièce * ; champ: Date de paiement ; champ: Mois de TVA Proposé depuis les dates, à confirmer au paiement ; le mois définiti ; select: Établissement concerné ; case: Fournisseur établi hors de France ; select: Taux * ; champ: HT ; champ: TVA ; champ: TTC ; champ: TVA déductible proposée Proposée selon la nature de la ligne : toute la TVA d’un ; textarea: Note Location du terminal de paiement, novembre. ; champ: pr-2711-318.pdf Glissez-déposez vos fichiers ou Parcourir ; textarea: Note Encart publicitaire de novembre.

## « Ajouter le type » (societe 492)
fait : Dans la fenêtre, crée le type de la société sous un type de PILIQI.
tables : types_de_charge_de_la_societe
champs : champ: Nom du type ; select: Type de PILIQI qu’il précise

## « Choisir un autre fichier » (etablissement 1040)
fait : Envoie au contrôle un autre fichier pour la carte grise refusée.
tables : fichiers_en_controle_societe
champs : champ: Nom ; champ: Adresse e-mail de contact (facultative)

# societe/donnees-personnelles

## « Enregistrer mon choix » (societe 1009, societe 1040, societe 1041)
fait : Enregistre le choix « Effacer maintenant » ou « Garder jusqu’aux délais légaux », avec la double authentification et le nom de la société retapé.
tables : societes
champs : case: Garder jusqu’aux délais légaux (choix par défaut) · chaque donnée reste jusqu’au ; case: Effacer maintenant · votre instruction écrite : toutes les données de votre acti

## « Noter la demande » (comptable 576, societe 1043, societe 1044)
fait : Note la demande de la personne, ses droits, sa date de réception et son canal.
tables : demandes_personnes
champs : case: Accès ; case: Rectification ; case: Effacement ; case: Limitation ; case: Opposition ; case: Portabilité

## « Limiter » (societe 1032, societe 1016, societe 1019)
fait : Met la fiche de la personne en « Utilisation limitée », avec son motif.
tables : clients
champs : case: Choisir cette fiche ; case: Exactitude contestée ; case: Traitement illicite dont la personne refuse l’effacement ; case: Données gardées pour un droit en justice de la personne ; case: Opposition en cours d’examen

## « Préparer la réponse » (societe 1032, societe 1016, societe 1019)
fait : Fait le PDF de la réponse et note la demande répondue, avec ce qui est fait ou gardé.
tables : demandes_personnes
champs : case: Choisir cette fiche

## « Anonymiser les fiches cochées » (societe 1032)
fait : Confirmé, anonymise les fiches cochées ; une fiche refusée laisse la demande « Faite en partie » avec son motif.
tables : clients, demandes_personnes
champs : case: Fiche client · Camille Roux · Montreuil · Croix-de-Chavaux ; case: Fiche client · Camille Roux · Paris 11e · Oberkampf

## « Préparer le ZIP » (societe 1025, societe 1029)
fait : Lance la préparation de l’export de la personne, pour les fiches et les établissements choisis.
tables : exports_personnes
champs : case: Fiche client · Camille Roux · Montreuil · Croix-de-Chavaux · 6 documents ; case: Fiche client · Camille Roux · Paris 11e · Oberkampf · 2 documents

## « Préparer de nouveau » (societe 1026)
fait : Prépare de nouveau un export en échec ou effacé.
tables : exports_personnes
champs : case: Fiche client · Camille Roux · Montreuil · Croix-de-Chavaux · 6 documents ; case: Fiche client · Camille Roux · Paris 11e · Oberkampf · 2 documents

# societe/lettrage

## « Lettrer » (societe 758, societe 759, societe 760)
fait : Réunit les lignes choisies d’un compte et d’un compte auxiliaire en un lettrage, total ou partiel.
tables : lettrages, lignes_lettrage, lignes_a_lettrer
champs : select: Compte ; champ: Compte auxiliaire ; case: Choisir la ligne

## « Délettrer » (societe 758, societe 759, societe 760)
fait : Annule un lettrage par un nouveau, qui garde l’historique, et remet ses lignes à lettrer.
tables : lettrages, lignes_a_lettrer
champs : select: Compte ; champ: Compte auxiliaire ; case: Choisir la ligne

# societe/stock-et-occasions

## « Mettre en atelier » (societe 545, societe 564, societe 565)
fait : Passe l’objet « En atelier », sans toucher au stock.
tables : produits
champs : select: Mois ; select: Établissement

## « Réserver » (societe 545, societe 563, societe 564)
fait : Passe l’objet « Réservé », sans toucher au stock.
tables : produits
champs : select: Mois ; select: Établissement

## « Remettre en vente » (societe 545, societe 563, societe 564)
fait : Rend l’objet « En atelier » ou « Réservé » à la vente.
tables : produits
champs : select: Mois ; select: Établissement

## « Présenter le livre » (societe 543, societe 542, societe 544)
fait : Produit le PDF du livre d’un établissement et inscrit la présentation.
tables : presentations_livre, consultations_livre
champs : case: A. Morin ; case: B. Lemaire ; case: S. Petit

## « Enregistrer le récépissé » (societe 543)
fait : Enregistre le récépissé de la déclaration préalable, l’ancien restant dans l’historique.
tables : declarations_prealables, fichiers_en_controle_societe
champs : champ: Numéro du récépissé ; champ: Date du récépissé ; champ: Préfecture

## « Ouvrir le livre » (societe 544)
fait : Ouvre le livre de police d’un établissement et note l’ancien livre papier.
tables : livres_police
champs : champ: Date de clôture (dernière ligne) ; champ: Où est-il rangé ?

# societe/tableau-de-bord

## « Annuler la nomination » (societe 26, societe 28, societe 27)
fait : Annule la nomination d’un responsable, qui retrouve son rôle et ses cases d’avant (action de `societe/comptes`).
tables : affectations, autorisations_affectations
champs : select: Période ; select: Établissement ; case: Comparer avec l’année précédente ; select: Ajouter un graphique ; select: Type du graphique

## « Garder » (societe 26, societe 28, societe 27)
fait : Garde la nomination d’un responsable : la carte s’en va (action de `societe/comptes`).
tables : affectations
champs : select: Période ; select: Établissement ; case: Comparer avec l’année précédente ; select: Ajouter un graphique ; select: Type du graphique

## « Enregistrer » (societe 58, societe 59)
fait : Garde le choix des fonctions, du paiement et du nombre de factures fait avant la validation.
tables : fonctions_societe, reglages_abonnement
champs : case: Devis en ligne · 8,00 € HT Envoi par e-mail, lien, acceptation et signature en l ; case: TVA en temps réel · 8,00 € HT La page « TVA » : la TVA de chaque mois estimée, l ; case: Charges · 8,00 € HT Chaque charge avec sa pièce et sa TVA déductible, notes de f ; case: Chiffres clés · 5,00 € HT Chiffres clés, graphiques, marge brute et meilleurs pr ; case: Trésorerie · 5,00 € HT Banque, espèces, factures à encaisser, échéances et semai ; case: Stockage · 5,00 € HT La place des documents déposés sans limite. ; case: Comptabilité · 15,00 € HT Comptabilité générale, clôture, comptes annuels, liass ; case: Votre comptable · 15,00 € HT Le lien avec votre cabinet d’expertise comptable da ; case: Chaque mois ; case: À l’année, 15 % de moins

## « Vérifié après appel » (societe 7, societe 35, societe 36)
fait : Note la facture reçue vérifiée : son alerte de compte différent s’en va.
tables : transmissions_pdp
champs : select: Période ; select: Établissement ; case: Comparer avec l’année précédente ; select: Ajouter un graphique ; select: Type du graphique

# societe/tenue-de-l-exercice

## « Choisir cette tenue » (societe 710, societe 693, societe 694)
fait : Enregistre qui tient l’exercice : dans PILIQI, par le comptable, ou hors de PILIQI.
tables : exercices
champs : case: Tenue par mon expert-comptable Le dossier de votre cabinet bâtit les écritures à ; case: Tenue hors de PILIQI par mon expert-comptable PILIQI ne produit aucun FEC de cet ; case: Tenue dans PILIQI Les écritures se génèrent, se saisissent, se clôturent et se p ; case: Tenue par mon expert-comptable Votre expert-comptable saisit, valide et clôture  ; case: Tenue hors de PILIQI PILIQI ne produit aucun FEC de cet exercice et ne saisit ni

## « Recommencer » (societe 700, societe 701, societe 702)
fait : Efface le bilan d’ouverture en brouillon pour le reprendre.
tables : bilans_ouverture, ecritures, lignes_ecriture, immobilisations
champs : case: FEC de l’exercice précédent PILIQI en lit les soldes des classes 1 à 5, par comp ; case: Balance (CSV) Compte, libellé, auxiliaire, débit, crédit. ; case: Saisie Vous saisissez chaque compte et son solde. ; select: Ranger sur

## « Valider le bilan d’ouverture » (societe 700, societe 707, societe 701)
fait : Valide le bilan équilibré et écrit ses à-nouveaux au journal `AN`, en ouvrant les subdivisions inconnues.
tables : bilans_ouverture, comptes, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer
champs : case: FEC de l’exercice précédent PILIQI en lit les soldes des classes 1 à 5, par comp ; case: Balance (CSV) Compte, libellé, auxiliaire, débit, crédit. ; case: Saisie Vous saisissez chaque compte et son solde. ; select: Ranger sur ; champ: Compte ; champ: Libellé ; champ: Auxiliaire ; champ: Débit ; champ: Crédit ; champ: Désignation ; champ: Valeur d’origine (€) ; champ: Mise en service ; champ: Durée (années) ; champ: Amortissements déjà faits (€)

## « Choisir un fichier » (societe 708)
fait : Importe le FEC ou la balance de l’exercice précédent dans le bilan d’ouverture en brouillon.
tables : imports_ecritures, fichiers_en_controle_societe, bilans_ouverture, ecritures, lignes_ecriture
champs : case: FEC de l’exercice précédent PILIQI en lit les soldes des classes 1 à 5, par comp ; case: Balance (CSV) Compte, libellé, auxiliaire, débit, crédit. ; case: Saisie Vous saisissez chaque compte et son solde.


=== COLONNES DES TABLES ===
affectations : l'accès d'un compte à un établissement, ou à tous (établissement vide), avec le rôle d'un compte de membre ; ses cases sont dans autorisations_affectations.
  formulaire : role
  user_id [→ users, obligatoire] compte affecté
  role [liste(responsable, vendeur, observateur)] rôle d'un compte de membre ; vide pour un administrateur ou un membre d'un cabinet
  nomme_par_id [→ users] auteur de la nomination d'un responsable : le propriétaire, ou un administrateur autorisé
  nomme_le [instant] instant de cette nomination
  avant_la_nomination [json] rôle et cases d'avant, tant que le propriétaire peut annuler la nomination faite par un administrateur ; vidé 

alertes_editeur : une alerte de l'éditeur, une par cas, ouverte jusqu'à « Marquer traitée » ; née hors de son espace, seule la fonction de la base faite pour elle l'écrit, et ell
  formulaire : aucune
  nature [liste(remboursement_commission, commission_sans_passage, paiement_illisible, ecart_commission, total_en_ecart,, obligatoire] cas : quatre de la commission d'un paiement en ligne ; total refait ou en correction ; chaînage, signature ou 
  reference [texte] `fr_` du remboursement ou `fee_` de la commission chez Stripe ; jamais montrée pour un remboursement ; vide po
  societe_id [→ societes] société touchée, montrée par son uuid et son SIREN ; vide pour l'espace de l'éditeur et pour un « compte incon
  etablissement_id [→ etablissements] établissement touché, de cette société, montré par son uuid
  operateur_id [→ operateurs_editeur] opérateur dont vient une alerte de sécurité
  details [json] ce que dit l'entrée : date du paiement ou du remboursement, montant rendu, sommes retenues par PILIQI et par S
  traitee_le [instant] instant de « Marquer traitée »
  traitee_par_id [→ operateurs_editeur] opérateur qui l'a marquée

associes : un associé de la société, avec ses titres.
  formulaire : nature, nom, prenoms, siren, adresse, domicilie_en_france, travailleur_independant, nombre_titres, pourcentage_capital, entree_le, sortie_le
  nature [liste(personne_physique, personne_morale), obligatoire] personne physique ou société
  nom [texte, obligatoire] nom, ou dénomination
  prenoms [texte] prénoms d'une personne physique
  siren [texte] SIREN d'une société
  adresse [texte] adresse
  domicilie_en_france [booléen] personne physique domiciliée en France : ses paiements font rappeler la 2777 et l'IFU
  travailleur_independant [booléen] dirigeant travailleur indépendant : la note d'une distribution avertit
  nombre_titres [grand(1,999999999999), obligatoire] titres
  pourcentage_capital [entier, obligatoire] part du capital, en millionièmes (250000 : 25 %)
  entree_le [jour, obligatoire] entrée au capital
  sortie_le [jour] sortie
  note_par_nom [texte, obligatoire] auteur de la dernière saisie, son nom à cet instant
  note_par_qualite [liste(proprietaire, expert_comptable, juriste, signataire), obligatoire] sa qualité

autorisations_affectations : une ligne par case d'établissement cochée à une affectation ; décocher supprime la ligne.
  formulaire : autorisation
  affectation_id [→ affectations, obligatoire] affectation qui a la case
  espace [liste(etablissement)] espace du référentiel, toujours celui des établissements
  autorisation [texte, obligatoire] clé de la case dans le référentiel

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

bilans_ouverture : le bilan d'ouverture d'un exercice tenu dans PILIQI qu'aucune clôture de PILIQI n'ouvre, dont la validation donne l'écriture d'à-nouveaux.
  formulaire : source
  exercice_id [→ exercices, obligatoire] exercice qu'il ouvre
  source [liste(fec, balance, saisie, regime_micro), obligatoire] FEC de l'exercice précédent, balance, saisie, ou proposition de PILIQI à la sortie du régime micro
  import_id [→ imports_ecritures] fichier importé, FEC ou balance
  ecriture_id [→ ecritures] écriture d'à-nouveaux au journal « AN », au brouillard jusqu'à la validation ; ses lignes portent les soldes p
  statut [liste(brouillon, valide)] un bilan validé ne change plus
  valide_le [instant] validation
  valide_par_nom [texte] nom de qui l'a validé, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société »

cabinets : ce qu'une société de type cabinet a de plus qu'une autre : sa vérification à l'Ordre et son responsable du dispositif anti-blanchiment ; la ligne naît avec la s
  formulaire : ordre_numero, ordre_conseil_regional
  responsable_dispositif_id [→ users] responsable du dispositif anti-blanchiment, membre du cabinet ; vide : le propriétaire
  activite_controlee_le [instant] code d'activité 69.20Y ou 69.20Z contrôlé ; vidé par une correction du SIREN
  ordre_etat [liste(a_declarer, declaree, verifiee, refusee, radiee)] inscription du cabinet au tableau de l'Ordre
  ordre_numero [texte] n° d'inscription déclaré par le propriétaire
  ordre_conseil_regional [texte] conseil régional déclaré
  ordre_declare_le [instant] déclaration du propriétaire
  ordre_preuve_chemin [texte] clé du fichier : attestation jointe par le propriétaire, ou preuve gardée avec la décision
  ordre_preuve_empreinte [texte] empreinte SHA-256 de ce fichier
  ordre_voie [liste(annuaire, editeur_annuaire, editeur_attestation)] voie de la décision : accès automatique à l'annuaire de l'Ordre, ou l'éditeur, sur l'annuaire ou sur l'attesta
  ordre_decide_le [instant] vérification, refus ou radiation constatée
  ordre_reverifie_le [instant] dernière revérification de l'année, « Revérifiée le … »
  ordre_a_reverifier_le [jour] date de la prochaine revérification annuelle
  ordre_motif [texte] raison d'un refus ou d'une radiation, montrée au propriétaire du cabinet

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

clients : fiche d'un client de l'établissement, particulier ou professionnel, ou son client comptoir ; dans un cabinet, fiche née du dossier d'un client lié.
  formulaire : nom, type_client, pays, territoire_hors_union, statut, siren, siret, numero_tva, identifiant_etranger, code_service, numero_tgca, cinq_salaries, nom_contact, adresse, complement_adresse, code_postal, ville, livraison_adresse, livraison_complement, livraison_code_postal, livraison_ville, livraison_pays, facturation_adresse, telephone, email, delai_paiement_jours, fin_de_mois, mode_paiement_prefere, notes
  type_societe [liste(entreprise, cabinet), obligatoire] type de la société de l'établissement
  dossier_id [→ dossiers_cabinet] dossier du client lié ; exigé dans un cabinet, vide partout ailleurs, jamais montré
  comptoir [booléen] client comptoir de l'établissement, ni listé, ni choisi, ni modifié
  type_client [liste(particulier, professionnel)] particulier ou professionnel
  nom [texte, obligatoire] nom ou dénomination ; « Client anonymisé » après l'anonymisation
  nom_cle [clé(nom), obligatoire] nom sans casse ni accents
  pays [texte] code du pays ou du territoire ; la métropole et l'outre-mer (FR, GP, MQ, GF, RE, YT, MF, BL, PM) sont établis 
  territoire_hors_union [liste(canaries, ceuta, melilla, aland, athos, heligoland, busingen, livigno, campione)] territoire hors de l'Union pour la TVA, dans un pays de l'Union : une vente vers lui est une exportation
  statut [liste(assujetti, non_assujetti, entite_publique)] statut d'un professionnel établi en France, qui décide du circuit de ses factures
  siren [texte] SIREN d'un professionnel établi en France
  siret [texte] SIRET, exigé pour une entité publique
  numero_tva [texte] n° de TVA intracommunautaire, sans séparateurs
  identifiant_etranger [texte] autre identifiant d'un professionnel établi hors de France
  code_service [texte] code du service d'une entité publique chargé du paiement
  numero_tgca [texte] n° d'identification TGCA d'un professionnel, dans un établissement de Saint-Martin
  cinq_salaries [booléen] « Cinq salariés au plus, achat hors de son activité principale », sur la déclaration du client
  nom_contact [texte] personne à qui s'adressent la facture et le devis
  adresse [texte] adresse
  complement_adresse [texte] complément de l'adresse
  code_postal [texte] code postal
  ville [texte] ville
  livraison_adresse [texte] adresse de livraison ; vide : son adresse
  livraison_complement [texte] complément de l'adresse de livraison
  livraison_code_postal [texte] code postal de livraison
  livraison_ville [texte] ville de livraison
  livraison_pays [texte] pays ou territoire de livraison
  facturation_adresse [texte] adresse de facturation entière, telle qu'elle s'imprime ; vide : son adresse
  telephone [texte] téléphone
  email [texte] adresse où partent ses factures et ses relances
  email_cle [clé(email)] adresse e-mail sans casse
  delai_paiement_jours [petit] délai de paiement en jours ; vide : celui de l'établissement
  fin_de_mois [booléen] délai compté fin de mois
  mode_paiement_prefere [liste(especes, carte_bancaire, cheque, virement, prelevement, titres_restaurant, cheques_vacances)] mode présélectionné à l'encaissement
  factures_papier_le [instant] « Préfère recevoir ses factures sur papier » cochée à cet instant ; vide : la case est décochée
  notes [texte] ce qui sert à la vente
  import_fichier_id [→ imports_fichiers] import qui a créé la fiche, avec sa date, son fichier et sa source
  archive_le [instant] archivage : la fiche n'est plus proposée et se restaure
  doublon_de_id [→ clients] fiche gardée, pour un doublon archivé
  anonymise_le [instant] anonymisation, définitive
  anonymisation_refusee_le [instant] dernier refus d'une anonymisation ; vide après l'anonymisation
  limitee_le [instant] début de l'« Utilisation limitée » en cours ; vide une fois levée
  limitee_motif [liste(exactitude_contestee, traitement_illicite, droit_en_justice, opposition_en_examen)] motif de l'« Utilisation limitée »
  cree_par_id [→ users] compte qui a créé la fiche ; vide pour le client comptoir
  modifie_le [instant] dernière modification de la fiche par une personne
  modifie_par_id [→ users] compte de cette modification
  derniere_activite_le [instant, obligatoire] dernier document, paiement ou changement de la fiche, écrit dans sa transaction ; la création pour le client c
  a_encaisser [centimes] restes dus de ses factures ouvertes et de ses reçus d'acompte, tenus dans la transaction de chaque facture, av
  solde_crediteur [centimes] crédits d'avoir qui lui restent, tenus de même
  dernier_achat_le [instant] émission de sa dernière facture ou de son dernier ticket ; vide pour le client comptoir

clotures_caisse : la clôture d'une journée, le ticket Z, avec ses totaux calculés une seule fois ; leur détail par rubrique, par taux et par mode est dans `lignes_cloture`.
  formulaire : aucune
  numero [texte, obligatoire] numéro de la série « Z », de l'année de la journée
  journee [jour, obligatoire] journée clôturée, au calendrier de l'établissement
  cloturee_le [instant, obligatoire] instant de la clôture
  cloturee_par_id [→ users] compte qui a clôturé la journée ; vide pour la clôture automatique
  cloturee_par_nom [texte] son nom à cet instant
  nombre_ventes [entier] ventes aux particuliers comptées, celles des seules lignes sur la marge comprises : nombre de la ligne « vente
  nombre_avoirs [entier] avoirs de particuliers comptés : nombre de la ligne « avoirs » sans taux
  net_ht [centimes] net des particuliers, HT : lignes « ventes » et « acomptes_biens », moins « avoirs »
  net_tva [centimes] sa TVA, ou sa TGCA à Saint-Martin
  net_ttc [centimes] son TTC
  encaisse [centimes] encaissé, contre-passations déduites : lignes « encaissements » de tous les modes
  gt_ventes [centimes] grand total perpétuel des ventes TTC de tout client après le dernier document compté : lignes « ventes », « ma
  gt_ventes_absolu [centimes] le même, avoirs comptés en plus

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

codes_confirmation : un courrier recommandé et son code à usage unique, pour vérifier la société, qui le demande en s'abonnant, ou pour une procédure de l'éditeur.
  formulaire : reference_envoi
  motif [liste(verification, liberation_siren, liberation_siret, recuperation), obligatoire] vérification de la société, libération d'un SIREN ou d'un SIRET pris à tort, ou récupération et transfert forc
  recuperation_id [→ recuperations_propriete] procédure de récupération ou de transfert forcé que ce code fait avancer
  siren [texte, obligatoire] SIREN de l'entreprise à qui part le courrier, saisi sur la page du code
  siret [texte] SIRET à libérer
  destinataire [texte, obligatoire] représentant légal à qui la lettre est adressée ; pour une personne morale dirigeante, à l'attention de son re
  denomination [texte, obligatoire] dénomination imprimée sur la lettre
  adresse [texte, obligatoire] voie du siège
  complement_adresse [texte] complément de cette adresse
  code_postal [texte, obligatoire] code postal du siège
  ville [texte, obligatoire] commune du siège
  source_adresse [liste(rne, sirene, extrait), obligatoire] registre national des entreprises, répertoire Sirene, ou extrait déposé et examiné par l'éditeur ; la lettre l
  diffusion_partielle [booléen] unité en diffusion partielle : avant la validation, la page ne montre que le destinataire et la commune
  code_hache [texte] secret : empreinte argon2id du code, avec son propre sel ; vidée trente jours après son terme
  voie [liste(interface, guichet)] par l'interface de La Poste, ou au guichet par l'éditeur quand elle refuse l'adresse
  reference_envoi [texte] numéro du recommandé
  envoye_le [instant] départ de la lettre ; vide tant que La Poste ne l'a pas acceptée
  expire_le [instant] fin du code, trente jours après le départ
  remis_le [instant] avis de réception : remise contre signature
  retourne_le [instant] lettre revenue sans avoir été remise
  utilise_le [instant] saisie du bon code
  saisi_par_id [→ users] pour une vérification : compte de la personne qui a saisi le code, devenue propriétaire
  saisi_par_nom [texte] son nom à cet instant
  procedure_faite_le [instant] libération faite par l'éditeur sur la preuve de ce code
  annule_le [instant] remplacement par un nouveau courrier, clôture de l'inscription ou abandon de la procédure
  demande_par_id [→ users] propriétaire qui a demandé ce courrier ; vide pour un courrier de l'éditeur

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

contrats_location : contrat de location d'un bien à un client, de son brouillon à sa clôture, avec le dépôt de garantie encore détenu.
  formulaire : client_id, service_id, objet, debut, fin, moyen_de_transport, prix_ttc, periodicite, depot_prevu, conditions_restitution, signe_le, clos_le
  client_id [→ clients, obligatoire] locataire
  service_id [→ services, obligatoire] service de location facturé ; sa fiche donne le taux de TVA et la catégorie de la facture du loyer
  objet [texte, obligatoire] bien loué
  debut [jour, obligatoire] premier jour de la location
  fin [jour, obligatoire] dernier jour de la location ; la durée se lit de ces deux jours
  moyen_de_transport [liste(aucun, vehicule, bateau)] case « Moyen de transport » ; un bateau a son propre seuil de durée
  prix_ttc [centimes, obligatoire] prix TTC de chaque échéance
  periodicite [liste(unique, hebdomadaire, mensuelle), obligatoire] rythme des loyers
  depot_prevu [centimes] dépôt de garantie prévu au contrat
  conditions_restitution [texte] conditions de restitution, exigées dès que le contrat se propose par le lien ou se signe
  propose_le [instant] envoi du contrat par le lien de réponse ; le retrait du lien le vide, et le contrat se modifie de nouveau
  numero [texte] numéro de la série « CTR », pris à la signature
  signe_le [jour] jour de la signature ; vide pour un brouillon
  signature [liste(papier, en_ligne)] signé sur papier, ou accepté par le lien de réponse
  prochaine_echeance [jour] prochain loyer à préparer, avancé dans la transaction qui prépare la facture ; vide quand il n'en reste aucun
  clos_le [jour] clôture du contrat
  depot_detenu [centimes] dépôt reçu ni rendu ni gardé, changé dans la transaction de chaque dépôt reçu, rendu ou gardé
  auteur_id [→ users, obligatoire] compte qui a créé le contrat, au nom de qui se prépare la facture du loyer
  statut [calculé texte : `CASE WHEN clos_le IS NOT NULL THEN 'clos' WHEN signe_le IS NOT NULL THEN 'signe' ELSE 'brouil, obligatoire] état montré par la liste

decisions_associes : une décision signée, déposée en PDF, avec l'affectation du résultat qu'elle prend.
  formulaire : nature, objet, exercice, forme, decidee_le, resultat, reserve_legale, reserves_statutaires, autres_reserves, report_a_nouveau, dividendes, preleve_reserves, preleve_report, couverture_acomptes
  nature [liste(approbation_comptes, distribution, acompte_sur_dividende, autre), obligatoire] approbation des comptes, distribution prise à part, acompte sur dividende ou autre décision
  objet [texte] objet d'une autre décision
  exercice [jour] date de clôture de l'exercice approuvé, distribué ou, pour un acompte, dont le dividende est anticipé
  forme [liste(assemblee, consultation_ecrite, acte_unanime, associe_unique, dirigeants), obligatoire] assemblée, consultation écrite, acte signé de tous, décision de l'associé unique, ou décision du gérant, du co
  decidee_le [jour, obligatoire] date de la décision
  resultat [centimes] bénéfice affecté, ou perte en négatif
  reserve_legale [centimes] dotation à la réserve légale
  reserves_statutaires [centimes] dotation aux réserves statutaires
  autres_reserves [centimes] dotation aux autres réserves
  report_a_nouveau [centimes] somme portée au report à nouveau, une perte en négatif
  dividendes [centimes] dividendes votés
  preleve_reserves [centimes] somme prise sur les réserves
  preleve_report [centimes] somme prise sur le report à nouveau
  couverture_acomptes [texte] façon dont la décision couvre les acomptes versés au-delà du dividende voté
  remplace_id [→ decisions_associes] décision déposée que celle-ci corrige, qui reste lisible
  chemin [texte, obligatoire] clé du PDF signé dans le stockage
  taille [grand(1,9223372036854775807), obligatoire] octets
  empreinte [texte, obligatoire] SHA-256 du PDF
  depose_par_nom [texte, obligatoire] auteur du dépôt, son nom à cet instant
  depose_par_qualite [liste(proprietaire, expert_comptable, juriste, signataire), obligatoire] sa qualité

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

demandes_inscription : une demande d'inscription d'une société qui attend que son lien soit suivi, avant toute société.
  formulaire : email, siren, type, password
  email [texte, obligatoire] adresse du propriétaire, où part le lien
  siren [texte, obligatoire] SIREN saisi ; plusieurs demandes du même SIREN peuvent attendre
  type [liste(entreprise, cabinet), obligatoire] type d'activité choisi, qui peut encore changer sur la page du lien
  password [texte, obligatoire] secret : empreinte argon2id du mot de passe choisi
  conditions_version [texte, obligatoire] version des conditions générales acceptée à l'instant de la demande
  adresse_ip [texte, obligatoire] adresse IP de la demande
  jeton_hache [texte, obligatoire] secret : empreinte SHA-256 du lien envoyé, comparée en temps constant
  expire_le [instant, obligatoire] fin du lien, 24 heures après son envoi
  consommee_le [instant] création de la société par cette demande ; le lien ne sert plus

demandes_personnes : la demande d'une personne sur ses données, son échéance et sa réponse.
  formulaire : personne_nom, personne_email, natures, recue_le, canal, prolongee_mois, prolongee_motif, donnees_gardees
  etat [liste(transmise, recue, prolongee, faite, faite_en_partie, refusee)] « transmise » par l'éditeur attend d'être notée
  personne_nom [texte] nom de la personne ; vide une fois effacé
  personne_email [texte] son adresse e-mail, si elle la donne
  natures [liste de texte, obligatoire] droits demandés : acces, rectification, effacement, limitation, opposition, portabilite
  canal [liste(courrier, email, comptoir, telephone, editeur, autre), obligatoire] par où elle est arrivée
  texte_transmis [texte] texte de la demande que l'éditeur transmet
  transmise_le [instant] instant de cette transmission
  recue_le [jour] jour de la réception, au calendrier du territoire du siège ; vide tant qu'une demande transmise n'est pas noté
  echeance_le [calculé jour : `((recue_le + interval '1 month')::date + make_interval(months => coalesce(prolongee_mois, 0)::] un mois après la réception, au même quantième ou au dernier jour du mois, plus la prolongation
  prolongee_mois [petit] mois de prolongation
  prolongee_le [instant] instant de la prolongation
  prolongee_motif [texte] son motif
  prolongee_par_id [→ users] qui l'a notée
  prolongee_par_nom [texte] son nom à cet instant
  donnees_gardees [liste de texte] données gardées, chaque code disant la donnée, son motif et son terme : documents, livre_police, paie, echange
  client_id [→ clients] fiche d'où la demande a été notée
  etablissements_vises [liste de uuid] établissements que vise une demande notée dans l'espace de la société
  notee_le [instant] instant de la note
  notee_par_id [→ users] qui l'a notée
  notee_par_nom [texte] son nom à cet instant
  repondue_le [instant] instant de la réponse
  repondue_par_id [→ users] qui a répondu
  repondue_par_nom [texte] son nom à cet instant
  reponse_chemin [texte] clé du PDF de la réponse dans le stockage
  reponse_empreinte [texte] son SHA-256
  effacee_le [instant] instant où la fonction des effacements a vidé la demande

demandes_recuperation : une demande de récupération de l'accès du propriétaire ou de transfert forcé, reçue de la page publique ; la fonction de la base qui la range ne lit aucune soci
  formulaire : nature, siren, demandeur_nom, demandeur_email, designe_nom, designe_email
  nature [liste(recuperation, transfert), obligatoire] accès du propriétaire perdu, ou transfert forcé de la propriété
  siren [texte] SIREN saisi, inscrit ou non dans PILIQI ; plusieurs demandes peuvent porter le même
  demandeur_nom [texte] nom du demandeur, jamais dit à la société
  demandeur_email [texte] adresse où lui répondre ; pour une récupération, nouvelle adresse de connexion du propriétaire
  designe_nom [texte] pour un transfert : personne que le représentant légal désigne, administrateur actif ou personne à inviter
  designe_email [texte] pour un transfert vers un compte nouveau : adresse où part son invitation
  statut [liste(recue, refusee, recevable)] à examiner sous dix jours, refusée avec son motif, ou recevable, que la société existe ou non
  decidee_le [instant] instant de cet examen
  motif_refus [texte] motif envoyé au demandeur
  videe_le [instant] instant où la fonction des effacements a vidé la demande

devis : devis de l'établissement, version par version, du brouillon à sa transformation, avec l'identité, les cases et les totaux que l'émission fige.
  formulaire : client_id, livraison_adresse, livraison_complement, livraison_code_postal, livraison_ville, livraison_pays, transport_par, livraison_corse, facturation_adresse, facturation_complement, facturation_code_postal, facturation_ville, facturation_pays, reference_client, nature_operation, date_validite, date_prevue, delai_execution_jours, retractation_exclue, hors_etablissement, intervention_urgente, lieu_intervention, conditions_paiement, notes, remise_totale_pourcentage, remise_totale_montant
  statut [liste(brouillon, emis, accepte, refuse, expire, converti, remplace, retracte)] état ; un devis émis dont la validité est passée se traite comme expiré dès son échéance ; converti se pose à 
  client_id [→ clients, obligatoire] client
  vendeur_id [→ users, obligatoire] compte qui a fait le devis
  vendeur_nom [texte, obligatoire] son nom à l'émission
  remplace_devis_id [→ devis] version que celle-ci remplace, imprimée
  chantier_id [→ chantiers] chantier dont ce devis est un avenant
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
  client_petit_professionnel [booléen] case « Cinq salariés au plus, achat hors de son activité principale » de la fiche, copiée avec le statut du cl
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
  reference_client [texte] référence donnée par le client
  nature_operation [liste(vente_france, export, livraison_territoire_francais, livraison_intracommunautaire, vente_a_distance, pre] nature de l'opération, qui décide de la TVA et des mentions
  franchise_en_base [booléen] société en franchise en base à la date du document
  date_validite [jour, obligatoire] dernier jour où le devis s'accepte, au calendrier de l'établissement
  date_prevue [jour] date prévue de la livraison ou de la prestation
  delai_execution_jours [petit] délai après l'acceptation, à la place de la date prévue
  retractation_exclue [liste(sur_mesure, reparation_urgente, date_fixee)] case « Pas de droit de rétractation », avec son motif : biens faits selon les spécifications du client, répara
  hors_etablissement [booléen] case « Signé hors de l'établissement (chez le client) »
  intervention_urgente [booléen] case « Intervention urgente demandée par le client », qui permet un paiement avant la fin du septième jour
  depannage [booléen] devis de dépannage, réparation ou entretien à domicile, selon le réglage de l'établissement
  depannage_prix [centimes] prix TTC de ce devis ; vide : « Devis gratuit »
  lieu_intervention [texte] lieu de l'intervention ou adresse des travaux, une ligne par ligne saisie
  mention_taux_intermediaire [texte] certification du client pour les travaux au taux intermédiaire, ou mention qui en tient lieu, mot pour mot
  mention_taux_intermediaire_reference [texte] référence imprimée sous cette mention
  mention_taux_reduit [texte] même mention pour les travaux au taux réduit
  mention_taux_reduit_reference [texte] référence imprimée sous cette mention
  attestation_assurance_id [→ attestations_assurance] attestation d'assurance décennale jointe, celle en vigueur à l'émission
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
  emetteur_mediateur [texte] médiateur de la consommation et son site, imprimés sur un devis à un particulier
  conditions_paiement [texte] conditions de paiement
  notes [texte] texte libre imprimé
  numero [texte] numéro de la série « DEV », pris à la première émission
  emis_le [instant] instant de cette émission
  date_emission [jour] date du devis, au calendrier de l'établissement
  remise_totale_pourcentage [taux(1,10000)] remise sur le total saisie en pourcentage, répartie sur les lignes de vente
  remise_totale_montant [centimes] remise sur le total saisie en euros, répartie de même
  remise_fidelite [booléen] la remise sur le total est la remise de fidélité
  total_ht [centimes] somme des HT des lignes au régime général ; une ligne sur la marge n'y compte pas
  total_tva [centimes] somme des TVA de ces mêmes lignes
  total_ttc_marge [centimes] somme des TTC des lignes sur la marge, imprimée sans HT ni TVA
  total_ttc [calculé centimes : `total_ht + total_tva + total_ttc_marge`, obligatoire] TTC du devis
  pdf_chemin [texte] PDF archivé à l'émission, clé tirée au hasard dans l'espace de l'établissement
  pdf_empreinte [texte] empreinte SHA-256 de ce PDF

distributions : la distribution de dividendes ou l'acompte que prend une décision, avec sa date de mise en paiement.
  formulaire : montant_total, mise_en_paiement_le, benefice_bilan
  decision_id [→ decisions_associes, obligatoire] décision qui la prend
  nature [liste(dividende, acompte), obligatoire] dividende, ou acompte sur dividende
  exercice [jour, obligatoire] date de clôture de l'exercice distribué ou anticipé
  montant_total [centimes, obligatoire] somme distribuée
  mise_en_paiement_le [jour, obligatoire] date de mise en paiement
  justice_chemin [texte] décision de justice qui prolonge les neuf mois, clé du fichier
  justice_taille [grand(1,9223372036854775807)] octets
  justice_empreinte [texte] son SHA-256
  bilan_chemin [texte] bilan certifié d'un acompte, clé du fichier
  bilan_taille [grand(1,9223372036854775807)] octets
  bilan_empreinte [texte] son SHA-256
  benefice_bilan [centimes] bénéfice distribuable de ce bilan
  note_par_nom [texte, obligatoire] auteur de la note, son nom à cet instant
  note_par_qualite [liste(proprietaire, expert_comptable, juriste, signataire), obligatoire] sa qualité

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

echeances_foyer : une échéance ou une note du foyer fiscal d'un dirigeant ; les échéances de la société cliente sont dans `echeances`.
  formulaire : nature, texte, due_le
  foyer_id [→ foyers_fiscaux, obligatoire] foyer fiscal
  nature [liste(declaration_revenus, ifi, note), obligatoire] échéance de la déclaration de revenus ou de l'impôt sur la fortune immobilière, ou note
  texte [texte, obligatoire] intitulé de l'échéance, ou texte de la note
  due_le [jour] date limite, proposée par le calendrier fiscal ; vide pour une note
  faite_le [instant] échéance marquée faite
  faite_par_id [→ users] qui l'a marquée
  faite_par_nom [texte] son nom à cet instant
  ajoutee_par_id [→ users, obligatoire] auteur
  ajoutee_par_nom [texte, obligatoire] son nom à cet instant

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

envois_documents : envoi par e-mail d'un document de l'établissement, d'une relance ou d'un rappel, avec son PDF joint et son état de remise.
  formulaire : destinataire, copie_cachee, objet, message
  sorte [liste(document, lien_paiement, relance, rappel_devis, confirmation, accuse_retractation)] envoi d'un document, envoi du seul lien de paiement d'une facture, sans son PDF, relance d'une facture, rappel
  facture_id [→ factures] ticket ou facture envoyé ou relancé
  avoir_id [→ avoirs] avoir envoyé
  devis_id [→ devis] devis envoyé, rappelé ou confirmé
  contrat_location_id [→ contrats_location] contrat de location envoyé avec son lien
  recu_paiement_id [→ recus_paiement] reçu envoyé
  commande_fournisseur_id [→ commandes_fournisseur] commande envoyée au fournisseur
  lien_paiement_id [→ liens_paiement] lien de paiement que porte l'e-mail de la facture ou de sa relance
  niveau_relance [petit] rang de la relance d'une facture
  jour [jour, obligatoire] jour de l'envoi au calendrier de l'établissement, qui borne les relances et les rappels
  destinataire [texte, obligatoire] adresse du destinataire, gardée avec l'envoi même pour un client comptoir
  copie_cachee [texte] adresse en copie cachée
  objet [texte, obligatoire] objet de l'e-mail
  message [texte, obligatoire] message envoyé
  pdf_chemin [texte] PDF joint, tel qu'il est parti ; vide pour l'envoi d'un devis, dont le lien donne le PDF
  pdf_empreinte [texte] empreinte SHA-256 de ce PDF
  expediteur_id [→ users] membre qui envoie ; vide pour un envoi de l'établissement, fait par PILIQI
  expediteur_nom [texte] son nom à cet instant
  statut [liste(en_attente, envoye, remis, refuse, echec)] en attente, « Envoyé », « Remis au serveur du destinataire », « Refusé : adresse inconnue » ou « En échec »
  cause [texte] vraie cause d'un refus, d'un échec ou d'une nouvelle tentative, en clair
  tentatives [petit] tentatives faites, trois au plus
  prochaine_tentative_le [instant] instant de la prochaine tentative ; vide quand il n'en reste aucune à faire
  identifiant_fournisseur [texte] identifiant du message chez le fournisseur d'e-mails
  envoye_le [instant] instant où le fournisseur d'e-mails l'a pris

equipes_dossier : les rôles d'un compte du cabinet dans un dossier, une ligne par période ; un changement clôt la ligne et en ouvre une autre. Le comptable déclaré et ses membres
  formulaire : role, gestionnaire_paie, juriste
  dossier_id [→ dossiers_cabinet, obligatoire] dossier
  user_id [→ users, obligatoire] propriétaire ou membre du cabinet
  role [liste(signataire, chef_de_mission, collaborateur_comptable, assistant, consultation)] rôle du dossier, un seul par personne ; vide pour qui n'a que la paie ou le juridique
  gestionnaire_paie [booléen] gestionnaire de paie, en plus ou seul
  juriste [booléen] juriste, en plus ou seul
  confie_par_id [→ users, obligatoire] propriétaire qui a donné ces rôles
  confie_par_nom [texte, obligatoire] son nom à cet instant
  retire_le [instant] fin de ces rôles : changement, retrait du dossier, du compte ou de la qualité
  retire_par_id [→ users] propriétaire qui les a retirés ; vide quand PILIQI les retire avec la qualité
  retire_par_nom [texte] son nom à cet instant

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

exercices : un exercice de la société, ses dates, qui le tient et sa clôture.
  formulaire : fin, tenue
  debut [jour, obligatoire] premier jour, au calendrier de chaque établissement
  fin [jour, obligatoire] dernier jour ; d'office le dernier jour du mois de fin d'exercice
  fin_confirmee_le [instant] date de clôture saisie ou confirmée par la société : premier exercice, et exercice ouvert en 2026
  fin_confirmee_par_id [→ users] propriétaire ou administrateur autorisé qui l'a confirmée
  fin_confirmee_par_nom [texte] son nom à cet instant
  tenue [liste(dans_piliqi, par_expert_comptable, hors_de_piliqi), obligatoire] « Tenue dans PILIQI », « Tenue par mon expert-comptable » ou « Tenue hors de PILIQI » ; sans « Comptabilité » 
  etat [liste(ouvert, clos, sans_objet)] sans objet : exercice déjà ouvert d'une année revenue au régime micro
  clos_le [instant] clôture définitive
  clos_par_nom [texte] nom de qui a clôturé, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société »
  donnees_effacees_le [instant] données dont le terme est passé effacées, sur l'accord du propriétaire, dix ans après sa fin ; un exercice gar

exports_personnes : l'export des données d'une personne, pour sa demande, ou des pièces de paie d'un salarié nommé, préparé en arrière-plan.
  formulaire : salarie_nom, avec_livre_police
  nature [liste(personne, paie_salarie), obligatoire] données d'une personne, ou pièces de paie d'un salarié
  demande_id [→ demandes_personnes] demande que l'export sert
  etablissements [liste de uuid] établissements choisis
  clients [liste de uuid] fiches clients choisies
  fournisseurs [liste de uuid] fiches de fournisseurs dont elle est le contact
  salarie_nom [texte] nom du salarié, tel qu'il figure sur ses pièces
  avec_livre_police [booléen] avec ses lignes du livre de police, pour qui le lit
  etat [liste(en_preparation, pret, echec, efface)] état
  chemin [texte] clé du ZIP dans le stockage
  taille [grand(1,9223372036854775807)] octets
  empreinte [texte] SHA-256 du ZIP
  motif_echec [texte] cause d'un échec, sans donnée d'une personne
  prepare_par_nom [texte, obligatoire] nom de qui l'a préparé, à cet instant
  pret_le [instant] instant où il a été prêt
  efface_le [instant] effacement du fichier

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

fils_messages : un fil de messages entre la société et son comptable, cabinet lié ou expert-comptable déclaré, un par sujet.
  formulaire : sujet, paie
  sujet [texte, obligatoire] sujet du fil
  sujet_cle [clé(sujet), obligatoire] sujet sans casse ni accents
  paie [booléen] marque « Paie », qui ne s'enlève jamais
  origine [liste(compte, piliqi)] ouvert par un compte, ou par PILIQI pour signaler un réglage fiscal
  ouvert_par_nom [texte] nom de l'auteur à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société » ; vide 
  dernier_message_le [instant, obligatoire] instant du dernier message
  clos_le [instant] clôture du fil
  clos_motif [liste(par_le_comptable, lien_termine)] clos par le comptable, ou « Close, lien terminé »
  clos_par_nom [texte] nom de qui l'a clos, comme pour l'auteur

fonctions_societe : chaque fonction prise par une société, en périodes datées, que lit la garde commune de chaque page, geste et tâche ; une ligne sans début est un choix fait avan
  formulaire : fonction
  fonction [liste(tva_en_temps_reel, charges, chiffres_cles, tresorerie, stockage, devis_en_ligne, comptabilite, votre_com, obligatoire] fonction prise ; le paiement par lien, compris dans le forfait, n'en est pas une
  pour_elle_meme [booléen] prise pour elle-même ; faux pour « Charges » ajoutée d'elle-même avec « TVA en temps réel » ou « Comptabilité 
  debut [instant] premier instant de la fonction ; vide tant que la société n'est pas validée
  ajoutee_par_id [→ users, obligatoire] propriétaire qui l'ajoute
  retrait_prevu_le [instant] retrait à venir, au premier instant du mois suivant ou de l'année suivante ; la fonction n'est plus prise dès 
  retrait_demande_le [instant] instant de la demande de retrait
  retiree_par_id [→ users] propriétaire qui la retire
  fin [instant] fin de la période, à l'instant prévu, posée par la tâche qui applique le retrait et tous ses effets

formalites : une formalité faite sur le guichet unique, hors de PILIQI, notée avec son récépissé.
  formulaire : nature, objet, exercice, faite_le, reference
  nature [liste(depot_comptes, beneficiaires_effectifs, modification), obligatoire] dépôt des comptes, bénéficiaires effectifs ou modification
  objet [texte] ce qui est modifié
  exercice [jour] date de clôture de l'exercice dont les comptes sont déposés
  faite_le [jour, obligatoire] date du dépôt
  reference [texte] référence du guichet
  chemin [texte, obligatoire] clé du récépissé dans le stockage
  taille [grand(1,9223372036854775807), obligatoire] octets
  empreinte [texte, obligatoire] son SHA-256
  note_par_nom [texte, obligatoire] auteur de la note, son nom à cet instant
  note_par_qualite [liste(proprietaire, expert_comptable, juriste, signataire), obligatoire] sa qualité

foyers_fiscaux : le dossier du foyer fiscal d'un dirigeant, rattaché au dossier d'un client lié ; ses pièces sont dans `pieces_dossier`, ses notes et ses échéances dans `echeanc
  formulaire : dirigeant
  dossier_id [→ dossiers_cabinet, obligatoire] dossier de rattachement, dont le foyer suit le lien
  dirigeant [texte, obligatoire] nom du dirigeant dont c'est le foyer
  cree_par_id [→ users, obligatoire] qui l'a créé
  cree_par_nom [texte, obligatoire] son nom à cet instant

immobilisations : la fiche de chaque immobilisation de la société, née d'une ligne de charge validée, du bilan d'ouverture ou d'une saisie à la main, et sa sortie.
  formulaire : compte_id, libelle, acquise_le, mise_en_service_le, valeur, duree_mois, amortissements_anterieurs, sortie_le, nature_sortie, prix_cession
  ligne_de_charge_id [→ lignes_de_charge] ligne de charge cochée « Immobilisation » dont la validation l'a créée
  bilan_ouverture_id [→ bilans_ouverture] bilan d'ouverture où elle est saisie
  compte_id [→ comptes, obligatoire] compte d'immobilisation
  libelle [texte, obligatoire] libellé
  acquise_le [jour, obligatoire] date d'acquisition : celle de la pièce de la charge, ou saisie
  mise_en_service_le [jour] date de mise en service, saisie ; l'amortissement en part
  valeur [centimes, obligatoire] valeur d'origine : base HT, TVA non déductible comprise
  duree_mois [petit] durée d'amortissement linéaire, saisie ; vide pour un bien qui ne s'amortit pas
  amortissements_anterieurs [centimes] amortissements linéaires d'avant le bilan d'ouverture
  sortie_le [jour] date de sortie
  nature_sortie [liste(cession, rebut, charge_corrigee)] cession, mise au rebut, ou extourne de la charge qui l'a créée
  prix_cession [centimes] prix de cession hors taxe
  sortie_ecriture_id [→ ecritures] écriture de la sortie, proposée au brouillard ; vide pour une charge corrigée, que son extourne sort
  saisie_par_nom [texte, obligatoire] nom de qui a validé la charge ou saisi la fiche en dernier, à cet instant, suivi de son cabinet, ou de « exper

imports_ecritures : le fichier d'un bilan d'ouverture importé, FEC de l'exercice précédent ou balance.
  formulaire : nom_fichier
  exercice_id [→ exercices, obligatoire] exercice que le bilan ouvre
  format [liste(fec, balance), obligatoire] format lu dans son contenu
  nom_fichier [texte, obligatoire] nom du fichier reçu, nettoyé
  taille [entier, obligatoire] taille en octets ; elle ne compte pas dans la place des documents
  empreinte [texte, obligatoire] empreinte SHA-256 du fichier
  chemin [texte, obligatoire] fichier gardé dans le stockage objet, clé tirée au hasard dans l'espace de la société
  analysee_le [instant, obligatoire] contrôle antivirus qui n'a rien trouvé, avant l'enregistrement
  importe_par_nom [texte, obligatoire] nom de qui l'importe, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société »

lettrages : un lettrage de lignes d'un même compte et d'un même compte auxiliaire, ou le délettrage qui l'annule.
  formulaire : aucune
  nature [liste(total, partiel, annulation), obligatoire] total : chaque ligne est soldée ; partiel : une ligne garde un restant ; annulation : délettrage
  compte_id [→ comptes, obligatoire] compte
  tiers_id [→ tiers] compte auxiliaire
  code [texte] `EcritureLet`, en majuscules pour un lettrage total, en minuscules pour un partiel, jamais repris dans le même
  annule_lettrage_id [→ lettrages] lettrage que l'annulation défait
  auteur_nom [texte, obligatoire] nom de qui lettre ou délettre, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la so

liens_des_devis : lien de réponse d'un envoi de devis ou de contrat de location, réponse du client en ligne ou notée par l'établissement, et rétractation, chacune écrite une seul
  formulaire : forme, date_reponse, signataire, motif_refus, commencer_avant_delai, retrait_motif, retractation_recue_le, retractation_nom, retractation_email
  devis_id [→ devis] devis envoyé ou répondu
  contrat_location_id [→ contrats_location] contrat de location proposé par le même lien de réponse
  envoi_document_id [→ envois_documents] envoi qui porte le lien ; vide pour une réponse notée sans lien
  empreinte_du_secret [texte] empreinte SHA-256 du secret du lien, comparée en temps constant ; vide pour une réponse notée sans lien
  retire_le [instant] instant où le lien cesse de valoir avant toute réponse
  retire_par_id [→ users] compte qui l'a retiré ou remplacé
  retire_par_nom [texte] son nom à cet instant
  retrait_cause [liste(retire, nouvel_envoi, nouvelle_version)] ce que dit la page de l'ancien lien
  retrait_motif [texte] motif facultatif du retrait
  reponse [liste(acceptation, refus)] réponse du client, écrite une seule fois
  repondue_le [instant] instant où la réponse s'enregistre
  date_reponse [jour] date de l'acceptation ou du refus, au calendrier de l'établissement
  forme [liste(en_ligne, dans_l_etablissement, hors_de_l_etablissement, courrier, email, oral)] forme de l'acceptation
  signataire [texte] nom tapé par le client, ou nom du signataire noté
  motif_refus [texte] motif facultatif d'un refus
  commencer_avant_delai [booléen] demande d'un particulier que la prestation commence avant la fin du délai de rétractation
  notee_par_id [→ users] membre qui note la réponse ; vide pour une réponse par le lien
  notee_par_nom [texte] son nom à cet instant
  reference_acceptation [texte] numéro de la série « ACC » d'une acceptation en ligne
  empreinte_document [texte] empreinte SHA-256 du PDF accepté
  adresse_ip [texte] adresse d'où vient la réponse en ligne, jamais imprimée
  navigateur [texte] navigateur de cette réponse, jamais imprimé
  signe_nom [texte] nom d'origine du fichier du document signé, nettoyé
  signe_type [liste(pdf, jpeg, png)] type lu dans son contenu
  signe_taille [entier] taille en octets
  signe_empreinte [texte] empreinte SHA-256
  signe_chemin [texte] clé tirée au hasard dans l'espace de l'établissement
  signe_analysee_le [instant] contrôle antivirus qui n'a rien trouvé, avant l'enregistrement
  retractation_recue_le [jour] date de réception de la rétractation d'un particulier
  retractation_notee_le [instant] instant où elle s'enregistre, que porte l'accusé de réception
  retractation_nom [texte] nom et prénom tapés par le client
  retractation_email [texte] adresse de l'accusé de réception
  retractation_notee_par_id [→ users] membre qui note une rétractation reçue par courrier ou par e-mail ; vide par le lien
  retractation_notee_par_nom [texte] son nom à cet instant
  retractation_piece_nom [texte] nom d'origine du fichier de la rétractation, nettoyé
  retractation_piece_type [liste(pdf, jpeg, png)] type lu dans son contenu
  retractation_piece_taille [entier] taille en octets
  retractation_piece_empreinte [texte] empreinte SHA-256
  retractation_piece_chemin [texte] clé tirée au hasard dans l'espace de l'établissement
  retractation_piece_analysee_le [instant] contrôle antivirus qui n'a rien trouvé, avant l'enregistrement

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

lignes_cloture : un montant d'une clôture du jour, du mois ou de l'exercice, par rubrique et par taux ou par mode, avec son grand total perpétuel.
  formulaire : aucune
  cloture_caisse_id [→ clotures_caisse] clôture du jour
  cloture_periode_id [→ clotures_periodes] ou clôture du mois ou de l'exercice
  rubrique [liste(ventes, avoirs, marge_ventes, marge_avoirs, acomptes_biens, acomptes_autres, acomptes_regularises, factu, obligatoire] ventes et avoirs de particuliers, une vente pour ce qui reste après ses acomptes ; lignes sur la marge des ven
  taux [taux(0,2700)] taux de TVA, ou de TGCA à Saint-Martin, des neuf premières rubriques ; vide sur leur ligne qui ne porte que le
  mode [liste(especes, carte_bancaire, cheque, virement, prelevement, titres_restaurant, cheques_vacances, paiement_en] mode d'un encaissement ou d'un remboursement
  nombre [entier] documents, paiements ou séjours ; à un taux, documents qui portent ce taux
  contre_passations [entier] contre-passations, déduites du montant
  ht [centimes] HT ; pour la marge, HT de la marge
  tva [centimes] TVA ou TGCA ; pour la marge, TVA de la marge
  ttc [centimes] TTC, ou montant d'une rubrique sans taux ; un avoir s'écrit en valeur positive ; pour la marge, le reste du TT
  grand_total_tva [centimes] TVA de la ligne depuis la première vente de l'établissement
  grand_total_ttc [centimes] TTC ou montant de la ligne depuis la première vente de l'établissement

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

lignes_devis : ligne d'un devis, calculée une seule fois comme une ligne de facture, sans débours, taxe de séjour ni acompte.
  formulaire : produit_id, service_id, nature, description, reference, quantite, prix_unitaire_ttc, taux_tva, motif_sans_tva, remise_pourcentage, remise_montant, regime_tva, consommation, travaux_logement, garantie_decennale, lieu_taxation, service_electronique, prestation_immaterielle, operation_metier, logement_social
  devis_id [→ devis, obligatoire] devis de la ligne
  ordre [petit, obligatoire] place de la ligne sur le document
  nature [liste(bien, service), obligatoire] livraison de bien ou prestation de services
  produit_id [→ produits] produit vendu
  service_id [→ services] service vendu
  description [texte, obligatoire] article, service ou somme, imprimé
  reference [texte] référence imprimée
  quantite [entier] quantité, toujours entière
  unite_nom [texte] nom de l'unité, copié du produit ; vide : « unité »
  unite_code [liste(C62, H87, PR, SET, DZN, XBX, XPK, XBO, XRO, XSA)] code de l'unité, copié du produit
  prix_unitaire_ttc [centimes, obligatoire] PU TTC de l'article, au taux compris dans ce prix
  prix_unitaire_ht [grand(0,999999999990000)] PU HT exact, en millionièmes d'euro ; vide pour une ligne sans TVA de vente ou sur la marge
  taux_tva_du_prix [taux(0,2700)] taux compris dans le PU TTC ; il diffère du taux de la ligne quand la vente se paie hors taxe
  taux_tva [taux(0,2700)] taux de TVA, de TGCA ou du pays du guichet unique
  motif_sans_tva [texte] clé du motif d'une ligne à 0 %, qui mène à son code VATEX
  mention_sans_tva [texte] mention imprimée de ce motif, avec son article
  remise_pourcentage [taux(1,10000)] remise de la ligne saisie en pourcentage ; vide pour une remise en euros
  remise_montant [centimes] remise TTC de la ligne, arrondie une fois
  part_remise_totale [centimes] part de la ligne dans la remise sur le total, ajoutée à sa remise imprimée
  montant_ttc [centimes, obligatoire] TTC de la ligne, remises déduites
  montant_tva [centimes, obligatoire] TVA de la ligne, centime d'ajustement du taux compris ; sur la marge, TVA de la marge
  montant_ht [centimes, obligatoire] HT de la ligne ; sur la marge, HT de la marge
  regime_tva [liste(normal, marge, marge_globale)] régime général, marge objet par objet, ou marge globalisée, qui se calcule par mois hors de la ligne
  prix_achat [centimes] prix d'achat de l'objet vendu sur la marge
  chiffre_affaires [calculé centimes : `CASE WHEN nature IN ('bien', 'service') THEN montant_ttc - montant_tva ELSE 0 END`, obligatoire] chiffre d'affaires hors taxe de la ligne, part hors marge comprise
  hors_marge [calculé centimes : `CASE WHEN regime_tva = 'marge' THEN montant_ttc - montant_ht - montant_tva ELSE 0 END`, obligatoire] part hors marge d'une ligne sur la marge
  consommation [liste(sur_place, a_emporter)] mode de la ligne dans un établissement « Restauration »
  eco_contribution [centimes] éco-contribution TTC d'un article, comprise dans son prix
  copie_privee [centimes] copie privée TTC d'un article, comprise dans son prix
  travaux_logement [booléen] travaux dans un logement au taux intermédiaire ou réduit
  garantie_decennale [booléen] travaux soumis à l'assurance décennale
  garantie_conformite [booléen] garantie légale de conformité à mentionner
  lieu_taxation [liste(regle_generale, immeuble, restauration, hebergement, location_courte_duree, transport_personnes, manifes] où le service est taxé, copié de sa fiche ; vide pour un bien
  service_electronique [booléen] service électronique, de télécommunication ou de radiodiffusion, copié de même
  prestation_immaterielle [booléen] prestation immatérielle, copiée de même
  operation_metier [booléen] « Opération métier (CIBS L. 233-11) », copiée de la fiche du service ou de l'article fabriqué
  logement_social [liste(llts, lls, pls, lli, psla, les)] qualification du logement qui ouvre le taux de 2 % de TGCA
  pays_oss [texte] pays du client d'une ligne du guichet unique, dont elle porte le taux

lignes_distribution : la part d'un associé dans une distribution, son paiement et la déclaration 2777 déposée pour lui.
  formulaire : montant, motif_hors_prorata, dispense_demandee_le, paye_le, en_compte_courant, retenue_prelevement, retenue_prelevements_sociaux, declaration_2777_le, base_2777, prelevement_2777, prelevements_sociaux_2777
  distribution_id [→ distributions, obligatoire] distribution
  associe_id [→ associes, obligatoire] associé
  associe_nom [texte, obligatoire] son nom à cet instant
  montant [centimes, obligatoire] sa part
  motif_hors_prorata [texte] motif d'une part qui n'est pas au prorata de ses titres
  personne_physique_en_france [booléen, obligatoire] personne physique domiciliée en France à la distribution : rappel de la 2777 et de l'IFU
  dispense_demandee_le [jour] date de la demande de dispense de prélèvement
  paye_le [jour] date du paiement
  en_compte_courant [booléen] payé en compte courant d'associé plutôt que par la banque
  retenue_prelevement [centimes] prélèvement retenu, saisi avec le paiement
  retenue_prelevements_sociaux [centimes] prélèvements sociaux retenus, saisis avec le paiement
  declaration_2777_le [jour] date de dépôt de la 2777
  base_2777 [centimes] base déclarée
  prelevement_2777 [centimes] prélèvement déclaré
  prelevements_sociaux_2777 [centimes] prélèvements sociaux déclarés
  piece_2777_chemin [texte] clé de la pièce dans le stockage
  piece_2777_taille [grand(1,9223372036854775807)] octets
  piece_2777_empreinte [texte] son SHA-256
  note_par_nom [texte, obligatoire] auteur de la dernière note, son nom à cet instant
  note_par_qualite [liste(proprietaire, expert_comptable, juriste, signataire), obligatoire] sa qualité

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

lignes_facture : ligne d'un ticket ou d'une facture, calculée une seule fois, en centimes, et reprise telle quelle par les avoirs, les totaux, les clôtures et la TVA.
  formulaire : produit_id, service_id, nature, description, reference, quantite, prix_unitaire_ttc, taux_tva, motif_sans_tva, remise_pourcentage, remise_montant, regime_tva, consommation, travaux_logement, garantie_decennale, lieu_taxation, service_electronique, prestation_immaterielle, operation_metier, cession_investissement, logement_social, avancement_cumule
  facture_id [→ factures, obligatoire] document de la ligne
  ordre [petit, obligatoire] place de la ligne sur le document
  nature [liste(bien, service, debours, taxe_sejour, acompte), obligatoire] livraison de bien, prestation de services, débours, taxe de séjour ou acompte déduit, gardé en positif
  produit_id [→ produits] produit vendu
  service_id [→ services] service vendu
  ligne_devis_id [→ lignes_devis] ligne du devis que reprend une ligne de situation
  honoraire_a_facturer_id [→ honoraires_a_facturer] ligne d'« Honoraires à facturer » qu'elle reprend, dans un établissement d'un cabinet
  avancement_cumule [taux(0,10000)] avancement cumulé de la ligne de situation ; ses montants sont ceux de ce seul document
  facture_acompte_id [→ factures] facture d'acompte déduite
  recu_acompte_id [→ recus_paiement] reçu d'acompte déduit
  acompte_sur [liste(bien, service)] nature des lignes que payait la part déduite
  description [texte, obligatoire] article, service ou somme, imprimé
  reference [texte] référence imprimée, ou celle de la pièce d'un débours
  quantite [entier] quantité, toujours entière
  unite_nom [texte] nom de l'unité, copié du produit ; vide : « unité »
  unite_code [liste(C62, H87, PR, SET, DZN, XBX, XPK, XBO, XRO, XSA)] code de l'unité, copié du produit
  prix_unitaire_ttc [centimes, obligatoire] PU TTC de l'article, au taux compris dans ce prix
  prix_unitaire_ht [grand(-10000,999999999990000)] PU HT exact, en millionièmes d'euro ; vide pour une ligne sans TVA de vente ou sur la marge
  taux_tva_du_prix [taux(0,2700)] taux compris dans le PU TTC ; il diffère du taux de la ligne quand la vente se paie hors taxe
  taux_tva [taux(0,2700)] taux de TVA, de TGCA ou du pays du guichet unique ; vide pour un débours et la taxe de séjour
  motif_sans_tva [texte] clé du motif d'une ligne à 0 %, qui mène à son code VATEX
  mention_sans_tva [texte] mention imprimée de ce motif, avec son article
  remise_pourcentage [taux(1,10000)] remise de la ligne saisie en pourcentage ; vide pour une remise en euros
  remise_montant [centimes] remise TTC de la ligne, arrondie une fois
  part_remise_totale [centimes] part de la ligne dans la remise sur le total, ajoutée à sa remise imprimée
  montant_ttc [centimes, obligatoire] TTC de la ligne, remises déduites ; la part d'un acompte peut valoir 0 € ou − 0,01 €
  montant_tva [centimes, obligatoire] TVA de la ligne, centime d'ajustement du taux compris ; sur la marge, TVA de la marge
  montant_ht [centimes, obligatoire] HT de la ligne, TTC moins TVA ; sur la marge, HT de la marge
  regime_tva [liste(normal, marge, marge_globale)] régime général, marge objet par objet, ou marge globalisée, qui se calcule par mois hors de la ligne
  prix_achat [centimes] prix d'achat de l'objet vendu sur la marge
  chiffre_affaires [calculé centimes : `CASE WHEN nature IN ('bien', 'service') THEN montant_ttc - montant_tva ELSE 0 END`, obligatoire] chiffre d'affaires hors taxe de la ligne, part hors marge comprise
  hors_marge [calculé centimes : `CASE WHEN regime_tva = 'marge' THEN montant_ttc - montant_ht - montant_tva ELSE 0 END`, obligatoire] part hors marge d'une ligne sur la marge
  consommation [liste(sur_place, a_emporter)] mode de la ligne dans un établissement « Restauration »
  eco_contribution [centimes] éco-contribution TTC d'un article, comprise dans son prix
  copie_privee [centimes] copie privée TTC d'un article, comprise dans son prix
  travaux_logement [booléen] travaux dans un logement au taux intermédiaire ou réduit
  garantie_decennale [booléen] travaux soumis à l'assurance décennale
  garantie_conformite [booléen] garantie légale de conformité à mentionner
  lieu_taxation [liste(regle_generale, immeuble, restauration, hebergement, location_courte_duree, transport_personnes, manifes] où le service est taxé, copié de sa fiche ; vide pour un bien
  service_electronique [booléen] service électronique, de télécommunication ou de radiodiffusion, copié de même
  prestation_immaterielle [booléen] prestation immatérielle, copiée de même
  operation_metier [booléen] « Opération métier (CIBS L. 233-11) », copiée de la fiche du service ou de l'article fabriqué
  cession_investissement [booléen] « Cession d'un bien d'investissement de la société » : la ligne n'entre ni dans les cumuls du régime micro et 
  logement_social [liste(llts, lls, pls, lli, psla, les)] qualification du logement qui ouvre le taux de 2 % de TGCA
  pays_oss [texte] pays du client d'une ligne du guichet unique, dont elle porte le taux
  part_communale [centimes] part de la commune dans la ligne « Taxe de séjour »
  departementale [centimes] taxe additionnelle du département ou de la métropole de Lyon
  idf_grands_projets [centimes] taxe additionnelle d'Île-de-France de L. 2531-17
  idf_mobilites [centimes] taxe additionnelle d'Île-de-France de L. 2531-18
  lignes_nouvelles [centimes] taxe additionnelle de L. 4332-4, L. 4332-5 ou L. 4332-6

lignes_lettrage : une ligne d'écriture réunie par un lettrage, avec le montant qu'il en solde.
  formulaire : aucune
  lettrage_id [→ lettrages, obligatoire] lettrage
  ligne_ecriture_id [→ lignes_ecriture, obligatoire] ligne validée
  montant [centimes, obligatoire] montant lettré, positif au débit, négatif au crédit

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

membres_foyer : l'équipe du dossier d'un foyer fiscal : le rôle d'un compte du cabinet, une ligne par période ; un changement clôt la ligne et en ouvre une autre, et l'équipe d
  formulaire : role
  foyer_id [→ foyers_fiscaux, obligatoire] foyer fiscal
  user_id [→ users, obligatoire] propriétaire ou membre du cabinet
  role [liste(signataire, chef_de_mission, collaborateur_comptable, assistant, consultation), obligatoire] rôle dans ce foyer, un seul par personne
  confie_par_id [→ users, obligatoire] propriétaire qui a donné ce rôle
  confie_par_nom [texte, obligatoire] son nom à cet instant
  retire_le [instant] fin de ce rôle : changement, retrait du foyer, du compte ou de la qualité
  retire_par_id [→ users] propriétaire qui l'a retiré ; vide quand PILIQI le retire avec la qualité
  retire_par_nom [texte] son nom à cet instant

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

messages : un message d'un fil, écrit par la société, par son comptable ou par PILIQI ; ses pièces jointes sont dans `pieces_deposees`.
  formulaire : texte
  fil_id [→ fils_messages, obligatoire] fil du message
  origine [liste(compte, piliqi)] écrit par un compte, ou par PILIQI pour signaler un réglage fiscal
  texte [texte, obligatoire] texte du message
  auteur_nom [texte] nom de l'auteur à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société » ; vide 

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

notifications : une notification d'un compte, montrée par sa cloche et en carte dans l'espace où elle se lit.
  formulaire : aucune
  type [texte, obligatoire] sorte de notification, qui donne son icône, son titre, son texte et ses boutons
  notifiable_type [liste(utilisateur)] sorte de destinataire, toujours un compte
  notifiable_id [→ users, obligatoire] compte destinataire, de la même société
  data [json, obligatoire] clés permises : cible, compte et etablissement, chacune l'uuid d'une ligne, et valeurs, les nombres et les dat
  read_at [instant] lecture, par le bouton de sa carte ou en l'ouvrant dans la cloche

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

paniers_caisse : panier en cours d'un vendeur, ou panier et table mis en attente, qui ne réserve aucun stock et ne fige aucun prix.
  formulaire : client_id, nom, couverts, remise_fidelite, lignes
  vendeur_id [→ users, obligatoire] vendeur dont c'est le panier, ou qui l'a mis en attente
  client_id [→ clients] client choisi ; vide : le client comptoir
  jeton [uuid, obligatoire] jeton unique que porte l'encaissement de ce panier
  nom [texte] nom libre d'un panier en attente, ou numéro d'une table ; vide : panier en cours du vendeur
  couverts [petit] nombre de couverts d'une table
  remise_fidelite [booléen] remise de fidélité appliquée au panier ; son montant se calcule à l'encaissement
  mis_en_attente_le [instant] instant de la mise en attente
  lignes [json, obligatoire] lignes saisies : uuid de chaque fiche, quantité, mode et remise, et pour un séjour vendu à la caisse son héber

periodes_activite : chaque période où un établissement est ouvert, de sa création ou d'une réouverture à sa fermeture ; elle compte les établissements de l'abonnement et suit une c
  formulaire : aucune
  debut [instant, obligatoire] ouverture
  ouverte_par_id [→ users] compte qui a ouvert ; vide à l'inscription
  ouverte_par_nom [texte] son nom à cet instant
  fin [instant] fermeture ; vide tant que l'établissement est ouvert
  motif_fin [liste(temporaire, cessation, cession, resiliation_societe, revocation_societe)] raison de la fermeture ; une fermeture peut passer ensuite à la cession
  fermee_par_id [→ users] compte qui a fermé ou cédé ; vide quand la fermeture vient de PILIQI ou de l'éditeur
  fermee_par_nom [texte] son nom à cet instant
  cession_terminee_le [instant] fin de la sortie du stock d'un établissement cédé ; vide pendant « Cession en cours »
  valeur_stock_cede_ht [centimes] valeur HT au coût moyen du stock sorti à la cession, remise au propriétaire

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

pieces_demande_recuperation : une pièce chiffrée jointe à une demande de récupération ou de transfert forcé, écrite par la fonction de la base qui range la demande et ouverte dans la page pa
  formulaire : nature
  demande_id [→ demandes_recuperation, obligatoire] demande à laquelle elle est jointe
  nature [liste(kbis, sirene, identite, mandat), obligatoire] extrait Kbis ou avis de situation au répertoire Sirene de moins de trois mois, pièce d'identité, ou mandat
  nom [texte, obligatoire] nom du fichier, réécrit avec l'extension de son type
  format [liste(pdf, jpeg, png), obligatoire] type lu dans le contenu du fichier
  taille [entier, obligatoire] taille en octets, 10 Mo au plus
  chemin [texte, obligatoire] clé tirée au hasard du fichier chiffré dans le stockage
  empreinte [texte, obligatoire] empreinte SHA-256 du fichier reçu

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

place_documents : place utilisée par les documents déposés d'une société, et état de ses deux alertes ; la ligne naît avec la société et ne se change que par trois fonctions de l
  formulaire : aucune
  place_utilisee [grand(0,9223372036854775807)] place utilisée, en octets
  seuil_80_le [instant] instant où la place a atteint 80 % de la place comprise ; vidé, et l'alerte prête à repartir, quand elle repas
  seuil_plein_le [instant] instant où la place a été dite pleine ; vidé de même
  seuil_plein_cause [liste(envoi_refuse, envoi_du_comptable, fin_de_stockage)] ce qui l'a dite pleine, dont dépend le texte de l'alerte

postes_reconnus : un navigateur reconnu d'un établissement, seul endroit où un compte s'ouvre avec son identifiant pour mot de passe.
  formulaire : nom
  nom [texte, obligatoire] nom donné au poste
  jeton_hache [texte, obligatoire] secret : empreinte SHA-256 du témoin gardé par le navigateur, comparée en temps constant, sans unicité
  derniere_connexion_le [instant, obligatoire] dernière connexion réussie depuis ce poste ; l'instant de sa reconnaissance au départ
  reconnu_par_id [→ users, obligatoire] compte qui l'a reconnu
  reconnu_par_nom [texte, obligatoire] son nom à cet instant
  retire_le [instant] retrait, à la main ou d'office après treize mois sans connexion
  retire_par_id [→ users] compte qui l'a retiré ; vide pour un retrait d'office
  retire_par_nom [texte] son nom à cet instant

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

qualites_membres_cabinet : la qualité professionnelle d'un membre ou du propriétaire du cabinet, déclarée puis vérifiée ; chaque changement est une ligne nouvelle.
  formulaire : qualite, numero_ordre, conseil_regional
  user_id [→ users, obligatoire] membre du cabinet, ou son propriétaire
  qualite [liste(expert_comptable_inscrit, salarie_autorise, acces_partiel, stagiaire, aucune), obligatoire] qualité de la personne ; stagiaire et aucune n'ouvrent aucun droit
  numero_ordre [texte] n° d'inscription au tableau de l'Ordre
  numero_ordre_cle [compacte(numero_ordre)] ce numéro, lettres et chiffres seuls
  conseil_regional [texte] conseil régional de l'Ordre
  etat [liste(declaree, verifiee, refusee, retiree)] déclarée par le propriétaire, vérifiée, refusée, ou retirée après une radiation ou une suspension constatée
  voie [liste(annuaire, editeur_annuaire, editeur_attestation)] voie de la décision : accès automatique à l'annuaire de l'Ordre, ou l'éditeur, sur l'annuaire ou sur l'attesta
  decidee_le [instant] vérification, refus ou retrait
  motif [texte] raison d'un refus ou d'un retrait
  preuve_chemin [texte] clé du fichier : attestation jointe à la déclaration, ou preuve gardée avec la décision
  preuve_empreinte [texte] empreinte SHA-256 de ce fichier
  declaree_par_id [→ users, obligatoire] propriétaire qui l'a déclarée
  declaree_par_nom [texte, obligatoire] son nom à cet instant
  finie_le [instant] remplacée par la ligne suivante, ou compte retiré

questions_dossier : une question du comptable à la société sur son dossier, hors des pièces de « Ventes et achats », et sa réponse.
  formulaire : texte, paie, operation_bancaire_id, ecriture_id, echeance, reponse
  texte [texte, obligatoire] question
  paie [booléen] marque « Paie », qui ne s'enlève jamais
  operation_bancaire_id [→ operations_bancaires] opération de banque visée
  ecriture_id [→ ecritures] écriture visée
  statut [liste(posee, repondue, close, close_lien_termine)] « Posée », « Répondue », « Close » ou « Close, lien terminé »
  echeance [jour, obligatoire] date attendue, au calendrier du territoire du siège de la société
  relancee_le [instant] dernière relance, une par jour au plus
  reponse [texte] réponse de la société ; vide quand elle répond par une pièce jointe seule
  repondue_le [instant] instant de la réponse
  repondue_par_id [→ users] propriétaire qui a répondu
  repondue_par_nom [texte] son nom à cet instant
  posee_par_nom [texte, obligatoire] nom de l'auteur à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société »
  close_le [instant] close par le comptable, ou à la fin du lien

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

recuperations_propriete : la procédure de l'éditeur, de la demande rapprochée d'une société à l'accès rendu ou à la propriété transférée ; la saisie du code du courrier, sans compte, l'o
  formulaire : aucune
  demande_id [→ demandes_recuperation, obligatoire] demande qu'un opérateur a rapprochée de la société
  nature [liste(recuperation, transfert), obligatoire] celle de la demande
  proprietaire_id [→ users] propriétaire de la société à ce rapprochement ; la décision refuse une société dont il a changé ; vide une foi
  statut [liste(courrier, opposition, decidee, faite, opposee, abandonnee, refusee, close)] code du courrier attendu ; opposition possible, puis décision attendue ; décidée, sa confirmation ou son accep
  opposition_jusqu_au [instant] fin des sept jours de 24 heures qui suivent la saisie du code
  geste_id [→ gestes_a_deux] geste à deux de la décision
  fin_le [instant] fin de la procédure
  videe_le [instant] instant où la fonction des effacements a vidé la procédure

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

reglages_abonnement : paiement de l'abonnement, chaque mois ou à l'année, et nombre de factures en plus, en périodes datées ; un changement à venir est une ligne qui commence plus ta
  formulaire : paiement, factures_en_plus
  paiement [liste(mois, annee)] paiement chaque mois, ou douze mois payés d'avance
  factures_en_plus [entier] factures ajoutées par mois à celles du forfait, sans maximum pour la société, 999 950 n'étant que la borne de 
  debut [instant] premier instant ; vide tant que la société n'est pas validée
  fin [instant] premier instant de la ligne suivante ; vide pour la dernière
  choisi_par_id [→ users, obligatoire] propriétaire qui choisit

reglages_missions_societe : les réglages de la paie ou les réglages juridiques de la société ; la dernière ligne d'un domaine vaut.
  formulaire : effectif_50_au_moins, paie_dans_le_mois, associe_unique, dirigeant_associe_unique, delai_approbation_mois, consultation_ecrite_prevue
  domaine [liste(paie, juridique), obligatoire] réglages de la paie ou réglages juridiques
  effectif_50_au_moins [booléen] paie : au moins cinquante salariés
  paie_dans_le_mois [booléen] paie : salaires versés dans le mois du travail
  associe_unique [booléen] juridique : un seul associé
  dirigeant_associe_unique [booléen] juridique : l'associé unique, personne physique, est le seul gérant ou le président
  delai_approbation_mois [petit] juridique : délai d'approbation des statuts d'une autre société par actions simplifiée ; vide : « six mois, à 
  consultation_ecrite_prevue [booléen] juridique : consultation écrite ou acte signé de tous prévus par les statuts
  regle_par_nom [texte, obligatoire] auteur, son nom à cet instant
  regle_par_qualite [liste(proprietaire, expert_comptable, gestionnaire_paie, juriste, signataire), obligatoire] sa qualité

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

sequences_documents : dernier numéro donné de chaque série de numérotation de l'établissement, année par année, sans trou.
  formulaire : aucune
  serie [liste(fac, tk, av, dev, rp, rr, rac, ind, acc, ctr, bc, z, clm, cle, ach, avf, inv, res, cmp, cas, produit, oc, obligatoire] série : facture, ticket, avoir, devis, reçus de paiement, de remboursement, d'acompte et d'indemnité, acceptat
  annee [petit] année civile de la série au calendrier de l'établissement ; vide pour les références de produits et les numéro
  dernier_numero [entier] dernier numéro donné, verrouillé et avancé dans la transaction qui émet le document

sessions : les sessions ouvertes : le compte, son appareil, le poste reconnu d'où il s'est connecté.
  formulaire : aucune
  id [texte, obligatoire] secret : identifiant que porte le témoin de session ; il ne s'affiche ni ne s'écrit dans aucun journal
  uuid [uuid] désigne la session pour « Déconnecter », jamais son identifiant
  user_id [grand(1,9223372036854775807)] compte connecté, sans clé ; vide avant la connexion
  numero_des_sessions [entier] `users.numero_des_sessions` au moment de la connexion ; un autre numéro que celui du compte ferme la session
  connectee_le [instant] instant de la connexion, d'où court la durée la plus longue de la session
  appareil [texte] nom de l'appareil, tiré du navigateur et du système
  poste_reconnu_uuid [uuid] poste reconnu par lequel la session s'est ouverte, d'un établissement de la portée du compte ; jamais son jeto
  ip_address [texte] adresse IP de la dernière demande
  user_agent [texte] navigateur, tel qu'il se nomme
  payload [texte, obligatoire] secret : contenu de la session, chiffré
  last_activity [grand(0,9223372036854775807), obligatoire] dernière demande, en secondes depuis 1970, UTC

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

telechargements_documents : un fichier préparé en arrière-plan pour qui le demande : documents d'une période, ZIP du mois de « Ventes et achats » ou export du journal d'audit.
  formulaire : du, au, types, origine, etat_des_charges, piece_manquante_seulement, format
  demande_par_nom [texte, obligatoire] nom de qui le demande, à cet instant
  nature [liste(documents, mois_ventes_achats, journal_audit)] ce que contient le fichier
  espace [liste(etablissement, societe, comptable), obligatoire] espace d'où il est demandé
  etablissements [liste de uuid, obligatoire] établissements dont il prend les documents ; vide pour les seules charges de « Toute la société » et le journa
  charges_de_la_societe [booléen] avec les charges de « Toute la société »
  du [jour, obligatoire] premier jour
  au [jour, obligatoire] dernier jour
  types [liste de texte, obligatoire] types cochés, ou catégories du journal d'audit
  origine [liste(toutes, plateforme, saisie)] origine des factures d'achat et des avoirs fournisseurs
  etat_des_charges [liste(validees, toutes)] charges validées seulement, ou toutes
  piece_manquante_seulement [booléen] seules les charges sans pièce
  documents [liste de uuid] documents cochés un à un ; vide quand tous le sont
  format [liste(zip, csv, xlsx), obligatoire] PDF et originaux dans un ZIP, ou récapitulatif
  statut [liste(en_preparation, pret, echec, expire)] état ; « expire » aussi dès qu'un droit de qui l'a demandé est retiré
  nombre_documents [entier] documents du fichier
  chemin [texte] clé du fichier dans le stockage ; vide une fois expiré
  taille [grand(1,9223372036854775807)] octets
  motif_echec [texte] cause de l'échec
  pret_le [instant] instant où il a été prêt
  expire_le [instant, obligatoire] sept jours après la demande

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

totaux_factures_jour : factures qui comptent dans le nombre de factures de l'abonnement, jour par jour, écrites dans la transaction qui émet ou enregistre chacune ; une facture reçue 
  formulaire : aucune
  jour [jour, obligatoire] jour de l'émission au calendrier de l'établissement, ou de la réception au calendrier du siège
  emises [entier] factures émises qui comptent
  recues [entier] factures reçues par la plateforme agréée qui comptent

totaux_micro_jour : cumuls d'un jour des ventes et des recettes d'une entreprise individuelle, au régime micro comme au réel, que l'année civile additionne et compare aux plafonds 
  formulaire : aucune
  jour [jour, obligatoire] jour du document pour les ventes, de l'encaissement ou du remboursement pour les recettes, au calendrier de l'
  ventes_ht [centimes] micro-BIC : HT de toutes les ventes émises, avoirs déduits ; une ligne sur la marge y compte pour son chiffre 
  services_ht [centimes] part des services, hors la restauration sur place et la nuitée d'un hôtel de tourisme
  meubles_ht [centimes] part des nuitées d'un meublé de tourisme « non classé » ou « en attente de classement »
  recettes_ht [centimes] micro-BNC : base HT encaissée, prise dans `repartitions_encaissements`, contre-passations et remboursements no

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

trajets : un trajet indemnisé d'un compte, avec son calcul fait une seule fois à la validation, ou ses kilomètres d'une année déjà indemnisés hors de PILIQI.
  formulaire : vehicule_id, annee, jour, depart, arrivee, motif, aller_retour, kilometres
  sorte [liste(trajet, reprise)] trajet, ou kilomètres de l'année déjà indemnisés hors de PILIQI, saisis avant le premier trajet
  user_id [→ users, obligatoire] compte qui s'est déplacé
  vehicule_id [→ vehicules_personnels, obligatoire] véhicule de ce compte
  charge_id [→ charges] charge du trajet, note de frais du même compte ; vide pour une reprise ; le trajet porte son établissement, vi
  portee [calculé grand : `coalesce(etablissement_id, 0)`, obligatoire] établissement de la ligne, ou 0 quand il est vide ; pour un trajet, toujours celle de sa charge
  annee [petit, obligatoire] année civile du cumul
  jour [jour] date du trajet
  depart [texte] départ
  arrivee [texte] arrivée
  motif [texte] motif du déplacement
  aller_retour [booléen] aller et retour
  kilometres [entier, obligatoire] kilomètres entiers du trajet, retour compris ; 0 permis pour une reprise
  immatriculation_cle [texte] immatriculation du véhicule, lettres et chiffres seuls, copiée à la validation, ou à la saisie d'une reprise
  valide_le [instant] instant de la validation, qui donne l'ordre du cumul
  kilometres_avant [entier] cumul de l'année avant le trajet, pour ce compte et cette immatriculation
  montant_avant [centimes] barème appliqué au cumul avant le trajet
  montant_apres [centimes] barème appliqué au cumul après le trajet ; la différence est le montant de la charge
  bareme [json] barème appliqué, copié : publication, année de revenus, tranches, majoration, source
  extourne_le [instant] trajet extourné : ses kilomètres sortent du cumul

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

tva_collectee_des_cadeaux : la TVA qu'une charge validée ajoute à la déclaration en cours : TVA collectée d'un cadeau déjà déduit, régularisation d'une ligne mixte au prorata définitif, ou
  formulaire : aucune
  sorte [liste(cadeau, prorata, annulation), obligatoire] TVA collectée d'un cadeau, régularisation du prorata, ou annulation d'une de ces lignes
  ligne_de_charge_id [→ lignes_de_charge, obligatoire] ligne de la charge validée
  prorata_id [→ prorata_deduction] prorata définitif confirmé, pour une régularisation
  annule_id [→ tva_collectee_des_cadeaux] ligne que celle-ci annule
  mois_tva [jour, obligatoire] premier jour du mois de la déclaration en cours, où elle compte
  base_ht [centimes] valeur d'achat HT d'un cadeau
  taux [taux(1,2000)] taux du bien, pour un cadeau
  tva [centimes, obligatoire] cadeau : TVA collectée, base × taux, arrondie une fois ; prorata : TVA déductible au prorata définitif, arrond

types_de_charge_de_la_societe : un type de charge que la société ajoute, sous un type de PILIQI dont il reprend le compte, la nature proposée et la règle du mois.
  formulaire : nom, type_piliqi
  nom [texte, obligatoire] nom du type, unique dans la société
  nom_cle [clé(nom), obligatoire] nom sans casse ni accents
  type_piliqi [liste(matieres_premieres, autres_approvisionnements, sous_traitance, fournitures, electricite, gaz, eau, carbu, obligatoire] type de PILIQI qu'il précise ; jamais « Indemnités kilométriques »
  archive_le [instant] archivé : il ne se propose plus et reste sur ses charges
  cree_par_nom [texte, obligatoire] nom de qui l'a créé, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société »

users : un compte d'une société, avec son identifiant de connexion, son mot de passe, sa double authentification et ses préférences.
  formulaire : nom, email, nouvelle_adresse, password, theme, role_societe, role_dossier, gestionnaire_paie, juriste, dirigeant_non_salarie
  identifiant [texte, obligatoire] identifiant de connexion tiré au hasard, unique dans tout le logiciel, jamais changé ni redonné
  role_societe [liste(proprietaire, administrateur, membre, membre_cabinet, expert_comptable)] rôle dans la société ; un membre est responsable, vendeur ou observateur d'après son affectation
  statut [liste(actif, suspendu, retire)] état du compte
  statut_change_le [instant] instant du dernier changement d'état
  statut_change_par_id [→ users] auteur du dernier changement d'état
  statut_decide_par_le_proprietaire [booléen] la suspension ou le retrait vient du propriétaire, qui seul la défait
  retraits_et_retours [liste de grand] instants de chaque retrait puis de chaque réintégration, dans l'ordre, en secondes depuis 1970, UTC : le compt
  cree_par_id [→ users] auteur de la création ; vide pour le propriétaire inscrit par lui-même
  etablissement_du_compte_id [→ etablissements] établissement d'un compte de membre, définitif une fois posé
  lien_id [→ liens_cabinet] déclaration de l'expert-comptable dont ce compte est une personne
  role_dossier [liste(chef_de_mission, collaborateur_comptable, assistant, consultation)] rôle d'un membre de l'expert-comptable déclaré dans le dossier de la société, gardé au retrait ; vide pour le 
  gestionnaire_paie [booléen] gestionnaire de paie de ce dossier, en plus ou seul
  juriste [booléen] juriste de ce dossier, en plus ou seul
  nom [texte, obligatoire] nom de la personne
  email [texte] adresse de connexion du propriétaire, adresse professionnelle d'un expert-comptable, simple contact pour tout 
  email_verified_at [instant] confirmation de cette adresse par un lien ; sans elle, l'adresse du propriétaire n'est pas une adresse de conn
  adresse_changee_le [instant] dernière confirmation d'une nouvelle adresse de connexion ; « Mot de passe oublié » n'y envoie rien pendant 72
  nouvelle_adresse [texte] adresse qui attend sa confirmation
  nouvelle_adresse_jeton_hache [texte] secret : empreinte SHA-256 du lien de confirmation, comparée en temps constant, sans unicité
  nouvelle_adresse_expire_le [instant] fin de ce lien, 24 heures après son envoi
  password [texte] secret : empreinte argon2id du mot de passe ; vide tant que l'expert-comptable, ou le compte nouveau d'un tran
  mot_de_passe_est_l_identifiant [booléen] le mot de passe est encore l'identifiant : il n'ouvre qu'une connexion, depuis un poste reconnu
  mot_de_passe_choisi_le [instant] dernier choix d'un mot de passe par la personne
  mot_de_passe_a_changer [booléen] l'éditeur le tient pour compromis : la personne en choisit un autre à sa connexion suivante
  lien_mot_de_passe_hache [texte] secret : empreinte SHA-256 du lien qui fait choisir un mot de passe, comparée en temps constant, sans unicité
  lien_mot_de_passe_expire_le [instant] fin de ce lien : 7 jours pour un expert-comptable et pour le compte nouveau d'un transfert forcé, 60 minutes p
  remember_token [texte] secret : jeton de « Rester connecté », pour le propriétaire seul
  numero_des_sessions [entier] numéro que porte chaque session du compte ; l'augmenter ferme toutes ses sessions
  double_auth_secret [texte] secret : secret TOTP chiffré
  double_auth_activee_le [instant] mise en service de la double authentification
  double_auth_dernier_pas [grand] dernier pas de 30 secondes accepté : un code ne sert qu'une fois
  code_du_courrier_saisi_le [instant] saisie du code du courrier par ce propriétaire, qui l'autorise à signer les attestations
  conditions_version [texte] dernière version acceptée des conditions générales ; chaque acceptation est au journal d'audit
  conditions_acceptees_le [instant] instant de cette acceptation
  secret_professionnel_version [texte] version lue du rappel du secret professionnel, pour un compte d'un cabinet
  secret_professionnel_lu_le [instant] instant de « J'ai lu »
  premiere_connexion_le [instant] première connexion, annoncée au propriétaire
  derniere_connexion_le [instant] dernière connexion, montrée à la connexion suivante
  acces_redonne_le [instant] accès redonné, montré à la personne à sa connexion suivante, puis vidé
  acces_redonne_par_id [→ users] qui l'a redonné ; vide pour la procédure de l'éditeur
  acces_redonne_mode [liste(presence, absence, lien)] en présence de la personne, en son absence, ou par un lien envoyé
  signaler_le_prochain_mot_de_passe [booléen] prévenir le propriétaire du prochain mot de passe choisi, après un accès qu'il n'a pas redonné lui-même
  cartes_montrees_jusqu_au [instant] notifications déjà montrées en carte à ce compte
  theme [liste(comme_l_appareil, clair, sombre)] thème des écrans
  graphiques_societe [json] graphiques du tableau de bord de la société : liste, ordre, type et filtres ; vide pour le modèle de départ
  graphiques_etablissement [json] les mêmes réglages dans le panneau des établissements
  dirigeant_non_salarie [booléen] dirigeant non salarié : ses notes de frais vont au compte 4682

variables_paie : une variable de paie du mois d'un salarié, envoyée au comptable par un échange « Paie ».
  formulaire : etablissement_id, mois, salarie_nom, nature, absence_nature, du, au, montant, minutes
  etablissement_id [→ etablissements, obligatoire] établissement employeur
  mois [jour, obligatoire] premier jour du mois de paie
  demande_id [→ demandes_documents] demande « Paie » à laquelle elle répond
  salarie_nom [texte, obligatoire] nom et prénoms du salarié
  salarie_cle [clé(salarie_nom), obligatoire] ce nom, sans casse ni accents
  nature [liste(prime, heures_supplementaires, absence, entree, sortie), obligatoire] nature de la variable
  absence_nature [liste(conges_payes, maladie, accident_travail, autre)] nature d'une absence, jamais son motif médical
  du [jour] début d'une absence, ou jour d'une entrée ou d'une sortie
  au [jour] fin d'une absence
  montant [centimes] montant brut d'une prime
  minutes [entier] durée des heures supplémentaires
  saisie_par_nom [texte, obligatoire] nom de l'auteur à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société »
  retiree_le [instant] variable retirée ; une correction en ajoute une autre

vehicules_personnels : un véhicule personnel d'un compte de la société, avec sa carte grise, pour ses indemnités kilométriques.
  formulaire : type, puissance, electrique, immatriculation
  user_id [→ users, obligatoire] compte de la société à qui est le véhicule
  type [liste(automobile, deux_roues, cyclomoteur), obligatoire] automobile, deux-roues de plus de 50 cm³, ou cyclomoteur
  puissance [petit] puissance administrative ; vide pour un cyclomoteur
  electrique [booléen] « 100 % électrique »
  immatriculation [texte, obligatoire] immatriculation
  immatriculation_cle [compacte(immatriculation), obligatoire] immatriculation, lettres et chiffres seuls
  carte_grise_nom [texte] nom du fichier de la carte grise, réécrit avec l'extension de son type ; vide, comme les colonnes qui suivent,
  carte_grise_format [liste(pdf, jpeg, png, heic)] type lu dans le contenu
  carte_grise_taille [grand(1,10485760)] taille de l'original, en octets
  carte_grise_empreinte [texte] empreinte SHA-256 de l'original
  carte_grise_chemin [texte] original gardé octet pour octet dans le stockage objet
  carte_grise_chemin_affichage [texte] copie nettoyée d'une photo ; vide pour un PDF
  carte_grise_recue_le [instant] instant de la réception
  retire_le [instant] remplacé par un autre véhicule : il ne reçoit plus de trajet

verifications_societe : un contrôle de la société ou d'un de ses établissements dans un registre public, ou l'examen de ses pièces par l'éditeur, avec son résultat.
  formulaire : aucune
  objet [liste(sirene, rne, pieces), obligatoire] répertoire Sirene, registre national des entreprises, ou pièces déposées
  resultat [liste(concluant, negatif), obligatoire] un registre muet n'écrit rien
  motif [texte] raison d'un résultat négatif, montrée à la société
  donnees [json] réponses retenues du registre, sous les seules clés etat, denomination, categorie_juridique, creation_le, code
  depot [petit] dépôt de pièces examiné

Tables sans saisie, dont les colonnes viennent du calcul : 
