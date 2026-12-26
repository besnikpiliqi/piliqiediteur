"""Vague A : garde à des boutons non redessinés la cible qu'ils avaient en v21, que la relance des suggestions de
l'inventaire (index_global) aurait changée, et mène « Factures » de N23.9 (S. Haddad) à sa page de la même partie, F6.10
étant maintenant vue par un vendeur. La liste des boutons est lue une fois dans ecarts-liens.json et gardée dans
maintien-w29.json ; se relance sans effet. Usage : python3 -I maintien_w29.py [--ecrire]"""
import json
import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
from caisses_w29 import MOT, lire, ecrire  # noqa: E402

ADMIN = 'F26.20-menu-du-compte-panneau-administrateur'
SOCIETE = 'E26.2-menu-du-compte-societe-informations-legales'


def liste():
    f = os.path.join(ICI, 'maintien-w29.json')
    if os.path.isfile(f):
        return lire(f)
    out = []
    for e in lire(os.path.join(ICI, 'ecarts-liens.json')):
        if e['sorte'] != 'cible changée':
            continue
        nn, pg = e['page'].split(':', 1)
        av, ap = e['avant'][0] or '', e['apres'][0] or ''
        if e['zone'] == 'entete' and ADMIN in av and SOCIETE in ap:
            out.append({'partie': nn, 'page': pg, 'index': e['i'], 'libelle': e['libelle'],
                        'decision': {'decision': 'hors', 'cible_hors': '26:' + ADMIN,
                                     'raison': 'W29 : le menu du compte d’un administrateur reste celui de la v21 '
                                               '(panneau d’un administrateur, même sorte de compte)'}})
        elif nn == '23' and pg.startswith('N23.9-') and e['zone'] == 'menu' and e['libelle'] == 'Factures':
            out.append({'partie': nn, 'page': pg, 'index': e['i'], 'libelle': e['libelle'],
                        'decision': {'decision': 'page', 'cible': 'E23.6-menu-etablissement-paiement-en-ligne',
                                     'raison': 'W29 : « Factures » du même compte dans la partie (F6.10 est vue par un vendeur)'}})
    ecrire(f, out)
    return out


def main():
    faire = '--ecrire' in sys.argv
    par = {}
    for x in liste():
        inv = {p['page']: p['elements'] for p in lire(MOT + 'parties/%s/inventaire.json' % x['partie'])['pages']}
        e = inv[x['page']][x['index']]
        assert e['libelle'].startswith(x['libelle']), (x, e['libelle'])
        d = dict(x['decision'])
        d.update(w20='W29', w16='nouveau', page=x['page'], index=x['index'], libelle=e['libelle'])
        par.setdefault(x['partie'], []).append(d)
    for nn, ns in par.items():
        cles = {(d['page'], d['index']) for d in ns}
        fd, fw = MOT + 'parties/%s/decisions.json' % nn, MOT + 'parties/%s/w20.json' % nn
        dec = lire(fd)
        w = lire(fw) if os.path.isfile(fw) else {'partie': nn, 'entrees': []}
        dec['elements'] = [d for d in dec.get('elements', []) if (d.get('page'), d.get('index')) not in cles] + ns
        w['entrees'] = [d for d in w['entrees'] if (d['page'], d['index']) not in cles] + ns
        if faire:
            ecrire(fd, dec)
            ecrire(fw, w)
        print(nn, len(ns))
    return 0


if __name__ == '__main__':
    sys.exit(main())
