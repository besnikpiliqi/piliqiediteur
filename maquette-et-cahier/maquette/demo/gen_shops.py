# =====================================================================
# Sociétés boutiques supplémentaires (données fictives, exercice 2027)
#   0641 SAS Mobile Express    : 3 boutiques de téléphonie (neuf, occasion sous le régime de la marge,
#                                pièces, accessoires, réparations, recharges vendues en mandat), CA3 mensuelle
#   0655 SARL Troc Multimédia  : achat-revente d'occasion (consoles, smartphones, ordinateurs) et
#                                dépôt-vente, CA3 trimestrielle, crédit de TVA de départ à vérifier
#   0702 SAS Maison Ferrand    : épicerie fine et cave, Lyon et Fort-de-France (taux DOM 8,5 % et 2,1 %),
#                                ventes vers La Réunion sans TVA, ventes à distance UE (guichet unique OSS)
# Exécuté dans l'espace de noms de gen.py, après gen_tel.py (helpers E, B, P, L, C, tv, rnd, mend...).
# =====================================================================
import random

COLL = {20: '445712', 10: '445711', 5.5: '445715', 2.1: '445716', 8.5: '445717'}
MARGE = {'707400', '707410', '707420'}
OSS = {'707060'}
ACC_S = {
    '445715': 'TVA collectée (5,5 %)', '445716': 'TVA collectée (2,1 %, DOM)', '445717': 'TVA collectée (8,5 %, DOM)',
    '445718': 'TVA due dans d’autres États membres (guichet unique OSS)',
    '467400': 'Opérateurs : recharges encaissées pour leur compte (mandat)', '467500': 'Déposants : sommes à reverser (dépôt-vente)',
    '706700': 'Commissions sur recharges téléphoniques (mandat)', '706800': 'Commissions de dépôt-vente',
    '707410': 'Ventes de consoles et jeux d’occasion (régime de la marge)', '707420': 'Ventes d’ordinateurs et tablettes d’occasion (régime de la marge)',
    '707800': 'Ventes de jeux vidéo et consoles neufs', '607410': 'Achats de consoles et jeux d’occasion (régime de la marge)',
    '607420': 'Achats d’ordinateurs et tablettes d’occasion (régime de la marge)', '607800': 'Achats de jeux vidéo et consoles neufs',
    '707010': 'Ventes d’épicerie fine (5,5 %)', '707020': 'Ventes de vins et spiritueux (20 %)', '706210': 'Dégustation sur place (10 %)',
    '707040': 'Ventes de vins et rhums · Martinique (8,5 %)', '707050': 'Ventes d’épicerie fine · Martinique (2,1 %)',
    '707060': 'Ventes à distance dans l’Union européenne (TVA du pays de l’acheteur, guichet unique OSS)',
    '707090': 'Ventes vers La Réunion (exportation, sans TVA)',
    '607010': 'Achats d’épicerie fine', '607020': 'Achats de vins et spiritueux', '607040': 'Achats de rhums et vins · Martinique',
    '607050': 'Achats d’épicerie · Martinique', '606110': 'Électricité', '606400': 'Fournitures administratives',
    '613500': 'Locations de matériel', '615200': 'Entretien des locaux et de la climatisation', '623400': 'Cadeaux à la clientèle',
    '624200': 'Transports sur ventes', '625600': 'Missions (hébergement)', '625110': 'Voyages et déplacements',
    '651100': 'Abonnements de logiciels',
}
SH = {}
WEEKS = [('2027-11-07', '01 au 07/11'), ('2027-11-14', '08 au 14/11'), ('2027-11-21', '15 au 21/11'), ('2027-11-28', '22 au 28/11'), ('2027-11-30', '29 et 30/11')]
WW = [7, 7, 7, 7, 2]
def week_of(dt):
    dd = int(dt[8:10]); return 0 if dd <= 7 else 1 if dd <= 14 else 2 if dd <= 21 else 3 if dd <= 28 else 4

FIRST = ['Adam', 'Alice', 'Amine', 'Anaïs', 'Arthur', 'Baptiste', 'Clara', 'Daniel', 'Emma', 'Enzo', 'Eva', 'Farid', 'Gabin', 'Hana', 'Ilyes', 'Jade',
         'Jules', 'Kenza', 'Laura', 'Liam', 'Lina', 'Lucie', 'Malik', 'Marius', 'Mia', 'Nina', 'Noé', 'Omar', 'Rose', 'Sami', 'Théo', 'Zoé']
LAST = ['ADAM', 'AUBERT', 'BARRE', 'BENOIT', 'BLANCHARD', 'BOUCHER', 'CARON', 'CLÉMENT', 'COLLET', 'DAVID', 'DUMONT', 'DUPUIS', 'FERNANDES', 'FLEURY',
        'GAILLARD', 'HAMEL', 'JACQUET', 'LACROIX', 'LEROUX', 'MARCHAND', 'MEUNIER', 'MOREAU', 'NOËL', 'OLIVIER', 'PICARD', 'RENARD', 'RIVIÈRE',
        'SCHMITT', 'TESSIER', 'VIDAL']
STREETS = {
    'paris': [('rue Oberkampf', '75011 Paris'), ('rue de la Roquette', '75011 Paris'), ('avenue Parmentier', '75011 Paris'), ('rue de Paris', '93100 Montreuil'),
              ('rue Robespierre', '93100 Montreuil'), ('rue du Midi', '94300 Vincennes'), ('avenue de Paris', '94300 Vincennes'), ('rue de Fontenay', '94300 Vincennes')],
    'nantes': [('rue de la Marne', '44000 Nantes'), ('quai de Versailles', '44000 Nantes'), ('rue Paul-Bellamy', '44000 Nantes'),
               ('boulevard des Poilus', '44300 Nantes'), ('rue de la Ville-en-Bois', '44100 Nantes'), ('avenue de la République', '44600 Saint-Nazaire')],
}
PREF = {'paris': 'Préfecture de police de Paris', 'nantes': 'Préfecture de la Loire-Atlantique'}

class Shop:
    def __init__(s, d, name, ti, etabs, regime, tvaday, seed, city):
        s.d, s.name, s.ti, s.etabs, s.regime, s.tvaday, s.city = d, name, ti, etabs, regime, tvaday, city
        s.rng = random.Random(seed); s.inv = {}; s.pcs = {}; s.tvap = {}; s.items = []; s.lp = []; s.dep = []
        s.cred = 0; s.bin = []; s.bout = []; s.tvapay = {}; s.social = None; s.lpn = 300

    def mg_label(s, g): return dict((m[0], m[1]) for m in s.etabs)[g]

    # ---------------------------------------------------------------- écritures
    def buy(s, num, date, t, lib, parts, ech=None, src='pa', rc=None, acc_t='401000', st='d', immo=False, mg=None, ty=None, by=None, j='AC', val=None, **kw):
        """parts : [(compte, HT €, taux[, part non déductible])] ; rc = 'aic' | 'ue' | 'imp' (autoliquidation)."""
        lines = []; tot = 0; tva_t = 0; ded_t = 0; ht_t = 0
        for p in parts:
            acc, ht, r = p[0], p[1], p[2]; nd = p[3] if len(p) > 3 else 0
            h = C(ht); t_ = tv(h, r) if r else 0; ht_t += h
            if rc and t_:
                dacc = {'aic': '445662', 'ue': '445660', 'imp': '445663'}[rc]; due = {'aic': '445201', 'ue': '445202', 'imp': '445203'}[rc]
                lines += [L(acc, d=h, r=r), L(dacc, d=t_, r=r), L(due, c=t_, r=r, b=h)]; tot += h; tva_t += t_; ded_t += t_
            else:
                ded = rnd(t_ * (1 - nd)) if t_ else 0; non = t_ - ded
                lines.append(L(acc, d=h + non, r=r or None))
                if ded: lines.append(L('445620' if immo else '445660', d=ded, r=r))
                tot += h + t_; tva_t += t_; ded_t += ded
        lines.append(L(acc_t, c=tot, t=t if st == 'd' else None, ech=ech if st == 'd' else None))
        if ty: kw['ch'] = {'ty': ty, 'mg': mg, 'ht': ht_t, 'tva': tva_t, 'ded': ded_t, 'four': s.ti.get(t) if t else None, 'by': by, 'v': val}
        if mg: kw['mg'] = mg
        e = E(s.d, j, date, num, '%s · %s' % (s.ti[t], lib) if t else lib, lines, src=src, s=st, **kw)
        s.inv[num] = e; return e

    def sale(s, num, date, t, lib, parts, ech, src='piliqi', mg=None, st='d'):
        lines = []; base = {}; tot = 0
        for acc, v, r in parts:
            h = C(v); tot += h; lines.append(L(acc, c=h, r=r))
            if r: base[r] = base.get(r, 0) + h
        for r, b in base.items():
            t_ = tv(b, r); tot += t_; lines.append(L(COLL[r], c=t_, r=r))
        lines.insert(0, L('411000', d=tot, t=t if st == 'd' else None, ech=ech if st == 'd' else None))
        kw = {'mg': mg} if mg else {}
        e = E(s.d, 'VT', date, num, '%s · %s' % (s.ti[t], lib) if t else lib, lines, src=src, s=st, **kw)
        s.inv[num] = e; return e

    def zdict(s, g, n, num, dt, per, parts, occ=None, man=0, bon=0, dep=None, oss=0, esp_share=0.08, nb=0):
        """parts : [(compte, HT centimes, taux)] ; occ : [{'acc','ttc','tva','mb','items'}] ; dep : dépôt-vente TTC."""
        ll = []; base = {}
        for a, h, r in parts:
            if not h: continue
            ll.append({'a': a, 'ht': h, 'r': r})
            if r: base[r] = base.get(r, 0) + h
        dv = None
        if dep:
            ch = rnd(dep * 0.30); cht = rnd(ch / 1.2); dv = {'ttc': dep, 'com': cht, 'tva': ch - cht, 'rev': dep - ch}
            ll.append({'a': '706800', 'ht': cht, 'r': 20}); base[20] = base.get(20, 0)
        tx = []
        for r in sorted(base, reverse=True):
            b_ = base[r]; t_ = tv(b_, r) if r else 0
            if dv and r == 20: t_ += dv['tva']; b_ += dv['com']
            tx.append({'r': r, 'b': b_, 't': t_})
        ht = sum(x['ht'] for x in ll); tva = sum(x['t'] for x in tx)
        o_ttc = sum(o['ttc'] for o in occ) if occ else 0
        osst = rnd(oss * 0.2) if oss else 0
        tot = ht + tva + o_ttc + man + (dv['rev'] if dv else 0) + oss + osst
        esp = rnd((tot - bon) * esp_share); cb = tot - bon - esp
        return {'n': n, 'num': num, 'mg': g, 'dt': dt, 'per': per, 'l': ll, 'tx': tx, 'ht': ht, 'tva': tva, 'occ': occ or [], 'man': man, 'bon': bon,
                'dep': dv, 'oss': oss, 'osst': osst, 'esp': esp, 'cb': cb, 'tot': tot, 'nb': nb}

    def zlines(s, z):
        lines = [L('530000', d=z['esp']), L('511500', d=z['cb']), L('467300', d=z['bon'])]
        for x in z['l']:
            lines.append(L(x['a'], c=x['ht'], r=x['r']))
        for x in z['tx']:
            if x['t']: lines.append(L(COLL[x['r']], c=x['t'], r=x['r']))
        mbt = 0; tvt = 0
        for o in z['occ']:
            lines.append(L(o['acc'], c=o['ttc'] - o['tva'])); mbt += o['mb']; tvt += o['tva']
        if tvt: lines.append(L('445713', c=tvt, r=20, mb=mbt))
        if z['man']: lines.append(L('467400', c=z['man']))
        if z['dep']: lines.append(L('467500', c=z['dep']['rev']))
        if z['oss']: lines += [L('707060', c=z['oss']), L('445718', c=z['osst'])]
        return lines

    # ---------------------------------------------------------------- TVA
    def vat_fig(s, months, report=0):
        ms = set('2027-%02d' % m for m in months)
        base = {}; tax = {}; mb = 0; e1 = 0; mar = 0; e3 = 0; bb = {'445201': 0, '445202': 0, '445203': 0}; due = {}; ded = {}
        for e in ENT:
            if e['d'] != s.d or e.get('liq') or e['dt'][:7] not in ms: continue
            for l in e['l']:
                a = l['a']; v = l.get('c', 0) - l.get('d', 0); r = l.get('r')
                if a.startswith('70'):
                    if a in MARGE: mar += v
                    elif a in OSS: e3 += v
                    elif r: base[r] = base.get(r, 0) + v
                    else: e1 += v
                if a == '445713': mb += l.get('mb', 0) if l.get('c') else -l.get('mb', 0)
                if (a.startswith('4457') and a != '445718') or a in bb:
                    due[a] = due.get(a, 0) + v; tax[r] = tax.get(r, 0) + v
                if a in bb:
                    b_ = l.get('b', 0) if l.get('c') else -l.get('b', 0); bb[a] += b_; base[r] = base.get(r, 0) + b_
                if a in ('445660', '445662', '445663', '445620'): ded[a] = ded.get(a, 0) - v
        base[20] = base.get(20, 0) + mb
        L16 = sum(due.values()); L19 = ded.get('445620', 0); L20 = sum(v for a, v in ded.items() if a != '445620'); L23 = L19 + L20 + report
        F = dict(A1=sum(v for r, v in base.items()) - bb['445201'] - bb['445202'] - bb['445203'], A3=bb['445202'], A4=bb['445203'], B2=bb['445201'],
                 E1=e1, E2=mar - mb, E3=e3, mb=mb, base={str(k): v for k, v in base.items()}, tax={str(k): v for k, v in tax.items()},
                 L16=L16, L17=due.get('445201', 0), L19=L19, L20=L20, L22=report, L23=L23, L24=ded.get('445663', 0),
                 L25=max(0, L23 - L16), L27=max(0, L23 - L16), L28=max(0, L16 - L23), due=due, ded=ded)
        F['L32'] = F['L28']
        return F

    def liquidate(s, key, months, date, lib, dep, ech):
        F = s.vat_fig(months, s.cred)
        ll = [L(a, d=v) for a, v in F['due'].items() if v > 0] + [L(a, c=-v) for a, v in F['due'].items() if v < 0]
        ll += [L(a, c=v) for a, v in F['ded'].items() if v > 0] + [L(a, d=-v) for a, v in F['ded'].items() if v < 0]
        if s.cred: ll.append(L('445670', c=s.cred))
        if F['L28']: ll.append(L('445510', c=F['L28']))
        if F['L27']: ll.append(L('445670', d=F['L27']))
        E(s.d, 'OD', date, 'TVA-' + key, lib, ll, liq=1)
        s.cred = F['L27']
        F.update(dep=dep, ech=ech, acc='TVA-%s-%s-%04d' % (s.d, key, 4100 + len(s.tvap) * 13)); s.tvap[key] = F
        return F

    # ---------------------------------------------------------------- paie
    def paie(s, brut_e):
        b = C(brut_e); sal = rnd(b * 0.22); pat = rnd(b * 0.19); net_av = b - sal
        pas = rnd((net_av + rnd(b * 0.9825 * 0.029)) * 0.021); net = net_av - pas
        su = rnd(sal * 0.70); pu = rnd(pat * 0.80)
        lines = [L('641100', d=b), L('645100', d=pu), L('645300', d=pat - pu), L('421000', c=net), L('431000', c=su + pu),
                 L('437100', c=sal - su + pat - pu), L('442100', c=pas)]
        return lines, dict(brut=b, net=net, urssaf=su + pu, retraite=sal - su + pat - pu, pas=pas, sal=sal, pat=pat)

    # ---------------------------------------------------------------- banque
    def recap_bank(s, m, lib):
        tin = sum(v for _, v in s.bin); tout = sum(v for _, v in s.bout)
        lines = [L('512000', d=tin)] + [L(a, c=v) for a, v in s.bin] + [L(a, d=v) for a, v in s.bout] + [L('512000', c=tout)]
        E(s.d, 'BQ', mend(m), 'BQ-%02d' % m, lib, lines, s='cu'); s.bin = []; s.bout = []

    def bq(s, date, lib, lines, bank_lib, amount, **kw):
        e = E(s.d, 'BQ', date, 'REL-11' if date < '2027-12-01' else 'REL-12', lib, lines)
        B(s.d, date, bank_lib, amount, 'ok', e=e['id'], **kw); return e

    def let(s, num, date, lib, bank_lib):
        inv = s.inv[num]; tl = [l for l in inv['l'] if l.get('t')][0]
        x = letter(s.d); tl['x'] = x; amt = tl.get('d', 0) or tl.get('c', 0)
        if tl['a'] == '411000': return s.bq(date, lib, [L('512000', d=amt), L('411000', c=amt, t=tl['t'], x=x)], bank_lib, amt)
        return s.bq(date, lib, [L(tl['a'], d=amt, t=tl['t'], x=x), L('512000', c=amt)], bank_lib, -amt)

    def todo(s, date, bank_lib, m, sg): return B(s.d, date, bank_lib, m, 'todo', sg=sg)

    def pc(s, key, **kw):
        p = P(d=s.d, **kw); s.pcs[key] = p; return p

    # ---------------------------------------------------------------- registres
    def imei(s):
        p = s.rng.choice(TACS) + '%06d' % s.rng.randint(0, 999999); return p + luhn(p)
    def serial(s, pre): return pre + ''.join(s.rng.choice('ABCDEFGHJKLMNPRSTUVWXYZ0123456789') for _ in range(10))
    def person(s):
        civ = s.rng.choice(['M.', 'Mme']); pre = s.rng.choice(FIRST); nom = s.rng.choice(LAST)
        st, cp = s.rng.choice(STREETS[s.city]); nat = s.rng.choice(['Carte nationale d’identité', 'Carte nationale d’identité', 'Passeport', 'Permis de conduire'])
        num = ''.join(s.rng.choice('ABCDEFGHJKLMNPRSTUVWXYZ0123456789') for _ in range(9))
        return {'civ': civ, 'nom': nom, 'pre': pre, 'qual': 'Particulier', 'dom': '%d %s, %s' % (s.rng.randint(2, 98), st, cp),
                'pid': {'nat': nat, 'num': num, 'dt': '20%02d-%02d-%02d' % (s.rng.randint(15, 26), s.rng.randint(1, 12), s.rng.randint(1, 27)), 'aut': PREF[s.city]}}
    def mtva(s, pa, pv):
        mg = pv - pa
        if mg <= 0: return 0, 0
        t_ = rnd(mg / 6.0); return t_, mg - t_


# =====================================================================
# 0641 SAS MOBILE EXPRESS — 3 boutiques de téléphonie, CA3 mensuelle
# =====================================================================
ME = Shop('0641', 'SAS Mobile Express', {
    'C0401': 'Place de marché en ligne', 'C0411': 'SAS Nettoyage Pro Est', 'C0413': 'Opérateur Mobile Exemple', 'C0415': 'Éco-organisme (bonus réparation)',
    'F0401': 'Distrimobile France', 'F0403': 'Accessoires Pro Distribution', 'F0405': 'Mobilteile Großhandel GmbH', 'F0407': 'Reconditionneur Atlantique',
    'F0411': 'SCI Oberkampf', 'F0412': 'Foncière de l’Est', 'F0413': 'SCI du Château', 'F0415': 'Énergie Locale', 'F0417': 'Télécom Pro',
    'F0419': 'Caisse Pro Solutions', 'F0421': 'Assurance Commerce Plus', 'F0320': 'Cabinet Exemple', 'F0423': 'Imprimerie Rapide',
    'F0425': 'Clim Service', 'F0427': 'Station du Canal', 'F0429': 'Restaurant Le Comptoir', 'F0431': 'Hôtel du Parc des Expositions',
    'F0433': 'Fleurs et Coffrets', 'F0435': 'Parking Saint-Ambroise',
}, [('PAR', 'Paris 11e · Oberkampf', 'Paris'), ('MTR', 'Montreuil · Croix-de-Chavaux', 'Montreuil'), ('VIN', 'Vincennes · Château', 'Vincennes')],
    'M', 19, 641, 'paris')
s = ME
an_entry(s.d, [
    ('101300', 0, C(30000)), ('106100', 0, C(3000)), ('106800', 0, C(61500)), ('120000', 0, C(48300)), ('164000', 0, C(60000)),
    ('207000', C(60000), 0), ('213500', C(120000), 0), ('281350', 0, C(48000)), ('215500', C(14000), 0), ('281550', 0, C(6000)),
    ('218300', C(9000), 0), ('281830', 0, C(5400)), ('275000', C(27000), 0), ('370000', C(78000), 0), ('530000', C(1800), 0),
    ('401000', 0, C(24600)), ('428200', 0, C(9800)), ('438200', 0, C(4100)), ('431000', 0, C(7300)), ('437100', 0, C(2500)),
    ('442100', 0, C(600)), ('445510', 0, C(9800)), ('444000', 0, C(3100)), ('455100', 0, C(20000)), ('467300', C(1250), 0),
], "À-nouveaux au 1er janvier 2027 (bilan 2026 approuvé)")
IDX_P = {1: 0.9, 2: 0.82, 3: 0.93, 4: 0.92, 5: 0.96, 6: 1.0, 7: 1.06, 8: 0.97, 9: 1.15, 10: 1.04, 11: 1.1}
SALES_ME = {'PAR': [('707300', 22000), ('707500', 7200), ('707600', 1100), ('706400', 10500), ('706600', 1300)],
            'MTR': [('707300', 16000), ('707500', 5600), ('707600', 900), ('706400', 8200), ('706600', 900)],
            'VIN': [('707300', 13000), ('707500', 4300), ('707600', 700), ('706400', 6100), ('706600', 700)]}
OCC_ME = {'PAR': 11000, 'MTR': 8500, 'VIN': 6500}
MAN_ME = {'PAR': 3200, 'MTR': 2600, 'VIN': 1500}
BON_ME = {'PAR': 9, 'MTR': 7, 'VIN': 5}
LOY_ME = {'PAR': ('F0411', 4200), 'MTR': ('F0412', 2900), 'VIN': ('F0413', 3300)}
ENE_ME = {'PAR': [330, 310, 280, 230, 200, 190, 210, 220, 205, 250, 260], 'MTR': [250, 240, 215, 180, 160, 150, 170, 175, 165, 200, 205],
          'VIN': [220, 210, 190, 160, 140, 135, 150, 155, 145, 175, 180]}
L_ME = loan(C(60000), 3.4, C(1090), 12)
s.social = (C(7300), C(2500), C(600)); bonus_prev = C(1250); op_prev = 0
for m in range(1, 11):
    me = mend(m); k = IDX_P[m]
    s.bout.append(('401000', C(24600) if m == 1 else 0))
    if m == 1: s.bout.append(('445510', C(9800)))
    neuf = acc_ = pie = rep = occ_t = 0; cbt = espt = 0
    for g, lab, _ in s.etabs:
        parts = [(a, C(round(v * k * (0.96 + 0.08 * s.rng.random()), -1)), 20) for a, v in SALES_ME[g]]
        neuf += parts[0][1]; acc_ += parts[1][1]; pie += parts[2][1]; rep += parts[3][1]
        ottc = C(round(OCC_ME[g] * k, -1)); mt = rnd(ottc * 0.30); tm = rnd(mt / 6.0); occ_t += ottc
        man = C(round(MAN_ME[g] * k, -1)); bon = int(round(BON_ME[g] * k)) * 2500
        z = s.zdict(g, 0, 'VT-%02d-%s' % (m, g), me, MOIS[m], parts, [{'acc': '707400', 'ttc': ottc, 'tva': tm, 'mb': mt - tm}], man, bon, esp_share=0.07)
        E(s.d, 'VT', me, z['num'], 'Ventes de %s 2027 · %s · récapitulatif des Z de caisse' % (MOIS[m], lab), s.zlines(z), s='cu', src='z', mg=g)
        rach = C(round(OCC_ME[g] * k * 0.7 * 0.6, -1)); r_esp = rnd(rach * 0.3)
        E(s.d, 'AC', me, 'LP-%02d-%s' % (m, g), 'Rachats de téléphones aux particuliers de %s 2027 · %s · livre de police' % (MOIS[m], lab),
          [L('607400', d=rach), L('512000', c=rach - r_esp), L('530000', c=r_esp)], s='cu', src='piliqi', mg=g)
        cbt += z['cb']; espt += z['esp'] - r_esp
        # recharges vendues au nom de l'opérateur : seule la commission est un chiffre d'affaires
        cttc = rnd(man * 0.05); cht = rnd(cttc / 1.2)
        E(s.d, 'VT', me, 'REC-%02d-%s' % (m, g), 'Opérateur Mobile Exemple · relevé des recharges de %s · %s (commission du mandataire)' % (MOIS[m], lab),
          [L('467400', d=cttc), L('706700', c=cht, r=20), L('445712', c=cttc - cht, r=20)], s='cu', src='af', mg=g)
        s.bout.append(('467400', man - cttc))
        # charges propres à la boutique
        f, lo = LOY_ME[g]
        s.buy('LOY-%02d-%s' % (m, g), '2027-%02d-01' % m, f, 'Loyer de la boutique, %s' % MOIS[m], [('613200', lo, 20)], st='cu', mg=g, ty='loyer', src='pa', val='cabinet')
        s.buy('EL-%02d-%s' % (m, g), '2027-%02d-06' % m, 'F0415', 'Électricité de la boutique', [('606110', ENE_ME[g][m - 1], 20)], st='cu', mg=g, ty='electricite', src='pa', val='cabinet')
        s.buy('CPS-%02d-%s' % (m, g), '2027-%02d-05' % m, 'F0419', 'Caisse certifiée de la boutique, %s' % MOIS[m], [('651100', 69, 20)], st='cu', mg=g, ty='abonnements_logiciels', src='pa', val='cabinet')
    # achats de marchandises (centrale d'achat de la société)
    s.buy('DM-%02d' % m, '2027-%02d-10' % m, 'F0401', 'Téléphones neufs de %s (récapitulatif)' % MOIS[m], [('607300', round(neuf * 0.78 / 100, -1), 20)], st='cu')
    s.buy('APD-%02d' % m, '2027-%02d-12' % m, 'F0403', 'Accessoires de %s' % MOIS[m], [('607600', round(acc_ * 0.45 / 100, -1), 20)], st='cu')
    s.buy('GM-%02d' % m, '2027-%02d-14' % m, 'F0405', 'Pièces détachées de %s (acquisition intracommunautaire)' % MOIS[m],
          [('607500', round((pie * 0.45 + rep * 0.25) / 100, -1), 20)], rc='aic', st='cu', src='client')
    s.buy('RA-%02d' % m, '2027-%02d-16' % m, 'F0407', 'Smartphones reconditionnés de %s (biens d’occasion, sans TVA)' % MOIS[m],
          [('607400', round(occ_t * 0.7 * 0.4 / 100, -1), 0)], st='cu')
    # charges de la société
    s.buy('TP-%02d' % m, '2027-%02d-20' % m, 'F0417', 'Téléphonie et internet des 3 boutiques, %s' % MOIS[m], [('626000', 189, 20)], st='cu', ty='telephone_internet', val='cabinet')
    s.buy('ACP-%02d' % m, '2027-%02d-05' % m, 'F0421', 'Assurance multirisque des boutiques et du stock, %s' % MOIS[m], [('616100', 410, 0)], st='cu', ty='assurances', src='client', val='cabinet')
    s.buy('CE-%02d' % m, '2027-%02d-18' % m, 'F0320', 'Honoraires de %s (forfait mensuel)' % MOIS[m], [('622600', 1100, 20)], st='cu', ty='honoraires', val='cabinet')
    s.buy('IR-%02d' % m, '2027-%02d-22' % m, 'F0423', 'Affiches et flyers des 3 boutiques', [('623000', 350, 20)], st='cu', ty='publicite', val='cabinet')
    s.buy('SC-%02d' % m, '2027-%02d-24' % m, 'F0427', 'Gazole du véhicule utilitaire (transferts entre boutiques)', [('606140', 150, 20)], st='cu', ty='carburant', src='client', val='cabinet')
    if m % 2: s.buy('CS-%02d' % m, '2027-%02d-26' % m, 'F0425', 'Entretien de la climatisation (contrat)', [('615200', 280, 20)], st='cu', ty='entretien_reparations', val='cabinet')
    pur = sum(l.get('c', 0) for e in ENT if e['d'] == s.d and e['dt'][:7] == me[:7] and e['j'] == 'AC' and not e['p'].startswith('LP-') for l in e['l'] if l['a'] == '401000')
    s.bout.append(('401000', pur))
    # commissions de l'opérateur sur les abonnements (autofacturation), payées le mois suivant
    op = C(round(2400 * k, -1)); opt = tv(op, 20)
    E(s.d, 'VT', me, 'AF-OPE-%02d-2027' % m, 'Opérateur Mobile Exemple · commissions sur les abonnements de %s (autofacturation)' % MOIS[m],
      [L('411000', d=op + opt), L('706500', c=op, r=20), L('445712', c=opt, r=20)], s='cu', src='af')
    if m in (2, 5, 9):
        s.sale('ME-2027-%04d' % (300 + m), '2027-%02d-12' % m, 'C0411', 'Flotte de smartphones professionnels', [('707300', 4200, 20), ('707500', 260, 20)], None, st='cu', mg='PAR')
        s.bin.append(('411000', s.inv['ME-2027-%04d' % (300 + m)]['l'][0]['d']))
    pl, pt = s.paie(19500)
    E(s.d, 'PA', me, 'PA-%02d' % m, 'Paie de %s 2027 · journal de paie du prestataire (7 salariés)' % MOIS[m], pl)
    if m == 6:
        E(s.d, 'OD', '2027-06-28', 'AG-2026', 'Affectation du résultat 2026 (décisions des associés du 28/06/2027) : en réserves', [L('120000', d=C(48300)), L('106800', c=C(48300))])
    F = s.liquidate('M%02d' % m, [m], me, 'Liquidation de la TVA de %s 2027 (CA3 mensuelle)' % MOIS[m],
                    '2027-%02d-%02d' % (m + 1, s.tvaday - 3), '2027-%02d-%02d' % (m + 1, s.tvaday))
    s.bin += [('511500', cbt), ('530000', espt), ('467300', bonus_prev)]
    if op_prev: s.bin.append(('411000', op_prev))
    bonus_prev = sum(int(round(BON_ME[g] * k)) * 2500 for g in SALES_ME); op_prev = op + opt if m < 10 else 0
    if m == 10: s.oct_op = op + opt; s.oct_bonus = bonus_prev
    s.bout += [('421000', pt['net']), ('431000', s.social[0]), ('437100', s.social[1]), ('442100', s.social[2])]
    s.social = (pt['urssaf'], pt['retraite'], pt['pas'])
    if m > 1: s.bout.append(('445510', s.tvap['M%02d' % (m - 1)]['L28']))
    if m == 5: s.bout.append(('444000', C(3100)))
    if m in (3, 6, 9): s.bout.append(('444000', C(2850)))
    it, cap, _ = L_ME[m - 1]; s.bout += [('164000', cap), ('661100', it), ('627800', rnd(cbt * 0.006)), ('627000', C(45))]
    s.recap_bank(m, 'Banque · opérations de %s 2027 (compte partagé, rapproché au fil de l’eau)' % MOIS[m])
# AF d'octobre ouverte, détaillée (réglée le 25/11)
for e in ENT:
    if e['d'] == s.d and e['p'] == 'AF-OPE-10-2027':
        e['s'] = 'd'; e['l'][0]['t'] = 'C0413'; e['l'][0]['ech'] = '2027-11-25'; s.inv['AF-OPE-10-2027'] = e
s.buy('DM-2027-10-0412', '2027-10-28', 'F0401', 'Téléphones neufs (réassort des 3 boutiques)', [('607300', 8640, 20), ('607600', 320, 20)], '2027-11-12')
s.sale('ME-2027-0318', '2027-10-20', 'C0411', 'Remplacement de 4 écrans et 2 batteries (flotte)', [('706400', 690, 20)], '2027-11-19', mg='PAR')
SH_OPEN_ME = bal(s.d, '512000', '2027-10-31')
print('--- 0641 au 31/10 : banque', SH_OPEN_ME / 100, 'caisse', bal(s.d, '530000', '2027-10-31') / 100, '445510', bal(s.d, '445510', '2027-10-31') / 100,
      '411', bal(s.d, '411000', '2027-10-31') / 100, '467400', bal(s.d, '467400', '2027-10-31'), '467300', bal(s.d, '467300', '2027-10-31') / 100)
for m in range(1, 11): print(' banque fin', MOIS[m], bal(s.d, '512000', mend(m)) / 100, ' TVA', s.tvap['M%02d' % m]['L28'] / 100, s.tvap['M%02d' % m]['L27'] / 100)
assert bal(s.d, '467400', '2027-10-31') == 0

# ------------------------------------------------ registre des téléphones (IMEI) et livre de police
MODS = [('iPhone 12 · 128 Go', 230, 369), ('iPhone 13 · 128 Go', 290, 449), ('iPhone 11 · 64 Go', 150, 259), ('Galaxy S21 · 128 Go', 170, 289),
        ('Galaxy A54 · 128 Go', 120, 219), ('Pixel 7 · 128 Go', 160, 279), ('iPhone 14 · 128 Go', 380, 559), ('Redmi Note 12 · 128 Go', 70, 149),
        ('iPhone SE (2022) · 64 Go', 120, 219), ('Galaxy S22 · 256 Go', 230, 389), ('iPad 9e génération · 64 Go', 150, 269)]
COLS = ['noir', 'blanc', 'bleu', 'vert', 'graphite', 'violet', 'rouge']
GR = {'A': 'Très bon état', 'B': 'Bon état (rayures légères)', 'C': 'État correct (traces d’usure)'}
def gen_used(s, n_per, start='2027-10-03', lp_mods=MODS, cat='tel', acc='707400', web=False, prefix='Smartphone '):
    out = []
    for g, lab, _ in s.etabs:
        for i in range(n_per):
            mod, pa0, pv0 = s.rng.choice(lp_mods); gr = s.rng.choice('AABBBC')
            pa = C(round(pa0 * (1.08 if gr == 'A' else 1 if gr == 'B' else 0.85), -1)); pv = C(round(pv0 * (1.05 if gr == 'A' else 1 if gr == 'B' else 0.88)) - 0.1)
            day = 3 + (i * 59 // n_per); mon = 10 if day <= 31 else 11; day = day if day <= 31 else day - 31
            dtA = '2027-%02d-%02d' % (mon, min(day, 28 if mon == 11 else 31))
            part = s.rng.random() < 0.62
            o = {'id': '%s%s%02d' % (s.d[-2:], g[0].lower(), i), 'mod': mod + ' · ' + s.rng.choice(COLS), 'gr': gr, 'mg': g, 'cat': cat, 'dtA': dtA, 'pa': pa, 'fr': 0, 'reg': 'marge'}
            if cat in ('tel', 'tab'): o['imei'] = s.imei()
            else: o['sn'] = s.serial('SN')
            if part:
                s.lpn += 1; n = '2027-%03d' % s.lpn; v = s.person(); pay = 'esp' if pa < C(300) and s.rng.random() < 0.4 else 'vir'
                s.lp.append({'n': n, 'dt': dtA, 'h': '%02d:%02d' % (s.rng.randint(10, 18), s.rng.randint(0, 59)), 'obj': prefix + o['mod'],
                             'imei': o.get('imei'), 'sn': o.get('sn'), 'etat': GR[gr], 'prix': pa, 'pay': pay, 'v': v, 'sig': 1, 'chk': 1, 'im': o['id'], 'mg': g})
                o.update(orig='part', ref='LP ' + n, lp=n)
            else:
                o.update(orig='reco', four='Reconditionneur Atlantique', ref='RA-27-%04d' % (900 + i))
            # vente
            dA = int(dtA[8:10]) + (31 if dtA[5:7] == '11' else 0)
            sold = s.rng.random() < 0.72 and dA + 6 <= 60
            if sold:
                dV = min(60, dA + s.rng.randint(5, 22)); dtV = '2027-11-%02d' % (dV - 31) if dV > 31 else '2027-10-%02d' % dV
                if dtV < '2027-11-01': dtV = '2027-11-%02d' % s.rng.randint(1, 6)
                t_, b_ = s.mtva(pa, pv)
                o.update(st='vendu', dtV=dtV, pv=pv, ch='web' if web and s.rng.random() < 0.25 else 'etab', tva=t_, mb=b_)
                o['z'] = 'Z-11-%d-%s' % (week_of(dtV) + 1, g) if o['ch'] == 'etab' else 'PDM-11'
            else:
                o['st'] = 'stock'
            out.append(o)
    return out
s.items = gen_used(s, 12)
s.items[3]['st'] = 'reserve'; s.items[3].pop('dtV', None); s.items[3].pop('pv', None); s.items[3].pop('z', None); s.items[3]['res'] = 'Réservé pour un client jusqu’au 06/12'
for k_ in ('tva', 'mb', 'ch'): s.items[3].pop(k_, None)
for g, lab, _ in s.etabs:  # téléphones neufs suivis par IMEI
    for j in range(3):
        mod = ['iPhone 15 · 128 Go', 'Galaxy S24 · 256 Go', 'Pixel 8 · 128 Go'][j]
        o = {'id': '%sn%s%d' % (s.d[-2:], g[0].lower(), j), 'imei': s.imei(), 'mod': mod + ' · neuf', 'gr': 'Neuf', 'orig': 'neuf', 'four': 'Distrimobile France',
             'ref': 'DM-2027-11-0441', 'dtA': '2027-11-03', 'pa': C([689, 612, 455][j]), 'fr': 0, 'reg': 'normal', 'mg': g, 'cat': 'tel'}
        if j < 2: o.update(st='vendu', dtV='2027-11-%02d' % (9 + 4 * j + (2 if g == 'MTR' else 0)), pv=C([969, 899, 649][j]), ch='etab')
        else: o['st'] = 'stock'
        if o['st'] == 'vendu': o['z'] = 'Z-11-%d-%s' % (week_of(o['dtV']) + 1, g)
        s.items.append(o)
s.items.append({'id': '41old', 'imei': s.imei(), 'mod': 'Galaxy Note 20 · 256 Go · bronze', 'gr': 'B', 'orig': 'reco', 'four': 'Reconditionneur Atlantique',
                'ref': 'RA-27-0611', 'dtA': '2027-06-11', 'pa': C(260), 'fr': 0, 'st': 'stock', 'reg': 'marge', 'mg': 'VIN', 'cat': 'tel'})
assert len(set(o.get('imei') for o in s.items)) == len(s.items)

def november_z(s, sales_tab, k, extra_fn=None, esp_share=0.07, occ_acc_of=lambda o: '707400'):
    """Z hebdomadaires de novembre par établissement : semaines 1 à 3 comptabilisées, 4 et 5 en attente (pièces de caisse)."""
    ZS = {}
    for g, lab, _ in s.etabs:
        MT = {a: C(round(v * k, -1)) for a, v in sales_tab[g]}
        zs = []
        for i in range(5):
            if i == 3: parts = {a: MT[a] - sum(z_['raw'][a] for z_ in zs) - C(round(MT[a] / 100.0 * 2 / 30, -1)) for a in MT}
            elif i == 4: parts = {a: C(round(MT[a] / 100.0 * 2 / 30, -1)) for a in MT}
            else: parts = {a: C(round(MT[a] / 100.0 * WW[i] / 30, -1)) for a in MT}
            num = 'Z-11-%d-%s' % (i + 1, g)
            its = [o for o in s.items if o.get('z') == num and o['reg'] == 'marge']
            occ = {}
            for o in its:
                a = occ_acc_of(o); c_ = occ.setdefault(a, {'acc': a, 'ttc': 0, 'tva': 0, 'mb': 0, 'items': []})
                c_['ttc'] += o['pv']; c_['tva'] += o['tva']; c_['mb'] += o['mb']; c_['items'].append(o['id'])
            neufs = [o for o in s.items if o.get('z') == num and o['reg'] == 'normal']
            ex = extra_fn(g, i) if extra_fn else {}
            rate = ex.pop('rate', None)
            pl = [(a, v, (rate or {}).get(a, 20)) for a, v in parts.items()]
            z_ = s.zdict(g, i + 1, num, WEEKS[i][0], WEEKS[i][1], pl, list(occ.values()), esp_share=esp_share, **ex)
            z_['raw'] = parts; z_['neufs'] = [o['id'] for o in neufs]
            zs.append(z_)
        ZS[g] = zs
    return ZS

def bon_week(g, i): return {'man': C(round(MAN_ME[g] * 1.1 * WW[i] / 30, -1)), 'bon': [3, 3, 2, 2, 1][i] * (2 if g == 'PAR' else 1) * 2500, 'nb': [3, 3, 2, 2, 1][i]}
ZME = november_z(s, SALES_ME, IDX_P[11], bon_week)
for g, zs in ZME.items():
    for z in zs[:3]:
        E(s.d, 'VT', z['dt'], z['num'], 'Z de caisse du %s · %s' % (z['per'], s.mg_label(g)), s.zlines(z), src='z', mg=g)
    for z in zs[3:]:
        s.pc('z%d%s' % (z['n'], g), src='caisse', by='Caisse Pro Solutions', recu='2027-11-29' if z['n'] == 4 else '2027-12-01', fn='Z-%s-%02d-novembre-2027.json' % (g, z['n']),
             four='Caisse · ' + s.mg_label(g), t=None, num=z['num'], dt=z['dt'], kind='zt', z={k_: v for k_, v in z.items() if k_ != 'raw'}, conf=100, st='todo',
             lib='Z de caisse du %s · %s' % (z['per'], s.mg_label(g)), mg=g)
# rachats de novembre au livre de police (écritures individuelles saisies depuis Piliqi)
RACH_ME = {}
for lp in s.lp:
    if lp['dt'] < '2027-11-01': continue
    RACH_ME[lp['n']] = E(s.d, 'AC', lp['dt'], 'LP-' + lp['n'], 'Rachat à un particulier · livre de police n° %s · %s' % (lp['n'], lp['obj']),
                         [L('607400', d=lp['prix']), L('512000' if lp['pay'] == 'vir' else '530000', c=lp['prix'])], src='piliqi', mg=lp['mg'])
# ventes et achats détaillés de novembre
s.sale('ME-2027-0412', '2027-11-08', 'C0411', 'Flotte de 8 smartphones professionnels et coques', [('707300', 5280, 20), ('707500', 240, 20)], '2027-12-08', mg='PAR')
s.buy('DM-2027-11-0441', '2027-11-03', 'F0401', 'Téléphones neufs (18) pour les 3 boutiques', [('607300', 11180, 20), ('607600', 410, 20)], '2027-12-03')
s.buy('APD-2027-11-118', '2027-11-09', 'F0403', 'Coques, protections d’écran et chargeurs', [('607600', 2860, 20)], '2027-12-09')
s.buy('RA-27-1104', '2027-11-11', 'F0407', '12 smartphones reconditionnés (biens d’occasion, facture sans TVA)', [('607400', 3020, 0)], '2027-11-26')
for g, lab, _ in s.etabs:
    f, lo = LOY_ME[g]
    s.buy('LOY-11-%s' % g, '2027-11-01', f, 'Loyer de la boutique, novembre', [('613200', lo, 20)], '2027-11-02', mg=g, ty='loyer', val='cabinet')
    s.buy('EL-11-%s' % g, '2027-11-06', 'F0415', 'Électricité de la boutique, octobre', [('606110', ENE_ME[g][10], 20)], '2027-11-20', mg=g, ty='electricite', val='cabinet')
s.buy('CE-2027-11-0641', '2027-11-18', 'F0320', 'Honoraires de novembre (forfait mensuel)', [('622600', 1100, 20)], '2027-11-25', ty='honoraires', val='cabinet')
s.buy('TP-11-2027-ME', '2027-11-20', 'F0417', 'Téléphonie et internet des 3 boutiques, novembre', [('626000', 189, 20)], '2027-11-28', ty='telephone_internet', val='cabinet')
s.buy('ACP-2027-11-ME', '2027-11-05', 'F0421', 'Assurance multirisque des boutiques et du stock, novembre', [('616100', 410, 0)], '2027-11-05', ty='assurances', src='client', val='cabinet')
pl, pt = s.paie(20400); E(s.d, 'PA', '2027-11-30', 'PA-11', 'Paie de novembre 2027 · journal de paie du prestataire (7 salariés, primes de fin d’année)', pl); s.paie_nov = pt
# pièces en attente (charges et factures déposées par la société ou reçues de la plateforme)
s.pc('dm2', src='pa', by='Plateforme agréée', recu='2027-11-24', fn='DM-2027-11-0488.xml', four='Distrimobile France', t='F0401', num='DM-2027-11-0488', dt='2027-11-24',
     ech='2027-12-24', l=[{'a': '607300', 'ht': C(7340), 'r': 20}, {'a': '607600', 'ht': C(260), 'r': 20}], ttc=C(9120), conf=100, st='todo', kind='achat',
     lib='Téléphones neufs (11) et chargeurs', ty=None)
s.pc('gm', src='client', by='S. Haddad', recu='2027-11-18', fn='Mobilteile-Rechnung-GM-DE-78110.pdf', four='Mobilteile Großhandel GmbH', t='F0405', num='GM-DE-78110',
     dt='2027-11-15', ech='2027-11-29', l=[{'a': '607500', 'ht': C(2140), 'r': 20}, {'a': '607600', 'ht': C(380), 'r': 20}], ttc=C(2520), conf=96, st='todo', kind='achat', rc='aic',
     lib='Écrans, batteries et connecteurs (livraison depuis l’Allemagne)', vat='DE 287 451 903',
     note='Fournisseur établi en Allemagne, facture sans TVA : acquisition intracommunautaire, TVA française autoliquidée (due et déductible du même montant).')
s.pc('repas', src='client', by='L. Fontaine', recu='2027-11-23', fn='ticket-restaurant-le-comptoir.jpg', four='Restaurant Le Comptoir', t='F0429', num='T-88412', dt='2027-11-22',
     ech='2027-11-22', l=[{'a': '625700', 'ht': C(86.36), 'r': 10}], ttc=C(95), conf=88, st='todo', kind='achat', paid='cb', ty='repas_receptions', mg='PAR',
     lib='Déjeuner avec le responsable des achats de SAS Nettoyage Pro Est', note='Repas d’affaires : TVA récupérable si la facture est au nom de la société et le repas lié à l’activité.')
s.pc('hotel', src='client', by='S. Haddad', recu='2027-11-26', fn='facture-hotel-salon-mobile.pdf', four='Hôtel du Parc des Expositions', t='F0431', num='HPE-27-5531', dt='2027-11-25',
     ech='2027-11-25', l=[{'a': '625600', 'ht': C(272.73), 'r': 10}], ttc=C(300), conf=97, st='todo', kind='achat', paid='cb', ty='hebergement', nd='heb',
     lib='2 nuits pendant le salon professionnel de la téléphonie', note='Hébergement du dirigeant ou du personnel : la TVA n’est pas récupérable (art. 206 IV de l’annexe II du CGI), sauf hébergement de clients facturé ensuite.')
s.pc('gazole', src='client', by='H. Perrin', recu='2027-11-27', fn='ticket-station-du-canal.jpg', four='Station du Canal', t='F0427', num='SC-0091877', dt='2027-11-27',
     ech='2027-11-27', l=[{'a': '606140', 'ht': C(70), 'r': 20}], ttc=C(84), conf=91, st='todo', kind='achat', paid='cb', ty='carburant', vu=1, mg='MTR',
     lib='Gazole du véhicule utilitaire', note='Gazole d’un véhicule utilitaire : TVA récupérable à 100 % (80 % pour un véhicule de tourisme).')
s.pc('cadeaux', src='client', by='S. Haddad', recu='2027-11-29', fn='facture-fleurs-et-coffrets.pdf', four='Fleurs et Coffrets', t='F0433', num='FC-2027-1188', dt='2027-11-29',
     ech='2027-11-29', l=[{'a': '623400', 'ht': C(237.50), 'r': 20}], ttc=C(285), conf=95, st='todo', kind='achat', paid='cb', ty='cadeaux', nd='cad',
     lib='3 coffrets de fin d’année pour les clients professionnels (95 € TTC chacun)', note='Cadeaux : TVA récupérable seulement jusqu’à 73 € TTC par objet, par an et par bénéficiaire ; au-delà, elle ne l’est pas.')
s.pc('parking', src='client', by='T. Girard', recu='2027-11-30', fn='photo-ticket-parking.jpg', four=None, t=None, num=None, dt='2027-11-30', ech=None, l=[], ttc=None, conf=0,
     st='todo', kind='achat', sc=1, ty=None, mg='VIN', lib='Photo d’un ticket (déposée sans les chiffres)')
s.pc('perso', src='client', by='T. Girard', recu='2027-11-24', fn='facture-casque-audio.pdf', four='Boutique en ligne', t=None, num='BL-77120', dt='2027-11-23', ech='2027-11-23',
     l=[{'a': '606300', 'ht': C(108.25), 'r': 20}], ttc=C(129.90), conf=93, st='renv', kind='achat', paid='cb', ty='fournitures', mg='VIN',
     lib='Casque audio', renv={'par': 'Paul R.', 'dt': '2027-11-29', 'motif': 'La facture est au nom d’un particulier et non de SAS Mobile Express : demandez au vendeur une facture au nom de la société (avec son numéro SIREN), puis déposez-la ici. Sans elle, la TVA ne peut pas être récupérée.'})
# banque de novembre
s.let('LOY-11-PAR', '2027-11-02', 'Prélèvement loyer Paris 11e', 'PRLV SEPA SCI OBERKAMPF LOYER NOV')
s.let('LOY-11-MTR', '2027-11-02', 'Prélèvement loyer Montreuil', 'PRLV SEPA FONCIERE DE L EST LOYER NOV')
s.let('LOY-11-VIN', '2027-11-02', 'Prélèvement loyer Vincennes', 'PRLV SEPA SCI DU CHATEAU LOYER NOV')
s.let('ACP-2027-11-ME', '2027-11-05', 'Prélèvement assurance multirisque', 'PRLV SEPA ASSURANCE COMMERCE PLUS')
for g, zs in ZME.items():
    for i, z in enumerate(zs[:3]):
        s.bq('2027-11-%02d' % (8 + 7 * i), 'Remise carte bancaire du Z n°%d · %s' % (i + 1, s.mg_label(g)), [L('512000', d=z['cb']), L('511500', c=z['cb'])],
             'REMISE CB SEMAINE %d TPE %s' % (i + 1, g), z['cb'])
it, cap, _ = L_ME[10]
s.bq('2027-11-10', 'Échéance du prêt « agencement des boutiques »', [L('164000', d=cap), L('661100', d=it), L('512000', c=it + cap)], 'ECHEANCE PRET 88412 AGENCEMENT', -(it + cap))
s.let('DM-2027-10-0412', '2027-11-12', 'Règlement Distrimobile DM-2027-10-0412', 'VIR SEPA DISTRIMOBILE FRANCE DM-2027-10-0412')
u, r_, s_ = s.social
s.bq('2027-11-15', 'Cotisations Urssaf d’octobre (DSN)', [L('431000', d=u), L('512000', c=u)], 'PRLV URSSAF DSN 10/2027', -u)
s.bq('2027-11-15', 'Retraite complémentaire et prévoyance d’octobre (DSN)', [L('437100', d=r_), L('512000', c=r_)], 'PRLV RETRAITE COMPLEMENTAIRE DSN 10/2027', -r_)
s.bq('2027-11-15', 'Prélèvement à la source d’octobre (DSN)', [L('442100', d=s_), L('512000', c=s_)], 'PRLV DGFIP PAS 10/2027', -s_)
for g, zs in ZME.items():
    cash = sum(lp['prix'] for lp in s.lp if lp['mg'] == g and lp['pay'] == 'esp' and '2027-11-01' <= lp['dt'] <= '2027-11-14')
    dep = zs[0]['esp'] + zs[1]['esp'] - cash; assert dep > 0
    s.bq('2027-11-16', 'Dépôt des espèces des Z n°1 et n°2 · %s (moins les rachats payés en espèces)' % s.mg_label(g), [L('512000', d=dep), L('530000', c=dep)], 'VERSEMENT ESPECES %s' % g, dep)
t10 = s.tvap['M10']['L28']
s.bq('2027-11-19', 'TVA d’octobre 2027 (CA3 déposée le 16/11)', [L('445510', d=t10), L('512000', c=t10)], 'PRLV DGFIP TVA 10/2027', -t10)
s.let('ME-2027-0318', '2027-11-19', 'Règlement SAS Nettoyage Pro Est ME-2027-0318', 'VIR SEPA NETTOYAGE PRO EST ME-2027-0318')
s.let('EL-11-PAR', '2027-11-20', 'Prélèvement électricité Paris 11e', 'PRLV SEPA ENERGIE LOCALE PAR')
s.let('EL-11-MTR', '2027-11-20', 'Prélèvement électricité Montreuil', 'PRLV SEPA ENERGIE LOCALE MTR')
s.let('EL-11-VIN', '2027-11-20', 'Prélèvement électricité Vincennes', 'PRLV SEPA ENERGIE LOCALE VIN')
s.let('CE-2027-11-0641', '2027-11-25', 'Prélèvement honoraires Cabinet Exemple', 'PRLV SEPA CABINET EXEMPLE HONORAIRES')
s.let('RA-27-1104', '2027-11-26', 'Règlement Reconditionneur Atlantique RA-27-1104', 'VIR SEPA RECONDITIONNEUR ATLANTIQUE RA-27-1104')
for n, e in RACH_ME.items():
    if e['l'][1]['a'] == '512000': B(s.d, e['dt'], 'VIR INST RACHAT LIVRE DE POLICE %s' % n, -e['l'][0]['d'], 'ok', e=e['id'])
s.bq('2027-11-30', 'Salaires de novembre (virements)', [L('421000', d=pt['net']), L('512000', c=pt['net'])], 'VIR SALAIRES NOVEMBRE 2027 (7 VIREMENTS)', -pt['net'])
# lignes à traiter
s.todo('2027-11-22', 'CB RESTAURANT LE COMPTOIR 22/11', -C(95), {'k': 'piece', 'pc': s.pcs['repas']['id']})
s.todo('2027-11-23', 'CB BOUTIQUE EN LIGNE 23/11', -C(129.90), {'k': 'piece', 'pc': s.pcs['perso']['id']})
s.todo('2027-11-25', 'CB HOTEL DU PARC DES EXPOSITIONS', -C(300), {'k': 'piece', 'pc': s.pcs['hotel']['id']})
s.todo('2027-11-25', 'VIR SEPA OPERATEUR MOBILE EXEMPLE AF-OPE-10-2027', s.oct_op, {'k': 'let', 'inv': 'AF-OPE-10-2027'})
s.todo('2027-11-26', 'VIR ECO-ORGANISME BONUS REPARATION 10/2027', s.oct_bonus, {'k': 'rule', 'a': '467300', 'r': 0, 'lab': 'Remboursement des bonus réparation d’octobre', 't': 'C0415'})
s.todo('2027-11-27', 'CB STATION DU CANAL 27/11', -C(84), {'k': 'piece', 'pc': s.pcs['gazole']['id']})
s.todo('2027-11-29', 'VIR SEPA MOBILTEILE GROSSHANDEL GM-DE-78110', -C(2520), {'k': 'piece', 'pc': s.pcs['gm']['id']})
s.todo('2027-11-29', 'CB FLEURS ET COFFRETS 29/11', -C(285), {'k': 'piece', 'pc': s.pcs['cadeaux']['id']})
s.todo('2027-11-30', 'CB PARKING SAINT-AMBROISE 30/11', -C(12.50), {'k': 'piece', 'pc': s.pcs['parking']['id']})
for g, zs in ZME.items():
    z = zs[3]; s.todo('2027-11-29', 'REMISE CB 22-28/11 TPE %s' % g, z['cb'], {'k': 'piece', 'pc': s.pcs['z4%s' % g]['id'], 'then': {'k': 'rule', 'a': '511500', 'r': 0, 'lab': 'Remise carte bancaire du Z n°4'}})
    cash = sum(lp['prix'] for lp in s.lp if lp['mg'] == g and lp['pay'] == 'esp' and '2027-11-15' <= lp['dt'] <= '2027-11-21')
    s.todo('2027-11-30', 'VERSEMENT ESPECES %s' % g, zs[2]['esp'] - cash, {'k': 'rule', 'a': '530000', 'r': 0, 'lab': 'Dépôt des espèces du Z n°3 (moins les rachats payés en espèces)'})
man_nov = sum(z['man'] for zs in ZME.values() for z in zs[:3]); com_nov = rnd(man_nov * 0.05); com_ht = rnd(com_nov / 1.2)
s.todo('2027-11-30', 'PRLV OPERATEUR MOBILE EXEMPLE RECHARGES 01-21/11', -(man_nov - com_nov),
       {'k': 'split', 'lab': 'Recharges vendues pour l’opérateur (mandat) : reversement moins la commission du mandataire',
        'l': [{'a': '467400', 'd': man_nov}, {'a': '706700', 'c': com_ht, 'r': 20}, {'a': '445712', 'c': com_nov - com_ht, 'r': 20}]})
cb_nov = sum(z['cb'] for zs in ZME.values() for z in zs[:4])
s.todo('2027-11-30', 'COMMISSIONS CB NOVEMBRE (3 TPE)', -rnd(cb_nov * 0.006), {'k': 'rule', 'a': '627800', 'r': 0, 'lab': 'Commissions carte bancaire'})
s.todo('2027-11-30', 'FRAIS TENUE DE COMPTE NOVEMBRE', -C(45), {'k': 'rule', 'a': '627000', 'r': 0, 'lab': 'Frais bancaires (règle habituelle)'})
for g, zs in ZME.items():
    z = zs[4]; s.todo('2027-12-01', 'REMISE CB 29-30/11 TPE %s' % g, z['cb'], {'k': 'piece', 'pc': s.pcs['z5%s' % g]['id'], 'then': {'k': 'rule', 'a': '511500', 'r': 0, 'lab': 'Remise carte bancaire du Z n°5'}})
s.todo('2027-12-02', 'PRLV SEPA SCI OBERKAMPF LOYER DEC', -C(5040), {'k': 'rule', 'a': '613200', 'r': 20, 'lab': 'Loyer mensuel (bail commercial, quittance de décembre)', 't': 'F0411'})
SH['0641'] = s


# =====================================================================
# 0655 SARL TROC MULTIMÉDIA — occasion multimédia et dépôt-vente, CA3 trimestrielle
# =====================================================================
TM = Shop('0655', 'SARL Troc Multimédia', {
    'C0501': 'Place de marché en ligne', 'F0503': 'Game Distribution France', 'F0505': 'Accessoires Pro Distribution', 'F0507': 'SCI Talensac',
    'F0509': 'Énergie Locale', 'F0511': 'Menuiserie Ouest Agencement', 'F0513': 'Régie Pub Ouest', 'F0515': 'Place de marché en ligne (Irlande)',
    'F0517': 'Télécom Pro', 'F0519': 'Caisse Pro Solutions', 'F0521': 'Assurance Commerce Plus', 'F0320': 'Cabinet Exemple', 'F0523': 'Garage du Port',
}, [('NTE', 'Nantes · Talensac', 'Nantes')], 'T', 0, 655, 'nantes')
s = TM
an_entry(s.d, [
    ('101300', 0, C(8000)), ('106100', 0, C(800)), ('106800', 0, C(21000)), ('120000', 0, C(14200)), ('213500', C(22000), 0), ('281350', 0, C(8800)),
    ('218300', C(4500), 0), ('281830', 0, C(2700)), ('275000', C(4200), 0), ('370000', C(36000), 0), ('530000', C(900), 0), ('401000', 0, C(3100)),
    ('428200', 0, C(1900)), ('438200', 0, C(800)), ('431000', 0, C(1500)), ('437100', 0, C(500)), ('442100', 0, C(120)), ('445510', 0, C(2650)),
    ('444000', 0, C(820)), ('455100', 0, C(9000)),
], "À-nouveaux au 1er janvier 2027 (bilan 2026 approuvé)")
OCC_TM = [('707410', 14000, 0.38, '607410'), ('707400', 9000, 0.30, '607400'), ('707420', 6000, 0.28, '607420')]
NEUF_TM = [('707500', 3200), ('707800', 2400)]
s.social = (C(1500), C(500), C(120))
for m in range(1, 11):
    me = mend(m); k = IDX_P[m]
    if m == 1: s.bout += [('401000', C(3100)), ('445510', C(2650))]
    parts = [(a, C(round(v * k * (0.95 + 0.1 * s.rng.random()), -1)), 20) for a, v in NEUF_TM]
    occ = []
    for a, ttc0, mr, _ in OCC_TM:
        ttc = C(round(ttc0 * k, -1)); mt = rnd(ttc * mr); tm = rnd(mt / 6.0); occ.append({'acc': a, 'ttc': ttc, 'tva': tm, 'mb': mt - tm})
    web = rnd(sum(o['ttc'] for o in occ) * 0.25)
    z = s.zdict('NTE', 0, 'VT-%02d' % m, me, MOIS[m], parts, occ, dep=C(round(4500 * k, -1)), esp_share=0.16)
    lines = s.zlines(z); lines[1]['d'] -= web; lines.insert(1, L('411000', d=web))
    E(s.d, 'VT', me, z['num'], 'Ventes de %s 2027 · récapitulatif des Z de caisse et des ventes en ligne' % MOIS[m], lines, s='cu', src='z', mg='NTE')
    rach = sum(rnd(o['ttc'] * (1 - mr)) for o, (_, _, mr, _) in zip(occ, OCC_TM)); r_esp = rnd(rach * 0.15)
    E(s.d, 'AC', me, 'LP-%02d' % m, 'Rachats aux particuliers de %s 2027 · livre de police' % MOIS[m],
      [L(OCC_TM[i][3], d=rnd(o['ttc'] * (1 - OCC_TM[i][2]))) for i, o in enumerate(occ)] + [L('512000', c=rach - r_esp), L('530000', c=r_esp)], s='cu', src='piliqi', mg='NTE')
    s.bout.append(('467500', z['dep']['rev']))
    s.buy('GD-%02d' % m, '2027-%02d-10' % m, 'F0503', 'Jeux vidéo et consoles neufs de %s' % MOIS[m], [('607800', round(parts[1][1] * 0.72 / 100, -1), 20)], st='cu')
    s.buy('APD-%02d' % m, '2027-%02d-12' % m, 'F0505', 'Accessoires de %s' % MOIS[m], [('607600', round(parts[0][1] * 0.5 / 100, -1), 20)], st='cu')
    com = rnd(web * 0.12)
    s.buy('PDM-COM-%02d' % m, me, 'F0515', 'Commissions de la place de marché, %s (autoliquidation)' % MOIS[m], [('622800', com / 100.0, 20)], rc='ue', st='cu', ty='autres', src='client', val='cabinet')
    s.buy('LOY-%02d' % m, '2027-%02d-01' % m, 'F0507', 'Loyer de l’établissement, %s' % MOIS[m], [('613200', 2100, 20)], st='cu', ty='loyer', mg='NTE', val='cabinet')
    s.buy('EL-%02d' % m, '2027-%02d-06' % m, 'F0509', 'Électricité de l’établissement', [('606110', [190, 180, 160, 130, 115, 105, 115, 120, 110, 140][m - 1], 20)], st='cu', ty='electricite', mg='NTE', val='cabinet')
    s.buy('TP-%02d' % m, '2027-%02d-20' % m, 'F0517', 'Téléphonie et internet, %s' % MOIS[m], [('626000', 70, 20)], st='cu', ty='telephone_internet', val='cabinet')
    s.buy('CPS-%02d' % m, '2027-%02d-05' % m, 'F0519', 'Caisse certifiée et registre des achats, %s' % MOIS[m], [('651100', 79, 20)], st='cu', ty='abonnements_logiciels', val='cabinet')
    s.buy('ACP-%02d' % m, '2027-%02d-05' % m, 'F0521', 'Assurance multirisque de l’établissement et du stock', [('616100', 120, 0)], st='cu', ty='assurances', src='client', val='cabinet')
    s.buy('CE-%02d' % m, '2027-%02d-18' % m, 'F0320', 'Honoraires de %s (forfait mensuel)' % MOIS[m], [('622600', 650, 20)], st='cu', ty='honoraires', val='cabinet')
    s.buy('RPO-%02d' % m, '2027-%02d-22' % m, 'F0513', 'Publicité locale et réseaux sociaux', [('623000', 200, 20)], st='cu', ty='publicite', val='cabinet')
    if m == 8:
        s.buy('MOA-2027-081', '2027-08-20', 'F0511', 'Agencement de l’établissement agrandi (vitrines sécurisées, comptoir, éclairage)', [('213500', 30000, 20)], acc_t='404000', st='cu', immo=True)
    pur = sum(l.get('c', 0) for e in ENT if e['d'] == s.d and e['dt'][:7] == me[:7] and e['j'] == 'AC' and not e['p'].startswith('LP-') and e['p'] != 'MOA-2027-081'
              for l in e['l'] if l['a'] == '401000')
    s.bout.append(('401000', pur))
    if m in (8, 9): s.bout.append(('404000', C(18000) if m == 8 else C(18000)))
    if m == 8: s.bin.append(('164000', C(20000)))
    pl, pt = s.paie(4300)
    E(s.d, 'PA', me, 'PA-%02d' % m, 'Paie de %s 2027 · journal de paie du prestataire (2 salariés)' % MOIS[m], pl)
    if m == 6:
        E(s.d, 'OD', '2027-06-30', 'AG-2026', 'Affectation du résultat 2026 (décision de l’associé unique du 30/06/2027) : en réserves', [L('120000', d=C(14200)), L('106800', c=C(14200))])
    if m in (3, 6, 9):
        q = m // 3
        s.liquidate('T%d' % q, [m - 2, m - 1, m], me, 'Liquidation de la TVA du %s trimestre 2027 (CA3 trimestrielle)' % ('1er' if q == 1 else '%de' % q),
                    {1: '2027-04-14', 2: '2027-07-13', 3: '2027-10-14'}[q], {1: '2027-04-19', 2: '2027-07-19', 3: '2027-10-19'}[q])
    s.bin += [('511500', z['cb'] - web), ('530000', z['esp'] - r_esp), ('411000', web)]
    s.bout += [('401000', 0)]
    s.bout += [('421000', pt['net']), ('431000', s.social[0]), ('437100', s.social[1]), ('442100', s.social[2])]
    s.social = (pt['urssaf'], pt['retraite'], pt['pas'])
    if m in (4, 7, 10): s.bout.append(('445510', s.tvap['T%d' % (m // 3)]['L28']))
    if m == 5: s.bout.append(('444000', C(820)))
    if m >= 9: s.bout += [('164000', C(560)), ('661100', C(58))]
    s.bout += [('627800', rnd(z['cb'] * 0.006)), ('627000', C(18))]
    s.recap_bank(m, 'Banque · opérations de %s 2027 (compte partagé)' % MOIS[m])
# la place de marché verse le net des commissions : on solde la commission sur le fournisseur
SH_OPEN_TM = bal(s.d, '512000', '2027-10-31')
print('--- 0655 au 31/10 : banque', SH_OPEN_TM / 100, '401', bal(s.d, '401000', '2027-10-31') / 100, '445670', bal(s.d, '445670', '2027-10-31') / 100, '445510', bal(s.d, '445510', '2027-10-31') / 100)
for m in range(1, 11): print(' banque fin', MOIS[m], bal(s.d, '512000', mend(m)) / 100)
for q, F in s.tvap.items(): print(' TVA', q, 'A1', F['A1'] / 100, 'marge HT', F['mb'] / 100, 'E2', F['E2'] / 100, 'net', F['L28'] / 100, 'crédit', F['L27'] / 100)
CRED_TM = s.tvap['T3']['L27']
assert CRED_TM > 0, 'le 3e trimestre doit dégager un crédit'
decl = int(round(CRED_TM / 10000.0)) * 10000
if decl == CRED_TM: decl += 5000
s.credit = {'decl': decl, 'per': '3e trimestre 2027', 'by': 'J. Masson', 'role': 'Propriétaire', 'dt': '2027-10-04', 'st': 'a_verifier', 'cabinet': CRED_TM,
            'src': 'Ligne 27 de la CA3 du 3e trimestre 2027 déposée le 14/10/2027'}
# registre (consoles, smartphones, ordinateurs) et livre de police
MODS_TM = [('PlayStation 5 · 825 Go', 260, 389, 'console', '707410'), ('Nintendo Switch OLED', 170, 259, 'console', '707410'),
           ('Xbox Series S · 512 Go', 140, 219, 'console', '707410'), ('Lot de 5 jeux PS5', 60, 109, 'console', '707410'),
           ('iPhone 12 · 64 Go', 200, 319, 'tel', '707400'), ('Galaxy S21 · 128 Go', 160, 269, 'tel', '707400'), ('iPad Air (4e génération) · 64 Go', 220, 339, 'tab', '707400'),
           ('MacBook Air M1 · 256 Go', 420, 619, 'pc', '707420'), ('PC portable 15 pouces · i5 · 512 Go', 180, 299, 'pc', '707420')]
s.items = []
for i in range(26):
    mod, pa0, pv0, cat, acc = MODS_TM[i % len(MODS_TM)]
    gr = s.rng.choice('AABBBC'); pa = C(round(pa0 * (1.08 if gr == 'A' else 1 if gr == 'B' else 0.85), -1)); pv = C(round(pv0 * (1.05 if gr == 'A' else 1 if gr == 'B' else 0.88)) - 0.1)
    dA = 2 + i * 2; dtA = '2027-10-%02d' % dA if dA <= 31 else '2027-11-%02d' % (dA - 31)
    o = {'id': '55i%02d' % i, 'mod': mod, 'gr': gr, 'mg': 'NTE', 'cat': cat, 'acc': acc, 'dtA': dtA, 'pa': pa, 'fr': 0, 'reg': 'marge', 'orig': 'part'}
    if cat in ('tel', 'tab'): o['imei'] = s.imei()
    else: o['sn'] = s.serial('SN')
    s.lpn += 1; n = '2027-%03d' % (500 + s.lpn); v = s.person(); pay = 'esp' if pa < C(250) and s.rng.random() < 0.5 else 'vir'
    pre = {'console': 'Console ', 'tel': 'Smartphone ', 'tab': 'Tablette ', 'pc': 'Ordinateur '}[cat]
    s.lp.append({'n': n, 'dt': dtA, 'h': '%02d:%02d' % (s.rng.randint(10, 18), s.rng.randint(0, 59)), 'obj': pre + mod, 'imei': o.get('imei'), 'sn': o.get('sn'),
                 'etat': GR[gr], 'prix': pa, 'pay': pay, 'v': v, 'sig': 1, 'chk': 0 if i == 17 else 1, 'im': o['id'], 'mg': 'NTE'})
    o.update(ref='LP ' + n, lp=n)
    dAn = dA; sold = s.rng.random() < 0.7 and dAn + 6 <= 60
    if sold:
        dV = min(60, dAn + s.rng.randint(5, 20)); dtV = '2027-11-%02d' % (dV - 31) if dV > 31 else '2027-11-%02d' % s.rng.randint(1, 6)
        t_, b_ = s.mtva(pa, pv); o.update(st='vendu', dtV=dtV, pv=pv, ch='etab', tva=t_, mb=b_, z='Z-11-%d-NTE' % (week_of(dtV) + 1))
    else: o['st'] = 'stock'
    s.items.append(o)
# registre des dépôts (dépôt-vente)
DEPO = [('Console PlayStation 4 Pro et 2 manettes', 180, 'vendu', '2027-11-06'), ('Appareil photo hybride et objectif 15-45 mm', 320, 'vendu', '2027-11-12'),
        ('Guitare électrique et petit ampli', 260, 'en_depot', None), ('Lot de 12 jeux Nintendo Switch', 140, 'vendu', '2027-11-19'),
        ('Casque de réalité virtuelle', 210, 'en_depot', None), ('Tablette graphique et stylet', 90, 'restitue', None),
        ('Enceinte connectée haut de gamme', 150, 'vendu', '2027-11-25'), ('Drone de loisir avec 3 batteries', 290, 'en_depot', None)]
for i, (obj, prix, st_, dv) in enumerate(DEPO):
    p_ = s.person(); com = rnd(C(prix) * 0.30)
    s.dep.append({'n': 'DV-2027-%03d' % (210 + i), 'dt': '2027-%02d-%02d' % (9 + i // 4, 4 + 3 * i), 'obj': obj, 'prix': C(prix), 'com': com, 'taux': 30,
                  'deposant': {'civ': p_['civ'], 'nom': p_['nom'], 'pre': p_['pre'], 'dom': p_['dom']}, 'st': st_, 'dtV': dv,
                  'rev': ('2027-12-0%d' % (1 + i % 3)) if st_ == 'vendu' and dv and dv < '2027-11-20' else None})
ZTM = november_z(s, {'NTE': NEUF_TM}, IDX_P[11], lambda g, i: {'dep': C(round(4800 * WW[i] / 30, -1))}, esp_share=0.12, occ_acc_of=lambda o: o['acc'])
for z in ZTM['NTE'][:3]: E(s.d, 'VT', z['dt'], z['num'], 'Z de caisse du %s · Nantes' % z['per'], s.zlines(z), src='z', mg='NTE')
for z in ZTM['NTE'][3:]:
    s.pc('z%d' % z['n'], src='caisse', by='Caisse Pro Solutions', recu='2027-11-29' if z['n'] == 4 else '2027-12-01', fn='Z-%02d-novembre-2027.json' % z['n'],
         four='Caisse de l’établissement', t=None, num=z['num'], dt=z['dt'], kind='zt', z={k_: v for k_, v in z.items() if k_ != 'raw'}, conf=100, st='todo',
         lib='Z de caisse du ' + z['per'], mg='NTE')
RACH_TM = {}
for lp in s.lp:
    if lp['dt'] < '2027-11-01': continue
    o = [x for x in s.items if x['id'] == lp['im']][0]
    RACH_TM[lp['n']] = E(s.d, 'AC', lp['dt'], 'LP-' + lp['n'], 'Rachat à un particulier · livre de police n° %s · %s' % (lp['n'], lp['obj']),
                         [L({'707410': '607410', '707400': '607400', '707420': '607420'}[o['acc']], d=lp['prix']), L('512000' if lp['pay'] == 'vir' else '530000', c=lp['prix'])], src='piliqi', mg='NTE')
s.buy('LOY-11', '2027-11-01', 'F0507', 'Loyer de l’établissement, novembre', [('613200', 2100, 20)], '2027-11-02', ty='loyer', mg='NTE', val='cabinet')
s.buy('GD-2027-11-77', '2027-11-08', 'F0503', 'Jeux vidéo et consoles neufs (fêtes de fin d’année)', [('607800', 4380, 20)], '2027-12-08')
s.buy('CE-2027-11-0655', '2027-11-18', 'F0320', 'Honoraires de novembre (forfait mensuel)', [('622600', 650, 20)], '2027-11-25', ty='honoraires', val='cabinet')
pl, pt = s.paie(4300); E(s.d, 'PA', '2027-11-30', 'PA-11', 'Paie de novembre 2027 · journal de paie du prestataire (2 salariés)', pl); s.paie_nov = pt
s.pc('pdm', src='client', by='J. Masson', recu='2027-12-01', fn='marketplace-commissions-novembre-2027.pdf', four='Place de marché en ligne (Irlande)', t='F0515',
     num='PDM-COM-11-2027-TM', dt='2027-11-30', ech='2027-11-30', l=[{'a': '622800', 'ht': C(412.80), 'r': 20}], ttc=C(412.80), conf=98, st='todo', kind='achat', rc='ue',
     ty='autres', vat='IE 3512894TH', lib='Commissions sur les ventes en ligne de novembre',
     note='Prestataire établi en Irlande, facture hors taxes : TVA française autoliquidée sur la prestation (ligne A3), due et déductible du même montant.')
s.pc('pub', src='pa', by='Plateforme agréée', recu='2027-11-22', fn='RPO-2027-1187.xml', four='Régie Pub Ouest', t='F0513', num='RPO-2027-1187', dt='2027-11-22', ech='2027-12-22',
     l=[{'a': '623000', 'ht': C(480), 'r': 20}], ttc=C(576), conf=100, st='todo', kind='achat', ty='publicite', lib='Campagne « Black Friday » sur les réseaux sociaux')
s.pc('garage', src='client', by='J. Masson', recu='2027-11-26', fn='facture-garage-du-port.pdf', four='Garage du Port', t='F0523', num='GP-27-3310', dt='2027-11-25', ech='2027-11-25',
     l=[{'a': '615500', 'ht': C(355), 'r': 20}], ttc=C(426), conf=94, st='todo', kind='achat', paid='cb', ty='vehicule_tourisme', nd='vt',
     lib='Révision et plaquettes de frein de la voiture du gérant', note='Entretien d’un véhicule de tourisme : la TVA n’est pas récupérable (véhicule conçu pour transporter des personnes).')
s.let('LOY-11', '2027-11-02', 'Prélèvement loyer de l’établissement', 'PRLV SEPA SCI TALENSAC LOYER NOV')
for i, z in enumerate(ZTM['NTE'][:3]):
    s.bq('2027-11-%02d' % (8 + 7 * i), 'Remise carte bancaire du Z n°%d' % (i + 1), [L('512000', d=z['cb']), L('511500', c=z['cb'])], 'REMISE CB SEMAINE %d TPE ETABLISSEMENT' % (i + 1), z['cb'])
u, r_, s_ = s.social
s.bq('2027-11-15', 'Cotisations Urssaf d’octobre (DSN)', [L('431000', d=u), L('512000', c=u)], 'PRLV URSSAF DSN 10/2027', -u)
s.bq('2027-11-15', 'Retraite complémentaire d’octobre (DSN)', [L('437100', d=r_), L('512000', c=r_)], 'PRLV RETRAITE COMPLEMENTAIRE DSN 10/2027', -r_)
s.bq('2027-11-15', 'Prélèvement à la source d’octobre (DSN)', [L('442100', d=s_), L('512000', c=s_)], 'PRLV DGFIP PAS 10/2027', -s_)
s.let('CE-2027-11-0655', '2027-11-25', 'Prélèvement honoraires Cabinet Exemple', 'PRLV SEPA CABINET EXEMPLE HONORAIRES')
for n, e in RACH_TM.items():
    if e['l'][1]['a'] == '512000': B(s.d, e['dt'], 'VIR INST RACHAT LIVRE DE POLICE %s' % n, -e['l'][0]['d'], 'ok', e=e['id'])
s.bq('2027-11-10', 'Échéance du prêt « agencement de l’établissement »', [L('164000', d=C(560)), L('661100', d=C(58)), L('512000', c=C(618))], 'ECHEANCE PRET 51207 AGENCEMENT', -C(618))
dv_rev = sum(rnd(x['prix'] * 0.70) for x in s.dep if x['st'] == 'vendu' and x['dtV'] and x['dtV'] <= '2027-11-21')
s.bq('2027-11-30', 'Salaires de novembre (virements)', [L('421000', d=pt['net']), L('512000', c=pt['net'])], 'VIR SALAIRES NOVEMBRE 2027 (2 VIREMENTS)', -pt['net'])
s.todo('2027-11-26', 'CB GARAGE DU PORT 25/11', -C(426), {'k': 'piece', 'pc': s.pcs['garage']['id']})
s.todo('2027-11-29', 'REMISE CB 22-28/11 TPE ETABLISSEMENT', ZTM['NTE'][3]['cb'], {'k': 'piece', 'pc': s.pcs['z4']['id'], 'then': {'k': 'rule', 'a': '511500', 'r': 0, 'lab': 'Remise carte bancaire du Z n°4'}})
s.todo('2027-11-30', 'VIR DEPOSANTS DEPOT-VENTE 01-21/11', -dv_rev, {'k': 'rule', 'a': '467500', 'r': 0, 'lab': 'Reversement aux déposants des objets vendus (registre des dépôts)'})
s.todo('2027-11-30', 'COMMISSIONS CB NOVEMBRE', -rnd(sum(z['cb'] for z in ZTM['NTE'][:4]) * 0.006), {'k': 'rule', 'a': '627800', 'r': 0, 'lab': 'Commissions carte bancaire'})
s.todo('2027-11-30', 'FRAIS TENUE DE COMPTE NOVEMBRE', -C(18), {'k': 'rule', 'a': '627000', 'r': 0, 'lab': 'Frais bancaires (règle habituelle)'})
s.todo('2027-12-01', 'REMISE CB 29-30/11 TPE ETABLISSEMENT', ZTM['NTE'][4]['cb'], {'k': 'piece', 'pc': s.pcs['z5']['id'], 'then': {'k': 'rule', 'a': '511500', 'r': 0, 'lab': 'Remise carte bancaire du Z n°5'}})
SH['0655'] = s


# =====================================================================
# 0702 SAS MAISON FERRAND — épicerie fine et cave, Lyon et Fort-de-France
# =====================================================================
MF = Shop('0702', 'SAS Maison Ferrand', {
    'C0601': 'Brasserie des Terreaux', 'C0603': 'Hôtel-restaurant Le Belvédère', 'C0605': 'Épicerie Bourbon (Saint-Denis, La Réunion)',
    'F0601': 'Huilerie et Conserverie du Sud', 'F0603': 'Domaine des Coteaux', 'F0605': 'Distillerie du Nord Martinique', 'F0607': 'Comptoir Antillais',
    'F0609': 'Salumeria Emilia S.r.l.', 'F0611': 'SCI des Halles', 'F0613': 'SCI Caraïbes', 'F0615': 'Énergie Locale', 'F0616': 'Énergie Antilles',
    'F0617': 'Transports Rhône Express', 'F0619': 'Caraïbe Livraisons', 'F0621': 'Télécom Pro', 'F0623': 'Assurance Commerce Plus', 'F0320': 'Cabinet Exemple',
    'F0625': 'Caisse Pro Solutions', 'F0627': 'Atelier Graphique Lumière', 'F0629': 'Station des Brotteaux', 'F0631': 'Hôtel de la Savane',
    'F0633': 'Restaurant Le Bouchon des Halles', 'F0635': 'Coffrets Prestige',
}, [('LYO', 'Lyon · Les Halles', 'Lyon'), ('FDF', 'Fort-de-France · Martinique', 'Fort-de-France')], 'M', 24, 702, 'paris')
s = MF
an_entry(s.d, [
    ('101300', 0, C(50000)), ('106100', 0, C(5000)), ('106800', 0, C(72000)), ('120000', 0, C(39400)), ('164000', 0, C(90000)),
    ('207000', C(70000), 0), ('213500', C(160000), 0), ('281350', 0, C(52000)), ('218300', C(7000), 0), ('281830', 0, C(3600)),
    ('218200', C(24000), 0), ('281820', 0, C(9600)), ('275000', C(18000), 0), ('370000', C(96000), 0), ('530000', C(1400), 0),
    ('401000', 0, C(14500)), ('428200', 0, C(6900)), ('438200', 0, C(2900)), ('431000', 0, C(5600)), ('437100', 0, C(1900)),
    ('442100', 0, C(450)), ('445670', C(1250), 0), ('444000', 0, C(2300)), ('455100', 0, C(45000)),
], "À-nouveaux au 1er janvier 2027 (bilan 2026 approuvé ; crédit de TVA de décembre 2026 reporté)")
s.cred = C(1250)
s.credit = {'decl': C(1250), 'per': 'décembre 2026', 'by': 'C. Ferrand', 'role': 'Propriétaire', 'dt': '2027-01-04', 'st': 'verifie', 'cabinet': C(1250),
            'par': 'Paul R.', 'dtv': '2027-01-14', 'src': 'Ligne 27 de la CA3 de décembre 2026 (crédit à reporter)'}
IDX_F = {1: 0.78, 2: 0.82, 3: 0.9, 4: 0.95, 5: 0.92, 6: 0.97, 7: 0.9, 8: 0.8, 9: 0.96, 10: 1.02, 11: 1.18}
SALES_MF = {'LYO': [('707010', 26000, 5.5), ('707020', 19500, 20), ('706210', 4200, 10)], 'FDF': [('707040', 11500, 8.5), ('707050', 9200, 2.1)]}
L_MF = loan(C(90000), 3.2, C(1650), 12)
s.social = (C(5600), C(1900), C(450)); oss_q = 0; prev_b2b = 0
for m in range(1, 11):
    me = mend(m); k = IDX_F[m]
    if m == 1: s.bout.append(('401000', C(14500)))
    for g, lab, _ in s.etabs:
        parts = [(a, C(round(v * k * (0.96 + 0.08 * s.rng.random()), -1)), r) for a, v, r in SALES_MF[g]]
        oss = C(round(1400 * k, -1)) if g == 'LYO' else 0
        z = s.zdict(g, 0, 'VT-%02d-%s' % (m, g), me, MOIS[m], parts, None, oss=oss, esp_share=0.10 if g == 'LYO' else 0.14)
        E(s.d, 'VT', me, z['num'], 'Ventes de %s 2027 · %s · récapitulatif des Z de caisse%s' % (MOIS[m], lab, ' et du site (ventes à distance UE)' if oss else ''),
          s.zlines(z), s='cu', src='z', mg=g)
        s.bin += [('511500', z['cb']), ('530000', z['esp'])]
        oss_q += z['osst']
    b2b = s.sale('MF-2027-%04d' % (100 + m), '2027-%02d-15' % m, 'C0601', 'Épicerie fine et vins pour la carte du mois', [('707010', round(1800 * k, -1), 5.5), ('707020', round(2400 * k, -1), 20)],
                 None, st='cu', mg='LYO')
    s.bin.append(('411000', prev_b2b)); prev_b2b = b2b['l'][0]['d']
    if m % 2 == 0:
        ex = s.sale('MF-RUN-%02d' % m, '2027-%02d-18' % m, 'C0605', 'Rhums et confitures expédiés à La Réunion (exportation, sans TVA ; preuve de sortie jointe)',
                    [('707090', round(2000 * k, -1), None)], None, st='cu', mg='FDF')
        s.bin.append(('411000', ex['l'][0]['d']))
    tot_l = sum(v for a, v, r in SALES_MF['LYO']) * k; tot_f = sum(v for a, v, r in SALES_MF['FDF']) * k
    s.buy('HCS-%02d' % m, '2027-%02d-08' % m, 'F0601', 'Huiles, conserves et confiseries de %s' % MOIS[m], [('607010', round(21000 * k * 0.48, -1), 5.5)], st='cu', mg='LYO')
    s.buy('DDC-%02d' % m, '2027-%02d-09' % m, 'F0603', 'Vins et spiritueux de %s' % MOIS[m], [('607020', round(16000 * k * 0.52, -1), 20)], st='cu', mg='LYO')
    s.buy('SE-%02d' % m, '2027-%02d-11' % m, 'F0609', 'Charcuterie et fromages italiens de %s (acquisition intracommunautaire, 5,5 %%)' % MOIS[m],
          [('607010', round(2600 * k, -1), 5.5)], rc='aic', st='cu', mg='LYO', src='client')
    s.buy('DNM-%02d' % m, '2027-%02d-10' % m, 'F0605', 'Rhums agricoles de %s' % MOIS[m], [('607040', round(9000 * k * 0.5, -1), 8.5)], st='cu', mg='FDF')
    s.buy('CA-%02d' % m, '2027-%02d-12' % m, 'F0607', 'Épicerie fine antillaise de %s' % MOIS[m], [('607050', round(7500 * k * 0.5, -1), 2.1)], st='cu', mg='FDF')
    s.buy('LOY-%02d-LYO' % m, '2027-%02d-01' % m, 'F0611', 'Loyer de la boutique des Halles, %s' % MOIS[m], [('613200', 5200, 20)], st='cu', mg='LYO', ty='loyer', val='cabinet')
    s.buy('LOY-%02d-FDF' % m, '2027-%02d-01' % m, 'F0613', 'Loyer de la boutique de Fort-de-France, %s' % MOIS[m], [('613200', 2400, 8.5)], st='cu', mg='FDF', ty='loyer', val='cabinet')
    s.buy('EL-%02d-LYO' % m, '2027-%02d-06' % m, 'F0615', 'Électricité des Halles (vitrines réfrigérées)', [('606110', 420, 20)], st='cu', mg='LYO', ty='electricite', val='cabinet')
    s.buy('EL-%02d-FDF' % m, '2027-%02d-06' % m, 'F0616', 'Électricité et climatisation de Fort-de-France', [('606110', 380, 8.5)], st='cu', mg='FDF', ty='electricite', val='cabinet')
    s.buy('TRE-%02d' % m, '2027-%02d-25' % m, 'F0617', 'Livraisons aux restaurants lyonnais', [('624200', 300, 20)], st='cu', mg='LYO', ty='transport_marchandises', val='cabinet')
    s.buy('FC-%02d' % m, '2027-%02d-15' % m, 'F0619', 'Transport et livraisons locales à Fort-de-France', [('624200', 600, 8.5)], st='cu', mg='FDF', ty='transport_marchandises', val='cabinet')
    s.buy('TP-%02d' % m, '2027-%02d-20' % m, 'F0621', 'Téléphonie et internet des 2 boutiques', [('626000', 110, 20)], st='cu', ty='telephone_internet', val='cabinet')
    s.buy('ACP-%02d' % m, '2027-%02d-05' % m, 'F0623', 'Assurance multirisque des boutiques et du stock', [('616100', 290, 0)], st='cu', ty='assurances', src='client', val='cabinet')
    s.buy('CE-%02d' % m, '2027-%02d-18' % m, 'F0320', 'Honoraires de %s (forfait mensuel)' % MOIS[m], [('622600', 950, 20)], st='cu', ty='honoraires', val='cabinet')
    s.buy('CPS-%02d' % m, '2027-%02d-05' % m, 'F0625', 'Caisses certifiées des 2 boutiques', [('651100', 138, 20)], st='cu', ty='abonnements_logiciels', val='cabinet')
    if m in (3, 6, 9): s.buy('AGL-%02d' % m, '2027-%02d-21' % m, 'F0627', 'Étiquettes, sacs et coffrets à la marque', [('623000', 640, 20)], st='cu', ty='publicite', val='cabinet')
    pur = sum(l.get('c', 0) for e in ENT if e['d'] == s.d and e['dt'][:7] == me[:7] and e['j'] == 'AC' for l in e['l'] if l['a'] == '401000')
    s.bout.append(('401000', pur))
    pl, pt = s.paie(18900)
    E(s.d, 'PA', me, 'PA-%02d' % m, 'Paie de %s 2027 · journal de paie du prestataire (6 salariés : 4 à Lyon, 2 à Fort-de-France)' % MOIS[m], pl)
    if m == 6:
        E(s.d, 'OD', '2027-06-25', 'AG-2026', 'Affectation du résultat 2026 (décisions des associés du 25/06/2027) : en réserves', [L('120000', d=C(39400)), L('106800', c=C(39400))])
    s.liquidate('M%02d' % m, [m], me, 'Liquidation de la TVA de %s 2027 (CA3 mensuelle)' % MOIS[m], '2027-%02d-%02d' % (m + 1, s.tvaday - 3), '2027-%02d-%02d' % (m + 1, s.tvaday))
    if m in (4, 7, 10): s.bout.append(('445718', oss_prev_q))
    if m in (3, 6, 9): oss_prev_q = oss_q; oss_q = 0
    s.bout += [('421000', pt['net']), ('431000', s.social[0]), ('437100', s.social[1]), ('442100', s.social[2])]
    s.social = (pt['urssaf'], pt['retraite'], pt['pas'])
    if m > 1: s.bout.append(('445510', s.tvap['M%02d' % (m - 1)]['L28']))
    if m == 5: s.bout.append(('444000', C(2300)))
    if m in (3, 6, 9): s.bout.append(('444000', C(1900)))
    it, cap, _ = L_MF[m - 1]; s.bout += [('164000', cap), ('661100', it), ('627800', rnd(sum(v for a, v in s.bin if a == '511500') * 0.006)), ('627000', C(38))]
    s.recap_bank(m, 'Banque · opérations de %s 2027 (compte partagé, rapproché au fil de l’eau)' % MOIS[m])
# octobre : facture B2B ouverte (détaillée) et OSS du 4e trimestre en cours
for e in ENT:
    if e['d'] == s.d and e['p'] == 'MF-2027-0110':
        e['s'] = 'd'; e['l'][0]['t'] = 'C0601'; e['l'][0]['ech'] = '2027-11-15'; s.inv['MF-2027-0110'] = e
s.buy('DDC-2027-10-552', '2027-10-27', 'F0603', 'Vins et champagnes pour les fêtes', [('607020', 6400, 20)], '2027-11-26', mg='LYO')
SH_OPEN_MF = bal(s.d, '512000', '2027-10-31')
print('--- 0702 au 31/10 : banque', SH_OPEN_MF / 100, '445718', bal(s.d, '445718', '2027-10-31') / 100, '445670', bal(s.d, '445670', '2027-10-31') / 100,
      '411', bal(s.d, '411000', '2027-10-31') / 100)
for m in range(1, 11): print(' banque fin', MOIS[m], bal(s.d, '512000', mend(m)) / 100, ' TVA', s.tvap['M%02d' % m]['L28'] / 100, 'crédit', s.tvap['M%02d' % m]['L27'] / 100)
ZMF = november_z(s, {g: [(a, v) for a, v, r in SALES_MF[g]] for g in SALES_MF}, IDX_F[11],
                 lambda g, i: {'rate': {a: r for a, v, r in SALES_MF[g]}, 'oss': C(round(1400 * 1.18 * WW[i] / 30, -1)) if g == 'LYO' else 0}, esp_share=0.1)
for g, zs in ZMF.items():
    for z in zs[:3]: E(s.d, 'VT', z['dt'], z['num'], 'Z de caisse du %s · %s' % (z['per'], s.mg_label(g)), s.zlines(z), src='z', mg=g)
    for z in zs[3:]:
        s.pc('z%d%s' % (z['n'], g), src='caisse', by='Caisse Pro Solutions', recu='2027-11-29' if z['n'] == 4 else '2027-12-01', fn='Z-%s-%02d-novembre-2027.json' % (g, z['n']),
             four='Caisse · ' + s.mg_label(g), t=None, num=z['num'], dt=z['dt'], kind='zt', z={k_: v for k_, v in z.items() if k_ != 'raw'}, conf=100, st='todo',
             lib='Z de caisse du %s · %s' % (z['per'], s.mg_label(g)), mg=g)
s.sale('MF-2027-0111', '2027-11-15', 'C0601', 'Épicerie fine et vins pour la carte de novembre', [('707010', 2120, 5.5), ('707020', 2830, 20)], '2027-12-15', mg='LYO')
s.sale('MF-2027-0112', '2027-11-22', 'C0603', 'Coffrets gourmands pour les fêtes (ventilés par taux)', [('707010', 1480, 5.5), ('707020', 960, 20)], '2027-12-22', mg='LYO')
s.sale('MF-RUN-11', '2027-11-19', 'C0605', 'Rhums et confitures expédiés à La Réunion (exportation, sans TVA)', [('707090', 2460, None)], '2027-12-19', mg='FDF')
s.buy('HCS-2027-11-301', '2027-11-08', 'F0601', 'Huiles, conserves et confiseries (fêtes)', [('607010', 11900, 5.5)], '2027-12-08', mg='LYO')
s.buy('DNM-2027-11-118', '2027-11-10', 'F0605', 'Rhums agricoles et vieux rhums', [('607040', 5300, 8.5)], '2027-12-10', mg='FDF')
for g, f, lo, r in (('LYO', 'F0611', 5200, 20), ('FDF', 'F0613', 2400, 8.5)):
    s.buy('LOY-11-%s' % g, '2027-11-01', f, 'Loyer de la boutique, novembre', [('613200', lo, r)], '2027-11-02', mg=g, ty='loyer', val='cabinet')
s.buy('CE-2027-11-0702', '2027-11-18', 'F0320', 'Honoraires de novembre (forfait mensuel)', [('622600', 950, 20)], '2027-11-25', ty='honoraires', val='cabinet')
pl, pt = s.paie(19800); E(s.d, 'PA', '2027-11-30', 'PA-11', 'Paie de novembre 2027 · journal de paie du prestataire (6 salariés)', pl); s.paie_nov = pt
s.pc('salumeria', src='client', by='C. Ferrand', recu='2027-11-17', fn='Salumeria-Emilia-fattura-2027-1874.pdf', four='Salumeria Emilia S.r.l.', t='F0609', num='SE-2027-1874',
     dt='2027-11-15', ech='2027-12-15', l=[{'a': '607010', 'ht': C(3420), 'r': 5.5}], ttc=C(3420), conf=95, st='todo', kind='achat', rc='aic', vat='IT 02817460359', mg='LYO',
     lib='Jambon de Parme, parmesan et vinaigre balsamique (livraison depuis l’Italie)',
     note='Livraison intracommunautaire exonérée en Italie : TVA française autoliquidée au taux des produits (5,5 %), due et déductible.')
s.pc('fret', src='pa', by='Plateforme agréée', recu='2027-11-20', fn='FC-27-9921.xml', four='Caraïbe Livraisons', t='F0619', num='FC-27-9921', dt='2027-11-20', ech='2027-12-20',
     l=[{'a': '624200', 'ht': C(640), 'r': 8.5}], ttc=C(694.40), conf=100, st='todo', kind='achat', ty='transport_marchandises', mg='FDF', lib='Livraisons locales des commandes de Noël')
s.pc('coffrets', src='client', by='C. Ferrand', recu='2027-11-28', fn='facture-coffrets-prestige.pdf', four='Coffrets Prestige', t='F0635', num='CP-27-0412', dt='2027-11-27',
     ech='2027-11-27', l=[{'a': '623400', 'ht': C(750), 'r': 20}], ttc=C(900), conf=96, st='todo', kind='achat', paid='cb', ty='cadeaux', nd='cad', mg='LYO',
     lib='6 coffrets offerts aux chefs partenaires (150 € TTC chacun)', note='Au-delà de 73 € TTC par objet, par an et par bénéficiaire, la TVA des cadeaux n’est pas récupérable.')
s.pc('essence', src='client', by='M. Joseph', recu='2027-11-24', fn='ticket-station-des-brotteaux.jpg', four='Station des Brotteaux', t='F0629', num='SB-2027-55120', dt='2027-11-23',
     ech='2027-11-23', l=[{'a': '606140', 'ht': C(62.50), 'r': 20}], ttc=C(75), conf=90, st='todo', kind='achat', paid='cb', ty='carburant', nd='carb80', mg='LYO',
     lib='Essence de la voiture de service (véhicule de tourisme)', note='Essence ou gazole d’un véhicule de tourisme : TVA récupérable à 80 %.')
s.pc('hotelfdf', src='client', by='C. Ferrand', recu='2027-11-21', fn='facture-hotel-de-la-savane.pdf', four='Hôtel de la Savane', t='F0631', num='HS-1127', dt='2027-11-20',
     ech='2027-11-20', l=[{'a': '625600', 'ht': C(368.66), 'r': 8.5}], ttc=C(400), conf=97, st='todo', kind='achat', paid='cb', ty='hebergement', nd='heb', mg='FDF',
     lib='3 nuits à Fort-de-France (visite de la boutique et des fournisseurs)', note='Hébergement du dirigeant : TVA non récupérable, même dans les DOM.')
s.pc('bouchon', src='client', by='C. Ferrand', recu='2027-11-30', fn='note-restaurant-bouchon-des-halles.jpg', four='Restaurant Le Bouchon des Halles', t='F0633', num='BH-30112',
     dt='2027-11-29', ech='2027-11-29', l=[{'a': '625700', 'ht': C(127.27), 'r': 10}], ttc=C(140), conf=89, st='todo', kind='achat', paid='cb', ty='repas_receptions', mg='LYO',
     lib='Déjeuner avec le chef de l’Hôtel-restaurant Le Belvédère (commande de coffrets)')
s.let('LOY-11-LYO', '2027-11-02', 'Prélèvement loyer des Halles', 'PRLV SEPA SCI DES HALLES LOYER NOV')
s.let('LOY-11-FDF', '2027-11-02', 'Prélèvement loyer de Fort-de-France', 'PRLV SEPA SCI CARAIBES LOYER NOV')
for g, zs in ZMF.items():
    for i, z in enumerate(zs[:3]):
        s.bq('2027-11-%02d' % (8 + 7 * i), 'Remise carte bancaire du Z n°%d · %s' % (i + 1, s.mg_label(g)), [L('512000', d=z['cb']), L('511500', c=z['cb'])],
             'REMISE CB SEMAINE %d TPE %s' % (i + 1, g), z['cb'])
it, cap, _ = L_MF[10]
s.bq('2027-11-10', 'Échéance du prêt « agencement des boutiques »', [L('164000', d=cap), L('661100', d=it), L('512000', c=it + cap)], 'ECHEANCE PRET 33019 AGENCEMENTS', -(it + cap))
u, r_, s_ = s.social
s.bq('2027-11-15', 'Cotisations Urssaf d’octobre (DSN)', [L('431000', d=u), L('512000', c=u)], 'PRLV URSSAF DSN 10/2027', -u)
s.bq('2027-11-15', 'Retraite complémentaire d’octobre (DSN)', [L('437100', d=r_), L('512000', c=r_)], 'PRLV RETRAITE COMPLEMENTAIRE DSN 10/2027', -r_)
s.bq('2027-11-15', 'Prélèvement à la source d’octobre (DSN)', [L('442100', d=s_), L('512000', c=s_)], 'PRLV DGFIP PAS 10/2027', -s_)
s.let('MF-2027-0110', '2027-11-16', 'Règlement Brasserie des Terreaux MF-2027-0110', 'VIR SEPA BRASSERIE DES TERREAUX MF-2027-0110')
for g, zs in ZMF.items():
    dep = zs[0]['esp'] + zs[1]['esp']
    s.bq('2027-11-16', 'Dépôt des espèces des Z n°1 et n°2 · %s' % s.mg_label(g), [L('512000', d=dep), L('530000', c=dep)], 'VERSEMENT ESPECES %s' % g, dep)
t10 = s.tvap['M10']['L28']
if t10: s.bq('2027-11-24', 'TVA d’octobre 2027 (CA3 déposée le 21/11)', [L('445510', d=t10), L('512000', c=t10)], 'PRLV DGFIP TVA 10/2027', -t10)
s.let('CE-2027-11-0702', '2027-11-25', 'Prélèvement honoraires Cabinet Exemple', 'PRLV SEPA CABINET EXEMPLE HONORAIRES')
s.let('DDC-2027-10-552', '2027-11-26', 'Règlement Domaine des Coteaux DDC-2027-10-552', 'VIR SEPA DOMAINE DES COTEAUX DDC-2027-10-552')
s.bq('2027-11-30', 'Salaires de novembre (virements)', [L('421000', d=pt['net']), L('512000', c=pt['net'])], 'VIR SALAIRES NOVEMBRE 2027 (5 VIREMENTS)', -pt['net'])
s.todo('2027-11-20', 'CB HOTEL DE LA SAVANE FORT-DE-FRANCE', -C(400), {'k': 'piece', 'pc': s.pcs['hotelfdf']['id']})
s.todo('2027-11-23', 'CB STATION DES BROTTEAUX 23/11', -C(75), {'k': 'piece', 'pc': s.pcs['essence']['id']})
s.todo('2027-11-27', 'CB COFFRETS PRESTIGE 27/11', -C(900), {'k': 'piece', 'pc': s.pcs['coffrets']['id']})
s.todo('2027-11-29', 'CB LE BOUCHON DES HALLES 29/11', -C(140), {'k': 'piece', 'pc': s.pcs['bouchon']['id']})
for g, zs in ZMF.items():
    z = zs[3]; s.todo('2027-11-29', 'REMISE CB 22-28/11 TPE %s' % g, z['cb'], {'k': 'piece', 'pc': s.pcs['z4%s' % g]['id'], 'then': {'k': 'rule', 'a': '511500', 'r': 0, 'lab': 'Remise carte bancaire du Z n°4'}})
    s.todo('2027-11-30', 'VERSEMENT ESPECES %s' % g, zs[2]['esp'], {'k': 'rule', 'a': '530000', 'r': 0, 'lab': 'Dépôt des espèces du Z n°3'})
cbm = sum(z['cb'] for zs in ZMF.values() for z in zs[:4])
s.todo('2027-11-30', 'COMMISSIONS CB NOVEMBRE (2 TPE)', -rnd(cbm * 0.006), {'k': 'rule', 'a': '627800', 'r': 0, 'lab': 'Commissions carte bancaire'})
s.todo('2027-11-30', 'FRAIS TENUE DE COMPTE NOVEMBRE', -C(38), {'k': 'rule', 'a': '627000', 'r': 0, 'lab': 'Frais bancaires (règle habituelle)'})
for g, zs in ZMF.items():
    z = zs[4]; s.todo('2027-12-01', 'REMISE CB 29-30/11 TPE %s' % g, z['cb'], {'k': 'piece', 'pc': s.pcs['z5%s' % g]['id'], 'then': {'k': 'rule', 'a': '511500', 'r': 0, 'lab': 'Remise carte bancaire du Z n°5'}})
s.todo('2027-12-02', 'PRLV SEPA SCI DES HALLES LOYER DEC', -C(6240), {'k': 'rule', 'a': '613200', 'r': 20, 'lab': 'Loyer mensuel (bail commercial, quittance de décembre)', 't': 'F0611'})
SH['0702'] = s

# ---------------------------------------------------------------- contrôles
for d_, s in SH.items():
    opn = {'0641': SH_OPEN_ME, '0655': SH_OPEN_TM, '0702': SH_OPEN_MF}[d_]
    nov = [b for b in BANK if b['d'] == d_ and b['dt'] <= '2027-11-30']
    stmt = opn + sum(b['m'] for b in nov); book = bal(d_, '512000', '2027-11-30'); todo_ = sum(b['m'] for b in nov if b['st'] == 'todo')
    print('---', d_, 'rapprochement 30/11 : relevé', stmt / 100, 'compta', book / 100, 'à traiter', todo_ / 100)
    assert stmt - todo_ == book, d_
    td, tc = tb(d_, '2027-12-31'); assert td == tc, d_
    for m in range(1, 12): assert bal(d_, '512000', mend(m)) > 0, (d_, m)
    ca = -sum(bal(d_, a, '2027-11-30') for a in set(l['a'] for e in ENT if e['d'] == d_ for l in e['l']) if a.startswith('70'))
    res = -sum(bal(d_, a, '2027-11-30') for a in set(l['a'] for e in ENT if e['d'] == d_ for l in e['l']) if a[0] in '67')
    print('    CA au 30/11', ca / 100, 'résultat provisoire', res / 100, 'pièces en attente', len(s.pcs), 'registre', len(s.items), 'livre de police', len(s.lp))
SH_EXPORT = {
    'TI': {d_: s.ti for d_, s in SH.items()},
    'STMT': {'0641': SH_OPEN_ME, '0655': SH_OPEN_TM, '0702': SH_OPEN_MF},
    'TVAP': {d_: {k_: {kk: vv for kk, vv in F.items()} for k_, F in s.tvap.items()} for d_, s in SH.items()},
    'REG': {d_: s.items for d_, s in SH.items()}, 'LPX': {d_: s.lp for d_, s in SH.items()}, 'DEPV': {'0655': TM.dep},
    'PAIEX': {d_: s.paie_nov for d_, s in SH.items()}, 'ETABS': {d_: s.etabs for d_, s in SH.items()},
    'CRED': {'0655': TM.credit, '0702': MF.credit},
}
