import json,sys,re
g=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/_global.json'))
pat=re.compile(sys.argv[1],re.I)
for k,v in g.items():
    s=k+' '+v['titre']+' '+v['compte']
    if pat.search(s): print(k,'|',v['titre'],'|',v['compte'],'|',v['menu_actif'])
