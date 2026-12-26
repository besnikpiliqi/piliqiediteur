import sys,json,collections
nn=sys.argv[1]
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur')
from decisions import *
inv,dec=charger(nn)
final,err,st=fusionner(inv,dec)
P={p['page']:p for p in inv['pages']}
adj=collections.defaultdict(set)
for n,p in P.items():
    for e in p['elements']:
        x=final[n][e['i']]
        if x['action']=='page' and x['cible']!=n: adj[n].add(x['cible'])
start=dec['commencer']
seen={start}; q=[start]
while q:
    a=q.pop()
    for b in adj[a]:
        if b not in seen: seen.add(b); q.append(b)
print(len(seen),'/',len(P))
if len(sys.argv)>2:
    print('--- atteints'); [print(' ',n,'|',P[n]['compte'][:20]) for n in P if n in seen]
    print('--- non atteints')
    # pour chaque non atteint : qui y mène
    ent=collections.defaultdict(set)
    for a,bs in adj.items():
        for b in bs: ent[b].add(a)
    for n in P:
        if n not in seen: print(' ',n,'|',P[n]['compte'][:20],'| entrants:',len(ent[n]),'dont atteints',len([a for a in ent[n] if a in seen]))
