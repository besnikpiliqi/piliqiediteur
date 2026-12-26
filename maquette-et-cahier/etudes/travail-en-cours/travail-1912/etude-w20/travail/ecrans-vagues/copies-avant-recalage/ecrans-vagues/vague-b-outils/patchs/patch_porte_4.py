"""Tour 2 de la vague B, suite : la place de Logistique Rivage est de 5 Go compris (questions.md Q67) ; la porte refuse
« 1 Go compris » sur ses pages, avant et après le dessin. Lancer : python3 -I patch_porte_4.py (une seule fois)."""
P = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/verif/porte-vague-b.py'
s = open(P, encoding='utf-8').read()
assert 'LR_PLACE' not in s
a = "LR = 'Logistique Rivage'\n"
b = ("LR = 'Logistique Rivage'\n"
     "# place comprise du forfait propre de Logistique Rivage : 5 Go (questions.md Q67), jamais le 1 Go du forfait public\n"
     "LR_PLACE = re.compile(r'(?<![\\d,])1 Go compris')\n")
assert s.count(a) == 1
s = s.replace(a, b)
a = ("        if LR in compte and TEXTES_COMMISSION.search(t_):\n")
b = ("        if LR in compte and LR_PLACE.search(t_):\n"
     "            probs['B'].append('%s : « 1 Go compris » pour Logistique Rivage, dont le forfait propre comprend 5 Go (questions.md Q67)'"
     " % ident)\n"
     "        if LR in compte and TEXTES_COMMISSION.search(t_):\n")
assert s.count(a) == 1
s = s.replace(a, b)
a = ("    if LR in compte and BULLE_PRIX.findall(html_entier(s)):\n")
b = ("    if LR in compte and LR_PLACE.search(v):\n"
     "        probs['C'].append('%s : « 1 Go compris » à l’écran de Logistique Rivage (5 Go : questions.md Q67)' % ident)\n"
     "    if LR in compte and BULLE_PRIX.findall(html_entier(s)):\n")
assert s.count(a) == 1
s = s.replace(a, b)
open(P, 'w', encoding='utf-8').write(s)
print('ok')
