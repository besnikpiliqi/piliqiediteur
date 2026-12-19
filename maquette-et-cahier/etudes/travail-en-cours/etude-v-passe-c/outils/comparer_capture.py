"""Passe C : capture neuve d'une page, faite hors de la maquette (dessin-26b/outils/cap.js, la capture des lots : mêmes variantes,
même rendu ; PNG sans perte), comparée au pixel à l'image de la maquette (WebP sans perte de cap-lot.sh, décodée).

Usage : python3 -I outils/comparer_capture.py [--source maquette|base|apres] [--base <commit>] [--sortie <fichier.json>] <page> …
  --source maquette : la page telle qu'elle est dans la maquette (par défaut ; porte de la recapture, après la passe)
  --source base     : la page du commit de base (--base, c88b3302 par défaut)
  --source apres    : la page que palette_c.py calcule depuis le commit de base
Sortie : une ligne par page (« identique » ou ce qui diffère, variante par variante : taille, nombre de pixels qui diffèrent,
cadre des différences) ; JSON si --sortie ; code 0 si toutes les pages sont identiques au pixel, 1 sinon.
Rien n'est écrit dans la maquette : la page se pose dans passe-c/tmp/, effacé après.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile

from PIL import Image, ImageChops

PC = '/tmp/claude-0/s/776445562285/scratchpad/etude-v/passe-c/'
R = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
CAP = R + 'dessin-26b/outils/cap.js'
VARIANTES_JSON = R + 'dessin-26b/variantes.json'
sys.path.insert(0, PC)
sys.path.insert(0, PC + 'outils')


def option(nom, defaut):
    if nom in sys.argv:
        i = sys.argv.index(nom)
        v = sys.argv[i + 1]
        del sys.argv[i:i + 2]
        return v
    return defaut


def textes(pages, source, base_commit):
    """{page: texte} selon la source."""
    if source == 'maquette':
        return {p: open(EC + p, encoding='utf-8').read() for p in pages}
    import palette_c as C
    base = C.git(base_commit)
    if source == 'base':
        return {p: base(p) for p in pages}
    L, _ = C.option_lots_v(['--galeries-des-lots-v'], C.liste())
    ps_suiv = {x['page']: x for x in C.pages_suivies()['suivies']}
    a_ecrire, sig, _, _ = C.calculer(L, base, set(pages), ps_suiv)
    return {p: a_ecrire[p][0] for p in pages if p in a_ecrire}


def comparer(pages, source='maquette', base_commit='c88b3302'):
    """{page: {variante: None (identique) ou description}} ; une page sans capture : {'erreur': …}."""
    import mesurer
    tx = textes(pages, source, base_commit)
    d = tempfile.mkdtemp(dir=PC + 'tmp/') + '/'
    out = {}
    try:
        par_dossier = {}
        for p, t in tx.items():
            f = d + 'p/' + p
            os.makedirs(os.path.dirname(f), exist_ok=True)
            with open(f, 'w', encoding='utf-8') as h:
                h.write(t)
            mesurer.lier_ressources(p, t, d + 'p/')
            dos, nom = p[:-5].split('/', 1)
            par_dossier.setdefault(dos, []).append(nom)
        for dos, noms in sorted(par_dossier.items()):
            png = d + 'png/' + dos + '/'
            os.makedirs(png, exist_ok=True)
            r = subprocess.run(['node', CAP, d + 'p/' + dos, png] + noms, capture_output=True, text=True,
                               cwd=R + 'dessin-26b/outils',
                               env=dict(os.environ, NODE_PATH=mesurer.NODE_PATH, VARIANTES=VARIANTES_JSON))
            for nom in noms:
                p = dos + '/' + nom + '.html'
                res = {}
                for v in mesurer.variantes(p):
                    neuf, vieux = png + nom + '-' + v + '.png', EC + dos + '/' + nom + '-' + v + '.webp'
                    if not os.path.exists(neuf):
                        res[v] = 'capture neuve absente (cap.js : %s)' % (r.stderr or r.stdout)[-200:].strip()
                        continue
                    if not os.path.exists(vieux):
                        res[v] = 'image de la maquette absente'
                        continue
                    a = Image.open(neuf).convert('RGB')
                    b = Image.open(vieux).convert('RGB')
                    if a.size != b.size:
                        res[v] = 'taille %dx%d au lieu de %dx%d' % (a.size + b.size)
                        continue
                    diff = ImageChops.difference(a, b)
                    cadre = diff.getbbox()
                    if cadre is None:
                        res[v] = None
                    else:
                        n = sum(1 for px in diff.crop(cadre).getdata() if px != (0, 0, 0))
                        res[v] = '%d pixels diffèrent, cadre %s' % (n, list(cadre))
                out[p] = res
    finally:
        shutil.rmtree(d, ignore_errors=True)
    return out


def main():
    source = option('--source', 'maquette')
    base_commit = option('--base', 'c88b3302')
    sortie = option('--sortie', None)
    pages = sys.argv[1:]
    res = comparer(pages, source, base_commit)
    ok = True
    for p in pages:
        r = res.get(p)
        if r is None:
            print('%s : non calculée' % p)
            ok = False
            continue
        diff = {v: x for v, x in r.items() if x is not None}
        ok = ok and not diff
        print('%s : %s' % (p, 'identique au pixel' if not diff else ' ; '.join('%s %s' % kv for kv in sorted(diff.items()))))
    if sortie:
        with open(sortie, 'w', encoding='utf-8') as f:
            json.dump(res, f, ensure_ascii=False, indent=1)
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
