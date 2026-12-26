import json,re,unicodedata,glob,os,collections
R='/tmp/claude-0/s/776445562285/scratchpad/'
def n(t): return re.sub(r'[^a-z0-9]+',' ',''.join(c for c in unicodedata.normalize('NFD',t.lower().replace('œ','oe')) if not unicodedata.combining(c)))
STOP=set('de du des le la les un une et ou a au aux en sur par pour dans avec sans ce cette ces votre vos son sa ses leur que qui est sont ne pas plus champ choix case liste mois jour facultatif facultative obligatoire optionnel si vous nous il elle son avez etre tout toute tous toutes chaque autre autres'.split())
def mots(t): return {w[:5] for w in n(t).split() if len(w)>2 and w not in STOP and not w.isdigit()}
T={}
for f in glob.glob(R+'plan-parties/tables/*.md'):
    T[os.path.basename(f)[:-3]]=mots(open(f,encoding='utf-8').read())
D=json.load(open(R+'verif-oublis/champs.json',encoding='utf-8'))
out=[];tot=0;seen=set()
for b in D:
    ts=[t for t in b['tables']]
    M=set().union(*[T.get(t,set()) for t in ts]) if ts else set()
    man=[]
    for c in b['champs']:
        lab=re.sub(r'^(champ|choix|case|liste|bouton radio)\s*:\s*','',c if isinstance(c,str) else c.get('nom') or c.get('libelle') or str(c)); tot+=1
        m=mots(lab)
        if not m: continue
        if not (m&M):
            k=(b.get('partie'),lab)
            if k in seen: continue
            seen.add(k); man.append(lab)
    if man: out.append((b,man))
print(tot,'champs ;',sum(len(m) for _,m in out),'sans mot commun ;',len(out),'boutons')
with open(R+'verif-oublis/tri.md','w',encoding='utf-8') as g:
    p=None
    for b,m in out:
        if b.get('partie')!=p: p=b.get('partie'); g.write(f'\n# {p}\n')
        g.write(f"- « {b.get('bouton')} » [{', '.join(b['tables'])}] ({', '.join(map(str,(b.get('ecrans') or [])[:2]))}) : {' ; '.join(m)}\n")
