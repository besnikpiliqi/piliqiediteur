"""Liste provisoire des pages partagées avec les lots K (étude des caisses), en attendant etude-caisses/plan.json.
Sources : erreurs « compteurs » et « totaux » de la porte V6, pages nommées par donnees-fixes-des-images.md l. 171,
pages de caisse de SAS Mobile Express (E6.1, E6.2, E10.1-*) et leurs pages à part. Sortie : ../o-liste-k-provisoire.txt"""
import json
import os
import re
import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w/scripts')
from lire import EC
from facons import facon
R = '/tmp/claude-0/s/776445562285/scratchpad/'
K = {}
for n in ('compteurs', 'totaux'):
    d = json.load(open(R + 'controles/resultats/porte-V6/%s.json' % n, encoding='utf-8'))
    for e in d['erreurs']:
        K.setdefault(e['page'], set()).add('porte V6, ' + n)
l171 = open(EC + 'donnees-fixes-des-images.md', encoding='utf-8').read().split('\n')[170]
noms = set(re.findall(r'\b([EFN]\d+\.\d+(?:-[a-z0-9-]+)?)', l171))
for racine, ds, fs in os.walk(EC):
    for f in fs:
        if not f.endswith('.html') or f.startswith('depart-'):
            continue
        rel = os.path.relpath(os.path.join(racine, f), EC)
        if rel.startswith('essai-factures-recues/'):
            continue
        base = f[:-5]
        court = re.sub(r'^images-(?:module|remises)-[0-9a-z]+-', '', base)
        for nm in noms:
            if court == nm or court.startswith(nm + '-') and '-' not in nm:
                K.setdefault(rel, set()).add('donnees-fixes l. 171 (%s)' % nm)
        if re.match(r'(E6\.1|E6\.2|E10\.1)-', court):
            K.setdefault(rel, set()).add('caisse de SAS Mobile Express (%s)' % court.split('-')[0])
# chaque page à part ou copie d'une page de la liste en fait partie aussi
for p in list(K):
    a = facon(p)[0]
    if a != p:
        K.setdefault(a, set()).add('page à part ou copie de ' + p)
with open(R + 'etude-w/o-liste-k-provisoire.txt', 'w', encoding='utf-8') as o:
    o.write('Liste provisoire des pages des lots K (%d pages), faite le 15/12/2026 sans etude-caisses/plan.json\n' % len(K))
    for p in sorted(K):
        o.write('%s | %s\n' % (p, ' ; '.join(sorted(K[p]))))
json.dump(sorted(K), open(R + 'etude-w/scripts/liste_k.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print(len(K))
