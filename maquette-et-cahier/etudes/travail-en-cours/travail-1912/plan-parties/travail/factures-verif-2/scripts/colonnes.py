import re,sys
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
def fiches(files):
    res={}
    for f in files:
        cur=None
        for l in open(f,encoding='utf-8'):
            m=re.match(r'^###\s+([a-z_0-9]+)\b',l)
            if m: cur=m.group(1); res.setdefault(cur,set()); continue
            if l.startswith('## ') or (l.startswith('### ') and not m): cur=None; continue
            if cur and l.startswith('|') and not l.startswith('|---') and not l.startswith('| Colonne') and not l.startswith('| colonne'):
                c=l.split('|')[1].strip()
                for n in re.split(r',\s*',c):
                    n=re.sub(r'\s*\(.*?\)','',n).strip(' `')
                    if n: res[cur].add(n)
    return res
O=P+'/travail/factures-correction-2/avant-origine/'
S=P+'/sortie/etablissement/'
a=fiches([O+'factures.donnees.md',O+'factures.donnees-2.md',O+'factures.donnees-3.md'])
b=fiches([S+x for x in ['factures.md','factures.donnees.md','factures.donnees-2.md','factures.donnees-3.md','factures.donnees-4.md']])
for t in sorted(a):
    if t not in b: print('FICHE ABSENTE',t,sorted(a[t])[:10]); continue
    miss=sorted(a[t]-b[t]); add=sorted(b[t]-a[t])
    print(t,len(a[t]),'->',len(b[t]),'manquent',miss,'ajoutées',add)
for t in sorted(set(b)-set(a)): print('NOUVELLE',t,len(b[t]))
