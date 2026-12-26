import os, re, difflib, sys
B='/tmp/claude-0/s/776445562285/scratchpad/plan-parties/'
orig=B+'travail/tableau-de-bord-correction-2/avant-origine/'
cur=B+'sortie/etablissement/'
curfiles=['tableau-de-bord.md','tableau-de-bord.ecrans.md','tableau-de-bord.ecrans-2.md','tableau-de-bord.donnees.md','tableau-de-bord.donnees-2.md','tableau-de-bord.noms.tsv','tableau-de-bord.tables-proposees.json']
curlines=[]
for f in curfiles:
    for l in open(cur+f).read().split('\n'):
        if l.strip(): curlines.append((f,l.strip()))
curset=set(l for _,l in curlines)
alltext='\n'.join(l for _,l in curlines)
miss=[]
for f in ['tableau-de-bord.md','tableau-de-bord.ecrans.md','tableau-de-bord.donnees.md']:
    for i,l in enumerate(open(orig+f).read().split('\n'),1):
        s=l.strip()
        if not s or s in curset: continue
        if s.startswith('---') or s.startswith('paths:') or s.startswith('- "') : continue
        miss.append((f,i,s))
print(len(miss),'lignes non retrouvees telles quelles')
for f,i,s in miss:
    # best match
    best=max(curlines,key=lambda x: difflib.SequenceMatcher(None,s,x[1],autojunk=False).quick_ratio())
    r=difflib.SequenceMatcher(None,s,best[1],autojunk=False).ratio()
    print(f'## {f}:{i} ratio={r:.2f} -> {best[0]}')
    print('  AVANT:',s[:400])
    print('  APRES:',best[1][:400])
