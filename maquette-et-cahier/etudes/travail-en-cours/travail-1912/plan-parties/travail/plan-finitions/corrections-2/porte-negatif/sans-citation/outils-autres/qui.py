import csv, sys
B='/tmp/claude-0/s/776445562285/scratchpad/historique/parties/boutons-par-ecran.tsv'
with open(B,encoding='utf-8') as f:
    rows=list(csv.DictReader(f,delimiter='\t'))
for q in sys.argv[1:]:
    print('==',q)
    seen=set()
    for r in rows:
        if q in r['cible'] and r['écran'][:len(q)]!=q:
            k=(r['écran'][:50],r['libellé du bouton'][:40],r['cible'][:60])
            if k in seen: continue
            seen.add(k)
            print('  ',r['partie de l’écran'],'|',r['écran'][:55],'|',r['libellé du bouton'][:40],'->',r['cible'][:60])
