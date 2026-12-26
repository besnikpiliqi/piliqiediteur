import json,sys
g=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/_global.json'))
mots=[m.lower() for m in sys.argv[1:]]
for k,v in g.items():
    if k.startswith('10:'): continue
    t=(v.get('titre') or '').lower()
    if all(m in t for m in mots): print(k,'|',v['titre'],'|',v['compte'][:30])
