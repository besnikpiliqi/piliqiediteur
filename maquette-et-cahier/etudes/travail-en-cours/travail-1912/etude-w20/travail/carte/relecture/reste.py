import json, os, re, glob
REPO='/home/user/piliqiediteur'
d=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/carte/propositions-regles.json'))
prop={(p['fichier'],int(p['ligne'])):p for p in d if p['ligne']!='fin'}
files=sorted(glob.glob(REPO+'/.claude/rules/*.md'))+[REPO+'/CLAUDE.md',REPO+'/.claude/feuille-de-route.md']
pat=re.compile(r"formule|Simple|Essentielle|Étendue|Complète|Ce qu'il vous faut|Stock et fidélité|quatre formules",re.I)
for f in files:
    rel=os.path.relpath(f,REPO)
    L=open(f,encoding='utf-8').read().split('\n')
    for i,x in enumerate(L,1):
        key=(rel,i)
        txt=prop[key]['nouveau'] if key in prop else x
        ms=[m.group(0) for m in pat.finditer(txt)]
        # filter Simple used in other senses
        if ms:
            ctx=[]
            for m in pat.finditer(txt):
                ctx.append(txt[max(0,m.start()-50):m.end()+40].replace('\n',' '))
            print(f"{rel}:{i}{' [PROP]' if key in prop else ''}: "+' || '.join(ctx[:4]))
