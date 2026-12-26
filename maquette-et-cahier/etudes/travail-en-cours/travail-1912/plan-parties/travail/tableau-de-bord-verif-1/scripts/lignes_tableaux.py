import os, re, sys, difflib
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
A=P+'/travail/tableau-de-bord-correction-2/avant-origine/'
src=[A+'tableau-de-bord.md',A+'tableau-de-bord.donnees.md',A+'tableau-de-bord.ecrans.md']
dst=[P+'/sortie/etablissement/tableau-de-bord'+s for s in ['.md','.ecrans.md','.ecrans-2.md','.donnees.md','.donnees-2.md']]
rows={}
for f in dst:
    for l in open(f,encoding='utf-8').read().split('\n'):
        if l.startswith('|') and not l.startswith('|---'):
            k=l.split('|')[1].strip()
            rows.setdefault(k,[]).append((os.path.basename(f),l))
def cellules(l): return [c.strip() for c in l.strip().strip('|').split('|')]
for f in src:
    for i,l in enumerate(open(f,encoding='utf-8').read().split('\n'),1):
        if not (l.startswith('|') and not l.startswith('|---')): continue
        k=l.split('|')[1].strip()
        cands=rows.get(k,[])
        if any(c[1]==l for c in cands): continue
        print(f'### {os.path.basename(f)}:{i} clé={k[:80]!r} candidats={len(cands)}')
        if not cands: print('  AVANT:',l); print('  AUCUNE LIGNE APRÈS'); continue
        c=cands[0]
        co=cellules(l); cn=cellules(c[1])
        if len(co)!=len(cn): print('  NB CELLULES',len(co),len(cn))
        for j,(a,b) in enumerate(zip(co,cn)):
            if a!=b:
                # mots disparus
                wa=re.findall(r"[\w’'`_.()-]+",a); wb=set(re.findall(r"[\w’'`_.()-]+",b))
                perdus=[w for w in wa if w not in wb]
                print(f'  col{j} AVANT:',a); print(f'  col{j} APRES:',b); print('   mots absents après:',perdus)
