"""Finitions du lot W26 : garde chaque décision sur son bouton après les changements de pages des finitions.

Usage :
  python3 -I reindexer_finitions.py            analyse : appariement des éléments (ancien inventaire -> nouveau), écarts
                                               attendus par défaut, nombre d'entrées à remettre dans chaque fichier
  python3 -I reindexer_finitions.py --ecrire   écrit les fichiers remis, TOUJOURS à partir de leur copie d'avant les finitions
                                               (avant-finitions/) : la commande peut se relancer, elle donne le même résultat

Appariement (par page servie dont la source a changé) : les éléments de l'inventaire d'avant (copie dans avant-finitions/moteur)
et ceux de l'inventaire d'après, chacun avec (zone, clé, libellé, contexte de la ligne ou du bloc lu dans la page d'avant
ou d'après) ; difflib.SequenceMatcher sur (zone, clé, contexte), puis, dans un bloc remplacé de même longueur, appariement un
à un des éléments de même zone et même clé (compteurs dont le nombre change : « Tout 14 » -> « Tout 13 »). Un élément
d'avant sans élément d'après a disparu : son entrée est retirée de w20.json et de decisions.json (notée dans
reindex-retirees.json), et n'est pas avancée ailleurs. Un élément d'après sans élément d'avant est nouveau : il prend sa
décision de l'inventaire, de la chaîne (relier.py pour les entrées de menu) ou des décisions des finitions.

Fichiers qui portent (page, index) : ceux de travail/W26/recaler.py (decisions.json et w20.json des parties, lots sauf
*-liens, plan.json, travail/reste-*-decisions.json, travail/W26/decisions-*.json). Le champ « libelle » suit le nouveau
libellé ; le champ « rang » (décisions de W26b) suit le nouveau rang parmi les éléments de même zone et même libellé.
"""
import collections
import difflib
import glob
import json
import os
import re
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad/'
W = R + 'etude-w20/'
T = W + 'travail/W26/'
ICI = T + 'finitions/'
AV = T + 'avant-finitions/'
MOT = R + 'maquette-cliquable/moteur/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
sys.path.insert(0, MOT)
sys.path.insert(0, ICI)
from bs4 import BeautifulSoup  # noqa: E402
from commun import extraire, corps_seul, norm  # noqa: E402
import finitions as FIN  # noqa: E402

W26A_COPIES = {
    'images-module-18/R18.1-onglets-lien-termine-paie-0731-claire-d.html':
        AV + 'w26a-dessin/images-module-18__R18.1-onglets-lien-termine-paie-0731-claire-d.html',
    'images-module-18/R18.1-onglets-sans-mission-juridique-0633-claire-d.html':
        AV + 'w26a-dessin/images-module-18__R18.1-onglets-sans-mission-juridique-0633-claire-d.html',
}


NOTES = []


def lire_json(f):
    with open(f, encoding='utf-8') as h:
        return json.load(h)


def ecrire_json(f, d, indent=1):
    with open(f, 'w', encoding='utf-8') as h:
        json.dump(d, h, ensure_ascii=False, indent=indent)


def relatif(chemin):
    r = os.path.realpath(chemin)
    base = os.path.realpath(EC) + '/'
    return r[len(base):] if r.startswith(base) else None


def avant_html(rel):
    if rel in W26A_COPIES:
        with open(W26A_COPIES[rel], encoding='utf-8') as h:
            return h.read()
    return FIN.avant(rel)


def contextes(html):
    """Éléments de la page (même lecture que inventaire.py) : (zone, libellé, ligne). La ligne d'un élément est le texte du plus
    grand bloc qui le contient sans contenir un autre élément de même zone et même libellé (la ligne d'un tableau, d'une
    liste, d'une carte), borné à 400 caractères ; les chiffres y restent (« 0633 » et « 0702 » ne se confondent pas)."""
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
            if any(id(p) in ancetres[id(x)] for x in autres):   # identité des nœuds (l'égalité de bs4 compare le contenu)
                break
            t = norm(p.get_text(' '))
            if len(t) > 400:
                break
            ligne = t
        out.append((e['zone'], norm(e['libelle']), ligne))
    return out


def sans_chiffres(t):
    return re.sub(r'\d[\d\s\u00a0\u202f.,]*', '#', t or '')


FENETRE_B9 = re.compile(r'^Compléter la pièce d.identité Rachat n° (\S+) du ')
# tour 3 (Q2c) : compteurs non filtrés de l'« À faire » filtré sur 0427, dont seul le nombre change
Q2C_COMPTEURS = {'Tout#', 'Pourinformation#', 'Touslesdossiers#', 'LebrunMobile#'}


def cle_q2c(t):
    """Libellé d'un compteur sans son nombre ni ses espaces (« Pour information 14 » -> « Pourinformation# »)."""
    return re.sub(r'\s+', '', sans_chiffres(norm(t)))


def apparier(vieux, neufs, cv, cn):
    """dict ancien index -> nouvel index ; vieux et neufs : éléments d'inventaire ; cv, cn : lignes lues dans les pages.
    Blocs égaux sur (zone, clé, ligne) ; dans un bloc remplacé, chaque élément d'avant va à l'élément d'après de même zone
    et même clé (ou même libellé aux chiffres près) dont la ligne lui ressemble le plus (au moins 0,6), chacun une fois."""
    kv = [(e['zone'], e.get('cle'), cv[k][2]) for k, e in enumerate(vieux)]
    kn = [(e['zone'], e.get('cle'), cn[k][2]) for k, e in enumerate(neufs)]
    carte = {}
    sm = difflib.SequenceMatcher(None, kv, kn, autojunk=False)
    for op, a1, a2, b1, b2 in sm.get_opcodes():
        if op == 'equal':
            for d in range(a2 - a1):
                carte[a1 + d] = b1 + d
        elif op == 'replace':
            notes = []
            for i in range(a1, a2):
                for j in range(b1, b2):
                    if kv[i][0] != kn[j][0]:
                        continue
                    if not (kv[i][1] == kn[j][1] or sans_chiffres(norm(vieux[i]['libelle'])) == sans_chiffres(norm(neufs[j]['libelle']))):
                        continue
                    ratio = difflib.SequenceMatcher(None, cv[i][2], cn[j][2], autojunk=False).ratio()
                    if ratio >= 0.6:
                        notes.append((ratio, -abs((i - a1) - (j - b1)), i, j))
            pris_i, pris_j = set(), set()
            for ratio, _, i, j in sorted(notes, reverse=True):
                if i in pris_i or j in pris_j:
                    continue
                carte[i] = j
                pris_i.add(i)
                pris_j.add(j)
    # Tour 2 (B9) : la fenêtre « Compléter la pièce d'identité » de F21.1-198, -202 et -206 lit dans son texte la ligne
    # « Pièce d'identité » que B9 change (« Manquante » -> la pièce du livre) : elle va à la fenêtre du même rachat, de même
    # zone, si chacune est seule de son rachat parmi les éléments non appariés.
    libres_n = [j for j in range(len(neufs)) if j not in carte.values()]
    for i in range(len(vieux)):
        if i in carte:
            continue
        m = FENETRE_B9.match(norm(vieux[i]['libelle']))
        if not m:
            continue
        js = [j for j in libres_n if neufs[j]['zone'] == vieux[i]['zone']
              and (FENETRE_B9.match(norm(neufs[j]['libelle'])) or [None, None])[1] == m.group(1)]
        autres_i = [k for k in range(len(vieux)) if k != i and k not in carte
                    and (FENETRE_B9.match(norm(vieux[k]['libelle'])) or [None, None])[1] == m.group(1)]
        if len(js) == 1 and not autres_i:
            carte[i] = js[0]
            libres_n.remove(js[0])
    return carte


def pages_changees():
    """[(nn, page, chemin relatif)] des pages servies dont la source a changé (finitions et deux pages de W26a)."""
    changees = {c for c in FIN.PAGES if c.endswith('.html')} | set(W26A_COPIES)
    out = []
    for d in sorted(os.listdir(MOT + 'parties')):
        f = MOT + 'parties/%s/sources.json' % d
        if not os.path.isfile(f):
            continue
        for pg, src in lire_json(f).items():
            rel = relatif(src)
            if rel in changees:
                out.append((d, pg, rel))
    return out


def inventaire(chemin):
    return {p['page']: p['elements'] for p in lire_json(chemin)['pages']}


def cartes():
    """{(nn, page): {'carte': {ancien: nouveau}, 'vieux': [...], 'neufs': [...], 'rel': chemin}} et contrôles."""
    res = {}
    probs = []
    inv_v, inv_n = {}, {}
    for nn, pg, rel in pages_changees():
        if nn not in inv_v:
            inv_v[nn] = inventaire(AV + 'moteur/parties/%s/inventaire.json' % nn)
            inv_n[nn] = inventaire(MOT + 'parties/%s/inventaire.json' % nn)
        if pg not in inv_v[nn] or pg not in inv_n[nn]:
            probs.append('%s:%s absente d’un des deux inventaires' % (nn, pg))
            continue
        vieux, neufs = inv_v[nn][pg], inv_n[nn][pg]
        cv, cn = contextes(avant_html(rel)), contextes(open(EC + rel, encoding='utf-8').read())
        if [(z, l) for z, l, _ in cv] != [(e['zone'], norm(e['libelle'])) for e in vieux]:
            probs.append('%s:%s : la page d’avant ne se lit pas comme l’ancien inventaire' % (nn, pg))
            continue
        if [(z, l) for z, l, _ in cn] != [(e['zone'], norm(e['libelle'])) for e in neufs]:
            probs.append('%s:%s : la page ne se lit pas comme le nouvel inventaire' % (nn, pg))
            continue
        res[(nn, pg)] = {'carte': apparier(vieux, neufs, cv, cn), 'vieux': vieux, 'neufs': neufs, 'rel': rel, 'cv': cv, 'cn': cn}
    # pages non changées : mêmes éléments (zone, libellé) avant et après
    for nn in inv_v:
        for pg in inv_n[nn]:
            if (nn, pg) in res or pg not in inv_v[nn]:
                continue
            if [(e['zone'], norm(e['libelle'])) for e in inv_v[nn][pg]] != [(e['zone'], norm(e['libelle'])) for e in inv_n[nn][pg]]:
                probs.append('%s:%s : page non changée dont l’inventaire a changé' % (nn, pg))
    return res, probs


def fichiers():
    fs = sorted(glob.glob(MOT + 'parties/*/decisions.json')) + sorted(glob.glob(MOT + 'parties/*/w20.json'))
    fs += sorted(f for f in glob.glob(W + 'lots/*.json') if not re.search(r'-liens', f))
    fs += [W + 'plan.json']
    fs += sorted(glob.glob(W + 'travail/reste-*-decisions.json'))
    fs += sorted(glob.glob(T + 'decisions-*.json'))
    return fs


def copie_avant(f):
    """Copie d'avant les finitions d'un fichier qui porte des index."""
    if f.startswith(MOT + 'parties/'):
        return AV + 'moteur/parties/' + f[len(MOT + 'parties/'):]
    if f.startswith(W + 'lots/'):
        return AV + 'etude-w20/lots/' + os.path.basename(f)
    if f == W + 'plan.json':
        return AV + 'etude-w20/plan.json'
    if f.startswith(T):
        return AV + 'etude-w20/travail/' + os.path.basename(f)
    return AV + 'etude-w20/travail/' + os.path.basename(f)


def remettre(f, data, res, par_nom, cpt, retirees, probs):
    nn_fichier = f[len(MOT + 'parties/'):].split('/')[0] if f.startswith(MOT + 'parties/') else None

    def cle_de(o):
        p = o.get('page')
        nn = o.get('partie') or nn_fichier
        if nn is not None:
            return (nn, p) if (nn, p) in res else None
        ks = par_nom.get(p, [])
        if len(ks) > 1:
            probs.append('%s : page %s servie par plusieurs parties, sans partie dans l’entrée' % (os.path.basename(f), p))
            return None
        return ks[0] if ks else None

    def un(o):
        """None : garder ; False : retirer l'entrée (son élément a disparu)."""
        k = cle_de(o)
        i = o.get('index')
        if k is None or not isinstance(i, int):
            return None
        r = res[k]
        lib = o.get('libelle')
        if i >= len(r['vieux']) or (lib is not None and norm(r['vieux'][i]['libelle']) != norm(lib)):
            # entrée qui ne désignait déjà plus cet élément avant les finitions (plan.json d'avant les lots W20, copies
            # d'histoire de W26b) : laissée telle quelle, jamais avancée (même règle que recaler.py)
            NOTES.append('%s : %s:%s #%d « %s » ne désignait pas cet élément avant les finitions : laissée'
                         % (os.path.relpath(f, R), k[0], k[1], i, lib))
            return None
        j = r['carte'].get(i)
        if j is None:
            retirees.append({'fichier': os.path.relpath(f, R), 'partie': k[0], 'page': k[1], 'index': i, 'libelle': lib,
                             'contexte': r['cv'][i][2][:160], 'entree': o})
            return False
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
            un(o)
            for k_, v in list(o.items()):
                if isinstance(v, list):
                    o[k_] = [x for x in v if not (isinstance(x, dict) and un_liste(x) is False)]
                    for x in o[k_]:
                        parcourir_sans_racine(x)
                elif isinstance(v, dict):
                    parcourir(v)
        elif isinstance(o, list):
            for x in o:
                parcourir(x)

    vus = set()

    def un_liste(x):
        r_ = un(x)
        vus.add(id(x))
        return r_

    def parcourir_sans_racine(o):
        if isinstance(o, dict):
            if id(o) not in vus:
                un(o)
            for k_, v in list(o.items()):
                if isinstance(v, list):
                    o[k_] = [x for x in v if not (isinstance(x, dict) and un_liste(x) is False)]
                    for x in o[k_]:
                        parcourir_sans_racine(x)
                elif isinstance(v, dict):
                    parcourir_sans_racine(v)
        elif isinstance(o, list):
            for x in o:
                parcourir_sans_racine(x)

    if isinstance(data, list):
        data[:] = [x for x in data if not (isinstance(x, dict) and un_liste(x) is False)]
        for x in data:
            parcourir_sans_racine(x)
    else:
        parcourir_sans_racine(data)
    return data


def nettoyer(f, data, res, cpt, retirees):
    """decisions.json d'une partie : (a) une règle dont la clé n'est plus dans l'inventaire de la partie (et y était avant
    les finitions) n'a plus d'élément : retirée ; (b) une « proposition » dont l'élément est maintenant décidé par
    l'inventaire vers la page que la proposition prenait (première page proposée avant) : retirée, le lien reste le même."""
    nn = f[len(MOT + 'parties/'):].split('/')[0]
    inv_n = inventaire(MOT + 'parties/%s/inventaire.json' % nn)
    inv_v = inventaire(AV + 'moteur/parties/%s/inventaire.json' % nn)
    cles_n = {e.get('cle') for els in inv_n.values() for e in els}
    cles_v = {e.get('cle') for els in inv_v.values() for e in els}
    garde = []
    for r in data.get('regles', []):
        c = r.get('cle')
        if c and '*' not in c and c not in cles_n and c in cles_v:
            retirees.append({'fichier': os.path.relpath(f, R), 'partie': nn, 'regle': r,
                             'raison': 'clé disparue de la partie avec les finitions'})
            cpt[f]['regles_retirees'] += 1
            continue
        garde.append(r)
    if 'regles' in data:
        data['regles'] = garde
    garde = []
    for x in data.get('elements', []):
        k = (nn, x.get('page'))
        if x.get('decision') == 'proposition' and k in res:
            r = res[k]
            inverse = {j: i for i, j in r['carte'].items()}
            j = x['index']
            i = inverse.get(j)
            dn = r['neufs'][j]['decision'] if j < len(r['neufs']) else {}
            dv = r['vieux'][i]['decision'] if i is not None else {}
            premiere = ((dv.get('suggestions') or [{}])[0]).get('page')
            if dn.get('etat') == 'decide' and dn.get('action') == 'page' and premiere and dn.get('cible') == premiere:
                retirees.append({'fichier': os.path.relpath(f, R), 'partie': nn, 'page': x['page'], 'index': j,
                                 'libelle': x.get('libelle'), 'entree': x,
                                 'raison': 'proposition devenue décision de l’inventaire, même page (%s)' % premiere})
                cpt[f]['propositions_retirees'] += 1
                continue
        garde.append(x)
    if 'elements' in data:
        data['elements'] = garde


def main():
    ecrire = '--ecrire' in sys.argv
    res, probs = cartes()
    par_nom = collections.defaultdict(list)
    for (nn, pg) in res:
        par_nom[pg].append((nn, pg))
    # analyse des écarts d'éléments par page
    rapport = []
    for (nn, pg), r in sorted(res.items()):
        partis = [i for i in range(len(r['vieux'])) if i not in r['carte']]
        venus = sorted(set(range(len(r['neufs']))) - set(r['carte'].values()))
        relib = [(i, j) for i, j in r['carte'].items() if norm(r['vieux'][i]['libelle']) != norm(r['neufs'][j]['libelle'])]
        rapport.append({'partie': nn, 'page': pg, 'source': r['rel'], 'defauts': FIN.defauts_de(r['rel']),
                        'avant': len(r['vieux']), 'apres': len(r['neufs']),
                        'disparus': [{'i': i, 'zone': r['vieux'][i]['zone'], 'libelle': r['vieux'][i]['libelle'][:60],
                                      'contexte': r['cv'][i][2][:120]} for i in partis],
                        'nouveaux': [{'i': j, 'zone': r['neufs'][j]['zone'], 'libelle': r['neufs'][j]['libelle'][:60],
                                      'contexte': r['cn'][j][2][:120]} for j in venus],
                        'libelles_changes': [{'avant': r['vieux'][i]['libelle'][:60], 'apres': r['neufs'][j]['libelle'][:60]}
                                             for i, j in relib]})
    ecrire_json(ICI + 'reindex-rapport.json', rapport)
    # écarts attendus de chaque défaut
    for x in rapport:
        d = set(x['defauts'])
        ou = '%s:%s' % (x['partie'], x['page'])
        if 'B8' in d:
            continue
        if d & {'Q2'}:
            if len(x['disparus']) != 1 or x['disparus'][0]['libelle'] != 'Ouvrir' or '0633 Programmer' not in x['disparus'][0]['contexte']:
                probs.append('%s : Q2 doit retirer le seul « Ouvrir » de la ligne « 0633 Programmer… » : %s' % (ou, x['disparus']))
        elif d & {'Q1'}:
            if not x['disparus'] or any('0633' not in y['contexte'] for y in x['disparus']):
                probs.append('%s : Q1 ne doit retirer que la ligne de 0633 : %s' % (ou, x['disparus']))
        elif d & {'B9'}:
            if any(y['libelle'] != 'Compléter' or '2027-147' not in y['contexte'] for y in x['disparus']):
                probs.append('%s : B9 ne doit retirer que « Compléter » du rachat 2027-147 : %s' % (ou, x['disparus']))
        elif d & {'B4'}:
            if any(y['zone'] != 'menu' for y in x['disparus'] + x['nouveaux']):
                probs.append('%s : B4 ne doit changer que le menu' % ou)
        elif x['disparus'] or x['nouveaux']:
            probs.append('%s : éléments disparus ou nouveaux inattendus (%s)' % (ou, sorted(d)))
        if d & {'Q2c'} and not d & {'Q2', 'B9', 'B8'}:
            # tour 3 : seuls les compteurs non filtrés changent de nombre, le texte de l'élément restant le même
            for y in x['libelles_changes']:
                if cle_q2c(y['avant']) != cle_q2c(y['apres']) or cle_q2c(y['avant']) not in Q2C_COMPTEURS:
                    probs.append('%s : Q2c ne doit changer que le nombre des compteurs %s : %s' % (ou, sorted(Q2C_COMPTEURS), y))
        elif not d & {'Q2', 'B9', 'B8'} and x['libelles_changes']:
            probs.append('%s : libellés changés inattendus %s' % (ou, x['libelles_changes'][:3]))
    cpt = collections.defaultdict(collections.Counter)
    retirees = []
    ecrits = 0
    for f in fichiers():
        src = copie_avant(f)
        if not os.path.isfile(src):
            probs.append('copie d’avant les finitions absente : %s' % os.path.relpath(src, R))
            continue
        brut = open(src, encoding='utf-8').read()
        n_ret = len(retirees)
        data = remettre(f, lire_json(src), res, par_nom, cpt, retirees, probs)
        if f.startswith(MOT + 'parties/') and f.endswith('/decisions.json'):
            nettoyer(f, data, res, cpt, retirees)
        if not cpt.get(f) and len(retirees) == n_ret:
            # rien à remettre : le fichier reste sa copie d'avant les finitions, octet pour octet
            if ecrire and open(f, encoding='utf-8').read() != brut:
                with open(f, 'w', encoding='utf-8') as h:
                    h.write(brut)
                ecrits += 1
            continue
        # même mise en forme que la copie d'avant (indentation, fin de fichier)
        forme = None
        for ind in (1, 2, None, 0, 4):
            for fin in ('', '\n'):
                if json.dumps(json.loads(brut), ensure_ascii=False, indent=ind) + fin == brut:
                    forme = (ind, fin)
                    break
            if forme:
                break
        if forme is None:
            probs.append('%s : mise en forme JSON non reconnue, fichier non écrit' % os.path.relpath(f, R))
            continue
        if ecrire:
            with open(f, 'w', encoding='utf-8') as h:
                h.write(json.dumps(data, ensure_ascii=False, indent=forme[0]) + forme[1])
            ecrits += 1
    ecrire_json(ICI + 'reindex-retirees.json', retirees)
    for f, c in sorted(cpt.items()):
        print('%s : %s' % (os.path.relpath(f, R), dict(c)))
    print('pages appariées : %d ; éléments disparus : %d ; nouveaux : %d ; entrées retirées : %d ; fichiers écrits : %d'
          % (len(res), sum(len(x['disparus']) for x in rapport), sum(len(x['nouveaux']) for x in rapport), len(retirees),
             ecrits))
    print('entrées laissées (ne désignaient déjà plus leur élément avant les finitions) : %d' % len(NOTES))
    with open(ICI + 'reindex-laissees.txt', 'w', encoding='utf-8') as h:
        h.write('\n'.join(NOTES) + '\n')
    for p in probs:
        print('PROBLÈME', p)
    return 1 if probs else 0


if __name__ == '__main__':
    sys.exit(main())
