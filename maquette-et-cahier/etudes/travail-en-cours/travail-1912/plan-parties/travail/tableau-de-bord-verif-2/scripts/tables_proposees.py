import json, csv, re
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
R='/home/user/piliqiediteur/.claude/rules/'
d=json.load(open(f'{P}/sortie/etablissement/tableau-de-bord.tables-proposees.json',encoding='utf-8'))
parties=json.load(open(f'{P}/donnees/parties.json',encoding='utf-8'))['parties']
pids=set(parties.keys()) if isinstance(parties,dict) else set(p['id'] for p in parties)
tpp={}
rows=list(csv.reader(open(f'{P}/donnees/tables-par-partie.tsv',encoding='utf-8'),delimiter='\t'))
print('entete tables-par-partie:',rows[0])
for r in rows[1:]:
    tpp.setdefault(r[0],[]).append(r)
lignes={r['id']:r for r in csv.DictReader(open(f'{P}/donnees/lignes-regles.tsv',encoding='utf-8'),delimiter='\t')}
seen=set()
for e in d:
    t=e['table']; f,n=e['regle'].split(':'); n=int(n)
    txt=open(R+f,encoding='utf-8').read().split('\n')[n-1]
    ok_ext = e['extrait'] in txt
    ok_tsv = e['extrait'] in lignes.get(e['regle'],{}).get('texte','')
    ok_p = e['partie_proprietaire'] in pids
    known = tpp.get(t)
    cs=e.get('colonne_seule',False)
    key=(t, cs, e['colonnes'][:30])
    dup = key in seen; seen.add(key)
    varchar = 'varchar' in e['colonnes']
    print(f"{t:40s} cs={cs!s:5s} regle={e['regle']:45s} extrait_disque={ok_ext} extrait_tsv={ok_tsv} partie_ok={ok_p} connue={[(k[1:] ) for k in known] if known else None} varchar={varchar}")
