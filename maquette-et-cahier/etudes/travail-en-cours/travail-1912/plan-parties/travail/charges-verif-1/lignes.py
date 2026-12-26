import re, os, difflib, sys
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
A=f'{P}/travail/charges-correction-2/avant-origine'
S=f'{P}/sortie/societe'
noms=['charges.md','charges.ecrans.md','charges.ecrans-2.md','charges.donnees.md','charges.donnees-2.md','charges.donnees-3.md','charges.donnees-4.md']
def lignes(d):
    out=[]
    for n in noms:
        f=f'{d}/{n}'
        if not os.path.exists(f): continue
        x=open(f,encoding='utf-8').read()
        if x.startswith('---'): x=x.split('\n---',1)[1]
        for i,l in enumerate(x.split('\n'),1):
            if l.strip(): out.append((n,i,l.strip()))
    return out
av=lignes(A); ap=lignes(S)
apset=set(l for _,_,l in ap)
aplist=[l for _,_,l in ap]
seuil=float(sys.argv[1]) if len(sys.argv)>1 else 0.0
cnt=0
for n,i,l in av:
    if l in apset: continue
    # best match
    best=max(aplist,key=lambda b: difflib.SequenceMatcher(None,l,b,autojunk=False).quick_ratio() if abs(len(b)-len(l))<len(l) else 0)
    r=difflib.SequenceMatcher(None,l,best,autojunk=False).ratio()
    cnt+=1
    print(f'### {n}:{i} ratio={r:.2f} len={len(l)}')
print('changed lines:',cnt, 'of', len(av))
