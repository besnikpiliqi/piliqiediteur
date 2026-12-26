import re
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
def lire(f):
    res={}; cur=None
    for l in open(f,encoding='utf-8'):
        m=re.match(r'^### (\S+)',l)
        if m: cur=m.group(1); continue
        if l.startswith('## '): cur=None
        if cur and l.startswith('- Boutons'):
            res[cur]=l.strip()
        if cur and (l.startswith('- Pages') or l.startswith('- Page')):
            res[cur+' pages']=l.strip()
    return res
a=lire(P+'/travail/factures-correction-2/avant-origine/factures.ecrans.md')
b=lire(P+'/sortie/etablissement/factures.ecrans-2.md')
print(len(a),len(b))
for k in a:
    if k not in b: print('ABSENT',k); continue
    if a[k]!=b[k]: print('DIFF',k,'\n  A:',a[k][:500],'\n  B:',b[k][:500])
tot=0
for k,v in b.items():
    m=re.match(r'- Boutons \((\d+)\)',v)
    if m: tot+=int(m.group(1))
print('total boutons', tot)
