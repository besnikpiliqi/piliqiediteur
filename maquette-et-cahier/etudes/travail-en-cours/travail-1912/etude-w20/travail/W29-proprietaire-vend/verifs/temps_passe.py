# Temps passé : PU TTC horaire arrondi puis multiplié par les heures, contre HT de la ligne (heures x taux HT, arrondi)
# passé au TTC en une fois sur une ligne d'une unité.
from fractions import Fraction as F

def arrondi(x):
    c = x * 100
    n = c.numerator // c.denominator
    return n + (1 if c - n >= F(1, 2) else 0)

t = F(20, 100)
pire_a = pire_b = 0
exemple = None
for taux_c in range(5000, 20001, 1):  # 50,00 à 200,00 € HT de l'heure
    for heures in (F(75, 2), F(1, 4) * 150, F(129, 4)):
        ht_lettre = arrondi(F(taux_c, 100) * heures)
        # a : PU TTC horaire arrondi, x heures
        pu_ttc = arrondi(F(taux_c, 100) * (1 + t))
        ttc = arrondi(F(pu_ttc, 100) * heures)
        tva = arrondi(F(ttc, 100) * t / (1 + t))
        e = abs((ttc - tva) - ht_lettre)
        if e > pire_a:
            pire_a, exemple = e, (taux_c, float(heures), ttc, ht_lettre)
        # b : HT de la ligne passé au TTC en une fois, ligne d'une unité
        ttc_b = arrondi(F(ht_lettre, 100) * (1 + t))
        tva_b = arrondi(F(ttc_b, 100) * t / (1 + t))
        pire_b = max(pire_b, abs((ttc_b - tva_b) - ht_lettre))
print("PU TTC horaire x heures : écart maximal", pire_a, "centimes, ex.", exemple)
print("HT de la ligne passé au TTC en une fois : écart maximal", pire_b, "centimes")
