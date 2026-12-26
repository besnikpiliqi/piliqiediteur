"""Contrôle de la restauration des lots d'avant W25 (restaurer-lots.py).

Toute entrée d'élément d'un lot d'avant W25 (entrée de decisions.json portant « w20 », autre que « reparation », dans la copie
retires/w25/avant-tgz) doit se retrouver sur SON bouton, avec les mêmes champs de décision.

Le bouton n'est pas désigné par son seul index : un redessin de la page le décale. Les entrées d'une page (toutes, des lots
ou non) sont appariées une pour une et dans l'ordre aux éléments de l'inventaire actuel de cette page qui portent le même libellé (plus longue
sous-suite commune, une décision identique pesant le plus lourd) : deux boutons de même libellé dont les cibles sont
échangées restent un écart.

Une entrée sans décision identique sur son bouton n'est admise que dans trois cas :
  - sa page est retirée de la maquette (« pages_a_retirer » d'un fichier de lot) ;
  - son bouton est reparti par un lot postérieur : l'élément apparié porte une entrée d'une marque qui n'existe pas dans la
    copie de référence (W25, W26, W29…), ou sa cible actuelle est celle qu'un fichier de liens d'un lot W25 ou suivant donne
    à ce bouton de cette page ;
  - son bouton a disparu de la page : tous les éléments de ce libellé sont déjà appariés à d'autres entrées.
Tout autre cas est un écart (doit être 0). Code de sortie 1 s'il en reste un.

Usage :  python3 -I controle-restauration.py [--moteur DIR] [--tout]
"""
import collections
import glob
import json
import os
import re
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad'
AVANT = os.path.join(R, 'retires', 'w25', 'avant-tgz')
MOTEUR = os.path.join(R, 'maquette-cliquable', 'moteur')
LOTS = os.path.join(R, 'etude-w20', 'lots')
CHAMPS = ('decision', 'cible', 'cible_hors', 'candidats_hors', 'ecran', 'au_plus_proche', 'w20')
sys.path.insert(0, MOTEUR)
from commun import norm  # noqa: E402


def lire(f):
    with open(f, encoding='utf8') as h:
        return json.load(h)


def cle_du_chemin(c):
    """(partie, page) d'un chemin de la maquette."""
    dossier, nom = os.path.split(c[:-len('.html')])
    if dossier == 'images-module-1d':
        for prefixe, partie in (('images-remises-p1-p2-', '1'), ('images-module-', None)):
            if nom.startswith(prefixe):
                reste = nom[len(prefixe):]
                if partie:
                    return partie, reste
                nn, page = reste.split('-', 1)
                return nn, page
        return None
    if dossier == 'images-remises-p1-p2':
        return '1', nom
    if dossier.startswith('images-module-'):
        return dossier[len('images-module-'):], nom
    return None


def pages_retirees():
    res = set()
    for f in sorted(glob.glob(os.path.join(LOTS, '*.json'))):
        d = lire(f)
        if isinstance(d, dict):
            for r in d.get('pages_a_retirer', []):
                res.add(cle_du_chemin(r['chemin']))
    res.discard(None)
    return res


def liens_des_lots_posterieurs():
    """(page, libellé, « partie:page ») que les fichiers de liens des lots W25 et suivants donnent à un bouton."""
    res = set()
    for f in sorted(glob.glob(os.path.join(LOTS, 'W*liens*.json'))):
        m = re.match(r'W(\d+)', os.path.basename(f))
        if m and int(m.group(1)) >= 25:
            for x in lire(f):
                res.add((x.get('page'), norm(x.get('libelle', '')), x.get('cible')))
    return res


def apparier(entrees, elements, actuelles):
    """{rang de l'entrée: élément} : appariement un pour un et dans l'ordre, au plus grand poids."""
    def poids(e, x):
        if norm(e['libelle']) != norm(x['libelle']):
            return 0
        m = actuelles.get(x['i'])
        if m is not None and all(m.get(c) == e.get(c) for c in CHAMPS):
            base = 1000000
        else:
            base = 1000
        return base - min(abs(x['i'] - e['index']), 999)

    n, p = len(entrees), len(elements)
    t = [[0] * (p + 1) for _ in range(n + 1)]
    for a in range(n - 1, -1, -1):
        for b in range(p - 1, -1, -1):
            w = poids(entrees[a], elements[b])
            t[a][b] = max(t[a + 1][b], t[a][b + 1], (t[a + 1][b + 1] + w) if w else 0)
    a, b, res = 0, 0, {}
    while a < n and b < p:
        w = poids(entrees[a], elements[b])
        if w and t[a][b] == t[a + 1][b + 1] + w:
            res[a] = elements[b]
            a, b = a + 1, b + 1
        elif t[a][b] == t[a + 1][b]:
            a += 1
        else:
            b += 1
    return res


def main():
    moteur = sys.argv[sys.argv.index('--moteur') + 1] if '--moteur' in sys.argv else MOTEUR
    retirees = pages_retirees()
    liens_posterieurs = liens_des_lots_posterieurs()
    reference = {nn: lire(os.path.join(AVANT, nn, 'decisions.json')).get('elements', [])
                 for nn in sorted(os.listdir(AVANT)) if os.path.isfile(os.path.join(AVANT, nn, 'decisions.json'))}
    marques_reference = {e.get('w20') for v in reference.values() for e in v}
    comptes, ecarts = collections.Counter(), []
    for nn, anciennes in reference.items():
        fd = os.path.join(moteur, 'parties', nn, 'decisions.json')
        fi = os.path.join(moteur, 'parties', nn, 'inventaire.json')
        if not (os.path.isfile(fd) and os.path.isfile(fi)):
            ecarts.append((nn, None, None, 'partie absente du moteur'))
            continue
        inventaire = {p['page']: p['elements'] for p in lire(fi)['pages']}
        maintenant = collections.defaultdict(dict)
        for e in lire(fd).get('elements', []):
            maintenant[e.get('page')].setdefault(e.get('index'), e)
        # toutes les entrées de référence servent à l'appariement ; seules celles des lots sont contrôlées
        par_page = collections.defaultdict(list)
        for e in anciennes:
            par_page[e['page']].append(e)
        for page, toutes in par_page.items():
            toutes.sort(key=lambda e: e['index'])
            entrees = [e for e in toutes if 'w20' in e and e.get('w20') != 'reparation']
            if not entrees:
                continue
            if page not in inventaire:
                if (nn, page) in retirees:
                    comptes['page retirée'] += len(entrees)
                else:
                    ecarts += [(nn, page, e, 'page absente sans être retirée') for e in entrees]
                continue
            elements = inventaire[page]
            actuelles = maintenant[page]
            paires = apparier(toutes, elements, actuelles)
            pris = {x['i'] for x in paires.values()}
            for k, e in enumerate(toutes):
                if 'w20' not in e or e.get('w20') == 'reparation':
                    continue
                x = paires.get(k)
                if x is None:
                    memes = [y for y in elements if norm(y['libelle']) == norm(e['libelle'])]
                    if all(y['i'] in pris for y in memes):
                        comptes['bouton disparu de la page'] += 1
                    else:
                        ecarts.append((nn, page, e, 'entrée sans bouton apparié alors qu\'un bouton de ce libellé reste libre'))
                    continue
                m = actuelles.get(x['i'])
                if m is not None and all(m.get(c) == e.get(c) for c in CHAMPS):
                    comptes['telle quelle, même index' if x['i'] == e['index'] else 'telle quelle, bouton à un autre index'] += 1
                elif m is not None and m.get('w20') not in marques_reference:
                    comptes['reprise par un lot postérieur'] += 1
                elif m is not None and (page, norm(x['libelle']), m.get('cible_hors') or '%s:%s' % (nn, m.get('cible'))) in liens_posterieurs:
                    comptes['reprise par un lot postérieur (fichier de liens du lot)'] += 1
                else:
                    ecarts.append((nn, page, e, 'bouton %d : %s' % (x['i'], 'sans entrée' if m is None else
                                   'entrée %s différente : %s' % (m.get('w20'), {c: m.get(c) for c in CHAMPS if m.get(c) != e.get(c)}))))
    print('entrées des lots d\'avant W25 contrôlées :', sum(comptes.values()) + len(ecarts))
    for k, v in sorted(comptes.items()):
        print('  %6d %s' % (v, k))
    print('écarts :', len(ecarts))
    for nn, page, e, cause in (ecarts if '--tout' in sys.argv else ecarts[:40]):
        print('  ', nn, page, None if e is None else (e['index'], e['libelle'][:40], e.get('w20'),
              {c: e.get(c) for c in ('decision', 'cible', 'cible_hors', 'ecran') if e.get(c)}), '|', cause)
    return 1 if ecarts else 0


if __name__ == '__main__':
    sys.exit(main())
