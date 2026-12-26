"""Version 24 : garde chaque décision sur son bouton après le redessin des pages, et porte chaque cible d'une page partie vers
sa remplaçante. Part toujours de l'archive d'avant (sauvegardes-moteur/vague-c/json-avant.tar.gz) : se relance sans effet cumulé
tant que les sorties construites d'avant (parties/NN/sortie) sont là ; le texte des lignes lu est mis en cache (lignes.json).
Usage : python3 -I reindexer.py [--ecrire]"""
import collections
import difflib
import json
import os
import re
import sys
from multiprocessing import Pool

sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/vague-c-dessin/integration')
from commun_v24 import *  # noqa: E402,F403
from bs4 import BeautifulSoup  # noqa: E402

norm = commun.norm
TAG = 'vagueC'
import construire  # noqa: E402
TITRES = {v for k, v in vars(construire).items() if k.startswith('TITRE_') and isinstance(v, str)}
RENOMMES = {'au comptoir': 'en personne', 'nouveau dossier': 'inviter un client', 'cabinet comptable': 'mon expert-comptable'}


def sans_chiffres(t):
    return re.sub(r'\d[\d\s\u00a0\u202f.,]*', '#', t or '')


def renomme(t):
    return RENOMMES.get(norm(t).lower(), norm(t).lower())


def lignes_de(els):
    """(zone, libellé, ligne, signature) par élément ; ligne : le plus grand bloc qui ne contient qu'un élément de ce libellé."""
    memes = collections.defaultdict(list)
    for e in els:
        memes[(e['zone'], norm(e['libelle']))].append(e['el'])
    ancetres = {id(e['el']): {id(q) for q in e['el'].parents} for e in els}
    out = []
    for e in els:
        el = e['el']
        autres = [x for x in memes[(e['zone'], norm(e['libelle']))] if x is not el]
        ligne = norm(el.get_text(' '))
        for p in el.parents:
            if p.name in ('body', '[document]', 'html'):
                break
            if any(id(p) in ancetres[id(x)] for x in autres):
                break
            t = norm(p.get_text(' '))
            if len(t) > 400:
                break
            ligne = t
        sig = tuple(str(el.get(a)) for a in ('data-a', 'data-r', 'data-k', 'data-v'))
        out.append((e['zone'], norm(e['libelle']), ligne, sig))
    return out


def lire_neuf(f):
    return lignes_de(commun.extraire(BeautifulSoup(commun.corps_seul(commun.lire_fichier(f)), 'html.parser')))


def lire_bati(f):
    """Éléments d'une page construite (version d'avant), sans ce que construire.py ajoute."""
    soup = BeautifulSoup(commun.corps_seul(commun.lire_fichier(f)), 'html.parser')
    for a in soup.select('#essai-pied'):
        a.decompose()
    for a in soup.select('[data-essai][title]'):
        if a['title'] in TITRES:
            del a['title']
    for a in soup.select('a.essai-dans'):
        a.unwrap()
    return lignes_de(commun.extraire(soup))


def une_partie(nn):
    """{page: {'v': lignes d'avant ou None, 'n': lignes présentes}} des pages d'avant et présentes."""
    iv = {p['page']: p for p in avant('parties/%s/inventaire.json' % nn)['pages']}
    src = sources_presentes(nn)
    out = {}
    for pg in src:
        if pg not in iv:
            continue
        v = None
        fb = MOT + 'parties/%s/sortie/%s.html' % (nn, pg)
        if os.path.isfile(fb):
            v = lire_bati(fb)
            a = [(e['zone'], norm(e['libelle'])) for e in iv[pg]['elements'] if e['zone'] != 'note']
            b = [(z, l) for z, l, _, _ in v if z != 'note']
            if len(a) != len(b) or any(x[0] != y[0] or (x[1] != y[1] and y[1]) for x, y in zip(a, b)):
                v = None
            else:  # remise dans l'ordre de l'inventaire : les notes d'une page construite sont en fin de page
                hors = [x for x in v if x[0] != 'note']
                notes = [x for x in v if x[0] == 'note']
                v = []
                for e in iv[pg]['elements']:
                    v.append(hors.pop(0) if e['zone'] != 'note' else (notes.pop(0) if notes else ('note', '', '', ())))
        out[pg] = {'v': v, 'n': lire_neuf(src[pg])}
    return nn, out


def apparier_contenu(vieux, neufs, cv, cn):
    """[(i, j)] : alignement dans l'ordre qui maximise la somme des ressemblances (même zone, et même clé ou même libellé)."""
    n, m = len(vieux), len(neufs)
    notes = {}
    for i in range(n):
        a = vieux[i]
        for j in range(m):
            b = neufs[j]
            if a['zone'] != b['zone']:
                continue
            la, lb = sans_chiffres(renomme(a['libelle'])), sans_chiffres(norm(b['libelle']).lower())
            if not (a.get('cle') == b.get('cle') or la == lb):
                continue
            ratio = 1.0 if cv[i][2] == cn[j][2] else difflib.SequenceMatcher(None, cv[i][2], cn[j][2], autojunk=False).ratio()
            notes[(i, j)] = (10.0 + (2.0 if cv[i][3] == cn[j][3] else 0.0)
                             + (2.0 if norm(a['libelle']) == norm(b['libelle']) else 0.0) + 4.0 * ratio)
    T = [[0.0] * (m + 1) for _ in range(n + 1)]
    for i in range(n - 1, -1, -1):
        for j in range(m - 1, -1, -1):
            v = max(T[i + 1][j], T[i][j + 1])
            if (i, j) in notes and notes[(i, j)] + T[i + 1][j + 1] > v:
                v = notes[(i, j)] + T[i + 1][j + 1]
            T[i][j] = v
    out, i, j = [], 0, 0
    while i < n and j < m:
        if (i, j) in notes and abs(T[i][j] - (notes[(i, j)] + T[i + 1][j + 1])) < 1e-9:
            out.append((i, j))
            i += 1
            j += 1
        elif T[i][j] == T[i + 1][j]:
            i += 1
        else:
            j += 1
    return out


def lib_menu(t):
    return renomme(re.sub(r'\s*\d+$', '', norm(t)))


def apparier(vieux, neufs, cv, cn):
    carte = {}
    # menu : par libellé (sans le compteur), dans l'ordre des occurrences ; l'ordre des entrées peut changer
    rang = collections.defaultdict(list)
    for b in neufs:
        if b['zone'] == 'menu':
            rang[lib_menu(b['libelle'])].append(b['i'])
    for a in vieux:
        if a['zone'] == 'menu':
            k = lib_menu(a['libelle']) if lib_menu(a['libelle']) in rang else re.sub(r'\s*\d+$', '', norm(a['libelle'])).lower()
            if rang.get(k):
                carte[a['i']] = rang[k].pop(0)
    va = [a for a in vieux if a['zone'] not in ('menu', 'note')]
    nb = [b for b in neufs if b['zone'] not in ('menu', 'note')]
    for i, j in apparier_contenu(va, nb, [cv[a['i']] for a in va], [cn[b['i']] for b in nb]):
        carte[va[i]['i']] = nb[j]['i']
    nv = [a for a in vieux if a['zone'] == 'note']
    nn_ = [b for b in neufs if b['zone'] == 'note']
    for a, b in zip(nv, nn_):
        carte[a['i']] = b['i']
    return carte


def signature(d):
    a = d.get('action')
    if a == 'page':
        return ('page', d.get('cible'), bool(d.get('au_plus_proche')))
    if a == 'hors':
        return ('hors', d.get('cible_hors'))
    if a == 'a_dessiner':
        return ('a_dessiner', d.get('ecran'))
    return (a,)


def forme_entree(a):
    act = a.get('action')
    d = {'decision': act}
    if act == 'page':
        d['cible'] = a['cible']
        if a.get('au_plus_proche'):
            d['au_plus_proche'] = True
    elif act == 'hors':
        d['cible_hors'] = a.get('cible_hors')
        if a.get('candidats_hors'):
            d['candidats_hors'] = a['candidats_hors']
        if a.get('au_plus_proche'):
            d['au_plus_proche'] = True
    elif act == 'a_dessiner':
        d['ecran'] = a.get('ecran') or 'écran à dessiner'
    return d


class Porteur:
    def __init__(self):
        self.X = Remplacements()
        self.cpt = collections.Counter()
        self.journal = []

    def parti(self, nn, page):
        return (nn, page) not in self.X.neuf and (nn, page) in self.X.vieux

    def porter(self, nn, ici, d, zone=None):
        """Remplace dans la décision `d` (modifiée) toute cible partie. `ici` : page de l'élément (None pour une règle)."""
        d = dict(d)
        cands = d.get('candidats_hors')
        if cands:
            out = []
            for c in cands:
                if c and ':' in c:
                    m = self.X.resoudre(*c.split(':', 1))
                    c = '%s:%s' % m if m else None
                if c and c not in out:
                    out.append(c)
            d['candidats_hors'] = out
        t = None
        if d.get('decision') == 'page' and d.get('cible') and (nn, d['cible']) not in self.X.neuf:
            t = (nn, d['cible'])
        elif d.get('decision') == 'hors' and d.get('cible_hors') and ':' in d['cible_hors']:
            c = tuple(d['cible_hors'].split(':', 1))
            if self.parti(*c):
                t = c
        if t is None:
            return d
        m = self.X.resoudre(*t)
        self.cpt['cibles portées'] += 1
        d.pop('cible', None)
        d.pop('cible_hors', None)
        if m is None or m == (nn, ici):
            d = {k: v for k, v in d.items() if k not in ('au_plus_proche', 'candidats_hors')}
            d['decision'] = 'affichage'
            d['raison'] = 'Vague C : la page visée n’existe plus, geste sur place'
            return d
        d['raison'] = 'Vague C : la page visée est remplacée'
        if m[0] == nn:
            d['decision'] = 'page'
            d['cible'] = m[1]
            d.pop('candidats_hors', None)
            if ici is not None and zone not in ('menu', 'entete') and commun.autre_exemple(
                    self.X.neuf[(nn, ici)]['compte'], self.X.neuf[m]['compte']) is None:
                d['decision'] = 'affichage'
                d.pop('cible')
                d.pop('au_plus_proche', None)
                self.journal.append('%s:%s -> %s : cabinet/société, affichage' % (nn, ici, m[1]))
        else:
            d['decision'] = 'hors'
            d['cible_hors'] = '%s:%s' % m
        return d


def main():
    ecrire_ = '--ecrire' in sys.argv
    cache = I + 'lignes.json'
    if os.path.isfile(cache):
        lignes = lire(cache)
    else:
        with Pool(4) as pool:
            lignes = dict(pool.map(une_partie, PARTS, chunksize=1))
        ecrire(cache, lignes, None)
    P = Porteur()
    X = P.X
    nouveaux = {}
    sans_texte = []
    a_voir = []
    for nn in PARTS:
        iv = avant('parties/%s/inventaire.json' % nn)
        dv = avant('parties/%s/decisions.json' % nn, {})
        ineuf = lire(MOT + 'parties/%s/inventaire.json' % nn)
        fv, ev, _ = decisions.fusionner(iv, dv)
        assert not ev, (nn, ev[:3])
        pv = {p['page']: p for p in iv['pages']}
        pn = {p['page']: p for p in ineuf['pages']}
        cartes, inverses = {}, {}
        for pg, p in pn.items():
            if pg not in pv:
                nouveaux['%s:%s' % (nn, pg)] = [e['i'] for e in p['elements']]
                continue
            l = lignes[nn][pg]
            cv = l['v']
            if cv is None:
                sans_texte.append('%s:%s' % (nn, pg))
                cv = [(e['zone'], norm(e['libelle']), '', ()) for e in pv[pg]['elements']]
            cn = l['n']
            assert len(cn) == len(p['elements']), (nn, pg)
            cv = [(a, b, c, tuple(d)) for a, b, c, d in cv]
            cn = [(a, b, c, tuple(d)) for a, b, c, d in cn]
            c = apparier(pv[pg]['elements'], p['elements'], cv, cn)
            cartes[pg] = c
            venus = sorted(set(range(len(p['elements']))) - set(c.values()))
            if venus:
                nouveaux['%s:%s' % (nn, pg)] = venus
        change_compte = {pg for pg in cartes if not commun.meme_compte(pv[pg]['compte'], pn[pg]['compte'])
                         and (pv[pg]['compte'] or pn[pg]['compte'])}

        def reporter(entrees):
            out, vus = [], set()
            for o in entrees:
                pg, i = o.get('page'), o.get('index')
                if pg not in cartes:
                    P.cpt['entrées d’une page partie'] += 1
                    continue
                if i >= len(pv[pg]['elements']) or norm(pv[pg]['elements'][i]['libelle']) != norm(o.get('libelle', '')):
                    P.cpt['entrées déjà périmées'] += 1
                    continue
                j = cartes[pg].get(i)
                if j is None:
                    P.cpt['entrées d’un élément parti'] += 1
                    continue
                e = pn[pg]['elements'][j]
                if pg in change_compte and e['zone'] in ('menu', 'entete'):
                    P.cpt['entrées de menu d’un compte changé'] += 1
                    continue
                if o.get('decision') == 'proposition':
                    continue
                o = P.porter(nn, pg, o, e['zone'])
                o['index'], o['libelle'] = j, e['libelle']
                if (pg, j) in vus:
                    P.cpt['doublons'] += 1
                    continue
                vus.add((pg, j))
                out.append(o)
            return out

        cles = {e['cle'] for p in ineuf['pages'] for e in p['elements']}
        regles = []
        for r in dv.get('regles', []):
            if not any(decisions._cle_ok(r.get('cle'), c) for c in cles):
                P.cpt['règles sans clé'] += 1
                continue
            regles.append(P.porter(nn, None, r))
        nd = dict(dv)
        nd['regles'] = regles
        nd['elements'] = reporter(dv.get('elements', []))
        if nd.get('commencer') and nd['commencer'] not in pn:
            m = X.resoudre(nn, nd['commencer'])
            if m and m[0] == nn:
                nd['commencer'] = m[1]
            else:
                del nd['commencer']
        # erreurs des décisions reportées : l'entrée est ôtée, la décision d'avant se reprend ci-dessous
        fn, en, _ = decisions.fusionner(ineuf, nd)
        if en:
            for m in en:
                P.journal.append('%s %s' % (nn, m))
            fautifs = set()
            for m in en:
                q = re.match(r'elements\[(\d+)\]', m)
                if q:
                    x = nd['elements'][int(q.group(1))]
                    fautifs.add((x['page'], x['index']))
                q = re.match(r'(\S+) #(\d+) ', m)
                if q:
                    fautifs.add((q.group(1), int(q.group(2))))
            nd['elements'] = [x for x in nd['elements'] if (x['page'], x['index']) not in fautifs]
            P.cpt['entrées en erreur ôtées'] += len(fautifs)
            fn, en, _ = decisions.fusionner(ineuf, nd)
        # chaque élément apparié garde sa décision effective
        maintenues = {}
        for pg, c in cartes.items():
            for i, j in c.items():
                a, b = fv[pg][i], fn[pg][j]
                e = pn[pg]['elements'][j]
                if e['zone'] == 'note' or a.get('source') == 'a_decider' or a.get('action') is None:
                    continue
                if pg in change_compte and e['zone'] in ('menu', 'entete'):
                    continue
                avant_d = forme_entree(a)
                avait_parti = ((a.get('action') == 'page' and (nn, a['cible']) not in X.neuf)
                               or (a.get('action') == 'hors' and a.get('cible_hors') and ':' in a['cible_hors']
                                   and P.parti(*a['cible_hors'].split(':', 1))))
                d = P.porter(nn, pg, dict(avant_d, raison='Vague C : la décision de la version 23 reste'), e['zone'])
                sig_d = signature(dict(d, action=d['decision']))
                if not avait_parti:
                    if b.get('source') != 'a_decider':
                        if signature(b) == sig_d:
                            continue
                        if b.get('action') == 'sans_effet' or d['decision'] == 'sans_effet':
                            continue
                        if d['decision'] == 'a_dessiner' and b.get('action') in ('page', 'hors'):
                            continue
                elif b.get('action') == 'sans_effet':
                    continue
                if d['decision'] == 'page' and d['cible'] not in pn:
                    continue
                d.update(page=pg, index=j, libelle=e['libelle'], w20=TAG, w16='nouveau')
                maintenues[(pg, j)] = d
        nd['elements'] = [x for x in nd['elements'] if (x['page'], x['index']) not in maintenues] + list(maintenues.values())
        P.cpt['décisions maintenues'] += len(maintenues)
        fn, en, _ = decisions.fusionner(ineuf, nd)
        if en:
            fautifs = set()
            for m in en:
                P.journal.append('%s %s' % (nn, m))
                q = re.match(r'(\S+) #(\d+) ', m)
                if q:
                    fautifs.add((q.group(1), int(q.group(2))))
                q = re.match(r'elements\[(\d+)\]', m)
                if q:
                    x = nd['elements'][int(q.group(1))]
                    fautifs.add((x['page'], x['index']))
            nd['elements'] = [x for x in nd['elements'] if (x['page'], x['index']) not in fautifs]
            P.cpt['entrées en erreur ôtées'] += len(fautifs)
            fn, en, _ = decisions.fusionner(ineuf, nd)
            if en:
                for m in en:
                    q = re.match(r'(\S+) #(\d+) ', m)
                    assert q, (nn, m)
                    pg, k = q.group(1), int(q.group(2))
                    el = pn[pg]['elements'][k]
                    d = dict(decision='affichage', raison='Vague C : aucune page du même côté, geste sur place', page=pg, index=k,
                             libelle=el['libelle'], w20=TAG, w16='nouveau')
                    nd['elements'] = [x for x in nd['elements'] if (x['page'], x['index']) != (pg, k)] + [d]
                    maintenues[(pg, k)] = d
                    a_voir.append('%s:%s #%d %s' % (nn, pg, k, el['libelle']))
                fn, en, _ = decisions.fusionner(ineuf, nd)
                assert not en, (nn, en[:5])
        w = avant('parties/%s/w20.json' % nn)
        if ecrire_:
            ecrire(MOT + 'parties/%s/decisions.json' % nn, nd)
        if w is not None or maintenues:
            w = w or {'partie': nn, 'entrees': []}
            es = reporter(w['entrees'])
            es = [x for x in es if (x['page'], x['index']) not in maintenues] + list(maintenues.values())
            if ecrire_:
                ecrire(MOT + 'parties/%s/w20.json' % nn, {'partie': nn, 'entrees': es})
    ecrire(I + 'nouveaux.json', nouveaux, None)
    ecrire(I + 'journal-reindexer.json', P.journal)
    ecrire(I + 'sans-texte.json', sans_texte)
    ecrire(I + 'a-voir.json', a_voir)
    print('à voir :', len(a_voir), a_voir[:12])
    print(dict(P.cpt))
    print('pages avec éléments nouveaux :', len(nouveaux), '; éléments :', sum(map(len, nouveaux.values())),
          '; pages sans texte d’avant :', len(sans_texte), '; journal :', len(P.journal))


if __name__ == '__main__':
    main()
