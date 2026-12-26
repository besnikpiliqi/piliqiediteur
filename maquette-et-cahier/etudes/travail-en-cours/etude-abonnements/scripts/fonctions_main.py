# Rangements fixés à la main après relecture (faire_fonctions.py --revue) ; lu par faire_fonctions.py.
CAB = ("toutes", "espace du cabinet, dans chaque formule du cabinet (QM165)")
CPL = ("Complète", "le comptable n'est que dans la Complète du client (page, « Votre comptable » ; QM156)")
LIEN = ("Complète", "le lien ou la déclaration ne vaut que dans la Complète du client (QM156, QM164)")
MAIN = {
    'P02-06': LIEN, 'P02-07': LIEN, 'P13-08': LIEN, 'P13-11': LIEN, 'P13-01': LIEN, 'P13-02': LIEN, 'P13-03': LIEN,
    'P02-08': CAB, 'P13-07': CAB, 'P13-09': CAB, 'P16-03': CAB, 'P17-05': CAB, 'P24-05': CAB, 'P26-04': CAB,
    'P05-05': ("toutes", "le grand livre du stock est le stock, pas la comptabilité générale : page, « Acheter et stocker »"),
    'P05-08': ("toutes", "« Achats et dépenses » : les achats dans chaque formule, sa partie « Charges » dans l'Étendue et la Complète (page)"),
    'P10-07': ("Étendue", "la CA3 est dans l'Étendue ; sans comptable, la société la dépose et la note (QM175)"),
    'P10-09': ("Étendue", "l'import des relevés nourrit la « Trésorerie » (Étendue) ; le rapprochement bancaire proposé est dans la Complète (page, « Comptabilité »)"),
    'P10-15': ("Complète", "l'accord du propriétaire porte sur la CA3 préparée par le cabinet (Complète) ; dans l'Étendue, la société dépose elle-même (QM175)"),
    'P11-11': CPL, 'P13-05': CPL, 'P13-06': CPL, 'P14-06': CPL, 'P15-03': CPL, 'P15-05': CPL, 'P15-06': CPL, 'P15-08': CPL, 'P15-09': CPL,
    'P10-12': CPL, 'P10-13': CPL,
    'P22-01': ("aucune", "l'API n'est dans aucune formule (abonnements.md l. 35, gardée)"),
    'P22-02': ("aucune", "l'API n'est dans aucune formule (abonnements.md l. 35, gardée)"),
    'P23-01': ("Complète", "page, « Paiement par lien » (Complète) ; Stripe accepté par l'éditeur le 15/12/2026"),
}
