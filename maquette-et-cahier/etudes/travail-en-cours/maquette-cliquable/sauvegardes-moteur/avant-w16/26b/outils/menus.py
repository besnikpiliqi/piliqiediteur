import json,re,sys
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur')
import commun
g=json.load(open('../../_global.json'))
d=json.load(open('../inventaire.json'))
keys={}
def n(s): return commun.norm(re.sub(r'\d+','',s)).lower()
for p in d['pages']:
    for e in p['elements']:
        if e['zone']=='menu':
            pass
import re
dec=None
# read a-decider keys
txt=open('../a-decider.md').read()
ks=re.findall(r'^## `(menu\|[^`]*)`',txt,re.M)
for k in ks:
    _,compte,lab=k.split('|')
    ini=compte.split()[0]
    cands=[]
    for pk,v in g.items():
        if not v['compte'].startswith(ini+' '): continue
        if pk.startswith('26b:'): continue
        for m in v['menu_actif']:
            if n(m)==lab or lab in n(m) or n(m) in lab and len(n(m))>3:
                cands.append(pk); break
    print(k); 
    for c in cands[:6]: print('    ',c,'|',g[c]['titre'][:60], '|F' if g[c]['a_fenetre'] else '')
