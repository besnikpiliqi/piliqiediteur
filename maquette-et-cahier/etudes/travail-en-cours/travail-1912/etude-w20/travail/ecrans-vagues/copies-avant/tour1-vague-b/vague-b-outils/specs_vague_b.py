"""Ce que chaque famille de pages de la vague B change (règles 348f0bf0), lu par generer_vague_b.py.
Chaque texte qui doit apparaître est mot pour mot celui d'une règle, ou un montant d'un cas de calculs-vague-b.json."""

BULLE = "Chaque paiement réussi par un lien : 0,20 € HT pour PILIQI, en plus des frais de Stripe."
BULLE_ZERO = "Aucune commission pour PILIQI : seuls les frais de Stripe s'appliquent."
CASE = ("J'accepte que Stripe retienne pour PILIQI, sur chaque paiement réussi par un lien, 0,20 € HT, "
        "plus la TVA du territoire de chaque établissement, en plus de ses propres frais.")
PEL_METROPOLE = "Chaque paiement réussi : 0,24 € retenus par Stripe pour PILIQI (0,20 € HT et TVA), en plus des frais de Stripe."
PEL_SANS_TVA = "Chaque paiement réussi : 0,20 € HT retenus par Stripe pour PILIQI, sans TVA, en plus des frais de Stripe."
PEL_ZERO = "Aucune commission pour PILIQI."
PLACE_TITRE = "Place des documents déposés"
PLACE_NE_COMPTENT = ("Ne comptent pas : les documents faits par PILIQI, les factures électroniques reçues et les fichiers "
                     "que la loi demande, comme le livre de police.")
PLACE_COMPTABLE = "Les documents que votre comptable dépose chez vous comptent dans cette place ; ses dépôts ne sont jamais refusés."
PLACE_STOCKAGE = "1,4 Go utilisés · sans limite avec « Stockage »"
SEUL_PROPRIO = "Seul le propriétaire change les fonctions et les options."
CHANGER = "Changer vos fonctions et vos options"
PLAFOND = "Plafond de 79 € HT par mois"
FORFAIT = "Forfait"
PPL = "Paiement par lien"
TROP_RETENU = "0,03 € de commissions retenues en trop vous seront rendus par l'éditeur."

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
R_VOTRE_ABO = "abonnements.md l. 33"
R_COM_MONTANT = "commission-paiement-en-ligne.md l. 22"
R_COM_FACTURE = "commission-paiement-en-ligne.md l. 23"
R_COM_TROP = "commission-paiement-en-ligne.md l. 24"
R_COM_REMB = "commission-paiement-en-ligne.md l. 26"
R_COM_PRIX = "commission-paiement-en-ligne.md l. 27"
R_COM_ANNONCE = "commission-paiement-en-ligne.md l. 28"
R_COM_EDITEUR = "commission-paiement-en-ligne.md l. 32"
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
         regles=[R_PLAFOND, R_PLACE_PAGE, R_COM_ANNONCE, R_PPL], apparaitre=["Forfait propre", PLACE_TITRE, PLACE_NE_COMPTENT], proprio=[CHANGER],
         html=[BULLE_ZERO], montants=[("LR-MOIS", "ht"), ("LR-MOIS", "ttc")],
         change=["« Formule propre » devient « Forfait propre » : Logistique Rivage, 190,00 € HT par mois pour le forfait et les fonctions qu'il garde, "
                 "nommées une à une, options à leur prix (cas LR-MOIS de calculs-vague-b.json).",
                 "Section « Place des documents déposés » : barre et « [x] utilisés sur 1 Go compris », la phrase « Ne comptent pas … » (" + R_PLACE_PAGE + ").",
                 "Le forfait propre de Logistique Rivage met la commission à 0 € : la bulle « i » de « Paiement par lien » dit « " + BULLE_ZERO + " » (questions.md Q37)."]),
    dict(motif=r"N24\.1-abonnement-prix-annonce\.html$", lot="WBa", famille="Page « Abonnement » : prix annoncé",
         regles=[R_CHANGEMENT_PRIX, R_PLAFOND, R_PLACE_PAGE, R_PPL], apparaitre=[FORFAIT, PLAFOND, PLACE_TITRE, PLACE_NE_COMPTENT, PLACE_COMPTABLE],
         proprio=[CHANGER], html=[BULLE],
         change=["Le prix annoncé porte sur le plafond (79 → 84 € HT, « Prix fictif »), jamais sur une formule.",
                 "Le forfait et une ligne par fonction prise, la ligne « Plafond de 79 € HT par mois » (−3,00 €), 1 compte compris (cas ME-DEC).",
                 "Section « Place des documents déposés » avec « Stockage » (" + R_PLACE_PAGE + ")."]),
    dict(motif=r"N24\.1-abonnement-(a-l-annee|annee-qui-se-renouvelle)\.html$", lot="WBa", famille="Page « Abonnement » à l'année",
         regles=[R_ANNEE, R_PLAFOND, R_PLACE_PAGE, R_PPL], apparaitre=[FORFAIT, PLACE_TITRE, PLACE_NE_COMPTENT, PLACE_STOCKAGE], proprio=[CHANGER],
         html=[BULLE],
         change=["Le forfait et les huit fonctions ramenés au plafond, 805,80 € HT à l'année, et les 30 factures en plus, 15 % de moins sur tout "
                 "hors la commission (cas HT-ANNEE et HT-ANNEE-APRES).",
                 "Section « Place des documents déposés » avec « Stockage » (" + R_PLACE_PAGE + ")."]),
    dict(motif=r"N24\.1-abonnement-[a-z-]+\.html$", lot="WBa", famille="Page « Abonnement » de Mobile Express",
         regles=[R_FORFAIT, R_PLAFOND, R_LIGNES, R_PLACE_PAGE, R_PPL], apparaitre=[FORFAIT, PLAFOND, "−3,00 €", PLACE_TITRE, PLACE_NE_COMPTENT,
                                                                               PLACE_COMPTABLE, PLACE_STOCKAGE],
         proprio=[CHANGER], admin=[SEUL_PROPRIO], html=[BULLE],
         change=["La formule devient « Forfait » (13,00 €) et une ligne par fonction prise, à son prix, puis la ligne « Plafond de 79 € HT par mois » "
                 "à −3,00 € (les huit fonctions font 82,00 €), 1 compte compris au lieu de 3, chaque montant repris du cas ME-DEC.",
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
    dict(motif=r"N24\.10-changer-votre-formule-formule-propre\.html$", lot="WBb", famille="Fenêtre d'une société au forfait propre",
         regles=[R_PPL, R_COM_ANNONCE, R_CHANGER], apparaitre=["Votre forfait propre", PPL], html=[BULLE_ZERO],
         change=["En tête « Votre forfait propre » ; les fonctions gardées « Dans votre forfait propre », les autres à leur prix public ; "
                 "« Paiement par lien » nommé dans le forfait avec sa bulle « i » au prix de son forfait propre, 0 € : « " + BULLE_ZERO + " » (questions.md Q37)."]),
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
    dict(motif=r"N24\.2-factures-de-piliqi", lot="WBc", famille="Factures de PILIQI : liste", regles=[R_COM_FACTURE, R_LIGNES],
         apparaitre=["Commissions de novembre 2027"], montants=[("ME-COM-NOV", "ttc")],
         change=["Montants de l'abonnement recalculés (cas ME-NOV, ME-OCT, ME-30J, ME-31J).",
                 "La facture des commissions de novembre 2027 s'ajoute à la liste, à part de la facture d'abonnement, « payée »."]),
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
    dict(motif=r"EM24\.15-", lot="WBd", famille="E-mail : fonctions ou options changées", regles=[R_CHANGER, R_PLAFOND],
         apparaitre=["Votre comptable", "Vos fonctions ou vos options ont changé"],
         change=["« Vos fonctions ou vos options ont changé » : SARL Boulangerie des Quais, « Votre comptable » ajoutée le 16/12/2027, "
                 "67,00 € HT par mois avant, 82,00 € HT après."]),
    dict(motif=r"EM24\.16-", lot="WBd", famille="E-mail : l'année qui se renouvelle", regles=[R_PASSER, R_PLAFOND], apparaitre=[],
         change=["Montants recalculés (plafond, comptes) ; la liste des fonctions."]),
    dict(motif=r"EM24\.1-", lot="WBd", famille="E-mail : votre facture", regles=[R_LIGNES], apparaitre=[],
         change=["Montant de la facture de novembre recalculé : 320,12 € TTC (cas ME-NOV) ; aucune formule nommée."]),
    dict(motif=r"EM24\.[2-7]-", lot="WBd", famille="E-mails de l'impayé", regles=[R_LIGNES, R_PLAFOND], apparaitre=[],
         change=["Chaque e-mail garde sa société et ses factures ; ses montants deviennent ceux de la carte : Mobile Express (octobre 306,00 € TTC, "
                 "reste dû 282,00 €, cas ME-OCT et ME-RESTE), Atelier Morel (112,80 € par mois, 48,88 € pour 13 jours, 274,48 € restent dus, cas "
                 "AM-SEP, AM-NOV et AM-TOTAL)."]),
    dict(motif=r"EM24\.11-|N24\.8-changement-de-prix|E24\.9-conditions-changent-prix|E24\.6-a-faire-changement-de-prix", lot="WBd",
         famille="Changement de prix", regles=[R_CHANGEMENT_PRIX, R_PLAFOND, R_COM_PRIX], apparaitre=[],
         change=["Le changement de prix porte sur le forfait, une fonction, le plafond, une option ou la commission, jamais sur une formule ; "
                 "exemple fictif sur le plafond (79 → 84 € HT, « Prix fictif »)."]),
    # ---------------------------------------------------------------- WBe : états de la société
    dict(motif=r"N24\.4-|N24\.5-|E24\.2-|E24\.3-|E25\.3-|E24\.5-etablissements|E26\.6-|N1\.1-etablissements|N1\.3-ne-plus|images-module-24/index",
         lot="WBe", famille="États de la société, résiliation, réactivation", regles=[R_LIGNES, R_PLAFOND, R_DU_MOIS], apparaitre=[],
         change=["Montants des factures de PILIQI recalculés (cas de calculs-vague-b.json de la société montrée) ; aucune formule nommée ; "
                 "le forfait et les fonctions prises à la place de la formule."]),
    # ---------------------------------------------------------------- WBf : « Paiement en ligne » de l'établissement
    dict(motif=r"N23\.6-fenetre-brancher-le-compte\.html$", lot="WBf", famille="Connexion du compte Stripe d'un établissement : la case",
         regles=[R_COM_ANNONCE, R_INT_CONNEXION, R_W29], apparaitre=[CASE],
         change=["La case « " + CASE + " » avant d'aller chez Stripe, sans laquelle le bouton reste grisé ; décochée sur cette image."]),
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
    dict(motif=r"E23\.7-|N23\.10-|N23\.7-banque", lot="WBg", famille="Versements de Stripe", regles=[R_INT_VERSEMENT, R_COM_MONTANT],
         apparaitre=["Commission de PILIQI, facture attendue"],
         change=["Le versement porte, par paiement, les frais de Stripe et la commission de PILIQI retenue ; à l'affectation, la commission va en "
                 "4711, motif « Commission de PILIQI, facture attendue »."]),
    dict(motif=r"N23\.8-|N23\.11-|N23\.12-", lot="WBg", famille="Compte Stripe de la société et d'un établissement",
         regles=[R_INT_STRIPE, R_COM_MONTANT], apparaitre=[],
         change=["Plus jamais « PILIQI … ne prend rien dessus » : Stripe retient sur chaque paiement réussi la commission de PILIQI et la verse "
                 "au compte de plateforme (" + R_INT_STRIPE + ")."]),
    # ---------------------------------------------------------------- WBh : espace de l'éditeur
    dict(motif=r"N25\.16-vue-du-mois", lot="WBh", famille="Factures de PILIQI de l'éditeur : vue du mois", regles=[R_COM_EDITEUR, R_COM_CABINET],
         apparaitre=["Commissions"],
         change=["Onglet « Commissions » dans la barre de « Factures de PILIQI » ; la facture d'abonnement du Cabinet Exemple disparaît (cabinet "
                 "gratuit), ses factures des commissions apparaissent ; montants recalculés (cas MF-NOV)."]),
    dict(motif=r"N25\.21-(ecrire-formule-propre|geste-formule-propre-en-attente|fiche-abonnement-formule-propre-en-vigueur)", lot="WBh",
         famille="Forfait propre écrit par l'éditeur", regles=[R_ADMIN_LECTURE, "abonnements-formules.md l. 55", R_COM_PRIX],
         apparaitre=["Forfait propre", "Commission"],
         change=["« Formule propre » devient « Forfait propre » ; les fonctions qu'il garde, nommées une à une, son plafond du devis ; il peut "
                 "aussi changer le prix de la commission de chaque paiement en ligne, 0 € compris : champ « Commission » à l'écriture, ligne "
                 "« Commission » au récapitulatif et à la fiche (Logistique Rivage : 0 € HT, questions.md Q37)."]),
    dict(motif=r"N25\.16-|N25\.21-|N25\.4-|images-module-25/index", lot="WBh", famille="Fiche et factures d'une société vues par l'éditeur",
         regles=[R_ADMIN_LECTURE, R_LIGNES, R_COM_PRIX], apparaitre=[],
         change=["« Formule propre » devient « Forfait propre », qui peut aussi changer le prix de la commission, 0 € compris ; montants "
                 "recalculés ; aucune formule nommée."]),
    dict(motif=r"N25\.18-statistiques", lot="WBh", famille="Statistiques de l'éditeur", regles=[R_FORFAIT], apparaitre=["Stockage"],
         change=["Les huit fonctions prises, chacune comptée (« moins de 10 » sous 10), sans « Paiement par lien », qui est au forfait."]),
    # ---------------------------------------------------------------- WBi : fonctions ailleurs dans PILIQI
    dict(motif=r"E6\.11-paiement-en-ligne-(choisi|sans-compte-stripe)|N6\.11-ecran-page-retiree", lot="WBi",
         famille="Lien de paiement d'une facture", regles=[R_PPL, R_DANS_FORFAIT], apparaitre=[],
         change=["Le paiement par lien est dans le forfait : plus de « Complète » ni de fonction à prendre ; il demande un compte Stripe connecté. "
                 "La commission ne se montre pas ici (" + R_COM_ANNONCE + ")."]),
    dict(motif=r"E5\.4-|E5\.9-|images-module-05/index", lot="WBi", famille="Achats et prix de vente", regles=[R_DANS_FORFAIT], apparaitre=[],
         change=["Le bon de commande et la remise de fidélité sont dans le forfait."]),
    dict(motif=r"N7\.15-|E7\.9-", lot="WBi", famille="Guichet unique", regles=["guichet-unique-oss.md l. 12", "abonnements-formules.md l. 22"],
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
           ('196,00 €', '235,00 €', 'ME-30J'), ('235,20 €', '282,00 €', 'ME-30J'), ('39,20 €', '47,00 €', 'ME-30J')],
    'AM': [('84,00 €', '94,00 €', 'AM-SEP'), ('100,80 €', '112,80 €', 'AM-SEP'), ('16,80 €', '18,80 €', 'AM-SEP'),
           ('43,68 €', '48,88 €', 'AM-NOV'), ('245,28 €', '274,48 €', 'AM-TOTAL'),
           ('4 comptes, dont 3 compris', '4 comptes, dont 1 compris', 'AM-SEP')],
    'HT': [('846,60 €', '867,00 €', 'HT-ANNEE-APRES'), ('1 015,92 €', '1 040,40 €', 'HT-ANNEE-APRES'),
           ('169,32 €', '173,40 €', 'HT-ANNEE-APRES'), ('70,55 €', '72,25 €', 'HT-PAR-MOIS'), ('7,27 €', '10,90 €', 'HT-HAUSSE'),
           ('1,45 €', '2,18 €', 'HT-HAUSSE'), ('8,72 €', '13,08 €', 'HT-HAUSSE'), ('813,07 €', '816,70 €', 'HT-ETAT'),
           ('162,61 €', '163,34 €', 'HT-ETAT'), ('975,68 €', '980,04 €', 'HT-ETAT'),
           ('40 par mois, dont 20 comprises', '50 par mois, dont 20 comprises', 'HT-HAUSSE'), ('sur 40', 'sur 50', 'HT-HAUSSE'),
           ('20 factures en plus', '30 factures en plus', 'HT-HAUSSE')],
    'TM': [('50,40 €', '56,40 €', 'TM-NOV'), ('42,00 €', '47,00 €', 'TM-NOV')],
    'MF': [('199,70 €', '211,70 €', 'MF-NOV')],
}
# Montants des lignes de la page « Abonnement » de Mobile Express (fond des fenêtres de N24.3 et N24.4 compris).
ME_ABONNEMENT = [('205,00 €', '215,00 €', 'ME-DEC'), ('41,00 €', '43,00 €', 'ME-DEC'), ('50,00 €', '60,00 €', 'ME-DEC'),
                 ('10 × 5,00 €', '12 × 5,00 €', 'ME-DEC'), ('13 comptes, dont 3 compris', '13 comptes, dont 1 compris', 'ME-DEC')]
# Pages dont les montants ne se lisent pas sur une société repérée, ou qui en changent d'autres : (motif, société, paires).
MONTANTS_PAGES = [
    (r"N24\.1-abonnement-(?!formule-propre|a-l-annee|annee-qui|au-dela|nombre-de|resiliee|suspendue)|N24\.3-|N24\.4-resilier-(?!a-l-annee)",
     'ME', ME_ABONNEMENT),
    (r"N24\.1-abonnement-baisse-a-venir", 'ME', [('235,00 €', '241,00 €', 'ME-130'), ('275,70 €', '282,90 €', 'ME-130')]),
    (r"N24\.1-abonnement-prix-annonce|EM24\.11-", 'ME', [('250,00 €', '260,00 €', 'ME-PRIX-FICTIF')]),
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
    (r"N24\.1-abonnement-formule-propre|N24\.10-changer-votre-formule-formule-propre|N25\.21-(?:fiche-abonnement-formule-propre-en-vigueur|"
     r"ecrire-formule-propre|geste-formule-propre)", None,
     [('9 comptes, dont 3 compris', '9 comptes, dont 1 compris', 'LR-MOIS'), ('Comptes 9, dont 3 compris', 'Comptes 9, dont 1 compris', 'LR-MOIS'),
      ('6 comptes en plus', '8 comptes en plus', 'LR-MOIS'), ('6 × 5,00 €', '8 × 5,00 €', 'LR-MOIS'), ('30,00 €', '40,00 €', 'LR-MOIS'),
      ('320,00 €', '330,00 €', 'LR-MOIS'), ('64,00 €', '66,00 €', 'LR-MOIS'), ('384,00 €', '396,00 €', 'LR-MOIS'),
      ('Comptes compris 3', None, 'LR-MOIS'), ('Établissements compris 1', None, 'LR-MOIS')]),
]


# Textes de l'ancien forfait, remplacés partout où ils sont (ancien, nouveau, règle)
GENERIQUES = [
    ("3 comptes et 20 factures compris", "1 compte en plus de celui du propriétaire", "abonnements-formules.md l. 19"),
]

# Sociétés sans ligne mensuelle du plafond (à l'année : le plafond est compris dans 805,80 € ; forfait propre)
SANS_LIGNE_PLAFOND_MOIS = {"HT"}

# Pages que le balayage trouve, mais qui ne se redessinent dans aucune vague, avec leur raison
NON_RETENUES = {
    "images-module-22/N22.2-api-et-webhooks-etablissement-webhooks.html":
        "menu du propriétaire sans « Caisse » en tête de « Ventes », mais page de l'API refusée (api-et-webhooks.md l. 16) : elle ne se "
        "redessine dans aucune vague et se retire dans un lot à part (questions.md Q2)",
}
