"""Remet dans les w20.json les décisions des lots d'avant W25 (W20b à W24, corrigees, manuel, telechargements) que le pas
« réparation » de integrer.py preparer (lot W25) a remplacées par une entrée « reparation ».

Usage :  python3 -I restaurer-lots.py            essai : compte, n'écrit rien
         python3 -I restaurer-lots.py --ecrire   écrit les w20.json (copie de chacun dans retires/w25/w20-avant-restauration/)

Une clé (page, index) se restaure seulement si :
  - sa première entrée actuelle (celle qu'appliquer garde) est une entrée « reparation » ;
  - la copie d'avant W25 (retires/w25/parties-w20-decisions.avant-w25.tgz, extraite dans retires/w25/avant-tgz) a pour elle
    une entrée qui n'est pas « reparation » ;
  - aucune entrée d'un lot W25 n'existe pour elle ;
  - le libellé de l'entrée d'avant W25 est encore celui de l'élément de l'inventaire actuel (sinon la page a changé : on garde
    l'entrée actuelle et on la signale).
L'entrée restaurée prend la place des entrées « reparation » de sa clé (même position dans la liste).
"""
import json
import os
import re
import shutil
import sys
import unicodedata

R = '/tmp/claude-0/s/776445562285/scratchpad'
AVANT = os.path.join(R, 'retires', 'w25', 'avant-tgz')
MOTEUR = os.path.join(R, 'maquette-cliquable', 'moteur')
COPIE = os.path.join(R, 'retires', 'w25', 'w20-avant-restauration')


def norm(s):
    s = unicodedata.normalize('NFC', s or '')
    s = s.replace('\u2019', "'").replace('\u00a0', ' ').replace('\u202f', ' ')
    return re.sub(r'\s+', ' ', s).strip()


def lire(f):
    with open(f, encoding='utf8') as h:
        return json.load(h)


def est_w25(e):
    return str(e.get('w20') or '').startswith('W25')


def main():
    ecrire = '--ecrire' in sys.argv
    total = {'restaurees': 0, 'libelle_change': 0, 'avec_w25': 0, 'deja_bonnes': 0}
    signales = []
    parties = sorted(d for d in os.listdir(AVANT) if os.path.isfile(os.path.join(AVANT, d, 'w20.json')))
    for nn in parties:
        fn = os.path.join(MOTEUR, 'parties', nn, 'w20.json')
        if not os.path.isfile(fn):
            continue
        anciennes = {}
        for e in lire(os.path.join(AVANT, nn, 'w20.json'))['entrees']:
            if e.get('w20') != 'reparation':
                anciennes.setdefault((e['page'], e['index']), e)
        actuel = lire(fn)
        entrees = actuel['entrees']
        par_cle = {}
        for e in entrees:
            par_cle.setdefault((e['page'], e['index']), []).append(e)
        inv = lire(os.path.join(MOTEUR, 'parties', nn, 'inventaire.json'))
        libelles = {p['page']: [x['libelle'] for x in p['elements']] for p in inv['pages']}
        a_restaurer = {}
        for k, liste in par_cle.items():
            if liste[0].get('w20') != 'reparation' or k not in anciennes:
                continue
            if any(est_w25(e) for e in liste):
                total['avec_w25'] += 1
                signales.append((nn, k, 'entrée W25 présente : gardée'))
                continue
            vieux = anciennes[k]
            libs = libelles.get(k[0])
            lib_vieux = vieux.get('libelle', vieux.get('label'))
            if libs is None or not (0 <= k[1] < len(libs)) or norm(lib_vieux) != norm(libs[k[1]]):
                total['libelle_change'] += 1
                signales.append((nn, k, 'libellé changé : « %s » / « %s »' % (
                    lib_vieux, libs[k[1]] if libs and 0 <= k[1] < len(libs) else '(absent)')))
                continue
            a_restaurer[k] = vieux
        if not a_restaurer:
            continue
        neuves, posees = [], set()
        for e in entrees:
            k = (e['page'], e['index'])
            if k in a_restaurer:
                if e.get('w20') == 'reparation':
                    if k not in posees:
                        neuves.append(a_restaurer[k])
                        posees.add(k)
                    continue
            neuves.append(e)
        total['restaurees'] += len(a_restaurer)
        print('%s : %d clés restaurées (entrées %d -> %d)' % (nn, len(a_restaurer), len(entrees), len(neuves)))
        if ecrire:
            os.makedirs(os.path.join(COPIE, nn), exist_ok=True)
            c = os.path.join(COPIE, nn, 'w20.json')
            if not os.path.isfile(c):
                shutil.copy2(fn, c)
            actuel['entrees'] = neuves
            with open(fn, 'w', encoding='utf8') as h:
                json.dump(actuel, h, ensure_ascii=False, indent=1)
    print(total)
    for s in signales:
        print('  signalé', s)
    print('écrit' if ecrire else 'essai : rien écrit')


if __name__ == '__main__':
    main()
