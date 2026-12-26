"""Contexte de chacun des 104 boutons : chemin de la page, rang du libellé dans sa zone, texte de la ligne ou de la carte."""
import json, sys, re
M = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur'
sys.path.insert(0, M)
from bs4 import BeautifulSoup
from commun import extraire, corps_seul, norm
W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W26b/'
d = json.load(open(W + 'les-104.json'))
src = {}
cache = {}
out = []
for k, x in enumerate(d):
    nn = x['partie']
    if nn not in src:
        src[nn] = json.load(open(M + '/parties/%s/sources.json' % nn))
    chemin = src[nn][x['page']]
    if chemin not in cache:
        s = open(chemin, encoding='utf-8').read()
        soup = BeautifulSoup(corps_seul(s), 'html.parser')
        cache[chemin] = extraire(soup)
    els = cache[chemin]
    e = els[x['i']]
    ok = norm(e['libelle']) == norm(x['libelle'])
    rang = sum(1 for f in els[:x['i']] if f['zone'] == e['zone'] and norm(f['libelle']) == norm(e['libelle']))
    ctx = ''
    for p in e['el'].parents:
        if p.name in ('tr', 'li', 'article') or any(c in (p.get('class') or []) for c in ('card', 'carte', 'ligne', 'row', 'item', 'tache', 'af-item', 'todo')):
            ctx = norm(p.get_text(' '))
            break
    if not ctx:
        ctx = norm(e['el'].parent.get_text(' '))
    out.append({'k': k, 'partie': nn, 'page': x['page'], 'i': x['i'], 'libelle': x['libelle'], 'zone': x['zone'], 'rang': rang,
                'chemin': chemin.split('en-cours/')[1], 'ok': ok, 'contexte': ctx[:400], 'compte': x['compte']})
json.dump(out, open(W + 'ctx104.json', 'w'), ensure_ascii=False, indent=1)
for o in out:
    print(o['k'], o['ok'], o['chemin'], '#%d r%d' % (o['i'], o['rang']), '«%s»' % o['libelle'][:40], '::', o['contexte'][:230])
