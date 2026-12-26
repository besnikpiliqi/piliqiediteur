import json,sys,re
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur')
from commun import norm,meme_compte,famille_du_compte
P='/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/'
inv=json.load(open(P+'17/inventaire.json'))
g=json.load(open(P+'_global.json'))
pairs={}
for p in inv['pages']:
    for e in p['elements']:
        if e['zone']=='menu' and e['decision']['etat']!='decide':
            pairs.setdefault((p['compte'],norm(e['libelle'])),[]).append((p['page'],e['i']))
for (c,l),v in sorted(pairs.items()):
    own=[q['page'] for q in inv['pages'] if meme_compte(q['compte'],c) and any(norm(m)==l for m in q['menu_actif'])]
    print('##',c[:40],'|',l,'|',len(v))
    print('   17:',own[:6])
    # global others
    oth=[(k,w) for k,w in g.items() if w['partie']!='17' and any(norm(m)==l for m in w['menu_actif']) and meme_compte(w['compte'],c)]
    fam=[(k,w) for k,w in g.items() if w['partie']!='17' and any(norm(m)==l for m in w['menu_actif']) and famille_du_compte(w['compte'])==famille_du_compte(c)]
    print('   hors même compte:',[k for k,w in oth][:4])
    if not oth: print('   hors même côté:',[(k,w['compte'][:20]) for k,w in fam][:4])
