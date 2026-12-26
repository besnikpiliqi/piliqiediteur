import sys, os, re, json, collections
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'outils'))
import integrer as I
cpt = {}
for nn in I.toutes_parties():
    for p, d in I.P(nn).pages.items():
        cpt[(nn, p)] = d.get('compte') or ''
op = lambda c: bool(re.match(r'^O[A-Z] Opérateur', c))
res = collections.Counter(); ex = []
for nn in I.toutes_parties():
    dec = I.lire_json(os.path.join(I.MOTEUR, 'parties', nn, 'decisions.json'))
    for x in dec.get('elements', []):
        src = cpt.get((nn, x.get('page')), '')
        if not op(src): continue
        if x.get('decision') == 'page':
            t = (nn, x.get('cible'))
        elif x.get('decision') == 'hors' and x.get('cible_hors'):
            m, c = x['cible_hors'].split(':', 1); t = (m, c)
        else:
            continue
        tc = cpt.get(t)
        if tc is None: res['cible inconnue'] += 1; continue
        if not op(tc):
            res['vers une page hors éditeur'] += 1
            ex.append('%s:%s #%s -> %s:%s [%s]' % (nn, x.get('page'), x.get('index'), t[0], t[1], tc))
        else:
            res['vers une page de l’éditeur'] += 1
print(dict(res))
ex2=[e for e in ex if not e.endswith("[]")]
print("hors connexion :", len(ex2))
for e in ex2[:60]: print(' ', e)
