"""Montants des exemples du plan des abonnements (centimes entiers, arrondi au centime le plus proche, demi vers le haut).
Chaque ligne d'un mois incomplet : prix × jours ÷ jours du mois, arrondi une fois ; à l'année : prix d'un mois × 12 × 85 %,
ligne par ligne ; hausse en cours d'année : prix d'un an de ce qui est ajouté × jours qui restent ÷ jours de l'année payée ;
TVA par taux sur le total HT de ce taux, arrondie une fois.
Usage : python3 -I montants_plan.py   (imprime chaque montant et vérifie ceux que le plan écrit)"""
from fractions import Fraction


def c(euros):
    """Euros (texte « 79,00 » ou nombre) en centimes entiers."""
    if isinstance(euros, str):
        e, _, d = euros.replace(' ', '').partition(',')
        return int(e) * 100 + int((d + '00')[:2])
    return int(round(Fraction(euros) * 100))


def arrondi(fr):
    """Fraction de centimes arrondie au centime, demi vers le haut (montants positifs)."""
    q, r = divmod(fr.numerator, fr.denominator)
    return q + (1 if 2 * r >= fr.denominator else 0)


def prorata(prix_c, jours, jours_du_mois):
    return arrondi(Fraction(prix_c * jours, jours_du_mois))


def annee(prix_mois_c):
    return arrondi(Fraction(prix_mois_c * 12 * 85, 100))


def tva(base_c, taux_pour_mille):
    return arrondi(Fraction(base_c * taux_pour_mille, 1000))


def e(cents):
    s = '%d,%02d' % divmod(cents, 100)
    ent, dec = s.split(',')
    grp = ''
    while len(ent) > 3:
        grp = '\u202f' + ent[-3:] + grp
        ent = ent[:-3]
    return (ent + grp + ',' + dec).replace('\u202f', ' ')


def facture(lignes):
    """lignes : [(montant_c, taux_pour_mille ou None)] → (HT, TVA, TTC, détail TVA par taux)."""
    par_taux = {}
    for m, t in lignes:
        par_taux[t] = par_taux.get(t, 0) + m
    ht = sum(par_taux.values())
    det = {t: tva(b, t) for t, b in par_taux.items() if t}
    tv = sum(det.values())
    return ht, tv, ht + tv, det


M = {}
# SAS Mobile Express, Complète, chaque mois : siège PAR compris ; MTR, VIN (métropole), SDE (8,5 %), CAY (sans TVA) en plus ;
# 13 comptes (10 en plus) ; 200 factures (18 dizaines en plus)
F, ET, CO, DZ, AU = c('79,00'), c('20,00'), c('5,00'), c('2,00'), 30
M['me_dec'] = facture([(F, 200), (ET, 200), (ET, 200), (10 * CO, 200), (18 * DZ, 200), (ET, 85), (ET, None)])
M['me_nov_prevu'] = facture([(F, 200), (ET, 200), (ET, 200), (ET, 200), (10 * CO, 200), (18 * DZ, 200),
                             (prorata(ET, 19, 30), 85), (prorata(ET, 29, 30), None)])
M['me_nov'] = facture([(F, 200), (ET, 200), (ET, 200), (ET, 200), (10 * CO, 200), (18 * DZ, 200), (14 * AU, 200),
                       (prorata(ET, 19, 30), 85), (prorata(ET, 29, 30), None)])
M['me_oct'] = facture([(F, 200), (ET, 200), (ET, 200), (ET, 200), (ET, 200), (10 * CO, 200), (18 * DZ, 200)])
# de juin à septembre 2027 : 12 comptes (9 en plus) et 80 factures (6 dizaines en plus) ; options montées le 01/10/2027
M['me_juin_sept'] = facture([(F, 200), (ET, 200), (ET, 200), (ET, 200), (9 * CO, 200), (6 * DZ, 200)])
M['me_avoir'] = facture([(ET, 200)])
M['me_reste_du'] = M['me_oct'][2] - M['me_avoir'][2]
M['me_etendue'] = facture([(c('45,00'), 200), (ET, 200), (ET, 200), (10 * CO, 200), (18 * DZ, 200), (ET, 85), (ET, None)])
M['me_150'] = facture([(F, 200), (ET, 200), (ET, 200), (10 * CO, 200), (13 * DZ, 200), (ET, 85), (ET, None)])
M['me_annee'] = facture([(annee(F + 2 * ET + 10 * CO + 18 * DZ), 200), (annee(ET), 85), (annee(ET), None)])
M['me_12_mois'] = 12 * M['me_dec'][0]
M['me_prix_change'] = facture([(c('84,00'), 200), (ET, 200), (ET, 200), (10 * CO, 200), (18 * DZ, 200), (ET, 85), (ET, None)])
# SARL Hôtel des Tilleuls, Complète, à l'année depuis le 06/02/2027 (année de 365 jours) ; 1 compte ; 20 puis 40 factures
M['htl_annee'] = facture([(annee(F), 200)])
M['htl_hausse'] = facture([(arrondi(Fraction(annee(2 * DZ) * 65, 365)), 200)])
M['htl_annee_2'] = facture([(annee(F + 2 * DZ), 200)])
M['htl_mois_annee_2'] = M['htl_annee_2'][0] // 12
M['htl_oct'] = facture([(4 * AU, 200)])
M['htl_nov'] = facture([(7 * AU, 200)])
M['htl_au_mois'] = facture([(F + 2 * DZ, 200)])
M['htl_fev_2028'] = facture([(prorata(F, 24, 29), 200), (prorata(2 * DZ, 24, 29), 200)])
# SAS Brasserie du Quai, Complète (son menu montre « Cabinet comptable », QM181), chaque mois : BRA compris, PQU en plus ;
# 3 comptes (É. Garnier, J. Bonnet, M. Bailly) ; 20 factures ; validée le 06/12/2027
M['bra_mois'] = facture([(F, 200), (ET, 200)])
M['bra_premiere'] = facture([(prorata(F, 26, 31), 200), (prorata(ET, 26, 31), 200)])
# Cabinet Exemple, Étendue, chaque mois : CAB compris, LY7 en plus ; 6 comptes ; 50 factures
M['cab'] = facture([(c('45,00'), 200), (ET, 200), (3 * CO, 200), (3 * DZ, 200)])
M['cab_espace'] = facture([(c('45,00'), 200), (3 * CO, 200), (3 * DZ, 200)])
# SAS Atelier Morel, Complète, chaque mois : ATM ; 4 comptes ; 20 factures
M['atm_mois'] = facture([(F, 200), (CO, 200)])
M['atm_nov_13'] = facture([(prorata(F, 13, 30), 200), (prorata(CO, 13, 30), 200)])
M['atm_du'] = 2 * M['atm_mois'][2] + M['atm_nov_13'][2]
# SARL Troc Multimédia, Complète, chaque mois, 4 comptes, résiliée le 15/11/2027
M['troc_nov_15'] = facture([(prorata(F, 15, 30), 200), (prorata(CO, 15, 30), 200)])
# SAS Maison Ferrand, Complète, chaque mois : LYO compris ; FDF (8,5 %), MAR et SPM (sans TVA) en plus ; GUS fermé ; 7 comptes ;
# 100 factures
M['mf'] = facture([(F, 200), (4 * CO, 200), (8 * DZ, 200), (ET, 85), (ET, None), (ET, None)])

ATTENDUS = {
    'me_dec': ('245,00', '42,70', '287,70'), 'me_nov_prevu': ('257,00', '46,08', '303,08'),
    'me_nov': ('261,20', '46,92', '308,12'), 'me_oct': ('245,00', '49,00', '294,00'),
    'me_juin_sept': ('196,00', '39,20', '235,20'), 'me_avoir': ('20,00', '4,00', '24,00'),
    'me_etendue': ('211,00', '35,90', '246,90'), 'me_150': ('235,00', '40,70', '275,70'),
    'me_annee': ('2 499,00', '435,54', '2 934,54'), 'me_prix_change': ('250,00', '43,70', '293,70'),
    'htl_annee': ('805,80', '161,16', '966,96'), 'htl_hausse': ('7,27', '1,45', '8,72'),
    'htl_annee_2': ('846,60', '169,32', '1 015,92'), 'htl_oct': ('1,20', '0,24', '1,44'), 'htl_nov': ('2,10', '0,42', '2,52'),
    'htl_au_mois': ('83,00', '16,60', '99,60'), 'htl_fev_2028': ('68,69', '13,74', '82,43'),
    'bra_mois': ('99,00', '19,80', '118,80'), 'bra_premiere': ('83,03', '16,61', '99,64'),
    'cab': ('86,00', '17,20', '103,20'), 'cab_espace': ('66,00', '13,20', '79,20'),
    'atm_mois': ('84,00', '16,80', '100,80'), 'atm_nov_13': ('36,40', '7,28', '43,68'),
    'troc_nov_15': ('42,00', '8,40', '50,40'), 'mf': ('175,00', '24,70', '199,70'),
}
SEULS = {'me_reste_du': '270,00', 'me_12_mois': '2 940,00', 'htl_mois_annee_2': '70,55', 'atm_du': '245,28'}


def verifier():
    fautes = []
    for k, (ht, tv, ttc) in ATTENDUS.items():
        if (e(M[k][0]), e(M[k][1]), e(M[k][2])) != (ht, tv, ttc):
            fautes.append('%s : %s / %s / %s au lieu de %s / %s / %s' % (k, e(M[k][0]), e(M[k][1]), e(M[k][2]), ht, tv, ttc))
    for k, v in SEULS.items():
        if e(M[k]) != v:
            fautes.append('%s : %s au lieu de %s' % (k, e(M[k]), v))
    return fautes


if __name__ == '__main__':
    for k, v in M.items():
        print(k, ' / '.join(e(x) for x in v[:3]) if isinstance(v, tuple) else e(v))
    f = verifier()
    print('vérifications : %d, fautes : %d' % (len(ATTENDUS) + len(SEULS), len(f)))
    for x in f:
        print('  FAUTE', x)
