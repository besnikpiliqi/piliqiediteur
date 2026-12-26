import json,re,sys
g=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/_global.json'))
pat=re.compile(sys.argv[1],re.I)
for k,v in g.items():
    s=k+' '+v.get('titre','')+' '+' '.join(v.get('menu_actif',[]))
    if pat.search(s): print(k,'|',v['titre'][:70],'|',v['compte'][:40],'|',v['menu_actif'])
