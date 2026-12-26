"""Contrôle de la restauration des lots d'avant W25 (restaurer-lots.py).

Pour chaque partie : toute entrée d'élément d'un lot d'avant W25 (entrée de decisions.json portant « w20 », autre que
« reparation », dans la copie retires/w25/avant-tgz) doit se retrouver telle quelle dans decisions.json actuel, sauf si une
entrée d'un lot W25 décide désormais cet élément. Compte les écarts (doit être 0) et les clés reprises par W25.

Usage :  python3 -I controle-restauration.py
"""
import json
import os

R = '/tmp/claude-0/s/776445562285/scratchpad'
AVANT = os.path.join(R, 'retires', 'w25', 'avant-tgz')
MOTEUR = os.path.join(R, 'maquette-cliquable', 'moteur')
CHAMPS = ('decision', 'cible', 'cible_hors', 'candidats_hors', 'ecran', 'au_plus_proche', 'w20')


def lire(f):
    with open(f, encoding='utf8') as h:
        return json.load(h)


def main():
    ecarts, w25, pareilles = [], 0, 0
    for nn in sorted(os.listdir(AVANT)):
        fa = os.path.join(AVANT, nn, 'decisions.json')
        fn = os.path.join(MOTEUR, 'parties', nn, 'decisions.json')
        if not (os.path.isfile(fa) and os.path.isfile(fn)):
            continue
        maintenant = {}
        for e in lire(fn).get('elements', []):
            maintenant.setdefault((e.get('page'), e.get('index')), e)
        for e in lire(fa).get('elements', []):
            if 'w20' not in e or e.get('w20') == 'reparation':
                continue
            k = (e.get('page'), e.get('index'))
            m = maintenant.get(k)
            if m is not None and str(m.get('w20') or '').startswith('W25'):
                w25 += 1
                continue
            if m is None or any(m.get(c) != e.get(c) for c in CHAMPS):
                ecarts.append((nn, k, e.get('w20'), (m or {}).get('w20'), (m or {}).get('decision')))
            else:
                pareilles += 1
    print('entrées des lots d\'avant W25 retrouvées telles quelles :', pareilles)
    print('reprises par un lot W25 :', w25)
    print('écarts :', len(ecarts))
    for x in ecarts[:40]:
        print('  ', x)


if __name__ == '__main__':
    main()
