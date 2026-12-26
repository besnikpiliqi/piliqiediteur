"""Explique les marques changées sur les pages que W15/W16 n'ont pas touchées : transition (ancien -> nouveau), source et motif
de la décision de l'inventaire actuel. Usage : python3 -I explique-marques.py <avant.json> <après.json> <listes de pages…>"""
import collections, json, os, re, sys
R = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/'
a = json.load(open(sys.argv[1])); b = json.load(open(sys.argv[2]))
chg = set()
for f in sys.argv[3:]:
    for l in open(f):
        l = l.strip()
        m = re.search(r'images-module-1d/images-module-([0-9a-z-]+?)-([A-Z].*)\.html$', l)
        if m: chg.add(m.group(2)); continue
        m = re.search(r'images-module-([0-9a-z-]+)/([^/]+)\.html$', l)
        if m: chg.add(m.group(2))
compte = collections.Counter(); ex = collections.defaultdict(list)
for nn in b:
    inv_f = R + 'moteur/parties/%s/inventaire.json' % nn
    inv = json.load(open(inv_f, encoding='utf-8')) if os.path.exists(inv_f) else {'pages': []}
    pages = {p['page']: p for p in inv['pages']}
    for pg in set(a.get(nn, {})) | set(b[nn]):
        if pg in chg: continue
        pa, pb = a.get(nn, {}).get(pg), b[nn].get(pg)
        if pa == pb: continue
        if pa is None or pb is None:
            k = ('page', 'absente avant' if pa is None else 'absente après'); compte[k] += 1; ex[k].append(nn + ':' + pg); continue
        if len(pa) != len(pb):
            k = ('page', 'nombre d’éléments %d -> %d' % (len(pa), len(pb))); compte[k] += 1; ex[k].append(nn + ':' + pg); continue
        els = pages.get(pg, {}).get('elements', [])
        for i, (x, y) in enumerate(zip(pa, pb)):
            if x == y: continue
            d = (els[i] if i < len(els) else {}).get('decision', {}) or {}
            k = ('%s->%s' % (x[0], y[0]), d.get('source', '?'), (d.get('motif') or '')[:60], 'w16' if d.get('w16') or d.get('lot') == 'W16' else '')
            compte[k] += 1
            if len(ex[k]) < 4: ex[k].append('%s:%s#%d %s [%s -> %s] %s' % (nn, pg, i, (els[i] if i < len(els) else {}).get('libelle', '?')[:30], x[1], y[1], d.get('cible_hors') or d.get('cible') or ''))
for k, n in compte.most_common():
    print(n, ' | '.join(k))
    for e in ex[k][:4]:
        print('     ', e)
