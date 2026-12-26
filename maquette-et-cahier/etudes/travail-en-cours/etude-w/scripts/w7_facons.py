"""Lot W7 (19/12/2026) : façon de chaque page d'après controles/pages-suivies.json (le plus récent, 17:22).
Usage : python3 -I w7_facons.py <page> [...]   (pages relatives à EC)"""
import json
import os
import re
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
PS = json.load(open(R + 'controles/pages-suivies.json', encoding='utf-8'))
ECART = {x['page']: x for x in PS['ecartees']}
SUIVIES = {x['page']: x for x in PS['suivies']}
COPIES_DE = {}
for g in PS['groupes_de_copies']:
    for c in g['copies']:
        COPIES_DE[c] = g['source']
SOURCES = {g['source']: g['copies'] for g in PS['groupes_de_copies']}


def page_a_part(pg):
    d, f = pg.split('/', 1)
    return 'images-module-1d/%s-%s' % (d, f)


def origine(pg):
    m = re.match(r'images-module-1d/(images-remises-p1-p2|images-(?:module|remises)-[0-9a-z]+(?:-exemples)?)-(.*)$', pg)
    return (m.group(1) + '/' + m.group(2)) if m else None


def facon(pg):
    """(page à changer, façon, source ou origine, mot)"""
    if pg.startswith('site-public/'):
        return pg, 'claude', None, 'site public'
    e = ECART.get(pg)
    if e and e['raison'] == 'page à part':
        return e['se_controle_par'], 'part', pg, 'original : sa page à part'
    if e and e['raison'] == 'copie identique':
        return pg, 'copie', e['se_controle_par'], 'copie identique'
    if e:
        return pg, 'ecartee', e.get('se_controle_par'), e['raison']
    if pg in COPIES_DE:
        return pg, 'copie', COPIES_DE[pg], 'copie (groupe de copies)'
    if pg.startswith('images-module-1d/') or pg.startswith('images-module-1c/'):
        o = origine(pg)
        if o and ECART.get(o, {}).get('raison') == 'page à part' and ECART[o]['se_controle_par'] == pg:
            return pg, 'part', o, 'page à part existante'
        return pg, 'claude', None, 'page de 1d/1c suivie'
    nom = pg.split('/')[-1]
    if pg in SUIVIES:
        if re.match(r'(R\d|Q\d)', nom):
            return pg, 'cabinet', None, 'écran du cabinet'
        return pg, 'claude', None, 'page suivie'
    return pg, '?', None, 'inconnue de pages-suivies'


if __name__ == '__main__':
    for pg in sys.argv[1:]:
        f = facon(pg)
        print(pg, '->', f[1], '|', f[0], '|', f[2], '|', f[3], '| copies :', SOURCES.get(f[0], []))
