import csv, json
from collections import Counter, defaultdict
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
H='/tmp/claude-0/s/776445562285/scratchpad/historique/parties'
ecr=list(csv.DictReader(open(f'{H}/ecrans-par-partie.tsv'),delimiter='\t'))
emap={e['chemin']:e for e in ecr}
lig=list(csv.DictReader(open(f'{P}/donnees/lignes-regles.tsv'),delimiter='\t'))
groups={}
for g in ['societe','cabinet','etablissement','autres']:
    groups[g]=json.load(open(f'{P}/decoupage/{g}.json'))
# screens of cabinet/charges-et-tva in cabinet.json
cab=groups['cabinet']
re_c={e['chemin']:e['partie'] for e in cab['ecrans']}
c=Counter()
for e in ecr:
    if e['partie proposée']=='cabinet/charges-et-tva':
        c[re_c.get(e['chemin'],'(non listé)')]+=1
print('cabinet/charges-et-tva screens per cabinet.json:',c)
# vient_de in cabinet.json for cabinet/charges-et-tva
for g,dd in groups.items():
    for p in dd['parties']:
        if 'cabinet/charges-et-tva' in p.get('vient_de',[]): print(' vient_de in',g,p['id'])
# cross-group screen conflicts
assign=defaultdict(dict)
for g,dd in groups.items():
    for e in dd['ecrans']:
        assign[e['chemin']][g]=e['partie']
conf=[(ch,a) for ch,a in assign.items() if len(set(a.values()))>1]
print('\nconflits d’écrans entre groupes:',len(conf))
for ch,a in conf[:60]: print(' ',ch,a, '|',emap.get(ch,{}).get('titre'),'| ancienne',emap.get(ch,{}).get('partie proposée'))
# cross-group line conflicts
assl=defaultdict(dict)
for g,dd in groups.items():
    for r in dd['regles']:
        assl[r['id']][g]=r['partie']
confl=[(i,a) for i,a in assl.items() if len(set(a.values()))>1]
print('\nconflits de lignes entre groupes:',len(confl))
for i,a in confl[:80]: print(' ',i,a)
