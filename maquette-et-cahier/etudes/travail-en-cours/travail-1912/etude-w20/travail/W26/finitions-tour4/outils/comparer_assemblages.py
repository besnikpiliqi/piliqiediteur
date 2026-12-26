"""Finitions W26, tour 4 : comparaison de deux assemblages publie-tout (avant et après le tour), page par page. Pour chaque
page servie : HTML égal ou non ; suite des éléments cliquables (balise, href, data-essai, data-a, classes essai-*, libellé)
égale ou non, et, si elle diffère, chaque écart. Lecture seule ; écrit le relevé JSON donné en argument.

Usage : python3 -I comparer_assemblages.py <publie-tout avant> <publie-tout après> <sortie.json>"""
import base64
import gzip
import json
import re
import sys

from bs4 import BeautifulSoup


def charger(pt):
    pt = pt.rstrip('/') + '/'
    man = json.load(open(pt + 'manifeste.json', encoding='utf-8'))
    out = {}
    for nn, p in man['parties'].items():
        d = json.load(open(pt + p['fichier'], encoding='utf-8'))
        pages = json.loads(gzip.decompress(base64.b64decode(d['z'])))
        for i, h in enumerate(pages):
            out['%s:%s' % (nn, p['pages'][i][0])] = h
    return out


def cliquables(h):
    so = BeautifulSoup(h, 'lxml')
    r = []
    for e in so.find_all(['a', 'button']):
        cl = ' '.join(c for c in (e.get('class') or []) if c.startswith('essai'))
        r.append((e.name, e.get('href'), e.get('data-essai'), e.get('data-a'), cl, re.sub(r'\s+', ' ', e.get_text(' ', strip=True))[:80]))
    return r


a = charger(sys.argv[1])
b = charger(sys.argv[2])
rel = {'pages_avant': len(a), 'pages_apres': len(b), 'seulement_avant': sorted(set(a) - set(b)),
       'seulement_apres': sorted(set(b) - set(a)), 'html_differents': [], 'cliquables_differents': {}}
for k in sorted(set(a) & set(b)):
    if a[k] == b[k]:
        continue
    rel['html_differents'].append(k)
    ca, cb = cliquables(a[k] or ''), cliquables(b[k] or '')
    if ca != cb:
        ec = []
        for i in range(max(len(ca), len(cb))):
            x = ca[i] if i < len(ca) else None
            y = cb[i] if i < len(cb) else None
            if x != y:
                ec.append({'rang': i, 'avant': x, 'apres': y})
        rel['cliquables_differents'][k] = ec
json.dump(rel, open(sys.argv[3], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('pages avant', len(a), 'après', len(b), '; seulement avant', len(rel['seulement_avant']), '; seulement après',
      len(rel['seulement_apres']), '; HTML différent', len(rel['html_differents']), '; cliquables différents',
      len(rel['cliquables_differents']))
for k, ec in rel['cliquables_differents'].items():
    for x in ec:
        print('  ', k, x['rang'], x['avant'], '->', x['apres'])
