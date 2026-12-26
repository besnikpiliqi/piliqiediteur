import json,sys
g=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/_global.json'))
c=sys.argv[1].lower(); lab=sys.argv[2].lower()
for k,v in g.items():
    if k.startswith('21:'): continue
    if c in (v.get('compte') or '').lower() and any(lab==m.lower() for m in v.get('menu_actif',[])):
        print(k,'|',v['titre'][:80],'|',v.get('a_fenetre'))
