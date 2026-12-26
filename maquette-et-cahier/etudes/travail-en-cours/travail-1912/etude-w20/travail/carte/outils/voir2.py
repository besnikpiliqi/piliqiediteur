import sys,re,collections; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/carte/outils')
from charger import *
P={p['f']:p for p in pages()}
def courant(w):
    m=[f for f in P if w in f and not f.endswith('index.html') and '/depart-' not in f and 'module-1c/' not in f]
    d=[f for f in m if 'module-1d' in f]
    return (d or m)[:1]
# n'imprime chaque ligne qu'une fois
seen=collections.Counter()
for w in sys.argv[1:]:
    for f in courant(w):
        p=P[f]; print('#####',f.replace('en-cours/','').replace('images-module-','m'), '| on=',p['on'][:1])
        for l in (p['v']+'\n'+p['c']).split('\n'):
            if l not in seen: print(l[:420]); seen[l]+=1
