import json,sys,re,unicodedata
g=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/_global.json'))
def n(s): return unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode()
terms=[n(t) for t in sys.argv[1:] if not t.startswith('-')]
cpt=[t[1:] for t in sys.argv[1:] if t.startswith('-')]
for k,v in g.items():
    if k.startswith("23:"): continue
    txt=n(v['titre']+' '+str(v['menu_actif'])+' '+str(v['compte']))
    if all(t in txt for t in terms) and all(n(c) in n(str(v['compte'])) for c in cpt):
        print(k,'|',v['titre'][:80],'|',(v['compte'] or '')[:50],'|',v['menu_actif'],'|fen' if v['a_fenetre'] else '')
