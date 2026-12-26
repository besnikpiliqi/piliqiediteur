"""Liste des fichiers de la maquette à commiter pour le lot W26 (pages nouvelles et changées, captures, galeries, LISEZMOI).
Les fichiers du sous-écran W26a-26 (attend la réponse de l'éditeur à QW26a-1) vont dans a-commiter-en-attente.txt."""
import json, os, re, subprocess
R = '/tmp/claude-0/s/776445562285/scratchpad/'
M = R + 'maquette'
W = R + 'etude-w20/'
EC = 'maquette-et-cahier/en-cours/'
st = subprocess.run(['git', '-C', M, '-c', 'core.quotePath=false', 'status', '--porcelain', '-uall', '--', EC],
                    capture_output=True, text=True, check=True).stdout.splitlines()
etat = {l[3:]: l[:2] for l in st}
pages = {}  # (dossier, page) -> origine
for nom in ('W26a', 'W26b'):
    L = json.load(open(W + 'lots/%s.json' % nom))
    for e in L['ecrans']:
        for p in [e['page_nouvelle']] + [x for x in e.get('pages_nouvelles', []) if isinstance(x, str)]:
            pages[(e['dossier'], p)] = nom + ' neuve ' + e['id']
    for c in L.get('pages_a_corriger', []):
        pages.setdefault((os.path.dirname(c['chemin']), c['page']), nom + ' corrigée')
base = W + 'travail/W26/avant'
for racine, _, noms in os.walk(base):
    rel = os.path.relpath(racine, base)
    for n in noms:
        if n.endswith('.html') and n != 'index.html':
            d = rel.split('/')[-1]
            if d.startswith('images-module-'):
                pages.setdefault((d, n[:-5]), 'W26 changée')
CAP = re.compile(r'^(.*?)-(clair|sombre)-(1280|390)\.webp$')
pris, autres = {}, []
for f in etat:
    d, n = f[len(EC):].split('/', 1) if '/' in f[len(EC):] else ('', f[len(EC):])
    cle = None
    if n.endswith('.html'):
        cle = (d, n[:-5])
    else:
        m = CAP.match(os.path.basename(n))
        if m:
            cle = (d, m.group(1))
    if cle in pages:
        pris[f] = pages[cle]
    elif re.match(r'LISEZMOI-ECH-W26[ab]\.md$', n):
        pris[f] = 'LISEZMOI'
    elif n == 'index.html' and any(k[0] == d for k in pages):
        pris[f] = 'galerie'
    else:
        autres.append(f)
attente = sorted(f for f in pris if 'R18.1-onglets-sans-mission-juridique-0633-claire-d' in f)
liste = sorted(f for f in pris if f not in attente)
open(W + 'travail/W26/a-commiter.txt', 'w').write('\n'.join(liste) + '\n')
open(W + 'travail/W26/a-commiter-en-attente.txt', 'w').write('\n'.join(attente) + '\n')
manquants = [k for k, v in pages.items() if not os.path.isfile(M + '/' + EC + '%s/%s.html' % k)]
sans_cap = [k for k, v in pages.items() if 'neuve' in v and sum(1 for f in pris if f.startswith(EC + '%s/' % k[0]) and (m := CAP.match(os.path.basename(f))) and m.group(1) == k[1]) != 4]
non_suivies = [k for k, v in pages.items() if EC + '%s/%s.html' % k not in etat]
print('pages', len(pages), 'fichiers', len(liste), 'en attente', len(attente))
import collections
print(collections.Counter(v.split(' ')[0] + ' ' + (v.split(' ')[1] if ' ' in v else '') for v in pris.values()))
print('pages absentes', manquants[:5], len(manquants))
print('neuves sans 4 captures', sans_cap[:10], len(sans_cap))
print('pages du lot sans changement git', len(non_suivies), non_suivies[:10])
print('autres fichiers d’en-cours changés :', len(autres))
for f in autres[:60]:
    print('  ', etat[f], f)
