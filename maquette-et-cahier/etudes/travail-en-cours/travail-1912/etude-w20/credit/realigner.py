"""Crédit de TVA de départ (20/12/2026) : recale les numéros des boutons des pages corrigées par corriger.py.

Ancien ordre : maquette-cliquable/sauvegardes-moteur/avant-credit/NN/inventaire.json (pris avant la correction).
Nouvel ordre : moteur/parties/NN/inventaire.json (inventaire.py relancé après la correction).
Pour chaque page corrigée, les deux suites d'éléments (zone, libellé, geste) s'alignent (difflib) ; la correction
n'ôte que des éléments : toute autre différence arrête le script sans rien écrire.
Les règles d'une partie dont la clé n'existe plus dans son inventaire sont retirées.
Chaque entrée (page, index) de chaque magasin, marquée ou non, prend l'index de son élément dans la page corrigée ;
une entrée dont l'élément a été ôté est retirée ; une entrée dont le libellé ne correspond déjà plus à l'ancien
élément est laissée telle quelle et notée au journal.
Magasins : moteur/parties/NN/decisions.json (elements), moteur/parties/NN/w20.json (entrees), etude-w20/plan.json
(boutons), etude-w20/travail/reste-104, reste-130 et reste-hors-decisions.json.
Partie 24 (refaire.sh : generer.py numérote sur l'inventaire courant, puis w16_realigne.py compare à avant-w16) :
les pages corrigées de la partie 24 prennent, dans sauvegardes-moteur/avant-w16/24/inventaire.json, leur nouvelle
suite d'éléments, pour que w16_realigne.py ne les déplace pas.

Usage : python3 -I realigner.py essai|ecrire
"""
import difflib
import json
import os
import re
import shutil
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad'
sys.path.insert(0, R + '/maquette-cliquable/moteur')
from decisions import _cle_ok  # noqa: E402
MC = R + '/maquette-cliquable'
MOTEUR = MC + '/moteur/parties'
AVANT = MC + '/sauvegardes-moteur/avant-credit'
W = R + '/etude-w20'
LISTE = W + '/travail/credit-maquette.json'
GARDE = re.compile(r'^(TVA ·|TVA de la société|TVA du mois|Accord sur)')


def norm(s):
    return re.sub(r'\s+', ' ', (s or '')).strip()


def sig(e):
    return (e.get('zone'), norm(e.get('libelle')), e.get('data_a') or '')


def lire(f):
    return json.load(open(f, encoding='utf8'))


def ecrire(f, d):
    json.dump(d, open(f, 'w', encoding='utf8'), ensure_ascii=False, indent=1)


def cartes():
    res = lire(LISTE)
    pages = {}
    for nn, page, chem, st, titre, sp, compte, origine in res:
        if not GARDE.match(titre):
            pages.setdefault(nn, set()).add(page)
    out, vieux_de, neuf_de = {}, {}, {}
    for nn, ps in pages.items():
        iv = {p['page']: p['elements'] for p in lire(os.path.join(AVANT, nn, 'inventaire.json'))['pages']}
        inn = {p['page']: p['elements'] for p in lire(os.path.join(MOTEUR, nn, 'inventaire.json'))['pages']}
        for page in ps:
            a, b = [sig(e) for e in iv[page]], [sig(e) for e in inn[page]]
            m = {}
            for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
                if tag == 'equal':
                    for k in range(i2 - i1):
                        m[i1 + k] = j1 + k
                elif tag == 'delete':
                    for k in range(i1, i2):
                        m[k] = None
                else:
                    raise SystemExit('ARRÊT : %s:%s : %s %s -> %s (la correction ne doit qu\'ôter)' % (
                        nn, page, tag, a[i1:i2], b[j1:j2]))
            out[(nn, page)] = m
            vieux_de[(nn, page)] = iv[page]
            neuf_de[(nn, page)] = inn[page]
    return out, vieux_de, neuf_de


def remapper(liste, nn_de, carte, vieux_de, neuf_de, journal, ou):
    garde, n_dep, n_ret = [], 0, 0
    for x in liste:
        nn = nn_de(x)
        cle = (nn, x.get('page'))
        i = x.get('index')
        if cle not in carte or not isinstance(i, int):
            garde.append(x)
            continue
        vieux = vieux_de[cle]
        lib = norm(x.get('libelle', x.get('label')))
        if not (0 <= i < len(vieux)) or (lib and norm(vieux[i]['libelle']) != lib):
            journal.append('%s : incohérente avant la correction, laissée : %s:%s #%s « %s »' % (ou, nn, x['page'], i, lib))
            garde.append(x)
            continue
        j = carte[cle][i]
        if j is None:
            n_ret += 1
            journal.append('%s : retirée (élément ôté) : %s:%s #%d « %s » (%s)' % (ou, nn, x['page'], i, lib, x.get('decision')))
            continue
        if norm(neuf_de[cle][j]['libelle']) != norm(vieux[i]['libelle']):
            raise SystemExit('ARRÊT : libellé changé %s:%s #%d -> #%d' % (nn, x['page'], i, j))
        if j != i:
            n_dep += 1
            x = dict(x, index=j)
        garde.append(x)
    return garde, n_dep, n_ret


def main(mode):
    carte, vieux_de, neuf_de = cartes()
    parties = sorted({nn for nn, _ in carte})
    journal, bilan = [], []
    ecritures = []
    for nn in parties:
        f = os.path.join(MOTEUR, nn, 'decisions.json')
        d = lire(f)
        d['elements'], a, b = remapper(d.get('elements', []), lambda x, nn=nn: nn, carte, vieux_de, neuf_de, journal, nn + '/decisions.json')
        cles = {el['cle'] for p in lire(os.path.join(MOTEUR, nn, 'inventaire.json'))['pages'] for el in p['elements']}
        regles = []
        for r in d.get('regles', []):
            if r.get('cle') and not any(_cle_ok(r['cle'], c) for c in cles):
                journal.append('%s/decisions.json : règle retirée (clé disparue de l\'inventaire) : %s (%s)' % (nn, r['cle'], r.get('decision')))
                continue
            regles.append(r)
        n_r = len(d.get('regles', [])) - len(regles)
        d['regles'] = regles
        ecritures.append((f, d))
        bilan.append('%s/decisions.json : %d déplacées, %d retirées, %d règles retirées' % (nn, a, b, n_r))
        f = os.path.join(MOTEUR, nn, 'w20.json')
        if os.path.isfile(f):
            d = lire(f)
            d['entrees'], a, b = remapper(d.get('entrees', []), lambda x, nn=nn: nn, carte, vieux_de, neuf_de, journal, nn + '/w20.json')
            ecritures.append((f, d))
            bilan.append('%s/w20.json : %d déplacées, %d retirées' % (nn, a, b))
    f = os.path.join(W, 'plan.json')
    plan = lire(f)
    a = b = 0
    for e in plan:
        e['boutons'], x, y = remapper(e['boutons'], lambda x: x.get('partie'), carte, vieux_de, neuf_de, journal, 'plan.json ' + e['id'])
        a, b = a + x, b + y
        e['nb_boutons'] = len(e['boutons']) if 'nb_boutons' in e else e.get('nb_boutons')
    ecritures.append((f, plan))
    bilan.append('plan.json : %d déplacées, %d retirées' % (a, b))
    for nom in ('reste-104-decisions.json', 'reste-130-decisions.json', 'reste-hors-decisions.json'):
        f = os.path.join(W, 'travail', nom)
        d = lire(f)
        d, a, b = remapper(d, lambda x: x.get('partie'), carte, vieux_de, neuf_de, journal, nom)
        ecritures.append((f, d))
        bilan.append('%s : %d déplacées, %d retirées' % (nom, a, b))
    f16 = MC + '/sauvegardes-moteur/avant-w16/24/inventaire.json'
    inv16 = lire(f16)
    n16 = 0
    for p in inv16['pages']:
        if ('24', p['page']) in carte:
            p['elements'] = neuf_de[('24', p['page'])]
            n16 += 1
    ecritures.append((f16, inv16))
    bilan.append('avant-w16/24 : %d pages remises à la nouvelle suite' % n16)
    print('\n'.join(bilan))
    print('journal : %d lignes' % len(journal))
    if mode == 'ecrire':
        sauve = W + '/retires/avant-credit'
        os.makedirs(sauve, exist_ok=True)
        for f, d in ecritures:
            cible = os.path.join(sauve, f.replace('/', '_'))
            if not os.path.exists(cible):
                shutil.copy2(f, cible)
            ecrire(f, d)
        open(W + '/credit/journal-realigner.txt', 'w', encoding='utf8').write('\n'.join(journal) + '\n')
        print('écrit')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'essai')
