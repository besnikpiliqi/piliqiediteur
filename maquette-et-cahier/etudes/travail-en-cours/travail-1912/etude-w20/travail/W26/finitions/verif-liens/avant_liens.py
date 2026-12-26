"""Finitions W26 : destination de chaque élément des pages données, avant les liens des finitions (instantané
avant-finitions/moteur-avant-liens : decisions.json et _reliure.json) et aujourd'hui, à inventaire égal. Lecture seule.
Usage : avant_liens.py NN:page …"""
import json, os, sys
R = '/tmp/claude-0/s/776445562285/scratchpad/'
M = R + 'maquette-cliquable/moteur'
S = R + 'etude-w20/travail/W26/avant-finitions/moteur-avant-liens/'
sys.path.insert(0, M)
os.chdir(M)
import decisions
old_rel = json.load(open(S + '_reliure.json'))['liens']
new_rel = json.load(open('_reliure.json'))['liens']


def effet(nn, pg, i, x, rel):
    a = x.get('action')
    if a == 'page':
        return nn + ':' + x['cible']
    if a == 'hors':
        return rel.get(nn, {}).get(pg, {}).get(str(i))
    return a


for arg in sys.argv[1:]:
    nn, n = arg.split(':', 1)
    ni, nd = decisions.charger(nn)
    od = json.load(open(S + 'parties/%s/decisions.json' % nn))
    of = decisions.fusionner(ni, od)[0]
    nf = decisions.fusionner(ni, nd)[0]
    p = [p for p in ni['pages'] if p['page'] == n][0]
    print('==', arg)
    for e in p['elements']:
        a, b = effet(nn, n, e['i'], of[n][e['i']], old_rel), effet(nn, n, e['i'], nf[n][e['i']], new_rel)
        if a != b and e['zone'] != 'note':
            print('  #%d %s « %s » : %s -> %s' % (e['i'], e['zone'], e['libelle'][:30], a, b))
