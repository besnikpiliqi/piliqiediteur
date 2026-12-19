import sys
P = sys.argv[1]
s = open(P, encoding='utf-8').read()


def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90])
    s = s.replace(a, b)


# QM139 : F10.3-tresorerie, bandes, index
rep("'sorties sous 45 jours 19 868 € (comptabilite.md l. 105, l. 107) ; N10.7 :",
    "'sorties sous 45 jours 19 868 € (comptabilite.md l. 105, l. 107) ; F10.3-tresorerie-estimation-unique (Trésorerie, correction proposée, cas lié) de même : '\n"
    "                           'liste 16 998,73 €, échéance 17 018 €, sorties 31 518 € (QM199) ; les bandes de C10.3, F10.1, F10.3 et l’index du module 10 citent les nouveaux '\n"
    "                           'montants ; N10.7 :")
# QM196 : écart du 512 et de la banque
rep("'l’extrait « Lignes 1 à 8 sur 53 » à deux lignes, et aucune page ni donnée ne dit lesquelles viennent à leur place ; aucune ligne n’est inventée.',",
    "'l’extrait « Lignes 1 à 8 sur 53 » à deux lignes, et aucune page ni donnée ne dit lesquelles viennent à leur place ; aucune ligne n’est inventée. '\n"
    "                           'Écart du 512 et de la banque, dans les données (aucune page ne montre l’état de rapprochement du 02/12) : le solde du 512 au 03/12, plus les '\n"
    "                           'règlements du 03/12 pas encore passés en banque (Paris 11e, Vincennes, assurance, honoraires), plus les deux opérations du relevé pas encore au 512 '\n"
    "                           '(cartes du 30/11, 4 320,50 € ; virement d’Opérateur Mobile Exemple, 4 353,20 €), donne 202 625,93 € avant ce plan et 240 031,93 € après, contre '\n"
    "                           '198 490,13 € au relevé : l’écart passe de 4 135,80 € à 41 541,80 €, dont 34 056,00 € des dépôts des ventes de novembre au niveau d’octobre '\n"
    "                           '(QM139 a) et 3 350,00 € des règlements refaits (QM131 a). Le plan de la banque le résout : soit le solde du relevé (l. 178, N10.5, N11.7, E10.4, '\n"
    "                           'N10.7) monte, soit le 512 de novembre (ouverture 196 163,71 € sur N11.4, mouvements, balance N11.5) baisse ; à l’éditeur de choisir.',")
rep("regles='comptabilite.md l. 26 et l. 29, l. 91, l. 98 ; donnees-fixes l. 120 ; QM91 a ; N10.5, N11.2, N11.3, N11.4, N11.7, F16.8, X9.1'),",
    "regles='comptabilite.md l. 26 et l. 29, l. 91, l. 98 ; donnees-fixes l. 120, l. 178 ; QM91 a ; N10.5, N11.2, N11.3, N11.4, N11.5, N11.7, F16.8, X9.1'),\n"
    "    'QM199': dict(titre='Échéance de la CA3 de novembre dans « Trésorerie » : la CA3 du cabinet (17 018 €) ou l’estimation arrondie (16 999 €)',\n"
    "                  option_a='Dans le cas du cabinet lié, l’échéance « TVA de novembre (CA3) » montre la CA3 que prépare le cabinet, 17 018 € (lignes arrondies des pièces '\n"
    "                           'validées), sur E10.4, E10.5-impots-et-taxes-cabinet (qui montrait déjà la CA3 : 11 342 €), N10.7 (semaine 4) et F10.3-tresorerie-estimation-unique ; '\n"
    "                           'la ligne « TVA de novembre (estimation) » de la Trésorerie montre l’estimation de TvaDeLaPeriode avec les charges à valider, 16 998,73 € '\n"
    "                           '(comptabilite.md l. 105 ; charges-et-tva.md l. 97). La bande de F10.3 proposait l’estimation arrondie dans l’échéance (11 243 €) : elle suit '\n"
    "                           '(17 018 €), pour qu’une même échéance ait un seul montant sur toutes les pages.',\n"
    "                  option_b='L’échéance montre l’estimation arrondie, 16 999 €, comme le proposait la bande de F10.3, sur les quatre pages (E10.5-impots-et-taxes-cabinet '\n"
    "                           'compris) ; sorties de E10.4 19 849 € ; N10.7 semaine 4 16 998,73 €, soldes 175 058,60 € puis 174 051,60 €.',\n"
    "                  regles='comptabilite.md l. 105, l. 106, l. 107 ; charges-et-tva.md l. 97 ; declaration-de-tva.md l. 27, l. 70 ; E10.4, E10.5, N10.7, F10.3'),")
rep("    nq = sum(1 for k in Q if 115 <= int(k[2:]) <= 139), sum(1 for k in Q if int(k[2:]) >= 190)\n    w('- Questions : QM115 à QM139 et QM190 à QM198 (%d et %d)",
    "    nq = sum(1 for k in Q if 115 <= int(k[2:]) <= 139), sum(1 for k in Q if int(k[2:]) >= 190)\n    w('- Questions : QM115 à QM139 et QM190 à QM199 (%d et %d)")
rep("TVA d’octobre prélevée 7 805,00 → 9 911,00 € (QM190) ; solde du compte 170 553,73 → 198 490,13 € (QM198).\\n\\n'",
    "TVA d’octobre prélevée 7 805,00 → 9 911,00 € (QM190) ; solde du compte 170 553,73 → 198 490,13 € (QM198) ; F10.3-tresorerie : 11 242,73 → '\n"
    "      '16 998,73 €, 11 243 → 17 018 €, 25 743 → 31 518 € (QM139, QM199).\\n\\n'")
rep("    w('- Non tranché (question écrite, option a non appliquée) : dates et modes des règlements au 512, liste des opérations du relevé de novembre, X9.1 (QM196). '",
    "    w('- Non tranché (question écrite, option a non appliquée) : dates et modes des règlements au 512, liste des opérations du relevé de novembre, X9.1, écart '\n"
    "      'du 512 et de la banque au 02/12 (41 541,80 € dans les données, 4 135,80 € avant ce plan ; aucune page ne le montre) (QM196). '")
open(P, 'w', encoding='utf-8').write(s)
print('ok')
