"""Chiffres des caisses de SAS Mobile Express depuis le 20/03/2027 (plan à part des caisses, QM96 a ; donnees-fixes l. 171).

Déterministe (graines fixes, aucun appel au hasard du système), en centimes entiers. Écrit, dans etude-caisses/ :
  donnees-caisses.json   agrégats jour par jour (MTR, PAR, VIN), documents fixés, détail des jours montrés, listes, N6.5, Z-258,
                         e-reporting, registre, charges de novembre, grands livres ;
  o-verifications.txt    chaque égalité vérifiée (valeurs fixées par les données fixes, sommes, suites de numéros).
Lancer : python3 -I generer_caisses.py   (code de sortie 1 si une égalité échoue)

Modèle (plan.md, « Modèle », et questions QM115 à QM124) :
 - Total TTC d'un Z = accroissement du grand total « ventes TTC, avoirs en moins » du jour : tickets, factures (particuliers et
   professionnels, pour ce qui reste après leurs acomptes), acomptes reçus, moins les avoirs (caisse-et-clotures.md l. 49, l. 53, l. 68) ;
 - « Net » d'une clôture = ventes aux particuliers au régime général moins leurs avoirs, acompte d'un particulier compris (l. 51, l. 53) ;
 - relevé d'une caisse personnelle = tickets et factures aux particuliers du vendeur, leurs paiements pris au comptoir ; factures aux
   professionnels, leurs avoirs et les virements : clôture seulement (choix du plan, QM117 a ; l. 18 se tait ; l. 57) ;
 - paiement compté dans la clôture du jour où il est saisi (l. 57) : RAC-MTR-2027-000009, reçu le dimanche 28/11, saisi le 29/11.
"""
import datetime as dt
import json
import os
import random

ICI = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
D0 = dt.date(2027, 3, 20)
FIN = dt.date(2027, 12, 31)
JOUR_MONTRE = dt.date(2027, 12, 3)
V = []


def d(s):
    j, m, a = s.split('/')
    return dt.date(int(a), int(m), int(j))


def fd(x):
    return x.strftime('%d/%m/%Y')


def eur(c):
    s = '−' if c < 0 else ''
    c = abs(c)
    e, r = divmod(c, 100)
    t = '{:,}'.format(e).replace(',', ' ')
    return '%s%s,%02d €' % (s, t, r)


def verif(nom, ok, detail=''):
    V.append((nom, bool(ok), detail))


def z_rang(j):
    return j.timetuple().tm_yday - 78


def jours(a, b):
    x = a
    while x <= b:
        yield x
        x += dt.timedelta(days=1)


def tva20(ttc):
    """TVA d'un TTC à 20 %, au centime le plus proche (un demi-centime au centime supérieur)."""
    return (ttc * 20 * 2 + 120) // 240


def repartir(total, poids):
    """Répartit total (centimes) selon poids, en entiers, la somme étant exacte."""
    s = sum(poids)
    out = [total * p // s for p in poids]
    reste = total - sum(out)
    ordre = sorted(range(len(poids)), key=lambda i: -(total * poids[i] % s))
    for i in ordre[:reste]:
        out[i] += 1
    return out


# ------------------------------------------------------------------ documents fixés de Montreuil (l. 124, 125, 131, 144 à 146, 150, 165, 194)
# (date, sorte, numéro, client, type de client, TTC compté dans le jour, réglage du paiement, source)
FIXES = [
    ('06/07/2027', 'facture', 'FAC-MTR-2027-000262', 'Sunrise Trading Ltd', 'pro', 60000, 'payée', 'l. 124 ; N7.7 (600,00 €, 0 %)'),
    ('08/09/2027', 'facture', 'FAC-MTR-2027-000384', 'SAS Nettoyage Pro Est', 'pro', 118440, 'chèque rejeté le 02/12, due', 'l. 124'),
    ('15/09/2027', 'facture', 'FAC-MTR-2027-000385', 'Opérateur Mobile Exemple', 'pro', 84200, 'payée', 'l. 124'),
    ('27/09/2027', 'facture', 'FAC-MTR-2027-000386', 'Éco-organisme (bonus réparation)', 'pro', 31260, 'payée', 'l. 124'),
    ('01/10/2027', 'facture', 'FAC-MTR-2027-000387', 'SAS Nettoyage Pro Est', 'pro', 203470, 'payée', 'l. 124'),
    ('06/10/2027', 'facture', 'FAC-MTR-2027-000388', 'Éco-organisme (bonus réparation)', 'pro', 15640, 'due (échéance 05/12)', 'l. 124'),
    ('18/10/2027', 'facture', 'FAC-MTR-2027-000389', 'Éco-organisme (bonus réparation)', 'pro', 17220, 'payée le 26/11 (virement)', 'l. 124 ; montant : décision du plan'),
    ('19/10/2027', 'facture', 'FAC-MTR-2027-000390', 'SAS Nettoyage Pro Est', 'pro', 267270, 'payée le 24/11 (virement)', 'l. 124 ; E26.5 (encaissé du 24/11)'),
    ('23/10/2027', 'facture', 'FAC-MTR-2027-000391', 'Opérateur Mobile Exemple', 'pro', 135320, 'en retard depuis le 22/11', 'l. 124'),
    ('26/10/2027', 'facture', 'FAC-MTR-2027-000392', 'Éco-organisme (bonus réparation)', 'pro', 24466, 'payée', 'l. 124'),
    ('06/11/2027', 'facture', 'FAC-MTR-2027-000393', 'Éco-organisme (bonus réparation)', 'pro', 229410, 'payée le 30/11 (virement)', 'l. 124'),
    ('12/11/2027', 'acompte', 'RAC-MTR-2027-000008', 'SAS Nettoyage Pro Est', 'pro', 10000, 'reçu', 'l. 125'),
    ('19/11/2027', 'facture', 'FAC-MTR-2027-000394', 'SAS Nettoyage Pro Est', 'pro', 29510, '118,04 € payés le 27/11 ; 177,06 € dus', 'l. 124 ; E23.8'),
    ('22/11/2027', 'facture', 'FAC-MTR-2027-000395', 'Opérateur Mobile Exemple', 'pro', 157280, 'refusée par le client, due', 'l. 124'),
    ('24/11/2027', 'facture', 'FAC-MTR-2027-000396', 'Éco-organisme (bonus réparation)', 'pro', 192910, 'due (échéance 23/01/2028)', 'l. 124 ; E26.5'),
    ('25/11/2027', 'avoir', 'AV-MTR-2027-000036', 'Opérateur Mobile Exemple', 'pro', -11804, 'remboursé par virement le 26/11', 'l. 131'),
    ('27/11/2027', 'facture', 'FAC-MTR-2027-000397', 'Opérateur Mobile Exemple', 'pro', 15751, 'payée par chèque le 30/11', 'l. 124'),
    ('29/11/2027', 'facture', 'FAC-MTR-2027-000398', 'Handyteile Berlin GmbH', 'pro', 60000, 'payée le 29/11 (virement)', 'l. 124 ; N7.4 (600,00 €)'),
    ('29/11/2027', 'acompte', 'RAC-MTR-2027-000009', 'Camille Roux', 'part', 30000, 'virement reçu le 28/11, saisi le 29/11', 'l. 125 ; QM116'),
    ('30/11/2027', 'facture', 'FAC-MTR-2027-000399', 'Sunrise Trading Ltd', 'pro', 60000, 'payée le 30/11 (virement)', 'l. 124 ; F7.7 (600,00 €)'),
    ('30/11/2027', 'facture', 'FAC-MTR-2027-000400', 'professionnel (non montré)', 'pro', 8990, 'payée le 30/11 (virement)', 'l. 124 (non montrée) ; décision du plan'),
    ('30/11/2027', 'facture', 'FAC-MTR-2027-000401', 'professionnel (non montré)', 'pro', 6490, 'payée le 30/11 (virement)', 'idem'),
    ('30/11/2027', 'facture', 'FAC-MTR-2027-000402', 'professionnel (non montré)', 'pro', 12900, 'payée le 30/11 (virement)', 'idem'),
    ('01/12/2027', 'facture', 'FAC-MTR-2027-000403', 'professionnel (non montré)', 'pro', 4990, 'payée le 01/12 (virement)', 'idem'),
    ('01/12/2027', 'facture', 'FAC-MTR-2027-000404', 'professionnel (non montré)', 'pro', 7490, 'payée le 01/12 (virement)', 'idem'),
    ('01/12/2027', 'facture', 'FAC-MTR-2027-000405', 'professionnel (non montré)', 'pro', 11900, 'payée le 01/12 (virement)', 'idem'),
    ('01/12/2027', 'facture', 'FAC-MTR-2027-000406', 'professionnel (non montré)', 'pro', 3990, 'payée le 01/12 (virement)', 'idem'),
    ('01/12/2027', 'facture', 'FAC-MTR-2027-000407', 'Sunrise Trading Ltd', 'pro', 60000, 'soldée par le crédit de AV-MTR-2027-000037', 'l. 131 ; territoires l. 86 (même TTC, 20 %)'),
    ('01/12/2027', 'avoir', 'AV-MTR-2027-000037', 'Sunrise Trading Ltd', 'pro', -60000, 'crédit imputé sur FAC-MTR-2027-000407', 'l. 131 ; QM115'),
    ('01/12/2027', 'facture', 'FAC-MTR-2027-000408', 'SAS Nettoyage Pro Est', 'pro', 35880, '59,00 € crédités (AV-38) ; 299,80 € dus', 'l. 124 ; montant : décision du plan'),
    ('01/12/2027', 'facture', 'FAC-MTR-2027-000409', 'professionnel (non montré)', 'pro', 14500, 'due', 'l. 124, l. 169 ; montant : décision du plan'),
    ('02/12/2027', 'facture', 'FAC-MTR-2027-000410', 'Marion Lefèvre', 'part', 5400, 'due (échéance 01/01/2028)', 'l. 124 ; E7.6 (54,00 €)'),
    ('02/12/2027', 'avoir', 'AV-MTR-2027-000038', 'SAS Nettoyage Pro Est', 'pro', -5900, 'crédit imputé sur FAC-MTR-2027-000408', 'l. 131 ; QM115'),
    ('02/12/2027', 'facture', 'FAC-MTR-2027-000411', 'Julie Bernard', 'part', 4590, 'soldée le 02/12 (carte, R. Diallo)', 'l. 124 (45,90 €, soldée) ; jour : QM117'),
]
FIXES = [dict(date=d(a), sorte=b, numero=c, client=e, type=f, ttc=g, paiement=h, source=i) for a, b, c, e, f, g, h, i in FIXES]
for x in FIXES:
    x['date_txt'] = fd(x['date'])

# totaux du Z fixés par E26.5 et la l. 150, et par F11.7 (01/11) et R14.1 (02/11)
Z_FIXES = {d('01/11/2027'): 238230, d('02/11/2027'): 191900, d('24/11/2027'): 199570, d('25/11/2027'): 198902,
           d('26/11/2027'): 240521, d('27/11/2027'): 240430, d('28/11/2027'): 0, d('29/11/2027'): 143071,
           d('30/11/2027'): 197601, d('01/12/2027'): 297792, d('02/12/2027'): 265771}
# tickets : premier et dernier numéro du jour (l. 146, l. 194 ; F11.7 : TK-7746 et 7747 du 01/11, 7748 et 7749 du 02/11 ; R14.1 : 31 tickets le 02/11)
TK_FIXES = {d('02/11/2027'): (7748, 7778), d('24/11/2027'): (8077, 8078), d('25/11/2027'): (8079, 8094),
            d('26/11/2027'): (8095, 8104), d('27/11/2027'): (8105, 8122), d('28/11/2027'): None,
            d('29/11/2027'): (8123, 8126), d('30/11/2027'): (8127, 8147), d('01/12/2027'): (8148, 8167),
            d('02/12/2027'): (8168, 8190)}
# net des ventes aux particuliers de chaque mois (N6.5-clotures-du-mois ; l. 112) ; mars à mai : décision du plan
NET_MOIS = {3: 1248000, 4: 3126000, 5: 3411560, 6: 3686120, 7: 3717140, 8: 3748160, 9: 3779180, 10: 3810200, 11: 4085010}
MARGE_MOIS = {3: 0, 4: 98000, 5: 112000, 6: 125000, 7: 131000, 8: 118000, 9: 129000, 10: 137000, 11: 0, 12: 0}
# avoirs aux particuliers d'avant novembre : AV-1 à 32 (908,46 €, l. 150 : 1 437,40 − 528,94), AV-33 à 35 (l. 131)
AV_PART = [('20/10/2027', 'AV-MTR-2027-000033', 19900, 'TK-MTR-2027-007556'), ('21/10/2027', 'AV-MTR-2027-000034', 1290, 'TK-MTR-2027-007583'),
           ('27/10/2027', 'AV-MTR-2027-000035', 19900, 'TK-MTR-2027-007628')]
AUTOS = [d(x) for x in ('25/03/2027', '18/04/2027', '23/05/2027', '27/06/2027', '15/08/2027', '19/09/2027', '24/10/2027',
                        '25/11/2027', '28/11/2027', '29/11/2027', '02/12/2027')]


def construire_mtr():
    rng = random.Random(20270320)
    J = {j: dict(date=j, z=z_rang(j), docs=[], tickets_rg=0, marge=0, nb_tk=0, tk=None, avoirs_part=0, nb_av_part=0) for j in jours(D0, FIN)}
    # documents fixés
    for x in FIXES:
        J[x['date']]['docs'].append(x)
    # AV-1 à 32 : un par semaine environ d'avril au 19/10, 908,46 € en tout
    dates_av = [D0 + dt.timedelta(days=14 + 6 * k) for k in range(32)]
    montants = repartir(90846, [rng.randint(5, 40) for _ in range(32)])
    av = []
    for k, (j, m) in enumerate(zip(dates_av, montants), 1):
        av.append(dict(date=j, numero='AV-MTR-2027-%06d' % k, ttc=-m, type='part', ticket=None))
    for a, n, m, t in AV_PART:
        av.append(dict(date=d(a), numero=n, ttc=-m, type='part', ticket=t))
    for x in av:
        J[x['date']]['avoirs_part'] += -x['ttc']
        J[x['date']]['nb_av_part'] += 1
    verif('AV-MTR-2027-000001 à 000036 : 1 437,40 € (l. 150)', sum(-x['ttc'] for x in av) + 11804 == 143740,
          eur(sum(-x['ttc'] for x in av) + 11804))
    # acomptes RAC-1 à 7 (professionnels, 150,00 € chacun, avril à octobre)
    racs = [dict(date=d('%02d/%02d/2027' % (10 + k, 4 + k)), numero='RAC-MTR-2027-%06d' % (k + 1), ttc=15000, type='pro') for k in range(7)]
    for x in racs:
        J[x['date']]['docs'].append(dict(sorte='acompte', numero=x['numero'], client='professionnel (non montré)', type='pro', ttc=x['ttc'],
                                         paiement='reçu (virement)', source='décision du plan', date=x['date'], date_txt=fd(x['date'])))
    return J, av, racs


def docs_du(Jj, sorte=None, typ=None):
    return [x for x in Jj['docs'] if (sorte is None or x['sorte'] == sorte) and (typ is None or x['type'] == typ)]


def autres_du_jour(Jj):
    """Montant compté dans le total du Z hors tickets : factures, acomptes, avoirs (pros et particuliers des docs fixés)."""
    return sum(x['ttc'] for x in Jj['docs'])


J, AVS, RACS = construire_mtr()
rng = random.Random(778)

# --- 1. tickets des jours au total fixé
for j, tot in Z_FIXES.items():
    J[j]['tickets_rg'] = tot - autres_du_jour(J[j]) + J[j]['avoirs_part']
# --- 1 bis. journée du 01/12 (Z-257), montrée par F9.3 et E9.2-fiche-d-une-journee-marge-et-non-soumis (QM134 a) : parmi ses tickets,
#     une vente d'occasion au régime de la marge (l'iPhone SE (2022) · noir du rachat 2027-322 du 06/11, l. 145 : acheté 130,00 €, vendu 180,00 €,
#     marge 50,00 € TTC, 41,67 € HT, 8,33 € de TVA,
#     facture-electronique.md l. 98-99 ; caisse-et-clotures.md l. 52) et une exportation expédiée par l'établissement hors de l'Union
#     (150,00 €, 0 %, facture-electronique.md l. 76-78) ; le total du Z reste celui de la l. 150 (2 977,92 €)
J0112 = d('01/12/2027')
OCC_0112 = dict(prix=18000, achat=13000, marge=5000, objet='Smartphone iPhone SE (2022) · 64 Go · noir, livre de police n° 2027-322 (rachat du 06/11/2027, l. 145)')
EXPORT_0112 = 15000
J[J0112]['marge'] = OCC_0112['prix']
J[J0112]['tickets_rg'] -= OCC_0112['prix']
# --- 2. factures pro d'avant novembre non montrées (FAC-1 à 383 hors 262) : le reste du chiffre jusqu'au 31/10
#        réel au 31/10 = réel du Z-254 − totaux du 01/11 au 28/11 (l. 150)
REEL_Z254 = 39483888
nov = [j for j in jours(d('01/11/2027'), d('28/11/2027'))]
# tickets de novembre : net de novembre (sans avoir aux particuliers en novembre, l. 131) − acompte de particulier (RAC-9) − factures aux particuliers
tk_nov = NET_MOIS[11] - sum(x['ttc'] for j in jours(d('01/11/2027'), d('30/11/2027')) for x in J[j]['docs'] if x['type'] == 'part')
fix_nov = sum(J[j]['tickets_rg'] for j in Z_FIXES if j.month == 11)
libres_nov = [j for j in jours(d('03/11/2027'), d('23/11/2027'))]
poids = [rng.randint(80, 140) for _ in libres_nov]
for j, m in zip(libres_nov, repartir(tk_nov - fix_nov, poids)):
    J[j]['tickets_rg'] = m
tot_01_28 = sum(J[j]['tickets_rg'] - J[j]['avoirs_part'] + autres_du_jour(J[j]) for j in nov)
REEL_31_10 = REEL_Z254 - tot_01_28
# mois de mars à octobre : tickets = net + avoirs aux particuliers du mois ; marge à part
for mo in range(3, 11):
    js = [j for j in J if j.month == mo]
    av_m = sum(J[j]['avoirs_part'] for j in js)
    poids = [rng.randint(80, 140) for _ in js]
    for j, m in zip(js, repartir(NET_MOIS[mo] + av_m, poids)):
        J[j]['tickets_rg'] = m
    jm = [j for j in js if j.day % 5 == 3]
    for j, m in zip(jm, repartir(MARGE_MOIS[mo], [1] * len(jm))):
        J[j]['marge'] = m
pros_avant = REEL_31_10 - sum(NET_MOIS[m] for m in range(3, 11)) - sum(MARGE_MOIS[m] for m in range(3, 11)) \
    - sum(x['ttc'] for j in J if j < d('01/11/2027') for x in J[j]['docs'])
# FAC-1 à 383 (hors 262) : réparties chaque jour ouvré du 22/03 au 07/09 (382 factures)
jf = [j for j in jours(d('22/03/2027'), d('07/09/2027'))]
nums = [n for n in range(1, 384) if n != 262]
poids = [rng.randint(60, 140) for _ in nums]
montants = repartir(pros_avant, poids)
FAC_AUTRES = []
for k, (n, m) in enumerate(zip(nums, montants)):
    j = jf[k * len(jf) // len(nums)]
    x = dict(date=j, date_txt=fd(j), sorte='facture', numero='FAC-MTR-2027-%06d' % n, client='professionnel (non montré)', type='pro',
             ttc=m, paiement='payée', source='non montrée ; montant : décision du plan')
    J[j]['docs'].append(x)
    FAC_AUTRES.append(x)
verif('factures FAC-MTR-2027-000001 à 000383 non montrées : montants positifs', min(montants) > 0, '%d factures, %s' % (len(montants), eur(sum(montants))))

# --- 3. décembre (03/12 à 31/12 : état illustratif du 02/01/2028, N6.5-fiche-d-un-exercice) : 1 400 € par jour environ
DEC03 = [('facture', 'FAC-MTR-2027-000412', 'part', 18900), ('facture', 'FAC-MTR-2027-000413', 'pro', 147600),
         ('facture', 'FAC-MTR-2027-000414', 'part', 13290), ('facture', 'FAC-MTR-2027-000415', 'part', 6900),
         ('facture', 'FAC-MTR-2027-000416', 'pro', 24500), ('facture', 'FAC-MTR-2027-000417', 'part', 58900),
         ('facture', 'FAC-MTR-2027-000418', 'part', 3980), ('avoir', 'AV-MTR-2027-000039', 'part', -13290),
         ('avoir', 'AV-MTR-2027-000041', 'pro', -17706), ('acompte', 'RAC-MTR-2027-000010', 'pro', 30000)]
for s, n, t, m in DEC03:
    J[d('03/12/2027')]['docs'].append(dict(date=d('03/12/2027'), date_txt='03/12/2027', sorte=s, numero=n, client='', type=t, ttc=m,
                                            paiement='', source='l. 124, l. 125, l. 131, l. 136 (suite E23.8 : AV-41 ; AV-40 de la suite C9.1 n’entre pas)'))
for j in jours(d('03/12/2027'), FIN):
    J[j]['tickets_rg'] = 140000 + rng.randint(-30000, 30000)
J[d('03/12/2027')]['tickets_rg'] = 19 * 0 + 145120   # 03/12 : TK-8191 et 8192, puis la journée (état illustratif)

# --- 4. numéros des tickets : 1 à 7747 du 20/03 au 01/11 (7746 et 7747 le 01/11, F11.7) ; ancres de la l. 146 et l. 194
# 1 à 7540 du 20/03 au 19/10 ; 20/10 : 7541 à 7560 (7556, AV-33) ; 21/10 : 7561 à 7590 (7583, AV-34) ; 22/10 au 01/11 : 7591 à 7747
avant = [j for j in jours(D0, d('19/10/2027'))]
blocs = [(avant, repartir(7540, [rng.randint(25, 45) for _ in avant]))]
blocs.append(([d('20/10/2027'), d('21/10/2027')], [20, 30]))
fin_oct = [j for j in jours(d('22/10/2027'), d('01/11/2027'))]
blocs.append((fin_oct, repartir(157, [rng.randint(10, 20) for _ in fin_oct])))
n = 0
for js, nb in blocs:
    for j, k in zip(js, nb):
        J[j]['tk'] = (n + 1, n + k)
        J[j]['nb_tk'] = k
        n += k
for j, r in TK_FIXES.items():
    J[j]['tk'] = r
    J[j]['nb_tk'] = 0 if r is None else r[1] - r[0] + 1
libres = [j for j in jours(d('03/11/2027'), d('23/11/2027'))]
nb = repartir(8076 - 7778, [rng.randint(10, 20) for _ in libres])
n = 7778
for j, k in zip(libres, nb):
    J[j]['tk'] = (n + 1, n + k)
    J[j]['nb_tk'] = k
    n += k
n = 8190
for j in jours(d('03/12/2027'), FIN):
    k = 21 + rng.randint(-5, 5)
    J[j]['tk'] = (n + 1, n + k)
    J[j]['nb_tk'] = k
    n += k
for t, num in (('20/10/2027', 7556), ('21/10/2027', 7583), ('27/10/2027', 7628)):
    verif('ticket %d émis au plus tard le jour de son avoir (%s, l. 131)' % (num, t), J[d(t)]['tk'][1] >= num, str(J[d(t)]['tk']))
verif('01/11 : TK-MTR-2027-007746 et 007747 (F11.7)', J[d('01/11/2027')]['tk'][1] == 7747 and J[d('01/11/2027')]['tk'][0] <= 7746, str(J[d('01/11/2027')]['tk']))

# --- 5. Z, grands totaux, encaissements
MODES = ['CB', 'ESP', 'CHQ']
PAIEMENTS_PRO = {  # paiements de factures et remboursements saisis, hors caisses personnelles (date de saisie : clôture)
    d('24/11/2027'): [('VIR', 267270, 'FAC-MTR-2027-000390')],
    d('26/11/2027'): [('VIR', 17220, 'FAC-MTR-2027-000389')],
    d('27/11/2027'): [('VIR', 11804, 'FAC-MTR-2027-000394')],
    d('29/11/2027'): [('VIR', 60000, 'FAC-MTR-2027-000398'), ('VIR', 30000, 'RAC-MTR-2027-000009')],
    d('30/11/2027'): [('VIR', 60000, 'FAC-MTR-2027-000399'), ('CHQ', 15751, 'FAC-MTR-2027-000397'), ('VIR', 229410, 'FAC-MTR-2027-000393'),
                      ('VIR', 8990, 'FAC-MTR-2027-000400'), ('VIR', 6490, 'FAC-MTR-2027-000401'), ('VIR', 12900, 'FAC-MTR-2027-000402')],
    d('01/12/2027'): [('VIR', 4990, 'FAC-MTR-2027-000403'), ('VIR', 7490, 'FAC-MTR-2027-000404'), ('VIR', 11900, 'FAC-MTR-2027-000405'),
                      ('VIR', 3990, 'FAC-MTR-2027-000406')],
    d('12/11/2027'): [('VIR', 10000, 'RAC-MTR-2027-000008')],
}
REMBOURSEMENTS = {d('26/11/2027'): [('VIR', 11804, 'AV-MTR-2027-000036')]}
CREDITS = {d('01/12/2027'): [(60000, 'AV-MTR-2027-000037 sur FAC-MTR-2027-000407')], d('02/12/2027'): [(5900, 'AV-MTR-2027-000038 sur FAC-MTR-2027-000408')]}
# avoirs aux particuliers d'avant novembre : crédit utilisé sur une vente suivante (1 319,36 €)
for x in AVS:
    CREDITS.setdefault(x['date'], []).append((-x['ttc'], x['numero']))

# détail des jours montrés (relevés : sept dernières journées de vente ; listes : 02/12 et 03/12)
DETAIL = {}
VENDEURS = ('H. Perrin', 'R. Diallo')
PAR_VENDEUR = {d('26/11/2027'): (5, 5), d('27/11/2027'): (9, 9), d('29/11/2027'): (2, 2), d('30/11/2027'): (9, 12),
               d('01/12/2027'): (11, 9), d('02/12/2027'): (11, 12)}
TK_CONNUS = {  # numéro : (vendeur, heure, TTC, mode, référence)
    8190: ('R. Diallo', '18:52', 26800, 'CHQ', 'Chèque n° 2357949'), 8189: ('R. Diallo', '18:26', 500, 'CB', ''),
    8188: ('H. Perrin', '17:54', 3980, 'CB', ''), 8187: ('R. Diallo', '17:29', 1990, 'CB', ''),
    8186: ('H. Perrin', '17:02', 1990, 'CHQ', 'Chèque n° 6194044'), 8185: ('R. Diallo', '16:48', 1990, 'CB', ''),
    8184: ('H. Perrin', '16:21', 3980, 'CB', ''), 8173: ('R. Diallo', '11:37', 1990, 'CB', ''),
    8162: ('H. Perrin', '17:40', 1990, 'CB', ''), 8140: ('R. Diallo', '16:05', 1990, 'CB', ''), 8139: ('H. Perrin', '15:40', 22900, 'CB', ''),
    8138: ('H. Perrin', '15:12', 4990, 'ESP', ''), 8137: ('R. Diallo', '14:30', 1990, 'CB', ''), 8135: ('R. Diallo', '12:10', 1990, 'ESP', ''),
    8134: ('H. Perrin', '11:42', 1990, 'CB', ''), 8133: ('R. Diallo', '11:05', 1990, 'CB', ''), 8124: ('H. Perrin', '15:12', 21890, 'CB', ''),
    8108: ('R. Diallo', '12:20', 1990, 'CB', ''), 8107: ('H. Perrin', '11:58', 1990, 'CB', ''), 8106: ('R. Diallo', '11:15', 1990, 'ESP', ''),
    8105: ('H. Perrin', '09:12', 1990, 'CB', ''),
}
OUVERTURES = {d('02/12/2027'): (('09:04', '19:48'), ('09:53', '19:51')), d('01/12/2027'): (('09:05', '19:06'), ('10:35', '19:23')),
              d('30/11/2027'): (('09:02', '19:35'), ('09:34', '19:08')), d('29/11/2027'): (('10:12', '18:40'), ('10:30', '18:55')),
              d('27/11/2027'): (('09:06', '19:30'), ('09:40', '19:22')), d('26/11/2027'): (('09:03', '19:12'), ('09:50', '19:18'))}


def detailler(j):
    """Tickets d'un jour montré : numéro, vendeur, heure, TTC, mode ; la somme est celle du jour."""
    a, b = J[j]['tk']
    nP, nD = PAR_VENDEUR[j]
    r = random.Random(j.toordinal())
    nums = list(range(a, b + 1))
    vend = {}
    connus = {k: v for k, v in TK_CONNUS.items() if a <= k <= b}
    for k, v in connus.items():
        vend[k] = v[0]
    restP = nP - sum(1 for v in vend.values() if v == 'H. Perrin')
    libres = [k for k in nums if k not in vend]
    r.shuffle(libres)
    for i, k in enumerate(sorted(libres)):
        pass
    lib = sorted(libres)
    choixP = set(lib[::2][:restP]) if restP <= len(lib[::2]) else set(lib[:restP])
    if len(choixP) < restP:
        choixP |= set([k for k in lib if k not in choixP][:restP - len(choixP)])
    for k in lib:
        vend[k] = 'H. Perrin' if k in choixP else 'R. Diallo'
    cible = J[j]['tickets_rg'] + (J[j]['marge'] if j == J0112 else 0)
    poids = [r.randint(30, 160) for _ in lib]
    special = {}
    if j == J0112:
        special = {lib[len(lib) // 2]: ('occasion', OCC_0112['prix']), lib[len(lib) // 2 + 2]: ('exportation', EXPORT_0112)}
    lib2 = [k for k in lib if k not in special]
    reste = cible - sum(v[2] for v in connus.values()) - sum(v[1] for v in special.values())
    lib_m = repartir(reste, [w for k, w in zip(lib, poids) if k not in special]) if lib2 else []
    o = OUVERTURES[j]
    mn = lambda h: int(h[:2]) * 60 + int(h[3:])
    debut = max(mn(o[0][0]), mn(o[1][0]))
    fin = min(mn(o[0][1]), mn(o[1][1])) - 10
    out = []
    for k in nums:
        if k in connus:
            v, h, m, mode, ref = connus[k]
        else:
            v = vend[k]
            m = special[k][1] if k in special else lib_m[lib2.index(k)]
            mode = ['CB', 'CB', 'ESP', 'CHQ', 'CB'][r.randint(0, 4)]
            ref = ('Chèque n° %07d' % r.randint(1000000, 9999999)) if mode == 'CHQ' else ''
            h = None
        out.append(dict(numero='TK-MTR-2027-%06d' % k, vendeur=v, heure=h, ttc=m, mode=mode, reference=ref, client='Client comptoir'))
        if k in special:
            out[-1]['nature'] = special[k][0]
    # la caisse de chaque vendeur s'ouvre à sa première vente (F6.8, E6.6) : la première vente de chacun est à l'heure
    # d'ouverture de sa caisse (OUVERTURES, lue sur les relevés), quand ce ticket n'est pas fixé
    ouv = {'H. Perrin': o[0][0], 'R. Diallo': o[1][0]}
    prem = min(ouv, key=lambda v: mn(ouv[v]))
    autre_v = 'R. Diallo' if prem == 'H. Perrin' else 'H. Perrin'

    def poser(idx, v):
        if nums[idx] in connus:
            return
        if out[idx]['vendeur'] != v:
            for q in range(len(out) - 1, idx, -1):
                if nums[q] not in connus and out[q]['vendeur'] == v:
                    out[q]['vendeur'], out[idx]['vendeur'] = out[idx]['vendeur'], v
                    break
        out[idx]['heure'] = ouv[v]
    if j in (d('30/11/2027'), d('01/12/2027'), d('02/12/2027')):  # journées dont les relevés sont montrés (N6.10, E6.6, F6.8)
        poser(0, prem)
        i_autre = next(q for q in range(1, len(out)) if out[q]['vendeur'] == autre_v)
        poser(i_autre, autre_v)
    # heures des tickets libres : réparties entre les heures fixées qui les entourent (documents-de-vente.md l. 27 et l. 29)
    i = 0
    while i < len(out):
        if out[i]['heure'] is None:
            k = i
            while k < len(out) and out[k]['heure'] is None:
                k += 1
            a0 = mn(out[i - 1]['heure']) if i > 0 else debut
            b0 = mn(out[k]['heure']) if k < len(out) else fin
            if i == 0:
                a0 = min(a0, b0 - (k - i + 1))
            for q in range(i, k):
                t = a0 + (b0 - a0) * (q - i + 1) // (k - i + 1)
                out[q]['heure'] = '%02d:%02d' % divmod(t, 60)
            i = k
        else:
            i += 1
    verif('tickets du %s : %d, de %s à %s, somme %s' % (fd(j), len(out), out[0]['numero'], out[-1]['numero'], eur(sum(x['ttc'] for x in out))),
          sum(x['ttc'] for x in out) == cible and len(out) == b - a + 1 and min(x['ttc'] for x in out) > 0)
    verif('tickets du %s : heures dans l’ordre des numéros' % fd(j), [x['heure'] for x in out] == sorted(x['heure'] for x in out))
    verif('tickets du %s : H. Perrin %d, R. Diallo %d' % (fd(j), nP, nD), sum(1 for x in out if x['vendeur'] == 'H. Perrin') == nP)
    return out


for j in PAR_VENDEUR:
    DETAIL[j] = detailler(j)
# 03/12 au moment des listes (09:08) : TK-8191 et 8192 (l. 194)
DETAIL_03 = [dict(numero='TK-MTR-2027-008191', vendeur='H. Perrin', heure='09:03', ttc=1990, mode='CB', reference='', client='Client comptoir'),
             dict(numero='TK-MTR-2027-008192', vendeur='R. Diallo', heure='09:07', ttc=3980, mode='CB', reference='', client='Client comptoir')]

reel = absolu = 0
cumul = dict(encaisse={m: 0 for m in ['CB', 'ESP', 'CHQ', 'VIR', 'EN_LIGNE']}, credits=0, rembourse={'VIR': 0}, nb_paiements=0,
             nb_paiements_esp=0, avoirs=0, nb_tickets=0, nb_factures=0, nb_avoirs=0, nb_acomptes=0)
Z = []
for j in sorted(J):
    x = J[j]
    docs = x['docs']
    total = x['tickets_rg'] + x['marge'] - x['avoirs_part'] + sum(y['ttc'] for y in docs)
    av_j = x['avoirs_part'] + sum(-y['ttc'] for y in docs if y['sorte'] == 'avoir')
    reel += total
    absolu += total + 2 * av_j
    cumul['avoirs'] += av_j
    # encaissements : tickets (et factures aux particuliers payées au comptoir) par mode
    enc = {m: 0 for m in cumul['encaisse']}
    nbp = 0
    if j in DETAIL:
        for t in DETAIL[j]:
            enc[t['mode']] += t['ttc']
            nbp += 1
        nbp_esp = sum(1 for t in DETAIL[j] if t['mode'] == 'ESP')
    else:
        caisse = x['tickets_rg'] + x['marge'] - sum(c for c, _ in CREDITS.get(j, []))
        caisse = max(caisse, 0)
        part = repartir(caisse, [55, 30, 15]) if caisse else [0, 0, 0]
        if j == d('02/11/2027'):
            part = [163500, 28400, 0]
        for m, v in zip(MODES, part):
            enc[m] += v
        nbp = x['nb_tk']
        nbp_esp = (x['nb_tk'] * 30) // 100
    for y in docs:
        if y['sorte'] in ('facture', 'acompte') and y['type'] == 'part' and 'soldée le' in y['paiement']:
            enc['CB'] += y['ttc']
            nbp += 1
    if j < d('01/11/2027'):
        for y in docs:
            if y['sorte'] in ('facture', 'acompte') and y['type'] == 'pro' and y['paiement'] in ('payée', 'reçu (virement)'):
                enc['VIR'] += y['ttc']
                nbp += 1
    for m, v, ref in PAIEMENTS_PRO.get(j, []):
        enc[m] += v
        nbp += 1
    for m in enc:
        cumul['encaisse'][m] += enc[m]
    cumul['nb_paiements'] += nbp
    cumul['nb_paiements_esp'] += nbp_esp
    cr = sum(c for c, _ in CREDITS.get(j, []))
    cumul['credits'] += cr
    rb = sum(v for _, v, _ in REMBOURSEMENTS.get(j, []))
    cumul['rembourse']['VIR'] += rb
    nb_f = sum(1 for y in docs if y['sorte'] == 'facture')
    nb_a = x['nb_av_part'] + sum(1 for y in docs if y['sorte'] == 'avoir')
    nb_r = sum(1 for y in docs if y['sorte'] == 'acompte')
    cumul['nb_tickets'] += x['nb_tk']
    cumul['nb_factures'] += nb_f
    cumul['nb_avoirs'] += nb_a
    cumul['nb_acomptes'] += nb_r
    net_part = x['tickets_rg'] - x['avoirs_part'] + sum(y['ttc'] for y in docs if y['type'] == 'part')
    pros = sum(y['ttc'] for y in docs if y['type'] == 'pro' and y['sorte'] == 'facture')
    av_pros = sum(-y['ttc'] for y in docs if y['type'] == 'pro' and y['sorte'] == 'avoir')
    ventes = []
    if x['nb_tk']:
        ventes.append('%d ticket%s' % (x['nb_tk'], 's' if x['nb_tk'] > 1 else ''))
    if nb_f:
        ventes.append('%d facture%s' % (nb_f, 's' if nb_f > 1 else ''))
    if nb_r:
        ventes.append('%d acompte%s' % (nb_r, 's' if nb_r > 1 else ''))
    Z.append(dict(date=fd(j), j=j, numero='Z-MTR-2027-%06d' % x['z'], ventes=' · '.join(ventes) or 'Aucune vente', nb_tickets=x['nb_tk'],
                  tickets=None if not x['tk'] else ['TK-MTR-2027-%06d' % x['tk'][0], 'TK-MTR-2027-%06d' % x['tk'][1]],
                  nb_factures=nb_f, nb_avoirs=nb_a, nb_acomptes=nb_r, total=total, encaisse=sum(enc.values()), encaisse_modes=enc,
                  tickets_rg=x['tickets_rg'], marge=x['marge'], net_part=net_part, factures_pro=pros, avoirs_pro=av_pros,
                  avoirs_part=x['avoirs_part'], credits=cr, rembourse=rb, par='Automatique, à minuit' if j in AUTOS else 'H. Perrin',
                  reel=reel, absolu=absolu, avoirs_cumul=cumul['avoirs'], credits_cumul=cumul['credits'], rembourse_cumul=dict(cumul['rembourse']),
                  encaisse_cumul=dict(cumul['encaisse']), nb_paiements_cumul=cumul['nb_paiements'], nb_paiements_esp_cumul=cumul['nb_paiements_esp'],
                  nb_tickets_cumul=cumul['nb_tickets'], nb_factures_cumul=cumul['nb_factures'], nb_avoirs_cumul=cumul['nb_avoirs'],
                  docs=[dict((k, v) for k, v in y.items() if k != 'date') for y in docs if not y['numero'].startswith('FAC-MTR-2027-000') or
                        int(y['numero'][-6:]) >= 384 or y['numero'].endswith('000262')]))
ZD = {z['j']: z for z in Z}

# --- vérifications des valeurs fixées
for j, t in Z_FIXES.items():
    verif('Z du %s : total %s (E26.5, l. 150, F11.7, R14.1)' % (fd(j), eur(t)), ZD[j]['total'] == t, eur(ZD[j]['total']))
z254, z256, z258 = ZD[d('28/11/2027')], ZD[d('30/11/2027')], ZD[d('02/12/2027')]
verif('Z-MTR-2027-000254 : réel 394 838,88 € (l. 150)', z254['reel'] == 39483888, eur(z254['reel']))
verif('Z-MTR-2027-000254 : absolu 397 713,68 € (l. 150)', z254['absolu'] == 39771368, eur(z254['absolu']))
verif('fin de novembre (Z-256) : réel 398 245,60 € (N6.5, l. 150)', z256['reel'] == 39824560, eur(z256['reel']))
verif('fin de novembre (Z-256) : absolu 401 120,40 € (N6.5, l. 150)', z256['absolu'] == 40112040, eur(z256['absolu']))
verif('fin de novembre : avoirs 1 437,40 € (l. 150)', z256['avoirs_cumul'] == 143740, eur(z256['avoirs_cumul']))
verif('Z-MTR-2027-000258 : réel 403 881,23 € (l. 150)', z258['reel'] == 40388123, eur(z258['reel']))
verif('Z-MTR-2027-000258 : absolu = réel + 2 × avoirs (caisse-et-clotures.md l. 68) ; l. 150 disait 406 756,03 € (QM115)',
      z258['absolu'] == z258['reel'] + 2 * z258['avoirs_cumul'], '%s (avoirs %s)' % (eur(z258['absolu']), eur(z258['avoirs_cumul'])))
verif('Z-MTR-2027-000258 : n° 258 le 02/12 (l. 112)', z258['numero'] == 'Z-MTR-2027-000258')
verif('Z-MTR-2027-000287 le 31/12 (N6.5-fiche-d-un-exercice)', ZD[FIN]['numero'] == 'Z-MTR-2027-000287')
for mo in range(3, 12):
    s = sum(z['net_part'] for z in Z if z['j'].month == mo)
    verif('net des particuliers de %02d/2027 : %s (N6.5)' % (mo, eur(NET_MOIS[mo])), s == NET_MOIS[mo], eur(s))
verif('Clôtures automatiques au 02/12 : 11 (F6.1, F6.12, E26.5)', sum(1 for z in Z if z['j'] <= d('02/12/2027') and z['par'].startswith('Auto')) == 11)
verif('Z-MTR-2027-000228 (02/11) : espèces 284,00 €, carte 1 635,00 €, total 1 919,00 € (R14.1)',
      ZD[d('02/11/2027')]['encaisse_modes']['ESP'] == 28400 and ZD[d('02/11/2027')]['encaisse_modes']['CB'] == 163500)
verif('suite des Z : un par jour, du 000001 au 000287, sans trou', [int(z['numero'][-6:]) for z in Z] == list(range(1, 288)))
s = 0
ok = True
for z in Z:
    s += z['total']
    ok = ok and z['reel'] == s
verif('grand total réel = somme des totaux des Z, chaque jour', ok)
prev = 0
ok = True
for z in Z:
    if z['tickets']:
        a = int(z['tickets'][0][-6:])
        ok = ok and a == prev + 1
        prev = int(z['tickets'][1][-6:])
verif('tickets TK-MTR-2027 : suite continue du 000001 au dernier, dans l’ordre des jours', ok, 'dernier : %d' % prev)
verif('total d’un Z = tickets + marge − avoirs aux particuliers + factures + acomptes − autres avoirs, chaque jour',
      all(z['total'] == z['tickets_rg'] + z['marge'] - z['avoirs_part'] + sum(y['ttc'] for y in J[z['j']]['docs']) for z in Z))
verif('tickets de chaque jour positifs', all(z['tickets_rg'] >= 0 for z in Z) and all(z['tickets_rg'] > 0 for z in Z if z['nb_tickets']))

# ------------------------------------------------------------------ relevés (sept dernières journées de vente au 03/12)
def releve(j):
    out = []
    o = OUVERTURES[j]
    for i, v in enumerate(VENDEURS):
        ts = [t for t in DETAIL[j] if t['vendeur'] == v]
        fac = [y for y in J[j]['docs'] if y['type'] == 'part' and y['sorte'] == 'facture']
        mine = [y for y in fac if (y['numero'] == 'FAC-MTR-2027-000410' and v == 'H. Perrin') or (y['numero'] == 'FAC-MTR-2027-000411' and v == 'R. Diallo')]
        modes = {m: sum(t['ttc'] for t in ts if t['mode'] == m) for m in MODES}
        paye_fac = sum(y['ttc'] for y in mine if 'soldée' in y['paiement'])
        modes['CB'] += paye_fac
        vendu = sum(t['ttc'] for t in ts) + sum(y['ttc'] for y in mine)
        encaisse = sum(modes.values())
        out.append(dict(vendeur=v, depuis='%s à %s' % (fd(j), min(t['heure'] for t in ts)), jusqua='%s à %s' % (fd(j), o[i][1]),
                        fermeture='Par le vendeur', ventes=len(ts) + len(mine), ttc_vendu=vendu, modes=modes, encaisse=encaisse,
                        credit=0, reste_du=vendu - encaisse))
    return out


RELEVES = []
RELEVES.append(dict(jour='03/12/2027', lignes=[
    dict(vendeur='H. Perrin', depuis='03/12/2027 à 09:03', jusqua='—', fermeture='Ouverte', ventes=1, ttc_vendu=1990, modes={'CB': 1990, 'ESP': 0, 'CHQ': 0}, encaisse=1990, credit=0, reste_du=0),
    dict(vendeur='R. Diallo', depuis='03/12/2027 à 09:07', jusqua='—', fermeture='Ouverte', ventes=1, ttc_vendu=3980, modes={'CB': 3980, 'ESP': 0, 'CHQ': 0}, encaisse=3980, credit=0, reste_du=0)]))
for j in sorted(PAR_VENDEUR, reverse=True):
    RELEVES.append(dict(jour=fd(j), lignes=releve(j)))
nlig = sum(len(r['lignes']) for r in RELEVES)
verif('relevés de Montreuil au 03/12 : sept journées de vente, %d lignes (« 1 à 14 sur 14 »)' % nlig, len(RELEVES) == 7 and nlig == 14)
for r in RELEVES[1:]:
    j = d(r['jour'])
    s = sum(x['ttc_vendu'] for x in r['lignes'])
    attendu = ZD[j]['tickets_rg'] + ZD[j]['marge'] + sum(y['ttc'] for y in J[j]['docs'] if y['type'] == 'part' and y['sorte'] == 'facture')
    verif('relevés du %s : TTC vendu = tickets (vente d’occasion comprise) et factures aux particuliers du Z (%s)' % (r['jour'], eur(attendu)), s == attendu, eur(s))

# ------------------------------------------------------------------ Vincennes et Paris 11e (agrégats)
def autre(code, seed, moyenne, tk_par_jour, fixes, tk_fin_0111=None, nov=None):
    r = random.Random(seed)
    out = {}
    n = 0
    re_ = ab = 0
    tirs = []
    for j in jours(D0, d('02/12/2027')):
        if j in fixes:
            nbt, esp, cb, chq = fixes[j]
            tot = esp + cb + chq
        else:
            tot = moyenne + r.randint(-moyenne // 4, moyenne // 4)
            nbt = tk_par_jour + r.randint(-6, 6)
            esp, cb, chq = repartir(tot, [15, 80, 5]) if code == 'PAR' else repartir(tot, [30, 60, 10])
        tirs.append([j, nbt, tot, esp, cb, chq])
    if tk_fin_0111:
        # le 01/11 finit au ticket fixé (l. 144) : les jours d'avant se recalent d'un ticket chacun, à tour de rôle, pour que le 01/11 garde son nombre tiré
        avant = [t for t in tirs if t[0] < d('01/11/2027')]
        j0111 = next(t for t in tirs if t[0] == d('01/11/2027'))
        ecart = tk_fin_0111 - j0111[1] - sum(t[1] for t in avant)
        k = 0
        while ecart:
            pas = 1 if ecart > 0 else -1
            avant[k % len(avant)][1] += pas
            ecart -= pas
            k += 1
    if nov:
        # novembre (QM132 a) : jours fixés gardés ; jours dont la remise de carte est fixée (N10.5) ; les autres se partagent le reste
        pr = [15, 80, 5] if code == 'PAR' else [30, 60, 10]
        nv = [t for t in tirs if t[0].month == 11]
        fx = [t for t in nv if t[0] in fixes]
        ct = [t for t in nv if t[0] in nov['cb'] and t[0] not in fixes]
        for t in ct:
            cb = nov['cb'][t[0]]
            tot = (cb * 100 + pr[1] // 2) // pr[1]
            esp = tot * pr[0] // 100
            t[2:6] = [tot, esp, cb, tot - cb - esp]
        lb = [t for t in nv if t not in fx and t not in ct]
        fac = nov.get('factures', {})
        reste = nov['total'] - sum(t[2] for t in fx + ct) - sum(nov['occ'].values()) - sum(v for j, v in fac.items() if j in {t[0] for t in lb})
        for t, m in zip(lb, repartir(reste, [t[2] for t in lb])):
            tot = m + nov['occ'].get(t[0], 0) + fac.get(t[0], 0)
            # modes : les encaissements au comptoir du jour ; le paiement d'une facture du jour n'y est pas (payée plus tard, ou hors du comptoir :
            # FAC-PAR-2027-000308 par virement le 20/11, 000321 par virement le 24/11, l. 128) ; aucune page ne montre ces jours-là l'encaissé de Paris 11e ou de Vincennes
            esp, cb, chq = repartir(tot - fac.get(t[0], 0), pr)
            t[2:6] = [tot, esp, cb, chq]
    for j, nbt, tot, esp, cb, chq in tirs:
        re_ += tot
        ab += tot
        out[fd(j)] = dict(z='Z-%s-2027-%06d' % (code, z_rang(j)), nb_tickets=nbt, tickets=['TK-%s-2027-%06d' % (code, n + 1), 'TK-%s-2027-%06d' % (code, n + nbt)],
                          total=tot, modes=dict(ESP=esp, CB=cb, CHQ=chq), reel=re_, absolu=ab)
        n += nbt
    return out


# --- TVA de novembre de la société (QM139 a, voie 2 : novembre au niveau d'octobre de l'historique « Déclarations de TVA 2027 », A1 d'octobre 112 196 € ;
#     avant : 16 278,00 € à 20 %, que montraient F10.1, F4.12 et E10.3 ; la TVA sur la marge, 341,37 € sur 1 706,93 €, ne change pas ; QM132 a) :
#     ventes au taux de 20 % des trois établissements = 131 724,00 € TTC (21 954,00 × 6), à l'exigibilité (biens à la livraison, services à
#     l'encaissement, acomptes à leur encaissement ; à relire sur Légifrance au lot qui le code). Montreuil est fixé (l. 112, l. 150) :
#     - ses factures de novembre aux professionnels vendent des biens, que montrent leurs pages : FAC-MTR-2027-000393 (F9.1), 000394 (E6.3),
#       000395 (E9.3), 000396 (E9.3, compte « Ventes de marchandises » de N11.4) : TVA exigible à leur date, payées ou non ;
#     - FAC-MTR-2027-000398 (livraison intracommunautaire, N7.4) et 000399 (export, F7.7), 600,00 € chacune à 0 % : hors du taux de 20 % ;
#     - tickets : payés au comptoir le jour de la vente ; acomptes RAC-8 et RAC-9 : TVA à leur encaissement, en novembre.
NOV_20_TTC = 13172400
MTR_NOV = sum(z['total'] - z['marge'] for z in Z if z['j'].month == 11 and z['j'].year == 2027)
MTR_0 = sum(x['ttc'] for x in FIXES if x['numero'] in ('FAC-MTR-2027-000398', 'FAC-MTR-2027-000399'))
MTR_20 = MTR_NOV - MTR_0
verif('Montreuil, novembre : FAC-MTR-2027-000398 et 000399 à 0 %% (1 200,00 €) hors des ventes à 20 %% ; reste %s' % eur(MTR_20), MTR_0 == 120000)
# objets d'occasion vendus en novembre (régime de la marge, TVA objet par objet) : marge 1 706,93 € HT, TVA 341,37 €, prix d'achat 2 920,00 € (E2) ;
# tous à Vincennes, seul établissement avec Montreuil à cocher « Objets d'occasion » (m01.js l. 99 ; Paris 11e : « Revente d'articles » seule, l. 97 ;
# livre-de-police-et-occasion.md l. 14) : chacun racheté à un particulier et inscrit au livre de police de Vincennes avant sa vente (l. 67, 68, 72)
OCC_NOV = [('VIN', '08/11/2027', 41000, 22346), ('VIN', '12/11/2027', 38000, 33540), ('VIN', '19/11/2027', 29000, 17876), ('VIN', '25/11/2027', 45000, 30398),
           ('VIN', '09/11/2027', 33000, 23096), ('VIN', '15/11/2027', 40000, 32579), ('VIN', '22/11/2027', 30000, 21282), ('VIN', '26/11/2027', 36000, 23713)]
OCC_NOV = sorted([dict(etablissement=e, date=j, achat=a, marge=m, tva=tva20(m), ht=m - tva20(m), prix=a + m) for e, j, a, m in OCC_NOV], key=lambda x: d(x['date']))
verif('occasions de novembre : marge HT 1 706,93 €, TVA 341,37 € objet par objet, prix d’achat 2 920,00 € (F10.1 : 08, E2)',
      sum(x['ht'] for x in OCC_NOV) == 170693 and sum(x['tva'] for x in OCC_NOV) == 34137 and sum(x['achat'] for x in OCC_NOV) == 292000)
verif('occasions de novembre : toutes à Vincennes (Paris 11e n’a pas « Objets d’occasion »), un objet par jour', all(x['etablissement'] == 'VIN' for x in OCC_NOV)
      and len({x['date'] for x in OCC_NOV}) == len(OCC_NOV))
PV_20 = NOV_20_TTC - MTR_20
# Paris 11e 70 %, Vincennes 30 %, comme avant (QM139 a) : leurs jours fixés (R14.1, F6.8) valent au plus 3 fois la moyenne de leurs autres jours de novembre
PAR_20 = PV_20 * 7 // 10
VIN_20 = PV_20 - PAR_20
# remises de carte de N10.5 : « Encaissement cartes 17/11 » 3 892,00 € (reçu le 19/11), « Encaissement cartes 30/11 » 4 320,50 € (reçu le 02/12)
CB17 = 389200 - ZD[d('17/11/2027')]['encaisse_modes']['CB']
CB30 = 432050 - 60590 - ZD[d('30/11/2027')]['encaisse_modes']['CB']
occ = lambda e: {d(x['date']): x['prix'] for x in OCC_NOV if x['etablissement'] == e}
# factures de novembre de Paris 11e et de Vincennes (l. 126, l. 175 ; N11.4 pour FAC-VIN-2027-000257) : comptées dans le Z de leur jour
# (caisse-et-clotures.md l. 49) ; un jour libre reçoit sa part des tickets en plus de ses factures
FACT_PAR = {d('02/11/2027'): 300000, d('03/11/2027'): 9480, d('05/11/2027'): 17272, d('10/11/2027'): 26359, d('12/11/2027'): 36124,
            d('19/11/2027'): 8610 + 33028, d('22/11/2027'): 32126, d('23/11/2027'): 212350, d('02/12/2027'): 18552 + 118040}
FACT_VIN = {d('22/11/2027'): 7748}
PAR = autre('PAR', 75011, 430000, 40, {d('02/11/2027'): (52, 61800, 412600, 0), d('03/11/2027'): (47, 43200, 380900, 0)}, tk_fin_0111=8970,
            nov=dict(total=PAR_20, cb={d('17/11/2027'): CB17 * 3 // 4, d('30/11/2027'): CB30}, occ={}, factures=FACT_PAR))
verif('PAR : 01/11 finit à TK-PAR-2027-008970, 02/11 de 008971 à 009022, 52 tickets (l. 144)',
      PAR['01/11/2027']['tickets'][1] == 'TK-PAR-2027-008970' and PAR['02/11/2027']['tickets'] == ['TK-PAR-2027-008971', 'TK-PAR-2027-009022'])
verif('PAR : nombre de tickets de chaque jour positif', all(x['nb_tickets'] > 0 for x in PAR.values() if x['total']))
verif('PAR : Z-PAR-2027-000228 4 744,00 €, Z-PAR-2027-000229 4 241,00 € (R14.1)', PAR['02/11/2027']['total'] == 474400 and PAR['03/11/2027']['total'] == 424100)
VIN = autre('VIN', 94300, 170000, 25, {d('02/11/2027'): (27, 19600, 148300, 0), d('30/11/2027'): (15, 81560, 60590, 8960),
                                     d('01/12/2027'): (35, 46390, 170674, 36830), d('02/12/2027'): (20, 87301, 89330, 15940)},
            nov=dict(total=VIN_20 + sum(occ('VIN').values()), cb={d('17/11/2027'): CB17 - CB17 * 3 // 4}, occ=occ('VIN'), factures=FACT_VIN))
# novembre d'avant QM139 (97 668,00 € TTC à 20 %), seulement pour les écarts de la balance N11.5 (encaissements par mode, ventes par nature)
_PV_AV = 9766800 - MTR_20
PAR_AV = autre('PAR', 75011, 430000, 40, {d('02/11/2027'): (52, 61800, 412600, 0), d('03/11/2027'): (47, 43200, 380900, 0)}, tk_fin_0111=8970,
               nov=dict(total=_PV_AV * 7 // 10, cb={d('17/11/2027'): CB17 * 3 // 4, d('30/11/2027'): CB30}, occ={}, factures=FACT_PAR))
VIN_AV = autre('VIN', 94300, 170000, 25, {d('02/11/2027'): (27, 19600, 148300, 0), d('30/11/2027'): (15, 81560, 60590, 8960),
                                        d('01/12/2027'): (35, 46390, 170674, 36830), d('02/12/2027'): (20, 87301, 89330, 15940)},
               nov=dict(total=_PV_AV - _PV_AV * 7 // 10 + sum(occ('VIN').values()), cb={d('17/11/2027'): CB17 - CB17 * 3 // 4}, occ=occ('VIN'), factures=FACT_VIN))
ECART_MODES = {m: sum(X[k]['modes'][m] - Y[k]['modes'][m] for X, Y in ((PAR, PAR_AV), (VIN, VIN_AV)) for k in X if k[3:] == '11/2027') for m in ('ESP', 'CB', 'CHQ')}
verif('QM139 a : écart de novembre de Paris 11e et de Vincennes par mode (espèces, carte, chèque) = 34 056,00 € TTC, le même que l’écart des ventes à 20 %',
      sum(ECART_MODES.values()) == 13172400 - 9766800 and all(v >= 0 for v in ECART_MODES.values()),
      ' ; '.join('%s %s' % (m, eur(v)) for m, v in ECART_MODES.items()))
verif('Paris 11e et Vincennes : le Z de chaque jour d’une facture de la l. 126 (ou de N11.4) vaut au moins le TTC de ses factures',
      all(X[fd(j)]['total'] >= v for X, F in ((PAR, FACT_PAR), (VIN, FACT_VIN)) for j, v in F.items()),
      'Paris 11e le 23/11 : %s (FAC-PAR-2027-000321 2 123,50 €)' % eur(PAR['23/11/2027']['total']))
nov_tot = lambda X: sum(v['total'] for k, v in X.items() if k[3:] == '11/2027')
verif('novembre : ventes à 20 % des trois établissements 131 724,00 € TTC, TVA 21 954,00 € (QM139 a), occasions à part',
      MTR_20 + nov_tot(PAR) + nov_tot(VIN) - sum(x['prix'] for x in OCC_NOV) == NOV_20_TTC and tva20(NOV_20_TTC) == 2195400,
      'Montreuil %s (et 1 200,00 € à 0 %%) ; Paris 11e %s ; Vincennes %s ; occasions %s' % (eur(MTR_20), eur(nov_tot(PAR)), eur(nov_tot(VIN)), eur(sum(x['prix'] for x in OCC_NOV))))
verif('novembre : chaque jour de Paris 11e et de Vincennes a un total positif, au moins 3,00 € par ticket',
      all(v['total'] >= 300 * v['nb_tickets'] for X in (PAR, VIN) for k, v in X.items() if k[3:] == '11/2027'),
      'plus petit : %s' % eur(min(v['total'] for X in (PAR, VIN) for k, v in X.items() if k[3:] == '11/2027')))
def _rapport(X, fixes):
    libres = [v['total'] for k, v in X.items() if k[3:] == '11/2027' and k not in fixes]
    moy = sum(libres) // len(libres)
    return moy, max(X[k]['total'] for k in fixes) * 100 // moy
_MP, _RP = _rapport(PAR, ('02/11/2027', '03/11/2027'))
_MV, _RV = _rapport(VIN, ('02/11/2027', '30/11/2027'))
verif('novembre (QM139 a) : un jour fixé de Paris 11e (R14.1) ou de Vincennes (R14.1, F6.8) vaut au plus 3 fois la moyenne des autres jours de novembre de son établissement',
      _RP <= 300 and _RV <= 300, 'Paris 11e : moyenne %s, plus haut jour fixé %d %% ; Vincennes : moyenne %s, plus haut jour fixé %d %%' % (eur(_MP), _RP, eur(_MV), _RV))
verif('N10.5 : cartes du 17/11 = 3 892,00 €, cartes du 30/11 = 4 320,50 € (trois établissements)',
      ZD[d('17/11/2027')]['encaisse_modes']['CB'] + PAR['17/11/2027']['modes']['CB'] + VIN['17/11/2027']['modes']['CB'] == 389200
      and ZD[d('30/11/2027')]['encaisse_modes']['CB'] + PAR['30/11/2027']['modes']['CB'] + VIN['30/11/2027']['modes']['CB'] == 432050)
cartes_rel = sum(ZD[j]['encaisse_modes']['CB'] + PAR[fd(j)]['modes']['CB'] + VIN[fd(j)]['modes']['CB'] for j in jours(d('23/11/2027'), d('29/11/2027')))
verif('N11.2 : REL-BQ01-20271203 (opérations du 25/11 au 01/12, 33 391,70 €) contient les remises de carte des clôtures du 23/11 au 29/11',
      cartes_rel <= 3339170, 'cartes %s ; reste %s pour les espèces, les chèques et les virements reçus' % (eur(cartes_rel), eur(3339170 - cartes_rel)))
verif('VIN : Z-VIN-2027-000228 1 679,00 € (R14.1) ; relevés du 30/11 1 511,10 €, du 01/12 2 538,94 €, du 02/12 1 925,71 € (F6.8)',
      VIN['02/11/2027']['total'] == 167900 and VIN['30/11/2027']['total'] == 151110 and VIN['01/12/2027']['total'] == 253894 and VIN['02/12/2027']['total'] == 192571)
RELEVES_VIN = []
for k in ['02/12/2027', '01/12/2027', '30/11/2027', '29/11/2027', '28/11/2027', '27/11/2027', '26/11/2027']:
    x = VIN[k]
    h = {'02/12/2027': ('09:03', '03/12/2027 à 00:00', 'Fermée automatiquement à la clôture de la journée'), '01/12/2027': ('09:05', '01/12/2027 à 19:14', 'Par le vendeur'),
         '30/11/2027': ('09:06', '30/11/2027 à 19:16', 'Par le vendeur')}.get(k, ('09:05', k + ' à 19:10', 'Par le vendeur'))
    RELEVES_VIN.append(dict(vendeur='T. Girard', depuis='%s à %s' % (k, h[0]), jusqua=h[1], fermeture=h[2], ventes=x['nb_tickets'],
                            ttc_vendu=x['total'], modes=dict(CB=x['modes']['CB'], ESP=x['modes']['ESP'], CHQ=x['modes']['CHQ']), encaisse=x['total'], credit=0, reste_du=0))
verif('VIN : sept journées de vente au 02/12 (F6.8 : « 1 à 7 sur 7 »)', len(RELEVES_VIN) == 7)

# ------------------------------------------------------------------ listes de Montreuil au 03/12 à 09:08 (E6.2, F6.12, E6.5, E6.7, E26.5)
au_0312 = [z for z in Z if z['j'] <= d('02/12/2027')]
nb_tk = au_0312[-1]['nb_tickets_cumul'] + 2
nb_fac = au_0312[-1]['nb_factures_cumul']
VENTES = dict(tickets=nb_tk, factures=nb_fac, total=nb_tk + nb_fac, brouillons=2)
verif('tickets émis au 03/12 à 09:08 : 8 192 (TK-MTR-2027-008192, l. 194)', nb_tk == 8192, str(nb_tk))
verif('factures émises au 03/12 à 09:08 : 411 (FAC-MTR-2027-000411 la dernière avant 09:07)', nb_fac == 411, str(nb_fac))
# ordre de la liste des ventes : brouillons, puis du plus récent au plus ancien
lignes_ventes = [dict(numero='Brouillon', sorte='Facture', client='SAS Nettoyage Pro Est', statut='Brouillon', ttc=4570, cree_par='R. Diallo'),
                 dict(numero='Brouillon', sorte='Facture', client='Place de marché en ligne', statut='Brouillon', ttc=50780, cree_par='H. Perrin')]
for t in reversed(DETAIL_03):
    lignes_ventes.append(dict(numero=t['numero'], sorte='Ticket', date='03/12/2027 à ' + t['heure'], client=t['client'], statut='Payée', ttc=t['ttc'], reste=0, cree_par=t['vendeur']))
evts = [(t['heure'], dict(numero=t['numero'], sorte='Ticket', date='02/12/2027 à ' + t['heure'], client=t['client'], statut='Payée', ttc=t['ttc'], reste=0, cree_par=t['vendeur'])) for t in DETAIL[d('02/12/2027')]]
evts.append(('14:12', dict(numero='FAC-MTR-2027-000410', sorte='Facture', date='02/12/2027 à 14:12', client='Marion Lefèvre', statut='Émise', ttc=5400, reste=5400, cree_par='H. Perrin')))
evts.append(('16:30', dict(numero='FAC-MTR-2027-000411', sorte='Facture', date='02/12/2027 à 16:30', client='Julie Bernard', statut='Payée', ttc=4590, reste=0, cree_par='R. Diallo')))
evts.sort(key=lambda e: (e[0], e[1]['numero']), reverse=True)
lignes_ventes += [e[1] for e in evts]
PAGE1_VENTES = lignes_ventes[:25]
tot_ventes = sum(z['tickets_rg'] + z['marge'] for z in Z if z['j'] <= d('02/12/2027')) + sum(y['ttc'] for z in Z if z['j'] <= d('02/12/2027')
                                                                                         for y in J[z['j']]['docs'] if y['sorte'] == 'facture') + 1990 + 3980
LISTE_VENTES = dict(au='03/12/2027 à 09:08', tuile_ventes=VENTES['total'] + 2, factures=nb_fac + 2, factures_emises=nb_fac, brouillons=2, tickets=nb_tk,
                    lignes=VENTES['total'] + 2, page1=PAGE1_VENTES, pages=-(-(VENTES['total'] + 2) // 25), total_ttc=tot_ventes + 4570 + 50780,
                    note='la liste montre les deux brouillons : « Tout », « Factures », la tuile active et le pied les comptent (QM95 a ; QM118)')
# À encaisser et En retard au 03/12 (factures ouvertes)
OUVERTES = [('FAC-MTR-2027-000384', 118440, '23/10/2027'), ('FAC-MTR-2027-000388', 15640, '05/12/2027'), ('FAC-MTR-2027-000391', 135320, '22/11/2027'),
            ('FAC-MTR-2027-000394', 17706, '19/12/2027'), ('FAC-MTR-2027-000395', 157280, '22/12/2027'), ('FAC-MTR-2027-000396', 192910, '23/01/2028'),
            ('FAC-MTR-2027-000408', 29980, '31/12/2027'), ('FAC-MTR-2027-000409', 14500, '31/12/2027'), ('FAC-MTR-2027-000410', 5400, '01/01/2028')]
retard = [o for o in OUVERTES if d(o[2]) < d('03/12/2027')]
LISTE_VENTES['a_encaisser'] = dict(montant=sum(o[1] for o in OUVERTES), nombre=len(OUVERTES), factures=OUVERTES)
LISTE_VENTES['en_retard'] = dict(montant=sum(o[1] for o in retard), nombre=len(retard), factures=retard)
# paiements
z02 = ZD[d('02/12/2027')]
nbp = z02['nb_paiements_cumul'] + 2
LISTE_PAIEMENTS = dict(au='03/12/2027 à 09:08', nombre=nbp, recus=sum(z02['encaisse_cumul'].values()) + 5970, aujourd_hui=dict(montant=5970, nombre=2),
                       especes=dict(montant=z02['encaisse_cumul']['ESP'], nombre=z02['nb_paiements_esp_cumul']), contre_passations=0,
                       pages=-(-nbp // 25))
pl = [dict(recu='03/12/2027', client='Client comptoir', mode='Carte bancaire', montant=t['ttc'], documents=t['numero'], reference='—', par=t['vendeur']) for t in reversed(DETAIL_03)]
ev = [(t['heure'], dict(recu='02/12/2027', client='Client comptoir', mode={'CB': 'Carte bancaire', 'ESP': 'Espèces', 'CHQ': 'Chèque'}[t['mode']], montant=t['ttc'],
                       documents=t['numero'], reference=t['reference'] or '—', par=t['vendeur'])) for t in DETAIL[d('02/12/2027')]]
ev.append(('16:30', dict(recu='02/12/2027', client='Julie Bernard', mode='Carte bancaire', montant=4590, documents='FAC-MTR-2027-000411', reference='—', par='R. Diallo')))
ev.sort(key=lambda e: (e[0], e[1]['documents']), reverse=True)
LISTE_PAIEMENTS['page1'] = (pl + [e[1] for e in ev])[:25]
# clôtures
au02 = [z for z in Z if z['j'] <= d('02/12/2027')]
LISTE_CLOTURES = dict(nombre=len(au02), automatiques=sum(1 for z in au02 if z['par'].startswith('Auto')),
                      ce_mois=dict(montant=sum(z['total'] for z in au02 if z['j'].month == 12), journees=sum(1 for z in au02 if z['j'].month == 12)),
                      total_ttc=sum(z['total'] for z in au02), encaisse=sum(z['encaisse'] for z in au02), pages=-(-len(au02) // 25),
                      page1=[dict(numero=z['numero'], journee=z['date'], ventes=z['ventes'], avoirs=z['nb_avoirs'], total=z['total'], encaisse=z['encaisse'], par=z['par'])
                             for z in reversed(au02[-25:])])
verif('liste des clôtures, « Toutes les dates » : Total TTC = réel du Z-258 (%s)' % eur(z258['reel']), LISTE_CLOTURES['total_ttc'] == z258['reel'])
verif('« Ce mois-ci 5 635,63 € · 2 journées clôturées » (F6.12, E26.5)', LISTE_CLOTURES['ce_mois'] == dict(montant=563563, journees=2))

# ------------------------------------------------------------------ registre (E6.8) : 25 événements les plus récents au 03/12 à 09:08
nb_av = au02[-1]['nb_avoirs_cumul']
# chaînes du registre (E6.8 : Tickets, Factures, Avoirs, Paiements, Clôtures, Événements) ; la chaîne « Événements » est à 310 à 09:08
# (E6.8-registre-nouveaux-evenements : 307 à 311, le 311 à 09:12:40, après l’heure des listes ; le 308 de 17:29:10 par R. Diallo
# porte sur TK-MTR-2027-008187, son ticket de 17:29, et non sur TK-MTR-2027-008186, ticket de H. Perrin à 17:02, l. 194)
chaines = dict(Tickets=nb_tk, Factures=nb_fac, Avoirs=nb_av, Paiements=nbp, Clotures=258 + 9, Evenements=310)
EVT_FIXES = [('Événements', 310, 'TICKET_REMIS', '03/12/2027 à 09:07:05', 'R. Diallo', 'TK-MTR-2027-008192'),
             ('Événements', 309, 'REGLAGES_CAISSE', '03/12/2027 à 08:55:12', 'H. Perrin', '—'),
             ('Événements', 308, 'NON_RESIDENT_DECLARE', '02/12/2027 à 17:29:10', 'R. Diallo', 'TK-MTR-2027-008187'),
             ('Événements', 307, 'VOLET_2_SIGNE', '02/12/2027 à 12:01:33', 'S. Haddad', 'ATT-MTR-2027')]
ev = [dict(chaine=a, sequence=b, code=c, horodatage=h, operateur=o, document=dd) for a, b, c, h, o, dd in EVT_FIXES]
seqT, seqP = nb_tk, nbp
for t in reversed(DETAIL_03):
    ev.append(dict(chaine='Paiements', sequence=seqP, code='PAIEMENT', horodatage='03/12/2027 à %s:35' % t['heure'], operateur=t['vendeur'], document=t['numero']))
    ev.append(dict(chaine='Tickets', sequence=seqT, code='TICKET_EMIS', horodatage='03/12/2027 à %s:04' % t['heure'], operateur=t['vendeur'], document=t['numero']))
    seqP -= 1
    seqT -= 1
ev.append(dict(chaine='Clôtures', sequence=chaines['Clotures'], code='CLOTURE_JOURNEE', horodatage='03/12/2027 à 00:00:01', operateur='Automatique', document='Z-MTR-2027-000258'))
pai_02 = [(t['heure'], t['vendeur'], t['numero']) for t in DETAIL[d('02/12/2027')]] + [('16:30', 'R. Diallo', 'FAC-MTR-2027-000411')]
for h, v, num in sorted(pai_02, key=lambda x: (x[0], x[2]), reverse=True):
    ev.append(dict(chaine='Paiements', sequence=seqP, code='PAIEMENT', horodatage='02/12/2027 à %s:35' % h, operateur=v, document=num))
    seqP -= 1
for t in sorted(DETAIL[d('02/12/2027')], key=lambda t: t['numero'], reverse=True):
    ev.append(dict(chaine='Tickets', sequence=seqT, code='TICKET_EMIS', horodatage='02/12/2027 à %s:04' % t['heure'], operateur=t['vendeur'], document=t['numero']))
    seqT -= 1
ev.append(dict(chaine='Factures', sequence=nb_fac, code='FACTURE_EMISE', horodatage='02/12/2027 à 16:30:04', operateur='R. Diallo', document='FAC-MTR-2027-000411'))
ev.append(dict(chaine='Factures', sequence=nb_fac - 1, code='FACTURE_EMISE', horodatage='02/12/2027 à 14:12:04', operateur='H. Perrin', document='FAC-MTR-2027-000410'))
cle_h = lambda e: (e['horodatage'][6:10], e['horodatage'][3:5], e['horodatage'][:2], e['horodatage'][-8:])
ev.sort(key=cle_h, reverse=True)
verif('registre : séquences de chaque chaîne décroissantes dans l’ordre des horodatages',
      all([e['sequence'] for e in ev if e['chaine'] == c] == sorted([e['sequence'] for e in ev if e['chaine'] == c], reverse=True)
          for c in ('Tickets', 'Paiements', 'Factures', 'Événements')))
REGISTRE = dict(chaines=chaines, total_evenements=sum(chaines.values()),
                page1=ev[:25], note='total = somme des six chaînes au 03/12 à 09:08 ; la chaîne « Clôtures » compte les clôtures du jour et du mois '
                                   'signées (258 Z et CLM-1 à 9) ; la page 1 suit l’ordre des horodatages, toutes chaînes')

# ------------------------------------------------------------------ N6.5 : clôtures du mois et de l'exercice
NOMS = {3: 'mars', 4: 'avril', 5: 'mai', 6: 'juin', 7: 'juillet', 8: 'août', 9: 'septembre', 10: 'octobre', 11: 'novembre', 12: 'décembre'}
CLM = []
for k, mo in enumerate(range(3, 13), 1):
    zs = [z for z in Z if z['j'].month == mo]
    CLM.append(dict(numero='CLM-MTR-2027-%06d' % k, mois=NOMS[mo], premier=zs[0]['numero'], dernier=zs[-1]['numero'], nb_z=len(zs),
                    net=sum(z['net_part'] for z in zs), total=sum(z['total'] for z in zs), marge=sum(z['marge'] for z in zs),
                    factures_pro=sum(z['factures_pro'] for z in zs), nb_factures_pro=sum(sum(1 for y in J[z['j']]['docs'] if y['type'] == 'pro' and y['sorte'] == 'facture') for z in zs),
                    avoirs_pro=sum(z['avoirs_pro'] for z in zs), avoirs_part=sum(z['avoirs_part'] for z in zs),
                    encaisse={m: sum(z['encaisse_modes'][m] for z in zs) for m in cumul['encaisse']},
                    reel_fin=zs[-1]['reel'], absolu_fin=zs[-1]['absolu'], credits_fin=zs[-1]['credits_cumul'], rembourse_fin=zs[-1]['rembourse_cumul'],
                    avoirs_fin=zs[-1]['avoirs_cumul'], produite_le=fd(zs[-1]['j'] + dt.timedelta(days=1))))
nov_ = CLM[8]
verif('CLM-MTR-2027-000009 (novembre) : net 40 850,10 € (l. 112), réel 398 245,60 €, absolu 401 120,40 €',
      nov_['net'] == 4085010 and nov_['reel_fin'] == 39824560 and nov_['absolu_fin'] == 40112040)
verif('CLM : la somme des nets des Z du mois (caisse-et-clotures.md l. 64)', all(c['net'] == NET_MOIS.get(i + 3, c['net']) for i, c in enumerate(CLM)))
CLE = dict(numero='CLE-MTR-2027-000001', periode='20/03/2027 au 31/12/2027', nb_z=len(Z), net=sum(c['net'] for c in CLM), total=sum(z['total'] for z in Z),
           reel_fin=Z[-1]['reel'], absolu_fin=Z[-1]['absolu'], credits_fin=Z[-1]['credits_cumul'], rembourse_fin=Z[-1]['rembourse_cumul'],
           marge=sum(c['marge'] for c in CLM), factures_pro=sum(c['factures_pro'] for c in CLM), nb_factures_pro=sum(c['nb_factures_pro'] for c in CLM),
           avoirs_pro=sum(c['avoirs_pro'] for c in CLM), avoirs_part=sum(c['avoirs_part'] for c in CLM),
           encaisse={m: sum(c['encaisse'][m] for c in CLM) for m in cumul['encaisse']}, etat='illustratif du 02/01/2028 (03/12 à 31/12 générés)')
FIN_ANTICIPEE = dict(numero='CLE-MTR-2027-000001', periode='20/03/2027 au 30/11/2027', nb_z=256, nb_clm=9,
                     net=sum(c['net'] for c in CLM[:9]), total=sum(z['total'] for z in Z if z['j'] <= d('30/11/2027')),
                     reel_fin=z256['reel'], absolu_fin=z256['absolu'], credits_fin=z256['credits_cumul'], rembourse_fin=z256['rembourse_cumul'],
                     marge=sum(c['marge'] for c in CLM[:9]), factures_pro=sum(c['factures_pro'] for c in CLM[:9]),
                     nb_factures_pro=sum(c['nb_factures_pro'] for c in CLM[:9]), avoirs_pro=sum(c['avoirs_pro'] for c in CLM[:9]),
                     avoirs_part=sum(c['avoirs_part'] for c in CLM[:9]), encaisse={m: sum(c['encaisse'][m] for c in CLM[:9]) for m in cumul['encaisse']})
verif('fin anticipée au 30/11 : réel 398 245,60 € et absolu 401 120,40 € (N6.5, l. 150)', FIN_ANTICIPEE['reel_fin'] == 39824560 and FIN_ANTICIPEE['absolu_fin'] == 40112040)
verif('CLE : total de l’exercice = somme des CLM = grand total réel au 31/12', CLE['total'] == sum(c['total'] for c in CLM) == CLE['reel_fin'])

# ------------------------------------------------------------------ contenu du Z-258 et e-reporting du 02/12
t02 = DETAIL[d('02/12/2027')]
ht = lambda c: c - tva20(c)
Z258 = dict(numero='Z-MTR-2027-000258', journee='02/12/2027', tickets=dict(nombre=23, ttc=z258['tickets_rg'], ht=ht(z258['tickets_rg']), tva=tva20(z258['tickets_rg'])),
            factures_part=dict(nombre=2, ttc=5400 + 4590, liste=['FAC-MTR-2027-000410 (54,00 €)', 'FAC-MTR-2027-000411 (45,90 €)']),
            ventes_part_20=dict(lignes='23 tickets et 2 factures', ttc=z258['tickets_rg'] + 9990, ht=ht(z258['tickets_rg'] + 9990), tva=tva20(z258['tickets_rg'] + 9990)),
            avoirs_part=0, net=z258['net_part'], marge=0, acomptes=0, debours=0, depots=0,
            pour_information=dict(factures_pro=0, avoirs_pro=dict(nombre=1, ttc=5900, ht=ht(5900), tva=tva20(5900), liste='AV-MTR-2027-000038 sur FAC-MTR-2027-000408')),
            total=z258['total'], encaissements=z258['encaisse_modes'], encaisse=z258['encaisse'], credit_avoir=z258['credits'],
            encaissements_suite_stripe=dict(z258['encaisse_modes'], EN_LIGNE=17706), encaisse_suite_stripe=z258['encaisse'] + 17706,
            reel=z258['reel'], absolu=z258['absolu'], par='Automatique, à minuit')
verif('Z-258 : contenu = son total (net des particuliers − avoirs aux professionnels)', Z258['net'] - 5900 == Z258['total'], '%s − 59,00 € = %s' % (eur(Z258['net']), eur(Z258['total'])))
verif('Z-258 : encaissé par mode = relevés de H. Perrin et R. Diallo', Z258['encaisse'] == sum(x['encaisse'] for x in RELEVES[1]['lignes']))
EREPORTING_0212 = dict(journee='02/12/2027', ventes_particuliers=25, ttc=z258['net_part'], ht=ht(z258['net_part']), tva=tva20(z258['net_part']),
                       categorie='livraisons de biens et prestations de services au taux de 20 %',
                       note='23 tickets et 2 factures aux particuliers (FAC-410, FAC-411) ; AV-38 (professionnel) n’y entre pas ; transmis le 03/12')

z257 = ZD[J0112]
TPS_0112 = (29492, 5898)   # E9.1 : 353,90 € TTC de services encaissés le 01/12, dont 58,98 € de TVA (vendus et payés au comptoir)
tlb = z257['net_part'] - EXPORT_0112 - sum(TPS_0112)
EREPORTING_0112 = dict(journee='01/12/2027', z='Z-MTR-2027-000257', TLB1=(ht(tlb), tva20(tlb)), TPS1=TPS_0112, TNT1=(EXPORT_0112, 0),
                       TMA1=(OCC_0112['marge'] - tva20(OCC_0112['marge']), tva20(OCC_0112['marge'])), services_encaisses=(sum(TPS_0112), TPS_0112[1]),
                       note='net des particuliers %s, dont l’exportation (0 %%) ; la vente d’occasion (%s) hors du net, sa marge en TMA1' % (eur(z257['net_part']), eur(OCC_0112['prix'])))
EREPORTING_0112['ht'] = sum(EREPORTING_0112[k][0] for k in ('TLB1', 'TPS1', 'TNT1', 'TMA1'))
EREPORTING_0112['tva'] = sum(EREPORTING_0112[k][1] for k in ('TLB1', 'TPS1', 'TNT1', 'TMA1'))
verif('Z-257 : total 2 977,92 € (l. 150) ; tickets = net − exportation + vente d’occasion', z257['total'] == 297792 and
      sum(t['ttc'] for t in DETAIL[J0112]) == z257['tickets_rg'] + OCC_0112['prix'])
verif('e-reporting du 01/12 : base + TVA = net des particuliers + marge TTC (l. 51, l. 52 ; facture-electronique.md l. 99)',
      EREPORTING_0112['ht'] + EREPORTING_0112['tva'] == z257['net_part'] + OCC_0112['marge'])

# ------------------------------------------------------------------ charges de novembre (l. 149) : les six non montrées
# les six charges ne s'inventent pas : F4.12-charges-aide-du-fournisseur (et F20b.1) les montrent déjà, avec leur pièce et leur origine
SIX = [('Loyer', '01/11/2027', 'SCI Oberkampf', 'LOY-11-PAR', 'Paris 11e · Oberkampf', 504000, 84000, 'Plateforme agréée'),
       ('Loyer', '01/11/2027', 'SCI du Château', 'LOY-11-VIN', 'Vincennes · Château', 396000, 66000, 'Plateforme agréée'),
       ('Électricité', '06/11/2027', 'Énergie Locale', 'EL-11-PAR', 'Paris 11e · Oberkampf', 31200, 5200, 'Plateforme agréée'),
       ('Électricité', '06/11/2027', 'Énergie Locale', 'EL-11-VIN', 'Vincennes · Château', 21600, 3600, 'Plateforme agréée'),
       ('Téléphone et internet', '20/11/2027', 'Télécom Pro', 'TP-11-2027-ME', 'Toute la société', 22680, 3780, 'Plateforme agréée'),
       ('Assurances', '05/11/2027', 'Assurance Commerce Plus', 'ACP-2027-11-ME', 'Toute la société', 41000, 0, 'Saisie du client')]
CHARGES_SIX = [dict(type=a, piece=b, fournisseur=c, numero=e, etablissement=f, ttc=g, tva=h, origine=o, etat='Validée par le cabinet', source='F4.12-charges-aide-du-fournisseur')
               for a, b, c, e, f, g, h, o in SIX]
verif('six charges : TTC 10 164,80 € (16 104,70 − 5 939,90 des huit chiffrées montrées, l. 149)', sum(x['ttc'] for x in CHARGES_SIX) == 1016480)
verif('six charges : TVA 1 625,80 € (2 508,29 − 882,49, l. 149)', sum(x['tva'] for x in CHARGES_SIX) == 162580)
verif('six charges : TVA de chaque ligne à 20 % = arrondi(TTC × 20/120), assurance sans TVA (comme F4.12 ; aucune règle écrite)',
      all(x['tva'] == tva20(x['ttc']) for x in CHARGES_SIX[:5]) and CHARGES_SIX[5]['tva'] == 0)

# ------------------------------------------------------------------ grand livre 707 de Montreuil (22/11 au 03/12) : HT des marchandises
# part des marchandises (707) dans les tickets : 60 % du HT ; services (706) : 40 % (décision du plan) ; factures : leur HT
GL707 = []
solde = 0
for z in Z:
    if z['j'] >= d('22/11/2027'):
        break
    solde += ht(z['tickets_rg']) * 60 // 100 + sum(ht(y['ttc']) if y['numero'] not in ('FAC-MTR-2027-000262', 'FAC-MTR-2027-000398', 'FAC-MTR-2027-000399') else y['ttc']
                                                  for y in J[z['j']]['docs'] if y['sorte'] == 'facture')
ouverture707 = solde
for z in Z:
    if not (d('22/11/2027') <= z['j'] <= d('02/12/2027')):
        continue
    for y in J[z['j']]['docs']:
        if y['sorte'] == 'facture' and y['numero'] != 'FAC-MTR-2027-000410':
            m = y['ttc'] if y['numero'] in ('FAC-MTR-2027-000398', 'FAC-MTR-2027-000399') else ht(y['ttc'])
            solde += m
            GL707.append(dict(date=z['date'], journal='VT-MTR', piece=y['numero'], libelle='Facture %s · %s' % (y['numero'], y['client']), debit=0, credit=m, solde=solde))
        if y['sorte'] == 'avoir':
            m = ht(-y['ttc'])
            solde -= m
            GL707.append(dict(date=z['date'], journal='VT-MTR', piece=y['numero'], libelle='Avoir %s · %s' % (y['numero'], y['client']), debit=m, credit=0, solde=solde))
    if z['tickets_rg']:
        m = ht(z['tickets_rg']) * 60 // 100
        solde += m
        GL707.append(dict(date=z['date'], journal='CA-MTR', piece=z['numero'], libelle='Clôture du jour du %s · Montreuil · Croix-de-Chavaux' % z['date'], debit=0, credit=m, solde=solde))
GL707_TOT = dict(ouverture=ouverture707, debit=sum(x['debit'] for x in GL707), credit=sum(x['credit'] for x in GL707), solde=solde, lignes=len(GL707),
                 note='au 03/12 à l’heure de la page : le Z du 03/12 n’est pas produit ; les factures du 03/12 sont comptées à leur émission (décision du plan : '
                      'la page s’arrête au 02/12, « Au 03/12/2027 » restant la date de fin choisie)')
verif('grand livre 707 de Montreuil : solde = ouverture + crédits − débits', GL707_TOT['solde'] == ouverture707 + GL707_TOT['credit'] - GL707_TOT['debit'])
verif('grand livre 707 de Montreuil : au plus 50 lignes, toutes montrées (developpement.md l. 94)', len(GL707) <= 50, str(len(GL707)))

# ------------------------------------------------------------------ grand livre 411 · Opérateur Mobile Exemple (01/11 au 03/12, toute la société)
L411 = [('02/11/2027', 'VT-PAR 000302', 'FAC-PAR-2027-000301', 'Facture FAC-PAR-2027-000301', 300000, 0),
        ('04/11/2027', 'VT-VIN 000244', 'FAC-VIN-2027-000243', 'Facture FAC-VIN-2027-000243', 20525, 0),
        ('04/11/2027', 'CA-CB-VIN 000057', 'PAI-VIN-2027-000236', 'Paiement de FAC-VIN-2027-000236 par carte bancaire', 0, 5600),
        ('05/11/2027', 'VT-PAR 000305', 'FAC-PAR-2027-000304', 'Facture FAC-PAR-2027-000304', 17272, 0),
        ('10/11/2027', 'VT-PAR 000309', 'FAC-PAR-2027-000308', 'Facture FAC-PAR-2027-000308', 26359, 0),
        ('12/11/2027', 'VT-PAR 000311', 'FAC-PAR-2027-000310', 'Facture FAC-PAR-2027-000310', 36124, 0),
        ('19/11/2027', 'VT-PAR 000319', 'FAC-PAR-2027-000318', 'Facture FAC-PAR-2027-000318', 8610, 0),
        ('20/11/2027', 'CA-VIR-PAR 000188', 'PAI-PAR-2027-000308', 'Paiement de FAC-PAR-2027-000308 par virement', 0, 26359),
        ('22/11/2027', 'VT-PAR 000322', 'FAC-PAR-2027-000320', 'Facture FAC-PAR-2027-000320', 32126, 0),
        ('22/11/2027', 'VT-VIN 000258', 'FAC-VIN-2027-000257', 'Facture FAC-VIN-2027-000257', 7748, 0),
        ('22/11/2027', 'VT-LOR 000201', 'FAC-LOR-2027-000199', 'Facture FAC-LOR-2027-000199', 135320, 0),
        ('22/11/2027', 'VT-MTR 000388', 'FAC-MTR-2027-000395', 'Facture FAC-MTR-2027-000395', 157280, 0),
        ('25/11/2027', 'VT-MTR 000393', 'AV-MTR-2027-000036', 'Avoir AV-MTR-2027-000036', 0, 11804),
        ('26/11/2027', 'BQ01 000437', 'RBT-MTR-2027-000036', 'Remboursement de AV-MTR-2027-000036 par virement', 11804, 0),
        ('27/11/2027', 'VT-MTR 000396', 'FAC-MTR-2027-000397', 'Facture FAC-MTR-2027-000397', 15751, 0),
        ('30/11/2027', 'CA-CHQ-MTR 000085', 'PAI-MTR-2027-000397', 'Paiement de FAC-MTR-2027-000397 par chèque', 0, 15751)]
s = 140920
GL411 = []
for a, b, c, e, de, cr in L411:
    s += de - cr
    GL411.append(dict(date=a, numero=b, piece=c, libelle=e + ' · Opérateur Mobile Exemple', debit=de, credit=cr, solde=s))
GL411_TOT = dict(ouverture=140920, debit=sum(x['debit'] for x in GL411), credit=sum(x['credit'] for x in GL411), solde=s, lignes=len(GL411),
                 note='les dix premières lignes sont celles des pages ; FAC-LOR-2027-000199 (l. 126) est datée du 22/11 (« entre le 01/11 et le 22/11 », '
                      'échue le 22/11) ; FAC-MTR-2027-000395 (l. 124), AV-36 et son remboursement (l. 131), FAC-MTR-2027-000397 et son chèque (l. 124 ; '
                      'CA-CHQ-MTR 000085 de la page du lettrage) ; aucune autre pièce de ce client n’est écrite par les données fixes')
verif('grand livre 411 OPEX : solde = ouverture + débits − crédits', GL411_TOT['solde'] == 140920 + GL411_TOT['debit'] - GL411_TOT['credit'])

# ------------------------------------------------------------------ remises de carte du 22/11 (E11.6 : clôture du 21/11, Z-247)
REMISES_2111 = dict(MTR=ZD[d('21/11/2027')]['encaisse_modes']['CB'], PAR=PAR['21/11/2027']['modes']['CB'], VIN=VIN['21/11/2027']['modes']['CB'])

# ------------------------------------------------------------------ sorties
def ser(o):
    if isinstance(o, dt.date):
        return fd(o)
    raise TypeError(o)


jours_mtr = []
for z in Z:
    q = dict((k, v) for k, v in z.items() if k not in ('j',))
    if not (d('01/11/2027') <= z['j'] <= d('03/12/2027')):
        q.pop('docs', None)
    jours_mtr.append(q)
OUT = dict(
    lisez_moi='Chiffres des caisses de SAS Mobile Express (plan à part des caisses). Montants en centimes entiers. Généré par scripts/generer_caisses.py.',
    modele=__doc__,
    montreuil=dict(jours=jours_mtr, documents_fixes=[dict((k, v) for k, v in x.items() if k != 'date') for x in FIXES],
                   avoirs_aux_particuliers=[dict(numero=x['numero'], date=fd(x['date']), ttc=x['ttc'], ticket=x['ticket']) for x in AVS],
                   acomptes=[dict(numero=x['numero'], date=fd(x['date']), ttc=x['ttc']) for x in RACS],
                   tickets_detailles={fd(j): v for j, v in sorted(DETAIL.items())}, tickets_du_03_12=DETAIL_03,
                   releves=RELEVES, clotures_du_mois=CLM, exercice=CLE, fin_anticipee=FIN_ANTICIPEE, z258=Z258, ereporting_0212=EREPORTING_0212, ereporting_0112=EREPORTING_0112,
                   liste_ventes=LISTE_VENTES, liste_paiements=LISTE_PAIEMENTS, liste_clotures=LISTE_CLOTURES, registre=REGISTRE,
                   grand_livre_707=dict(totaux=GL707_TOT, lignes=GL707)),
    vincennes=dict(jours=VIN, releves=RELEVES_VIN),
    paris=dict(jours=PAR),
    remises_carte_du_22_11=REMISES_2111,
    charges_de_novembre_ajoutees=CHARGES_SIX,
    grand_livre_411_opex=dict(totaux=GL411_TOT, lignes=GL411),
    occasions_de_novembre=OCC_NOV,
    tva_de_novembre=dict(ventes_20_ttc=NOV_20_TTC, tva_20=tva20(NOV_20_TTC), montreuil=MTR_NOV, montreuil_20=MTR_20, montreuil_0=MTR_0, paris=nov_tot(PAR),
                         paris_avant=nov_tot(PAR_AV), vincennes_avant=nov_tot(VIN_AV), ecart_modes=ECART_MODES, ventes_20_ttc_avant=9766800,
                         vincennes=nov_tot(VIN),
                         marge_ht=sum(x['ht'] for x in OCC_NOV), marge_tva=sum(x['tva'] for x in OCC_NOV), achats_occasions=sum(x['achat'] for x in OCC_NOV),
                         cartes_23_29_11=cartes_rel),
)
json.dump(OUT, open(ICI + 'donnees-caisses.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0, default=ser)
with open(ICI + 'o-verifications.txt', 'w', encoding='utf-8') as f:
    f.write('Vérifications de scripts/generer_caisses.py (centimes entiers) : %d, %d échecs\n\n' % (len(V), sum(1 for v in V if not v[1])))
    for nom, ok, det in V:
        f.write('%s  %s%s\n' % ('OK   ' if ok else 'ÉCHEC', nom, (' — ' + det) if det else ''))
print('vérifications : %d, échecs : %d' % (len(V), sum(1 for v in V if not v[1])))
for nom, ok, det in V:
    if not ok:
        print('ÉCHEC', nom, det)
raise SystemExit(0 if all(v[1] for v in V) else 1)
