import json, gzip, re, sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-caisses/scripts')
import cibles as C
T = C.textes()
EXC = ('/depart-', 'essai-factures-recues/', 'site-public/', 'images-module-24/', 'images-module-24-', 'N25.4', 'SP8')
def pages(rx):
    out = {}
    r = re.compile(rx)
    for p in T:
        if any(x in p for x in EXC):
            continue
        t = re.sub(r'\s+', ' ', T[p].get('main', '') or '')
        if r.search(t):
            cib, fa, _ = C.cible(p)
            if fa == 'copie':
                cib = C.SOURCE_DE[p]
                cib = C.cible(cib)[0]
            out.setdefault(cib, set()).add(p)
    return out
V2 = r'16 278|16 619|11 262|83 09[67]|17 523|11 342|10 922|10 942|13 863|87 617|19 586,73'
a = pages(V2)
print('voie 2, pages-cibles (copies comptées avec leur source):', len(a), ' pages vues:', sum(len(v) for v in a.values()))
for k in sorted(a):
    print('  ', k, len(a[k]))
