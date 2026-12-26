"""Données des lots W27a à W27i (lues par lots.py)."""
def remplir(g):
    lot, E, D, C, ch, M = g['lot'], g['E'], g['D'], g['C'], g['ch'], g['M']
    R_OPT, R_PROP, R_AFAIRE, R_DESACT, R_SANS, R_FERM, R_ECR, R_INUT, R_JOUR = (g[k] for k in ('R_OPT', 'R_PROP', 'R_AFAIRE', 'R_DESACT', 'R_SANS', 'R_FERM', 'R_ECR', 'R_INUT', 'R_JOUR'))
    ME_DEC, ME_NOV, LIGNES_DEC, LIGNES_NOV = g['ME_DEC'], g['ME_NOV'], g['LIGNES_DEC'], g['LIGNES_NOV']
    import lots_a, lots_b
    lots_a.remplir(g)
    lots_b.remplir(g)
