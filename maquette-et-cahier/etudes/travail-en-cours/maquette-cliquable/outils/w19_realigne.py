"""Lot W19 (20/12/2026, copie de w16_realigne.py) : réaligne les décisions par élément d'une partie après la reprise de ses pages.

Usage : python3 -I w16_realigne.py NN [NN ...]   (depuis n'importe où)

Ancien ordre des éléments : sauvegardes-moteur/avant-w19/NN/inventaire.json (inventaire d'avant W16).
Nouvel ordre : moteur/parties/NN/inventaire.json (relancer inventaire.py avant).
Pour chaque page dont la suite des libellés a changé, les deux suites sont alignées (difflib) ; chaque entrée
de `elements` prend l'index de son élément dans la nouvelle page, avec le même libellé, et reçoit "w16": "réaligné".
Une entrée dont l'élément a disparu de la page est retirée (journal). Les entrées qui portent déjà "w16"
("réaligné" ou "nouveau", posé par l'agent sur ses propres entrées) ne sont jamais touchées : le script est idempotent,
et se relance après un générateur de la partie (refaire.sh).
Les règles dont la clé n'existe plus dans l'inventaire sont retirées (journal).
Journal : moteur/parties/NN/outils/w19-realigne.txt."""
import difflib
import json
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(ICI)
MOTEUR = os.path.join(RACINE, 'moteur')
AVANT = os.path.join(RACINE, 'sauvegardes-moteur', 'avant-w19')
sys.path.insert(0, MOTEUR)
from decisions import _cle_ok  # noqa: E402


def norm(s):
    return re.sub(r'\s+', ' ', (s or '')).strip()


def carte(vieux, neuf):
    """index ancien -> index nouveau (même libellé), None si l'élément a disparu."""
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
            # même nombre d'éléments remplacés : garder la place seulement si le libellé est le même
            for k in range(i2 - i1):
                if a[i1 + k] == b[j1 + k]:
                    m[i1 + k] = j1 + k
    return m


def traiter(nn):
    f_dec = os.path.join(MOTEUR, 'parties', nn, 'decisions.json')
    inv_v = json.load(open(os.path.join(AVANT, nn, 'inventaire.json'), encoding='utf8'))
    inv_n = json.load(open(os.path.join(MOTEUR, 'parties', nn, 'inventaire.json'), encoding='utf8'))
    dec = json.load(open(f_dec, encoding='utf8'))
    pv = {p['page']: p['elements'] for p in inv_v['pages']}
    pn = {p['page']: p['elements'] for p in inv_n['pages']}
    cartes = {}
    for page in pn:
        if page in pv:
            c = carte(pv[page], pn[page])
            if c is not None:
                cartes[page] = c
    journal = []
    gardees = []
    deplacees = retirees = 0
    for e in dec.get('elements', []):
        if 'w19' in e or e.get('page') not in cartes:
            gardees.append(e)
            continue
        page, i = e['page'], e.get('index')
        lib = norm(e.get('libelle', e.get('label')))
        vieux = pv[page]
        if not isinstance(i, int) or not (0 <= i < len(vieux)) or norm(vieux[i]['libelle']) != lib:
            journal.append('incohérente avant W16, gardée telle quelle : %s #%s « %s »' % (page, i, lib))
            gardees.append(e)
            continue
        j = cartes[page].get(i)
        if j is None:
            retirees += 1
            journal.append('retirée (élément disparu de la page) : %s #%d « %s » (%s)' % (page, i, lib, e.get('decision')))
            continue
        if j != i:
            deplacees += 1
            journal.append('déplacée : %s #%d -> #%d « %s »' % (page, i, j, lib))
        e = dict(e, index=j, w19='réaligné')
        gardees.append(e)
    dec['elements'] = gardees
    cles = {el['cle'] for p in inv_n['pages'] for el in p['elements']}
    regles = []
    for r in dec.get('regles', []):
        if r.get('cle') and not any(_cle_ok(r['cle'], c) for c in cles):
            journal.append('règle retirée (clé disparue de l\'inventaire) : %s (%s)' % (r['cle'], r.get('decision')))
            continue
        regles.append(r)
    dec['regles'] = regles
    json.dump(dec, open(f_dec, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    os.makedirs(os.path.join(MOTEUR, 'parties', nn, 'outils'), exist_ok=True)
    with open(os.path.join(MOTEUR, 'parties', nn, 'outils', 'w19-realigne.txt'), 'a', encoding='utf8') as o:
        o.write('\n'.join(journal) + ('\n' if journal else ''))
    print('%s : %d pages réordonnées, %d entrées déplacées, %d retirées, %d lignes au journal' % (
        nn, len(cartes), deplacees, retirees, len(journal)))


if __name__ == '__main__':
    for nn in sys.argv[1:]:
        traiter(nn)
