"""Lot W26b : garde chaque décision sur son bouton quand les pages changent (lot W26 des onglets du dossier, pages corrigées
et nouvelles de W26b). Un bouton se désigne par (partie, page, zone, libellé, rang, contexte) ; son index n'en est qu'une
conséquence. Lecture seule de la maquette cliquable (MC) ; écrit seulement dans W/travail/W26 et W/travail/W26b.

Trois commandes :

  python3 -I reindexer.py --noter [--refaire]
      AVANT le dessin de W26b (après l'intégration de W26) : note dans travail/W26b/avant-dessin.json l'empreinte (sha256)
      des pages de départ et des 10 pages à corriger, et, pour chaque élément des 10 pages à corriger, sa zone, son
      libellé, son rang, son contexte et sa décision finale dans le moteur ; note aussi l'empreinte des galeries, du plan
      de construction et des données fixes, que le dessin ne doit pas changer. Refuse si l'inventaire de la partie ne lit plus
      la page telle qu'elle est (relancer d'abord inventaire.py de la partie).

  python3 -I reindexer.py [--ecrire]
      APRÈS le dessin et l'inventaire des parties touchées : remet l'index de chacune des 104 décisions de
      travail/W26/decisions-w26b.json. Une décision « toutes_occurrences » vaut pour chaque bouton de même libellé de la page
      (zones contenu, entete, fenetre) : une entrée par bouton, même numéro n. Une décision « laisser » dont le bouton a
      disparu (page corrigée) passe dans travail/W26/decisions-w26b-resolues.json. Avec --ecrire, garde d'abord
      travail/W26/decisions-w26b.avant-reindex.json.

  python3 -I reindexer.py --recaler [--ecrire]
      APRÈS le dessin et l'inventaire : pour les pages corrigées, chaque élément noté par --noter qui avait un lien
      (page, hors avec sa cible, affichage, sans effet) et qui est encore sur la page reçoit sa décision à son nouvel index,
      dans travail/W26/decisions-w26b-recalees.json (même forme que decisions-w26b.json, lue par
      travail/W25/controle-propositions.py et reportée par travail/W25/reporter-propositions.py). Les entrées de menu
      (reliées d'elles-mêmes), les boutons de decisions-w26b.json et ceux de lots/W26b-liens-pages-corrigees.json sont
      laissés à leur propre chemin.

Recherche d'un bouton : même zone et même libellé ; parmi eux, celui dont la ligne, la carte ou le bloc (contexte) contient
le plus des mots notés, à condition d'en contenir au moins 60 % ; à égalité, le rang. Sans contexte noté : le rang."""
import hashlib
import json
import os
import re
import shutil
import sys

M = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/'
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/'
LOT = W + 'lots/W26b.json'
DECISIONS = W + 'travail/W26/decisions-w26b.json'
RESOLUES = W + 'travail/W26/decisions-w26b-resolues.json'
RECALEES = W + 'travail/W26/decisions-w26b-recalees.json'
AVANT = W + 'travail/W26/decisions-w26b.avant-reindex.json'
NOTE = W + 'travail/W26b/avant-dessin.json'
LIENS_CORR = W + 'lots/W26b-liens-pages-corrigees.json'
ZONES_TOUTES = ('contenu', 'entete', 'fenetre')
SEUIL = 0.6

sys.path.insert(0, M)
from bs4 import BeautifulSoup  # noqa: E402
from commun import extraire, corps_seul, norm  # noqa: E402


def lire_json(f, defaut=None):
    if defaut is not None and not os.path.isfile(f):
        return defaut
    with open(f, encoding='utf8') as h:
        return json.load(h)


def ecrire_json(f, d):
    with open(f, 'w', encoding='utf8') as h:
        json.dump(d, h, ensure_ascii=False, indent=1)


def empreinte(f):
    with open(f, 'rb') as h:
        return hashlib.sha256(h.read()).hexdigest()


_inv, _src, _els_src = {}, {}, {}


def inventaire(nn):
    if nn not in _inv:
        f = M + 'parties/%s/inventaire.json' % nn
        _inv[nn] = {p['page']: p for p in lire_json(f)['pages']} if os.path.isfile(f) else {}
    return _inv[nn]


def elements(nn, pg):
    """Éléments de la page dans l'inventaire de sa partie, ou None si la page n'y est pas."""
    p = inventaire(nn).get(pg)
    return None if p is None else p['elements']


def source(nn, pg):
    if nn not in _src:
        f = M + 'parties/%s/sources.json' % nn
        _src[nn] = lire_json(f) if os.path.isfile(f) else {}
    return _src[nn].get(pg)


def elements_source(chemin):
    """Éléments cliquables lus dans le fichier (même lecture que inventaire.py), avec leur balise."""
    if chemin not in _els_src:
        with open(chemin, encoding='utf-8') as h:
            _els_src[chemin] = extraire(BeautifulSoup(corps_seul(h.read()), 'html.parser'))
    return _els_src[chemin]


def contexte_de(el):
    """Texte de la ligne, de la carte ou du bloc d'un élément (même lecture que ctx104.py)."""
    for p in el.parents:
        if p.name in ('tr', 'li', 'article') or any(c in (p.get('class') or []) for c in ('card', 'carte', 'ligne', 'row', 'item', 'tache', 'af-item', 'todo')):
            return norm(p.get_text(' '))
    return norm(el.parent.get_text(' ')) if el.parent else ''


def contexte(nn, pg, i):
    ch = source(nn, pg)
    if not ch or not os.path.isfile(ch):
        return ''
    els = elements_source(ch)
    return contexte_de(els[i]['el']) if i < len(els) else ''


def mots(t):
    return set(re.findall(r'\w+', (t or '').lower()))


def contenance(note, actuel):
    """Part des mots du contexte noté qu'on retrouve dans le contexte actuel (le contexte noté peut être coupé)."""
    mn = mots(note)
    return len(mn & mots(actuel)) / len(mn) if mn else 0.0


def localiser(x, els=None, ctx_de=None):
    """Index actuels du bouton de la décision x (liste vide s'il n'est plus sur la page).
    els : éléments de la page (inventaire par défaut) ; ctx_de(k) : contexte de l'élément k (fichier source par défaut)."""
    nn, pg = x['partie'], x['page']
    if els is None:
        els = elements(nn, pg)
    if els is None:
        return []
    if ctx_de is None:
        def ctx_de(k):
            return contexte(nn, pg, k)
    lib = norm(x['libelle'])
    if x.get('toutes_occurrences'):
        return [k for k, e in enumerate(els) if e.get('zone') in ZONES_TOUTES and norm(e.get('libelle')) == lib]
    memes = [k for k, e in enumerate(els) if e.get('zone') == x['zone'] and norm(e.get('libelle')) == lib]
    if not memes:
        return []
    note = x.get('contexte') or ''
    r = int(x.get('rang') or 0)
    if not mots(note):
        return [memes[r]] if r < len(memes) else []
    notes = [(contenance(note, ctx_de(k)), -abs(j - r), k) for j, k in enumerate(memes)]
    bons = [n for n in notes if n[0] >= SEUIL]
    if not bons:
        return []
    return [max(bons)[2]]


def lot():
    return lire_json(LOT)


# ---------------------------------------------------------------------------------------------- fichiers interdits au dessin
MAQUETTE = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/'


def empreintes_interdites():
    """Empreintes de ce que le dessin ne doit pas changer et que git seul ne suffit pas à voir (le dépôt porte le travail
    d'autres lots) : les galeries index.html, le plan de construction et les données fixes des images."""
    fs = [MAQUETTE + 'cahier/5-plan-de-construction.md', EC + 'donnees-fixes-des-images.md']
    for racine, _, noms in os.walk(EC):
        fs += [os.path.join(racine, n) for n in noms if n == 'index.html']
    return {os.path.relpath(f, MAQUETTE): empreinte(f) for f in sorted(fs) if os.path.isfile(f)}


# ---------------------------------------------------------------------------------------------- --noter
def noter():
    if os.path.isfile(NOTE) and '--refaire' not in sys.argv:
        raise SystemExit('%s existe déjà (--refaire pour le refaire, seulement si aucune page n’a encore été dessinée)' % NOTE)
    sys.path.insert(0, M)
    import decisions as DEC
    L = lot()
    out = {'departs': {}, 'pages': {}, 'interdits': empreintes_interdites()}
    for e in L['ecrans']:
        f = EC + e['depart']['chemin']
        out['departs'][e['depart']['chemin']] = empreinte(f)
    refus = []
    finals = {}
    for c in L['pages_a_corriger']:
        nn, pg, f = c['partie'], c['page'], EC + c['chemin']
        if source(nn, pg) != f:
            refus.append('%s:%s : sources.json ne mène pas à %s' % (nn, pg, c['chemin']))
            continue
        inv = elements(nn, pg)
        src = elements_source(f)
        if inv is None or [norm(e['libelle']) for e in inv] != [norm(e['libelle']) for e in src]:
            refus.append('%s:%s : l’inventaire ne lit plus la page telle qu’elle est (relancer inventaire.py %s)' % (nn, pg, nn))
            continue
        if nn not in finals:
            i_, d_ = DEC.charger(nn)
            finals[nn] = DEC.fusionner(i_, d_)[0]
        rangs = {}
        els = []
        for k, e in enumerate(inv):
            cle = (e['zone'], norm(e['libelle']))
            r = rangs.get(cle, 0)
            rangs[cle] = r + 1
            fz = finals[nn].get(pg, {}).get(k, {})
            els.append({'index': k, 'zone': e['zone'], 'libelle': e['libelle'], 'rang': r, 'contexte': contexte_de(src[k]['el'])[:400],
                        'action': fz.get('action'), 'cible': fz.get('cible'), 'cible_hors': fz.get('cible_hors'),
                        'au_plus_proche': bool(fz.get('au_plus_proche')), 'source': fz.get('source')})
        out['pages']['%s:%s' % (nn, pg)] = {'chemin': c['chemin'], 'sha256': empreinte(f), 'compte': inventaire(nn)[pg]['compte'],
                                            'elements': els}
    if refus:
        for m in refus:
            print('REFUS :', m)
        raise SystemExit(1)
    ecrire_json(NOTE, out)
    print('noté : %d pages de départ, %d pages à corriger (%d éléments) dans %s'
          % (len(out['departs']), len(out['pages']), sum(len(p['elements']) for p in out['pages'].values()), NOTE))


# ---------------------------------------------------------------------------------------------- réindexation des 104
def reindexer():
    ecrire = '--ecrire' in sys.argv
    dec = lire_json(DECISIONS)
    res = lire_json(RESOLUES, [])
    deja = {x['n'] for x in res}
    par_n = {}
    for x in dec:
        par_n.setdefault(x['n'], []).append(x)
    neuves, resolues, notes, introuvables = [], list(res), [], 0
    for n in sorted(par_n):
        base = dict(par_n[n][0])
        nn, pg = base['partie'], base['page']
        els = elements(nn, pg)
        ou = '#%d %s:%s « %s »' % (n, nn, pg, base['libelle'][:50])
        if els is None:
            notes.append('%s : page absente de l’inventaire, décision gardée telle quelle' % ou)
            neuves += par_n[n]
            continue
        ici = localiser(base, els)
        if not ici:
            if base['decision'] == 'laisser':
                if n not in deja:
                    r = dict(base)
                    r['resolue_par'] = base.get('corriger')
                    r['statut'] = 'bouton retiré par la correction de la page'
                    resolues.append(r)
                notes.append('%s : bouton retiré (page corrigée), décision « laisser » résolue' % ou)
            else:
                introuvables += 1
                notes.append('%s : BOUTON INTROUVABLE (zone %s, rang %s, contexte noté absent de la page) : à relire à la main'
                             % (ou, base['zone'], base.get('rang')))
                neuves += par_n[n]
            continue
        anciens = sorted(x['index'] for x in par_n[n])
        if anciens != sorted(ici):
            notes.append('%s : index %s devenu %s' % (ou, anciens, ici))
        for k in ici:
            y = dict(base)
            y['index'] = k
            y['zone'] = els[k]['zone']
            neuves.append(y)
    for m in notes:
        print(m)
    print('%d entrées pour %d boutons (%d résolues par une correction, %d introuvables) ; %d changement%s'
          % (len(neuves), len({x['n'] for x in neuves}), len({x['n'] for x in resolues}), introuvables, len(notes),
             '' if len(notes) < 2 else 's'))
    if ecrire:
        if not os.path.isfile(AVANT):
            shutil.copy2(DECISIONS, AVANT)
        ecrire_json(DECISIONS, neuves)
        ecrire_json(RESOLUES, resolues)
        print('écrit', DECISIONS, 'et', RESOLUES)
    return introuvables


# ---------------------------------------------------------------------------------------------- --recaler
def recaler():
    ecrire = '--ecrire' in sys.argv
    note = lire_json(NOTE, {})
    if not note.get('pages'):
        raise SystemExit('%s absent : lancer d’abord reindexer.py --noter (avant le dessin)' % NOTE)
    dec = lire_json(DECISIONS)
    a_part = {(x['partie'], x['page'], norm(x['libelle'])) for x in dec}
    liens_corr = lire_json(LIENS_CORR, [])
    a_part |= {(nn, l['page'], norm(l['libelle'])) for l in liens_corr for nn in [k.split(':', 1)[0] for k in note['pages']
                                                                                    if k.split(':', 1)[1] == l['page']]}
    out, notes, perdus = [], [], 0
    for cle, p in note['pages'].items():
        nn, pg = cle.split(':', 1)
        els = elements(nn, pg)
        if els is None:
            notes.append('%s : page absente de l’inventaire' % cle)
            perdus += 1
            continue
        if empreinte(EC + p['chemin']) == p['sha256']:
            notes.append('%s : page pas encore corrigée' % cle)
            continue
        for e in p['elements']:
            if e['zone'] in ('menu', 'note') or (nn, pg, norm(e['libelle'])) in a_part:
                continue
            act = e.get('action')
            if act not in ('page', 'hors', 'affichage', 'sans_effet'):
                continue
            if act == 'hors' and not e.get('cible_hors'):
                notes.append('%s #%d « %s » : « hors » sans cible notée, laissé à relier.py' % (cle, e['index'], e['libelle'][:40]))
                continue
            x = {'partie': nn, 'page': pg, 'zone': e['zone'], 'libelle': e['libelle'], 'rang': e['rang'], 'contexte': e['contexte']}
            ici = localiser(x, els)
            if not ici:
                notes.append('%s #%d « %s » : plus sur la page (retiré par la correction ?)' % (cle, e['index'], e['libelle'][:40]))
                continue
            y = dict(x, index=ici[0], libelle=els[ici[0]]['libelle'], decision=act,
                     raison='W26b : décision du bouton avant la correction de la page, gardée à son nouvel index (%s → %s)'
                     % (e['index'], ici[0]))
            if act == 'page':
                y['cible'] = e['cible']
            elif act == 'hors':
                y['cible_hors'] = e['cible_hors']
            if e.get('au_plus_proche'):
                y['au_plus_proche'] = True
            out.append(y)
    vus = {}
    for y in out:
        k = (y['partie'], y['page'], y['index'])
        if k in vus:
            notes.append('%s:%s #%d : deux éléments notés vont au même bouton (« %s ») : à relire' % (k[0], k[1], k[2], y['libelle'][:40]))
            perdus += 1
        vus[k] = y
    for m in notes:
        print(m)
    print('%d décisions recalées sur %d pages corrigées ; %d à relire' % (len(out), len(note['pages']), perdus))
    if ecrire:
        ecrire_json(RECALEES, out)
        print('écrit', RECALEES)
    return perdus


if __name__ == '__main__':
    if '--noter' in sys.argv:
        noter()
    elif '--recaler' in sys.argv:
        sys.exit(1 if recaler() else 0)
    else:
        sys.exit(1 if reindexer() else 0)
