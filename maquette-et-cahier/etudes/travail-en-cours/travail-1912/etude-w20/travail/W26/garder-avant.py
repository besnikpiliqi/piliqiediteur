"""W26 : les éléments que les pages nouvelles de W26a rendent « à décider » (le choix mécanique n'est plus unique)
gardent la décision qu'ils avaient avant le lot : entrée « W26-avant » dans w20.json de leur partie, à l'index recalé.
Usage : python3 -I garder-avant.py [--ecrire]"""
import json, os, sys
R = '/tmp/claude-0/s/776445562285/scratchpad/'
M = R + 'maquette-cliquable/moteur'
T = R + 'etude-w20/travail/W26/tmp-avant/parties/'
sys.path.insert(0, M)
os.chdir(M)
import decisions

ecrire = '--ecrire' in sys.argv
dec = {}
for d in json.load(open(R + 'etude-w20/travail/W26/decalages.json')):
    for z in d['parties']:
        if 'insertions' in z:
            dec[d['page']] = z['insertions']


def sh(p, i):
    return i + sum(x['n'] for x in dec.get(p, []) if i > x['apres_index'])


total, refus = 0, []
for nn in sorted(os.listdir('parties')):
    fi, fd = 'parties/%s/inventaire.json' % nn, 'parties/%s/decisions.json' % nn
    if not (os.path.isfile(fi) and os.path.isfile(fd) and os.path.isfile(T + nn + '/inventaire.json')):
        continue
    inv = json.load(open(fi))
    final = decisions.fusionner(inv, json.load(open(fd)))[0]
    a_faire = [(p['page'], e) for p in inv['pages'] for e in p['elements'] if final[p['page']][e['i']]['source'] == 'a_decider']
    if not a_faire:
        continue
    vinv = json.load(open(T + nn + '/inventaire.json'))
    vfinal = decisions.fusionner(vinv, json.load(open(T + nn + '/decisions.json')))[0]
    vpages = {p['page']: p['elements'] for p in vinv['pages']}
    pages = {p['page'] for p in inv['pages']}
    neuves = []
    for page, e in a_faire:
        vieux = [x for x in vpages.get(page, []) if sh(page, x['i']) == e['i']]
        if len(vieux) != 1 or vieux[0]['libelle'] != e['libelle']:
            refus.append((nn, page, e['i'], e['libelle'], 'élément d’avant introuvable'))
            continue
        v = vfinal[page][vieux[0]['i']]
        a = v.get('action')
        d = {'page': page, 'index': e['i'], 'libelle': e['libelle'], 'w20': 'W26-avant', 'w16': 'nouveau',
             'raison': 'W26 : décision d’avant le lot (les pages W26a rendaient le choix ambigu)', 'decision': a}
        if a == 'page':
            if v.get('cible') not in pages:
                refus.append((nn, page, e['i'], e['libelle'], 'cible absente %s' % v.get('cible')))
                continue
            d['cible'] = v['cible']
        elif a == 'hors':
            d['cible_hors'] = v.get('cible_hors')
            d['candidats_hors'] = v.get('candidats_hors', [])
        elif a == 'a_dessiner':
            d['ecran'] = v.get('ecran')
        elif a not in ('affichage', 'sans_effet'):
            refus.append((nn, page, e['i'], e['libelle'], 'action %s' % a))
            continue
        if v.get('au_plus_proche'):
            d['au_plus_proche'] = True
        neuves.append(d)
        print(nn, page, e['i'], e['libelle'][:30], a, v.get('cible') or v.get('cible_hors'), v.get('source'))
    total += len(neuves)
    if ecrire and neuves:
        f = 'parties/%s/w20.json' % nn
        old = json.load(open(f))['entrees'] if os.path.isfile(f) else []
        cles = {(x['page'], x['index']) for x in neuves}
        json.dump({'partie': nn, 'entrees': [x for x in old if (x['page'], x['index']) not in cles] + neuves},
                  open(f, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(total, 'entrées', 'écrites' if ecrire else '(essai)')
for r in refus:
    print('REFUS', r)
