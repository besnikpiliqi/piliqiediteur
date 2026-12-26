import json,sys
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/16/outils')
from contexte import *
d=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/16/inventaire.json'))
out=[]
for p in d['pages']:
    soup,els=charge(p['page'])
    by={e['index']:e for e in els}
    for e in p['elements']:
        if e['decision']['etat']=='a_decider' and e['zone'] in('contenu','fenetre'):
            out.append((e['cle'],p['page'],e['i'],e['libelle'],ctx(by[e['i']]['el'],150)))
json.dump(out,open('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/16/outils/ctx.json','w'),ensure_ascii=False)
print(len(out))
