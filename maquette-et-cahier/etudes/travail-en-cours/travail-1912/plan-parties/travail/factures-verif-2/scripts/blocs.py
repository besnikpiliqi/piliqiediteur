import re
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
def blocs(f):
    res={}; cur=None
    for l in open(f,encoding='utf-8'):
        m=re.match(r'^### (\S+)',l)
        if m: cur=m.group(1); res[cur]=[]; continue
        if l.startswith('## '): cur=None
        if cur and l.strip(): res[cur].append(l.strip())
    return res
a=blocs(P+'/travail/factures-correction-2/avant-origine/factures.ecrans.md')
b=blocs(P+'/sortie/etablissement/factures.ecrans-2.md')
for k in a:
    if k not in b: continue
    ma=[x for x in a[k] if x not in b[k]]
    mb=[x for x in b[k] if x not in a[k]]
    if ma or mb:
        print('=====',k)
        for x in ma: print('  AVANT:',x[:600])
        for x in mb: print('  APRES:',x[:600])
