"""Tour 2 de la vague B, suite : dans le panneau d'un établissement, la porte refuse aussi la seconde moitié du refus de l'espace de
la société, « cet envoi pèse [y] Mo » (place-des-documents.md l. 18 ; abonnements.md l. 37). Lancer : python3 -I patch_porte_6.py
(une seule fois)."""
P = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/verif/porte-vague-b.py'
s = open(P, encoding='utf-8').read()
a = 'PLACE_PANNEAU = re.compile(r"Il reste [\\d,]+ ?[MG]o|'
b = 'PLACE_PANNEAU = re.compile(r"Il reste [\\d,]+ ?[MG]o|cet envoi pèse [\\d,]+ ?[MG]o|'
assert s.count(a) == 1 and 'cet envoi pèse [\\d' not in s
s = s.replace(a, b)
open(P, 'w', encoding='utf-8').write(s)
print('ok')
