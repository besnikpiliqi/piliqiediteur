"""Extraits des pages des formules (étude W) : chaque passage qui parle du prix, aujourd'hui.
python3 -I extraits_formules.py > ../o-extraits-formules.txt"""
import json
import re
import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w/scripts')
from lire import lire, ecran, bande, EC
import os
D = json.load(open('/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/etudes/formules/pages-a-redessiner.json', encoding='utf-8'))
MOTS = re.compile(r'49,00|49 €|58,80|53,17|Prix fictif|Un seul prix|un seul prix|tout compris|par établissement|formule|Formule|278,57|245,00|294,00|147,00|176,40|54,00|prix unique|Q24\.1')
for e in D['ecrans']:
    for p in e['pages']:
        pg = p['page']
        if not os.path.exists(EC + pg):
            print('#####', pg, 'ABSENTE'); continue
        t = lire(pg)
        s = ecran(t)
        print('#####', pg, '| longueur', len(s))
        vus = []
        for m in MOTS.finditer(s):
            if any(abs(m.start() - v) < 300 for v in vus):
                continue
            vus.append(m.start())
            print('  ·', s[max(0, m.start() - 140):m.start() + 220])
        for i, l in enumerate(bande(t), 1):
            if MOTS.search(l):
                print('  [bande %d]' % i, l[:260])
