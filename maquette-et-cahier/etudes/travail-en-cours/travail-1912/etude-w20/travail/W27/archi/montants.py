"""Montants du lot W27, calculés ligne par ligne (arrondi une fois par ligne, TVA par taux)."""
from decimal import Decimal as D, ROUND_HALF_UP
import json
def r(x): return D(x).quantize(D('0.01'), ROUND_HALF_UP)
def pr(prix, j, n): return r(D(prix) * j / n)
TX = {'20': D('0.20'), '8.5': D('0.085'), '0': D(0)}
def fact(lignes):
    base = {}
    for _, m, t in lignes:
        base[t] = base.get(t, D(0)) + m
    tva = {t: r(b * TX[t]) for t, b in base.items()}
    ht = sum(base.values()); tv = sum(tva.values())
    return {'ht': ht, 'bases': base, 'tva_par_taux': tva, 'tva': tv, 'ttc': ht + tv}
def f(x):
    s = '{:,.2f}'.format(x).replace(',', ' ').replace('.', ',')
    return s
M = {}
# Mobile Express, décembre prévu au 03/12/2027
dec = [('Complète', D(79), '20'), ('MTR', D(20), '20'), ('VIN', D(20), '20'), ('SDE', D(20), '8.5'), ('CAY', D(20), '0'), ('comptes', D(50), '20'), ('factures', D(36), '20')]
cai = [('c PAR', D(20), '20'), ('c MTR', D(20), '20'), ('c VIN', D(20), '20'), ('c SDE', D(20), '8.5'), ('c CAY', D(20), '0')]
M['ME_dec_avant'] = fact(dec); M['ME_dec_apres'] = fact(dec + cai)
# Mobile Express, novembre prévu (pages d'avant la facture 000012)
nov = [('Complète', D(79), '20'), ('MTR', D(20), '20'), ('VIN', D(20), '20'), ('CRS', D(20), '20'), ('SDE', pr(20, 19, 30), '8.5'), ('CAY', pr(20, 29, 30), '0'), ('comptes', D(50), '20'), ('factures', D(36), '20')]
cnov = [('c PAR', D(20), '20'), ('c MTR', D(20), '20'), ('c VIN', D(20), '20'), ('c CRS', D(20), '20'), ('c SDE', pr(20, 19, 30), '8.5'), ('c CAY', pr(20, 29, 30), '0')]
M['ME_nov_prevu_avant'] = fact(nov); M['ME_nov_prevu_apres'] = fact(nov + cnov)
M['ME_000012_avant'] = fact(nov + [('au-delà', D('4.20'), '20')]); M['ME_000012_apres'] = fact(nov + cnov + [('au-delà', D('4.20'), '20')])
octo = [('Complète', D(79), '20'), ('MTR', D(20), '20'), ('VIN', D(20), '20'), ('CRS', D(20), '20'), ('CRS bis', D(20), '20'), ('comptes', D(50), '20'), ('factures', D(36), '20')]
M['ME_000010_avant'] = fact(octo); M['ME_000010_apres'] = fact(octo + [('caisses PAR MTR VIN CRS', D(80), '20')])
M['ME_juin_sept_avant'] = fact([('x', D(196), '20')]); M['ME_juin_sept_apres'] = fact([('x', D(196), '20'), ('caisses', D(80), '20')])
bai = [x for x in dec if x[0] != 'factures'] + [('factures 130', D(26), '20')]
M['ME_baisse_avant'] = fact(bai); M['ME_baisse_apres'] = fact(bai + cai)
pa = [('Complète 84', D(84), '20')] + [x for x in dec if x[0] != 'Complète']
M['ME_prix_annonce_avant'] = fact(pa); M['ME_prix_annonce_apres'] = fact(pa + cai)
def an(l): return [(a, r(m * 12 * D('0.85')), t) for a, m, t in l]
M['ME_annee_avant'] = fact(an(dec)); M['ME_annee_apres'] = fact(an(dec + cai))
M['ME_annee_sans_remise_apres'] = sum(m for _, m, _ in dec + cai) * 12
# Désactivation de la caisse de Vincennes · Château le 03/12/2027 (fin du jour) : 3 jours sur 31
cai_vin3 = [x for x in cai if x[0] != 'c VIN'] + [('c VIN 3/31', pr(20, 3, 31), '20')]
M['ME_dec_apres_desactivation_VIN'] = fact(dec + cai_vin3)
M['ME_mois_apres_desactivation_VIN'] = fact(dec + [x for x in cai if x[0] != 'c VIN'])
M['VIN_3_sur_31'] = pr(20, 3, 31)
# Brasserie du Quai : validée le 06/12/2027, Complète + PQU ; caisses BRA et PQU activées le 06/12/2027
br = [('Complète', pr(79, 26, 31), '20'), ('PQU', pr(20, 26, 31), '20')]
M['BR_1re_facture_sans_caisse'] = fact(br)
M['BR_1re_facture_avec_2_caisses'] = fact(br + [('c BRA', pr(20, 26, 31), '20'), ('c PQU', pr(20, 26, 31), '20')])
M['BR_mois_sans_caisse'] = fact([('x', D(99), '20')]); M['BR_mois_avec_2_caisses'] = fact([('x', D(139), '20')])
M['BR_caisses_decembre'] = pr(20, 26, 31) * 2
# Boulangerie des Quais : invitation acceptée le 06/12/2027 avec deux caisses
bq = [('Étendue', pr(45, 26, 31), '20'), ('VIL', pr(20, 26, 31), '20')]
M['BQ_etendue_1re_avant'] = fact(bq); M['BQ_etendue_1re_apres'] = fact(bq + [('c', pr(20, 26, 31), '20')] * 2)
bqc = [('Complète', pr(79, 26, 31), '20'), ('VIL', pr(20, 26, 31), '20')]
M['BQ_complete_1re_avant'] = fact(bqc); M['BQ_complete_1re_apres'] = fact(bqc + [('c', pr(20, 26, 31), '20')] * 2)
for k, v in [('BQ_etendue_mois_avant', 65), ('BQ_etendue_mois_apres', 105), ('BQ_complete_mois_avant', 99), ('BQ_complete_mois_apres', 139)]:
    M[k] = fact([('x', D(v), '20')])
# Maison Ferrand : caisse de Cave Ferrand · Terreaux activée le 14/12/2027 (18 jours sur 31)
M['CAV_14_au_31'] = pr(20, 18, 31)
M['MF_nov_caisses_TTC'] = r(20 * D('1.2')) + r(20 * D('1.085'))
# Atelier Morel
M['AM_mois_avant'] = fact([('x', D(84), '20')]); M['AM_mois_apres'] = fact([('x', D(84), '20'), ('c', D(20), '20')])
M['AM_13j_avant'] = fact([('Complète', pr(79, 13, 30), '20'), ('compte', pr(5, 13, 30), '20')])
M['AM_13j_apres'] = fact([('Complète', pr(79, 13, 30), '20'), ('compte', pr(5, 13, 30), '20'), ('c ATM', pr(20, 13, 30), '20')])
M['AM_reste_du_avant'] = M['AM_mois_avant']['ttc'] * 2 + M['AM_13j_avant']['ttc']
M['AM_reste_du_apres'] = M['AM_mois_apres']['ttc'] * 2 + M['AM_13j_apres']['ttc']
# Option à l'année
M['caisse_annee_par_mois'] = r(D(20) * D('0.85')); M['caisse_annee'] = r(D(20) * 12 * D('0.85'))
# EI Atelier Royer (formules) : Simple et Complète
M['ROY_simple'] = fact([('x', D(13), '20')]); M['ROY_complete'] = fact([('x', D(79), '20')])
def js(v):
    if isinstance(v, dict):
        return {k: js(x) for k, x in v.items()}
    if isinstance(v, D):
        return f(v)
    return v
out = js(M)
json.dump(out, open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W27/archi/montants.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for k, v in out.items():
    if isinstance(v, dict):
        print(k, 'HT', v['ht'], 'TVA', v['tva'], v['tva_par_taux'], 'bases', v['bases'], 'TTC', v['ttc'])
    else:
        print(k, v)
