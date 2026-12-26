"""Montre, pour une page (texte d'écran au commit c88b3302, pris dans ecrans88.json), les passages autour d'un motif."""
import json
import re
import sys

E = json.load(open('/tmp/claude-0/s/776445562285/scratchpad/etude-abonnements/ecrans88.json'))
motif = re.compile(sys.argv[1])
large = int(sys.argv[2])
for rel in sys.argv[3:]:
    t = E[rel]['ecran'] or ''
    print('=====', rel)
    vus = []
    for m in motif.finditer(t):
        a = max(0, m.start() - large)
        if vus and a < vus[-1]:
            continue
        b = min(len(t), m.end() + large)
        vus.append(b)
        print('  …' + t[a:b] + '…')
