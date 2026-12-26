# Classe les pages absentes des galeries : jamais listées (oubli) ou retirées exprès (listées puis enlevées).
import json, glob, os, subprocess, sys, collections
R = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
sys.path.insert(0, R + 'maquette-cliquable/moteur')
from commun import dossier_partie
w20 = set()
for f in glob.glob(R + 'etude-w20/lots/W20?.json'):
    for e in json.load(open(f))['ecrans']:
        d = EC + e['dossier'] + '/'
        for x in os.listdir(d):
            if x.startswith(e['page_nouvelle']) and x.endswith('.html'):
                w20.add(x[:-5])
out = []
for f in sorted(glob.glob(R + 'maquette-cliquable/moteur/parties/*/inventaire.json')):
    inv = json.load(open(f)); nn = f.split('/')[-2]
    if nn in ('22', '1c'):
        continue
    d = dossier_partie(nn); rel = os.path.relpath(d, R + 'maquette')
    for p in inv['pages_retirees']:
        if p in w20:
            continue
        g = subprocess.run(['git', '-C', R + 'maquette', 'log', '--format=%h', '-S', 'id="%s"' % p, '--', rel + '/index.html'],
                           capture_output=True, text=True).stdout.split()
        a = subprocess.run(['git', '-C', R + 'maquette', 'log', '--diff-filter=A', '--format=%h %s', '--', rel + '/' + p + '.html'],
                           capture_output=True, text=True).stdout.strip().split('\n')[-1]
        out.append({'partie': nn, 'dossier': os.path.basename(d), 'page': p, 'etat': 'retiree-expres' if g else 'jamais-listee',
                    'galerie': g, 'ajout': a})
json.dump(out, open(R + 'etude-w20/verif/retirees-classees.json', 'w'), ensure_ascii=False, indent=1)
c = collections.Counter((x['partie'], x['etat'], x['ajout'][:9] + x['ajout'][9:60]) for x in out)
for k, v in sorted(c.items()):
    print(v, *k)
