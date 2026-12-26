import csv, json
from collections import Counter, defaultdict
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
H='/tmp/claude-0/s/776445562285/scratchpad/historique/parties'
ecr=list(csv.DictReader(open(f'{H}/ecrans-par-partie.tsv'),delimiter='\t'))
lig=list(csv.DictReader(open(f'{P}/donnees/lignes-regles.tsv'),delimiter='\t'))
groups={g:json.load(open(f'{P}/decoupage/{g}.json')) for g in ['societe','cabinet','etablissement','autres']}
def final(items, key, oldkey, kind):
    res=defaultdict(set)
    for g,dd in groups.items():
        anc=defaultdict(set)
        for p in dd['parties']:
            for v in p.get('vient_de',[]): anc[v].add(p['id'])
        expl={x[key if kind=='e' else 'id']:x['partie'] for x in dd[kind=='e' and 'ecrans' or 'regles']}
        for it in items:
            k=it['chemin'] if kind=='e' else it['id']
            if k in expl:
                res[k].add((g,expl[k],'expl'))
            else:
                a=it[oldkey]
                s=anc.get(a,set())
                if len(s)==1: res[k].add((g,next(iter(s)),'def'))
                elif len(s)>1: res[k].add((g,'?'+a,'def-coupée'))
    return res
re_=final(ecr,'chemin','partie proposée','e')
rl=final(lig,'id','partie_etude','r')
def report(res,name):
    multi={k:v for k,v in res.items() if len({p for g,p,t in v})>1}
    print(name,'multi:',len(multi))
    for k,v in list(multi.items())[:80]:
        if any(g=='societe' for g,p,t in v) or any(p.startswith('societe/') for g,p,t in v):
            print('  ',k,sorted(v))
report(re_,'ECRANS')
report(rl,'LIGNES')
# screens with no destination at all
none=[e for e in ecr if e['chemin'] not in re_]
print('écrans sans destination:',len(none), Counter(e['partie proposée'] for e in none).most_common(20))
nonel=[l for l in lig if l['id'] not in rl and l['partie_etude']!='en-tête']
print('lignes sans destination:',len(nonel), Counter(l['partie_etude'] for l in nonel).most_common(30))
