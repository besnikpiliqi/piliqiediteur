"""travail/W25/controle-restauration.py après le lot W26 : les index de la copie d'avant W25 sont portés aux pages
d'aujourd'hui avant la comparaison (onglets insérés par W26a : decalages.json ; pages corrigées par W26b : alignement de
l'inventaire d'avant W26 sur l'inventaire actuel). Une entrée d'un lot d'avant W25 doit se retrouver telle quelle dans
decisions.json, sauf si un lot W25 ou W26 (lien posé par <lot>-liens-pages-corrigees.json) décide désormais cet élément,
ou si l'élément a été retiré d'une page corrigée par W26b. Compte les écarts (doit être 0). N'écrit rien.

Usage : python3 -I controle-restauration-w26.py"""
import difflib
import json
import os
import re

R = '/tmp/claude-0/s/776445562285/scratchpad'
AVANT = os.path.join(R, 'retires', 'w25', 'avant-tgz')
MOTEUR = os.path.join(R, 'maquette-cliquable', 'moteur')
W = os.path.join(R, 'etude-w20')
AVANT_W26 = os.path.join(W, 'travail', 'W26', 'tmp-avant', 'parties')
CHAMPS = ('decision', 'cible', 'cible_hors', 'candidats_hors', 'ecran', 'au_plus_proche', 'w20')


def lire(f):
    with open(f, encoding='utf8') as h:
        return json.load(h)


def norm(s):
    return re.sub(r'\s+', ' ', (s or '')).strip()


def inventaire(f):
    return {p['page']: p['elements'] for p in lire(f)['pages']} if os.path.isfile(f) else {}


def main():
    dec = {}
    for d in lire(os.path.join(W, 'travail', 'W26', 'decalages.json')):
        for z in d['parties']:
            if 'insertions' in z:
                dec[d['page']] = z['insertions']
    corrigees_b = {c['page'] for c in lire(os.path.join(W, 'lots', 'W26b.json'))['pages_a_corriger']}
    poses = set()
    for nom in ('W26a', 'W26b'):
        f = os.path.join(W, 'lots', nom + '-liens-pages-corrigees.json')
        if os.path.isfile(f):
            poses |= {(x['page'], norm(x['libelle'])) for x in lire(f)}
    ecarts, repris_w25, repris_w26, retires, pareilles = [], 0, 0, 0, 0
    for nn in sorted(os.listdir(AVANT)):
        fa = os.path.join(AVANT, nn, 'decisions.json')
        fn = os.path.join(MOTEUR, 'parties', nn, 'decisions.json')
        if not (os.path.isfile(fa) and os.path.isfile(fn)):
            continue
        vieux = inventaire(os.path.join(AVANT_W26, nn, 'inventaire.json'))
        neuf = inventaire(os.path.join(MOTEUR, 'parties', nn, 'inventaire.json'))
        cartes = {}
        maintenant = {}
        for e in lire(fn).get('elements', []):
            maintenant.setdefault((e.get('page'), e.get('index')), e)
        for e in lire(fa).get('elements', []):
            if 'w20' not in e or e.get('w20') == 'reparation':
                continue
            p, i = e.get('page'), e.get('index')
            if p in corrigees_b and p in vieux and p in neuf:
                if p not in cartes:
                    a = [norm(x['libelle']) for x in vieux[p]]
                    b = [norm(x['libelle']) for x in neuf[p]]
                    c = {}
                    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
                        if tag == 'equal':
                            for k in range(i2 - i1):
                                c[i1 + k] = j1 + k
                    cartes[p] = c
                # la copie d'avant W26 a le même index que la copie d'avant W25 (contrôle à 0 écart avant le lot)
                j = cartes[p].get(i)
                if j is None:
                    retires += 1
                    continue
                i = j
            elif p in dec and isinstance(i, int):
                i = i + sum(x['n'] for x in dec[p] if i > x['apres_index'])
            m = maintenant.get((p, i))
            if m is not None and str(m.get('w20') or '').startswith('W25'):
                repris_w25 += 1
                continue
            if m is None or any(m.get(c) != e.get(c) for c in CHAMPS):
                if m is not None and m.get('w20') == 'corrigees' and (p, norm(m.get('libelle'))) in poses:
                    repris_w26 += 1
                    continue
                ecarts.append((nn, (p, i), e.get('w20'), (m or {}).get('w20'), (m or {}).get('decision')))
            else:
                pareilles += 1
    print('entrées des lots d\'avant W25 retrouvées telles quelles :', pareilles)
    print('reprises par un lot W25 :', repris_w25)
    print('reprises par un lien posé par W26 :', repris_w26)
    print('éléments retirés d\'une page corrigée par W26b :', retires)
    print('écarts :', len(ecarts))
    for x in ecarts[:40]:
        print('  ', x)
    raise SystemExit(1 if ecarts else 0)


main()
