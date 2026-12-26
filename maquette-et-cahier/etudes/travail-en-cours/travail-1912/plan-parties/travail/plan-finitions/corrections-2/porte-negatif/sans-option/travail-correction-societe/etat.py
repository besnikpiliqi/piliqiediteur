"""État d'un découpage de la société : écran -> nouvelle partie, ligne -> nouvelle partie (vient_de de la société seul)."""
import csv, json, sys
from collections import defaultdict
P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
H = '/tmp/claude-0/s/776445562285/scratchpad/historique/parties'
fic = sys.argv[1] if len(sys.argv) > 1 else f'{P}/decoupage/societe.json'
d = json.load(open(fic, encoding='utf-8'))
ecr = list(csv.DictReader(open(f'{H}/ecrans-par-partie.tsv', encoding='utf-8'), delimiter='\t'))
lig = list(csv.DictReader(open(f'{P}/donnees/lignes-regles.tsv', encoding='utf-8'), delimiter='\t'))
anc = defaultdict(set)
for p in d['parties'] + d['communs_proposes']:
    for v in p.get('vient_de', []):
        anc[v].add(p['id'])
re_e = {e['chemin']: e['partie'] for e in d['ecrans']}
re_r = {r['id']: r['partie'] for r in d['regles']}
def nouv(a, expl):
    if expl: return expl
    c = anc.get(a, set())
    return next(iter(c)) if len(c) == 1 else ('?' + a if c else None)
E = {}
for e in ecr:
    n = nouv(e['partie proposée'], re_e.get(e['chemin']))
    if n: E[e['chemin']] = (n, e)
R = {}
for l in lig:
    n = nouv(l['partie_etude'], re_r.get(l['id']))
    if n: R[l['id']] = (n, l)
