"""Carte des liens de la maquette assemblée : « partie:page » -> [(balise, texte, cible)] de chaque élément cliquable.
Usage : python3 -I carte_publie.py <sortie.json>"""
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import decoder
import re, html
from html.parser import HTMLParser

CLIC = {'a', 'button', 'summary'}


class P(HTMLParser):
    def __init__(s):
        super().__init__(convert_charrefs=True)
        s.els, s.pile = [], []

    def handle_starttag(s, t, a):
        a = dict(a)
        if t in CLIC or a.get('role') in ('tab', 'menuitem', 'switch', 'button', 'link') or 'data-essai' in a or 'data-voile' in a:
            e = {'tag': t, 'a': a, 'txt': ''}
            s.els.append(e)
            s.pile.append([t, e, 0])
        for x in s.pile:
            if x[0] == t:
                x[2] += 1

    def handle_endtag(s, t):
        for i in range(len(s.pile) - 1, -1, -1):
            if s.pile[i][0] == t:
                s.pile[i][2] -= 1
                if s.pile[i][2] <= 0:
                    s.pile.pop(i)
                break

    def handle_data(s, d):
        for x in s.pile:
            x[1]['txt'] += d


man, pages = decoder.charger()
out = {}
for (nn, pg), h in pages.items():
    p = P()
    p.feed(h)
    els = []
    for e in p.els:
        a = e['a']
        ess = {k: v for k, v in a.items() if k.startswith('data-essai')}
        els.append([e['tag'], re.sub(r'\s+', ' ', e['txt']).strip()[:90], a.get('href') or '', json.dumps(ess, ensure_ascii=False, sort_keys=True)])
    out['%s:%s' % (nn, pg)] = els
json.dump(out, open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False)
print(len(out), 'pages', sum(len(v) for v in out.values()), 'éléments')
