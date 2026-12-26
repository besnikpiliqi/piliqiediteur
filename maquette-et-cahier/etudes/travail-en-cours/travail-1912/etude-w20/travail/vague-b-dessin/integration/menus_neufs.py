"""Entrées de menu des écrans nouveaux : cible effective et pages du même compte qui ont cette entrée active. Lecture seule."""
import collections, contextlib, glob, io, json, sys
R = '/tmp/claude-0/s/776445562285/scratchpad/'
I = R + 'etude-w20/travail/vague-b-dessin/integration/'
sys.path.insert(0, I)
sys.path.insert(0, R + 'maquette-cliquable/moteur/')
argv, sys.argv = sys.argv, sys.argv[:1]
from commun import meme_compte
with contextlib.redirect_stdout(io.StringIO()):
    from galeries_wb import ecrans_nouveaux
N = ['%s:%s' % (e['partie'], e['page']) for e in ecrans_nouveaux()]
P = {}
for f in glob.glob(R + 'maquette-cliquable/moteur/parties/*/inventaire.json'):
    nn = f.split('/')[-2]
    for p in json.load(open(f))['pages']:
        P['%s:%s' % (nn, p['page'])] = p
L = json.load(open(I + 'liens-v23.json'))
res = collections.defaultdict(list)
for k in N:
    p = P[k]
    for e in p['elements']:
        if e['zone'] != 'menu':
            continue
        v = L.get('%s#%d' % (k, e['i']))
        t = (v[2] or '').split('|')[0] if v else ''
        lab = e['libelle']
        c = [q for q, pg in P.items() if pg['compte'] and meme_compte(pg['compte'], p['compte']) and pg['sp'] == p['sp'] and lab in pg['menu_actif'] and not pg['a_fenetre'] and q != k]
        marque = v[3] if v else None
        if c and (marque or t not in c) and t not in ('affichage',):
            res[(p['compte'][:3], lab, t, marque, tuple(sorted(c))[:6])].append((k, e['i']))
for key, ks in sorted(res.items()):
    print(key[0], '«', key[1], '» ->', key[2], 'AUTRE' if key[3] else '', '| même compte :', ' '.join(key[4]), '|', len(ks), ks[0][0])
