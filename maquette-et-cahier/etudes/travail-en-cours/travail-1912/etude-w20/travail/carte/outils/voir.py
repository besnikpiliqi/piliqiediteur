import sys,re; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/carte/outils')
from charger import *
want=sys.argv[1:]
P={p['f']:p for p in pages()}
for w in want:
    fs=[f for f in P if w in f and not f.endswith('index.html') and '/depart-' not in f and 'module-1d' not in f and 'module-1c/' not in f]
    for f in fs[:1]:
        p=P[f]; print('#####',f.replace('en-cours/',''), '| on=',p['on'][:1],'| titre=',p['t'])
        print(p['v'])
        if p['c']: print('--- caché:', p['c'][:1500])
        if p['a']: print('--- annotation:', p['a'][:1500])
