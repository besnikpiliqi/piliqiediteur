
# acces/profil

## « Enregistrer » (connexion 94, connexion 87, comptable 587)
fait : Enregistre le nom du compte.
tables : users
champs : champ: Nom ; champ: Adresse e-mail de connexion ; champ: Adresse e-mail professionnelle ; champ: Adresse e-mail de contact (facultative)

## « Changer le mot de passe » (connexion 94, connexion 87, comptable 587)
fait : La fenêtre enregistre le nouveau mot de passe, donné après l’actuel, et ferme les autres sessions.
tables : users, sessions
champs : champ: Nom ; champ: Adresse e-mail de connexion ; champ: Adresse e-mail professionnelle ; champ: Confirmez-le ; champ: Adresse e-mail de contact (facultative)

## « Activer » (connexion 120)
fait : Met en service l’application d’authentification après le mot de passe et le premier code, et tire les dix codes de secours, pas encore en service.
tables : users, codes_de_secours
champs : champ: Chiffre 1 sur 6 ; champ: Chiffre 2 sur 6 ; champ: Chiffre 3 sur 6 ; champ: Chiffre 4 sur 6 ; champ: Chiffre 5 sur 6 ; champ: Chiffre 6 sur 6

## « Désactiver » (connexion 94, connexion 113, connexion 121)
fait : La fenêtre désactive la double authentification là où elle n’est pas obligatoire, avec le mot de passe et un code.
tables : users, codes_de_secours
champs : champ: Nom ; champ: Adresse e-mail de connexion ; champ: Adresse e-mail de contact (facultative)

## « Générer de nouveaux codes » (comptable 587, connexion 100, connexion 101)
fait : La fenêtre, avec le mot de passe et un code, remplace le lot de codes de secours.
tables : codes_de_secours
champs : champ: Nom ; champ: Adresse e-mail professionnelle ; champ: Adresse e-mail de connexion ; champ: Adresse e-mail de contact (facultative)

## « Retirer » (connexion 101, connexion 102, connexion 103)
fait : Retire un appareil de confiance du compte.
tables : appareils_de_confiance
champs : champ: Nom ; champ: Adresse e-mail de connexion

## « Déconnecter » (connexion 105, connexion 107, connexion 107)
fait : Ferme la session d’un des appareils connectés.
tables : sessions
champs : champ: Nom ; champ: Adresse e-mail de connexion

## « Déconnecter tous les autres appareils » (connexion 105, connexion 107, connexion 108)
fait : La fenêtre, avec le mot de passe, ferme toutes les autres sessions du compte.
tables : sessions, users
champs : champ: Nom ; champ: Adresse e-mail de connexion

## « Remplacer l’application » (connexion 101, connexion 102, connexion 103)
fait : Remplace l’application d’authentification, avec le mot de passe, un code de l’ancienne et un de la nouvelle.
tables : users
champs : champ: Chiffre 1 sur 6 ; champ: Chiffre 2 sur 6 ; champ: Chiffre 3 sur 6 ; champ: Chiffre 4 sur 6 ; champ: Chiffre 5 sur 6 ; champ: Chiffre 6 sur 6

## « Terminer » (connexion 115, connexion 116, connexion 113)
fait : Met en service le lot de codes de secours montré.
tables : codes_de_secours
champs : case: J’ai gardé ces codes en lieu sûr.

## « Renvoyer le lien » (connexion 88, connexion 109)
fait : Envoie un nouveau lien de confirmation, qui remplace le précédent.
tables : users
champs : champ: Nom ; champ: Adresse e-mail de connexion

## « Annuler le changement » (connexion 88, connexion 109)
fait : Abandonne la nouvelle adresse qui attend sa confirmation.
tables : users
champs : champ: Nom ; champ: Adresse e-mail de connexion

## « Envoyer le lien » (connexion 111)
fait : La fenêtre garde la nouvelle adresse en attente, avec le mot de passe, et envoie son lien de confirmation ; l’ancienne est prévenue.
tables : users
champs : champ: Nouvelle adresse e-mail de connexion

# cabinet/conseil-et-is

## « Enregistrer le dépôt » (comptable 375)
fait : Note le dépôt de la liasse fait hors de PILIQI : l’échéance passe « faite ».
tables : echeances, fichiers_en_controle_societe
champs : champ: Nature ; champ: Date du dépôt

## « Enregistrer la composition » (comptable 379)
fait : Enregistre la composition de la plaquette de l’exercice.
tables : plaquettes
champs : case: Détail du bilan et du compte de résultat avec l’exercice précédent ; case: Soldes intermédiaires de gestion ; case: Page de commentaires du cabinet ; textarea: Commentaires du cabinet

## « Enregistrer l’estimation » (comptable 381, comptable 382, comptable 364)
fait : Enregistre l’estimation de l’impôt sur les sociétés et de ses acomptes.
tables : estimations_is
champs : champ: Résultat estimé de décembre (€) Par défaut : moyenne des 11 premiers mois ; champ: Amortissements de l’année (€) Calculés à partir du tableau des immobilisations ; champ: Réintégrations fiscales (€) Amendes, part non déductible… ; case: Chiffre d’affaires de l’exercice, ramené à douze mois, d’au plus 10 millions d’e ; case: Capital entièrement libéré ; case: Capital détenu de manière continue pour 75 % au moins par des personnes physique ; textarea: Message au client Bonjour, l’impôt sur les sociétés 2027 est estimé à 11 210,00  ; textarea: Notes de conseil • Constituer une réserve de trésorerie pour le solde du 15/05/2 ; textarea: Message au client Bonjour, l’impôt sur les sociétés 2027 est estimé à 8 750,00 € ; textarea: Message au client Bonjour, l’impôt sur les sociétés 2027 est estimé à 30 405,00  ; textarea: Message au client Bonjour, l’impôt sur les sociétés 2027 est estimé à 15 460,00 

## « Enregistrer les notes » (comptable 381)
fait : Enregistre les notes de conseil du dossier.
tables : travaux_conseil
champs : champ: Résultat estimé de décembre (€) Par défaut : moyenne des 11 premiers mois ; champ: Amortissements de l’année (€) Calculés à partir du tableau des immobilisations ; champ: Réintégrations fiscales (€) Amendes, part non déductible… ; case: Chiffre d’affaires de l’exercice, ramené à douze mois, d’au plus 10 millions d’e ; case: Capital entièrement libéré ; case: Capital détenu de manière continue pour 75 % au moins par des personnes physique ; textarea: Message au client Bonjour, l’impôt sur les sociétés 2027 est estimé à 11 210,00  ; textarea: Notes de conseil • Constituer une réserve de trésorerie pour le solde du 15/05/2

## « Remettre 3 livrables » (comptable 380)
fait : Remet au client les livrables cochés, qui se copient dans sa société.
tables : plaquettes, attestations, documents_remis
champs : case: Comptes annuels 2027 ; case: Plaquette ; case: Attestation de présentation ; case: FEC 2027 Pas encore produit

## « Remettre au client » (comptable 379, comptable 376, comptable 381)
fait : Remet un livrable au client : il est copié dans sa société, avec sa date de remise.
tables : plaquettes, attestations, documents_remis
champs : champ: Résultat estimé de décembre (€) Par défaut : moyenne des 11 premiers mois ; champ: Amortissements de l’année (€) Calculés à partir du tableau des immobilisations ; champ: Réintégrations fiscales (€) Amendes, part non déductible… ; case: Chiffre d’affaires de l’exercice, ramené à douze mois, d’au plus 10 millions d’e ; case: Capital entièrement libéré ; case: Capital détenu de manière continue pour 75 % au moins par des personnes physique ; textarea: Message au client Bonjour, l’impôt sur les sociétés 2027 est estimé à 11 210,00  ; textarea: Notes de conseil • Constituer une réserve de trésorerie pour le solde du 15/05/2 ; textarea: Message au client Bonjour, l’impôt sur les sociétés 2027 est estimé à 8 750,00 € ; textarea: Message au client Bonjour, l’impôt sur les sociétés 2027 est estimé à 15 460,00 

# cabinet/ecritures

## « Enregistrer au brouillard » (comptable 195, comptable 196, comptable 197)
fait : Enregistre l’écriture saisie au brouillard, avec sa pièce ou sa pièce interne.
tables : ecritures, lignes_ecriture, pieces_internes, comptes, fichiers_en_controle_societe
champs : champ: Date

## « Créer le brouillard » (comptable 189, comptable 190)
fait : Crée le brouillard d’après le modèle choisi.
tables : ecritures, lignes_ecriture, comptes
champs : select: Modèle ; champ: Date ; select: Journal ; champ: Libellé ; champ: Montant à saisir ; champ: Compte auxiliaire

## « Valider » (comptable 196, comptable 197)
fait : Valide le brouillard, qui reçoit son numéro et ne change plus.
tables : ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer
champs : champ: Date

# cabinet/inviter-le-client

## « Envoyer pour signature » (comptable 28)
fait : Le signataire signe la lettre de mission et l’envoie au client.
tables : lettres_mission
champs : case: Mandat de télétransmission (EDI) sur impots.gouv ; case: Accès à l’espace professionnel (avis de CFE, compte fiscal) ; case: Mandat SEPA pour les honoraires

## « Envoyer l’invitation » (comptable 30, comptable 31)
fait : Envoie l’invitation du client à son adresse, après le mot de passe redonné.
tables : invitations_cabinet
champs : champ: SIREN ; champ: Adresse e-mail du représentant ; case: Boulangerie des Quais · Lyon 2e SIRET 004 981 270 00012 · activité principale 10 ; case: Revente d’articles ; case: Objets d’occasion ; case: Restauration ; case: Hébergement ; case: Chantiers ; case: Location ; case: Boulangerie des Quais · Villeurbanne SIRET 004 981 270 00020 · activité principa ; case: Cabinet Exemple · Lyon 2e ; case: Cabinet Exemple · Lyon 7e

## « Accepter » (comptable 30, comptable 31, comptable 29)
fait : Accepte la demande de lien : le lien naît avec les établissements et les autorisations proposés, et le dossier naît ou se relie, sans équipe.
tables : invitations_cabinet, liens_cabinet, autorisations_cabinet, etablissements_cabinet, dossiers_cabinet, relations_dossier, enregistrements_fiscaux, tetes_registre_fiscal, traces_evenements, users, exercices, demandes_documents, questions_dossier, questions_pieces, fils_messages, telechargements_documents, honoraires_a_facturer
champs : case: Cabinet Exemple · Lyon 2e ; case: Cabinet Exemple · Lyon 7e

## « Refuser » (comptable 30, comptable 31, comptable 29)
fait : Refuse la demande de lien : aucun lien ni dossier ne naît, et la société attend 7 jours avant de la renouveler.
tables : invitations_cabinet
champs : case: Cabinet Exemple · Lyon 2e ; case: Cabinet Exemple · Lyon 7e

## « Refuser l’invitation » (comptable 29)
fait : Refuse l’invitation du cabinet.
tables : invitations_cabinet
champs : case: Cabinet Exemple · Lyon 2e ; case: Cabinet Exemple · Lyon 7e

## « Désigner ce cabinet » (comptable 29)
fait : Envoie au cabinet vérifié la demande de lien.
tables : invitations_cabinet
champs : case: Cabinet Exemple · Lyon 2e ; case: Cabinet Exemple · Lyon 7e

## « Ajouter « Votre comptable » » (comptable 29)
fait : Avec la double authentification, ajoute la fonction tout de suite ; l’invitation d’un cabinet en attente devient le lien dans le même geste.
tables : fonctions_societe, invitations_cabinet, liens_cabinet, autorisations_cabinet, etablissements_cabinet, dossiers_cabinet, relations_dossier, enregistrements_fiscaux, tetes_registre_fiscal, traces_evenements
champs : case: Cabinet Exemple · Lyon 2e ; case: Cabinet Exemple · Lyon 7e

## « Accepter en ajustant » (comptable 29)
fait : Le propriétaire de la société accepte la demande du cabinet, avec les établissements et les autorisations qu’il choisit : le lien et le dossier naissent.
tables : invitations_cabinet, liens_cabinet, autorisations_cabinet, etablissements_cabinet, dossiers_cabinet, relations_dossier, enregistrements_fiscaux, tetes_registre_fiscal, traces_evenements, users, exercices, demandes_documents, questions_dossier, questions_pieces, fils_messages, telechargements_documents, honoraires_a_facturer
champs : case: Cabinet Exemple · Lyon 2e ; case: Cabinet Exemple · Lyon 7e

# cabinet/verification

## « Valider » (comptable 533, comptable 534, comptable 535)
fait : Valide la société par le code du courrier recommandé.
tables : codes_confirmation, societes, users, sessions, sirets_etablissements, abonnements
champs : champ: Code du courrier (XXXX-XXXX-XXXX)

## « Demander un nouveau courrier » (comptable 533, comptable 534, comptable 538)
fait : Demande le seul nouveau courrier, avec un nouveau code.
tables : codes_confirmation, echanges_interfaces
champs : champ: Code du courrier (XXXX-XXXX-XXXX)

## « Déposer la pièce » (comptable 537)
fait : Dépose les pièces que l’éditeur examine.
tables : pieces_verification
champs : case: Extrait Kbis ou extrait du registre national des entreprises ; case: Pièce d’identité du représentant légal

## « Déclarer » (comptable 545)
fait : Déclare le n° d’inscription à l’Ordre et le conseil régional.
tables : cabinets
champs : champ: N° d’inscription *

## « Enregistrer » (comptable 546)
fait : Enregistre la déclaration à l’Ordre corrigée.
tables : cabinets
champs : champ: N° d’inscription *

## « Enregistrer mon choix » (comptable 548)
fait : Enregistre le choix « Effacer maintenant » ou « Garder jusqu’aux délais légaux », avec la double authentification et le nom de la société retapé.
tables : societes
champs : case: Garder jusqu’aux délais légaux Choix par défaut : chaque donnée reste jusqu’au t

# commun/coquille-des-ecrans

## « Annuler la nomination » (connexion 153, connexion 156)
fait : Bouton de la page du fond (tableau de bord de la société) : annule la nomination d’un responsable, qui retrouve son rôle et ses cases d’avant (action de `societe/comptes`).
tables : affectations, autorisations_affectations
champs : select: Période ; select: Établissement ; case: Comparer avec l’année précédente ; select: Ajouter un graphique ; select: Type du graphique

## « Garder » (connexion 153, connexion 156)
fait : Bouton de la page du fond (tableau de bord de la société) : garde la nomination d’un responsable (action de `societe/comptes`).
tables : affectations
champs : select: Période ; select: Établissement ; case: Comparer avec l’année précédente ; select: Ajouter un graphique ; select: Type du graphique

# commun/menu-du-compte

## « Annuler la nomination » (connexion 127, connexion 128)
fait : Bouton de la page du fond (tableau de bord de la société) : annule la nomination d’un responsable, qui retrouve son rôle et ses cases d’avant (action de `societe/comptes`).
tables : affectations, autorisations_affectations
champs : select: Période ; select: Établissement ; case: Comparer avec l’année précédente ; select: Ajouter un graphique ; select: Type du graphique

## « Garder » (connexion 127, connexion 128)
fait : Bouton de la page du fond (tableau de bord de la société) : garde la nomination d’un responsable (action de `societe/comptes`).
tables : affectations
champs : select: Période ; select: Établissement ; case: Comparer avec l’année précédente ; select: Ajouter un graphique ; select: Type du graphique

## « Déconnexion » (connexion 124, connexion 125, connexion 126)
fait : Ferme la session du compte.
tables : sessions
champs : select: Période ; select: Établissement ; case: Comparer avec l’année précédente ; select: Ajouter un graphique ; select: Type du graphique

# editeur/abonnements

## « Retirer ma préparation » (editeur 88)
fait : Retire le geste que l’opérateur a préparé et qui attend : rien ne se fait.
tables : gestes_a_deux
champs : case: Remboursement choisi

## « Préparer le remboursement » (editeur 93)
fait : Prépare le remboursement d’un crédit de la société ; il se fait à l’approbation d’un second opérateur.
tables : gestes_a_deux, paiements_factures_editeur, factures_editeur
champs : champ: Demande de la société reçue le ; select: Moyen ; champ: Date du remboursement

# editeur/connexion

## « Se connecter » (editeur 209, editeur 210, editeur 203)
fait : Vérifie l’identifiant, le mot de passe et le second facteur, ouvre la session de l’opérateur et note la connexion ; un échec compte un essai.
tables : sessions_editeur, operateurs_editeur, cles_securite_editeur
champs : champ: Identifiant ; champ: Chiffre 1 sur 6 ; champ: Chiffre 2 sur 6 ; champ: Chiffre 3 sur 6 ; champ: Chiffre 4 sur 6 ; champ: Chiffre 5 sur 6 ; champ: Chiffre 6 sur 6

## « Changer le mot de passe » (editeur 204, editeur 200, editeur 197)
fait : Enregistre le nouveau mot de passe, avec le code de l’application, et ouvre la session.
tables : operateurs_editeur, sessions_editeur
champs : champ: Chiffre 1 sur 6 ; champ: Chiffre 2 sur 6 ; champ: Chiffre 3 sur 6 ; champ: Chiffre 4 sur 6 ; champ: Chiffre 5 sur 6 ; champ: Chiffre 6 sur 6 ; champ: Nom ; champ: Adresse e-mail

## « J’accepte » (editeur 205)
fait : Note l’acceptation datée de l’engagement de confidentialité et de l’avis de journalisation ; le compte s’ouvre.
tables : operateurs_editeur, sessions_editeur
champs : case: J’accepte l’engagement et l’avis, datés du 03/12/2027 à 09:12.

## « Enregistrer » (editeur 200, editeur 197)
fait : Enregistre le nom de l’opérateur, sans réécrire aucune ligne du journal de l’éditeur.
tables : operateurs_editeur
champs : champ: Nom ; champ: Adresse e-mail

## « Ajouter la clé » (editeur 200)
fait : Enregistre une clé de sécurité, une fois touchée, avec son nom.
tables : cles_securite_editeur
champs : champ: Nom de la clé

## « Retirer » (editeur 200, editeur 197)
fait : Confirmé avec le second facteur, retire une clé de sécurité.
tables : cles_securite_editeur
champs : champ: Nom ; champ: Adresse e-mail

## « Déconnecter » (editeur 200, editeur 197)
fait : Ferme la session ouverte sur un autre appareil.
tables : sessions_editeur
champs : champ: Nom ; champ: Adresse e-mail

## « Déconnecter tous les autres appareils » (editeur 200, editeur 197)
fait : Ferme toutes les autres sessions de l’opérateur.
tables : sessions_editeur
champs : champ: Nom ; champ: Adresse e-mail

# etablissement/avoirs-fournisseur

## « Enregistrer la note » (etablissement 977, etablissement 978, etablissement 979)
fait : Recopie sur l’avoir « Note d’avoir à recevoir » le numéro, la date, la pièce et les montants par taux de la note ; la TVA déductible baisse.
tables : avoirs_fournisseur, lignes_avoir_fournisseur, taux_factures_achat, pieces_fournisseur, factures_achat, totaux_a_payer, totaux_achats_jour, totaux_pieces_jour, place_documents, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer, fichiers_en_controle
champs : champ: N° de la note ; champ: Date de la note ; case: Note nette de taxe Le fournisseur n’a porté aucune TVA sur sa note : aucune TVA  ; case: Je confirme les montants de la note

## « Émettre l’avoir » (etablissement 974, etablissement 976)
fait : Émet l’avoir sur la facture d’achat choisie, au numéro de sa série : le stock rendu sort et la TVA déductible baisse, ou l’avoir attend la note du fournisseur.
tables : avoirs_fournisseur, lignes_avoir_fournisseur, taux_factures_achat, pieces_fournisseur, sequences_documents, mouvements_stock, produits, totaux_stock_jour, factures_achat, totaux_a_payer, totaux_achats_jour, totaux_pieces_jour, mentions_rachat, place_documents, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer, fichiers_en_controle, livres_police
champs : champ: Date du retour ; select: Motif ; case: Avoir sans retour (rabais, ristourne, escompte) Un montant HT remplace la quanti ; champ: Quantité retournée ; champ: N° de la note facultatif ; champ: Date de la note facultatif ; champ: Date de l’avoir ; champ: Montant HT de l’avoir

# etablissement/commandes-aux-fournisseurs

## « Enregistrer le brouillon » (etablissement 985, etablissement 986, etablissement 987)
fait : Enregistre la commande en brouillon avec ses lignes.
tables : commandes_fournisseur, lignes_commande
champs : select: Fournisseur * ; champ: Quantité ; champ: PU HT indicatif ; select: Ajouter un produit

## « Envoyer la commande » (etablissement 985, etablissement 986, etablissement 987)
fait : Numérote la commande, garde son PDF et l’envoie par e-mail au fournisseur.
tables : commandes_fournisseur, lignes_commande, sequences_documents
champs : select: Fournisseur * ; champ: Quantité ; champ: PU HT indicatif ; select: Ajouter un produit

## « Créer » (etablissement 993, etablissement 994, etablissement 995)
fait : Enregistre en brouillon la facture d’achat remplie de la commande (action de `etablissement/factures-d-achat`).
tables : factures_achat, lignes_achat, taux_factures_achat
champs : select: Fournisseur * ; champ: N° de facture du fournisseur * ; champ: N° du bon de commande ; champ: Date de la facture du fournisseur * ; champ: Échéance La date d’échéance écrite sur la facture du fournisseur, s’il en a une. ; champ: Escompte obtenu € HT, s’il figure sur la facture. ; textarea: Notes ; champ: Glissez-déposez vos fichiers ou Parcourir ; select: Ajouter un produit ; champ: Description du lot ; champ: Total du lot hors TVA € ; select: TVA sur sa facture

# etablissement/factures

## « Créer » (etablissement 260, etablissement 261, etablissement 264)
fait : Enregistre la facture en brouillon, sans numéro.
tables : factures, lignes_facture
champs : select: Nature de l’opération * TVA française, quel que soit le client : tickets, remise ; champ: Date de la livraison ou de la prestation Imprimée sur la facture quand elle n’es ; champ: Premier jour de la prestation Seulement pour une prestation de plusieurs jours : ; textarea: Conditions de paiement ; textarea: Notes ; champ: Scanner ou taper une référence ; champ: ? ; champ: Quantité ; champ: PU TTC ; champ: Client et immeuble ; champ: Nature des travaux ; case: Travaux d’urgence ; champ: Quantite ; champ: puht0 ; champ: TVA % ; champ: Remise % ; champ: Adresse de livraison Reprise de la fiche du client, modifiable pour ce document. ; champ: Votre référence (n° de commande) Facultatif : elle s’imprime et se transmet dans ; champ: N° d’engagement, de bon de commande ou référence du contrat Repris de la fiche,  ; champ: Code service ; champ: Nom ; case: Particulier ; case: Professionnel ; select: Pays ou territoire ; select: Statut ; champ: SIREN ; champ: SIRET ; champ: Téléphone ; champ: E-mail ; champ: Adresse facultatif i Exigée pour émettre une facture. ; champ: Référence de la pièce ; champ: Montant ; champ: Remise sur le total Répartie sur les lignes de vente au centime près, jamais sur ; select: Remise sur le total Répartie sur les lignes de vente au centime près, jamais sur ; case: Exonérée ; select: Motif d’exonération ; champ: Remise sur le total Répartie sur les lignes au centime près ; la remise ne dépas ; select: Remise sur le total Répartie sur les lignes au centime près ; la remise ne dépas ; champ: Votre référence (n° de commande) Imprimée sur la facture : le client la retrouve ; textarea: Adresse de livraison Atelier Nettoyage Pro Est 12 rue des Entrepôts 93100 Montre ; textarea: Adresse de facturation * SAS Nettoyage Pro Est 4 avenue de la République 75011 P ; select: Nature de l’opération * Mention : « Exonération de TVA, article 262 ter I du CGI ; champ: Date de la livraison ou de la prestation * Imprimée sur la facture quand elle n’ ; champ: Adresse ; champ: Complément d’adresse ; champ: Code postal ; champ: Ville ; champ: Pays * Code du pays à deux lettres : DE, US, GP... ; case: Expédié par l’établissement ou pour son compte ; case: Enlevé par le client ou son transporteur ; champ: Adresse du chantier ; case: Travaux dans un logement ; select: Retenue de garantie Au plus 5 % du TTC de chaque situation ; une caution remplac ; champ: Devis certifié Un devis certifié porte la mention ; sans lui, la facture imprime ; champ: Situation ; select: Hébergement ; champ: Personnes ; champ: Arrivée ; champ: Départ ; champ: Exonérés et non assujettis ; champ: Numéro de déclaration du meublé Il s’imprime sur la facture et sur l’état de la  ; select: Nature de l’opération * Le prix de la prestation réservée, au taux de l’hébergem ; select: Mode de la facture Chaque ligne garde le mode et le taux qu’il lui donne. ; select: Nature de l’opération * Mention : « Exonération de TVA, art. L. 213-12, 1° et L. ; select: Pays ou territoire * Le territoire ou le pays où partent les biens. ; select: Nature de l’opération * Des biens expédiés par l’établissement ou pour son compt ; select: TVA %

## « Créer & Ajouter un autre » (etablissement 260, etablissement 261, etablissement 264)
fait : Enregistre la facture en brouillon et rouvre un formulaire vide.
tables : factures, lignes_facture
champs : select: Nature de l’opération * TVA française, quel que soit le client : tickets, remise ; champ: Date de la livraison ou de la prestation Imprimée sur la facture quand elle n’es ; champ: Premier jour de la prestation Seulement pour une prestation de plusieurs jours : ; textarea: Conditions de paiement ; textarea: Notes ; champ: Scanner ou taper une référence ; champ: ? ; champ: Quantité ; champ: PU TTC ; champ: Client et immeuble ; champ: Nature des travaux ; case: Travaux d’urgence ; champ: Quantite ; champ: puht0 ; champ: TVA % ; champ: Remise % ; champ: Adresse de livraison Reprise de la fiche du client, modifiable pour ce document. ; champ: Votre référence (n° de commande) Facultatif : elle s’imprime et se transmet dans ; champ: N° d’engagement, de bon de commande ou référence du contrat Repris de la fiche,  ; champ: Code service ; champ: Référence de la pièce ; champ: Montant ; champ: Remise sur le total Répartie sur les lignes de vente au centime près, jamais sur ; select: Remise sur le total Répartie sur les lignes de vente au centime près, jamais sur ; case: Exonérée ; select: Motif d’exonération ; champ: Remise sur le total Répartie sur les lignes au centime près ; la remise ne dépas ; select: Remise sur le total Répartie sur les lignes au centime près ; la remise ne dépas ; champ: Votre référence (n° de commande) Imprimée sur la facture : le client la retrouve ; textarea: Adresse de livraison Atelier Nettoyage Pro Est 12 rue des Entrepôts 93100 Montre ; textarea: Adresse de facturation * SAS Nettoyage Pro Est 4 avenue de la République 75011 P ; select: Nature de l’opération * Mention : « Exonération de TVA, article 262 ter I du CGI ; champ: Date de la livraison ou de la prestation * Imprimée sur la facture quand elle n’ ; champ: Adresse ; champ: Complément d’adresse ; champ: Code postal ; champ: Ville ; champ: Pays * Code du pays à deux lettres : DE, US, GP... ; case: Expédié par l’établissement ou pour son compte ; case: Enlevé par le client ou son transporteur ; champ: Adresse du chantier ; case: Travaux dans un logement ; select: Retenue de garantie Au plus 5 % du TTC de chaque situation ; une caution remplac ; champ: Devis certifié Un devis certifié porte la mention ; sans lui, la facture imprime ; champ: Situation ; select: Hébergement ; champ: Personnes ; champ: Arrivée ; champ: Départ ; champ: Exonérés et non assujettis ; champ: Numéro de déclaration du meublé Il s’imprime sur la facture et sur l’état de la  ; select: Nature de l’opération * Le prix de la prestation réservée, au taux de l’hébergem ; select: Mode de la facture Chaque ligne garde le mode et le taux qu’il lui donne. ; select: Nature de l’opération * Mention : « Exonération de TVA, art. L. 213-12, 1° et L. ; select: Pays ou territoire * Le territoire ou le pays où partent les biens. ; select: Nature de l’opération * Des biens expédiés par l’établissement ou pour son compt ; select: TVA %

## « Encaisser » (etablissement 263, etablissement 262, etablissement 265)
fait : Enregistre le paiement de la facture, en un ou plusieurs modes, avec son reçu.
tables : paiements, paiement_allocations, recus_paiement, lignes_recu_paiement, sequences_documents, enregistrements_fiscaux, tetes_registre_fiscal, totaux_encaissements_jour, totaux_a_encaisser, repartitions_encaissements, totaux_micro_jour, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer, liens_paiement, totaux_pieces_jour, clotures_caisse_personnelles_paiements, factures, totaux_ventes_taux_jour, chantiers
champs : select: Mode de paiement ; select: Reprise à imputer La reprise règle cette facture au plus de son restant dû, le j ; champ: Montant * € ; champ: Référence ; champ: Reçu le ; champ: Montant (€) ; select: Mode ; champ: Référence facultatif

## « Contre-passer » (etablissement 263, etablissement 268, etablissement 273)
fait : Enregistre le paiement opposé, avec son motif, et remet dû ce qu’il réglait.
tables : paiements, paiement_allocations, recus_paiement, lignes_recu_paiement, sequences_documents, enregistrements_fiscaux, tetes_registre_fiscal, totaux_encaissements_jour, totaux_a_encaisser, repartitions_encaissements, totaux_micro_jour, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer, liens_paiement, totaux_avoirs_ouverts, totaux_pieces_jour, clotures_caisse_personnelles_paiements, factures, totaux_ventes_taux_jour, chantiers, avoirs
champs : case: Paiement en ligne contesté

## « Relancer » (etablissement 401, etablissement 401, etablissement 293)
fait : Envoie la relance de la facture, avec le lien de paiement quand il est joint.
tables : envois_documents, liens_paiement
champs : case: Joindre le lien de paiement en ligne

## « Transformer en facture » (etablissement 291, etablissement 404, etablissement 405)
fait : La confirmation annule le ticket par un avoir et émet la facture au nom du client, les paiements reportés sur elle.
tables : avoirs, lignes_avoir, sequences_documents, enregistrements_fiscaux, tetes_registre_fiscal, totaux_avoirs_ouverts, paiement_allocations, totaux_ventes_jour, totaux_ventes_taux_jour, totaux_clients_jour, totaux_produits_jour, totaux_a_encaisser, totaux_micro_jour, totaux_ventes_union_mois, repartitions_encaissements, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer, transmissions_pdp, factures, lignes_facture, totaux_factures_jour, totaux_pieces_jour, totaux_depots_jour, clotures_caisse_personnelles_paiements, periodes_taxe_sejour
champs : champ: Client ; champ: Votre référence (n° de commande) facultatif

## « Émettre la sélection » (etablissement 352, etablissement 353)
fait : Émet chaque brouillon coché, numéroté et signé, chacun avec son jeton.
tables : factures, lignes_facture, sequences_documents, enregistrements_fiscaux, tetes_registre_fiscal, totaux_ventes_jour, totaux_ventes_taux_jour, totaux_clients_jour, totaux_produits_jour, totaux_factures_jour, totaux_a_encaisser, totaux_micro_jour, totaux_ventes_union_mois, repartitions_encaissements, mouvements_stock, produits, totaux_stock_jour, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer, transmissions_pdp, etats_preuve_facture, totaux_pieces_jour, totaux_depots_jour, clotures_caisse_personnelles_paiements, periodes_taxe_sejour, contrats_depot, factures_achat, lignes_achat, taux_factures_achat, totaux_achats_jour, recus_paiement
champs : case: Choisir ce brouillon

## « Annuler la preuve » (etablissement 377, etablissement 378)
fait : Annule la preuve par une annulation tracée, avec son motif, et recalcule l’état des preuves de la facture.
tables : preuves_operation, etats_preuve_facture
champs : champ: Motif * ; champ: Motif * Indiquez le motif de l’annulation.

## « Noter le visa » (etablissement 381, etablissement 389, etablissement 389)
fait : Note la date du visa du bordereau : la vente devient une exportation exonérée.
tables : bordereaux_detaxe, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer
champs : champ: Date du visa * Au plus tôt le jour du dernier ticket (30/11/2027), au plus tard  ; champ: Date du visa * Le visa devait être obtenu avant le 01/10 : la vente reste à la T

## « Noter l’annulation » (etablissement 380, etablissement 392, etablissement 392)
fait : Note l’annulation du bordereau.
tables : bordereaux_detaxe
champs : champ: Date de l’annulation * ; champ: N° du nouveau bordereau Si des articles restent à détaxer.

## « Rembourser » (etablissement 272, etablissement 390)
fait : Enregistre le remboursement de la TVA au voyageur, opération de caisse liée au ticket et au bordereau.
tables : paiements, enregistrements_fiscaux, tetes_registre_fiscal, totaux_encaissements_jour, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer, totaux_pieces_jour, clotures_caisse_personnelles_paiements
champs : champ: Montant * La TVA des deux tickets : 36,48 € + 38,17 €. ; select: Mode *

## « Émettre l’avoir et la facture » (etablissement 394, etablissement 395, etablissement 396)
fait : Émet l’avoir sans retour en stock et la facture à la TVA française au même prix TTC.
tables : avoirs, lignes_avoir, sequences_documents, enregistrements_fiscaux, tetes_registre_fiscal, totaux_avoirs_ouverts, paiement_allocations, totaux_ventes_jour, totaux_ventes_taux_jour, totaux_clients_jour, totaux_produits_jour, totaux_a_encaisser, totaux_micro_jour, totaux_ventes_union_mois, repartitions_encaissements, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer, transmissions_pdp, factures, lignes_facture, totaux_factures_jour, etats_preuve_facture, totaux_pieces_jour, totaux_depots_jour, clotures_caisse_personnelles_paiements
champs : case: Au même prix TTC : 600,00 € TTC, soit 500,00 € HT et 100,00 € de TVA à 20 %. ; case: Le client paie la TVA en plus : 600,00 € HT, 120,00 € de TVA, soit 720,00 € TTC.

## « Redéposer sous le même numéro » (etablissement 413, etablissement 412)
fait : Redépose la facture sous son numéro, avec les données de transmission corrigées.
tables : transmissions_pdp, evenements_transmission_pdp, enregistrements_fiscaux, tetes_registre_fiscal, traces_evenements
champs : champ: Code de routage du client

## « Créer le modèle » (etablissement 347, etablissement 349)
fait : Enregistre un modèle de facture répétée et ses lignes.
tables : modeles_repetes, lignes_modele_repete
champs : select: Client * ; select: Service ou produit * ; champ: Prix TTC de la ligne ; select: Rythme ; select: Jour du mois ; champ: Première date ; select: Fin ; select: Période de la prestation

## « Émettre » (etablissement 288, etablissement 294)
fait : Émet la facture, numérotée et signée, avec son jeton : elle ne change plus.
tables : factures, lignes_facture, sequences_documents, enregistrements_fiscaux, tetes_registre_fiscal, totaux_ventes_jour, totaux_ventes_taux_jour, totaux_clients_jour, totaux_produits_jour, totaux_factures_jour, totaux_a_encaisser, totaux_micro_jour, totaux_ventes_union_mois, repartitions_encaissements, mouvements_stock, produits, totaux_stock_jour, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer, transmissions_pdp, etats_preuve_facture, totaux_pieces_jour, totaux_depots_jour, clotures_caisse_personnelles_paiements, periodes_taxe_sejour, contrats_depot, factures_achat, lignes_achat, taux_factures_achat, totaux_achats_jour, recus_paiement
champs : select: Nature de l’opération * TVA française, quel que soit le client : tickets, remise ; champ: Date de la livraison ou de la prestation Imprimée sur la facture quand elle n’es ; champ: Premier jour de la prestation Seulement pour une prestation de plusieurs jours : ; textarea: Conditions de paiement ; textarea: Notes ; champ: Scanner ou taper une référence ; champ: ? ; champ: Quantité ; champ: PU TTC

## « Émettre et encaisser » (etablissement 288, etablissement 294)
fait : Émet la facture puis enregistre son paiement dans la même fenêtre, avec son reçu.
tables : factures, lignes_facture, sequences_documents, enregistrements_fiscaux, tetes_registre_fiscal, totaux_ventes_jour, totaux_ventes_taux_jour, totaux_clients_jour, totaux_produits_jour, totaux_factures_jour, totaux_a_encaisser, totaux_micro_jour, totaux_ventes_union_mois, repartitions_encaissements, mouvements_stock, produits, totaux_stock_jour, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer, transmissions_pdp, etats_preuve_facture, totaux_pieces_jour, totaux_depots_jour, clotures_caisse_personnelles_paiements, periodes_taxe_sejour, contrats_depot, factures_achat, lignes_achat, taux_factures_achat, totaux_achats_jour, recus_paiement, paiements, paiement_allocations, lignes_recu_paiement, totaux_encaissements_jour, liens_paiement, chantiers
champs : select: Nature de l’opération * TVA française, quel que soit le client : tickets, remise ; champ: Date de la livraison ou de la prestation Imprimée sur la facture quand elle n’es ; champ: Premier jour de la prestation Seulement pour une prestation de plusieurs jours : ; textarea: Conditions de paiement ; textarea: Notes ; champ: Scanner ou taper une référence ; champ: ? ; champ: Quantité ; champ: PU TTC

## « Enregistrer le brouillon » (etablissement 294)
fait : Enregistre la facture en brouillon, sans numéro.
tables : factures, lignes_facture
champs : select: Nature de l’opération * TVA française, quel que soit le client : tickets, remise ; champ: Date de la livraison ou de la prestation Imprimée sur la facture quand elle n’es ; champ: Premier jour de la prestation Seulement pour une prestation de plusieurs jours : ; textarea: Conditions de paiement ; textarea: Notes ; champ: Scanner ou taper une référence ; champ: ? ; champ: Quantité ; champ: PU TTC

# etablissement/taxe-de-sejour

## « Noter le reversement » (etablissement 643, etablissement 644, etablissement 644)
fait : Note le montant reversé, sa date, sa référence et son bénéficiaire.
tables : periodes_taxe_sejour
champs : champ: Montant reversé (€) ; champ: Date du reversement ; champ: Référence ; select: Bénéficiaire ; champ: Intérêt de retard (€)

## « Ajouter le tarif » (etablissement 646, etablissement 652, etablissement 647)
fait : Enregistre le tarif voté saisi à la main.
tables : tarifs_taxe_sejour
champs : select: Nature et catégorie ; champ: Du ; champ: Au ; champ: Tarif par personne et par nuit (€) ; case: Utiliser la limite du barème, 1,70 € Proposée : la loi applique cette limite. ; case: Confirmer mon tarif, 1,80 € Il garde la puce « Hors barème, confirmé » ; la loi  ; case: Utiliser la limite du barème, 0,50 € Proposée : la loi applique cette limite. ; case: Confirmer mon tarif, 0,40 € Il garde la puce « Hors barème, confirmé » ; la loi  ; champ: Taux voté (1 % à 5 %) ; champ: Plafond (€)

## « Enregistrer » (etablissement 634, etablissement 636)
fait : Enregistre le mode de la taxe, la période de perception, la date du reversement, le bénéficiaire et les plateformes utilisées.
tables : etablissements
champs : case: Taxe au réel La taxe s’ajoute à chaque ticket et chaque facture d’hébergement, n ; case: Taxe au forfait Rien ne s’ajoute à vos factures : la taxe est une charge de l’ét ; case: Commune sans taxe de séjour Aucune taxe ne s’ajoute aux documents ; aucun tarif  ; champ: Commune ; champ: Bénéficiaire du reversement ; select: Période de perception ; champ: Reversement avant le

## « Ajouter » (etablissement 654, etablissement 645, etablissement 651)
fait : Dans la fenêtre, enregistre l’hébergement et ses prestations, ou le tarif voté.
tables : hebergements, tarifs_taxe_sejour
champs : champ: Libellé ; select: Nature ; select: Catégorie ; champ: Adresse de l’hébergement ; champ: Numéro de déclaration facultatif ; case: Petit-déjeuner ; case: Nettoyage régulier des locaux ; case: Linge de maison ; case: Réception de la clientèle

# societe/cabinet-comptable

## « Envoyer un nouveau lien » (societe 78, societe 82, societe 92)
fait : Envoie un nouveau lien de 7 jours à la personne, pour qu’elle choisisse son mot de passe.
tables : users
champs : case: Tous les établissements, présents et futurs ; case: Seulement les établissements cochés ci-dessous ; case: Factures : voir toutes celles de l’établissement ; case: Paiements : voir ; case: Avoirs : voir ; case: Clôtures de caisse : voir toutes celles de l’établissement ; case: Factures d’achat : voir ; case: Avoirs fournisseur : voir ; case: Charges : voir, ajouter, saisir et valider ; case: Documents : télécharger les documents par période (ZIP ou CSV) ; case: Compte bancaire, en lecture seule ; case: Justificatifs déposés ; case: Factures électroniques ; case: Paie ; case: Juridique

## « Retirer » (societe 78, societe 77, societe 82)
fait : Retire le compte d’une personne de l’expert-comptable déclaré.
tables : users
champs : case: Tous les établissements, présents et futurs ; case: Seulement les établissements cochés ci-dessous ; case: Factures : voir toutes celles de l’établissement ; case: Paiements : voir ; case: Avoirs : voir ; case: Clôtures de caisse : voir toutes celles de l’établissement ; case: Factures d’achat : voir ; case: Avoirs fournisseur : voir ; case: Charges : voir, ajouter, saisir et valider ; case: Documents : télécharger les documents par période (ZIP ou CSV) ; case: Compte bancaire, en lecture seule ; case: Justificatifs déposés ; case: Factures électroniques ; case: Paie ; case: Juridique

## « Suspendre » (societe 78, societe 77, societe 82)
fait : Suspend le compte et efface son lien en cours.
tables : users
champs : case: Tous les établissements, présents et futurs ; case: Seulement les établissements cochés ci-dessous ; case: Factures : voir toutes celles de l’établissement ; case: Paiements : voir ; case: Avoirs : voir ; case: Clôtures de caisse : voir toutes celles de l’établissement ; case: Factures d’achat : voir ; case: Avoirs fournisseur : voir ; case: Charges : voir, ajouter, saisir et valider ; case: Documents : télécharger les documents par période (ZIP ou CSV) ; case: Compte bancaire, en lecture seule ; case: Justificatifs déposés ; case: Factures électroniques ; case: Paie ; case: Juridique

## « Réactiver » (societe 94, societe 91)
fait : Réactive le compte suspendu.
tables : users
champs : case: Tous les établissements, présents et futurs ; case: Seulement les établissements cochés ci-dessous ; case: Factures : voir toutes celles de l’établissement ; case: Paiements : voir ; case: Avoirs : voir ; case: Clôtures de caisse : voir toutes celles de l’établissement ; case: Factures d’achat : voir ; case: Avoirs fournisseur : voir ; case: Charges : voir, ajouter, saisir et valider ; case: Documents : télécharger les documents par période (ZIP ou CSV) ; case: Compte bancaire, en lecture seule ; case: Justificatifs déposés ; case: Factures électroniques ; case: Paie ; case: Juridique

## « Réintégrer » (societe 78, societe 82, societe 92)
fait : Réintègre un compte retiré.
tables : users
champs : case: Tous les établissements, présents et futurs ; case: Seulement les établissements cochés ci-dessous ; case: Factures : voir toutes celles de l’établissement ; case: Paiements : voir ; case: Avoirs : voir ; case: Clôtures de caisse : voir toutes celles de l’établissement ; case: Factures d’achat : voir ; case: Avoirs fournisseur : voir ; case: Charges : voir, ajouter, saisir et valider ; case: Documents : télécharger les documents par période (ZIP ou CSV) ; case: Compte bancaire, en lecture seule ; case: Justificatifs déposés ; case: Factures électroniques ; case: Paie ; case: Juridique

## « Enregistrer » (societe 78, societe 76, societe 77)
fait : Ouvre la confirmation, qui enregistre les cases, les établissements et les partages.
tables : autorisations_cabinet, etablissements_cabinet, liens_cabinet, enregistrements_fiscaux, tetes_registre_fiscal, traces_evenements, exercices, telechargements_documents
champs : case: Tous les établissements, présents et futurs ; case: Seulement les établissements cochés ci-dessous ; case: Factures : voir toutes celles de l’établissement ; case: Paiements : voir ; case: Avoirs : voir ; case: Clôtures de caisse : voir toutes celles de l’établissement ; case: Factures d’achat : voir ; case: Avoirs fournisseur : voir ; case: Charges : voir, ajouter, saisir et valider ; case: Documents : télécharger les documents par période (ZIP ou CSV) ; case: Compte bancaire, en lecture seule ; case: Justificatifs déposés ; case: Factures électroniques ; case: Paie ; case: Juridique

## « Mettre fin au lien » (societe 76, societe 79, societe 80)
fait : Met fin au lien ou à la déclaration : l’accès du comptable s’arrête aussitôt.
tables : liens_cabinet, dossiers_cabinet, relations_dossier, users, enregistrements_fiscaux, tetes_registre_fiscal, traces_evenements, exercices, demandes_documents, questions_dossier, questions_pieces, fils_messages, telechargements_documents, honoraires_a_facturer
champs : case: Tous les établissements, présents et futurs ; case: Seulement les établissements cochés ci-dessous ; case: Factures : voir toutes celles de l’établissement ; case: Paiements : voir ; case: Avoirs : voir ; case: Clôtures de caisse : voir toutes celles de l’établissement ; case: Factures d’achat : voir ; case: Avoirs fournisseur : voir ; case: Charges : voir, ajouter, saisir et valider ; case: Documents : télécharger les documents par période (ZIP ou CSV) ; case: Compte bancaire, en lecture seule ; case: Justificatifs déposés ; case: Factures électroniques ; case: Paie ; case: Juridique

## « Corriger et envoyer le lien » (societe 92)
fait : Corrige l’adresse du comptable et lui envoie un nouveau lien.
tables : users
champs : champ: Adresse e-mail

## « Refuser l’invitation » (societe 103, societe 108, societe 106)
fait : Refuse l’invitation du cabinet.
tables : invitations_cabinet
champs : champ: Confirmez-le ; case: Devis en ligne · 8,00 € HT Envoi par e-mail, lien, acceptation et signature en l ; case: TVA en temps réel · 8,00 € HT La page « TVA » : la TVA de chaque mois estimée, l ; case: Charges · 8,00 € HT Chaque charge avec sa pièce et sa TVA déductible, notes de f ; case: Chiffres clés · 5,00 € HT Chiffres clés, graphiques, marge brute et meilleurs pr ; case: Trésorerie · 5,00 € HT Banque, espèces, factures à encaisser, échéances et semai ; case: Stockage · 5,00 € HT La place des documents déposés sans limite. ; case: Comptabilité · 15,00 € HT Comptabilité générale, clôture, comptes annuels, liass ; case: Votre comptable · 15,00 € HT Le lien avec votre cabinet d’expertise comptable da ; case: Chaque mois ; case: À l’année, 15 % de moins ; case: J’accepte les conditions générales d’utilisation de PILIQI. Version du 03/12/202

## « Accepter l’invitation » (societe 106, societe 109)
fait : Valide la société invitée, en fait la personne propriétaire et fait naître le lien avec « Votre comptable ».
tables : societes, etablissements, users, fonctions_societe, abonnements, invitations_cabinet, liens_cabinet, autorisations_cabinet, etablissements_cabinet, dossiers_cabinet, relations_dossier, enregistrements_fiscaux, tetes_registre_fiscal, traces_evenements, periodes_activite, place_documents, sirets_etablissements, reglages_abonnement
champs : case: J’accepte les conditions générales d’utilisation de PILIQI. Version du 03/12/202

## « Remplacer » (societe 78, societe 78, societe 77)
fait : Nomme un autre comptable de la déclaration.
tables : users, liens_cabinet
champs : case: Un membre de son cabinet ; select: Membre de son cabinet ; case: Une nouvelle personne ; champ: Nom ; champ: Adresse e-mail professionnelle ; case: Tous les établissements, présents et futurs ; case: Seulement les établissements cochés ci-dessous ; case: Factures : voir toutes celles de l’établissement ; case: Paiements : voir ; case: Avoirs : voir ; case: Clôtures de caisse : voir toutes celles de l’établissement ; case: Factures d’achat : voir ; case: Avoirs fournisseur : voir ; case: Charges : voir, ajouter, saisir et valider ; case: Documents : télécharger les documents par période (ZIP ou CSV) ; case: Compte bancaire, en lecture seule ; case: Justificatifs déposés ; case: Factures électroniques ; case: Paie ; case: Juridique

## « Déclarer » (societe 79)
fait : Déclare l’expert-comptable : il prend la place du cabinet lié ou déclaré.
tables : liens_cabinet, users, dossiers_cabinet, relations_dossier, invitations_cabinet, enregistrements_fiscaux, tetes_registre_fiscal, traces_evenements, exercices, demandes_documents, questions_dossier, questions_pieces, fils_messages, telechargements_documents, honoraires_a_facturer, autorisations_cabinet, etablissements_cabinet
champs : champ: SIREN du cabinet ; champ: Nom ; champ: Adresse e-mail professionnelle

## « Envoyer l’invitation » (societe 82)
fait : Invite par e-mail l’expert-comptable à créer son espace.
tables : 
champs : champ: Adresse e-mail de votre expert-comptable

# societe/comptes

## « Changer de rôle » (societe 175, societe 148, societe 148)
fait : Confirmé, change le rôle du compte, qui garde son identifiant et son historique.
tables : users, affectations, autorisations_affectations, autorisations_societe
champs : case: Responsable de son établissement ; case: Vendeur ; case: Observateur ; select: Établissement de son identifiant

## « Envoyer la proposition » (societe 151, societe 173, societe 174)
fait : Enregistre la proposition de transmission et envoie son lien de 24 heures à l’administrateur choisi.
tables : transmissions_propriete
champs : case: L. Fontaine l.fontaine@exemple.fr · administrateur de tous les établissements ; case: K. Perrot Pas encore d’adresse e-mail : elle est exigée pour recevoir le lien. ; case: K. Perrot Administrateur de tous les établissements Ce compte doit d’abord rense ; case: M. Joly m.joly@exemple.fr · administrateur de Fort-de-France Ce compte doit d’ab ; case: N. Garnier s.haddad@exemple.fr · administrateur de tous les établissements L’adr

## « Créer l’administrateur » (societe 153)
fait : Crée le compte de l’administrateur, avec son identifiant, sa portée et ses cases.
tables : users, affectations, autorisations_affectations, autorisations_societe
champs : champ: Nom complet ; case: Tous les établissements, présents et futurs ; case: Une sélection d’établissements ; case: Montreuil · Croix-de-Chavaux ; case: Paris 11e · Oberkampf ; case: Vincennes · Château

## « Refuser la proposition » (societe 156, societe 176, societe 176)
fait : La personne choisie refuse : la proposition tombe et le propriétaire est prévenu.
tables : transmissions_propriete
champs : case: Je refuse la propriété de la société.

## « Réintégrer » (societe 139)
fait : Réintègre un compte retiré, qui compte de nouveau dans l’abonnement.
tables : users
champs : select: Rôle ; select: Statut ; select: Par page

## « Réactiver » (societe 139)
fait : Réactive un compte suspendu.
tables : users
champs : select: Rôle ; select: Statut ; select: Par page

# societe/declaration-ca3

## « Noter la CA3 » (societe 617, societe 618, societe 621)
fait : Note la CA3 déposée hors de PILIQI, avec la double authentification, et passe son écriture de liquidation.
tables : declarations_fiscales, valeurs_declaration, remboursements_credit_tva, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer, fichiers_en_controle_societe
champs : select: Période ; champ: TVA nette due (ligne 28) ; champ: Crédit de TVA (ligne 25) ; champ: Remboursement demandé (ligne 26) ; champ: Crédit à reporter (ligne 27) ; champ: Date de dépôt ; champ: Motif de la nouvelle note

## « Poser une question » (societe 624, societe 625, societe 626)
fait : La fenêtre pose au comptable une question à la place de l’accord, avec la double authentification.
tables : declarations_fiscales
champs : case: Compte courant · •••• 4821 7 855 € à prélever à l’échéance ; case: Compte de TVA · •••• 1190 Aucun montant ; case: Compte courant · •••• 4821 5 000 € à prélever à l’échéance

## « Donner mon accord » (societe 624, societe 625, societe 626)
fait : La fenêtre, avec la double authentification, donne l’accord du propriétaire sur la CA3 préparée, avec le compte et le montant de chaque télérèglement.
tables : declarations_fiscales
champs : case: Compte courant · •••• 4821 7 855 € à prélever à l’échéance ; case: Compte de TVA · •••• 1190 Aucun montant ; case: Compte courant · •••• 4821 5 000 € à prélever à l’échéance

# societe/guichet-unique-oss

## « Noter le paiement » (societe 653, societe 658, societe 658)
fait : La fenêtre, avec la double authentification, note un paiement de la déclaration.
tables : paiements_oss
champs : champ: Date du paiement ; champ: Montant ; champ: Référence du virement

## « Noter le dépôt » (societe 654, societe 657, societe 657)
fait : La fenêtre, avec la double authentification, note le dépôt avec sa date, sa référence, son attestation et son total, et fige la déclaration.
tables : declarations_fiscales, valeurs_declaration, fichiers_en_controle_societe, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer
champs : champ: Date du dépôt ; champ: Numéro de référence unique ; champ: Total à payer déclaré

## « Noter l’inscription » (societe 665, societe 665, societe 663)
fait : La fenêtre, avec la double authentification, note l’inscription au guichet unique et sa date d’effet.
tables : inscriptions_oss, enregistrements_fiscaux, tetes_registre_fiscal, traces_evenements
champs : champ: Date de la demande ; select: Date d’effet ; case: Le seuil de 10 000 € HT des ventes à distance est dépassé

## « Noter la fin » (societe 666)
fait : Note la fin de l’inscription, avec son dernier jour et sa nature, avec la double authentification.
tables : inscriptions_oss, enregistrements_fiscaux, tetes_registre_fiscal, traces_evenements
champs : select: Motif ; champ: Date de la demande ; champ: Date d’effet

## « Cocher la case » (societe 659, societe 660)
fait : Note que le seuil de 10 000 € HT des ventes à distance est dépassé hors de PILIQI.
tables : regimes_tva_societe
champs : case: Le seuil de 10 000 € HT des ventes à distance est dépassé

# societe/identite

## « Déposer l’attestation » (societe 215, societe 217)
fait : Dépose l’attestation d’assurance décennale, avec son PDF et les établissements qu’elle couvre.
tables : attestations_assurance, attestations_assurance_etablissements, fichiers_en_controle_societe
champs : champ: Assureur ; champ: Numéro du contrat ; champ: Début de la période ; champ: Fin de la période ; champ: Activités couvertes ; champ: Couverture géographique ; case: Rennes · Rénovation ; case: Brest · Rénovation

# societe/recettes

## « Marquer » (societe 585)
fait : Marque une opération de la banque comme recette sans document de PILIQI, avec son origine.
tables : operations_bancaires
champs : select: Origine de la recette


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

affectations : l'accès d'un compte à un établissement, ou à tous (établissement vide), avec le rôle d'un compte de membre ; ses cases sont dans autorisations_affectations.
  formulaire : role
  user_id [→ users, obligatoire] compte affecté
  role [liste(responsable, vendeur, observateur)] rôle d'un compte de membre ; vide pour un administrateur ou un membre d'un cabinet
  nomme_par_id [→ users] auteur de la nomination d'un responsable : le propriétaire, ou un administrateur autorisé
  nomme_le [instant] instant de cette nomination
  avant_la_nomination [json] rôle et cases d'avant, tant que le propriétaire peut annuler la nomination faite par un administrateur ; vidé 

appareils_de_confiance : un appareil personnel où un compte ne redonne pas le code de sa double authentification pendant trente jours.
  formulaire : aucune
  user_id [→ users, obligatoire] compte qui a coché la case sur cet appareil
  appareil [texte, obligatoire] nom de l'appareil (navigateur et système), montré dans le profil
  jeton_hache [texte, obligatoire] secret : empreinte SHA-256 du témoin gardé par le navigateur, comparée en temps constant, sans unicité
  expire_le [instant, obligatoire] fin, trente jours après la case cochée

attestations : l'attestation de présentation des comptes d'un exercice, ou une attestation particulière, que le signataire signe seul et que le cabinet remet au client, qui en
  formulaire : nature, exercice_clos_le, objet, texte
  dossier_id [→ dossiers_cabinet, obligatoire] dossier
  lien_id [→ liens_cabinet, obligatoire] lien par lequel elle se remet
  client_societe_id [→ societes, obligatoire] société cliente de ce lien
  nature [liste(presentation, particuliere), obligatoire] attestation de présentation des comptes annuels, ou attestation particulière
  exercice_clos_le [jour, obligatoire] date de clôture de l'exercice, qui le désigne chez le client
  objet [texte] objet d'une attestation particulière
  texte [texte] texte de l'attestation ; vide quand le cabinet en dépose le PDF
  comptes_uuid [uuid] comptes annuels arrêtés qu'accompagne une attestation de présentation, ligne de la société cliente
  comptes_empreinte [texte] empreinte du PDF de ces comptes, que l'attestation cite
  lettre_mission_id [→ lettres_mission] lettre signée des deux côtés à la signature
  signee_le [instant] signature ; celle d'une présentation fige la révision de l'exercice
  signataire_id [→ users] signataire du dossier
  signataire_nom [texte] son nom à cet instant
  signataire_qualite [liste(expert_comptable_inscrit, salarie_autorise)] sa qualité vérifiée
  signataire_numero_ordre [texte] son n° d'inscription au tableau de l'Ordre
  signataire_conseil_regional [texte] son conseil régional
  cabinet_denomination [texte] dénomination du cabinet à cet instant
  cabinet_numero_ordre [texte] son n° d'inscription
  cabinet_conseil_regional [texte] circonscription du tableau de l'Ordre que dit sa mention
  pdf_depose [booléen] PDF que le cabinet dépose lui-même, dont la copie compte dans la place du client ; sinon PILIQI le fait
  pdf_chemin [texte] clé du PDF, tirée au hasard dans l'espace du cabinet
  pdf_empreinte [texte] empreinte SHA-256 de ce PDF
  pdf_taille [entier] taille du PDF déposé, en octets, mesurée à sa réception ; vide pour un PDF fait par PILIQI
  remise_le [instant] « Remettre au client » ; elle ne change plus
  remise_par_id [→ users] chef de mission ou signataire qui la remet
  remise_par_nom [texte] son nom à cet instant
  remplace_id [→ attestations] attestation signée que celle-ci remplace, qui reste lisible
  preparee_par_id [→ users, obligatoire] qui l'a préparée
  preparee_par_nom [texte, obligatoire] son nom à cet instant

attestations_assurance : attestation d'assurance décennale déposée par la société, jointe aux devis et aux factures de travaux des établissements qu'elle couvre.
  formulaire : assureur, numero_contrat, valable_du, valable_au, activites_couvertes, couverture_geographique
  assureur [texte, obligatoire] nom de l'assureur
  numero_contrat [texte, obligatoire] numéro du contrat d'assurance
  valable_du [jour, obligatoire] premier jour de validité
  valable_au [jour, obligatoire] dernier jour de validité
  activites_couvertes [texte, obligatoire] activités que l'attestation couvre
  couverture_geographique [texte, obligatoire] où l'assurance vaut
  nom_fichier [texte, obligatoire] nom du PDF reçu, nettoyé
  taille [grand(1,10485760), obligatoire] taille du PDF en octets, mesurée par le serveur ; elle ne compte pas dans la place des documents
  empreinte [texte, obligatoire] empreinte SHA-256 du PDF reçu
  chemin [texte, obligatoire] PDF gardé octet pour octet dans le stockage objet
  recu_le [instant, obligatoire] instant de la réception du PDF
  depose_par_id [→ users, obligatoire] compte qui a déposé l'attestation

attestations_assurance_etablissements : attestation de la société désignée comme couvrant cet établissement.
  formulaire : attestation_id
  attestation_id [→ attestations_assurance, obligatoire] attestation qui couvre l'établissement
  designee_par_id [→ users, obligatoire] compte qui l'a désignée
  retiree_le [instant] fin de la désignation ; vide : elle couvre l'établissement
  retiree_par_id [→ users] compte qui a retiré la désignation

autorisations_affectations : une ligne par case d'établissement cochée à une affectation ; décocher supprime la ligne.
  formulaire : autorisation
  affectation_id [→ affectations, obligatoire] affectation qui a la case
  espace [liste(etablissement)] espace du référentiel, toujours celui des établissements
  autorisation [texte, obligatoire] clé de la case dans le référentiel

autorisations_cabinet : une ligne par case ou par partage que la société accorde à son comptable, cabinet lié ou expert-comptable déclaré ; décocher supprime la ligne.
  formulaire : autorisation
  sorte [liste(cabinet, partage), obligatoire] une des huit cases, ou un partage du dossier
  autorisation [texte, obligatoire] clé de la case ou du partage dans le référentiel

autorisations_societe : une ligne par autorisation de société cochée à un administrateur ; décocher supprime la ligne.
  formulaire : autorisation
  user_id [→ users, obligatoire] administrateur qui a la case
  espace [liste(societe)] espace du référentiel, toujours celui de la société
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

bordereaux_detaxe : bordereau de détaxe d'un ou de plusieurs tickets, avec son visa et la régularisation de TVA, ou son annulation, chacun écrit une seule fois.
  formulaire : numero, vise_le, annule_le, nouveau_numero
  numero [texte, obligatoire] numéro du bordereau
  total_ttc [centimes, obligatoire] TTC total de ses tickets, figé
  premier_ticket_le [jour, obligatoire] date du premier ticket
  dernier_ticket_le [jour, obligatoire] date du dernier ticket, trois jours calendaires au plus
  visa_au_plus_tard_le [calculé jour : `((premier_ticket_le - (EXTRACT(day FROM premier_ticket_le)::integer - 1)) + interval '4 months, obligatoire] dernier jour du troisième mois qui suit celui du premier ticket
  auteur_id [→ users, obligatoire] compte qui note le bordereau
  auteur_nom [texte, obligatoire] son nom à cet instant
  vise_le [jour] date du visa de la douane
  visa_note_le [instant] instant où le visa se note
  visa_note_par_id [→ users] compte qui note le visa
  visa_note_par_nom [texte] son nom à cet instant
  regularisation_ht [centimes] base HT régularisée au visa
  regularisation_tva [centimes] TVA régularisée au visa
  annule_le [jour] date de l'annulation du bordereau
  annulation_notee_le [instant] instant où l'annulation se note
  annule_par_id [→ users] compte qui note l'annulation
  annule_par_nom [texte] son nom à cet instant
  nouveau_numero [texte] numéro du nouveau bordereau, s'il y en a un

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

cles_securite_editeur : une clé de sécurité FIDO2 d'un opérateur, second facteur de sa connexion ; à la connexion, avant tout opérateur de session, elle se lit et avance son compteur p
  formulaire : nom
  operateur_id [→ operateurs_editeur, obligatoire] opérateur à qui elle appartient
  nom [texte, obligatoire] nom qu'il lui donne, pour distinguer ses deux clés
  identifiant_cle [texte, obligatoire] identifiant que donne la clé, en base64url
  cle_publique [texte, obligatoire] clé publique COSE, en base64url
  compteur [grand(0,4294967295)] compteur de signatures de la clé ; une clé copiée se voit à un compteur qui n'avance pas
  retiree_le [instant] retrait de la clé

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

codes_de_secours : un des dix codes à usage unique qui remplacent l'application d'authentification d'un compte.
  formulaire : aucune
  user_id [→ users, obligatoire] compte du code
  rang [petit, obligatoire] rang du code dans son lot de dix
  code_hache [texte, obligatoire] secret : empreinte argon2id du code, avec son propre sel
  en_service [booléen] le lot sert après « Terminer » ; jusque-là, le lot d'avant reste en service
  utilise_le [instant] usage du code, qui ne sert qu'une fois

commandes_fournisseur : commande préparée pour un fournisseur puis envoyée par e-mail, suivie jusqu'à sa réception par les achats validés ; elle ne fait ni stock, ni TVA, ni écriture, 
  formulaire : fournisseur_id, note
  fournisseur_id [→ fournisseurs, obligatoire] fournisseur de la société
  statut [liste(brouillon, envoyee, recue_en_partie, recue, annulee)] état ; les achats validés qui reprennent ses lignes la disent reçue en partie ou reçue
  numero [texte] numéro de la série « BC », donné à l'envoi
  note [texte] mot au fournisseur, imprimé sur le bon
  cree_par_id [→ users, obligatoire] compte qui a préparé la commande
  envoyee_le [instant] instant de l'envoi ; son jour est la date du bon
  envoyee_par_id [→ users] compte qui l'a envoyée
  pdf_chemin [texte] bon de commande gardé dans le stockage objet
  pdf_empreinte [texte] empreinte SHA-256 du bon
  annulee_le [instant] instant de l'annulation
  annulee_par_id [→ users] compte qui l'a annulée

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

estimations_is : l'estimation de l'impôt sur les sociétés et de ses acomptes préparée et enregistrée pour un exercice par le comptable de la société ou par le propriétaire qui t
  formulaire : exercice_id, resultat, resultat_saisi, reintegrations, deductions, taux_reduit_ca, taux_reduit_capital_libere, taux_reduit_detention, ca_250_millions_au_moins, impot_precedent, acomptes_verses
  exercice_id [→ exercices, obligatoire] exercice estimé
  remplace_id [→ estimations_is] estimation enregistrée que celle-ci remplace, qui reste lisible
  resultat [centimes, obligatoire] résultat comptable, lu dans la comptabilité ou saisi
  resultat_saisi [booléen] résultat saisi, la comptabilité n'étant pas tenue dans PILIQI
  reintegrations [centimes] réintégrations saisies
  deductions [centimes] déductions saisies
  taux_reduit_ca [booléen] case cochée : chiffre d'affaires de l'exercice, ramené à douze mois, d'au plus 10 millions d'euros, celui du g
  taux_reduit_capital_libere [booléen] case cochée : capital entièrement libéré
  taux_reduit_detention [booléen] case cochée : capital détenu de manière continue pour 75 % au moins par des personnes physiques ou une société
  ca_250_millions_au_moins [booléen] chiffre d'affaires d'au moins 250 millions d'euros
  impot [centimes, obligatoire] impôt estimé, aux taux de la table datée de l'exercice, le taux réduit seulement avec ses trois cases
  impot_precedent [centimes] impôt du dernier exercice clos, lu au compte 695 ou saisi, dont chaque acompte est le quart ; vide pendant le 
  acomptes_verses [centimes] acomptes versés, lus dans la comptabilité ou notés
  solde [calculé centimes : `impot - acomptes_verses`] solde estimé
  solde_le [jour, obligatoire] date du solde, lue au calendrier fiscal
  proposition [liste(aucune, dispense, limitation)] ne pas verser les acomptes suivants, ou limiter le dernier
  dernier_acompte_limite [centimes] montant auquel se limite le dernier acompte, case « minoration » du relevé cochée
  etat [liste(brouillon, enregistree)] enregistrée, elle se montre à la société et ne change plus
  enregistree_le [instant] enregistrement
  etablie_par_nom [texte, obligatoire] nom de qui l'a préparée, puis de qui l'a enregistrée, à cet instant, suivi, pour un comptable, de son cabinet,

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
  

etats_preuve_facture : état des preuves d'une facture exonérée, à part de la facture, qui ne change plus.
  formulaire : aucune
  facture_id [→ factures, obligatoire] facture exonérée
  etat [liste(a_fournir, incomplete, prouvee, regularisee)] état des preuves, changé dans la transaction de chaque preuve et de chaque annulation
  rappel_rouge_le [jour, obligatoire] jour où le rappel passe d'orange à rouge : le trente et unième après la facture, ou le 11 du mois qui suit la 
  regulariser_le [jour] cent cinquantième jour après la vente, où une vente sans preuve de sortie se régularise ; vide pour une livrai
  avoir_regularisation_id [→ avoirs] avoir qui régularise la vente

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

hebergements : hébergement que loue l'établissement ; sa nature, sa catégorie et sa commune donnent son tarif de taxe de séjour, ses prestations la TVA de sa nuitée.
  formulaire : libelle, nature, categorie, adresse, complement_adresse, code_postal, ville, code_commune, numero_declaration, petit_dejeuner, nettoyage, linge, reception
  libelle [texte, obligatoire] nom de l'hébergement
  nature [liste(palace, hotel, residence, meuble, village_vacances, chambre_hotes, aire_camping_cars, camping, port_plai, obligatoire] une des dix natures de l'article R. 2333-44 du CGCT
  categorie [liste(non_classe, en_attente, une_etoile, deux_etoiles, trois_etoiles, quatre_etoiles, cinq_etoiles), obligatoire] classement
  adresse [texte, obligatoire] adresse de l'hébergement
  complement_adresse [texte] complément de l'adresse
  code_postal [texte, obligatoire] code postal
  ville [texte, obligatoire] ville
  code_commune [texte, obligatoire] code officiel de la commune, qui vote le tarif ; il donne le département des taxes additionnelles
  numero_declaration [texte] numéro de déclaration d'un meublé de tourisme, sans format imposé ; vide : PILIQI avertit
  petit_dejeuner [booléen] petit-déjeuner offert à tout client
  nettoyage [booléen] nettoyage régulier des locaux offert à tout client
  linge [booléen] linge de maison offert à tout client
  reception [booléen] réception de la clientèle offerte à tout client
  retire_le [instant] retrait de l'hébergement, qui ne reçoit plus de séjour ; vide : il est actif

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

inscriptions_oss : les inscriptions de la société au guichet unique (OSS) qu'elle a notées, avec leur date d'effet et leur fin.
  formulaire : demande_le, effet_le, dernier_jour, fin_nature, fin_declaree_le, motif_annulation
  demande_le [jour, obligatoire] date de la demande sur impots.gouv.fr
  effet_le [jour, obligatoire] date d'effet
  notee_par_id [→ users, obligatoire] propriétaire qui l'a notée
  notee_par_nom [texte, obligatoire] son nom à cet instant
  dernier_jour [jour] dernier jour inscrit, veille de la date d'effet de la fin ; vide tant que l'inscription dure
  fin_nature [liste(sortie_demandee, exclusion)] « Sortie demandée » ou « Exclusion par l'administration »
  fin_declaree_le [jour] date où la sortie a été déclarée sur impots.gouv.fr
  interdite_jusqu_au [jour] exclusion pour manquements répétés : date jusqu'à laquelle la société ne peut se réinscrire
  fin_notee_le [instant] note de la fin
  fin_notee_par_id [→ users] propriétaire qui l'a notée
  fin_notee_par_nom [texte] son nom à cet instant
  annulee_le [instant] note faite par erreur, annulée
  annulee_par_id [→ users] propriétaire qui l'a annulée
  annulee_par_nom [texte] son nom à cet instant
  motif_annulation [texte] motif de l'annulation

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

lignes_commande : ligne d'une commande à un fournisseur : un produit suivi en stock ou un texte libre, sa quantité, son prix indicatif et ce que les achats validés en ont reçu.
  formulaire : produit_id, description, reference, quantite, prix_unitaire_ht
  commande_fournisseur_id [→ commandes_fournisseur, obligatoire] commande
  ordre [petit, obligatoire] rang dans la commande
  produit_id [→ produits] produit suivi en stock ; vide pour une ligne libre
  description [texte, obligatoire] désignation
  reference [texte] référence
  quantite [entier] quantité commandée
  prix_unitaire_ht [grand(0,999999999990000)] PU HT indicatif, en millionièmes d'euro
  quantite_recue [entier] quantité reprise par les achats validés, qui peut dépasser la quantité commandée
  reste_a_recevoir [calculé entier : `greatest(quantite - quantite_recue, 0)`, obligatoire] quantité commandée non reçue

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

lignes_modele_repete : ligne d'un modèle répété, au prix de la fiche ou au prix fixé.
  formulaire : produit_id, service_id, quantite, prix_unitaire_ttc, remise_pourcentage, remise_montant
  modele_repete_id [→ modeles_repetes, obligatoire] modèle de la ligne
  ordre [petit, obligatoire] place de la ligne
  produit_id [→ produits] produit ou article fabriqué à facturer
  service_id [→ services] service à facturer
  quantite [entier] quantité de chaque facture
  prix_unitaire_ttc [centimes] PU TTC fixé ; vide : le prix de la fiche le jour du brouillon
  remise_pourcentage [taux(1,10000)] remise fixée en pourcentage
  remise_montant [centimes] remise fixée en euros
  prix_fixe_par_id [→ users] compte autorisé qui a fixé le prix ou la remise
  prix_fixe_par_nom [texte] son nom à cet instant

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

modeles_repetes : modèle d'une facture qui revient, qui prépare un brouillon à chaque date prévue.
  formulaire : client_id, rythme, jour_du_mois, premiere_date, fin_le, nombre_factures, periode, conditions_paiement, notes
  client_id [→ clients, obligatoire] client identifié de l'établissement, jamais le client comptoir
  auteur_id [→ users, obligatoire] compte au nom de qui se prépare chaque brouillon ; qui le modifie le devient
  rythme [liste(mois, trimestre, semestre, annee), obligatoire] rythme des factures
  jour_du_mois [petit] jour de la préparation ; vide : le dernier jour du mois
  premiere_date [jour, obligatoire] première date prévue
  fin_le [jour] dernière date possible ; vide sans date de fin
  nombre_factures [petit] nombre de factures à préparer ; vide sans nombre
  periode [liste(a_echoir, echue), obligatoire] période de la prestation : elle commence à la date prévue, ou finit la veille
  conditions_paiement [texte] conditions de paiement reprises sur chaque brouillon
  notes [texte] texte libre repris sur chaque brouillon
  statut [liste(actif, suspendu, arrete)] actif, suspendu, ou arrêté à la main ou à sa fin
  prochaine_date [jour] prochain brouillon à préparer, avancé dans la transaction de chaque préparation ; vide pour un modèle arrêté
  a_revoir [liste(client_archive, client_anonymise, client_limite, fiche_indisponible, auteur_sans_droit)] raison pour laquelle le brouillon prévu n'a pas pu se préparer ; vidée à la correction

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

paiements_oss : chaque paiement noté d'une déclaration du guichet unique (OSS) ; une correction est une nouvelle note, qui remplace celle qu'elle désigne.
  formulaire : paye_le, montant, reference_virement, motif
  declaration_id [→ declarations_fiscales, obligatoire] déclaration notée en vigueur quand le paiement se note
  trimestre [jour, obligatoire] premier jour de son trimestre ; les paiements d'un trimestre comptent pour toutes les versions de sa déclarati
  paye_le [jour, obligatoire] date du paiement
  montant [centimes, obligatoire] montant payé ; zéro pour une note qui en annule une autre
  reference_virement [texte, obligatoire] référence du virement, qui cite le numéro de référence unique de la déclaration
  remplace_id [→ paiements_oss] note que celle-ci remplace, d'une autre déclaration s'il le faut ; seule une note que rien ne remplace compte
  motif [texte] motif de la correction
  notee_par_nom [texte, obligatoire] nom de qui l'a noté, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société »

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

pieces_internes : la pièce interne qui justifie une écriture saisie, avec son libellé et son calcul.
  formulaire : date_piece, libelle, calcul
  exercice_id [→ exercices, obligatoire] exercice de l'écriture qu'elle justifie
  rang [entier, obligatoire] rang dans l'exercice, sans trou
  numero [texte, obligatoire] « PI-2027-0001 » : année du dernier jour de l'exercice, puis rang ; il devient `PieceRef`
  date_piece [jour, obligatoire] date de la pièce ; elle devient `PieceDate`
  libelle [texte, obligatoire] libellé
  calcul [texte, obligatoire] calcul ou explication qui justifie l'écriture
  ecrite_par_nom [texte, obligatoire] nom de qui l'écrit, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société »

pieces_verification : un fichier déposé pour qu'un opérateur de l'éditeur examine une inscription qui n'a pas reçu son courrier.
  formulaire : nature
  depot [petit, obligatoire] premier dépôt, ou le seul nouveau dépôt permis
  nature [liste(extrait, piece_identite), obligatoire] extrait Kbis ou du registre national de moins de trois mois, ou pièce d'identité du représentant légal
  nom [texte] nom du fichier, réécrit avec l'extension de son type ; vidé avec lui
  format [liste(pdf, jpeg, png), obligatoire] type lu dans le contenu du fichier
  taille [entier, obligatoire] taille en octets, 10 Mo au plus
  chemin [texte] clé tirée au hasard du fichier chiffré dans le stockage ; vidée avec lui
  empreinte [texte, obligatoire] empreinte SHA-256 du fichier reçu
  deposee_par_id [→ users, obligatoire] propriétaire qui l'a déposée
  deposee_par_nom [texte, obligatoire] son nom à cet instant
  effacee_le [instant] effacement du fichier

place_documents : place utilisée par les documents déposés d'une société, et état de ses deux alertes ; la ligne naît avec la société et ne se change que par trois fonctions de l
  formulaire : aucune
  place_utilisee [grand(0,9223372036854775807)] place utilisée, en octets
  seuil_80_le [instant] instant où la place a atteint 80 % de la place comprise ; vidé, et l'alerte prête à repartir, quand elle repas
  seuil_plein_le [instant] instant où la place a été dite pleine ; vidé de même
  seuil_plein_cause [liste(envoi_refuse, envoi_du_comptable, fin_de_stockage)] ce qui l'a dite pleine, dont dépend le texte de l'alerte

plaquettes : la plaquette d'un exercice, composée par l'équipe du dossier depuis les comptes arrêtés et l'attestation, « Projet » tant que celle-ci n'est pas signée, puis re
  formulaire : exercice_clos_le, detail, soldes, commentaires
  dossier_id [→ dossiers_cabinet, obligatoire] dossier
  lien_id [→ liens_cabinet, obligatoire] lien par lequel elle se remet
  client_societe_id [→ societes, obligatoire] société cliente de ce lien
  exercice_clos_le [jour, obligatoire] date de clôture de l'exercice, qui le désigne chez le client
  comptes_uuid [uuid, obligatoire] comptes annuels arrêtés qu'elle lit, ligne de la société cliente
  comptes_empreinte [texte, obligatoire] empreinte du PDF de ces comptes
  attestation_id [→ attestations] attestation de présentation signée ; vide : « Projet »
  detail [booléen] section cochée : détail du bilan et du compte de résultat, avec l'exercice précédent
  soldes [booléen] section cochée : soldes intermédiaires de gestion
  commentaires [texte] page de commentaires du cabinet ; vide : section non cochée
  composee_par_id [→ users, obligatoire] collaborateur comptable, chef de mission ou signataire qui l'a composée
  composee_par_nom [texte, obligatoire] son nom à cet instant
  pdf_chemin [texte] PDF définitif, clé tirée au hasard dans l'espace du cabinet
  pdf_empreinte [texte] empreinte SHA-256 de ce PDF
  remise_le [instant] « Remettre au client » ; elle ne change plus
  remise_par_id [→ users] chef de mission ou signataire qui la remet
  remise_par_nom [texte] son nom à cet instant
  remplace_id [→ plaquettes] plaquette remise que celle-ci remplace, qui reste lisible

preuves_operation : preuve d'export ou de livraison d'une facture exonérée, ou annulation d'une preuve notée par erreur.
  formulaire : type, reference, date_document, etablie_par, motif
  facture_id [→ factures, obligatoire] facture exonérée que la preuve justifie
  sorte [liste(preuve, annulation)] preuve notée, ou annulation d'une preuve notée par erreur
  type [liste(mrn, dau, cn23, transport_jusqu_a_destination, declaration_importation, document_surveillance, document_] type du document, dans la liste que permet la nature de la facture
  reference [texte] référence du document
  date_document [jour] date du document, au plus tard le jour de la saisie
  etablie_par [texte] qui l'a délivré
  preuve_annulee_id [→ preuves_operation] preuve que cette ligne annule
  motif [texte] motif de l'annulation
  auteur_id [→ users, obligatoire] compte qui note la preuve ou l'annulation
  auteur_nom [texte, obligatoire] son nom à cet instant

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

tarifs_taxe_sejour : tarif de la taxe de séjour au réel que l'établissement a confirmé pour une commune, une nature, une catégorie et une période, avec ses taxes additionnelles.
  formulaire : code_commune, nature, categorie, du, au, tarif, taux, plafond, departementale_taux, departementale_du, idf_grands_projets_taux, idf_grands_projets_du, idf_mobilites_taux, idf_mobilites_du, lignes_nouvelles_taux, lignes_nouvelles_du
  code_commune [texte, obligatoire] commune du tarif, celle de l'hébergement
  nature [liste(palace, hotel, residence, meuble, village_vacances, chambre_hotes, aire_camping_cars, camping, port_plai, obligatoire] nature de l'hébergement
  categorie [liste(non_classe, en_attente, une_etoile, deux_etoiles, trois_etoiles, quatre_etoiles, cinq_etoiles), obligatoire] classement de l'hébergement
  du [jour, obligatoire] premier jour du tarif
  au [jour, obligatoire] dernier jour du tarif, dans la même année civile, celle du barème
  tarif [centimes] tarif voté par personne et par nuit, hors taxes additionnelles ; vide pour un taux
  taux [taux(100,500)] taux voté d'un hébergement non classé, de 1 % à 5 %
  plafond [centimes] plafond du taux, le tarif le plus élevé adopté par la délibération
  limite_appliquee [centimes] limite du barème que la loi applique à la place d'un tarif voté hors barème et confirmé ; vide : le tarif voté
  source [liste(catalogue, saisie), obligatoire] tarif du catalogue de la DGFiP confirmé, ou saisi à la main
  source_reference [texte] référence et date de lecture du catalogue
  departementale_taux [taux(1,30000)] taxe du département ou de la métropole de Lyon, 10 % ; vide : pas confirmée
  departementale_du [jour] son début
  idf_grands_projets_taux [taux(1,30000)] taxe d'Île-de-France de L. 2531-17, 15 % ; vide : pas confirmée
  idf_grands_projets_du [jour] son début
  idf_mobilites_taux [taux(1,30000)] taxe d'Île-de-France de L. 2531-18, 200 % ; vide : pas confirmée
  idf_mobilites_du [jour] son début
  lignes_nouvelles_taux [taux(1,30000)] taxe de L. 4332-4, L. 4332-5 ou L. 4332-6 selon le département, 34 % ; vide : pas confirmée
  lignes_nouvelles_du [jour] son début
  retire_le [instant] retrait d'un tarif saisi par erreur ; les documents émis gardent le leur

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

transmissions_propriete : une demande de transmission de la propriété, du propriétaire ou d'un transfert forcé de l'éditeur, et son issue.
  formulaire : destinataire_id, adresse
  demandee_par_id [→ users] propriétaire qui transmet ; vide pour un transfert forcé
  recuperation_id [→ recuperations_propriete] transfert forcé décidé par l'éditeur, qui a créé cette transmission
  destinataire_id [→ users, obligatoire] compte qui devient propriétaire en acceptant
  adresse [texte, obligatoire] adresse où part le lien, qui devient l'adresse de connexion du nouveau propriétaire
  jeton_hache [texte] secret : empreinte SHA-256 du lien, comparée en temps constant, sans unicité
  expire_le [instant, obligatoire] fin du lien : 24 heures après son envoi, sept jours pour le compte nouveau d'un transfert forcé
  annulee_le [instant] annulation par le propriétaire, par une nouvelle demande ou par la clôture de l'inscription
  acceptee_le [instant] acceptation : la propriété passe à cet instant

travaux_conseil : une note de conseil du cabinet dans un dossier ; elle se remet au client comme pièce jointe d'un échange.
  formulaire : titre, texte
  dossier_id [→ dossiers_cabinet, obligatoire] dossier
  titre [texte, obligatoire] objet de la note
  texte [texte, obligatoire] note
  redigee_par_id [→ users, obligatoire] auteur
  redigee_par_nom [texte, obligatoire] son nom à cet instant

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

Tables sans saisie, dont les colonnes viennent du calcul : 
