"""Lot W24 : les pages d'autres parties qui montrent un accueil du cabinet en fond (tableau « Vos clients », À faire…)
reprennent, pour leurs éléments encore « à décider », la décision de l'élément pareil de la page de la partie 13 du même
compte dont la suite des libellés est la plus proche (alignement difflib, même libellé exigé).
Écrit les entrées dans parties/NN/w20.json (marquées "w20": "W24-fond", remplacées à chaque passage).
Usage : python3 -I fond13.py [NN ...]   (sans argument : toutes les parties sauf 13)"""
import difflib
import json
import os
import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/outils')
import integrer as I  # noqa: E402
from commun import meme_compte, norm  # noqa: E402

LOT = 'W24-fond'
src = I.P('13')
fin13, err13, _ = I.decisions.fusionner(src.inv, src.dec)
assert not err13, err13[:3]
# seules les pages de la partie 13 qui portent le tableau « Vos clients » / « Mes dossiers » (accueils du cabinet) servent de modèle
pages13 = [q for q in src.pages.values() if any(I.re.match(r'^\d+ charges? à valider$', e['libelle']) for e in q['elements'])]


def a_decider(nn):
    p = I.P(nn)
    final, _, _ = I.decisions.fusionner(p.inv, p.dec)
    res = {}
    for page, pg in p.pages.items():
        fin = final.get(page, {})
        idx = [e['i'] for e in pg['elements'] if fin.get(e['i']) is None or fin[e['i']].get('action') is None]
        if idx:
            res[page] = idx
    return res


def meilleure(pg):
    labs = [norm(e['libelle']) for e in pg['elements']]
    best, br = None, 0.0
    for q in pages13:
        if not meme_compte(q['compte'], pg['compte']):
            continue
        r = difflib.SequenceMatcher(None, labs, [norm(e['libelle']) for e in q['elements']], autojunk=False).ratio()
        if r > br:
            best, br = q, r
    return best, br


def traduire(f, nn, page13, i13):
    raison = 'W24 : comme l’élément pareil de %s (#%d), accueil du cabinet en fond : %s' % (page13, i13, f.get('motif') or '')
    a = f.get('action')
    if a == 'page':
        d = I.vers(nn, '13', f['cible'], raison, LOT)
        if f.get('au_plus_proche'):
            d['au_plus_proche'] = True
        return d
    if a == 'hors':
        ch = f.get('cible_hors')
        if ch and ch.split(':', 1)[0] == nn:
            return {'decision': 'page', 'cible': ch.split(':', 1)[1], 'raison': raison, 'w20': LOT}
        return {'decision': 'hors', 'cible_hors': ch, 'candidats_hors': f.get('candidats_hors', []), 'raison': raison, 'w20': LOT}
    if a == 'affichage':
        return {'decision': 'affichage', 'raison': raison, 'w20': LOT}
    return None


def traiter(nn):
    p = I.P(nn)
    neuves, restent = [], 0
    for page, idx in a_decider(nn).items():
        pg = p.pages[page]
        q, ratio = meilleure(pg)
        if q is None or ratio < 0.6:
            restent += len(idx)
            continue
        a = [norm(e['libelle']) for e in pg['elements']]
        b = [norm(e['libelle']) for e in q['elements']]
        carte = {}
        for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
            if tag == 'equal':
                for k in range(i2 - i1):
                    carte[i1 + k] = j1 + k
        for i in idx:
            j = carte.get(i)
            f = fin13.get(q['page'], {}).get(j) if j is not None else None
            if not f or f.get('action') is None or pg['elements'][i]['zone'] != q['elements'][j]['zone']:
                restent += 1
                continue
            d = traduire(f, nn, q['page'], j)
            if d is None:
                restent += 1
                continue
            d.update(page=page, index=i, libelle=pg['elements'][i]['libelle'], w16='nouveau')
            neuves.append(d)
    fw = os.path.join(I.MOTEUR, 'parties', nn, 'w20.json')
    old = I.lire_json(fw)['entrees'] if os.path.isfile(fw) else []
    cles = {(x['page'], x['index']) for x in neuves}
    garde = [x for x in old if x.get('w20') != LOT and (x['page'], x['index']) not in cles]
    if neuves or any(x.get('w20') == LOT for x in old):
        I.ecrire_json(fw, {'partie': nn, 'entrees': garde + neuves})
    print('%s : %d entrées reprises de la partie 13, %d éléments restent à décider' % (nn, len(neuves), restent))


for nn in (sys.argv[1:] or [x for x in I.toutes_parties() if x != '13']):
    traiter(nn)
