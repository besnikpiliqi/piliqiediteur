import json, csv, re
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
R='/home/user/piliqiediteur/.claude/rules/'
d=json.load(open(P+'/sortie/societe/charges.tables-proposees.json',encoding='utf-8'))
parties=json.load(open(P+'/donnees/parties.json',encoding='utf-8'))
ids=set()
if isinstance(parties,dict):
    if 'parties' in parties: ids=set(parties['parties'].keys())
    else: ids=set(parties.keys())
else: ids={p['id'] for p in parties}
tpp={}
for line in open(P+'/donnees/tables-par-partie.tsv',encoding='utf-8'):
    c=line.rstrip('\n').split('\t')
    if len(c)>=2: tpp.setdefault(c[0],[]).append(c[1:])
print('colonnes tables-par-partie exemple', open(P+'/donnees/tables-par-partie.tsv',encoding='utf-8').readline().strip())
for e in d:
    f,l=e['regle'].split(':')
    ligne=open(R+f,encoding='utf-8').read().split('\n')[int(l)-1]
    ok=e['extrait'] in ligne
    print(e['table'], '| extrait mot pour mot:', ok, '| partie existe:', e['partie_proprietaire'] in ids, '| deja connue:', tpp.get(e['table']), '| colonne_seule:', e.get('colonne_seule'))
