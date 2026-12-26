"""Tour 2 de la vague B : corrections de specs_vague_b.py (défauts 2, 3, 6, 7, 9, 10, 15 de verification-vague-b-2)."""
P = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/ecrans-vagues/vague-b-outils/specs_vague_b.py'
s = open(P, encoding='utf-8').read()


def rep(a, b, fois=1):
    global s
    assert s.count(a) == fois, (a[:100], s.count(a))
    s = s.replace(a, b)


# ------------------------------------------------------------------ constantes
rep('REFUS_PLACE_RESTE = "Il reste 0 Mo ; cet envoi pèse 4,2 Mo."\n',
    'REFUS_PLACE_RESTE = "Il reste 2,1 Mo ; cet envoi pèse 4,2 Mo."\n'
    'AJOUTER_STOCKAGE = "Ajouter « Stockage »"\n'
    '# Place comprise du forfait propre de Logistique Rivage et sa place utilisée le 05/01/2028 (administration-de-l-editeur.md l. 32 ; questions.md Q67)\n'
    'PLACE_LR = "3,1 Go utilisés sur 5 Go compris"\n'
    'PLACE_COMPRISE_LR = "Place comprise des documents déposés : 5 Go"\n'
    '# Statistiques de l\'éditeur (administration-de-l-editeur.md l. 69 ; questions.md Q64)\n'
    'STAT_PLACE = "Place utilisée par toutes les sociétés : 146,3 Go"\n'
    'STAT_COMMISSIONS = "Commissions de novembre 2027, toutes les sociétés : 16,40 € HT (19,25 € TTC)"\n'
    'STAT_PHRASE_AVANT = ("Aucun montant, aucune société : la page compte, pour les seuls jours affichés, les tickets, factures et avoirs de tous "\n'
    '                     "les établissements ; un nombre inférieur à 10 s\'affiche « moins de 10 ».")\n'
    'STAT_PHRASE = ("Aucune société nommée : la page compte, pour les seuls jours affichés, les tickets, factures et avoirs de tous les "\n'
    '               "établissements, sans aucun montant de leurs ventes, et additionne la place utilisée par toutes les sociétés et les "\n'
    '               "commissions de chaque mois ; un nombre inférieur à 10 s\'affiche « moins de 10 ».")\n'
    '# Factures d\'une société payée à l\'année, comptées sur l\'année payée (abonnements-formules.md l. 48 ; questions.md Q65)\n'
    'AU_DELA_MOIS = "Factures au-delà : chaque mois, 0,30 € HT la facture, sans remise, sur une facture du 1er du mois suivant."\n'
    'AU_DELA_ANNEE = ("Factures au-delà du nombre de l\'année : 0,30 € HT la facture, sans remise, comptée à la fin de son mois et facturée "\n'
    '                 "le 1er du mois suivant.")\n'
    'NOMBRE_ANNEE_HAUSSE = "Nombre de factures de l\'année : 305 au lieu de 240, 65 de plus."\n'
    'PAS_ICI_INVITATION = ("La phrase de la place de l\'invitation (« Les documents que Cabinet Exemple déposera chez vous compteront dans la "\n'
    '                      "place de vos documents ; ses dépôts ne sont jamais refusés. ») ne va pas sur cet écran : elle va sur la page de "\n'
    '                      "l\'invitation elle-même, images-module-13/N13.5-invitation-du-cabinet.html, écran C14, dessiné en vague C "\n'
    '                      "(place-des-documents.md l. 22 ; cabinets.md l. 52 ; questions.md Q71).")\n')
rep('R_ADMIN_FORFAIT = "administration-de-l-editeur.md l. 32"\n',
    'R_ADMIN_FORFAIT = "administration-de-l-editeur.md l. 32"\n'
    'R_ADMIN_STATS = "administration-de-l-editeur.md l. 69"\n'
    'R_ADMIN_A_TRAITER = "administration-de-l-editeur.md l. 91"\n'
    'R_ALERTES_FACTURES = "abonnements-formules.md l. 41"\n'
    'R_OSS_FORFAIT = "guichet-unique-oss.md l. 90"\n')

# ------------------------------------------------------------------ familles
# Logistique Rivage : place utilisée et place comprise de son forfait propre (défaut 7)
rep('''         regles=[R_PLAFOND, R_PLACE_PAGE, R_COM_ANNONCE, R_PPL], apparaitre=["Forfait propre", PLACE_TITRE, PLACE_NE_COMPTENT], proprio=[CHANGER],
         html=[BULLE_ZERO], montants=[("LR-MOIS", "ht"), ("LR-MOIS", "ttc")],
         change=["« Formule propre » devient « Forfait propre » : Logistique Rivage, 190,00 € HT par mois pour le forfait et les fonctions qu'il garde, "
                 "nommées une à une, options à leur prix (cas LR-MOIS de calculs-vague-b.json).",
                 "Section « Place des documents déposés » : barre et « [x] utilisés sur 1 Go compris », la phrase « Ne comptent pas … » (" + R_PLACE_PAGE + ").",''',
    '''         regles=[R_PLAFOND, R_PLACE_PAGE, R_COM_ANNONCE, R_PPL, R_ADMIN_FORFAIT],
         apparaitre=["Forfait propre", PLACE_TITRE, PLACE_NE_COMPTENT, PLACE_LR, PLACE_COMPRISE_LR], proprio=[CHANGER],
         html=[BULLE_ZERO], montants=[("LR-MOIS", "ht"), ("LR-MOIS", "ttc")],
         change=["« Formule propre » devient « Forfait propre » : Logistique Rivage, 190,00 € HT par mois pour le forfait et les fonctions qu'il garde, "
                 "nommées une à une, options à leur prix (cas LR-MOIS de calculs-vague-b.json).",
                 "Section « Place des documents déposés » : barre à 62 %, sans couleur d'alerte, et « " + PLACE_LR + " », le 05/01/2028, "
                 "la phrase « Ne comptent pas … » (" + R_PLACE_PAGE + ") ; le bloc du forfait propre dit « " + PLACE_COMPRISE_LR + " », "
                 "la place comprise que fixe son forfait propre (" + R_ADMIN_FORFAIT + " ; questions.md Q67).",''')
rep('''         regles=[R_PPL, R_COM_ANNONCE, R_CHANGER], apparaitre=["Votre forfait propre", PPL], html=[BULLE_ZERO],
         change=["En tête « Votre forfait propre » ; les fonctions gardées « Dans votre forfait propre », les autres à leur prix public ; "
                 "« Paiement par lien » nommé dans le forfait avec sa bulle « i » au prix de son forfait propre, 0 € : « " + BULLE_ZERO + " » (questions.md Q37)."]),''',
    '''         regles=[R_PPL, R_COM_ANNONCE, R_CHANGER, R_ADMIN_FORFAIT, R_OPTIONS], apparaitre=["Votre forfait propre", PPL, PLACE_COMPRISE_LR], html=[BULLE_ZERO],
         change=["En tête « Votre forfait propre » ; les fonctions gardées « Dans votre forfait propre », les autres à leur prix public ; "
                 "« Paiement par lien » nommé dans le forfait avec sa bulle « i » au prix de son forfait propre, 0 € : « " + BULLE_ZERO + " » (questions.md Q37).",
                 "Le bloc du forfait propre dit aussi « " + PLACE_COMPRISE_LR + " » (" + R_ADMIN_FORFAIT + " ; questions.md Q67) ; "
                 "les nombres de factures du forfait public sont ceux de " + R_OPTIONS + " : 480 en plus, 500 par mois (questions.md Q72)."]),''')
rep('''         famille="Forfait propre écrit par l'éditeur (geste à deux)", regles=[R_ADMIN_FORFAIT, "abonnements-formules.md l. 55", R_COM_PRIX],
         apparaitre=["Forfait propre", "Commission"],''',
    '''         famille="Forfait propre écrit par l'éditeur (geste à deux)", regles=[R_ADMIN_FORFAIT, "abonnements-formules.md l. 55", R_COM_PRIX, R_OPTIONS],
         apparaitre=["Forfait propre", "Commission", PLACE_COMPRISE_LR],''')
rep('''                 "« Commission » au récapitulatif du geste à deux, avec son prix (Logistique Rivage : 0 € HT, questions.md Q37) ; ses prix se "
                 "lisent dans ce geste (" + R_ADMIN_FORFAIT + ")."]),''',
    '''                 "« Commission » au récapitulatif du geste à deux, avec son prix (Logistique Rivage : 0 € HT, questions.md Q37) ; ses prix se "
                 "lisent dans ce geste (" + R_ADMIN_FORFAIT + ").",
                 "Il fixe aussi sa place comprise des documents déposés : champ à l'écriture et ligne « " + PLACE_COMPRISE_LR + " » au "
                 "récapitulatif (" + R_ADMIN_FORFAIT + " ; questions.md Q67) ; « Avant » dit les nombres du forfait public de " + R_OPTIONS
                 + " : au plus 480 factures en plus par mois (500 par mois) (questions.md Q72)."]),''')
rep('''         famille="Fiche de l'abonnement d'une société vue par l'éditeur : forfait propre sans prix", regles=[R_ADMIN_FORFAIT, R_ADMIN_LECTURE, R_COM_PRIX],
         apparaitre=["Forfait propre"],''',
    '''         famille="Fiche de l'abonnement d'une société vue par l'éditeur : forfait propre sans prix", regles=[R_ADMIN_FORFAIT, R_ADMIN_LECTURE, R_COM_PRIX, R_OPTIONS],
         apparaitre=["Forfait propre"], apparaitre_si=[("Formule propre En vigueur", [PLACE_COMPRISE_LR], "LR-MOIS")],''')
# Statistiques de l'éditeur (défaut 3)
rep('''    dict(motif=r"N25\\.18-statistiques", lot="WBh", famille="Statistiques de l'éditeur", regles=[R_FORFAIT], apparaitre=["Stockage"],
         change=["Les huit fonctions prises, chacune comptée (« moins de 10 » sous 10), sans « Paiement par lien », qui est au forfait."]),''',
    '''    dict(motif=r"N25\\.18-statistiques", lot="WBh", famille="Statistiques de l'éditeur", regles=[R_FORFAIT, R_ADMIN_STATS],
         apparaitre=["Stockage", STAT_PLACE, STAT_COMMISSIONS, STAT_PHRASE], disparaitre=[STAT_PHRASE_AVANT],
         montants=[("COM-NOV-TOUTES", "ht"), ("COM-NOV-TOUTES", "ttc")],
         change=["Les huit fonctions prises, chacune comptée (« moins de 10 » sous 10), sans « Paiement par lien », qui est au forfait.",
                 "La place utilisée par toutes les sociétés, additionnée par une fonction de la base, montrée à partir de 10 sociétés "
                 "(212 le 03/12/2027) : « " + STAT_PLACE + " », sans aucun nombre par société (" + R_ADMIN_STATS + " ; questions.md Q64).",
                 "Le total des commissions de chaque mois, toutes les sociétés additionnées, lu dans `commissions_mois`, jamais par société : "
                 "« " + STAT_COMMISSIONS + " » (cas COM-NOV-TOUTES : 16,40 € HT, 19,25 € TTC ; " + R_ADMIN_STATS + ").",
                 "La phrase « Aucun montant, aucune société : … » devient « " + STAT_PHRASE + " » (questions.md Q64)."]),''')
# Guichet unique : la ligne de la règle, pas son titre (défaut 9)
rep('''regles=["guichet-unique-oss.md l. 12", "abonnements-formules.md l. 22"],''',
    '''regles=[R_OSS_FORFAIT, "abonnements-formules.md l. 22"],''')
# Achats : la citation du bon de commande (défaut 10)
rep('''    dict(motif=r"E5\\.4-|E5\\.9-|images-module-05/index", lot="WBi", famille="Achats et prix de vente", regles=[R_DANS_FORFAIT], apparaitre=[],
         change=["Le bon de commande et la remise de fidélité sont dans le forfait."]),''',
    '''    dict(motif=r"E5\\.4-|E5\\.9-|images-module-05/index", lot="WBi", famille="Achats et prix de vente", regles=[R_DANS_FORFAIT], apparaitre=[],
         change=["Le bon de commande et la remise de fidélité sont dans le forfait.",
                 "Bande : la citation du bon de commande renvoie à la ligne du forfait, " + R_DANS_FORFAIT + ", qui le nomme."]),''')
# Invitation du cabinet : la phrase de la place va sur la page de l'invitation (vague C), pas sur « Votre abonnement commence » (défaut 15)
rep('''    dict(motif=r"N24\\.11-societe-invitee|N24\\.14-|N13\\.5-invitation-du-cabinet-votre-abonnement|images-module-13/index", lot="WBb",''',
    '''    dict(motif=r"N13\\.5-invitation-du-cabinet-votre-abonnement", lot="WBb",
         famille="Société invitée par son cabinet, ses fonctions", regles=[R_FORFAIT, "abonnements-formules.md l. 28", R_PREMIERES],
         apparaitre=["Votre comptable"],
         change=["La formule choisie d'office devient « Votre comptable » cochée d'office ; les autres fonctions proposées à leur prix ; "
                 "« Changer vos fonctions et vos options » au lieu de « Changer votre formule ».", PAS_ICI_INVITATION]),
    dict(motif=r"N24\\.11-societe-invitee|N24\\.14-|N13\\.5-invitation-du-cabinet-votre-abonnement|images-module-13/index", lot="WBb",''')
# Hôtel des Tilleuls : factures de l'année (défaut 2)
rep('''    dict(motif=r"N24\\.1-abonnement-(a-l-annee|annee-qui-se-renouvelle)\\.html$", lot="WBa", famille="Page « Abonnement » à l'année",
         regles=[R_ANNEE, R_PLAFOND, R_PLACE_PAGE, R_PPL],''',
    '''    dict(motif=r"N24\\.1-abonnement-(a-l-annee|annee-qui-se-renouvelle)\\.html$", lot="WBa", famille="Page « Abonnement » à l'année",
         regles=[R_ANNEE, R_PLAFOND, R_PLACE_PAGE, R_PPL, R_ALERTES_FACTURES],''')
rep('''                 "« Ne comptent pas … » et celle des dépôts du comptable, la société ayant un cabinet lié (" + R_PLACE_PAGE + " ; questions.md Q54)."]),
    dict(motif=r"N24\\.1-abonnement-(au-dela-du-nombre|nombre-de-factures-proche)\\.html$", lot="WBa",''',
    '''                 "« Ne comptent pas … » et celle des dépôts du comptable, la société ayant un cabinet lié (" + R_PLACE_PAGE + " ; questions.md Q54).",
                 "Les factures se comptent sur l'année payée, jamais au mois : « Vos factures de l'année : [n] sur [nombre de l'année] au "
                 "JJ/MM/AAAA », 305 après la hausse du 03/12/2027, et la phrase des factures au-delà du nombre de l'année (" + R_ANNEE
                 + " ; cas HT-FACTURES-ANNEE ; questions.md Q65)."]),
    dict(motif=r"N24\\.1-abonnement-(au-dela-du-nombre|nombre-de-factures-proche)\\.html$", lot="WBa",''')
rep('''         regles=[R_ANNEE, R_PLAFOND, R_FORFAIT, R_PLACE_PAGE, R_PPL],
         apparaitre=[FORFAIT, PLACE_TITRE, PLACE_NE_COMPTENT, PLACE_STOCKAGE_HT, PLACE_COMPTABLE], html=[BULLE],''',
    '''         regles=[R_ANNEE, R_PLAFOND, R_FORFAIT, R_PLACE_PAGE, R_PPL, R_ALERTES_FACTURES],
         apparaitre=[FORFAIT, PLACE_TITRE, PLACE_NE_COMPTENT, PLACE_STOCKAGE_HT, PLACE_COMPTABLE], html=[BULLE],''')
rep('''                 "Le forfait nomme « Paiement par lien », sans prix ni case, avec sa bulle « i » : « " + BULLE + " » (" + R_PPL + ")."]),
    dict(motif=r"N24\\.1-abonnement-(resiliee|suspendue-par-l-editeur|suspendue-pour-impaye)\\.html$", lot="WBa",''',
    '''                 "Le forfait nomme « Paiement par lien », sans prix ni case, avec sa bulle « i » : « " + BULLE + " » (" + R_PPL + ").",
                 "Les factures se comptent sur l'année payée, 240 sans l'option : l'alerte de 80 % part le 21/09/2027 (192 sur 240), la "
                 "première facture au-delà le 26/10/2027 ; le 30/11/2027, 251 sur 240, 11 au-delà, dont 4 facturées le 01/11/2027 et 7 de "
                 "novembre, 2,10 € HT sur la facture du 01/12/2027 ; chaque compteur et chaque bandeau lit le nombre de l'année, jamais celui "
                 "du mois (" + R_ANNEE + " ; " + R_ALERTES_FACTURES + " ; cas HT-FACTURES-ANNEE ; questions.md Q65)."]),
    dict(motif=r"N24\\.1-abonnement-(resiliee|suspendue-par-l-editeur|suspendue-pour-impaye)\\.html$", lot="WBa",''')
rep('''    dict(motif=r"N24\\.10-changer-votre-formule-formule-propre\\.html$", lot="WBb", famille="Fenêtre d'une société au forfait propre",''',
    '''    dict(motif=r"N24\\.10-prendre-plus-de-factures-a-l-annee\\.html$", lot="WBb", famille="Fenêtre « Changer vos fonctions et vos options » (C01)",
         regles=[R_MENUS, R_PPL, R_COM_ANNONCE, R_PLAFOND, R_OPTIONS, R_ANNEE], apparaitre=[CHANGER, FORFAIT, PPL, PLAFOND, NOMBRE_ANNEE_HAUSSE],
         html=[BULLE],
         change=["Le forfait (13 € HT) d'office, « Paiement par lien » nommé dedans avec sa bulle « i » : « " + BULLE + " »",
                 "Les huit fonctions cochables, chacune avec son prix, ce qu'elle ajoute et ce qu'elle coûte de plus ce jour-là ; « Charges » ajoutée "
                 "d'elle-même ; total en direct avec le plafond de 79 € ; options (établissements, comptes avec 1 compris, factures de 30 à 480).",
                 "Aucun geste qui ne change que l'affichage n'appelle le serveur.",
                 "SARL Hôtel des Tilleuls, payée à l'année, passe le 03/12/2027 de 20 à 50 factures par mois (30 en plus, le plus petit nombre "
                 "de l'option) : la fenêtre dit « " + NOMBRE_ANNEE_HAUSSE + " » ; au fond, la page lit « Vos factures de l'année : 255 sur 240 "
                 "au 03/12/2027 », avant la hausse (" + R_ANNEE + " ; cas HT-HAUSSE et HT-FACTURES-ANNEE ; questions.md Q65)."]),
    dict(motif=r"N24\\.10-changer-votre-formule-formule-propre\\.html$", lot="WBb", famille="Fenêtre d'une société au forfait propre",''')
rep('''    dict(motif=r"EM24\\.15-", lot="WBd", famille="E-mail : fonctions ou options changées", regles=[R_CHANGER, R_PLAFOND],''',
    '''    dict(motif=r"EM24\\.1[34]-", lot="WBd", famille="E-mails des factures de l'année (Hôtel des Tilleuls)", regles=[R_ALERTES_FACTURES, R_ANNEE],
         apparaitre=[],
         change=["SARL Hôtel des Tilleuls paie à l'année : ses factures se comptent sur l'année payée, 240 sans l'option ; l'e-mail de 80 % "
                 "part le 21/09/2027 (192 sur 240), celui de la première facture au-delà le 26/10/2027 (241 sur 240, facture du 01/11/2027) ; "
                 "chacun lit le nombre de l'année, jamais celui du mois (" + R_ALERTES_FACTURES + " ; " + R_ANNEE
                 + " ; cas HT-FACTURES-ANNEE ; questions.md Q65)."]),
    dict(motif=r"EM24\\.15-", lot="WBd", famille="E-mail : fonctions ou options changées", regles=[R_CHANGER, R_PLAFOND],''')
# EM24.13 et EM24.14 entrent dans la vague B (questions.md Q65)
rep('''AJOUTS = {
''', '''AJOUTS = {
    "images-module-24/EM24.13-email-nombre-de-factures-proche.html": "e-mail de 80 % d'une société payée à l'année : il comptait les factures "
        "du mois ; il compte celles de l'année payée (" + R_ANNEE + " ; " + R_ALERTES_FACTURES + " ; questions.md Q65)",
    "images-module-24/EM24.14-email-premiere-facture-au-dela.html": "e-mail de la première facture au-delà d'une société payée à l'année : "
        "il comptait les factures du mois ; il compte celles de l'année payée (" + R_ANNEE + " ; " + R_ALERTES_FACTURES + " ; questions.md Q65)",
''')
# ------------------------------------------------------------------ montants et textes
rep("""           ('40 par mois, dont 20 comprises', '50 par mois, dont 20 comprises', 'HT-HAUSSE'), ('sur 40', 'sur 50', 'HT-HAUSSE'),""",
    """           ('40 par mois, dont 20 comprises', '50 par mois, dont 20 comprises', 'HT-HAUSSE'),""")
rep('''# Fiche de l'abonnement de Logistique Rivage vue par l'éditeur : aucun prix''',
    '''# Hôtel des Tilleuls, payée à l'année : chaque compteur et chaque alerte lit le nombre de l'année payée, jamais celui du mois
# (abonnements-formules.md l. 41 et l. 48 ; cas HT-FACTURES-ANNEE ; questions.md Q65)
    (r"N24\\.1-abonnement-(?:a-l-annee|annee-qui-se-renouvelle|au-dela-du-nombre|nombre-de-factures-proche)|N24\\.10-prendre-plus-de-factures-a-l-annee"
     r"|N24\\.13-revenir-au-mois-fenetre|N24\\.4-resilier-a-l-annee", 'HT', [(AU_DELA_MOIS, AU_DELA_ANNEE, 'HT-FACTURES-ANNEE')]),
    (r"N24\\.1-abonnement-a-l-annee|N24\\.13-revenir-au-mois-fenetre|N24\\.4-resilier-a-l-annee", 'HT',
     [("Vos factures ce mois-ci : 4 sur 40 au 03/12/2027", "Vos factures de l'année : 255 sur 305 au 03/12/2027", 'HT-FACTURES-ANNEE')]),
    (r"N24\\.1-abonnement-annee-qui-se-renouvelle", 'HT',
     [("Vos factures ce mois-ci : 9 sur 40 au 07/01/2028", "Vos factures de l'année : 290 sur 305 au 07/01/2028", 'HT-FACTURES-ANNEE')]),
    (r"N24\\.1-abonnement-au-dela-du-nombre", 'HT',
     [("27 factures sur 20 ce mois-ci : 7 au-delà, 2,10 € HT, sur une facture du 01/12/2027.",
       "251 factures sur les 240 de votre année : 11 au-delà, dont 7 ce mois-ci, 2,10 € HT, sur une facture du 01/12/2027.", 'HT-FACTURES-ANNEE'),
      ("Vos factures ce mois-ci : 27 sur 20 au 30/11/2027", "Vos factures de l'année : 251 sur 240 au 30/11/2027", 'HT-FACTURES-ANNEE')]),
    (r"N24\\.1-abonnement-nombre-de-factures-proche", 'HT',
     [("Vous avez fait 16 factures sur les 20 de votre forfait ce mois-ci.", "Vous avez fait 192 factures sur les 240 de votre année payée.",
       'HT-FACTURES-ANNEE'),
      ("Vos factures ce mois-ci : 16 sur 20 au 24/11/2027", "Vos factures de l'année : 192 sur 240 au 21/09/2027", 'HT-FACTURES-ANNEE'),
      ("état au 24/11/2027", "état au 21/09/2027", 'HT-FACTURES-ANNEE')]),
    (r"N24\\.10-prendre-plus-de-factures-a-l-annee", 'HT',
     [("Vos factures ce mois-ci : 4 sur 20 au 03/12/2027", "Vos factures de l'année : 255 sur 240 au 03/12/2027", 'HT-FACTURES-ANNEE'),
      ("Factures par mois 40 (aujourd'hui 20)", "Factures par mois 50 (aujourd'hui 20)", 'HT-HAUSSE')]),
    (r"N24\\.6-facture-factures-au-dela", 'HT',
     [("Factures au-delà du nombre choisi, novembre 2027", "Factures au-delà du nombre de l'année, novembre 2027", 'HT-FACTURES-ANNEE'),
      ("27 factures pour 20", "251 factures de l'année pour 240, dont 4 facturées en octobre", 'HT-FACTURES-ANNEE')]),
    (r"N24\\.6-facture-hausse-en-cours-d-annee", 'HT',
     [("Factures en plus de 20 à 40 par mois", "Factures en plus de 20 à 50 par mois", 'HT-HAUSSE'),
      ("40,80 € pour un an", "61,20 € pour un an", 'HT-HAUSSE')]),
    (r"EM24\\.13-", 'HT',
     [("E-mail envoyé le 24/11/2027 au propriétaire", "E-mail envoyé le 21/09/2027 au propriétaire", 'HT-FACTURES-ANNEE'),
      ("Objet : 16 factures sur les 20 de votre forfait", "Objet : 192 factures sur les 240 de votre année", 'HT-FACTURES-ANNEE'),
      ("Vos factures ce mois-ci : 16 sur 20 au 24/11/2027.", "Vos factures de l'année : 192 sur 240 au 21/09/2027.", 'HT-FACTURES-ANNEE')]),
    (r"EM24\\.14-", 'HT',
     [("E-mail envoyé le 27/11/2027 au propriétaire", "E-mail envoyé le 26/10/2027 au propriétaire", 'HT-FACTURES-ANNEE'),
      ("Objet : votre première facture au-delà de 20 ce mois-ci", "Objet : votre première facture au-delà des 240 de votre année",
       'HT-FACTURES-ANNEE'),
      ("Vos factures ce mois-ci : 21 sur 20 au 27/11/2027.", "Vos factures de l'année : 241 sur 240 au 26/10/2027.", 'HT-FACTURES-ANNEE'),
      ("sur une facture du 01/12/2027.", "sur une facture du 01/11/2027.", 'HT-FACTURES-ANNEE')]),
# Fiche de l'abonnement de Logistique Rivage vue par l'éditeur : aucun prix''')
rep('''     "abonnements.md l. 78"),
]
''', '''     "abonnements.md l. 78"),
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
]
''')
open(P, 'w', encoding='utf-8').write(s)
print('specs : corrigé')
