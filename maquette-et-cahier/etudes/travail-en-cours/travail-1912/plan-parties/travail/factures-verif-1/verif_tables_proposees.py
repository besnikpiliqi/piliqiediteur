import json, csv, re
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
R='/home/user/piliqiediteur/.claude/rules'
d=json.load(open(P+'/sortie/etablissement/factures.tables-proposees.json',encoding='utf-8'))
parties=json.load(open(P+'/donnees/parties.json',encoding='utf-8'))['parties']
connues={}
for r in csv.DictReader(open(P+'/donnees/tables-par-partie.tsv',encoding='utf-8'),delimiter='\t'):
    connues[r['table']]=r['partie']
lignes={r['id']:r for r in csv.DictReader(open(P+'/donnees/lignes-regles.tsv',encoding='utf-8'),delimiter='\t')}
for e in d:
    t=e.get('table'); col=e.get('colonne')
    regle=e.get('regle'); ex=e.get('extrait'); prop=e.get('partie_proprietaire')
    f,l=regle.rsplit(':',1)
    txt=open(f'{R}/{f}',encoding='utf-8').read().split('\n')[int(l)-1]
    ok_ex = ex in txt
    tsv = lignes.get(regle,{}).get('texte','')
    ok_tsv = ex in tsv if tsv else None
    pb=[]
    if not ok_ex: pb.append('extrait absent de la ligne réelle')
    if ok_tsv is False: pb.append('extrait absent de lignes-regles.tsv')
    if prop not in parties: pb.append('partie inexistante '+str(prop))
    if col:
        if t not in connues and t not in [x.get('table') for x in d if not x.get('colonne')]:
            pb.append('table de la colonne inconnue')
        if t in connues and connues[t]!=prop: pb.append(f'table {t} à {connues[t]}, pas {prop}')
    else:
        if t in connues: pb.append(f'déjà connue ({connues[t]})')
    print(('OK ' if not pb else 'PB '), t, col or '', prop, regle, '|', '; '.join(pb), '| clés:', sorted(e.keys()))
