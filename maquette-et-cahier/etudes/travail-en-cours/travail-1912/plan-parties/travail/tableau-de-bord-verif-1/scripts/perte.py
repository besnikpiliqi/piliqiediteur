import difflib, glob, os, sys
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
A=P+'/travail/tableau-de-bord-correction-2/avant-origine/'
src=[A+'tableau-de-bord.md',A+'tableau-de-bord.donnees.md',A+'tableau-de-bord.ecrans.md']
dst=[P+'/sortie/etablissement/tableau-de-bord'+s for s in ['.md','.ecrans.md','.ecrans-2.md','.donnees.md','.donnees-2.md','.tables-proposees.json','.noms.tsv']]
nl=[]
for f in dst:
    for l in open(f,encoding='utf-8').read().split('\n'):
        if l.strip(): nl.append((os.path.basename(f),l))
ns=set(l for _,l in nl)
cible=sys.argv[1] if len(sys.argv)>1 else None
for f in src:
    if cible and cible not in f: continue
    for i,l in enumerate(open(f,encoding='utf-8').read().split('\n'),1):
        if not l.strip() or l in ns: continue
        best=max(nl,key=lambda x: difflib.SequenceMatcher(None,l,x[1],autojunk=False).quick_ratio())
        r=difflib.SequenceMatcher(None,l,best[1],autojunk=False).ratio()
        print(f'@@@@ {os.path.basename(f)}:{i} ratio={r:.2f} -> {best[0]}')
        print('AVANT:',l)
        print('APRES:',best[1])
        print()
