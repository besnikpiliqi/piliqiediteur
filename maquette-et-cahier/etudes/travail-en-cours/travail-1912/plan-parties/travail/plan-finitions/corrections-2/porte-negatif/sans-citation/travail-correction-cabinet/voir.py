import sys
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail-correction-cabinet')
from etat import charger
S=charger()
args=sys.argv[1:]
for a in args:
    f,rng=a.split(':')
    x,y=(rng.split('-')+[rng])[:2]
    x,y=int(x),int(y)
    for l in S['L']:
        if l['fichier']==f and x<=int(l['ligne'])<=y:
            ind=len(l['texte'])-len(l['texte'].lstrip(' '))
            print(f"{l['id']:<48} ind{ind} anc={l['partie_etude']:<32} {l['etat'][:3]} expl={S['rrg'].get(l['id'])} -> {S['DL'][l['id']]} | {l['texte'].strip()[:70]}")
