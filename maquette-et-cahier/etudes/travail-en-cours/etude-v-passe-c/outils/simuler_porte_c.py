"""Simulation de la vérification 6 de porte-passe-c.py avant la passe : les contrôles officiels (pages.py, registre.py et chaque
c-<sorte>.py de tout.py) tournent sur la maquette telle que la passe C la laisserait, sans rien écrire dans la maquette.

Modèle : etude-v/explo-p/simuler_porte_p.py. Différences :
 - les contrôles tournent dans la copie passe-c/controles/ (jamais dans controles/) ;
 - la maquette se lit au commit de la liste (9d3c173b, « --commit »), et non dans le dossier de travail, que les dessinateurs des
   lots V changent en ce moment ;
 - les pages de la passe et images-module-1d/LISEZMOI-ECH-C.md sont calculées par palette_c.py (calculer, ecrire_lisezmoi) et
   données aux contrôles à la place des fichiers du commit (lecture remplacée en mémoire : lister, lire_fichiers, blobs,
   lire_texte_depot, lister_depot, outils_v.brut) ; l'empreinte d'une page calculée est son empreinte git (« blob »), comme
   celle d'une page du commit, pour le cache des vues et les copies identiques.
pages-suivies.json, pages-suivies.md, registre.json, conflits.md et le cache des vues de la copie sont gardés avant et remis après.

Usage : python3 -I simuler_porte_c.py [--commit <commit>] [--galeries-des-lots-v | --avec-lots-v] [--sans-passe]
                                     [--seulement <expression régulière>]
  --commit       commit de la maquette (par défaut 9d3c173b, celui de la liste) ; sorties suffixées de ses 8 premiers signes
  --galeries-des-lots-v, --avec-lots-v   comme palette_c.py (QM109)
  --sans-passe   mêmes contrôles sur le commit seul (témoin), sortie passe-c/simulation-sans-passe[-<commit>]/
  --seulement    ne calcule que les pages de la passe dont le chemin suit l'expression (essai court)
Sortie : passe-c/simulation-C/<sorte>.json (ou simulation-sans-passe/), puis la comparaison avec controles/resultats/porte-P
(contrôles de la passe P, lancés sur 9d3c173b) et, s'il existe, avec le témoin sans la passe.
"""
import hashlib
import json
import os
import re
import runpy
import shutil
import sys
import tempfile

R = '/tmp/claude-0/s/776445562285/scratchpad/'
PC = R + 'etude-v/passe-c/'
CTRL = PC + 'controles/'
REF = R + 'controles/resultats/porte-P/'
SANS = '--sans-passe' in sys.argv
seul = None
if '--seulement' in sys.argv:
    seul = re.compile(sys.argv[sys.argv.index('--seulement') + 1])
sys.path.insert(0, PC)
sys.path.insert(0, CTRL)
import palette_c as C  # noqa: E402
import commun as c  # noqa: E402
import outils_v  # noqa: E402

COMMIT = sys.argv[sys.argv.index('--commit') + 1] if '--commit' in sys.argv else C.COMMIT_BASE
SUFFIXE = '' if COMMIT == C.COMMIT_BASE else '-' + COMMIT[:8]
SORTIE = PC + ('simulation-sans-passe' if SANS else 'simulation-C') + SUFFIXE + '/'
TEMOIN = PC + 'simulation-sans-passe' + SUFFIXE + '/'
L, OPT_V = C.option_lots_v(list(sys.argv), C.liste())
if SANS:
    PAGES, LZ, sig, par = {}, None, [], {}
else:
    lire = C.lecteur(COMMIT)
    ps_suiv = {x['page']: x for x in C.pages_suivies()['suivies']}
    seulement = None
    if seul is not None:
        tous = set(L['en_place']) | set(L['galeries']) | {x['origine'] for x in L['a_part']} | {x['copie'] for x in L['copies']}
        seulement = {p for p in tous if seul.search(p)}
    calc, sig, par_regle, derives = C.calculer(L, lire, seulement, ps_suiv)
    PAGES = {rel: v[0] for rel, v in calc.items()}
    tmp = tempfile.mkdtemp(dir=PC + 'tmp/')
    C.ecrire_lisezmoi(L, calc, tmp + '/LISEZMOI-ECH-C.md')
    LZ = open(tmp + '/LISEZMOI-ECH-C.md', encoding='utf-8').read()
    shutil.rmtree(tmp)
    par = {}
    for _, fa, _ in calc.values():
        par[fa] = par.get(fa, 0) + 1
LZ_REL = c.PREF + C.LISEZMOI
print('commit %s ; option %s ; pages calculées : %d %s ; signalements : %d' % (COMMIT, OPT_V, len(PAGES), par, len(sig)), flush=True)
for s in sig[:20]:
    print('  signalement :', s)


def blob(txt):
    b = txt.encode('utf-8')
    return hashlib.sha1(b'blob %d\0' % len(b) + b).hexdigest()


BLOBS = {rel: blob(t) for rel, t in PAGES.items()}
_lister, _lire, _texte, _ldepot, _brut, _blobs = (c.lister, c.lire_fichiers, c.lire_texte_depot, c.lister_depot, outils_v.brut,
                                                   c.blobs)


def lister(commit=None):
    assert commit == COMMIT, commit
    return sorted(set(_lister(commit)) | set(PAGES))


def lire_fichiers(rels, commit=None):
    assert commit == COMMIT, commit
    autres = [r for r in rels if r not in PAGES]
    out = _lire(autres, commit)
    out.update({r: PAGES[r] for r in rels if r in PAGES})
    return out


def blobs(commit):
    assert commit == COMMIT, commit
    b = _blobs(commit)
    b.update(BLOBS)
    return b


def lire_texte_depot(chemin, commit=None):
    assert commit == COMMIT, commit
    return LZ if (LZ is not None and chemin == LZ_REL) else _texte(chemin, commit)


def lister_depot(motif, commit=None):
    assert commit == COMMIT, commit
    res = _ldepot(motif, commit)
    if LZ is not None and re.search(motif, LZ_REL) and LZ_REL not in res:
        res = sorted(res + [LZ_REL])
    return res


def brut(page):
    return PAGES[page] if page in PAGES else _brut(page)


c.lister, c.lire_fichiers, c.blobs, c.lire_texte_depot, c.lister_depot, outils_v.brut = (lister, lire_fichiers, blobs,
                                                                                         lire_texte_depot, lister_depot, brut)

GARDES = ['pages-suivies.json', 'pages-suivies.md', 'registre.json', 'conflits.md', 'cache/vues.json.gz']
garde = tempfile.mkdtemp(dir=PC + 'tmp/')
for f in GARDES:
    if os.path.exists(CTRL + f):
        shutil.copy2(CTRL + f, os.path.join(garde, f.replace('/', '__')))
os.makedirs(SORTIE, exist_ok=True)
argv0 = list(sys.argv)
tout = runpy.run_path(CTRL + 'tout.py', run_name='tout_simule')
sortes = [x[0] if isinstance(x, (list, tuple)) else x for x in tout['CONTROLES']]
try:
    for script in ['pages.py', 'registre.py']:
        sys.argv = [CTRL + script, '--commit', COMMIT]
        try:
            runpy.run_path(CTRL + script, run_name='__main__')
        except SystemExit as e:
            if e.code not in (0, None):
                print('ÉCHEC', script, e.code)
        print('fait :', script, flush=True)
    shutil.copy2(CTRL + 'pages-suivies.json', SORTIE + 'pages-suivies.json')
    shutil.copy2(CTRL + 'conflits.md', SORTIE + 'conflits.md')
    for s in sortes:
        sys.argv = [CTRL + 'c-%s.py' % s, '--commit', COMMIT, '--sortie', SORTIE + '%s.json' % s]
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
    sys.argv = argv0


def nombre(d, s):
    f = d + s + '.json'
    if not os.path.exists(f):
        return None
    j = json.load(open(f, encoding='utf-8'))
    return j.get('nombre') if isinstance(j, dict) else len(j)


lignes = ['', 'sorte            porte-P  sans-passe  simulation   (MONTÉ : plus haut que sans la passe)']
monte = []
for s in sortes:
    a, t, b = nombre(REF, s), nombre(TEMOIN, s), nombre(SORTIE, s)
    # référence : le témoin sans la passe (même commit, mêmes contrôles) ; porte-P (dossier de travail du 15/12/2026) à défaut
    r = t if t is not None else a
    m = r is not None and b is not None and b > r
    if m:
        monte.append(s)
    lignes.append('%-15s %7s %11s %11s%s' % (s, a, t, b, '   MONTÉ' if m else ''))
ps = json.load(open(SORTIE + 'pages-suivies.json', encoding='utf-8'))
suivies = {x['page'] for x in ps['suivies']}
ec = {x['page']: x for x in ps['ecartees']}
lignes.append('pages %s ; suivies %s ; écartées %s' % (ps['nombre_pages'], ps['nombre_suivies'], ps['ecartees_par_raison']))
if not SANS:
    lignes.append('pages à part de la passe C : %d ; origines encore suivies %d ; pages à part suivies %d ; écartées %s' % (
        len(L['a_part']), sum(1 for x in L['a_part'] if x['origine'] in suivies),
        sum(1 for x in L['a_part'] if x['page'] in suivies),
        sorted({(ec.get(x['page']) or {}).get('raison', '—') for x in L['a_part'] if x['page'] not in suivies})))
    lignes.append('écrans gardés sans page à part : %d ; suivis %d ; leur page à part calculée %d' % (
        len(L['sans_page_a_part']), sum(1 for x in L['sans_page_a_part'] if x['origine'] in suivies),
        sum(1 for x in L['sans_page_a_part'] if x['page_a_part_non_creee'] in PAGES)))
    # suivi comparé au témoin sans la passe, au même commit (à défaut, pages-suivies.json de la copie des contrôles, au commit de
    # la liste)
    av = json.load(open(TEMOIN + 'pages-suivies.json' if os.path.exists(TEMOIN + 'pages-suivies.json') else CTRL + 'pages-suivies.json',
                        encoding='utf-8'))
    avs = {x['page'] for x in av['suivies']}
    ave = {x['page']: x['raison'] for x in av['ecartees']}
    nes = {x['page']: x['raison'] for x in ps['ecartees']}
    chg = sorted(p for p in set(avs) | suivies if (p in avs) != (p in suivies))
    chg += sorted(p for p in set(ave) & set(nes) if ave[p] != nes[p])
    lignes.append('pages dont le suivi change par rapport au témoin sans la passe : %d %s' % (len(chg), chg))
conf = open(SORTIE + 'conflits.md', encoding='utf-8').read()
lignes.append('conflits ouverts %d' % sum(1 for l in conf.splitlines() if l.startswith('## ')))
lignes.append('sortes montées : %s' % (monte or 'aucune'))
print('\n'.join(lignes))
with open(SORTIE + 'comparaison.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(lignes) + '\n')
