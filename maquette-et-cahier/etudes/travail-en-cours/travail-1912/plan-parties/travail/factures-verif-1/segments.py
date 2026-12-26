import re
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
S=P+'/sortie/etablissement'
cur=['factures.md','factures.ecrans.md','factures.ecrans-2.md','factures.donnees.md','factures.donnees-2.md','factures.donnees-3.md','factures.donnees-4.md','factures.tables-proposees.json']
def norm(x): return re.sub(r'\s+',' ',x).strip()
C=norm('\n'.join(open(f'{S}/{n}',encoding='utf-8').read() for n in cur))
res=[]
for l in open(P+'/travail/factures-verif-1/lignes-changees.txt',encoding='utf-8'):
    n,i,s=l.rstrip('\n').split('\t',2)
    segs=[x for x in re.split(r'\s*\|\s*|\s+;\s+|(?<=[a-zé\)»`])\.\s+|\s*:\s+(?=[A-ZÀ-Ü«])|, (?=et |puis )',s) if len(norm(x))>12]
    manq=[x for x in segs if norm(x).strip('-*. ') not in C]
    if manq:
        res.append((n,i,s,manq))
o=open(P+'/travail/factures-verif-1/segments-manquants.txt','w',encoding='utf-8')
for n,i,s,m in res:
    o.write(f'##### {n}:{i}\nLIGNE: {s[:3000]}\n')
    for x in m: o.write(f'  MANQUE: {x}\n')
print(len(res))
