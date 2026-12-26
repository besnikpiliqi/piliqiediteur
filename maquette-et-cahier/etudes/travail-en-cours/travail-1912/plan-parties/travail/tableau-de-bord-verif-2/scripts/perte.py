import sys, difflib, re
O='/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/tableau-de-bord-correction-2/avant-origine/'
S='/tmp/claude-0/s/776445562285/scratchpad/plan-parties/sortie/etablissement/'
orig=['tableau-de-bord.md','tableau-de-bord.ecrans.md','tableau-de-bord.donnees.md']
fin=['tableau-de-bord.md','tableau-de-bord.ecrans.md','tableau-de-bord.ecrans-2.md','tableau-de-bord.donnees.md','tableau-de-bord.donnees-2.md','tableau-de-bord.noms.tsv','tableau-de-bord.tables-proposees.json']
flines=[]
for f in fin:
    for i,l in enumerate(open(S+f,encoding='utf-8').read().split('\n'),1):
        if l.strip(): flines.append((f,i,l.strip()))
fset=set(x[2] for x in flines)
ftext='\n'.join(x[2] for x in flines)
n=0
for f in orig:
    for i,l in enumerate(open(O+f,encoding='utf-8').read().split('\n'),1):
        s=l.strip()
        if not s or s in fset: continue
        # table rows: compare cells
        n+=1
        best=difflib.get_close_matches(s,[x[2] for x in flines],n=1,cutoff=0.0)
        r=difflib.SequenceMatcher(None,s,best[0]).ratio() if best else 0
        print(f'=== {f}:{i} ratio={r:.2f}')
        print('O:',s)
        if best:
            loc=[x for x in flines if x[2]==best[0]][0]
            print(f'F({loc[0]}:{loc[1]}):',best[0])
print('lignes changees',n, file=sys.stderr)
