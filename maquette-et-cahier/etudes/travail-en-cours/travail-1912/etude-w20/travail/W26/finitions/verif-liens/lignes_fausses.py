"""Finitions W26 : chaque ligne « FAUX » du tableau des essais de constats.md (section 4) : destination effective
aujourd'hui de l'élément (page, libellé) et jugement. Onglets et entrées « NNNN Nom » : liens_finitions.parcourir()
(même compte, même dossier, onglet du libellé ou accueil du dossier, sans fenêtre ni état d'après) et, en défaut, s'il existe
une page juste. Autres éléments : destination et marque « Autre exemple » montrées, jugées à la main. Lecture seule."""
import collections, os, sys
R = '/tmp/claude-0/s/776445562285/scratchpad/'
F = R + 'etude-w20/travail/W26/finitions/'
T = R + 'etude-w20/travail/W26/relecture-finale/constats.md'
sys.path.insert(0, F)
import liens_finitions as L  # noqa: E402
import commun  # noqa: E402
parts, pages, finals, servies, ordre, rel = L.charger()
res = {}
for nn, n, e, sorte, t, df, juste in L.parcourir(pages, finals, servies, ordre, rel):
    res.setdefault((nn + ':' + n, commun.norm(e['libelle'])), []).append((sorte, e['i'], t, df, juste))
cpt = collections.Counter()
for l in open(T, encoding='utf-8'):
    if '| FAUX' not in l:
        continue
    c = [x.strip() for x in l.strip().strip('|').split('|')]
    num, constat, src, lib = c[0], c[1], c[2], commun.norm(c[3].strip('«» '))
    r = res.get((src, lib))
    if r:
        bons = [x for x in r if not x[3]]
        if bons:
            etat = 'corrigé'
        elif any(x[4] for x in r):
            etat = 'reste faux, une page juste existe'
        else:
            etat = 'reste faux, aucune page juste (à dessiner)'
        detail = [(x[0], x[1], x[2], x[3]) for x in r]
    else:
        nn, pg = src.split(':', 1)
        els = [e for e in pages[src]['elements'] if commun.norm(e['libelle']) == lib] if src in pages else []
        detail = []
        for e in els:
            x = finals[nn][pg][e['i']]
            lien = rel.get(nn, {}).get(pg, {}).get(str(e['i'])) if x['action'] == 'hors' else None
            detail.append((e['zone'], e['i'], x['action'], x.get('cible') or lien))
        etat = 'autre élément (jugé à la main)' if els else 'élément absent aujourd’hui'
    cpt[(constat, etat)] += 1
    print(num, '|', constat, '|', src, '« %s »' % lib, '→', etat, '|', detail)
for k, v in sorted(cpt.items()):
    print(v, k)
