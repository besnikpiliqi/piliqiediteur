"""Lot W25 (deuxième passage, sur les 52 nouvelles pages hors fenêtre ouverte, relevé releve-nouvelles.json) : un élément encore « hors » et non relié, ou « à dessiner » (relevé W25/releve.json), prend la sortie de l'élément pareil d'une
page jumelle — page de n'importe quelle partie, du même compte, dont la suite des libellés est la plus proche (ratio
difflib >= SEUIL), l'élément aligné portant le même libellé et la même zone, et MENANT quelque part : lien dans sa partie
(`page`), lien vers une autre partie posé par relier.py (`_reliure.json`), ou geste d'affichage / sans effet.
Écrit dans parties/NN/w20.json (marquées "w20": "W25-jumeau", remplacées à chaque passage) si `ecrire` est donné ;
sinon n'écrit que W25/jumeaux-nouvelles-propositions.json (essai).
Usage : python3 -I jumeaux.py [ecrire]"""
import collections
import difflib
import json
import os
import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/outils')
import integrer as I  # noqa: E402
from commun import meme_compte, norm, passage_entre_espaces, famille_du_compte  # noqa: E402
import relier  # noqa: E402
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W25')
from garde import page_permise  # noqa: E402

LOT = 'W25-jumeau-nouvelles'
SEUIL = 0.7
ICI = os.path.dirname(os.path.abspath(__file__))
REL = json.load(open(os.path.join(I.MOTEUR, '_reliure.json'), encoding='utf8'))['liens']
FINAL = {}


def final(nn):
    if nn not in FINAL:
        p = I.P(nn)
        FINAL[nn] = I.decisions.fusionner(p.inv, p.dec)[0]
    return FINAL[nn]


PARTIES = [nn for nn in I.toutes_parties() if nn != 'roles']
TOUTES = [(nn, pg) for nn in PARTIES for pg in I.P(nn).pages.values()]


def sortie(nn2, page2, j):
    """Sortie effective de l'élément j de la page jumelle : ('page', 'MM:cible', marque) / ('affichage'|'sans_effet',) / None."""
    f = final(nn2).get(page2, {}).get(j)
    if not f:
        return None
    a = f.get('action')
    # décision faible de la jumelle (page proche, page d'avant W20) : pas reprise, l'élément reste pour la passe à la main
    if f.get('au_plus_proche') or 'page d’avant W20' in (f.get('motif') or ''):
        return None
    if a == 'page':
        return ('page', '%s:%s' % (nn2, f['cible']), bool(f.get('au_plus_proche')))
    if a == 'hors':
        r = REL.get(nn2, {}).get(page2, {}).get(str(j))
        if r:
            return ('page', r[:-2] if r.endswith('|x') else r, r.endswith('|x'))
        return None
    if a in ('affichage', 'sans_effet'):
        return (a,)
    return None


def niveau(a, b):
    if not norm(a) or not norm(b) or meme_compte(a, b) or passage_entre_espaces(a, b):
        return 0
    if relier.repli_permis(a, b, True):
        return 1
    if relier.repli_permis(a, b, False):
        return 2
    return 3


def permis(compte, s):
    """Une sortie vers la page d'un autre compte n'est reprise que du même compte ou du même rôle, ou, entre comptes de
    société, du même côté ; jamais vers un autre rôle quand l'un des deux comptes est d'un cabinet (un membre du cabinet ne
    passe pas dans les fenêtres de l'expert-comptable déclaré, ni l'inverse)."""
    if s[0] != 'page':
        return True
    mm, cible = s[1].split(':', 1)
    b = I.P(mm).pages[cible]['compte']
    n = niveau(compte, b)
    if n <= 1:
        return True
    return n == 2 and 'cabinet' not in (famille_du_compte(compte), famille_du_compte(b))


def traduire(s, nn, nn_src, page_src, j):
    raison = 'W25 : comme l’élément pareil de la page jumelle %s:%s (#%d)' % (nn_src, page_src, j)
    if s[0] == 'page':
        mm, cible = s[1].split(':', 1)
        if mm == nn:
            d = {'decision': 'page', 'cible': cible, 'raison': raison, 'w20': LOT}
            if s[2]:
                d['au_plus_proche'] = True
            return d
        return {'decision': 'hors', 'cible_hors': s[1], 'candidats_hors': [], 'raison': raison, 'w20': LOT}
    return {'decision': s[0], 'raison': raison, 'w20': LOT}


def main():
    ecrire = len(sys.argv) > 1 and sys.argv[1] == 'ecrire'
    rel = json.load(open(os.path.join(ICI, 'releve-nouvelles.json'), encoding='utf8'))
    par_page = collections.defaultdict(list)
    for x in rel:
        # cartes de la société, de l'établissement ou du cabinet en haut du menu : reliées par relier.py (accueil, sinon cible proposée)
        if x['zone'] == 'menu' and relier.EXCLUS.search(x['libelle']):
            continue
        # « hors » non relié, et (deuxième passe) « à dessiner » dont la page jumelle mène déjà quelque part
        if x['action'] in ('hors', 'a_dessiner'):
            par_page[(x['partie'], x['page'])].append(x['i'])
    neuves, journal = collections.defaultdict(list), []
    for (nn, page), idx in sorted(par_page.items()):
        pg = I.P(nn).pages[page]
        a = [norm(e['libelle']) for e in pg['elements']]
        cands = []
        for nn2, q in TOUTES:
            if (nn2, q['page']) == (nn, page) or not meme_compte(q['compte'], pg['compte']):
                continue
            b = [norm(e['libelle']) for e in q['elements']]
            sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
            if sm.real_quick_ratio() < SEUIL or sm.quick_ratio() < SEUIL:
                continue
            r = sm.ratio()
            if r >= SEUIL:
                cands.append((r, nn2, q, sm))
        cands.sort(key=lambda x: -x[0])
        for i in idx:
            fait = False
            for r, nn2, q, sm in cands:
                j = None
                for tag, i1, i2, j1, j2 in sm.get_opcodes():
                    if tag == 'equal' and i1 <= i < i2:
                        j = j1 + (i - i1)
                if j is None or q['elements'][j]['zone'] != pg['elements'][i]['zone']:
                    continue
                s = sortie(nn2, q['page'], j)
                if s is None or not permis(pg['compte'], s):
                    continue
                d = traduire(s, nn, nn2, q['page'], j)
                if d['decision'] == 'page' and not page_permise(nn, page, pg['elements'][i]['zone'], d['cible']):
                    continue
                d.update(page=page, index=i, libelle=pg['elements'][i]['libelle'], w16='nouveau', ratio=round(r, 3))
                neuves[nn].append(d)
                fait = True
                break
            if not fait:
                journal.append('%s:%s #%d « %s »' % (nn, page, i, pg['elements'][i]['libelle']))
    tout = [dict(x, partie=nn) for nn, l in neuves.items() for x in l]
    json.dump(tout, open(os.path.join(ICI, 'jumeaux-nouvelles-propositions.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=0)
    with open(os.path.join(ICI, 'jumeaux-nouvelles-laisses.txt'), 'w', encoding='utf8') as o:
        o.write('\n'.join(journal) + '\n')
    print('repris d’une page jumelle : %d ; laissés : %d' % (len(tout), len(journal)))
    print(sorted(collections.Counter(x['partie'] for x in tout).items()))
    if ecrire:
        for nn, l in neuves.items():
            fw = os.path.join(I.MOTEUR, 'parties', nn, 'w20.json')
            old = I.lire_json(fw)['entrees'] if os.path.isfile(fw) else []
            cles = {(x['page'], x['index']) for x in l}
            garde = [x for x in old if (x['page'], x['index']) not in cles]
            I.ecrire_json(fw, {'partie': nn, 'entrees': garde + [{k: v for k, v in x.items() if k != 'ratio'} for x in l]})


if __name__ == '__main__':
    main()
