import json,sys
g=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/_global.json'))
# args: compte-prefix, menu_actif-substr(optional), titre-substr
cp=sys.argv[1]; ma=sys.argv[2] if len(sys.argv)>2 else ''; ti=sys.argv[3] if len(sys.argv)>3 else ''
for k,v in g.items():
    if cp.lower() not in v['compte'].lower(): continue
    if ma and not any(ma.lower() in m.lower() for m in v['menu_actif']): continue
    if ti and ti.lower() not in v['titre'].lower(): continue
    print(k,'|',v['sp'],'|',v['menu_actif'],'|',v['titre'][:110],'|',v['a_fenetre'])
