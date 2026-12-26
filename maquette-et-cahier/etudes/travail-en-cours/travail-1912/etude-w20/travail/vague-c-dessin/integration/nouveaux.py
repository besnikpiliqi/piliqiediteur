"""Version 24 : décide les éléments « à décider » des pages nouvelles et corrigées, par les règles de la version 23.
Menu : la page de la même partie et du même compte qui a l'entrée active (rang de relier.py), sinon « hors » (relier.py).
Contenu et fenêtre : la table A_LA_MAIN, sinon la décision du même bouton (zone et clé) sur une page du même compte
(même partie d'abord, puis même entrée de menu, puis titre le plus proche), puis d'un autre compte du même côté.
Usage : python3 -I nouveaux.py [--ecrire]"""
import collections
import difflib
import sys

sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/vague-c-dessin/integration')
from commun_v24 import *  # noqa: E402,F403
import relier  # noqa: E402
from a_la_main import A_LA_MAIN  # noqa: E402

norm = commun.norm
ECRIRE = '--ecrire' in sys.argv
INV, FIN, DEC, PAGES, SERVIE = {}, {}, {}, {}, []
for nn in PARTS:
    inv, dec = decisions.charger(nn)
    fin, err, _ = decisions.fusionner(inv, dec)
    assert not err, (nn, err[:3])
    INV[nn], FIN[nn], DEC[nn] = inv, fin, dec
    for p in inv['pages']:
        PAGES[(nn, p['page'])] = p
        SERVIE.append((nn, p['page']))
POSITION = {k: j for j, k in enumerate(SERVIE)}

par_entree = collections.defaultdict(list)
for k in SERVIE:
    p = PAGES[k]
    if k[0] == 'roles' or p['a_fenetre'] or relier.ERREUR.search(k[1]) or relier.SUPERPOSE.search(k[1]):
        continue
    for lab in p['menu_actif']:
        par_entree[relier_lab if False else norm(lab)].append(k)

# même bouton, déjà décidé : (zone, clé) -> [(page, élément, décision)]
memes = collections.defaultdict(list)
for k in SERVIE:
    for e in PAGES[k]['elements']:
        x = FIN[k[0]][k[1]][e['i']]
        if e['zone'] in ('contenu', 'fenetre') and x['source'] != 'a_decider' and x.get('action') in ('page', 'hors', 'affichage', 'a_dessiner'):
            if x['action'] == 'hors' and not x.get('cible_hors'):
                continue
            memes[(e['zone'], e['cle'])].append((k, e, x))


def cible_de(k, x):
    if x['action'] == 'page':
        return (k[0], x['cible'])
    if x['action'] == 'hors':
        return tuple(x['cible_hors'].split(':', 1)) if ':' in (x.get('cible_hors') or '') else None
    return None


def vers(nn, page, cible, raison, el):
    """Décision de l'élément de (nn, page) vers la page `cible` = (mm, p)."""
    if cible == (nn, page):
        return {'decision': 'affichage', 'raison': raison}
    d = {'raison': raison}
    if cible[0] == nn:
        d.update(decision='page', cible=cible[1])
        a, b = PAGES[(nn, page)]['compte'], PAGES[cible]['compte']
        if el['zone'] in ('contenu', 'fenetre') and commun.autre_exemple(a, b) is None:
            d = {'decision': 'hors', 'cible_hors': None, 'raison': raison}
    else:
        d.update(decision='hors', cible_hors='%s:%s' % cible)
    return d


def decider(k, e):
    nn, page = k
    p = PAGES[k]
    lib = norm(e['libelle'])
    if e['zone'] == 'menu':
        nu = relier_nu(lib)
        if lib in p['menu_actif']:
            return {'decision': 'affichage', 'raison': 'Vague C : entrée active'}, 'menu actif'
        cands = [c for c in par_entree.get(lib, []) if c[0] == nn and c != k and commun.meme_compte(PAGES[c]['compte'], p['compte'])
                 and PAGES[c]['sp'] == p['sp']]
        if cands:
            c = min(cands, key=lambda c: relier.rang(c, PAGES[c], nn, POSITION, lib))
            return {'decision': 'page', 'cible': c[1], 'raison': 'Vague C : la page du même compte qui montre cette entrée'}, 'menu partie'
        return {'decision': 'hors', 'cible_hors': None, 'raison': 'Vague C : entrée de menu reliée par relier.py'}, 'menu hors'
    for motif, decision in A_LA_MAIN:
        if motif(k, p, e):
            if decision[0] in ('affichage', 'sans_effet'):
                return {'decision': decision[0], 'raison': decision[1]}, 'main'
            if decision[0] == 'a_dessiner':
                return {'decision': 'a_dessiner', 'ecran': decision[1], 'raison': 'Vague C : aucun écran ne le montre'}, 'main'
            c = tuple(decision[0].split(':', 1))
            assert c in PAGES, c
            return vers(nn, page, c, decision[1], e), 'main'
    cands = memes.get((e['zone'], e['cle']), [])

    def note(t):
        kk, ee, x = t
        q = PAGES[kk]
        return (commun.meme_compte(q['compte'], p['compte']), kk[0] == nn, q['menu_actif'] == p['menu_actif'],
                difflib.SequenceMatcher(None, kk[1], page).ratio(), x.get('source') != 'mecanique', -POSITION[kk])
    for meme_seul in (True, False):
        bons = []
        for t in cands:
            kk, ee, x = t
            if kk == k:
                continue
            a, b = p['compte'], PAGES[kk]['compte']
            if meme_seul and not commun.meme_compte(a, b):
                continue
            if not meme_seul and commun.autre_exemple(a, b) is None:
                continue
            c = cible_de(kk, x)
            if x['action'] in ('page', 'hors'):
                if c not in PAGES or commun.autre_exemple(a, PAGES[c]['compte']) is None:
                    continue
            bons.append(t)
        if bons:
            kk, ee, x = max(bons, key=note)
            r = 'Vague C : comme le même bouton de la page %s' % kk[1]
            if x['action'] == 'affichage':
                return {'decision': 'affichage', 'raison': r}, 'même bouton'
            if x['action'] == 'a_dessiner':
                return {'decision': 'a_dessiner', 'ecran': x['ecran'], 'raison': r}, 'même bouton'
            d = vers(nn, page, cible_de(kk, x), r, e)
            if x.get('au_plus_proche'):
                d['au_plus_proche'] = True
            return d, 'même bouton'
    return None, 'reste'


def relier_nu(lib):
    return lib


neuves, compte, reste, apercu = collections.defaultdict(list), collections.Counter(), [], collections.defaultdict(list)
for k in SERVIE:
    for e in PAGES[k]['elements']:
        if FIN[k[0]][k[1]][e['i']]['source'] != 'a_decider':
            continue
        d, sorte = decider(k, e)
        compte[sorte] += 1
        if d is None:
            reste.append((k, e))
            continue
        if e['zone'] != 'menu':
            t = d.get('cible') or d.get('cible_hors') or d.get('ecran') or ''
            apercu[(sorte, e['zone'], norm(e['libelle'])[:40], d['decision'], str(t)[:75])].append('%s:%s#%d' % (k[0], k[1][:55], e['i']))
        d.update(page=k[1], index=e['i'], libelle=e['libelle'], w20='vagueC', w16='nouveau')
        neuves[k[0]].append(d)
print(dict(compte))
for key, v in sorted(apercu.items(), key=lambda t: (t[0][0], -len(t[1]))):
    print(len(v), *key, '|', v[0])
print('--- reste')
g = collections.defaultdict(list)
for k, e in reste:
    g[(e['zone'], norm(e['libelle'])[:50])].append('%s:%s#%d' % (k[0], k[1], e['i']))
for key, v in sorted(g.items()):
    print(len(v), key, v[:3])
if ECRIRE:
    for nn, es in neuves.items():
        cles = {(x['page'], x['index']) for x in es}
        d = DEC[nn]
        d['elements'] = [x for x in d.get('elements', []) if (x['page'], x['index']) not in cles] + es
        _, err, _ = decisions.fusionner(INV[nn], d)
        assert not err, (nn, err[:5])
        ecrire(MOT + 'parties/%s/decisions.json' % nn, d)
        fw = MOT + 'parties/%s/w20.json' % nn
        w = lire(fw) or {'partie': nn, 'entrees': []}
        w['entrees'] = [x for x in w['entrees'] if (x['page'], x['index']) not in cles] + es
        ecrire(fw, w)
    print('écrit', sum(map(len, neuves.values())))
