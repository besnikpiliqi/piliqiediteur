"""Simulation de la vérification 6 de porte-passe-p.py avant la passe : les contrôles officiels (pages.py, registre.py et chaque
c-<sorte>.py de tout.py) tournent sur la maquette telle que la passe P la laisserait, sans rien écrire dans la maquette.

Les pages de la passe et images-module-1d/LISEZMOI-ECH-P.md sont calculées par palette_v.py et données aux contrôles à la place
des fichiers (lecture du dossier de travail remplacée en mémoire) ; les autres pages sont lues telles quelles (dossier de travail,
identique au commit 866d690c hors essai-factures-recues/).
pages-suivies.json, pages-suivies.md, registre.json, conflits.md et le cache des vues sont gardés avant et remis après.
Sortie : explo-p/simulation-P/<sorte>.json, puis la comparaison avec controles/resultats/2026-12-15-V0.

Usage : python3 -I simuler_porte_p.py
"""
import json
import os
import runpy
import shutil
import sys
import tempfile

R = '/tmp/claude-0/s/776445562285/scratchpad/'
CTRL = R + 'controles/'
SORTIE = R + 'etude-v/explo-p/simulation-P/'
V0 = CTRL + 'resultats/2026-12-15-V0/'
sys.path.insert(0, R + 'etude-v/scripts')
sys.path.insert(0, CTRL)
import palette_v as P  # noqa: E402
import commun as c  # noqa: E402
import outils_v  # noqa: E402

L = P.liste()
calc, sig = P.calculer(L)
PAGES = {rel: v[0] for rel, v in calc.items()}
tmp = tempfile.mkdtemp(dir=R + 'etude-v/explo-p/')
P.ecrire_lisezmoi(L, tmp + '/LISEZMOI-ECH-P.md')
LZ_REL = c.PREF + P.LISEZMOI
LZ = open(tmp + '/LISEZMOI-ECH-P.md', encoding='utf-8').read()
shutil.rmtree(tmp)
print('pages calculées : %d ; signalements : %d' % (len(PAGES), len(sig)), flush=True)

_lister, _lire, _texte, _ldepot, _brut = c.lister, c.lire_fichiers, c.lire_texte_depot, c.lister_depot, outils_v.brut


def lister(commit=None):
    assert commit is None
    return sorted(set(_lister(None)) | set(PAGES))


def lire_fichiers(rels, commit=None):
    assert commit is None
    autres = [r for r in rels if r not in PAGES]
    out = _lire(autres, None)
    out.update({r: PAGES[r] for r in rels if r in PAGES})
    return out


def lire_texte_depot(chemin, commit=None):
    assert commit is None
    return LZ if chemin == LZ_REL else _texte(chemin, None)


def lister_depot(motif, commit=None):
    import re
    assert commit is None
    res = _ldepot(motif, None)
    if re.search(motif, LZ_REL) and LZ_REL not in res:
        res = sorted(res + [LZ_REL])
    return res


def brut(page):
    return PAGES[page] if page in PAGES else _brut(page)


c.lister, c.lire_fichiers, c.lire_texte_depot, c.lister_depot, outils_v.brut = lister, lire_fichiers, lire_texte_depot, lister_depot, brut

GARDES = ['pages-suivies.json', 'pages-suivies.md', 'registre.json', 'conflits.md', 'cache/vues.json.gz']
garde = tempfile.mkdtemp(dir=R + 'etude-v/explo-p/')
for f in GARDES:
    if os.path.exists(CTRL + f):
        shutil.copy2(CTRL + f, os.path.join(garde, f.replace('/', '__')))
os.makedirs(SORTIE, exist_ok=True)
tout = runpy.run_path(CTRL + 'tout.py', run_name='tout_simule')
sortes = [x[0] if isinstance(x, (list, tuple)) else x for x in tout['CONTROLES']]
try:
    for script, argv in [('pages.py', []), ('registre.py', [])]:
        sys.argv = [CTRL + script] + argv
        try:
            runpy.run_path(CTRL + script, run_name='__main__')
        except SystemExit as e:
            if e.code not in (0, None):
                print('ÉCHEC', script, e.code)
        print('fait :', script, flush=True)
    shutil.copy2(CTRL + 'pages-suivies.json', SORTIE + 'pages-suivies.json')
    shutil.copy2(CTRL + 'conflits.md', SORTIE + 'conflits.md')
    for s in sortes:
        sys.argv = [CTRL + 'c-%s.py' % s, '--sortie', SORTIE + '%s.json' % s]
        try:
            runpy.run_path(CTRL + 'c-%s.py' % s, run_name='__main__')
        except SystemExit as e:
            if e.code not in (0, None):
                print('sortie', s, e.code)
        print('fait :', s, flush=True)
finally:
    for f in GARDES:
        g = os.path.join(garde, f.replace('/', '__'))
        if os.path.exists(g):
            shutil.copy2(g, CTRL + f)
    shutil.rmtree(garde)

print('\nsorte            V0   simulation')
for s in sortes:
    a = json.load(open(V0 + s + '.json', encoding='utf-8')).get('nombre') if os.path.exists(V0 + s + '.json') else None
    b = json.load(open(SORTIE + s + '.json', encoding='utf-8')).get('nombre') if os.path.exists(SORTIE + s + '.json') else None
    print('%-15s %5s %5s%s' % (s, a, b, '   MONTÉ' if (a is not None and b is not None and b > a) else ''))
ps = json.load(open(SORTIE + 'pages-suivies.json', encoding='utf-8'))
suivies = {x['page'] for x in ps['suivies']}
print('pages', ps['nombre_pages'], 'suivies', ps['nombre_suivies'], 'écartées', ps['ecartees_par_raison'])
print('origines encore suivies', sum(1 for x in L['a_part'] if x['origine'] in suivies),
      '; pages à part non suivies', sum(1 for x in L['a_part'] if x['page'] not in suivies))
SANS = json.load(open(R + 'etude-v/scripts/passe-p-sans-page-a-part.json', encoding='utf-8'))['ecrans']
ec = {x['page']: x for x in ps['ecartees']}
print('écrans sans page à part : %d ; suivis %d ; écartés comme page à part %d ; leur page à part dans la liste des pages %d' % (
    len(SANS), sum(1 for x in SANS if x['origine'] in suivies),
    sum(1 for x in SANS if (ec.get(x['origine']) or {}).get('raison') == 'page à part'),
    sum(1 for x in SANS if x['page_a_part_non_creee'] in PAGES)))
conf = open(SORTIE + 'conflits.md', encoding='utf-8').read()
print('conflits ouverts', sum(1 for l in conf.splitlines() if l.startswith('## ')))
