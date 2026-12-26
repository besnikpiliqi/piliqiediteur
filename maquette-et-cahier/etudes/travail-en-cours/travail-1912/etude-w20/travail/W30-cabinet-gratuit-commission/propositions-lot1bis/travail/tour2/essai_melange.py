import random
def arrondi(num, den): return (2 * num + den) // (2 * den)
def ecart_max(ret, t):
    R = sum(ret); tva = arrondi(R * t, 1000 + t); ht = R - tva
    s = 0; prec = 0; best = 0
    for r in ret:
        s += r; c = arrondi(ht * s, R); l = c - prec; prec = c
        pu = arrondi(r * 10_000_000, 1000 + t)
        best = max(best, abs(l * 10_000 - pu))
    return best
alea = random.Random(7)
best = (0, None)
for e in range(300_000):
    t = alea.choice([200, 85, 210, 90, 100])
    p = alea.sample(range(1, 100), 2)
    k = alea.randint(1, 60)
    ret = [alea.choice(p) for _ in range(k)]
    m = ecart_max(ret, t)
    if m > best[0]:
        best = (m, (t, p, ret))
print(best[0] / 10000, best[1])
# cas du vérificateur : 0,05 € et 0,22 € à 9 %
best = (0, None)
for e in range(200_000):
    k = alea.randint(1, 60)
    ret = [alea.choice([5, 22]) for _ in range(k)]
    m = ecart_max(ret, 90)
    if m > best[0]:
        best = (m, ret)
print('0,05/0,22 à 9 %', best[0] / 10000, best[1])
