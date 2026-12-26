import json,re,sys,collections
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W27/outils2')
from corps import corps
r=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W27/outils2/inv.json'))
vals=sys.argv[1].split(';')
res=collections.defaultdict(set)
for p,v in r.items():
    s=corps(p)
    for x in vals:
        if x in s: res[p].add(x)
for p in sorted(res): print(p, '|', r[p]['partie'], '|', ' ; '.join(sorted(res[p])))
