"""Contexte d'un mot dans l'écran d'une page : python3 -I ctx.py <page> <mot> [<mot>...]"""
import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w/scripts')
from lire import lire, ecran, attributs
pg = sys.argv[1]
e = ecran(lire(pg))
print('=====', pg, len(e))
for m in sys.argv[2:]:
    i = e.find(m)
    print('--', m, ':', e[max(0, i - 160):i + 260] if i >= 0 else 'ABSENT')
