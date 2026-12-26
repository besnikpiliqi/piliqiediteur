"""Verifie le calcul « facture tiree de la retenue ».
Montants en centimes entiers ; taux en millièmes (85 = 8,5 %). Arrondi au plus proche, demi au-dessus."""
from math import gcd


def arrondi(num, den):
    return (2 * num + den) // (2 * den)


def plafond(num, den):
    return -((-num) // den)


def retenue(prix_ht, t):
    return plafond(prix_ht * (1000 + t), 1000)


def ht_depuis_ttc(r, t):
    return arrondi(r * 1000, 1000 + t)


def tva(b, t):
    return arrondi(b * t, 1000)


def ht_exact(r, t):
    b = ht_depuis_ttc(r, t)
    for c in (b - 1, b, b + 1):
        if c >= 0 and c + tva(c, t) == r:
            return c
    return None


print("Retenue par paiement a 0,20 EUR HT :", {t: retenue(20, t) for t in (200, 85, 0)})

N = 100000
for t, prix in ((200, 20), (85, 20), (0, 20)):
    r = retenue(prix, t)
    sans = []
    ecart = 0
    ecart_base = 0
    for n in range(1, N + 1):
        total = r * n
        if ht_exact(total, t) is None:
            sans.append(n)
        b = ht_depuis_ttc(total, t)
        ecart = max(ecart, abs((total - b) - tva(b, t)))
        ecart_base = max(ecart_base, abs((total - b) * 1000 - b * t))
    print(f"taux {t/10} % retenue {r} : sans HT exact {len(sans)}/{N} ({100*len(sans)/N:.2f} %), premiers {sans[:8]}, "
          f"ecart max TVA(TTC) - arrondi(HT x taux) = {ecart} c, |TVA - HT x taux| max = {ecart_base/1000} c")

# Forfaits propres : prix HT de 1 a 100 centimes
for t in (200, 85):
    mauvais_b = 0
    prix_derive_plus_haut = []
    ecart = 0
    for p in range(1, 101):
        r = retenue(p, t)
        if r * 1000 != p * (1000 + t):
            prix_derive_plus_haut.append(p)
        for n in range(1, 5001):
            total = r * n
            b = ht_depuis_ttc(total, t)
            ecart = max(ecart, abs((total - b) - tva(b, t)))
            if ht_exact(total, t) is None:
                mauvais_b += 1
    print(f"taux {t/10} %, prix 1..100 c, n 1..5000 : cas sans HT exact {mauvais_b}/{100*5000}, ecart max {ecart} c ; "
          f"prix dont la retenue depasse HT x (1+t) : {len(prix_derive_plus_haut)}/100 ; "
          f"exemples {[(p, retenue(p, t)) for p in (14, 19, 20)]}")

# Melange de deux retenues au meme taux (changement de prix dans le mois) : meme borne
pire = 0
for t in (200, 85):
    for total in range(1, 300000):
        b = ht_depuis_ttc(total, t)
        pire = max(pire, abs((total - b) - tva(b, t)))
print("Tout total TTC de 0,01 a 2 999,99 EUR : ecart max", pire, "c")

# Repartition du HT sur les lignes (total de ligne a 2 decimales) par cumul
for n in (1, 9, 100, 1234):
    total = 22 * n
    b = ht_depuis_ttc(total, 85)
    lignes = [arrondi(b * (i + 1), n) - arrondi(b * i, n) for i in range(n)]
    pu6 = arrondi(22 * 1000 * 10000, 1085)  # prix unitaire en millionièmes d'euro
    print(f"n={n} total={total} HT={b} TVA={total-b} somme lignes={sum(lignes)} valeurs={sorted(set(lignes))} "
          f"PU={pu6/1e6:.6f} n x PU arrondi={arrondi(pu6*n, 10000)}")

# Jusqu'a quel nombre de lignes n x PU(6 decimales) redonne le HT
for t, r in ((85, 22), (200, 24)):
    pu6 = arrondi(r * 1000 * 10000, 1000 + t)
    premier = next((n for n in range(1, 2000001) if arrondi(pu6 * n, 10000) != ht_depuis_ttc(r * n, t)), None)
    print(f"taux {t/10} % : n x PU(6 dec.) = HT arrondi jusqu'a n = {premier - 1 if premier else '>= 2000000'}")

# Solution de secours : tout total sans HT exact se partage-t-il en deux totaux qui en ont un ?
for t, r in ((85, 22), (85, 21), (85, 16), (200, 17)):
    sans = [n for n in range(1, 20001) if ht_exact(r * n, t) is None]
    impossibles = [n for n in sans
                   if not any(ht_exact(r * a, t) is not None and ht_exact(r * (n - a), t) is not None for a in range(1, n))]
    print(f"taux {t/10} % retenue {r} : {len(sans)} totaux sans HT exact sur 20000, impossibles a partager en deux : {len(impossibles)}")
