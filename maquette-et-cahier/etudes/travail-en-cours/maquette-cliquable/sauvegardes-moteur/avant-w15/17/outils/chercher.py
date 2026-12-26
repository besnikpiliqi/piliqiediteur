import json,sys,re
g=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/_global.json'))
pat=re.compile(sys.argv[1],re.I)
cp=re.compile(sys.argv[2],re.I) if len(sys.argv)>2 else None
for k,v in g.items():
    if v['partie']=='17': continue
    s=' '.join(v['menu_actif'])+' '+v['titre']
    if pat.search(s) and (not cp or cp.search(v['compte'])):
        print(k,'|',v['titre'][:70],'|',v['compte'][:45],'|',v['menu_actif'],'|fen' if v['a_fenetre'] else '')
