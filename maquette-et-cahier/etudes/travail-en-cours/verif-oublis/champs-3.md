
# acces/connexion

## « Se connecter » (connexion 37, connexion 38, connexion 39)
fait : Vérifie l’adresse ou l’identifiant et le mot de passe, ouvre la session et note la connexion ; la double authentification suit là où le compte l’a.
tables : sessions, users, postes_reconnus, notifications
champs : champ: Identifiant ou adresse e-mail ; case: Rester connecté Compte du propriétaire seulement, sur un appareil personnel, pen

## « Accepter et continuer » (connexion 45, connexion 46)
fait : Garde sur le compte la version des conditions générales acceptée et son instant.
tables : users
champs : case: J’accepte les conditions générales d’utilisation de PILIQI, version du 03/12/202

## « Vérifier » (connexion 47, connexion 49, connexion 50)
fait : Vérifie le code de l’application ou un code de secours, qui ne sert qu’une fois, et ouvre la session ; la case cochée fait de l’appareil un appareil de confiance.
tables : users, sessions, codes_de_secours, appareils_de_confiance
champs : champ: Chiffre 1 sur 6 ; champ: Chiffre 2 sur 6 ; champ: Chiffre 3 sur 6 ; champ: Chiffre 4 sur 6 ; champ: Chiffre 5 sur 6 ; champ: Chiffre 6 sur 6 ; case: Ne plus demander le code sur cet appareil pendant 30 jours Appareil personnel se ; champ: Code de secours

## « Choisir mon mot de passe » (connexion 48, connexion 60, connexion 76)
fait : Garde le mot de passe choisi par la personne avant toute autre page ; un lien qui y mène ne sert qu’une fois.
tables : users, sessions, notifications
champs : champ: Confirmez-le

## « Envoyer le lien » (connexion 69, connexion 71)
fait : Envoie au propriétaire un lien de 60 minutes pour choisir un nouveau mot de passe, avec la même réponse que l’adresse existe ou non.
tables : users
champs : champ: Adresse e-mail de connexion

## « Enregistrer et continuer » (connexion 81)
fait : Remplace le mot de passe que l’éditeur tient pour compromis, avant toute autre page.
tables : users, sessions
champs : champ: Confirmation

## « Enregistrer » (connexion 84, connexion 85, connexion 86)
fait : Bouton du profil derrière la confirmation : enregistre le nom (action de `acces/profil`).
tables : users
champs : champ: Nom ; champ: Adresse e-mail de connexion

## « Changer le mot de passe » (connexion 84, connexion 85, connexion 86)
fait : Bouton du profil derrière la confirmation : sa fenêtre enregistre le nouveau mot de passe et ferme les autres sessions (action de `acces/profil`).
tables : users, sessions
champs : champ: Nom ; champ: Adresse e-mail de connexion

## « Générer de nouveaux codes » (connexion 84, connexion 85, connexion 86)
fait : Bouton du profil derrière la confirmation : sa fenêtre remplace le lot de codes de secours (action de `acces/profil`).
tables : codes_de_secours
champs : champ: Nom ; champ: Adresse e-mail de connexion

## « Retirer » (connexion 84, connexion 85, connexion 86)
fait : Bouton du profil derrière la confirmation : retire un appareil de confiance (action de `acces/profil`).
tables : appareils_de_confiance
champs : champ: Nom ; champ: Adresse e-mail de connexion

## « Confirmer » (connexion 84, connexion 85, connexion 86)
fait : Vérifie le code redemandé ou un code de secours, qui ne sert qu’une fois, puis le geste sensible s’enregistre dans sa partie.
tables : users, codes_de_secours
champs : champ: Chiffre 1 sur 6 ; champ: Chiffre 2 sur 6 ; champ: Chiffre 3 sur 6 ; champ: Chiffre 4 sur 6 ; champ: Chiffre 5 sur 6 ; champ: Chiffre 6 sur 6

## « Activer » (comptable 584)
fait : Met en service l’application d’authentification après le mot de passe et le premier code, et tire les dix codes de secours, pas encore en service.
tables : users, codes_de_secours
champs : champ: Chiffre 1 sur 6 ; champ: Chiffre 2 sur 6 ; champ: Chiffre 3 sur 6 ; champ: Chiffre 4 sur 6 ; champ: Chiffre 5 sur 6 ; champ: Chiffre 6 sur 6

## « Terminer » (comptable 585)
fait : Met en service le lot de codes de secours montré.
tables : codes_de_secours
champs : case: J’ai gardé ces codes en lieu sûr.

## « Me déconnecter » (connexion 48)
fait : Ferme la session du compte, sans rien faire de l’étape demandée.
tables : sessions
champs : champ: Confirmez-le

# cabinet/dossiers

## « Accepter » (comptable 24, comptable 26, comptable 25)
fait : Accepte la demande de lien : le lien naît avec les établissements et les autorisations proposés, et le dossier naît ou se relie, sans équipe.
tables : invitations_cabinet, liens_cabinet, autorisations_cabinet, etablissements_cabinet, dossiers_cabinet, relations_dossier, enregistrements_fiscaux, tetes_registre_fiscal, traces_evenements, users, exercices, demandes_documents, questions_dossier, questions_pieces, fils_messages, telechargements_documents, honoraires_a_facturer
champs : case: Cabinet Exemple · Lyon 2e ; case: Cabinet Exemple · Lyon 7e

# cabinet/juridique

## « Noter la formalité » (comptable 349)
fait : Note une formalité faite sur le guichet unique, avec son récépissé.
tables : formalites, fichiers_en_controle_societe
champs : champ: Formalité ; champ: Date du dépôt ; champ: Récépissé (PDF)

## « Enregistrer les réglages » (comptable 359, comptable 344)
fait : Enregistre les réglages juridiques de la société.
tables : reglages_missions_societe, associes
champs : case: Associé unique ; case: L’associé unique est le seul dirigeant (président ou gérant) ; case: La consultation écrite ou l’acte signé de tous les associés est prévu par les st ; champ: Délai d’approbation des statuts (autre SAS)

## « Noter la distribution » (comptable 348)
fait : Note la distribution décidée, pour chaque associé.
tables : distributions, lignes_distribution
champs : champ: Montant total des dividendes (€) ; champ: Date de mise en paiement ; champ: S. Renaud · 60 % · proposé 12 000,00 € ; champ: M. Renaud · 40 % · proposé 8 000,00 € ; champ: Motif d’un montant changé (facultatif)

## « Programmer » (comptable 350)
fait : Programme une décision des associés, avec sa date et sa forme.
tables : operations_juridiques
champs : champ: Date prévue de la décision ; case: Décision par consultation écrite ou acte signé de tous les associés Proposé seul

## « Déposer la décision » (comptable 360)
fait : Dépose la décision signée des associés.
tables : decisions_associes, fichiers_en_controle_societe
champs : champ: Exercice ; champ: Nature ; champ: Date de la décision ; champ: Forme ; champ: Décision signée (PDF) ; champ: Bilan certifié (PDF) ; champ: Réserve légale proposée ; champ: Dividende de J. Masson · 100 % · proposé 10 000,00 € ; champ: Date de mise en paiement

## « Noter » (comptable 361)
fait : Note le paiement d’un dividende et la 2777 déposée, avec sa pièce.
tables : lignes_distribution, fichiers_en_controle_societe
champs : champ: Paiement à J. Masson ; champ: Dispense de prélèvement demandée le ; champ: 2777 déposée le ; champ: Base ; champ: Prélèvement ; champ: Prélèvements sociaux ; champ: Pièce (PDF)

# cabinet/methodes-du-cabinet

## « Ajouter la subdivision » (comptable 491)
fait : Ajoute une subdivision au plan standard du cabinet.
tables : reglages_cabinet
champs : select: Compte de PILIQI ; champ: Numéro de la subdivision ; champ: Intitulé

## « Enregistrer le cycle » (comptable 492, comptable 497, comptable 498)
fait : Enregistre le cycle, ses racines et ses diligences.
tables : cycles_revision
champs : champ: Nom ; champ: Racines ; champ: Diligence 1 ; champ: Diligence 2

## « Désigner ce compte » (comptable 493)
fait : Désigne la subdivision du plan standard qu’une proposition prend.
tables : reglages_cabinet
champs : select: Nouveau compte des propositions

## « Enregistrer la règle » (comptable 495, comptable 503, comptable 504)
fait : Enregistre la règle d’affectation du cabinet.
tables : regles_affectation
champs : champ: Nom ; select: Sens ; champ: Texte 1 ; champ: Texte 2 (facultatif) ; champ: Texte 3 (facultatif) ; select: Montant ; champ: De ; champ: À ; champ: Compte proposé ; champ: Libellé de l’écriture (facultatif)

## « Enregistrer les seuils » (comptable 496, comptable 506, comptable 507)
fait : Enregistre le pourcentage de la revue analytique et les bases du seuil.
tables : reglages_cabinet
champs : champ: Pourcentage de la revue analytique ; case: Chiffre d’affaires net ; champ: Pourcentage ; case: Total du bilan ; case: Résultat de l’exercice

# cabinet/mission

## « Signer la lettre » (societe 111, comptable 412, societe 75)
fait : Le propriétaire du client signe la lettre de mission, qui se fige et se copie dans sa société.
tables : lettres_mission, documents_remis
champs : champ: Votre nom ; champ: Votre qualité ; case: J’ai lu la lettre de mission et je l’accepte au nom de SAS Atelier Morel.

## « Signer pour le cabinet » (comptable 404, comptable 403, comptable 405)
fait : Le signataire signe la lettre de mission, avec la double authentification.
tables : lettres_mission
champs : case: Mandat spécial de paiement Le cabinet peut payer au nom du client ses cotisation

## « Enregistrer le brouillon » (comptable 404, comptable 403, comptable 405)
fait : Enregistre la lettre en brouillon, avec ses missions et ses honoraires.
tables : lettres_mission, missions_dossier, honoraires_dossier
champs : case: Mandat spécial de paiement Le cabinet peut payer au nom du client ses cotisation

## « Repartir du modèle » (comptable 404, comptable 403, comptable 405)
fait : Recopie dans la lettre les textes du modèle en vigueur.
tables : lettres_mission, missions_dossier
champs : case: Mandat spécial de paiement Le cabinet peut payer au nom du client ses cotisation

## « Préparer la lettre » (comptable 404, comptable 405, comptable 406)
fait : Copie dans une nouvelle lettre les textes du modèle et les missions choisis.
tables : lettres_mission, missions_dossier, honoraires_dossier
champs : select: Modèle de lettre de mission ; case: Tenue de la comptabilité ; case: Présentation des comptes annuels ; case: Déclarations fiscales ; case: Paie et DSN ; case: Juridique annuel ; case: Conseil ; case: Partir de la version du 03/12/2027 Les textes déjà écrits dans la version précéd ; case: Repartir du modèle Les textes du modèle en vigueur y sont recopiés ; ce que remp

## « Déposer la lettre » (comptable 413)
fait : Dépose au dossier la lettre signée hors de PILIQI, avec sa date, sans valoir signature.
tables : pieces_dossier, place_documents
champs : champ: Date de signature

## « Envoyer la réponse » (societe 111)
fait : La société répond à la demande du cabinet, par un texte ou des fichiers.
tables : messages, demandes_documents, questions_dossier, pieces_deposees, fichiers_en_controle_societe, place_documents
champs : textarea: Votre réponse Voici l’avenant signé : le loyer passe à 412 € HT par mois depuis  ; champ: Joindre un fichier ; case: Joindre l’exemple « avenant-credit-bail-fourgon.pdf » ; textarea: Votre réponse ; champ: Joindre des fichiers

## « Je n’ai pas ce document » (societe 111)
fait : La société répond qu’elle n’a pas le document, avec un mot obligatoire.
tables : demandes_documents
champs : textarea: Votre réponse Voici l’avenant signé : le loyer passe à 412 € HT par mois depuis  ; champ: Joindre un fichier ; case: Joindre l’exemple « avenant-credit-bail-fourgon.pdf » ; textarea: Votre réponse ; champ: Joindre des fichiers

## « Changer l’établissement » (comptable 401)
fait : La fenêtre change l’établissement de facturation du dossier, pour ses factures suivantes seulement, et y crée ou y reprend sa fiche client.
tables : dossiers_cabinet, etablissements_facturation_dossier, clients
champs : case: Cabinet Exemple · Lyon 2e (actuel) ; case: Cabinet Exemple · Lyon 7e

## « Noter le paiement » (comptable 402)
fait : Note un impôt ou une cotisation payé par le cabinet sous mandat spécial, avec sa pièce ; PILIQI ne paie rien.
tables : paiements_sous_mandat, pieces_dossier, place_documents
champs : select: Nature ; champ: Date du paiement ; champ: Montant (€) ; champ: Organisme

# cabinet/mon-temps

## « Ajouter le temps » (comptable 456, comptable 453, comptable 455)
fait : Ajoute une saisie de temps et met à jour le total du jour.
tables : temps_passes, totaux_temps_jour
champs : champ: Date ; champ: Durée ; champ: Note (facultatif)

## « Enregistrer la correction » (comptable 456)
fait : Corrige la saisie, l’ancienne valeur restant.
tables : temps_passes, totaux_temps_jour
champs : champ: Dossier ; champ: Mission ; champ: Date ; champ: Durée ; champ: Note (facultatif)

# commun/recherche

## « Annuler la nomination » (connexion 144)
fait : Bouton de la page du fond (tableau de bord de la société) : annule la nomination d’un responsable, qui retrouve son rôle et ses cases d’avant (action de `societe/comptes`).
tables : affectations, autorisations_affectations
champs : select: Période ; select: Établissement ; case: Comparer avec l’année précédente ; select: Ajouter un graphique ; select: Type du graphique

## « Garder » (connexion 144)
fait : Bouton de la page du fond (tableau de bord de la société) : garde la nomination d’un responsable (action de `societe/comptes`).
tables : affectations
champs : select: Période ; select: Établissement ; case: Comparer avec l’année précédente ; select: Ajouter un graphique ; select: Type du graphique

# editeur/profil

## « Enregistrer » (editeur 198)
fait : Enregistre le nom et l’adresse e-mail du compte d’opérateur.
tables : operateurs_editeur
champs : champ: Nom ; champ: Adresse e-mail

## « Changer le mot de passe » (editeur 198)
fait : La fenêtre enregistre le nouveau mot de passe.
tables : operateurs_editeur
champs : champ: Nom ; champ: Adresse e-mail

## « Changer d’application » (editeur 198)
fait : La fenêtre remplace l’application d’authentification de secours.
tables : operateurs_editeur
champs : champ: Nom ; champ: Adresse e-mail

## « Déconnecter » (editeur 198)
fait : Ferme la session d’un des appareils connectés.
tables : sessions_editeur
champs : champ: Nom ; champ: Adresse e-mail

## « Déconnecter tous les autres appareils » (editeur 198)
fait : Ferme toutes les autres sessions de l’opérateur.
tables : sessions_editeur
champs : champ: Nom ; champ: Adresse e-mail

# etablissement/chantiers

## « Noter la réception » (etablissement 593, etablissement 602, etablissement 603)
fait : Note la date de la réception, les réserves et le procès-verbal, et fixe l’échéance des retenues de garantie.
tables : chantiers, pieces_fiche_stock, totaux_a_encaisser, fichiers_en_controle
champs : champ: Date de la réception ; case: Sans réserve ; case: Avec réserves ; champ: Réserves

## « Créer le devis d’avenant » (etablissement 602)
fait : Crée un devis en brouillon rattaché au chantier.
tables : devis, lignes_devis
champs : champ: Objet de l’avenant ; champ: Montant TTC (€) ; select: Taux de TVA

## « Noter l’opposition » (etablissement 605, etablissement 606)
fait : Note l’opposition à la retenue, avec son motif et la lettre : la retenue sort des montants à encaisser.
tables : chantiers, pieces_fiche_stock, totaux_a_encaisser, fichiers_en_controle
champs : champ: Date de la notification ; champ: Motif

## « Émettre la facture de solde » (etablissement 607)
fait : Émet la facture de solde du chantier.
tables : factures, lignes_facture, sequences_documents, enregistrements_fiscaux, tetes_registre_fiscal, totaux_ventes_jour, totaux_ventes_taux_jour, totaux_clients_jour, totaux_produits_jour, totaux_factures_jour, totaux_a_encaisser, totaux_micro_jour, totaux_ventes_union_mois, repartitions_encaissements, mouvements_stock, produits, totaux_stock_jour, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer, transmissions_pdp, totaux_pieces_jour, totaux_depots_jour, clotures_caisse_personnelles_paiements, recus_paiement
champs : champ: Date de la situation ; champ: Numéro de situation ; champ: Nouvel avancement de la ligne Salle de bains ; champ: Nouvel avancement de la ligne Cuisine ; champ: Nouvel avancement de la ligne Peinture des pièces

## « Émettre la situation » (etablissement 615, etablissement 608, etablissement 609)
fait : Émet la facture de situation de l’avancement saisi, avec sa retenue et les acomptes déduits.
tables : factures, lignes_facture, sequences_documents, enregistrements_fiscaux, tetes_registre_fiscal, totaux_ventes_jour, totaux_ventes_taux_jour, totaux_clients_jour, totaux_produits_jour, totaux_factures_jour, totaux_a_encaisser, totaux_micro_jour, totaux_ventes_union_mois, repartitions_encaissements, mouvements_stock, produits, totaux_stock_jour, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer, transmissions_pdp, totaux_pieces_jour, totaux_depots_jour, clotures_caisse_personnelles_paiements, recus_paiement
champs : champ: Date de la situation ; champ: Numéro de situation ; champ: Nouvel avancement de la ligne Salle de bains ; champ: Nouvel avancement de la ligne Cuisine ; champ: Nouvel avancement de la ligne Peinture des pièces ; champ: Nouvel avancement de la ligne Cloisons et doublages ; champ: Nouvel avancement de la ligne Plâtrerie et peinture

# etablissement/paiements

## « Envoyer » (etablissement 488)
fait : Envoie au client le lien de paiement de la facture.
tables : envois_documents, liens_paiement
champs : champ: Adresse e-mail L’adresse du client de la facture : vous pouvez la changer.

## « Créer » (etablissement 482, etablissement 485, etablissement 486)
fait : Enregistre le paiement et son imputation sur les factures du client, avec son reçu.
tables : paiements, paiement_allocations, recus_paiement, lignes_recu_paiement, sequences_documents, enregistrements_fiscaux, tetes_registre_fiscal, totaux_encaissements_jour, totaux_a_encaisser, repartitions_encaissements, totaux_micro_jour, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer, liens_paiement, totaux_pieces_jour, clotures_caisse_personnelles_paiements, factures, totaux_ventes_taux_jour, chantiers
champs : select: Client * ; select: Mode de paiement * ; champ: Montant reçu * € ; champ: Référence ; champ: Reçu le ; textarea: Notes ; select: Mode de paiement * Espèces Carte bancaire Chèque Virement Prélèvement Titres-res ; champ: Reçu le Chèque : le jour où il vous est remis, ou celui où il arrive par la post ; champ: Montant imputé

## « Contre-passer » (etablissement 497, etablissement 497, etablissement 491)
fait : Enregistre le paiement opposé, avec son motif, et remet dû ce qu’il réglait.
tables : paiements, paiement_allocations, recus_paiement, lignes_recu_paiement, sequences_documents, enregistrements_fiscaux, tetes_registre_fiscal, totaux_encaissements_jour, totaux_a_encaisser, repartitions_encaissements, totaux_micro_jour, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer, liens_paiement, totaux_avoirs_ouverts, totaux_pieces_jour, clotures_caisse_personnelles_paiements, factures, totaux_ventes_taux_jour, chantiers, avoirs
champs : select: Motif ; champ: Date du rejet

## « Encaisser l’acompte » (etablissement 499, etablissement 500, etablissement 501)
fait : Enregistre l’acompte du devis, avec sa facture d’acompte pour un professionnel ou son reçu d’acompte pour un particulier.
tables : paiements, paiement_allocations, recus_paiement, lignes_recu_paiement, sequences_documents, enregistrements_fiscaux, tetes_registre_fiscal, totaux_encaissements_jour, totaux_a_encaisser, repartitions_encaissements, totaux_micro_jour, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer, liens_paiement, factures, lignes_facture, totaux_pieces_jour, clotures_caisse_personnelles_paiements, totaux_ventes_taux_jour, transmissions_pdp
champs : champ: Montant de l’acompte (€) ; select: Mode ; champ: Reçu le

# etablissement/reglages-de-la-caisse

## « Enregistrer » (etablissement 1178, etablissement 1179)
fait : Enregistre les moyens de paiement refusés, le format du ticket, la proposition du comptage et le fond de caisse daté.
tables : etablissements, reglages_dates
champs : case: Espèces i Les espèces ont cours légal : elles ne se refusent pas, sauf billets a ; case: Carte bancaire Encaissée par le terminal de l’établissement ; case: Chèque Remis à l’établissement ; case: Virement Crédité sur le compte de la société ; case: Titres-restaurant Avertissement au-delà du plafond journalier, le dimanche et un ; case: Chèques-vacances Ni plafond journalier ni jour exclu ; case: Ticket de caisse (80 mm) Imprimé par le navigateur, sur l’imprimante de ticket d ; case: Page A4 Une page A4 en portrait. ; champ: Fond de caisse (€) ; case: Proposer le comptage à la fermeture d’une caisse Facultatif : un écart se garde 

# etablissement/tableau-de-bord

## « Anonymiser les fiches cochées » (etablissement 43)
fait : Confirmé, remplace l’identité de chaque fiche cochée par des valeurs neutres, sans la supprimer.
tables : clients
champs : case: Inès Marchand Dernière activité 14/02/2024 · 3 documents ; case: Rémi Dupuy Dernière activité 03/05/2024 · 1 document ; case: Sonia Lefort Dernière activité 21/09/2024 · 2 documents ; case: Bastien Roche Dernière activité 30/11/2024 · Aucun document

# societe/abonnement

## « Payer 51,60 € et recevoir le courrier » (societe 1082, societe 1084, societe 1083)
fait : Avec la case des conditions de l’abonnement, paie le premier mois ou l’année par carte ou prélèvement ; le paiement réussi émet sa facture, prend le SIREN, met fin à l’essai et fait partir le courrier et son code ; refusé, il ne prend ni n’envoie rien.
tables : societes, factures_editeur, lignes_facture_editeur, paiements_factures_editeur, series_factures_editeur, moyens_paiement_abonnement, fonctions_societe, reglages_abonnement, users, verifications_societe, codes_confirmation, echanges_interfaces
champs : case: Chaque mois ; case: À l’année, 15 % de moins ; case: J’accepte les conditions générales de l’abonnement.

## « Payer 51,60 € » (societe 200)
fait : Le même geste quand aucune adresse n’est lisible : aucun courrier ne part, l’éditeur est prévenu et le dépôt de pièces s’ouvre dans « Vérification ».
tables : societes, factures_editeur, lignes_facture_editeur, paiements_factures_editeur, series_factures_editeur, moyens_paiement_abonnement, fonctions_societe, reglages_abonnement, users, verifications_societe, echanges_interfaces
champs : case: Chaque mois ; case: À l’année, 15 % de moins ; case: J’accepte les conditions générales de l’abonnement.

## « Enregistrer » (societe 1082, societe 200, societe 1084)
fait : Garde le choix des fonctions, du paiement et du nombre de factures fait avant la validation (action de `societe/tableau-de-bord`).
tables : fonctions_societe, reglages_abonnement
champs : case: Devis en ligne · 8,00 € HT Envoi par e-mail, lien, acceptation et signature en l ; case: TVA en temps réel · 8,00 € HT La page « TVA » : la TVA de chaque mois estimée, l ; case: Charges · 8,00 € HT Chaque charge avec sa pièce et sa TVA déductible, notes de f ; case: Chiffres clés · 5,00 € HT Chiffres clés, graphiques, marge brute et meilleurs pr ; case: Trésorerie · 5,00 € HT Banque, espèces, factures à encaisser, échéances et semai ; case: Stockage · 5,00 € HT La place des documents déposés sans limite. ; case: Comptabilité · 15,00 € HT Comptabilité générale, clôture, comptes annuels, liass ; case: Votre comptable · 15,00 € HT Le lien avec votre cabinet d’expertise comptable da ; case: Chaque mois ; case: À l’année, 15 % de moins

## « Confirmer » (societe 924)
fait : Bouton de la page du fond : le propriétaire confirme le compte à confirmer d’un fournisseur, qui devient le compte en cours, avec la double authentification.
tables : rib_fournisseurs
champs : select: Période ; select: Établissement ; case: Comparer avec l’année précédente ; select: Ajouter un graphique ; select: Type du graphique

## « Annuler la nomination » (societe 924)
fait : Bouton de la page du fond : annule la nomination d’un responsable, qui retrouve son rôle et ses cases d’avant (action de `societe/comptes`).
tables : affectations, autorisations_affectations
champs : select: Période ; select: Établissement ; case: Comparer avec l’année précédente ; select: Ajouter un graphique ; select: Type du graphique

## « Garder » (societe 924)
fait : Bouton de la page du fond : garde la nomination d’un responsable (action de `societe/comptes`).
tables : affectations
champs : select: Période ; select: Établissement ; case: Comparer avec l’année précédente ; select: Ajouter un graphique ; select: Type du graphique

## « Accepter et continuer » (societe 925)
fait : Garde sur le compte la version des conditions générales acceptée et son instant (action de `commun/conditions-generales`).
tables : users
champs : case: J’accepte les conditions générales d’utilisation de PILIQI, version du 03/12/202

## « Quitter PILIQI » (comptable 577, comptable 580, comptable 580)
fait : La fenêtre, avec le nom retapé et la double authentification, note le départ du cabinet à la fin du jour choisi.
tables : abonnements
champs : case: Aujourd’hui, 03/12/2027 Le départ prend effet ce soir. ; case: À une autre date : 31/12/2027 Le départ s’annule jusqu’à cette date. ; champ: Retapez le nom du cabinet

## « Enregistrer le changement » (societe 950)
fait : Avec la double authentification, note les fonctions et le nombre de factures choisis (action de `societe/fonctions-et-options`).
tables : fonctions_societe, reglages_abonnement
champs : case: Devis en ligne · 8,00 € HT Envoi par e-mail, lien, acceptation et signature en l ; case: TVA en temps réel · 8,00 € HT La page « TVA » : la TVA de chaque mois estimée, l ; case: Charges · 8,00 € HT Chaque charge avec sa pièce et sa TVA déductible, notes de f ; case: Chiffres clés · 5,00 € HT Chiffres clés, graphiques, marge brute et meilleurs pr ; case: Trésorerie · 5,00 € HT Banque, espèces, factures à encaisser, échéances et semai ; case: Stockage · 5,00 € HT La place des documents déposés sans limite. ; case: Comptabilité · 15,00 € HT Comptabilité générale, clôture, comptes annuels, liass ; case: Votre comptable · 15,00 € HT Le lien avec votre cabinet d’expertise comptable da

## « Continuer sur la page de Prestataire d’encaissement (fictif) » (societe 953, societe 954, societe 955)
fait : Avec la double authentification, mène à la page du prestataire : un nouveau moyen de paiement attend sa notification signée, et un règlement se note à la sienne.
tables : moyens_paiement_abonnement, echanges_interfaces
champs : case: Prélèvement SEPA Vous signez un mandat sur la page de Prestataire d’encaissement ; case: Carte Votre carte s’enregistre sur la page de Prestataire d’encaissement (fictif ; case: Par carte ou par prélèvement Vous réglez sur la page de Prestataire d’encaisseme ; case: Payer par virement Vous virez le montant à l’éditeur en indiquant la référence d

## « Confirmer la résiliation » (societe 960)
fait : Avec le nom retapé et la double authentification, note la fin de l’abonnement payé à l’année, à la fin de l’année ou au jour choisi.
tables : abonnements
champs : case: À la fin de l’année payée, le 05/02/2028 au soir Proposée d’office. ; case: Plus tôt, au jour de votre choix : 31/12/2027 Aujourd’hui ou plus tard ; les jou ; champ: Retapez le nom de la société

# societe/credit-de-tva-et-prorata

## « Noter la décision » (societe 633, societe 633, societe 634)
fait : La fenêtre, avec la double authentification, note la décision du service des impôts sur la demande de remboursement, avec ses parts.
tables : remboursements_credit_tva, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer, fichiers_en_controle_societe, declarations_fiscales
champs : champ: Date de la décision ; champ: Pièce de l’administration ; champ: Versée ; champ: Imputée sur une dette fiscale ; champ: Refusée en la forme ; champ: Refusée au fond ; select: Période qui reprend la part refusée en la forme

## « Enregistrer la correction » (societe 642)
fait : Dans la fenêtre de « Corriger avec un motif », enregistre le prorata corrigé.
tables : prorata_deduction, tva_collectee_des_cadeaux, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer
champs : champ: Prorata corrigé, en pourcentage ; champ: Motif

# societe/ecritures

## « Enregistrer au brouillard » (societe 726, societe 727, societe 728)
fait : Enregistre l’écriture au brouillard, même incomplète, avec sa pièce.
tables : ecritures, lignes_ecriture, pieces_internes, fichiers_en_controle_societe, pieces_deposees
champs : select: Journal ; champ: Date ; select: Pièce ; champ: ? ; champ: Pièce ; champ: Intitulé ; champ: Libellé ; champ: Libellé de la pièce ; champ: Compte ; champ: Compte auxiliaire ; champ: Débit ; champ: Crédit

## « Valider » (societe 726, societe 727, societe 728)
fait : Valide l’écriture : elle prend son numéro et ne change plus.
tables : ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer, pieces_internes, pieces_deposees
champs : select: Journal ; champ: Date ; select: Pièce ; champ: ? ; champ: Pièce ; champ: Intitulé

## « Extourner » (societe 721)
fait : Crée l’écriture d’extourne, liée à l’écriture validée, qui ne change pas.
tables : ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer
champs : champ: Date de l’extourne Une date dans un mois ouvert : décembre.

## « Ouvrir ce compte » (societe 730)
fait : La fenêtre ouvre une subdivision du plan de la société depuis une écriture.
tables : comptes
champs : select: Journal ; champ: Date ; champ: Pièce ; champ: ? ; champ: Intitulé

# societe/etablissements

## « Changer de SIRET » (societe 261, societe 236, societe 239)
fait : La confirmation enregistre le nouveau SIRET du même établissement, contrôlé au répertoire Sirene ; l’ancien reste réservé et son adresse de réception est retirée, sa nouvelle adresse de réception inscrite le même jour.
tables : etablissements, sirets_etablissements, verifications_societe, echanges_interfaces, adresses_reception_pdp, enregistrements_fiscaux, tetes_registre_fiscal, traces_evenements
champs : champ: Nom ; champ: E-mail facultatif ; champ: Téléphone ; case: Revente d’articles Stock, achats, inventaire Utilisée par des documents ; case: Objets d’occasion Livre de police, rachats Avec Revente d’articles ; case: Restauration Sur place ou à emporter ; case: Hébergement Nuitées, taxe de séjour ; case: Chantiers Situations, retenue de garantie ; case: Location Contrats, dépôts de garantie ; champ: NIC de l’établissement Les 5 derniers chiffres du SIRET, après le SIREN : il se  ; champ: Adresse ; champ: Complément d’adresse ; champ: Code postal ; champ: Ville ; champ: Pays * ; champ: Nom de l’établissement * ; champ: Code de l’établissement Il figure déjà dans les numéros des documents de l’établ ; champ: Adresse e-mail de l’établissement ; case: En propre ; case: Location-gérance ; case: Gérance-mandat ; case: Revente d’articles Produits suivis en stock, achats de marchandises, fournisseur ; case: Objets d’occasion Livre de police, rachats, dépôt-vente, TVA sur la marge. Deman ; case: Restauration « Sur place » ou « À emporter » sur chaque vente, deux taux par art ; case: Hébergement Nuitées, taxe de séjour, son état et son reversement. ; case: Chantiers Factures de situation, retenue de garantie, autoliquidation de la sous ; case: Location Contrats de location à durée, dépôts de garantie reçus, rendus ou gardé ; case: Cave Ferrand · 5 place des Terreaux, 69001 Lyon · SIRET 007 788 995 00038 · Métr ; case: Sans enseigne · 12 avenue du Général de Gaulle, 97300 Cayenne · SIRET 007 788 99 ; champ: Code ; case: Revente d’articles Stock, achats, inventaire

## « Fermer l’établissement » (societe 261, societe 236, societe 238)
fait : Confirmé avec le mot de passe redemandé, ferme l’établissement, clôt sa période d’activité et ses journées en attente ; pour cessation, fait aussi les clôtures finales et l’archive signée.
tables : etablissements, periodes_activite, clotures_caisse, lignes_cloture, clotures_periodes, clotures_caisse_personnelles, enregistrements_fiscaux, tetes_registre_fiscal, archives_fiscales
champs : champ: Nom ; champ: E-mail facultatif ; champ: Téléphone ; case: Revente d’articles Stock, achats, inventaire Utilisée par des documents ; case: Objets d’occasion Livre de police, rachats Avec Revente d’articles ; case: Restauration Sur place ou à emporter ; case: Hébergement Nuitées, taxe de séjour ; case: Chantiers Situations, retenue de garantie ; case: Location Contrats, dépôts de garantie ; case: Revente d’articles Stock, achats, inventaire ; champ: NIC de l’établissement Les 5 derniers chiffres du SIRET, après le SIREN : il se  ; champ: Adresse ; champ: Complément d’adresse ; champ: Code postal ; champ: Ville ; champ: Pays * ; champ: Nom de l’établissement * ; champ: Code de l’établissement Il figure déjà dans les numéros des documents de l’établ ; champ: Adresse e-mail de l’établissement ; case: En propre ; case: Location-gérance ; case: Gérance-mandat ; case: Revente d’articles Produits suivis en stock, achats de marchandises, fournisseur ; case: Objets d’occasion Livre de police, rachats, dépôt-vente, TVA sur la marge. Deman ; case: Restauration « Sur place » ou « À emporter » sur chaque vente, deux taux par art ; case: Hébergement Nuitées, taxe de séjour, son état et son reversement. ; case: Chantiers Factures de situation, retenue de garantie, autoliquidation de la sous ; case: Location Contrats de location à durée, dépôts de garantie reçus, rendus ou gardé ; case: Fermeture temporaire · L’établissement se rouvre quand vous le décidez. ; case: Cessation d’activité · L’établissement arrête son activité : ses clôtures finale ; champ: Code

## « Céder l’établissement » (societe 261, societe 236, societe 239)
fait : Par le propriétaire seul, le nom de l’établissement retapé et le mot de passe redemandé, une fois la société validée, ferme l’établissement pour cession ; une tâche sort son stock au coût moyen, ses clôtures finales se font et son adresse de réception est retirée.
tables : etablissements, periodes_activite, mouvements_stock, produits, totaux_stock_jour, adresses_reception_pdp, clotures_caisse, lignes_cloture, clotures_periodes, clotures_caisse_personnelles, enregistrements_fiscaux, tetes_registre_fiscal, archives_fiscales, traces_evenements
champs : champ: Nom ; champ: E-mail facultatif ; champ: Téléphone ; case: Revente d’articles Stock, achats, inventaire Utilisée par des documents ; case: Objets d’occasion Livre de police, rachats Avec Revente d’articles ; case: Restauration Sur place ou à emporter ; case: Hébergement Nuitées, taxe de séjour ; case: Chantiers Situations, retenue de garantie ; case: Location Contrats, dépôts de garantie ; champ: NIC de l’établissement Les 5 derniers chiffres du SIRET, après le SIREN : il se  ; champ: Adresse ; champ: Complément d’adresse ; champ: Code postal ; champ: Ville ; champ: Pays * ; champ: Nom de l’établissement * ; champ: Code de l’établissement Il figure déjà dans les numéros des documents de l’établ ; champ: Adresse e-mail de l’établissement ; case: En propre ; case: Location-gérance ; case: Gérance-mandat ; case: Revente d’articles Produits suivis en stock, achats de marchandises, fournisseur ; case: Objets d’occasion Livre de police, rachats, dépôt-vente, TVA sur la marge. Deman ; case: Restauration « Sur place » ou « À emporter » sur chaque vente, deux taux par art ; case: Hébergement Nuitées, taxe de séjour, son état et son reversement. ; case: Chantiers Factures de situation, retenue de garantie, autoliquidation de la sous ; case: Location Contrats de location à durée, dépôts de garantie reçus, rendus ou gardé ; champ: Retapez le nom de l’établissement : Vincennes · Château ; champ: Code ; case: Revente d’articles Stock, achats, inventaire

## « Indiquer comme principal » (societe 261, societe 218, societe 219)
fait : Confirmé, fait de l’établissement le seul établissement principal de la société.
tables : etablissements
champs : champ: NIC de l’établissement Les 5 derniers chiffres du SIRET, après le SIREN : il se  ; champ: Adresse ; champ: Complément d’adresse ; champ: Code postal ; champ: Ville ; champ: Pays * ; champ: Nom de l’établissement * ; champ: Code de l’établissement Il figure déjà dans les numéros des documents de l’établ ; champ: Adresse e-mail de l’établissement ; case: En propre ; case: Location-gérance ; case: Gérance-mandat ; case: Revente d’articles Produits suivis en stock, achats de marchandises, fournisseur ; case: Objets d’occasion Livre de police, rachats, dépôt-vente, TVA sur la marge. Deman ; case: Restauration « Sur place » ou « À emporter » sur chaque vente, deux taux par art ; case: Hébergement Nuitées, taxe de séjour, son état et son reversement. ; case: Chantiers Factures de situation, retenue de garantie, autoliquidation de la sous ; case: Location Contrats de location à durée, dépôts de garantie reçus, rendus ou gardé

## « Enregistrer » (societe 236, societe 238, etablissement 1107)
fait : Enregistre la fiche ou les coordonnées de l’établissement.
tables : etablissements
champs : champ: Nom ; champ: E-mail facultatif ; champ: Téléphone ; case: Revente d’articles Stock, achats, inventaire Utilisée par des documents ; case: Objets d’occasion Livre de police, rachats Avec Revente d’articles ; case: Restauration Sur place ou à emporter ; case: Hébergement Nuitées, taxe de séjour ; case: Chantiers Situations, retenue de garantie ; case: Location Contrats, dépôts de garantie ; case: Revente d’articles Stock, achats, inventaire ; champ: Adresse e-mail ; champ: Ajouter une référence ; champ: Code

## « Enregistrer les activités » (societe 236, societe 239, societe 251)
fait : Enregistre les activités cochées de l’établissement et note le changement au journal des événements ; une activité qui a déjà des données ne se décoche pas.
tables : etablissements, enregistrements_fiscaux, tetes_registre_fiscal, traces_evenements
champs : champ: Nom ; champ: E-mail facultatif ; champ: Téléphone ; case: Revente d’articles Stock, achats, inventaire Utilisée par des documents ; case: Objets d’occasion Livre de police, rachats Avec Revente d’articles ; case: Restauration Sur place ou à emporter ; case: Hébergement Nuitées, taxe de séjour ; case: Chantiers Situations, retenue de garantie ; case: Location Contrats, dépôts de garantie ; champ: NIC de l’établissement Les 5 derniers chiffres du SIRET, après le SIREN : il se  ; champ: Adresse ; champ: Complément d’adresse ; champ: Code postal ; champ: Ville ; champ: Pays * ; champ: Nom de l’établissement * ; champ: Code de l’établissement Il figure déjà dans les numéros des documents de l’établ ; champ: Adresse e-mail de l’établissement ; case: En propre ; case: Location-gérance ; case: Gérance-mandat ; case: Revente d’articles Produits suivis en stock, achats de marchandises, fournisseur ; case: Objets d’occasion Livre de police, rachats, dépôt-vente, TVA sur la marge. Deman ; case: Restauration « Sur place » ou « À emporter » sur chaque vente, deux taux par art ; case: Hébergement Nuitées, taxe de séjour, son état et son reversement. ; case: Chantiers Factures de situation, retenue de garantie, autoliquidation de la sous ; case: Location Contrats de location à durée, dépôts de garantie reçus, rendus ou gardé ; champ: Code ; case: Revente d’articles Stock, achats, inventaire

## « Sauvegarder les modifications » (societe 239, societe 251, societe 254)
fait : Enregistre les modifications de la fiche, dont l’exploitation du fonds.
tables : etablissements
champs : champ: NIC de l’établissement Les 5 derniers chiffres du SIRET, après le SIREN : il se  ; champ: Adresse ; champ: Complément d’adresse ; champ: Code postal ; champ: Ville ; champ: Pays * ; champ: Nom de l’établissement * ; champ: Code de l’établissement Il figure déjà dans les numéros des documents de l’établ ; champ: Adresse e-mail de l’établissement ; case: En propre ; case: Location-gérance ; case: Gérance-mandat ; case: Revente d’articles Produits suivis en stock, achats de marchandises, fournisseur ; case: Objets d’occasion Livre de police, rachats, dépôt-vente, TVA sur la marge. Deman ; case: Restauration « Sur place » ou « À emporter » sur chaque vente, deux taux par art ; case: Hébergement Nuitées, taxe de séjour, son état et son reversement. ; case: Chantiers Factures de situation, retenue de garantie, autoliquidation de la sous ; case: Location Contrats de location à durée, dépôts de garantie reçus, rendus ou gardé

## « Ne plus l’indiquer comme établissement principal » (societe 239)
fait : Confirmé, la société n’a plus d’établissement principal.
tables : etablissements
champs : champ: NIC de l’établissement Les 5 derniers chiffres du SIRET, après le SIREN : il se  ; champ: Adresse ; champ: Complément d’adresse ; champ: Code postal ; champ: Ville ; champ: Pays * ; champ: Nom de l’établissement * ; champ: Code de l’établissement Il figure déjà dans les numéros des documents de l’établ ; champ: Adresse e-mail de l’établissement ; case: En propre ; case: Location-gérance ; case: Gérance-mandat ; case: Revente d’articles Produits suivis en stock, achats de marchandises, fournisseur ; case: Objets d’occasion Livre de police, rachats, dépôt-vente, TVA sur la marge. Deman ; case: Restauration « Sur place » ou « À emporter » sur chaque vente, deux taux par art ; case: Hébergement Nuitées, taxe de séjour, son état et son reversement. ; case: Chantiers Factures de situation, retenue de garantie, autoliquidation de la sous ; case: Location Contrats de location à durée, dépôts de garantie reçus, rendus ou gardé

# societe/fournisseurs

## « Archiver » (societe 447, societe 448, societe 415)
fait : Confirmé, archive la fiche, qui n’est plus proposée dans les établissements.
tables : fournisseurs
champs : select: Pays ou territoire ; select: Par page

## « Restaurer » (societe 446, societe 430, societe 452)
fait : Restaure la fiche archivée.
tables : fournisseurs
champs : select: Pays ou territoire ; select: Par page

## « Retirer » (societe 446, societe 447, societe 457)
fait : Retire un document de la fiche, gardé et marqué « Retiré ».
tables : pieces_jointes_fournisseurs
champs : case: RIB ; case: Attestation ; case: Conditions générales ; case: Catalogue ; case: Autre

## « Créer » (etablissement 824, etablissement 827, etablissement 828)
fait : Crée la fiche du fournisseur pour toute la société.
tables : fournisseurs
champs : champ: Nom * ; champ: SIREN * 9 chiffres : exigé pour un fournisseur établi en France. ; champ: SIRET Facultatif : 14 chiffres, qui commencent par le SIREN. ; champ: N° TVA ; champ: Adresse ; champ: Complément d’adresse ; champ: Code postal ; champ: Ville ; select: Pays ou territoire Hors de France ou à Monaco : le n° de TVA ou un autre identif ; champ: Téléphone ; champ: E-mail ; champ: Contact facultatif 100 caractères au plus. ; champ: Fonction facultatif 100 caractères au plus. ; champ: SIREN * 9 chiffres : exigé pour un fournisseur établi en France. Ce SIREN est ce ; champ: SIRET Facultatif : 14 chiffres, qui commencent par le SIREN. Ce SIRET est déjà c

## « Ajouter 3 fichiers » (societe 457)
fait : Envoie les fichiers au contrôle, puis les joint aux documents de la fiche.
tables : fichiers_en_controle_societe, pieces_jointes_fournisseurs, place_documents
champs : case: RIB ; case: Attestation ; case: Conditions générales ; case: Catalogue ; case: Autre

## « Enregistrer le compte » (societe 436, societe 440, societe 441)
fait : Avec le code de la double authentification, enregistre le compte, « À confirmer » s’il vient d’un administrateur.
tables : rib_fournisseurs
champs : champ: Titulaire du compte ; champ: IBAN ; champ: BIC facultatif ; case: J’ai confirmé ce compte par un appel au fournisseur, à un numéro que je connaiss

## « Confirmer » (societe 439)
fait : Le propriétaire confirme le compte à confirmer, qui devient le compte en cours, avec la double authentification.
tables : rib_fournisseurs
champs : case: J’ai confirmé ce compte par un appel au fournisseur, à un numéro que je connaiss

## « Refuser le compte » (societe 444)
fait : Le propriétaire refuse le compte avec son motif et la double authentification ; l’ancien reste en cours.
tables : rib_fournisseurs
champs : textarea: Motif du refus

## « Enregistrer » (societe 448, etablissement 830, societe 452)
fait : Enregistre la fiche modifiée, contact compris.
tables : fournisseurs
champs : select: Pays ou territoire ; champ: Nom du fournisseur ; champ: SIREN ; champ: SIRET facultatif ; champ: N° de TVA facultatif ; champ: Adresse facultatif ; champ: Code postal et ville facultatif ; champ: Téléphone facultatif ; champ: E-mail facultatif ; champ: Contact facultatif ; champ: Fonction facultatif ; champ: Nom * ; select: Pays ou territoire Hors de France ou à Monaco : le n° de TVA ou un autre identif ; champ: N° TVA ; champ: Adresse ; champ: Complément d’adresse ; champ: Code postal ; champ: Ville ; champ: Téléphone ; champ: E-mail ; champ: Contact facultatif 100 caractères au plus. ; champ: Fonction facultatif 100 caractères au plus.

# societe/immobilisations

## « Enregistrer » (societe 811, societe 807)
fait : Crée la fiche saisie à la main, avec son libellé, son compte, sa valeur, sa mise en service et sa durée.
tables : immobilisations
champs : champ: Libellé ; select: Compte ; champ: Date de mise en service ; champ: Valeur HT ; champ: Durée d’amortissement ; select: Mode

## « Enregistrer la cession » (societe 810)
fait : Note la sortie de la fiche, cession avec son prix ou mise au rebut, et propose au brouillard la dotation jusqu’à ce jour et l’écriture de sortie.
tables : immobilisations, annuites_amortissement, ecritures, lignes_ecriture, pieces_internes
champs : case: Sortie sans prix Mise au rebut : la valeur nette part en charge (compte 657). ; case: Cession Le prix se compte en produit (compte 757) et se facture avec la ligne «  ; champ: Date ; champ: Prix de cession HT

# societe/integrations

## « Annuler la nomination » (societe 398)
fait : Bouton de la page du fond : annule la nomination d’un responsable, qui retrouve son rôle et ses cases d’avant (action de `societe/comptes`).
tables : affectations, autorisations_affectations
champs : select: Période ; select: Établissement ; case: Comparer avec l’année précédente ; select: Ajouter un graphique ; select: Type du graphique

## « Garder » (societe 398)
fait : Bouton de la page du fond : garde la nomination d’un responsable (action de `societe/comptes`).
tables : affectations
champs : select: Période ; select: Établissement ; case: Comparer avec l’année précédente ; select: Ajouter un graphique ; select: Type du graphique

## « Ce n’est pas le bon compte » (societe 399, societe 400)
fait : Abandonne le compte qui attendait sa confirmation.
tables : comptes_paiement_en_ligne
champs : case: Ce compte Stripe est celui de SAS Mobile Express, SIREN 005 569 900

# societe/parametres-fiscaux

## « Choisir ce régime » (societe 308)
fait : Enregistre un régime sans TVA et sa date d’effet, avec la double authentification, même sur un appareil de confiance.
tables : regimes_tva_societe, enregistrements_fiscaux, tetes_registre_fiscal, traces_evenements
champs : select: Régime de TVA

## « Enregistrer le compte » (societe 290)
fait : Ajoute un compte de paiement des impôts, trois au plus, avec la double authentification.
tables : comptes_paiement_impots
champs : champ: Titulaire du compte ; champ: IBAN ; champ: BIC

## « Opter » (societe 343, societe 345)
fait : Enregistre l’option pour les débits et sa date d’effet, avec la double authentification, même sur un appareil de confiance.
tables : regimes_tva_societe, enregistrements_fiscaux, tetes_registre_fiscal, traces_evenements
champs : champ: Date d’effet ; case: Date fixée par le service des impôts

## « Déclarer » (societe 346, societe 347, societe 349)
fait : Déclare un motif d’exonération avec sa date d’effet, avec la double authentification, même sur un appareil de confiance.
tables : regimes_tva_societe, enregistrements_fiscaux, tetes_registre_fiscal, traces_evenements
champs : case: Prothèses dentaires Exonération de TVA, article L. 213-100 du CIBS i Dentistes e ; case: Enseignement scolaire, supérieur et organismes listés Exonération de TVA, articl ; case: Location d’un logement, hors hébergement Exonération de TVA, article L. 231-21 d ; champ: Date d’effet ; case: Soins à finalité thérapeutique des professions de santé Exonération de TVA, arti

## « Annuler cette saisie » (societe 304, societe 305)
fait : Annule un réglage saisi par erreur, avec son motif ; la ligne reste, barrée, avec la double authentification, même sur un appareil de confiance.
tables : regimes_tva_societe, enregistrements_fiscaux, tetes_registre_fiscal, traces_evenements
champs : champ: Motif

## « Passer au mensuel » (societe 340)
fait : Enregistre le passage à la CA3 mensuelle quand le seuil de la trimestrielle est dépassé, avec la double authentification, même sur un appareil de confiance.
tables : regimes_tva_societe, enregistrements_fiscaux, tetes_registre_fiscal, traces_evenements
champs : case: Mensuel ; case: Trimestriel ; case: Option pour la déclaration mensuelle ; case: Seuil dépassé en novembre 2027 ; case: Retour au trimestriel ; case: Date fixée par le service des impôts ; champ: Date d’effet ; champ: Jour habituel de dépôt facultatif i La date exacte change selon les mois : vérif

## « Renoncer à l’option » (societe 344)
fait : Enregistre la fin de l’option pour les débits et sa date, avec la double authentification, même sur un appareil de confiance.
tables : regimes_tva_societe, enregistrements_fiscaux, tetes_registre_fiscal, traces_evenements
champs : champ: Date d’effet ; case: Date fixée par le service des impôts

## « Certifier » (societe 298)
fait : Certifie que les ventes faites dans PILIQI et ailleurs sont sous les plafonds de la franchise, avec la double authentification, même sur un appareil de confiance.
tables : regimes_tva_societe, enregistrements_fiscaux, tetes_registre_fiscal, traces_evenements
champs : case: Je certifie que mes ventes de l’année dernière et de cette année, faites dans PI

## « Signaler » (societe 300, societe 301)
fait : Déclare le dépassement d’un plafond de la franchise : les ventes en franchise sont refusées, avec la double authentification, même sur un appareil de confiance.
tables : regimes_tva_societe, enregistrements_fiscaux, tetes_registre_fiscal, traces_evenements
champs : case: Un plafond de l’année en cours a été dépassé le ; champ: Date du dépassement ; case: L’année 2026 a fini au-delà du plafond de l’année précédente

## « Enregistrer l’entrée » (societe 333)
fait : Enregistre l’entrée dans un assujetti unique, qui refuse les ventes, avec la double authentification, même sur un appareil de confiance.
tables : regimes_tva_societe, enregistrements_fiscaux, tetes_registre_fiscal, traces_evenements
champs : champ: Entrée dans un assujetti unique le ; case: Date fixée par le service des impôts

## « Enregistrer la sortie » (societe 334)
fait : Enregistre la sortie de l’assujetti unique : les ventes reprennent, avec la double authentification, même sur un appareil de confiance.
tables : regimes_tva_societe, enregistrements_fiscaux, tetes_registre_fiscal, traces_evenements
champs : champ: Sortie le ; case: Date fixée par le service des impôts

## « Confirmer » (societe 355, societe 356, societe 357)
fait : Confirme la fin de l’exercice en cours, avec la double authentification, même sur un appareil de confiance.
tables : exercices, enregistrements_fiscaux, tetes_registre_fiscal, traces_evenements
champs : champ: Votre exercice en cours finit le

## « Changer le rythme » (societe 275, societe 278, societe 280)
fait : Ouvre la fenêtre du rythme de la CA3, qui l’enregistre avec sa date d’effet, avec la double authentification, même sur un appareil de confiance.
tables : regimes_tva_societe, enregistrements_fiscaux, tetes_registre_fiscal, traces_evenements
champs : select: Régime de TVA * Obligatoire avant toute vente, facture, avoir, encaissement ou d ; select: Rythme de la CA3 Depuis le 01/01/2027 · À venir : mensuel le 01/01/2028 ; case: Option pour les débits ; select: Mois de fin d’exercice * Verrouillé depuis la première vente de l’un de vos étab ; case: La société est membre d’un assujetti unique (groupe TVA, art. 256 C du CGI) ; select: Rythme de la CA3 Depuis le 01/01/2027 ; select: Mois de fin d’exercice * L’exercice d’une entreprise individuelle au régime micr

## « Confirmer la date » (societe 275, societe 278, societe 280)
fait : Confirme le mois de fin d’exercice, avec la double authentification, même sur un appareil de confiance.
tables : societes, enregistrements_fiscaux, tetes_registre_fiscal, traces_evenements, exercices
champs : select: Régime de TVA * Obligatoire avant toute vente, facture, avoir, encaissement ou d ; select: Rythme de la CA3 Depuis le 01/01/2027 · À venir : mensuel le 01/01/2028 ; case: Option pour les débits ; select: Mois de fin d’exercice * Verrouillé depuis la première vente de l’un de vos étab ; case: La société est membre d’un assujetti unique (groupe TVA, art. 256 C du CGI) ; select: Rythme de la CA3 Depuis le 01/01/2027 ; select: Mois de fin d’exercice * L’exercice d’une entreprise individuelle au régime micr


=== COLONNES DES TABLES ===
abonnements : abonnement d'une société, de sa validation à sa fin ; une réactivation en ouvre un autre ; celui d'un cabinet n'a ni prix ni moyen de paiement et porte ses fact
  formulaire : fin_prevue_au
  conditions_version [texte, obligatoire] version des conditions générales acceptées, dont la partie « Abonnement »
  debut_le [instant, obligatoire] validation de la société, ou réactivation
  statut [liste(en_cours, resilie, resolu, revoque, fin_du_service)] en cours, ou fini : résilié par la société, résolu pour impayé, révoqué avec la société, ou arrêté par l'édite
  fin_prevue_au [jour] dernier jour demandé, par le propriétaire ou par le préavis de l'éditeur ; vidé quand la demande s'annule
  fin_demandee_le [instant] instant de cette demande
  fin_demandee_par_id [→ users] propriétaire qui résilie ; vide pour le préavis de l'éditeur
  fin_le [instant] fin de l'abonnement : la fin de son dernier jour dans tous les territoires de ses établissements, la résolutio
  autre_plateforme_le [instant] instant où l'annuaire montre une autre plateforme agréée ; la réception des factures, qui continue au plus un 
  alerte_factures [liste(quatre_vingts, atteint, depasse)] dernier seuil du nombre de factures annoncé : 80 %, nombre atteint, première facture au-delà ; chacun s'annonc
  alerte_factures_du [jour] premier jour du mois, ou de l'année payée, où ce seuil a été annoncé

adresses_reception_pdp : une adresse de l'annuaire de la facture électronique qui mène à un établissement : son adresse SIREN_SIRET ou un de ses codes de routage.
  formulaire : code_routage
  connexion_id [→ connexions_pdp, obligatoire] connexion qui l'inscrit
  siret [texte, obligatoire] SIRET de l'établissement à l'inscription
  code_routage [texte] code de routage ; vide pour l'adresse SIREN_SIRET
  statut [liste(demandee, active, retiree)] en cours, inscrite ou retirée
  active_le [instant] inscription à l'annuaire
  retiree_le [instant] retrait
  retrait_cause [liste(cession, siret_ferme, changement_siret, code_retire, deconnexion)] cause du retrait

affectations : l'accès d'un compte à un établissement, ou à tous (établissement vide), avec le rôle d'un compte de membre ; ses cases sont dans autorisations_affectations.
  formulaire : role
  user_id [→ users, obligatoire] compte affecté
  role [liste(responsable, vendeur, observateur)] rôle d'un compte de membre ; vide pour un administrateur ou un membre d'un cabinet
  nomme_par_id [→ users] auteur de la nomination d'un responsable : le propriétaire, ou un administrateur autorisé
  nomme_le [instant] instant de cette nomination
  avant_la_nomination [json] rôle et cases d'avant, tant que le propriétaire peut annuler la nomination faite par un administrateur ; vidé 

annuites_amortissement : la dotation aux amortissements d'une immobilisation pour un exercice, proposée par PILIQI, puis validée ou corrigée.
  formulaire : dotation
  immobilisation_id [→ immobilisations, obligatoire] fiche amortie
  exercice_id [→ exercices, obligatoire] exercice de la dotation
  jours [petit, obligatoire] jours amortis dans l'exercice, sur une année de 360 jours
  dotation [centimes, obligatoire] dotation de l'exercice, linéaire ; le cumul et la valeur nette s'additionnent à la lecture
  ecriture_id [→ ecritures] écriture d'inventaire validée ; vide tant que la dotation est proposée
  validee_par_nom [texte] nom de qui l'a validée, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société »

appareils_de_confiance : un appareil personnel où un compte ne redonne pas le code de sa double authentification pendant trente jours.
  formulaire : aucune
  user_id [→ users, obligatoire] compte qui a coché la case sur cet appareil
  appareil [texte, obligatoire] nom de l'appareil (navigateur et système), montré dans le profil
  jeton_hache [texte, obligatoire] secret : empreinte SHA-256 du témoin gardé par le navigateur, comparée en temps constant, sans unicité
  expire_le [instant, obligatoire] fin, trente jours après la case cochée

archives_fiscales : l'archive signée d'un exercice clos de la caisse.
  formulaire : aucune
  cloture_periode_id [→ clotures_periodes, obligatoire] clôture de l'exercice qu'elle archive
  format [texte, obligatoire] format de l'archive et sa version
  chemin [texte, obligatoire] clé du fichier dans le stockage
  taille [grand(1,9223372036854775807), obligatoire] octets
  empreinte [texte, obligatoire] SHA-256 du fichier
  signature [texte, obligatoire] signature de l'empreinte
  algorithme [texte, obligatoire] algorithme de la signature
  cle_id [texte, obligatoire] nom de la clé de signature, gardée hors de la base
  version_module [texte, obligatoire] version du module de caisse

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

autorisations_cabinet : une ligne par case ou par partage que la société accorde à son comptable, cabinet lié ou expert-comptable déclaré ; décocher supprime la ligne.
  formulaire : autorisation
  sorte [liste(cabinet, partage), obligatoire] une des huit cases, ou un partage du dossier
  autorisation [texte, obligatoire] clé de la case ou du partage dans le référentiel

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

clotures_periodes : la clôture d'un mois ou d'un exercice de l'établissement, somme de ses clôtures du jour ; son détail par rubrique, par taux et par mode est dans `lignes_cloture
  formulaire : aucune
  nature [liste(mois, exercice), obligatoire] clôture d'un mois ou d'un exercice
  numero [texte, obligatoire] numéro de la série « CLM » ou « CLE », de l'année de la fin de la période
  periode_debut [jour, obligatoire] premier jour, au calendrier de l'établissement
  periode_fin [jour, obligatoire] dernier jour ; avant la fin du mois ou de l'exercice pour une fin anticipée
  fin_anticipee [liste(cessation, cession, resiliation, exercice_raccourci)] ce qui a fini la période avant son terme
  premiere_cloture_id [→ clotures_caisse, obligatoire] première clôture du jour qu'elle additionne
  derniere_cloture_id [→ clotures_caisse, obligatoire] dernière
  nombre_jours [petit, obligatoire] clôtures du jour qu'elle additionne
  cloturee_le [instant, obligatoire] instant de la clôture
  nombre_ventes [entier] ventes aux particuliers comptées, celles des seules lignes sur la marge comprises : nombre de la ligne « vente
  nombre_avoirs [entier] avoirs de particuliers comptés : nombre de la ligne « avoirs » sans taux
  net_ht [centimes] net des particuliers, HT : lignes « ventes » et « acomptes_biens », moins « avoirs »
  net_tva [centimes] sa TVA, ou sa TGCA à Saint-Martin
  net_ttc [centimes] son TTC
  encaisse [centimes] encaissé, contre-passations déduites : lignes « encaissements » de tous les modes
  gt_ventes [centimes] grand total perpétuel des ventes TTC de tout client après le dernier document compté : lignes « ventes », « ma
  gt_ventes_absolu [centimes] le même, avoirs comptés en plus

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

codes_de_secours : un des dix codes à usage unique qui remplacent l'application d'authentification d'un compte.
  formulaire : aucune
  user_id [→ users, obligatoire] compte du code
  rang [petit, obligatoire] rang du code dans son lot de dix
  code_hache [texte, obligatoire] secret : empreinte argon2id du code, avec son propre sel
  en_service [booléen] le lot sert après « Terminer » ; jusque-là, le lot d'avant reste en service
  utilise_le [instant] usage du code, qui ne sert qu'une fois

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

comptes_paiement_en_ligne : compte Stripe que la société connecte à PILIQI ; celui de la société, dont se servent ses établissements, ou celui d'un seul établissement quand la ligne en por
  formulaire : aucune
  identifiant_stripe [texte, obligatoire] identifiant du compte chez Stripe (`acct_…`), jamais montré dans un établissement ; aucune clé, aucun jeton ni
  nom_lu [texte] nom du titulaire lu chez Stripe à la connexion ; vide quand Stripe n'en donne aucun
  statut [liste(a_confirmer, a_completer, connecte, a_reconnecter, en_erreur, coupe, debranche, abandonne)] état du compte ; seul « connecte » ouvre un lien ou un passage
  statut_le [instant, obligatoire] instant du dernier changement d'état
  statut_avant [liste(a_completer, connecte, a_reconnecter, en_erreur, coupe, debranche, abandonne)] état d'avant une reconnexion qui attend sa confirmation, rendu au compte si elle est abandonnée
  confirmer_avant [instant] fin des trente minutes laissées pour confirmer ; vide hors de l'état « à confirmer »
  confirme_le [instant] dernière confirmation, par le propriétaire, que le compte est celui de la société
  coupe_le [instant] coupure du compte, départ des quinze mois où ses paiements passés se suivent encore

comptes_paiement_impots : les comptes bancaires de la société que la DGFiP prélève pour la TVA d'une déclaration télétransmise, trois au plus en service ; un changement crée un autre com
  formulaire : titulaire, bic
  rang [petit, obligatoire] place du compte parmi les trois en service, reprise par celui qui le remplace
  titulaire [texte, obligatoire] titulaire du compte
  iban_chiffre [texte, obligatoire] IBAN chiffré par la clé de l'application, lu en entier par la seule tâche du partenaire EDI
  iban_fin [texte, obligatoire] quatre derniers caractères de l'IBAN, seuls montrés
  iban_empreinte [texte, obligatoire] empreinte de l'IBAN par une clé propre à la société, qui sert seule à le comparer
  bic [texte, obligatoire] BIC
  enregistre_par_id [→ users, obligatoire] propriétaire qui l'a enregistré
  retire_le [instant] retrait ou remplacement ; vide : le compte est en service
  retire_par_id [→ users] propriétaire qui l'a retiré ou remplacé

cycles_revision : le réglage des cycles de révision du cabinet, une ligne par cycle et par version ; chaque changement réécrit tous les cycles dans une version de plus, que suit 
  formulaire : nom, rang, racines, diligences, actif
  version [entier, obligatoire] version du réglage entier ; la plus haute est en vigueur
  code [texte, obligatoire] repère du cycle, le même d'une version à l'autre : celui de PILIQI, ou donné à un cycle que le cabinet crée
  nom [texte, obligatoire] nom du cycle
  rang [petit, obligatoire] rang dans la révision
  racines [liste de texte] débuts des numéros de compte du cycle ; un compte va au cycle de sa plus longue racine
  diligences [liste de texte] programme de travail, dans son ordre
  actif [booléen] un cycle désactivé ne se propose plus
  regle_par_id [→ users] propriétaire du cabinet ; vide pour la première version, reprise du réglage de PILIQI
  regle_par_nom [texte] son nom à cet instant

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

documents_remis : la copie, dans la société, d'une plaquette, d'une attestation ou d'une lettre de mission signée que son cabinet lié lui remet ; une tâche de PILIQI l'écrit dans
  formulaire : aucune
  cabinet_id [→ societes, obligatoire] cabinet du lien ; l'expert-comptable déclaré n'a pas de livrable
  nature [liste(plaquette, attestation, lettre_mission), obligatoire] livrable remis
  exercice_id [→ exercices] exercice de la plaquette ou de l'attestation
  source_uuid [uuid, obligatoire] livrable ou lettre dans le cabinet, sans clé vers lui
  nom_fichier [texte, obligatoire] nom du PDF
  taille [grand(1,99999999999), obligatoire] octets
  empreinte [texte, obligatoire] empreinte SHA-256 du PDF
  chemin [texte, obligatoire] clé du PDF dans le stockage de la société
  compte_dans_la_place [booléen, obligatoire] compte dans la place des documents : fichier déposé par le cabinet, jamais un PDF fait par PILIQI
  remis_le [instant, obligatoire] « Remettre au client », ou signature des deux côtés
  remis_par_cabinet_id [grand, obligatoire] chef de mission ou signataire qui remet, compte du cabinet
  remis_par_nom [texte, obligatoire] son nom à cet instant, suivi de son cabinet
  remplace_id [→ documents_remis] livrable remis que celui-ci remplace, qui reste lisible
  ouvert_le [instant] première ouverture par un compte de la société, lue par l'équipe du dossier

dossiers_cabinet : le dossier d'un client dans son cabinet, un par SIREN, né dans la transaction du lien et gardé après sa fin.
  formulaire : etablissement_facturation_id
  siren [texte, obligatoire] SIREN du client ; tant que le dossier est lié, il suit celui de la société
  denomination [texte, obligatoire] dénomination du client à la naissance du lien, relue avec son identité légale
  denomination_cle [clé(denomination), obligatoire] dénomination sans casse ni accents
  etat [liste(lie, lien_termine)] lié, ou au lien terminé
  lien_id [→ liens_cabinet, obligatoire] lien du dossier, ou son dernier lien
  client_societe_id [→ societes, obligatoire] société cliente de ce lien
  etablissement_facturation_id [→ etablissements, obligatoire] établissement du cabinet où se font la fiche client et les factures d'honoraires
  a_regler [centimes] provisions et crédits qui restent à régler depuis la fin du lien ; dossier lié : parts rendues notées qui atte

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

etablissements_cabinet : une ligne par établissement que la société ouvre à son comptable, quand elle n'ouvre pas tous les établissements, présents et futurs.
  formulaire : aucune
  

etablissements_facturation_dossier : l'historique des établissements de facturation d'un dossier et de sa fiche client dans chacun, par lequel l'onglet « Mission » trouve toutes ses factures d'hono
  formulaire : aucune
  dossier_id [→ dossiers_cabinet, obligatoire] dossier
  etablissement_facturation_id [→ etablissements, obligatoire] établissement du cabinet où se font les factures du dossier depuis cette ligne
  client_id [grand, obligatoire] fiche client du dossier dans cet établissement
  choisi_par_id [→ users, obligatoire] qui a créé la fiche, ou changé l'établissement
  choisi_par_nom [texte, obligatoire] son nom à cet instant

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

factures_editeur : chaque facture et chaque avoir que PILIQI émet à une société : premier mois ou année payés en s'abonnant, abonnement du mois ou de l'année, hausse en cours d'an
  formulaire : aucune
  abonnement_id [→ abonnements] abonnement qu'elle facture ; pour les commissions, le dernier de la société ; vide pour le premier paiement, o
  sorte [liste(premier_mois, mois, annee, hausse, au_dela, commissions, commissions_complement, avoir, avoir_commission, obligatoire] premier mois payé en s'abonnant, abonnement du mois, de l'année payée d'avance, hausse en cours d'année, factu
  facture_corrigee_id [→ factures_editeur] facture que corrige un avoir
  suspension_id [→ suspensions_societe] suspension sans faute dont un avoir rend les jours payés à l'année
  numero [texte, obligatoire] code de la série de la société, tiret, numéro d'au moins six chiffres
  emise_le [jour, obligatoire] jour de l'émission, au calendrier de Paris
  du [jour] premier jour de la période facturée ; vide pour un avoir, qui a celle de sa facture, et pour le premier paieme
  au [jour] dernier jour de cette période
  client_denomination [texte, obligatoire] dénomination de la société à l'émission
  client_siren [texte, obligatoire] son SIREN
  client_adresse [texte, obligatoire] voie de son siège
  client_complement_adresse [texte] complément de cette adresse
  client_code_postal [texte, obligatoire] code postal du siège
  client_ville [texte, obligatoire] ville du siège
  client_numero_tva [texte] son numéro de TVA intracommunautaire
  total_ht [centimes, obligatoire] somme des HT de ses lignes, négative pour un avoir
  total_tva [centimes, obligatoire] somme des TVA de ses lignes
  total_ttc [calculé centimes : `total_ht + total_tva`, obligatoire] TTC ; pour les commissions, ce que Stripe a retenu
  echeance_le [jour] échéance d'une facture, jour du prélèvement ou du débit ; pour les commissions, jour de la dernière retenue ; 
  moyen_paiement_id [→ moyens_paiement_abonnement] moyen actif à l'émission, imprimé masqué ; vide : la société règle par virement ou par « Régler maintenant »
  envoyee_le [instant] envoi de l'e-mail qui porte la facture et vaut notification du prélèvement
  reste_du [centimes, obligatoire] reste à payer d'une facture, négatif de l'excédent encore à imputer ou à rembourser quand un paiement confirmé
  debits_demandes [petit] débits demandés au prestataire : un à l'échéance, un second sept jours après pour une carte refusée
  debit_refuse_le [instant] refus du dernier débit demandé, dit par la notification signée
  pdf_chemin [texte] PDF dans le stockage de l'éditeur, fait à l'émission
  pdf_empreinte [texte] empreinte SHA-256 de ce PDF
  transmission [liste(a_deposer, deposee, rejetee, pdf_seul)] dépôt sur la plateforme agréée de l'éditeur ; PDF seul pour une société sans établissement dans un territoire 
  reference_plateforme [texte] référence du dépôt
  deposee_le [instant] instant du dépôt
  statut_plateforme [texte] dernier statut reçu de la plateforme
  statut_plateforme_le [instant] instant de ce statut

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

fournisseurs : fiche d'un fournisseur de la société, proposée dans chacun de ses établissements, avec son contact.
  formulaire : nom, pays, territoire_hors_union, siren, siret, numero_tva, identifiant_etranger, adresse, complement_adresse, code_postal, ville, telephone, email, contact_nom, contact_fonction
  nom [texte, obligatoire] nom ou dénomination
  nom_cle [clé(nom), obligatoire] nom sans casse ni accents
  pays [texte] code du pays ou du territoire ; la métropole et l'outre-mer (FR, GP, MQ, GF, RE, YT, MF, BL, PM) sont établis 
  territoire_hors_union [liste(canaries, ceuta, melilla, aland, athos, heligoland, busingen, livigno, campione)] territoire hors de l'Union pour la TVA, dans un pays de l'Union
  siren [texte] SIREN, exigé pour un fournisseur établi en France
  siret [texte] SIRET, facultatif
  numero_tva [texte] n° de TVA intracommunautaire, sans séparateurs
  identifiant_etranger [texte] autre identifiant d'un fournisseur établi hors de France
  adresse [texte] adresse
  complement_adresse [texte] complément de l'adresse
  code_postal [texte] code postal
  ville [texte] ville
  telephone [texte] téléphone
  email [texte] adresse e-mail
  email_cle [clé(email)] adresse e-mail sans casse
  contact_nom [texte] nom du contact
  contact_nom_cle [clé(contact_nom)] nom du contact sans casse ni accents
  contact_fonction [texte] fonction du contact
  cree_par_id [→ users, obligatoire] compte qui a créé la fiche ou l'a importée
  cree_par_nom [texte, obligatoire] son nom à cet instant
  cree_dans_etablissement_id [→ etablissements] établissement de la création ; vide : l'espace de la société ; jamais montré dans un établissement
  modifie_le [instant] dernière modification
  modifie_par_id [→ users] compte de cette modification
  modifie_par_nom [texte] son nom à cet instant
  modifie_dans_etablissement_id [→ etablissements] établissement de cette modification ; vide : l'espace de la société
  archive_le [instant] archivage : il n'est plus proposé ni montré dans aucun établissement, et se restaure

honoraires_a_facturer : une ligne d'« Honoraires à facturer » : ce qu'une lettre signée des deux côtés permet de facturer pour une période, ou ce qu'« Ajouter des honoraires » y met ; 
  formulaire : mission_id, nature, periode_du, periode_au, objet, montant_ht, piece_dossier_id, motif
  dossier_id [→ dossiers_cabinet, obligatoire] dossier
  lettre_mission_id [→ lettres_mission, obligatoire] lettre signée des deux côtés qui la fonde
  mission_id [→ missions_dossier] mission de cette lettre ; vide : toutes ses missions
  nature [liste(forfait, provision, temps, travail_en_plus, resultat), obligatoire] nature de l'honoraire, dite par la ligne de la facture
  periode_du [jour, obligatoire] premier jour de la période facturée ; date d'une provision ou d'un travail
  periode_au [jour, obligatoire] dernier jour
  objet [texte] travail en plus, ou résultat obtenu
  taux_horaire [centimes] temps passé : taux de la lettre
  minutes [entier] temps passé : minutes confirmées, lues dans les saisies de la période ; vide « À préciser »
  montant_ht [centimes] montant hors taxe ; vide « À préciser »
  etat [liste(a_emettre, a_preciser, mise_de_cote, emise, close)] à émettre, « À préciser » pour un temps passé, « Mises de côté », émise, ou « Close » à la fin du lien
  motif [texte] motif de « Mettre de côté »
  piece_dossier_id [→ pieces_dossier] accord écrit du client, avec sa date, pour un travail en plus ou un résultat
  ajoutee_par_id [→ users] qui l'a saisie par « Ajouter des honoraires » ; vide : proposée par PILIQI
  ajoutee_par_nom [texte] son nom à cet instant

honoraires_dossier : un honoraire que fixe une lettre de mission, hors taxe : forfait de chaque période, provision, temps passé, travail en plus ou honoraire lié à un résultat.
  formulaire : nature, mission_id, montant_ht, taux_horaire, periodicite, facturation, conditions
  dossier_id [→ dossiers_cabinet, obligatoire] dossier
  lettre_mission_id [→ lettres_mission, obligatoire] lettre qui le porte
  mission_id [→ missions_dossier] mission de cette lettre ; vide : toutes ses missions
  nature [liste(forfait, provision, temps, travail_en_plus, resultat), obligatoire] nature de l'honoraire
  montant_ht [centimes] montant hors taxe de chaque période du forfait, ou de la provision
  taux_horaire [centimes] taux horaire hors taxe
  periodicite [liste(mois, trimestre, annee)] période du forfait, ou du temps à facturer
  facturation [liste(debut, fin)] forfait facturé au début ou à la fin de chaque période
  conditions [texte] ce qui se convient pour un travail en plus, ou le résultat fixé d'avance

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

invitations_cabinet : une invitation d'un cabinet à une entreprise, ou une demande de lien entre un cabinet et une société, dans un sens ou dans l'autre ; la société y lit, y envoie,
  formulaire : siren, email, etablissement_facturation_id, etablissements
  sens [liste(invitation, demande_du_cabinet, demande_de_la_societe), obligatoire] invitation d'un SIREN qu'aucune société n'a pris, demande du cabinet à une société inscrite, ou demande d'une 
  siren [texte, obligatoire] SIREN invité, ou celui de la société qui demande
  client_societe_id [→ societes] société qui a pris ce SIREN ; vide tant que l'invitation n'est pas acceptée
  email [texte] adresse où part le lien ; vide pour une demande de la société
  jeton_hache [texte] secret : empreinte SHA-256 du jeton du lien, sans unicité
  etablissement_facturation_id [→ etablissements] établissement du cabinet du futur dossier ; pour une demande de la société, le propriétaire du cabinet le choi
  etablissements [json] invitation : établissements choisis au répertoire Sirene, sous les seules clés siret, code_activite et activit
  etat [liste(ouverte, en_attente, acceptee, refusee, expiree, retiree, close, non_activee)] « En attente » : acceptée par une société sans « Votre comptable » ; « Close » : rendue caduque par PILIQI ; «
  expire_le [instant] 7 × 24 heures après l'envoi ; vide « En attente »
  finie_le [instant] acceptation, refus, retrait, expiration ou autre fin
  auteur_id [→ users] propriétaire du cabinet qui l'a envoyée
  auteur_client_id [grand] propriétaire de la société qui a fait la demande
  auteur_nom [texte, obligatoire] nom de l'auteur à cet instant

lettres_mission : une lettre de mission d'un dossier, une ligne par version, que le signataire signe d'abord, puis le propriétaire du client ; la société la lit et la signe par l
  formulaire : modele_id, droits_obligations, deontologie, mandat, duree, honoraires, conditions_generales, confrere, mandat_paiement, mediateur, prend_effet_le, duree_mois, tacite_reconduction, budget_minutes
  dossier_id [→ dossiers_cabinet, obligatoire] dossier
  lien_id [→ liens_cabinet, obligatoire] lien sous lequel elle se signe ; un nouveau lien demande une nouvelle lettre
  client_societe_id [→ societes, obligatoire] société cliente de ce lien
  version [entier, obligatoire] rang de la lettre dans le dossier
  modele_id [→ modeles_lettre_mission, obligatoire] version du modèle dont viennent ses textes
  droits_obligations [texte] droits et obligations de chacun, pièces à fournir et délais ; une rubrique vide se signale et empêche la signa
  deontologie [texte] renvoi au code de déontologie et aux normes de l'Ordre
  mandat [texte] étendue du mandat, déclarations déposées hors de PILIQI comprises
  duree [texte] durée et renouvellement
  honoraires [texte] conditions des honoraires, dont les montants sont dans `honoraires_dossier`
  conditions_generales [texte] conditions générales
  confrere [liste(informe, aucun_autre)] case de l'article 163 : l'autre expert-comptable est informé, ou il n'y en avait pas
  partenaire_edi [texte] partenaire EDI que nomme le mandat de télétransmettre les CA3 avec leur télérèglement ; vide : la lettre ne po
  mandat_paiement [booléen] mandat spécial de payer des cotisations ou un impôt au nom du client
  mediateur [texte] médiateur de la consommation du cabinet, pour un client particulier
  prend_effet_le [jour] premier jour de la mission, d'où partent les périodes des honoraires
  duree_mois [petit] durée, en mois
  tacite_reconduction [booléen] elle se renouvelle sans nouvelle lettre
  budget_minutes [entier] budget de temps d'un exercice, toutes missions réunies
  preparee_par_id [→ users, obligatoire] chef de mission ou signataire qui l'a préparée
  preparee_par_nom [texte, obligatoire] son nom à cet instant
  signee_cabinet_le [instant] signature du cabinet ; ses textes ne changent plus
  signataire_id [→ users] signataire du dossier
  signataire_nom [texte] son nom à cet instant
  signataire_qualite [liste(expert_comptable_inscrit, salarie_autorise)] sa qualité vérifiée
  signataire_numero_ordre [texte] son n° d'inscription au tableau de l'Ordre
  signataire_conseil_regional [texte] son conseil régional
  cabinet_denomination [texte] dénomination du cabinet à sa signature
  cabinet_siren [texte] son SIREN
  cabinet_adresse [texte] adresse de son siège
  cabinet_numero_ordre [texte] son n° d'inscription
  cabinet_conseil_regional [texte] circonscription du tableau de l'Ordre que dit sa mention
  client_denomination [texte] dénomination du client à la signature du cabinet
  client_siren [texte] son SIREN
  client_adresse [texte] adresse de son siège
  envoyee_le [instant] envoyée au client, qui peut alors la lire et la signer
  signee_client_le [instant] signature du client
  signee_par_client_id [grand] propriétaire de la société cliente
  signee_par_client_nom [texte] nom qu'il a tapé
  signee_par_client_qualite [texte] qualité qu'il a tapée : président, gérant…
  pdf_chemin [texte] PDF signé des deux côtés, clé tirée au hasard dans l'espace du cabinet
  pdf_empreinte [texte] empreinte SHA-256 de ce PDF
  remplacee_le [instant] « Remplacée » par la version suivante ; elle reste lisible

liens_cabinet : le lien d'une société avec son cabinet, ou sa déclaration d'un expert-comptable sans cabinet dans PILIQI ; au rattachement, la même ligne passe de la déclaratio
  formulaire : siren_declare, tous_les_etablissements, membres_ouverts
  cabinet_id [→ societes] société du cabinet lié ; vide pour une déclaration
  origine [liste(invitation, demande_du_cabinet, demande_de_la_societe, declaration), obligatoire] d'où naît la ligne ; une déclaration rattachée garde la sienne
  siren_declare [texte] SIREN du cabinet déclaré par la société, sans unicité hors d'elle
  denomination_declaree [texte] dénomination lue au répertoire Sirene le jour de la déclaration ; vide quand il ne la diffuse pas
  etat [liste(declare, actif, termine), obligatoire] déclaration en cours, lien actif, ou lien ou déclaration terminé
  actif_le [instant] naissance du lien, ou rattachement de la déclaration
  tous_les_etablissements [booléen] « Tous les établissements, présents et futurs » ; sinon, la sélection de `etablissements_cabinet`
  comptable_id [→ users] comptable de la déclaration, un seul à la fois, compte de la société
  membres_ouverts [petit] nombre de comptes que le propriétaire ouvre aux membres du comptable déclaré, qui n'y compte pas lui-même
  compte_demande_le [instant] « Demander un compte » du comptable déclaré, qui attend la réponse du propriétaire
  termine_le [instant] fin du lien ou de la déclaration
  fin_du_cote [liste(client, cabinet, sans_initiative)] du côté de qui la fin s'est décidée, seule part de sa cause que les deux sociétés lisent ; ni le refus de la m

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

lignes_facture_editeur : lignes d'une facture ou d'un avoir de PILIQI, calculées une seule fois ; la TVA d'un taux est la somme de celles de ses lignes.
  formulaire : aucune
  facture_editeur_id [→ factures_editeur, obligatoire] facture ou avoir de la ligne
  rang [entier, obligatoire] place de la ligne
  objet [liste(forfait, fonction, plafond, etablissement, comptes, factures_en_plus, factures_au_dela, remise_annee, co, obligatoire] ce que la ligne facture ; le plafond et la remise de l'année se déduisent
  fonction [liste(tva_en_temps_reel, charges, chiffres_cles, tresorerie, stockage, devis_en_ligne, comptabilite, votre_com] fonction d'une ligne « fonction »
  etablissement_nom [texte] nom, à l'émission, de l'établissement en plus, ou de l'établissement compris pour le forfait
  etablissement_code [texte] son code à l'émission
  commission_id [→ commissions_paiement_en_ligne] commission de la ligne, qui en garde la date, l'établissement, la référence du paiement et la somme retenue
  du [jour] premier jour compté
  au [jour] dernier jour compté
  jours_comptes [entier] jours comptés ; pour les comptes, les jours de tous les comptes en plus
  jours_periode [petit] jours du mois, ou de l'année payée
  quantite [entier] nombre de comptes ou de factures ; un pour toute autre ligne
  prix_unitaire_ht [grand(0,999999999990000), obligatoire] prix unitaire HT en millionièmes d'euro, sans signe ; pour une commission, la somme retenue ÷ (1 + taux)
  montant_ht [centimes, obligatoire] HT de la ligne, arrondi une fois ; négatif pour le plafond et la remise, et de signe opposé sur un avoir ; pou
  territoire [liste(metropole, corse, guadeloupe, martinique, reunion, guyane, mayotte, saint_martin, saint_barthelemy, sain, obligatoire] territoire de l'établissement en plus ou de celui du paiement ; du siège pour toute autre ligne
  taux [taux(0,2000), obligatoire] taux de TVA de ce territoire
  montant_tva [centimes, obligatoire] TVA de la ligne, arrondie une fois ; pour une commission, la somme retenue, ou remboursée, moins son HT, de so
  mention_sans_tva [texte] mention imprimée d'une ligne sans TVA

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

messages : un message d'un fil, écrit par la société, par son comptable ou par PILIQI ; ses pièces jointes sont dans `pieces_deposees`.
  formulaire : texte
  fil_id [→ fils_messages, obligatoire] fil du message
  origine [liste(compte, piliqi)] écrit par un compte, ou par PILIQI pour signaler un réglage fiscal
  texte [texte, obligatoire] texte du message
  auteur_nom [texte] nom de l'auteur à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société » ; vide 

missions_dossier : une mission d'une lettre de mission, une ligne par type, avec ses textes copiés du modèle.
  formulaire : type, contenu, pieces_et_delais, taches_cabinet, taches_client, presentation_objectif, presentation_responsabilites, presentation_deontologie, presentation_irregularites, presentation_limites, presentation_entite, presentation_referentiel, presentation_conclusion, clauses_rgpd
  dossier_id [→ dossiers_cabinet, obligatoire] dossier
  lettre_mission_id [→ lettres_mission, obligatoire] lettre qui la porte
  type [liste(tenue, presentation_comptes, declarations_fiscales, paie_dsn, juridique, conseil), obligatoire] type de la mission ; il réunit une même mission d'une version à l'autre dans la rentabilité
  contenu [texte] ce qu'elle comprend ; une rubrique vide de son type se signale et empêche la signature de la lettre
  pieces_et_delais [texte] pièces à fournir et leurs délais
  taches_cabinet [texte] tâches du cabinet, une par ligne
  taches_client [texte] tâches du client, une par ligne
  presentation_objectif [texte] présentation des comptes : nature et objectif, ni audit ni examen limité
  presentation_responsabilites [texte] responsabilités de chacun
  presentation_deontologie [texte] renvoi au code de déontologie et à la norme
  presentation_irregularites [texte] la mission ne vise pas à déceler les erreurs, actes illégaux ou autres irrégularités
  presentation_limites [texte] ce que ses diligences ne comprennent pas
  presentation_entite [texte] l'entité répond des informations fournies
  presentation_referentiel [texte] référentiel comptable
  presentation_conclusion [texte] conclusion par une attestation
  clauses_rgpd [texte] paie : clauses de l'article 28 du RGPD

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

moyens_paiement_abonnement : mandat de prélèvement ou carte que le propriétaire enregistre sur la page du prestataire pour payer les factures de PILIQI ; ni IBAN ni numéro de carte ne se ga
  formulaire : aucune
  nature [liste(mandat_sepa, carte)] mandat de prélèvement SEPA ou carte ; vide tant que la société n'a pas fini sur la page du prestataire
  reference_prestataire [texte] référence du moyen chez le prestataire, reçue par sa notification signée
  rum [texte] référence unique du mandat
  quatre_derniers [texte] quatre derniers caractères de l'IBAN ou de la carte, seule partie montrée
  expiration_mois [jour] premier jour du mois d'expiration d'une carte
  statut [liste(en_attente, actif, expire, refuse, revoque, caduc, retire)] état ; seul un moyen actif paie ; actif dans une société qui n'a pas encore pris son SIREN, il dit un premier 
  statut_le [instant, obligatoire] instant du dernier changement d'état
  ajoute_par_id [→ users, obligatoire] propriétaire qui l'ajoute
  retire_par_id [→ users] propriétaire qui le retire ou le remplace

notifications : une notification d'un compte, montrée par sa cloche et en carte dans l'espace où elle se lit.
  formulaire : aucune
  type [texte, obligatoire] sorte de notification, qui donne son icône, son titre, son texte et ses boutons
  notifiable_type [liste(utilisateur)] sorte de destinataire, toujours un compte
  notifiable_id [→ users, obligatoire] compte destinataire, de la même société
  data [json, obligatoire] clés permises : cible, compte et etablissement, chacune l'uuid d'une ligne, et valeurs, les nombres et les dat
  read_at [instant] lecture, par le bouton de sa carte ou en l'ouvrant dans la cloche

operateurs_editeur : le compte d'une personne qui agit pour l'éditeur, à part des comptes des sociétés ; avant tout opérateur de session (connexion, lien d'une invitation, commande 
  formulaire : nom, email, role, password
  identifiant [texte, obligatoire] identifiant de connexion, unique parmi les opérateurs seulement, jamais montré à une société
  nom [texte] nom de la personne, vidé dix ans après la désactivation
  email [texte] adresse de l'invitation et des alertes ; elle ne sert jamais à se connecter
  role [liste(operateur, administrateur, approbation)] opérateur, administrateur de l'éditeur, ou compte limité à l'approbation des gestes à deux
  statut [liste(invite, actif, suspendu, desactive)] invité ; actif ; suspendu, faute de revue à temps ; désactivé, pour de bon
  remplace_id [→ operateurs_editeur] compte dont le second facteur est perdu et que celui-ci remplace ; il se désactive quand celui-ci est accepté
  invitation_hachee [texte] secret : empreinte SHA-256 du lien de l'invitation, comparée en temps constant
  invitation_expire_le [instant] fin de ce lien, 24 heures après son envoi
  password [texte] secret : empreinte argon2id du mot de passe ; vide avant l'acceptation et après la désactivation
  mot_de_passe_choisi_le [instant] dernier choix d'un mot de passe, qui se change chaque année
  mot_de_passe_a_changer [booléen] mot de passe soupçonné : la personne en choisit un autre à sa connexion suivante
  double_auth_secret [texte] secret : secret de l'application d'authentification, chiffré
  double_auth_dernier_pas [grand] dernier pas de 30 secondes accepté : un code ne sert qu'une fois
  engagement_accepte_le [instant] acceptation de l'engagement de confidentialité et de l'avis de journalisation
  derniere_connexion_le [instant] dernière connexion ; 90 jours sans connexion désactivent le compte
  revu_le [instant] dernière revue du compte par un administrateur de l'éditeur, chaque trimestre
  desactive_le [instant] instant de la désactivation

operations_juridiques : une décision des associés d'un client que le cabinet programme, avec sa date et sa forme prévues ; la décision signée est une ligne de la société.
  formulaire : nature, exercice_clos_le, objet, forme, prevue_le
  dossier_id [→ dossiers_cabinet, obligatoire] dossier
  nature [liste(approbation_comptes, autre), obligatoire] approbation des comptes, ou autre décision
  exercice_clos_le [jour] date de clôture de l'exercice à approuver, qui le désigne chez le client
  objet [texte] objet d'une autre décision
  forme [liste(assemblee, consultation_ecrite, acte_unanime, associe_unique), obligatoire] assemblée, consultation écrite, acte signé de tous les associés, ou décision de l'associé unique
  prevue_le [jour, obligatoire] date prévue de la décision
  programmee_par_id [→ users, obligatoire] juriste ou signataire qui l'a programmée
  programmee_par_nom [texte, obligatoire] son nom à cet instant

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

paiements_factures_editeur : chaque mouvement d'une facture ou d'un avoir de PILIQI : paiement, retour d'un paiement, crédit d'un avoir, ou excédent d'une facture payée en trop, imputé ou r
  formulaire : montant, jour, reference
  facture_editeur_id [→ factures_editeur, obligatoire] facture payée, ou avoir ou facture payée en trop dont le crédit est remboursé
  sorte [liste(paiement, retour, imputation, remboursement), obligatoire] paiement reçu, retour de ce paiement, crédit d'une autre pièce imputé sur cette facture, ou crédit de celle-ci
  moyen [liste(prelevement_sepa, carte, virement, retenue_stripe)] moyen du mouvement ; la retenue de Stripe paie les commissions et rend celles que l'éditeur rembourse ; vide p
  moyen_paiement_id [→ moyens_paiement_abonnement] mandat ou carte enregistrés qui ont payé
  avoir_id [→ factures_editeur] avoir dont le crédit est imputé, sur la facture qu'il corrige ou sur une suivante, ou facture payée en trop do
  paiement_retourne_id [→ paiements_factures_editeur] paiement qui revient
  motif_retour [liste(rejet, refus_carte, remboursement_huit_semaines, contestation)] raison d'un retour
  montant [centimes, obligatoire] montant, toujours positif
  jour [jour, obligatoire] jour où les fonds sont à la disposition de l'éditeur, jour de la retenue par Stripe, ou jour du retour, de l'i
  evenement_prestataire [texte] événement du prestataire qui a fait la ligne ; il tient lieu de jeton de demande répétée
  reference [texte] référence du paiement chez le prestataire, ou du virement
  encaissee_transmise_le [instant] statut « Encaissée » de ce paiement reçu par la plateforme de l'éditeur, ou, pour une facture en PDF seul, pai

paiements_sous_mandat : la note d'un paiement de cotisations ou d'impôt que le cabinet a fait hors de PILIQI au nom du client, sous le mandat spécial de sa lettre de mission.
  formulaire : paye_le, montant, nature, organisme, piece_dossier_id
  dossier_id [→ dossiers_cabinet, obligatoire] dossier
  lettre_mission_id [→ lettres_mission, obligatoire] lettre signée des deux côtés qui porte le mandat spécial
  nature [liste(cotisations, impot), obligatoire] dette payée
  paye_le [jour, obligatoire] date du paiement
  montant [centimes, obligatoire] montant payé
  organisme [texte, obligatoire] organisme payé
  piece_dossier_id [→ pieces_dossier, obligatoire] pièce du paiement
  note_par_id [→ users, obligatoire] qui l'a noté
  note_par_nom [texte, obligatoire] son nom à cet instant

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

pieces_fiche_stock : fichier reçu d'un établissement hors des achats et du livre de police : pièce d'une fiche de stock, d'une preuve d'opération, d'un bordereau de détaxe, d'un cha
  formulaire : nature
  nature [liste(constat, declaration_sinistre, photographie, recepisse_plainte, attestation_don, preuve, bordereau_detax, obligatoire] ce qu'est le fichier
  fiche_stock_id [→ fiches_stock] fiche de stock d'un constat, d'une déclaration de sinistre, d'une photographie, d'un récépissé de plainte ou d
  preuve_operation_id [→ preuves_operation] preuve d'une exportation ou d'une livraison
  bordereau_detaxe_id [→ bordereaux_detaxe] bordereau de détaxe
  chantier_id [→ chantiers] chantier du procès-verbal de réception ou de la lettre d'opposition
  engagement_client_id [→ engagements_clients] attestation annuelle d'opérateur d'un client
  devis_id [→ devis] devis dont le client a signé la mention de certification sur papier
  facture_id [→ factures] facture sans devis certifié dont le client a signé la mention
  nom_fichier [texte, obligatoire] nom du fichier reçu, réécrit avec l'extension de son type
  format [liste(pdf, jpeg, png, heic), obligatoire] type lu dans le contenu de l'original
  taille [grand(1,10485760), obligatoire] taille de l'original en octets ; elle ne compte pas dans la place des documents
  empreinte [texte, obligatoire] empreinte SHA-256 de l'original
  chemin [texte, obligatoire] original gardé octet pour octet dans le stockage objet
  chemin_affichage [texte] copie nettoyée d'une photo ou du logo, seule affichée et imprimée ; vide pour un PDF
  recu_le [instant, obligatoire] instant de la réception
  depose_par_id [→ users, obligatoire] compte qui a déposé le fichier
  retire_le [instant] retrait ou remplacement du logo, qui reste gardé
  retire_par_id [→ users] compte qui l'a retiré

pieces_internes : la pièce interne qui justifie une écriture saisie, avec son libellé et son calcul.
  formulaire : date_piece, libelle, calcul
  exercice_id [→ exercices, obligatoire] exercice de l'écriture qu'elle justifie
  rang [entier, obligatoire] rang dans l'exercice, sans trou
  numero [texte, obligatoire] « PI-2027-0001 » : année du dernier jour de l'exercice, puis rang ; il devient `PieceRef`
  date_piece [jour, obligatoire] date de la pièce ; elle devient `PieceDate`
  libelle [texte, obligatoire] libellé
  calcul [texte, obligatoire] calcul ou explication qui justifie l'écriture
  ecrite_par_nom [texte, obligatoire] nom de qui l'écrit, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société »

pieces_jointes_fournisseurs : document de la fiche d'un fournisseur, lu et écrit dans le seul espace de la société : RIB reçu, attestation, conditions générales, catalogue.
  formulaire : nature
  fournisseur_id [→ fournisseurs, obligatoire] fiche du fournisseur
  nature [liste(rib, attestation, conditions_generales, catalogue, autre), obligatoire] ce qu'est le document ; le téléchargement d'un RIB s'inscrit au journal d'audit comme un affichage de l'IBAN
  nom_fichier [texte, obligatoire] nom du fichier reçu, réécrit avec l'extension de son type
  format [liste(pdf, jpeg, png, heic), obligatoire] type lu dans le contenu de l'original
  taille [grand(1,10485760), obligatoire] taille de l'original en octets, comptée dans la place des documents
  empreinte [texte, obligatoire] empreinte SHA-256 de l'original
  chemin [texte, obligatoire] original gardé octet pour octet dans le stockage objet
  chemin_affichage [texte] copie nettoyée d'une photo ; vide pour un PDF
  recu_le [instant, obligatoire] instant de la réception
  depose_par_id [→ users, obligatoire] propriétaire ou administrateur qui a joint le document
  retire_le [instant] retrait ; le document reste gardé, marqué « Retiré »
  retire_par_id [→ users] compte qui l'a retiré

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

prorata_deduction : le prorata de déduction d'une société mixte pour une année civile, prévisionnel puis définitif.
  formulaire : annee, precedent_non_representatif, previsionnel_taxees, previsionnel_total, prorata_corrige, motif_correction
  annee [petit, obligatoire] année civile
  precedent_non_representatif [booléen] qui valide les charges dit le prorata de l'année précédente non représentatif : le prévisionnel s'applique
  previsionnel_taxees [centimes] ventes prévues qui ouvrent droit à déduction, hors taxe
  previsionnel_total [centimes] toutes les ventes prévues, hors taxe
  previsionnel [calculé petit : `ceil(100::numeric * previsionnel_taxees / NULLIF(previsionnel_total, 0))`] prorata prévisionnel, en points entiers, arrondi par excès
  previsionnel_le [instant] saisie du prévisionnel
  previsionnel_par_nom [texte] nom de qui l'a saisi, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société »
  definitif_taxees [centimes] bases de l'année dont la TVA est devenue exigible, ou l'aurait été, et qui ouvrent droit à déduction, lues dan
  definitif_total [centimes] toutes ces bases, avec ou sans droit à déduction ; zéro sans vente
  definitif [calculé petit : `ceil(100::numeric * definitif_taxees / NULLIF(definitif_total, 0))`] prorata définitif calculé, en points entiers, arrondi par excès ; vide pour une année sans vente, dont les lig
  prorata_corrige [petit] prorata définitif que retient qui le corrige
  motif_correction [texte] motif de la correction
  confirme_le [instant] confirmation du prorata définitif, qui crée la régularisation de chaque ligne mixte, aucune pour une année san
  confirme_par_nom [texte] nom de qui l'a confirmé, écrit de même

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

reglages_abonnement : paiement de l'abonnement, chaque mois ou à l'année, et nombre de factures en plus, en périodes datées ; un changement à venir est une ligne qui commence plus ta
  formulaire : paiement, factures_en_plus
  paiement [liste(mois, annee)] paiement chaque mois, ou douze mois payés d'avance
  factures_en_plus [entier] factures ajoutées par mois à celles du forfait, sans maximum pour la société, 999 950 n'étant que la borne de 
  debut [instant] premier instant ; vide tant que la société n'est pas validée
  fin [instant] premier instant de la ligne suivante ; vide pour la dernière
  choisi_par_id [→ users, obligatoire] propriétaire qui choisit

reglages_cabinet : les réglages datés du cabinet, une ligne par changement, la dernière valant : pourcentage de la revue analytique, bases du seuil de signification, délais de la 
  formulaire : revue_analytique_pourcentage, seuil_chiffre_affaires, seuil_total_bilan, seuil_resultat, vigilance_faible_mois, vigilance_moyen_mois, vigilance_eleve_mois, plaquette_logo, plaquette_detail, plaquette_soldes, plaquette_commentaires, compte, intitule, compte_designe, actif
  reglage [liste(revue_analytique, seuil_signification, revue_vigilance, plaquette, subdivision, compte_designe), obligatoire] ce que règle la ligne ; les deux derniers font le plan standard
  revue_analytique_pourcentage [petit] variation au-delà de laquelle un compte des classes 6 et 7 se justifie
  seuil_chiffre_affaires [taux(10,10000)] pourcentage du chiffre d'affaires net ; vide quand la base n'est pas cochée
  seuil_total_bilan [taux(10,10000)] pourcentage du total du bilan ; vide quand la base n'est pas cochée
  seuil_resultat [taux(10,10000)] pourcentage du résultat de l'exercice ; vide quand la base n'est pas cochée
  vigilance_faible_mois [petit] délai de la revue au niveau « Faible », en mois ; vide tant qu'il n'est pas réglé
  vigilance_moyen_mois [petit] délai au niveau « Moyen »
  vigilance_eleve_mois [petit] délai au niveau « Élevé », et en vigilance renforcée
  plaquette_logo [booléen] logo du cabinet sur la couverture, avec son nom
  plaquette_detail [booléen] détail du bilan et du compte de résultat coché d'office
  plaquette_soldes [booléen] soldes intermédiaires de gestion cochés d'office
  plaquette_commentaires [booléen] page de commentaires cochée d'office
  compte [texte] numéro d'une subdivision du plan standard, ou compte de PILIQI dont une subdivision prend la place
  intitule [texte] intitulé de la subdivision
  compte_designe [texte] subdivision proposée à la place du compte de PILIQI, ou ce compte lui-même
  actif [booléen] une subdivision désactivée ne se propose plus
  regle_par_id [→ users, obligatoire] propriétaire, ou responsable du dispositif pour la vigilance
  regle_par_nom [texte, obligatoire] son nom à cet instant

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

regles_affectation : les règles qui proposent le compte d'une opération de banque, celles du cabinet et celles d'un dossier, une ligne par version ; la proposition se calcule à la l
  formulaire : nom, rang, sens, textes, montant_min, montant_max, compte, tiers_uuid, libelle, actif
  dossier_id [→ dossiers_cabinet] dossier de la règle ; vide pour une règle du cabinet
  methode [uuid, obligatoire] la règle, la même d'une version à l'autre
  version [entier, obligatoire] rang de la version ; la plus haute est en vigueur
  actif [booléen] une règle désactivée ne propose plus
  nom [texte, obligatoire] nom de la règle
  rang [entier, obligatoire] rang parmi les règles du cabinet, ou du dossier, dont les règles passent avant
  sens [liste(debit, credit), obligatoire] sens de l'opération
  textes [liste de texte, obligatoire] un à trois textes que contient le libellé de l'opération
  montant_min [centimes] montant le plus bas, sans signe ; vide sans condition de montant
  montant_max [centimes] montant le plus haut ; égal au plus bas pour un montant exact
  compte [texte, obligatoire] compte proposé, au plan standard
  tiers_uuid [uuid] compte auxiliaire proposé, ligne de la société cliente ; dans une règle d'un dossier seulement
  lien_id [→ liens_cabinet] lien par lequel ce compte auxiliaire se lit
  client_societe_id [→ societes] société cliente de ce lien
  libelle [texte] libellé proposé ; vide, celui de l'opération
  reglee_par_id [→ users, obligatoire] propriétaire du cabinet, ou chef de mission ou signataire du dossier
  reglee_par_nom [texte, obligatoire] son nom à cet instant

relations_dossier : une relation d'affaires du cabinet avec le client d'un dossier, une par lien, née avec lui ; sa fin date la conservation de la vigilance.
  formulaire : issue, fin_le
  dossier_id [→ dossiers_cabinet, obligatoire] dossier
  lien_id [→ liens_cabinet, obligatoire] lien qui ouvre la relation
  client_societe_id [→ societes, obligatoire] société cliente de ce lien
  lien_termine_le [instant] fin du lien ; vide tant qu'il est actif
  issue [liste(finie, refus, continue, reprise)] relation finie, mission refusée, relation qui continue hors de PILIQI, ou reprise par la nouvelle relation du 
  fin_le [jour] fin de la relation ou refus de la mission ; au départ et à la révocation du cabinet, jour de la fin du lien
  choix_le [jour] dernier choix « La relation continue hors de PILIQI », redemandé chaque année
  note_par_id [→ users] propriétaire ou signataire qui a noté l'issue ; vide quand PILIQI l'écrit
  note_par_nom [texte] son nom à cet instant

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

rib_fournisseurs : comptes bancaires d'un fournisseur, celui en cours, celui à confirmer et ceux remplacés ou refusés, lus et écrits dans le seul espace de la société.
  formulaire : titulaire, bic, motif_refus
  fournisseur_id [→ fournisseurs, obligatoire] fiche du fournisseur
  titulaire [texte, obligatoire] titulaire écrit tel que sur le RIB
  iban_chiffre [texte] IBAN chiffré par la clé de l'application ; vide une fois effacé
  iban_fin [texte, obligatoire] quatre derniers caractères de l'IBAN
  iban_empreinte [texte, obligatoire] empreinte de l'IBAN par une clé propre à la société, qui sert seule à le comparer
  bic [texte] BIC
  statut [liste(a_confirmer, en_cours, remplace, refuse), obligatoire] état du compte
  piece_jointe_id [→ pieces_jointes_fournisseurs] RIB reçu, document de la même fiche
  enregistre_par_id [→ users, obligatoire] propriétaire ou administrateur qui a saisi le compte, après l'appel au fournisseur
  decide_par_id [→ users] propriétaire qui a confirmé ou refusé le compte
  decide_le [instant] instant de cette confirmation ou de ce refus ; celui de la saisie quand le propriétaire l'a faite
  motif_refus [texte] motif du refus
  fin_le [instant] instant du remplacement ou du refus

sequences_documents : dernier numéro donné de chaque série de numérotation de l'établissement, année par année, sans trou.
  formulaire : aucune
  serie [liste(fac, tk, av, dev, rp, rr, rac, ind, acc, ctr, bc, z, clm, cle, ach, avf, inv, res, cmp, cas, produit, oc, obligatoire] série : facture, ticket, avoir, devis, reçus de paiement, de remboursement, d'acompte et d'indemnité, acceptat
  annee [petit] année civile de la série au calendrier de l'établissement ; vide pour les références de produits et les numéro
  dernier_numero [entier] dernier numéro donné, verrouillé et avancé dans la transaction qui émet le document

series_factures_editeur : série de numéros des factures et avoirs de PILIQI d'une société : son code tiré au hasard et son dernier numéro.
  formulaire : aucune
  code [texte, obligatoire] code tiré au hasard à la première facture (80 bits), sans unicité dans tout le logiciel, jamais montré à une a
  dernier_numero [entier] dernier numéro donné, verrouillé et avancé dans la transaction qui émet la pièce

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

sessions_editeur : les sessions ouvertes de l'espace de l'éditeur, à part de celles des sociétés.
  formulaire : aucune
  id [texte, obligatoire] secret : identifiant que porte le témoin de session ; il ne s'affiche ni ne s'écrit dans aucun journal
  uuid [uuid] désigne la session pour « Déconnecter », jamais son identifiant
  operateur_id [grand(1,9223372036854775807)] opérateur connecté, sans clé ; vide avant la connexion
  connectee_le [instant] instant de la connexion, d'où courent les 8 heures
  appareil [texte] nom de l'appareil, tiré du navigateur et du système
  ip_address [texte] adresse IP de la dernière demande
  user_agent [texte] navigateur, tel qu'il se nomme
  payload [texte, obligatoire] secret : contenu de la session, chiffré
  last_activity [grand(0,9223372036854775807), obligatoire] dernière demande, en secondes depuis 1970, UTC

sirets_etablissements : chaque SIRET réservé par un établissement d'une société validée, l'actuel et ceux d'avant un déménagement.
  formulaire : aucune
  siret [texte, obligatoire] SIRET réservé, unique dans tout le logiciel tant qu'il n'est pas libéré
  reserve_le [instant, obligatoire] validation de la société, création de l'établissement ou déménagement
  remplace_le [instant] déménagement qui a donné un autre SIRET à l'établissement ; celui-ci reste réservé
  libere_le [instant] libération par l'éditeur, ou à la révocation ou à l'effacement de la société
  motif_liberation [liste(saisi_par_erreur, usurpe, territoire_mal_lu, societe_revoquee, societe_effacee)] raison de la libération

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

temps_passes : un temps passé qu'un membre saisit sur un dossier ; une correction est une nouvelle ligne, un retrait marque la sienne.
  formulaire : dossier_id, mission_id, jour, minutes, note
  dossier_id [→ dossiers_cabinet, obligatoire] dossier
  mission_id [→ missions_dossier] mission d'une lettre signée des deux côtés ; vide tant qu'aucune ne l'est
  user_id [→ users, obligatoire] membre qui a passé ce temps et le saisit
  jour [jour, obligatoire] jour du travail
  minutes [entier, obligatoire] minutes passées
  note [texte] ce qui a été fait
  corrige_id [→ temps_passes] saisie du même membre que celle-ci corrige, qui garde l'ancienne valeur
  corrigee_le [instant] corrigée par une autre ligne : elle ne compte plus
  retiree_le [instant] « Retirée le … » : elle ne compte plus
  honoraire_id [→ honoraires_a_facturer] honoraires émis qui reprennent ce temps, qui ne se corrige ni ne se retire plus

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

totaux_temps_jour : minutes saisies par un membre sur une mission d'un dossier un jour, tenues dans la transaction de chaque saisie, correction ou retrait d'un temps passé, et reco
  formulaire : aucune
  dossier_id [→ dossiers_cabinet, obligatoire] dossier
  jour [jour, obligatoire] jour du travail
  mission_id [→ missions_dossier] mission ; vide pour un temps saisi sans mission
  user_id [→ users, obligatoire] membre
  minutes [entier] minutes saisies, corrigées et retirées déduites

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

verifications_societe : un contrôle de la société ou d'un de ses établissements dans un registre public, ou l'examen de ses pièces par l'éditeur, avec son résultat.
  formulaire : aucune
  objet [liste(sirene, rne, pieces), obligatoire] répertoire Sirene, registre national des entreprises, ou pièces déposées
  resultat [liste(concluant, negatif), obligatoire] un registre muet n'écrit rien
  motif [texte] raison d'un résultat négatif, montrée à la société
  donnees [json] réponses retenues du registre, sous les seules clés etat, denomination, categorie_juridique, creation_le, code
  depot [petit] dépôt de pièces examiné

Tables sans saisie, dont les colonnes viennent du calcul : 
