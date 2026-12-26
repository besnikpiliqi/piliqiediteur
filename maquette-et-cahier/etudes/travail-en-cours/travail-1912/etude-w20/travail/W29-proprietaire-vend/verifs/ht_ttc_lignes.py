# Écart maximal entre le HT d'un document de n lignes d'une unité (calcul de PILIQI depuis le TTC)
# et la somme des montants HT de la lettre, chaque PU TTC valant HT x (1 + taux) arrondi au centime.
import random
from fractions import Fraction as F

def arrondi(x):
    c = x * 100
    n = c.numerator // c.denominator
    return n + (1 if c - n >= F(1, 2) else 0)

random.seed(7)
for nom, t in {"20": F(20, 100), "10": F(10, 100), "8,5": F(85, 1000), "5,5": F(55, 1000), "2,1": F(21, 1000)}.items():
    res = []
    for n in range(1, 9):
        pire = 0
        for _ in range(60000):
            hs = [random.randint(1, 500000) for _ in range(n)]
            s = sum(arrondi(F(h, 100) * (1 + t)) for h in hs)
            tva = arrondi(F(s, 100) * t / (1 + t))
            pire = max(pire, abs((s - tva) - sum(hs)))
        res.append(f"n={n}:{pire}")
    print(nom, "%", " ".join(res))
