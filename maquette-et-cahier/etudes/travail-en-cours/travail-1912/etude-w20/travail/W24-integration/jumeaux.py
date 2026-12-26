"""Lot W24 : un élément encore « à décider » prend la décision de l'élément pareil d'une page jumelle — page de n'importe
quelle partie, du même compte, dont la suite des libellés est la plus proche (ratio difflib >= SEUIL), l'élément aligné
portant le même libellé, la même zone et une décision. La décision est traduite pour la partie de l'élément.
Écrit dans parties/NN/w20.json (marquées "w20": "W24-jumeau", remplacées à chaque passage) ; journal des éléments laissés.
Usage : python3 -I jumeaux.py NN [NN ...]"""
import difflib
import json
import os
import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/outils')
import integrer as I  # noqa: E402
from commun import meme_compte, norm  # noqa: E402

LOT = 'W24-jumeau'
SEUIL = 0.7
FINAL = {}


def final(nn):
    if nn not in FINAL:
        p = I.P(nn)
        FINAL[nn] = I.decisions.fusionner(p.inv, p.dec)[0]
    return FINAL[nn]


TOUTES = [(nn, pg) for nn in I.toutes_parties() for pg in I.P(nn).pages.values()]


def traduire(f, nn, nn_src, page_src, j):
    raison = 'W24 : comme l’élément pareil de la page jumelle %s:%s (#%d) : %s' % (nn_src, page_src, j, f.get('motif') or '')
    a = f.get('action')
    if a == 'page':
        d = I.vers(nn, nn_src, f['cible'], raison, LOT)
        if f.get('au_plus_proche'):
            d['au_plus_proche'] = True
        return d
    if a == 'hors':
        ch = f.get('cible_hors')
        if ch and ch.split(':', 1)[0] == nn:
            return {'decision': 'page', 'cible': ch.split(':', 1)[1], 'raison': raison, 'w20': LOT}
        return {'decision': 'hors', 'cible_hors': ch, 'candidats_hors': f.get('candidats_hors', []), 'raison': raison, 'w20': LOT}
    if a in ('affichage', 'sans_effet'):
        return {'decision': a, 'raison': raison, 'w20': LOT}
    if a == 'a_dessiner':
        return {'decision': 'a_dessiner', 'ecran': f.get('ecran') or 'écran à dessiner', 'raison': raison, 'w20': LOT}
    return None


def traiter(nn):
    p = I.P(nn)
    fin = final(nn)
    neuves, journal = [], []
    for page, pg in p.pages.items():
        idx = [e['i'] for e in pg['elements'] if fin.get(page, {}).get(e['i']) is None or fin[page][e['i']].get('action') is None]
        if not idx:
            continue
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
                f = final(nn2).get(q['page'], {}).get(j)
                if not f or f.get('action') is None:
                    continue
                d = traduire(f, nn, nn2, q['page'], j)
                if d is None:
                    continue
                d.update(page=page, index=i, libelle=pg['elements'][i]['libelle'], w16='nouveau')
                neuves.append(d)
                fait = True
                break
            if not fait:
                journal.append('%s:%s #%d « %s » : aucune page jumelle décidée' % (nn, page, i, pg['elements'][i]['libelle']))
    fw = os.path.join(I.MOTEUR, 'parties', nn, 'w20.json')
    old = I.lire_json(fw)['entrees'] if os.path.isfile(fw) else []
    cles = {(x['page'], x['index']) for x in neuves}
    garde = [x for x in old if x.get('w20') != LOT and (x['page'], x['index']) not in cles]
    I.ecrire_json(fw, {'partie': nn, 'entrees': garde + neuves})
    print('%s : %d entrées reprises d’une page jumelle, %d laissées' % (nn, len(neuves), len(journal)))
    for l in journal:
        print('   ', l)
    return neuves


if __name__ == '__main__':
    tout = []
    for nn in sys.argv[1:]:
        tout += [dict(x, partie=nn) for x in traiter(nn)]
    json.dump(tout, open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24-integration/jumeaux-entrees.json', 'w', encoding='utf8'),
              ensure_ascii=False, indent=0)
