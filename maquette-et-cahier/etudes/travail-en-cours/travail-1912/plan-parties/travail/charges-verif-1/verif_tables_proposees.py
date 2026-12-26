import json, csv, sys
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
R='/home/user/piliqiediteur/.claude/rules'
parties=json.load(open(f'{P}/donnees/parties.json',encoding='utf-8'))['parties']
tc={r['table']:r['partie'] for r in csv.DictReader(open(f'{P}/donnees/tables-par-partie.tsv',encoding='utf-8'),delimiter='\t')}
for e in json.load(open(f'{P}/sortie/societe/charges.tables-proposees.json',encoding='utf-8')):
    f,n=e['regle'].rsplit(':',1)
    l=open(f'{R}/{f}',encoding='utf-8').read().split('\n')[int(n)-1]
    print(e['table'], '| extrait dans la ligne:', e['extrait'] in l, '| partie existe:', e['partie_proprietaire'] in parties,
          '| deja connue:', tc.get(e['table']), '| colonne_seule:', e.get('colonne_seule',False))
