import json,sys,re
g=json.load(open('../../_global.json'))
mots=[m.lower() for m in sys.argv[1:]]
for k,v in g.items():
    t=(v['titre']+' '+' '.join(v.get('menu_actif',[]))+' '+v.get('compte','')).lower()
    if all(m in t for m in mots):
        print(k,'|',v['titre'][:80],'|',v['compte'][:30],'|',v.get('menu_actif'),'|F' if v['a_fenetre'] else '')
