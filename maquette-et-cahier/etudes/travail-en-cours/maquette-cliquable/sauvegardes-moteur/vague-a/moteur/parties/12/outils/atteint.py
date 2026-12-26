import sys,os,json
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur')
os.chdir('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur')
import decisions
inv,dec=decisions.charger('12')
final,err,st=decisions.fusionner(inv,dec)
print(err[:5])
g={n:set() for n in final}
for n,dd in final.items():
    for i,x in dd.items():
        if x['action']=='page' and x['cible']!=n: g[n].add(x['cible'])
seen={'E12.1-livre'};st=['E12.1-livre']
while st:
    a=st.pop()
    for b in g[a]:
        if b not in seen: seen.add(b);st.append(b)
print(len(seen),sorted(seen))
print('NON:')
pages={p['page']:p for p in inv['pages']}
for n in pages:
    if n not in seen: print(' ',n,pages[n]['compte'][:2])
