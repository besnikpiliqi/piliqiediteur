import json,sys
g=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/_global.json'))
ws=[w.lower() for w in sys.argv[1:]]
for k,v in g.items():
    t=(k+' '+v.get('titre','')).lower()
    if all(w in t for w in ws): print(k,'|',v.get('titre','')[:90],'|',(v.get('compte') or '')[:38],'|F' if v.get('a_fenetre') else '')
