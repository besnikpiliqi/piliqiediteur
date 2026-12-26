from decimal import Decimal, ROUND_HALF_UP, ROUND_CEILING
def ttc(b, t):
    return b + int((Decimal(b) * Decimal(t) / Decimal(1000)).quantize(Decimal(1), rounding=ROUND_HALF_UP))
def retenue(p, t):
    return int((Decimal(p) * (1000 + t) / Decimal(1000)).to_integral_value(rounding=ROUND_CEILING))
def manques(r, t, n_max=2000):
    atteints = set(ttc(b, t) for b in range(0, r * n_max + 50))
    return [n for n in range(1, n_max + 1) if r * n not in atteints]
for t in (85, 200):
    print('taux %s pour mille (retenue au centime supérieur) :' % t)
    for p in range(1, 31):
        r = retenue(p, t)
        m = manques(r, t)
        print('  %d c HT, retenue %d c : %.2f %% sans HT exact %s' % (p, r, 100 * len(m) / 2000, m[:6]))
r = retenue(20, 210)
m = manques(r, 210)
print('21 %%, 0,20 HT, retenue %d c : %.2f %% %s ; 330 -> %d, 331 -> %d' % (r, 100 * len(m) / 2000, m[:6], ttc(330, 210), ttc(331, 210)))
print('0,22 fixe a 8,5 %% : %.2f %% %s' % (100 * len(manques(22, 85)) / 2000, manques(22, 85)[:8]))
print('0,22 fixe a 20 %% : %d manques' % len(manques(22, 200)))
