"""Passe C du plan V : mesure des alertes « contraste » dans Chromium (outils/mesure.js, calcul de dessin-26b/outils/cap.js), à
1 280 et 390 px, en clair et en sombre, sur des copies des pages écrites hors de la maquette (jamais dans EC ; aucune image).

Une page se donne par son texte (lu dans un commit de la maquette par « git cat-file », dans le dossier de travail, ou calculé en
mémoire) ; les pages s'écrivent par lots de LOT dans etude-v/passe-c/tmp/, au même chemin que dans EC (les fichiers qu'une page
lit par un chemin relatif — images, feuilles — y sont des liens vers EC, lus seulement), se mesurent par PROCS processus node, puis
le lot est effacé.

Usage (module) : mesurer({nom: texte}, sortie=None, avant=None) → {nom: {variante: [alertes], '<variante>:diff': {...},
                 'fenetre': {...}}} ; mesurer_par(noms, fournir) : même chose, pages calculées lot par lot
Usage (ligne de commande) :
  python3 -I mesurer.py base [--commit 9d3c173b]      mesure les pages suivies, leurs copies identiques, les galeries et le site
                                                     public du commit (pages suivies : passe-c/controles/pages-suivies.json,
                                                     refait par pages.py --commit) → passe-c/mesure/mesure-<commit>.json
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor

R = '/tmp/claude-0/s/776445562285/scratchpad/'
DEPOT = R + 'maquette'
PREF = 'maquette-et-cahier/en-cours/'
EC = DEPOT + '/' + PREF
PC = R + 'etude-v/passe-c/'
JS = PC + 'outils/mesure.js'
TMP = PC + 'tmp/'
LOT = int(os.environ.get('LOT', '160'))
PROCS = int(os.environ.get('PROCS', '3'))
VARIANTES = json.load(open(R + 'dessin-26b/variantes.json', encoding='utf-8'))
QUATRE = ['clair-1280', 'clair-390', 'sombre-1280', 'sombre-390']
IMPRESSION = {'images-module-26/N26.6-impression-liste-des-factures.html', 'images-module-26/N26.6-impression-fiche-d-une-facture.html'}
NODE_PATH = subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip()


def variantes(rel):
    """Variantes capturées par cap.js (dessin-26b/variantes.json ; deux pour les pages d'impression N26.6, QM104 a)."""
    if rel in IMPRESSION:
        return ['clair-1280', 'sombre-1280']
    return VARIANTES.get(rel.split('/')[-1][:-5], QUATRE)


class Git:
    """Pages d'un commit, lues par un seul « git cat-file --batch »."""

    def __init__(self, commit):
        self.commit = commit
        self.p = subprocess.Popen(['git', '-C', DEPOT, 'cat-file', '--batch'], stdin=subprocess.PIPE, stdout=subprocess.PIPE)

    def __call__(self, rel):
        self.p.stdin.write(('%s:%s%s\n' % (self.commit, PREF, rel)).encode())
        self.p.stdin.flush()
        tete = self.p.stdout.readline().decode().split()
        if len(tete) < 3 or tete[1] == 'missing':
            return None
        data = self.p.stdout.read(int(tete[2]))
        self.p.stdout.read(1)
        return data.decode('utf-8')


RESSOURCE = re.compile(r'(?:src|href)="([^"#:?]+\.(?:webp|png|jpg|jpeg|svg|gif|css|js|woff2?))"')


def lier_ressources(rel, txt, racine):
    """Lien, dans la copie, vers chaque fichier de EC que la page lit par un chemin relatif (lecture seule)."""
    for m in RESSOURCE.findall(txt):
        src = os.path.normpath(os.path.join(os.path.dirname(EC + rel), m))
        if not src.startswith(os.path.normpath(EC)) or not os.path.isfile(src):
            continue
        dst = os.path.join(racine, os.path.relpath(src, EC))
        if not os.path.lexists(dst):
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            os.symlink(src, dst)


def _node(liste, sortie):
    r = subprocess.run(['node', JS, liste, sortie], capture_output=True, text=True, env=dict(os.environ, NODE_PATH=NODE_PATH))
    if r.returncode != 0:
        raise RuntimeError('mesure.js : ' + (r.stderr or r.stdout)[-600:])
    return json.load(open(sortie, encoding='utf-8'))


def mesurer(textes, sortie=None, journal=True, avant=None):
    """{nom: texte} (nom = chemin relatif à EC) → {nom: mesures}. Écrit seulement dans passe-c/tmp/, effacé après. avant : {nom:
    (chemin d'avant, texte d'avant)} pour mesurer aussi ce qui change à l'écran (« <variante>:diff »)."""
    avant = avant or {}
    return mesurer_par(sorted(textes), lambda rel: (textes[rel],) + tuple(avant.get(rel) or (None, None)), sortie, journal)


def mesurer_par(noms, fournir, sortie=None, journal=True):
    """Comme mesurer(), mais chaque page se calcule au moment de son lot : fournir(nom) → (texte, chemin d'avant ou None, texte
    d'avant ou None) ; texte None : page sautée."""
    os.makedirs(TMP, exist_ok=True)
    noms = list(noms)
    res = {}
    t0 = time.time()
    for i in range(0, len(noms), LOT):
        lot = noms[i:i + LOT]
        d = tempfile.mkdtemp(dir=TMP) + '/'
        try:
            items = []
            for rel in lot:
                texte, rel_av, texte_av = fournir(rel)
                if texte is None:
                    continue
                f = d + 'p/' + rel
                os.makedirs(os.path.dirname(f), exist_ok=True)
                with open(f, 'w', encoding='utf-8') as h:
                    h.write(texte)
                lier_ressources(rel, texte, d + 'p/')
                fa = None
                if texte_av is not None:
                    fa = d + 'a/' + rel_av
                    os.makedirs(os.path.dirname(fa), exist_ok=True)
                    with open(fa, 'w', encoding='utf-8') as h:
                        h.write(texte_av)
                    lier_ressources(rel_av, texte_av, d + 'a/')
                items.append([rel, f, variantes(rel), fa])
            parts = [items[k::PROCS] for k in range(PROCS)]
            jobs = []
            for k, part in enumerate(parts):
                if not part:
                    continue
                lf, sf = d + 'liste-%d.json' % k, d + 'sortie-%d.json' % k
                json.dump(part, open(lf, 'w', encoding='utf-8'))
                jobs.append((lf, sf))
            if jobs:
                with ThreadPoolExecutor(len(jobs)) as ex:
                    for r in ex.map(lambda j: _node(*j), jobs):
                        res.update(r)
        finally:
            shutil.rmtree(d, ignore_errors=True)
        if journal:
            print('  mesuré %d / %d pages (%.0f s)' % (len(res), len(noms), time.time() - t0), flush=True)
    if sortie:
        with open(sortie, 'w', encoding='utf-8') as f:
            json.dump(res, f, ensure_ascii=False)
    return res


def pages_a_mesurer(ps):
    """Pages suivies (hors galeries), copies identiques, galeries et pages du site public, chacune avec son groupe."""
    out = {}
    for x in ps['suivies']:
        out[x['page']] = 'galerie' if x['page'].endswith('/index.html') else 'suivie'
    for x in ps['ecartees']:
        if x['raison'] == 'copie identique':
            out[x['page']] = 'copie'
        elif x['raison'] == 'pas un écran' and x['page'].endswith('index.html'):
            out[x['page']] = 'galerie'
    return out


def main():
    if len(sys.argv) < 2 or sys.argv[1] != 'base':
        raise SystemExit(__doc__)
    commit = '9d3c173b'
    for i, a in enumerate(sys.argv):
        if a == '--commit' and i + 1 < len(sys.argv):
            commit = sys.argv[i + 1]
    ps = json.load(open(PC + 'controles/pages-suivies.json', encoding='utf-8'))
    if not commit.startswith(ps['commit'][:8]) and not ps['commit'].startswith(commit[:8]):
        raise SystemExit('pages-suivies.json de la copie des contrôles est celui de %s, pas de %s : relancer pages.py --commit' % (
            ps['commit'], commit))
    groupes = pages_a_mesurer(ps)
    sp = subprocess.run(['git', '-C', DEPOT, 'ls-tree', '-r', '--name-only', commit, PREF + 'site-public/'],
                        capture_output=True, text=True, check=True).stdout.split()
    for f in sp:
        if f.endswith('.html'):
            groupes[f[len(PREF):]] = 'site-public'
    g = Git(commit)
    textes = {}
    for rel in sorted(groupes):
        t = g(rel)
        if t is not None:
            textes[rel] = t
    os.makedirs(PC + 'mesure', exist_ok=True)
    seulement = os.environ.get('SEULEMENT')
    if seulement:
        textes = {k: v for k, v in textes.items() if re.search(seulement, k)}
    print('pages à mesurer : %d' % len(textes), flush=True)
    res = mesurer(textes)
    out = {'commit': commit, 'groupes': {k: groupes[k] for k in textes}, 'mesures': res}
    with open(PC + 'mesure/mesure-%s.json' % commit, 'w', encoding='utf-8') as f:
        json.dump(out, f, ensure_ascii=False)
    print('écrit : mesure/mesure-%s.json' % commit)


if __name__ == '__main__':
    main()
