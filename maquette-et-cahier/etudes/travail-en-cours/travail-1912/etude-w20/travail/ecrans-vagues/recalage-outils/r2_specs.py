"""Recalage a38cd995 : specs_vague_b.py (textes de la commission de commission-paiement-en-ligne.md l. 28, montants, lien résilié)."""
import sys
F = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/ecrans-vagues/vague-b-outils/specs_vague_b.py'
s = open(F, encoding='utf-8').read()


def rep(a, b, compte=1):
    global s
    if s.count(a) != compte:
        sys.exit('introuvable ou multiple (%d) : %r' % (s.count(a), a[:90]))
    s = s.replace(a, b)


rep('"""Ce que chaque famille de pages de la vague B change (règles 348f0bf0)', '"""Ce que chaque famille de pages de la vague B change (règles a38cd995)')
rep('BULLE = "Chaque paiement réussi par un lien : 0,20 € HT pour PILIQI, en plus des frais de Stripe."',
    'BULLE = "Chaque paiement réussi par un lien : 0,22 € TTC pour PILIQI, en plus des frais de Stripe."')
rep('''CASE = ("J'accepte que Stripe retienne pour PILIQI, sur chaque paiement réussi par un lien, 0,20 € HT, "
        "plus la TVA du territoire de chaque établissement, en plus de ses propres frais.")''',
    '''CASE = "J'accepte que Stripe retienne pour PILIQI, sur chaque paiement réussi par un lien, 0,22 € TTC, en plus de ses propres frais."''')
rep('PEL_METROPOLE = "Chaque paiement réussi : 0,24 € retenus par Stripe pour PILIQI (0,20 € HT et TVA), en plus des frais de Stripe."',
    'PEL_METROPOLE = "Chaque paiement réussi : 0,22 € TTC retenus par Stripe pour PILIQI, en plus des frais de Stripe."')
rep('PEL_SANS_TVA = "Chaque paiement réussi : 0,20 € HT retenus par Stripe pour PILIQI, sans TVA, en plus des frais de Stripe."',
    'PEL_SANS_TVA = "Chaque paiement réussi : 0,22 € retenus par Stripe pour PILIQI, sans TVA, en plus des frais de Stripe."')
rep('STAT_COMMISSIONS = "Commissions de novembre 2027, toutes les sociétés : 16,40 € HT (19,25 € TTC)"',
    'STAT_COMMISSIONS = "Commissions de novembre 2027, toutes les sociétés : 82 paiements, 18,04 € retenus par Stripe"')
rep('''VERSEMENTS_SI = [("28,60 €", ["1,44 €"], "VERS-7Q2F-1202"), ("1 391,46 €", ["1,44 €", "27,16 €"], "VERS-7Q2F-1202"),
                 ("15,40 €", ["0,48 €"], "VERS-9K4D-1130"), ("23,53 €", ["0,72 €"], "VERS-4K9D-1206"),
                 ("19,30 €", ["0,96 €"], "VERS-7Q2F-1125"), ("11,80 €", ["0,48 €"], "VERS-7Q2F-1118")]''',
    '''VERSEMENTS_SI = [("28,60 €", ["1,32 €"], "VERS-7Q2F-1202"), ("1 391,46 €", ["1,32 €", "27,28 €"], "VERS-7Q2F-1202"),
                 ("15,40 €", ["0,44 €"], "VERS-9K4D-1130"), ("23,53 €", ["0,66 €"], "VERS-4K9D-1206"),
                 ("19,30 €", ["0,88 €"], "VERS-7Q2F-1125"), ("11,80 €", ["0,44 €"], "VERS-7Q2F-1118")]''')
rep('TROP_RETENU = "0,03 € de commissions retenues en trop vous seront rendus par l\'éditeur."\n', '')
rep('R_COM_TROP = "commission-paiement-en-ligne.md l. 24"\n', 'R_COM_HT_TVA = "commission-paiement-en-ligne.md l. 24"\nR_COM_AVOIR = "commission-paiement-en-ligne.md l. 30"\n')
rep('''"pas … » et celle des dépôts du comptable : la suspension et la résiliation ne retirent aucune fonction et le lien de son "
                 "cabinet continue en lecture (" + R_SUSPENSION_LIEN + " ; " + R_PLACE_PAGE + " ; questions.md Q54).",''',
    '''"pas … » et celle des dépôts du comptable : la suspension et la résiliation ne retirent aucune fonction ; suspendue, le lien de "
                 "son cabinet continue en lecture ; résiliée, le lien a pris fin le jour où la résiliation a pris effet, une déclaration "
                 "continuant en lecture (" + R_SUSPENSION_LIEN + " ; " + R_PLACE_PAGE + " ; questions.md Q54).",''')
rep('''"La facture des commissions de novembre 2027 s'ajoute à la liste, à part de la facture d'abonnement, « payée »."]),''',
    '''"La facture des commissions de novembre 2027 s'ajoute à la liste, à part de la facture d'abonnement, déjà payée par ce que "
                 "Stripe a retenu : 12,54 € TTC (cas ME-COM-NOV ; " + R_COM_FACTURE + ")."]),''')
rep('''"Le versement VERS-7Q2F-1202 porte ses 6 paiements (1 420,06 €), les frais de Stripe (27,16 €) et la commission de PILIQI "
                 "retenue (1,44 €, 6 × 0,24 €), le net versé restant 1 391,46 € (cas VERS-7Q2F-1202 ; questions.md Q56).",''',
    '''"Le versement VERS-7Q2F-1202 porte ses 6 paiements (1 420,06 €), les frais de Stripe (27,28 €) et la commission de PILIQI "
                 "retenue (1,32 €, 6 × 0,22 €), le net versé restant 1 391,46 € (cas VERS-7Q2F-1202 ; questions.md Q56).",''')
rep('''"« Commissions de novembre 2027 » : SAS Mobile Express, 13,25 € TTC (cas ME-COM-NOV), et SAS Maison Ferrand, 6,00 € TTC "
                 "(cas MF-COM-NOV) (" + R_COM_FACTURE + ")."]),''',
    '''"« Commissions de novembre 2027 » : SAS Mobile Express, 12,54 € TTC (cas ME-COM-NOV), et SAS Maison Ferrand, 5,50 € TTC "
                 "(cas MF-COM-NOV), chacune égale à ce que Stripe a retenu (" + R_COM_FACTURE + ")."]),''')
rep('''"« Commission » au récapitulatif du geste à deux, avec son prix (Logistique Rivage : 0 € HT, questions.md Q37) ; ses prix se "''',
    '''"« Commission » au récapitulatif du geste à deux, avec son prix TTC, somme que Stripe retient (Logistique Rivage : 0 €, "
                 "questions.md Q37 ; " + R_COM_MONTANT + ") ; ses prix se "''')
rep('''         montants=[("COM-NOV-TOUTES", "ht"), ("COM-NOV-TOUTES", "ttc")],''', '''         montants=[("COM-NOV-TOUTES", "ttc")],''')
rep('''"« " + STAT_COMMISSIONS + " » (cas COM-NOV-TOUTES : 16,40 € HT, 19,25 € TTC ; " + R_ADMIN_STATS + ").",''',
    '''"« " + STAT_COMMISSIONS + " » : `commissions_mois` ne garde que le nombre et la somme retenue (" + R_COM_TABLES + ") ; cas "
                 "COM-NOV-TOUTES : 42 + 10 + 5 paiements de Mobile Express et 25 de Maison Ferrand, 12,54 € et 5,50 € retenus (" + R_ADMIN_STATS + ").",''')
rep('R_COM_EDITEUR = "commission-paiement-en-ligne.md l. 32"\n', 'R_COM_EDITEUR = "commission-paiement-en-ligne.md l. 32"\nR_COM_TABLES = "commission-paiement-en-ligne.md l. 29"\n')
rep('''     [('28,60 €', '27,16 €', 'VERS-7Q2F-1202'), ('15,40 €', '14,92 €', 'VERS-9K4D-1130'), ('23,53 €', '22,81 €', 'VERS-4K9D-1206'),
      ('19,30 €', '18,34 €', 'VERS-7Q2F-1125'), ('11,80 €', '11,32 €', 'VERS-7Q2F-1118')]),''',
    '''     [('28,60 €', '27,28 €', 'VERS-7Q2F-1202'), ('15,40 €', '14,96 €', 'VERS-9K4D-1130'), ('23,53 €', '22,87 €', 'VERS-4K9D-1206'),
      ('19,30 €', '18,42 €', 'VERS-7Q2F-1125'), ('11,80 €', '11,36 €', 'VERS-7Q2F-1118')]),''')
open(F, 'w', encoding='utf-8').write(s)
print('ok')
