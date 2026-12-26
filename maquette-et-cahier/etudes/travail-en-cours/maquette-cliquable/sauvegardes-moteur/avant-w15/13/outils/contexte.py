import sys, json
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur')
from commun import *
from bs4 import BeautifulSoup
inv=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/13/inventaire.json'))
src=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/13/sources.json'))
out=[]
for p in inv['pages']:
    soup=BeautifulSoup(corps_seul(open(src[p['page']],encoding='utf-8').read()),'html.parser')
    els=extraire(soup)
    for e in p['elements']:
        if e['decision']['etat']=='decide' or e['zone'] in ('menu','entete'): continue
        el=els[e['i']]['el']
        lab=e['libelle']
        a=el.parent; ctx=lab
        for _ in range(4):
            if a is None: break
            t=norm(a.get_text(' '))
            if len(t)>len(lab)+25: ctx=t; break
            a=a.parent
        out.append(f"{p['page']} #{e['i']} [{e['zone']}] «{lab}» :: {ctx[:230]}")
open(sys.argv[1],'w').write('\n'.join(out))
print(len(out))
