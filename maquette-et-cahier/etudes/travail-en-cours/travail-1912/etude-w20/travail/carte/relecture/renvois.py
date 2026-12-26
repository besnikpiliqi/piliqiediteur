import json, os, re, glob, sys
REPO='/home/user/piliqiediteur'
d=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/carte/propositions-regles.json'))
def load_all(apply):
    files={}
    for f in sorted(glob.glob(REPO+'/.claude/rules/*.md'))+[REPO+'/CLAUDE.md',REPO+'/.claude/feuille-de-route.md']:
        rel=os.path.relpath(f,REPO)
        L=open(f,encoding='utf-8').read().split('\n')
        if apply:
            for p in d:
                if p['fichier']==rel and p['ligne']!='fin': L[int(p['ligne'])-1]=p['nouveau']
            fins=[p['nouveau'] for p in d if p['fichier']==rel and p['ligne']=='fin']
            if fins:
                while L and L[-1]=='': L.pop()
                L+=fins+['']
        files[rel]=L
    return files
def norm(s): return s.replace('\u2019',"'").strip()
def index(files):
    titles={}; starts={}
    for rel,L in files.items():
        st=[]
        for x in L:
            m=re.match(r'^#\s+(.*)$',x)
            if m: titles.setdefault(norm(m.group(1)),[]).append(rel)
            m=re.match(r'^\s*(?:-|\d+\.)\s+(?:\*\*)?(.*)$',x)
            if m: st.append(norm(m.group(1)))
            m=re.match(r'^#+\s+(.*)$',x)
            if m: st.append(norm(m.group(1)))
        starts[rel]=st
    return titles,starts
Q=r"«\s?([^«»]+?)\s?»"
def check(files):
    titles,starts=index(files)
    bad=set()
    for rel,L in files.items():
        for i,x in enumerate(L,1):
            for m in re.finditer(r"(voir|ci-dessus,|ci-dessous,)\s+((?:«[^«»]+»(?:,\s*)?)+)",x):
                kind=m.group(1); qs=[norm(q) for q in re.findall(Q,m.group(2))]
                if kind=='voir':
                    if not qs: continue
                    t=qs[0]
                    if t in titles:
                        tgt=titles[t]
                        for y in qs[1:]:
                            ok=any(any(s.startswith(y) for s in starts[r]) for r in tgt)
                            if not ok: bad.add((rel,i,t,y))
                    else:
                        # maybe it's an anchor in same file
                        ok=any(s.startswith(t) for s in starts[rel])
                        if not ok: bad.add((rel,i,t,''))
                else:
                    for y in qs:
                        if not any(s.startswith(y) for s in starts[rel]): bad.add((rel,i,'(meme fichier)',y))
    return bad
b0=check(load_all(False)); b1=check(load_all(True))
key=lambda s:{(a,c,e) for a,_,c,e in s}
new=[x for x in sorted(b1) if (x[0],x[2],x[3]) not in key(b0)]
print('avant',len(b0),'apres',len(b1),'nouveaux',len(new))
for x in new: print(x)
print('--- disparus')
for x in sorted(b0):
    if (x[0],x[2],x[3]) not in key(b1): print(x)
