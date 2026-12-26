import json,re,unicodedata,glob,os,collections
R='/tmp/claude-0/s/776445562285/scratchpad/'
def n(t): return re.sub(r'[^a-z0-9]+',' ',''.join(c for c in unicodedata.normalize('NFD',t.lower().replace('œ','oe')) if not unicodedata.combining(c)))
STOP=set('de du des le la les un une et ou a au aux en sur par pour dans avec sans ce cette ces votre vos son sa ses leur que qui est sont ne pas plus champ choix case liste facultatif facultative obligatoire si vous nous il elle etre tout toute tous toutes chaque autre select textarea eur'.split())
def st(w): return re.sub(r'(ement|ation|ees|ee|es|er|e|s|x)$','',w)
def mots(t): return {st(w) for w in n(t).split() if len(w)>2 and w not in STOP and not w.isdigit()}
T={};COL={}
for f in glob.glob(R+'plan-parties/tables/*.md'):
    k=os.path.basename(f)[:-3]; rows=[l.split('|') for l in open(f,encoding='utf-8') if re.match(r'\| [a-z_0-9]+ \|',l)]
    COL[k]=[(r[1].strip(),r[2].strip(),r[5].strip() if len(r)>5 else '') for r in rows]
    T[k]=set().union(*[mots(a.replace('_',' ')+' '+b+' '+c) for a,b,c in COL[k]]) if rows else set()
FILTRE=re.compile(r'code de votre application|mot de passe|^chiffre \d|comparer avec|par page|rechercher|chercher|select: (période|mois|vue|établissement|année|statut|état)$|^\?$|confirmez-le|adresse e-mail de contact|adresse e-mail professionnelle',re.I)
D=json.load(open(R+'verif-oublis/champs.json',encoding='utf-8'))
P=collections.OrderedDict();seen=set();tot=0
for b in D:
    M=set().union(*[T.get(t,set()) for t in b['tables']]) if b['tables'] else set()
    man=[]
    for c in b['champs']:
        lab=re.sub(r'^(champ|choix|case|liste)\s*:\s*','',c); tot+=1
        if FILTRE.search(lab): continue
        m=mots(lab[:60])
        if not m or len(m&M)>=max(1,0.75*len(m)): continue
        k=(b['partie'],lab)
        if k in seen: continue
        seen.add(k); man.append(lab[:70])
    if man: P.setdefault(b['partie'],[]).append((b,man))
print(tot,sum(len(m) for v in P.values() for _,m in v),sum(len(v) for v in P.values()),len(P))
def ecrire(nom,parties):
    with open(R+'verif-oublis/'+nom,'w',encoding='utf-8') as g:
        for p in parties:
            g.write(f'\n# {p}\n'); ts=[]
            for b,m in P[p]:
                g.write(f"- « {b['bouton']} » ({', '.join(b['vus'][:2])}) → {', '.join(b['tables'])}\n  {' ; '.join(m)}\n")
                ts+=b['tables']
    return os.path.getsize(R+'verif-oublis/'+nom)
L=list(P); tailles=[(p,sum(len(m) for _,m in P[p])) for p in L]; tot=sum(t for _,t in tailles)
g=[[],[],[]]; s=[0,0,0]
for p,t in sorted(tailles,key=lambda x:-x[1]):
    i=s.index(min(s)); g[i].append(p); s[i]+=t
for i in range(3): print(i+1,s[i],ecrire(f'tri2-{i+1}.md',sorted(g[i])))
