# Vérifie : un montant HT de la lettre, passé au TTC (HT x (1 + taux), arrondi au centime, demi-centime au-dessus),
# puis recalculé comme toute ligne de PILIQI (TVA = TTC x taux / (1 + taux), arrondie), redonne-t-il le même HT ?
from fractions import Fraction as F

def arrondi(x):  # x en euros (Fraction) -> centimes entiers, demi-centime au-dessus
    c = x * 100
    n = c.numerator // c.denominator
    reste = c - n
    return n + (1 if reste >= F(1, 2) else 0)

taux = {"20": F(20, 100), "10": F(10, 100), "8,5": F(85, 1000), "5,5": F(55, 1000), "2,1": F(21, 1000), "13": F(13, 100), "1,75": F(175, 10000), "1,05": F(105, 10000), "0,9": F(9, 1000)}
for nom, t in taux.items():
    ecarts = 0
    premier = None
    for h in range(1, 1_000_001):  # 0,01 € à 10 000,00 €
        ttc = arrondi(F(h, 100) * (1 + t))
        tva = arrondi(F(ttc, 100) * t / (1 + t))
        if ttc - tva != h:
            ecarts += 1
            if premier is None:
                premier = (h, ttc, tva)
    print(f"taux {nom} % : {ecarts} écarts sur une ligne seule", premier)
# deux lignes de 20,83 € HT à 20 %
t = F(20, 100)
ttc1 = arrondi(F(2083, 100) * (1 + t))
somme = 2 * ttc1
tva = arrondi(F(somme, 100) * t / (1 + t))
print("deux lignes de 20,83 HT :", ttc1, "centimes TTC chacune ; HT du document", somme - tva, "centimes au lieu de", 2 * 2083)
