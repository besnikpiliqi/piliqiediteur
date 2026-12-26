import random
def arrondi(num, den): return (2 * num + den) // (2 * den)
def lignes_cumul(ht, montants):
    R = sum(montants); out = []; s = 0; prec = 0
    for x in montants:
        s += x; c = arrondi(ht * s, R) if R else 0; out.append(c - prec); prec = c
    return out
alea = random.Random(11)
pire = (0, None); faux = 0; n_av = 0
for essai in range(200_000):
    t = alea.choice([200, 85, 210, 90, 100])
    prix = alea.sample(range(1, 100), 2)
    n = alea.randint(1, 40)
    retenues = [alea.choice(prix) for _ in range(n)]
    # remboursements : chaque commission remboursée en un ou deux fr_ partiels ou entier
    frs = []
    for i, r in enumerate(retenues):
        if alea.random() < 0.3:
            continue
        if alea.random() < 0.4 and r > 1:
            a = alea.randint(1, r - 1); frs.append((i, a))
            if alea.random() < 0.5: frs.append((i, alea.randint(1, r - a)))
        else:
            frs.append((i, r))
    alea.shuffle(frs)
    cumul = 0; tva_portee = 0; k = 0
    while k < len(frs):
        m = alea.randint(1, 6); paquet = frs[k:k + m]; k += m
        par_com = {}
        for i, a in paquet: par_com[i] = par_com.get(i, 0) + a
        montants = list(par_com.values())
        A = sum(montants); cumul += A
        tva = arrondi(cumul * t, 1000 + t) - tva_portee; tva_portee += tva
        ht = A - tva
        if ht < 0 or tva < 0: faux += 1
        lignes = lignes_cumul(ht, montants)
        n_av += 1
        for x, a in zip(lignes, montants):
            pu = arrondi(a * 10_000_000, 1000 + t)
            g = abs(x * 10_000 - pu)
            if g > pire[0]: pire = (g, (t, prix, montants, ht, tva))
            if x < 0: faux += 1
print('avoirs', n_av, 'faux', faux, 'pire', pire[0] / 10000, pire[1])
