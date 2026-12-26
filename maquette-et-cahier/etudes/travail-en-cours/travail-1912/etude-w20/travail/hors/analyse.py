"""Analyse des éléments « hors » qui restent après relier.py : catégorie, libellé, zone, sorte du compte."""
import json, os, sys, collections
M = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur'
sys.path.insert(0, M)
os.chdir(M)
import relier
from commun import *  # noqa
import decisions
from assembler import cle_tri, lire_index

parts = sorted(open(os.path.join(M, '..', 'parties-finies.txt')).read().split(), key=cle_tri)
rel = json.load(open('_reliure.json', encoding='utf8'))['liens']
out = []
for nn in parts:
    inv, dec = decisions.charger(nn)
    final, err, _ = decisions.fusionner(inv, dec)
    idx, _ = lire_index(nn)
    servies = {p[0] for p in idx}
    pp = {p['page']: p for p in inv['pages']}
    for n in servies:
        pg = pp[n]
        for e in pg['elements']:
            x = final[n][e['i']]
            if x['action'] not in ('hors', 'a_dessiner', 'a_decider'):
                continue
            if rel.get(nn, {}).get(n, {}).get(str(e['i'])):
                continue
            if x['action'] != 'hors':
                cat = x['action']
            elif e['zone'] == 'menu':
                cat = 'menu_exclus' if relier.EXCLUS.search(e['libelle']) else 'menu_sans_page'
            else:
                c = [c for c in [x.get('cible_hors')] + list(x.get('candidats_hors') or []) if c]
                cat = 'contenu_refuse' if c else 'contenu_sans_cible'
            out.append({'nn': nn, 'page': n, 'i': e['i'], 'zone': e['zone'], 'libelle': e['libelle'], 'cat': cat,
                        'sorte': relier.sorte(pg['compte']), 'compte': pg['compte'], 'cand': x.get('cible_hors'),
                        'nc': len(x.get('candidats_hors') or [])})
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hors.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=0)
print('total', len(out))
print(collections.Counter(o['cat'] for o in out))
print(collections.Counter((o['cat'], o['zone']) for o in out).most_common())
print(collections.Counter((o['cat'], o['sorte']) for o in out).most_common(30))
