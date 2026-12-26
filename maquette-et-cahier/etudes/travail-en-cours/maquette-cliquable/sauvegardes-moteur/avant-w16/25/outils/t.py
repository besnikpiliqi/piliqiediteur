import json,sys
g=json.load(open('parties/_global.json'))
ws=[w.lower() for w in sys.argv[1:]]
for k,v in g.items():
    s=(v['titre']+' '+v['compte']).lower()
    if all(w in s for w in ws): print(k,'|',v['titre'][:80],'|',v['compte'][:28],'|',v['menu_actif'])
