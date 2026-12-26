"""Recalage a38cd995 : dates de Q73 avant le jour des pages de départ (N25.7 au 04/12/2027, N24.2 avant le 15/12/2027) et consignes
des pages de départ des deux écrans nouveaux de l'avoir (N24.2 avec avoir et reste dû, N25.16 avoir de PILIQI)."""
import sys
O = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/ecrans-vagues/vague-b-outils/'


def fichier(nom, paires):
    s = open(O + nom, encoding='utf-8').read()
    for a, b, *k in paires:
        c = k[0] if k else 1
        if s.count(a) != c:
            sys.exit('%s : %d au lieu de %d : %r' % (nom, s.count(a), c, a[:100]))
        s = s.replace(a, b)
    open(O + nom, 'w', encoding='utf-8').write(s)


fichier('ecrans_vague_b.py', [
    ("remboursée en entier le 14/12/2027", "remboursée en entier le 02/12/2027"),
    ("avoir de PILIQI du 15/12/2027 qui cite", "avoir de PILIQI du 03/12/2027 qui cite"),
    ("remboursé le 14/12/2027, 0,22 €", "remboursé le 02/12/2027, 0,22 €", 2),
])
AVOIR_LISTE = ('''"L'avoir de la commission remboursée s'ajoute à la liste, à part des factures : « Avoir d'une commission remboursée », '''
               '''du 03/12/2027, qui cite la facture des commissions de novembre 2027, −0,22 € TTC, « Déjà remboursé par Stripe », sans '''
               '''rien à payer ni crédit laissé ; sa ligne ouvre son PDF (W30-PDF-AVOIR-COMMISSION ; cas ME-AVOIR-COM ; " + R_COM_AVOIR + '''
               '''" ; abonnements.md l. 50 ; questions.md Q73)."''')
fichier('specs_vague_b.py', [
    ('''    dict(motif=r"N24\\.2-factures-de-piliqi", lot="WBc", famille="Factures de PILIQI : liste", regles=[R_COM_FACTURE, R_LIGNES],''',
     '''    # page de départ de W30-PDF-AVOIR-COMMISSION : la ligne de l'avoir de la commission remboursée (questions.md Q73)
    dict(motif=r"N24\\.2-factures-de-piliqi-avec-factures-avoir-et-reste-du", lot="WBc", famille="Factures de PILIQI : liste",
         regles=[R_COM_FACTURE, R_LIGNES, R_COM_AVOIR], apparaitre=["Commissions de novembre 2027", "Avoir d'une commission remboursée",
                                                                     "Déjà remboursé par Stripe"],
         montants=[("ME-COM-NOV", "ttc"), ("ME-AVOIR-COM", "ttc")],
         change=["Montants de l'abonnement recalculés (cas ME-NOV, ME-OCT, ME-30J, ME-31J).",
                 "La facture des commissions de novembre 2027 s'ajoute à la liste, à part de la facture d'abonnement, déjà payée par ce que "
                 "Stripe a retenu : 12,54 € TTC (cas ME-COM-NOV ; " + R_COM_FACTURE + ").",
                 %s]),
    dict(motif=r"N24\\.2-factures-de-piliqi", lot="WBc", famille="Factures de PILIQI : liste", regles=[R_COM_FACTURE, R_LIGNES],''' % AVOIR_LISTE),
    ('''    dict(motif=r"N25\\.16-|N25\\.21-|N25\\.4-|images-module-25/index", lot="WBh", famille="Fiche et factures d'une société vues par l'éditeur",''',
     '''    # page de départ de W30-AVOIR-A-DEUX : le choix « Avoir d'une commission remboursée » (questions.md Q73)
    dict(motif=r"N25\\.16-avoir-de-piliqi", lot="WBh", famille="Fiche et factures d'une société vues par l'éditeur",
         regles=[R_ADMIN_LECTURE, R_LIGNES, R_COM_PRIX, R_COM_AVOIR, R_ADMIN_DEUX], apparaitre=["Avoir d'une commission remboursée"],
         change=["« Formule propre » devient « Forfait propre », qui peut aussi changer le prix de la commission, 0 € compris ; aucune "
                 "formule nommée.",
                 "Le choix « Avoir d'une commission remboursée » s'ajoute à l'avoir de PILIQI : il ouvre le geste à deux opérateurs, qui "
                 "choisit parmi les remboursements de commissions de la société sans avoir, jamais parmi les entrées de « À traiter » "
                 "(W30-AVOIR-A-DEUX ; " + R_COM_AVOIR + " ; " + R_ADMIN_DEUX + " ; questions.md Q73)."]),
    dict(motif=r"N25\\.16-|N25\\.21-|N25\\.4-|images-module-25/index", lot="WBh", famille="Fiche et factures d'une société vues par l'éditeur",'''),
])
print('ok')
