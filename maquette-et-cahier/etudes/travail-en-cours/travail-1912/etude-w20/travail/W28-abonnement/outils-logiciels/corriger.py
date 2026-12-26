# -*- coding: utf-8 -*-
P='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W28-abonnement/outils-logiciels/rediger.py'
s=open(P,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a))
    s=s.replace(a,b)
# Pennylane Premium
rep("""Premium « 49 € + module comptable » sur le portail "+c('pl_port')+" mais 79 € sur la page tarifs "+c('pl_tar')+" (**contradiction**).",""",
    """Premium « 49 € HT par mois + module comptable » sur le portail "+c('pl_port')+" et 79 € avec le module comptable sur la page tarifs "+c('pl_tar')+" : l'écart peut venir du module (49 € sans, 79 € avec), à confirmer.",""")
rep("""\"Pennylane Premium : 49 € + module comptable (portail) ou 79 € (page tarifs) \"+c('pl_port','pl_tar')+\".\",""",
    """\"Pennylane Premium : 49 € + module comptable (portail) et 79 € avec le module (page tarifs) : pas forcément contradictoire, à confirmer \"+c('pl_port','pl_tar')+\".\",""")
# Henrri
rep("""src('he_tar','https://www.henrri.com/nos-formules/')""",
    """src('he_tar','https://www.henrri.com/nos-formules/')
src('he_home','https://www.henrri.com/','accueil')""")
rep("""\"Le client, s'il prend une formule payante (Pro, Expert, VIP+) \"+c('he_tar')+\".\",""",
    """\"Le client : formule gratuite à 0 €, puis formules payantes à 5 €, 17 € et 39 € HT par mois facturées à l'année (60 €, 204 €, 468 € par an), ou 7 €, 19 € et 49 € au mois ; l'accès expert-comptable figure dans chaque formule \"+c('he_tar')+\". L'accueil les nomme Pro, Expert et VIP+ \"+c('he_home')+\".\",""")
# parrainage Pennylane 30 jours
rep("""; abonnement non résilié après le premier mois ; premiers paiements dans les 30 jours (Pennylane) \"+c('pl_cgpar')""",
    """; abonnement non résilié après le premier mois ; pour le compte pro, paiement par carte dans les 30 jours (Pennylane) \"+c('pl_cgpar')""")
rep("bonus au premier virement reçu (Qonto, grand public)","bonus à l'activation du compte, au premier virement entrant (Qonto, grand public)")
rep("un bonus au premier virement reçu \"+c('qo_com')","un bonus à l'activation du compte (premier virement entrant) \"+c('qo_com')")
rep("""\"Compte Qonto du cabinet offert 1 an \"+c('qo_pro','qo_ec')+\".\",""","""\"Compte Qonto du cabinet offert 1 an \"+c('qo_pro')+\".\",""")
rep('act("Cegid (Loop, Quadra)",[','act("Cegid (Loop)",[')
# En bref 4 et 6
rep("""4. La **commission en argent** existe chez des logiciels de gestion et des banques (Axonaut 15 à 25 % ; Shine, Tide, Freebe, Lightspeed sans taux publié pour les trois derniers et Shine).")""",
    """4. La **commission en argent** existe chez des logiciels de gestion et des banques. Axonaut : 15 à 25 %. Shine, Tide, Freebe et Lightspeed : commission annoncée, taux non publié.")""")
rep("""les règles de déontologie des experts-comptables sur les commissions reçues. Un blog dit que c'est interdit ; **non vérifié** ici.")""",
    """les règles de déontologie des experts-comptables sur les commissions reçues (**non vérifiées** ici).")""")
# SumUp
rep("""\"Programmes généraux de recommandation, d'affiliation et de revente avec « commissions et remises évolutives », montants non publiés \"+c('sum')+\".\",""",
    """\"Programmes généraux, montants non publiés : recommandation (« commissions de parrainage »), affiliation, revente (« de commissions et de remises évolutives ») \"+c('sum')+\".\",""")
# MEG
rep("\"Adhérent CJEC : offre « Full Services » à 215 €","\"Adhérent CJEC : offre « Full Services », qui cite « MEG (licences Premium) gratuit et illimité pendant un an », puis un tarif de 215 €")
# mecanisme 4
rep('("Prix au dossier, avec un prix plus bas pour les petits dossiers","Pennylane, macompta.fr, Sage","8 € / 2 € ; 5 € (9 € avec paie) ; 6 € / 12 €. "',
    '("Prix au dossier (Pennylane baisse le prix pour les SCI et LMNP ; ailleurs le prix change avec la paie ou la formule)","Pennylane, macompta.fr, Sage","8 € (2 € SCI/LMNP) ; 5 € (9 € avec paie) ; 6 € (Starter) ou 12 € (Essentials). "')
open(P,'w',encoding='utf-8').write(s)
