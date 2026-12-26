import re,sys
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
S=P+'/sortie/etablissement'
src_dir=sys.argv[1]; out=sys.argv[2]; names=sys.argv[3].split(',')
cur=['factures.md','factures.ecrans.md','factures.ecrans-2.md','factures.donnees.md','factures.donnees-2.md','factures.donnees-3.md','factures.donnees-4.md','factures.tables-proposees.json','factures.noms.tsv']
def corps(t):
    if t.startswith('---'):
        t=t.split('\n---',1)[1]
    return t
def norm(x): return re.sub(r'\s+',' ',x).strip()
C=norm('\n'.join(corps(open(f'{S}/{n}',encoding='utf-8').read()) for n in cur))
Cl=set(l.strip() for l in '\n'.join(corps(open(f'{S}/{n}',encoding='utf-8').read()) for n in cur).split('\n'))
o=open(out,'w',encoding='utf-8'); nl=0; nm=0; tot=0
for n in names:
    for i,l in enumerate(corps(open(f'{src_dir}/{n}',encoding='utf-8').read()).split('\n'),1):
        s=l.strip()
        if not s: continue
        tot+=1
        if s in Cl: continue
        nl+=1
        segs=[x for x in re.split(r'\s*\|\s*|\s+;\s+|(?<=[a-zé\)»`])\.\s+|\s*:\s+(?=[A-ZÀ-Ü«])|, (?=et |puis )|\s+—\s+',s) if len(norm(x))>12]
        manq=[x for x in segs if norm(x).strip('-*. ') not in C]
        if manq:
            nm+=1
            o.write(f'##### {n}:{i}\nLIGNE: {s[:2500]}\n')
            for x in manq: o.write(f'  MANQUE: {x}\n')
print('lignes',tot,'changees',nl,'avec segments manquants',nm)
