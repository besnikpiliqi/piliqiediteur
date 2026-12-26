"""Recalage a38cd995 : raisons de M6 et M19 (écrans de la carte non dessinés) et Q43."""
import sys
O = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/ecrans-vagues/'
F = O + 'vague-b-outils/ecrans_vague_b.py'
s = open(F, encoding='utf-8').read()
P = [
    ('''    "M6": "la commission reste due sur un paiement remboursé ou contesté, sans avoir (commission-paiement-en-ligne.md l. 26) ; aucune page d'un établissement ne la montre hors « Paiement en ligne »",''',
     '''    "M6": "la commission reste due sur un paiement remboursé ou contesté, sans avoir (commission-paiement-en-ligne.md l. 26), et rien n'est jamais rendu (l. 24) ; seul l'avoir d'une commission que l'éditeur rembourse lui-même chez Stripe se dessine (W30-PDF-AVOIR-COMMISSION, W30-AVOIR-A-DEUX ; l. 30) ; aucune page d'un établissement ne la montre hors « Paiement en ligne »",'''),
    ('''    "M19 (avoir)": "la commission n'a pas d'avoir (commission-paiement-en-ligne.md l. 26) ; l'éditeur lit le PDF de la facture des commissions comme toute facture de PILIQI",\n''',
     ''),
]
for a, b in P:
    if s.count(a) != 1:
        sys.exit('introuvable : %r' % a[:80])
    s = s.replace(a, b)
open(F, 'w', encoding='utf-8').write(s)
Q = O + 'questions.md'
q = open(Q, encoding='utf-8').read()
a = "M2 à M7, M17, M19 et M20, dont aucune règle du commit a38cd995 ne fait un écran ou que la règle contredit ;"
b = ("M2 à M7, M17 et M20, dont aucune règle du commit a38cd995 ne fait un écran ou que la règle contredit ; M19 se dessine : la facture "
     "des commissions vue par l'éditeur (W30-PDF-COMMISSIONS) et l'avoir d'une commission que l'éditeur rembourse lui-même chez Stripe "
     "(W30-PDF-AVOIR-COMMISSION, W30-AVOIR-A-DEUX ; commission-paiement-en-ligne.md l. 30 et l. 38) ;")
if q.count(a) != 1:
    sys.exit('Q43 introuvable')
q = q.replace(a, b)
for x, y in (("le 14/12/2027, l'éditeur rembourse", "le 02/12/2027, l'éditeur rembourse"),
             ("le 15/12/2027, deux opérateurs en font l'avoir", "le 03/12/2027, deux opérateurs en font l'avoir")):
    if q.count(x) != 1:
        sys.exit('Q73 introuvable : ' + x)
    q = q.replace(x, y)
q = q.replace("PS-7Q2F-0A27 de Montreuil (métropole, 20 %), sur la facture",
              "PS-7Q2F-0A27 de Montreuil (métropole, 20 %), après la facture du 01/12/2027 et avant le jour des pages « À traiter » (04/12/2027), sur la facture", 1)
open(Q, 'w', encoding='utf-8').write(q)
print('ok')
