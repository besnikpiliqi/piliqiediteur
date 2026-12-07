# =====================================================================
# 0633 SAS LEBRUN MOBILE — boutique de téléphonie : téléphones neufs et
# d'occasion (régime de la marge), pièces détachées, accessoires,
# réparations (bonus réparation), commissions d'opérateur, vente en ligne.
# TVA 2027 : CA3 trimestrielle (régime simplifié supprimé au 01/01/2027).
# Ce fichier est exécuté dans l'espace de noms de gen.py (helpers E, B, P, L, C...).
# =====================================================================
import random
T = '0633'
RNG = random.Random(633)
TI_T = {
    'C0201': 'Place de marché en ligne', 'C0204': 'SARL Transports Bellet', 'C0207': 'Cabinet infirmier des Lilas',
    'C0213': 'Opérateur Mobile Exemple', 'C0219': 'Éco-organisme (bonus réparation)',
    'F0301': 'Distrimobile France', 'F0304': 'Reconditionneur Atlantique', 'F0307': 'Mobilteile Großhandel GmbH',
    'F0310': 'Pacific Parts Ltd (Hong Kong)', 'F0312': 'Fret Express (transitaire)', 'F0315': 'Place de marché en ligne (Irlande)',
    'F0318': 'SCI du Commerce', 'F0320': 'Cabinet Exemple', 'F0322': 'Énergie Locale', 'F0324': 'Télécom Pro',
    'F0326': 'Caisse Pro Solutions', 'F0328': 'Assurance Commerce Plus', 'F0330': 'Emballages Express',
}
ACC_T = {
    '215500': 'Outillage industriel (atelier de réparation)', '281550': 'Amortissements de l’outillage',
    '445201': 'TVA due sur acquisitions intracommunautaires', '445202': 'TVA due sur services intracommunautaires (autoliquidation)',
    '445203': 'TVA due sur importations (autoliquidation)', '445662': 'TVA déductible sur acquisitions intracommunautaires',
    '445663': 'TVA déductible sur importations', '445713': 'TVA collectée sur la marge (biens d’occasion)',
    '467300': 'Éco-organisme : bonus réparation à recevoir', '603700': 'Variation des stocks de marchandises',
    '607300': 'Achats de téléphones neufs', '607400': 'Achats de téléphones d’occasion (régime de la marge)',
    '607500': 'Achats de pièces détachées', '607600': 'Achats d’accessoires', '616100': 'Assurance multirisque',
    '622800': 'Commissions de la place de marché', '624100': 'Transports sur achats et dédouanement',
    '628100': 'Abonnements (caisse certifiée, outils de diagnostic)', '706400': 'Réparations (main-d’œuvre et pièces)',
    '706500': 'Commissions des opérateurs (autofacturation)', '706600': 'Services (transfert de données, configuration)',
    '707300': 'Ventes de téléphones neufs', '707400': 'Ventes de téléphones d’occasion (régime de la marge)',
    '707500': 'Ventes d’accessoires', '707600': 'Ventes de pièces détachées',
}

# ---------------------------------------------------------------- à-nouveaux
an_entry(T, [
    ('101300', 0, C(15000)), ('106100', 0, C(1500)), ('106800', 0, C(36840)), ('120000', 0, C(37160)), ('164000', 0, C(24000)),
    ('207000', C(45000), 0), ('213500', C(36000), 0), ('281350', 0, C(12600)), ('215500', C(8400), 0), ('281550', 0, C(3360)),
    ('218300', C(6200), 0), ('281830', 0, C(3720)), ('275000', C(4400), 0), ('370000', C(52300), 0), ('467300', C(425), 0),
    ('530000', C(640), 0), ('401000', 0, C(18650)), ('428200', 0, C(2800)), ('438200', 0, C(1180)), ('431000', 0, C(2350)),
    ('437100', 0, C(760)), ('442100', 0, C(190)), ('444000', 0, C(1680)), ('445510', 0, C(3120)), ('455100', 0, C(14000)),
], "À-nouveaux au 1er janvier 2027 (bilan 2026 approuvé)")

IDX = {1: 0.92, 2: 0.85, 3: 0.95, 4: 0.93, 5: 0.97, 6: 1.0, 7: 1.05, 8: 0.98, 9: 1.12, 10: 1.03, 11: 1.08}
BASE_V = {'707300': 15500, '707500': 4600, '707600': 650, '706400': 7900, '706600': 950}
OCC_TTC, MRG, WEB = 7600, 0.32, 0.35
ENER_T = [310, 290, 260, 220, 190, 180, 200, 210, 200, 240, 240]
BRUT_T = 6400
L_T = loan(C(24000), 3.6, C(438), 12)
IS_T = C(1680)

def paie_t(brut_e):
    b = C(brut_e); sal = rnd(b * 0.22); pat = rnd(b * 0.19); net_av = b - sal
    pas = rnd((net_av + rnd(b * 0.9825 * 0.029)) * 0.021); net = net_av - pas
    su = rnd(sal * 0.70); pu = rnd(pat * 0.80)
    lines = [L('641100', d=b), L('645100', d=pu), L('645300', d=pat - pu), L('421000', c=net), L('431000', c=su + pu),
             L('437100', c=sal - su + pat - pu), L('442100', c=pas)]
    return lines, dict(brut=b, net=net, urssaf=su + pu, retraite=sal - su + pat - pu, pas=pas, sal=sal, pat=pat)

INV_T = {}
def t_buy(num, date, t, lib, parts, ech, src='pa', rc=None, acc_t='401000', s='d', immo=False, **kw):
    """parts : [(compte, HT €, taux)] ; rc = 'aic' | 'ue' | 'imp' pour l'autoliquidation."""
    lines = []; tot = 0
    for acc, ht, r in parts:
        h = C(ht); t_ = tv(h, r) if r else 0
        lines.append(L(acc, d=h, r=r or None))
        if rc and t_:
            ded = {'aic': '445662', 'ue': '445660', 'imp': '445663'}[rc]; due = {'aic': '445201', 'ue': '445202', 'imp': '445203'}[rc]
            lines.append(L(ded, d=t_, r=r)); lines.append(L(due, c=t_, r=r, b=h)); tot += h
        else:
            if t_: lines.append(L('445620' if immo else '445660', d=t_, r=r))
            tot += h + t_
    lines.append(L(acc_t, c=tot, t=t if s == 'd' else None, ech=ech if s == 'd' else None))
    e = E(T, 'AC', date, num, '%s · %s' % (TI_T[t], lib) if t else lib, lines, src=src, s=s, **kw)
    INV_T[num] = e; return e

def t_sale(num, date, t, lib, parts, ech, src='piliqi'):
    lines = []; ht = 0
    for acc, v in parts:
        h = C(v); ht += h; lines.append(L(acc, c=h, r=20))
    t20 = tv(ht, 20); lines.append(L('445712', c=t20, r=20))
    lines.insert(0, L('411000', d=ht + t20, t=t, ech=ech))
    e = E(T, 'VT', date, num, '%s · %s' % (TI_T[t], lib), lines, src=src)
    INV_T[num] = e; return e

def t_op(m, date, num, ht, s='cu', detail=False):
    h = C(ht); tva = tv(h, 20)
    e = E(T, 'VT', date, num, 'Opérateur Mobile Exemple · commissions sur les abonnements de %s (autofacturation)' % MOIS[m],
          [L('411000', d=h + tva, t='C0213' if detail else None, ech='2027-11-25' if detail else None), L('706500', c=h, r=20), L('445712', c=tva, r=20)],
          s=s, src='af')
    INV_T[num] = e; return e

# ---------------------------------------------------------------- 2027 : janvier à octobre (récapitulatifs mensuels)
st = dict(op_prev=0, bonus_prev=C(425), social=(C(2350), C(760), C(190)), tvaq={}, ap_an=C(18650))
OCT_DM = (7450, 380)    # facture Distrimobile du 28/10, ouverte au 31/10 (détaillée)
TVAQ_T = {}

def quarter_figures(q):
    ms = set('2027-%02d' % m for m in range(3 * q - 2, 3 * q + 1))
    base = 0; mb = 0; bb = defaultdict(int); due = defaultdict(int); ded = defaultdict(int)
    for e in ENT:
        if e['d'] != T or e.get('liq') or e['dt'][:7] not in ms: continue
        for l in e['l']:
            a = l['a']; v = l.get('c', 0) - l.get('d', 0)
            if a.startswith('70') and l.get('r'): base += v
            if a == '445713': mb += l.get('mb', 0) if l.get('c') else -l.get('mb', 0)
            if a in ('445712', '445713', '445201', '445202', '445203'): due[a] += v
            if a in ('445201', '445202', '445203'): bb[a] += l.get('b', 0) if l.get('c') else -l.get('b', 0)
            if a in ('445660', '445662', '445663', '445620'): ded[a] -= v
    L16 = sum(due.values()); L19 = ded['445620']; L20 = ded['445660'] + ded['445662'] + ded['445663']; L23 = L19 + L20
    return dict(A1=base + mb, mb=mb, A3=bb['445202'], A4=bb['445203'], B2=bb['445201'], L08b=base + mb + bb['445202'] + bb['445203'] + bb['445201'],
                L16=L16, L17=due['445201'], L19=L19, L20=L20, L23=L23, L24=ded['445663'], L28=max(0, L16 - L23), L25=max(0, L23 - L16), due=dict(due), ded=dict(ded))

for m in range(1, 11):
    me = mend(m); k = IDX[m]
    # ventes (Z de caisse, ventes en ligne, petites factures) : récapitulatif
    parts = {a: C(round(v * k, -1)) for a, v in BASE_V.items()}
    ht = sum(parts.values()); t20 = tv(ht, 20)
    occ = C(round(OCC_TTC * k, -1)); mttc = rnd(occ * MRG); tvam = rnd(mttc / 6.0); mbase = mttc - tvam
    bonus = int(round(18 * k)) * 2500
    tot = ht + t20 + occ; web = rnd(occ * WEB); store = tot - web; esp = rnd(store * 0.08); cb = store - esp - bonus
    lines = [L('411000', d=web), L('530000', d=esp), L('511500', d=cb), L('467300', d=bonus)]
    lines += [L(a, c=v, r=20) for a, v in parts.items()]
    lines += [L('445712', c=t20, r=20), L('707400', c=occ - tvam), L('445713', c=tvam, r=20, mb=mbase)]
    E(T, 'VT', me, 'VT-%02d' % m, 'Ventes de %s 2027 · récapitulatif des Z de caisse, des ventes en ligne et des factures' % MOIS[m], lines, s='cu', src='z')
    # commissions de l'opérateur (autofacturation) : payées le mois suivant
    op = round(1150 * k, -1)
    if m < 10: t_op(m, me, 'AF-OPE-%02d-2027' % m, op)
    # achats et frais (fournisseurs français, TVA 20 %)
    neuf = round(11800 * k, -1); acc_ = round(1700 * k, -1)
    if m == 10: neuf -= OCT_DM[0]; acc_ -= OCT_DM[1]
    pur = [('607300', neuf, 20), ('607600', acc_, 20), ('607500', round(1300 * k, -1), 20), ('607400', round(2000 * k, -1), 0),
           ('613200', 2300, 20), ('606100', ENER_T[m - 1], 20), ('626000', 85, 20), ('628100', 129, 20), ('623000', 350, 20),
           ('602200', 120, 20), ('622600', 780, 20), ('624100', 90, 20), ('616100', 165, 0)]
    e_p = t_buy('AC-%02d' % m, me, None, 'Achats et frais de %s 2027 · récapitulatif (%d factures)' % (MOIS[m], 24 + m % 5), pur, None, s='cu')
    pur_ttc = sum(l.get('c', 0) for l in e_p['l'] if l['a'] == '401000')
    # acquisitions intracommunautaires (Allemagne) et importations (Hong Kong) : TVA autoliquidée
    aic = t_buy('AIC-%02d' % m, me, None, 'Mobilteile Großhandel GmbH · pièces et accessoires de %s (acquisition intracommunautaire)' % MOIS[m],
                [('607500', round(900 * k, -1), 20)], None, rc='aic', s='cu')
    aic_ht = sum(l.get('c', 0) for l in aic['l'] if l['a'] == '401000')
    imp_ht = 0
    if m % 2 == 0:
        imp = t_buy('IMP-%02d' % m, me, None, 'Pacific Parts Ltd · écrans et batteries (importation, TVA autoliquidée)', [('607500', 1400, 20)], None, rc='imp', s='cu')
        imp_ht = sum(l.get('c', 0) for l in imp['l'] if l['a'] == '401000')
    com = rnd(web * 0.12)
    t_buy('COM-%02d' % m, me, None, 'Place de marché en ligne (Irlande) · commissions de %s (autoliquidation)' % MOIS[m], [('622800', com / 100.0, 20)], None, rc='ue', s='cu')
    # rachats aux particuliers (livre de police) : payés comptant
    rach = C(round(2700 * k, -1)); r_esp = rnd(rach * 0.30)
    E(T, 'AC', me, 'LP-%02d' % m, 'Rachats de téléphones aux particuliers de %s 2027 · livre de police' % MOIS[m],
      [L('607400', d=rach), L('512000', c=rach - r_esp), L('530000', c=r_esp)], s='cu', src='piliqi')
    # investissement de mars : station de micro-soudure
    inv_ttc = 0
    if m == 3:
        e_i = t_buy('MSD-2027-031', '2027-03-18', None, 'Station de micro-soudure et de diagnostic', [('215500', 3200, 20)], None, acc_t='404000', s='d', immo=True)
        inv_ttc = sum(l.get('c', 0) for l in e_i['l'] if l['a'] == '404000')
    # paie (journal du prestataire)
    pl, pt = paie_t(BRUT_T)
    E(T, 'PA', me, 'PA-%02d' % m, 'Paie de %s 2027 · journal de paie du prestataire (3 salariés)' % MOIS[m], pl)
    # affectation du résultat 2026
    if m == 6:
        E(T, 'OD', '2027-06-29', 'AG-2026', 'Affectation du résultat 2026 (décisions des associés du 29/06/2027) : en réserves',
          [L('120000', d=C(37160)), L('106800', c=C(37160))])
    # liquidation de la TVA trimestrielle
    if m in (3, 6, 9):
        q = m // 3; F = quarter_figures(q)
        ll = [L(a, d=v) for a, v in F['due'].items() if v] + [L(a, c=v) for a, v in F['ded'].items() if v]
        if F['L28']: ll.append(L('445510', c=F['L28']))
        E(T, 'OD', me, 'TVA-T%d' % q, 'Liquidation de la TVA du %s trimestre 2027 (CA3 trimestrielle)' % ('1er' if q == 1 else '%de' % q), ll, liq=1)
        F['dep'] = {1: '2027-04-15', 2: '2027-07-13', 3: '2027-10-14'}[q]; F['ech'] = {1: '2027-04-19', 2: '2027-07-19', 3: '2027-10-19'}[q]
        F['acc'] = 'TVA-0633-%d27-%04d' % (q, 3100 + q * 17)
        TVAQ_T['T%d' % q] = F; st['tvaq'][m + 1] = F['L28']
    # banque (compte partagé : opérations récapitulées pour janvier à octobre)
    inflow = [L('511500', c=cb), L('530000', c=esp - r_esp), L('411000', c=web)]
    if st['op_prev']: inflow.append(L('411000', c=st['op_prev']))
    inflow.append(L('467300', c=st['bonus_prev']))
    st['op_prev'] = C(op) + tv(C(op), 20) if m < 10 else 0
    st['bonus_prev'] = bonus
    outflow = [L('401000', d=pur_ttc + aic_ht + imp_ht + com + (st['ap_an'] if m == 1 else 0))]
    if inv_ttc: outflow.append(L('404000', d=inv_ttc))
    outflow.append(L('421000', d=pt['net']))
    u, r_, s_ = st['social']; outflow += [L('431000', d=u), L('437100', d=r_), L('442100', d=s_)]
    st['social'] = (pt['urssaf'], pt['retraite'], pt['pas'])
    if m in st['tvaq']: outflow.append(L('445510', d=st['tvaq'][m]))
    if m == 5: outflow += [L('445510', d=C(3120)), L('444000', d=C(1680))]
    if m in (3, 6, 9): outflow.append(L('444000', d=IS_T))
    it, cap, _ = L_T[m - 1]; outflow += [L('164000', d=cap), L('661100', d=it)]
    outflow += [L('627800', d=rnd(cb * 0.006)), L('627000', d=C(22))]
    tin = sum(l.get('c', 0) for l in inflow); tout = sum(l.get('d', 0) for l in outflow)
    E(T, 'BQ', me, 'BQ-%02d' % m, 'Banque · opérations de %s 2027 (compte partagé, rapproché au fil de l’eau)' % MOIS[m],
      [L('512000', d=tin)] + inflow + outflow + [L('512000', c=tout)], s='cu')
    if m == 10: st['bonus_oct'] = bonus

# facture Distrimobile d'octobre, ouverte au 31/10
t_buy('DM-2027-10-0298', '2027-10-28', 'F0301', 'Téléphones neufs et accessoires (réassort d’octobre)', [('607300', OCT_DM[0], 20), ('607600', OCT_DM[1], 20)], '2027-11-12')
oct_social = st['social']; pl10 = None
T_STMT_OPEN = bal(T, '512000', '2027-10-31')
print('--- 0633 au 31/10 : banque', T_STMT_OPEN / 100, 'caisse', bal(T, '530000', '2027-10-31') / 100, '511500', bal(T, '511500', '2027-10-31'),
      '411', bal(T, '411000', '2027-10-31'), '467300', bal(T, '467300', '2027-10-31') / 100, '445510', bal(T, '445510', '2027-10-31'))
for m in range(1, 11): print(' banque fin', MOIS[m], bal(T, '512000', mend(m)) / 100)
for q, F in TVAQ_T.items(): print(' TVA', q, 'A1', F['A1'] / 100, 'marge HT', F['mb'] / 100, 'B2', F['B2'] / 100, 'A3', F['A3'] / 100, 'A4', F['A4'] / 100, 'net', F['L28'] / 100)
assert bal(T, '445510', '2027-10-31') == 0 and bal(T, '411000', '2027-10-31') == 0

# ---------------------------------------------------------------- registre IMEI et livre de police
def luhn(p):
    s = 0
    for i, ch in enumerate(reversed(p)):
        d_ = int(ch)
        if i % 2 == 0:
            d_ *= 2
            if d_ > 9: d_ -= 9
        s += d_
    return str((10 - s % 10) % 10)
TACS = ['35391211', '35685310', '35208614', '35467011', '86475104', '35260973', '35332911', '35909414']
def imei():
    p = RNG.choice(TACS) + '%06d' % RNG.randint(0, 999999)
    return p + luhn(p)

SELL = [  # vendeurs particuliers (fictifs)
    ('M.', 'MARTIN', 'Hugo', '14 rue des Lilas, 69100 Villeurbanne'), ('Mme', 'BENALI', 'Sofia', '3 allée des Cerisiers, 69200 Vénissieux'),
    ('M.', 'NGUYEN', 'Thomas', '27 avenue Jean-Jaurès, 69007 Lyon'), ('Mme', 'LEFÈVRE', 'Camille', '8 place Bellecour, 69002 Lyon'),
    ('M.', 'DIALLO', 'Moussa', '41 rue de la République, 69500 Bron'), ('Mme', 'ROSSI', 'Elena', '5 chemin des Vignes, 69300 Caluire-et-Cuire'),
    ('M.', 'GARCIA', 'Lucas', '19 rue Paul-Bert, 69003 Lyon'), ('Mme', 'PETIT', 'Manon', '2 impasse des Tilleuls, 69120 Vaulx-en-Velin'),
    ('M.', 'FONTAINE', 'Léo', '66 cours Émile-Zola, 69100 Villeurbanne'), ('Mme', 'HADDAD', 'Yasmine', '12 rue Garibaldi, 69006 Lyon'),
    ('M.', 'FAURE', 'Nathan', '9 rue du Moulin, 69800 Saint-Priest'), ('Mme', 'BERNARD', 'Chloé', '30 boulevard des Belges, 69006 Lyon'),
    ('M.', 'ROBIN', 'Adam', '4 rue Victor-Hugo, 69160 Tassin-la-Demi-Lune'), ('Mme', 'CHEVALIER', 'Lina', '22 rue Pasteur, 69100 Villeurbanne'),
    ('M.', 'GIRARD', 'Rayan', '15 avenue Berthelot, 69007 Lyon'), ('Mme', 'LAMBERT', 'Zoé', '7 rue des Écoles, 69200 Vénissieux'),
    ('M.', 'ROUSSEL', 'Noah', '58 rue Marietton, 69009 Lyon'), ('Mme', 'BLANC', 'Jade', '11 rue Tronchet, 69006 Lyon'),
    ('M.', 'GUÉRIN', 'Ethan', '3 rue du Lac, 69003 Lyon'), ('Mme', 'BOYER', 'Louise', '26 avenue de Saxe, 69003 Lyon'),
    ('M.', 'MULLER', 'Gabriel', '40 rue Duguesclin, 69006 Lyon'), ('Mme', 'COLIN', 'Alice', '17 rue Dedieu, 69100 Villeurbanne'),
    ('M.', 'BRUN', 'Sacha', '6 rue de Créqui, 69006 Lyon'), ('Mme', 'GAUTHIER', 'Léna', '13 rue Pierre-Corneille, 69006 Lyon'),
]
PIDS = [('Carte nationale d’identité', 'Préfecture du Rhône'), ('Passeport', 'Préfecture du Rhône'), ('Titre de séjour', 'Préfecture du Rhône'), ('Permis de conduire', 'Préfecture du Rhône')]
def pid_num(nat):
    al = 'ABCDEFGHJKLMNPRSTUVWXYZ0123456789'
    if nat.startswith('Passeport'): return '%02d%s%s%05d' % (RNG.randint(14, 26), RNG.choice('ABCDEFGHJK'), RNG.choice('ABCDEFGHJK'), RNG.randint(0, 99999))
    return ''.join(RNG.choice(al) for _ in range(9))

# (n°, date, heure, modèle, grade, prix, paiement, statut, date vente, prix vente TTC, canal, frais HT)
RACH = [
    ('2027-127', '2027-10-02', '10:14', 'iPhone 11 · 128 Go · noir', 'B', 170, 'esp', 'vendu', '2027-11-04', 289, 'etab', 0),
    ('2027-128', '2027-10-04', '15:32', 'Galaxy S20 FE · 128 Go · bleu', 'B', 120, 'vir', 'vendu', '2027-11-06', 199, 'web', 0),
    ('2027-129', '2027-10-07', '11:05', 'iPhone 12 Pro · 128 Go · graphite', 'A', 330, 'vir', 'vendu', '2027-11-13', 489, 'etab', 0),
    ('2027-130', '2027-10-09', '17:48', 'Pixel 6a · 128 Go · sauge', 'B', 110, 'esp', 'vendu', '2027-11-10', 189, 'etab', 0),
    ('2027-131', '2027-10-12', '14:20', 'iPhone SE (2022) · 64 Go · blanc', 'C', 90, 'esp', 'vendu', '2027-11-18', 159, 'web', 0),
    ('2027-132', '2027-10-15', '10:41', 'Galaxy S21+ · 256 Go · argent', 'A', 210, 'vir', 'stock', None, None, None, 0),
    ('2027-133', '2027-10-18', '16:03', 'iPhone 12 mini · 64 Go · vert', 'B', 150, 'esp', 'vendu', '2027-11-22', 139, 'etab', 0),
    ('2027-134', '2027-10-21', '12:27', 'Galaxy Z Flip3 · 128 Go · crème', 'C', 140, 'vir', 'atelier', None, None, None, 3500),
    ('2027-135', '2027-10-23', '11:56', 'iPhone 13 · 256 Go · lumière stellaire', 'A', 390, 'vir', 'vendu', '2027-11-24', 559, 'web', 0),
    ('2027-136', '2027-10-26', '18:10', 'Xiaomi 12 · 256 Go · gris', 'B', 160, 'esp', 'vendu', '2027-11-27', 249, 'etab', 0),
    ('2027-137', '2027-10-28', '09:52', 'iPhone 11 · 64 Go · violet', 'C', 110, 'esp', 'stock', None, None, None, 0),
    ('2027-138', '2027-10-30', '15:15', 'Galaxy A52s · 128 Go · noir', 'B', 95, 'esp', 'vendu', '2027-11-29', 169, 'etab', 0),
    ('2027-139', '2027-11-02', '10:36', 'iPhone 12 · 64 Go · noir', 'B', 210, 'esp', 'vendu', '2027-11-20', 329, 'etab', 0),
    ('2027-140', '2027-11-04', '14:08', 'Galaxy S21 · 128 Go · gris', 'B', 165, 'vir', 'vendu', '2027-11-16', 259, 'web', 0),
    ('2027-141', '2027-11-05', '11:22', 'iPhone 13 · 128 Go · minuit', 'A', 340, 'vir', 'vendu', '2027-11-25', 499, 'etab', 0),
    ('2027-142', '2027-11-06', '16:45', 'Redmi Note 11 · 128 Go · gris', 'C', 60, 'esp', 'vendu', '2027-11-12', 109, 'etab', 0),
    ('2027-143', '2027-11-09', '09:58', 'iPhone 11 · 64 Go · blanc', 'B', 150, 'esp', 'atelier', None, None, None, 1800),
    ('2027-144', '2027-11-12', '17:30', 'Pixel 7 · 128 Go · obsidienne', 'A', 230, 'vir', 'vendu', '2027-11-28', 349, 'web', 0),
    ('2027-145', '2027-11-16', '12:12', 'iPhone 14 · 128 Go · bleu', 'A', 450, 'vir', 'stock', None, None, None, 0),
    ('2027-146', '2027-11-19', '15:50', 'Galaxy A53 · 128 Go · bleu', 'B', 110, 'esp', 'vendu', '2027-11-30', 179, 'etab', 0),
    ('2027-147', '2027-11-26', '16:42', 'iPhone 13 mini · 128 Go · rose', 'B', 280, 'vir', 'stock', None, None, None, 0),
    ('2027-148', '2027-11-27', '10:05', 'iPad (9e génération) · 64 Go · Wi-Fi', 'B', 170, 'vir', 'stock', None, None, None, 0),
    ('2027-149', '2027-11-29', '18:21', 'Galaxy S22 · 128 Go · vert', 'A', 260, 'vir', 'stock', None, None, None, 0),
    ('2027-150', '2027-11-30', '11:47', 'iPhone XR · 64 Go · rouge', 'C', 90, 'esp', 'stock', None, None, None, 0),
]
# reconditionneur (factures sous le régime de la marge, sans TVA) : (facture, date, modèle, grade, prix, statut, date vente, prix vente, canal)
RECO = [
    ('RA-27-0844', '2027-10-14', 'iPhone 12 · 128 Go · bleu', 'A', 290, 'vendu', '2027-11-03', 419, 'web'),
    ('RA-27-0844', '2027-10-14', 'iPhone 11 · 128 Go · rouge', 'A', 230, 'vendu', '2027-11-07', 339, 'etab'),
    ('RA-27-0844', '2027-10-14', 'Galaxy S21 FE · 128 Go · olive', 'A', 200, 'vendu', '2027-11-15', 299, 'etab'),
    ('RA-27-0844', '2027-10-14', 'iPhone XS · 64 Go · or', 'B', 150, 'vendu', '2027-11-21', 229, 'web'),
    ('RA-27-0844', '2027-10-14', 'Pixel 6 · 128 Go · noir', 'A', 210, 'stock', None, None, None),
    ('RA-27-0844', '2027-10-14', 'iPhone 13 · 128 Go · rose', 'A', 540, 'vendu', '2027-11-19', 679, 'etab'),
    ('RA-27-0912', '2027-11-09', 'iPhone 12 · 64 Go · blanc', 'A', 270, 'vendu', '2027-11-17', 399, 'etab'),
    ('RA-27-0912', '2027-11-09', 'iPhone 12 · 64 Go · noir', 'B', 240, 'stock', None, None, None),
    ('RA-27-0912', '2027-11-09', 'Galaxy S22 · 128 Go · noir', 'A', 300, 'vendu', '2027-11-23', 419, 'web'),
    ('RA-27-0912', '2027-11-09', 'iPhone 13 · 128 Go · minuit', 'B', 420, 'stock', None, None, None),
    ('RA-27-0912', '2027-11-09', 'Galaxy A54 · 128 Go · lime', 'A', 210, 'stock', None, None, None),
    ('RA-27-0912', '2027-11-09', 'iPhone 11 · 128 Go · noir', 'A', 250, 'vendu', '2027-11-26', 349, 'etab'),
    ('RA-27-0912', '2027-11-09', 'iPhone SE (2022) · 128 Go · minuit', 'A', 190, 'stock', None, None, None),
    ('RA-27-0912', '2027-11-09', 'iPhone 14 Pro · 128 Go · violet', 'A', 600, 'stock', None, None, None),
]
NEUF = [  # (facture, date, modèle, prix HT, statut, date vente, prix vente TTC)
    ('DM-2027-11-0331', '2027-11-03', 'iPhone 15 · 128 Go · noir', 690, 'vendu', '2027-11-06', 869),
    ('DM-2027-11-0331', '2027-11-03', 'Galaxy S24 · 256 Go · onyx', 610, 'stock', None, None),
    ('DM-2027-11-0331', '2027-11-03', 'Redmi Note 13 · 128 Go · noir', 165, 'vendu', '2027-11-12', 229),
    ('DM-2027-11-0364', '2027-11-17', 'Pixel 8 · 128 Go · noisette', 520, 'stock', None, None),
    ('DM-2027-11-0364', '2027-11-17', 'iPhone 15 · 128 Go · bleu', 690, 'stock', None, None),
    ('DM-2027-11-0364', '2027-11-17', 'Galaxy A35 · 128 Go · lilas', 245, 'vendu', '2027-11-27', 329),
]
def zof(dt):
    dd = int(dt[8:10])
    return 'Z-11-%d' % (1 if dd <= 7 else 2 if dd <= 14 else 3 if dd <= 21 else 4 if dd <= 28 else 5)
def mtva(pa, pv):
    mg = pv - pa
    if mg <= 0: return 0, 0
    t_ = rnd(mg / 6.0); return t_, mg - t_

IMEI_T = []; LP_T = []
for i, (n, dt, hh, mod, gr, pa, pay, st_, dv, pv, ch, fr) in enumerate(RACH):
    civ, nom, pre, dom = SELL[i]
    nat, aut = PIDS[0 if i % 5 not in (2, 4) else (1 if i % 5 == 2 else 2)]
    pid = {'nat': nat, 'num': pid_num(nat), 'dt': '20%02d-%02d-%02d' % (16 + i % 9, 1 + i % 12, 3 + i % 25), 'aut': aut}
    im = imei(); iid = 'i' + n[-3:]
    LP_T.append({'n': n, 'dt': dt, 'h': hh, 'obj': ('Tablette ' if mod.startswith('iPad') else 'Smartphone ') + mod, 'imei': im, 'etat': {'A': 'Très bon état', 'B': 'Bon état (rayures légères)', 'C': 'État correct (traces d’usure)'}[gr],
                 'prix': C(pa), 'pay': pay, 'v': {'civ': civ, 'nom': nom, 'pre': pre, 'qual': 'Particulier', 'dom': dom, 'pid': None if n == '2027-147' else pid},
                 'sig': 1, 'chk': 1, 'im': iid})
    o = {'id': iid, 'imei': im, 'mod': mod, 'gr': gr, 'orig': 'part', 'ref': 'LP ' + n, 'lp': n, 'dtA': dt, 'pa': C(pa), 'fr': C(fr / 100.0) if fr else 0,
         'st': st_, 'reg': 'marge'}
    if st_ == 'vendu':
        t_, b_ = mtva(C(pa), C(pv)); o.update(dtV=dv, pv=C(pv), ch=ch, tva=t_, mb=b_, z=zof(dv) if ch == 'etab' else ('PDM-11-A' if int(dv[8:10]) <= 15 else 'PDM-11-B'))
    if n == '2027-145': o['res'] = 'Réservé pour un client jusqu’au 06/12'
    IMEI_T.append(o)
for j, (f_, dt, mod, gr, pa, st_, dv, pv, ch) in enumerate(RECO):
    o = {'id': 'r%02d' % (j + 1), 'imei': imei(), 'mod': mod, 'gr': gr, 'orig': 'reco', 'four': 'Reconditionneur Atlantique', 'ref': f_, 'dtA': dt, 'pa': C(pa), 'fr': 0, 'st': st_, 'reg': 'marge'}
    if st_ == 'vendu':
        t_, b_ = mtva(C(pa), C(pv)); o.update(dtV=dv, pv=C(pv), ch=ch, tva=t_, mb=b_, z=zof(dv) if ch == 'etab' else ('PDM-11-A' if int(dv[8:10]) <= 15 else 'PDM-11-B'))
    IMEI_T.append(o)
IMEI_T.append({'id': 'p01', 'imei': imei(), 'mod': 'Galaxy S23 · 256 Go · reconditionné', 'gr': 'A', 'orig': 'pro', 'four': 'Distrimobile France', 'ref': 'DM-2027-10-0298',
               'dtA': '2027-10-28', 'pa': C(380), 'fr': 0, 'st': 'stock', 'reg': 'normal', 'note': 'Acheté à un professionnel avec une facture de TVA : il se revend avec la TVA sur le prix total, pas sous le régime de la marge.'})
for j, (f_, dt, mod, pa, st_, dv, pv) in enumerate(NEUF):
    o = {'id': 'n%02d' % (j + 1), 'imei': imei(), 'mod': mod, 'gr': 'Neuf', 'orig': 'neuf', 'four': 'Distrimobile France', 'ref': f_, 'dtA': dt, 'pa': C(pa), 'fr': 0, 'st': st_, 'reg': 'normal'}
    if st_ == 'vendu': o.update(dtV=dv, pv=C(pv), ch='etab', z=zof(dv))
    IMEI_T.append(o)
# un téléphone en stock depuis plus de 90 jours (dépréciation à étudier)
IMEI_T.append({'id': 'r00', 'imei': imei(), 'mod': 'Galaxy Note 20 · 256 Go · bronze', 'gr': 'B', 'orig': 'reco', 'four': 'Reconditionneur Atlantique', 'ref': 'RA-27-0611',
               'dtA': '2027-06-11', 'pa': C(260), 'fr': 0, 'st': 'stock', 'reg': 'marge'})
assert len(set(o['imei'] for o in IMEI_T)) == len(IMEI_T)

# ---------------------------------------------------------------- novembre 2027 : ventes
NOVK = IDX[11]
B2B = {'707300': 3900, '707500': 180, '706400': 238, '706600': 40}
MTOT = {a: C(round(v * NOVK, -1)) - C(B2B.get(a, 0)) for a, v in BASE_V.items()}
W = [7, 7, 7, 7, 2]; BON = [5, 4, 6, 5, 2]
ZPER = [('2027-11-07', '01 au 07/11'), ('2027-11-14', '08 au 14/11'), ('2027-11-21', '15 au 21/11'), ('2027-11-28', '22 au 28/11'), ('2027-11-30', '29 et 30/11')]
ZT = []
for i in range(5):
    if i == 3: parts = {a: MTOT[a] - sum(z['parts'][a] for z in ZT) - C(round(MTOT[a] / 100.0 * 2 / 30, -1)) for a in MTOT}
    elif i == 4: parts = {a: C(round(MTOT[a] / 100.0 * 2 / 30, -1)) for a in MTOT}
    else: parts = {a: C(round(MTOT[a] / 100.0 * W[i] / 30, -1)) for a in MTOT}
    zid = 'Z-11-%d' % (i + 1)
    items = [o for o in IMEI_T if o.get('z') == zid and o['reg'] == 'marge']
    occ = {'ttc': sum(o['pv'] for o in items), 'tva': sum(o['tva'] for o in items), 'mb': sum(o['mb'] for o in items), 'items': [o['id'] for o in items]}
    ht = sum(parts.values()); t20 = tv(ht, 20); tot = ht + t20 + occ['ttc']; bonus = BON[i] * 2500
    esp = rnd((tot - bonus) * 0.08); cb = tot - bonus - esp
    ZT.append(dict(n=i + 1, num=zid, dt=ZPER[i][0], per=ZPER[i][1], parts=parts, ht=ht, t20=t20, occ=occ, bonus=bonus, nb=BON[i], esp=esp, cb=cb, tot=tot))
def z_lines(z):
    lines = [L('530000', d=z['esp']), L('511500', d=z['cb']), L('467300', d=z['bonus'])]
    lines += [L(a, c=v, r=20) for a, v in z['parts'].items()]
    lines += [L('445712', c=z['t20'], r=20), L('707400', c=z['occ']['ttc'] - z['occ']['tva']), L('445713', c=z['occ']['tva'], r=20, mb=z['occ']['mb'])]
    return lines
for z in ZT[:3]:
    E(T, 'VT', z['dt'], z['num'], 'Z de caisse du %s (boutique et atelier)' % z['per'], z_lines(z), src='z')
# ventes en ligne (place de marché) : relevés de quinzaine
PDM = {}
for key, per, dt in (('PDM-11-A', 'du 1er au 15/11', '2027-11-15'), ('PDM-11-B', 'du 16 au 30/11', '2027-11-30')):
    items = [o for o in IMEI_T if o.get('z') == key]
    ttc = sum(o['pv'] for o in items); tva_ = sum(o['tva'] for o in items); mb_ = sum(o['mb'] for o in items)
    E(T, 'VT', dt, key, 'Place de marché en ligne · ventes %s (%d téléphones d’occasion, régime de la marge)' % (per, len(items)),
      [L('411000', d=ttc, t='C0201', ech='2027-11-16' if key.endswith('A') else '2027-12-01'), L('707400', c=ttc - tva_), L('445713', c=tva_, r=20, mb=mb_)], src='pdm')
    PDM[key] = dict(ttc=ttc, com=rnd(ttc * 0.12), n=len(items))
t_sale('LM2027-0141', '2027-11-05', 'C0204', 'Flotte de 6 smartphones professionnels et coques', [('707300', 3900), ('707500', 180)], '2027-12-05')
t_sale('LM2027-0142', '2027-11-18', 'C0207', 'Remplacement de 2 écrans et transfert des données', [('706400', 238), ('706600', 40)], '2027-12-18')
t_op(10, '2027-11-08', 'AF-OPE-10-2027', 1210, s='d', detail=True)

# ---------------------------------------------------------------- novembre 2027 : achats comptabilisés
t_buy('SCI-LOY-11-2027', '2027-11-01', 'F0318', 'Loyer de la boutique, novembre', [('613200', 2300, 20)], '2027-11-02')
t_buy('CPS-2711', '2027-11-01', 'F0326', 'Caisse certifiée et outils de diagnostic, novembre', [('628100', 129, 20)], '2027-11-05')
t_buy('ACP-2027-11', '2027-11-01', 'F0328', 'Assurance multirisque boutique et stock, novembre', [('616100', 165, 0)], '2027-11-05')
t_buy('DM-2027-11-0331', '2027-11-03', 'F0301', 'Téléphones neufs (14) et accessoires', [('607300', 9860, 20), ('607600', 480, 20)], '2027-12-03')
t_buy('EL-2027-130522', '2027-11-05', 'F0322', 'Électricité de la boutique, octobre', [('606100', 240, 20)], '2027-11-20')
t_buy('RA-27-0912', '2027-11-09', 'F0304', '8 smartphones reconditionnés (régime particulier, biens d’occasion)', [('607400', 2480, 0)], '2027-11-19')
t_buy('PP-HK-2027-118', '2027-11-12', 'F0310', 'Écrans OLED et batteries · importation, DAU 27FRL6930001847, TVA autoliquidée', [('607500', 2960, 20)], '2027-11-12', src='client', rc='imp')
t_buy('DM-2027-11-0364', '2027-11-17', 'F0301', 'Téléphones neufs (9)', [('607300', 6240, 20)], '2027-12-17')
t_buy('CE-2027-11-0633', '2027-11-18', 'F0320', 'Honoraires de novembre (forfait mensuel)', [('622600', 780, 20)], '2027-11-25')
t_buy('TP-11-2027-LM', '2027-11-20', 'F0324', 'Téléphonie et internet de la boutique, novembre', [('626000', 85, 20)], '2027-11-28')
# rachats de novembre (saisis par la boutique dans le livre de police de Piliqi)
RACH_E = {}
for lp in LP_T:
    if lp['dt'] < '2027-11-01': continue
    e = E(T, 'AC', lp['dt'], 'LP-' + lp['n'], 'Rachat à un particulier · livre de police n° %s · %s' % (lp['n'], lp['obj']),
          [L('607400', d=lp['prix']), L('512000' if lp['pay'] == 'vir' else '530000', c=lp['prix'])], src='piliqi')
    RACH_E[lp['n']] = e
plt, ptt = paie_t(BRUT_T)
E(T, 'PA', '2027-11-30', 'PA-11', 'Paie de novembre 2027 · journal de paie du prestataire (3 salariés)', plt)
PAIE_T = ptt

# ---------------------------------------------------------------- pièces en attente
TPC = {}
def tp_(key, **kw):
    pc = P(d=T, **kw); TPC[key] = pc['id']; return pc
for z in ZT[3:]:
    tp_('z%d' % z['n'], src='caisse', by='Caisse Pro Solutions', recu=('2027-11-29' if z['n'] == 4 else '2027-12-01'), fn='Z-%02d-novembre-2027.json' % z['n'],
        four='Caisse de la boutique', t=None, num=z['num'], dt=z['dt'], kind='zt', z=z, conf=100, st='todo', lib='Z de caisse du ' + z['per'])
tp_('aic', src='client', by='N. Lebrun', recu='2027-11-12', fn='Mobilteile-Rechnung-GM-DE-77341.pdf', four='Mobilteile Großhandel GmbH', t='F0307', num='GM-DE-77341',
    dt='2027-11-10', ech='2027-11-24', l=[{'a': '607500', 'ht': C(1340), 'r': 20}, {'a': '607600', 'ht': C(520), 'r': 20}], ttc=C(1860), conf=96, st='todo', kind='achat', rc='aic',
    lib='Pièces détachées et accessoires (livraison depuis l’Allemagne)', vat='DE 287 451 903',
    note='Fournisseur établi en Allemagne, facture sans TVA (« steuerfreie innergemeinschaftliche Lieferung ») : acquisition intracommunautaire, TVA française autoliquidée. Pas de facture électronique française : Piliqi transmet l’opération en e-reporting.')
tp_('fret', src='pa', by='Plateforme agréée', recu='2027-11-14', fn='FE-27-4410.xml', four='Fret Express (transitaire)', t='F0312', num='FE-27-4410',
    dt='2027-11-14', ech='2027-11-14', l=[{'a': '624100', 'ht': C(185), 'r': 20}], ttc=C(222), conf=100, st='todo', kind='achat', paid='cb',
    lib='Transport et dédouanement des écrans importés (DAU 27FRL6930001847)')
comAB = PDM['PDM-11-A']['com'] + PDM['PDM-11-B']['com']
tp_('pdm', src='client', by='N. Lebrun', recu='2027-12-01', fn='marketplace-commissions-novembre-2027.pdf', four='Place de marché en ligne (Irlande)', t='F0315', num='PDM-COM-11-2027',
    dt='2027-11-30', ech='2027-11-30', l=[{'a': '622800', 'ht': comAB, 'r': 20}], ttc=comAB, conf=98, st='todo', kind='achat', rc='ue', vat='IE 3512894TH',
    lib='Commissions sur les ventes en ligne de novembre (prélevées sur les versements)',
    note='Prestataire établi en Irlande, facture hors taxes (« reverse charge ») : TVA française autoliquidée sur la prestation (ligne A3 de la CA3), due et déductible du même montant.')

# ---------------------------------------------------------------- banque de novembre (compte partagé)
def tbq(date, lib, lines, bank_lib, amount, **kw):
    e = E(T, 'BQ', date, 'REL-11' if date < '2027-12-01' else 'REL-12', lib, lines)
    B(T, date, bank_lib, amount, 'ok', e=e['id'], **kw); return e
def tlet(num, date, lib, bank_lib):
    inv = INV_T[num]; tl = [l for l in inv['l'] if l.get('t')][0]
    x = letter(T); tl['x'] = x; amt = tl.get('d', 0) or tl.get('c', 0)
    if tl['a'] == '411000': return tbq(date, lib, [L('512000', d=amt), L('411000', c=amt, t=tl['t'], x=x)], bank_lib, amt)
    return tbq(date, lib, [L(tl['a'], d=amt, t=tl['t'], x=x), L('512000', c=amt)], bank_lib, -amt)
def tok_rach(n, date):
    e = RACH_E[n]; B(T, date, 'VIR INST RACHAT LIVRE DE POLICE %s' % n, -e['l'][0]['d'], 'ok', e=e['id'])
def ttodo(date, lib, m, sg): return B(T, date, lib, m, 'todo', sg=sg)

tlet('SCI-LOY-11-2027', '2027-11-02', 'Prélèvement loyer de novembre', 'PRLV SEPA SCI DU COMMERCE LOYER NOV')
tok_rach('2027-140', '2027-11-04')
tlet('CPS-2711', '2027-11-05', 'Prélèvement Caisse Pro Solutions', 'PRLV SEPA CAISSE PRO SOLUTIONS ABONNEMENT')
tlet('ACP-2027-11', '2027-11-05', 'Prélèvement assurance multirisque', 'PRLV SEPA ASSURANCE COMMERCE PLUS')
tok_rach('2027-141', '2027-11-05')
z = ZT[0]; tbq('2027-11-08', 'Remise carte bancaire du Z n°1', [L('512000', d=z['cb']), L('511500', c=z['cb'])], 'REMISE CB 01-07/11 (TPE BOUTIQUE)', z['cb'])
it, cap, _ = L_T[10]
tbq('2027-11-10', 'Échéance du prêt « agencement boutique »', [L('164000', d=cap), L('661100', d=it), L('512000', c=it + cap)], 'ECHEANCE PRET 72031 AGENCEMENT BOUTIQUE', -(it + cap))
tlet('DM-2027-10-0298', '2027-11-12', 'Règlement Distrimobile DM-2027-10-0298', 'VIR SEPA DISTRIMOBILE FRANCE DM-2027-10-0298')
tlet('PP-HK-2027-118', '2027-11-12', 'Règlement Pacific Parts PP-HK-2027-118', 'VIR INTERNATIONAL PACIFIC PARTS LTD PP-HK-2027-118')
tok_rach('2027-144', '2027-11-12')
u, r_, s_ = oct_social
tbq('2027-11-15', 'Cotisations Urssaf d’octobre (DSN)', [L('431000', d=u), L('512000', c=u)], 'PRLV URSSAF DSN 10/2027', -u)
tbq('2027-11-15', 'Retraite complémentaire et prévoyance d’octobre (DSN)', [L('437100', d=r_), L('512000', c=r_)], 'PRLV RETRAITE COMPLEMENTAIRE DSN 10/2027', -r_)
tbq('2027-11-15', 'Prélèvement à la source d’octobre (DSN)', [L('442100', d=s_), L('512000', c=s_)], 'PRLV DGFIP PAS 10/2027', -s_)
z = ZT[1]; tbq('2027-11-15', 'Remise carte bancaire du Z n°2', [L('512000', d=z['cb']), L('511500', c=z['cb'])], 'REMISE CB 08-14/11 (TPE BOUTIQUE)', z['cb'])
tok_rach('2027-145', '2027-11-16')
cash_out_1 = sum(lp['prix'] for lp in LP_T if lp['pay'] == 'esp' and '2027-11-01' <= lp['dt'] <= '2027-11-15')
dep1 = ZT[0]['esp'] + ZT[1]['esp'] - cash_out_1; assert dep1 > 0, dep1
tbq('2027-11-16', 'Dépôt des espèces des Z n°1 et n°2 (moins les rachats payés en espèces)', [L('512000', d=dep1), L('530000', c=dep1)], 'VERSEMENT ESPECES AGENCE', dep1)
tlet('RA-27-0912', '2027-11-19', 'Règlement Reconditionneur Atlantique RA-27-0912', 'VIR SEPA RECONDITIONNEUR ATLANTIQUE RA-27-0912')
tlet('EL-2027-130522', '2027-11-20', 'Prélèvement Énergie Locale', 'PRLV SEPA ENERGIE LOCALE EL-2027-130522')
tlet('CE-2027-11-0633', '2027-11-25', 'Prélèvement honoraires Cabinet Exemple', 'PRLV SEPA CABINET EXEMPLE HONORAIRES')
tok_rach('2027-147', '2027-11-26'); tok_rach('2027-148', '2027-11-27'); tok_rach('2027-149', '2027-11-29')
tbq('2027-11-30', 'Salaires de novembre (virements)', [L('421000', d=ptt['net']), L('512000', c=ptt['net'])], 'VIR SALAIRES NOVEMBRE 2027 (3 VIREMENTS)', -ptt['net'])
# lignes à traiter
ttodo('2027-11-15', 'CB FRET EXPRESS 14/11', -C(222), {'k': 'piece', 'pc': TPC['fret']})
pa_ = PDM['PDM-11-A']
ttodo('2027-11-16', 'VIR PLACE DE MARCHE VERSEMENT 01-15/11', pa_['ttc'] - pa_['com'],
      {'k': 'split', 'lab': 'Versement de la place de marché : ventes du 1er au 15/11 moins les commissions', 'l': [{'a': '411000', 'c': pa_['ttc'], 't': 'C0201'}, {'a': '401000', 'd': pa_['com'], 't': 'F0315'}]})
ttodo('2027-11-19', 'VIR SEPA SARL TRANSPORTS BELLET LM2027-0141', INV_T['LM2027-0141']['l'][0]['d'], {'k': 'let', 'inv': 'LM2027-0141'})
z = ZT[2]; ttodo('2027-11-22', 'REMISE CB 15-21/11 (TPE BOUTIQUE)', z['cb'], {'k': 'rule', 'a': '511500', 'r': 0, 'lab': 'Remise carte bancaire du Z n°3'})
ttodo('2027-11-24', 'VIR SEPA MOBILTEILE GROSSHANDEL GM-DE-77341', -C(1860), {'k': 'piece', 'pc': TPC['aic']})
ttodo('2027-11-25', 'VIR SEPA OPERATEUR MOBILE EXEMPLE AF-OPE-10-2027', INV_T['AF-OPE-10-2027']['l'][0]['d'], {'k': 'let', 'inv': 'AF-OPE-10-2027'})
ttodo('2027-11-26', 'VIR ECO-ORGANISME BONUS REPARATION 10/2027', st['bonus_oct'], {'k': 'rule', 'a': '467300', 'r': 0, 'lab': 'Remboursement des bonus réparation d’octobre', 't': 'C0219'})
ttodo('2027-11-28', 'PRLV SEPA TELECOM PRO TP-11-2027-LM', -INV_T['TP-11-2027-LM']['l'][-1]['c'], {'k': 'let', 'inv': 'TP-11-2027-LM'})
z = ZT[3]; ttodo('2027-11-29', 'REMISE CB 22-28/11 (TPE BOUTIQUE)', z['cb'], {'k': 'piece', 'pc': TPC['z4'], 'then': {'k': 'rule', 'a': '511500', 'r': 0, 'lab': 'Remise carte bancaire du Z n°4'}})
ttodo('2027-11-29', 'CB EMBALLAGES EXPRESS 28/11', -C(58.80), None)
cash_out_2 = sum(lp['prix'] for lp in LP_T if lp['pay'] == 'esp' and '2027-11-16' <= lp['dt'] <= '2027-11-21')
dep2 = ZT[2]['esp'] - cash_out_2; assert dep2 > 0, dep2
ttodo('2027-11-30', 'VERSEMENT ESPECES AGENCE', dep2, {'k': 'rule', 'a': '530000', 'r': 0, 'lab': 'Dépôt des espèces du Z n°3 (moins les rachats payés en espèces)'})
cb_nov = sum(z['cb'] for z in ZT[:4])
ttodo('2027-11-30', 'COMMISSIONS CB NOVEMBRE', -rnd(cb_nov * 0.006), {'k': 'rule', 'a': '627800', 'r': 0, 'lab': 'Commissions carte bancaire'})
ttodo('2027-11-30', 'FRAIS TENUE DE COMPTE NOVEMBRE', -C(22), {'k': 'rule', 'a': '627000', 'r': 0, 'lab': 'Frais bancaires (règle habituelle)'})
pb_ = PDM['PDM-11-B']
ttodo('2027-12-01', 'VIR PLACE DE MARCHE VERSEMENT 16-30/11', pb_['ttc'] - pb_['com'],
      {'k': 'split', 'lab': 'Versement de la place de marché : ventes du 16 au 30/11 moins les commissions', 'l': [{'a': '411000', 'c': pb_['ttc'], 't': 'C0201'}, {'a': '401000', 'd': pb_['com'], 't': 'F0315'}]})
z = ZT[4]; ttodo('2027-12-01', 'REMISE CB 29-30/11 (TPE BOUTIQUE)', z['cb'], {'k': 'piece', 'pc': TPC['z5'], 'then': {'k': 'rule', 'a': '511500', 'r': 0, 'lab': 'Remise carte bancaire du Z n°5'}})
ttodo('2027-12-02', 'PRLV SEPA SCI DU COMMERCE LOYER DEC', -C(2760), {'k': 'rule', 'a': '613200', 'r': 20, 'lab': 'Loyer mensuel (bail commercial, quittance de décembre)', 't': 'F0318'})

nov_t = [b for b in BANK if b['d'] == T and b['dt'] <= '2027-11-30']
stmt_t = T_STMT_OPEN + sum(b['m'] for b in nov_t)
book_t = bal(T, '512000', '2027-11-30')
todo_t = sum(b['m'] for b in nov_t if b['st'] == 'todo')
print('--- 0633 rapprochement 30/11 : relevé', stmt_t / 100, 'compta', book_t / 100, 'à traiter', todo_t / 100)
assert stmt_t - todo_t == book_t
td, tc = tb(T, '2027-12-31'); assert td == tc
res_t = -sum(bal(T, a, '2027-11-30') for a in set(l['a'] for e in ENT if e['d'] == T for l in e['l']) if a[0] in '67')
ca_t = -sum(bal(T, a, '2027-11-30') for a in set(l['a'] for e in ENT if e['d'] == T for l in e['l']) if a.startswith('70'))
print('--- 0633 résultat provisoire 30/11', res_t / 100, 'CA', ca_t / 100, 'Z', [(z['num'], z['tot'] / 100, z['occ']['ttc'] / 100, z['occ']['tva'] / 100) for z in ZT])
print('    PDM', {k: (v['ttc'] / 100, v['com'] / 100, v['n']) for k, v in PDM.items()}, 'IMEI', len(IMEI_T), 'LP', len(LP_T))
