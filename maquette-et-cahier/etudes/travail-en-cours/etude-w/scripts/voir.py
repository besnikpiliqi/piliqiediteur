"""Affiche, pour chaque page donnée, l'en-tête et le texte autour des mots donnés (étude W, 15/12/2026)."""
import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w/scripts')
from lire import lire, ecran
mots = sys.argv[1].split('|')
for pg in sys.argv[2:]:
    e = ecran(lire(pg))
    i = e.find('Ctrl K')
    print('=====', pg)
    print('  tête :', e[i + 7:i + 75] if i >= 0 else e[:70])
    for m in mots:
        j = e.find(m)
        print('  [%s] %s' % (m, ('…' + e[max(0, j - 120):j + 200] + '…') if j >= 0 else 'ABSENT'))
