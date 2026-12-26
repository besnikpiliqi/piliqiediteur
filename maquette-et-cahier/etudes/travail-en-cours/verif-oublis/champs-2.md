
# cabinet/banque

## « Affecter » (comptable 164, comptable 166, comptable 165)
fait : Affecte l’opération au compte ou au document choisi, par une écriture validée.
tables : operations_bancaires, ecritures, lignes_ecriture, lettrages, lignes_lettrage, lignes_a_lettrer, soldes_comptes_jour, paiements, versements_prestataire, factures_achat, totaux_a_payer, comptes_bancaires_societe, comptes
champs : champ: ? ; textarea: Motif de la mise en attente

## « Enregistrer la règle » (comptable 150, comptable 151, comptable 152)
fait : Crée ou change une règle d’affectation du dossier, dans une nouvelle version.
tables : regles_affectation
champs : champ: Nom ; select: Sens ; champ: Texte 1 ; champ: Texte 2 (facultatif) ; champ: Texte 3 (facultatif) ; select: Montant ; champ: Compte proposé ; champ: Compte auxiliaire ; champ: Libellé de l’écriture (facultatif)

## « Mettre en attente » (comptable 158)
fait : Met l’opération au compte d’attente 4711, avec un motif écrit.
tables : operations_bancaires, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer
champs : champ: ? ; textarea: Motif de la mise en attente

# cabinet/comptes

## « Lettrer » (comptable 203, comptable 201, comptable 202)
fait : Lettre les lignes cochées d’un même compte et d’un même auxiliaire.
tables : lettrages, lignes_lettrage, lignes_a_lettrer
champs : case: Choisir la ligne

## « Envoyer la question à la société » (comptable 203)
fait : Pose à la société la question du dossier, qui lui demande de relancer.
tables : questions_dossier
champs : textarea: Votre question à la société

## « Délettrer » (comptable 201, comptable 202)
fait : Annule le lettrage par une nouvelle ligne, l’historique restant entier.
tables : lettrages, lignes_a_lettrer
champs : case: Choisir la ligne

# cabinet/fiche

## « Mettre fin au lien » (comptable 53, comptable 49, comptable 50)
fait : Met fin au lien, avec la double authentification : le dossier passe « au lien terminé ».
tables : liens_cabinet, dossiers_cabinet, relations_dossier, enregistrements_fiscaux, tetes_registre_fiscal, traces_evenements, exercices, demandes_documents, questions_dossier, questions_pieces, fils_messages, telechargements_documents, honoraires_a_facturer
champs : case: Factures : voir toutes celles de l’établissement ; case: Paiements : voir ; case: Avoirs : voir ; case: Clôtures de caisse : voir toutes celles de l’établissement ; case: Factures d’achat : voir ; case: Avoirs fournisseur : voir ; case: Charges : voir, ajouter, saisir et valider ; case: Documents : télécharger les documents par période (ZIP ou CSV)

# cabinet/honoraires-a-facturer

## « Mettre de côté » (comptable 458, comptable 462, comptable 460)
fait : Met la ligne de côté, avec un motif.
tables : honoraires_a_facturer
champs : champ: Motif

## « Ajouter les honoraires » (comptable 465)
fait : Ajoute un travail en plus ou un honoraire lié à un résultat, avec la date et la pièce de l’accord.
tables : honoraires_a_facturer, pieces_dossier, place_documents
champs : select: Dossier lié ; select: Mission ; champ: Période ; case: Travail en plus ; case: Honoraire complémentaire lié à un résultat La loi interdit cet honoraire pour ce ; champ: Montant HT ; champ: Date de l’accord écrit

## « Noter la répartition » (etablissement 398)
fait : Note une seule fois la part rendue et la part gardée d’une provision non imputée.
tables : repartitions_provisions, factures, recus_paiement, dossiers_cabinet
champs : champ: Part rendue au client ; champ: Part gardée pour des honoraires facturés hors de PILIQI

# cabinet/identification-du-client

## « Enregistrer la revue » (comptable 65)
fait : Enregistre la revue annuelle : garder ou ne pas garder la mission, et date la suivante.
tables : vigilances_lcbft
champs : case: Garder la mission ; case: Ne pas garder la mission

## « Envoyer pour signature » (comptable 68, comptable 69, comptable 67)
fait : Le signataire signe la lettre de mission et l’envoie au client.
tables : lettres_mission
champs : case: Mandat de télétransmission (EDI) sur impots.gouv ; case: Accès à l’espace professionnel (avis de CFE, compte fiscal) ; case: Mandat SEPA pour les honoraires

## « Enregistrer l’identification » (comptable 69)
fait : Enregistre l’identification du client, son bénéficiaire effectif, le niveau de risque et les pièces.
tables : vigilances_lcbft, beneficiaires_effectifs, pieces_dossier, place_documents
champs : champ: Identité légale du client ; champ: Date réelle de l’identification ; champ: Bénéficiaire effectif ; select: Niveau de risque ; case: Personne politiquement exposée ou pays listé Accepter la mission demande alors l ; select: Décision

## « Enregistrer » (comptable 64)
fait : Note la date de fin de la relation, ou que la relation continue hors de PILIQI.
tables : relations_dossier
champs : case: La relation a pris fin le ; champ: Date de fin ; case: La relation continue hors de PILIQI

## « Refuser la mission » (comptable 70, comptable 70)
fait : Refuse la mission : le lien prend fin et les cinq ans de la vigilance partent de cette date.
tables : liens_cabinet, dossiers_cabinet, relations_dossier, enregistrements_fiscaux, tetes_registre_fiscal, traces_evenements, exercices, demandes_documents, questions_dossier, questions_pieces, fils_messages, telechargements_documents, honoraires_a_facturer
champs : champ: Date du refus ; textarea: Motif ; case: Factures : voir toutes celles de l’établissement ; case: Paiements : voir ; case: Avoirs : voir ; case: Clôtures de caisse : voir toutes celles de l’établissement ; case: Factures d’achat : voir ; case: Avoirs fournisseur : voir ; case: Charges : voir, ajouter, saisir et valider ; case: Documents : télécharger les documents par période (ZIP ou CSV)

## « Donner mon accord » (comptable 68, comptable 68)
fait : Le responsable du dispositif ou le propriétaire donne l’accord qu’exige une personne politiquement exposée ou un pays listé.
tables : vigilances_lcbft
champs : case: Mandat de télétransmission (EDI) sur impots.gouv ; case: Accès à l’espace professionnel (avis de CFE, compte fiscal) ; case: Mandat SEPA pour les honoraires

## « Désigner » (comptable 66)
fait : Bouton de la page du fond : désigne le responsable du dispositif anti-blanchiment (action de `cabinet/membres-et-equipes`).
tables : cabinets
champs : champ: Faible (mois) ; champ: Moyen (mois) ; champ: Élevé (mois)

## « Enregistrer les délais » (comptable 66)
fait : Enregistre le délai de revue de chaque niveau de risque.
tables : reglages_cabinet
champs : champ: Faible (mois) ; champ: Moyen (mois) ; champ: Élevé (mois)

# commun/cloche

## « Annuler la nomination » (connexion 137)
fait : Bouton de la page du fond (tableau de bord de la société) : annule la nomination d’un responsable, qui retrouve son rôle et ses cases d’avant (action de `societe/comptes`).
tables : affectations, autorisations_affectations
champs : select: Période ; select: Établissement ; case: Comparer avec l’année précédente ; select: Ajouter un graphique ; select: Type du graphique

## « Garder » (connexion 137)
fait : Bouton de la page du fond (tableau de bord de la société) : garde la nomination d’un responsable (action de `societe/comptes`).
tables : affectations
champs : select: Période ; select: Établissement ; case: Comparer avec l’année précédente ; select: Ajouter un graphique ; select: Type du graphique

# editeur/ouvertures

## « Produire l’export » (editeur 122, editeur 122, editeur 123)
fait : Produit l’export limité à ce que la réquisition désigne, avec son empreinte.
tables : ouvertures_editeur
champs : select: Données désignées par l’autorité ; case: Numéro ; case: Date ; case: Total ; case: Client ; champ: Du ; champ: Au

## « Noter la prolongation » (editeur 123)
fait : La fenêtre « Prolonger l’interdiction » note la nouvelle date, avec la pièce de l’autorité et le code de l’opérateur.
tables : ouvertures_editeur
champs : champ: Cachée jusqu’au (nouvelle date) ; champ: Pièce de l’autorité (obligatoire)

# etablissement/caisse

## « Ajouter un produit » (etablissement 93, etablissement 94, etablissement 95)
fait : Ajoute le produit au panier en cours du vendeur.
tables : paniers_caisse
champs : champ: Scanner ou taper une référence ; select: Mode ; champ: Montant € ; champ: ? ; champ: Quantite ; champ: puht0 ; champ: PU TTC ; champ: TVA % ; champ: Remise % ; case: TVA sur le prix total ; select: Reprise à imputer La reprise règle cette vente au plus de son montant, le jour m ; case: Client sans domicile fiscal en France, qui n’achète pas pour son activité profes ; champ: Quantité ; select: Mode de la vente Le mode de la vente s’applique à chacune de ses lignes et leur  ; champ: 0 ; champ: puht1

## « Ajouter un service » (etablissement 93, etablissement 94, etablissement 95)
fait : Ajoute le service au panier en cours du vendeur.
tables : paniers_caisse
champs : champ: Scanner ou taper une référence ; select: Mode ; champ: Montant € ; champ: ? ; champ: Quantite ; champ: puht0 ; champ: PU TTC ; champ: TVA % ; champ: Remise % ; case: TVA sur le prix total ; select: Reprise à imputer La reprise règle cette vente au plus de son montant, le jour m ; case: Client sans domicile fiscal en France, qui n’achète pas pour son activité profes ; champ: Quantité ; select: Mode de la vente Le mode de la vente s’applique à chacune de ses lignes et leur  ; champ: 0 ; champ: puht1

## « Encaisser » (etablissement 93, etablissement 94, etablissement 95)
fait : Émet le ticket, ou la facture, du panier avec ses paiements, sort le stock et vide le panier ; la première vente ouvre la caisse du vendeur.
tables : factures, lignes_facture, sequences_documents, paiements, paiement_allocations, enregistrements_fiscaux, tetes_registre_fiscal, clotures_caisse_personnelles, clotures_caisse_personnelles_paiements, paniers_caisse, mouvements_stock, produits, totaux_stock_jour, totaux_ventes_jour, totaux_ventes_taux_jour, totaux_clients_jour, totaux_produits_jour, totaux_factures_jour, totaux_encaissements_jour, totaux_a_encaisser, totaux_avoirs_ouverts, totaux_micro_jour, totaux_ventes_union_mois, repartitions_encaissements, transmissions_pdp, etats_preuve_facture, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer, totaux_pieces_jour, sejours, lignes_sejour, totaux_depots_jour, avoirs, periodes_taxe_sejour, contrats_depot, factures_achat, lignes_achat, taux_factures_achat, totaux_achats_jour, traces_evenements
champs : champ: Scanner ou taper une référence ; select: Mode ; champ: Montant € ; champ: ? ; champ: Quantite ; champ: puht0 ; champ: PU TTC ; champ: TVA % ; champ: Remise % ; case: TVA sur le prix total ; select: Reprise à imputer La reprise règle cette vente au plus de son montant, le jour m ; case: Client sans domicile fiscal en France, qui n’achète pas pour son activité profes ; champ: Quantité ; select: Mode de la vente Le mode de la vente s’applique à chacune de ses lignes et leur  ; champ: 0 ; champ: puht1

## « Valider le séjour » (etablissement 93, etablissement 94, etablissement 118)
fait : Ajoute au panier les nuitées saisies et leur taxe de séjour.
tables : paniers_caisse
champs : select: Hébergement ; champ: Arrivée ; champ: Départ ; champ: Personnes ; champ: Prix de la nuitée TTC (€) ; champ: Mineurs ; champ: Saisonniers employés dans la commune ; champ: Hébergement d’urgence ou relogement temporaire ; champ: Loyer sous le seuil de la commune ; champ: Domicilié dans la commune ; case: Taxe collectée par la plateforme Le document n’a alors pas de ligne « Taxe de sé ; champ: Formule chambre et petit-déjeuner, TTC (€) ; champ: Nom de la plateforme

## « Abandonner la vente » (etablissement 57, etablissement 58, etablissement 59)
fait : Vide le panier et inscrit la vente abandonnée au journal des événements.
tables : paniers_caisse, enregistrements_fiscaux, tetes_registre_fiscal, traces_evenements
champs : champ: Scanner ou taper une référence ; champ: ? ; champ: Quantite ; champ: puht0 ; champ: PU TTC ; champ: TVA % ; champ: Remise % ; case: TVA sur le prix total ; select: Mode ; champ: Montant € ; select: Reprise à imputer La reprise règle cette vente au plus de son montant, le jour m ; case: Client sans domicile fiscal en France, qui n’achète pas pour son activité profes ; champ: Quantité ; select: Mode de la vente Le mode de la vente s’applique à chacune de ses lignes et leur  ; champ: 0 ; champ: puht1

## « Mettre sur la chambre » (etablissement 80, etablissement 75)
fait : Confirmé, porte le panier sur la note du séjour choisi, sans rien encaisser.
tables : lignes_sejour, sejours, paniers_caisse
champs : select: Séjour en cours ; champ: Scanner ou taper une référence ; champ: ? ; champ: Quantité ; champ: PU TTC ; select: Mode ; champ: Montant €

## « Choisir Marron » (etablissement 96)
fait : Ajoute au panier la déclinaison choisie.
tables : paniers_caisse
champs : case: Noir · 6 CCU-IP15-NOI 29,90 € ; case: Marron · 4 CCU-IP15-MAR 29,90 € ; case: Bleu · 3 CCU-IP15-BLE 29,90 €

## « Choisir cette déclinaison » (etablissement 97)
fait : Ajoute au panier la déclinaison choisie.
tables : paniers_caisse
champs : champ: Chercher un produit

## « Choisir Bleu » (etablissement 98)
fait : Ajoute au panier la déclinaison choisie.
tables : paniers_caisse
champs : case: Noir · 6 CCU-IP15-NOI 29,90 € ; case: Marron · 4 CCU-IP15-MAR 29,90 € ; case: Bleu · 0 CCU-IP15-BLE · aucune en stock 29,90 €

## « Appliquer 5 % » (etablissement 86)
fait : Applique la remise de fidélité au panier.
tables : paniers_caisse
champs : champ: Scanner ou taper une référence ; champ: ? ; champ: Quantite ; champ: puht0 ; champ: PU TTC ; champ: TVA % ; champ: Remise % ; champ: puht1 ; champ: 0 ; select: Mode ; champ: Montant €

## « Valider » (etablissement 106, etablissement 107, etablissement 108)
fait : Garde le choix de remise du ticket et l’envoie par e-mail s’il est demandé.
tables : factures, envois_documents
champs : case: Imprimer Ticket de caisse, au format réglé dans les réglages de la caisse. ; case: Envoyer par e-mail À l’adresse que le client donne. ; case: Pas de ticket Le client n’en demande pas. ; champ: Adresse e-mail du client ; champ: Nom du client sur la note facultatif

## « Mettre en attente » (etablissement 69, etablissement 96, etablissement 97)
fait : Garde le panier en attente sous un nom libre.
tables : paniers_caisse
champs : champ: Scanner ou taper une référence ; champ: ? ; champ: Quantite ; champ: puht0 ; champ: PU TTC ; champ: TVA % ; champ: Remise % ; select: Mode ; champ: Montant € ; champ: 0 ; champ: puht1

## « Ouvrir la table » (etablissement 113, etablissement 114)
fait : Ouvre une table : un panier en attente, vide, nommé par son numéro.
tables : paniers_caisse
champs : champ: Numéro de la table ; champ: Couverts

## « Envoyer par e-mail » (etablissement 104, etablissement 105)
fait : Envoie le ticket retrouvé à l’adresse du client.
tables : envois_documents
champs : champ: N° du ticket ; champ: Jour ; champ: Montant TTC (€)

# etablissement/clients

## « Choisir un fichier » (etablissement 161, etablissement 162, etablissement 165)
fait : Contrôle le fichier déposé et en montre l’aperçu ligne par ligne, sans créer aucune fiche.
tables : imports_fichiers, lignes_import_fichier
champs : case: L’ancien logiciel de la société Vos propres clients : rien de plus à faire. ; case: Une autre entreprise dont vous reprenez l’activité Vous nommez cette entreprise. ; champ: Nom de l’entreprise source ; case: J’ai lu : j’informerai ces clients dans le mois et je n’importerai que mes clien

## « Exporter ses données » (etablissement 142, etablissement 139, etablissement 179)
fait : Prépare la fiche et les documents du client, en CSV et en PDF dans un ZIP, inscrit au journal d’audit.
tables : exports_personnes
champs : case: Je confirme l’anonymisation de cette fiche d’entrepreneur individuel : la confir

## « Anonymiser la fiche » (etablissement 142, etablissement 139, etablissement 178)
fait : La confirmation remplace les données d’identité du client particulier par des valeurs neutres, sans supprimer la fiche.
tables : clients
champs : case: Je confirme l’anonymisation de cette fiche d’entrepreneur individuel : la confir

## « Archiver » (etablissement 135, etablissement 139, etablissement 136)
fait : Archive la fiche du client.
tables : clients
champs : champ: Nom * ; case: Particulier Nom, téléphone et e-mail suffisent. ; case: Professionnel Ses identifiants et son adresse dès la création. ; champ: Pays * ; case: Oui ; champ: SIREN * ; champ: SIRET ; champ: N° TVA intracommunautaire ; champ: Autre identifiant (entreprise étrangère) * ; champ: Adresse ; champ: Complément d’adresse ; champ: Code postal ; champ: Ville ; champ: Téléphone ; champ: E-mail ; champ: Délai de paiement (jours) ; select: Mode de paiement préféré ; case: Cinq salariés au plus, achat hors de son activité principale ; textarea: Notes ; case: Préfère recevoir ses factures sur papier

## « Limiter l’utilisation » (etablissement 139, etablissement 136, etablissement 140)
fait : Limite l’utilisation des données de la fiche.
tables : clients
champs : case: Exactitude contestée ; case: Traitement illicite : la personne refuse l’effacement ; case: Données gardées pour un droit en justice de la personne ; case: Opposition en cours d’examen

## « Noter la demande » (etablissement 141)
fait : Note la demande de la personne sur ses données, avec sa nature, sa date de réception et son canal.
tables : demandes_personnes
champs : case: Accès ; case: Rectification ; case: Effacement ; case: Limitation ; case: Opposition ; case: Portabilité

## « Créer » (etablissement 143, etablissement 144, etablissement 148)
fait : Crée la fiche du client.
tables : clients
champs : champ: Nom * ; case: Particulier Nom, téléphone et e-mail suffisent. ; case: Professionnel Ses identifiants et son adresse dès la création. ; select: Pays ou territoire * ; select: Statut * ; case: Oui ; champ: SIREN * ; champ: SIRET * ; champ: N° TVA intracommunautaire ; champ: Autre identifiant (entreprise étrangère) * ; champ: Code service ; champ: Nom du contact ; champ: Adresse ; champ: Complément d’adresse ; champ: Code postal ; champ: Ville ; champ: Téléphone ; champ: E-mail ; champ: Délai de paiement (jours) ; case: Fin de mois ; select: Mode de paiement préféré ; textarea: Notes i Notez ce qui sert à la vente. N’écrivez ni santé, ni opinion, ni jugemen ; champ: SIRET ; case: Livrer à une autre adresse ; champ: Adresse de livraison ; case: Adresse de facturation différente ; champ: Adresse de facturation ; champ: N° d’identification TGCA

## « Créer & Ajouter un autre » (etablissement 143, etablissement 144, etablissement 148)
fait : Crée la fiche du client et rouvre un formulaire vide.
tables : clients
champs : champ: Nom * ; case: Particulier Nom, téléphone et e-mail suffisent. ; case: Professionnel Ses identifiants et son adresse dès la création. ; select: Pays ou territoire * ; select: Statut * ; case: Oui ; champ: SIREN * ; champ: SIRET * ; champ: N° TVA intracommunautaire ; champ: Autre identifiant (entreprise étrangère) * ; champ: Code service ; champ: Nom du contact ; champ: Adresse ; champ: Complément d’adresse ; champ: Code postal ; champ: Ville ; champ: Téléphone ; champ: E-mail ; champ: Délai de paiement (jours) ; case: Fin de mois ; select: Mode de paiement préféré ; textarea: Notes i Notez ce qui sert à la vente. N’écrivez ni santé, ni opinion, ni jugemen ; champ: SIRET ; case: Livrer à une autre adresse ; champ: Adresse de livraison ; case: Adresse de facturation différente ; champ: Adresse de facturation ; champ: N° d’identification TGCA

## « Sauvegarder les modifications » (etablissement 157, etablissement 158)
fait : Enregistre les changements de la fiche.
tables : clients
champs : champ: Nom * ; case: Particulier Nom, téléphone et e-mail suffisent. ; case: Professionnel Ses identifiants et son adresse dès la création. ; champ: Pays * ; case: Oui ; champ: SIREN * ; champ: SIRET ; champ: N° TVA intracommunautaire ; champ: Autre identifiant (entreprise étrangère) * ; champ: Adresse ; champ: Complément d’adresse ; champ: Code postal ; champ: Ville ; champ: Téléphone ; champ: E-mail ; champ: Délai de paiement (jours) ; select: Mode de paiement préféré ; case: Cinq salariés au plus, achat hors de son activité principale ; textarea: Notes ; case: Préfère recevoir ses factures sur papier

## « Enregistrer le n° » (etablissement 176, etablissement 175, etablissement 177)
fait : Enregistre le numéro d’identification TGCA du client.
tables : clients
champs : champ: N° d’identification TGCA ; champ: Motif de l’annulation

## « Noter un engagement » (etablissement 176, etablissement 175, etablissement 177)
fait : Note l’engagement remis par le client professionnel, avec sa pièce.
tables : engagements_clients, pieces_fiche_stock, fichiers_en_controle
champs : champ: N° d’identification TGCA ; champ: Motif de l’annulation

## « Annuler l’engagement » (etablissement 176)
fait : Annule un engagement noté par erreur, par une annulation tracée.
tables : engagements_clients
champs : champ: N° d’identification TGCA ; champ: Motif de l’annulation

## « Créer la fiche » (etablissement 184)
fait : Crée, dans l’établissement d’un cabinet, la fiche du client d’un dossier au lien en cours, avec son identité légale.
tables : clients, etablissements_facturation_dossier
champs : case: 0388 · Dr A. K. SIREN 003 344 553 5 rue des Lilas, 63000 Clermont-Ferrand

# etablissement/factures-et-devis

## « Déposer un logo » (etablissement 1147, etablissement 1154, etablissement 1155)
fait : Contrôle et enregistre le logo de l’établissement, imprimé sur ses documents.
tables : pieces_fiche_stock, fichiers_en_controle
champs : champ: Délai de paiement par défaut * jours L’échéance d’une facture est sa date d’émis ; case: Dépannage, réparation ou entretien à domicile ; champ: Prix du devis € TTC Vide : le devis est gratuit. Sinon, ce prix est annoncé au c ; champ: Validité par défaut des devis jours Proposée sur chaque nouveau devis : la date  ; textarea: Conditions de paiement par défaut Paiement par carte, virement ou chèque, à la l

## « Enregistrer » (etablissement 1147, etablissement 1148, etablissement 1149)
fait : Enregistre le délai de paiement et sa case « Fin de mois », la validité et les conditions de paiement des devis, le dépannage à domicile et la retenue de garantie par défaut.
tables : etablissements
champs : champ: Délai de paiement par défaut * jours L’échéance d’une facture est sa date d’émis ; case: Dépannage, réparation ou entretien à domicile ; champ: Prix du devis € TTC Vide : le devis est gratuit. Sinon, ce prix est annoncé au c ; champ: Validité par défaut des devis jours Proposée sur chaque nouveau devis : la date  ; textarea: Conditions de paiement par défaut Paiement par carte, virement ou chèque, à la l ; champ: Taux de retenue de garantie par défaut % Au plus 5 % du TTC de chaque situation  ; select: Mode par défaut Un chantier peut en changer à son ouverture. ; case: Fin de mois ; champ: Délai de paiement par défaut * jours Entre professionnels, le délai de paiement 

# etablissement/lien-du-devis

## « Refuser le devis » (etablissement 235, etablissement 236, etablissement 239)
fait : Enregistre le refus du client, une seule fois.
tables : liens_des_devis, devis
champs : champ: Nom et prénom ; case: Bon pour accord Je valide le devis ci-dessus aux conditions indiquées. ; case: Je demande que la prestation commence avant la fin du délai de rétractation Si j

## « Confirmer la rétractation » (etablissement 242, etablissement 245)
fait : Enregistre la rétractation du particulier et lui envoie l’accusé de réception.
tables : liens_des_devis, devis, envois_documents
champs : champ: Nom et prénom ; champ: Devis concerné ; champ: Adresse e-mail où recevoir l’accusé de réception

# etablissement/produits

## « Créer » (etablissement 719, etablissement 720, etablissement 722)
fait : Crée la fiche d’un produit avec son prix de vente.
tables : produits, prix_de_vente, sequences_documents
champs : champ: Référence Laissez vide pour une référence générée automatiquement. ; champ: Code-barres ; champ: Nom * ; champ: Taille ; champ: Couleur ; champ: Prix de vente TTC * € ; select: Taux de TVA (%) * ; select: Fournisseur Celui de sa dernière facture d’achat validée ; vous pouvez le change ; select: TGCA (%) * ; case: Formule à prix unique d’un hébergement

## « Sauvegarder les modifications » (etablissement 717, etablissement 718, etablissement 729)
fait : Enregistre la fiche modifiée et, s’il change, son nouveau prix de vente.
tables : produits, prix_de_vente
champs : champ: Référence La référence ne change plus après la création. ; champ: Code-barres ; champ: Nom * ; champ: Taille ; champ: Couleur ; select: Catégorie Les catégories non archivées de cet établissement. ; select: Unité de vente Une liste fermée d’unités entières ; « unité » par défaut. ; champ: Quantité nette Facultative : sert seulement au prix au kilogramme, au litre ou a ; select: Unité de mesure Facultative : jamais la quantité vendue. ; champ: Prix de vente TTC * € ; select: Taux de TVA (%) * ; champ: Seuil d’alerte Une alerte part quand le stock descend à ce niveau. ; select: Fournisseur Celui de sa dernière facture d’achat validée ; vous pouvez le change ; champ: Éco-contribution DEEE (TTC) € Comprise dans le prix de vente. ; champ: Copie privée (TTC) € Comprise dans le prix de vente ; une remise ne la réduit pa ; case: Denrée alimentaire ou aliment pour animaux de compagnie revendu en l’état au con ; case: Prix imposé (livre) ; case: Suivre le stock ; select: Fournisseur Celui de sa dernière facture d’achat validée. Il change avec un nouv ; champ: Code-barres Ce code-barres est déjà celui de Câble USB-C 1 m : vérifiez avant d’

## « Rattacher » (etablissement 711, etablissement 787)
fait : Rattache la fiche choisie à un modèle.
tables : produits
champs : select: Modèle ; champ: Nom du modèle

## « Enregistrer le brouillon » (etablissement 751, etablissement 752, etablissement 753)
fait : Enregistre la fiche de comptage ou de casse en brouillon.
tables : fiches_stock, lignes_fiche_stock
champs : champ: Numéro Série CMP- de l’établissement, sans trou, donnée à la validation. ; select: Type ; champ: Catégorie ou zone Une catégorie ou une zone écrite : « Réserve », « Vitrine 2 ». ; champ: Motif ; case: Masquer les quantités du livre Qui compte ne voit pas la quantité du livre ; qui ; champ: Code-barres ou référence ; champ: Numéro Série CAS- de l’établissement, sans trou. ; select: Nature ; select: Motif ; champ: Date de l’événement Jamais à venir. ; select: Raison de la destruction ; champ: Bénéficiaire ; select: Type de bénéficiaire ; champ: Référence de la plainte Plainte pour vol ou abus de confiance. ; champ: Récépissé Pièce jointe. ; case: Pas de plainte Le vol n’a pas fait l’objet d’une plainte.

## « Valider le comptage » (etablissement 751, etablissement 752, etablissement 753)
fait : Confirmé, numérote la fiche, fige les écarts, ajuste le stock et calcule la TVA à reverser.
tables : fiches_stock, lignes_fiche_stock, sequences_documents, mouvements_stock, produits, totaux_stock_jour, totaux_ajustements_stock_jour, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer
champs : champ: Numéro Série CMP- de l’établissement, sans trou, donnée à la validation. ; select: Type ; champ: Catégorie ou zone Une catégorie ou une zone écrite : « Réserve », « Vitrine 2 ». ; champ: Motif ; case: Masquer les quantités du livre Qui compte ne voit pas la quantité du livre ; qui ; champ: Code-barres ou référence ; case: Ces manquants sont une démarque inconnue (sans plainte, vente au détail) Les man ; case: Compter à 0 ; case: Garder la quantité du livre ; case: Ces manquants sont une démarque inconnue (sans plainte, vente au détail)

## « Joindre une pièce » (etablissement 770, etablissement 761, etablissement 762)
fait : Joint à la fiche de casse sa pièce (constat, déclaration, photo, récépissé).
tables : fichiers_en_controle, pieces_fiche_stock
champs : champ: Numéro Série CAS- de l’établissement, sans trou. ; select: Nature ; select: Motif ; champ: Date de l’événement Jamais à venir. ; select: Raison de la destruction ; champ: Bénéficiaire ; select: Type de bénéficiaire ; champ: Référence de la plainte Plainte pour vol ou abus de confiance. ; champ: Récépissé Pièce jointe. ; case: Pas de plainte Le vol n’a pas fait l’objet d’une plainte.

## « Valider la fiche » (etablissement 770, etablissement 761, etablissement 762)
fait : Confirmé, numérote la fiche de casse, sort le stock et calcule la TVA à reverser.
tables : fiches_stock, lignes_fiche_stock, sequences_documents, mouvements_stock, produits, totaux_stock_jour, totaux_ajustements_stock_jour, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer, mentions_rachat, livres_police, contrats_depot, totaux_depots_jour
champs : champ: Numéro Série CAS- de l’établissement, sans trou. ; select: Nature ; select: Motif ; champ: Date de l’événement Jamais à venir. ; select: Raison de la destruction ; champ: Bénéficiaire ; select: Type de bénéficiaire ; champ: Référence de la plainte Plainte pour vol ou abus de confiance. ; champ: Récépissé Pièce jointe. ; case: Pas de plainte Le vol n’a pas fait l’objet d’une plainte.

## « Enregistrer » (etablissement 781, etablissement 782, etablissement 785)
fait : Crée l’article fabriqué avec son prix et ses taux.
tables : produits, prix_de_vente, sequences_documents
champs : champ: Nom ; champ: Référence facultatif ; champ: Code-barres facultatif ; champ: Prix de vente TTC (€) ; select: Taux de TVA ; champ: Éco-contribution DEEE (TTC) facultatif ; champ: Copie privée (TTC) facultatif ; select: Taux sur place ; select: Taux à emporter ; case: Je confirme ces deux taux PILIQI les propose d’après le territoire de l’établiss ; case: Menu à prix unique Il se compose d’articles vendus aussi à la carte ; son prix T

## « Supprimer le brouillon » (etablissement 751, etablissement 752, etablissement 753)
fait : Confirmé, supprime la fiche de stock en brouillon, ses lignes et ses pièces.
tables : fiches_stock, lignes_fiche_stock, pieces_fiche_stock
champs : champ: Numéro Série CMP- de l’établissement, sans trou, donnée à la validation. ; select: Type ; champ: Catégorie ou zone Une catégorie ou une zone écrite : « Réserve », « Vitrine 2 ». ; champ: Motif ; case: Masquer les quantités du livre Qui compte ne voit pas la quantité du livre ; qui ; champ: Code-barres ou référence ; champ: Numéro Série CAS- de l’établissement, sans trou. ; select: Nature ; select: Motif ; champ: Date de l’événement Jamais à venir. ; select: Raison de la destruction ; champ: Bénéficiaire ; select: Type de bénéficiaire ; champ: Référence de la plainte Plainte pour vol ou abus de confiance. ; champ: Récépissé Pièce jointe. ; case: Pas de plainte Le vol n’a pas fait l’objet d’une plainte.

## « Créer le modèle » (etablissement 748)
fait : Crée un modèle qui regroupe des fiches.
tables : categories_produits
champs : champ: Nom Unique dans l’établissement, sans tenir compte de la casse ni des accents. ; champ: Référence ; select: Catégorie

## « Créer la catégorie » (etablissement 778)
fait : Crée une catégorie de l’établissement.
tables : categories_produits
champs : champ: Nom de la catégorie

# etablissement/sejours-en-cours

## « Facturer le séjour » (etablissement 621, etablissement 627, etablissement 628)
fait : Émet un seul ticket ou une seule facture du séjour et ferme le séjour.
tables : factures, lignes_facture, sequences_documents, enregistrements_fiscaux, tetes_registre_fiscal, totaux_ventes_jour, totaux_ventes_taux_jour, totaux_clients_jour, totaux_produits_jour, totaux_factures_jour, totaux_a_encaisser, totaux_micro_jour, totaux_ventes_union_mois, repartitions_encaissements, mouvements_stock, produits, totaux_stock_jour, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer, transmissions_pdp, sejours, totaux_pieces_jour, totaux_depots_jour, clotures_caisse_personnelles_paiements, periodes_taxe_sejour
champs : case: Ticket Pour un client particulier. ; case: Facture Au nom d’un client enregistré. ; champ: Client

## « Annuler la ligne » (etablissement 627, etablissement 628)
fait : Ajoute une ligne négative tracée, avec son motif, et l’inscrit au journal des événements.
tables : lignes_sejour, enregistrements_fiscaux, tetes_registre_fiscal, traces_evenements
champs : case: Dîner · Sur place · 58,00 € ; case: Bar · 2 verres de vin · 14,00 € ; case: Nuitées · 330,00 € Se corrige en changeant le départ prévu, jamais en annulant l ; champ: Motif de l’annulation

## « Ouvrir le séjour » (etablissement 626)
fait : Ouvre le séjour d’un client sur un hébergement, avec ses dates et ses personnes.
tables : sejours, lignes_sejour
champs : select: Hébergement ; champ: Client ; champ: Chambre ; champ: Arrivée ; champ: Départ prévu ; champ: Personnes

## « Ajouter à la note » (etablissement 621)
fait : Dans la fenêtre d’« Ajouter », inscrit la ligne sur la note du séjour.
tables : lignes_sejour
champs : select: Produit ou service ; champ: Quantité ; champ: Prix unitaire TTC (€) ; select: TVA ; select: Mode

## « Enregistrer le séjour » (etablissement 625)
fait : Enregistre les dates, les personnes et le prix du séjour ouvert ; ses nuitées suivent le départ prévu.
tables : sejours, lignes_sejour
champs : champ: Départ prévu ; champ: Personnes ; select: Chambre

# etablissement/services

## « Créer » (etablissement 808, etablissement 809, etablissement 810)
fait : Crée la fiche du service.
tables : services
champs : champ: Nom * ; case: Proposé à la caisse ; case: Frais de livraison ou accessoires : port, emballage, assurance ; case: Lieu fixé par la loi : le lieu d’exécution, et non le siège du client ; case: Travaux soumis à l’assurance décennale ; case: Réparation ou entretien ; champ: Prix de référence TTC € Vide : le prix est fixé à chaque vente, par un membre au ; select: TVA % du prix de référence ; select: Où ce service est-il taxé ? * Il décide du lieu de la prestation, donc de la TVA ; case: Service électronique, de télécommunication ou de radiodiffusion ; case: Prestation immatérielle ; champ: Unité L’unité de la quantité, imprimée sur la ligne : « l’heure », « le quart d’ ; champ: Prix de référence TTC € Le prix de référence se règle avec « Accorder des remise ; case: Moyen de transport ; select: Hébergement vendu La nuitée porte la taxe de séjour de cet hébergement et, pour 

## « Enregistrer » (etablissement 806)
fait : Enregistre la fiche du service.
tables : services
champs : champ: Nom * ; case: Proposé à la caisse ; case: Frais de livraison ou accessoires : port, emballage, assurance ; select: Où ce service est-il taxé ? * Il décide du lieu de la prestation, donc de la TVA ; case: Service électronique, de télécommunication ou de radiodiffusion ; case: Prestation immatérielle ; champ: Prix de référence TTC € Vide : le prix est fixé à chaque vente, par un membre au ; select: TVA % du prix de référence ; champ: Unité L’unité de la quantité, imprimée sur la ligne : « l’heure », « le quart d’

# etablissement/telecharger-les-documents

## « Télécharger » (etablissement 681, etablissement 682, societe 880)
fait : Prépare en arrière-plan le fichier des documents cochés ; sur un fichier prêt, le donne après relecture des droits.
tables : telechargements_documents
champs : champ: Du ; champ: Au ; case: Ventes (factures et tickets) ; case: Avoirs des clients ; case: Factures d’achat ; case: Avoirs fournisseur ; case: Clôtures du jour (tickets Z) ; case: Relevé des encaissements une ligne par remboursement, en négatif, avec son mode  ; case: Charges (pièces) ; case: État du stock à une date ; case: Toutes ; case: Saisie manuelle ; case: Reçues automatiquement ; case: Seulement ceux dont la pièce du fournisseur manque ; case: Seulement les charges validées ; case: Toutes les charges, quel que soit leur état ; case: Choisir ACH-LYO-2027-000084 ; case: Choisir FAC-LYO-2027-000389 ; case: Choisir LOY-11-LYO ; case: Choisir TK-LYO-2027-007309 ; case: Choisir TK-LYO-2027-007310 ; case: Choisir TK-LYO-2027-007311 ; case: Choisir TK-LYO-2027-007312 ; case: Choisir TK-LYO-2027-007313 ; case: Choisir TK-LYO-2027-007314 ; case: Choisir TK-LYO-2027-007315 ; case: Choisir TK-LYO-2027-007316 ; case: Choisir TK-LYO-2027-007317 ; case: Choisir TK-LYO-2027-007318 ; case: Choisir TK-LYO-2027-007319 ; case: Choisir TK-LYO-2027-007320 ; case: Choisir TK-LYO-2027-007321 ; case: Choisir TK-LYO-2027-007322 ; case: Choisir TK-LYO-2027-007323 ; case: Choisir TK-LYO-2027-007324 ; case: Choisir TK-LYO-2027-007325 ; case: Choisir TK-LYO-2027-007326 ; case: Choisir TK-LYO-2027-007327 ; case: Choisir TK-LYO-2027-007328 ; case: Choisir TK-LYO-2027-007329 ; case: Choisir TK-LYO-2027-007330 ; case: PDF (ZIP) ; case: Récapitulatif (CSV) ; case: Choisir ACH-MTR-2027-000087 ; case: Choisir LOY-11-MTR ; case: Choisir TK-MTR-2027-007736 ; case: Choisir TK-MTR-2027-007737 ; case: Choisir TK-MTR-2027-007738 ; case: Choisir TK-MTR-2027-007739 ; case: Choisir TK-MTR-2027-007740 ; case: Choisir TK-MTR-2027-007741 ; case: Choisir TK-MTR-2027-007742 ; case: Choisir TK-MTR-2027-007743 ; case: Choisir TK-MTR-2027-007744 ; case: Choisir TK-MTR-2027-007745 ; case: Choisir TK-MTR-2027-007746 ; case: Choisir TK-MTR-2027-007747 ; case: Choisir Z-MTR-2027-000227 ; case: Choisir TK-MTR-2027-007748 ; case: Choisir TK-MTR-2027-007749 ; case: Choisir TK-MTR-2027-007750 ; case: Choisir TK-MTR-2027-007751 ; case: Choisir TK-MTR-2027-007752 ; case: Choisir TK-MTR-2027-007753 ; case: Choisir TK-MTR-2027-007754 ; case: Choisir TK-MTR-2027-007755 ; case: Choisir TK-MTR-2027-007756 ; case: Choisir TK-MTR-2027-007757 ; case: État de la taxe de séjour ; case: Toute la société (charges sans établissement) ; case: Paris 11e · Oberkampf (PAR) ; case: Montreuil · Croix-de-Chavaux (MTR) ; case: Vincennes · Château (VIN) ; case: Choisir ACH-PAR-2027-000085 ; case: Choisir ACH-VIN-2027-000083 ; case: Choisir LOY-11-PAR ; case: Choisir LOY-11-VIN ; case: Choisir TK-PAR-2027-008929 ; case: Choisir TK-PAR-2027-008930 ; case: Choisir TK-PAR-2027-008931 ; case: Choisir TK-PAR-2027-008932 ; case: Choisir TK-PAR-2027-008933 ; case: Choisir TK-PAR-2027-008934 ; case: Choisir TK-PAR-2027-008935 ; case: Fiches de stock chaque fiche de comptage et de casse validée de la période, en P ; case: Relevé des encaissements ; case: Choisir ACH-MTR-2027-000079 ; case: Joindre les pièces originales des fournisseurs Les PDF et photos des factures re ; champ: Date de l’état ; select: Format ; case: Situations de chantier ; case: Retenues de garantie ; case: Choisir ACH-RRN-2027-000087 ; case: Choisir TK-RRN-2027-007736 ; case: Choisir TK-RRN-2027-007737 ; case: Choisir TK-RRN-2027-007738 ; case: Choisir TK-RRN-2027-007739 ; case: Choisir TK-RRN-2027-007740 ; case: Choisir TK-RRN-2027-007741 ; case: États de la taxe de séjour ; case: Reversements de la taxe de séjour ; case: Choisir ACH-VGO-2027-000087 ; case: Choisir TK-VGO-2027-004736 ; case: Choisir TK-VGO-2027-004737 ; case: Choisir TK-VGO-2027-004738 ; case: Choisir TK-VGO-2027-004739 ; case: Choisir TK-VGO-2027-004740 ; case: Choisir TK-VGO-2027-004741 ; case: Contrats de location ; case: Mouvements des dépôts de garantie ; case: Choisir ACH-LOR-2027-000087 ; case: Choisir TK-LOR-2027-007736 ; case: Choisir TK-LOR-2027-007737 ; case: Choisir TK-LOR-2027-007738 ; case: Choisir TK-LOR-2027-007739 ; case: Choisir TK-LOR-2027-007740 ; case: Choisir TK-LOR-2027-007741 ; case: Factures reçues par la plateforme (fichiers) ; case: Factures émises : fichiers convertis et rapports de validation ; case: Statuts et accusés des factures ; case: Journées d’e-reporting déposées ; case: Choisir ER-MTR-2027-0051 ; case: Choisir FAC-MTR-2027-000394 ; case: Choisir DM-2027-118452 ; case: Périodes d’e-reporting et leurs accusés ; case: Choisir TR-005569900-20271120-T1 ; case: Atelier Lemoine · Lyon 3e (ATL) ; case: Choisir FAC-ATL-2027-000041 ; case: Choisir TK-ATL-2027-000112 ; case: Choisir TK-ATL-2027-000113 ; case: Choisir TK-ATL-2027-000114 ; case: Choisir TK-ATL-2027-000115 ; case: Choisir TK-ATL-2027-000116 ; case: Choisir TK-ATL-2027-000117 ; case: Choisir TK-ATL-2027-000118 ; case: Choisir ACH-ATL-2027-000031 ; case: Choisir FAC-ATL-2027-000042 ; case: Choisir ACH-ATL-2027-000032 ; case: Choisir FAC-ATL-2027-000043 ; case: Choisir AV-ATL-2027-000004 ; case: Choisir AVF-ATL-2027-000002 ; case: Choisir TK-ATL-2027-000119 ; case: Choisir TK-ATL-2027-000120 ; case: Choisir TK-ATL-2027-000121 ; case: Choisir TK-ATL-2027-000122 ; case: Choisir TK-ATL-2027-000123 ; case: Choisir FAC-ATL-2027-000044 ; case: Choisir ACH-ATL-2027-000033 ; case: Choisir CHG-2027-00018 ; case: Choisir FAC-ATL-2027-000045 ; case: Atelier Colin · Tours (TOU) ; case: Choisir FAC-TOU-2027-000212 ; case: Choisir ACH-TOU-2027-000141 ; case: Choisir FAC-TOU-2027-000213 ; case: Choisir LOY-11-TOU ; case: Choisir FAC-TOU-2027-000214 ; case: Choisir ACH-TOU-2027-000142 ; case: Atelier Rey (REY) ; case: Choisir LOY-11-REY ; case: Choisir ACH-REY-2027-000009 ; case: Choisir FAC-REY-2027-000031 ; case: Choisir FAC-REY-2027-000032 ; case: Choisir FAC-REY-2027-000033 ; case: Choisir AV-REY-2027-000002 ; case: Choisir ACH-REY-2027-000010 ; case: Choisir FAC-REY-2027-000034 ; case: Studio Marchal (STU) ; case: Choisir FAC-STU-2027-000029 ; case: Choisir CHG-2027-00012 ; case: Choisir FAC-STU-2027-000030 ; case: Choisir TZ-STU-2027-000019 ; case: Choisir CHG-2027-00013 ; case: Choisir TK-VIN-2027-005201 ; case: Choisir TK-VIN-2027-005202 ; case: Choisir TK-VIN-2027-005203 ; case: Choisir TK-VIN-2027-005204 ; case: Choisir TK-VIN-2027-005205 ; case: Choisir TK-VIN-2027-005206 ; case: Choisir TK-VIN-2027-005207 ; case: Choisir TK-VIN-2027-005208 ; case: Choisir TK-VIN-2027-005209

## « Préparer le téléchargement » (comptable 570, comptable 572)
fait : Prépare en arrière-plan le fichier des documents choisis.
tables : telechargements_documents
champs : select: Client ; champ: Du ; champ: Au ; case: Ventes (factures et tickets) ; case: Avoirs des clients ; case: Factures d’achat avec bons de rachat et contrats de dépôt, lus avec la pièce ; case: Avoirs fournisseur ; case: Clôtures du jour (tickets Z) ; case: Relevé des encaissements ; case: Charges (pièces) celles des mois que la période touche ; case: Toutes ; case: Saisie manuelle ; case: Reçues automatiquement ; case: Seulement ceux dont la pièce du fournisseur manque ; case: Seulement les charges validées ; case: Toutes les charges, quel que soit leur état ; case: Toute la société (charges sans établissement) ; case: Paris 11e · Oberkampf (PAR) ; case: Montreuil · Croix-de-Chavaux (MTR) ; case: Vincennes · Château (VIN) ; case: Choisir ACH-MTR-2027-000087 ; case: Choisir ACH-PAR-2027-000085 ; case: Choisir ACH-VIN-2027-000083 ; case: Choisir LOY-11-MTR ; case: Choisir LOY-11-PAR ; case: Choisir LOY-11-VIN ; case: Choisir TK-MTR-2027-007736 ; case: Choisir TK-MTR-2027-007737 ; case: Choisir TK-MTR-2027-007738 ; case: Choisir TK-MTR-2027-007739 ; case: Choisir TK-MTR-2027-007740 ; case: Choisir TK-MTR-2027-007741 ; case: Choisir TK-MTR-2027-007742 ; case: Choisir TK-MTR-2027-007743 ; case: Choisir TK-MTR-2027-007744 ; case: Choisir TK-MTR-2027-007745 ; case: Choisir TK-MTR-2027-007746 ; case: Choisir TK-MTR-2027-007747 ; case: Choisir TK-PAR-2027-008929 ; case: Choisir TK-PAR-2027-008930 ; case: Choisir TK-PAR-2027-008931 ; case: Choisir TK-PAR-2027-008932 ; case: Choisir TK-PAR-2027-008933 ; case: Choisir TK-PAR-2027-008934 ; case: Choisir TK-PAR-2027-008935 ; case: PDF (ZIP) ; case: Récapitulatif (CSV) ; champ: À la date du Un jour, jamais dans le futur.

# site-public/conditions-generales

## « Accepter et continuer » (societe 920, societe 921)
fait : Bouton de la page du fond : note la version des conditions générales acceptée et son instant sur le compte (action de `commun/conditions-generales`).
tables : users
champs : case: J’accepte les conditions générales d’utilisation de PILIQI, version du 03/12/202

# societe/cloture-de-l-exercice

## « Valider » (societe 863, societe 861, societe 867)
fait : Valide un travail d’inventaire, ou la dotation proposée, et son écriture au journal `IN`.
tables : travaux_inventaire, annuites_amortissement, ecritures, lignes_ecriture, soldes_comptes_jour, lignes_a_lettrer, pieces_internes
champs : champ: Montant compté ; champ: Crédit du compte 28154 ; champ: Crédit du compte 28183 ; champ: Crédit du compte 28184

## « Ajouter le travail » (societe 863, societe 866)
fait : Ajoute un travail d’inventaire saisi à la main, avec ses lignes d’écriture.
tables : travaux_inventaire, ecritures, lignes_ecriture
champs : champ: Travail ; champ: Date de l’écriture ; champ: ?

## « Marquer sans objet » (societe 867)
fait : Dit un travail que PILIQI ne calcule pas « sans objet », avec un motif.
tables : travaux_inventaire
champs : textarea: Motif

# societe/controles

## « Relancer les contrôles » (societe 868)
fait : Recalcule les contrôles sur les soldes de la société et garde le résultat avec sa date.
tables : controles_societe
champs : select: Exercice

# societe/remunerations

## « Déposer » (societe 823)
fait : Dépose les pièces de paie d’un mois et d’un établissement, avec les montants de chaque salarié et les totaux.
tables : totaux_paie_mois, pieces_paie, lignes_paie_mois, dsn_societe, fichiers_en_controle_societe
champs : champ: Établissement employeur ; champ: Mois ; champ: Bulletins de paie (PDF) Un fichier par salarié ou un seul fichier ; champ: Journal de paie (PDF) ; champ: Fichier de la DSN ; champ: Compte rendu de la DSN Joint quand la DSN est déposée ; champ: Cotisations patronales du mois (€)

## « Noter le dépôt » (societe 824)
fait : Note la date du dépôt de la DSN du mois et son compte rendu.
tables : dsn_societe, pieces_paie, fichiers_en_controle_societe
champs : champ: Mois ; champ: Établissement employeur ; champ: Date du dépôt Jour ouvré : le dépôt est dû avant le 15/12/2027 ; champ: Compte rendu (pièce jointe) ; champ: État Déposée ou rejetée

# societe/verification

## « Revérifier auprès de l’INSEE » (societe 180, societe 181, societe 182)
fait : Contrôle de nouveau au répertoire Sirene la société et les établissements de la portée.
tables : verifications_societe, societes, etablissements, echanges_interfaces
champs : champ: Code du courrier (XXXX-XXXX-XXXX)

## « Déposer la pièce » (societe 204)
fait : Dépose une pièce que l’éditeur examine.
tables : pieces_verification
champs : case: Extrait Kbis ou extrait du registre national des entreprises ; case: Pièce d’identité du représentant légal


=== COLONNES DES TABLES ===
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

beneficiaires_effectifs : un bénéficiaire effectif du client d'un dossier, saisi par le cabinet.
  formulaire : nom, prenoms, date_naissance, nationalite, part, modalite_controle, du, au
  dossier_id [→ dossiers_cabinet, obligatoire] dossier
  lien_id [→ relations_dossier, obligatoire] lien de la relation où la vigilance se range
  nom [texte, obligatoire] nom
  prenoms [texte, obligatoire] prénoms
  date_naissance [jour] date de naissance
  nationalite [texte] code ISO du pays
  part [entier] part du capital ou des droits de vote, en millionièmes (250000 pour 25 %)
  modalite_controle [texte] contrôle exercé autrement que par une part
  du [jour, obligatoire] début, tel que le cabinet le connaît
  au [jour] fin ; vide tant qu'il l'est
  saisi_par_id [→ users, obligatoire] membre du cabinet qui l'a saisi
  saisi_par_nom [texte, obligatoire] son nom à cet instant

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

categories_produits : catégorie des produits, des articles fabriqués et des services de l'établissement, ou modèle qui regroupe les tailles et les couleurs d'un même produit.
  formulaire : nom
  sorte [liste(categorie, modele)] catégorie, ou modèle de déclinaisons ; un modèle ne se choisit que pour un produit
  nom [texte, obligatoire] nom affiché
  nom_cle [clé(nom), obligatoire] nom sans casse ni accents
  archive_le [instant] archivage : elle reste sur ses fiches et ne se choisit plus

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

controles_societe : le résultat de chaque contrôle de PILIQI sur la comptabilité d'un exercice de la société, avec la date de son calcul.
  formulaire : aucune
  exercice_id [→ exercices, obligatoire] exercice contrôlé
  code [texte, obligatoire] contrôle, dans le référentiel de PILIQI
  resultat [liste(ok, anomalie, sans_objet), obligatoire] résultat du dernier calcul
  detail [texte] ce que le contrôle a trouvé
  soldes_au [jour, obligatoire] date des soldes lus
  calcule_le [instant, obligatoire] instant du dernier calcul
  calcule_par_nom [texte] qui l'a demandé, suivi de son cabinet, ou de « expert-comptable déclaré par la société » ; vide au figement d'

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

engagements_clients : engagement qu'un client professionnel remet à l'établissement (comptabiliser en stock les biens achetés à Saint-Martin, ou attestation annuelle d'opérateur de t
  formulaire : client_id, sorte, engage_le, annee, engagement_annule_id, motif_annulation
  client_id [→ clients, obligatoire] client qui s'engage
  sorte [liste(tgca, attestation_operateur, annulation), obligatoire] engagement TGCA, attestation annuelle d'opérateur, ou annulation d'une de ces lignes
  engage_le [jour] date de l'engagement ou de l'attestation
  annee [petit] année que couvre l'attestation d'opérateur
  engagement_annule_id [→ engagements_clients] ligne du même client que celle-ci annule
  motif_annulation [texte] raison de l'annulation
  auteur_id [→ users, obligatoire] compte qui a noté la ligne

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

etablissements_facturation_dossier : l'historique des établissements de facturation d'un dossier et de sa fiche client dans chacun, par lequel l'onglet « Mission » trouve toutes ses factures d'hono
  formulaire : aucune
  dossier_id [→ dossiers_cabinet, obligatoire] dossier
  etablissement_facturation_id [→ etablissements, obligatoire] établissement du cabinet où se font les factures du dossier depuis cette ligne
  client_id [grand, obligatoire] fiche client du dossier dans cet établissement
  choisi_par_id [→ users, obligatoire] qui a créé la fiche, ou changé l'établissement
  choisi_par_nom [texte, obligatoire] son nom à cet instant

etats_preuve_facture : état des preuves d'une facture exonérée, à part de la facture, qui ne change plus.
  formulaire : aucune
  facture_id [→ factures, obligatoire] facture exonérée
  etat [liste(a_fournir, incomplete, prouvee, regularisee)] état des preuves, changé dans la transaction de chaque preuve et de chaque annulation
  rappel_rouge_le [jour, obligatoire] jour où le rappel passe d'orange à rouge : le trente et unième après la facture, ou le 11 du mois qui suit la 
  regulariser_le [jour] cent cinquantième jour après la vente, où une vente sans preuve de sortie se régularise ; vide pour une livrai
  avoir_regularisation_id [→ avoirs] avoir qui régularise la vente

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

fiches_stock : fiche de comptage ou de casse de l'établissement, seul document par lequel son stock s'ajuste à la main.
  formulaire : nature, date_fiche, motif, motif_casse, raison_destruction, reference_plainte, sans_plainte, beneficiaire_nom, beneficiaire_type, complet, categorie_id, zone, masquer_livre, demarque_inconnue
  nature [liste(comptage, casse), obligatoire] comptage ou casse
  date_fiche [jour, obligatoire] date de la fiche dans le calendrier de l'établissement, jamais à venir ; jour de ses totaux, de sa ligne de la
  motif [texte] motif d'un comptage, écrit par son auteur, exigé à la validation
  motif_casse [liste(destruction, perte, vol, don)] motif d'une casse, exigé à la validation
  raison_destruction [liste(accident, perime, invendable, impropre, rappel, recyclage)] raison d'une destruction : accident, périmé, abîmé ou invendable, impropre à la consommation, rappel du fabric
  reference_plainte [texte] référence de la plainte pour vol ou abus de confiance
  sans_plainte [booléen] « Pas de plainte », pour un vol
  beneficiaire_nom [texte] bénéficiaire d'un don
  beneficiaire_type [liste(reconnue_utilite_publique, banque_alimentaire, autre)] association ou fondation reconnue d'utilité publique, banque alimentaire, ou autre bénéficiaire
  attestation_recue_le [jour] date où l'attestation du bénéficiaire est jointe, même après la validation
  complet [booléen] inventaire complet de tous les produits suivis en stock
  categorie_id [→ categories_produits] catégorie que compte un comptage partiel
  zone [texte] zone que compte un comptage partiel (« Réserve »)
  masquer_livre [booléen] qui compte ne voit pas la quantité du livre
  demarque_inconnue [booléen] manquants d'un comptage notés « Démarque inconnue », sans TVA à reverser
  statut [liste(brouillon, validee)] état
  numero [texte] numéro de sa série (comptage ou casse), par année, donné à la validation
  valide_le [instant] instant de la validation
  valide_par_id [→ users] compte qui a validé
  cree_par_id [→ users, obligatoire] compte qui a ouvert la fiche
  valeur_ht [centimes] somme des valeurs HT de ses lignes, négative pour une sortie, figée à la validation
  tva_a_reverser [centimes] somme des TVA à reverser de ses lignes, figée à la validation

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

imports_fichiers : import d'un fichier de clients, de services, d'articles fabriqués ou d'un inventaire d'ouverture dans un établissement, avec son état, ses comptes de lignes et 
  formulaire : nature, source_clients, source_entreprise
  nature [liste(clients, services, articles_fabriques, inventaire_ouverture), obligatoire] ce que le fichier contient
  source_clients [liste(ancien_logiciel, autre_entreprise)] d'où vient un fichier de clients : l'ancien logiciel de la société, ou une entreprise dont elle reprend l'acti
  source_entreprise [texte] nom de cette autre entreprise
  information_lue_le [instant] instant du « J'ai lu » du rappel d'informer ces clients dans le mois
  nom_fichier [texte, obligatoire] nom du fichier reçu, nettoyé
  taille [grand(1,5242880), obligatoire] taille du fichier en octets ; elle ne compte pas dans la place des documents
  empreinte [texte, obligatoire] empreinte SHA-256 du fichier, gardée après son effacement
  chemin [texte] fichier gardé dans le stockage objet ; vide une fois effacé
  statut [liste(lecture, a_importer, application, applique, abandonne)] contrôle en cours, contrôlé et en attente d'« Importer », application en cours, appliqué ou abandonné
  lignes_lues [entier] lignes du fichier, en-tête exclu
  lignes_traitees [entier] lignes contrôlées, puis, pendant l'application, lignes appliquées ou refusées
  lignes_pretes [entier] lignes prêtes au contrôle
  lignes_a_verifier [entier] lignes à vérifier au contrôle
  lignes_refusees [entier] lignes refusées ; une ligne refusée à l'application quitte le compte des lignes prêtes ou à vérifier pour celu
  lignes_appliquees [entier] fiches, ou lignes du brouillon d'inventaire, créées par « Importer »
  auteur_id [→ users, obligatoire] compte qui importe
  fini_le [instant] fin de l'application, ou abandon

lettrages : un lettrage de lignes d'un même compte et d'un même compte auxiliaire, ou le délettrage qui l'annule.
  formulaire : aucune
  nature [liste(total, partiel, annulation), obligatoire] total : chaque ligne est soldée ; partiel : une ligne garde un restant ; annulation : délettrage
  compte_id [→ comptes, obligatoire] compte
  tiers_id [→ tiers] compte auxiliaire
  code [texte] `EcritureLet`, en majuscules pour un lettrage total, en minuscules pour un partiel, jamais repris dans le même
  annule_lettrage_id [→ lettrages] lettrage que l'annulation défait
  auteur_nom [texte, obligatoire] nom de qui lettre ou délettre, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la so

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

lignes_fiche_stock : produit compté ou sorti par une fiche de stock, avec sa quantité, puis l'écart, le coût et la TVA que fige la validation.
  formulaire : produit_id, quantite_comptee, quantite_sortie, choix_non_compte, note
  fiche_stock_id [→ fiches_stock, obligatoire] fiche de la ligne
  produit_id [→ produits, obligatoire] produit suivi en stock
  quantite_comptee [entier] comptage : somme des ajouts de tous ceux qui comptent
  quantite_sortie [entier] casse : unités sorties
  choix_non_compte [liste(compter_a_zero, garder_livre)] produit non compté d'un inventaire complet : « Compter à 0 » ou « Garder la quantité du livre »
  compte_le [instant] dernière saisie de la quantité comptée : la quantité du livre se lit à cet instant
  compte_par_id [→ users] compte de cette saisie
  note [texte] explication de l'écart
  quantite_au_livre [entier] stock du grand livre à l'instant de la ligne, figé à la validation
  ecart [entier] unités entrées, ou sorties en négatif, figé à la validation
  cout_unitaire_ht [grand(0,99999999999999)] coût moyen du produit en dix-millièmes d'euro, figé à la validation ; 0 sans coût moyen
  tva_deduite_unitaire [grand(0,99999999999999)] TVA déduite moyenne de l'unité en dix-millièmes d'euro, figée à la validation
  valeur_ht [centimes] écart × coût moyen, arrondi au centime une fois, à la validation
  tva_a_reverser [centimes] unités sorties × TVA déduite moyenne, arrondi une fois, à la validation ; 0 quand la fiche n'a rien à reverser

lignes_import_fichier : ligne lue dans un fichier importé dans un établissement, avec son contrôle et son choix dans l'aperçu.
  formulaire : choisie
  import_fichier_id [→ imports_fichiers, obligatoire] import de la ligne
  rang [entier, obligatoire] rang dans le fichier, en-tête exclu ; il désigne la ligne à l'écran
  statut [liste(prete, a_verifier, refusee, appliquee), obligatoire] résultat du contrôle, ou fiche créée
  choisie [booléen] ligne à vérifier choisie pour « Importer »
  raison [texte] raison d'une ligne à vérifier ou refusée, au contrôle ou à l'application, et colonne en cause, sans recopier l
  valeurs [json] cellules lues, chacune comme du texte, pour l'aperçu et l'application ; vides une fois effacées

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

lignes_sejour : ligne de la note d'un séjour : des nuitées, une consommation, ou l'annulation d'une ligne.
  formulaire : produit_id, service_id, description, quantite, prix_unitaire_ttc, taux_tva, consommation, premiere_nuit, personnes, mineurs, saisonniers, hebergement_urgence, loyer_sous_seuil, domicilies, motif_annulation
  sejour_id [→ sejours, obligatoire] séjour de la note
  sorte [liste(nuitees, consommation, annulation), obligatoire] un groupe de nuits de même prix et de mêmes occupants, une consommation, ou l'annulation d'une ligne
  ligne_annulee_id [grand] ligne du même séjour que celle-ci annule
  motif_annulation [texte] motif de l'annulation
  produit_id [→ produits] produit consommé
  service_id [→ services] service rendu, nuitée comprise ; vide avec produit_id vide : ligne libre
  description [texte] libellé imprimé sur la note ; vide pour une annulation
  quantite [entier] quantité, ou nombre de nuits ; vide pour une annulation
  prix_unitaire_ttc [centimes] prix TTC noté sur le séjour, repris à la facturation ; vide pour une annulation
  taux_tva [taux(0,2000)] taux de TVA noté sur le séjour ; vide pour une annulation
  consommation [liste(sur_place, a_emporter)] mode d'une ligne de restauration
  premiere_nuit [jour] première nuit du groupe, pour des nuitées seulement
  personnes [petit] occupants de ces nuits, exonérés compris, pour des nuitées seulement
  mineurs [petit] occupants mineurs, exonérés
  saisonniers [petit] saisonniers employés dans la commune, exonérés
  hebergement_urgence [petit] occupants en hébergement d'urgence ou en relogement temporaire, exonérés
  loyer_sous_seuil [petit] occupants au loyer sous le montant fixé par la commune, exonérés
  domicilies [petit] occupants domiciliés dans la commune, non assujettis
  auteur_id [→ users, obligatoire] compte qui a ajouté la ligne, dont la caisse est l'origine de la consommation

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

ouvertures_editeur : un accès de l'éditeur, en lecture seule et pour 24 heures au plus, à l'espace d'une société (établissement vide) ou à un de ses établissements ; la fonction de 
  formulaire : motif
  origine [liste(demande, incident, requisition), obligatoire] demande du propriétaire, incident couvert par le contrat de sous-traitance, ou réquisition d'une autorité
  motif [texte] motif, montré au propriétaire ; pour une réquisition, l'autorité, le texte et la date
  demandee_par_id [→ users] propriétaire qui l'a demandée
  geste_id [→ gestes_a_deux] geste à deux qui l'a décidée, avec la pièce de la réquisition
  statut [liste(demandee, ouverte, fermee, echue, annulee)] demandée ; ouverte ; fermée ; demande échue, non prise dans les sept jours ; demande annulée par le propriétai
  operateur_id [→ operateurs_editeur] opérateur qui l'a prise, seul à lire ; pour un incident ou une réquisition, celui qui l'a préparée
  ouverte_le [instant] instant de la prise
  fin_au_plus_tard_le [instant] fin annoncée au propriétaire, sans prolongation
  finie_le [instant] instant de la fermeture, de l'échéance ou de l'annulation
  fermee_par [liste(proprietaire, operateur, terme)] qui a fermé, ou la fin annoncée
  cachee_jusqu_au [jour] dernier jour de l'interdiction écrite de l'autorité d'en informer le propriétaire, un an à défaut de date
  interdiction_chemin [texte] clé tirée au hasard de la pièce chiffrée de cette interdiction
  interdiction_empreinte [texte] empreinte SHA-256 de cette pièce
  proprietaire_prevenu_le [instant] instant où le propriétaire a été prévenu : au début, ou à la fin de l'interdiction
  exports [json] fichiers remis à l'autorité, chacun avec son nom, ses champs, sa période, sa clé dans le stockage et son empre
  videe_le [instant] instant où la fonction des effacements a vidé l'ouverture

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

repartitions_provisions : la répartition d'une provision sur honoraires non imputée, notée une fois à la fin du lien entre ce que le cabinet rend et ce qu'il garde.
  formulaire : part_rendue, part_gardee
  facture_acompte_id [→ factures] facture d'acompte de la provision
  recu_acompte_id [→ recus_paiement] reçu d'acompte de la provision
  part_rendue [centimes, obligatoire] part à rendre au client, constatée ensuite par un avoir d'acompte
  part_gardee [centimes, obligatoire] part que le cabinet garde, recopiée sur l'acompte ; elle ne s'impute jamais
  notee_le [jour, obligatoire] date de la note, au calendrier de l'établissement, recopiée sur l'acompte
  notee_par_id [→ users, obligatoire] compte du cabinet qui l'a notée
  notee_par_nom [texte, obligatoire] son nom à cet instant

sejours : séjour d'un client dans un hébergement, de son arrivée au document qui le facture, sans valeur fiscale tant qu'il est en cours.
  formulaire : hebergement_id, client_id, chambre, arrivee_le, depart_prevu_le, personnes, plateforme, exoneration
  hebergement_id [→ hebergements, obligatoire] hébergement du séjour
  client_id [→ clients, obligatoire] client du séjour
  chambre [texte] chambre ou emplacement
  arrivee_le [jour, obligatoire] arrivée
  depart_prevu_le [jour, obligatoire] départ prévu, puis jour du départ quand le séjour se facture
  personnes [petit, obligatoire] personnes annoncées à l'arrivée ; chaque ligne de nuitées porte les siennes
  plateforme [texte] case « Taxe collectée par la plateforme » : nom de la plateforme ; vide : la case n'est pas cochée
  exoneration [liste(saisonnier, location_longue, domicilie)] exonération de tout le document, à Saint-Barthélemy et à Saint-Pierre-et-Miquelon seulement
  total_provisoire [centimes] total TTC de la note, lignes annulées déduites et taxe de séjour prévue comprise, écrit dans la transaction de
  ferme_le [instant] fermeture du séjour ; vide : il est en cours
  facture_id [→ factures] ticket ou facture qui facture le séjour ; vide pour un séjour en cours, ou fermé sans aucune somme
  hebergement_libelle [texte] nom de l'hébergement, figé à la facturation, que porte l'état de la taxe
  hebergement_adresse [texte] adresse de l'hébergement, figée à la facturation, que porte l'état de la taxe
  numero_declaration [texte] numéro de déclaration du meublé, figé à la facturation ; vide : le meublé n'en a pas, ce que l'état signale
  depart_sans_paiement_le [jour] signalement au maire d'un départ sans paiement

sequences_documents : dernier numéro donné de chaque série de numérotation de l'établissement, année par année, sans trou.
  formulaire : aucune
  serie [liste(fac, tk, av, dev, rp, rr, rac, ind, acc, ctr, bc, z, clm, cle, ach, avf, inv, res, cmp, cas, produit, oc, obligatoire] série : facture, ticket, avoir, devis, reçus de paiement, de remboursement, d'acompte et d'indemnité, acceptat
  annee [petit] année civile de la série au calendrier de l'établissement ; vide pour les références de produits et les numéro
  dernier_numero [entier] dernier numéro donné, verrouillé et avancé dans la transaction qui émet le document

services : fiche d'un service vendu par l'établissement, avec son prix de référence, son taux et ce qui décide de sa TVA et de ses mentions.
  formulaire : nom, categorie_id, prix_ttc, taux_tva, unite_vente, propose_a_la_caisse, frais_accessoires, lieu_taxation, service_electronique, prestation_immaterielle, operation_metier, travaux_logement, travaux_decennale, reparation_entretien, formule, composants_noms, composants_prix_ttc, composants_taux, composant_hebergement
  nom [texte, obligatoire] nom
  nom_cle [clé(nom), obligatoire] nom sans casse ni accents
  categorie_id [→ categories_produits] catégorie, de sorte « catégorie »
  prix_ttc [centimes] prix de référence TTC ; vide : le prix se fixe à chaque vente
  taux_tva [taux(0,2000), obligatoire] taux de TVA du prix de référence, proposé à la vente
  unite_vente [texte] unité imprimée sur la ligne (« l'heure », « le quart d'heure »)
  propose_a_la_caisse [booléen] « Proposé à la caisse » ; décoché, il quitte la caisse et les ventes
  frais_accessoires [booléen] frais de livraison ou accessoires : vendus avec des biens, ils suivent leur taux
  lieu_taxation [liste(regle_generale, immeuble, restauration, hebergement, location_courte_duree, transport_personnes, manifes] « Où ce service est-il taxé ? »
  service_electronique [booléen] service électronique, de télécommunication ou de radiodiffusion
  prestation_immaterielle [booléen] prestation immatérielle ; cochée d'office dans un cabinet
  operation_metier [booléen] « Opération métier (CIBS L. 233-11) »
  travaux_logement [booléen] « Travaux dans un logement », dans un établissement « Chantiers »
  travaux_decennale [booléen] « Travaux soumis à l'assurance décennale », cochée d'office dans un établissement « Chantiers »
  reparation_entretien [booléen] « Réparation ou entretien », dans un établissement « Chantiers »
  formule [booléen] formule d'hébergement à prix unique ; elle ne se vend pas sans ses composants
  composants_noms [liste de texte] noms des composants de la formule, dans leur ordre
  composants_prix_ttc [liste de grand] prix TTC à la carte de chacun, en centimes, dans le même ordre
  composants_taux [liste de petit] taux de TVA de chacun, en centièmes de point
  composant_hebergement [petit] rang du composant qui est l'hébergement, base de la taxe de séjour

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

totaux_ajustements_stock_jour : quantités, valeur HT et TVA à reverser des fiches de stock validées d'un jour, par nature et par motif, tenues dans la transaction de chaque validation et recom
  formulaire : aucune
  jour [jour, obligatoire] date des fiches, dans le calendrier de l'établissement
  nature [liste(comptage, casse), obligatoire] nature des fiches
  motif [liste(ecart, destruction, perte, vol, don), obligatoire] écart d'un comptage, ou motif d'une casse
  demarque_inconnue [booléen] manquants d'un comptage notés « Démarque inconnue »
  quantite_sortie [grand(0,99999999999999)] unités sorties
  quantite_entree [grand(0,99999999999999)] unités entrées
  valeur_sortie_ht [centimes] valeur HT des sorties, en positif
  valeur_entree_ht [centimes] valeur HT des entrées
  tva_a_reverser [centimes] TVA à reverser des fiches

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

vigilances_lcbft : la vigilance anti-blanchiment d'un dossier : à l'entrée en relation puis à chaque revue, l'identité du client, son niveau de risque, les diligences et la décisi
  formulaire : faite_le, niveau, personne_politiquement_exposee, pays_liste, diligences, motif_du_niveau, decision
  dossier_id [→ dossiers_cabinet, obligatoire] dossier
  lien_id [→ relations_dossier, obligatoire] lien de la relation où la vigilance se range
  faite_le [jour, obligatoire] date réelle de la vigilance, saisie ; `created_at` dit celle de l'enregistrement
  denomination [texte, obligatoire] dénomination du client, copiée de son identité légale
  forme_juridique [texte] forme juridique, copiée de même
  immatriculation [texte] immatriculation, copiée de même
  adresse_siege [texte] adresse du siège, copiée de même
  representant_legal [texte] représentant légal, copié de même
  identite_source [liste(rne, sirene), obligatoire] registre national des entreprises, ou répertoire Sirene
  identite_lue_le [instant, obligatoire] date de la lecture de cette source
  niveau [liste(faible, moyen, eleve), obligatoire] niveau de risque choisi par le signataire, jamais précoché
  personne_politiquement_exposee [booléen, obligatoire] le client ou son bénéficiaire effectif est une personne politiquement exposée
  pays_liste [booléen, obligatoire] un pays listé est en cause
  renforcee [calculé booléen : `niveau = 'eleve' OR personne_politiquement_exposee OR pays_liste`, obligatoire] « Vigilance renforcée », sinon « Vigilance standard »
  diligences [texte] diligences consignées par le signataire
  motif_du_niveau [texte] motif d'un niveau changé à une revue
  decision [liste(acceptee, refusee, en_attente_accord), obligatoire] accepter ou garder la mission, la refuser, ou attendre l'accord exigé
  accord_par_id [→ users] responsable du dispositif ou propriétaire qui donne son accord
  accord_par_nom [texte] son nom à cet instant
  accord_le [instant] accord exigé pour une personne politiquement exposée ou un pays listé
  prochaine_revue_le [jour] date de la revue suivante, d'après le délai du niveau ; vide sans délai réglé
  revue_par_id [→ users, obligatoire] signataire du dossier
  revue_par_nom [texte, obligatoire] son nom à cet instant
  remplacee_le [instant] revue suivante de la même relation

Tables sans saisie, dont les colonnes viennent du calcul : 
