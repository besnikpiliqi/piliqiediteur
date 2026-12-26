import re
from collections import Counter
O='/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/tableau-de-bord-correction-2/avant-origine/'
S='/tmp/claude-0/s/776445562285/scratchpad/plan-parties/sortie/etablissement/'
def sections(txt):
    d={};cur=None
    for l in txt.split('\n'):
        if l.startswith('### '):
            cur=l.strip(); d[cur]=[]
        elif l.startswith('## '):
            cur=None
        elif cur and l.strip():
            d[cur].append(l.strip())
    return d
o=sections(open(O+'tableau-de-bord.ecrans.md',encoding='utf-8').read())
f={}
for fn in ['tableau-de-bord.ecrans.md','tableau-de-bord.ecrans-2.md']:
    f.update(sections(open(S+fn,encoding='utf-8').read()))
print('sections origine',len(o),'finales',len(f))
print('absentes:',[k for k in o if k not in f])
print('nouvelles:',[k for k in f if k not in o])
for k in o:
    if k not in f: continue
    co=Counter(o[k]); cf=Counter(f[k])
    lost=co-cf; new=cf-co
    if lost or new:
        print('##',k)
        for x in lost.elements(): print('  -',x[:300])
        for x in new.elements(): print('  +',x[:300])
# count buttons
def count(d):
    tot=0
    for k,v in d.items():
        for l in v:
            m=re.match(r'- ([A-Z][0-9A-Za-z·/\-]*) \((\d+)\)',l)
            if m: tot+=int(m.group(2))
    return tot
print('boutons (somme des (n)) origine',count(o),'final',count(f))
