import json, collections, re
pages = json.load(open('pages.json'))
ecr = [p for p in pages if p['sorte'] in ('ecran', 'copie-dossier')]
names = collections.defaultdict(list)
for p in ecr: names[p['page']].append(p)
# strip prefix: images-module-NN- ; or CODE- where code like F20b.1 / F14.11a
def strip(n):
    m = re.match(r'^images-module-([0-9a-z\-]+?)-([A-Z].*)$', n)
    if m: return m.group(2), m.group(1)
    m = re.match(r'^([A-Z][A-Za-z]*[0-9][0-9a-z\.]*)-(.*)$', n)
    if m: return m.group(2), None
    return None, None
res = collections.Counter()
ex = collections.defaultdict(list)
for p in ecr:
    if p['dossier'] in ('1b','1c','1d','26b','26c','20b'):
        s, fold = strip(p['page'])
        hit = None
        if fold and s:
            cand = [q for q in names.get(s, []) if q['dossier'] == fold]
            if cand: hit = cand[0]
        if not hit and s:
            cand = [q for q in names.get(s, []) if q['dossier'] not in ('1b','1c','1d','26b','26c') ]
            if cand: hit = cand[0]
        if not hit:
            cand = [q for q in names.get(p['page'], []) if q is not p and q['dossier'] not in ('1b','1c','1d','26b','26c')]
            if cand: hit = cand[0]
        k = (p['dossier'], 'trouve' if hit else 'sans-original')
        res[k] += 1
        if not hit: ex[p['dossier']].append(p['page'])
for k, v in sorted(res.items()): print(k, v)
for d, l in ex.items():
    print('==', d, len(l)); print('\n'.join(l[:25]))
