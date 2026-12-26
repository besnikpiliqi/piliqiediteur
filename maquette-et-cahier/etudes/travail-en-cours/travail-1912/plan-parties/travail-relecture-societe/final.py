import csv, json, sys
from collections import defaultdict
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
H='/tmp/claude-0/s/776445562285/scratchpad/historique/parties'
ecr=list(csv.DictReader(open(f'{H}/ecrans-par-partie.tsv'),delimiter='\t'))
lig=list(csv.DictReader(open(f'{P}/donnees/lignes-regles.tsv'),delimiter='\t'))
d=json.load(open(f'{P}/decoupage/societe.json'))
anc=defaultdict(set)
for p in d['parties']:
    for v in p['vient_de']: anc[v].add(p['id'])
re_e={e['chemin']:e['partie'] for e in d['ecrans']}
re_r={r['id']:r['partie'] for r in d['regles']}
def dest_e(e):
    if e['chemin'] in re_e: return re_e[e['chemin']]
    s=anc.get(e['partie proposée'],set())
    return next(iter(s)) if len(s)==1 else None
def dest_l(l):
    if l['id'] in re_r: return re_r[l['id']]
    s=anc.get(l['partie_etude'],set())
    return next(iter(s)) if len(s)==1 else None
FE={}; FL={}
for e in ecr:
    x=dest_e(e)
    if x: FE[e['chemin']]=x
for l in lig:
    x=dest_l(l)
    if x: FL[l['id']]=x
json.dump({'E':FE,'L':FL},open(f'{P}/travail-relecture-societe/final.json','w'),ensure_ascii=False)
want=sys.argv[1:]
emap={e['chemin']:e for e in ecr}; lmap={l['id']:l for l in lig}
for w in want:
    print('=====',w)
    for ch,x in FE.items():
        if x==w: e=emap[ch]; print('  E',e['code'],'|',e['titre'][:110],'|',ch.split('/')[-1][:70],'| anc',e['partie proposée'])
    for i,x in FL.items():
        if x==w: print('  L',i,'| anc',lmap[i]['partie_etude'],'|',lmap[i]['texte'][:220])
