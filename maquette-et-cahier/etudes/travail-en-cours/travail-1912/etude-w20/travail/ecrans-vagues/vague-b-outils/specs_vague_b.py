"""Ce que chaque famille de pages de la vague B change (règles a38cd995), lu par generer_vague_b.py.
Chaque texte qui doit apparaître est mot pour mot celui d'une règle, ou un montant d'un cas de calculs-vague-b.json."""

BULLE = "Chaque paiement réussi par un lien : 0,22 € TTC pour PILIQI, en plus des frais de Stripe."
BULLE_ZERO = "Aucune commission pour PILIQI : seuls les frais de Stripe s'appliquent."
CASE = "J'accepte que Stripe retienne pour PILIQI, sur chaque paiement réussi par un lien, 0,22 € TTC, en plus de ses propres frais."
PEL_METROPOLE = "Chaque paiement réussi : 0,22 € TTC retenus par Stripe pour PILIQI, en plus des frais de Stripe."
PEL_SANS_TVA = "Chaque paiement réussi : 0,22 € retenus par Stripe pour PILIQI, sans TVA, en plus des frais de Stripe."
PEL_ZERO = "Aucune commission pour PILIQI."
PLACE_TITRE = "Place des documents déposés"
PLACE_NE_COMPTENT = ("Ne comptent pas : les documents faits par PILIQI, les factures électroniques reçues et les fichiers "
                     "que la loi demande, comme le livre de police.")
PLACE_COMPTABLE = "Les documents que votre comptable dépose chez vous comptent dans cette place ; ses dépôts ne sont jamais refusés."
PLACE_STOCKAGE = "1,4 Go utilisés · sans limite avec « Stockage »"
# Place des documents déposés de SARL Hôtel des Tilleuls et de SAS Atelier Morel, qui ont « Stockage » (questions.md Q54)
PLACE_STOCKAGE_HT = "2,3 Go utilisés · sans limite avec « Stockage »"
PLACE_STOCKAGE_AM = "860,5 Mo utilisés · sans limite avec « Stockage »"
# Textes de la place au-delà de la place comprise après le retrait de « Stockage » (place-des-documents.md l. 23), et des refus et
# de l'alerte née d'un envoi du comptable (l. 18 et l. 21) ; Mobile Express retire « Stockage » le 03/12/2027, effet le 01/01/2028.
RETRAIT_STOCKAGE_PLEINE = ("Vos documents déposés occupent 1,4 Go pour 1 Go compris. Sans « Stockage », rien ne s'efface, mais vos nouveaux "
                           "dépôts seront refusés à partir du 01/01/2028 : vos documents se gardent dix ans, et la place utilisée ne "
                           "redescendra presque jamais sous 1 Go.")
RETRAIT_STOCKAGE_80 = ("Vos documents déposés occupent 900 Mo sur le 1 Go compris. Sans « Stockage », vos nouveaux dépôts seront refusés "
                       "dès que la place sera pleine ; rien ne s'efface.")
FIN_STOCKAGE = ("« Stockage » a pris fin : vos documents déposés occupent 1,4 Go pour 1 Go compris ; vos nouveaux dépôts sont refusés. "
                "Rien ne s'efface.")
REFUS_PLACE = "Ces fichiers n'ont pas été enregistrés : la place des documents déposés de la société est pleine. Rien ne s'efface."
REFUS_PLACE_UN = "Ce fichier n'a pas été enregistré : la place des documents déposés de la société est pleine. Rien ne s'efface."
REFUS_PLACE_AJOUTEZ = "Ajoutez « Stockage » dans l'espace de la société, page « Abonnement »."
REFUS_PLACE_AUTRE = "Ces fichiers n'ont pas été enregistrés pour le moment. Rien ne s'efface. Demandez au propriétaire."
REFUS_PLACE_RESTE = "Il reste 2,1 Mo ; cet envoi pèse 4,2 Mo."
AJOUTER_STOCKAGE = "Ajouter « Stockage »"
# Place comprise du forfait propre de Logistique Rivage et sa place utilisée le 05/01/2028 (administration-de-l-editeur.md l. 32 ; questions.md Q67)
PLACE_LR = "3,1 Go utilisés sur 5 Go compris"
PLACE_COMPRISE_LR = "Place comprise des documents déposés : 5 Go"
# Statistiques de l'éditeur (administration-de-l-editeur.md l. 69 ; questions.md Q64)
STAT_PLACE = "Place utilisée par toutes les sociétés : 146,3 Go"
STAT_COMMISSIONS = "Commissions de novembre 2027, toutes les sociétés : 82 paiements, 18,04 € retenus par Stripe"
STAT_PHRASE_AVANT = ("Aucun montant, aucune société : la page compte, pour les seuls jours affichés, les tickets, factures et avoirs de tous "
                     "les établissements ; un nombre inférieur à 10 s'affiche « moins de 10 ».")
STAT_PHRASE = ("Aucune société nommée : la page compte, pour les seuls jours affichés, les tickets, factures et avoirs de tous les "
               "établissements, sans aucun montant de leurs ventes, et additionne la place utilisée par toutes les sociétés et les "
               "commissions de chaque mois ; un nombre inférieur à 10 s'affiche « moins de 10 ».")
# Factures d'une société payée à l'année, comptées sur l'année payée (abonnements-formules.md l. 48 ; questions.md Q65)
AU_DELA_MOIS = "Factures au-delà : chaque mois, 0,30 € HT la facture, sans remise, sur une facture du 1er du mois suivant."
AU_DELA_ANNEE = ("Factures au-delà du nombre de l'année : 0,30 € HT la facture, sans remise, comptée à la fin de son mois et facturée "
                 "le 1er du mois suivant.")
NOMBRE_ANNEE_HAUSSE = "Nombre de factures de l'année : 305 au lieu de 240, 65 de plus."
PAS_ICI_INVITATION = ("La phrase de la place de l'invitation (« Les documents que Cabinet Exemple déposera chez vous compteront dans la "
                      "place de vos documents ; ses dépôts ne sont jamais refusés. ») ne va pas sur cet écran : elle va sur la page de "
                      "l'invitation elle-même, images-module-13/N13.5-invitation-du-cabinet.html, écran C14, dessiné en vague C "
                      "(place-des-documents.md l. 22 ; cabinets.md l. 52 ; questions.md Q71).")
PLEINE_COMPTABLE = ("La place de vos documents déposés est pleine : vos prochains dépôts seront refusés ; ceux de votre comptable continuent. "
                    "Rien ne s'efface ; les documents faits par PILIQI et les factures électroniques reçues continuent sans limite.")
LIEN_FIN = "Le lien avec Cabinet Exemple prendra fin le 01/01/2028."
COMMISSION_MOTIF = "Commission de PILIQI, facture attendue"
COMMISSION_COLONNE = "Commission de PILIQI"
# Versements de Stripe de Mobile Express (questions.md Q56) : un montant de la page (frais d'avant, ou net versé) fait apparaître la
# commission de PILIQI retenue (et les frais de Stripe) de son versement : (texte de la page, textes qui apparaissent, cas)
VERSEMENTS_SI = [("28,60 €", ["1,32 €"], "VERS-7Q2F-1202"), ("1 391,46 €", ["1,32 €", "27,28 €"], "VERS-7Q2F-1202"),
                 ("15,40 €", ["0,44 €"], "VERS-9K4D-1130"), ("23,53 €", ["0,66 €"], "VERS-4K9D-1206"),
                 ("19,30 €", ["0,88 €"], "VERS-7Q2F-1125"), ("11,80 €", ["0,44 €"], "VERS-7Q2F-1118")]
SEUL_PROPRIO = "Seul le propriétaire change les fonctions et les options."
CHANGER = "Changer vos fonctions et vos options"
PLAFOND = "Plafond de 79 € HT par mois"
FORFAIT = "Forfait"
PPL = "Paiement par lien"

R_FORFAIT = "abonnements-formules.md l. 19"
R_DANS_FORFAIT = "abonnements-formules.md l. 20"
R_PPL = "abonnements-formules.md l. 26"
R_CABINET = "abonnements-formules.md l. 27"
R_MENUS = "abonnements-formules.md l. 30"
R_GARDE = "abonnements-formules.md l. 31"
R_LIENS = "abonnements-formules.md l. 32"
R_OPTIONS = "abonnements-formules.md l. 33"
R_DU_MOIS = "abonnements-formules.md l. 35"
R_COMPTES = "abonnements-formules.md l. 37"
R_PREMIERES = "abonnements-formules.md l. 42"
R_CHANGER = "abonnements-formules.md l. 43"
R_RETIRER = "abonnements-formules.md l. 44"
R_RETIRER_VC = "abonnements-formules.md l. 45"
R_SUSPENSION_LIEN = "abonnements-formules.md l. 29"
R_PRIX_GARDES = "abonnements-formules.md l. 47"
R_ANNEE = "abonnements-formules.md l. 48"
R_PASSER = "abonnements-formules.md l. 49"
R_CG = "abonnements-formules.md l. 53"
R_PLAFOND = "abonnements-formules.md l. 54"
R_STOCKAGE = "abonnements-formules.md l. 56"
R_GRISEE = "abonnements-formules.md l. 57"
R_LIGNES = "abonnements.md l. 45"
R_LIGNE_AJOUT = "abonnements.md l. 46"
R_QUI_VOIT = "abonnements.md l. 36"
R_AUTRES_COMPTES = "abonnements.md l. 37"
R_CHANGEMENT_PRIX = "abonnements.md l. 82"
R_RESILIER = "abonnements.md l. 78"
R_BANQUE_STRIPE = "comptabilite-cloture-banque-et-tresorerie.md l. 37"
R_VOTRE_ABO = "abonnements.md l. 33"
R_COM_MONTANT = "commission-paiement-en-ligne.md l. 22"
R_COM_FACTURE = "commission-paiement-en-ligne.md l. 23"
R_COM_HT_TVA = "commission-paiement-en-ligne.md l. 24"
R_COM_AVOIR = "commission-paiement-en-ligne.md l. 30"
R_COM_REMB = "commission-paiement-en-ligne.md l. 26"
R_COM_PRIX = "commission-paiement-en-ligne.md l. 27"
R_COM_ANNONCE = "commission-paiement-en-ligne.md l. 28"
R_COM_EDITEUR = "commission-paiement-en-ligne.md l. 32"
R_COM_TABLES = "commission-paiement-en-ligne.md l. 29"
R_COM_CABINET = "commission-paiement-en-ligne.md l. 36"
R_COM_ECRANS = "commission-paiement-en-ligne.md l. 38"
R_PLACE_REFUS = "place-des-documents.md l. 18"
R_PLACE_PIECE = "place-des-documents.md l. 19"
R_PLACE_ALERTES = "place-des-documents.md l. 21"
R_PLACE_PAGE = "place-des-documents.md l. 22"
R_PLACE_RETRAIT = "place-des-documents.md l. 23"
R_INT_STRIPE = "integrations-et-paiement-en-ligne.md l. 16"
R_INT_ECRANS = "integrations-et-paiement-en-ligne.md l. 22"
R_INT_CONNEXION = "integrations-et-paiement-en-ligne.md l. 31"
R_INT_VERSEMENT = "integrations-et-paiement-en-ligne.md l. 48"
R_ECRAN_PEL = "ecrans.md l. 96"
R_CONFIDENTIALITE = "donnees-personnelles.md l. 39"
R_IMPORT = "facture-electronique.md l. 45"
R_CHARGES_TYPE = "charges-et-tva.md l. 32"
R_EREPORTING = "facture-electronique.md l. 101"
R_VITESSE = "developpement.md l. 36"
R_ADMIN_DEUX = "administration-de-l-editeur.md l. 30"
R_ADMIN_TRAITER = "administration-de-l-editeur.md l. 31"
R_ADMIN_LECTURE = "administration-de-l-editeur.md l. 46"
R_ADMIN_FORFAIT = "administration-de-l-editeur.md l. 32"
R_ADMIN_STATS = "administration-de-l-editeur.md l. 69"
R_ADMIN_A_TRAITER = "administration-de-l-editeur.md l. 91"
R_ALERTES_FACTURES = "abonnements-formules.md l. 41"
R_OSS_FORFAIT = "guichet-unique-oss.md l. 90"
R_FORTAIT_COMPTES = "abonnements-formules.md l. 19"
R_W29 = "comptes-et-equipe.md l. 33"
R_W29_CAISSE = "caisse-et-clotures.md l. 18"
R_MICRO = "regime-micro-et-reel.md l. 29"

# Familles, dans l'ordre : la première dont le motif (expression régulière sur le chemin de la page vivante) convient.
# lot, famille, regles, apparaitre (tous), proprio (propriétaire seul), admin (administrateur seul), html (HTML exigé),
# montants [(cas, champ)], change (ce qui change, en clair), sortie (raison : la page ne change plus), retirer (raison).
FAMILLES = [
    # ---------------------------------------------------------------- index du module 23 : vignettes des écrans nouveaux de WBf
    dict(motif=r"images-module-23/index\.html$", lot="WBf", famille="Index du module 23 : écrans nouveaux du paiement en ligne",
         regles=[R_COM_ECRANS, R_COM_ANNONCE], apparaitre=[],
         change=["Les écrans nouveaux de WBf y prennent leur vignette, comme les autres : lien vers la page, images claire et sombre 1280, "
                 "légende et attribut alt ; rien d'autre ne change."]),
    # ---------------------------------------------------------------- sorties de la vague B
    dict(motif=r"E6\.11-paiement-en-ligne-(envoyer-par-e-mail|lien-et-qr-code|paye)\.html$", sortie=(
        "la fenêtre du lien, son envoi et la fiche payée ne montrent jamais la commission (" + R_COM_ANNONCE + ") ; "
        "aucun autre changement ne la touche")),
    dict(motif=r"E23\.1-fiche-facture-fenetre-(lien-cree|nouveau-lien)\.html$|E23\.3-facture-(envoyer-par-e-mail-lien|relancer-lien)\.html$",
         sortie="la fenêtre du lien et l'e-mail du lien ne montrent jamais la commission (" + R_COM_ANNONCE + ") ; aucun autre changement ne la touche"),
    dict(motif=r"E23\.1-fiche-facture-(contestation|remboursement-a-noter)\.html$|E23\.8-rembourser-|EM23\.1-email-paiement-en-ligne-conteste|N23\.13-contre-passer",
         sortie=("la commission reste due sur un paiement remboursé ou contesté, sans avoir (" + R_COM_REMB + ") ; aucune page d'un "
                 "établissement ne la montre hors « Paiement en ligne » (" + R_COM_ANNONCE + ") : la ligne conditionnelle du relevé W30 tombe")),
    dict(motif=r"N25\.2-tableau-de-bord-administrateur\.html$", sortie=(
        "aucune règle ne met les commissions au tableau de bord de l'éditeur : elles se lisent à l'onglet « Commissions » (" + R_COM_EDITEUR + ") ; "
        "la ligne conditionnelle du relevé W30 tombe")),
    dict(motif=r"N24\.9-(enregistrement-en-cours|moyen-enregistre|moyen-refuse|rien-enregistre)\.html$", sortie=(
        "page de retour de l'encaissement, qui ne montre ni montant ni formule ni fonction (le paiement ne s'enregistre qu'à la "
        "notification signée, abonnements.md l. 61) : la consigne de la carte (« le montant de 270,00 € devient le reste dû ») ne la "
        "touche pas ; seule N24.9-paiement-en-cours-de-confirmation montre ce montant (questions.md Q41)")),
    # ---------------------------------------------------------------- page retirée
    dict(motif=r"N5\.13-proposer-depuis-le-stock-bas-formule-legere\.html$", lot="WBi", retirer=(
        "les quantités proposées depuis le stock bas sont dans le forfait (" + R_DANS_FORFAIT + ") : ce refus n'existe plus")),
    # ---------------------------------------------------------------- WBa : page « Abonnement »
    dict(motif=r"N24\.1-abonnement-formule-propre\.html$", lot="WBa", famille="Page « Abonnement » au forfait propre",
         regles=[R_PLAFOND, R_PLACE_PAGE, R_COM_ANNONCE, R_PPL, R_ADMIN_FORFAIT],
         apparaitre=["Forfait propre", PLACE_TITRE, PLACE_NE_COMPTENT, PLACE_LR, PLACE_COMPRISE_LR], proprio=[CHANGER],
         html=[BULLE_ZERO], montants=[("LR-MOIS", "ht"), ("LR-MOIS", "ttc")],
         change=["« Formule propre » devient « Forfait propre » : Logistique Rivage, 190,00 € HT par mois pour le forfait et les fonctions qu'il garde, "
                 "nommées une à une, options à leur prix (cas LR-MOIS de calculs-vague-b.json).",
                 "Section « Place des documents déposés » : barre à 62 %, sans couleur d'alerte, et « " + PLACE_LR + " », le 05/01/2028, "
                 "la phrase « Ne comptent pas … » (" + R_PLACE_PAGE + ") ; le bloc du forfait propre dit « " + PLACE_COMPRISE_LR + " », "
                 "la place comprise que fixe son forfait propre (" + R_ADMIN_FORFAIT + " ; questions.md Q67).",
                 "Le forfait propre de Logistique Rivage met la commission à 0 € : la bulle « i » de « Paiement par lien » dit « " + BULLE_ZERO + " » (questions.md Q37)."]),
    dict(motif=r"N24\.1-abonnement-prix-annonce\.html$", lot="WBa", famille="Page « Abonnement » : prix annoncé",
         regles=[R_CHANGEMENT_PRIX, R_PLAFOND, R_PLACE_PAGE, R_PPL], apparaitre=[FORFAIT, PLAFOND, PLACE_TITRE, PLACE_NE_COMPTENT, PLACE_COMPTABLE,
                                                                                   PLACE_STOCKAGE],
         proprio=[CHANGER], html=[BULLE],
         change=["Le prix annoncé porte sur le plafond (79 → 84 € HT, « Prix fictif »), jamais sur une formule.",
                 "Le forfait et une ligne par fonction prise, la ligne « Plafond de 79 € HT par mois » (−3,00 €), 1 compte compris (cas ME-DEC).",
                 "À partir du 01/04/2028, le forfait et les huit fonctions (82,00 €) passent sous le plafond de 84 € : la ligne du plafond "
                 "disparaît et l'abonnement passe à 258,00 € HT par mois, 3,00 € de plus (cas ME-PRIX-FICTIF : 258,00 € HT, TVA 45,30 €, "
                 "303,30 € TTC).",
                 "Section « Place des documents déposés » : « " + PLACE_STOCKAGE + " », sans barre, la phrase « Ne comptent pas … » et celle "
                 "des dépôts du comptable, Mobile Express ayant un cabinet lié (" + R_PLACE_PAGE + ")."]),
    dict(motif=r"N24\.1-abonnement-(a-l-annee|annee-qui-se-renouvelle)\.html$", lot="WBa", famille="Page « Abonnement » à l'année",
         regles=[R_ANNEE, R_PLAFOND, R_PLACE_PAGE, R_PPL, R_ALERTES_FACTURES], apparaitre=[FORFAIT, PLACE_TITRE, PLACE_NE_COMPTENT, PLACE_STOCKAGE_HT, PLACE_COMPTABLE],
         proprio=[CHANGER], html=[BULLE],
         change=["Le forfait et les huit fonctions ramenés au plafond, 805,80 € HT à l'année, et les 30 factures en plus, 15 % de moins sur tout "
                 "hors la commission (cas HT-ANNEE et HT-ANNEE-APRES).",
                 "Section « Place des documents déposés » de SARL Hôtel des Tilleuls : « " + PLACE_STOCKAGE_HT + " », sans barre, la phrase "
                 "« Ne comptent pas … » et celle des dépôts du comptable, la société ayant un cabinet lié (" + R_PLACE_PAGE + " ; questions.md Q54).",
                 "Les factures se comptent sur l'année payée, jamais au mois : « Vos factures de l'année : [n] sur [nombre de l'année] au "
                 "JJ/MM/AAAA », 305 après la hausse du 03/12/2027, et la phrase des factures au-delà du nombre de l'année (" + R_ANNEE
                 + " ; cas HT-FACTURES-ANNEE ; questions.md Q65)."]),
    dict(motif=r"N24\.1-abonnement-(au-dela-du-nombre|nombre-de-factures-proche)\.html$", lot="WBa",
         famille="Page « Abonnement » à l'année, sans option (Hôtel des Tilleuls)",
         regles=[R_ANNEE, R_PLAFOND, R_FORFAIT, R_PLACE_PAGE, R_PPL, R_ALERTES_FACTURES],
         apparaitre=[FORFAIT, PLACE_TITRE, PLACE_NE_COMPTENT, PLACE_STOCKAGE_HT, PLACE_COMPTABLE], html=[BULLE],
         montants=[("HT-ANNEE", "par_mois")],
         change=["SARL Hôtel des Tilleuls, payée à l'année, sans option : la formule devient le forfait et les huit fonctions, ramenés au "
                 "plafond, 805,80 € HT pour douze mois, soit 67,15 € HT par mois, 15 % de moins compris (cas HT-ANNEE : 805,80 € HT, TVA 161,16 €, "
                 "966,96 € TTC) ; aucune facture en plus, aucune autre option ; pas de ligne mensuelle du plafond, compris dans 805,80 €.",
                 "La ligne de l'année « Formule Complète · avec Hôtel des Tilleuls … 805,80 € » devient « Forfait et fonctions, ramenés au plafond » "
                 "pour les douze mois, au même montant.",
                 "Section « Place des documents déposés » de SARL Hôtel des Tilleuls : « " + PLACE_STOCKAGE_HT + " », sans barre, la phrase "
                 "« Ne comptent pas … » et celle des dépôts du comptable, la société ayant un cabinet lié (" + R_PLACE_PAGE + " ; questions.md Q54).",
                 "Le forfait nomme « Paiement par lien », sans prix ni case, avec sa bulle « i » : « " + BULLE + " » (" + R_PPL + ").",
                 "Les factures se comptent sur l'année payée, 240 sans l'option : l'alerte de 80 % part le 21/09/2027 (192 sur 240), la "
                 "première facture au-delà le 26/10/2027 ; le 30/11/2027, 251 sur 240, 11 au-delà, dont 4 facturées le 01/11/2027 et 7 de "
                 "novembre, 2,10 € HT sur la facture du 01/12/2027 ; chaque compteur et chaque bandeau lit le nombre de l'année, jamais celui "
                 "du mois (" + R_ANNEE + " ; " + R_ALERTES_FACTURES + " ; cas HT-FACTURES-ANNEE ; questions.md Q65)."]),
    dict(motif=r"N24\.1-abonnement-(suspendue-par-l-editeur|suspendue-pour-impaye)\.html$", lot="WBa",
         famille="Page « Abonnement » d'Atelier Morel, suspendue",
         regles=[R_FORFAIT, R_PLAFOND, R_LIGNES, R_PLACE_PAGE, R_SUSPENSION_LIEN, R_PPL],
         apparaitre=[FORFAIT, PLAFOND, "−3,00 €", PLACE_TITRE, PLACE_NE_COMPTENT, PLACE_COMPTABLE, PLACE_STOCKAGE_AM], html=[BULLE],
         montants=[("AM-SEP", "ht")],
         change=["SAS Atelier Morel : la formule devient « Forfait » (13,00 €) et une ligne par fonction prise, à son prix, puis la ligne "
                 "« Plafond de 79 € HT par mois » à −3,00 € (le forfait et les huit fonctions font 82,00 €), 1 compte compris au lieu de 3 : "
                 "4 comptes, dont 1 compris, 3 comptes en plus à 5,00 € ; 94,00 € HT par mois (cas AM-SEP : 94,00 € HT, TVA 18,80 €, "
                 "112,80 € TTC) ; les lignes du mois restent à 0 jour, la société étant suspendue.",
                 "Section « Place des documents déposés » d'Atelier Morel : « " + PLACE_STOCKAGE_AM + " », sans barre, la phrase « Ne comptent "
                 "pas … » et celle des dépôts du comptable : la suspension ne retire aucune fonction, et le lien de "
                 "son cabinet continue en lecture (" + R_SUSPENSION_LIEN + " ; " + R_PLACE_PAGE + " ; questions.md Q54).",
                 "Le forfait nomme « Paiement par lien », sans prix ni case, avec sa bulle « i » : « " + BULLE + " » (" + R_PPL + ")."]),
    dict(motif=r"N24\.1-abonnement-resiliee\.html$", lot="WBa",
         famille="Page « Abonnement » d'Atelier Morel, résiliée",
         regles=[R_FORFAIT, R_PLAFOND, R_LIGNES, R_PLACE_PAGE, R_SUSPENSION_LIEN, R_PPL],
         apparaitre=[FORFAIT, PLAFOND, "−3,00 €", PLACE_TITRE, PLACE_NE_COMPTENT, PLACE_STOCKAGE_AM], disparaitre=[PLACE_COMPTABLE], html=[BULLE],
         montants=[("AM-SEP", "ht")],
         change=["SAS Atelier Morel : la formule devient « Forfait » (13,00 €) et une ligne par fonction prise, à son prix, puis la ligne "
                 "« Plafond de 79 € HT par mois » à −3,00 € (le forfait et les huit fonctions font 82,00 €), 1 compte compris au lieu de 3 : "
                 "4 comptes, dont 1 compris, 3 comptes en plus à 5,00 € ; 94,00 € HT par mois (cas AM-SEP : 94,00 € HT, TVA 18,80 €, "
                 "112,80 € TTC) ; les lignes du mois restent à 0 jour, la société étant résiliée.",
                 "Section « Place des documents déposés » d'Atelier Morel : « " + PLACE_STOCKAGE_AM + " », sans barre, la phrase « Ne comptent "
                 "pas … », sans celle des dépôts du comptable : la résiliation ne retire aucune fonction, mais le lien de "
                 "son cabinet a pris fin le jour où la résiliation a pris effet, et Atelier Morel n'a pas de déclaration (" + R_SUSPENSION_LIEN + " ; " + R_PLACE_PAGE + " ; questions.md Q54).",
                 "Le forfait nomme « Paiement par lien », sans prix ni case, avec sa bulle « i » : « " + BULLE + " » (" + R_PPL + ")."]),
    dict(motif=r"N24\.1-abonnement-[a-z-]+\.html$", lot="WBa", famille="Page « Abonnement » de Mobile Express",
         regles=[R_FORFAIT, R_PLAFOND, R_LIGNES, R_PLACE_PAGE, R_PPL], apparaitre=[FORFAIT, PLAFOND, "−3,00 €", PLACE_TITRE, PLACE_NE_COMPTENT,
                                                                               PLACE_COMPTABLE, PLACE_STOCKAGE],
         proprio=[CHANGER], admin=[SEUL_PROPRIO], html=[BULLE],
         change=["La formule devient « Forfait » (13,00 €) et une ligne par fonction prise, à son prix, puis la ligne « Plafond de 79 € HT par mois » "
                 "à −3,00 € (le forfait et les huit fonctions font 82,00 €), 1 compte compris au lieu de 3, chaque montant repris du cas ME-DEC.",
                 "« Changer votre formule et vos options » devient « Changer vos fonctions et vos options » (propriétaire) ; l'administrateur lit "
                 "« Seul le propriétaire change les fonctions et les options. ».",
                 "Section « Place des documents déposés » : « 1,4 Go utilisés · sans limite avec « Stockage » », sans barre, la phrase « Ne comptent "
                 "pas … » et celle des dépôts du comptable (" + R_PLACE_PAGE + ").",
                 "Le forfait nomme « Paiement par lien », sans prix ni case, avec sa bulle « i » : « " + BULLE + " » (" + R_PPL + ")."]),
    # ---------------------------------------------------------------- WBb : choisir ses fonctions
    dict(motif=r"N24\.10-changer-votre-formule-sous-la-complete\.html$", lot="WBb", famille="Confirmation du retrait d'une fonction (C06)",
         regles=[R_RETIRER, R_CHANGER, R_PLAFOND], apparaitre=["Devis en ligne", "5,00 € de moins", "01/01/2028"],
         montants=[("ME-SANS-DEVIS", "ht"), ("ME-SANS-DEVIS", "ttc")],
         change=["Devient C06 : SAS Mobile Express retire « Devis en ligne » le 03/12/2027, effet le 01/01/2028 ; ses devis déjà envoyés restent "
                 "acceptables jusqu'à leur date ; sans elle, le forfait et les fonctions font 74,00 € HT, sous le plafond de 79 € : « 5,00 € de moins » par mois ; double authentification.",
                 "Prévu à partir du 01/01/2028 : cas ME-SANS-DEVIS (250,00 € HT, TVA 43,70 €, 293,70 € TTC)."]),
    dict(motif=r"N24\.10-prendre-plus-de-factures-a-l-annee\.html$", lot="WBb", famille="Fenêtre « Changer vos fonctions et vos options » (C01)",
         regles=[R_MENUS, R_PPL, R_COM_ANNONCE, R_PLAFOND, R_OPTIONS, R_ANNEE], apparaitre=[CHANGER, FORFAIT, PPL, PLAFOND, NOMBRE_ANNEE_HAUSSE],
         html=[BULLE],
         change=["Le forfait (13 € HT) d'office, « Paiement par lien » nommé dedans avec sa bulle « i » : « " + BULLE + " »",
                 "Les huit fonctions cochables, chacune avec son prix, ce qu'elle ajoute et ce qu'elle coûte de plus ce jour-là ; « Charges » ajoutée "
                 "d'elle-même ; total en direct avec le plafond de 79 € ; options (établissements, comptes avec 1 compris, factures de 30 à 480).",
                 "Aucun geste qui ne change que l'affichage n'appelle le serveur.",
                 "SARL Hôtel des Tilleuls, payée à l'année, passe le 03/12/2027 de 20 à 50 factures par mois (30 en plus, le plus petit nombre "
                 "de l'option) : la fenêtre dit « " + NOMBRE_ANNEE_HAUSSE + " » ; au fond, la page lit « Vos factures de l'année : 255 sur 240 "
                 "au 03/12/2027 », avant la hausse (" + R_ANNEE + " ; cas HT-HAUSSE et HT-FACTURES-ANNEE ; questions.md Q65)."]),
    dict(motif=r"N24\.10-changer-votre-formule-formule-propre\.html$", lot="WBb", famille="Fenêtre d'une société au forfait propre",
         regles=[R_PPL, R_COM_ANNONCE, R_CHANGER, R_ADMIN_FORFAIT, R_OPTIONS], apparaitre=["Votre forfait propre", PPL, PLACE_COMPRISE_LR], html=[BULLE_ZERO],
         change=["En tête « Votre forfait propre » ; les fonctions gardées « Dans votre forfait propre », les autres à leur prix public ; "
                 "« Paiement par lien » nommé dans le forfait avec sa bulle « i » au prix de son forfait propre, 0 € : « " + BULLE_ZERO + " » (questions.md Q37).",
                 "Le bloc du forfait propre dit aussi « " + PLACE_COMPRISE_LR + " » (" + R_ADMIN_FORFAIT + " ; questions.md Q67) ; "
                 "les nombres de factures du forfait public sont ceux de " + R_OPTIONS + " : 480 en plus, 500 par mois (questions.md Q72)."]),
    dict(motif=r"N24\.10-[a-z-]+\.html$", lot="WBb", famille="Fenêtre « Changer vos fonctions et vos options » (C01)",
         regles=[R_MENUS, R_PPL, R_COM_ANNONCE, R_PLAFOND, R_OPTIONS], apparaitre=[CHANGER, FORFAIT, PPL, PLAFOND], html=[BULLE],
         change=["Le forfait (13 € HT) d'office, « Paiement par lien » nommé dedans avec sa bulle « i » : « " + BULLE + " »",
                 "Les huit fonctions cochables, chacune avec son prix, ce qu'elle ajoute et ce qu'elle coûte de plus ce jour-là ; « Charges » ajoutée "
                 "d'elle-même ; total en direct avec le plafond de 79 € ; options (établissements, comptes avec 1 compris, factures de 30 à 480).",
                 "Aucun geste qui ne change que l'affichage n'appelle le serveur."]),
    dict(motif=r"N24\.11-premieres-etapes-votre-formule\.html$|E24\.8-premieres-etapes", lot="WBb", famille="Premières étapes : choisir ses fonctions (C13)",
         regles=[R_PREMIERES, R_FORFAIT, R_GRISEE], apparaitre=[FORFAIT, "13,00 €"],
         change=["Le forfait d'office, puis les huit fonctions à cocher, aucune cochée, avec leurs prix ; « Comptabilité » grisée au micro ; plafond ; "
                 "paiement ; factures ; établissements ; comptes (1 compris) ; total. Ni formule ni « Ce qu'il vous faut »."]),
    dict(motif=r"N13\.5-invitation-du-cabinet-votre-abonnement", lot="WBb",
         famille="Société invitée par son cabinet, ses fonctions", regles=[R_FORFAIT, "abonnements-formules.md l. 28", R_PREMIERES],
         apparaitre=["Votre comptable"],
         change=["La formule choisie d'office devient « Votre comptable » cochée d'office ; les autres fonctions proposées à leur prix ; "
                 "« Changer vos fonctions et vos options » au lieu de « Changer votre formule ».", PAS_ICI_INVITATION]),
    dict(motif=r"N24\.11-societe-invitee|N24\.14-|N13\.5-invitation-du-cabinet-votre-abonnement|images-module-13/index", lot="WBb",
         famille="Société invitée par son cabinet, ses fonctions", regles=[R_FORFAIT, "abonnements-formules.md l. 28", R_PREMIERES],
         apparaitre=["Votre comptable"],
         change=["La formule choisie d'office devient « Votre comptable » cochée d'office ; les autres fonctions proposées à leur prix ; "
                 "« Changer vos fonctions et vos options » au lieu de « Changer votre formule »."]),
    dict(motif=r"E24\.5-creation-derniere-etape", lot="WBb", famille="Création : dernière étape après la validation",
         regles=[R_W29, R_VOTRE_ABO], apparaitre=[],
         change=["W29 : ôter l'étape « Votre vente » de la frise et renuméroter (4 étapes deviennent 3).",
                 "Carte : le récapitulatif dit le forfait et les fonctions choisies, jamais une formule."]),
    dict(motif=r"E24\.1-verification-validee-abonnement", lot="WBb", famille="« Votre abonnement commence »",
         regles=[R_VOTRE_ABO, R_FORFAIT, R_PLAFOND], apparaitre=[FORFAIT, PLAFOND], montants=[("BQ-BRASSERIE-MOIS", "ttc"), ("BQ-BRASSERIE-1RE", "ttc")],
         change=["SAS Brasserie du Quai, validée le 06/12/2027 : le forfait, les huit fonctions, la ligne du plafond, 2 établissements dont 1 compris, "
                 "3 comptes dont 1 compris (cas BQ-BRASSERIE-MOIS et BQ-BRASSERIE-1RE)."]),
    dict(motif=r"N24\.13-revenir-au-mois-fenetre", lot="WBb", famille="Revenir au mois", regles=[R_ANNEE, R_PASSER, R_PLAFOND],
         apparaitre=[FORFAIT, PLAFOND],
         change=["« Forfait » (13 € HT) et la liste des fonctions prises avec leur prix, la ligne du plafond ; Hôtel des Tilleuls : montants de "
                 "l'année après la hausse (cas HT-ANNEE-APRES, HT-PAR-MOIS)."]),
    dict(motif=r"N24\.13-passer-a-l-annee-fenetre", lot="WBb", famille="Passer à l'année, revenir au mois",
         regles=[R_ANNEE, R_PASSER, R_PLAFOND], apparaitre=[FORFAIT, PLAFOND], montants=[("ME-ANNEE", "ht"), ("ME-ANNEE", "ttc")],
         change=["« Forfait » (13 € HT) et la liste des fonctions prises avec leur prix, la ligne du plafond ; 15 % sur le prix plafonné, jamais sur la "
                 "commission ; montants du cas ME-ANNEE (2 601,00 € HT, 3 056,94 € TTC)."]),
    # ---------------------------------------------------------------- WBc : factures de PILIQI et paiement
    # page de départ de W30-PDF-AVOIR-COMMISSION : la ligne de l'avoir de la commission remboursée (questions.md Q73)
    dict(motif=r"N24\.2-factures-de-piliqi-avec-factures-avoir-et-reste-du", lot="WBc", famille="Factures de PILIQI : liste",
         regles=[R_COM_FACTURE, R_LIGNES, R_COM_AVOIR], apparaitre=["Commissions de novembre 2027", "Avoir d'une commission remboursée",
                                                                     "Déjà remboursé par Stripe"],
         montants=[("ME-COM-NOV", "ttc"), ("ME-AVOIR-COM", "ttc")],
         change=["Montants de l'abonnement recalculés (cas ME-NOV, ME-OCT, ME-30J, ME-31J).",
                 "La facture des commissions de novembre 2027 s'ajoute à la liste, à part de la facture d'abonnement, déjà payée par ce que "
                 "Stripe a retenu : 12,54 € TTC (cas ME-COM-NOV ; " + R_COM_FACTURE + ").",
                 "L'avoir de la commission remboursée s'ajoute à la liste, à part des factures : « Avoir d'une commission remboursée », du 03/12/2027, qui cite la facture des commissions de novembre 2027, −0,22 € TTC, « Déjà remboursé par Stripe », sans rien à payer ni crédit laissé ; sa ligne ouvre son PDF (W30-PDF-AVOIR-COMMISSION ; cas ME-AVOIR-COM ; " + R_COM_AVOIR + " ; abonnements.md l. 50 ; questions.md Q73)."]),
    dict(motif=r"N24\.2-factures-de-piliqi", lot="WBc", famille="Factures de PILIQI : liste", regles=[R_COM_FACTURE, R_LIGNES],
         apparaitre=["Commissions de novembre 2027"], montants=[("ME-COM-NOV", "ttc")],
         change=["Montants de l'abonnement recalculés (cas ME-NOV, ME-OCT, ME-30J, ME-31J).",
                 "La facture des commissions de novembre 2027 s'ajoute à la liste, à part de la facture d'abonnement, déjà payée par ce que "
                 "Stripe a retenu : 12,54 € TTC (cas ME-COM-NOV ; " + R_COM_FACTURE + ")."]),
    # facture des seules factures au-delà de l'Hôtel des Tilleuls, payé à l'année : ni forfait, ni fonctions, ni plafond (ils sont sur la
    # facture de l'année) ; le nombre est celui de l'année (abonnements-formules.md l. 48 ; questions.md Q65)
    dict(motif=r"N24\.6-facture-factures-au-dela", lot="WBc", famille="Facture des factures au-delà de l'année (Hôtel des Tilleuls)",
         regles=[R_ANNEE, R_LIGNES], apparaitre=[], sans_consigne_de_la_carte=True,
         change=["Facture des seules factures au-delà du nombre de l'année de SARL Hôtel des Tilleuls, payée à l'année : une ligne « Factures "
                 "au-delà », 251 factures de l'année pour 240, dont 4 facturées en octobre, soit 7 en novembre à 0,30 € HT la facture, sans "
                 "remise, 2,10 € HT, TVA à 20 % 0,42 €, 2,52 € TTC (cas HT-FACTURES-ANNEE ; questions.md Q65) ; aucune ligne du forfait, des "
                 "fonctions ni du plafond, qui sont sur la facture de l'année ; aucune ligne de commission."]),
    # facture de la seule hausse en cours d'année de l'Hôtel des Tilleuls : une ligne, au prorata des jours qui restent de l'année
    # payée (abonnements-formules.md l. 48) ; ni forfait, ni fonctions, ni plafond
    dict(motif=r"N24\.6-facture-hausse-en-cours-d-annee", lot="WBc",
         famille="Facture d'une hausse en cours d'année (Hôtel des Tilleuls)", regles=[R_ANNEE, R_LIGNES], apparaitre=[],
         sans_consigne_de_la_carte=True,
         change=["Facture de la seule hausse du 03/12/2027 de SARL Hôtel des Tilleuls, payée à l'année : une ligne « Factures en plus de 20 "
                 "à 50 par mois », du 03/12/2027 au 05/02/2028, 65 jours sur 365, 61,20 € pour un an, 15 % de moins compris, 10,90 € HT, "
                 "TVA à 20 % 2,18 €, 13,08 € TTC (cas HT-HAUSSE) ; aucune ligne du forfait, des fonctions ni du plafond, qui sont sur la "
                 "facture de l'année ; aucune ligne de commission."]),
    # avoir de la seule erreur d'octobre de Mobile Express : ses lignes négatives sont celles qu'il corrige (abonnements.md l. 50)
    dict(motif=r"N24\.6-avoir-de-piliqi", lot="WBc", famille="Avoir de PILIQI (Mobile Express)",
         regles=["abonnements.md l. 50", R_LIGNES], apparaitre=[], sans_consigne_de_la_carte=True,
         change=["Avoir de la seule erreur de la facture d'octobre de SAS Mobile Express, l'établissement compté deux fois : une ligne "
                 "négative « Établissement en plus », −20,00 € HT, TVA à 20 % −4,00 €, −24,00 € TTC ; il cite la facture qu'il corrige, "
                 "dont le reste dû passe de 306,00 € à 282,00 € TTC (cas ME-OCT et ME-RESTE) ; aucune ligne du forfait, des fonctions ni du "
                 "plafond, que l'avoir ne corrige pas."]),
    dict(motif=r"N24\.6-", lot="WBc", famille="Facture et avoir de PILIQI", regles=[R_LIGNES, R_PLAFOND, R_ANNEE],
         apparaitre=[FORFAIT, PLAFOND],
         change=["Lignes : forfait, une ligne par fonction à son prix, ligne « Plafond de 79 € HT par mois » en déduction quand il joue, comptes "
                 "au-delà de 1 ; aucune ligne de commission (sa facture est à part)."]),
    dict(motif=r"N24\.3-|N24\.9-|N24-confirmation|E24\.6-a-faire-(retard|vue)", lot="WBc", famille="Régler une facture due",
         regles=[R_LIGNES, R_PLAFOND], apparaitre=[],
         change=["Le reste dû de Mobile Express devient celui de la carte : 282,00 € TTC, octobre 000010 (306,00 €) moins l'avoir 000011 (24,00 €) "
                 "(cas ME-RESTE) ; le fond suit la page « Abonnement » de WBa."]),
    dict(motif=r"E24\.7-", lot="WBc", famille="Facture de PILIQI reçue", regles=[R_IMPORT, R_LIGNES], apparaitre=[],
         change=["Montant de la facture de PILIQI recalculé (cas ME-NOV) ; « Importer en charge » seulement avec « Charges »."]),
    dict(motif=r"E24\.10-apres-votre-depart", lot="WBc", famille="Après le départ", regles=[R_LIGNES, R_PLAFOND], apparaitre=[], change=["« 50,40 € TTC restent dus » devient « 56,40 € TTC restent dus » (cas TM-NOV)."]),
    # ---------------------------------------------------------------- WBd : e-mails et changement de prix
    dict(motif=r"EM24\.1[34]-", lot="WBd", famille="E-mails des factures de l'année (Hôtel des Tilleuls)", regles=[R_ALERTES_FACTURES, R_ANNEE],
         apparaitre=[],
         change=["SARL Hôtel des Tilleuls paie à l'année : ses factures se comptent sur l'année payée, 240 sans l'option ; l'e-mail de 80 % "
                 "part le 21/09/2027 (192 sur 240), celui de la première facture au-delà le 26/10/2027 (241 sur 240, facture du 01/11/2027) ; "
                 "chacun lit le nombre de l'année, jamais celui du mois (" + R_ALERTES_FACTURES + " ; " + R_ANNEE
                 + " ; cas HT-FACTURES-ANNEE ; questions.md Q65)."]),
    dict(motif=r"EM24\.15-", lot="WBd", famille="E-mail : fonctions ou options changées", regles=[R_CHANGER, R_PLAFOND],
         apparaitre=["Votre comptable", "Vos fonctions ou vos options ont changé"],
         change=["« Vos fonctions ou vos options ont changé » : SARL Boulangerie des Quais, « Votre comptable » ajoutée le 16/12/2027, "
                 "67,00 € HT par mois avant, 82,00 € HT après."]),
    dict(motif=r"EM24\.16-", lot="WBd", famille="E-mail : l'année qui se renouvelle", regles=[R_PASSER, R_PLAFOND], apparaitre=[],
         change=["La liste des fonctions à la place de la formule ; chaque montant qui change est dans la ligne « Montants » (cas de SARL "
                 "Hôtel des Tilleuls)."]),
    dict(motif=r"EM24\.1-", lot="WBd", famille="E-mail : votre facture", regles=[R_LIGNES], apparaitre=[],
         change=["Montant de la facture de novembre recalculé : 320,12 € TTC (cas ME-NOV) ; aucune formule nommée."]),
    dict(motif=r"EM24\.[2-7]-", lot="WBd", famille="E-mails de l'impayé", regles=[R_LIGNES, R_PLAFOND], apparaitre=[],
         change=["Chaque e-mail garde sa société et ses factures ; ses montants deviennent ceux de la carte : Mobile Express (octobre 306,00 € TTC, "
                 "reste dû 282,00 €, cas ME-OCT et ME-RESTE), Atelier Morel (112,80 € par mois, 48,88 € pour 13 jours, 274,48 € restent dus, cas "
                 "AM-SEP, AM-NOV et AM-TOTAL)."]),
    dict(motif=r"EM24\.11-|N24\.8-changement-de-prix|E24\.9-conditions-changent-prix|E24\.6-a-faire-changement-de-prix", lot="WBd",
         famille="Changement de prix", regles=[R_CHANGEMENT_PRIX, R_PLAFOND, R_COM_PRIX], apparaitre=[],
         change=["Le changement de prix porte sur le forfait, une fonction, le plafond, une option ou la commission, jamais sur une formule ; "
                 "exemple fictif sur le plafond (79 → 84 € HT, « Prix fictif »).",
                 "Là où le message chiffre l'abonnement de SAS Mobile Express : à partir du 01/04/2028, le forfait et les huit fonctions "
                 "(82,00 €) passent sous le plafond de 84 € : 258,00 € HT par mois au lieu de 255,00 €, 3,00 € de plus (cas ME-PRIX-FICTIF : "
                 "258,00 € HT, TVA 45,30 €, 303,30 € TTC)."]),
    # ---------------------------------------------------------------- WBe : états de la société
    dict(motif=r"N24\.4-resilier-a-l-annee\.html$", lot="WBe", famille="Résilier à l'année : choix de la date de fin",
         regles=[R_RESILIER, R_ANNEE, R_LIGNES, R_PLAFOND], apparaitre=[],
         change=["La fenêtre « Résilier l'abonnement » de SARL Hôtel des Tilleuls, payée à l'année, laisse choisir la date de fin : la fin "
                 "de l'année payée, le 05/02/2028 au soir, proposée d'office, ou plus tôt, au jour que choisit le propriétaire, aujourd'hui ou "
                 "plus tard, sans remboursement des jours qui restent ; tout reste ouvert jusque-là (" + R_RESILIER + " ; " + R_ANNEE + ").",
                 "La ligne « Ajout · pas de choix de date … » de la bande s'ôte : elle dit le contraire de la règle (reponses-vague-b-1.md, point 5).",
                 "Aucune formule nommée ; le forfait et les fonctions prises à la place de la formule."],
         bande_oter=[("Ajout · pas de choix de date : à l'année, la seule date est la fin de l'année payée",
                      "supprimer la ligne : à l'année, la résiliation peut prendre effet plus tôt, au jour que choisit le propriétaire, "
                      "sans remboursement (" + R_RESILIER + " ; " + R_ANNEE + ")")]),
    dict(motif=r"N24\.4-|N24\.5-|E24\.2-|E24\.3-|E25\.3-|E24\.5-etablissements|E26\.6-|N1\.1-etablissements|N1\.3-ne-plus|images-module-24/index",
         lot="WBe", famille="États de la société, résiliation, réactivation", regles=[R_LIGNES, R_PLAFOND, R_DU_MOIS], apparaitre=[],
         change=["Aucune formule nommée ; le forfait et les fonctions prises à la place de la formule."]),
    # ---------------------------------------------------------------- WBf : « Paiement en ligne » de l'établissement
    dict(motif=r"N23\.6-fenetre-brancher-le-compte\.html$", lot="WBf", famille="Connexion du compte Stripe d'un établissement : la case",
         regles=[R_COM_ANNONCE, R_INT_CONNEXION, R_W29], apparaitre=[CASE],
         change=["La case « " + CASE + " » avant d'aller chez Stripe, sans laquelle le bouton reste grisé ; décochée sur cette image."]),
    dict(motif=r"N23\.1-versements\.html$", lot="WBf", famille="« Paiement en ligne » de l'établissement : onglet « Versements »",
         regles=[R_ECRAN_PEL, R_COM_ANNONCE, R_INT_VERSEMENT, R_W29], apparaitre=[PEL_METROPOLE, COMMISSION_COLONNE], apparaitre_si=VERSEMENTS_SI,
         change=["La page dit la commission : « " + PEL_METROPOLE + " » (établissement de métropole).",
                 "Plus jamais « PILIQI … ne prend rien dessus » : Stripe retient la commission de PILIQI (" + R_INT_STRIPE + ").",
                 "L'onglet « Versements », qui fait partie de la page « Paiement en ligne » vue par le propriétaire et le responsable, montre "
                 "pour chaque versement ce qu'il porte : la colonne « Frais » devient les frais de Stripe, et une colonne « Commission de PILIQI » "
                 "s'ajoute, le net versé ne changeant pas (" + R_INT_VERSEMENT + " ; " + R_COM_ANNONCE + " ; questions.md Q56) : cas "
                 "VERS-7Q2F-1202, VERS-7Q2F-1125 et VERS-7Q2F-1118."]),
    dict(motif=r"N23\.1-|N23\.2-|N23\.6-|N23\.9-", lot="WBf", famille="« Paiement en ligne » de l'établissement",
         regles=[R_ECRAN_PEL, R_COM_ANNONCE, R_W29], apparaitre=[PEL_METROPOLE],
         change=["La page dit la commission : « " + PEL_METROPOLE + " » (établissement de métropole).",
                 "Plus jamais « PILIQI … ne prend rien dessus » : Stripe retient la commission de PILIQI (" + R_INT_STRIPE + ")."]),
    # ---------------------------------------------------------------- WBg : compte Stripe de la société, intégrations, versements
    dict(motif=r"N23\.8-fenetre-brancher-le-compte-de-la-societe", lot="WBg", famille="Connexion du compte Stripe de la société : la case",
         regles=[R_COM_ANNONCE, R_INT_CONNEXION], apparaitre=[CASE],
         change=["La case « " + CASE + " » avant d'aller chez Stripe, sans laquelle le bouton reste grisé ; décochée sur cette image."]),
    dict(motif=r"N23\.5-integrations", lot="WBg", famille="Page « Intégrations »", regles=[R_COM_ANNONCE, R_INT_STRIPE], apparaitre=[BULLE],
         change=["La page dit la commission par le texte de la bulle : « " + BULLE + " »."]),
    dict(motif=r"E23\.7-affecter-versement-du-prestataire-(attente|charge)|N23\.7-banque", lot="WBg",
         famille="Versement de Stripe affecté : la commission en attente de sa facture",
         regles=[R_INT_VERSEMENT, R_BANQUE_STRIPE, R_COM_MONTANT], apparaitre=[COMMISSION_MOTIF], apparaitre_si=VERSEMENTS_SI,
         change=["Le versement VERS-7Q2F-1202 porte ses 6 paiements (1 420,06 €), les frais de Stripe (27,28 €) et la commission de PILIQI "
                 "retenue (1,32 €, 6 × 0,22 €), le net versé restant 1 391,46 € (cas VERS-7Q2F-1202 ; questions.md Q56).",
                 "À l'affectation, les parts sont : 512 au débit du net, 5118 au crédit des paiements, les frais de Stripe vers sa charge ou "
                 "en attente en 4711, motif « Frais de Stripe, facture attendue », et la commission de PILIQI en attente en 4711, motif "
                 "« " + COMMISSION_MOTIF + " », jusqu'à sa facture du mois (" + R_INT_VERSEMENT + " ; " + R_BANQUE_STRIPE + ")."]),
    dict(motif=r"E23\.7-|N23\.10-", lot="WBg", famille="Versements de Stripe à affecter : frais et commission",
         regles=[R_INT_VERSEMENT, R_BANQUE_STRIPE, R_COM_MONTANT], apparaitre=[COMMISSION_COLONNE], apparaitre_si=VERSEMENTS_SI,
         change=["Chaque versement de Stripe dit ce qu'il porte : ses paiements, les frais de Stripe et la commission de PILIQI retenue, "
                 "le net versé et la ligne du relevé ne changeant pas ; la colonne « Frais » devient les frais de Stripe et une colonne "
                 "« Commission de PILIQI » s'ajoute (" + R_INT_VERSEMENT + " ; questions.md Q56) : cas VERS-7Q2F-1202, VERS-9K4D-1130 et "
                 "VERS-4K9D-1206."]),
    dict(motif=r"N23\.8-|N23\.11-|N23\.12-", lot="WBg", famille="Compte Stripe de la société et d'un établissement",
         regles=[R_INT_STRIPE, R_COM_MONTANT], apparaitre=[],
         change=["Plus jamais « PILIQI … ne prend rien dessus » : Stripe retient sur chaque paiement réussi la commission de PILIQI et la verse "
                 "au compte de plateforme (" + R_INT_STRIPE + ")."]),
    # ---------------------------------------------------------------- WBh : espace de l'éditeur
    dict(motif=r"N25\.16-vue-du-mois", lot="WBh", famille="Factures de PILIQI de l'éditeur : vue du mois", regles=[R_COM_EDITEUR, R_COM_CABINET, R_COM_FACTURE],
         apparaitre=["Commissions", "Commissions de novembre 2027"], montants=[("ME-COM-NOV", "ttc"), ("MF-COM-NOV", "ttc")],
         disparaitre=["C3K7PW5N9QTX2D8H-000012", "103,20 €"],
         change=["Onglet « Commissions » dans la barre de « Factures de PILIQI ».",
                 "La facture d'abonnement C3K7PW5N9QTX2D8H-000012 de SAS Cabinet Exemple (103,20 € TTC) disparaît : un cabinet ne paie "
                 "aucun abonnement (" + R_CABINET + ") ; aucune facture des commissions du cabinet ne s'ajoute, faute de cas.",
                 "Les deux factures des commissions de novembre 2027, émises le 01/12/2027 et déjà payées, s'ajoutent à la liste, chacune "
                 "« Commissions de novembre 2027 » : SAS Mobile Express, 12,54 € TTC (cas ME-COM-NOV), et SAS Maison Ferrand, 5,50 € TTC "
                 "(cas MF-COM-NOV), chacune égale à ce que Stripe a retenu (" + R_COM_FACTURE + ")."]),
    dict(motif=r"N25\.21-(ecrire-formule-propre|geste-formule-propre-en-attente)", lot="WBh",
         famille="Forfait propre écrit par l'éditeur (geste à deux)", regles=[R_ADMIN_FORFAIT, "abonnements-formules.md l. 55", R_COM_PRIX, R_OPTIONS],
         apparaitre=["Forfait propre", "Commission", PLACE_COMPRISE_LR],
         change=["« Formule propre » devient « Forfait propre » ; les fonctions qu'il garde, nommées une à une, son plafond du devis ; il peut "
                 "aussi changer le prix de la commission de chaque paiement en ligne, 0 € compris : champ « Commission » à l'écriture et ligne "
                 "« Commission » au récapitulatif du geste à deux, avec son prix TTC, somme que Stripe retient (Logistique Rivage : 0 €, "
                 "questions.md Q37 ; " + R_COM_MONTANT + ") ; ses prix se "
                 "lisent dans ce geste (" + R_ADMIN_FORFAIT + ").",
                 "Il fixe aussi sa place comprise des documents déposés : champ à l'écriture et ligne « " + PLACE_COMPRISE_LR + " » au "
                 "récapitulatif (" + R_ADMIN_FORFAIT + " ; questions.md Q67) ; « Avant » dit les nombres du forfait public de " + R_OPTIONS
                 + " : au plus 480 factures en plus par mois (500 par mois) (questions.md Q72)."]),
    dict(motif=r"N25\.21-fiche-abonnement-(formule-propre-en-vigueur|sans-formule-propre)", lot="WBh",
         famille="Fiche de l'abonnement d'une société vue par l'éditeur : forfait propre sans prix", regles=[R_ADMIN_FORFAIT, R_ADMIN_LECTURE, R_COM_PRIX, R_OPTIONS],
         apparaitre=["Forfait propre"], apparaitre_si=[("Formule propre En vigueur", [PLACE_COMPRISE_LR], "LR-MOIS")],
         change=["« Formule propre » devient « Forfait propre » : la fiche le nomme, avec les fonctions qu'il garde, nommées une à une, et "
                 "une ligne « Commission » qui dit seulement que le forfait propre fixe le prix de la commission de chaque paiement en ligne, "
                 "sans aucun prix, ni du forfait propre, ni de ses options, ni de la commission : la fiche de l'éditeur le montre sans ses prix, "
                 "qui se lisent dans le geste à deux qui l'a écrit et dans « Factures de PILIQI » (" + R_ADMIN_FORFAIT + " ; " + R_ADMIN_LECTURE + ") ; "
                 "sans forfait propre (N25.21-fiche-abonnement-sans-formule-propre), la fiche dit seulement « Forfait propre : aucun », sans ligne « Commission ».",
                 "« Seule cette société lit cette formule » devient « Seule cette société lit ce forfait propre » ; « la formule publique » "
                 "devient « le forfait public »."]),
    dict(motif=r"N25\.4-fiche-societe", lot="WBh", famille="Fiche d'une société vue par l'éditeur : l'abonnement sans montant",
         regles=[R_ADMIN_LECTURE, R_FORFAIT, R_COMPTES], apparaitre=[],
         change=["La ligne de la formule devient le forfait et les fonctions prises, nommées, sans aucun montant : la fiche d'une société "
                 "ne montre jamais un montant (" + R_ADMIN_LECTURE + ") ; ses comptes : 1 compris au lieu de 3 (" + R_FORTAIT_COMPTES + ")."]),
    # page de départ de W30-AVOIR-A-DEUX : le choix « Avoir d'une commission remboursée » (questions.md Q73)
    dict(motif=r"N25\.16-avoir-de-piliqi", lot="WBh", famille="Fiche et factures d'une société vues par l'éditeur",
         regles=[R_ADMIN_LECTURE, R_LIGNES, R_COM_PRIX, R_COM_AVOIR, R_ADMIN_DEUX], apparaitre=["Avoir d'une commission remboursée"],
         change=["« Formule propre » devient « Forfait propre », qui peut aussi changer le prix de la commission, 0 € compris ; aucune "
                 "formule nommée.",
                 "Le choix « Avoir d'une commission remboursée » s'ajoute à l'avoir de PILIQI : il ouvre le geste à deux opérateurs, qui "
                 "choisit parmi les remboursements de commissions de la société sans avoir, jamais parmi les entrées de « À traiter » "
                 "(W30-AVOIR-A-DEUX ; " + R_COM_AVOIR + " ; " + R_ADMIN_DEUX + " ; questions.md Q73)."]),
    dict(motif=r"N25\.16-|N25\.21-|N25\.4-|images-module-25/index", lot="WBh", famille="Fiche et factures d'une société vues par l'éditeur",
         regles=[R_ADMIN_LECTURE, R_LIGNES, R_COM_PRIX], apparaitre=[],
         change=["« Formule propre » devient « Forfait propre », qui peut aussi changer le prix de la commission, 0 € compris ; aucune "
                 "formule nommée."]),
    dict(motif=r"N25\.18-statistiques", lot="WBh", famille="Statistiques de l'éditeur", regles=[R_FORFAIT, R_ADMIN_STATS], changee_cite=2,
         apparaitre=["Stockage", STAT_PLACE, STAT_COMMISSIONS, STAT_PHRASE], disparaitre=[STAT_PHRASE_AVANT],
         montants=[("COM-NOV-TOUTES", "ttc")],
         change=["Les huit fonctions prises, chacune comptée (« moins de 10 » sous 10), sans « Paiement par lien », qui est au forfait.",
                 "La place utilisée par toutes les sociétés, additionnée par une fonction de la base, montrée à partir de 10 sociétés "
                 "(212 le 03/12/2027) : « " + STAT_PLACE + " », sans aucun nombre par société (" + R_ADMIN_STATS + " ; questions.md Q64).",
                 "Le total des commissions de chaque mois, toutes les sociétés additionnées, lu dans `commissions_mois`, jamais par société : "
                 "« " + STAT_COMMISSIONS + " » : `commissions_mois` ne garde que le nombre et la somme retenue (" + R_COM_TABLES + ") ; cas "
                 "COM-NOV-TOUTES : 42 + 10 + 5 paiements de Mobile Express et 25 de Maison Ferrand, 12,54 € et 5,50 € retenus (" + R_ADMIN_STATS + ").",
                 "La phrase « Aucun montant, aucune société : … » devient « " + STAT_PHRASE + " » (questions.md Q64)."]),
    # ---------------------------------------------------------------- WBi : fonctions ailleurs dans PILIQI
    dict(motif=r"E6\.11-paiement-en-ligne-(choisi|sans-compte-stripe)|N6\.11-ecran-page-retiree", lot="WBi",
         famille="Lien de paiement d'une facture", regles=[R_PPL, R_DANS_FORFAIT], apparaitre=[],
         change=["Le paiement par lien est dans le forfait : plus de « Complète » ni de fonction à prendre ; il demande un compte Stripe connecté. "
                 "La commission ne se montre pas ici (" + R_COM_ANNONCE + ")."]),
    dict(motif=r"E5\.4-|E5\.9-|images-module-05/index", lot="WBi", famille="Achats et prix de vente", regles=[R_DANS_FORFAIT], apparaitre=[],
         change=["Le bon de commande et la remise de fidélité sont dans le forfait.",
                 "Bande : la citation du bon de commande renvoie à la ligne du forfait, " + R_DANS_FORFAIT + ", qui le nomme."]),
    dict(motif=r"N7\.15-|E7\.9-", lot="WBi", famille="Guichet unique", regles=[R_OSS_FORFAIT, "abonnements-formules.md l. 22"],
         apparaitre=["TVA en temps réel"], change=["« là où la formule l'a » devient « avec « TVA en temps réel » » ; le guichet unique est dans le forfait."]),
    dict(motif=r"N11\.1-|N11\.14-|N11\.15-|images-module-11/index", lot="WBi", famille="Sortie du régime micro", regles=["abonnements-formules.md l. 23", R_MICRO],
         apparaitre=["Comptabilité"], change=["« la Complète » devient « Comptabilité » (fonction) ; le message du passage au régime réel nomme la fonction."]),
    dict(motif=r"N9\.6-e-reporting-attente|images-module-09/index", lot="WBi", famille="E-reporting par journée (reste de la vague A)",
         regles=[R_EREPORTING], apparaitre=[],
         change=["« En attente de la clôture » disparaît : chaque journée se dépose finie à minuit, d'après les ventes et encaissements du jour, jamais d'après une clôture."]),
    dict(motif=r"N10-politique-de-confidentialite", lot="WBi", famille="Politique de confidentialité", regles=[R_CONFIDENTIALITE],
         apparaitre=["commission"], change=["Le compte Stripe de plateforme reçoit aussi, sans aucune donnée du payeur, la commission que Stripe retient pour PILIQI."]),
    dict(motif=r"N22\.2-api-et-webhooks", lot="WBi", famille="Reste de la vague A : menu du propriétaire", regles=[R_W29, R_W29_CAISSE], apparaitre=[],
         change=["W29 : « Caisse » en tête du groupe « Ventes » du menu du propriétaire."]),
    # ---------------------------------------------------------------- WBj : site public
    dict(motif=r"site-public/SP1-accueil", lot="WBj", famille="Site public : accueil", regles=[R_FORFAIT, R_EREPORTING, R_VITESSE], apparaitre=[],
         change=["« E-reporting : ce que la clôture déclare » disparaît (e-reporting par journée) ; l'image de la page « Abonnement » est celle de WBa ; "
                 "la bande cite developpement.md l. 36 au lieu de l. 35."]),
    dict(motif=r"site-public/SP2-", lot="WBj", famille="Site public : ce que fait PILIQI", regles=[R_W29, R_FORFAIT, R_VITESSE], apparaitre=[],
         change=["W29 : plus de « moi-même ici » ; le propriétaire vend d'office.", "Carte : fonctions à la place des formules."]),
    dict(motif=r"site-public/SP10-", lot="WBj", famille="Site public : aide et contact", regles=[R_FORFAIT, R_COM_ANNONCE, R_VITESSE],
         apparaitre=[BULLE], change=["« Que coûte PILIQI ? » : le forfait, les fonctions, et la commission de chaque paiement réussi par un lien."]),
    dict(motif=r"site-public/SP13-", lot="WBj", famille="Site public : avec votre comptable", regles=["abonnements-formules.md l. 28", R_COM_ANNONCE, R_VITESSE],
         apparaitre=["Votre comptable"], change=["« avec la fonction « Votre comptable » » ; charges validées avec « Charges », écritures avec « Comptabilité »."]),
    dict(motif=r"site-public/SP9-", lot="WBj", famille="Site public : commencer", regles=["abonnements-formules.md l. 22", "abonnements-formules.md l. 23", R_VITESSE],
         apparaitre=["TVA en temps réel"], change=["Crédit de TVA avec « TVA en temps réel », bilan d'ouverture avec « Comptabilité »."]),
    dict(motif=r"site-public/SP16-", lot="WBj", famille="Site public : aide, enregistrer un paiement reçu", regles=[R_PPL, R_DANS_FORFAIT],
         apparaitre=[], change=["Le paiement par lien est dans le forfait et demande un compte Stripe connecté ; plus de formule."]),
    dict(motif=r"site-public/SP(3|4|5|7|11|12)-", lot="WBj", famille="Site public : citation morte de la bande", regles=[R_VITESSE], apparaitre=[],
         change=["Bande seulement : « developpement.md l. 35 » (ligne vide) devient « developpement.md l. 36 »."]),
]

# Pages vivantes que la table de la vague B ajoute (restes connus et balayage indépendant), avec leur raison.
AJOUTS = {
    "images-module-24/EM24.13-email-nombre-de-factures-proche.html": "e-mail de 80 % d'une société payée à l'année : il comptait les factures "
        "du mois ; il compte celles de l'année payée (" + R_ANNEE + " ; " + R_ALERTES_FACTURES + " ; questions.md Q65)",
    "images-module-24/EM24.14-email-premiere-facture-au-dela.html": "e-mail de la première facture au-delà d'une société payée à l'année : "
        "il comptait les factures du mois ; il compte celles de l'année payée (" + R_ANNEE + " ; " + R_ALERTES_FACTURES + " ; questions.md Q65)",
    "images-module-23/index.html": "index du module 23 : les écrans nouveaux de WBf y prennent leur vignette (" + R_COM_ECRANS + ")",
    "images-module-09/N9.6-e-reporting-attente-de-la-cloture.html": "reste de la vague A : « En attente de la clôture », contraire à " + R_EREPORTING,
    "images-module-09/index.html": "reste de la vague A : sa vignette de N9.6 dit « en attente de la clôture » (" + R_EREPORTING + ")",
    "site-public/SP3-facture-electronique.html": "citation morte « developpement.md l. 35 » dans la bande (ligne vide ; " + R_VITESSE + ")",
    "site-public/SP4-caisse-securisee.html": "citation morte « developpement.md l. 35 » dans la bande (ligne vide ; " + R_VITESSE + ")",
    "site-public/SP5-pour-votre-activite.html": "citation morte « developpement.md l. 35 » dans la bande (ligne vide ; " + R_VITESSE + ")",
    "site-public/SP7-securite-et-donnees.html": "citation morte « developpement.md l. 35 » dans la bande (ligne vide ; " + R_VITESSE + ")",
    "site-public/SP11-demonstration.html": "citation morte « developpement.md l. 35 » dans la bande (ligne vide ; " + R_VITESSE + ")",
    "site-public/SP12-etat-du-service.html": "citation morte « developpement.md l. 35 » dans la bande (ligne vide ; " + R_VITESSE + ")",
}

# Montants qui changent, par société, repérée sur la page par son nom ou le préfixe de ses factures de PILIQI : chaque ancien
# montant présent sur la page doit disparaître, le nouveau, lu dans le cas nommé de calculs-vague-b.json, doit apparaître.
SOCIETES = {
    'ME': ('Mobile Express', 'K7Q2XD9M4PTH8WRC'),
    'AM': ('Atelier Morel', 'H3M8WQ5R2NXV7D4P'),
    'HT': ('Hôtel des Tilleuls', 'T4W8HN2Q6ZKD9R3V'),
    'TM': ('Troc Multimédia', 'T5N9XW2K7QDV4M8R'),
    'MF': ('Maison Ferrand',),
}
MONTANTS = {
    'ME': [('245,00 €', '255,00 €', 'ME-DEC'), ('42,70 €', '44,70 €', 'ME-DEC'), ('287,70 €', '299,70 €', 'ME-DEC'),
           ('270,00 €', '282,00 €', 'ME-RESTE'), ('294,00 €', '306,00 €', 'ME-OCT'), ('49,00 €', '51,00 €', 'ME-OCT'),
           ('308,12 €', '320,12 €', 'ME-NOV'), ('261,20 €', '271,20 €', 'ME-NOV'), ('46,92 €', '48,92 €', 'ME-NOV'),
           ('196,00 €', '235,00 €', 'ME-30J'), ('235,20 €', '282,00 €', 'ME-30J'), ('39,20 €', '47,00 €', 'ME-30J'),
           # 13 comptes en plus de celui du propriétaire, dont 1 compris : 12 comptes en plus (abonnements-formules.md l. 19 et l. 33)
           ('13 comptes, dont 3 compris', '13 comptes, dont 1 compris', 'ME-DEC'), ('Comptes 13, dont 3 compris', 'Comptes 13, dont 1 compris', 'ME-DEC'),
           ('10 × 5,00 €', '12 × 5,00 €', 'ME-DEC')],
    'AM': [('84,00 €', '94,00 €', 'AM-SEP'), ('100,80 €', '112,80 €', 'AM-SEP'), ('16,80 €', '18,80 €', 'AM-SEP'),
           ('43,68 €', '48,88 €', 'AM-NOV'), ('245,28 €', '274,48 €', 'AM-TOTAL'),
           ('4 comptes, dont 3 compris', '4 comptes, dont 1 compris', 'AM-SEP'),
           ('votre option : 1 compte en plus', 'vos options : 3 comptes en plus', 'AM-SEP'),
           ('avec 1 compte en plus et 20 factures par mois', 'avec 3 comptes en plus et 20 factures par mois', 'AM-SEP')],
    'HT': [('846,60 €', '867,00 €', 'HT-ANNEE-APRES'), ('1 015,92 €', '1 040,40 €', 'HT-ANNEE-APRES'),
           ('169,32 €', '173,40 €', 'HT-ANNEE-APRES'), ('70,55 €', '72,25 €', 'HT-PAR-MOIS'), ('7,27 €', '10,90 €', 'HT-HAUSSE'),
           ('1,45 €', '2,18 €', 'HT-HAUSSE'), ('8,72 €', '13,08 €', 'HT-HAUSSE'), ('813,07 €', '816,70 €', 'HT-ETAT'),
           ('162,61 €', '163,34 €', 'HT-ETAT'), ('975,68 €', '980,04 €', 'HT-ETAT'),
           ('40 par mois, dont 20 comprises', '50 par mois, dont 20 comprises', 'HT-HAUSSE'),
           ('20 factures en plus', '30 factures en plus', 'HT-HAUSSE'),
           # Sans option : un seul compte en plus de celui du propriétaire, le compris (questions.md Q62)
           ('Comptes 3, dont 3 compris', 'Comptes 1, dont 1 compris', 'HT-ANNEE')],
    'TM': [('50,40 €', '56,40 €', 'TM-NOV'), ('42,00 €', '47,00 €', 'TM-NOV')],
    'MF': [('199,70 €', '211,70 €', 'MF-NOV')],
}
# Montants des lignes de la page « Abonnement » de Mobile Express (fond des fenêtres de N24.3 et N24.4 compris).
ME_ABONNEMENT = [('205,00 €', '215,00 €', 'ME-DEC'), ('41,00 €', '43,00 €', 'ME-DEC'), ('50,00 €', '60,00 €', 'ME-DEC'),
                 ('10 × 5,00 €', '12 × 5,00 €', 'ME-DEC'), ('13 comptes, dont 3 compris', '13 comptes, dont 1 compris', 'ME-DEC')]
# Raison d'un texte qui disparaît sans montant à sa place parce que le champ quitte le forfait propre
CHAMP_QUITTE = ("le champ quitte le formulaire du forfait propre et sa fiche : le forfait propre garde les établissements et les comptes "
                "compris du forfait (questions.md Q53)")
# Pages dont les montants ne se lisent pas sur une société repérée, ou qui en changent d'autres : (motif, société, paires) ;
# une paire (ancien, None, cas, raison) dit un texte qui disparaît sans rien à sa place, avec sa raison.
MONTANTS_PAGES = [
    # index du module 24 : vignettes des pages de la société payée à l'année, comptées sur l'année (questions.md Q65)
    (r"images-module-24/index\.html$", None, [
        ("après la hausse à 40 factures du jour", "après la hausse du jour à 50 factures par mois", "HT-HAUSSE"),
        ("à 80 % du nombre de factures choisi : 16 factures sur 20",
         "à 80 % du nombre de factures de l'année payée : 192 factures sur 240", "HT-FACTURES-ANNEE"),
        ("au-delà du nombre de factures choisi : 27 factures sur 20, 7 au-delà",
         "au-delà du nombre de factures de l'année payée : 251 factures sur 240, 7 au-delà en novembre", "HT-FACTURES-ANNEE"),
        ("de 20 à 40 factures par mois", "de 20 à 50 factures par mois", "HT-HAUSSE"),
    ]),
    (r"N24\.1-abonnement-(?!formule-propre|a-l-annee|annee-qui|au-dela|nombre-de|resiliee|suspendue)|N24\.3-|N24\.4-resilier-(?!a-l-annee)"
     r"|N24\.10-changer-votre-formule-(?:fenetre|refus-poste-reconnu|sous-la-complete)|N24\.13-passer-a-l-annee-fenetre",
     'ME', ME_ABONNEMENT),
    # Facture de novembre 2027 de Mobile Express : la ligne des comptes en plus (cas ME-NOV)
    (r"N24\.6-facture-de-piliqi-deux-territoires", 'ME', [('10 5,00 € 50,00 €', '12 5,00 € 60,00 €', 'ME-NOV')]),
    # Versements de Stripe de Mobile Express : l'ancien « Frais » devient les frais de Stripe, la commission de PILIQI à part (questions.md Q56)
    (r"E23\.7-|N23\.10-|N23\.7-banque|N23\.1-versements", None,
     [('28,60 €', '27,28 €', 'VERS-7Q2F-1202'), ('15,40 €', '14,96 €', 'VERS-9K4D-1130'), ('23,53 €', '22,87 €', 'VERS-4K9D-1206'),
      ('19,30 €', '18,42 €', 'VERS-7Q2F-1125'), ('11,80 €', '11,36 €', 'VERS-7Q2F-1118')]),
    # Brasserie du Quai validée : 3 comptes, dont 1 compris, 2 en plus (cas BQ-BRASSERIE-MOIS, questions.md Q62)
    (r"E24\.1-verification-validee-abonnement", None,
     [('99,00 €', '109,00 €', 'BQ-BRASSERIE-MOIS'), ('118,80 €', '130,80 €', 'BQ-BRASSERIE-MOIS'),
      ('3 comptes et 20 factures par mois', '3 comptes, dont 1 compris, et 20 factures par mois', 'BQ-BRASSERIE-MOIS')]),
    # Premières étapes de Brasserie du Quai, aucune fonction cochée (cas BQ-ETAPES, questions.md Q62)
    (r"N24\.11-premieres-etapes-votre-formule", None,
     [('99,00 €', '43,00 €', 'BQ-ETAPES'), ('118,80 €', '51,60 €', 'BQ-ETAPES'),
      ('Comptes 3, compris', 'Comptes 3, dont 1 compris : 10,00 € HT pour 2 comptes en plus', 'BQ-ETAPES')]),
    # Boulangerie des Quais prend « Votre comptable » : 82,00 € HT au lieu de 67,00 € (cas BDQ-VC-MOIS et BDQ-SANS-VC-MOIS, questions.md Q62)
    (r"N24\.14-changer-votre-formule-prendre-la-complete", None,
     [('99,00 €', '82,00 €', 'BDQ-VC-MOIS'), ('118,80 €', '98,40 €', 'BDQ-VC-MOIS'), ('65,00 €', '67,00 €', 'BDQ-SANS-VC-MOIS'),
      ('Comptes 3, dont 3 compris', 'Comptes : aucun en plus du vôtre, 1 compris', 'BDQ-SANS-VC-MOIS')]),
    (r"N24\.1-abonnement-baisse-a-venir", 'ME', [('235,00 €', '241,00 €', 'ME-130'), ('275,70 €', '282,90 €', 'ME-130')]),
    (r"N24\.1-abonnement-prix-annonce|EM24\.11-", 'ME', [('250,00 €', '258,00 €', 'ME-PRIX-FICTIF')]),
    (r"EM24\.11-", 'ME', [('245,00 €', '255,00 €', 'ME-DEC')]),
    (r"EM24\.15-", None, [('235,00 €', '67,00 €', 'BDQ-SANS-VC-MOIS'), ('275,70 €', '82,00 €', 'BDQ-VC-MOIS')]),
    (r"EM24\.16-", 'HT', []),
    # Invitation du cabinet acceptée (Boulangerie des Quais) : la ligne de la formule devient les lignes du forfait et des fonctions (questions.md Q53)
    (r"N13\.5-invitation-du-cabinet-votre-abonnement-commence-sans-la-complete", None,
     [('45,00 €', '47,00 €', 'BDQ-SANS-VC-MOIS'), ('54,00 €', None, 'BDQ-SANS-VC-MOIS'), ('65,00 €', '67,00 €', 'BDQ-SANS-VC-MOIS'),
      ('78,00 €', '80,40 €', 'BDQ-SANS-VC-MOIS'), ('aucun en plus du vôtre, 3 compris', 'aucun en plus du vôtre, 1 compris', 'BDQ-SANS-VC-MOIS')]),
    (r"N13\.5-invitation-du-cabinet-votre-abonnement-commence\.html$", None,
     [('79,00 €', '62,00 €', 'BDQ-VC-MOIS'), ('94,80 €', None, 'BDQ-VC-MOIS'), ('99,00 €', '82,00 €', 'BDQ-VC-MOIS'),
      ('118,80 €', '98,40 €', 'BDQ-VC-MOIS'), ('aucun en plus du vôtre, 3 compris', 'aucun en plus du vôtre, 1 compris', 'BDQ-VC-MOIS')]),
    # Forfait propre de Logistique Rivage : 9 comptes, dont 1 compris (questions.md Q53)
    (r"N24\.1-abonnement-formule-propre|N24\.10-changer-votre-formule-formule-propre|N25\.21-(?:ecrire-formule-propre|geste-formule-propre)", None,
     [('9 comptes, dont 3 compris', '9 comptes, dont 1 compris', 'LR-MOIS'), ('Comptes 9, dont 3 compris', 'Comptes 9, dont 1 compris', 'LR-MOIS'),
      ('6 comptes en plus', '8 comptes en plus', 'LR-MOIS'), ('6 × 5,00 €', '8 × 5,00 €', 'LR-MOIS'), ('6 × 5,00 € 30,00 €', '40,00 €', 'LR-MOIS'),
      ('320,00 €', '330,00 €', 'LR-MOIS'), ('64,00 €', '66,00 €', 'LR-MOIS'), ('384,00 €', '396,00 €', 'LR-MOIS'),
      ('Comptes compris 3', None, 'LR-MOIS', CHAMP_QUITTE), ('Établissements compris 1', None, 'LR-MOIS', CHAMP_QUITTE)]),
    # Hôtel des Tilleuls, payée à l'année : chaque compteur et chaque alerte lit le nombre de l'année payée, jamais celui du mois
# (abonnements-formules.md l. 41 et l. 48 ; cas HT-FACTURES-ANNEE ; questions.md Q65)
    (r"N24\.1-abonnement-(?:a-l-annee|annee-qui-se-renouvelle|au-dela-du-nombre|nombre-de-factures-proche)|N24\.10-prendre-plus-de-factures-a-l-annee"
     r"|N24\.13-revenir-au-mois-fenetre|N24\.4-resilier-a-l-annee", 'HT', [(AU_DELA_MOIS, AU_DELA_ANNEE, 'HT-FACTURES-ANNEE')]),
    (r"N24\.1-abonnement-a-l-annee|N24\.13-revenir-au-mois-fenetre|N24\.4-resilier-a-l-annee", 'HT',
     [("Vos factures ce mois-ci : 4 sur 40 au 03/12/2027", "Vos factures de l'année : 255 sur 305 au 03/12/2027", 'HT-FACTURES-ANNEE')]),
    (r"N24\.1-abonnement-annee-qui-se-renouvelle", 'HT',
     [("Vos factures ce mois-ci : 9 sur 40 au 07/01/2028", "Vos factures de l'année : 290 sur 305 au 07/01/2028", 'HT-FACTURES-ANNEE')]),
    (r"N24\.1-abonnement-au-dela-du-nombre", 'HT',
     [("27 factures sur 20 ce mois-ci : 7 au-delà, 2,10 € HT, sur une facture du 01/12/2027.",
       "251 factures sur les 240 de votre année : 11 au-delà, dont 7 ce mois-ci, 2,10 € HT, sur une facture du 01/12/2027.", 'HT-FACTURES-ANNEE'),
      ("Vos factures ce mois-ci : 27 sur 20 au 30/11/2027", "Vos factures de l'année : 251 sur 240 au 30/11/2027", 'HT-FACTURES-ANNEE')]),
    (r"N24\.1-abonnement-nombre-de-factures-proche", 'HT',
     [("Vous avez fait 16 factures sur les 20 de votre forfait ce mois-ci.", "Vous avez fait 192 factures sur les 240 de votre année payée.",
       'HT-FACTURES-ANNEE'),
      ("Vos factures ce mois-ci : 16 sur 20 au 24/11/2027", "Vos factures de l'année : 192 sur 240 au 21/09/2027", 'HT-FACTURES-ANNEE'),
      ("état au 24/11/2027", "état au 21/09/2027", 'HT-FACTURES-ANNEE')]),
    (r"N24\.10-prendre-plus-de-factures-a-l-annee", 'HT',
     [("Vos factures ce mois-ci : 4 sur 20 au 03/12/2027", "Vos factures de l'année : 255 sur 240 au 03/12/2027", 'HT-FACTURES-ANNEE'),
      ("Factures par mois 40 (aujourd'hui 20)", "Factures par mois 50 (aujourd'hui 20)", 'HT-HAUSSE')]),
    (r"N24\.6-facture-factures-au-dela", 'HT',
     [("Factures au-delà du nombre choisi, novembre 2027", "Factures au-delà du nombre de l'année, novembre 2027", 'HT-FACTURES-ANNEE'),
      ("27 factures pour 20", "251 factures de l'année pour 240, dont 4 facturées en octobre", 'HT-FACTURES-ANNEE')]),
    (r"N24\.6-facture-hausse-en-cours-d-annee", 'HT',
     [("Factures en plus de 20 à 40 par mois", "Factures en plus de 20 à 50 par mois", 'HT-HAUSSE'),
      ("40,80 € pour un an", "61,20 € pour un an", 'HT-HAUSSE')]),
    (r"EM24\.13-", 'HT',
     [("E-mail envoyé le 24/11/2027 au propriétaire", "E-mail envoyé le 21/09/2027 au propriétaire", 'HT-FACTURES-ANNEE'),
      ("Objet : 16 factures sur les 20 de votre forfait", "Objet : 192 factures sur les 240 de votre année", 'HT-FACTURES-ANNEE'),
      ("Vos factures ce mois-ci : 16 sur 20 au 24/11/2027.", "Vos factures de l'année : 192 sur 240 au 21/09/2027.", 'HT-FACTURES-ANNEE')]),
    (r"EM24\.14-", 'HT',
     [("E-mail envoyé le 27/11/2027 au propriétaire", "E-mail envoyé le 26/10/2027 au propriétaire", 'HT-FACTURES-ANNEE'),
      ("Objet : votre première facture au-delà de 20 ce mois-ci", "Objet : votre première facture au-delà des 240 de votre année",
       'HT-FACTURES-ANNEE'),
      ("Vos factures ce mois-ci : 21 sur 20 au 27/11/2027.", "Vos factures de l'année : 241 sur 240 au 26/10/2027.", 'HT-FACTURES-ANNEE'),
      ("sur une facture du 01/12/2027.", "sur une facture du 01/11/2027.", 'HT-FACTURES-ANNEE')]),
# Fiche de l'abonnement de Logistique Rivage vue par l'éditeur : aucun prix (administration-de-l-editeur.md l. 32 et l. 46) ;
    # seuls changent le nombre de comptes compris et les champs qui quittent le forfait propre (questions.md Q53)
    (r"N25\.21-fiche-abonnement-(?:formule-propre-en-vigueur|sans-formule-propre)", None,
     [('Comptes 9, dont 3 compris', 'Comptes 9, dont 1 compris', 'LR-MOIS'),
      ('Comptes compris 3', None, 'LR-MOIS', CHAMP_QUITTE), ('Établissements compris 1', None, 'LR-MOIS', CHAMP_QUITTE)]),
]


# Textes de l'ancien forfait, remplacés partout où ils sont (ancien, nouveau, règle)
GENERIQUES = [
    ("3 comptes et 20 factures compris", "1 compte en plus de celui du propriétaire", "abonnements-formules.md l. 19"),
    # à l'année, la résiliation peut aussi prendre effet plus tôt, au jour que choisit le propriétaire (Hôtel des Tilleuls)
    ("la résiliation prend effet à la fin de l'année payée, le 05/02/2028 ; rien n'est remboursé",
     "la résiliation prend effet à la fin de l'année payée, le 05/02/2028, ou plus tôt, au jour que vous choisissez ; rien n'est remboursé",
     "abonnements.md l. 78"),
    # Nombres de factures du forfait public d'avant la carte : 480 en plus, 500 par mois (abonnements-formules.md l. 33 ; questions.md Q72)
    ("au plus 490 factures en plus par mois (510 par mois)", "au plus 480 factures en plus par mois (500 par mois)", "abonnements-formules.md l. 33"),
    ("au plus 490 factures en plus par mois", "au plus 480 factures en plus par mois", "abonnements-formules.md l. 33"),
    ("Par dizaine, de 30 à 490 par mois : 20 comprises, 0,20 € HT chacune en plus ; 500 ou plus, sur devis.",
     "Par dizaine, de 30 à 480 en plus des 20 comprises (de 50 à 500 par mois), 0,20 € HT chacune ; plus de 500 par mois, sur devis.",
     "abonnements-formules.md l. 33"),
    ("20 factures comprises, puis par dizaine de 30 à 490 en plus par mois, 0,20 € HT chacune ; au-delà de 490 en plus, sur devis",
     "20 factures comprises, puis par dizaine de 30 à 480 en plus par mois, 0,20 € HT chacune ; au-delà de 480 en plus, sur devis",
     "abonnements-formules.md l. 33"),
    ("20 comprises ; en plus, par 10, de 30 à 490 par mois, 0,20 € HT chacune ; au-delà de 490 en plus, sur devis",
     "20 comprises ; en plus, par 10, de 30 à 480 par mois, 0,20 € HT chacune ; au-delà de 480 en plus, sur devis",
     "abonnements-formules.md l. 33"),
    ("Devis pour plus de 510 factures par mois", "Devis pour plus de 500 factures par mois", "abonnements-formules.md l. 33"),
    ("800 (plus de 510 par mois, soit plus de 490 en plus des 20 comprises)", "800 (plus de 500 par mois, soit plus de 480 en plus des 20 comprises)",
     "abonnements-formules.md l. 33"),
    ("Factures par mois 510, dont 20 comprises", "Factures par mois 500, dont 20 comprises", "abonnements-formules.md l. 33"),
    ("un devis au-delà de 490 factures en plus par mois", "un devis au-delà de 480 factures en plus par mois", "abonnements-formules.md l. 33"),
    ("chaque facture au-delà comptée au prix de l'option", "chaque facture au-delà comptée à son prix public", "abonnements-formules.md l. 33"),
]

# Textes de la bande remplacés partout où ils sont : (ancien, nouveau, consigne). Une citation glissée (ligne vivante qui ne dit pas ce
# que la bande lui fait dire) ou un état de la page qui change.
BANDE_REMPLACER = [
    ("abonnements-formules.md l. 36 (le bon de commande est dans chaque formule)",
     "abonnements-formules.md l. 20 (le bon de commande est dans le forfait)",
     "citation glissée : la ligne citée ne dit pas le bon de commande ; la remplacer, dans cette ligne, par la ligne du forfait qui le nomme"),
    ("aucun montant, aucune société (administration-de-l-editeur.md l. 66 ; administration-de-l-editeur.md l. 90)",
     "aucune société nommée ; la place utilisée par toutes les sociétés et le total des commissions de chaque mois, additionnés "
     "(administration-de-l-editeur.md l. 69)",
     "citations glissées et page qui montre maintenant le total des commissions : remplacer, dans cette ligne (questions.md Q64)"),
    ("n'appelle pas le serveur (administration-de-l-editeur.md l. 66)", "n'appelle pas le serveur (administration-de-l-editeur.md l. 69)",
     "citation glissée : la ligne citée ne dit pas les statistiques ; la remplacer, dans cette ligne"),
    ("sa lecture s'inscrit au journal de l'éditeur (administration-de-l-editeur.md l. 66)",
     "sa lecture s'inscrit au journal de l'éditeur (administration-de-l-editeur.md l. 69)",
     "citation glissée : la ligne citée ne dit pas les statistiques ; la remplacer, dans cette ligne"),
    ("le 24/11/2027 (état illustratif), avant la hausse : 16 factures sur 20",
     "le 21/09/2027 (état illustratif), avant la hausse : 192 factures sur les 240 de l'année",
     "factures comptées sur l'année payée : remplacer, dans chaque ligne (questions.md Q65)"),
    ("le 30/11/2027 (état illustratif) : 27 factures sur 20, 7 au-delà",
     "le 30/11/2027 (état illustratif) : 251 factures sur les 240 de l'année, 7 au-delà en novembre",
     "factures comptées sur l'année payée : remplacer, dans chaque ligne (questions.md Q65)"),
    ("e-mail du 24/11/2027 à S. Renaud : 16 factures sur 20", "e-mail du 21/09/2027 à S. Renaud : 192 factures sur les 240 de l'année",
     "factures comptées sur l'année payée : remplacer, dans chaque ligne (questions.md Q65)"),
    ("e-mail du 27/11/2027 à S. Renaud : première facture au-delà",
     "e-mail du 26/10/2027 à S. Renaud : première facture au-delà des 240 de l'année",
     "factures comptées sur l'année payée : remplacer, dans chaque ligne (questions.md Q65)"),
    ("de 20 à 40 factures par mois", "de 20 à 50 factures par mois",
     "hausse au plus petit nombre de l'option, 30 en plus : remplacer, dans chaque ligne (cas HT-HAUSSE)"),
    ("après la hausse à 40 factures du jour", "après la hausse du jour à 50 factures par mois",
     "hausse au plus petit nombre de l'option, 30 en plus : remplacer, dans chaque ligne (cas HT-HAUSSE)"),
    ("chaque facture au-delà comptée au prix de l'option", "chaque facture au-delà comptée à son prix public",
     "facture au-delà sans forfait propre : à son prix public (abonnements-formules.md l. 33 ; questions.md Q72)"),
]

# Sociétés sans ligne mensuelle du plafond (à l'année : le plafond est compris dans 805,80 € ; forfait propre)
SANS_LIGNE_PLAFOND_MOIS = {"HT"}

# Pages que le balayage trouve, mais qui ne se redessinent dans aucune vague, avec leur raison
NON_RETENUES = {
    "images-module-22/N22.2-api-et-webhooks-etablissement-webhooks.html":
        "menu du propriétaire sans « Caisse » en tête de « Ventes », mais page de l'API refusée (api-et-webhooks.md l. 16) : elle ne se "
        "redessine dans aucune vague et se retire dans un lot à part (questions.md Q2)",
}
