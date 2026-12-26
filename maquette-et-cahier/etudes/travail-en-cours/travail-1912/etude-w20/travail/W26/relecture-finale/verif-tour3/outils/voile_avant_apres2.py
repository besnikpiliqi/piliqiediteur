"""Liens dans un voile « affichage » (liens-dans-voile.json) : décision fusionnée (toute source) d'avant le lot W26
(W26/tmp-avant/parties) et d'aujourd'hui, pour chaque élément de leurs pages dont le libellé est celui d'un lien du voile.
Lecture seule ; imprime le relevé."""
import collections, json, os, sys
R = '/tmp/claude-0/s/776445562285/scratchpad/'
M = R + 'maquette-cliquable/moteur'
W = R + 'etude-w20/travail/W26/'
V = W + 'relecture-finale/verif-tour3/'
liens = json.load(open(V + 'liens-dans-voile.json'))
sys.path.insert(0, M)
os.chdir(M)
import decisions


def n(s):
    return ' '.join((s or '').split())[:40]


par_page = collections.defaultdict(list)
for x in liens:
    par_page[(x[0], x[2])].append(x)
stats = collections.Counter()
diff = []
for nn in sorted({k[0] for k in par_page}):
    D = W + 'tmp-avant/parties/' + nn + '/'
    vi, vd = json.load(open(D + 'inventaire.json')), json.load(open(D + 'decisions.json'))
    vf = decisions.fusionner(vi, vd)[0]
    ni, nd = decisions.charger(nn)
    nf = decisions.fusionner(ni, nd)[0]
    vp = {p['page']: p for p in vi['pages']}
    np_ = {p['page']: p for p in ni['pages']}
    for (pn, page), xs in sorted(par_page.items()):
        if pn != nn:
            continue
        labs = collections.Counter(n(x[3]) for x in xs)
        if page not in vp:
            stats['page absente avant'] += 1
            diff.append(('PAGE ABSENTE AVANT', nn, page))
            continue
        def els(p, f):
            out = collections.defaultdict(list)
            for e in p['elements']:
                d = f[p['page']][e['i']]
                out[(e['zone'], n(e['libelle']))].append((d.get('action'), d.get('cible'), d.get('cible_hors'), d.get('source')))
            return out
        a, b = els(vp[page], vf), els(np_[page], nf)
        for (z, l), vb in b.items():
            if l not in labs:
                continue
            va = a.get((z, l))
            if va is None:
                stats['élément absent avant'] += 1
                diff.append(('ABSENT AVANT', nn, page, z, l, vb))
            elif [v[:3] for v in va] != [v[:3] for v in vb]:
                stats['décision changée'] += 1
                diff.append(('CHANGÉ', nn, page, z, l, va, vb))
            else:
                stats['même décision'] += 1
print('pages', len(par_page), dict(stats))
# par lien : son libellé a-t-il un élément de même libellé sur sa page, avec la même décision avant et après ?
liens_ok, liens_sans, liens_chg = 0, [], []
for nn in sorted({k[0] for k in par_page}):
    D = W + 'tmp-avant/parties/' + nn + '/'
    vi, vd = json.load(open(D + 'inventaire.json')), json.load(open(D + 'decisions.json'))
    vf = decisions.fusionner(vi, vd)[0]
    ni, nd = decisions.charger(nn)
    nf = decisions.fusionner(ni, nd)[0]
    vp = {p['page']: p for p in vi['pages']}
    np_ = {p['page']: p for p in ni['pages']}
    for (pn, page), xs in par_page.items():
        if pn != nn:
            continue
        for x in xs:
            l = n(x[3])
            b = [(e['zone'], [nf[page][e['i']].get(k) for k in ('action', 'cible', 'cible_hors')]) for e in np_[page]['elements'] if n(e['libelle']) == l]
            a = [(e['zone'], [vf[page][e['i']].get(k) for k in ('action', 'cible', 'cible_hors')]) for e in vp.get(page, {'elements': []})['elements'] if n(e['libelle']) == l]
            if not b:
                liens_sans.append((nn, page, l, x[4]))
            elif sorted(map(str, a)) != sorted(map(str, b)):
                liens_chg.append((nn, page, l, a, b))
            else:
                liens_ok += 1
print('liens :', len(liens), '; même décision avant et après :', liens_ok, '; sans élément de même libellé :', len(liens_sans), '; changés :', len(liens_chg))
for x in liens_sans[:20]:
    print('  SANS', x)
for x in liens_chg[:20]:
    print('  CHANGÉ', x)
for d in diff:
    print(d)
