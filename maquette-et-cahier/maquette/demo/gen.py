#!/usr/bin/env python3
"""Génère les données comptables fictives de la démo Piliqi (exercice 2027).
Tous les montants sont en centimes (entiers) pour des totaux exacts."""
import json, math, calendar
from collections import defaultdict

def rnd(x):  # arrondi commercial identique à Math.round (valeurs positives)
    return int(math.floor(x + 0.5)) if x >= 0 else -int(math.floor(-x + 0.5))
def C(x): return rnd(x * 100)
def tv(ht, r): return rnd(ht * r / 100.0)
def mend(m, y=2027): return '%04d-%02d-%02d' % (y, m, calendar.monthrange(y, m)[1])
MOIS = ['', 'janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre']

ENT, BANK, PIECES = [], [], []
N = {'e': 0, 'b': 0, 'p': 0}
LETN = defaultdict(int)
def letter(d):
    LETN[d] += 1; n = LETN[d] - 1
    return chr(65 + n // 26) + chr(65 + n % 26)

def L(a, d=0, c=0, **kw):
    o = {'a': a}
    if d: o['d'] = d
    if c: o['c'] = c
    for k, v in kw.items():
        if v is not None: o[k] = v
    return o

def E(d, j, date, p, lib, lines, s='d', **kw):
    lines = [l for l in lines if l.get('d', 0) or l.get('c', 0)]
    td = sum(l.get('d', 0) for l in lines); tc = sum(l.get('c', 0) for l in lines)
    assert td == tc and td > 0, (d, j, date, p, lib, td, tc)
    for l in lines: assert l.get('d', 0) >= 0 and l.get('c', 0) >= 0, (lib, l)
    N['e'] += 1
    e = {'id': 'e%d' % N['e'], 'd': d, 'j': j, 'dt': date, 'p': p, 'lib': lib, 'l': lines, 's': s}
    e.update(kw); ENT.append(e); return e

def B(d, date, lib, m, st='ok', **kw):
    N['b'] += 1
    o = {'id': 'b%d' % N['b'], 'd': d, 'dt': date, 'lib': lib, 'm': m, 'st': st}
    o.update({k: v for k, v in kw.items() if v is not None}); BANK.append(o); return o

def P(**kw):
    N['p'] += 1
    o = {'id': 'pc%d' % N['p']}; o.update(kw); PIECES.append(o); return o

def an_entry(d, items, lib):
    lines = [L(a, d=dd, c=cc) for a, dd, cc in items]
    td = sum(l.get('d', 0) for l in lines); tc = sum(l.get('c', 0) for l in lines)
    bank = tc - td
    assert bank > 0, ('banque AN négative', d, bank)
    lines.append(L('512000', d=bank))
    return E(d, 'AN', '2027-01-01', 'AN', lib, lines, s='an')

def loan(crd, rate, pay, n):
    out = []
    for _ in range(n):
        it = rnd(crd * rate / 1200.0); cap = pay - it; crd -= cap; out.append((it, cap, crd))
    return out

# ---------------------------------------------------------------- paie
RATES = {'pres': (21.5, 40.0), 'am': (22.0, 34.0), 'nc': (22.0, 30.0)}
def bulletin(cat, pas_rate, brut):
    ts, tp = RATES[cat]
    sal = rnd(brut * ts / 100); pat = rnd(brut * tp / 100)
    net_av = brut - sal
    csg_nd = rnd(brut * 0.9825 * 0.029)
    net_imp = net_av + csg_nd
    pas = rnd(net_imp * pas_rate / 100)
    return dict(brut=brut, sal=sal, pat=pat, net_av=net_av, net_imp=net_imp, pas=pas, net=net_av - pas)

def paie_lines(buls):
    Bt = sum(b['brut'] for b in buls); St = sum(b['sal'] for b in buls); Pt = sum(b['pat'] for b in buls)
    PAS = sum(b['pas'] for b in buls); NET = sum(b['net'] for b in buls)
    su = rnd(St * 0.70); sr = St - su; pu = rnd(Pt * 0.78); pr = Pt - pu
    lines = [L('641100', d=Bt), L('645100', d=pu), L('645300', d=pr), L('421000', c=NET),
             L('431000', c=su + pu), L('437100', c=sr + pr), L('442100', c=PAS)]
    return lines, dict(brut=Bt, net=NET, urssaf=su + pu, retraite=sr + pr, pas=PAS, pat=Pt, sal=St)

# ======================================================================
# 0427 SAS ATELIER MOREL
# ======================================================================
D = '0427'
EMP = [
    dict(id='jm', n='J. Morel', poste='Président (assimilé salarié)', cat='pres', brut=C(6000), pas=9.8),
    dict(id='lg', n='L. Garnier', poste="Chef d'atelier · CDI", cat='am', brut=C(3650), pas=5.1),
    dict(id='tb', n='T. Bernard', poste='Menuisier · CDI', cat='nc', brut=C(2750), pas=2.4),
    dict(id='kd', n='K. Diallo', poste='Menuisier · CDI', cat='nc', brut=C(2600), pas=0.0),
    dict(id='mp', n='M. Petit', poste='Menuisière poseuse · CDI', cat='nc', brut=C(2900), pas=3.2),
    dict(id='nf', n='N. Faure', poste='Poseur · CDI', cat='nc', brut=C(2750), pas=1.9),
    dict(id='cr', n='C. Roux', poste='Assistante · CDI 80 %', cat='nc', brut=C(2340), pas=0.0),
]
EXTRA = defaultdict(dict)  # mois -> {emp: montant}
for m, k in [(3, 1), (5, 2), (7, 1), (10, 1), (11, 1)]:
    EXTRA[m]['tb'] = C(150) * k
EXTRA[11]['kd'] = -C(170)
def buls_month(m):
    return [bulletin(e['cat'], e['pas'], e['brut'] + EXTRA[m].get(e['id'], 0)) for e in EMP]

TI = {
    'C0108': 'Agence Lumen', 'C0121': 'Hôtel des Tilleuls', 'C0064': 'SCI Les Marronniers', 'C0139': 'Boulangerie Vasseur',
    'C0143': 'Studio Nord', 'C0146': 'Garage Moderne', 'C0152': 'Cabinet dentaire Roussel', 'C0158': 'Librairie du Parvis',
    'C0164': 'Optique Martin', 'C0167': 'Brasserie du Port', 'C0171': 'Pharmacie des Halles', 'C0175': 'Crèche Les Lutins',
    'F0009': 'SCI Les Charpentiers', 'F0012': 'Cabinet Exemple', 'F0042': 'Scierie Durand', 'F0053': 'Panneaux Rhône Bois',
    'F0061': "Loc'Utilitaires", 'F0066': 'Menuiserie Fabre', 'F0077': 'Quincaillerie Martel', 'F0081': 'Colles & Vernis Pro',
    'F0084': 'Maintenance Machines Bois', 'F0091': 'Bâtir Ouest', 'F0095': 'Énergie Locale', 'F0102': 'Outillage Pro Lyon',
    'F0105': 'Télécom Pro', 'F0110': 'Station du Pont', 'F0113': "Restaurant L'Établi", 'F0120': 'Marketplace Pro',
}

an_entry(D, [
    ('101300', 0, C(20000)), ('106100', 0, C(2000)), ('106800', 0, C(96380)), ('120000', 0, C(58640)),
    ('164000', 0, C(31200)), ('211000', C(85000), 0), ('215400', C(74500), 0), ('281540', 0, C(29616.48)),
    ('218200', C(32000), 0), ('281820', 0, C(19200)), ('218300', C(4400), 0), ('281830', 0, C(2200)),
    ('275000', C(5200), 0), ('310000', C(18420), 0), ('331000', C(6850), 0), ('411000', C(41680), 0),
    ('486000', C(1240), 0), ('401000', 0, C(18940)), ('408100', 0, C(2150)), ('428200', 0, C(14300)),
    ('438200', 0, C(5860)), ('431000', 0, C(9860)), ('437100', 0, C(3420)), ('442100', 0, C(1240)),
    ('444000', 0, C(4210)), ('445510', 0, C(7918)), ('455100', 0, C(15000)),
], "À-nouveaux au 1er janvier 2027 (bilan 2026 approuvé)")
E(D, 'OD', '2027-01-01', 'EXT-2027', "Extourne des écritures d'inventaire 2026",
  [L('408100', d=C(2150)), L('601000', c=C(2150)), L('616000', d=C(1240)), L('486000', c=C(1240))])

SALES = {1: 54200, 2: 61800, 3: 72400, 4: 68900, 5: 74300, 6: 81600, 7: 63200, 8: 28400, 9: 76800, 10: 71500}
SALES_2026 = [58100, 63400, 71900, 70200, 76500, 84300, 66000, 31200, 78400, 79600, 80800, 81600]
assert sum(SALES_2026) == 842000
# factures détaillées encore ouvertes au 31/10 (ou payées en novembre)
OPEN_SALES = [
    # n°, date, tiers, libellé, compte, HT, échéance, réglée le (None = non réglée)
    ('F2027-0176', '2027-09-22', 'C0143', "Comptoir d'accueil", '704000', 2980, '2027-10-22', None),
    ('F2027-0185', '2027-10-08', 'C0146', 'Habillage bois de l’accueil atelier', '704000', 8000, '2027-11-07', '2027-11-08'),
    ('F2027-0186', '2027-10-11', 'C0108', 'Cloisons bois open space', '704000', 13600, '2027-11-10', '2027-11-10'),
    ('F2027-0187', '2027-10-13', 'C0158', 'Rayonnages sur mesure', '701000', 9450, '2027-11-12', '2027-11-15'),
    ('F2027-0188', '2027-10-15', 'C0139', 'Habillage de vitrine', '704000', 1375, '2027-11-14', '2027-11-22'),
    ('F2027-0189', '2027-10-14', 'C0108', 'Mobilier salle de réunion (acompte 50 %)', '701000', 12400, '2027-11-13', '2027-11-12'),
    ('F2027-0190', '2027-10-19', 'C0164', 'Agencement de la boutique', '704000', 14300, '2027-11-18', '2027-11-19'),
    ('F2027-0191', '2027-10-21', 'C0064', 'Portes de caves', '704000', 3510, '2027-11-20', None),
    ('F2027-0192', '2027-10-25', 'C0167', 'Banquettes et tables', '701000', 6015, '2027-11-24', None),
    ('F2027-0193', '2027-10-27', 'C0152', "Étude et plans d'agencement", '706000', 2450, '2027-11-26', None),
    ('F2027-0194', '2027-10-29', 'C0171', 'Relevé de mesures et étude', '706000', 400, '2027-11-28', '2027-11-03'),
]
OPEN_BUY = [
    # n°, date, tiers, libellé, compte, HT, échéance, réglée le
    ('SD-27-1102', '2027-10-06', 'F0042', 'Chêne massif et hêtre', '601000', 3980, '2027-11-05', '2027-11-05'),
    ('PRB-8841', '2027-10-14', 'F0053', 'Panneaux MDF et contreplaqué', '601000', 2260, '2027-11-13', '2027-11-15'),
    ('QM-5510', '2027-10-20', 'F0077', 'Visserie et quincaillerie', '606300', 310, '2027-11-19', '2027-11-19'),
    ('CVP-3255', '2027-10-22', 'F0081', 'Colles et vernis', '602200', 1430, '2027-11-21', '2027-11-05'),
    ('MMB-2210', '2027-10-26', 'F0084', 'Révision de la plaqueuse et de la scie', '615500', 3140, '2027-11-25', '2027-11-12'),
]
INV_LINE = {}   # n° facture -> (entry, index ligne tiers)
def sale_inv(num, date, t, lib, acc, ht, ech, src='piliqi'):
    h = C(ht); t_ = tv(h, 20)
    e = E(D, 'VT', date, num, '%s · %s' % (TI[t], lib),
          [L('411000', d=h + t_, t=t, ech=ech), L(acc, c=h, r=20), L('445710', c=t_, r=20)], src=src)
    INV_LINE[num] = e; return e
def buy_inv(num, date, t, lib, lines_ht, ech, j='AC', tiers_acc='401000', src='pa', immo=False):
    tot = 0; lines = []
    for acc, ht, r in lines_ht:
        h = C(ht); t_ = tv(h, r); tot += h + t_
        lines.append(L(acc, d=h, r=r))
        if t_: lines.append(L('445620' if immo else '445660', d=t_, r=r))
    lines.append(L(tiers_acc, c=tot, t=t, ech=ech))
    e = E(D, j, date, num, '%s · %s' % (TI[t], lib), lines, src=src)
    INV_LINE[num] = e; return e

for row in OPEN_SALES: sale_inv(*row[:7])
for row in OPEN_BUY: buy_inv(row[0], row[1], row[2], row[4] and row[3], [(row[4], row[5], 20)], row[6])

# Charges mensuelles (HT, TVA 20 %) — octobre ajusté pour une TVA déductible de 6 982 €
VAR = {
    '606100': [520, 480, 430, 360, 300, 280, 260, 240, 300, 410],
    '606140': [520, 540, 580, 560, 600, 610, 590, 300, 600, 560],
    '606300': [240, 180, 620, 310, 450, 200, 380, 120, 560, 810],
    '615500': [180, 0, 420, 260, 0, 640, 0, 1380, 210, 0],
    '623000': [0, 380, 0, 0, 420, 0, 0, 0, 350, 0],
    '625100': [60, 90, 110, 80, 140, 95, 60, 0, 120, 70],
    '604000': [0, 1800, 2400, 0, 3100, 2600, 0, 0, 1900, 2600],
}
FIX = {'612200': 640, '613200': 2600, '622600': 890, '626000': 79.99}
SIT = {2: 24000, 3: 31500, 4: 28000, 5: 26500, 6: 22000, 7: 18000, 9: 21500}
L1 = loan(C(31200), 3.1, C(1100), 12)
L2 = loan(C(200000), 3.6, C(1439.61), 9)  # avril -> décembre
IS_AC = C(3470)

def purchases(m):
    p = {}
    if m < 10:
        p['601000'] = SALES[m] * 0.30; p['602200'] = SALES[m] * 0.02
    else:
        p['601000'] = 0; p['602200'] = 0
    for k, v in VAR.items(): p[k] = v[m - 1]
    for k, v in FIX.items(): p[k] = v
    if m == 4: p['622600'] += 2400
    if m == 10:
        others = sum(v for k, v in p.items() if k != '601000')
        p['601000'] = round(34910 - 11120 - others, 2)
    return {k: C(v) for k, v in p.items() if v}

FIXED_PAID_NOW = {'612200', '613200', '622600', '606100', '626000', '606140'}
prev = dict(var_ttc_rest=0, sales_rest=0, social=(C(9860), C(3420), C(1240)), tva=C(7918), sit=None)
bank_hist = {}
tva_hist = {}
for m in range(1, 11):
    me = mend(m)
    # ventes résumées
    S = SALES[m] - (2980 if m == 9 else 0) - (71500 if m == 10 else 0)
    if S:
        h = C(S); a701 = C(round(S * 0.25, -2)); a706 = C(round(S * 0.04, -2)); a704 = h - a701 - a706; t_ = tv(h, 20)
        E(D, 'VT', me, 'VT-%02d' % m, 'Ventes de %s 2027 · récapitulatif (%d factures)' % (MOIS[m], max(4, round(S / 7000))),
          [L('411000', d=h + t_), L('701000', c=a701, r=20), L('704000', c=a704, r=20), L('706000', c=a706, r=20), L('445710', c=t_, r=20)], s='cu')
        ttc = h + t_
    else:
        ttc = 0
    # achats résumés
    p = purchases(m)
    fixed_ttc = 0; var_ttc = 0; lines = []
    for acc, h in sorted(p.items()):
        lines.append(L(acc, d=h, r=20))
    ht_tot = sum(p.values()); ded = tv(ht_tot, 20)
    lines.append(L('445660', d=ded, r=20))
    lines.append(L('401000', c=ht_tot + ded))
    E(D, 'AC', me, 'AC-%02d' % m, 'Achats et frais de %s 2027 · récapitulatif (%d factures)' % (MOIS[m], 14 + m % 5), lines, s='cu')
    for acc, h in p.items():
        if acc in FIXED_PAID_NOW: fixed_ttc += h + tv(h, 20)
    var_all = ht_tot + ded - fixed_ttc
    # situation de travaux
    sit_ttc = 0
    if m in SIT:
        n = sorted(SIT).index(m) + 1
        h = C(SIT[m]); t_ = tv(h, 20); x = letter(D)
        E(D, 'AC', '%s' % mend(m)[:8] + '26', 'BO-SIT%d' % n, 'Bâtir Ouest · construction du nouvel atelier, situation n°%d' % n,
          [L('231300', d=h, r=20), L('445620', d=t_, r=20), L('404000', c=h + t_, t='F0091', ech=mend(m + 1 if m < 12 else 12), x=x)], src='pa')
        sit_ttc = (h + t_, x)
    # paie
    buls = buls_month(m)
    pl, pt = paie_lines(buls)
    E(D, 'PA', me, 'PA-%02d' % m, 'Paie de %s 2027 · %d bulletins' % (MOIS[m], len(buls)), pl)
    # liquidation TVA du mois
    coll = 0; ded_m = 0; immo_m = 0; base = 0
    for e in ENT:
        if e['d'] != D or e['dt'][:7] != '2027-%02d' % m or e.get('liq'): continue
        for l in e['l']:
            if l['a'] == '445710': coll += l.get('c', 0) - l.get('d', 0)
            if l['a'] == '445660': ded_m += l.get('d', 0) - l.get('c', 0)
            if l['a'] == '445620': immo_m += l.get('d', 0) - l.get('c', 0)
            if l['a'][:2] == '70' and 'r' in l: base += l.get('c', 0) - l.get('d', 0)
    net = coll - ded_m - immo_m
    assert net > 0, (m, net)
    E(D, 'OD', me, 'TVA-%02d' % m, 'Liquidation de la TVA de %s 2027 (CA3)' % MOIS[m],
      [L('445710', d=coll), L('445660', c=ded_m), L('445620', c=immo_m), L('445510', c=net)], liq=1)
    tva_hist['2027-%02d' % m] = dict(base=base, coll=coll, ded=ded_m, immo=immo_m, net=net)
    # banque résumée
    inflow = []; outflow = []
    rec = 0
    if m == 1: rec += C(28000)
    if m == 2: rec += C(13680)
    r1 = rnd(ttc * 0.4); rec += r1 + prev['sales_rest']; prev['sales_rest'] = ttc - r1
    if m == 10: rec += prev['sales_rest']; prev['sales_rest'] = 0
    inflow.append(L('411000', c=rec))
    pay = fixed_ttc
    if m == 1: pay += C(18940)
    half = rnd(var_all * 0.5) if m < 10 else var_all
    pay += half + prev['var_ttc_rest']; prev['var_ttc_rest'] = var_all - half
    outflow.append(L('401000', d=pay))
    if prev['sit']:
        outflow.append(L('404000', d=prev['sit'][0], t='F0091', x=prev['sit'][1]))
    prev['sit'] = sit_ttc if sit_ttc else None
    outflow.append(L('421000', d=pt['net']))
    u, r_, s_ = prev['social']
    outflow += [L('431000', d=u), L('437100', d=r_), L('442100', d=s_)]
    prev['social'] = (pt['urssaf'], pt['retraite'], pt['pas'])
    outflow.append(L('445510', d=prev['tva'])); prev['tva'] = net
    if m == 5: outflow.append(L('444000', d=C(4210)))
    if m in (3, 6, 9): outflow.append(L('444000', d=IS_AC))
    it, cap, _ = L1[m - 1]
    loan_int, loan_cap = it, cap
    if m >= 4:
        it2, cap2, _ = L2[m - 4]; loan_int += it2; loan_cap += cap2
    outflow += [L('164000', d=loan_cap), L('661100', d=loan_int)]
    if m == 3: inflow.append(L('164000', c=C(200000)))
    outflow += [L('616000', d=C(412)), L('627000', d=C(30))]
    if m == 10: outflow.append(L('635120', d=C(680)))
    tin = sum(l.get('c', 0) for l in inflow); tout = sum(l.get('d', 0) for l in outflow)
    E(D, 'BQ', me, 'BQ-%02d' % m, 'Banque · opérations de %s 2027 (relevé rapproché)' % MOIS[m],
      [L('512000', d=tin)] + inflow + outflow + [L('512000', c=tout)], s='cu')
    if m == 6:
        E(D, 'OD', '2027-06-24', 'AG-2026', 'Affectation du résultat 2026 (AG du 24/06/2027) : mise en réserve',
          [L('120000', d=C(58640)), L('106800', c=C(58640))])

# ---- solde 31/10 et contrôles
def bal(d, acc, upto='2027-12-31', frm='0000'):
    s = 0
    for e in ENT:
        if e['d'] != d or e['dt'] > upto or e['dt'] < frm: continue
        for l in e['l']:
            if l['a'] == acc: s += l.get('d', 0) - l.get('c', 0)
    return s
def tb(d, upto):
    td = tc = 0
    for e in ENT:
        if e['d'] != d or e['dt'] > upto: continue
        for l in e['l']: td += l.get('d', 0); tc += l.get('c', 0)
    return td, tc
print('--- 0427 au 31/10')
print('banque 512', bal(D, '512000', '2027-10-31') / 100)
print('411', bal(D, '411000', '2027-10-31') / 100, 'attendu', sum(C(r[5]) + tv(C(r[5]), 20) for r in OPEN_SALES) / 100)
print('401', bal(D, '401000', '2027-10-31') / 100, 'attendu', -sum(C(r[5]) + tv(C(r[5]), 20) for r in OPEN_BUY) / 100)
print('404', bal(D, '404000', '2027-10-31') / 100, '421', bal(D, '421000', '2027-10-31'), '445510', bal(D, '445510', '2027-10-31') / 100, '444', bal(D, '444000', '2027-10-31') / 100)
print('TVA oct', tva_hist['2027-10'])
for m in range(1, 11):
    print(' banque fin', MOIS[m], bal(D, '512000', mend(m)) / 100)
oct_social = prev['social']

# lettrage des factures réglées en novembre -> écritures BQ détaillées
STMT_OPEN = bal(D, '512000', '2027-10-31')
def bq(date, lib, lines, bank_lib, amount, st='ok', **kw):
    e = E(D, 'BQ', date, 'REL-11' if date < '2027-12-01' else 'REL-12', lib, lines)
    B(D, date, bank_lib, amount, st, e=e['id'], **kw)
    return e
def letter_pair(num, date, lib, bank_lib):
    inv = INV_LINE[num]; tl = [l for l in inv['l'] if l.get('t')][0]
    x = letter(D); tl['x'] = x
    amt = tl.get('d', 0) or tl.get('c', 0)
    if tl['a'] == '411000':
        lines = [L('512000', d=amt), L('411000', c=amt, t=tl['t'], x=x)]; m_ = amt
    else:
        lines = [L(tl['a'], d=amt, t=tl['t'], x=x), L('512000', c=amt)]; m_ = -amt
    return bq(date, lib, lines, bank_lib, m_)

# ---------------- novembre 2027 : ventes (factures Piliqi, transmises en facture électronique)
NOV_SALES = [
    ('F2027-0201', '2027-11-03', 'C0108', 'Mobilier salle de réunion (solde)', '701000', 12400, '2027-12-03'),
    ('F2027-0202', '2027-11-05', 'C0121', 'Habillage bois de la salle du restaurant, situation n°1 (30 %)', '704000', 9600, '2027-12-05'),
    ('F2027-0203', '2027-11-08', 'C0064', 'Remplacement des portes palières', '704000', 6850, '2027-12-08'),
    ('F2027-0204', '2027-11-12', 'C0139', 'Comptoir de vente sur mesure', '701000', 14200, '2027-12-12'),
    ('F2027-0205', '2027-11-16', 'C0152', "Agencement de la salle d'attente", '704000', 7650, '2027-12-16'),
    ('F2027-0206', '2027-11-19', 'C0171', "Agencement de l'officine, situation n°1", '704000', 11300, '2027-12-19'),
    ('F2027-0207', '2027-11-25', 'C0108', "Rayonnages d'archives", '701000', 5280, '2027-12-25'),
    ('F2027-0208', '2027-11-29', 'C0175', 'Mobilier enfants sur mesure', '701000', 4150, '2027-12-29'),
]
for row in NOV_SALES: sale_inv(*row)
# achats comptabilisés
buy_inv('SD-27-1184', '2027-11-04', 'F0042', 'Chêne massif 27 mm', [('601000', 3120, 20)], '2027-12-04')
buy_inv('LOY-2711', '2027-11-02', 'F0009', 'Loyer de l’atelier, novembre', [('613200', 2600, 20)], '2027-11-02')
buy_inv('CVP-3310', '2027-11-05', 'F0081', 'Colles et vernis', [('602200', 486.50, 20)], '2027-12-05')
buy_inv('BO-SIT8', '2027-11-08', 'F0091', 'Construction du nouvel atelier, situation n°8', [('231300', 18500, 20)], '2027-12-08', tiers_acc='404000', immo=True)
buy_inv('PRB-8907', '2027-11-10', 'F0053', 'Panneaux MDF et stratifiés', [('601000', 4870, 20)], '2027-12-10')
buy_inv('LU-2711', '2027-11-15', 'F0061', 'Crédit-bail du fourgon, novembre', [('612200', 640, 20)], '2027-11-15')
buy_inv('CE-2027-11-0427', '2027-11-18', 'F0012', 'Honoraires de novembre (forfait mensuel)', [('622600', 890, 20)], '2027-11-25')
buy_inv('MF-0412', '2027-11-26', 'F0066', 'Façonnage de panneaux', [('604000', 1050, 20)], '2027-11-29', src='client')
# paie de novembre
buls = buls_month(11); pl, ptn = paie_lines(buls)
E(D, 'PA', '2027-11-30', 'PA-11', 'Paie de novembre 2027 · %d bulletins' % len(buls), pl)
nov_buls = buls

# banque de novembre — opérations rapprochées
letter_pair('F2027-0194', '2027-11-03', 'Règlement Pharmacie des Halles F2027-0194', 'VIR SEPA PHARMACIE DES HALLES F2027-0194')
letter_pair('LOY-2711', '2027-11-02', 'Prélèvement loyer novembre', 'PRLV SEPA SCI LES CHARPENTIERS LOYER NOV')
bq('2027-11-05', 'Assurance flotte et atelier, novembre', [L('616000', d=C(412)), L('512000', c=C(412))], 'PRLV SEPA MUTUELLE DES ARTISANS', -C(412))
letter_pair('SD-27-1102', '2027-11-05', 'Règlement Scierie Durand SD-27-1102', 'VIR SCIERIE DURAND SD-27-1102')
letter_pair('CVP-3255', '2027-11-05', 'Règlement Colles & Vernis Pro CVP-3255', 'VIR COLLES ET VERNIS PRO CVP-3255')
letter_pair('F2027-0185', '2027-11-08', 'Règlement Garage Moderne F2027-0185', 'VIR SEPA GARAGE MODERNE F2027-0185')
letter_pair('F2027-0186', '2027-11-10', 'Règlement Agence Lumen F2027-0186', 'VIR SEPA AGENCE LUMEN F2027-0186')
letter_pair('F2027-0189', '2027-11-12', 'Règlement Agence Lumen F2027-0189', 'VIR SEPA AGENCE LUMEN F2027-0189')
letter_pair('MMB-2210', '2027-11-12', 'Règlement Maintenance Machines Bois', 'VIR MAINTENANCE MACHINES BOIS MMB-2210')
u, r_, s_ = oct_social
bq('2027-11-15', 'Cotisations Urssaf d’octobre (DSN)', [L('431000', d=u), L('512000', c=u)], 'PRLV URSSAF DSN 10/2027', -u)
bq('2027-11-15', 'Retraite complémentaire et prévoyance d’octobre (DSN)', [L('437100', d=r_), L('512000', c=r_)], 'PRLV RETRAITE COMPLEMENTAIRE DSN 10/2027', -r_)
bq('2027-11-15', 'Prélèvement à la source d’octobre (DSN)', [L('442100', d=s_), L('512000', c=s_)], 'PRLV DGFIP PAS 10/2027', -s_)
it, cap, _ = L2[7]
bq('2027-11-15', 'Échéance du prêt « nouvel atelier »', [L('164000', d=cap), L('661100', d=it), L('512000', c=it + cap)], 'ECHEANCE PRET 08745 NOUVEL ATELIER', -(it + cap))
it, cap, _ = L1[10]
bq('2027-11-15', 'Échéance du prêt « matériel »', [L('164000', d=cap), L('661100', d=it), L('512000', c=it + cap)], 'ECHEANCE PRET 06112 MATERIEL', -(it + cap))
letter_pair('LU-2711', '2027-11-15', "Prélèvement Loc'Utilitaires", "PRLV SEPA LOC'UTILITAIRES CREDIT-BAIL")
letter_pair('PRB-8841', '2027-11-15', 'Règlement Panneaux Rhône Bois PRB-8841', 'VIR PANNEAUX RHONE BOIS PRB-8841')
letter_pair('F2027-0187', '2027-11-15', 'Règlement Librairie du Parvis F2027-0187', 'VIR SEPA LIBRAIRIE DU PARVIS')
letter_pair('QM-5510', '2027-11-19', 'Règlement Quincaillerie Martel QM-5510', 'VIR QUINCAILLERIE MARTEL QM-5510')
letter_pair('F2027-0190', '2027-11-19', 'Règlement Optique Martin F2027-0190', 'VIR SEPA OPTIQUE MARTIN F2027-0190')
tva_oct = tva_hist['2027-10']['net']
bq('2027-11-22', 'TVA d’octobre (CA3)', [L('445510', d=tva_oct), L('512000', c=tva_oct)], 'PRLV DGFIP TVA 10/2027', -tva_oct)
letter_pair('F2027-0188', '2027-11-22', 'Règlement Boulangerie Vasseur F2027-0188', 'VIR SEPA BOULANGERIE VASSEUR')
# paiement sans facture comptabilisée -> fournisseur débiteur
bq('2027-11-25', 'Règlement Quincaillerie Martel QM-5631', [L('401000', d=C(223.80), t='F0077'), L('512000', c=C(223.80))], 'VIR QUINCAILLERIE MARTEL QM-5631', -C(223.80))
letter_pair('CE-2027-11-0427', '2027-11-25', 'Prélèvement honoraires Cabinet Exemple', 'PRLV SEPA CABINET EXEMPLE HONORAIRES')
bq('2027-11-29', 'Salaires de novembre (virements)', [L('421000', d=ptn['net']), L('512000', c=ptn['net'])], 'VIR SALAIRES NOVEMBRE 2027 (7 VIREMENTS)', -ptn['net'])
# chèque émis, pas encore débité
inv = INV_LINE['MF-0412']; tl = [l for l in inv['l'] if l.get('t')][0]; x = letter(D); tl['x'] = x
chq = E(D, 'BQ', '2027-11-29', 'CHQ-0004471', 'Chèque n°0004471 · Menuiserie Fabre MF-0412',
        [L('401000', d=C(1260), t='F0066', x=x), L('512000', c=C(1260))])

# lignes bancaires à traiter
PC = {}
pc = P(d=D, src='pa', by='Plateforme agréée', recu='2027-11-03', fn='EL-2027-118843.xml', four='Énergie Locale', t='F0095',
       num='EL-2027-118843', dt='2027-11-03', ech='2027-11-18', l=[{'a': '606100', 'ht': C(312.50), 'r': 20}], ttc=C(375), conf=100,
       st='todo', kind='achat', lib='Électricité de l’atelier, octobre', note='Facture électronique : données structurées, aucune lecture OCR nécessaire.')
PC['ener'] = pc['id']
pc = P(d=D, src='client', by='J. Morel', recu='2027-11-10', fn='facture-martel-QM5631.pdf', four='Quincaillerie Martel', t='F0077',
       num='QM-5631', dt='2027-11-09', ech='2027-12-09', l=[{'a': '606300', 'ht': C(186.50), 'r': 20}], ttc=C(223.80), conf=97,
       st='todo', kind='achat', lib='Lames de scie circulaire Ø 216')
PC['martel'] = pc['id']
pc = P(d=D, src='client', by='C. Roux', recu='2027-11-12', fn='scierie-durand-novembre.pdf', four='Scierie Durand', t='F0042',
       num='SD-27-1184', dt='2027-11-04', ech='2027-12-04', l=[{'a': '601000', 'ht': C(3120), 'r': 20}], ttc=C(3744), conf=99,
       st='todo', kind='achat', lib='Chêne massif 27 mm', dup=INV_LINE['SD-27-1184']['id'])
PC['dup'] = pc['id']
pc = P(d=D, src='mobile', by='J. Morel', recu='2027-11-22', fn='photo-ticket-carburant.jpg', four='Station du Pont', t='F0110',
       num='T-221127-0457', dt='2027-11-21', ech='2027-11-21', l=[{'a': '606140', 'ht': C(105), 'r': 20}], ttc=C(126), conf=88,
       st='todo', kind='achat', lib='Gazole, fourgon atelier', paid='cb')
PC['fuel'] = pc['id']
pc = P(d=D, src='mobile', by='J. Morel', recu='2027-11-23', fn='photo-note-restaurant.jpg', four="Restaurant L'Établi", t='F0113',
       num='NE-2311-118', dt='2027-11-23', ech='2027-11-23', l=[{'a': '625700', 'ht': C(94.55), 'r': 10}], ttc=C(104), conf=91,
       st='todo', kind='achat', lib='Déjeuner avec la Pharmacie des Halles (2 couverts)', paid='cb', cmt='Repas client, chantier de la pharmacie.')
PC['resto'] = pc['id']
pc = P(d=D, src='pa', by='Plateforme agréée', recu='2027-11-24', fn='OPL-77812.xml', four='Outillage Pro Lyon', t='F0102',
       num='OPL-77812', dt='2027-11-24', ech='2027-11-26', l=[{'a': '215400', 'ht': C(6480), 'r': 20}], ttc=C(7776), conf=100,
       st='todo', kind='achat', lib='Plaqueuse de chants automatique', immo={'lib': 'Plaqueuse de chants', 'duree': 7, 'mes': '2027-11-29'}, paid='cb',
       note='Montant supérieur à 500 € HT : proposée en immobilisation (matériel industriel, 7 ans).')
PC['immo'] = pc['id']
pc = P(d=D, src='pa', by='Plateforme agréée', recu='2027-11-28', fn='TP-11-2027-0427.xml', four='Télécom Pro', t='F0105',
       num='TP-11-2027', dt='2027-11-28', ech='2027-11-29', l=[{'a': '626000', 'ht': C(79.99), 'r': 20}], ttc=C(95.99), conf=100,
       st='todo', kind='achat', lib='Forfaits mobiles et box, novembre')
PC['tel'] = pc['id']
pc = P(d=D, src='pa', by='Plateforme agréée', recu='2027-11-30', fn='AV-27-0091.xml', four='Scierie Durand', t='F0042',
       num='AV-27-0091', dt='2027-11-30', ech='2027-12-04', l=[{'a': '601000', 'ht': -C(260), 'r': 20}], ttc=-C(312), conf=100,
       st='todo', kind='avoir', lib='Avoir : planches de chêne retournées (défaut de séchage)')
PC['avoir'] = pc['id']

def todo(date, lib, m, sg): return B(D, date, lib, m, 'todo', sg=sg)
todo('2027-11-18', 'PRLV SEPA ENERGIE LOCALE EL-2027-118843', -C(375), {'k': 'piece', 'pc': PC['ener']})
todo('2027-11-22', 'CB STATION DU PONT 21/11', -C(126), {'k': 'piece', 'pc': PC['fuel']})
todo('2027-11-24', "CB RESTAURANT L'ETABLI 23/11", -C(104), {'k': 'piece', 'pc': PC['resto']})
todo('2027-11-26', 'VIR SEPA PHARMACIE DES HALLES F2027-0206', C(13560), {'k': 'let', 'inv': 'F2027-0206'})
todo('2027-11-26', 'VIR SEPA AGENCE LUMEN F2027-0201', C(14880), {'k': 'let', 'inv': 'F2027-0201'})
todo('2027-11-26', 'CB OUTILLAGE PRO LYON 24/11', -C(7776), {'k': 'piece', 'pc': PC['immo']})
todo('2027-11-26', 'CB MARKETPLACE PRO 25/11', -C(642.50), None)
todo('2027-11-29', 'PRLV SEPA TELECOM PRO TP-11-2027', -C(95.99), {'k': 'piece', 'pc': PC['tel']})
todo('2027-11-30', 'FRAIS TENUE DE COMPTE NOVEMBRE', -C(18), {'k': 'rule', 'a': '627000', 'r': 0, 'lab': 'Frais bancaires (règle habituelle)'})
todo('2027-12-01', 'PRLV SEPA SCI LES CHARPENTIERS LOYER DEC', -C(3120), {'k': 'rule', 'a': '613200', 'r': 20, 'lab': 'Loyer mensuel (bail, quittance de décembre)', 't': 'F0009'})

nov_lines = [b for b in BANK if b['d'] == D and b['dt'] <= '2027-11-30']
stmt_nov = STMT_OPEN + sum(b['m'] for b in nov_lines)
book_nov = bal(D, '512000', '2027-11-30')
todo_nov = sum(b['m'] for b in nov_lines if b['st'] == 'todo')
print('--- 0427 rapprochement 30/11: relevé', stmt_nov / 100, 'compta', book_nov / 100, 'à traiter', todo_nov / 100, 'chèque', 1260,
      'contrôle', (stmt_nov - todo_nov - C(1260) - book_nov))
assert stmt_nov - todo_nov - C(1260) == book_nov
print('TVA nov (comptabilisée)')
coll = sum(l.get('c', 0) for e in ENT if e['d'] == D and e['dt'][:7] == '2027-11' for l in e['l'] if l['a'] == '445710')
ded = sum(l.get('d', 0) for e in ENT if e['d'] == D and e['dt'][:7] == '2027-11' for l in e['l'] if l['a'] == '445660')
imm = sum(l.get('d', 0) for e in ENT if e['d'] == D and e['dt'][:7] == '2027-11' for l in e['l'] if l['a'] == '445620')
print(' collectée', coll / 100, 'déductible', ded / 100, 'immo', imm / 100)
td, tc = tb(D, '2027-12-31'); print('balance', td / 100, tc / 100); assert td == tc
print('F0077', bal(D, '401000') and sum(l.get('d', 0) - l.get('c', 0) for e in ENT if e['d'] == D for l in e['l'] if l.get('t') == 'F0077') / 100)
res = -sum(bal(D, a) for a in set(l['a'] for e in ENT if e['d'] == D for l in e['l']) if a[0] in '67')
print('résultat provisoire 30/11', res / 100, 'CA', -sum(bal(D, a) for a in ('701000', '704000', '706000')) / 100)
NOV_BULS = [dict(e=EMP[i]['id'], **b) for i, b in enumerate(nov_buls)]

# ======================================================================
# 0512 SARL HÔTEL DES TILLEULS (banque non partagée)
# ======================================================================
H = '0512'
TI_H = {
    'C0011': 'Agence Voyages Horizon', 'C0015': 'SAS Novaterm', 'C0019': 'CSE Aerotec',
    'F0004': 'Foncière des Tilleuls', 'F0007': 'Primeurs du Val', 'F0008': 'Boucherie Lenoir', 'F0010': 'Brasserie des Monts',
    'F0013': 'Linge Service Pro', 'F0016': 'Énergie Locale', 'F0018': 'Résa Plus', 'F0020': 'Cabinet Exemple',
    'F0022': 'Droguerie Centrale', 'F0025': 'Télécom Pro', 'F0027': 'Atelier Morel', 'F0030': 'Proxi Distrib',
}
an_entry(H, [
    ('101300', 0, C(50000)), ('106100', 0, C(5000)), ('106800', 0, C(158600)), ('120000', 0, C(64300)),
    ('164000', 0, C(186000)), ('207000', C(240000), 0), ('205000', C(6000), 0), ('280500', 0, C(4000)),
    ('213500', C(260000), 0), ('281350', 0, C(104000)), ('218400', C(120000), 0), ('281840', 0, C(58000)),
    ('275000', C(28500), 0), ('370000', C(9400), 0), ('411000', C(12600), 0), ('486000', C(2100), 0), ('530000', C(1200), 0),
    ('401000', 0, C(24300)), ('428200', 0, C(18600)), ('438200', 0, C(7600)), ('431000', 0, C(12800)), ('437100', 0, C(4300)),
    ('442100', 0, C(1500)), ('444000', 0, C(5200)), ('445510', 0, C(9400)), ('467100', 0, C(5940)), ('455100', 0, C(45000)),
], "À-nouveaux au 1er janvier 2027 (bilan 2026 approuvé)")
CA_H = {1: 52000, 2: 58000, 3: 74000, 4: 96000, 5: 112000, 6: 128000, 7: 146000, 8: 152000, 9: 118000, 10: 92000}
RH = {'706100': 10, '706200': 10, '707100': 10, '707200': 20, '706300': 20}
def split_h(ca):
    heb = round(ca * 0.57, -1); rest = round(ca * 0.33, -1); soft = round(ca * 0.03, -1); alc = round(ca * 0.05, -1)
    return {'706100': heb, '706200': rest, '707100': soft, '707200': alc, '706300': ca - heb - rest - soft - alc}
INV_H = {}
def h_sale(num, date, t, lib, parts, taxe, ech, src='piliqi', j='VT', pay=None, s='d'):
    lines = []; tot = 0; t10 = 0; t20 = 0; b10 = 0; b20 = 0
    for acc, ht in parts.items():
        if not ht: continue
        h = C(ht); lines.append(L(acc, c=h, r=RH[acc]))
        if RH[acc] == 10: b10 += h
        else: b20 += h
    t10 = tv(b10, 10); t20 = tv(b20, 20)
    if t10: lines.append(L('445711', c=t10, r=10))
    if t20: lines.append(L('445712', c=t20, r=20))
    tx = C(taxe)
    if tx: lines.append(L('467100', c=tx))
    tot = b10 + b20 + t10 + t20 + tx
    if pay:
        rest_ = tot
        for acc, share in pay[:-1]:
            v = rnd(tot * share); lines.insert(0, L(acc, d=v)); rest_ -= v
        lines.insert(0, L(pay[-1][0], d=rest_))
    else:
        lines.insert(0, L('411000', d=tot, t=t, ech=ech))
    e = E(H, j, date, num, lib if not t else '%s · %s' % (TI_H[t], lib), lines, src=src, s=s)
    INV_H[num] = e; return e
def h_buy(num, date, t, lib, parts, ech, src='pa', acc_t='401000', immo=False):
    lines = []; tot = 0
    for acc, ht, r in parts:
        h = C(ht); t_ = tv(h, r); tot += h + t_
        lines.append(L(acc, d=h, r=r))
        if t_: lines.append(L('445620' if immo else '445660', d=t_, r=r))
    lines.append(L(acc_t, c=tot, t=t, ech=ech))
    e = E(H, 'AC', date, num, '%s · %s' % (TI_H[t], lib), lines, src=src)
    INV_H[num] = e; return e

H_OPEN_SALES = [
    ('H2027-1031', '2027-10-21', 'C0011', 'Séminaire du 14 au 16/10 (hébergement, repas, salle)', {'706100': 3200, '706200': 1900, '706300': 400}, 79.20, '2027-11-20'),
    ('H2027-1032', '2027-10-29', 'C0015', 'Nuitées des collaborateurs, octobre', {'706100': 3400, '706200': 280}, 52.80, '2027-11-28'),
    ('H2027-1033', '2027-10-29', 'C0019', 'Repas de fin de saison du CSE', {'706200': 2100, '707200': 300}, 0, '2027-11-28'),
]
H_OPEN_BUY = [
    ('PV-10-2027', '2027-10-31', 'F0007', 'Fruits et légumes, octobre', [('601100', 3020, 5.5)], '2027-11-10'),
    ('BM-2027-0988', '2027-10-31', 'F0010', 'Boissons, octobre', [('607100', 1250, 20), ('607200', 420, 5.5)], '2027-11-10'),
    ('LSP-1043', '2027-10-31', 'F0013', 'Blanchisserie du linge, octobre', [('628400', 2480, 20)], '2027-11-30'),
]
for r in H_OPEN_SALES: h_sale(*r)
for r in H_OPEN_BUY: h_buy(*r)
ENER_H = [5200, 5000, 4600, 4100, 3900, 4200, 4700, 4800, 4000, 4300]
ENTR_H = [900, 1200, 1500, 1800, 1400, 1100, 1600, 2100, 1300, 1200]
PEQ_H = [300, 250, 800, 600, 400, 350, 500, 450, 300, 400]
BRUT_H = {1: 33000, 2: 33000, 3: 35000, 4: 37500, 5: 41000, 6: 43000, 7: 45500, 8: 45500, 9: 41000, 10: 36000, 11: 33500}
def paie_h(brut_e):
    b = C(brut_e); sal = rnd(b * 0.22); pat = rnd(b * 0.24); net_av = b - sal
    pas = rnd((net_av + rnd(b * 0.9825 * 0.029)) * 0.018); net = net_av - pas
    su = rnd(sal * 0.70); pu = rnd(pat * 0.78)
    lines = [L('641100', d=b), L('645100', d=pu), L('645300', d=pat - pu), L('421000', c=net), L('431000', c=su + pu),
             L('437100', c=sal - su + pat - pu), L('442100', c=pas)]
    return lines, dict(brut=b, net=net, urssaf=su + pu, retraite=sal - su + pat - pu, pas=pas)
L_H = loan(C(186000), 3.4, C(2350), 12)
IS_H = C(3942)
hp = dict(c411=0, var_rest=0, social=(C(12800), C(4300), C(1500)), tva=C(9400), taxe_q=0)
taxe_month = {}
for m in range(1, 11):
    me = mend(m); sp = split_h(CA_H[m])
    if m == 10:
        for r in H_OPEN_SALES:
            for k, v in r[4].items(): sp[k] -= v
    heb = sp['706100']
    taxe = round(heb * 0.024, 2)
    share411 = 0.14 if m < 10 else 0.0
    e = h_sale('Z-%02d' % m, me, None, 'Ventes de %s 2027 · récapitulatif des Z de caisse et factures' % MOIS[m], sp, taxe, None,
               src='z', pay=[('411000', share411), ('530000', 0.04), ('511500', 1)], s='cu')
    tot = sum(l.get('d', 0) for l in e['l'])
    v411 = sum(l.get('d', 0) for l in e['l'] if l['a'] == '411000'); v530 = sum(l.get('d', 0) for l in e['l'] if l['a'] == '530000')
    v511 = sum(l.get('d', 0) for l in e['l'] if l['a'] == '511500')
    taxe_month[m] = C(taxe) + (sum(C(r[5]) for r in H_OPEN_SALES) if m == 10 else 0)
    # achats
    rest = CA_H[m] * 0.33; alc = CA_H[m] * 0.05; soft = CA_H[m] * 0.03; hebf = CA_H[m] * 0.57
    p = [('601100', round(rest * 0.30), 5.5), ('607100', round(alc * 0.32), 20), ('607200', round(soft * 0.30), 5.5),
         ('628400', round(hebf * 0.053), 20), ('606100', ENER_H[m - 1], 20), ('606800', round(hebf * 0.012), 20),
         ('613200', 9500, 20), ('615500', ENTR_H[m - 1], 20), ('622200', round(hebf * 0.06), 20),
         ('622600', 1250 + (3600 if m == 4 else 0), 20), ('626000', 220, 20), ('623000', 450, 20), ('606300', PEQ_H[m - 1], 20)]
    if m == 10:
        p = [(a, v - (3020 if a == '601100' else 1250 if a == '607100' else 420 if a == '607200' else 2480 if a == '628400' else 0), r) for a, v, r in p]
    lines = []; tot_p = 0; var_p = 0; ded5 = 0; ded20 = 0; b5 = 0; b20 = 0
    for acc, ht, r in p:
        h = C(ht); lines.append(L(acc, d=h, r=r))
        if r == 5.5: b5 += h
        else: b20 += h
    ded5 = tv(b5, 5.5); ded20 = tv(b20, 20)
    lines += [L('445660', d=ded5, r=5.5), L('445660', d=ded20, r=20)]
    tot_p = b5 + b20 + ded5 + ded20
    lines.append(L('401000', c=tot_p))
    E(H, 'AC', me, 'AC-%02d' % m, 'Achats et frais de %s 2027 · récapitulatif (%d factures)' % (MOIS[m], 38 + m % 7), lines, s='cu')
    varp = sum(C(ht) + tv(C(ht), r) for acc, ht, r in p if acc in ('601100', '607100', '607200', '628400', '606800', '615500', '606300'))
    fixp = tot_p - varp
    pl, pt = paie_h(BRUT_H[m])
    E(H, 'PA', me, 'PA-%02d' % m, 'Paie de %s 2027 · journal de paie du prestataire' % MOIS[m], pl)
    coll = 0; ded_m = 0; immo_m = 0
    for e in ENT:
        if e['d'] != H or e['dt'][:7] != '2027-%02d' % m or e.get('liq'): continue
        for l in e['l']:
            if l['a'] in ('445711', '445712'): coll += l.get('c', 0) - l.get('d', 0)
            if l['a'] == '445660': ded_m += l.get('d', 0) - l.get('c', 0)
            if l['a'] == '445620': immo_m += l.get('d', 0) - l.get('c', 0)
    net = coll - ded_m - immo_m; assert net > 0, ('H', m, net)
    c711 = sum(l.get('c', 0) for e in ENT if e['d'] == H and e['dt'][:7] == '2027-%02d' % m for l in e['l'] if l['a'] == '445711')
    E(H, 'OD', me, 'TVA-%02d' % m, 'Liquidation de la TVA de %s 2027 (CA3)' % MOIS[m],
      [L('445711', d=c711), L('445712', d=coll - c711), L('445660', c=ded_m), L('445620', c=immo_m), L('445510', c=net)], liq=1)
    # banque
    inflow = [L('511500', c=v511), L('530000', c=v530)]
    rec411 = hp['c411'] + (C(12600) if m == 1 else 0)
    if m == 10: rec411 += v411
    inflow.append(L('411000', c=rec411)); hp['c411'] = v411 if m < 10 else 0
    outflow = []
    half = rnd(varp * 0.5) if m < 10 else varp
    pay = fixp + half + hp['var_rest'] + (C(24300) if m == 1 else 0); hp['var_rest'] = varp - half
    outflow.append(L('401000', d=pay))
    outflow.append(L('421000', d=pt['net']))
    u, r_, s_ = hp['social']; outflow += [L('431000', d=u), L('437100', d=r_), L('442100', d=s_)]
    hp['social'] = (pt['urssaf'], pt['retraite'], pt['pas'])
    outflow.append(L('445510', d=hp['tva'])); hp['tva'] = net
    if m == 5: outflow.append(L('444000', d=C(5200)))
    if m in (3, 6, 9): outflow.append(L('444000', d=IS_H))
    it, cap, _ = L_H[m - 1]; outflow += [L('164000', d=cap), L('661100', d=it)]
    if m == 1: outflow.append(L('467100', d=C(5940)))
    if m in (4, 7, 10): outflow.append(L('467100', d=sum(taxe_month[k] for k in range(m - 3, m))))
    outflow += [L('616000', d=C(680)), L('627000', d=C(45)), L('627800', d=rnd(v511 * 0.009))]
    tin = sum(l.get('c', 0) for l in inflow); tout = sum(l.get('d', 0) for l in outflow)
    E(H, 'BQ', me, 'BQ-%02d' % m, 'Banque · opérations de %s 2027 (relevé PDF reçu et rapproché)' % MOIS[m],
      [L('512000', d=tin)] + inflow + outflow + [L('512000', c=tout)], s='cu')
    if m == 6:
        E(H, 'OD', '2027-06-28', 'AG-2026', 'Affectation du résultat 2026 (AG du 28/06/2027) : réserves 44 300 €, dividendes 20 000 €',
          [L('120000', d=C(64300)), L('106800', c=C(44300)), L('457000', c=C(20000))])
        E(H, 'BQ', '2027-07-09', 'DIV-2026', 'Versement des dividendes 2026 (net du prélèvement forfaitaire de 31,4 %)',
          [L('457000', d=C(20000)), L('512000', c=C(13720)), L('442500', c=C(6280))])
        E(H, 'BQ', '2027-08-13', 'PFU-2026', 'Versement du prélèvement forfaitaire sur dividendes (2777)',
          [L('442500', d=C(6280)), L('512000', c=C(6280))])
print('--- 0512 au 31/10 : banque', bal(H, '512000', '2027-10-31') / 100, '411', bal(H, '411000', '2027-10-31') / 100,
      '401', bal(H, '401000', '2027-10-31') / 100, '511500', bal(H, '511500', '2027-10-31'), '530', bal(H, '530000', '2027-10-31') / 100,
      '467', bal(H, '467100', '2027-10-31') / 100)
for m in range(1, 11): print(' banque fin', MOIS[m], bal(H, '512000', mend(m)) / 100)
H_STMT_OPEN = bal(H, '512000', '2027-10-31')
h_oct_social = hp['social']; h_oct_tva = hp['tva']
# novembre : Z de caisse (3 comptabilisés, 2 en attente), facture Novaterm, achats
ZT = {'706100': 32900, '706200': 21200, '707100': 1900, '707200': 3300, '706300': 1200}
shares = [0.28, 0.24, 0.22, 0.20]
Zs = []; acc_left = dict(ZT)
for i, sh in enumerate(shares):
    z = {k: round(v * sh, -1) for k, v in ZT.items()}
    for k in z: acc_left[k] -= z[k]
    Zs.append(z)
Zs.append(acc_left)
ZDAYS = [('2027-11-07', '01 au 07/11'), ('2027-11-14', '08 au 14/11'), ('2027-11-21', '15 au 21/11'), ('2027-11-28', '22 au 28/11'), ('2027-11-30', '29 et 30/11')]
Z_INFO = []
for i, z in enumerate(Zs):
    taxe = round(z['706100'] * 0.024, 2)
    ht10 = C(z['706100'] + z['706200'] + z['707100']); ht20 = C(z['707200'] + z['706300'])
    tot = ht10 + ht20 + tv(ht10, 10) + tv(ht20, 20) + C(taxe)
    esp = rnd(tot * 0.04); cb = tot - esp
    Z_INFO.append(dict(n=i + 1, dt=ZDAYS[i][0], per=ZDAYS[i][1], parts={k: C(v) for k, v in z.items()}, taxe=C(taxe), tot=tot, esp=esp, cb=cb))
    if i < 3:
        h_sale('Z-11-%d' % (i + 1), ZDAYS[i][0], None, 'Z de caisse du %s (hébergement, restaurant, bar)' % ZDAYS[i][1], z, taxe, None,
               src='z', pay=[('530000', esp / tot), ('511500', 1)])
h_sale('H2027-1134', '2027-11-30', 'C0015', 'Nuitées des collaborateurs, novembre', {'706100': 3300, '706200': 200}, 49.50, '2027-12-30')
h_buy('LOY-H-2711', '2027-11-01', 'F0004', 'Loyer commercial de novembre', [('613200', 9500, 20)], '2027-11-05')
h_buy('EL-2027-120417', '2027-11-04', 'F0016', 'Électricité et gaz, octobre', [('606100', 4300, 20)], '2027-11-19')
h_buy('RP-2027-10', '2027-11-05', 'F0018', 'Commissions de réservation, octobre', [('622200', 3146, 20)], '2027-11-10')
h_buy('CE-2027-11-0512', '2027-11-18', 'F0020', 'Honoraires de novembre (forfait mensuel)', [('622600', 1250, 20)], '2027-11-25')
h_buy('TP-11-2027-H', '2027-11-20', 'F0025', 'Téléphonie et wifi, novembre', [('626000', 220, 20)], '2027-11-28')
# pièces en attente (hôtel : beaucoup de papier photographié)
HPC = {}
def hp_(key, **kw):
    pc = P(d=H, **kw); HPC[key] = pc['id']; return pc
hp_('z4', src='mobile', by='S. Renaud', recu='2027-11-29', fn='photo-Z-22-28-novembre.jpg', four='Caisse de l’hôtel', t=None, num='Z-11-4',
    dt='2027-11-28', kind='z', z=Z_INFO[3], conf=93, st='todo', lib='Z de caisse du 22 au 28/11')
hp_('z5', src='mobile', by='S. Renaud', recu='2027-12-01', fn='photo-Z-29-30-novembre.jpg', four='Caisse de l’hôtel', t=None, num='Z-11-5',
    dt='2027-11-30', kind='z', z=Z_INFO[4], conf=95, st='todo', lib='Z de caisse du 29 et 30/11')
hp_('morel', src='pa', by='Plateforme agréée', recu='2027-11-05', fn='F2027-0202.xml', four='Atelier Morel', t='F0027', num='F2027-0202',
    dt='2027-11-05', ech='2027-12-05', l=[{'a': '231300', 'ht': C(9600), 'r': 20}], ttc=C(11520), conf=100, st='todo', kind='achat',
    lib='Habillage bois de la salle du restaurant, situation n°1 (30 %)', immo={'lib': 'Habillage bois salle du restaurant (en cours)', 'duree': 10, 'mes': None},
    note='Facture électronique émise par SAS Atelier Morel, également cliente du cabinet : travaux en cours, à immobiliser.')
hp_('prim', src='mobile', by='S. Renaud', recu='2027-12-01', fn='photo-primeurs-du-val.jpg', four='Primeurs du Val', t='F0007', num='PV-11-2027',
    dt='2027-11-30', ech='2027-12-10', l=[{'a': '601100', 'ht': C(2140), 'r': 5.5}], ttc=C(2257.70), conf=84, st='todo', kind='achat', lib='Fruits et légumes, novembre')
hp_('bouch', src='mobile', by='S. Renaud', recu='2027-12-01', fn='photo-boucherie-lenoir.jpg', four='Boucherie Lenoir', t='F0008', num='BL-7781',
    dt='2027-11-26', ech='2027-12-26', l=[{'a': '601100', 'ht': C(2860), 'r': 5.5}], ttc=C(3017.30), conf=79, st='todo', kind='achat',
    lib='Viandes, novembre', note='Lecture OCR à 79 % : le total TTC a été vérifié avec la ligne « Net à payer ».')
hp_('bras', src='client', by='S. Renaud', recu='2027-12-01', fn='brasserie-des-monts-BM-2027-1102.pdf', four='Brasserie des Monts', t='F0010', num='BM-2027-1102',
    dt='2027-11-30', ech='2027-12-10', l=[{'a': '607100', 'ht': C(1180), 'r': 20}, {'a': '607200', 'ht': C(380), 'r': 5.5}], ttc=C(1180 + 236 + 380 + 20.90),
    conf=96, st='todo', kind='achat', lib='Boissons, novembre (deux taux de TVA)')
hp_('linge', src='client', by='S. Renaud', recu='2027-12-01', fn='LSP-1101.pdf', four='Linge Service Pro', t='F0013', num='LSP-1101',
    dt='2027-11-30', ech='2027-12-30', l=[{'a': '628400', 'ht': C(1920), 'r': 20}], ttc=C(2304), conf=98, st='todo', kind='achat', lib='Blanchisserie du linge, novembre')
hp_('drog', src='mobile', by='S. Renaud', recu='2027-11-16', fn='photo-droguerie.jpg', four='Droguerie Centrale', t='F0022', num='DC-55120',
    dt='2027-11-15', ech='2027-11-15', l=[{'a': '606800', 'ht': C(412), 'r': 20}], ttc=C(494.40), conf=90, st='todo', kind='achat',
    lib="Produits d'entretien et d'accueil", paid='cb')
plh, pth = paie_h(BRUT_H[11])
hp_('paie', src='client', by='S. Renaud', recu='2027-11-30', fn='journal-de-paie-novembre-2027.pdf', four='Prestataire de paie', t=None, num='JP-11-2027',
    dt='2027-11-30', kind='paie', lines=plh, tot=pth, conf=99, st='todo', lib='Journal de paie de novembre (14 salariés)')
# lignes bancaires de novembre : masquées tant que la banque n'est pas partagée
def hb(date, lib, m, sg): return B(H, date, lib, m, 'todo', sg=sg, h=1)
hb('2027-11-02', 'VIR AGENCE VOYAGES HORIZON H2027-1031', INV_H['H2027-1031']['l'][0]['d'], {'k': 'let', 'inv': 'H2027-1031'})
hb('2027-11-05', 'PRLV SEPA FONCIERE DES TILLEULS LOYER NOV', -C(11400), {'k': 'let', 'inv': 'LOY-H-2711'})
hb('2027-11-05', 'PRLV ASSURANCE HOTELLERIE MULTIRISQUE', -C(680), {'k': 'rule', 'a': '616000', 'r': 0, 'lab': 'Assurance (échéancier annuel)'})
hb('2027-11-08', 'REMISE CB 01-07/11 (TPE HOTEL ET RESTAURANT)', Z_INFO[0]['cb'], {'k': 'rule', 'a': '511500', 'r': 0, 'lab': 'Remise carte bancaire du Z n°1'})
hb('2027-11-08', 'VIR PRIMEURS DU VAL PV-10-2027', -INV_H['PV-10-2027']['l'][-1]['c'], {'k': 'let', 'inv': 'PV-10-2027'})
hb('2027-11-08', 'VIR BRASSERIE DES MONTS BM-2027-0988', -INV_H['BM-2027-0988']['l'][-1]['c'], {'k': 'let', 'inv': 'BM-2027-0988'})
it, cap, _ = L_H[10]
hb('2027-11-10', 'ECHEANCE PRET RENOVATION CHAMBRES', -(it + cap), {'k': 'loan', 'it': it, 'cap': cap, 'lab': 'Échéance du prêt (capital et intérêts)'})
hb('2027-11-10', 'PRLV RESA PLUS COMMISSIONS OCTOBRE', -INV_H['RP-2027-10']['l'][-1]['c'], {'k': 'let', 'inv': 'RP-2027-10'})
hb('2027-11-12', 'VIR SAS NOVATERM H2027-1032', INV_H['H2027-1032']['l'][0]['d'], {'k': 'let', 'inv': 'H2027-1032'})
u, r_, s_ = h_oct_social
hb('2027-11-15', 'PRLV URSSAF DSN 10/2027', -u, {'k': 'rule', 'a': '431000', 'r': 0, 'lab': 'Cotisations Urssaf d’octobre'})
hb('2027-11-15', 'PRLV RETRAITE COMPLEMENTAIRE DSN 10/2027', -r_, {'k': 'rule', 'a': '437100', 'r': 0, 'lab': 'Retraite complémentaire d’octobre'})
hb('2027-11-15', 'PRLV DGFIP PAS 10/2027', -s_, {'k': 'rule', 'a': '442100', 'r': 0, 'lab': 'Prélèvement à la source d’octobre'})
hb('2027-11-15', 'REMISE CB 08-14/11 (TPE HOTEL ET RESTAURANT)', Z_INFO[1]['cb'], {'k': 'rule', 'a': '511500', 'r': 0, 'lab': 'Remise carte bancaire du Z n°2'})
hb('2027-11-16', 'VERSEMENT ESPECES', Z_INFO[0]['esp'] + Z_INFO[1]['esp'], {'k': 'rule', 'a': '530000', 'r': 0, 'lab': 'Dépôt des espèces des Z n°1 et n°2'})
hb('2027-11-17', 'PRLV DGFIP TVA 10/2027', -h_oct_tva, {'k': 'rule', 'a': '445510', 'r': 0, 'lab': 'TVA d’octobre (CA3 déposée le 16/11)'})
hb('2027-11-19', 'PRLV SEPA ENERGIE LOCALE EL-2027-120417', -INV_H['EL-2027-120417']['l'][-1]['c'], {'k': 'let', 'inv': 'EL-2027-120417'})
hb('2027-11-22', 'REMISE CB 15-21/11 (TPE HOTEL ET RESTAURANT)', Z_INFO[2]['cb'], {'k': 'rule', 'a': '511500', 'r': 0, 'lab': 'Remise carte bancaire du Z n°3'})
hb('2027-11-22', 'VIR CSE AEROTEC H2027-1033', INV_H['H2027-1033']['l'][0]['d'], {'k': 'let', 'inv': 'H2027-1033'})
hb('2027-11-25', 'PRLV SEPA CABINET EXEMPLE HONORAIRES', -INV_H['CE-2027-11-0512']['l'][-1]['c'], {'k': 'let', 'inv': 'CE-2027-11-0512'})
hb('2027-11-26', 'VIR LINGE SERVICE PRO LSP-1043', -INV_H['LSP-1043']['l'][-1]['c'], {'k': 'let', 'inv': 'LSP-1043'})
hb('2027-11-15', 'CB DROGUERIE CENTRALE 15/11', -C(494.40), {'k': 'piece', 'pc': HPC['drog']})
hb('2027-11-27', 'CB PROXI DISTRIB 26/11', -C(286.40), None)
hb('2027-11-28', 'PRLV SEPA TELECOM PRO', -INV_H['TP-11-2027-H']['l'][-1]['c'], {'k': 'let', 'inv': 'TP-11-2027-H'})
hb('2027-11-29', 'REMISE CB 22-28/11 (TPE HOTEL ET RESTAURANT)', Z_INFO[3]['cb'], {'k': 'piece', 'pc': HPC['z4'], 'then': {'k': 'rule', 'a': '511500', 'r': 0, 'lab': 'Remise carte bancaire du Z n°4'}})
hb('2027-11-30', 'VIR SALAIRES NOVEMBRE 2027', -pth['net'], {'k': 'piece', 'pc': HPC['paie'], 'then': {'k': 'rule', 'a': '421000', 'r': 0, 'lab': 'Salaires nets de novembre'}})
hb('2027-11-30', 'COMMISSIONS CB NOVEMBRE', -rnd((Z_INFO[0]['cb'] + Z_INFO[1]['cb'] + Z_INFO[2]['cb'] + Z_INFO[3]['cb']) * 0.009), {'k': 'rule', 'a': '627800', 'r': 0, 'lab': 'Commissions carte bancaire'})
# ======================================================================
# 0388 DR A. K. — BNC, recettes-dépenses (banque masquée tant que la liaison n'est pas acceptée)
# ======================================================================
K = '0388'
CATS = {
    'REC_AM': ('Honoraires · Assurance maladie (tiers payant)', 'rec'), 'REC_AMC': ('Honoraires · complémentaires santé', 'rec'),
    'REC_PAT': ('Honoraires · patients (carte, chèque)', 'rec'), 'URS': ('Cotisations Urssaf personnelles', 'dep'),
    'CARMF': ('Retraite CARMF', 'dep'), 'LOY': ('Loyer et charges du cabinet', 'dep'), 'LOG': ('Logiciel médical et abonnements', 'dep'),
    'TEL': ('Téléphone et internet', 'dep'), 'ASS': ('Assurance responsabilité civile professionnelle', 'dep'),
    'FOUR': ('Fournitures et consommables médicaux', 'dep'), 'PMAT': ('Petit matériel médical', 'dep'), 'FORM': ('Formation et congrès', 'dep'),
    'ORD': ('Cotisations professionnelles (Ordre)', 'dep'), 'DOC': ('Documentation professionnelle', 'dep'), 'BANQ': ('Frais bancaires', 'dep'),
    'CFE': ('Cotisation foncière des entreprises', 'dep'), 'PERS': ('Prélèvements personnels (non déductibles)', 'perso'),
}
AK = {
    'REC_AM': [7420, 7810, 8240, 7690, 7380, 7950, 6120, 4980, 7740, 8130],
    'REC_AMC': [1820, 1910, 2010, 1880, 1790, 1940, 1490, 1210, 1890, 1980],
    'REC_PAT': [2140, 2260, 2390, 2210, 2150, 2300, 1780, 1460, 2240, 2350],
    'URS': [1452] * 10, 'CARMF': [1384] * 10, 'LOY': [950] * 10, 'LOG': [89] * 10, 'TEL': [59.90] * 10, 'ASS': [102] * 10,
    'FOUR': [118, 96, 142, 88, 124, 110, 76, 40, 130, 115], 'PMAT': [0, 0, 349, 0, 0, 0, 0, 0, 189, 0],
    'FORM': [0, 0, 0, 0, 0, 490, 0, 0, 0, 0], 'ORD': [0, 345, 0, 0, 0, 0, 0, 0, 0, 0], 'DOC': [0] * 10, 'BANQ': [12] * 10,
    'PERS': [4500] * 10,
}
NOPS = {'REC_AM': 4, 'REC_AMC': 4, 'REC_PAT': 4}
for m in range(1, 11):
    for cat, arr in AK.items():
        v = arr[m - 1]
        if not v: continue
        sgn = 1 if CATS[cat][1] == 'rec' else -1
        B(K, mend(m), 'Relevé de %s 2027 · %s' % (MOIS[m], CATS[cat][0]), sgn * C(v), 'ok', cat=cat, h=1, s='cu')
NOV_K = [
    ('2027-11-02', 'VIR CPAM REGLEMENT TIERS PAYANT', 1842.50, 'REC_AM'), ('2027-11-03', 'VIR MUTUELLE TIERS PAYANT', 486.30, 'REC_AMC'),
    ('2027-11-05', 'PRLV URSSAF PRATICIENS ET AUXILIAIRES MEDICAUX', -1452, 'URS'), ('2027-11-05', 'PRLV CARMF COTISATIONS', -1384, 'CARMF'),
    ('2027-11-05', 'PRLV LOYER CABINET MEDICAL', -950, 'LOY'), ('2027-11-06', 'REMISE CB TPE CABINET', 552.00, 'REC_PAT'),
    ('2027-11-08', 'PRLV LOGICIEL MEDICAL', -89, 'LOG'), ('2027-11-09', 'VIR CPAM REGLEMENT TIERS PAYANT', 2115.00, 'REC_AM'),
    ('2027-11-10', 'VIR MUTUELLE TIERS PAYANT', 412.40, 'REC_AMC'), ('2027-11-12', 'PRLV ASSURANCE RCP MEDECIN', -102, 'ASS'),
    ('2027-11-13', 'REMISE CB TPE CABINET', 598.50, 'REC_PAT'), ('2027-11-15', 'VIR VERS COMPTE PERSONNEL', -4500, 'PERS'),
    ('2027-11-16', 'VIR CPAM REGLEMENT TIERS PAYANT', 1968.40, 'REC_AM'), ('2027-11-17', 'VIR MUTUELLE TIERS PAYANT', 512.80, 'REC_AMC'),
    ('2027-11-18', 'CB FOURNITURES MEDICALES PRO', -128.40, 'FOUR'), ('2027-11-20', 'REMISE CB TPE CABINET', 571.00, 'REC_PAT'),
    ('2027-11-22', 'PRLV TELEPHONE ET INTERNET', -59.90, 'TEL'), ('2027-11-23', 'VIR CPAM REGLEMENT TIERS PAYANT', 2004.60, 'REC_AM'),
    ('2027-11-24', 'VIR MUTUELLE TIERS PAYANT', 498.20, 'REC_AMC'), ('2027-11-24', 'CB ELECTROMENAGER ET HIFI', -349.00, None),
    ('2027-11-26', 'CB LIBRAIRIE MEDICALE', -64.00, 'DOC'), ('2027-11-27', 'REMISE CB TPE CABINET', 620.00, 'REC_PAT'),
    ('2027-11-30', 'FRAIS BANCAIRES', -12.00, 'BANQ'),
]
for dt_, lib, v, cat in NOV_K:
    if cat: B(K, dt_, lib, C(v), 'ok', cat=cat, h=1, auto=1)
    else: B(K, dt_, lib, C(v), 'todo', h=1)
rk = sum(b['m'] for b in BANK if b['d'] == K and b.get('cat') and CATS[b['cat']][1] == 'rec')
dk = -sum(b['m'] for b in BANK if b['d'] == K and b.get('cat') and CATS[b['cat']][1] == 'dep')
print('--- 0388 recettes', rk / 100, 'dépenses', dk / 100, 'excédent', (rk - dk) / 100)

exec(open('gen_tel.py', encoding='utf-8').read())
exec(open('gen_shops.py', encoding='utf-8').read())

# ---------------------------------------------------------------- export
ACC = {
    '101300': 'Capital souscrit, appelé, versé', '106100': 'Réserve légale', '106800': 'Autres réserves', '120000': "Résultat de l'exercice précédent",
    '164000': 'Emprunts auprès des établissements de crédit', '205000': 'Logiciels', '207000': 'Fonds commercial', '211000': 'Terrains',
    '213500': 'Installations générales, agencements', '215400': 'Matériel industriel', '218200': 'Matériel de transport',
    '218300': 'Matériel de bureau et informatique', '218400': 'Mobilier', '231300': 'Constructions et agencements en cours',
    '275000': 'Dépôts et cautionnements versés', '280500': 'Amortissements des logiciels', '281350': 'Amortissements des agencements',
    '281540': 'Amortissements du matériel industriel', '281820': 'Amortissements du matériel de transport',
    '281830': 'Amortissements du matériel de bureau', '281840': 'Amortissements du mobilier', '310000': 'Stocks de matières premières',
    '331000': 'En-cours de production', '370000': 'Stocks de marchandises', '401000': 'Fournisseurs', '404000': "Fournisseurs d'immobilisations",
    '408100': 'Fournisseurs, factures non parvenues', '411000': 'Clients', '421000': 'Personnel, rémunérations dues',
    '428200': 'Dettes provisionnées pour congés payés', '431000': 'Urssaf', '437100': 'Retraite complémentaire et prévoyance',
    '438200': 'Charges sociales sur congés payés', '442100': 'Prélèvement à la source', '442500': 'Prélèvements sur dividendes',
    '444000': 'État, impôt sur les sociétés', '445510': 'TVA à décaisser', '445620': 'TVA déductible sur immobilisations',
    '445660': 'TVA déductible sur autres biens et services', '445670': 'Crédit de TVA à reporter', '445710': 'TVA collectée (20 %)',
    '445711': 'TVA collectée (10 %)', '445712': 'TVA collectée (20 %)', '455100': 'Associés, comptes courants', '457000': 'Associés, dividendes à payer',
    '467100': 'Taxe de séjour à reverser', '471000': "Compte d'attente", '486000': "Charges constatées d'avance",
    '511500': 'Cartes bancaires à encaisser', '512000': 'Banque', '530000': 'Caisse', '601000': 'Achats de matières premières (bois, panneaux)',
    '601100': 'Achats de denrées alimentaires', '602200': 'Fournitures consommables', '604000': 'Prestations incorporées (façonnage)',
    '606100': 'Énergie (électricité, gaz)', '606140': 'Carburant', '606300': 'Petit équipement et outillage',
    '606800': "Produits d'accueil et d'entretien", '607100': 'Achats de boissons alcoolisées', '607200': 'Achats de boissons sans alcool',
    '612200': 'Crédit-bail mobilier', '613200': 'Loyers immobiliers', '615500': 'Entretien et réparations', '616000': "Primes d'assurance",
    '622200': 'Commissions de réservation', '622600': 'Honoraires', '623000': 'Publicité', '625100': 'Déplacements', '625700': 'Réceptions',
    '626000': 'Télécommunications', '627000': 'Services bancaires', '627800': 'Commissions sur cartes bancaires', '628400': 'Blanchisserie',
    '635110': 'Cotisation foncière des entreprises', '635120': 'Taxe foncière', '641100': 'Salaires', '645100': 'Cotisations Urssaf',
    '645300': 'Cotisations de retraite complémentaire', '661100': 'Intérêts des emprunts', '681120': 'Dotations aux amortissements',
    '695000': 'Impôt sur les sociétés', '701000': 'Ventes de produits finis (mobilier)', '704000': 'Travaux (agencement, pose)',
    '706000': 'Prestations de services (études)', '706100': 'Hébergement', '706200': 'Restauration', '706300': 'Locations de salles',
    '707100': 'Boissons sans alcool', '707200': 'Boissons alcoolisées',
}
ACC.update(ACC_T)
ACC.update(ACC_S)
used = set(l['a'] for e in ENT for l in e['l']) | set(l['a'] for p in PIECES for l in p.get('l', []))
missing = [a for a in used if a not in ACC]
assert not missing, missing
for d_ in (D, H, T, '0641', '0655', '0702'):
    td, tc = tb(d_, '2027-12-31'); assert td == tc, d_
seed = dict(E=ENT, B=BANK, PC=PIECES, ACC=ACC, TI=dict({'0427': TI, '0512': TI_H, '0633': TI_T}, **SH_EXPORT['TI']), CATS=CATS, EMP=EMP, RATES=RATES,
            NOVB=NOV_BULS, TVAH={'0427': tva_hist}, S2026=SALES_2026, STMT=dict({'0427': STMT_OPEN, '0512': H_STMT_OPEN, '0633': T_STMT_OPEN}, **SH_EXPORT['STMT']),
            REG=dict({'0633': IMEI_T}, **SH_EXPORT['REG']), LPX=dict({'0633': LP_T}, **SH_EXPORT['LPX']), TVAP=dict({'0633': TVAQ_T}, **SH_EXPORT['TVAP']),
            PAIEX=dict({'0633': PAIE_T}, **SH_EXPORT['PAIEX']), ETABS=SH_EXPORT['ETABS'], CRED=SH_EXPORT['CRED'], DEPV=SH_EXPORT['DEPV'],
            L1=L1, L2=L2, LH=L_H, ZH=Z_INFO, PAIEH=pth)
json.dump(seed, open('seed.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('entries', len(ENT), 'bank', len(BANK), 'pieces', len(PIECES))
import os; print('seed.json', os.path.getsize('seed.json'))
