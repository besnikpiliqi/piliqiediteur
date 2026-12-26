import math
from decimal import Decimal, ROUND_HALF_UP, ROUND_CEILING
def arr(x):  # arrondi au centime le plus proche, demi au-dessus
    return int(Decimal(x).quantize(Decimal(1), rounding=ROUND_HALF_UP))
def ttc(B, t):  # t en pour mille*10 : 85 -> 8,5 %
    return B + arr(Decimal(B) * Decimal(t) / Decimal(1000))
def retenue(P, t):
    return int((Decimal(P) * (Decimal(1000) + Decimal(t)) / Decimal(1000)).to_integral_value(rounding=ROUND_CEILING))
def etude(P, t, N=2000):
    r = retenue(P, t)
    atteint = set(ttc(B, t) for B in range(0, r * N + 50))
    manque = [n for n in range(1, N + 1) if r * n not in atteint]
    voisins = all((r * n + 1) in atteint and (r * n - 1) in atteint for n in manque)
    return r, len(manque) / N, manque[:8], voisins
for t in (200, 85, 0):
    print('taux', t / 10, '%  prix public 20 c :', etude(20, t))
print('forfaits propres a 20 % (prix HT en centimes : retenue, part sans HT exact, premiers n, voisins atteignables)')
for P in range(1, 31):
    r, f, m, v = etude(P, 200, 600)
    if f: print(' ', P, r, round(f, 3), m, v)
print('forfaits propres a 8,5 %')
for P in range(1, 31):
    r, f, m, v = etude(P, 85, 600)
    if f: print(' ', P, r, round(f, 3), m, v)
