# Données des fenêtres du lot W23e : tout se calcule ici, au centime, et se vérifie à la fin du fichier.
NB = '\u202f'  # espace fine insécable des milliers
NBSP = '\u00a0'

def eur(c, signe=False):
    neg = c < 0
    c = abs(c)
    e, ct = divmod(c, 100)
    s = f'{e:,}'.replace(',', NB) + ',' + f'{ct:02d}' + NBSP + '€'
    return ('−' + s) if neg else s

def taux_lab(t):
    return (str(t).replace('.', ',') + NBSP + '%')

# ------------------------------------------------------------------ Lyon · Les Halles, journée du 01/11/2027
SOC_LYO = ('MAISON FERRAND', 'Lyon · Les Halles', '102 cours Lafayette, 69003 Lyon', '007 788 995 00012')
Z_LYO = dict(num='Z-LYO-2027-000250', jour='01/11/2027', n=46, ht=175747, tva=20490, ttc=196237,
             V=[(20, 74648, 14930), (5.5, 101099, 5560)])
assert sum(v[1] for v in Z_LYO['V']) == Z_LYO['ht'] and sum(v[2] for v in Z_LYO['V']) == Z_LYO['tva']
assert Z_LYO['ht'] + Z_LYO['tva'] == Z_LYO['ttc']

def _tickets():
    seed = 20271101
    def rnd():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % (2 ** 31)
        return seed
    n = Z_LYO['n']
    montants = []
    for i in range(n):
        r = rnd() % 1000
        if r < 55: v = 590 + rnd() % 900
        elif r < 800: v = 1290 + rnd() % 4800
        elif r < 960: v = 6100 + rnd() % 5200
        else: v = 11800 + rnd() % 9000
        montants.append(v)
    montants[2] = 3210  # le ticket montré en détail
    reste = Z_LYO['ttc'] - sum(montants[:-1])
    # on répartit l'écart pour que le dernier ticket reste un montant normal
    i = 3
    while not (800 <= reste <= 9000):
        if reste > 9000:
            montants[i % (n - 1) if i % (n - 1) != 2 else 3] += 500; reste -= 500
        else:
            k = i % (n - 1)
            if k == 2 or montants[k] < 1500: i += 1; continue
            montants[k] -= 500; reste += 500
        i += 1
    montants[-1] = reste
    assert sum(montants) == Z_LYO['ttc']
    modes = []
    for i in range(n):
        r = rnd() % 100
        modes.append('Carte bancaire' if r < 62 else ('Espèces' if r < 93 else 'Chèque'))
    modes[2] = 'Carte bancaire'
    # heures de 09:08 à 18:47, croissantes
    mins = sorted(9 * 60 + 8 + (rnd() % (9 * 60 + 39)) for _ in range(n))
    for k in range(1, n):
        if mins[k] <= mins[k - 1]: mins[k] = mins[k - 1] + 1
    return [dict(num='TK-LYO-2027-%06d' % (11380 + i), h='%02d:%02d' % divmod(mins[i], 60), mode=modes[i], ttc=montants[i]) for i in range(n)]

TICKETS = _tickets()
ENC = {}
for t in TICKETS:
    e = ENC.setdefault(t['mode'], [0, 0]); e[0] += 1; e[1] += t['ttc']
assert sum(v[1] for v in ENC.values()) == Z_LYO['ttc'] and sum(v[0] for v in ENC.values()) == 46
ORDRE_MODES = [m for m in ('Carte bancaire', 'Espèces', 'Chèque') if m in ENC]
GT_REEL, GT_ABS = 61240815, 61528463

# le ticket ouvert : le troisième de la journée
TK = TICKETS[2]
TK_LIGNES = [  # réf., article, qté, PU TTC, taux, total TTC
    ('HUI-OL75', 'Huile d’olive vierge extra 75 cl', 1, 1250, 5.5),
    ('VIN-CDR75', 'Côtes du Rhône rouge 75 cl', 2, 980, 20),
]
def _taux(lignes):
    d = {}
    for l in lignes:
        tot = l[2] * l[3]
        d.setdefault(l[4], 0)
        d[l[4]] += tot
    out = []
    for t, ttc in sorted(d.items(), reverse=True):
        ht = round(ttc / (1 + t / 100))
        out.append((t, ht, ttc - ht))
    return out
TK_V = _taux(TK_LIGNES)
assert sum(l[2] * l[3] for l in TK_LIGNES) == TK['ttc'], (sum(l[2] * l[3] for l in TK_LIGNES), TK['ttc'])

# ------------------------------------------------------------------ facture FAC-LYO-2027-000391
FAC = dict(num='FAC-LYO-2027-000391', date='02/11/2027', client='Brasserie des Terreaux', ht=24300, tva=3482, ttc=27782,
           lignes=[('Confiture de figues 370 g', 3, 842, 5.5), ('Huile d’olive vierge extra 75 cl', 6, 1250, 5.5),
                   ('Côtes du Rhône rouge 75 cl', 12, 980, 20), ('Crémant de Bourgogne 75 cl', 4, 1499, 20)])
FAC['V'] = [(t, ht, tva) for t, ht, tva in _taux([('', l[0], l[1], l[2], l[3]) for l in FAC['lignes']])]
assert sum(v[1] for v in FAC['V']) == FAC['ht'] and sum(v[2] for v in FAC['V']) == FAC['tva'], FAC['V']
assert sum(l[1] * l[2] for l in FAC['lignes']) == FAC['ttc']

# ------------------------------------------------------------------ achats de Troc Multimédia (Nantes · Talensac)
SOC_NTE = ('TROC MULTIMÉDIA', 'Nantes · Talensac', '7 rue Talensac, 44000 Nantes')
A0988 = dict(num='F-2027-0988', date='03/11/2027', four='Distrib. Électro Ouest', numf='DEO-2111-5524', ht=184000, tva=36800, ttc=220800,
             lignes=[('Console de salon 512 Go', 4, 34000), ('Manette sans fil', 12, 4000)])
A1011 = dict(num='F-2027-1011', date='12/11/2027', four='Câbles et Co', numf='CC-2111-0387', ht=42000, tva=8400, ttc=50400,
             lignes=[('Câble USB-C 1 m', 60, 450), ('Chargeur secteur 20 W', 10, 1500)])
for a in (A0988, A1011):
    assert sum(l[1] * l[2] for l in a['lignes']) == a['ht'] and a['ht'] + a['tva'] == a['ttc'] and a['tva'] * 5 == a['ht']

RB = dict(num='RB-NTE-2027-0412', bon='BR-2027-0412', date='02/11/2027', vendeur='Léa Dupuy', obj='Smartphone reconditionnable', m=21000, ordre='2027-0412')

# ------------------------------------------------------------------ encaissements de Lebrun Mobile (Lyon 3e · Guillotière), carte bancaire du 01/11/2027
SOC_LYN = ('LEBRUN MOBILE', 'Lyon 3e · Guillotière', '48 cours Gambetta, 69003 Lyon')
ENCAISS = dict(mode='Carte bancaire', jour='01/11/2027', lignes=[('TK-LYN-2027-005012', '—', 24900)], total=24900)
assert sum(l[2] for l in ENCAISS['lignes']) == ENCAISS['total']

if __name__ == '__main__':
    print(len(TICKETS), ENC, TK, TK_V)
    print(FAC['V'])
    for t in TICKETS[:6]: print(t)
    print(TICKETS[-1])
