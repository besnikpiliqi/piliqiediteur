"""Finitions W26 : alertes « contraste » ou « trop haute » des captures des pages changées par les finitions (rapports
cumulés des lots ECH-W26a, ECH-W26b et ECH-W26-finitions), comparées à celles d'avant quand un rapport d'un autre lot
les a. Lecture seule."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import finitions as F
D = '/tmp/claude-0/s/776445562285/scratchpad/dessin-1d/'
rap = {}
for lot in ('ECH-W26-finitions', 'ECH-W26b', 'ECH-W26a'):
    try:
        r = json.load(open(D + lot + '/rapport-cumule.json', encoding='utf-8'))
    except (OSError, ValueError):
        continue
    for k, v in r.items():
        rap.setdefault(k, []).extend((lot, a) for a in v)
n = 0
for c, et in F.PAGES.items():
    nom = c.split('/')[-1][:-5]
    al = [x for x in rap.get(nom, []) if 'contraste' in x[1] or 'trop haute' in x[1].lower()]
    if al:
        n += 1
        print(c, sorted({d for d, _ in et}), al[:4])
print('pages des finitions avec alerte contraste ou trop haute :', n, 'sur', len(F.PAGES))
