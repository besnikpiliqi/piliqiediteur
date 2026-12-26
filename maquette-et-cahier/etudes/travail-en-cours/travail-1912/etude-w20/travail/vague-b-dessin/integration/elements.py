"""Éléments (hors menu, en-tête, bande) d'une page « nn:page » avec leur ligne et leur décision effective."""
import json
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad/'
MOT = R + 'maquette-cliquable/moteur/'
I = R + 'etude-w20/travail/vague-b-dessin/integration/'
sys.path.insert(0, MOT)
sys.path.insert(0, I)
import decisions  # noqa: E402
import commun  # noqa: E402
import reindexer_wb as X  # noqa: E402

C = {}
for a in sys.argv[1:]:
    nn, pg = a.split(':', 1)
    if nn not in C:
        inv, dec = decisions.charger(nn)
        C[nn] = ({p['page']: p for p in inv['pages']}, decisions.fusionner(inv, dec)[0])
    pages, fin = C[nn]
    src, _ = commun.sources(nn, [{'page': pg}])
    lignes = X.lire_page(open(src[pg][1], encoding='utf-8').read())
    print('##', a, '|', pages[pg]['compte'][:60])
    for e in pages[pg]['elements']:
        if e['zone'] in ('menu', 'entete', 'note'):
            continue
        d = fin[pg][e['i']]
        ac = d['action']
        t = d.get('cible') or d.get('cible_hors') or d.get('ecran', '')[:30]
        print('  %d %s %s | %s %s | %s' % (e['i'], e['zone'][0], e['libelle'][:40], str(ac)[:5], t or '', lignes[e['i']][2][:90]))
