"""Tour 4 : fait de l'option e la manière retenue dans calculs.py et ajoute le point 15.

Usage : python3 -I patch_calculs.py ANCIEN NOUVEAU
Chaque texte cherché doit se trouver le nombre de fois attendu (assert).
"""
import sys

ANCIEN, NOUVEAU = sys.argv[1], sys.argv[2]
s = open(ANCIEN, encoding='utf-8').read()


def r(vieux, neuf, fois=1):
    global s
    assert s.count(vieux) == fois, (vieux[:90], s.count(vieux))
    s = s.replace(vieux, neuf)


# ---------------------------------------------------------------- en-tête
r("""Manière retenue (option a, recommandée), pour chaque taux de la facture :
  R   = somme des retenues de Stripe sur les paiements de ce taux (le taux du jour du paiement) ;
  TVA = arrondi(R x t / (1000 + t)), la TVA contenue dans R ;
  HT  = R - TVA ;
""", """Manière retenue (option e de QW30-6 bis, recommandée depuis le tour 4), pour chaque taux de la facture :
  R   = somme des retenues de Stripe sur les paiements de ce taux (le taux du jour du paiement) ;
  HT  = le plus grand B, en centimes, tel que B + arrondi(B x t / 1000) <= R : le HT exact quand il existe ;
        sinon celui dont la somme avec sa TVA arrondie fait R - 1, le centime de plus allant à la TVA, pris sur
        le HT de l'éditeur, toujours à sa charge ;
  TVA = R - HT ;
L'option a (TVA = arrondi(R x t / (1000 + t)), la TVA contenue dans R arrondie au plus près, et HT = R - TVA),
alternative de QW30-6 bis, se calcule par facture_a(), pour la comparer à la manière retenue (points 14 et 15).
""")
r("""  3. BR-CO-17 strict (TVA = arrondi(HT x t / 1000)) : compte des écarts, toujours d'un centime au plus ;
     la TVA retenue est celle que contient le prix convenu TTC (BOI-TVA-BASE-10-20-20, § 30 : base égale au prix
     diminué de la taxe) ; c'est aussi le taux appliqué au prix hors taxe R x 1000 / (1000 + t) avant l'arrondi
     du HT au centime, ce qui est une lecture de Claude du § 330 de BOI-TVA-DECLA-30-20-20-10 (« appliquer les taux
     légaux de la taxe au prix hors taxe »), lequel ne dit rien de l'arrondi : |TVA - HT x t / 1000| reste sous
     un centime (au plus 0,5 x (1 + t)) ;
""", """  3. BR-CO-17 strict (TVA = arrondi(HT x t / 1000)) : compte des écarts, toujours d'un centime au plus ;
     HT + TVA = R, la base étant le prix convenu TTC diminué de la taxe (BOI-TVA-BASE-10-20-20, § 30) ; quand
     aucun HT n'est exact, la TVA est arrondi(HT x t) + 1 centime, ce centime pris sur le HT de l'éditeur ;
     |TVA - HT x t / 1000| reste sous un centime (au plus 0,5 + t centime) ;
""")
r("""     dirait payé un centime qui ne l'a pas été ; TVA écrite comparée à la TVA contenue ;
""", """     dirait payé un centime qui ne l'a pas été ; sa TVA est celle de la manière retenue, qui l'écrit sans BT-114 ;
""")
r("""     TVA = arrondi(C x t / (1000 + t)) - TVA déjà portée par les avoirs précédents de ce taux, C étant tout ce
""", """     TVA = C - HT(C) - TVA déjà portée par les avoirs précédents de ce taux, HT(C) calculé comme le HT de la
     facture (option e), C étant tout ce
""")
r("""     ligne(k) - retenue(k) / (1 + t) = delta x retenue(k) / R + e(k) - e(k-1), avec |delta| <= 0,5 centime (le HT
     arrondi au centime) et e(k) dans ]-0,5 ; 0,5] centime (le cumul arrondi), e(0) = e(n) = 0 : l'écart reste
     sous 1,5 centime, plus le demi-millionième d'euro du prix à six décimales, donc toujours sous 0,02 € ;
""", """     ligne(k) - retenue(k) / (1 + t) = delta x retenue(k) / R + e(k) - e(k-1), avec |delta| <= (0,5 + t) / (1 + t)
     centime (HT de l'option e, R / (1 + t) moins au plus ce montant, plus au plus 0,5 / (1 + t)) et e(k) dans
     ]-0,5 ; 0,5] centime (le cumul arrondi), e(0) = e(n) = 0 : l'écart reste sous 1 + (0,5 + t) / (1 + t) centime,
     moins de 1,6 centime à tout taux sous 25 %, plus le demi-millionième d'euro du prix à six décimales, donc
     toujours sous 0,02 € (avec l'option a, |delta| <= 0,5 et la borne est 1,5 centime) ;
""")
r("""     exactement. Ses tirages au hasard ont leur propre graine : la sortie des points 1 à 13 ne change pas.
""", """     exactement. Ses tirages au hasard ont leur propre graine.
 15. tour 4, option e retenue : les points 1 à 13 calculent désormais la facture et les avoirs avec l'option e
     (facture(), tva_cumul()) ; le point 14 garde sa comparaison des deux options (facture_a()). Le point 15 compte :
     les totaux dont la TVA écrite dépasse la TVA contenue dans R, et de combien, avec a et avec e (0,22 €, 1 à
     100 000 paiements, quatre taux : la déduction par la société touche les deux options de la même façon) ; la
     tolérance BR-FREXT-S-09 sous la forme du texte de l'annexe A, sans arrondi (|TVA - HT x t| <= 0,01 x lignes),
     pour les factures (1 à 100 000 paiements, quatre prix, cinq taux) et pour les avoirs tirés du cumul (avoirs
     d'une commission entière, 1 à 300 commissions ; avoirs de `fr_` partiels ou entiers tirés au hasard), avec e et
     avec a ; la forme arrondie du schematron FNFE, jamais dépassée ; le plus petit exemple d'avoir d'une ligne
     hors de la forme non arrondie, à 8,5 % et à 21 %, avec e. Graines propres.
""")

# ---------------------------------------------------------------- facture : option e ; option a gardée
r('''def facture(R, t):
    tva = arrondi(R * t, 1000 + t)
    return R - tva, tva
''', '''def facture_a(R, t):
    """Option a de QW30-6 bis (alternative) : TVA contenue dans R, arrondie au plus près ; HT = R - TVA."""
    tva = arrondi(R * t, 1000 + t)
    return R - tva, tva


def facture(R, t):
    """Manière retenue, option e de QW30-6 bis : HT = le plus grand B tel que B + arrondi(B x t) <= R ; TVA = R - HT."""
    ht = ht_e(R, t)
    return ht, R - ht


def tva_cumul(C, t):
    """TVA de tout ce qui a été remboursé sur une facture à un taux (cumul C), au calcul de la facture."""
    return C - ht_e(C, t)
''')

# ---------------------------------------------------------------- main
r("""              f'{ecart_max / 1000:.3f} centime (sous un centime : TVA contenue dans le prix TTC)')""",
  """              f'{ecart_max / 1000:.3f} centime (sous un centime)')""")
r("""            print(f'  piste du montant de l\\'arrondi (total un centime au-dessus) : TVA écrite plus grande d\\'un centime '
                  f'que la TVA contenue dans la somme retenue dans {bt114} cas sur {nb_sans}')""",
  """            print(f'  piste du montant de l\\'arrondi (total un centime au-dessus) : TVA différente de celle de la manière '
                  f'retenue, qui l\\'écrit sans montant de l\\'arrondi, dans {bt114} cas sur {nb_sans}')""")
r("""            if arrondi(bp * 85, 1000) != facture(R, 85)[1]:""",
  """            if arrondi(bp * 85, 1000) != facture_a(R, 85)[1]:""")
r("""        print(f'  {n_ex} paiements à 8,5 % : retenu {euros(R)} ; TVA contenue {euros(facture(R, 85)[1])} ; '
              f'TVA écrite avec la piste {euros(arrondi(bp * 85, 1000))} : un centime de TVA en plus de celle que contient le prix.')""",
  """        print(f'  {n_ex} paiements à 8,5 % : retenu {euros(R)} ; TVA contenue arrondie au plus près (option a) '
              f'{euros(facture_a(R, 85)[1])} ; TVA écrite avec la piste {euros(arrondi(bp * 85, 1000))}, la même que celle de la '
              f'manière retenue (option e) {euros(facture(R, 85)[1])}, sans montant de l\\'arrondi.')
        if arrondi(bp * 85, 1000) != facture(R, 85)[1]:
            erreurs += 1""")
# avoirs (main)
r("""                        tva = arrondi(cumul * t, 1000 + t) - tva_portee
                        ht = montant - tva""",
  """                        tva = tva_cumul(cumul, t) - tva_portee
                        ht = montant - tva""")
r("""        par_fr = n * arrondi(22 * t, 1000 + t)""", """        par_fr = n * facture(22, t)[1]""")

# ---------------------------------------------------------------- lignes
r("""BORNE_MICRO = 15_000        # 1,5 centime en millionièmes d'euro (borne prouvée, plus le demi-millionième du prix)
""", "")
r("""    print('Méthode retenue (option a de QW30-6 bis) : prix unitaire = retenue / (1 + t) à six décimales, montant de la')
    print('ligne par différence de cumuls. Borne prouvée : ligne(k) - retenue(k) / (1 + t) = delta x retenue(k) / R +')
    print('e(k) - e(k-1), |delta| <= 0,5 centime, e(k) dans ]-0,5 ; 0,5] centime, e(0) = e(n) = 0 : écart sous 1,5 centime')
    print('(plus le demi-millionième d\\'euro du prix), donc sous les 0,02 € de tolérance de R120 chez Peppol.')""",
  """    print('Méthode retenue (option e de QW30-6 bis) : prix unitaire = retenue / (1 + t) à six décimales, montant de la')
    print('ligne par différence de cumuls. Borne prouvée : ligne(k) - retenue(k) / (1 + t) = delta x retenue(k) / R +')
    print('e(k) - e(k-1), |delta| <= (0,5 + t) / (1 + t) centime, e(k) dans ]-0,5 ; 0,5] centime, e(0) = e(n) = 0 : écart')
    print('sous 1 + (0,5 + t) / (1 + t) centime, moins de 1,6 centime à tout taux sous 25 % (plus le demi-millionième d\\'euro')
    print('du prix), donc sous les 0,02 € de tolérance de R120 chez Peppol.')""")
r("""                if m >= BORNE_MICRO + 1:
                    erreurs += 1
        morceaux.append""", """                if m > borne_e_micro(t):
                    erreurs += 1
        morceaux.append""")
r("""                        if m >= BORNE_MICRO + 1:
                            erreurs += 1""", """                        if m > borne_e_micro(t):
                            erreurs += 1""")
r("""        if pire >= BORNE_MICRO + 1:
            erreurs += 1""", """        if pire > borne_e_micro(t):
            erreurs += 1""")
r("""        if m >= BORNE_MICRO + 1:
            erreurs += 1""", """        if m > borne_e_micro(t):
            erreurs += 1""", fois=2)
r("""    print(f'  Borne de 1,5 centime jamais atteinte ; tolérance""", """    print(f'  Borne de 1 + (0,5 + t) / (1 + t) centime (moins de 1,6) jamais atteinte ; tolérance""")

# ---------------------------------------------------------------- avoirs et BR-CO-17
r("""            tva = arrondi(cumul * t, 1000 + t) - tva_portee
            tva_portee += tva
            ht = 22 - tva
            morceaux.append""", """            tva = tva_cumul(cumul, t) - tva_portee
            tva_portee += tva
            ht = 22 - tva
            morceaux.append""")
r("""        stricts = n * arrondi(22 * t, 1000 + t)
        print(f'  Avoirs stricts, chacun le HT exact de 0,22 € ({euros(22 - arrondi(22 * t, 1000 + t))} + '
              f'{euros(arrondi(22 * t, 1000 + t))}) : TVA rendue""", """        stricts = n * facture(22, t)[1]
        print(f'  Avoirs stricts, chacun le HT exact de 0,22 € ({euros(facture(22, t)[0])} + '
              f'{euros(facture(22, t)[1])}) : TVA rendue""")
r("""                tva = arrondi(cumul * t, 1000 + t) - tva_portee
                tva_portee += tva
                ht = 22 - tva
                ht_total += ht""", """                tva = tva_cumul(cumul, t) - tva_portee
                tva_portee += tva
                ht = 22 - tva
                ht_total += ht""")
r("""            tva = arrondi(cumul * t, 1000 + t) - tva_portee
            tva_portee += tva
            ht = A - tva
            if ht < 0""", """            tva = tva_cumul(cumul, t) - tva_portee
            tva_portee += tva
            ht = A - tva
            if ht < 0""")
r("""          f'deux arrondis du cumul), soit au plus 0,02 €, tolérance de R120 chez Peppol')""",
  """          f'deux arrondis du cumul ; avec l\\'option e, le HT du cumul reste dans une plage d\\'un centime autour de son '
          f'montant / (1 + t)), soit au plus 0,02 €, tolérance de R120 chez Peppol')""")

# ---------------------------------------------------------------- point 14 : comparaison a / e
r("""    print('Sens du centime (option a) et option e de QW30-6 bis (le centime toujours à la charge de l\\'éditeur)')""",
  """    print('Sens du centime (option a, alternative) et option e de QW30-6 bis (le centime toujours à la charge de l\\'éditeur,')
    print('manière retenue depuis le tour 4)')""")
r("""        ha, ta = facture(R, t)
        he, te = facture_e(R, t)
        print(f'  {paiements(n)}""", """        ha, ta = facture_a(R, t)
        he, te = facture_e(R, t)
        print(f'  {paiements(n)}""")
r("""    ha, ta = facture(440, 85)
    he, te = facture_e(440, 85)
    if (ha, ta, he, te) != (406, 34, 405, 35) or facture(198, 85) != facture_e(198, 85) or facture(198, 85) != (182, 16):""",
  """    ha, ta = facture_a(440, 85)
    he, te = facture_e(440, 85)
    if (ha, ta, he, te) != (406, 34, 405, 35) or facture_a(198, 85) != facture_e(198, 85) or facture_a(198, 85) != (182, 16):""")
r("""        sans += 1
        ha, ta = facture(R, 85)
        if ta < arrondi(ha * 85, 1000):""", """        sans += 1
        ha, ta = facture_a(R, 85)
        if ta < arrondi(ha * 85, 1000):""")
r("""                R = p * n
                ha, ta = facture(R, t)
                he, te = facture_e(R, t)""", """                R = p * n
                ha, ta = facture_a(R, t)
                he, te = facture_e(R, t)""")

# ---------------------------------------------------------------- point 15
r("""    erreurs += sens_du_centime_et_option_e(exacts)
""", """    erreurs += sens_du_centime_et_option_e(exacts)
    erreurs += tour4_option_e_deduction_et_tolerance(exacts)
""")
r('''

if __name__ == '__main__':
    raise SystemExit(main())''', '''

def tour4_option_e_deduction_et_tolerance(exacts):
    erreurs = 0
    print('Tour 4 : option e retenue ; TVA écrite face à la TVA contenue ; tolérance BR-FREXT-S-09 sans arrondi')
    print('-' * 72)
    print('TVA contenue dans R : R x t / (1 + t), sans arrondi. Forme arrondie de BR-FREXT-S-09 (schematron FNFE) :')
    print('|TVA - arrondi(HT x t)| <= 0,01 x lignes ; forme non arrondie (texte de l\\'annexe A) : |TVA - HT x t| <= 0,01 x lignes.')
    # 1. TVA écrite au-dessus de la TVA contenue, options a et e, 0,22 €, 1 à 100 000 paiements.
    for t in (200, 85, 210, 90):
        morceaux = []
        for nom, f in (('a', facture_a), ('e', facture)):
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
            morceaux.append(f'option {nom} au-dessus dans {dessus} totaux, d\\'au plus {pire / (1000 + t):.4f} c')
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
        print(f'  {euros(R)} à 8,5 % : option e {euros(ht)} HT + {euros(tva)} (HT x taux {ht * 85 / 1000:.3f} c, arrondi '
              f'{euros(arrondi(ht * 85, 1000))}) ; option a {euros(ha)} HT + {euros(ta)} ; TVA contenue {R * 85 / 1085:.4f} c')
    if facture(440, 85) != (405, 35) or facture(198, 85) != (182, 16):
        erreurs += 1
    # 2. Factures : forme non arrondie, 1 à 100 000 paiements, quatre prix, cinq taux, option e.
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
    print(f'  Factures (option e ; 0,22, 0,15, 0,10 et 0,05 € ; 1 à 100 000 paiements ; 20 %, 8,5 %, sans TVA, 21 %, 9 %) : '
          f'|TVA - HT x t| au plus {pire[0] / 1000:.3f} c (à {NOM_TAUX[pire[1][1]]}), sous un centime : forme non arrondie '
          f'toujours tenue, comme la forme arrondie')
    # 3. Avoirs d'une commission entière, factures de 1 à 300 commissions remboursées une à une.
    print('  Avoirs d\\'une commission entière (factures de 1 à 300 commissions de 0,22 € remboursées une à une) :')
    for t in TAUX_LIGNES:
        morceaux = []
        for nom, tv in (('e', tva_cumul), ('a', lambda C, tt: arrondi(C * tt, 1000 + tt))):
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
            if nom == 'e':
                erreurs += hors_ar
            morceaux.append(f'{nom} : TVA différente de arrondi(HT x t) {diff} sur {tot} ({100 * diff / tot:.1f} %), '
                            f'hors forme arrondie {hors_ar}, hors forme non arrondie {hors_na}, écart le plus grand {pire_av / 1000:.3f} c')
        print(f'    {NOM_LIGNES[t]} : ' + ' ; '.join(morceaux))
    # 4. Avoirs de `fr_` partiels ou entiers (trois sur dix partiels), tirés au hasard, une à quatre commissions par avoir.
    print('  Avoirs de `fr_` partiels ou entiers (20 000 factures de 1 à 40 commissions de 0,22 € par taux, chaque `fr_` partiel')
    print('  trois fois sur dix, une à quatre commissions par avoir, jusqu\\'à ce que tout soit rendu) :')
    for t in (200, 85, 210, 90, 100):
        morceaux = []
        for nom, tv in (('e', tva_cumul), ('a', lambda C, tt: arrondi(C * tt, 1000 + tt))):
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
                if nom == 'e' and (ht_tot, deja) != facture(22 * n, t):
                    erreurs += 1
            if nom == 'e':
                erreurs += hors_ar
            morceaux.append(f'{nom} : {n_av} avoirs, hors forme non arrondie {hors_na} ({100 * hors_na / n_av:.3f} %), tous d\\'une '
                            f'ligne ({hors_un} sur {un}), hors forme arrondie {hors_ar}, écart le plus grand par ligne {pire_av / 1000:.3f} c')
        print(f'    {NOM_LIGNES[t]} : ' + ' ; '.join(morceaux))
    # 5. Plus petit exemple, une commission de 0,22 € remboursée en deux `fr_`, option e.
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
    # Exemple du vérificateur (option a : 0,19 € puis 0,13 €) refait avec l'option e.
    v1 = tva_cumul(19, 85)
    v2 = tva_cumul(32, 85) - v1
    print(f'  Exemple de la vérification du tour 4 avec l\\'option e, 8,5 % : 0,19 € = {euros(19 - v1)} + {euros(v1)}, puis 0,13 € = '
          f'{euros(13 - v2)} + {euros(v2)} ({(13 - v2) * 85 / 1000:.3f} c au taux) : dans les deux formes')
    print()
    return erreurs


if __name__ == '__main__':
    raise SystemExit(main())''')

open(NOUVEAU, 'w', encoding='utf-8').write(s)
print('écrit', NOUVEAU)
