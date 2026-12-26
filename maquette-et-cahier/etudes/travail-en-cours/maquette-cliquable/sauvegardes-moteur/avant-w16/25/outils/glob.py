import json,sys,re
g=json.load(open('parties/_global.json'))
# usage: glob.py compte_substr menu_substr [titre_substr]
cs=sys.argv[1].lower(); ms=sys.argv[2].lower(); ts=(sys.argv[3] if len(sys.argv)>3 else '').lower()
for k,v in g.items():
    if cs in v['compte'].lower() and any(ms in m.lower() for m in v['menu_actif']) and ts in v['titre'].lower():
        print(k,'|',v['titre'][:70],'|',v['compte'][:30],'|',v['menu_actif'],'F' if v['a_fenetre'] else '')
