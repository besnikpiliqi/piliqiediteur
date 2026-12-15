"""Mots d'état de la maquette (pages suivies, dossier de travail) : couleurs, pages, parties. Écrit lexique.json."""
import collections, json, os, re, sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/controles')
import commun as c
import importlib.util
spec = importlib.util.spec_from_file_location('ce', '/tmp/claude-0/s/776445562285/scratchpad/controles/c-etats.py')
ce = importlib.util.module_from_spec(spec); spec.loader.exec_module(ce)
ps = c.pages_suivies()
S = {x['page']: x for x in ps['suivies']}
V = c.vues(None, list(S), quiet=True)
H = ce.H_ETAT
lex = collections.Counter()
for p, v in V.items():
    for t in v.get('tableaux', []):
        cols = [c.ns(x).strip() for x in t['cols']]
        ie = next((i for i, h in enumerate(cols) if H.match(h)), None)
        if ie is None: continue
        for l in t['lignes']:
            for x in l.get('p', []):
                if x[0] and x[0] in (l['c'][ie] if ie < len(l['c']) else ''):
                    lex[ce.cle_etat(x[0])] += 1
    for x in v.get('pastilles', []):
        if x.get('tete') and H.match(c.ns(x['tete']).strip()):
            lex[ce.cle_etat(x['t'])] += 1
mots = collections.defaultdict(lambda: collections.defaultdict(set))
ctx = {}
for p, v in V.items():
    for x in v.get('pastilles', []):
        k = ce.cle_etat(x['t'])
        if x.get('coul', 'défaut') is None: continue
        if lex.get(k, 0) >= 2 or (x.get('tete') and H.match(c.ns(x['tete']).strip())):
            mots[k][ce.neutre(x.get('coul'))].add(p)
            ctx.setdefault((k, ce.neutre(x.get('coul'))), (p, x.get('ctx', '')[:160]))
out = {}
for k, cs in mots.items():
    out[k] = {coul: {'pages': len(ps_), 'parties': sorted({str(S[p]['partie']) for p in ps_}), 'ex': ctx[(k, coul)]} for coul, ps_ in cs.items()}
json.dump(out, open('/tmp/claude-0/s/776445562285/scratchpad/etude-u/scripts/lexique.json', 'w'), ensure_ascii=False, indent=1)
print(len(out), 'mots ;', sum(1 for k in out if len(out[k]) > 1), 'à plusieurs couleurs')
