# liste des éléments « à dessiner » (manque) et « hors » d'une ou plusieurs parties, groupés par libellé
import sys, os, collections, json
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur')
os.chdir('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur')
import decisions
quoi = sys.argv[1]
for nn in sys.argv[2:]:
    inv, dec = decisions.charger(nn)
    final, err, st = decisions.fusionner(inv, dec)
    pages = {p['page']: p for p in inv['pages']}
    c = collections.Counter(); ex = {}
    for n, d in final.items():
        for i, f in d.items():
            if f.get('action') == quoi:
                el = pages[n]['elements'][int(i)]
                lib = (el.get('libelle') or el.get('label') or '')[:60]
                c[lib] += 1; ex.setdefault(lib, (n, i, f.get('motif', '')[:80], f.get('ecran', '')))
    print('==', nn, quoi, sum(c.values()), 'éléments,', len(c), 'libellés')
    for lib, k in c.most_common(int(os.environ.get('N', '40'))):
        print('  %4d  %-60s  ex. %s #%s  %s %s' % (k, lib, ex[lib][0][:55], ex[lib][1], ex[lib][2], ex[lib][3]))
