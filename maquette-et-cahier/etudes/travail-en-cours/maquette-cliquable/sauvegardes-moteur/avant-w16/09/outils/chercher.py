import json,sys,re
g=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/_global.json'))
pats=[a.lower() for a in sys.argv[1:]]
for k,v in g.items():
    if k.startswith('09'): continue
    t=(k+' '+v['titre']).lower()
    if all(p in t for p in pats):
        print(k,'|',v['titre'][:90],'|',v['compte'][:2],v['sp'],'fen' if v['a_fenetre'] else '')
