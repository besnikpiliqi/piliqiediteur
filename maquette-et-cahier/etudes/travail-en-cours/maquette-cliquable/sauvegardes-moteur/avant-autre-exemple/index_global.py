"""Index de toute la maquette (lecture seule) : pour chaque page de chaque partie, son espace, son compte,
l'entrée de menu active et sa route. Sert à la règle 3 (savoir si un écran est dessiné dans une AUTRE partie).

Lancer :  python3 -I index_global.py        (une minute environ ; écrit parties/_global.json)
"""
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun import *  # noqa: E402,F403


def parties_existantes():
    res = []
    for d in sorted(os.listdir(BASE)):
        if d.startswith('images-module-') and d != 'images-module-1d' and os.path.exists(os.path.join(BASE, d, 'index.html')):
            res.append(d[len('images-module-'):])
    return res


def main():
    t0 = time.time()
    glob = {}
    n = 0
    for nn in parties_existantes():
        try:
            groupes, pages = galerie(nn)
        except SystemExit:
            continue
        src, manque = sources(nn, pages)
        for pg in pages:
            if pg['page'] not in src:
                continue
            soup = BeautifulSoup(corps_seul(lire_fichier(src[pg['page']][1])), 'html.parser')
            el = extraire(soup)
            inf = info_page(soup, el)
            choix = [[list(d['groupe_choix']), d['libelle']] for d in el if d.get('groupe_choix') and d['actif']]
            glob['%s:%s' % (nn, pg['page'])] = {
                'choix': choix,
                'partie': nn, 'page': pg['page'], 'titre': pg['titre'],
                'sp': inf['sp'], 'compte': inf['compte'],
                'menu_actif': inf['menu_actif'], 'routes_actives': inf['routes_actives'],
                'a_fenetre': inf['a_fenetre'],
            }
            n += 1
    # les pages à part « images-module-NN-xxx » des dossiers 1b, 1c… sont des copies de pages de la partie NN : pas des écrans en plus
    for k in list(glob):
        v = glob[k]
        m = re.match(r'^images-module-([0-9A-Za-z]+?)-(.+)$', v['page'])
        if m and ('%s:%s' % (m.group(1), m.group(2))) in glob:
            del glob[k]
    ecrire_json(os.path.join(PARTIES, '_global.json'), glob)
    print('index global : %d pages, %d parties, %.0f s' % (n, len({v['partie'] for v in glob.values()}), time.time() - t0))


if __name__ == '__main__':
    main()
