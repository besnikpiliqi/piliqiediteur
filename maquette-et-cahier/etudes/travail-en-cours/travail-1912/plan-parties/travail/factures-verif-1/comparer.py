import re,glob,os,sys
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
O=P+'/travail/factures-correction-2/avant-origine'
S=P+'/sortie/etablissement'
def corps(t):
    if t.startswith('---'):
        t=t.split('\n---',1)[1]
    return t
names=['factures.md','factures.ecrans.md','factures.donnees.md','factures.donnees-2.md','factures.donnees-3.md']
cur=['factures.md','factures.ecrans.md','factures.ecrans-2.md','factures.donnees.md','factures.donnees-2.md','factures.donnees-3.md','factures.donnees-4.md']
C='\n'.join(corps(open(f'{S}/{n}',encoding='utf-8').read()) for n in cur)
Cl=set(l.strip() for l in C.split('\n'))
tot=0;miss=[]
for n in names:
    for i,l in enumerate(corps(open(f'{O}/{n}',encoding='utf-8').read()).split('\n')):
        s=l.strip()
        if not s: continue
        tot+=1
        if s not in Cl: miss.append((n,i,s))
print('lignes origine',tot,'absentes telles quelles',len(miss))
out=open(P+'/travail/factures-verif-1/lignes-changees.txt','w',encoding='utf-8')
for n,i,s in miss: out.write(f'{n}\t{i}\t{s}\n')
