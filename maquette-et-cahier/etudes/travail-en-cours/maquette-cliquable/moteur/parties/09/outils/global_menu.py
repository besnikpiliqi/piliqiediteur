import json,sys
g=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/_global.json'))
compte,sp,entree=sys.argv[1:4]
for k,v in g.items():
    if v['compte'].startswith(compte) and v['sp']==sp and any(entree.lower()==m.lower() for m in v['menu_actif']) and not v['a_fenetre']:
        print(k,'|',v['titre'][:90])
