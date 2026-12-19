"""Pages sœurs « à trancher » de freres_w.py, tranchées une par une le 15/12/2026 (étude W), chaque page relue aujourd'hui.
Une page reçoit l'ajout de la page du plan du même écran quand cet ajout serait à l'écran dans son état à elle, selon les règles
écrites ; sinon elle ne change pas, et la raison s'écrit en une ligne, avec sa règle.
  - CHANGE : page → compte, lot, changements [(texte, règles)], note ; la façon et l'origine viennent de freres.json, sauf FACON ;
  - NE_CHANGE_PAS : page → (raison, règle) ou (raison, règle, ce que la page montre à elle).
Lu par donnees_plan_w.py (pages ajoutées au plan, marquées « soeur ») et par freres_w.py (o-freres.txt, freres.json)."""

M1D = 'images-module-1d/images-module-'
HP = 'H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express)'
RD = 'R. Diallo · Vendeur · Montreuil · Croix-de-Chavaux (SAS Mobile Express ; m01.js l. 129)'

# ---- textes repris de la page du plan (même texte et même règle : même id)
E19_A1 = ('Ajout · bascule « Grouper par modèle » au-dessus de la liste, à gauche de « Colonnes » ; Montreuil n’a aucun modèle : la '
          'liste, ses 11 produits, ses tuiles et « Affichage de 1 à 11 sur 11 » ne changent pas',
          'catalogue.md l. 52 ; donnees-fixes-des-images.md l. 177 (le modèle est à Paris 11e)')
E19_A1_10 = ('Ajout · bascule « Grouper par modèle » au-dessus de la liste, à gauche de « Colonnes » ; Montreuil n’a aucun modèle : la '
             'liste, ses 10 produits, ses tuiles et « Affichage de 1 à 10 sur 10 » ne changent pas',
             'catalogue.md l. 52 ; donnees-fixes-des-images.md l. 177 (le modèle est à Paris 11e)')
E19_A2 = ('Ajout · bouton « Nouveau modèle » à côté de « Nouveau produit »', 'catalogue.md l. 52 (le modèle se gère par qui crée et modifie les fiches)')
E52_REGLE = 'catalogue.md l. 52 (une fiche existante se rattache à un modèle ou s’en détache sans rien changer de ses documents ni de son stock)'
N198 = ('Ajout · sous « Étiquettes de prix », le champ « Ajouter les déclinaisons d’un modèle », vide, avec la bulle « Aucun modèle dans cet établissement » : '
        'Montreuil n’a aucun modèle, la liste de ses quatre produits ne change pas', 'catalogue.md l. 52 (le modèle sert à imprimer les étiquettes) ; ecrans.md l. 64 et l. 65 (contraste du champ vide)')
E55_REPRENDRE = ('Ajout · bouton « Reprendre une commande » en tête du formulaire, à côté du fournisseur', 'achats-et-stock.md l. 117')
E56_ECHEANCE = ('Ajout · après « Date de la facture du fournisseur 13/11/2027 », la ligne « Échéance 13/12/2027 »',
                'prix-et-tva-des-achats.md l. 22 ; donnees-fixes-des-images.md l. 179')
E56_RESTANT = ('Ajout · après « Total après avoirs fournisseur 1 037,71 € », la ligne « Restant à payer 864,76 € » et sa bulle « Ce que demande la facture du fournisseur : son HT, la TVA étant autoliquidée, net de ses avoirs fournisseur (926,62 € − 61,86 €). »',
               'prix-et-tva-des-achats.md l. 22 (le restant à payer part du HT quand la TVA est autoliquidée, net des avoirs) ; donnees-fixes-des-images.md l. 179 ; calcul en centimes : 92 662 − 6 186 = 86 476')
E56_NOTER = ('Ajout · bouton « Noter le paiement » à côté de « Créer un avoir fournisseur »', 'comptabilite.md l. 94 ; prix-et-tva-des-achats.md l. 22')
E59_TEXTE = ('avant « Enregistrer », le bloc « Remise de fidélité » : « Seuil 500,00 € HT », « Remise 5 % », « En vigueur depuis le 01/11/2027 » et la phrase « Le cumul HT des ventes d’un client identifié, net des avoirs, se compte depuis sa dernière remise de fidélité ; rien ne s’écrit sur sa fiche. »')
E59_REGLE = 'catalogue.md l. 83 ; abonnements.md l. 33 (Étendue et Complète ; SAS Mobile Express est dans la Complète, donnees-fixes-des-images.md l. 188) ; donnees-fixes-des-images.md l. 185'
E76_BL = ('Ajout · bouton « Imprimer un bon de livraison » après « Envoyer par e-mail »', 'documents-de-vente.md l. 129 ; donnees-fixes-des-images.md l. 184')

CHANGE = {
    # ---- E19.1, liste des produits (lot W1)
    M1D + '19-E19.1-produits-aucun-inventaire.html': {
        'compte': HP, 'lot': 'W1', 'changements': [E19_A1, E19_A2],
        'note': 'même liste que la page du plan (11 produits, « Affichage de 1 à 11 sur 11 »), seule la tuile de l’inventaire diffère'},
    M1D + '19-E19.1-produits-menu-ouvert.html': {
        'compte': HP, 'lot': 'W1', 'changements': [E19_A1_10, E19_A2],
        'note': 'liste de 10 produits (« Affichage de 1 à 10 sur 10 »), menu ouvert par-dessus'},
    M1D + '19-E19.1-produits-sans-valeur.html': {
        'compte': RD, 'lot': 'W1', 'changements': [E19_A1],
        'note': 'sans « Nouveau modèle » : R. Diallo, vendeur, ne crée ni ne modifie les fiches de produit (catalogue.md l. 52), et la page n’a pas « Nouveau produit »'},
    M1D + '19-E19.1-produits-lecture-seule.html': {
        'compte': HP, 'lot': 'W1', 'changements': [E19_A1_10], 'facon': 'part-passe-c', 'o': 'images-module-19/E19.1-produits-lecture-seule.html',
        'note': 'sans « Nouveau modèle » : société suspendue, lecture seule (societe-et-etablissements.md l. 18) ; la bascule ne change que l’affichage'},
    # ---- E5.2, fiche d'un produit (lot W1)
    M1D + '05-E5.2-fiche-produit-achats.html': {
        'compte': HP, 'lot': 'W1',
        'changements': [('Ajout · sous « Couleur — », la ligne « Modèle — » et le lien « Rattacher à un modèle » (Support voiture magnétique n’a ni taille, ni couleur, ni modèle)', E52_REGLE)],
        'note': 'fiche de SUP-VOIT, onglet « Achats »'},
    M1D + '05-E5.2-fiche-produit-sans-valeur.html': {
        'compte': RD, 'lot': 'W1',
        'changements': [('Ajout · sous « Couleur — », la ligne « Modèle — », sans lien (Carte microSD 128 Go n’a ni taille, ni couleur, ni modèle ; '
                         'R. Diallo, vendeur, ne modifie pas les fiches de produit)',
                         'catalogue.md l. 52 (le modèle se gère par qui crée et modifie les fiches de produit)')],
        'note': 'sans le lien de rattachement à un modèle : la page de R. Diallo n’a pas de bouton de modification de la fiche (catalogue.md l. 52)'},
    # ---- N19.8, étiquettes de prix (lot W1)
    'images-module-19/N19.8-etiquettes-de-prix-planche-40.html': {
        'compte': HP, 'lot': 'W1', 'changements': [N198],
        'note': 'mêmes quatre produits que la page du plan, format 40 étiquettes'},
    # ---- E5.4, liste des achats (lot W1b, ajouté juste après W1, qui a ses 35 pages)
    M1D + '05-E5.4-liste-achats-lecture-seule.html': {
        'compte': HP, 'lot': 'W1b',
        'changements': [('Ajout · bouton « Commandes » à droite du titre « Factures d’achat », au-dessus du bandeau de la lecture seule ; il ouvre la liste des commandes, en consultation '
                         '(QM149 : pas de colonne des échéances, voir les questions)',
                         'achats-et-stock.md l. 117 ; societe-et-etablissements.md l. 18 (consultation et téléchargements) ; abonnements.md l. 33 (le bon de commande est dans chaque formule)')],
        'note': 'la page n’a pas « Nouvelle facture d’achat » (lecture seule) : le bouton se place à côté du titre'},
    # ---- E5.5, nouvelle facture d'achat, facture à recevoir (lot W1b, avec les autres pages sœurs de E5.5)
    M1D + '05-E5.5-facture-a-recevoir.html': {
        'compte': HP, 'lot': 'W1b',
        'changements': [('Ajout · après « N° du bon de livraison * », le champ facultatif « N° du bon de commande »',
                         'achats-et-stock.md l. 117 (« Reprendre une commande » recopie son numéro dans le champ du bon de commande) ; achats-et-stock.md l. 28 (la facture à recevoir se valide sur le numéro et la date du bon de livraison)'),
                        E55_REPRENDRE],
        'note': 'sans le champ « Échéance » : la facture du fournisseur, qui l’écrit, n’est pas encore là (prix-et-tva-des-achats.md l. 22 ; QM154)'},
    'images-module-20b/F20b.2-E5.5-facture-a-recevoir-piece.html': {
        'compte': HP, 'lot': 'W1b',
        'changements': [('Ajout · après « N° du bon de livraison * », le champ facultatif « N° du bon de commande »',
                         'achats-et-stock.md l. 117 (« Reprendre une commande » recopie son numéro dans le champ du bon de commande) ; achats-et-stock.md l. 28 (la facture à recevoir se valide sur le numéro et la date du bon de livraison)'),
                        E55_REPRENDRE],
        'note': 'même formulaire que images-module-1d/images-module-05-E5.5-facture-a-recevoir.html, pièce déposée ; sans le champ « Échéance » (prix-et-tva-des-achats.md l. 22 ; QM154)'},
    # ---- E5.6, fiche d'un achat (lot W1b)
    'images-module-20/F20.8-E5.6-fiche-achat-bandeau-comptable.html': {
        'compte': HP, 'lot': 'W1b', 'changements': [E56_ECHEANCE, E56_RESTANT, E56_NOTER],
        'note': 'même achat ACH-MTR-2027-000088 que la page du plan, bandeau du cabinet'},
    'images-module-20/F20.8-E5.6-fiche-achat-bandeau-sans-comptable.html': {
        'compte': HP, 'lot': 'W1b', 'changements': [E56_ECHEANCE, E56_RESTANT, E56_NOTER],
        'note': 'même achat ACH-MTR-2027-000088 que la page du plan, bandeau sans comptable'},
    M1D + '05-E5.6-fiche-achat-frais.html': {
        'compte': HP, 'lot': 'W1b',
        'changements': [('Ajout · après « Date de la facture du fournisseur 22/11/2027 », la ligne « Échéance 15/12/2027 » (QM153)',
                         'prix-et-tva-des-achats.md l. 22 ; données fixes proposées W1b'),
                        ('Ajout · après « Total après avoirs fournisseur 2 143,97 € », la ligne « Restant à payer 2 143,97 € » et sa bulle « Ce que demande la facture du fournisseur : son TTC, qu’aucun avoir fournisseur ne réduit. » (QM153)',
                         'prix-et-tva-des-achats.md l. 22 (le restant à payer part du TTC, net des avoirs fournisseur) ; données fixes proposées W1b'),
                        E56_NOTER],
        'note': 'achat ACH-MTR-2027-000089 de Reconditionneur Atlantique, en France, sans avoir fournisseur'},
    'images-module-20b/F20b.3-E5.6-fiche-achat-frais-piece-ouvrable.html': {
        'compte': HP, 'lot': 'W1b',
        'changements': [('Ajout · après « Date de la facture du fournisseur 22/11/2027 », la ligne « Échéance 15/12/2027 » (QM153)',
                         'prix-et-tva-des-achats.md l. 22 ; données fixes proposées W1b'),
                        ('Ajout · après « Total après avoirs fournisseur 2 143,97 € », la ligne « Restant à payer 2 143,97 € » et sa bulle « Ce que demande la facture du fournisseur : son TTC, qu’aucun avoir fournisseur ne réduit. » (QM153)',
                         'prix-et-tva-des-achats.md l. 22 (le restant à payer part du TTC, net des avoirs fournisseur) ; données fixes proposées W1b'),
                        E56_NOTER],
        'note': 'même achat ACH-MTR-2027-000089 que images-module-1d/images-module-05-E5.6-fiche-achat-frais.html, pièce ouvrable'},
    M1D + '05-E5.6-joindre-la-facture.html': {
        'compte': HP, 'lot': 'W1b',
        'changements': [('Ajout · dans la fenêtre « Joindre la facture », après « Date de la facture du fournisseur », le champ facultatif « Échéance » et son aide « La date d’échéance écrite sur la facture du fournisseur, s’il en a une. » (QM154)',
                         'prix-et-tva-des-achats.md l. 22 (échéance facultative, celle qu’écrit la facture du fournisseur) ; achats-et-stock.md l. 28 (« Joindre la facture » recopie le numéro, la date et les montants de la facture)')],
        'note': 'la fiche de ACH-MTR-2027-000092, derrière la fenêtre, ne reçoit ni échéance, ni restant à payer, ni « Noter le paiement » : facture à recevoir (QM154)'},
    # ---- E5.9, paramètres « Prix de vente » (lot W1b)
    M1D + '05-E5.9-essai-arrondi-au-dessus.html': {
        'compte': HP, 'lot': 'W1b', 'changements': [('Ajout · ' + E59_TEXTE, E59_REGLE)],
        'note': 'mêmes paramètres de Montreuil que la page du plan, essai du barème arrondi au-dessus'},
    M1D + '05-E5.9-prix-de-vente-lecture-seule.html': {
        'compte': HP, 'lot': 'W1b', 'changements': [('Ajout · en lecture, comme le reste du barème que la page montre, ' + E59_TEXTE, E59_REGLE)],
        'facon': 'part-a-creer', 'o': 'images-module-05/E5.9-prix-de-vente-lecture-seule.html',
        'note': 'le compte consulte le barème sans le régler (bandeau de la page) : le réglage de la remise de fidélité, dans les mêmes paramètres, se montre en lecture'},
    # ---- E7.6 et E7.2, bon de livraison (lot W2)
    M1D + '07-E7.6-facture-envoyer-par-e-mail-premier-envoi.html': {
        'compte': HP, 'lot': 'W2', 'changements': [E76_BL],
        'note': 'même facture FAC-MTR-2027-000394 que la page du plan (CAB-USBC1, COQ-IP15 : des biens), fenêtre « Envoyer par e-mail » par-dessus'},
    M1D + '07-E7.2-fiche-devis-accepte-retractation.html': {
        'compte': HP, 'lot': 'W2',
        'changements': [('Ajout · bouton « Imprimer un bon de livraison » après « Transformer en facture » (le devis accepté DEV-MTR-2027-000079 porte deux produits, ECR-A15 et FILM-A15, et un service, que le bon n’imprime pas)',
                         'documents-de-vente.md l. 129')],
        'note': 'devis accepté, délai de rétractation en cours : la règle n’attend pas la fin du délai'},
    # ---- E6.2, liste des factures (lot W6, page de la liste K)
    M1D + '06-E6.2-factures-lecture-seule.html': {
        'compte': HP, 'lot': 'W6',
        'changements': [('Ajout · bouton « Modèles répétés » à droite du titre « Factures », au-dessus du bandeau de la lecture seule ; il ouvre la liste des modèles, en consultation ; '
                         'Montreuil n’a aucun modèle répété : la tuile « À émettre 2 », la liste et ses compteurs ne changent pas (QM150)',
                         'documents-de-vente.md l. 115 à l. 120 ; societe-et-etablissements.md l. 18 (consultation et téléchargements) ; abonnements.md l. 33')],
        'note': 'établissement fermé, lecture seule : la page n’a pas « Nouvelle facture », le bouton se place à côté du titre'},
}

_N254 = ('la page montre un autre onglet de la fiche ; la formule va dans l’onglet « Abonnement », après « État Actif » (N25.4-fiche-societe-validee-abonnement)',
         'administration-de-l-editeur.md l. 44 (la fiche montre à part identité, établissements, comptes, vérification, abonnement, procédures et ouvertures)',
         'onglet « %s »')
_E76_SERVICE = 'la facture ne porte qu’une ligne de service : aucun bien, donc pas de bon de livraison'
NE_CHANGE_PAS = {
    M1D + '05-E5.6-fiche-achat-a-recevoir.html': (
        'facture à recevoir ACH-MTR-2027-000092 : ni échéance (aucune facture du fournisseur ne l’écrit encore), ni restant à payer, ni « Noter le paiement » avant « Joindre la facture »',
        'prix-et-tva-des-achats.md l. 22 ; achats-et-stock.md l. 28 ; QM154, option a'),
    M1D + '07-E7.6-facture-encaisser-intervention-urgente.html': (_E76_SERVICE, 'documents-de-vente.md l. 129', 'FAC-MTR-2027-000410 : Dépannage : remplacement du connecteur de charge'),
    M1D + '07-E7.6-facture-encaisser-refuse-sept-jours.html': (_E76_SERVICE, 'documents-de-vente.md l. 129', 'FAC-MTR-2027-000415 : Remplacement de batterie'),
    M1D + '07-E7.6-facture-envoyer-prefere-le-papier.html': (_E76_SERVICE, 'documents-de-vente.md l. 129', 'FAC-MTR-2027-000415 : Remplacement de batterie'),
    M1D + '07-E7.6-fiche-facture-devis-signe-hors-etablissement.html': (_E76_SERVICE, 'documents-de-vente.md l. 129', 'FAC-MTR-2027-000415 : Remplacement de batterie'),
    'images-module-25/N25.16-virement-recu.html': (
        'la fenêtre « Noter un virement reçu » ne montre que le numéro de la facture, la date, le montant et la référence, ni la société ni les lignes : la formule se lit sur la facture (N25.16-facture-de-piliqi)',
        'abonnements.md l. 54 et l. 94 (la formule est celle des lignes de la facture ; la note d’un virement reçu, par un seul opérateur)'),
    'images-module-25/N25.4-fiche-societe-attente.html': (_N254[0], _N254[1], _N254[2] % 'Identité et état'),
    'images-module-25/N25.4-fiche-societe-close.html': (_N254[0], _N254[1], _N254[2] % 'Identité et état'),
    'images-module-25/N25.4-fiche-societe-mise-en-demeure.html': (_N254[0], _N254[1], _N254[2] % 'Identité et état'),
    'images-module-25/N25.4-fiche-societe-resiliee.html': (_N254[0], _N254[1], _N254[2] % 'Identité et état'),
    'images-module-25/N25.4-fiche-societe-revoquee.html': (_N254[0], _N254[1], _N254[2] % 'Identité et état'),
    'images-module-25/N25.4-fiche-societe-suspendue-editeur.html': (_N254[0], _N254[1], _N254[2] % 'Identité et état'),
    'images-module-25/N25.4-fiche-societe-suspendue-impaye.html': (_N254[0], _N254[1], _N254[2] % 'Identité et état'),
    'images-module-25/N25.4-fiche-societe-validee.html': (_N254[0], _N254[1], _N254[2] % 'Identité et état'),
    'images-module-25/N25.4-fiche-societe-validee-comptes.html': (_N254[0], _N254[1], _N254[2] % 'Comptes'),
    'images-module-25/N25.4-fiche-societe-validee-etablissements.html': (_N254[0], _N254[1], _N254[2] % 'Établissements'),
    'images-module-25/N25.4-fiche-societe-validee-ouvertures.html': (_N254[0], _N254[1], _N254[2] % 'Ouvertures'),
    'images-module-25/N25.4-fiche-societe-validee-procedures.html': (_N254[0], _N254[1], _N254[2] % 'Procédures'),
    'images-module-25/N25.4-fiche-societe-validee-verification.html': (_N254[0], _N254[1], _N254[2] % 'Vérification'),
}
