"""Tour 2 des finitions W26 (point 5) : cible effective de l'entrée de menu « Échanges » sur chaque page de Jean P.
(décision de la partie + reliure de relier.py). Rien n'est écrit.
Usage : python3 -I echanges_jean_p.py [--detail]"""
import collections, sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W26/finitions')
import liens_finitions as L  # noqa: E402  (se place dans le dossier du moteur)
import commun  # noqa: E402

CIBLE = '15:N15.1-echanges-expert-comptable'
parts, pages, finals, servies, ordre, rel = L.charger()
c = collections.Counter()
mauvais = []
for k in ordre:
    p = pages[k]
    if commun.role_et_personne(p['compte'])[1] != 'jp jean p.':
        continue
    nn, n = k.split(':', 1)
    for e in p['elements']:
        if e['zone'] != 'menu' or commun.norm(e['libelle']) != 'Échanges':
            continue
        t = L.effectif(finals, rel, nn, n, e)
        lien = rel.get(nn, {}).get(n, {}).get(str(e['i']))
        marque = '|x' if lien and lien.endswith('|x') else ''
        ok = t == CIBLE or (k == CIBLE and t == 'affichage')
        c['juste' if ok else 'faux'] += 1
        if not ok:
            mauvais.append((k, t, marque, finals[nn][n][e['i']].get('action')))
print(dict(c), 'pages de Jean P. avec « Échanges » :', sum(c.values()))
cibles = collections.Counter(m[1] for m in mauvais)
for t, v in cibles.most_common():
    print('  faux :', v, '->', t)
if '--detail' in sys.argv:
    for m in mauvais:
        print('   ', m)
