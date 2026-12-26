import sys,json,collections
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur')
import decisions as D
inv,dec=D.charger('1c'); fin,err,st=D.fusionner(inv,dec)
adj=collections.defaultdict(set)
for n,d in fin.items():
    for i,x in d.items():
        if x['action']=='page' and x['cible']!=n: adj[n].add(x['cible'])
def reach(s):
    seen={s};q=[s]
    while q:
        a=q.pop()
        for b in adj[a]:
            if b not in seen: seen.add(b);q.append(b)
    return seen
if len(sys.argv)>1:
    r=reach(sys.argv[1]); print(len(r)); 
    for x in sorted(set(fin)-r): print('  non atteint',x.replace('images-module-',''))
else:
    res=sorted(((len(reach(n)),n) for n in fin),reverse=True)[:8]
    for c,n in res: print(c,n)
    print('arêtes:',sum(len(v) for v in adj.values()))
