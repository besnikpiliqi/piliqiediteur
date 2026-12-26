import json,sys,re
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur')
from commun import meme_compte, norm
g=json.load(open('parties/_global.json'))
d=json.load(open('parties/1c/inventaire.json'))
cles={}
for p in d['pages']:
    for e in p['elements']:
        if e['decision']['etat']!='decide' and e['cle'].startswith('menu|'):
            cles.setdefault(e['cle'],[]).append(p['page'])
for c,ps in sorted(cles.items()):
    _,compte,lib=c.split('|')
    cands=[]
    for k,v in g.items():
        if not meme_compte(v['compte'],compte): continue
        act=[norm(x).lower() for x in v['menu_actif']]
        if any(lib.startswith(a) or a==lib for a in act):
            cands.append(k)
    print(c,len(ps),'->',cands[:6], len(cands))
