"""Met à jour ecrire_plan.py pour le plan de la TVA (QM138, QM139, QM190 à QM198) : questions, application, contradictions connues."""
import sys
P = sys.argv[1]
s = open(P, encoding='utf-8').read()


def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80])
    s = s.replace(a, b)


# ---- QM131
i = s.index("    'QM131': dict(titre=")
j = s.index("    'QM132': dict(titre=")
s = s[:i] + '''    'QM131': dict(titre='Grand livre 512 et balance : règlements des charges de novembre et de décembre',
                  option_a='Chaque règlement au 512 prend le montant de sa charge sur F4.12 : ligne 000429 (loyer de Montreuil de novembre) 4 560,00 € → 3 480,00 € ; 000430 '
                           '(Vincennes) 3 720,00 € → 3 960,00 € ; 000431 (assurance) 760,00 € → 410,00 € ; 000432 (honoraires) 1 320,00 € sans changement ; les règlements de '
                           'décembre du 03/12 (N11.2, N11.3, F16.8 : 000473 à 000475) de même, un loyer et une assurance valant chaque mois ceux de novembre (N10.5 prélève '
                           '3 480,00 € le 01/12 pour le loyer de Montreuil). Les soldes suivent ; sur N11.4, crédits de la période 140 445,34 € → 138 065,34 €, débits '
                           '128 473,86 € → 162 529,86 € (ventes de novembre au niveau d’octobre, QM139 a), solde au 03/12 184 192,23 € → 220 628,23 € D ; « Lignes 1 à 8 sur 53 » '
                           'reste (extrait, QM91 a). La balance N11.5 au 03/12 suit (401, 44566, 512, 613, 616, les comptes des ventes et les totaux des mouvements, '
                           'toujours équilibrée). Comparaison avec la banque : le relevé de novembre va jusqu’au 02/12 (QM192), le grand livre jusqu’au 03/12, après les '
                           'écritures du 03/12 ; aucune page ne montre les deux soldes à une même date, ni l’état de rapprochement du relevé du 02/12 (comptabilite.md l. 98) ; '
                           'F16.17 montre celui du 31/12, décembre après le 03/12 restant illustratif (QM123 a). Les dates et les modes des règlements et la liste des '
                           'opérations du relevé : QM196, non appliqués.',
                  option_b='Les pages de la comptabilité gardent 4 560,00 €, 3 720,00 € et 760,00 €, et F4.12 change ses charges.',
                  regles='F4.12 ; developpement.md l. 94 ; QM91 a ; comptabilite.md l. 98 ; donnees-fixes l. 149 ; N10.5, N11.2, N11.3, N11.4, N11.5, F16.8'),
''' + s[j:]

# ---- QM132 : niveau des ventes et 44585
rep("Les ventes de Paris 11e '\n                           'et de Vincennes suivent la TVA de novembre : ventes à 20 % des trois établissements 97 668,00 € TTC (16 278,00 € × 6, TVA 16 278,00 €) ; '",
    "Les ventes de Paris 11e '\n                           'et de Vincennes suivent le niveau d’octobre (QM139 a) : ventes à 20 % des trois établissements 131 724,00 € TTC (21 954,00 € × 6, TVA 21 954,00 €) ; '")
rep("hors FAC-PAR-2027-000303 (service, l. 175, « payée » sans date : le plan la met '\n                           'payée en novembre, hypothèse du plan)",
    "hors FAC-PAR-2027-000303 (service, l. 175, « payée » sans date : payée par '\n                           'virement le 10/11/2027, QM194)")
k1 = s.index("Écart vu, '\n                           'non corrigé : la balance N11.5")
k2 = s.index("'pourraient le porter ; rien ne le montre).',")
s = s[:k1] + "Le solde du '\n                           '44585 de la balance N11.5 (932,77 € C) : QM193.'," + s[k2 + len("'pourraient le porter ; rien ne le montre).',"):]
rep("option_b='Les pages de la TVA suivent les données d’avant (environ 38 133 € de TVA collectée) : une centaine de pages, la l. 178 et l’historique changent.',",
    "option_b='Les pages de la TVA suivent les données d’avant (environ 38 133 € de TVA collectée) : une centaine de pages, la l. 178 et l’historique changent.',")

# ---- QM135, QM136
i = s.index("    'QM135': dict(titre=")
j = s.index("    'QM136': dict(titre=")
s = s[:i] + '''    'QM135': dict(titre='Historique des CA3 de 2027 et TVA de novembre de la l. 178',
                  option_a='Question remplacée sur la réponse de la coordination : l’historique des CA3 de 2027 suit QM138 a (il ne change pas, et une ligne de données '
                           'précise la l. 112) ; la TVA de novembre, le niveau des ventes et la l. 178 suivent QM139 a.',
                  option_b='—',
                  regles='donnees-fixes l. 112, l. 178 ; QM138, QM139'),
''' + s[j:]
rep("option_a='Vu en recoupant la TVA de novembre, non appliqué (à faire par un plan de la TVA de SAS Mobile Express) : Montreuil vend en novembre, à 0 %, '",
    "option_a='Appliqué (décision de la coordination) : Montreuil vend en novembre, à 0 %, '")
rep("'intracommunautaires en F2 ; or les pages qui montrent les lignes de la CA3 de novembre (F10.1, F10.2, F10.3, F10.10, E7.9, les quatre E10.3 et '\n"
    "                           'leurs copies) n’ont ni E1 ni F2. Elles reçoivent E1 600 € et F2 600 € ; A1 (83 097 €) et la TVA ne changent pas.',",
    "'intracommunautaires en F2 ; or les pages qui montrent les lignes de la CA3 de novembre du cas du cabinet lié (F10.1, F10.2, F10.3, F10.10, E7.9, '\n"
    "                           'C10.3, les quatre E10.3 du cas lié et leurs copies) n’ont ni E1 ni F2. Elles reçoivent E1 600 € et F2 600 € ; A1 (111 477 € après QM139 a) '\n"
    "                           'et la TVA n’en changent pas.',")

# ---- nouvelles questions, après QM137
NOUV = '''    'QM138': dict(titre='CA3 de janvier à mars 2027 : ventes faites par l’ancienne caisse, hors de PILIQI',
                  option_a='L’historique « Déclarations de TVA 2027 » ne change pas (réponse de la coordination sur QM135). Jusqu’au 19/03/2027, les ventes de SAS Mobile Express '
                           'passaient par son ancienne caisse, hors de PILIQI ; la première vente dans PILIQI est du 20/03/2027 (l. 112, précisée par K22). Aucune règle ne dit '
                           'comment la page TVA montre une CA3 dont les ventes ne sont pas des documents de PILIQI (relus : declaration-de-tva.md l. 24, l. 27, l. 28, l. 52, '
                           'l. 57 ; charges-et-tva.md l. 98, l. 118 ; tva-exigible-et-regimes.md l. 30). Cas du cabinet lié (lien et tenue dans PILIQI depuis le 06/01/2027, '
                           'l. 111) : Cabinet Exemple prépare ces CA3 dans le dossier de son client (l. 27) depuis les écritures de ventes qu’il saisit et lettre dans la '
                           'comptabilité de la société (comptabilite.md l. 26 et l. 29 ; tva-exigible-et-regimes.md l. 30 : le lettrage du cabinet sert aux ventes faites hors '
                           'de PILIQI) ; elles se télétransmettent et PILIQI les copie (l. 28) : l’origine « Copiée du cabinet » reste, et une phrase grise sous le tableau dit '
                           'd’où viennent leurs montants. Cas sans cabinet lié : les CA3 sont notées (l. 52) ; une phrase grise de même. Les données du script n’ont aucune '
                           'vente avant le 20/03.',
                  option_b='Les CA3 de janvier à mars quittent l’historique, ou leur origine devient « Déposée hors de PILIQI » : l’historique change, contraire à la réponse de la '
                           'coordination.',
                  regles='declaration-de-tva.md l. 24, l. 27, l. 28, l. 52, l. 57 ; charges-et-tva.md l. 98, l. 118 ; tva-exigible-et-regimes.md l. 30 ; comptabilite.md l. 26 et '
                         'l. 29 ; donnees-fixes l. 111, l. 112'),
    'QM139': dict(titre='TVA de novembre 2027 : niveau des ventes et cas de la société que montre chaque groupe de pages',
                  option_a='Voie 2 (réponse de la coordination) : les ventes de novembre de Paris 11e et de Vincennes suivent le niveau d’octobre de l’historique (octobre : '
                           '112 196 € HT, 23 965 € collectés) : ventes à 20 % des trois établissements 131 724,00 € TTC, TVA 21 954,00 € (avant : 97 668,00 € et '
                           '16 278,00 €) ; Paris 11e ' + E(TN['paris']) + ' TTC (moyenne ' + E(NIV['paris'][0]) + ' par jour, octobre ' + E(NIV['paris'][1]) + ') ; Vincennes '
                           + E(TN['vincennes']) + ' (moyenne ' + E(NIV['vincennes'][0]) + ', octobre ' + E(NIV['vincennes'][1]) + ') ; Montreuil ' + E(TN['montreuil_20'])
                           + ' à 20 %, fixé (l. 112, l. 150) ; partage 70/30 entre Paris 11e et Vincennes gardé ; chaque jour fixé par une page reste et ne dépasse pas trois '
                           'fois la moyenne des autres jours de son établissement (o-verifications.txt). Trois groupes de pages montraient la TVA de novembre : '
                           '(1) cas du cabinet lié (l. 111 : SAS Mobile Express liée à Cabinet Exemple) — E10.3-tva-lignes-de-la-ca3, E10.3-copiee-du-cabinet, '
                           'E10.3-regularisation-et-retard, E10.3-ligne-19, C10.3, E10.5-impots-et-taxes-cabinet : 11 342 € (CA3 complète, A2, A3, B2, B4 et 17 compris, '
                           'déductible 6 180,80 €) ; (2) F10.1, F10.2, F10.3, F10.10, E7.9 et les pages des charges (F4.12, E4.12, F20.2, F20b.1 et celles de E10.1) : '
                           '11 262,57 €, le même cas (« CA3 mensuelle, préparée par le cabinet ») sans A2, A3, B2, B4, E1, F2 ni 17 et avec une déductible de 5 356,80 € '
                           '(achats 2 890,00 € et charges 2 466,80 €, sans l’acquisition dans l’Union ni les charges autoliquidées) : deux montants pour un même cas, '
                           'erreur corrigée, ces pages prennent la CA3 du cas lié ; (3) cas sans cabinet lié — E10.3-tva-sans-cabinet, E10.3-ecart-avec-la-note, '
                           'E10.3-societe-suspendue, les sept N10.1, E10.5-impots-et-taxes, E10.5-noter-une-echeance : estimation 10 922,73 €, la même TVA moins les '
                           '400,00 € de crédit reportés en ligne 22 (part de la demande de remboursement de septembre refusée en la forme) et les 19,84 € des charges à '
                           'valider ; ce cas a un autre passé (septembre en crédit de 3 906 €, 2 106 € reportés sur octobre, qui paie 7 805 €) : son écart est voulu. '
                           'Après : cas lié, due 23 199,37 €, déductible 6 180,80 €, à payer 17 018,57 €, CA3 17 018 € (lignes arrondies : 23 199 − 6 181, '
                           'declaration-de-tva.md l. 70), estimation avec les charges à valider 16 998,73 € (charges-et-tva.md l. 97) ; cas sans cabinet lié 16 618,57 €, '
                           'estimation 16 598,73 € (16 599 € au tableau). E10.4 (Trésorerie) passe au cas du cabinet lié, comme N10.7 et E10.5-impots-et-taxes-cabinet : '
                           'échéances de l’acompte d’impôt sur les sociétés n°4 (2 850 €, 15/12, remis par le cabinet) et de la TVA de novembre (17 018 €, vers le 20/12), '
                           'sorties sous 45 jours 19 868 € (comptabilite.md l. 105, l. 107) ; N10.7 : départ 201 774,13 €, soldes 199 871,53 ; 196 841,53 ; 192 057,33 ; '
                           '175 039,33 ; 174 032,33 € (K23, qui précise la l. 178 et reprend W3). Le grand livre 512 et la balance N11.5 suivent (QM131).',
                  option_b='Voie 1 : les ventes gardent le niveau de la TVA des pages (16 278,00 €) ; Paris 11e et Vincennes vendent en novembre environ le tiers de leur '
                           'octobre, et l’historique d’octobre ne tient plus avec novembre.',
                  regles='declaration-de-tva.md l. 24, l. 27, l. 52, l. 57, l. 63, l. 64, l. 66, l. 68 à 71 ; charges-et-tva.md l. 97 ; comptabilite.md l. 105, l. 106, '
                         'l. 107 ; donnees-fixes l. 111, l. 112, l. 150, l. 178 ; E10.3, F10.1, F4.12, E10.4, E10.5, N10.7, N11.4, N11.5'),
    'QM190': dict(titre='TVA d’octobre prélevée sur la banque (N10.5) : 7 805,00 € ou 9 911,00 €',
                  option_a='Six pages N10.5 du cas du cabinet lié (banque-comptes-et-operations, fichier-illisible, importer-un-releve, operations-ecartees, '
                           'partager-avec-mon-cabinet, releve-deja-importe) montrent « PRLV DGFIP TVA octobre 2027 − 7 805,00 € » ; 7 805 € est la CA3 d’octobre du cas '
                           'sans cabinet lié (après les 2 106 € de crédit de septembre) ; dans le cas lié, « Déclarations de TVA 2027 » montre octobre payé 9 911 € : le '
                           'prélèvement passe à − 9 911,00 € (télérèglement de la ligne 32, declaration-de-tva.md l. 49). N10.5-banque-sans-cabinet garde 7 805,00 €. Le '
                           'solde du relevé (198 490,13 €) ne change pas : les 2 106,00 € vont aux opérations du relevé que la liste ne montre pas (86 opérations, 8 montrées).',
                  option_b='Les pages N10.5 du cas lié gardent 7 805,00 € et l’historique du cas lié reçoit le crédit de septembre du cas sans cabinet (septembre et octobre changent).',
                  regles='declaration-de-tva.md l. 24, l. 28, l. 49 ; donnees-fixes l. 111 ; N10.5, E10.3'),
    'QM191': dict(titre='Historique : juillet et août à un euro près, et ventes d’août du cas sans cabinet lié',
                  option_a='Cas du cabinet lié : août 22 402 − 13 225 = 9 177 € (la page dit 9 176 €), juillet 24 487 − 14 259 = 10 228 € (10 227 €) : la TVA payée d’une '
                           'CA3 en euros est la ligne 28 = 16 − 23, sommes des lignes arrondies (declaration-de-tva.md l. 66, l. 68 à 71) : 9 177 € et 10 228 €. Cas sans '
                           'cabinet lié : août montre 104 782 € de ventes HT, le cas lié 104 708 € ; les ventes d’un mois viennent des documents de PILIQI, les mêmes dans les '
                           'deux cas (une CA3 notée ne porte pas de ventes, l. 52 ; la CA3 reprend les montants enregistrés, l. 57) : 104 782 → 104 708 €.',
                  option_b='La payée garde 9 176 € et 10 227 €, et la collectée ou la déductible change d’un euro ; le cas lié passe à 104 782 € de ventes en août.',
                  regles='declaration-de-tva.md l. 52, l. 57, l. 66, l. 68 à 71'),
    'QM192': dict(titre='Période du relevé de novembre : 01/11 – 30/11 ou 01/11 – 02/12',
                  option_a='Le relevé de novembre, importé le 02/12/2027, porte les opérations du 01/12 et du 02/12 que montrent les listes (01/12 : prélèvement du loyer de '
                           'Montreuil ; 02/12 : cartes du 30/11 sur N10.5, virement d’Opérateur Mobile Exemple sur N11.7), et le solde du compte est « au dernier relevé, le '
                           '02/12/2027 » : sa période passe à « 01/11/2027 – 02/12/2027 » sur N10.5, N11.7, F16.12, E23.7 et N23.10.',
                  option_b='La période reste au 30/11 : les opérations du 01/12 et du 02/12 et le solde du 02/12 vont à un autre relevé, absent de la liste des relevés importés.',
                  regles='comptabilite.md l. 91 ; N10.5, N11.7'),
    'QM193': dict(titre='Solde du 44585 « TVA d’une prestation en attente de son encaissement » (932,77 € C, balance N11.5)',
                  option_a='Le solde est la TVA de factures de services aux professionnels de Paris 11e et de Vincennes, émises en octobre 2027, non montrées, payables à '
                           '60 jours après leur émission et encore dues au 03/12/2027, sans retard : 5 596,62 € TTC, 4 663,85 € HT, 932,77 € de TVA ; leur TVA est exigible '
                           'à leur encaissement (tva-exigible-et-regimes.md l. 19), en décembre ; elles sont dans les 9 624,00 € « Clients professionnels à encaisser » de E10.4 '
                           'et dans les entrées des semaines 1 à 3 de N10.7 (6 386,80 € hors les 1 353,20 € en retard de FAC-MTR-2027-000391). Les factures de novembre de '
                           'Paris 11e et de Vincennes restent des biens (QM132 a), FAC-PAR-2027-000303 payée en novembre (QM194). Ligne de données K25 ; aucune page ne change. '
                           'Délai de 60 jours : Code de commerce, art. L441-10 (non relu sur Légifrance dans cette étude).',
                  option_b='Le 44585 passe à 0 € : ses 932,77 € vont à la TVA collectée (44571120) d’un mois déjà déclaré, et la balance N11.5 et une CA3 changent.',
                  regles='tva-exigible-et-regimes.md l. 19, l. 23 ; donnees-fixes l. 178 (précisée par K23) ; N11.5, E10.4, N10.7'),
    'QM194': dict(titre='Paiement de FAC-PAR-2027-000303 (l. 175 : « payée », sans date ni mode)',
                  option_a='FAC-PAR-2027-000303 (03/11/2027, SAS Nettoyage Pro Est, entretien de la flotte du 03/11 au 02/12, 94,80 € TTC, 15,80 € de TVA) est payée par '
                           'virement le 10/11/2027 : service, sa TVA est de novembre, au mois de son encaissement (tva-exigible-et-regimes.md l. 19), comptée dans la TVA de '
                           'novembre (QM139 a) ; aucune image ne montre son paiement (l. 175) ; ligne de données K26. Si le changement Z187 du plan W montre son état : '
                           '« Payée », « 10/11/2027 · Virement ».',
                  option_b='Payée le 03/11 au comptoir de Paris 11e, par carte, dans le Z du 03/11.',
                  regles='donnees-fixes l. 175 ; tva-exigible-et-regimes.md l. 19, l. 23'),
    'QM195': dict(titre='Régularisation du prorata (N10.3) : ligne de l’assurance',
                  option_a='N10.3-prorata-regularisation-en-baisse et N10.3-prorata-definitif-a-confirmer régularisent une ligne « Assurances … TVA 68,00 € » ; l’assurance '
                           'n’a pas de TVA (CGI, art. 261 C, 2° ; BOFiP BOI-TVA-CHAMP-30-10-70 ; QM129 a ; F4.12 : 410,00 €, TVA 0,00 €) : la ligne part, le total des '
                           'régularisations passe de ± 3,29 € à ± 2,61 € (électricité 0,41 €, honoraires 2,20 €), la ligne de la CA3 reste à 3 €.',
                  option_b='L’assurance garde 68,00 € de TVA : contraire à la loi et à F4.12.',
                  regles='CGI art. 261 C, 2° ; BOFiP BOI-TVA-CHAMP-30-10-70 ; QM129 a ; F4.12, N10.3'),
    'QM196': dict(titre='Dates et modes des règlements au 512 ; liste des opérations du relevé de novembre',
                  option_a='Non appliqué (question à l’éditeur). Le 512 (N11.4) règle le 04/11 par virement le loyer de Montreuil de novembre, l’assurance et les honoraires ; '
                           'N10.5 prélève le loyer de Montreuil le 1er du mois (01/12 : 3 480,00 €) et l’assurance le 15 (15/11 : 410,00 €) ; FAC-CAB-2027-000293 (honoraires '
                           'de novembre, 1 320,00 €) est du 18/11 (l. 120), après son « règlement » du 04/11 ; les règlements de décembre (000472 à 000476, 03/12, par virement) '
                           'règlent un loyer de Montreuil prélevé le 01/12, une assurance et des honoraires pas encore dus. Les listes du même relevé diffèrent : « CB Station '
                           'du Port − 21,00 € » le 30/11 sur N10.5, le 24/11 sur N11.7 ; N11.7 n’a pas le prélèvement du 01/12 de N10.5 (8 et 7 lignes montrées sur 86, sans '
                           'pagination). N11.2 montre « Mois : Novembre 2027 » au-dessus d’écritures du 03/12. X9.1 (exemples du module 09) montre le loyer de décembre de '
                           'Montreuil à 2 160,00 €, prélevé le 05/12, dans un mois à une seule charge. Option a : un plan à part de la banque de SAS Mobile Express écrit en '
                           'entier le relevé de novembre (86 opérations, du 01/11 au 02/12, prélèvements du loyer le 1er et de l’assurance le 15 comme N10.5, honoraires du '
                           'cabinet prélevés le 25 du mois suivant comme ceux de SAS Atelier Morel, l. 120) et le grand livre 512 de la période (53 lignes), dans une ligne de '
                           'données ; N11.4, N11.2, N11.3, F16.8, N10.5, N11.7 et X9.1 en prennent leurs extraits. Pas fait ici : déplacer 000431 et 000432 fait quitter '
                           'l’extrait « Lignes 1 à 8 sur 53 » à deux lignes, et aucune page ni donnée ne dit lesquelles viennent à leur place ; aucune ligne n’est inventée.',
                  option_b='Les dates et les modes du 512 restent ; N10.5 et N11.7 changent les leurs (loyer et assurance par virement le 04/11).',
                  regles='comptabilite.md l. 26 et l. 29, l. 91, l. 98 ; donnees-fixes l. 120 ; QM91 a ; N10.5, N11.2, N11.3, N11.4, N11.7, F16.8, X9.1'),
    'QM197': dict(titre='TVA déductible de novembre (6 180,80 €) et TVA à payer (17 018 €)',
                  option_a='Au niveau d’octobre, la TVA à payer de novembre (17 018 €) dépasse celle de chaque mois de l’historique (de 8 075 € en février à 12 067 € en '
                           'septembre) : la collectée est au niveau d’octobre (23 199 € contre 23 965 €), mais la déductible de novembre (6 181 €) est environ la moitié de '
                           'celle des autres mois (11 613 € à 15 188 €) : au 03/12, TvaDeLaPeriode ne compte que les pièces validées de novembre (9 des 15 charges montrées, '
                           'l. 149, et les achats validés) ; la CA3 se prépare vers le 20/12, quand les pièces de novembre seront validées. Le plan garde la déductible du '
                           '03/12 (declaration-de-tva.md l. 57 : la CA3 reprend les montants enregistrés) et nomme l’écart ; à confirmer par l’éditeur.',
                  option_b='Les achats et les charges de novembre montent au niveau d’octobre (déductible d’environ 14 000 €) : F4.12, E10.1, les pages des achats, la '
                           'balance et la CA3 changent.',
                  regles='declaration-de-tva.md l. 57 ; charges-et-tva.md l. 97 ; donnees-fixes l. 149 ; F4.12, E10.3'),
    'QM198': dict(titre='Solde du compte •••• 6411 au relevé du 02/12/2027 : 170 553,73 € ou 198 490,13 €',
                  option_a='N11.7 (six pages, et les copies de N11.7-banque-lecture-seule), F16.12, E23.7 (quatre pages à part) et N23.10 montrent 170 553,73 € « au dernier '
                           'relevé, le 02/12/2027 » ; N10.5, E10.4 (198 490 €), la l. 178 et W3 donnent 198 490,13 € pour le même compte au même relevé : '
                           '170 553,73 € → 198 490,13 €.',
                  option_b='N10.5, E10.4, la l. 178 et N10.7 passent à 170 553,73 € (départ de N10.7 173 837,73 €).',
                  regles='comptabilite.md l. 91 ; donnees-fixes l. 178 ; nouveau-piliqi.md l. 35 ; N10.5, E10.4'),
}
'''
k = s.index("\n}\n\n# ------------------------------------------------------------------ erreurs des contrôles")
s = s[:k] + "\n" + NOUV.rstrip('\n').rstrip('}').rstrip('\n') + "\n}" + s[k + 2:]

# ---- application
rep("""application={'QM135': 'option a non appliquée : question à l’éditeur', 'QM136': 'option a non appliquée : question à l’éditeur',
                                                  'QM131': 'option a appliquée pour les montants ; dates, modes et loyers de décembre non appliqués'}.get(""",
    """application={'QM135': 'remplacée par QM138 et QM139 (réponse de la coordination)',
                                                  'QM136': 'option a appliquée (décision de la coordination)',
                                                  'QM138': 'option a appliquée (réponse de la coordination ; aucune règle ne tranche : à confirmer par l’éditeur)',
                                                  'QM139': 'option a appliquée (réponse de la coordination : voie 2)',
                                                  'QM131': 'option a appliquée pour les montants de novembre et de décembre ; dates, modes et liste du relevé : QM196',
                                                  'QM193': 'option a appliquée par une ligne de données (K25) ; aucune page ne change',
                                                  'QM194': 'option a appliquée par une ligne de données (K26) ; aucune page ne change',
                                                  'QM196': 'option a non appliquée : question à l’éditeur (il faut le relevé et le grand livre de novembre en entier)',
                                                  'QM197': 'option a appliquée (la déductible du 03/12 reste) ; à confirmer par l’éditeur'}.get(""")

# ---- contradictions connues
i = s.index("CONNUES = [")
j = s.index("for pg, rs in CONNUES:")
s = s[:i] + '''CONNUES = [  # contradictions vues, qu'aucun contrôle n'attrape, chacune avec sa question
    ('images-module-11/N11.4-grand-livre-administrateur.html', 'QM196 (non appliqué) : loyer de Montreuil, assurance et honoraires réglés le 04/11 par virement ; N10.5 prélève '
     'l’assurance le 15/11 et le loyer de Montreuil le 1er ; FAC-CAB-2027-000293 est du 18/11'),
    ('images-module-11/N11.2-ecritures.html', 'QM196 (non appliqué) : règlements de décembre du 03/12 par virement (loyer de Montreuil prélevé le 01/12 sur N10.5, assurance '
     'et honoraires pas encore dus), et de même N11.3, F16.8 et leurs copies ; « Mois : Novembre 2027 » au-dessus d’écritures du 03/12'),
    ('images-module-11/N11.7-banque-operations-a-affecter.html', 'QM196 (non appliqué) : « CB Station du Port − 21,00 € » le 24/11, le 30/11 sur N10.5 ; pas le prélèvement '
     'du 01/12 de N10.5 (même relevé, deux listes) ; de même les autres N11.7, F16.12, E23.7 et N23.10'),
    ('images-module-09-exemples/X9.1-charge-loyer.html', 'QM196 (non appliqué) : loyer de décembre de Montreuil 2 160,00 €, prélevé le 05/12 (F4.12 : 3 480,00 € par mois ; '
     'N10.5 : prélevé le 01/12) ; de même X9.1-facture-recue-loyer'),
    ('images-module-16/N16.2-saisie-ecriture-desequilibree.html', 'laissé : saisie en cours d’une écriture déséquilibrée, l’assurance de décembre tapée à 760,00 € '
     '(410,00 € sur F4.12) ; l’écran montre le refus d’une saisie, pas une écriture enregistrée'),
    ('images-module-16/F16.17', 'laissé (QM123 a) : état de rapprochement au 31/12/2027, décembre après le 03/12 à 09:08 restant illustratif ; aucune page ne montre celui '
     'du relevé du 02/12'),
]
''' + s[j:]
open(P, 'w', encoding='utf-8').write(s)
print('ok')
