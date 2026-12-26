import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/carte/outils')
from charger import *
import re,collections
PAT=re.compile(sys.argv[1])
zones=sys.argv[2] if len(sys.argv)>2 else 'vc'
lim=int(sys.argv[3]) if len(sys.argv)>3 else 200
c=collections.defaultdict(list)
for p in pages():
    if p['f'].endswith('/index.html'): continue
    for z in zones:
        for line in norm(p[z]).split('\n'):
            m=PAT.search(line)
            if m:
                i=max(0,m.start()-90); s=line[i:m.end()+110]
                c[re.sub(r'\d+','9',s)].append((p['f'],s))
for k,v in sorted(c.items(), key=lambda kv:-len(kv[1]))[:lim]:
    print(len(v), v[0][0].replace('en-cours/','').replace('images-module-','m'), '|', v[0][1])
print('DISTINCT',len(c))
