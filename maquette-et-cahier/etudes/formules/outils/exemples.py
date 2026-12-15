"""Calcule, en centimes entiers, les exemples de l'étude : prix TTC des formules, supplément plafonné au-delà de la
limite, ligne d'un mois avec un changement de formule. Aucun nombre à virgule flottante.
Usage : python3 -I exemples.py"""
from fractions import Fraction as F

FORMULES = [  # nom, prix mensuel HT en centimes, limite de factures par établissement et par mois (None : aucune)
    ("Légère", 1500, 50),
    ("Étendue", 2900, 300),
    ("Complète", 4900, None),
]
SUPPLEMENT = 20  # centimes HT par facture au-delà de la limite

def arrondi(x):  # au centime le plus proche, le demi-centime au-dessus (règle de PILIQI)
    x = F(x)
    return int((x * 2 + 1) // 2) if x >= 0 else -int((-x * 2 + 1) // 2)

def euros(c):
    s = f"{abs(c) // 100:,}".replace(',', ' ') + ',' + f"{abs(c) % 100:02d}"
    return ('−' if c < 0 else '') + s + ' €'

def ligne_arrondie(i, jours, jours_mois):
    return arrondi(F(FORMULES[i][1] * jours, jours_mois))

def total(i, factures, jours, jours_mois):
    """Ce que coûte le mois d'un établissement resté tout le mois dans la formule i, en centimes :
    sa ligne arrondie une fois, plus le supplément, plafonné pour ne jamais dépasser le total d'une formule plus haute."""
    limite = FORMULES[i][2]
    ligne = ligne_arrondie(i, jours, jours_mois)
    au_dela = 0 if limite is None else max(0, factures - limite)
    sup = au_dela * SUPPLEMENT
    if i + 1 < len(FORMULES):
        plafond = min(total(j, factures, jours, jours_mois) for j in range(i + 1, len(FORMULES))) - ligne
        sup = min(sup, plafond)
    return ligne + sup

def mois(i, factures, jours, jours_mois):
    """Ligne, supplément et nombre de factures au-delà d'un établissement resté tout le mois dans la formule i."""
    limite = FORMULES[i][2]
    ligne = ligne_arrondie(i, jours, jours_mois)
    au_dela = 0 if limite is None else max(0, factures - limite)
    return ligne, total(i, factures, jours, jours_mois) - ligne, au_dela

def verifier():
    """Vérifie la promesse au centime : pour tout mois de 28 à 31 jours, tout nombre de jours comptés et de 0 à 1 000
    factures, le total d'une formule ne dépasse jamais celui d'une formule plus haute, ne descend jamais sous sa ligne,
    et ne baisse jamais quand une facture s'ajoute."""
    cas = 0
    for jours_mois in range(28, 32):
        for jours in range(1, jours_mois + 1):
            precedent = [None] * len(FORMULES)
            for factures in range(0, 1001):
                totaux = [total(i, factures, jours, jours_mois) for i in range(len(FORMULES))]
                for i in range(len(FORMULES)):
                    assert totaux[i] >= ligne_arrondie(i, jours, jours_mois)
                    for j in range(i + 1, len(FORMULES)):
                        assert totaux[i] <= totaux[j], (i, j, factures, jours, jours_mois, totaux)
                    if precedent[i] is not None:
                        assert totaux[i] >= precedent[i]
                    precedent[i] = totaux[i]
                cas += 1
    return cas

print("Prix TTC d'un mois entier, TVA de la ligne arrondie une fois :")
for nom, prix, limite in FORMULES:
    print(f"  {nom} : {euros(prix)} HT ; 20 % : {euros(prix + arrondi(F(prix * 20, 100)))} ; 8,5 % : {euros(prix + arrondi(F(prix * 85, 1000)))} ; sans TVA : {euros(prix)} ; limite {limite}")

print("\nUn établissement compté 31 jours sur 31 :")
for i, (nom, prix, limite) in enumerate(FORMULES[:2]):
    for n in (40, 50, 51, 80, 100, 120, 150, 300, 301, 400, 500, 1000):
        if limite is not None and n < limite - 10 and n not in (40,):
            continue
        ligne, sup, au_dela = mois(i, n, 31, 31)
        print(f"  {nom}, {n} factures : ligne {euros(ligne)} + supplément {euros(sup)} ({au_dela} au-delà) = {euros(ligne + sup)}")

print(f"\nVérification au centime : {verifier()} cas (mois de 28 à 31 jours, chaque nombre de jours comptés, de 0 à 1 000 factures) ; aucune formule ne coûte jamais plus qu'une formule plus haute.")
print("\nUn établissement compté 4 jours sur 31 en Légère, 60 factures (le cas qui demande le plafond en centimes arrondis) :")
ligne, sup, au_dela = mois(0, 60, 4, 31)
print(f"  ligne {euros(ligne)} + supplément {euros(sup)} = {euros(ligne + sup)} ; Étendue, mêmes jours : {euros(total(1, 60, 4, 31))}")
print("\nUn établissement compté 12 jours sur 30 (ouvert le 19) en Légère, 90 factures :")
ligne, sup, au_dela = mois(0, 90, 12, 30)
print(f"  ligne {euros(ligne)} (15,00 × 12 ÷ 30) + supplément {euros(sup)} ({au_dela} × 0,20 € = {euros(au_dela * SUPPLEMENT)}, plafonné à l'Étendue sur 12 jours, {euros(total(1, 90, 12, 30))}) = {euros(ligne + sup)}")

print("\nChangement de formule le 20 d'un mois de 31 jours (Légère du 1er au 19, Étendue du 20 au 31) :")
ex = F(1500 * 19 + 2900 * 12, 31)
print(f"  ligne : (15,00 × 19 + 29,00 × 12) ÷ 31 = {euros(1500 * 19 + 2900 * 12)} ÷ 31, arrondi une fois : {euros(arrondi(ex))}")
print("  passage à une formule plus petite le 20 (Étendue jusqu'au 20 inclus, Légère dès le 21) :")
ex2 = F(2900 * 20 + 1500 * 11, 31)
print(f"  ligne : (29,00 × 20 + 15,00 × 11) ÷ 31 = {euros(2900 * 20 + 1500 * 11)} ÷ 31, arrondi une fois : {euros(arrondi(ex2))}")
