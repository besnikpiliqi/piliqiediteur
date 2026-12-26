"""W30 lot 1 bis : facture du mois des commissions tirée de ce que Stripe a retenu.

Usage : python3 -I calculs.py > calculs.txt

Tout se compte en entiers : les montants en centimes, les taux en pour mille (200 = 20 %, 85 = 8,5 %),
le prix unitaire HT en millionièmes d'euro. Arrondi au plus proche, un demi exact vers le haut,
comme partout dans PILIQI (prix-et-tva.md).

Manière retenue (option a de QW30-6 bis, recommandée ; « option e » dans la vérification du tour 4, les lettres
a et e ayant été échangées au tour 4 pour que l'option recommandée soit l'a), pour chaque taux de la facture :
  R   = somme des retenues de Stripe sur les paiements de ce taux (le taux du jour du paiement) ;
  HT  = le plus grand B, en centimes, tel que B + arrondi(B x t / 1000) <= R : le HT exact quand il existe ;
        sinon celui dont la somme avec sa TVA arrondie fait R - 1, le centime de plus allant à la TVA, pris sur
        le HT de l'éditeur, toujours à sa charge ;
  TVA = R - HT ;
  TTC = R ; montant payé (BT-113) = TTC (BT-112) ; montant à payer (BT-115) = 0 ; pas de montant de
  l'arrondi (BT-114) ; cadre S2 « déjà payée ».
  Lignes : une par paiement, quantité 1, prix unitaire HT (BT-146) = retenue x 1000 / (1000 + t) à 6
  décimales, montant net de ligne (BT-131) = cumul(k) - cumul(k-1), cumul(k) = arrondi(HT x S(k) / R),
  S(k) somme des k premières retenues : la somme des lignes est exactement HT (BR-CO-10).

L'option e (TVA = arrondi(R x t / (1000 + t)), la TVA contenue dans R arrondie au plus près, et HT = R - TVA),
alternative de QW30-6 bis, se calcule par facture_a(), pour la comparer à la manière retenue (points 14 et 15).
Les noms des fonctions gardent les lettres d'avant le tour 4 : facture_a() calcule l'option e (au plus près),
ht_e() et borne_e_micro() l'option a (manière retenue).

Le script prouve, pour chaque prix (0,22 € public ; 0,15, 0,10 et 0,05 € de forfaits propres ; 0 €),
chaque taux (20 %, 8,5 %, sans TVA, 21 % et 9 % pour une hausse légale) et chaque nombre de
paiements de 1 à 100 000 :
  1. TTC = HT + TVA = R et montant à payer = 0 : la société paie exactement ce que Stripe a retenu ;
  2. quand un HT exact B existe (B + arrondi(B x t / 1000) = R), la manière retenue le trouve ;
  3. BR-CO-17 strict (TVA = arrondi(HT x t / 1000)) : compte des écarts, toujours d'un centime au plus ;
     HT + TVA = R, la base étant le prix convenu TTC diminué de la taxe (BOI-TVA-BASE-10-20-20, § 30) ; quand
     aucun HT n'est exact, la TVA est arrondi(HT x t) + 1 centime, ce centime pris sur le HT de l'éditeur ;
     |TVA - HT x t / 1000| reste sous un centime (au plus 0,5 + t centime) ;
  4. tolérance française EXTCTCFR-BR-S-9 / BR-FREXT-S-09, telle que l'écrit le schematron FNFE du profil :
     |TVA - arrondi(HT x t / 1000)| <= 1 centime x nombre de lignes ;
  5. lignes : somme = HT, chaque ligne à 2 décimales, prix unitaire à 6 décimales, écart de chaque
     ligne à quantité x prix unitaire ;
  6. total sans HT exact : le total un centime au-dessus et celui un centime au-dessous ont-ils un HT exact ;
  7. piste écartée du montant de l'arrondi (BT-114 = -0,01 €) : en cadre S2, BR-FR-CO-09 (XP Z12-012, annexe A)
     et XP Z12-014, cas n° 2, veulent le montant payé (BT-113) égal au TTC (BT-112) ; un TTC d'un centime au-dessus
     dirait payé un centime qui ne l'a pas été ; sa TVA est celle de la manière retenue, qui l'écrit sans BT-114 ;
  8. secours de deux factures (option b de QW30-6 bis) : un partage du mois en deux totaux qui ont chacun un HT
     exact existe-t-il ;
  9. avoirs d'une commission remboursée à la main chez Stripe (un `fr_` par commission, au plus sa retenue) :
     un avoir porte un ou plusieurs `fr_` d'une même facture ; sa TVA par taux se tire du cumul,
     TVA = C - HT(C) - TVA déjà portée par les avoirs précédents de ce taux, HT(C) calculé comme le HT de la
     facture (option a), C étant tout ce
     qui a été remboursé sur cette facture à ce taux, cet avoir compris ; HT = montant - TVA. Une facture
     remboursée en entier, en un ou plusieurs avoirs, est rendue exactement (HT et TVA), quand une TVA tirée de
     chaque `fr_` seul en rendrait davantage.
 10. prix de 0,01 € à 0,60 € (forfaits propres possibles) à 20 %, 8,5 %, 21 %, 9 % et 10 % : prix dont un total
     n'a ni HT exact ni partage en deux totaux exacts ; l'existence d'un HT exact ne dépend que du total modulo
     une période (6 à 20 %, 217 à 8,5 %, 121 à 21 %, 109 à 9 %, 11 à 10 %), vérifiée, de sorte que le partage ne
     dépend que de n modulo cette période dès n > période : le chercher jusqu'à 3 000 paiements couvre tout n.
 11. écart d'une ligne à quantité x prix unitaire (BT-131 face à BT-129 x BT-146 ; règle PEPPOL-EN16931-R120, que
     l'annexe A de XP Z12-012 cite dans sa seule colonne CIUS, et que le schematron de Peppol BIS Billing 3
     applique avec une tolérance de 0,02 €) : un mois à un prix (prix ci-dessus, 1 à 2 000 paiements), un mois à
     deux prix (0,22 € et chaque prix de 0,01 € à 0,99 €, dans les deux ordres, 0 à 25 paiements de chacun, et des
     300 000 mois tirés au hasard, deux prix de 0,01 € à 0,99 € mêlés, 1 à 60 paiements), aux six taux ; preuve de la borne :
     ligne(k) - retenue(k) / (1 + t) = delta x retenue(k) / R + e(k) - e(k-1), avec |delta| <= (0,5 + t) / (1 + t)
     centime (HT de l'option a, R / (1 + t) moins au plus ce montant, plus au plus 0,5 / (1 + t)) et e(k) dans
     ]-0,5 ; 0,5] centime (le cumul arrondi), e(0) = e(n) = 0 : l'écart reste sous 1 + (0,5 + t) / (1 + t) centime,
     moins de 1,6 centime à tout taux sous 25 %, plus le demi-millionième d'euro du prix à six décimales, donc
     toujours sous 0,02 € (avec l'option e, |delta| <= 0,5 et la borne est 1,5 centime) ;
 12. secours vérifié qui supprime cet écart en gardant une ligne par paiement : prix unitaire de chaque ligne égal
     à son montant (deux décimales) ; quantité x prix unitaire = montant de la ligne exactement, somme des lignes =
     HT, prix unitaires jamais négatifs ; compte des prix unitaires différents d'un même prix et de leur écart au
     prix hors taxe exact ;
 13. avoirs tirés du cumul face à BR-CO-17 strict : avoirs d'une commission chacun, facture remboursée en entier,
     de 1 à 300 commissions, aux six taux : part des avoirs dont la TVA n'est pas arrondi(HT x t), écart toujours
     d'un centime au plus (tolérance BR-FREXT-S-09) ; avoirs stricts un à un, qui rendraient plus de TVA que la
     facture n'en porte ; avoirs de plusieurs lignes (`fr_` partiels, deux prix mêlés) : écart d'une ligne à
     quantité x prix unitaire, sous la borne prouvée de 2 centimes (au plus 0,02 €).
 14. sens du centime et option a de QW30-6 bis (tour 3, alors lettrée e) : pour un total sans HT exact, l'option e écrit la TVA que
     contient la somme, arrondie au plus près ; elle est tantôt un centime au-dessus, tantôt un centime au-dessous de
     arrondi(HT x t), compte fait par prix et par taux de 1 à 100 000 paiements (et de 1 à 20 000 pour 0,22 € à 8,5 %).
     Option a, le centime toujours à la charge de l'éditeur : HT = le plus grand B tel que B + arrondi(B x t) <= R,
     TVA = R - HT. Le script vérifie : HT + TVA = R, jamais négatifs ; même HT que l'option e quand un HT exact
     existe ; sinon TVA = arrondi(HT x t) + 1 centime, la même que celle de la piste écartée du montant de l'arrondi
     (total un centime au-dessus), au plus un centime au-dessus de celle de l'option e et toujours au-dessus de la TVA
     contenue dans la somme, d'au plus (0,5 + t) / (1 + t) centime ; tolérance BR-FREXT-S-09 tenue ; lignes par cumul :
     borne 1 + (0,5 + t) / (1 + t) centime (|delta| <= (0,5 + t) / (1 + t)), sous 0,02 € ; avoirs tirés du cumul
     avec la même règle : jamais négatifs, dans la tolérance, ligne d'un avoir sous 2 centimes, facture rendue
     exactement. Ses tirages au hasard ont leur propre graine.
 15. tour 4, option a retenue (« option e » de la vérification) : les points 1 à 13 calculent désormais la facture et les avoirs avec l'option a
     (facture(), tva_cumul()) ; le point 14 garde sa comparaison des deux options (facture_a()). Le point 15 compte :
     les totaux dont la TVA écrite dépasse la TVA contenue dans R, et de combien, avec a et avec e (0,22 €, 1 à
     100 000 paiements, quatre taux : la déduction par la société touche les deux options de la même façon) ; la
     tolérance BR-FREXT-S-09 sous la forme du texte de l'annexe A, sans arrondi (|TVA - HT x t| <= 0,01 x lignes),
     pour les factures (1 à 100 000 paiements, quatre prix, cinq taux) et pour les avoirs tirés du cumul (avoirs
     d'une commission entière, 1 à 300 commissions ; avoirs de `fr_` partiels ou entiers tirés au hasard), avec a et
     avec e ; la forme arrondie du schematron FNFE, jamais dépassée ; le plus petit exemple d'avoir d'une ligne
     hors de la forme non arrondie, à 8,5 % et à 21 %, avec a. Graines propres.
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


def facture_a(R, t):
    """Option e de QW30-6 bis (alternative) : TVA contenue dans R, arrondie au plus près ; HT = R - TVA."""
    tva = arrondi(R * t, 1000 + t)
    return R - tva, tva


def facture(R, t):
    """Manière retenue, option a de QW30-6 bis : HT = le plus grand B tel que B + arrondi(B x t) <= R ; TVA = R - HT."""
    ht = ht_e(R, t)
    return ht, R - ht


def tva_cumul(C, t):
    """TVA de tout ce qui a été remboursé sur une facture à un taux (cumul C), au calcul de la facture."""
    return C - ht_e(C, t)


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
                if abs(tva - arrondi(ht * t, 1000)) > n:      # BR-FREXT-S-09 : |BT-117 - arrondi(BT-116 x taux)| <= 0,01 x lignes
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
              f'{ecart_max / 1000:.3f} centime (sous un centime)')
        print(f'  tolérance BR-FREXT-S-09 (|TVA - arrondi(HT x taux)| <= 1 centime x nombre de lignes) : {"tenue partout" if tol else "DÉPASSÉE"}')
        if nb_sans:
            print(f'  total un centime au-dessus et un centime au-dessous toujours avec un HT exact : {"oui" if voisins else "NON"}')
            print(f'  piste du montant de l\'arrondi (total un centime au-dessus) : TVA différente de celle de la manière '
                  f'retenue, qui l\'écrit sans montant de l\'arrondi, dans {bt114} cas sur {nb_sans}')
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
    print('  BR-CO-16 (BT-115 = BT-112 - BT-113 + BT-114) : l\'annexe A et l\'annexe 7 ne la cochent ni au profil')
    print('  EXTENDED-CTC-FR ni au flux 1, mais le schematron FNFE du profil EXTENDED-CTC-FR la garde, bloquante')
    print('  (UBL l. 124, CII l. 94) ; la manière retenue la tient de toute façon : BT-115 = BT-112 - BT-113 = 0, sans BT-114.')
    print(f'  La charge de la société vaudrait {euros(b_plus + tva_plus)} pour {euros(R)} retenus : un centime resterait en 4711.')
    n_ex = None
    for n in range(1, 2000):
        R = 22 * n
        if exacts[85][R] < 0:
            bp = exacts[85][R + 1]
            if arrondi(bp * 85, 1000) != facture_a(R, 85)[1]:
                n_ex = n
                break
    if n_ex:
        R = 22 * n_ex
        bp = exacts[85][R + 1]
        print(f'  {n_ex} paiements à 8,5 % : retenu {euros(R)} ; TVA contenue arrondie au plus près (option e) '
              f'{euros(facture_a(R, 85)[1])} ; TVA écrite avec la piste {euros(arrondi(bp * 85, 1000))}, la même que celle de la '
              f'manière retenue (option a) {euros(facture(R, 85)[1])}, sans montant de l\'arrondi.')
        if arrondi(bp * 85, 1000) != facture(R, 85)[1]:
            erreurs += 1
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
                        tva = tva_cumul(cumul, t) - tva_portee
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
        par_fr = n * facture(22, t)[1]
        print(f'  {paiements(n)} {au(t)} remboursés en entier : facture {euros(ht_f)} HT + {euros(tva_f)} ; avoirs tirés du cumul '
              f'{euros(ht_f)} HT + {euros(tva_f)} ; TVA tirée de chaque `fr_` seul : {euros(par_fr)}, '
              f'soit {euros(par_fr - tva_f)} de TVA rendue en trop')
    print()

    erreurs += lignes_et_prix_unitaire()
    erreurs += avoirs_et_br_co_17()
    erreurs += sens_du_centime_et_option_e(exacts)
    erreurs += tour4_option_e_deduction_et_tolerance(exacts)

    print(f'ERREURS : {erreurs}')
    return 1 if erreurs else 0


TAUX_LIGNES = [200, 85, 0, 210, 90, 100]
NOM_LIGNES = {200: '20 %', 85: '8,5 %', 0: 'sans TVA', 210: '21 %', 90: '9 %', 100: '10 %'}
TOLERANCE_PEPPOL = 20_000   # 0,02 € : tolérance de PEPPOL-EN16931-R120 dans le schematron de Peppol BIS Billing 3


def ecarts_lignes(retenues, t):
    """Écart de chaque ligne (méthode du cumul) à quantité x prix unitaire à six décimales, en millionièmes d'euro.

    Rend aussi les lignes et les prix unitaires du secours (prix unitaire = montant de la ligne)."""
    R = sum(retenues)
    ht, tva = facture(R, t)
    lignes = lignes_cumul(ht, retenues)
    ecarts = []
    for x, r in zip(lignes, retenues):
        pu_m = arrondi(r * 10_000_000, 1000 + t)
        ecarts.append(abs(x * 10_000 - pu_m))
    return ht, tva, lignes, ecarts


def lignes_et_prix_unitaire():
    erreurs = 0
    print('Écart d\'une ligne à quantité x prix unitaire (BT-131 face à BT-129 x BT-146)')
    print('-' * 72)
    print('Méthode retenue (option a de QW30-6 bis) : prix unitaire = retenue / (1 + t) à six décimales, montant de la')
    print('ligne par différence de cumuls. Borne prouvée : ligne(k) - retenue(k) / (1 + t) = delta x retenue(k) / R +')
    print('e(k) - e(k-1), |delta| <= (0,5 + t) / (1 + t) centime, e(k) dans ]-0,5 ; 0,5] centime, e(0) = e(n) = 0 : écart')
    print('sous 1 + (0,5 + t) / (1 + t) centime, moins de 1,6 centime à tout taux sous 25 % (plus le demi-millionième d\'euro')
    print('du prix), donc sous les 0,02 € de tolérance de R120 chez Peppol.')
    # Exemple du vérificateur : 2 paiements à 20 %.
    ht, tva, lignes, ecarts = ecarts_lignes([22, 22], 200)
    print(f'  2 paiements à 20 % : retenu {euros(44)} ; HT {euros(ht)} ; TVA {euros(tva)} ; lignes '
          f'{", ".join(euros(x) for x in lignes)} pour le même prix unitaire {pu(arrondi(22 * 10_000_000, 1200))} ; '
          f'arrondi(1 x prix unitaire) = {euros(arrondi(arrondi(22 * 10_000_000, 1200), 10_000))} ; '
          f'écart le plus grand {max(ecarts) / 10_000:.4f} centime')
    if lignes != [19, 18] or ht != 37:
        erreurs += 1
    ht, tva, lignes, ecarts = ecarts_lignes([22] * 100, 200)
    print(f'  100 paiements à 20 % : HT {euros(ht)} ; {lignes.count(19)} lignes à 0,19 € et {lignes.count(18)} à 0,18 €, '
          f'même prix unitaire {pu(arrondi(22 * 10_000_000, 1200))} ; écart le plus grand {max(ecarts) / 10_000:.4f} centime')
    if lignes.count(19) + lignes.count(18) != 100 or sum(lignes) != ht:
        erreurs += 1
    # Mois à un prix, chaque prix de 0,01 € à 0,99 €, 1 à 400 paiements.
    print('  Mois à un prix (0,01 € à 0,99 €, 1 à 400 paiements), écart le plus grand par taux :')
    morceaux = []
    for t in TAUX_LIGNES:
        pire = (0, None)
        for prix in range(1, 100):
            for n in range(1, 401):
                _, _, _, ec = ecarts_lignes([prix] * n, t)
                m = max(ec)
                if m > pire[0]:
                    pire = (m, (prix, n))
                if m > borne_e_micro(t):
                    erreurs += 1
        morceaux.append(f'{NOM_LIGNES[t]} : {pire[0] / 10_000:.4f} c ({euros(pire[1][0])}, {pire[1][1]} paiements)'
                        if pire[1] else f'{NOM_LIGNES[t]} : 0')
    print('    ' + ' ; '.join(morceaux))
    m22 = {}
    for t in TAUX_LIGNES:
        m22[t] = max(max(ecarts_lignes([22] * n, t)[3]) for n in range(1, 2001))
    print('  Prix public seul, 1 à 2 000 paiements : ' + ' ; '.join(f'{NOM_LIGNES[t]} : {m22[t] / 10_000:.4f} c' for t in TAUX_LIGNES))
    # Mois à deux prix : 0,22 € et chaque prix de 0,01 € à 0,99 €, dans les deux ordres.
    print('  Mois à deux prix, 0,22 € puis un autre prix (ou l\'inverse), de 0,01 € à 0,99 €, 0 à 25 paiements de chacun :')
    morceaux = []
    pire_global = (0, None)
    for t in TAUX_LIGNES:
        pire = (0, None)
        for autre in range(1, 100):
            for premier, second in ((22, autre), (autre, 22)):
                for n1 in range(0, 26):
                    for n2 in range(0, 26):
                        if n1 + n2 == 0:
                            continue
                        ret = [premier] * n1 + [second] * n2
                        ht, tva, lignes, ec = ecarts_lignes(ret, t)
                        if sum(lignes) != ht or ht + tva != sum(ret) or min(lignes) < 0:
                            erreurs += 1
                        m = max(ec)
                        if m > borne_e_micro(t):
                            erreurs += 1
                        if m > pire[0]:
                            pire = (m, (premier, second, n1, n2))
        if pire[1] is None:
            morceaux.append(f'{NOM_LIGNES[t]} : 0')
        else:
            morceaux.append(f'{NOM_LIGNES[t]} : {pire[0] / 10_000:.4f} c ({euros(pire[1][0])} x {pire[1][2]} puis '
                            f'{euros(pire[1][1])} x {pire[1][3]})')
        if pire[0] > pire_global[0]:
            pire_global = (pire[0], (t,) + pire[1])
    for x in morceaux:
        print('    ' + x)
    # Couples relevés par le vérificateur.
    for (p1, p2, t) in [(22, 25, 85), (5, 22, 90), (22, 15, 200), (22, 15, 85)]:
        pire = 0
        for n1 in range(0, 151):
            for n2 in range(0, 151):
                if n1 + n2 == 0:
                    continue
                pire = max(pire, max(ecarts_lignes([p1] * n1 + [p2] * n2, t)[3]))
        print(f'    {euros(p1)} puis {euros(p2)} {au(t) if t in NOM_TAUX else "à " + NOM_LIGNES[t]}, 0 à 150 paiements de chacun : '
              f'{pire / 10_000:.4f} c')
        if pire > borne_e_micro(t):
            erreurs += 1
    # Paiements des deux prix mêlés dans le mois, tirés au hasard (l'ordre des lignes compte).
    alea = random.Random(20261224 + 2)
    pire = (0, None)
    essais = 0
    for _ in range(300_000):
        p1, p2 = alea.sample(range(1, 100), 2)
        k = alea.randint(1, 60)
        t = alea.choice(TAUX_LIGNES)
        ret = [alea.choice((p1, p2)) for _ in range(k)]
        ht, tva, lignes, ec = ecarts_lignes(ret, t)
        essais += 1
        if sum(lignes) != ht or min(lignes) < 0:
            erreurs += 1
        m = max(ec)
        if m > borne_e_micro(t):
            erreurs += 1
        if m > pire[0]:
            pire = (m, (t, ret))
    print(f'  {essais} mois tirés au hasard (deux prix de 0,01 € à 0,99 €, mêlés, 1 à 60 paiements, six taux) : écart le plus grand '
          f'{pire[0] / 10_000:.4f} c, à {NOM_LIGNES[pire[1][0]]}, retenues {", ".join(euros(x) for x in pire[1][1])}')
    for (ret, t) in [([5, 22, 5], 90)]:
        m = max(ecarts_lignes(ret, t)[3])
        print(f'    retenues {", ".join(euros(x) for x in ret)} à {NOM_LIGNES[t]} : écart le plus grand {m / 10_000:.4f} c')
        if m > borne_e_micro(t):
            erreurs += 1
    print(f'  Borne de 1 + (0,5 + t) / (1 + t) centime (moins de 1,6) jamais atteinte ; tolérance de R120 chez Peppol (0,02 €) toujours tenue : '
          f'{"oui" if erreurs == 0 else "NON"}')
    print()

    print('Secours vérifié (QW30-6 bis) : prix unitaire de chaque ligne égal à son montant, une ligne par paiement')
    print('-' * 72)
    faux = 0
    nuls = 0
    pire_pu = 0
    prix_distincts_max = 0
    for t in TAUX_LIGNES:
        for prix in range(1, 100):
            for n in range(1, 301):
                ht, tva = facture(prix * n, t)
                lignes = lignes_cumul(ht, [prix] * n)
                pus = lignes[:]   # prix unitaire = montant de la ligne, deux décimales
                if any(1 * u != x for u, x in zip(pus, lignes)) or sum(lignes) != ht or min(pus) < 0:
                    faux += 1
                nuls += sum(1 for u in pus if u == 0)
                prix_distincts_max = max(prix_distincts_max, len(set(pus)))
                exact_m = arrondi(prix * 10_000_000, 1000 + t)
                pire_pu = max(pire_pu, max(abs(u * 10_000 - exact_m) for u in pus))
    erreurs += faux
    print(f'  Prix de 0,01 € à 0,99 €, 1 à 300 paiements, six taux : {faux} erreur ; quantité x prix unitaire = montant '
          f'de chaque ligne exactement (R120 tenue sans tolérance) ; somme des lignes = HT ; prix unitaires jamais négatifs ;')
    print(f'  au plus {prix_distincts_max} prix unitaires différents pour un même prix ; écart le plus grand entre un prix '
          f'unitaire et le prix hors taxe exact : {pire_pu / 10_000:.4f} c ; lignes à 0,00 € (prix d\'un ou deux centimes) : {nuls}')
    ht, tva = facture(2200, 200)
    lignes = lignes_cumul(ht, [22] * 100)
    print(f'  100 paiements à 20 % : {lignes.count(19)} lignes « 1 x 0,19 € = 0,19 € » et {lignes.count(18)} lignes '
          f'« 1 x 0,18 € = 0,18 € » ; HT {euros(sum(lignes))} ; arrondir chaque ligne seule ({euros(arrondi(22 * 1000, 1200))}) '
          f'donnerait {euros(100 * arrondi(22 * 1000, 1200))} au lieu de {euros(ht)}')
    if 100 * arrondi(22 * 1000, 1200) == ht:
        erreurs += 1
    print()
    return erreurs


def avoirs_et_br_co_17():
    erreurs = 0
    print('Avoirs tirés du cumul face à BR-CO-17 strict (TVA = arrondi(HT x taux)) et à BR-FREXT-S-09')
    print('-' * 72)
    for (n, t) in [(2, 200)]:
        cumul = 0
        tva_portee = 0
        morceaux = []
        for _ in range(n):
            cumul += 22
            tva = tva_cumul(cumul, t) - tva_portee
            tva_portee += tva
            ht = 22 - tva
            morceaux.append(f'{euros(ht)} HT + {euros(tva)} de TVA (strict : {euros(arrondi(ht * t, 1000))})')
        print(f'  Facture de {n} commissions à 20 % ({euros(22 * n)} = {euros(facture(22 * n, t)[0])} HT + '
              f'{euros(facture(22 * n, t)[1])}), remboursées une à une : ' + ' ; puis '.join(morceaux))
        stricts = n * facture(22, t)[1]
        print(f'  Avoirs stricts, chacun le HT exact de 0,22 € ({euros(facture(22, t)[0])} + '
              f'{euros(facture(22, t)[1])}) : TVA rendue {euros(stricts)} pour {euros(facture(22 * n, t)[1])} '
              f'facturés, un centime de trop')
    for t in TAUX_LIGNES:
        total = 0
        hors = 0
        hors_tolerance = 0
        for n in range(1, 301):
            ht_f, tva_f = facture(22 * n, t)
            cumul = 0
            tva_portee = 0
            ht_total = 0
            for _ in range(n):
                cumul += 22
                tva = tva_cumul(cumul, t) - tva_portee
                tva_portee += tva
                ht = 22 - tva
                ht_total += ht
                total += 1
                strict = arrondi(ht * t, 1000)
                if tva != strict:
                    hors += 1
                if abs(tva - strict) > 1:                     # BR-FREXT-S-09, une ligne
                    hors_tolerance += 1
                if tva < 0 or ht < 0:
                    erreurs += 1
            if ht_total != ht_f or tva_portee != tva_f:
                erreurs += 1
        erreurs += hors_tolerance
        print(f'  {NOM_LIGNES[t]} : {total} avoirs d\'une commission (factures de 1 à 300 commissions remboursées une à une) ; '
              f'TVA différente de arrondi(HT x taux) : {hors} ({100 * hors / total:.1f} %) ; hors tolérance d\'un centime : '
              f'{hors_tolerance} ; chaque facture rendue exactement')
    # Avoirs de plusieurs lignes : `fr_` partiels ou entiers, deux prix mêlés, paquets de 1 à 6 lignes.
    alea = random.Random(20261224 + 3)
    pire = (0, None)
    faux = 0
    nb_avoirs = 0
    nb_lignes = 0
    BORNE_AVOIR = 20_000    # 2 centimes : HT de l'avoir à moins d'un centime de montant / (1 + t), plus le cumul des lignes
    for _ in range(200_000):
        t = alea.choice(TAUX_LIGNES)
        prix = alea.sample(range(1, 100), 2)
        n = alea.randint(1, 40)
        retenues = [alea.choice(prix) for _ in range(n)]
        ht_f, tva_f = facture(sum(retenues), t)
        frs = []
        for i, r in enumerate(retenues):
            if alea.random() < 0.3:
                continue
            if alea.random() < 0.4 and r > 1:
                a = alea.randint(1, r - 1)
                frs.append((i, a))
                if alea.random() < 0.5:
                    frs.append((i, alea.randint(1, r - a)))
            else:
                frs.append((i, r))
        alea.shuffle(frs)
        cumul = 0
        tva_portee = 0
        k = 0
        while k < len(frs):
            m = alea.randint(1, 6)
            paquet = frs[k:k + m]
            k += m
            par_com = {}
            for i, a in paquet:
                par_com[i] = par_com.get(i, 0) + a
            montants = list(par_com.values())
            A = sum(montants)
            cumul += A
            tva = tva_cumul(cumul, t) - tva_portee
            tva_portee += tva
            ht = A - tva
            if ht < 0 or tva < 0 or abs(tva - arrondi(ht * t, 1000)) > len(montants):
                faux += 1
            lignes = lignes_cumul(ht, montants)
            if sum(lignes) != ht:
                faux += 1
            nb_avoirs += 1
            for x, a in zip(lignes, montants):
                nb_lignes += 1
                if x < 0:
                    faux += 1
                g = abs(x * 10_000 - arrondi(a * 10_000_000, 1000 + t))
                if g > BORNE_AVOIR:
                    faux += 1
                if g > pire[0]:
                    pire = (g, (t, montants, ht, tva))
        if cumul > sum(retenues) or tva_portee > tva_f:
            faux += 1
    erreurs += faux
    print(f'  Avoirs de plusieurs lignes ({nb_avoirs} avoirs, {nb_lignes} lignes ; `fr_` partiels ou entiers, deux prix de 0,01 € à '
          f'0,99 € mêlés, 1 à 6 lignes, six taux) : {faux} erreur ; TVA de chaque avoir dans la tolérance d\'un centime par ligne ; '
          f'somme des lignes = HT de l\'avoir ; TVA des avoirs jamais au-delà de celle de la facture')
    print(f'  Écart d\'une ligne d\'avoir à quantité x prix unitaire : {pire[0] / 10_000:.4f} c au plus trouvé (à '
          f'{NOM_LIGNES[pire[1][0]]}, lignes remboursant {", ".join(euros(x) for x in pire[1][1])} TTC, avoir {euros(pire[1][2])} HT + '
          f'{euros(pire[1][3])}) ; borne prouvée : 2 centimes (HT de l\'avoir à moins d\'un centime de son montant / (1 + t), '
          f'deux arrondis du cumul ; avec l\'option a, le HT du cumul reste dans une plage d\'un centime autour de son '
          f'montant / (1 + t)), soit au plus 0,02 €, tolérance de R120 chez Peppol')
    print()
    return erreurs


def ht_e(C, t):
    """Option a de QW30-6 bis : le plus grand HT B (centimes) tel que B + arrondi(B x t / 1000) <= C."""
    if C <= 0:
        return 0
    b = (C * 1000) // (1000 + t) + 2
    while b + arrondi(b * t, 1000) > C:
        b -= 1
    return b


def facture_e(R, t):
    ht = ht_e(R, t)
    return ht, R - ht


def borne_e_micro(t):
    """Borne des lignes avec l'option a, en millionièmes d'euro : 1 centime + (0,5 + t) / (1 + t) centime + 1."""
    return 10_000 + (10_000 * (500 + t) + (1000 + t) - 1) // (1000 + t) + 1


def sens_du_centime_et_option_e(exacts):
    erreurs = 0
    print('Sens du centime (option e, alternative) et option a de QW30-6 bis (le centime toujours à la charge de l\'éditeur,')
    print('manière retenue depuis le tour 4)')
    print('-' * 72)
    print('Option e : TVA = TVA contenue dans R, arrondie au plus près ; HT = R - TVA.')
    print('Option a : HT = le plus grand B tel que B + arrondi(B x t) <= R ; TVA = R - HT. Même HT que l\'option e quand un')
    print('HT exact existe ; sinon un centime de TVA de plus que arrondi(HT x t), la même TVA que la piste écartée du')
    print('montant de l\'arrondi (total un centime au-dessus), le centime ôté du HT.')
    for (n, t) in [(9, 85), (20, 85)]:
        R = 22 * n
        ha, ta = facture_a(R, t)
        he, te = facture_e(R, t)
        print(f'  {paiements(n)} {au(t)}, {euros(R)} retenus : option e {euros(ha)} HT + {euros(ta)} (HT x taux arrondi '
              f'{euros(arrondi(ha * t, 1000))}) ; option a {euros(he)} HT + {euros(te)} (HT x taux arrondi '
              f'{euros(arrondi(he * t, 1000))})')
    ha, ta = facture_a(440, 85)
    he, te = facture_e(440, 85)
    if (ha, ta, he, te) != (406, 34, 405, 35) or facture_a(198, 85) != facture_e(198, 85) or facture_a(198, 85) != (182, 16):
        erreurs += 1
    # Compte de 1 à 20 000 paiements pour 0,22 € à 8,5 % (chiffres de la vérification du tour 3).
    ex = exacts[85]
    sans = dessous = dessus = 0
    for n in range(1, 20_001):
        R = 22 * n
        if ex[R] >= 0:
            continue
        sans += 1
        ha, ta = facture_a(R, 85)
        if ta < arrondi(ha * 85, 1000):
            dessous += 1
        else:
            dessus += 1
    print(f'  0,22 € à 8,5 %, 1 à 20 000 paiements : {sans} totaux sans HT exact ; TVA de l\'option e un centime '
          f'au-dessous de arrondi(HT x taux) dans {dessous} ({100 * dessous / sans:.1f} %), au-dessus dans {dessus}')
    if (sans, dessous, dessus) != (1567, 829, 738):
        erreurs += 1
    print(f'  De 1 à {N:,} paiements par prix et par taux'.replace(',', ' ') + ' (a = option a, e = option e) :')
    for p in PRIX:
        if p == 0:
            continue
        for t in TAUX:
            ex = exacts[t]
            pu_micro = arrondi(p * 10_000_000, 1000 + t)
            sans = dessous = dessus = differents = 0
            pire_contenue = 0        # (TVA e - TVA contenue) x (1000 + t), en millièmes de centime x (1000 + t)
            pire_ligne = 0
            faux = 0
            for n in range(1, N + 1):
                R = p * n
                ha, ta = facture_a(R, t)
                he, te = facture_e(R, t)
                if he + te != R or he < 0 or te < 0 or abs(te - arrondi(he * t, 1000)) > n:
                    faux += 1
                if ex[R] >= 0:
                    if he != ex[R] or he != ha:
                        faux += 1
                    continue
                sans += 1
                strict_a = arrondi(ha * t, 1000)
                if ta < strict_a:
                    dessous += 1
                else:
                    dessus += 1
                if te != arrondi(he * t, 1000) + 1 or te - ta not in (0, 1) or (te != ta) != (ta < strict_a):
                    faux += 1
                if arrondi(ex[R + 1] * t, 1000) != te:        # même TVA que la piste du montant de l'arrondi
                    faux += 1
                ecart = te * (1000 + t) * 1000 - R * t * 1000   # (TVA e - TVA contenue) x (1000 + t), en millièmes de centime
                if ecart <= 0 or ecart > 1000 * (500 + t):
                    faux += 1
                pire_contenue = max(pire_contenue, ecart / (1000 + t))
                if te != ta:
                    differents += 1
                    if n <= N_LIGNES_EXPLICITES:
                        lignes = lignes_cumul(he, [p] * n)
                        if sum(lignes) != he or min(lignes) < 0:
                            faux += 1
                        for x in lignes:
                            g = abs(x * 10_000 - pu_micro)
                            pire_ligne = max(pire_ligne, g)
                            if g > borne_e_micro(t) or g > TOLERANCE_PEPPOL:
                                faux += 1
            if differents != dessous:
                faux += 1
            erreurs += faux
            if sans == 0:
                print(f'    {euros(p)} {au(t)} : aucun total sans HT exact, les options a et e sont la même facture')
                continue
            print(f'    {euros(p)} {au(t)} : {sans} totaux sans HT exact ; e au-dessous {dessous} ({100 * dessous / sans:.1f} %), '
                  f'au-dessus {dessus} ; a toujours un centime au-dessus, différente de e dans {differents} cas ; '
                  f'TVA de a au-dessus de la TVA contenue d\'au plus {pire_contenue / 1000:.4f} c ; '
                  f'ligne de a (n <= {N_LIGNES_EXPLICITES}, cas différents de e) : {pire_ligne / 10_000:.4f} c '
                  f'(borne {borne_e_micro(t) / 10_000:.4f} c) ; {faux} erreur')
    # Lignes de l'option a dans des mois à deux prix mêlés (graine propre).
    alea = random.Random(20261224 + 14)
    pire = (0, None)
    faux = 0
    for _ in range(100_000):
        p1, p2 = alea.sample(range(1, 100), 2)
        k = alea.randint(1, 60)
        t = alea.choice(TAUX_LIGNES)
        ret = [alea.choice((p1, p2)) for _ in range(k)]
        R = sum(ret)
        he, te = facture_e(R, t)
        if he + te != R or he < 0 or te < 0 or abs(te - arrondi(he * t, 1000)) > k:
            faux += 1
        lignes = lignes_cumul(he, ret)
        if sum(lignes) != he or min(lignes) < 0:
            faux += 1
        for x, r in zip(lignes, ret):
            g = abs(x * 10_000 - arrondi(r * 10_000_000, 1000 + t))
            if g > borne_e_micro(t) or g > TOLERANCE_PEPPOL:
                faux += 1
            if g > pire[0]:
                pire = (g, t)
    erreurs += faux
    print(f'  Option a, 100 000 mois tirés au hasard (deux prix de 0,01 € à 0,99 € mêlés, 1 à 60 paiements, six taux) : '
          f'{faux} erreur ; écart le plus grand d\'une ligne à quantité x prix unitaire {pire[0] / 10_000:.4f} c (à '
          f'{NOM_LIGNES[pire[1]]}) ; bornes : ' + ' ; '.join(f'{NOM_LIGNES[t]} {borne_e_micro(t) / 10_000:.4f} c' for t in TAUX_LIGNES))
    # Avoirs avec l'option a : TVA du cumul = cumul - ht_e(cumul), moins la TVA déjà portée (graine propre).
    alea = random.Random(20261224 + 15)
    faux = 0
    nb_avoirs = 0
    pire = 0
    rendues = 0
    for _ in range(100_000):
        t = alea.choice(TAUX_LIGNES)
        prix = alea.sample(range(1, 100), 2)
        n = alea.randint(1, 40)
        retenues = [alea.choice(prix) for _ in range(n)]
        he_f, te_f = facture_e(sum(retenues), t)
        tout = alea.random() < 0.3
        frs = []
        for i, r in enumerate(retenues):
            if tout:
                frs.append((i, r))
                continue
            if alea.random() < 0.3:
                continue
            if alea.random() < 0.4 and r > 1:
                a = alea.randint(1, r - 1)
                frs.append((i, a))
                if alea.random() < 0.5:
                    frs.append((i, alea.randint(1, r - a)))
            else:
                frs.append((i, r))
        alea.shuffle(frs)
        cumul = 0
        tva_portee = 0
        ht_total = 0
        k = 0
        while k < len(frs):
            m = alea.randint(1, 6)
            paquet = frs[k:k + m]
            k += m
            par_com = {}
            for i, a in paquet:
                par_com[i] = par_com.get(i, 0) + a
            montants = list(par_com.values())
            A = sum(montants)
            cumul += A
            tva = (cumul - ht_e(cumul, t)) - tva_portee
            tva_portee += tva
            ht = A - tva
            ht_total += ht
            nb_avoirs += 1
            if ht < 0 or tva < 0 or abs(tva - arrondi(ht * t, 1000)) > len(montants):
                faux += 1
            lignes = lignes_cumul(ht, montants)
            if sum(lignes) != ht or (lignes and min(lignes) < 0):
                faux += 1
            for x, a in zip(lignes, montants):
                g = abs(x * 10_000 - arrondi(a * 10_000_000, 1000 + t))
                pire = max(pire, g)
                if g > TOLERANCE_PEPPOL:
                    faux += 1
        if cumul > sum(retenues) or tva_portee > te_f:
            faux += 1
        if tout:
            rendues += 1
            if ht_total != he_f or tva_portee != te_f:
                faux += 1
    erreurs += faux
    print(f'  Option a, avoirs tirés du cumul avec la même règle ({nb_avoirs} avoirs, dont {rendues} factures rendues en entier) : '
          f'{faux} erreur ; HT et TVA jamais négatifs ; TVA dans la tolérance d\'un centime par ligne ; ligne d\'un avoir à '
          f'{pire / 10_000:.4f} c au plus de quantité x prix unitaire (sous 2 centimes) ; facture rendue exactement')
    print()
    return erreurs


def tour4_option_e_deduction_et_tolerance(exacts):
    erreurs = 0
    print('Tour 4 : option a retenue ; TVA écrite face à la TVA contenue ; tolérance BR-FREXT-S-09 sans arrondi')
    print('-' * 72)
    print('TVA contenue dans R : R x t / (1 + t), sans arrondi. Forme arrondie de BR-FREXT-S-09 (schematron FNFE) :')
    print('|TVA - arrondi(HT x t)| <= 0,01 x lignes ; forme non arrondie (texte de l\'annexe A) : |TVA - HT x t| <= 0,01 x lignes.')
    # 1. TVA écrite au-dessus de la TVA contenue, options a et e, 0,22 €, 1 à 100 000 paiements.
    for t in (200, 85, 210, 90):
        morceaux = []
        for nom, f in (('a', facture), ('e', facture_a)):
            dessus = 0
            pire = 0                  # (TVA - contenue) x (1000 + t), en centimes x 1000
            for n in range(1, N + 1):
                R = 22 * n
                ht, tva = f(R, t)
                if ht + tva != R or ht < 0 or tva < 0:
                    erreurs += 1
                ecart = tva * (1000 + t) - R * t
                if ecart > 0:
                    dessus += 1
                    pire = max(pire, ecart)
            if pire > 500 + t:        # au plus (0,5 + t) / (1 + t) centime
                erreurs += 1
            morceaux.append(f'option {nom} au-dessus dans {dessus} totaux, d\'au plus {pire / (1000 + t):.4f} c')
        print(f'  0,22 € {au(t) if t in NOM_TAUX else "à " + NOM_LIGNES[t]}, 1 à 100 000 paiements : ' + ' ; '.join(morceaux))
    # Mêmes factures avec a et e, totaux sans HT exact à 8,5 %.
    ex = exacts[85]
    sans = memes = 0
    for n in range(1, N + 1):
        R = 22 * n
        if ex[R] >= 0:
            if facture(R, 85) != facture_a(R, 85):
                erreurs += 1
            continue
        sans += 1
        if facture(R, 85) == facture_a(R, 85):
            memes += 1
    print(f'  0,22 € à 8,5 % : {sans} totaux sans HT exact, dont {memes} où les options a et e font la même facture ; '
          f'chaque total à HT exact, la même facture')
    if (sans, memes) != (7834, 3687):
        erreurs += 1
    for R in (198, 440):
        ht, tva = facture(R, 85)
        ha, ta = facture_a(R, 85)
        print(f'  {euros(R)} à 8,5 % : option a {euros(ht)} HT + {euros(tva)} (HT x taux {ht * 85 / 1000:.3f} c, arrondi '
              f'{euros(arrondi(ht * 85, 1000))}) ; option e {euros(ha)} HT + {euros(ta)} ; TVA contenue {R * 85 / 1085:.4f} c')
    if facture(440, 85) != (405, 35) or facture(198, 85) != (182, 16):
        erreurs += 1
    # 2. Factures : forme non arrondie, 1 à 100 000 paiements, quatre prix, cinq taux, option a.
    pire = (0, None)
    for p in (22, 15, 10, 5):
        for t in TAUX:
            for n in range(1, N + 1):
                R = p * n
                ht, tva = facture(R, t)
                e = abs(1000 * tva - ht * t)          # millièmes de centime
                if e > 1000 * n or e > 500 + t:
                    erreurs += 1
                if e > pire[0]:
                    pire = (e, (p, t, n))
    print(f'  Factures (option a ; 0,22, 0,15, 0,10 et 0,05 € ; 1 à 100 000 paiements ; 20 %, 8,5 %, sans TVA, 21 %, 9 %) : '
          f'|TVA - HT x t| au plus {pire[0] / 1000:.3f} c (à {NOM_TAUX[pire[1][1]]}), sous un centime : forme non arrondie '
          f'toujours tenue, comme la forme arrondie')
    # 3. Avoirs d'une commission entière, factures de 1 à 300 commissions remboursées une à une.
    print('  Avoirs d\'une commission entière (factures de 1 à 300 commissions de 0,22 € remboursées une à une) :')
    for t in TAUX_LIGNES:
        morceaux = []
        for nom, tv in (('a', tva_cumul), ('e', lambda C, tt: arrondi(C * tt, 1000 + tt))):
            tot = diff = hors_ar = hors_na = 0
            pire_av = 0
            for n in range(1, 301):
                deja = 0
                for k in range(1, n + 1):
                    v = tv(22 * k, t) - deja
                    deja += v
                    h = 22 - v
                    tot += 1
                    if v != arrondi(h * t, 1000):
                        diff += 1
                    if abs(v - arrondi(h * t, 1000)) > 1:
                        hors_ar += 1
                    e = abs(1000 * v - h * t)
                    pire_av = max(pire_av, e)
                    if e > 1000:
                        hors_na += 1
            if nom == 'a':
                erreurs += hors_ar
            morceaux.append(f'{nom} : TVA différente de arrondi(HT x t) {diff} sur {tot} ({100 * diff / tot:.1f} %), '
                            f'hors forme arrondie {hors_ar}, hors forme non arrondie {hors_na}, écart le plus grand {pire_av / 1000:.3f} c')
        print(f'    {NOM_LIGNES[t]} : ' + ' ; '.join(morceaux))
    # 4. Avoirs de `fr_` partiels ou entiers (trois sur dix partiels), tirés au hasard, une à quatre commissions par avoir.
    print('  Avoirs de `fr_` partiels ou entiers (20 000 factures de 1 à 40 commissions de 0,22 € par taux, chaque `fr_` partiel')
    print('  trois fois sur dix, une à quatre commissions par avoir, jusqu\'à ce que tout soit rendu) :')
    for t in (200, 85, 210, 90, 100):
        morceaux = []
        for nom, tv in (('a', tva_cumul), ('e', lambda C, tt: arrondi(C * tt, 1000 + tt))):
            alea = random.Random(20261224 + 40 + t)
            n_av = hors_na = hors_ar = un = hors_un = 0
            pire_av = 0
            for _ in range(20_000):
                n = alea.randint(1, 40)
                reste = [22] * n
                cumul = deja = 0
                ht_tot = 0
                while any(reste):
                    idx = [i for i, x in enumerate(reste) if x > 0]
                    choix = alea.sample(idx, alea.randint(1, min(4, len(idx))))
                    m = []
                    for i in choix:
                        a = reste[i] if alea.random() < 0.7 else alea.randint(1, reste[i])
                        reste[i] -= a
                        m.append(a)
                    A = sum(m)
                    cumul += A
                    v = tv(cumul, t) - deja
                    deja += v
                    h = A - v
                    ht_tot += h
                    n_av += 1
                    if v < 0 or h < 0:
                        erreurs += 1
                    e = abs(1000 * v - h * t)
                    pire_av = max(pire_av, (e + len(m) - 1) // len(m))
                    if e > 1000 * len(m):
                        hors_na += 1
                        if len(m) > 1:
                            erreurs += 1           # seuls des avoirs d'une ligne peuvent sortir de la forme non arrondie
                    if abs(v - arrondi(h * t, 1000)) > len(m):
                        hors_ar += 1
                    if len(m) == 1:
                        un += 1
                        if e > 1000:
                            hors_un += 1
                if nom == 'a' and (ht_tot, deja) != facture(22 * n, t):
                    erreurs += 1
            if nom == 'a':
                erreurs += hors_ar
            morceaux.append(f'{nom} : {n_av} avoirs, hors forme non arrondie {hors_na} ({100 * hors_na / n_av:.3f} %), tous d\'une '
                            f'ligne ({hors_un} sur {un}), hors forme arrondie {hors_ar}, écart le plus grand par ligne {pire_av / 1000:.3f} c')
        print(f'    {NOM_LIGNES[t]} : ' + ' ; '.join(morceaux))
    # 5. Plus petit exemple, une commission de 0,22 € remboursée en deux `fr_`, option a.
    for t in (85, 210):
        trouve = None
        for c1 in range(1, 22):
            for c2 in range(c1 + 1, 23):
                A = c2 - c1
                v = tva_cumul(c2, t) - tva_cumul(c1, t)
                h = A - v
                if abs(1000 * v - h * t) > 1000:
                    trouve = (c1, c2, A, h, v)
                    break
            if trouve:
                break
        if trouve is None:
            erreurs += 1
            continue
        c1, c2, A, h, v = trouve
        h1, v1 = c1 - tva_cumul(c1, t), tva_cumul(c1, t)
        hf, vf = facture(22, t)
        print(f'  Exemple {au(t) if t in NOM_TAUX else "à " + NOM_LIGNES[t]} : une commission de 0,22 € ({euros(hf)} HT + {euros(vf)}) '
              f'remboursée en deux fois : {euros(c1)} ({euros(h1)} HT + {euros(v1)}), puis {euros(A)} ({euros(h)} HT + '
              f'{euros(v)}, quand {euros(h)} x taux = {h * t / 1000:.3f} c, arrondi {euros(arrondi(h * t, 1000))}) : '
              f'écart non arrondi {abs(1000 * v - h * t) / 1000:.3f} c, arrondi {abs(v - arrondi(h * t, 1000))} c')
    # Exemple du vérificateur (option e : 0,19 € puis 0,13 €) refait avec l'option a.
    v1 = tva_cumul(19, 85)
    v2 = tva_cumul(32, 85) - v1
    print(f'  Exemple de la vérification du tour 4 avec l\'option a, 8,5 % : 0,19 € = {euros(19 - v1)} + {euros(v1)}, puis 0,13 € = '
          f'{euros(13 - v2)} + {euros(v2)} ({(13 - v2) * 85 / 1000:.3f} c au taux) : dans les deux formes')
    print()
    return erreurs


if __name__ == '__main__':
    raise SystemExit(main())
