import os, re, sys
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
BANDE = re.compile(r'<aside\b[^>]*\bclass="annotation"[^>]*>.*?</aside>', re.S)
for c in sys.argv[1:]:
    s = BANDE.sub('', open(EC + c, encoding='utf-8').read())
    s = re.sub(r'<svg\b.*?</svg>', '', s, flags=re.S)
    print('=====', c)
    for m in re.finditer(r'Propriétaire|Responsable|Vendeur|Observateur|Comptable|Administrateur', s):
        print('  ', re.sub(r'\s+', ' ', s[max(0, m.start() - 160):m.end() + 60]))
