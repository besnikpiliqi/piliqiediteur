import json,os
ICI=os.path.dirname(os.path.abspath(__file__))
a=json.load(open(ICI+'/avant-relecture/matrice.json'));b=json.load(open(ICI+'/matrice.json'))
k=lambda c:(c['compte'],tuple(c['roles']),c['dossier'],c['onglet'])
A={k(c):c for c in a['cellules']}; B={k(c):c for c in b['cellules']}
assert set(A)==set(B)
for x in A:
    ch={f:(A[x][f],B[x][f]) for f in ('cible','sorte','issue','autre_exemple') if A[x][f]!=B[x][f]}
    if ch: print(x,ch)
pa=[p['page_nouvelle'] for p in a['pages_nouvelles']]; pb=[p['page_nouvelle'] for p in b['pages_nouvelles']]
print(pa==pb, len(pa), len(pb))
for p,q in zip(a['pages_nouvelles'],b['pages_nouvelles']):
    d=[f for f in p if p[f]!=q.get(f) and f not in ('raison',)]
    if d: print(p['page_nouvelle'],d)
