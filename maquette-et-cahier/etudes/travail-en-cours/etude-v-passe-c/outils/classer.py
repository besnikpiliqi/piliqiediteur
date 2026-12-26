"""Passe C : alertes « contraste » d'une mesure (outils/mesurer.py) rangées par style : règle qui donne la couleur du texte (sélecteur
et valeur), règle qui donne le fond, couleurs composées, contraste, mode, et nombre de pages et d'alertes ; chaque page rangée dans
son groupe (lot V, galerie, site public, écran de la maquette unique sans page à part, autre page suivie, copie identique).

Usage : python3 -I classer.py <mesure.json> <sortie.json> [<sortie.txt>]
"""
import collections
import json
import os
import re
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad/'
PC = R + 'etude-v/passe-c/'
PLAN = json.load(open(R + 'etude-v/plan.json', encoding='utf-8'))
LOT_V = {x['page']: k for k, xs in PLAN['lots'].items() for x in xs}
PS = json.load(open(PC + 'controles/pages-suivies.json', encoding='utf-8'))
SUIV = {x['page']: x for x in PS['suivies']}
ECART = {x['page']: x for x in PS['ecartees']}
MU_DOSSIERS = {'images-module-1', 'images-module-2', 'images-module-2b', 'images-module-2c', 'images-module-2d', 'images-remises-p1-p2'}


def est_mu(rel):
    """Écran de la maquette unique (règle de etude-v/scripts/v.py : E… ou dossier de la maquette unique, hors espace du cabinet)."""
    if rel.startswith('images-module-1d/'):
        return False
    d, b = rel.split('/', 1)
    sp = (SUIV.get(rel) or {}).get('espace') or ((ECART.get(rel) or {}).get('espace'))
    return (re.match(r'E\d', b) is not None or d in MU_DOSSIERS) and sp != 'Espace du cabinet'


def source_de(rel):
    e = ECART.get(rel) or {}
    return (e.get('preuve') or {}).get('source') or e.get('se_controle_par')


def groupe(rel, g):
    if rel in LOT_V:
        return 'lot ' + LOT_V[rel]
    if g == 'copie':
        s = source_de(rel)
        if s in LOT_V:
            return 'copie d’une page du lot ' + LOT_V[s]
        return 'copie d’un écran de la maquette unique' if s and est_mu(s) else 'copie'
    if g in ('galerie', 'site-public'):
        return g
    return 'maquette unique' if est_mu(rel) else 'suivie'


def cle(a, mode):
    c = a.get('couleur') or {}
    f = (a.get('fond') or {}).get('regle') or {}
    o = a.get('opacite') or {}
    return (mode, c.get('sel', '?'), c.get('val', '?'), (a.get('fond') or {}).get('sur', '?').split('.')[0] + ' ' + f.get('sel', '—'),
            f.get('val', '—'), a.get('fg'), a.get('bg'), ('opacité %s (%s)' % (o.get('val', '?'), o.get('sel', '?'))) if o else '')


def main():
    m = json.load(open(sys.argv[1], encoding='utf-8'))
    groupes = m['groupes']
    styles = collections.OrderedDict()
    par_groupe = collections.Counter()
    pages_alerte = collections.defaultdict(set)
    erreurs = []
    for rel, mes in sorted(m['mesures'].items()):
        g = groupe(rel, groupes.get(rel, 'suivie'))
        for v, alertes in mes.items():
            if v == 'fenetre' or ':' in v:
                continue
            mode = 'clair' if v.startswith('clair') else 'sombre'
            for a in alertes:
                if 'erreur' in a:
                    erreurs.append((rel, v, a['erreur']))
                    continue
                k = cle(a, mode)
                s = styles.setdefault(k, {'mode': mode, 'couleur_sel': k[1], 'couleur_val': k[2], 'fond': k[3], 'fond_val': k[4],
                                          'fg': k[5], 'bg': k[6], 'opacite': k[7], 'ratio': a['ratio'], 'cap': collections.Counter(),
                                          'alertes': 0, 'pages': collections.defaultdict(set), 'exemples': [], 'bande': a['bande'],
                                          'largeurs': set(), 'taille': a['taille'], 'graisse': a['graisse'], 'grand': a['grand']})
                s['alertes'] += 1
                s['cap'][a['cap'].rsplit('»', 1)[-1].strip()] += 1
                s['pages'][g].add(rel)
                s['largeurs'].add(v.split('-')[1])
                if len(s['exemples']) < 4 and rel not in [x[0] for x in s['exemples']]:
                    s['exemples'].append((rel, v, a['texte'][:40], a['el'], a['parent']))
                pages_alerte[g].add(rel)
                par_groupe[g] += 1
    out = []
    for k, s in styles.items():
        n = sum(len(x) for x in s['pages'].values())
        out.append(dict(s, cap=dict(s['cap']), pages={g: sorted(x) for g, x in s['pages'].items()}, nombre_pages=n,
                        largeurs=sorted(s['largeurs'])))
    out.sort(key=lambda s: (-s['nombre_pages'], s['mode'], s['couleur_sel']))
    res = {'mesure': os.path.basename(sys.argv[1]), 'pages_mesurees': len(m['mesures']),
           'pages_mesurees_par_groupe': dict(collections.Counter(groupe(r, groupes.get(r, 'suivie')) for r in m['mesures'])),
           'pages_avec_alerte_par_groupe': {g: len(x) for g, x in sorted(pages_alerte.items())},
           'alertes_par_groupe': dict(par_groupe), 'erreurs_de_mesure': erreurs, 'styles': out}
    json.dump(res, open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    if len(sys.argv) > 3:
        L = ['pages mesurées %d ; par groupe %s' % (res['pages_mesurees'], res['pages_mesurees_par_groupe']),
             'pages avec alerte par groupe %s' % res['pages_avec_alerte_par_groupe'], 'alertes par groupe %s' % dict(par_groupe),
             'erreurs de mesure %d' % len(erreurs), '']
        for i, s in enumerate(out, 1):
            L.append('S%03d %s %.2f %s | couleur %s {%s} | fond %s {%s} | %s sur %s %s| %d pages %s | %d alertes | %s | taille %s %s%s%s' % (
                i, s['mode'], s['ratio'], ' '.join('%s×%d' % kv for kv in s['cap'].items())[:80], s['couleur_sel'][:90], s['couleur_val'],
                s['fond'][:70], s['fond_val'], s['fg'], s['bg'], (s['opacite'] + ' ') if s['opacite'] else '', s['nombre_pages'],
                {g: len(x) for g, x in s['pages'].items()}, s['alertes'], '/'.join(s['largeurs']), s['taille'], s['graisse'],
                ' grand' if s['grand'] else '', ' BANDE' if s['bande'] else ''))
            for e in s['exemples'][:2]:
                L.append('      ex. %s [%s] « %s » %s < %s' % e)
        open(sys.argv[3], 'w', encoding='utf-8').write('\n'.join(L) + '\n')


if __name__ == '__main__':
    main()
