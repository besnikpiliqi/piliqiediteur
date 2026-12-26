"""W30 lot 1 bis : facture du mois des commissions tirée de ce que Stripe a retenu.

Usage : python3 -I calculs.py > calculs.txt

Tout se compte en entiers : les montants en centimes, les taux en pour mille (200 = 20 %, 85 = 8,5 %),
le prix unitaire HT en millionièmes d'euro. Arrondi au plus proche, un demi exact vers le haut,
comme partout dans PILIQI (prix-et-tva.md).

Manière retenue (option a, recommandée), pour chaque taux de la facture :
  R   = somme des retenues de Stripe sur les paiements de ce taux (le taux du jour du paiement) ;
  TVA = arrondi(R x t / (1000 + t)), la TVA contenue dans R ;
  HT  = R - TVA ;
  TTC = R ; montant payé (BT-113) = TTC (BT-112) ; montant à payer (BT-115) = 0 ; pas de montant de
  l'arrondi (BT-114) ; cadre S2 « déjà payée ».
  Lignes : une par paiement, quantité 1, prix unitaire HT (BT-146) = retenue x 1000 / (1000 + t) à 6
  décimales, montant net de ligne (BT-131) = cumul(k) - cumul(k-1), cumul(k) = arrondi(HT x S(k) / R),
  S(k) somme des k premières retenues : la somme des lignes est exactement HT (BR-CO-10).

Le script prouve, pour chaque prix (0,22 € public ; 0,15, 0,10 et 0,05 € de forfaits propres ; 0 €),
chaque taux (20 %, 8,5 %, sans TVA, 21 % et 9 % pour une hausse légale) et chaque nombre de
paiements de 1 à 100 000 :
  1. TTC = HT + TVA = R et montant à payer = 0 : la société paie exactement ce que Stripe a retenu ;
  2. quand un HT exact B existe (B + arrondi(B x t / 1000) = R), la manière retenue le trouve ;
  3. BR-CO-17 strict (TVA = arrondi(HT x t / 1000)) : compte des écarts, toujours d'un centime au plus ;
     la TVA retenue est le taux légal appliqué au prix hors taxe R x 1000 / (1000 + t) avant son arrondi
     (BOI-TVA-DECLA-30-20-20-10, § 330) : |TVA - HT x t / 1000| reste sous un centime (au plus 0,5 x (1 + t)) ;
  4. tolérance française EXTCTCFR-BR-S-9 / BR-FREXT-S-09 : |TVA - HT x t / 1000| <= 1 centime x nombre de lignes ;
  5. lignes : somme = HT, chaque ligne à 2 décimales, prix unitaire à 6 décimales, écart de chaque
     ligne à quantité x prix unitaire ;
  6. total sans HT exact : le total un centime au-dessus et celui un centime au-dessous ont-ils un HT exact ;
  7. piste écartée du montant de l'arrondi (BT-114 = -0,01 €) : en cadre S2, BR-FR-CO-09 (XP Z12-012, annexe A)
     et XP Z12-014, cas n° 2, veulent le montant payé (BT-113) égal au TTC (BT-112) ; un TTC d'un centime au-dessus
     dirait payé un centime qui ne l'a pas été ; TVA écrite comparée à la TVA contenue ;
  8. secours de deux factures (option b de QW30-6 bis) : un partage du mois en deux totaux qui ont chacun un HT
     exact existe-t-il ;
  9. avoirs d'une commission remboursée à la main chez Stripe (un `fr_` par commission, au plus sa retenue) :
     un avoir porte un ou plusieurs `fr_` d'une même facture ; sa TVA par taux se tire du cumul,
     TVA = arrondi(C x t / (1000 + t)) - TVA déjà portée par les avoirs précédents de ce taux, C étant tout ce
     qui a été remboursé sur cette facture à ce taux, cet avoir compris ; HT = montant - TVA. Une facture
     remboursée en entier, en un ou plusieurs avoirs, est rendue exactement (HT et TVA), quand une TVA tirée de
     chaque `fr_` seul en rendrait davantage.
 10. prix de 0,01 € à 0,60 € (forfaits propres possibles) à 20 %, 8,5 %, 21 %, 9 % et 10 % : prix dont un total
     n'a ni HT exact ni partage en deux totaux exacts ; l'existence d'un HT exact ne dépend que du total modulo
     une période (6 à 20 %, 217 à 8,5 %, 121 à 21 %, 109 à 9 %, 11 à 10 %), vérifiée, de sorte que le partage ne
     dépend que de n modulo cette période dès n > période : le chercher jusqu'à 3 000 paiements couvre tout n.
"""

import random
from array import array

N = 100_000
PRIX = [22, 15, 10, 5, 0]          # centimes TTC retenus par paiement
TAUX = [200, 85, 0, 210, 90]        # pour mille
NOM_TAUX = {200: '20 %', 85: '8,5 %', 0: 'sans TVA (0 %)', 210: '21 % (hausse)', 90: '9 % (hausse)'}
N_LIGNES_EXPLICITES = 2_000         # lignes calculées une à une jusqu'à ce nombre
N_PARTAGE = 3_000                   # secours de deux factures cherché jusqu'à ce nombre


def arrondi(num, den):
    """Arrondi au plus proche de num / den (num >= 0, den > 0), un demi exact vers le haut."""
    return (2 * num + den) // (2 * den)


def au(t):
    return 'sans TVA' if t == 0 else 'à ' + NOM_TAUX[t]


def paiements(n):
    return f'{n} paiement' + ('s' if n > 1 else '')


def euros(c):
    signe = '-' if c < 0 else ''
    c = abs(c)
    return f'{signe}{c // 100},{c % 100:02d} €'


def pu(micro):
    return f'{micro // 1_000_000},{micro % 1_000_000:06d} €'


def facture(R, t):
    tva = arrondi(R * t, 1000 + t)
    return R - tva, tva


def table_exacte(t, maximum):
    """exact[R] = HT B tel que B + arrondi(B x t / 1000) = R, ou -1 s'il n'en existe pas."""
    exact = array('l', [-1]) * (maximum + 3)
    b = 0
    while True:
        total = b + arrondi(b * t, 1000)
        if total > maximum + 2:
            break
        if exact[total] == -1:
            exact[total] = b
        b += 1
    return exact


def lignes_cumul(ht, retenues):
    """Montants nets des lignes par différence de cumuls, au prorata des retenues."""
    R = sum(retenues)
    out = []
    s = 0
    precedent = 0
    for x in retenues:
        s += x
        c = arrondi(ht * s, R) if R else 0
        out.append(c - precedent)
        precedent = c
    return out


def main():
    print('W30 lot 1 bis : facture du mois tirée de ce que Stripe a retenu')
    print('=' * 72)
    print()
    print('Retenue par paiement : la même dans tous les territoires, quel que soit le taux.')
    for p in PRIX:
        if p == 0:
            print('  0,00 € : aucune commission, aucune session avec commission, aucune facture des commissions.')
            continue
        morceaux = []
        for t in (200, 85, 0):
            ht, tva = facture(p, t)
            morceaux.append(f'{NOM_TAUX[t]} : {euros(p)} retenus = {euros(ht)} HT + {euros(tva)} TVA, PU HT {pu(arrondi(p * 10_000_000, 1000 + t))}')
        print(f'  {euros(p)} : ' + ' ; '.join(morceaux))
    print()

    maximum = max(PRIX) * N
    exacts = {t: table_exacte(t, maximum) for t in TAUX}
    erreurs = 0
    resume = []

    for p in PRIX:
        if p == 0:
            continue
        for t in TAUX:
            exact = exacts[t]
            pu_micro = arrondi(p * 10_000_000, 1000 + t)
            sans_exact = []
            br_co_17_ecarts = 0
            ecart_max_tva = 0          # en millièmes de centime
            tolerance_ok = True
            exact_trouve = True
            voisins_ok = True
            dev_ligne_max = 0          # en millionièmes d'euro
            bt114_tva_plus = 0
            for n in range(1, N + 1):
                R = p * n
                ht, tva = facture(R, t)
                if ht + tva != R or ht < 0 or tva < 0:
                    erreurs += 1
                bt112, bt113, bt114 = R, R, 0
                bt115 = bt112 - bt113 + bt114
                if bt115 != 0 or bt113 != bt112:
                    erreurs += 1
                ecart = abs(1000 * tva - ht * t)
                ecart_max_tva = max(ecart_max_tva, ecart)
                if ecart >= 1000:
                    erreurs += 1
                if tva != arrondi(ht * t, 1000):
                    br_co_17_ecarts += 1
                if ecart > 1000 * n:
                    tolerance_ok = False
                b = exact[R]
                if b >= 0:
                    if b != ht:
                        exact_trouve = False
                else:
                    sans_exact.append(n)
                    if exact[R + 1] < 0 or (R >= 1 and exact[R - 1] < 0):
                        voisins_ok = False
                    b_plus = exact[R + 1]
                    if b_plus >= 0 and arrondi(b_plus * t, 1000) != tva:
                        bt114_tva_plus += 1
                q, rem = divmod(ht, n)
                if n - rem > 0:
                    dev_ligne_max = max(dev_ligne_max, abs(q * 10_000 - pu_micro))
                if rem > 0:
                    dev_ligne_max = max(dev_ligne_max, abs((q + 1) * 10_000 - pu_micro))
                if n <= N_LIGNES_EXPLICITES:
                    lignes = lignes_cumul(ht, [p] * n)
                    if sum(lignes) != ht or any(x not in (q, q + 1) for x in lignes) or any(x < 0 for x in lignes):
                        erreurs += 1
            if not (tolerance_ok and exact_trouve and voisins_ok):
                erreurs += 1
            partage_rate = 0
            partage_cherche = 0
            for n in sans_exact:
                if n > N_PARTAGE:
                    break
                partage_cherche += 1
                trouve = False
                for n1 in range(1, n // 2 + 1):
                    if exact[p * n1] >= 0 and exact[p * (n - n1)] >= 0:
                        trouve = True
                        break
                if not trouve:
                    partage_rate += 1
            resume.append((p, t, len(sans_exact), sans_exact[:8], br_co_17_ecarts, ecart_max_tva, tolerance_ok,
                           exact_trouve, voisins_ok, dev_ligne_max, bt114_tva_plus, partage_cherche, partage_rate))

    print(f'Contrôle de 1 à {N:,} paiements par prix et par taux'.replace(',', ' '))
    print('-' * 72)
    for (p, t, nb_sans, premiers, brco17, ecart_max, tol, trouve, voisins, dev, bt114, cherche, rate) in resume:
        print(f'Prix {euros(p)} TTC retenu, {NOM_TAUX[t]} :')
        print(f'  totaux sans HT exact : {nb_sans} sur {N} ({100 * nb_sans / N:.2f} %)'
              + (f', premiers : {", ".join(str(x) for x in premiers)} paiements' if premiers else ''))
        print(f'  HT exact trouvé par la manière retenue chaque fois qu\'il existe : {"oui" if trouve else "NON"}')
        print(f'  BR-CO-17 strict (TVA = arrondi(HT x taux)) : {brco17} écarts ; écart le plus grand : '
              f'{ecart_max / 1000:.3f} centime (sous un centime : § 330)')
        print(f'  tolérance EXTCTCFR-BR-S-9 (1 centime x nombre de lignes) : {"tenue partout" if tol else "DÉPASSÉE"}')
        if nb_sans:
            print(f'  total un centime au-dessus et un centime au-dessous toujours avec un HT exact : {"oui" if voisins else "NON"}')
            print(f'  piste du montant de l\'arrondi (total un centime au-dessus) : TVA écrite plus grande d\'un centime '
                  f'que la TVA contenue dans la somme retenue dans {bt114} cas sur {nb_sans}')
            print(f'  secours de deux factures (jusqu\'à {N_PARTAGE} paiements) : {cherche} mois sans HT exact, '
                  f'{rate} sans partage possible')
        print(f'  lignes : somme = HT ; écart le plus grand entre une ligne et quantité x prix unitaire : '
              f'{dev / 10_000:.4f} centime')
        print()

    print('Exemples (prix public, une ligne par paiement)')
    print('-' * 72)
    for (n, t) in [(1, 200), (100, 200), (1, 85), (9, 85), (100, 85), (100, 0), (16, 210), (9, 90)]:
        R = 22 * n
        ht, tva = facture(R, t)
        lignes = lignes_cumul(ht, [22] * n)
        vals = sorted(set(lignes))
        strict = arrondi(ht * t, 1000)
        print(f'{paiements(n)} {au(t)} : retenu {euros(R)} ; HT {euros(ht)} ; TVA {euros(tva)} ; TTC {euros(ht + tva)} ; '
              f'payé {euros(R)} ; à payer {euros(0)} ; HT x taux arrondi {euros(strict)}'
              + (' (écart d\'un centime : profil étendu)' if strict != tva else '')
              + f' ; lignes à {", ".join(euros(v) for v in vals)} ; PU HT {pu(arrondi(22 * 10_000_000, 1000 + t))}')
    print()

    print('Piste écartée : montant de l\'arrondi (BT-114) sur la facture « déjà payée »')
    print('-' * 72)
    R = 198
    b_plus = exacts[85][R + 1]
    tva_plus = arrondi(b_plus * 85, 1000)
    print(f'9 paiements à 8,5 % : retenu {euros(R)} ; aucun HT exact ; un centime au-dessus : HT {euros(b_plus)}, '
          f'TVA {euros(tva_plus)}, TTC {euros(b_plus + tva_plus)}.')
    print('  En cadre S2, BR-FR-CO-09 (XP Z12-012, annexe A) et XP Z12-014, cas n° 2, veulent BT-113 = BT-112 et BT-115 = 0 :')
    print(f'  avec BT-112 = {euros(b_plus + tva_plus)}, BT-113 = {euros(b_plus + tva_plus)} dirait payé un centime qui ne l\'a pas '
          f'été ({euros(R)} retenus) ;')
    print(f'  avec BT-113 = {euros(R)} (ce qui est payé), BT-113 n\'est plus BT-112 : refusé en S2, contraire au cas n° 2.')
    print('  BR-CO-16 (BT-115 = BT-112 - BT-113 + BT-114) n\'est pas en cause : l\'annexe A ne l\'applique ni au profil')
    print('  EXTENDED-CTC-FR ni au flux 1 ; elle reste une règle du profil EN 16931.')
    print(f'  La charge de la société vaudrait {euros(b_plus + tva_plus)} pour {euros(R)} retenus : un centime resterait en 4711.')
    n_ex = None
    for n in range(1, 2000):
        R = 22 * n
        if exacts[85][R] < 0:
            bp = exacts[85][R + 1]
            if arrondi(bp * 85, 1000) != facture(R, 85)[1]:
                n_ex = n
                break
    if n_ex:
        R = 22 * n_ex
        bp = exacts[85][R + 1]
        print(f'  {n_ex} paiements à 8,5 % : retenu {euros(R)} ; TVA contenue {euros(facture(R, 85)[1])} ; '
              f'TVA écrite avec la piste {euros(arrondi(bp * 85, 1000))} : un centime de TVA en plus de celle que contient le prix.')
    print()

    print('Secours de deux factures (option b de QW30-6 bis) : limite')
    print('-' * 72)
    periodes = {200: 6, 85: 217, 210: 121, 90: 109, 100: 11}
    taux_partage = [200, 85, 210, 90, 100]
    nom = dict(NOM_TAUX)
    nom[100] = '10 % (hausse)'
    tables = {t: exacts[t] if t in exacts else table_exacte(t, 60 * N_PARTAGE + 300) for t in taux_partage}
    for t in taux_partage:
        P = periodes[t]
        ex = tables[t]
        haut = min(len(ex) - 3, 60 * N_PARTAGE + 300) - P
        for T in range(0, haut):
            if (ex[T] >= 0) != (ex[T + P] >= 0):
                erreurs += 1
                break
    print('Période : un total a un HT exact si et seulement si le total plus la période en a un (vérifié) :')
    print('  ' + ' ; '.join(f'{nom[t]} : {periodes[t]} centimes' for t in taux_partage))
    print('  le partage d\'un mois de n paiements ne dépend donc que de n modulo la période dès n > période ;')
    print(f'  le chercher jusqu\'à {N_PARTAGE} paiements (plus de deux périodes à chaque taux) couvre tout n.')
    print('A 20 %, B + arrondi(B x 20 %) parcourt tous les entiers sauf ceux qui valent 3 modulo 6 :')
    manquants = [x for x in range(0, 60) if exacts[200][x] < 0]
    print(f'  totaux sans HT exact de 0 à 59 centimes : {", ".join(str(x) for x in manquants)}')
    print('  au taux d\'aujourd\'hui, 0,22 € x n est pair, jamais 3 modulo 6 : chaque total a un HT exact à 20 % ;')
    print('  un prix multiple impair de 0,03 € (0,03, 0,09, 0,15, 0,21 €...) et un nombre impair de paiements donnent un')
    print('  total de 3 modulo 6, et deux parts n1 + n2 = n impair ont toujours une part impaire : aucun partage ;')
    print('  tout autre prix, pair ou impair, garde à 20 % un HT exact ou un partage pour chaque nombre de paiements.')
    print('Prix de 0,01 € à 0,60 € dont un total n\'a ni HT exact ni partage en deux totaux exacts (n de 1 à '
          f'{N_PARTAGE}) :')
    rates = {}
    for t in taux_partage:
        P = periodes[t]
        ex = tables[t]
        echecs = []
        for prix in range(1, 61):
            ok = [ex[prix * k] >= 0 for k in range(0, N_PARTAGE + 1)]
            sans = 0
            sans_partage = []
            for n in range(1, N_PARTAGE + 1):
                if ok[n]:
                    continue
                sans += 1
                trouve = False
                for n1 in range(1, min(n - 1, P) + 1):
                    if ok[n1] and ok[n - n1]:
                        trouve = True
                        break
                if not trouve:
                    sans_partage.append(n)
            if sans_partage:
                echecs.append((prix, sans, sans_partage))
        rates[t] = echecs
        if 22 in [x[0] for x in echecs]:
            erreurs += 1
        morceaux = []
        for prix, sans, sp in echecs:
            premiers = ', '.join(str(x) for x in sp[:3]) + ('...' if len(sp) > 3 else '')
            morceaux.append(f'{euros(prix)} ({len(sp)} mois sur {sans} sans HT exact ; n = {premiers})')
        print(f'  {nom[t]} : ' + ('; '.join(morceaux) if morceaux else 'aucun'))
    print('  0,22 € n\'est dans aucune liste : à chaque taux, chaque total a un HT exact ou se partage en deux.')
    for (prix, t) in [(6, 85), (32, 85), (14, 210), (20, 210), (26, 210)]:
        R = prix
        sous = max(b for b in range(0, R + 1) if b + arrondi(b * t, 1000) < R)
        dessus = min(b for b in range(0, R + 1) if b + arrondi(b * t, 1000) > R)
        print(f'  {euros(prix)} {au(t)}, un paiement : {euros(sous)} HT donne {euros(arrondi(sous * t, 1000))} de TVA '
              f'({euros(sous + arrondi(sous * t, 1000))}), {euros(dessus)} HT donne {euros(arrondi(dessus * t, 1000))} '
              f'({euros(dessus + arrondi(dessus * t, 1000))}) : aucun HT exact, un seul paiement ne se partage pas.')
    sous = max(b for b in range(0, 16) if b + arrondi(b * 200, 1000) < 15)
    dessus = min(b for b in range(0, 16) if b + arrondi(b * 200, 1000) > 15)
    print(f'  {euros(15)} à 20 % : {euros(sous)} HT donne {euros(arrondi(sous * 200, 1000))} de TVA '
          f'({euros(sous + arrondi(sous * 200, 1000))}), {euros(dessus)} HT donne {euros(arrondi(dessus * 200, 1000))} '
          f'({euros(dessus + arrondi(dessus * 200, 1000))}) : aucun HT exact.')
    print()

    print('Mois à deux prix (forfait propre de 0,15 € dès le milieu du mois, après 0,22 €), lignes au prorata des retenues')
    print('-' * 72)
    pire = 0
    faux = 0
    for t in (200, 85, 0):
        for n1 in range(0, 151):
            for n2 in range(0, 151):
                if n1 + n2 == 0:
                    continue
                ret = [22] * n1 + [15] * n2
                R = sum(ret)
                ht, tva = facture(R, t)
                lignes = lignes_cumul(ht, ret)
                if sum(lignes) != ht or ht + tva != R:
                    faux += 1
                for x, r in zip(lignes, ret):
                    if x < 0:
                        faux += 1
                    pu_m = arrondi(r * 10_000_000, 1000 + t)
                    pire = max(pire, abs(x * 10_000 - pu_m))
    erreurs += faux
    print(f'  20 %, 8,5 % et sans TVA, 0 à 150 paiements à chaque prix : {faux} erreur ; somme des lignes = HT et TTC = retenu partout ;'
          f' écart le plus grand entre une ligne et son prix unitaire : {pire / 10_000:.4f} centime')
    print()

    print('Hausse légale du taux dans le mois : chaque taux a sa ventilation, au taux du jour du paiement')
    print('-' * 72)
    for (t1, t2, n1, n2) in [(200, 210, 50, 50), (85, 90, 4, 5), (85, 90, 50, 50)]:
        parties = []
        total = 0
        for t, n in ((t1, n1), (t2, n2)):
            R = 22 * n
            ht, tva = facture(R, t)
            total += R
            parties.append(f'{n} {au(t)} : {euros(ht)} HT + {euros(tva)} = {euros(R)}')
        print(f'  {" ; ".join(parties)} ; facture {euros(total)} = retenu {euros(total)}, rien à rendre ni à réclamer')
    print()

    print('Comptes de la société (avec TVA déductible) : 627 = HT, 44566 = TVA, 401 = TTC = retenu = 4711 soldé')
    print('-' * 72)
    for (n, t) in [(9, 85), (100, 200), (100, 0)]:
        R = 22 * n
        ht, tva = facture(R, t)
        print(f'  {paiements(n)} {au(t)} : 627 {euros(ht)} + 44566 {euros(tva)} = 401 {euros(ht + tva)} ; 4711 retenu {euros(R)} : '
              f'écart {euros(ht + tva - R)}')
    print()

    print('Statut « Encaissée » : par jour et par taux, la somme retenue ce jour-là ; leur total est le TTC')
    print('-' * 72)
    jours = [(1, 3), (2, 4), (17, 2)]
    R = sum(22 * k for _, k in jours)
    ht, tva = facture(R, 85)
    print('  8,5 % : ' + ' ; '.join(f'jour {j} : {euros(22 * k)}' for j, k in jours)
          + f' ; total {euros(R)} = TTC {euros(ht + tva)}')
    print()

    print('Avoirs d\'une commission remboursée à la main chez Stripe : TVA tirée du cumul remboursé sur la facture')
    print('-' * 72)
    alea = random.Random(20261224)
    essais = 0
    faux = 0
    for t in TAUX:
        for prix in [22, 15, 5]:
            for n in list(range(1, 60)) + [100, 250, 999]:
                ht_f, tva_f = facture(prix * n, t)
                for _ in range(12):
                    rembourses = [prix if alea.random() < 0.8 else alea.randint(1, prix) for _ in range(n)]
                    tout = alea.random() < 0.5
                    if tout:
                        rembourses = [prix] * n
                    ordre = list(range(n))
                    alea.shuffle(ordre)
                    paquets = []
                    i = 0
                    while i < n:
                        k = alea.randint(1, max(1, n // 3))
                        paquets.append(ordre[i:i + k])
                        i += k
                    cumul = 0
                    tva_portee = 0
                    ht_total = 0
                    for paquet in paquets:
                        montant = sum(rembourses[j] for j in paquet)
                        cumul += montant
                        tva = arrondi(cumul * t, 1000 + t) - tva_portee
                        ht = montant - tva
                        tva_portee += tva
                        ht_total += ht
                        essais += 1
                        if tva < 0 or ht < 0 or ht + tva != montant:
                            faux += 1
                    if tout and (ht_total != ht_f or tva_portee != tva_f):
                        faux += 1
    print(f'  {essais} avoirs (taux 20 %, 8,5 %, sans TVA, 21 %, 9 % ; prix 0,22 €, 0,15 €, 0,05 € ; 1 à 999 paiements) : '
          f'{faux} erreur ; HT et TVA jamais négatifs, HT + TVA = montant remboursé ; facture remboursée en entier = '
          f'HT et TVA de la facture')
    erreurs += faux
    for (n, t) in [(100, 200), (100, 85)]:
        ht_f, tva_f = facture(22 * n, t)
        par_fr = n * arrondi(22 * t, 1000 + t)
        print(f'  {paiements(n)} {au(t)} remboursés en entier : facture {euros(ht_f)} HT + {euros(tva_f)} ; avoirs tirés du cumul '
              f'{euros(ht_f)} HT + {euros(tva_f)} ; TVA tirée de chaque `fr_` seul : {euros(par_fr)}, '
              f'soit {euros(par_fr - tva_f)} de TVA rendue en trop')
    print()

    print(f'ERREURS : {erreurs}')
    return 1 if erreurs else 0


if __name__ == '__main__':
    raise SystemExit(main())
