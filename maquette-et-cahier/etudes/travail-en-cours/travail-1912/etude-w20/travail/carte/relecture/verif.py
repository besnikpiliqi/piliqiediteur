import json, os, sys, collections
REPO='/home/user/piliqiediteur'
d=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/carte/propositions-regles.json'))
files={}
def load(f):
    if f not in files:
        files[f]=open(os.path.join(REPO,f),encoding='utf-8').read().split('\n')
    return files[f]
errs=[]
seen=collections.Counter()
fins=collections.defaultdict(list)
for i,p in enumerate(d):
    f=p['fichier']; L=load(f)
    if p['ligne']=='fin':
        fins[f].append(p); 
        if p.get('ancien') not in (None,''): errs.append(('fin avec ancien',i,f))
        continue
    n=int(p['ligne']); seen[(f,n)]+=1
    if n<1 or n>len(L): errs.append(('hors fichier',i,f,n)); continue
    if L[n-1]!=p['ancien']:
        # find where
        where=[k+1 for k,x in enumerate(L) if x==p['ancien']]
        errs.append(('ancien different',i,f,n,where, p['ancien'][:80]))
    if p['nouveau'].strip()=='' : errs.append(('nouveau vide',i,f,n))
    if '\n' in p['nouveau']: errs.append(('saut de ligne dans nouveau',i,f,n))
for k,v in seen.items():
    if v>1: errs.append(('doublon',k,v))
print('erreurs:',len(errs))
for e in errs: print(e)
# apply
new={}
for f,L in files.items():
    L2=list(L)
    for p in d:
        if p['fichier']==f and p['ligne']!='fin':
            L2[int(p['ligne'])-1]=p['nouveau']
    # append fin lines: before trailing empty line?
    if fins[f]:
        tail=[]
        while L2 and L2[-1]=='': tail.append(L2.pop())
        for p in fins[f]: L2.append(p['nouveau'])
        L2+=tail
    new[f]=L2
os.makedirs('sim',exist_ok=True)
for f,L2 in new.items():
    s='\n'.join(L2)
    old='\n'.join(files[f])
    print(f"{len(old):6d} -> {len(s):6d}  {'TROP' if len(s)>=40000 else ''} {f}")
    out=os.path.join('sim',f.replace('/','__'))
    open(out,'w',encoding='utf-8').write(s)
