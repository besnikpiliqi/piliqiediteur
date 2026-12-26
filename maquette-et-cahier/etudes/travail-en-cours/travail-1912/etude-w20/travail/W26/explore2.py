import json, collections, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import barres as B
d = json.load(open('releve-brut.json'))
TROIS = ['Paie et DSN', 'Juridique', 'Conseil et IS']
def norm(l): return re.sub(r'\d+$', '', l).strip()
c = collections.Counter(); exs = collections.defaultdict(list)
for p in d:
    src = open(os.path.join(B.EC, p['f']), encoding='utf-8').read()
    b = p['bars'][0]
    labs = [norm(x) for x in b['labs']]
    mir_r = '"v":"mir"' in src[b['start']:b['end']]
    vu = 'vu par le cabinet' in src.lower()
    bnc = 'Recettes et dépenses' in labs
    mission = 'Mission' in labs
    dep = os.path.basename(p['f']).startswith('depart-')
    d1 = p['f'].startswith('images-module-1d/')
    manque = tuple(t for t in TROIS if t not in labs)
    if bnc: k = 'bnc'
    elif mir_r or not mission: k = 'mir?' + ('R' if mir_r else '') + ('V' if vu else '') + ('M' if mission else '')
    else: k = 'cab'
    c[(k, dep, d1, manque)] += 1
    exs[(k, dep, d1, manque)].append(p['f'])
for k, v in sorted(c.items(), key=lambda x: (x[0][0], x[0][1], x[0][2], str(x[0][3]))):
    print(v, k, exs[k][:2])
