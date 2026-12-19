# Groupes du plan de la TVA de SAS Mobile Express (QM138, QM139, QM190 à QM197), lus par faire_plan_caisses.py (exec, même espace de noms).
# Chiffres : donnees-caisses.json (generer_caisses.py) ; règles citées par fichier et ligne, relues.

R['dt24'] = 'declaration-de-tva.md l. 24 (avec un cabinet lié : la CA3 de la période, son échéance, son circuit, ses lignes, puis les déclarations de l’année ; sans cabinet lié : les CA3 notées)'
R['dt27'] = 'declaration-de-tva.md l. 27 (le cabinet lié prépare la CA3 ; sans cabinet lié, la société voit l’estimation, déclare hors de PILIQI, puis note sa CA3)'
R['dt28'] = 'declaration-de-tva.md l. 28 (copie de la CA3 télétransmise : période, lignes 26 et 27, TVA nette due, date, accusé)'
R['dt34'] = 'declaration-de-tva.md l. 34 (échéance : jamais un jour fixe, « vers le JJ »)'
R['dt52'] = 'declaration-de-tva.md l. 52 (CA3 notée : période, lignes 26 et 27, TVA nette due, date de dépôt, accusé)'
R['dt57'] = 'declaration-de-tva.md l. 57 (la CA3 reprend les montants enregistrés que compte TvaDeLaPeriode)'
R['dt63'] = 'declaration-de-tva.md l. 63 (cadre A : A1, A2, A3, B2, B4, E1 exportations, E2, F2 livraisons intracommunautaires)'
R['dt64'] = 'declaration-de-tva.md l. 64 (taxe due de chaque base sur la ligne de son taux ; 17, dont la taxe de B2)'
R['dt66'] = 'declaration-de-tva.md l. 66 (TD = 16 − 23, 28 = TD, 32 = 28)'
R['dt68'] = 'declaration-de-tva.md l. 68 à 71 (la CA3 s’arrondit à l’euro, ligne par ligne ; ses totaux sont les sommes des lignes arrondies)'
R['ct97'] = 'charges-et-tva.md l. 97 (l’estimation se montre avec les charges à valider)'
R['ct98'] = 'charges-et-tva.md l. 98 (la chaîne part de l’arrivée de la société dans PILIQI ; rien n’est gardé que les CA3 déposées ou notées)'
R['ct118'] = 'charges-et-tva.md l. 118 (période de l’arrivée commencée avant PILIQI : la société et son comptable complètent le reste hors de PILIQI)'
R['tv30'] = 'tva-exigible-et-regimes.md l. 30 (ventes faites hors de PILIQI)'
R['cp26'] = 'comptabilite.md l. 26 et l. 29 (écritures saisies, chacune avec sa pièce)'
R['cp91'] = 'comptabilite.md l. 91 (relevés importés)'
R['cp105'] = 'comptabilite.md l. 105 (Trésorerie : la TVA estimée par TvaDeLaPeriode et les échéances que PILIQI connaît)'
R['cp106'] = 'comptabilite.md l. 106 (Semaines à venir : départ, entrées, sorties, échéances connues de la page)'
R['cp107'] = 'comptabilite.md l. 107 (Impôts et taxes : échéances notées par la société ou remises par le cabinet lié)'
R['f111'] = 'donnees-fixes l. 111 (SAS Mobile Express liée à Cabinet Exemple depuis le 06/01/2027, tenue dans PILIQI)'
R['f112'] = 'donnees-fixes l. 112 (premières ventes dans PILIQI le 20/03/2027)'
R['f124'] = 'donnees-fixes l. 124 (FAC-MTR-2027-000398 et 000399, 600,00 € chacune)'
R['f178'] = 'donnees-fixes l. 178, précisée par la ligne proposée K23 (qui reprend W3, QM147 a)'
R['loi261'] = ('CGI, art. 261 C, 2° (opérations d’assurance exonérées ; BOFiP, BOI-TVA-CHAMP-30-10-70 ; les règles de la TVA passent au livre II du CIBS, '
               'ordonnance n° 2025-1247 du 17/12/2025, article du CIBS non relu)')
R['qm129'] = 'QM129 a (assurance sans TVA)'

DTTC = TN['ventes_20_ttc'] - TN['ventes_20_ttc_avant']      # 3 405 600 : novembre au niveau d'octobre (QM139 a)
DTVA = TN['tva_20'] - 1627800                                 # 567 600
assert DTVA == 567600 and DTTC == 3405600
# cas du cabinet lié (l. 111) : CA3 complète, la même partout (E10.3-tva-lignes-de-la-ca3, page à part)
DUE_L, DED_L, ATTENTE = 1752337 + DTVA, 618080, 1984          # 23 199,37 ; 6 180,80 ; 19,84 de TVA de charges à valider
NET_L = DUE_L - DED_L                                         # 17 018,57
EST_L = NET_L - ATTENTE                                       # 16 998,73
CA3_L = (DUE_L + 50) // 100 - (DED_L + 50) // 100            # 17 018 € (TD, 28, 32 = 16 − 23, lignes arrondies : 23 199 − 6 181, declaration-de-tva.md l. 70)
assert CA3_L == 17018
# cas sans cabinet lié (E10.3-tva-sans-cabinet) : la même TVA, moins les 400,00 € de la part refusée en la forme reportée en ligne 22
NET_S = NET_L - 40000                                         # 16 618,57
EST_S = NET_S - ATTENTE                                       # 16 598,73
A1_C = 8309693 + DTVA * 5                                     # 111 476,93
A1_E = (A1_C + 50) // 100                                     # 111 477
B08 = A1_E + 400 + 1000 + 2520 + 600                          # 115 997
T08 = (DUE_L + 50) // 100                                     # 23 199
NE = lambda e: '{:,}'.format(e).replace(',', ' ') + ' €'      # euros entiers

QM139 = 'QM139 a'
Q_L = rg('dt63', 'dt64', 'dt66', 'dt68', 'f111', QM139)


def num(p, paires, regles, erreurs, note):
    """Chaque montant a → b, sur toute la page, bornes de nombre (pas de chiffre ni de virgule collés) ; une seule ligne de changement."""
    t = dict(paires)
    rx = r'(?<![\d,])(?<!\d )(?:' + '|'.join(re.escape(a).replace(r'\ ', ' ') for a, _ in paires) + r')(?![\d])'
    p.paire(rx, lambda m: t[m.group(0)], regles, erreurs, note)


TABLE_L = ('A1 Ventes et prestations de services Le total hors taxes des ventes taxables de la période, marge des occasions comprise. %s '
           'A2 Autres opérations imposables La cession d’un bien d’investissement de la société (350 €) et la valeur d’achat HT de cadeaux dont la TVA déjà déduite est collectée (50 €). 400 € '
           'A3 Achats de services d’un prestataire établi hors de France Charges autoliquidées : la taxe est due en entier sur la ligne de son taux et se déduit selon sa nature. 1 000 € '
           'B2 Acquisitions intracommunautaires Biens expédiés d’un autre pays de l’Union : achats de marchandises et charges de biens, au mois de la livraison. 2 520 € '
           'B4 Biens et services situés en France, fournisseur non établi en France Article 283, 1, deuxième alinéa du CGI. 600 € '
           'E1 Exportations hors de l’Union Les biens expédiés hors de l’Union, ventes vers un département d’outre-mer et détaxes visées comprises. 600 € '
           'E2 Autres opérations non imposables Occasions : la part du prix de vente qui n’est pas de la marge (le prix d’achat, ou tout le prix d’un objet vendu à perte). 2 920 € '
           'F2 Livraisons intracommunautaires Les biens livrés à un client assujetti d’un autre pays de l’Union, avec son numéro de TVA. 600 € '
           '08 Taux normal de 20 %% Dont la marge hors taxes des occasions : 1 707 €. Taxe enregistrée : %s base × 20 %% : %s. La taxe déclarée est la plus haute des deux ; '
           'l’éventuel excédent de la taxe enregistrée va en ligne 5B. %s %s '
           '17 Dont TVA sur les acquisitions intracommunautaires (B2) 504 € '
           '16 Total de la TVA brute due La TVA facturée aux clients et autoliquidée : elle appartient à l’État. %s '
           '19 TVA déductible sur immobilisations Aucun investissement sur la période. 0 € '
           '20 TVA déductible sur autres biens et services La TVA payée sur les achats et les charges, règles de récupération appliquées, autoliquidations comprises. 6 181 € '
           '22 Report du crédit de TVA de la période précédente Pas de crédit à reporter. 0 € '
           '23 Total de la TVA déductible 6 181 € '
           'TD TVA due La TVA brute due moins la TVA déductible, quand elle est positive. %s '
           '28 TVA nette due %s '
           '32 Total à payer Prélevé sur le compte de la société à l’échéance. %s') % (
    NE(A1_E), NE(T08), NE(T08), NE(B08), NE(T08), NE(T08), NE(CA3_L), NE(CA3_L), NE(CA3_L))
CALC_L = ('Comment ce montant est calculé TVA collectée à 20 %% 21 954,00 € TVA sur marge des occasions 1 706,93 € de marge hors taxes, calculée objet par objet 341,37 € '
          'TVA d’une cession de bien et de cadeaux Ligne A2 : 70,00 € et 10,00 € 80,00 € '
          'TVA autoliquidée Un service hors de France 200,00 €, une acquisition dans l’Union 504,00 €, un service de l’article 283 120,00 € 824,00 € '
          '= TVA due %s − TVA récupérée sur les achats de marchandises Acquisitions dans l’Union comprises 3 394,00 € − TVA récupérée sur les charges '
          'Charges validées, règles de récupération appliquées, autoliquidées comprises 2 786,80 € = TVA à payer %s') % (E(DUE_L), E(NET_L))
E1F2 = ('les lignes « E1 Exportations hors de l’Union Les biens expédiés hors de l’Union, ventes vers un département d’outre-mer et détaxes visées comprises. 600 € », '
        'avant E2, et « F2 Livraisons intracommunautaires Les biens livrés à un client assujetti d’un autre pays de l’Union, avec son numéro de TVA. 600 € », après E2 '
        '(FAC-MTR-2027-000399, exportation, et 000398, livraison intracommunautaire, 600,00 € HT chacune ; A1 et la TVA n’en changent pas)')
GRIS_L = ('« Janvier à mars 2027 : jusqu’au 19/03/2027, les ventes de la société passaient par son ancienne caisse, hors de PILIQI ; Cabinet Exemple a préparé '
          'ces trois CA3 dans PILIQI depuis les écritures de ventes qu’il a saisies et lettrées dans la comptabilité de la société. »')
GRIS_S = ('« Janvier à mars 2027 : jusqu’au 19/03/2027, les ventes de la société passaient par son ancienne caisse, hors de PILIQI ; leurs montants viennent des '
          'écritures saisies dans la comptabilité. »')


def historique(p, cas):
    S = p.S
    if 'Déclarations de TVA 2027' not in S:
        return
    q = rg('dt66', 'dt68', 'QM191 a')
    if cas == 'L':
        p.paire(r'(août 2027 104 708 € 22 402 € 13 225 € )9 176 €', lambda m: m.group(1) + '9 177 €', q, [],
                'une CA3 en euros : payée = collectée − déductible, 22 402 − 13 225 (ligne 28 = 16 − 23, sommes des lignes arrondies)')
        p.paire(r'(juillet 2027 114 453 € 24 487 € 14 259 € )10 227 €', lambda m: m.group(1) + '10 228 €', q, [], '24 487 − 14 259')
        p.ajout('sous le tableau « Déclarations de TVA 2027 », la phrase grise %s (les lignes de janvier à mars et leur origine « Copiée du cabinet » ne changent pas)' % GRIS_L,
                rg('dt27', 'dt28', 'tv30', 'cp26', 'f111', 'f112', 'QM138 a'), [])
    else:
        p.paire(r'août 2027 104 782 €', lambda m: 'août 2027 104 708 €', rg('dt52', 'dt57', 'QM191 a'), [],
                'les ventes HT d’un mois ne viennent pas de la note (l. 52) mais des documents de PILIQI : les mêmes que dans le cas du cabinet lié')
        p.ajout('sous le tableau « Déclarations de TVA 2027 », la phrase grise %s' % GRIS_S, rg('dt24', 'ct118', 'tv30', 'cp26', 'f112', 'QM138 a'), [])


def g_tva_l(p):
    S = p.S
    note = 'TVA de novembre du cas du cabinet lié, au niveau d’octobre (QM139 a) : collectée à 20 % 21 954,00 €, due 23 199,37 €, déductible 6 180,80 €, à payer 17 018,57 €'
    a_tab = re.search(r'A1 Ventes et prestations de services .*?32 Total à payer Prélevé sur le compte de la société à l’échéance\. 11 262(?:,57)? €', S)
    if a_tab:
        p.paire(re.escape(a_tab.group(0)), lambda m: TABLE_L, rg('dt63', 'dt64', 'dt66', 'dt68', 'f124', 'QM136 a', QM139), [],
                'lignes de la CA3 complète du cas du cabinet lié (celles de E10.3-tva-lignes-de-la-ca3), en euros, avec E1 et F2 ; '
                'avant : sans A2, A3, B2, B4, E1, F2, 17 ni TD, et 11 262 € à payer pour le même cas')
    else:
        num(p, [('83 097 €', NE(A1_E)), ('87 617 €', NE(B08)), ('17 523 €', NE(T08)), ('11 342 €', NE(CA3_L)),
                ('83 697 €', NE(A1_E + 600)), ('88 217 €', NE(B08 + 600)), ('17 643 €', NE(T08 + 120)),
                ('17 823 €', NE(T08 + 300)), ('11 642 €', NE(CA3_L + 300))], Q_L, [], note)
        p.ajout(E1F2, rg('dt63', 'f124', 'QM136 a'), [])
    a_calc = re.search(r'Comment ce montant est calculé TVA collectée à 20 % 16 278,00 € .*?= TVA à payer 11 262,57 €', S)
    if a_calc:
        p.paire(re.escape(a_calc.group(0)), lambda m: CALC_L, Q_L, [], 'calcul du cas du cabinet lié, le même que E10.3-tva-lignes-de-la-ca3')
    else:
        num(p, [('16 278,00 €', '21 954,00 €'), ('17 523,37 €', E(DUE_L))], Q_L, [], note)
    num(p, [('11 342,57 €', E(NET_L)), ('11 322,73 €', E(EST_L)), ('11 642,57 €', E(NET_L + 30000)), ('11 622,73 €', E(EST_L + 30000))], Q_L, [], note)
    p.paire(r'Montant à payer 11 262,57 €', lambda m: 'Montant à payer %s' % NE(CA3_L), rg('dt68', QM139), [], 'la CA3 se déclare en euros')
    p.paire(r'(Selon la comptabilité|Pièces validées) 11 262,57 €', lambda m: '%s %s' % (m.group(1), E(NET_L)), Q_L, [], note)
    p.paire(r'Avec les pièces en attente (?:16 309,03 € À payer 12 pièces pas encore validées|11 242,73 € À payer)',
            lambda m: 'Avec les pièces en attente %s À payer%s' % (E(EST_L), ' 5 charges pas encore validées' if '16 309' in m.group(0) else ''),
            rg('ct97', QM139), [], 'estimation avec les 19,84 € de TVA des 5 charges à valider, comme E10.1 et E10.3 ; avant : 12 pièces et 16 309,03 €, plus que la TVA sans elles')
    p.paire(r'échéance le lundi 20 décembre 2027', lambda m: 'à déposer vers le 20 décembre 2027, à la date de votre espace professionnel', rg('dt34'), [], 'jamais un jour fixe')
    p.paire(r'Échéance 20/12/2027 Dans 17 jours', lambda m: 'Échéance Vers le 20/12/2027 À la date de votre espace professionnel', rg('dt34'), [], 'jamais un jour fixe')
    historique(p, 'L')


def g_charges_l(p):
    note = 'TVA du mois du cas du cabinet lié (QM139 a) : la même que la CA3 de E10.3 et de F10.1'
    num(p, [('16 619,37 €', E(DUE_L)), ('17 523,37 €', E(DUE_L)), ('5 356,80 €', E(DED_L)), ('5 376,64 €', E(DED_L + ATTENTE)),
            ('11 262,57 €', E(NET_L)), ('11 342,57 €', E(NET_L)), ('11 242,73 €', E(EST_L)), ('11 322,73 €', E(EST_L))], Q_L, [], note)
    p.paire(r'achats 2 890,00 € \+ charges validées 2 466,80 €', lambda m: 'achats 3 394,00 € + charges validées 2 786,80 €', Q_L, [],
            'acquisition dans l’Union (504,00 €) et charges autoliquidées (320,00 €) comprises, comme E10.1-charges-entete-et-tva-du-mois')


def g_tva_s(p):
    note = ('TVA de novembre du cas sans cabinet lié (QM139 a) : la même TVA que le cas du cabinet lié, moins le crédit de 400,00 € reporté en ligne 22 '
            '(part refusée en la forme de la demande de remboursement de septembre)')
    num(p, [('16 278,00 €', '21 954,00 €'), ('17 523,37 €', E(DUE_L)), ('10 942,57 €', E(NET_S)), ('10 922,73 €', E(EST_S))],
        rg('dt27', 'dt52', 'ct97', QM139), [], note)
    p.paire(r'(novembre 2027 estimation 400 € 0 € 0 € 0 € )10 923 €', lambda m: m.group(1) + NE((EST_S + 50) // 100), rg('dt27', QM139), [], note)
    historique(p, 'S')


def g_e105(p):
    if 'télétransmise après votre accord 11 342 €' in p.S:
        p.paire(r'(télétransmise après votre accord )11 342 €', lambda m: m.group(1) + NE(CA3_L), rg('cp107', 'dt27', QM139, 'QM199 a'), [], 'CA3 de novembre du cas du cabinet lié')
    else:
        num(p, [('10 922,73 €', E(EST_S))], rg('cp107', 'dt27', QM139), [], 'estimation du cas sans cabinet lié')


ECH_CAB = ('15 déc. Acompte d’impôt sur les sociétés n°4 Échéance remise par le cabinet lié · avis-acompte-4.pdf 2 850 € Dans 12 jours')
ECH_TVA = ('20 déc. TVA de novembre (CA3) Vers le 20/12/2027, à la date de votre espace professionnel · estimation préparée par le cabinet, '
           'télétransmise après votre accord %s Estimation' % NE(CA3_L))
SORTIES = 285000 + CA3_L * 100


def g_e104(p):
    q = rg('cp105', 'cp107', 'dt27', 'f111', 'QM139 a', 'QM199 a')
    p.fixe('Sorties connues sous 45 jours 13 863 €', 'Sorties connues sous 45 jours %s' % NE(SORTIES // 100), q, [],
           'acompte d’impôt sur les sociétés 2 850 € + TVA de novembre 17 018 €')
    p.fixe('TVA de novembre (estimation) 10 922,73 €', 'TVA de novembre (estimation) %s' % E(EST_L), q, [],
           'estimation de TvaDeLaPeriode avec les charges à valider, cas du cabinet lié (E10.1, E10.3)')
    p.fixe('15 déc. CFE 2027 (solde) Échéance notée par la société · avis-cfe-2027.pdf 2 940 € Notée', ECH_CAB, q, [],
           'les échéances de la société liée à Cabinet Exemple, celles de E10.5-impots-et-taxes-cabinet')
    p.fixe('20 déc. TVA de novembre (CA3) Vers le 20/12/2027, à la date de votre espace professionnel · estimation, déclarée par vous hors de PILIQI puis notée 10 922,73 € À noter',
           ECH_TVA, q, [], 'CA3 préparée par le cabinet lié (l. 111), comme E10.5-impots-et-taxes-cabinet')
    w = 'QM147 a, QM149 a (plan W, lot W6, repris par ce plan)'
    if 'sans-releve' in p.cible:
        p.ajout('sous le titre « Trésorerie », deux onglets : « Aujourd’hui » (ouvert) et « Semaines à venir » (N10.7-tresorerie-semaines-a-venir-sans-releve) (Z059 du plan W)', rg('cp106', w), [])
        p.ajout('sous « Fournisseurs à payer », la ligne « Restant à payer des achats validés, net de leurs avoirs fournisseur » (Z060 du plan W)', rg('cp105', w), [])
    else:
        p.ajout('sous le titre « Trésorerie », deux onglets : « Aujourd’hui » (ouvert, l’écran d’aujourd’hui) et « Semaines à venir » (N10.7) (Z057 du plan W)', rg('cp106', w), [])
        p.ajout('sous « Fournisseurs à payer 17 566,80 € », la ligne « Restant à payer des achats validés, net de leurs avoirs fournisseur » (Z058 du plan W)', rg('cp105', w), [])


# N10.7 : nouveaux écrans du plan W (lot W6), repris par ce plan (Z160 à Z169), départ images-module-1d/images-module-10-E10.4-tresorerie.html
DEP = 20177413                                                    # 198 490,13 + 3 284,00 (QM147 a)
SEM = [('du 29/11 au 05/12/2027', 231000, 421260), ('du 06/12 au 12/12/2027', 345000, 648000), ('du 13/12 au 19/12/2027', 198000, 391420 + 285000),
       ('du 20/12 au 26/12/2027', 0, CA3_L * 100), ('du 27/12/2027 au 02/01/2028', 195300, 296000)]
SOLDES = []
_s = DEP
for _, en, so in SEM:
    _s += en - so
    SOLDES.append(_s)
N107 = {
    'images-module-10/N10.7-tresorerie-semaines-a-venir-sans-releve.html': ('vide', 'S. Haddad · Propriétaire · SAS Mobile Express'),
    'images-module-10/N10.7-tresorerie-semaines-a-venir.html': ('rempli', 'S. Haddad · Propriétaire · SAS Mobile Express'),
    'images-module-10/N10.7-tresorerie-semaines-a-venir-refus-compte.html': ('refus', 'C. Lemoine · Administrateur d’une sélection (Paris 11e · Oberkampf, Montreuil · '
                                                                             'Croix-de-Chavaux) · SAS Mobile Express (donnees-fixes-des-images.md l. 57 ; '
                                                                             'isolation-espace-de-la-societe.md l. 51 : jamais la banque pour un administrateur d’une sélection)'),
}
N107_DEP = 'images-module-1d/images-module-10-E10.4-tresorerie.html'


def g_n107(p):
    etat = N107[p.cible][0]
    q = rg('cp106', 'f178', 'QM139 a', 'QM147 a')
    p.ajout('nouvel écran : onglet « Semaines à venir » de la « Trésorerie » de SAS Mobile Express ; état « %s » ; à 390 px : une carte par semaine (Z160, Z165 ou Z167 du plan W)' % etat, q, [])
    if etat == 'refus':
        p.ajout('en-tête de l’espace de la société de C. Lemoine : avatar « CL », « Administrateur d’une sélection » (donnees-fixes-des-images.md l. 57), page de refus de '
                'ecrans.md l. 71 (Z168 du plan W)', rg('ecrans.md l. 71', 'isolation-espace-de-la-societe.md l. 51'), [])
    p.ajout('l’onglet « Semaines à venir », que ce plan ajoute à la page de départ (E10.4), est ouvert (Z161 du plan W)', q, [])
    p.retire(['Banque', 'Caisses', 'Cartes en cours', 'Sorties connues sous 45 jours', 'À encaisser et à payer', 'Les échéances que PILIQI connaît'],
             'le contenu de l’onglet « Aujourd’hui » (Z162 du plan W)', q, [])
    if etat == 'vide':
        p.ajout('textes de cet état : « Semaines à venir » ; « Importez un relevé pour voir les semaines à venir. » ; « Importer un relevé » (Z163 du plan W)', q, [])
    elif etat == 'refus':
        p.ajout('textes de cet état : « Cette page n’est pas ouverte à votre compte. » (Z169 du plan W)', q, [])
    else:
        t = ['« Semaines à venir »', '« Départ %s »' % E(DEP)]
        for (lib, en, so), s in zip(SEM, SOLDES):
            t.append('« %s »' % lib)
            if en:
                t.append('« %s »' % E(en))
                if lib.startswith('du 29/11'):
                    t.append('« dont 1 353,20 € en retard »')
            t.append('« %s »' % E(so))
            if lib.startswith('du 29/11'):
                t.append('« dont 1 160,40 € en retard »')
            t.append('« %s »' % E(s))
        t += ['« du 21/02 au 27/02/2028 »', '« Aucun montant saisi à la main : seulement ce que PILIQI tient. »']
        p.ajout('textes de cet état (Z166 du plan W, chiffres de ce plan) : ' + ' ; '.join(t) + ' ; semaine 3 : achats 3 914,20 € et acompte d’impôt sur les '
                'sociétés 2 850,00 € ; semaine 4 : TVA de novembre %s, la CA3 préparée par le cabinet lié (E10.5-impots-et-taxes-cabinet)' % E(CA3_L * 100), q, [])


def g_banque(p):
    p.paire(r'01/11/2027 – 30/11/2027( CAMT\.053 86)', lambda m: '01/11/2027 – 02/12/2027' + m.group(1), rg('cp91', 'QM147 a', 'QM192 a'), [],
            'le relevé de novembre porte les opérations du 01/12 et du 02/12 que la liste montre, et son solde est celui « au dernier relevé, le 02/12/2027 »')
    if 'sans-cabinet' not in p.cible:
        p.paire(r'(PRLV DGFIP ?·? ?TVA octobre 2027 )− 7 805,00 €', lambda m: m.group(1) + '− 9 911,00 €', rg('dt24', 'dt28', 'f111', 'QM190 a'), [],
                'la CA3 d’octobre du cas du cabinet lié est de 9 911 € (« Déclarations de TVA 2027 ») ; 7 805 € est celle du cas sans cabinet lié, '
                'après le crédit de 2 106 € de septembre ; le solde du relevé ne change pas : l’écart va aux opérations non montrées du relevé')


def g_solde6411(p):
    p.paire(r'(6411 )170 553,73 €( au dernier relevé, le 02/12/2027)', lambda m: m.group(1) + '198 490,13 €' + m.group(2), rg('cp91', 'f178', 'np35', 'QM198 a'), [],
            'le même compte au même relevé du 02/12/2027 : 198 490,13 €, comme N10.5, E10.4 (198 490 €) et la l. 178 ; 170 553,73 € n’est écrit nulle part ailleurs')


DEC512 = [('VIR-00080 Règlement de Loyer Montreuil Croix-de-Chavaux de décembre Banque 1 ', '4 560,00', '3 480,00', 'loyer de Montreuil, 3 480,00 € par mois (F4.12), prélevé le 01/12 sur N10.5'),
          ('VIR-00081 Règlement de Loyer Vincennes Château de décembre Banque 1 ', '3 720,00', '3 960,00', 'loyer de Vincennes, 3 960,00 € par mois (F4.12)'),
          ('VIR-00082 Règlement de Assurance multirisque de décembre Banque 1 ', '760,00', '410,00', 'assurance, 410,00 € par mois sans TVA (F4.12, QM129 a)')]


def g_dec512(p):
    for lib, a, b, n in DEC512:
        p.paire(re.escape(lib) + re.escape(a + ' ' + a), lambda m, lib=lib, b=b: lib + b + ' ' + b, rg('f412', 'qm131'), [],
                'règlement de décembre égal à sa charge : ' + n + ' ; la date et le mode : QM196')


def note(p, t, regles):
    p.ch.append(dict(texte='Note · ' + t, regles=regles, erreurs=[]))


def g_f103t(p):
    q = rg('cp105', 'ct97', 'QM139 a', 'QM199 a')
    p.paire(r'(TVA de novembre \(estimation\) )11 242,73 €', lambda m: m.group(1) + '16 998,73 €', q, [],
            'estimation de TvaDeLaPeriode avec les charges à valider, celle de la page « Charges » (F4.12), cas du cabinet lié')
    p.paire(r'(télétransmise après votre accord )11 243 €', lambda m: m.group(1) + '17 018 €', q, [],
            'la CA3 de novembre que prépare le cabinet lié, comme E10.4 et E10.5-impots-et-taxes-cabinet')
    p.paire(r'(Sorties prévues sous 45 jours )25 743 €', lambda m: m.group(1) + '31 518 €', q, [], '8 710 + 2 850 + 2 940 + 17 018')
    note(p, 'bande de la page : « l’estimation de la page « Charges » est de 11 242,73 € » devient « … de 16 998,73 € », et « Proposé : 11 242,73 € dans la liste, '
            '11 243 € dans l’échéance et 25 743 € de sorties prévues (8 710 + 2 850 + 2 940 + 11 243) » devient « Proposé : 16 998,73 € dans la liste, 17 018 € dans '
            'l’échéance, la CA3 que prépare le cabinet lié (E10.5-impots-et-taxes-cabinet), et 31 518 € de sorties prévues (8 710 + 2 850 + 2 940 + 17 018) » ; '
            '« Aujourd’hui : 16 309,03 € … » reste', q)


BANDES = {'C10.3-tva-ca3-avoirs-en-b5-et-ligne-21.html': '« (83 697 € et 17 643 €) » devient « (112 077 € et 23 319 €) », et « la TVA à payer reste 11 342 € » devient « … reste 17 018 € »',
          'F10.1-tva-lignes-de-la-ca3-en-euros.html': '« (83 096,93 €, 16 619,37 €, 5 356,80 €) » devient « (111 476,93 €, 23 199,37 €, 6 180,80 €) » (A1, TVA due et TVA '
                                                      'déductible de la CA3 du cas lié, en centimes)',
          'F10.3-tva-estimation-unique.html': '« où l’estimation de novembre est de 11 242,73 € » devient « … de 16 998,73 € » ; « 16 309,03 € » et « 12 pièces » (ce '
                                              'qu’aujourd’hui la carte dit à tort) restent'}


def g_bandes(p):
    note(p, 'bande de la page : ' + BANDES[p.cible.split('/')[-1]] + ' (les montants qu’elle cite suivent les changements de l’écran)', rg('QM139 a'))


def g_index10(p):
    q = rg('np35', 'QM139 a')
    p.paire(r'\(83 697 € et 17 643 €\)', lambda m: '(112 077 € et 23 319 €)', q, [], 'C10.3 après ce plan')
    p.paire(r'(la TVA à payer reste )11 342 €', lambda m: m.group(1) + '17 018 €', q, [], 'C10.3 après ce plan')
    p.paire(r'\(83 096,93 €, 16 619,37 €, 5 356,80 €\)', lambda m: '(111 476,93 €, 23 199,37 €, 6 180,80 €)', q, [], 'la bande de F10.1 après ce plan')
    num(p, [('11 242,73', '16 998,73')], q, [], 'l’estimation de la page « Charges » (F4.12) après ce plan, dans les deux textes de F10.3')


def g_prorata(p):
    q = rg('loi261', 'qm129', 'QM195 a')
    m = re.search(r'Assurances Assurance Commerce Plus Pièce ACP-2027-11-ME TVA 68,00 € 62,56 € [\d,]+ € [+−] 0,68 €', p.S)
    p.retire([m.group(0)], 'l’assurance n’a pas de TVA (F4.12 : 410,00 €, TVA 0,00 €) : sa ligne ne se régularise pas au prorata', q, [])
    p.paire(r'Total des régularisations ([+−]) 3,29 €', lambda m: 'Total des régularisations %s 2,61 €' % m.group(1), q, [],
            'électricité 0,41 € et honoraires 2,20 € ; la ligne de la CA3 reste à 3 €')


def g_e62w(p):
    w = rg('QM150 a (plan W, lot W6, repris par ce plan)')
    if p.cible.endswith('E6.2-factures-lecture-seule.html'):
        p.ajout('bouton « Modèles répétés » à droite du titre « Factures », au-dessus du bandeau de la lecture seule ; il ouvre la liste des modèles, en consultation ; '
                'Montreuil n’a aucun modèle répété : la tuile « À émettre 2 », la liste et ses compteurs ne changent pas (Z071 du plan W)', w, [])
    else:
        p.ajout('bouton « Modèles répétés » à gauche de « Nouvelle facture » ; Montreuil n’a aucun modèle répété : la tuile « À émettre 2 », la liste et ses compteurs '
                'ne changent pas (Z056 du plan W)', w, [])


E62W = ['images-module-1d/images-module-06-E6.2-factures-nature-et-recherche.html', 'images-module-1d/images-module-06-E6.2-factures-liste-vide.html',
        'images-module-1d/images-module-06-E6.2-factures-puces-transforme-et-cheque-impaye.html', 'images-module-1d/images-module-06-E6.2-factures-lecture-seule.html']

GROUPES_TVA = [
    ('tva_l', g_tva_l, lambda p, S: 'CA3 mensuelle, préparée par le cabinet' in S and 'TVA de novembre 2027' in S and re.search(r'11 (?:262|342|642)', S) is not None),
    ('charges_l', g_charges_l, lambda p, S: 'Telle que votre tableau de bord la compte' in S and re.search(r'11 (?:262|342),57', S) is not None),
    ('tva_s', g_tva_s, lambda p, S: 'déclarée par vous sur impots.gouv.fr, puis notée ici' in S and '10 922,73' in S),
    ('e105', g_e105, lambda p, S: 'Les échéances que PILIQI tient' in S and ('10 922,73' in S or 'télétransmise après votre accord 11 342 €' in S)),
    ('e104', g_e104, lambda p, S: 'Sorties connues sous 45 jours 13 863' in S),
    ('banque', g_banque, lambda p, S: '01/11/2027 – 30/11/2027 CAMT.053 86' in S),
    ('solde6411', g_solde6411, lambda p, S: '6411 170 553,73 € au dernier relevé, le 02/12/2027' in S),
    ('dec512', g_dec512, lambda p, S: 'VIR-00080 Règlement de Loyer Montreuil Croix-de-Chavaux de décembre Banque 1 4 560,00' in S),
    ('f103t', g_f103t, lambda p, S: 'TVA de novembre (estimation) 11 242,73 €' in S and 'Sorties prévues sous 45 jours 25 743 €' in S),
    ('bandes', g_bandes, lambda p, S: p.split('/')[-1] in BANDES and p.startswith('images-module-10/')),
    ('index10', g_index10, lambda p, S: p == 'images-module-10/index.html'),
    ('prorata', g_prorata, lambda p, S: 'Pièce ACP-2027-11-ME TVA 68,00 €' in S),
    ('e62w', g_e62w, lambda p, S: p in E62W),
    ('n107', g_n107, lambda p, S: False),
]
TITRES_TVA = dict(tva_l='TVA de novembre, cas du cabinet lié', charges_l='TVA du mois des charges, cas du cabinet lié', tva_s='TVA de novembre, cas sans cabinet lié',
                  e105='impôts et taxes', e104='trésorerie au circuit du cabinet lié', banque='relevé de novembre et TVA d’octobre prélevée', prorata='prorata sans l’assurance', solde6411='solde du compte au relevé du 02/12/2027', dec512='règlements de décembre au 512', f103t='trésorerie (correction proposée F10.3)', bandes='bandes qui citent la TVA de novembre', index10='index du module 10',
                  e62w='bouton « Modèles répétés » (plan W)', n107='semaines à venir (plan W)')
