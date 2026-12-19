"""Cherche une regex dans la vue « main » de toutes les pages (cache des contrôles) ; affiche page, société et extrait.
Usage : python3 -I cherche.py <regex> [largeur] [--pages]"""
import json, gzip, re, sys
T = json.load(gzip.open('/tmp/claude-0/s/776445562285/scratchpad/etude-caisses/controles/cache/textes.json.gz', 'rt'))
rx = re.compile(sys.argv[1])
w = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2].isdigit() else 120
seul = '--pages' in sys.argv
EXC = ('/depart-', 'essai-factures-recues/', 'site-public/')
n = 0
for p in sorted(T):
    if any(x in p for x in EXC):
        continue
    t = re.sub(r'\s+', ' ', T[p].get('main', '') or '')
    ms = list(rx.finditer(t))
    if not ms:
        continue
    n += 1
    soc = (T[p].get('tenant') or {}).get('sous') or ''
    if seul:
        print(p, '|', soc)
        continue
    print('##', p, '|', soc, '|', T[p].get('compte'))
    for m in ms[:4]:
        print('   …' + t[max(0, m.start() - w):m.end() + w] + '…')
print(n, 'pages')
