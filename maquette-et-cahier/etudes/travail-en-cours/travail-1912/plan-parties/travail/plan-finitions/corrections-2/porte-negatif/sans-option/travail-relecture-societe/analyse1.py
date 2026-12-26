import csv, json
from collections import Counter, defaultdict
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
H='/tmp/claude-0/s/776445562285/scratchpad/historique/parties'
d=json.load(open(f'{P}/decoupage/societe.json'))
ecr=list(csv.DictReader(open(f'{H}/ecrans-par-partie.tsv'),delimiter='\t'))
lig=list(csv.DictReader(open(f'{P}/donnees/lignes-regles.tsv'),delimiter='\t'))
anc=defaultdict(set)
for p in d['parties']:
    for v in p['vient_de']: anc[v].add(p['id'])
old_soc=sorted({e['partie proposée'] for e in ecr if e['partie proposée'].startswith('societe/')}|{l['partie_etude'] for l in lig if l['partie_etude'].startswith('societe/')})
print('anciennes societe/:',len(old_soc))
ec_by=Counter(e['partie proposée'] for e in ecr)
li_by=Counter(l['partie_etude'] for l in lig)
for a in old_soc:
    print(f'  {a:45s} ecrans={ec_by[a]:4d} lignes={li_by[a]:4d} -> {sorted(anc.get(a,[]))}')
print('vient_de non societe:', {v:sorted(s) for v,s in anc.items() if not v.startswith('societe/')})
re_e={e['chemin']:e['partie'] for e in d['ecrans']}
re_r={r['id']:r['partie'] for r in d['regles']}
# where do listed ecrans come from
src=Counter()
for e in ecr:
    if e['chemin'] in re_e: src[(e['partie proposée'],re_e[e['chemin']])]+=1
print('\nREAFFECTATIONS ECRANS (ancienne -> nouvelle : n)')
for (a,b),n in sorted(src.items()): print(f'  {a} -> {b}: {n}')
srcr=Counter()
lmap={l['id']:l for l in lig}
for i,pid in re_r.items():
    srcr[(lmap[i]['partie_etude'],pid)]+=1
print('\nREAFFECTATIONS LIGNES')
for (a,b),n in sorted(srcr.items()): print(f'  {a} -> {b}: {n}')
# cut parties
coupees=[a for a,s in anc.items() if len(s)>1]
print('\ncoupées', coupees)
for a in coupees:
    ne=[e for e in ecr if e['partie proposée']==a]; nl=[l for l in lig if l['partie_etude']==a]
    miss_e=[e['chemin'] for e in ne if e['chemin'] not in re_e]
    miss_l=[l['id'] for l in nl if l['id'] not in re_r]
    print(a,'ecrans',len(ne),'non listes',len(miss_e),'lignes',len(nl),'non listees',len(miss_l))
    for m in miss_e[:20]: print('   E',m)
    for m in miss_l[:20]: print('   L',m)
