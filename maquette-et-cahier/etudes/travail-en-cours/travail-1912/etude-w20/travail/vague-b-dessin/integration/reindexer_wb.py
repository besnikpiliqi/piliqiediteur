"""Vague B (lots WBa à WBj) : garde chaque décision de la maquette cliquable sur son bouton après le redessin des pages.

Usage :
  python3 -I reindexer_wb.py             analyse : appariement des éléments (ancien inventaire -> nouveau), éléments disparus et
                                         nouveaux, nombre d'entrées à remettre dans chaque fichier
  python3 -I reindexer_wb.py --ecrire    écrit les fichiers remis, TOUJOURS à partir de leur copie d'avant
                                         (maquette-cliquable/sauvegardes-moteur/vague-b/) : se relance sans effet

Avant : inventaires copiés dans sauvegardes-moteur/vague-b/moteur, pages lues au commit 28b7ae5c de la maquette.
Après : inventaires relancés, pages de la maquette (commit 5f688aff).
Les lots WB (lus par la porte de la vague B) ne sont jamais réécrits.
Appariement par page : (zone, clé, libellé, data-a, data-r, href) ; dans un bloc remplacé, même zone et (même clé ou même
libellé aux chiffres près) avec la ligne la plus ressemblante (au moins 0,6), comme W26/finitions/reindexer_finitions.py.
Un élément d'avant sans élément d'après a disparu : son entrée est retirée (notée) ; de même les entrées d'une page retirée.
"""
import collections
import difflib
import glob
import json
import os
import re
import subprocess
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad/'
W = R + 'etude-w20/'
ICI = W + 'travail/vague-b-dessin/integration/'
MC = R + 'maquette-cliquable/'
MOT = MC + 'moteur/'
AV = MC + 'sauvegardes-moteur/vague-b/'
MQ = R + 'maquette/'
EC = MQ + 'maquette-et-cahier/en-cours/'
AVANT_COMMIT = '28b7ae5c'
sys.path.insert(0, MOT)
from bs4 import BeautifulSoup  # noqa: E402
from commun import extraire, corps_seul, norm  # noqa: E402


def lire_json(f):
    with open(f, encoding='utf-8') as h:
        return json.load(h)


def ecrire_json(f, d, indent=1):
    with open(f, 'w', encoding='utf-8') as h:
        json.dump(d, h, ensure_ascii=False, indent=indent)


def git_avant(chemin):
    rel = os.path.relpath(os.path.realpath(chemin), os.path.realpath(MQ))
    if rel.startswith('..'):
        return open(chemin, encoding='utf-8').read()
    r = subprocess.run(['git', '-C', MQ, 'show', '%s:%s' % (AVANT_COMMIT, rel)], capture_output=True)
    if r.returncode != 0:
        raise SystemExit('git show impossible : %s' % rel)
    return r.stdout.decode('utf-8')


def lire_page(html):
    """(zone, libellé, ligne, signature) de chaque élément, même lecture que inventaire.py ; ligne : voir W26 finitions."""
    els = extraire(BeautifulSoup(corps_seul(html), 'html.parser'))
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
        sig = tuple(str(el.get(a)) for a in ('data-a', 'data-r', 'href', 'data-k', 'data-v'))
        out.append((e['zone'], norm(e['libelle']), ligne, sig))
    return out


def sans_chiffres(t):
    return re.sub(r'\d[\d\s\u00a0\u202f.,]*', '#', t or '')


# boutons renommés par la vague B : même bouton, même décision
RENOMMES = {'changer votre formule et vos options': 'changer vos fonctions et vos options',
            'écrire une formule propre': 'écrire un forfait propre',
            'choisir votre formule': 'choisir vos fonctions'}


def renomme(t):
    return RENOMMES.get(norm(t).lower(), norm(t).lower())


def apparier(vieux, neufs, cv, cn):
    """dict ancien index -> nouvel index : alignement dans l'ordre (programmation dynamique) qui maximise la somme des
    ressemblances. Deux éléments ne s'apparient que s'ils sont de même zone et de même clé, ou de même libellé aux chiffres
    près ; le score ajoute la signature (data-a, data-r, href…), le libellé et surtout la ligne (bloc) où ils sont : ainsi,
    de trois « Modifier » identiques, c'est celui du bloc ôté qui disparaît."""
    n, m = len(vieux), len(neufs)
    notes = {}
    for i in range(n):
        a = vieux[i]
        for j in range(m):
            b = neufs[j]
            if a['zone'] != b['zone']:
                continue
            if not (a.get('cle') == b.get('cle') or sans_chiffres(renomme(a['libelle'])) == sans_chiffres(renomme(b['libelle']))):
                continue
            if cv[i][2] == cn[j][2]:
                ratio = 1.0
            else:
                ratio = difflib.SequenceMatcher(None, cv[i][2], cn[j][2], autojunk=False).ratio()
            notes[(i, j)] = 10.0 + (2.0 if cv[i][3] == cn[j][3] else 0.0) + (2.0 if norm(a['libelle']) == norm(b['libelle']) else 0.0) + 4.0 * ratio
    T = [[0.0] * (m + 1) for _ in range(n + 1)]
    for i in range(n - 1, -1, -1):
        for j in range(m - 1, -1, -1):
            v = T[i + 1][j] if T[i + 1][j] >= T[i][j + 1] else T[i][j + 1]
            if (i, j) in notes and notes[(i, j)] + T[i + 1][j + 1] > v:
                v = notes[(i, j)] + T[i + 1][j + 1]
            T[i][j] = v
    carte, i, j = {}, 0, 0
    while i < n and j < m:
        if (i, j) in notes and abs(T[i][j] - (notes[(i, j)] + T[i + 1][j + 1])) < 1e-9:
            carte[i] = j
            i += 1
            j += 1
        elif T[i][j] == T[i + 1][j]:
            i += 1
        else:
            j += 1
    return carte


def parties():
    return sorted(d for d in os.listdir(MOT + 'parties') if os.path.isfile(MOT + 'parties/%s/inventaire.json' % d))


def inventaire(f):
    return {p['page']: p for p in lire_json(f)['pages']}


def cartes():
    """{(nn, page): {carte, vieux, neufs, cv, cn}} des pages dont les éléments ou la source ont changé ; pages retirées ; problèmes."""
    res, retirees_pages, nouvelles_pages, probs = {}, [], [], []
    for nn in parties():
        av = AV + 'moteur/parties/%s/inventaire.json' % nn
        if not os.path.isfile(av):
            probs.append('%s : pas d’inventaire d’avant' % nn)
            continue
        iv, ineuf = inventaire(av), inventaire(MOT + 'parties/%s/inventaire.json' % nn)
        src_v = lire_json(AV + 'moteur/parties/%s/sources.json' % nn) if os.path.isfile(AV + 'moteur/parties/%s/sources.json' % nn) else {}
        retirees_pages += [(nn, p) for p in iv if p not in ineuf]
        nouvelles_pages += [(nn, p) for p in ineuf if p not in iv]
        import commun
        pages_n = [{'page': p} for p in ineuf]
        src_n, _ = commun.sources(nn, pages_n)
        for pg in ineuf:
            if pg not in iv:
                continue
            vieux, neufs = iv[pg]['elements'], ineuf[pg]['elements']
            sv = src_v.get(pg)
            if sv is None:
                probs.append('%s:%s : source d’avant inconnue' % (nn, pg))
                continue
            sn = src_n[pg][1]
            hv = git_avant(sv)
            hn = open(sn, encoding='utf-8').read()
            meme = [(e['zone'], norm(e['libelle'])) for e in vieux] == [(e['zone'], norm(e['libelle'])) for e in neufs]
            if hv == hn and meme:
                continue
            if hv == hn and not meme:
                probs.append('%s:%s : page non changée dont l’inventaire a changé' % (nn, pg))
                continue
            cv, cn = lire_page(hv), lire_page(hn)
            if [(z, l) for z, l, _, _ in cv] != [(e['zone'], norm(e['libelle'])) for e in vieux]:
                probs.append('%s:%s : la page d’avant ne se lit pas comme l’ancien inventaire' % (nn, pg))
                continue
            if [(z, l) for z, l, _, _ in cn] != [(e['zone'], norm(e['libelle'])) for e in neufs]:
                probs.append('%s:%s : la page ne se lit pas comme le nouvel inventaire' % (nn, pg))
                continue
            res[(nn, pg)] = {'carte': apparier(vieux, neufs, cv, cn), 'vieux': vieux, 'neufs': neufs, 'cv': cv, 'cn': cn,
                             'compte_v': iv[pg]['compte'], 'compte_n': ineuf[pg]['compte'], 'sv': sv, 'sn': sn}
    return res, retirees_pages, nouvelles_pages, probs


def fichiers():
    fs = sorted(glob.glob(MOT + 'parties/*/decisions.json')) + sorted(glob.glob(MOT + 'parties/*/w20.json'))
    fs += sorted(f for f in glob.glob(W + 'lots/*.json') if not re.search(r'-liens', f) and not os.path.basename(f).startswith('WB'))
    fs += [W + 'plan.json']
    fs += sorted(glob.glob(W + 'travail/reste-*-decisions.json'))
    fs += sorted(glob.glob(W + 'travail/W26/decisions-*.json'))
    return fs


def copie_avant(f):
    if f.startswith(MOT):
        return AV + 'moteur/' + f[len(MOT):]
    return AV + 'etude-w20/' + f[len(W):]


def main():
    ecrire = '--ecrire' in sys.argv
    res, ret_pages, nouv_pages, probs = cartes()
    par_nom = collections.defaultdict(list)
    for k in res:
        par_nom[k[1]].append(k)
    ret_set = set(ret_pages)
    ret_noms = collections.defaultdict(list)
    for nn, p in ret_pages:
        ret_noms[p].append(nn)
    rapport = []
    for (nn, pg), r in sorted(res.items()):
        partis = [i for i in range(len(r['vieux'])) if i not in r['carte']]
        venus = sorted(set(range(len(r['neufs']))) - set(r['carte'].values()))
        relib = [(i, j) for i, j in r['carte'].items() if norm(r['vieux'][i]['libelle']) != norm(r['neufs'][j]['libelle'])]
        sigd = [(i, j) for i, j in r['carte'].items() if r['cv'][i][3] != r['cn'][j][3]]
        rapport.append({'partie': nn, 'page': pg, 'avant': len(r['vieux']), 'apres': len(r['neufs']),
                        'compte': [r['compte_v'][:80], r['compte_n'][:80]],
                        'disparus': [[i, r['vieux'][i]['zone'], r['vieux'][i]['libelle'][:60]] for i in partis],
                        'nouveaux': [[j, r['neufs'][j]['zone'], r['neufs'][j]['libelle'][:60]] for j in venus],
                        'libelles_changes': [[r['vieux'][i]['libelle'][:80], r['neufs'][j]['libelle'][:80]] for i, j in relib],
                        'signatures_changees': [[r['vieux'][i]['libelle'][:40], r['cv'][i][3], r['cn'][j][3]] for i, j in sigd]})
    ecrire_json(ICI + 'reindex-rapport.json', rapport)
    cpt = collections.defaultdict(collections.Counter)
    retirees = []
    ecrits = 0
    notes = []
    for f in fichiers():
        src = copie_avant(f)
        if not os.path.isfile(src):
            probs.append('copie d’avant absente : %s' % os.path.relpath(src, R))
            continue
        brut = open(src, encoding='utf-8').read()
        data = lire_json(src)
        nn_f = f[len(MOT + 'parties/'):].split('/')[0] if f.startswith(MOT + 'parties/') else None

        def un(o):
            p = o.get('page')
            if not isinstance(p, str):
                return None
            nn = o.get('partie') or nn_f
            if nn is None:
                ks = par_nom.get(p, [])
                if len(ks) > 1:
                    notes.append('%s : page %s dans plusieurs parties' % (os.path.basename(f), p))
                k = ks[0] if ks else ((ret_noms[p][0], p) if p in ret_noms else None)
            else:
                k = (str(nn), p)
            if k is None:
                return None
            if k in ret_set:
                if f.startswith(MOT):
                    retirees.append({'fichier': os.path.relpath(f, R), 'raison': 'page retirée', 'entree': o})
                    cpt[f]['retirees_page'] += 1
                    return False
                return None
            if k not in res:
                return None
            r = res[k]
            i = o.get('index')
            if not isinstance(i, int):
                return None
            lib = o.get('libelle')
            if i >= len(r['vieux']) or (lib is not None and norm(r['vieux'][i]['libelle']) != norm(lib)):
                notes.append('%s : %s:%s #%d « %s » ne désignait déjà pas cet élément : laissée' % (os.path.relpath(f, R), k[0], k[1], i, lib))
                return None
            j = r['carte'].get(i)
            if j is not None and r['compte_v'] != r['compte_n'] and r['neufs'][j]['zone'] in ('menu', 'entete'):
                # la page est vue par un autre compte (F6.10 : S. Haddad -> R. Diallo) : la décision du menu ou de l'en-tête
                # de l'ancien compte ne suit pas ; elle se reprend de l'inventaire et de relier.py
                if f.startswith(MOT):
                    retirees.append({'fichier': os.path.relpath(f, R), 'raison': 'compte de la page changé', 'partie': k[0], 'entree': o})
                    cpt[f]['retirees_compte'] += 1
                    return False
                return None
            if j is None:
                if f.startswith(MOT):
                    retirees.append({'fichier': os.path.relpath(f, R), 'raison': 'élément disparu', 'partie': k[0], 'entree': o,
                                     'contexte': r['cv'][i][2][:160]})
                    cpt[f]['retirees_element'] += 1
                    return False
                return None
            if j != i:
                cpt[f]['index'] += 1
                o['index'] = j
            nl = r['neufs'][j]['libelle']
            if lib is not None and norm(nl) != norm(lib):
                cpt[f]['libelle'] += 1
                o['libelle'] = nl
            if isinstance(o.get('rang'), int):
                z = r['neufs'][j]['zone']
                rg = sum(1 for e in r['neufs'][:j] if e['zone'] == z and norm(e['libelle']) == norm(nl))
                if rg != o['rang']:
                    cpt[f]['rang'] += 1
                    o['rang'] = rg
            return None

        def parcourir(o):
            if isinstance(o, dict):
                for k_, v in list(o.items()):
                    if isinstance(v, list):
                        o[k_] = liste(v)
                    elif isinstance(v, dict):
                        un(v)
                        parcourir(v)

        def liste(v):
            out = []
            for x in v:
                if isinstance(x, dict):
                    if un(x) is False:
                        continue
                    parcourir(x)
                elif isinstance(x, list):
                    x = liste(x)
                out.append(x)
            return out

        if isinstance(data, list):
            data = liste(data)
        else:
            parcourir(data)
        if not cpt.get(f):
            if ecrire and open(f, encoding='utf-8').read() != brut:
                with open(f, 'w', encoding='utf-8') as h:
                    h.write(brut)
                ecrits += 1
            continue
        forme = None
        for ind in (1, 2, None, 0, 4):
            for fin in ('', '\n'):
                if json.dumps(json.loads(brut), ensure_ascii=False, indent=ind) + fin == brut:
                    forme = (ind, fin)
                    break
            if forme:
                break
        if forme is None:
            probs.append('%s : mise en forme JSON non reconnue' % os.path.relpath(f, R))
            continue
        if ecrire:
            with open(f, 'w', encoding='utf-8') as h:
                h.write(json.dumps(data, ensure_ascii=False, indent=forme[0]) + forme[1])
            ecrits += 1
    ecrire_json(ICI + 'reindex-retirees.json', retirees)
    ecrire_json(ICI + 'reindex-laissees.json', notes)
    for f, c in sorted(cpt.items()):
        print('%s : %s' % (os.path.relpath(f, R), dict(c)))
    print('pages changées appariées : %d ; pages retirées : %d %s ; nouvelles : %d ; éléments disparus : %d ; nouveaux : %d ; '
          'entrées retirées : %d ; fichiers écrits : %d' % (len(res), len(ret_pages), ret_pages, len(nouv_pages),
          sum(len(x['disparus']) for x in rapport), sum(len(x['nouveaux']) for x in rapport), len(retirees), ecrits))
    print('entrées laissées :', len(notes))
    for p in probs:
        print('PROBLÈME', p)
    return 1 if probs else 0


if __name__ == '__main__':
    sys.exit(main())
