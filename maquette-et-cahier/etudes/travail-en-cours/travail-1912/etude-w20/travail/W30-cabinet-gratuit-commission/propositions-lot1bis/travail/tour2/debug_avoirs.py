import random
def arrondi(num, den): return (2 * num + den) // (2 * den)
def lignes_cumul(ht, montants):
    R = sum(montants); out = []; s = 0; prec = 0
    for x in montants:
        s += x; c = arrondi(ht * s, R) if R else 0; out.append(c - prec); prec = c
    return out
from collections import Counter
cnt = Counter(); ex = {}
alea = random.Random(20261224 + 3)
TAUX = [200, 85, 0, 210, 90, 100]
for _ in range(200_000):
    t = alea.choice(TAUX); prix = alea.sample(range(1, 100), 2); n = alea.randint(1, 40)
    retenues = [alea.choice(prix) for _ in range(n)]
    tva_f = arrondi(sum(retenues) * t, 1000 + t)
    frs = []
    for i, r in enumerate(retenues):
        if alea.random() < 0.3: continue
        if alea.random() < 0.4 and r > 1:
            a = alea.randint(1, r - 1); frs.append((i, a))
            if alea.random() < 0.5: frs.append((i, alea.randint(1, r - a)))
        else: frs.append((i, r))
    alea.shuffle(frs)
    cumul = 0; tp = 0; k = 0
    while k < len(frs):
        m = alea.randint(1, 6); paquet = frs[k:k+m]; k += m
        pc = {}
        for i, a in paquet: pc[i] = pc.get(i, 0) + a
        mont = list(pc.values()); A = sum(mont); cumul += A
        tva = arrondi(cumul * t, 1000 + t) - tp; tp += tva; ht = A - tva
        if ht < 0: cnt['ht<0'] += 1
        if tva < 0: cnt['tva<0'] += 1
        if abs(1000 * tva - ht * t) > 1000 * len(mont):
            cnt['tol'] += 1; ex.setdefault('tol', (t, mont, ht, tva))
        for x, a in zip(lignes_cumul(ht, mont), mont):
            g = abs(x * 10000 - arrondi(a * 10_000_000, 1000 + t))
            if g > 20000: cnt['ligne'] += 1; ex.setdefault('ligne', (t, mont, ht, tva, g))
print(cnt, ex)
