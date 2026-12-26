"""Reprise : entrées de la table de menus_fix.py qui ne sont pas (ou pas telles) dans decisions.json et w20.json. Lecture seule."""
import contextlib, io, json, re, sys
I = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/vague-b-dessin/integration/'
sys.path.insert(0, I)
src = open(I + 'menus_fix.py', encoding='utf-8').read()
src = re.sub(r'\nmain\(\)\s*$', '\n', src)
g = {'__name__': 'm'}
sys.argv = ['x']
exec(compile(src, 'menus_fix', 'exec'), g)
LW = g['LW']
n = 0
for page, i, libelle, cible, raison in g['T']:
    if libelle == 'Déconnexion' and cible != 'affichage':
        nn, pg = page.split(':', 1)
        d = {'decision': 'page', 'cible': cible.split(':', 1)[1], 'page': pg, 'index': i}
    else:
        nn, d = LW.entree(page, i, libelle, cible, raison)
    for f, cle in (('decisions.json', 'elements'), ('w20.json', 'entrees')):
        x = [e for e in LW.lire(LW.MOT + 'parties/%s/%s' % (nn, f)).get(cle, []) if (e.get('page'), e.get('index')) == (d['page'], d['index'])]
        champs = ('decision', 'cible', 'cible_hors', 'au_plus_proche', 'ecran')
        if len(x) != 1 or any(x[0].get(c) != d.get(c) for c in champs):
            n += 1
            print(f, page, i, libelle, '| voulu', {c: d.get(c) for c in champs if d.get(c)}, '| présent', [{c: e.get(c) for c in champs if e.get(c)} for e in x])
print('entrées de la table :', len(g['T']), '; absentes ou différentes :', n)
