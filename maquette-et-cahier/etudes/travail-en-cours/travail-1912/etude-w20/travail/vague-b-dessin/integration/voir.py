"""Décisions effectives des éléments hors menu et en-tête des pages nouvelles (ou des pages données « nn:page »)."""
import json
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad/'
MOT = R + 'maquette-cliquable/moteur/'
I = R + 'etude-w20/travail/vague-b-dessin/integration/'
sys.path.insert(0, MOT)
sys.path.insert(0, I)
import decisions  # noqa: E402
from galeries_wb import ecrans_nouveaux  # noqa: E402

cibles = [a.split(':', 1) for a in sys.argv[1:] if ':' in a] or [(e['partie'], e['page']) for e in ecrans_nouveaux()]
zones = ('menu', 'entete', 'note') if '--menus' in sys.argv else None
C = {}
for nn, pg in cibles:
    if nn not in C:
        inv, dec = decisions.charger(nn)
        C[nn] = ({p['page']: p for p in inv['pages']}, decisions.fusionner(inv, dec)[0])
    pages, fin = C[nn]
    out = []
    for e in pages[pg]['elements']:
        if (e['zone'] in ('menu', 'entete', 'note')) != bool(zones):
            continue
        d = fin[pg][e['i']]
        a = d['action']
        if a in ('affichage', 'sans_effet'):
            continue
        t = d.get('cible') if a == 'page' else d.get('cible_hors') if a == 'hors' else d.get('ecran', '')[:30]
        out.append('%d %s%s→%s' % (e['i'], '' if e['zone'] == 'contenu' else 'F:', e['libelle'][:34], {'page': '', 'hors': 'H:', 'a_dessiner': 'D:'}[a] + str(t)[:48]))
    print('##', nn, pg, '|', pages[pg]['compte'][:40], '\n  ' + ' | '.join(out))
