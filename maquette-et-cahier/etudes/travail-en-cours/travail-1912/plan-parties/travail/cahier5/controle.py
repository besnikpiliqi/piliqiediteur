import re,sys,os,collections
p=sys.argv[1]; REG=sys.argv[2]; CL=sys.argv[3]
s=open(p,encoding='utf-8').read(); L=s.split('\n')
end=next(i for i,l in enumerate(L) if l.startswith('## 4. '))
# 1 mots anciens
pat=r"formules?_abonnement|formules_societe|FormuleDeLa|\bÉtendue\b|dans la Complète|hors (de la )?Complète|\bEssentielle\b|formule propre|formules? publiques?|Changer votre formule|baisse de formule|0,20 €|vends moi|Entrée : TA|À revoir après|relevé des lots|écart \d+ de 4|\(4\.\d, |sections en 4\.4|vue miroir|Mon cabinet »|CLIENT-PAS-SUR"
lot=''
for i,l in enumerate(L,1):
    m=re.match(r'#### (\w+)',l); lot=m[1] if m else lot
    for m in re.finditer(pat,l): print('MOT',i,lot,l[max(0,m.start()-70):m.end()+70])
# 2 renvois 4.x 5.x
for i,l in enumerate(L,1):
    for m in re.finditer(r'(?<![\d.\w§,/«] )(?<![\d.\w§])\(?[45]\.\d\)?(?![\d.,x])(?! ?[€%k])',l):
        c=l[max(0,m.start()-40):m.end()+30]
        if re.search(r'Opus|Sonnet|ASVS|pest|§ ?4',c) or l.startswith('### '): continue
        print('RENVOI',i,c)
# 3 fichiers de règles cités
txt='\n'.join(L[:end])
for f in sorted(os.listdir(REG)):
    if f.endswith('.md') and f'`{f}`' not in txt: print('NON CITÉ',f)
# 4 lots et suite
heads=re.findall(r'^#### (\w+) · ([^\n]*)',s,re.M); hs=[h for h,_ in heads]
print('lots',len(hs),'doublons',[h for h,c in collections.Counter(hs).items() if c>1])
suite=next(l for l in L if '→' in l and l.count('→')>40); o=re.findall(r'\b(?:L\d+|CT\d)\b',suite)
print('dans titres pas suite',[h for h,t in heads if h not in o and 'retiré' not in t],'dans suite pas titres',[x for x in o if x not in hs])
# 5 citations §
puces={}
def lire(f):
    if f in puces: return puces[f]
    q=CL if f=='CLAUDE.md' else os.path.join(REG,f)
    if f=='.claude/feuille-de-route.md': q=os.path.join(REG,'..','feuille-de-route.md')
    puces[f]=open(q,encoding='utf-8').read() if os.path.exists(q) else None
    return puces[f]
abs_=collections.Counter(); nb=0; lot=''
for i,l in enumerate(L[:end],1):
    m=re.match(r'#### (\w+)',l); lot=m[1] if m else lot
    for m in re.finditer(r'`([\w.\-/]+\.md)`(?: ?:|, )((?:[^`]|`(?![\w.\-/]+\.md`))*)',l):
        t=lire(m[1])
        if t is None: continue
        for c in re.finditer(r'« ([^«»]+?) » ?(?:\(§[\d.]+\))?',m[2]):
            nb+=1; c0=re.sub(r'[ ….]+$','',c[1]).strip()
            if c0.lower() not in re.sub(r'\*\*|`','',t).lower() and c0.lower() not in t.lower(): abs_[(lot,m[1],c0[:80])]+=1
print('citations',nb,'absentes',len(abs_))
g=collections.Counter(k[1] for k in abs_); print(g.most_common(60))
import json; json.dump([list(k) for k in abs_],open('/dev/shm/c5/absentes.json','w'),ensure_ascii=False)
