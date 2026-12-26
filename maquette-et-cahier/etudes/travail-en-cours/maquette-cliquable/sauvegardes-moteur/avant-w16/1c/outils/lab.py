import json,sys,collections
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur')
from commun import norm
g=json.load(open('parties/_global.json'))
labs=sys.argv[1:]
for lab in labs:
    print('==',lab)
    n=collections.defaultdict(list)
    for k,v in g.items():
        if any(norm(a).lower()==lab for a in v['menu_actif']) and 'dministrateur' in v['compte'] and not v['a_fenetre']:
            n[v['compte']].append(k)
    for c,l in n.items(): print('  ',c,len(l),l[:3])
