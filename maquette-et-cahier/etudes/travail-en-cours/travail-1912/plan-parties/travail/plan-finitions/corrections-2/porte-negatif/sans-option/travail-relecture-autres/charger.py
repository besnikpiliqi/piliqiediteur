import csv, json, glob, os
from collections import defaultdict
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
H='/tmp/claude-0/s/776445562285/scratchpad/historique/parties'
G={os.path.basename(f)[:-5]: json.load(open(f)) for f in sorted(glob.glob(P+'/decoupage/*.json'))}
A=G['autres']
parties={}
for g,d in G.items():
    for p in d['parties']: p['_g']=g; parties[p['id']]=p
    for c in d.get('communs_proposes',[]): c['_g']=g; c['_commun']=True; parties[c['id']]=c
anc=defaultdict(set)
for pid,p in parties.items():
    for v in p.get('vient_de',[]):
        anc[v].add(pid)
        if v.startswith('commun/'): anc['commun:'+v[7:]].add(pid)
        if v.startswith('commun:'): anc['commun/'+v[7:]].add(pid)
lignes=list(csv.DictReader(open(P+'/donnees/lignes-regles.tsv'),delimiter='\t'))
L={l['id']:l for l in lignes}
ecr=list(csv.DictReader(open(H+'/ecrans-par-partie.tsv'),delimiter='\t'))
E={e['chemin']:e for e in ecr}
reaff_r={}; reaff_e={}; src_r={}; src_e={}
for g,d in G.items():
    for r in d['regles']: reaff_r[r['id']]=r['partie']; src_r[r['id']]=g
    for e in d['ecrans']: reaff_e[e['chemin']]=e['partie']; src_e[e['chemin']]=g
def norm(x):
    return x.replace('commun/','commun:') if x.startswith('commun/') else x
