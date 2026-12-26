# relevé exact des éléments encore « hors » (non reliés) et « à dessiner » de toutes les parties finies, d'après
# decisions + _reliure.json actuels (même logique que construire.construire_page)
import sys, os, json, collections
M = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur'
SORTIE = os.path.abspath(sys.argv[1])
sys.path.insert(0, M); os.chdir(M)
import decisions
from assembler import cle_tri, lire_index
rel = json.load(open('_reliure.json'))['liens']
parts = sorted(open('../parties-finies.txt').read().split(), key=cle_tri)
out = []
for nn in parts:
    inv, dec = decisions.charger(nn)
    final, err, st = decisions.fusionner(inv, dec)
    servies = {p['page'] for p in inv['pages']}  # pages de l'inventaire : toutes dans la galerie, sinon construire s'arrête
    for p in inv['pages']:
        n = p['page']
        if n not in servies: continue
        for e in p['elements']:
            if e['zone'] == 'note': continue
            x = final[n][e['i']]
            a = x['action']
            if a == 'hors' and rel.get(nn, {}).get(n, {}).get(str(e['i'])): continue
            if a not in ('hors', 'a_dessiner'): continue
            out.append({'partie': nn, 'page': n, 'i': e['i'], 'libelle': e['libelle'], 'zone': e['zone'], 'action': a,
                        'cible_hors': x.get('cible_hors'), 'candidats_hors': x.get('candidats_hors', []), 'ecran': x.get('ecran'),
                        'motif': x.get('motif'), 'compte': p.get('compte'), 'sp': p.get('sp'), 'data_r': e.get('data_r'),
                        'aria': e.get('aria') or e.get('title')})
json.dump(out, open(SORTIE, 'w'), ensure_ascii=False, indent=0)
c = collections.Counter((o['action'], o['partie']) for o in out)
print(len(out), collections.Counter(o['action'] for o in out)); print(sorted(c.items()))
