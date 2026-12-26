"""Montants exacts des exemples de l'étude des abonnements (quatre formules), en centimes entiers.
Règles de calcul (options a des questions QM155 et suivantes ; prix : décisions de l'éditeur des 16 et 17/12/2026) :
- prix par mois : formule + établissements en plus × 2 000 + comptes en plus × 500 + (factures choisies − 20) ÷ 10 × 200 ;
- au-delà du nombre choisi : 30 centimes la facture, comptée à la fin du mois, sans remise (QM165) ;
- chaque mois, une ligne par prix ; une ligne d'un mois incomplet = prix × jours comptés ÷ jours du mois, arrondi une fois
  au centime (moitié vers le haut), comme abonnements.md l. 54 (QM160) ; les factures en plus d'un mois se paient en entier (QM161) ;
- à l'année : prix d'un mois × 12 × 85 %, sur chaque ligne (QM166) ; une hausse en cours d'année = prix annuel de la ligne ajoutée
  × jours qui restent (le jour de la hausse compris) ÷ jours de l'année payée, arrondi une fois (QM168) ;
- territoire : la ligne de la formule, des comptes et des factures prend le territoire du siège ; chaque établissement en plus,
  le sien (QM158) ; TVA calculée une fois par taux sur le total HT de ce taux, arrondie au centime (abonnements.md l. 57).
Usage : python3 -I calc.py  (écrit ../montants.json et l'affiche)"""
import json
from datetime import date, timedelta

FORMULES = {'Simple': (1300, 1), 'Essentielle': (2500, 2), 'Étendue': (4500, 3), 'Complète': (7900, 3)}
ETAB, COMPTE, DIX_FACTURES, AU_DELA = 2000, 500, 200, 30
TAUX = {'metropole': 2000, 'reunion': 850, 'martinique': 850, 'guyane': None, 'saint_martin': None, 'spm': None}  # en centièmes de %


def arrondi(num, den):
    """num/den arrondi au centime, moitié vers le haut (entiers positifs ou négatifs)."""
    s = -1 if (num < 0) != (den < 0) else 1
    num, den = abs(num), abs(den)
    q, r = divmod(num, den)
    if 2 * r >= den:
        q += 1
    return s * q


def eur(c):
    s = '-' if c < 0 else ''
    c = abs(c)
    e, ct = divmod(c, 100)
    ent = '{:,}'.format(e).replace(',', '\u202f')
    return '%s%s,%02d €' % ('−' if s else '', ent, ct)


def prix_mois(formule, etabs, comptes, factures):
    p, compris = FORMULES[formule]
    lignes = [('Formule ' + formule, p, 'siege')]
    if etabs > 1:
        lignes.append(('Établissements en plus', (etabs - 1) * ETAB, 'etab'))
    if comptes > compris:
        lignes.append(('Comptes en plus', (comptes - compris) * COMPTE, 'siege'))
    if factures > 20:
        lignes.append(('Factures en plus', (factures - 20) // 10 * DIX_FACTURES, 'siege'))
    return lignes


def facture(lignes):
    """lignes : [(libellé, HT en centimes, territoire)] ; rend HT, TVA par taux, TVA, TTC."""
    bases = {}
    for _, ht, terr in lignes:
        bases[TAUX[terr]] = bases.get(TAUX[terr], 0) + ht
    tva = {t: (arrondi(b * t, 10000) if t else 0) for t, b in bases.items()}
    ht = sum(x[1] for x in lignes)
    tv = sum(tva.values())
    return {'lignes': [(l, eur(h), terr) for l, h, terr in lignes], 'bases': {str(k): eur(v) for k, v in bases.items()},
            'tva_par_taux': {str(k): eur(v) for k, v in tva.items()}, 'ht': eur(ht), 'tva': eur(tv), 'ttc': eur(ht + tv),
            '_ht': ht, '_tva': tv, '_ttc': ht + tv}


def prorata(c, jours, total):
    return arrondi(c * jours, total)


R = {}
ANCRE = date(2027, 12, 3)

# --- SAS Mobile Express (0641) : Complète, chaque mois, siège à Paris ; 13 comptes ; 200 factures par mois.
me_comptes = (13 - 3) * COMPTE          # 5 000
me_factures = (200 - 20) // 10 * DIX_FACTURES  # 3 600
R['ME_prix_mois_decembre'] = facture([('Formule Complète · Paris 11e · Oberkampf compris', 7900, 'metropole'),
                                     ('Montreuil · Croix-de-Chavaux', 2000, 'metropole'), ('Vincennes · Château', 2000, 'metropole'),
                                     ('Saint-Denis · Centre', 2000, 'reunion'), ('Cayenne · Centre', 2000, 'guyane'),
                                     ('Comptes en plus : 10', me_comptes, 'metropole'), ('Factures en plus : 180', me_factures, 'metropole')])
R['ME_novembre_prevu_au_25_11'] = facture([('Formule Complète', 7900, 'metropole'), ('MTR', 2000, 'metropole'), ('VIN', 2000, 'metropole'),
                                          ('CRS', 2000, 'metropole'), ('SDE 19/30', prorata(2000, 19, 30), 'reunion'),
                                          ('CAY 29/30', prorata(2000, 29, 30), 'guyane'), ('Comptes', me_comptes, 'metropole'),
                                          ('Factures en plus', me_factures, 'metropole')])
R['ME_novembre_000012'] = facture([('Formule Complète', 7900, 'metropole'), ('MTR', 2000, 'metropole'), ('VIN', 2000, 'metropole'),
                                  ('CRS', 2000, 'metropole'), ('SDE 19/30', prorata(2000, 19, 30), 'reunion'),
                                  ('CAY 29/30', prorata(2000, 29, 30), 'guyane'), ('Comptes', me_comptes, 'metropole'),
                                  ('Factures en plus', me_factures, 'metropole'), ('14 factures au-delà de 200', 14 * AU_DELA, 'metropole')])
R['ME_juin_a_septembre'] = facture([('Formule Complète', 7900, 'metropole'), ('MTR', 2000, 'metropole'), ('VIN', 2000, 'metropole'),
                                   ('CRS', 2000, 'metropole'), ('Comptes', me_comptes, 'metropole'), ('Factures en plus', me_factures, 'metropole')])
R['ME_octobre_000010'] = facture([('Formule Complète', 7900, 'metropole'), ('MTR', 2000, 'metropole'), ('VIN', 2000, 'metropole'),
                                 ('CRS', 2000, 'metropole'), ('CRS compté deux fois', 2000, 'metropole'), ('Comptes', me_comptes, 'metropole'),
                                 ('Factures en plus', me_factures, 'metropole')])
R['ME_avoir_000011'] = facture([('CRS compté deux fois', -2000, 'metropole')])
R['ME_reste_du_000010'] = eur(R['ME_octobre_000010']['_ttc'] + R['ME_avoir_000011']['_ttc'])
R['ME_janvier_000001_du_08_au_31'] = facture([(n, prorata(c, 24, 31), 'metropole') for n, c in
                                             [('Formule Complète', 7900), ('MTR', 2000), ('VIN', 2000), ('CRS', 2000), ('Comptes', me_comptes), ('Factures en plus', me_factures)]])
# Passer à l'année le 01/01/2028 (fenêtre nouvelle) : le prix de décembre × 12 × 85 %, ligne par ligne.
an = [(l, arrondi(h * 12 * 85, 100), t) for l, h, t in
      [('Formule Complète', 7900, 'metropole'), ('MTR', 2000, 'metropole'), ('VIN', 2000, 'metropole'), ('SDE', 2000, 'reunion'),
       ('CAY', 2000, 'guyane'), ('Comptes', me_comptes, 'metropole'), ('Factures en plus', me_factures, 'metropole')]]
R['ME_a_l_annee_au_01_01_2028'] = facture(an)
# Baisser de 200 à 150 factures (au mois suivant) : 13 comptes, 150 factures -> prix par mois de janvier.
R['ME_janvier_2028_apres_baisse_150'] = facture([('Formule Complète', 7900, 'metropole'), ('MTR', 2000, 'metropole'), ('VIN', 2000, 'metropole'),
                                                ('SDE', 2000, 'reunion'), ('CAY', 2000, 'guyane'), ('Comptes', me_comptes, 'metropole'),
                                                ('Factures en plus : 130', (150 - 20) // 10 * DIX_FACTURES, 'metropole')])
# Changement de prix annoncé (exemple, prix fictif) : la Complète passe de 79 à 84 € HT le 01/04/2028.
R['prix_annonce_complete'] = {'avant_ht': eur(7900), 'avant_ttc': eur(7900 * 120 // 100), 'apres_ht': eur(8400), 'apres_ttc': eur(8400 * 120 // 100),
                              'ME_prix_mois_apres': facture([('Formule Complète', 8400, 'metropole'), ('MTR', 2000, 'metropole'), ('VIN', 2000, 'metropole'),
                                                            ('SDE', 2000, 'reunion'), ('CAY', 2000, 'guyane'), ('Comptes', me_comptes, 'metropole'),
                                                            ('Factures en plus', me_factures, 'metropole')])}

# --- SAS Atelier Morel (0427) : Complète, chaque mois ; 1 établissement ; 4 comptes ; 20 factures ; validée le 11/01/2027.
am = [('Formule Complète', 7900, 'metropole'), ('Comptes en plus : 1', 500, 'metropole')]
R['AM_mois'] = facture(am)
R['AM_novembre_1_au_13'] = facture([(l, prorata(h, 13, 30), t) for l, h, t in am])
R['AM_reste_du_000009_a_000011'] = eur(2 * R['AM_mois']['_ttc'] + R['AM_novembre_1_au_13']['_ttc'])

# --- Cabinet Exemple (CAB) : Étendue, chaque mois ; CAB et LY7 ; 6 comptes ; 50 factures.
R['CAB_mois'] = facture([('Formule Étendue · Cabinet Exemple · Lyon 2e compris', 4500, 'metropole'), ('Cabinet Exemple · Lyon 7e', 2000, 'metropole'),
                         ('Comptes en plus : 3', 3 * COMPTE, 'metropole'), ('Factures en plus : 30', 3 * DIX_FACTURES, 'metropole')])
R['CAB_espace_du_cabinet_sans_etablissement'] = facture([('Formule Étendue · Espace du cabinet', 4500, 'metropole'),
                                                        ('Comptes en plus : 3', 3 * COMPTE, 'metropole'), ('Factures en plus : 30', 3 * DIX_FACTURES, 'metropole')])

# --- SARL Hôtel des Tilleuls (0512) : Complète, à l'année ; 1 établissement ; 1 compte ; 20 factures.
v_htl = ANCRE - timedelta(days=300)
fin_htl = date(v_htl.year + 1, v_htl.month, v_htl.day) - timedelta(days=1)
jours_annee = (fin_htl - v_htl).days + 1
R['HTL_validation'] = v_htl.strftime('%d/%m/%Y')
R['HTL_fin_annee_payee'] = fin_htl.strftime('%d/%m/%Y')
R['HTL_jours_de_l_annee'] = jours_annee
R['HTL_annee'] = facture([('Formule Complète, 12 mois, 15 % de moins', arrondi(7900 * 12 * 85, 100), 'metropole')])
R['HTL_octobre_au_dela_4'] = facture([('4 factures au-delà de 20', 4 * AU_DELA, 'metropole')])
R['HTL_novembre_au_dela_7'] = facture([('7 factures au-delà de 20', 7 * AU_DELA, 'metropole')])
restants = (fin_htl - ANCRE).days + 1
annuel_20 = arrondi(2 * DIX_FACTURES * 12 * 85, 100)
R['HTL_hausse_03_12_2027_de_20_a_40'] = {'jours_restants': restants, 'prix_annuel_de_la_ligne': eur(annuel_20),
                                         'facture': facture([('Factures en plus : 20, du 03/12/2027 au ' + fin_htl.strftime('%d/%m/%Y'),
                                                              arrondi(annuel_20 * restants, jours_annee), 'metropole')])}
R['HTL_annee_suivante_avec_40'] = facture([('Formule Complète', arrondi(7900 * 12 * 85, 100), 'metropole'),
                                          ('Factures en plus : 20', annuel_20, 'metropole')])

# --- SAS Brasserie du Quai : Essentielle, chaque mois ; BRA et PQU ; 2 comptes ; 20 factures ; validée le 06/12/2027.
bq = [('Formule Essentielle · Brasserie du Quai compris', 2500, 'metropole'), ('Le Petit Quai', 2000, 'metropole')]
R['BQ_mois'] = facture(bq)
R['BQ_premiere_facture_06_au_31_12'] = facture([(l, prorata(h, 26, 31), t) for l, h, t in bq])

# --- SAS Maison Ferrand (0702) : Complète, chaque mois ; LYO (siège), FDF, MAR, SPM ouverts, GUS fermé temporairement ; 7 comptes ; 100 factures.
R['MF_mois'] = facture([('Formule Complète · Lyon · Les Halles compris', 7900, 'metropole'), ('Fort-de-France · Martinique', 2000, 'martinique'),
                        ('Marigot · Boutique et location de voitures', 2000, 'saint_martin'), ('Saint-Pierre · Gîte', 2000, 'spm'),
                        ('Comptes en plus : 4', 4 * COMPTE, 'metropole'), ('Factures en plus : 80', 8 * DIX_FACTURES, 'metropole')])
R['MF_etablissement_cree_apres_validation'] = {'metropole': eur(2000), 'ttc_metropole': eur(2400)}

# --- Autres sociétés des données fixes.
R['BOU_simple_mois'] = facture([('Formule Simple', 1300, 'metropole')])
R['LEBRUN_mois'] = facture([('Formule Complète', 7900, 'metropole')])
R['TROC_mois'] = facture([('Formule Complète', 7900, 'metropole'), ('Comptes en plus : 1', 500, 'metropole')])
R['DRAK_mois'] = facture([('Formule Complète', 7900, 'metropole')])
R['VASSEUR_mois'] = facture([('Formule Essentielle', 2500, 'metropole')])
R['LEMOINE_mois'] = facture([('Formule Simple', 1300, 'metropole')])
R['FERME_DU_VAL_mois'] = facture([('Formule Étendue', 4500, 'metropole')])
R['CEDRES_mois'] = facture([('Formule Étendue', 4500, 'metropole')])
# Exemples de la page de l'éditeur (images : Essentielle, 3 établissements, 6 comptes, 100 factures).
R['page_editeur_exemple'] = {f: eur(p + 2 * ETAB + max(0, 6 - c) * COMPTE + 8 * DIX_FACTURES) for f, (p, c) in FORMULES.items()}
R['page_editeur_exemple_a_l_annee_par_mois'] = {f: eur(arrondi((p + 2 * ETAB + max(0, 6 - c) * COMPTE + 8 * DIX_FACTURES) * 85, 100)) for f, (p, c) in FORMULES.items()}


def propre(o):
    if isinstance(o, dict):
        return {k: propre(v) for k, v in o.items() if not k.startswith('_')}
    return o


json.dump(propre(R), open('/tmp/claude-0/s/776445562285/scratchpad/etude-abonnements/montants.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for k, v in R.items():
    if isinstance(v, dict) and 'ttc' in v:
        print('%-40s HT %-12s TVA %-10s TTC %-12s %s' % (k, v['ht'], v['tva'], v['ttc'], v['tva_par_taux']))
    else:
        print('%-40s %s' % (k, propre(v) if isinstance(v, dict) else v))
