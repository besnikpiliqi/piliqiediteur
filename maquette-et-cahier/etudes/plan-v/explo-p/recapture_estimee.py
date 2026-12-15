"""Estimation de la porte de recapture : alertes de contraste du navigateur (comme les rapports de cap.js, à 1 280 px, clair et
sombre) sur toutes les pages de la passe P telles que palette_v.py les écrirait (calculées par lots de 250, écrites hors de la
maquette, effacées après). Sortie : explo-p/recapture-estimee.json et un résumé."""
import collections, json, os, shutil, subprocess, sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-v/scripts')
import palette_v as P
E = '/tmp/claude-0/s/776445562285/scratchpad/etude-v/explo-p/'
L = P.liste()
pages = L['en_place'] + [x['origine'] for x in L['a_part']] + [x['copie'] for x in L['copies']]
env = dict(os.environ, NODE_PATH=subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip())
res = {}
for i in range(0, len(pages), 250):
    lot = set(pages[i:i + 250])
    a, sig = P.calculer(L, lot)
    d = E + 'rc/'
    liste = []
    for rel, (n, fa, k, ch) in a.items():
        os.makedirs(os.path.dirname(d + rel), exist_ok=True)
        with open(d + rel, 'w', encoding='utf-8') as f:
            f.write(n)
        liste.append([rel, d + rel])
    json.dump(liste, open(E + 'rc-liste.json', 'w'))
    subprocess.run(['node', E + 'contraste-lot.js', E + 'rc-liste.json', E + 'rc-sortie.json'], env=env, check=True)
    res.update(json.load(open(E + 'rc-sortie.json')))
    shutil.rmtree(d)
    print('lot', i // 250 + 1, len(res), flush=True)
json.dump(res, open(E + 'recapture-estimee.json', 'w'), ensure_ascii=False)
avec = {k: v for k, v in res.items() if v.get('light') or v.get('dark')}
print('pages mesurées', len(res), '; pages avec au moins une alerte de contraste', len(avec))
cl = collections.Counter()
for k, v in avec.items():
    for m in ('light', 'dark'):
        for x in v.get(m, []):
            cl['%s %s' % (m, x.rsplit('»', 1)[-1].strip())] += 1
for k, n in cl.most_common(40):
    print('  %5d %s' % (n, k))
