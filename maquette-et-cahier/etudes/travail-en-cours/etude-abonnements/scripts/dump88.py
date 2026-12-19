"""Écrit le texte d'écran (au commit c88b3302) de chaque page de la liste donnée dans ecrans88.json."""
import json
import subprocess
import sys

sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-abonnements/scripts')
import lire88  # noqa: E402

MAQ = '/tmp/claude-0/s/776445562285/scratchpad/maquette'
r = subprocess.run(['git', '-C', MAQ, 'ls-tree', '-r', '--name-only', 'c88b3302', 'maquette-et-cahier/en-cours/'],
                   capture_output=True, text=True)
pages = []
for p in r.stdout.split('\n'):
    rel = p.replace('maquette-et-cahier/en-cours/', '')
    if not rel.endswith('.html') or '/depart-' in rel or rel.endswith('index.html'):
        continue
    if ('images-module-24/' in rel or 'module-24-' in rel or 'N25.4' in rel or 'N25.16' in rel
            or 'E25.1-' in rel or 'E25.3' in rel or 'E26.6' in rel or rel.startswith('site-public/SP')):
        pages.append(rel)
out = {}
for rel in pages:
    out[rel] = {'ecran': lire88.ecran(rel), 'bande': lire88.bande(rel), 'titre': lire88.titre(rel)}
json.dump(out, open('/tmp/claude-0/s/776445562285/scratchpad/etude-abonnements/ecrans88.json', 'w'), ensure_ascii=False, indent=1)
print(len(out))
