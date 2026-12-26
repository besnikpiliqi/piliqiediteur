"""Tour 4 : essais d'exploration (options a et e), avant de les écrire dans calculs.py, point 15.

Entiers seulement : centimes, taux en pour mille.
"""
import random


def arrondi(num, den):
    return (2 * num + den) // (2 * den)


def tva_a(C, t):
    return arrondi(C * t, 1000 + t)


def ht_e(C, t):
    if C <= 0:
        return 0
    b = (C * 1000) // (1000 + t) + 2
    while b + arrondi(b * t, 1000) > C:
        b -= 1
    return b


def tva_e(C, t):
    return C - ht_e(C, t)


TV = {'a': tva_a, 'e': tva_e}

# 1. TVA écrite au-dessus de la TVA contenue, 0,22 € de 1 à 100 000 paiements.
for t in (85, 200, 210, 90):
    for o in 'ae':
        dessus = 0
        pire = 0
        dessus_sans_exact = 0
        for n in range(1, 100_001):
            R = 22 * n
            v = TV[o](R, t)
            e = v * (1000 + t) - R * t          # (TVA - contenue) x (1000 + t), centimes
            if e > 0:
                dessus += 1
                pire = max(pire, e)
        print(f'taux {t} option {o} : TVA au-dessus de la contenue dans {dessus} totaux sur 100 000, au plus {pire / (1000 + t):.4f} c')

# 2. Avoirs tirés du cumul, protocole du vérificateur (fr_ partiels), forme non arrondie et arrondie.
for t in (200, 85, 210, 90, 100):
    for o in 'ae':
        rng = random.Random(77)
        n_av = hors_na = hors_ar = un = hors_un = 0
        pire = 0
        exemple = None
        for _ in range(20_000):
            n = rng.randint(1, 40)
            reste = [22] * n
            cumul = deja = 0
            while any(reste):
                idx = [i for i, r in enumerate(reste) if r > 0]
                choix = rng.sample(idx, rng.randint(1, min(4, len(idx))))
                m = []
                for i in choix:
                    a = reste[i] if rng.random() < 0.7 else rng.randint(1, reste[i])
                    reste[i] -= a
                    m.append(a)
                A = sum(m)
                avant = cumul
                cumul += A
                v = TV[o](cumul, t) - deja
                deja += v
                h = A - v
                n_av += 1
                e = abs(1000 * v - h * t)          # millièmes de centime
                pire = max(pire, e / len(m))
                if e > 1000 * len(m):
                    hors_na += 1
                if abs(v - arrondi(h * t, 1000)) > len(m):
                    hors_ar += 1
                if len(m) == 1:
                    un += 1
                    if e > 1000:
                        hors_un += 1
                        if exemple is None or cumul < exemple[1]:
                            exemple = (avant, cumul, h, v, e)
        print(f'taux {t} option {o} : {n_av} avoirs, non arrondie dépassée {hors_na} ({100 * hors_na / n_av:.3f} %), '
              f'dont une ligne {hors_un}/{un} ; arrondie dépassée {hors_ar} ; pire par ligne {pire / 1000:.4f} c ; exemple {exemple}')

# 3. Avoirs d'une commission entière, factures de 1 à 300 commissions remboursées une à une.
for t in (200, 85, 0, 210, 90, 100):
    for o in 'ae':
        tot = diff = hors_ar = hors_na = 0
        pire = 0
        for n in range(1, 301):
            deja = 0
            for k in range(1, n + 1):
                v = TV[o](22 * k, t) - deja
                deja += v
                h = 22 - v
                tot += 1
                if v != arrondi(h * t, 1000):
                    diff += 1
                if abs(v - arrondi(h * t, 1000)) > 1:
                    hors_ar += 1
                e = abs(1000 * v - h * t)
                pire = max(pire, e)
                if e > 1000:
                    hors_na += 1
        print(f'taux {t} option {o} : {tot} avoirs d\'une commission ; TVA différente de arrondi(HT x t) {diff} '
              f'({100 * diff / tot:.1f} %) ; arrondie dépassée {hors_ar} ; non arrondie dépassée {hors_na} ; pire {pire / 1000:.4f} c')

# 4. Plus petit exemple d'avoir d'une ligne hors de la forme non arrondie, deux commissions de 0,22 €, option e, 8,5 %.
for t in (85, 200, 210):
    trouve = None
    for c1 in range(1, 45):
        for c2 in range(c1 + 1, 45):
            A = c2 - c1
            v = tva_e(c2, t) - tva_e(c1, t)
            h = A - v
            e = abs(1000 * v - h * t)
            if e > 1000 and A <= 22:
                if trouve is None or (c2, c1) < (trouve[1], trouve[0]):
                    trouve = (c1, c2, A, h, v, e / 1000)
    print('taux', t, 'plus petit exemple option e (cumul avant, cumul après, montant, HT, TVA, écart c) :', trouve)
