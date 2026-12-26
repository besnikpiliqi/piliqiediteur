import json, collections, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import barres as B
d = json.load(open('releve-brut.json'))
TROIS = ['Paie et DSN', 'Juridique', 'Conseil et IS']
var = collections.Counter(); ex = {}
ctrl = collections.Counter(); exc = {}
for p in d:
    path = os.path.join(B.EC, p['f'])
    src, bs, _ = B.barres(path)
    for b in bs:
        for it in b['items']:
            raw = src[it['start']:it['end']]
            lab = re.sub(r'\d+$', '', it['lab']).strip()
            if lab in TROIS:
                k = (b['tag'], re.sub(r'"d":"\d+"', '"d":"N"', raw))
                var[k] += 1; ex.setdefault(k, p['f'])
            if lab == 'Contrôles':
                k = (b['tag'], re.sub(r'"d":"\d+"', '"d":"N"', re.sub(r'>[^<]*<', '><', raw)))
                ctrl[k] += 1; exc.setdefault(k, p['f'])
for k, v in var.most_common():
    print(v, k, ex[k])
print('---- Contrôles')
for k, v in ctrl.most_common():
    print(v, k, exc[k])
