"""Pages de la maquette assemblée sans aucun lien entrant (hors sommaire « Index »), à partir d'une carte de carte_publie.py.
Usage : python3 -I orphelins.py <carte.json> <sortie.json>"""
import json, re, sys
c = json.load(open(sys.argv[1], encoding='utf-8'))
entrants = {k: set() for k in c}
def cible(nn, h):
    m = re.match(r'^\.\./([^/]+)/(.+)\.html$', h)
    if m: return '%s:%s' % m.groups()
    m = re.match(r'^([^/#]+)\.html$', h)
    if m: return '%s:%s' % (nn, m.group(1))
    return None
for k, els in c.items():
    nn = k.split(':')[0]
    for t, txt, h, ess in els:
        x = cible(nn, h)
        if x and x != k and x in entrants and not txt.startswith('← Index'):
            entrants[x].add(k)
o = sorted(k for k, v in entrants.items() if not v)
json.dump(o, open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(o), 'pages sans lien entrant')
