import re, os
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
O=P+'/travail/factures-correction-2/avant-origine'
S=P+'/sortie/etablissement'
def rd(p): return open(p,encoding='utf-8').read()
orig={n:rd(f'{O}/{n}') for n in ['factures.md','factures.ecrans.md','factures.donnees.md','factures.donnees-2.md','factures.donnees-3.md'] if os.path.exists(f'{O}/{n}')}
cur='\n'.join(rd(f'{S}/{n}') for n in os.listdir(S) if n.startswith('factures.') and (n.endswith('.md') and 'relecture' not in n and 'correction' not in n))
def norm(s):
    s=s.replace('`','').replace('’',"'").replace('\u202f',' ').replace('\xa0',' ').lower()
    return re.sub(r'\s+',' ',s)
C=norm(cur)
def mots(s): return [w for w in re.findall(r"[a-z0-9_àâçéèêëîïôûùüÿœ]+", norm(s)) if len(w)>4]
Cm=set(re.findall(r"[a-z0-9_àâçéèêëîïôûùüÿœ]+", C))
items=[]
# section 5 et 7 de factures.md d'origine
f=orig['factures.md']
for sec in ['## 5','## 7']:
    i=f.find(sec)
    if i<0: continue
    j=f.find('\n## ',i+3)
    for l in f[i:j].split('\n'):
        if l.startswith('|') and not l.startswith('|---'):
            items.append(('factures.md '+sec, l))
        elif l.strip().startswith('-'):
            for p in re.split(r' ; ', l): items.append(('factures.md '+sec, p))
# lignes Tests des fiches
for n,t in orig.items():
    for l in t.split('\n'):
        if re.match(r'^- (Tests|Tests communs)', l) or 'Tests en navigateur' in l:
            for p in re.split(r' ; |\. ', l): items.append((n+' Tests', p))
out=[]
for src,p in items:
    ms=mots(p)
    if not ms: continue
    absent=[w for w in set(ms) if w not in Cm]
    exact = norm(p.strip(' -|;.')) in C
    if not exact and absent:
        out.append(f'[{src}] absents={sorted(absent)} :: {p.strip()[:260]}')
print(len(items),'éléments ;', len(out),'avec des mots absents des fichiers actuels')
print('\n'.join(out))
print('=== recouvrement par ligne actuelle (meilleure ligne) < 0.7')
lines=[set(re.findall(r"[a-z0-9_àâçéèêëîïôûùüÿœ]+", norm(l))) for l in cur.split('\n') if len(l)>20]
n=0
for src,p in items:
    ms=set(mots(p))
    if len(ms)<3: continue
    best=max(len(ms & L)/len(ms) for L in lines)
    if best<0.7:
        n+=1; print(f'{best:.2f} [{src}] {p.strip()[:300]}')
print(n)
