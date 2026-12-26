import csv, json
from collections import defaultdict, Counter
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
H='/tmp/claude-0/s/776445562285/scratchpad/historique/parties'
d=json.load(open(f'{P}/decoupage/cabinet.json'))
anc=defaultdict(set)
for p in d['parties']:
    for v in p['vient_de']: anc[v].add(p['id'])
for c in d['communs_proposes']:
    for v in c['vient_de']: anc[v].add(c['id'])
# other groups too
import glob,os
for f in glob.glob(f'{P}/decoupage/*.json'):
    g=os.path.basename(f)[:-5]
    if g=='cabinet': continue
    dd=json.load(open(f))
    for p in dd.get('parties',[]):
        for v in p.get('vient_de',[]):
            if v.startswith('cabinet/'): anc[v].add(p['id']+' ['+g+']')
    for c in dd.get('communs_proposes',[]):
        for v in c.get('vient_de',[]):
            if v.startswith('cabinet/'): anc[v].add(c['id']+' ['+g+']')
ecr=list(csv.DictReader(open(f'{H}/ecrans-par-partie.tsv'),delimiter='\t'))
lig=list(csv.DictReader(open(f'{P}/donnees/lignes-regles.tsv'),delimiter='\t'))
re_e={e['chemin']:e['partie'] for e in d['ecrans']}
re_r={r['id']:r['partie'] for r in d['regles']}
olds=sorted({e['partie proposée'] for e in ecr if e['partie proposée'].startswith('cabinet/')}|{l['partie_etude'] for l in lig if l['partie_etude'].startswith('cabinet/')})
for o in olds:
    ne=[e for e in ecr if e['partie proposée']==o]; nl=[l for l in lig if l['partie_etude']==o]
    ce=sum(1 for e in ne if e['chemin'] in re_e); cl=sum(1 for l in nl if l['id'] in re_r)
    print(o,'->',sorted(anc.get(o,[])),f'ecrans {len(ne)} reaff {ce} ; lignes {len(nl)} reaff {cl}')
# reassignments of things not from cabinet old parts
print('--- reaff ecrans hors anciennes cabinet')
for e in ecr:
    if e['chemin'] in re_e and not e['partie proposée'].startswith('cabinet/'):
        print(' ',e['chemin'],e['partie proposée'],'->',re_e[e['chemin']])
print('--- reaff lignes hors anciennes cabinet')
for l in lig:
    if l['id'] in re_r and not l['partie_etude'].startswith('cabinet/'):
        print(' ',l['id'],l['partie_etude'],'->',re_r[l['id']], l['etat'])
