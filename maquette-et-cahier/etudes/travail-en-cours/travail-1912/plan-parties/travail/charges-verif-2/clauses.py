import re, sys, os
sys.path.insert(0,'')
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
AV=P+'/travail/charges-correction-2/avant-origine'
AP=P+'/sortie/societe'
NOMS=['charges.md','charges.ecrans.md','charges.ecrans-2.md','charges.donnees.md','charges.donnees-2.md','charges.donnees-3.md','charges.donnees-4.md']
def lire(d):
    out=[]
    for n in NOMS:
        f=os.path.join(d,n)
        if os.path.exists(f):
            x=open(f,encoding='utf-8').read()
            if x.startswith('---'):
                x=x.split('\n---',1)[1]
            out.append((n,x))
    return out
def norm(s):
    s=s.lower()
    s=re.sub(r'[`*«»"()\[\]|]',' ',s)
    s=re.sub(r'\s+',' ',s).strip()
    return s
def mots(s):
    return set(w for w in re.findall(r"[\w'’.:-]+",norm(s)) if len(w)>2)
A=lire(AV); B=lire(AP)
btext=norm(' '.join(x for _,x in B))
bmots=set()
for _,x in B: bmots|=mots(x)
seuil=float(sys.argv[1]) if len(sys.argv)>1 else 0.8
res=[]
for n,x in A:
    for li,line in enumerate(x.split('\n')):
        for c in re.split(r' ; |\. (?=[A-ZÀ-Ü«`])|\| ',line):
            c=c.strip()
            if len(c)<25: continue
            if norm(c) in btext: continue
            m=mots(c)
            if not m: continue
            cov=len(m&bmots)/len(m)
            manque=sorted(m-bmots)
            if cov<seuil or manque:
                res.append((n,li,cov,c,manque))
for n,li,cov,c,manque in res:
    if manque:
        print(f'{n}:{li} cov={cov:.2f} MANQUE={manque}\n    {c[:400]}')
