"""Vague B : chaque élément qui existait en version 22 garde sa décision effective (lien, hors, à dessiner, affichage).
Une page nouvelle dans une partie rend ambigu un choix mécanique (menu, « Fermer ») : la décision d'avant est alors écrite en
clair dans w20.json et decisions.json (w20 : « vagueB-v22 »). Compare aussi après coup : python3 -I maintenir.py [--ecrire]
Avant : sauvegardes-moteur/vague-b/moteur (inventaire et décisions d'avant) ; appariement de reindexer_wb.cartes()."""
import collections
import json
import os
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad/'
I = R + 'etude-w20/travail/vague-b-dessin/integration/'
MOT = R + 'maquette-cliquable/moteur/'
AV = R + 'maquette-cliquable/sauvegardes-moteur/vague-b/moteur/'
sys.path.insert(0, MOT)
sys.path.insert(0, I)
import decisions  # noqa: E402
from commun import autre_exemple, meme_compte, norm  # noqa: E402
import reindexer_wb  # noqa: E402

PARTS = '05 06 07 09 11 13 1b 1c 23 24 25 26 2b'.split()
RETIREE = 'N5.13-proposer-depuis-le-stock-bas-formule-legere'
TAG = 'vagueB-v22'


def lire(f):
    with open(f, encoding='utf-8') as h:
        return json.load(h)


def reecrire(f, d):
    brut = open(f, encoding='utf-8').read()
    for ind in (1, 2, None, 0, 4):
        for fin in ('', '\n'):
            if json.dumps(json.loads(brut), ensure_ascii=False, indent=ind) + fin == brut:
                open(f, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=ind) + fin)
                return
    open(f, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1))


def signature(d):
    a = d.get('action')
    if a == 'page':
        return ('page', d.get('cible'), bool(d.get('au_plus_proche')))
    if a == 'hors':
        return ('hors', d.get('cible_hors'))
    if a == 'a_dessiner':
        return ('a_dessiner', d.get('ecran'))
    return (a,)


def ecarts():
    """[(nn, page, i, ancienne décision, décision présente, élément, compte)] des éléments appariés qui diffèrent."""
    res, _, _, probs = reindexer_wb.cartes()
    assert not probs, probs
    out = []
    for nn in PARTS:
        iv = lire(AV + 'parties/%s/inventaire.json' % nn)
        dv = lire(AV + 'parties/%s/decisions.json' % nn)
        ineuf = lire(MOT + 'parties/%s/inventaire.json' % nn)
        dn = lire(MOT + 'parties/%s/decisions.json' % nn)
        fv, ev, _ = decisions.fusionner(iv, dv)
        fn, en, _ = decisions.fusionner(ineuf, dn)
        assert not en, (nn, en[:5])
        pv = {p['page']: p for p in iv['pages']}
        for p in ineuf['pages']:
            pg = p['page']
            if pg not in pv:
                continue
            carte = res[(nn, pg)]['carte'] if (nn, pg) in res else {e['i']: e['i'] for e in pv[pg]['elements']}
            compte_change = pv[pg]['compte'] != p['compte']
            for i, j in carte.items():
                a, b = fv[pg][i], fn[pg][j]
                if compte_change and p['elements'][j]['zone'] in ('menu', 'entete'):
                    continue
                if signature(a) != signature(b) or (a.get('source') != 'a_decider' and b.get('source') == 'a_decider'):
                    out.append((nn, pg, j, a, b, p['elements'][j], p['compte']))
    return out


def entree(nn, pg, j, a, el):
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
    elif act == 'a_dessiner':
        d['ecran'] = a.get('ecran') or 'écran à dessiner'
    d.update(raison='Vague B : la décision de la version 22 reste (une page nouvelle rendait le choix autre)', w20=TAG,
             page=pg, index=j, libelle=el['libelle'], w16='nouveau')
    return d


def main():
    ecrire = '--ecrire' in sys.argv
    E = ecarts()
    par = collections.defaultdict(list)
    c = collections.Counter()
    resume = collections.Counter()
    for nn, pg, j, a, b, el, compte in E:
        if a.get('action') == 'page' and a.get('cible') == RETIREE:
            c['page retirée (voulu)'] += 1
            continue
        if a.get('source') == 'a_decider' or a.get('action') is None:
            c['non décidé avant'] += 1
            continue
        resume[(nn, el['zone'], el['libelle'][:30], str(signature(a))[:60], str(signature(b))[:60])] += 1
        par[nn].append(entree(nn, pg, j, a, el))
        c['remises'] += 1
    for k, v in resume.most_common(60):
        print(v, k)
    print(dict(c))
    if ecrire:
        for nn, neuves in par.items():
            cles = {(x['page'], x['index']) for x in neuves}
            fd = MOT + 'parties/%s/decisions.json' % nn
            d = lire(fd)
            d['elements'] = [x for x in d.get('elements', []) if (x.get('page'), x.get('index')) not in cles] + neuves
            reecrire(fd, d)
            fw = MOT + 'parties/%s/w20.json' % nn
            w = lire(fw) if os.path.isfile(fw) else {'partie': nn, 'entrees': []}
            w['entrees'] = [x for x in w['entrees'] if (x['page'], x['index']) not in cles] + neuves
            if os.path.isfile(fw):
                reecrire(fw, w)
            else:
                json.dump(w, open(fw, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump([[nn, pg, j, el['libelle'], signature(a), signature(b)] for nn, pg, j, a, b, el, _ in E],
              open(I + 'ecarts-v22.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
