import sys
P = sys.argv[1]
s = open(P, encoding='utf-8').read()


def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90])
    s = s.replace(a, b)


# QM197
i = s.index("                  option_a='Au niveau d’octobre, la TVA à payer de novembre (17 018 €)")
j = s.index("                  option_b='Les achats et les charges de novembre montent au niveau d’octobre")
s = s[:i] + '''                  option_a='Au niveau d’octobre, la TVA à payer de novembre (17 018 €) dépasse celle de chaque mois de l’historique (de 8 075 € en février à 12 067 € en '
                           'septembre) : la collectée est au niveau d’octobre (23 199 € contre 23 965 €), mais la déductible de novembre (6 181 € : achats de marchandises '
                           '3 394,00 € et charges 2 786,80 €, celles que montrent F4.12, E10.1 et les achats validés au 03/12) est environ la moitié de celle des autres mois '
                           '(11 613 € à 15 188 €). Le plan garde la déductible des pièces montrées (l. 149 fixe les charges de novembre ; declaration-de-tva.md l. 57 : la '
                           'CA3 reprend les montants enregistrés) et nomme l’écart ; d’autres achats de novembre, validés avant la CA3 vers le 20/12, le combleraient. '
                           'À confirmer par l’éditeur.',
''' + s[j:]
rep("'QM197': 'option a appliquée (la déductible du 03/12 reste) ; à confirmer par l’éditeur'}",
    "'QM197': 'option a appliquée (la déductible des pièces montrées reste) ; à confirmer par l’éditeur'}")

# K18, K19
rep("""    ('K18', 'Grand livre 512 de novembre (QM131 a) : règlements égaux aux charges de F4.12 (loyers de Montreuil 3 480,00 € et de Vincennes 3 960,00 €, assurance 410,00 €, '
            'honoraires 1 320,00 €) ; période du 01/11 au 03/12/2027 : débits 128 473,86 €, crédits 139 255,34 €, solde 185 382,23 € D au 03/12, le même que la balance au 03/12.'),""",
    """    ('K18', 'Grand livre 512 (QM131 a, QM139 a) : règlements de novembre et de décembre (03/12) égaux aux charges de F4.12 (loyers de Montreuil 3 480,00 € et de '
            'Vincennes 3 960,00 €, assurance 410,00 €, honoraires 1 320,00 €) ; période du 01/11 au 03/12/2027 : débits 162 529,86 €, crédits 138 065,34 €, solde '
            '220 628,23 € D au 03/12, le même que la balance au 03/12 (512 : 1 624 816,10 € au débit, 1 462 515,68 € au crédit depuis l’ouverture) ; dates et modes des '
            'règlements : QM196.'),""")
rep("""avant sa vente (prix d’achat 2 920,00 € en tout ; numéros d’ordre à la suite de ceux de Vincennes, non montrés) : %s ; ventes à 20 %% des trois '
            'établissements 97 668,00 € TTC, soit la TVA de novembre de F10.1 ; factures de Paris 11e et de Vincennes de novembre : des biens, hors '
            'FAC-PAR-2027-000303 (service payé en novembre, hypothèse du plan) ;""",
    """avant sa vente (prix d’achat 2 920,00 € en tout ; numéros d’ordre à la suite de ceux de Vincennes, non montrés) : %s ; ventes à 20 %% des trois '
            'établissements au niveau d’octobre (QM139 a) : 131 724,00 € TTC, TVA 21 954,00 € ; factures de Paris 11e et de Vincennes de novembre : des biens, hors '
            'FAC-PAR-2027-000303 (service payé par virement le 10/11, K26) ;""")
rep("""    ('K21', 'FAC-PAR-2027-000321 (2 123,50 €, du 23/11/2027) est payée par virement le 25/11/2027, pas en espèces (précise la l. 126, QM137 a ; '
            'paiements-et-avoirs.md l. 26).'),
]""",
    """    ('K21', 'FAC-PAR-2027-000321 (2 123,50 €, du 23/11/2027) est payée par virement le 25/11/2027, pas en espèces (précise la l. 126, QM137 a ; '
            'paiements-et-avoirs.md l. 26).'),
    ('K22', 'Ventes de SAS Mobile Express avant PILIQI (précise la l. 112, QM138 a) : du 01/01 au 19/03/2027, ses trois établissements vendaient par l’ancienne caisse '
            'de la société, hors de PILIQI ; la première vente dans PILIQI est du 20/03/2027. Cabinet Exemple a saisi et lettré ces ventes dans la comptabilité de la '
            'société et préparé dans PILIQI les CA3 de janvier, février et mars 2027 (« Copiée du cabinet » ; celle de mars compte aussi les ventes faites dans PILIQI '
            'du 20 au 31/03).'),
    ('K23', 'Trésorerie à venir de SAS Mobile Express, vue par S. Haddad le 03/12/2027 (précise la l. 178 et reprend W3 du plan W, QM147 a ; QM139 a) : cas du '
            'cabinet lié (l. 111), comme E10.4 et E10.5-impots-et-taxes-cabinet ; départ 201 774,13 € (banque 198 490,13 € au relevé du 02/12/2027, que E10.4 '
            'arrondit à 198 490 € ; caisses 3 284,00 €) ; entrées et achats de la l. 178 ; échéances : acompte d’impôt sur les sociétés n°4 le 15/12, 2 850,00 € '
            '(semaine 3), remis par le cabinet lié, et TVA de novembre vers le 20/12, 17 018,00 €, la CA3 préparée par le cabinet (semaine 4) ; aucune CFE notée '
            'dans ce cas ; sorties connues sous 45 jours de E10.4 : 19 868 € ; soldes en fin de semaine : 199 871,53 € ; 196 841,53 € ; 192 057,33 € ; '
            '175 039,33 € ; 174 032,33 €, puis le même jusqu’à la semaine 13, du 21 au 27/02/2028. La l. 178 dit 198 490,00 €, 201 774,00 €, la CFE de 2 940,00 € '
            'et la TVA de 10 922,73 € : ce sont ceux du cas sans cabinet lié, que N10.7 ne montre pas.'),
    ('K24', 'Relevé de novembre de SAS Mobile Express (QM190 a, QM192 a, QM198 a) : du 01/11 au 02/12/2027, CAMT.053, 86 opérations, importé le 02/12/2027 par '
            'S. Haddad ; solde du compte 198 490,13 € au 02/12/2027 ; la TVA d’octobre y est prélevée le 22/11/2027 : 9 911,00 € dans le cas du cabinet lié '
            '(télérèglement de la CA3 déposée), 7 805,00 € dans le cas sans cabinet lié.'),
    ('K25', 'Solde du 44585 au 03/12/2027 (QM193 a) : 932,77 € de TVA de factures de services aux professionnels de Paris 11e et de Vincennes, émises en octobre 2027, '
            'non montrées, payables à 60 jours, encore dues et pas en retard au 03/12 : 5 596,62 € TTC, 4 663,85 € HT ; comptées dans les 9 624,00 € « Clients '
            'professionnels à encaisser » de E10.4 et dans les entrées des semaines 1 à 3 de N10.7 ; leur TVA est de décembre, au mois de leur encaissement.'),
    ('K26', 'FAC-PAR-2027-000303 (03/11/2027, SAS Nettoyage Pro Est, 94,80 € TTC) est payée par virement le 10/11/2027 (précise la l. 175, QM194 a) ; sa TVA '
            '(15,80 €) est de novembre.'),
]""")
rep("'les l. 112, 124, 125, 131, 138, 145, 149, 150 et 178. Chiffres : donnees-caisses.json (scripts/generer_caisses.py).\\n\\n')",
    "'les l. 112, 124, 125, 126, 131, 138, 145, 149, 150, 175 et 178. Chiffres : donnees-caisses.json (scripts/generer_caisses.py).\\n\\n')")

# plan.md
rep("""    w('- Grands livres : le 411 et le 707 sont refaits en entier ; au 512, les quatre règlements de novembre et les totaux de la période suivent F4.12, et la balance N11.5 '
      'suit (QM131) ; la période du grand livre finit le 03/12 : son solde ne se compare pas au relevé du 30/11 (198 490,13 €). Dates et modes de paiement au 512, '
      'loyers de décembre : QM131, non appliqués (aucune ligne inventée).\\n')""",
    """    w('- Grands livres : le 411 et le 707 sont refaits en entier ; au 512, les règlements de novembre et de décembre et les totaux de la période suivent F4.12, les '
      'ventes de novembre suivent le niveau d’octobre, et la balance N11.5 suit (QM131, QM139) ; le grand livre va jusqu’au 03/12, le relevé jusqu’au 02/12 (QM192, '
      '198 490,13 €) : aucune page ne montre les deux soldes à une même date, ni l’état de rapprochement du relevé du 02/12 ; F16.17 (rapprochement au 31/12) reste '
      'illustratif (QM123 a). Dates et modes des règlements au 512 et liste des opérations du relevé : QM196, non appliqués (aucune ligne inventée).\\n')""")
rep("""    w('- Questions : QM115 à QM%d, option a appliquée (décision de Claude, option recommandée), sauf QM135 et QM136 (questions seules) et, dans QM131, les dates et modes '
      'de paiement et les loyers de décembre ; `questions.txt`.\\n' % (114 + len(Q)))""",
    """    nq = sum(1 for k in Q if 115 <= int(k[2:]) <= 139), sum(1 for k in Q if int(k[2:]) >= 190)
    w('- Questions : QM115 à QM139 et QM190 à QM198 (%d et %d), option a appliquée (décision de Claude, option recommandée ; QM136, QM138 et QM139 : réponse de la '
      'coordination), sauf QM196 (question seule) ; QM135 remplacée par QM138 et QM139 ; QM193 et QM194 par des lignes de données seules ; `questions.txt`.\\n' % nq)""")
i = s.index("    w('- Non tranché (question écrite, option a non appliquée) :")
j = s.index("    w('- Dérogation à une valeur fixée :")
s = s[:i] + """    w('- Non tranché (question écrite, option a non appliquée) : dates et modes des règlements au 512, liste des opérations du relevé de novembre, X9.1 (QM196). '
      'Appliqué, à confirmer par l’éditeur : CA3 de janvier à mars (QM138 : aucune règle ne tranche) ; déductible de novembre (QM197) ; solde du 44585 tenu par une '
      'ligne de données seule (QM193). TVA de novembre (QM139) : trois groupes de pages, deux pour le cas du cabinet lié (11 342 € et 11 262,57 €, erreur, réunis à '
      '17 018 €) et un pour le cas sans cabinet lié (écart voulu : 400,00 € de crédit en ligne 22). Autres : l’avoir d’annulation de TK-MTR-2027-008192 '
      '(AV-MTR-2027-000042) et décembre après le 03/12 à 09:08, laissés en état illustratif (QM123 a) ; les ventes du dimanche 28/11 à Vincennes et à Paris 11e (QM130 a) ; '
      'le détail des acomptes dans les fiches CLM et CLE (non montré par N6.5, non ajouté) ; les virements des factures aux professionnels hors des relevés de vendeur '
      '(QM117 a, l. 18 se tait).\\n')
""" + s[j:]
rep("""'services encaissés le 02/12 561,60 € → 297,90 € (QM133) ; F9.3 et E9.2-…-marge : journée du 01/12 (QM134) ; 512 : 4 560,00 → 3 480,00 €, 3 720,00 → 3 960,00 €, '
      '760,00 → 410,00 €, solde 184 192,23 → 185 382,23 € D (QM131) ; F6.3 : 119 982 € HT → ventes des données (QM132) ; '
      'charges ajoutées prises de F4.12 (QM121).\\n\\n'""",
    """'services encaissés le 02/12 561,60 € → 297,90 € (QM133) ; F9.3 et E9.2-…-marge : journée du 01/12 (QM134) ; 512 : 4 560,00 → 3 480,00 €, 3 720,00 → 3 960,00 €, '
      '760,00 → 410,00 €, en novembre et en décembre, solde 184 192,23 → 220 628,23 € D (QM131, QM139) ; F6.3 : 119 982 € HT → ventes des données (QM132) ; '
      'charges ajoutées prises de F4.12 (QM121) ; TVA de novembre : 11 342 €, 11 262,57 € → 17 018 € (cas lié), 10 922,73 € → 16 598,73 € (cas sans cabinet lié) '
      '(QM139) ; E10.4 et N10.7 au cas lié (QM139, K23) ; TVA d’octobre prélevée 7 805,00 → 9 911,00 € (QM190) ; solde du compte 170 553,73 → 198 490,13 € (QM198).\\n\\n'""")
open(P, 'w', encoding='utf-8').write(s)
print('ok')
