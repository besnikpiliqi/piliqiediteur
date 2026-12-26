"""Tour 2 de la vague B : corrections de ecrans_vague_b.py (défauts 1, 4, 5, 11, 12, 15, 16 de verification-vague-b-2)."""
P = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/ecrans-vagues/vague-b-outils/ecrans_vague_b.py'
s = open(P, encoding='utf-8').read()


def rep(a, b):
    global s
    assert s.count(a) == 1, (a[:100], s.count(a))
    s = s.replace(a, b)


rep('''from specs_vague_b import (BULLE, BULLE_ZERO, CASE, FIN_STOCKAGE, LIEN_FIN, PEL_SANS_TVA, PEL_ZERO, PLACE_COMPTABLE, PLACE_NE_COMPTENT,
                           PLACE_STOCKAGE, REFUS_PLACE_AUTRE, RETRAIT_STOCKAGE_80, RETRAIT_STOCKAGE_PLEINE, SEUL_PROPRIO, TROP_RETENU)''',
    '''from specs_vague_b import (BULLE, BULLE_ZERO, CASE, FIN_STOCKAGE, LIEN_FIN, PEL_SANS_TVA, PEL_ZERO, PLACE_COMPTABLE, PLACE_NE_COMPTENT,
                           PLACE_STOCKAGE, REFUS_PLACE_AUTRE, RETRAIT_STOCKAGE_80, RETRAIT_STOCKAGE_PLEINE, SEUL_PROPRIO, TROP_RETENU,
                           REFUS_PLACE_UN, REFUS_PLACE_AJOUTEZ, REFUS_PLACE_RESTE, AJOUTER_STOCKAGE)

# Textes de « À traiter » de l'éditeur pour un paiement illisible (administration-de-l-editeur.md l. 91 ; questions.md Q69)
POSSIBLES = "Commissions possibles de ce paiement, déjà nées chez PILIQI :"
VERIFIEZ = "Vérifiez-les à l'onglet « Commissions » avant tout remboursement."
AUCUNE_POSSIBLE = "Aucune commission possible de ce paiement chez PILIQI."
# Alerte de la place pleine née d'un envoi refusé (place-des-documents.md l. 21)
PLEINE_REFUS = ("La place de vos documents déposés est pleine : un envoi a été refusé. Rien ne s'efface ; les documents faits par PILIQI "
                "et les factures électroniques reçues continuent sans limite.")
# Ce qu'aucun écran d'un établissement ne montre : la place, ses chiffres, son bouton (place-des-documents.md l. 18 et l. 22)
PLACE_HORS_PANNEAU = [REFUS_PLACE_RESTE, "Il reste", "utilisés sur", "Mo restant", AJOUTER_STOCKAGE, "Vos documents déposés occupent"]''')

# W30-PLACE-PLEINE : sa date et le bandeau de la place pleine né de l'envoi refusé (défauts 11 et 12)
rep('''         modele=M24 + "N24.1-abonnement-actif.html", regle="place-des-documents.md l. 22 ; place-des-documents.md l. 23", calcul=["BDQ-VC-MOIS"],
         etats={"rempli": "barre pleine, « 1,2 Go utilisés sur 1 Go compris » et « 0 Mo restant », jamais un nombre négatif ; la phrase des dépôts du comptable",
                "vide": "sans objet", "refus": "voir C17"},
         doit_apparaitre=["1,2 Go utilisés sur 1 Go compris", "0 Mo restant", PLACE_COMPTABLE]),''',
    '''         modele=M24 + "N24.1-abonnement-actif.html", regle="place-des-documents.md l. 22 ; place-des-documents.md l. 23 ; place-des-documents.md l. 21",
         calcul=["BDQ-VC-MOIS"],
         etats={"rempli": "le 20/01/2028, après des dépôts de son comptable, jamais refusés : barre pleine, « 1,2 Go utilisés sur 1 Go compris » et "
                          "« 0 Mo restant », jamais un nombre négatif ; la phrase des dépôts du comptable ; en haut, le bandeau de la place pleine "
                          "né du premier envoi refusé le 10/01/2028, avec « Ajouter « Stockage » », qui reste tant que la place est pleine "
                          "(questions.md Q66)",
                "vide": "sans objet", "refus": "voir C17 ; l'administrateur de tous les établissements : le bandeau sans bouton, avec « " + SEUL_PROPRIO + " »"},
         doit_apparaitre=["1,2 Go utilisés sur 1 Go compris", "0 Mo restant", PLACE_COMPTABLE, PLEINE_REFUS, AJOUTER_STOCKAGE]),''')
# C26 : sa date (défaut 11)
rep('''         etats={"rempli": "bandeau « Vos documents déposés occupent 819,2 Mo sur 1 Go compris. Au-delà, vos nouveaux dépôts seront refusés ; rien ne s'efface. » avec « Ajouter « Stockage » » ; barre de couleur à 80 %",''',
    '''         etats={"rempli": "le 13/12/2027 (questions.md Q66) : bandeau « Vos documents déposés occupent 819,2 Mo sur 1 Go compris. Au-delà, vos nouveaux dépôts seront refusés ; rien ne s'efface. » avec « Ajouter « Stockage » » ; barre de couleur à 80 %",''')
# W30-PDF-COMMISSIONS : la remise d'une hausse du taux a son écran (défaut 5)
rep('''         doit_apparaitre=["Retenu par Stripe", "Trop retenu à rendre", "0,20 €", "13,25 €", "13,28 €", "0,03 €"]),
    dict(lot="WBc", id="W30-PDF-COMPLEMENTAIRE",''',
    '''         doit_apparaitre=["Retenu par Stripe", "Trop retenu à rendre", "0,20 €", "13,25 €", "13,28 €", "0,03 €"]),
    # Remise d'une hausse légale du taux (commission-paiement-en-ligne.md l. 23 et l. 38) : exemple à taux fictif (questions.md Q68)
    dict(lot="WBc", id="W30-PDF-HAUSSE-TAUX", chemin=M24 + "N24.6-facture-des-commissions-remise-hausse-du-taux.html",
         nom="PDF de la facture des commissions : remise d'une hausse du taux",
         depart=M24 + "N24.2-factures-de-piliqi-avec-factures-avoir-et-reste-du.html, ligne « Commissions de février 2028 »",
         compte="Propriétaire · SAS Mobile Express", modele=M24 + "N24.6-facture-de-piliqi-deux-territoires.html",
         regle="commission-paiement-en-ligne.md l. 23 ; commission-paiement-en-ligne.md l. 38", calcul=["ME-COM-HAUSSE", "COMMISSION"],
         etats={"rempli": "exemple illustratif, taux fictif : une loi fictive porte le taux de La Réunion de 8,5 % à 10,5 % le 01/02/2028 ; "
                          "facture des commissions de février 2028 ; une ligne par paiement, quantité 1, 0,20 € HT, taux du jour du paiement ; "
                          "dix paiements de Saint-Denis sur des passages ouverts avant le 01/02/2028, retenue figée à 0,22 € ; récapitulatif par "
                          "taux : 20 % (42 paiements, 8,40 € HT, TVA 1,68 €, 10,08 € TTC, 10,08 € retenus), 10,5 % (2,00 € HT, « Remise d'une "
                          "hausse du taux » −0,01 €, base 1,99 €, TVA 0,21 €, 2,20 € TTC, 2,20 € retenus), sans TVA à Cayenne (5 paiements, "
                          "1,00 €) ; total 11,39 € HT, TVA 1,89 €, 13,28 € TTC ; « Retenu par Stripe : 13,28 € », « Trop retenu à rendre : "
                          "0,00 € » ; « payée » ; une mention dit que le taux de 10,5 % est un exemple (cas ME-COM-HAUSSE)",
                "vide": "sans hausse du taux, ou quand le TTC de chaque taux reste à ce que Stripe a retenu ou en dessous : aucune ligne de "
                        "remise (W30-PDF-COMMISSIONS)",
                "refus": "un autre compte : « Cette page n'est pas ouverte à votre compte. » (abonnements.md l. 37)"},
         doit_apparaitre=["Remise d'une hausse du taux", "−0,01 €", "1,99 €", "0,21 €", "2,20 €", "11,39 €", "1,89 €", "13,28 €",
                          "Retenu par Stripe", "Trop retenu à rendre", "0,00 €"]),
    dict(lot="WBc", id="W30-PDF-COMPLEMENTAIRE",''')
# EM-C1 et EM-C2 : leur date (défauts 11 et 12)
rep('''         etats={"rempli": "« Vos documents déposés occupent 819,2 Mo sur 1 Go compris. Au-delà, vos nouveaux dépôts seront refusés ; rien ne s'efface. » et « Ajouter « Stockage » » ; aucun nom d'établissement",
                "vide": "sous 80 % : aucun e-mail", "refus": "à l'administrateur de tous les établissements : sans bouton, « " + SEUL_PROPRIO + " »"},''',
    '''         etats={"rempli": "e-mail du 13/12/2027 (questions.md Q66) : « Vos documents déposés occupent 819,2 Mo sur 1 Go compris. Au-delà, vos nouveaux dépôts seront refusés ; rien ne s'efface. » et « Ajouter « Stockage » » ; aucun nom d'établissement",
                "vide": "sous 80 % : aucun e-mail", "refus": "à l'administrateur de tous les établissements : sans bouton, « " + SEUL_PROPRIO + " »"},''')
rep('''         etats={"rempli": "« La place de vos documents déposés est pleine : un envoi a été refusé. Rien ne s'efface ; les documents faits par PILIQI et les factures électroniques reçues continuent sans limite. » et « Ajouter « Stockage » »",''',
    '''         etats={"rempli": "e-mail du 10/01/2028, né du premier envoi refusé ce jour-là (C23, C23b ; questions.md Q66) : « La place de vos documents déposés est pleine : un envoi a été refusé. Rien ne s'efface ; les documents faits par PILIQI et les factures électroniques reçues continuent sans limite. » et « Ajouter « Stockage » » ; le même texte en bandeau de la page « Abonnement » (W30-PLACE-PLEINE)",''')
# W30-A-TRAITER : les textes de l. 91 et l'état de la liste vide (défaut 4)
rep('''         regle="commission-paiement-en-ligne.md l. 24 ; administration-de-l-editeur.md l. 31 ; commission-paiement-en-ligne.md l. 38", calcul=["ME-COM-NOV"],
         etats={"rempli": "trop retenu en échec (société et numéro de la facture, jamais le reste), remboursement fait hors de PILIQI, remboursement de PILIQI qui dépasse le reste, commission sans passage (« Aucun passage »), paiement illisible (« Paiement illisible, compte déconnecté »), écart du rapprochement ; « Marquer traitée » sur chacune hors le trop retenu",
                "vide": "aucune entrée de la commission : la file sans elles", "refus": "« Marquer traitée » sur un trop retenu : refusé, l'entrée se ferme avec le passage à « rendu »"},
         doit_apparaitre=["Marquer traitée", "Aucun passage", "Paiement illisible, compte déconnecté"]),''',
    '''         regle="commission-paiement-en-ligne.md l. 24 ; administration-de-l-editeur.md l. 31 ; commission-paiement-en-ligne.md l. 38 ; "
               "administration-de-l-editeur.md l. 91", calcul=["ME-COM-NOV", "COMMISSION"],
         etats={"rempli": "trop retenu en échec (société et numéro de la facture, jamais le reste), remboursement fait hors de PILIQI, remboursement de "
                          "PILIQI qui dépasse le reste, commission sans passage (« Aucun passage »), écart du rapprochement, et deux paiements "
                          "illisibles (« Paiement illisible, compte déconnecté »), chacun avec le `fee_` de la commission de Stripe, la date du "
                          "paiement, la somme retenue (0,24 €) et « compte inconnu » : le premier, du 28/11/2027, dit « " + POSSIBLES + " », "
                          "puis PS-7Q2F-0B14 et PS-7Q2F-0B15, chacune avec sa société, SAS Mobile Express (SIREN 005 569 900), et « " + VERIFIEZ
                          + " » ; le second, du 29/11/2027, dit « " + AUCUNE_POSSIBLE + " » ; « Marquer traitée » sur chacune hors le trop "
                          "retenu (administration-de-l-editeur.md l. 91 ; questions.md Q69)",
                "vide": "la liste vide : aucune entrée de la commission, « À traiter » sans elles, ni paiement illisible ni commission possible",
                "refus": "« Marquer traitée » sur un trop retenu : refusé, l'entrée se ferme avec le passage à « rendu »"},
         doit_apparaitre=["Marquer traitée", "Aucun passage", "Paiement illisible, compte déconnecté", POSSIBLES, VERIFIEZ, AUCUNE_POSSIBLE,
                          "PS-7Q2F-0B14", "PS-7Q2F-0B15", "compte inconnu"]),''')
# C23 : refus dans le panneau d'un établissement de Boulangerie des Quais, sans chiffre ni bouton ; C23b : dans l'espace de la société
# (défauts 1 et 16)
rep('''    dict(lot="WBi", id="C23", chemin="images-module-1d/images-module-24-C23-depot-refuse-place-pleine.html", nom="Dépôt d'une pièce refusé, place pleine",
         depart="images-module-1d/images-module-05-E5.6-fiche-achat.html", compte="Propriétaire · SARL Boulangerie des Quais", modele="images-module-1d/images-module-05-E5.6-joindre-la-facture.html",
         regle="place-des-documents.md l. 18", calcul=[],
         etats={"rempli": "espace de la société : « Ce fichier n'a pas été enregistré : la place des documents déposés de la société est pleine. Rien ne s'efface. » « Il reste 0 Mo ; cet envoi pèse 4,2 Mo. » et « Ajouter « Stockage » »",
                "vide": "panneau d'un établissement : le même message, sans chiffre ni bouton", "refus": "autre compte : « Ces fichiers n'ont pas été enregistrés pour le moment. Rien ne s'efface. Demandez au propriétaire. »"},
         doit_apparaitre=["la place des documents déposés de la société est pleine. Rien ne s'efface.", "Il reste 0 Mo ; cet envoi pèse 4,2 Mo."]),''',
    '''    dict(lot="WBi", id="C23", chemin="images-module-1d/images-module-24-C23-depot-refuse-place-pleine.html",
         nom="Dépôt d'une pièce refusé, place pleine, dans le panneau d'un établissement", espace="panneau",
         depart="images-module-1d/images-module-05-E5.6-fiche-achat.html",
         compte="Propriétaire · SARL Boulangerie des Quais (panneau de « Boulangerie des Quais · Lyon 2e »)",
         modele="images-module-1d/images-module-05-E5.6-joindre-la-facture.html",
         regle="place-des-documents.md l. 18 ; abonnements.md l. 37", calcul=[],
         etats={"rempli": "le 10/01/2028, propriétaire, panneau de « Boulangerie des Quais · Lyon 2e », pièce d'une facture d'achat de son "
                          "fournisseur : « " + REFUS_PLACE_UN + " » et « " + REFUS_PLACE_AJOUTEZ + " », sans aucun chiffre de la place et "
                          "sans bouton ; l'achat se valide « pièce du fournisseur manquante » (place-des-documents.md l. 19). Le modèle E5.6 "
                          "(Mobile Express, Montreuil) ne donne que la mise en page : société, établissement, compte et fournisseur sont ceux de "
                          "Boulangerie des Quais (questions.md Q70)",
                "vide": "administrateur qui a accès à tous les établissements (état illustratif, questions.md Q70) : « " + REFUS_PLACE_UN
                        + " » et « " + SEUL_PROPRIO + " », sans chiffre ni bouton",
                "refus": "autre compte, deux fichiers déposés (état illustratif) : « " + REFUS_PLACE_AUTRE + " », sans parler de la place"},
         doit_apparaitre=[REFUS_PLACE_UN, REFUS_PLACE_AJOUTEZ], doit_manquer=PLACE_HORS_PANNEAU),
    dict(lot="WBi", id="C23b", chemin="images-module-1d/images-module-24-C23b-depot-refuse-place-pleine-espace-de-la-societe.html",
         nom="Dépôt d'une pièce refusé, place pleine, dans l'espace de la société", espace="societe",
         depart="images-module-1d/images-module-10-E10.1-ajouter-une-charge-carburant.html",
         compte="Propriétaire · SARL Boulangerie des Quais (espace de la société)",
         modele="images-module-1d/images-module-10-E10.1-ajouter-une-charge-carburant.html",
         regle="place-des-documents.md l. 18 ; abonnements.md l. 37", calcul=[],
         etats={"rempli": "le 10/01/2028, propriétaire, espace de la société, « Charges », la pièce d'une charge : « " + REFUS_PLACE_UN + " », "
                          "« " + REFUS_PLACE_RESTE + " » et le bouton « " + AJOUTER_STOCKAGE + " », qui ouvre « Changer vos fonctions et vos "
                          "options » sur « Stockage » ; la charge reste à valider, sans TVA déduite (C27). Le modèle (Mobile Express) ne donne "
                          "que la mise en page : société et compte sont ceux de Boulangerie des Quais (questions.md Q70)",
                "vide": "administrateur qui a accès à tous les établissements (état illustratif) : le même message et la même place, sans "
                        "bouton, avec « " + SEUL_PROPRIO + " »",
                "refus": "autre compte (état illustratif) : « Ce fichier n'a pas été enregistré pour le moment. Rien ne s'efface. Demandez "
                         "au propriétaire. », sans la place"},
         doit_apparaitre=[REFUS_PLACE_UN, REFUS_PLACE_RESTE, AJOUTER_STOCKAGE]),''')
# C24 et W30-PLACE-COMPTABLE : leur date (défaut 11)
rep('''         etats={"rempli": "« Vos documents déposés occupent 819,2 Mo sur 1 Go compris. Au-delà, vos nouveaux dépôts seront refusés ; rien ne s'efface. » avec « Ajouter « Stockage » »",
                "vide": "sous 80 % : pas d'entrée", "refus": "l'administrateur de tous les établissements : sans bouton, « " + SEUL_PROPRIO + " »"},
         doit_apparaitre=["Vos documents déposés occupent 819,2 Mo sur 1 Go compris."]),''',
    '''         etats={"rempli": "le 13/12/2027 (questions.md Q66) : « Vos documents déposés occupent 819,2 Mo sur 1 Go compris. Au-delà, vos nouveaux dépôts seront refusés ; rien ne s'efface. » avec « Ajouter « Stockage » »",
                "vide": "sous 80 % : pas d'entrée", "refus": "l'administrateur de tous les établissements : sans bouton, « " + SEUL_PROPRIO + " »"},
         doit_apparaitre=["Vos documents déposés occupent 819,2 Mo sur 1 Go compris."]),''')
rep('''         etats={"rempli": "« La place de vos documents déposés est pleine : vos prochains dépôts seront refusés ; ceux de votre comptable continuent. Rien ne s'efface ; les documents faits par PILIQI et les factures électroniques reçues continuent sans limite. »",''',
    '''         etats={"rempli": "chemin illustratif, le 10/01/2028, si un dépôt du comptable avait porté la place à 1 Go avant tout envoi refusé (questions.md Q66) : « La place de vos documents déposés est pleine : vos prochains dépôts seront refusés ; ceux de votre comptable continuent. Rien ne s'efface ; les documents faits par PILIQI et les factures électroniques reçues continuent sans limite. »",''')
# C27 : sa date
rep('''         regle="place-des-documents.md l. 19", calcul=[], etats={"rempli": "la charge reste « À valider », sans TVA déduite, jusqu'au dépôt de sa pièce", "vide": "sans objet", "refus": "valider : refusé sans pièce"},''',
    '''         regle="place-des-documents.md l. 19", calcul=[], etats={"rempli": "le 10/01/2028, après le refus de sa pièce (C23b ; questions.md Q66) : la charge reste « À valider », sans TVA déduite, jusqu'au dépôt de sa pièce", "vide": "sans objet", "refus": "valider : refusé sans pièce"},''')
# Phrase de la place de l'invitation : la page qui la porte (défaut 15)
rep('''    "C14, C16": "vague C : vus par la société invitée sur la page de l'invitation du cabinet (C14) et par le cabinet (C16)",
    "page « Abonnement » du cabinet, phrase de la place de l'invitation": "vague C (cabinet)",''',
    '''    "C14, C16": "vague C : vus par la société invitée sur la page de l'invitation du cabinet (C14) et par le cabinet (C16)",
    "page « Abonnement » du cabinet, phrase de la place de l'invitation": "vague C (cabinet) : la phrase « Les documents que [Cabinet] "
        "déposera chez vous compteront dans la place de vos documents ; ses dépôts ne sont jamais refusés. » (place-des-documents.md l. 22) "
        "va sur la page de l'invitation elle-même, images-module-13/N13.5-invitation-du-cabinet.html, écran C14, où la personne choisit "
        "ses fonctions (cabinets.md l. 52) ; jamais sur « Votre abonnement commence » (WBb-C20, WBb-C21) (questions.md Q71)",''')
open(P, 'w', encoding='utf-8').write(s)
print('écrans : corrigé')
