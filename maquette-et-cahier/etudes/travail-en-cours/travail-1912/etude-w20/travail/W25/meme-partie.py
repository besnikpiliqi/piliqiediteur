"""Lot W25 : un élément « hors » non relié dont la cible proposée (`cible_hors`) est une page servie de SA partie
(relier.py ne relie qu'entre parties) devient un lien dans la partie (`page`). « 3: » se lit « 03: ».
Écrit dans parties/NN/w20.json (marquées "w20": "W25-meme-partie", remplacées à chaque passage).
Usage : python3 -I meme-partie.py [ecrire]"""
import collections
import json
import os
import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/outils')
import integrer as I  # noqa: E402
from assembler import lire_index  # noqa: E402
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W25')
from garde import page_permise  # noqa: E402

LOT = 'W25-meme-partie'
ICI = os.path.dirname(os.path.abspath(__file__))
ALIAS = {'3': '03'}


def main():
    ecrire = len(sys.argv) > 1 and sys.argv[1] == 'ecrire'
    rel = json.load(open(os.path.join(ICI, 'releve.json'), encoding='utf8'))
    neuves, laisses = collections.defaultdict(list), []
    servies = {}
    for x in rel:
        if x['action'] != 'hors' or not x['cible_hors'] or x['partie'] == 'roles':
            continue
        mm, cible = x['cible_hors'].split(':', 1)
        mm = ALIAS.get(mm, mm)
        if mm != x['partie']:
            continue
        nn = x['partie']
        if nn not in servies:
            servies[nn] = {p[0] for p in lire_index(nn)[0]}
        if cible not in servies[nn] or cible == x['page'] or not page_permise(nn, x['page'], x['zone'], cible):
            laisses.append('%s:%s #%d « %s » -> %s' % (nn, x['page'], x['i'], x['libelle'], x['cible_hors']))
            continue
        neuves[nn].append({'decision': 'page', 'cible': cible, 'raison': 'W25 : cible proposée dans la même partie (%s)' % x['cible_hors'],
                           'w20': LOT, 'page': x['page'], 'index': x['i'], 'libelle': x['libelle'], 'w16': 'nouveau'})
    print('liens dans la partie : %d ; laissés : %d' % (sum(len(v) for v in neuves.values()), len(laisses)))
    print(sorted((k, len(v)) for k, v in neuves.items()))
    for l in laisses:
        print('   ', l)
    if ecrire:
        for nn, l in neuves.items():
            fw = os.path.join(I.MOTEUR, 'parties', nn, 'w20.json')
            old = I.lire_json(fw)['entrees'] if os.path.isfile(fw) else []
            cles = {(x['page'], x['index']) for x in l}
            garde = [x for x in old if (x['page'], x['index']) not in cles]
            I.ecrire_json(fw, {'partie': nn, 'entrees': garde + l})


if __name__ == '__main__':
    main()
