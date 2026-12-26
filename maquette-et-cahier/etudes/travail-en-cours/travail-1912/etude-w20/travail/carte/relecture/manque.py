import json, os, re, glob
REPO='/home/user/piliqiediteur'
d=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/carte/propositions-regles.json'))
r=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/carte/releve-regles.json'))
prop={(p['fichier'],int(p['ligne'])) for p in d if p['ligne']!='fin'}
rel={(os.path.relpath(x['fichier'],REPO),int(x['ligne'])) for x in r}
md=open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/carte/propositions-regles.md',encoding='utf-8').read()
kept=set()
for m in re.finditer(r"^\| ([\w\-\.]+\.md) \| (\d+) \|",md,re.M):
    kept.add((m.group(1),int(m.group(2))))
pats=[r"formule(?! à prix unique)(?!s? de calcul)",r"\bSimple\b",r"Essentielle",r"\bÉtendue\b",r"\bComplète\b",r"Ce qu'il vous faut",r"[Ff]idélité",r"stock bas",r"selon (son|leur|sa) abonnement",r"dans son abonnement",r"Passer à la",r"comptes? compris",r"\b(13|25|45|79) €",r"paiement en ligne",r"\bbaisse\b",r"hausse de formule",r"Hors de votre formule",r"Changer votre formule"]
pat=re.compile('|'.join(pats))
files=sorted(glob.glob(REPO+'/.claude/rules/*.md'))+[REPO+'/CLAUDE.md',REPO+'/.claude/feuille-de-route.md']
out=[]
for f in files:
    relf=os.path.relpath(f,REPO); base=os.path.basename(f)
    for i,x in enumerate(open(f,encoding='utf-8').read().split('\n'),1):
        ms=list(pat.finditer(x))
        if not ms: continue
        k1=(relf,i); k2=(base,i)
        status='PROP' if k1 in prop else ('REL' if k1 in rel else ('KEPT' if k2 in kept else 'MISSING'))
        if status=='MISSING':
            ctx=' || '.join(x[max(0,m.start()-60):m.end()+50] for m in ms[:3])
            out.append(f"{relf}:{i}: {ctx}")
print('\n'.join(out))
