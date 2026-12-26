"""Lot W24 (21/12/2026, sur le modèle de w19_realigne.py) : réaligne les décisions par élément après les pages refaites
par W22, W23 et W24 (pages corrigées en place : les index des boutons ont bougé).

Usage : python3 -I w24_realigne.py NN [NN ...]   (depuis n'importe où ; relancer inventaire.py des parties avant)

Ancien ordre : sauvegardes-moteur/avant-w24/NN/inventaire.json. Nouvel ordre : moteur/parties/NN/inventaire.json.
Pour chaque page dont la suite des libellés a changé, les deux suites sont alignées (difflib).
Entrées traitées :
  - parties/NN/w20.json (« entrees »), sauf celles des lots posés sur le nouvel ordre (W22 et après, « corrigees ») ;
  - parties/NN/decisions.json (« elements »), sauf pour 13 et 24 (leur générateur lit l'inventaire du jour) et sauf
    les entrées « w20 » (elles reviennent de w20.json par « integrer.py appliquer »).
Règle pour une entrée d'une page changée : valable dans l'ancien ordre (même libellé à son index) -> index de son
élément dans la nouvelle page (retirée si l'élément a disparu) ; sinon, valable dans le nouvel ordre -> gardée ;
sinon retirée. Chaque entrée gardée d'une page changée reçoit "w24": "réaligné" et n'est plus jamais retouchée
(script idempotent). Les règles de decisions.json dont la clé n'existe plus dans l'inventaire sont retirées.
Journal : moteur/parties/NN/outils/w24-realigne.txt."""
import difflib
import json
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(ICI)
MOTEUR = os.path.join(RACINE, 'moteur')
AVANT = os.path.join(RACINE, 'sauvegardes-moteur', 'avant-w24')
NOUVEAUX = {'W22', 'W22b', 'W23c', 'W23d', 'W23e', 'W23f', 'W24a2', 'corrigees'}
GENERES = {'13', '24'}
sys.path.insert(0, MOTEUR)
from decisions import _cle_ok  # noqa: E402


def norm(s):
    return re.sub(r'\s+', ' ', (s or '')).strip()


def carte(vieux, neuf):
    """index ancien -> index nouveau (même libellé), None si l'élément a disparu ; None tout court si rien n'a changé."""
    a = [norm(e['libelle']) for e in vieux]
    b = [norm(e['libelle']) for e in neuf]
    if a == b:
        return None
    m = {i: None for i in range(len(a))}
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag == 'equal':
            for k in range(i2 - i1):
                m[i1 + k] = j1 + k
        elif tag == 'replace' and (i2 - i1) == (j2 - j1):
            for k in range(i2 - i1):
                if a[i1 + k] == b[j1 + k]:
                    m[i1 + k] = j1 + k
    return m


def realigner(liste, pv, pn, cartes, journal, quoi, ignorer):
    gardees, cpt = [], {'deplacees': 0, 'retirees': 0, 'gardees': 0}
    for e in liste:
        page = e.get('page')
        if 'w24' in e or page not in cartes or ignorer(e):
            gardees.append(e)
            continue
        i = e.get('index')
        lib = norm(e.get('libelle', e.get('label')))
        vieux, neuf = pv[page], pn[page]
        if isinstance(i, int) and 0 <= i < len(vieux) and norm(vieux[i]['libelle']) == lib:
            j = cartes[page].get(i)
            if j is None:
                cpt['retirees'] += 1
                journal.append('%s : retirée (élément disparu) : %s #%d « %s » (%s)' % (quoi, page, i, lib, e.get('decision')))
                continue
            if j != i:
                cpt['deplacees'] += 1
                journal.append('%s : déplacée : %s #%d -> #%d « %s »' % (quoi, page, i, j, lib))
            gardees.append(dict(e, index=j, w24='réaligné'))
        elif isinstance(i, int) and 0 <= i < len(neuf) and norm(neuf[i]['libelle']) == lib:
            cpt['gardees'] += 1
            journal.append('%s : gardée (déjà dans le nouvel ordre) : %s #%d « %s »' % (quoi, page, i, lib))
            gardees.append(dict(e, w24='réaligné'))
        else:
            cpt['retirees'] += 1
            journal.append('%s : retirée (libellé introuvable à son index) : %s #%s « %s » (%s)' % (quoi, page, i, lib, e.get('decision')))
    return gardees, cpt


def traiter(nn):
    f_inv_v = os.path.join(AVANT, nn, 'inventaire.json')
    if not os.path.isfile(f_inv_v):
        print('%s : pas d’inventaire d’avant W24, rien à faire' % nn)
        return
    inv_v = json.load(open(f_inv_v, encoding='utf8'))
    inv_n = json.load(open(os.path.join(MOTEUR, 'parties', nn, 'inventaire.json'), encoding='utf8'))
    pv = {p['page']: p['elements'] for p in inv_v['pages']}
    pn = {p['page']: p['elements'] for p in inv_n['pages']}
    cartes = {}
    for page in pn:
        if page in pv:
            c = carte(pv[page], pn[page])
            if c is not None:
                cartes[page] = c
    journal = []
    resume = ['%s : %d pages changées' % (nn, len(cartes))]
    f_w20 = os.path.join(MOTEUR, 'parties', nn, 'w20.json')
    if os.path.isfile(f_w20):
        w = json.load(open(f_w20, encoding='utf8'))
        w['entrees'], c = realigner(w.get('entrees', []), pv, pn, cartes, journal, 'w20.json',
                                    lambda e: e.get('w20') in NOUVEAUX)
        json.dump(w, open(f_w20, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
        resume.append('w20.json : %(deplacees)d déplacées, %(retirees)d retirées, %(gardees)d gardées' % c)
    f_dec = os.path.join(MOTEUR, 'parties', nn, 'decisions.json')
    if nn not in GENERES and os.path.isfile(f_dec):
        dec = json.load(open(f_dec, encoding='utf8'))
        dec['elements'], c = realigner(dec.get('elements', []), pv, pn, cartes, journal, 'decisions.json',
                                       lambda e: 'w20' in e)
        cles = {el['cle'] for p in inv_n['pages'] for el in p['elements']}
        regles = []
        for r in dec.get('regles', []):
            if r.get('cle') and not any(_cle_ok(r['cle'], k) for k in cles):
                journal.append('règle retirée (clé disparue de l’inventaire) : %s (%s)' % (r['cle'], r.get('decision')))
                continue
            regles.append(r)
        dec['regles'] = regles
        json.dump(dec, open(f_dec, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
        resume.append('decisions.json : %(deplacees)d déplacées, %(retirees)d retirées, %(gardees)d gardées' % c)
    os.makedirs(os.path.join(MOTEUR, 'parties', nn, 'outils'), exist_ok=True)
    with open(os.path.join(MOTEUR, 'parties', nn, 'outils', 'w24-realigne.txt'), 'a', encoding='utf8') as o:
        o.write('\n'.join(journal) + ('\n' if journal else ''))
    print(' ; '.join(resume))


if __name__ == '__main__':
    for nn in sys.argv[1:]:
        traiter(nn)
