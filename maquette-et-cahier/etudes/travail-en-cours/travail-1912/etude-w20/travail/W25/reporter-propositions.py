"""Lot W25 : reporte dans parties/NN/w20.json les propositions contrôlées des agents (propositions-A/B/C.json),
marquées "w20": "W25-agents". Seules les propositions que controle-propositions.py accepte sont reportées ; "laisser" ne l'est pas.
Une entrée de même (page, index) déjà écrite par un passage W25 plus sûr (W25-manuel) est gardée.
Usage : python3 -I reporter-propositions.py propositions-A.json [...] [--ecrire]"""
import collections
import os
import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/outils')
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W25')
import integrer as I  # noqa: E402
import importlib.util  # noqa: E402

LOT = 'W25-agents'
ICI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('ctl', os.path.join(ICI, 'controle-propositions.py'))
ctl = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ctl)


def valide(x):
    nn, pg, i = x['partie'], x['page'], int(x['index'])
    P = I.P(nn)
    e = P.pages[pg]['elements'][i]
    if (e.get('libelle') or '').strip() != (x.get('libelle') or '').strip():
        return False
    d = x['decision']
    if d in ('page', 'hors'):
        mm, cible = (nn, x['cible']) if d == 'page' else x['cible_hors'].split(':', 1)
        b = ctl.compte_de(mm, cible)
        return b is not None and not (d == 'page' and cible == pg) and ctl.permis(e.get('zone'), P.pages[pg]['compte'], b)
    return d in ('affichage', 'sans_effet', 'a_dessiner')


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    ecrire = '--ecrire' in sys.argv
    neuves, refus, compte = collections.defaultdict(dict), [], collections.Counter()
    for f in args:
        for x in I.lire_json(os.path.join(ICI, f)):
            if x.get('decision') == 'laisser':
                compte['laisser'] += 1
                continue
            try:
                ok = valide(x)
            except (KeyError, IndexError, ValueError):
                ok = False
            if not ok:
                refus.append('%s:%s #%s « %s »' % (x.get('partie'), x.get('page'), x.get('index'), x.get('libelle')))
                continue
            y = {'decision': x['decision'], 'raison': 'W25 : ' + x['raison'], 'w20': LOT, 'page': x['page'], 'index': int(x['index']),
                 'libelle': x['libelle'], 'w16': 'nouveau'}
            if x['decision'] == 'page':
                y['cible'] = x['cible']
            elif x['decision'] == 'hors':
                y['cible_hors'] = x['cible_hors']
            elif x['decision'] == 'a_dessiner':
                y['ecran'] = x.get('ecran') or x['raison']
            if x.get('au_plus_proche'):
                y['au_plus_proche'] = True
            neuves[x['partie']][(x['page'], int(x['index']))] = y
            compte[x['decision']] += 1
    print('reportées :', dict(compte), '; refusées :', len(refus))
    for r in refus:
        print('  refusée :', r)
    if ecrire:
        for nn, d in neuves.items():
            fw = os.path.join(I.MOTEUR, 'parties', nn, 'w20.json')
            old = I.lire_json(fw)['entrees'] if os.path.isfile(fw) else []
            sures = {(x['page'], x['index']) for x in old if x.get('w20') == 'W25-manuel'}
            garde = [x for x in old if (x['page'], x['index']) not in d or (x['page'], x['index']) in sures]
            ajout = [y for k, y in d.items() if k not in sures]
            I.ecrire_json(fw, {'partie': nn, 'entrees': garde + ajout})


if __name__ == '__main__':
    main()
