import re,glob
S='/tmp/claude-0/s/776445562285/scratchpad/plan-parties/sortie/etablissement/'
V='/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/tableau-de-bord-verif-1/essai.sortie.txt'
t=open(V,encoding='utf-8').read()
bl={}
for b in re.split(r'^### ',t,flags=re.M)[1:]:
    code=b.split()[0]
    bl[code]=set(re.findall(r'(?:using|Bitmap Index Scan on) (\w+)',b))
codes=sorted(bl,key=len,reverse=True)
pb=0; vus=0
for f in sorted(glob.glob(S+'tableau-de-bord*.md')):
    if 'relecture' in f or 'corrections' in f: continue
    for i,l in enumerate(open(f,encoding='utf-8'),1):
        cs=[c for c in codes if re.search(r'(?<![\w.])'+re.escape(c)+r'(?![\w.])',l)]
        if not cs: continue
        idx=set(re.findall(r'`?(\w+_(?:idx|unique|cle_unique|pkey))`?',l))
        if not idx: continue
        dans=set().union(*[bl[c] for c in cs])
        manque=[x for x in idx if x not in dans]
        vus+=1
        if manque:
            pb+=1
            print(f'{f.split("/")[-1]}:{i} codes={cs} absents du plan={manque}')
            print('    ',l.strip()[:300])
print('lignes avec code et index :',vus,'; lignes à examiner :',pb)
