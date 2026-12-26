"""Liste des écrans de la maquette : python3 -I outils/ecrans_presents.py
Lit l'index de chaque dossier (`images-module-*/index.html`), qui mène à chaque écran dans sa version en vigueur, et le site
public. Un écran dont une seconde version (« -v2 ») existe se lit dans cette seconde version.
Écrit donnees/ecrans-presents.tsv : dossier, nom, chemin (sous en-cours/)."""
import csv, glob, os, re, sys
R = '/tmp/claude-0/s/776445562285/scratchpad/'; M = R + 'maquette/maquette-et-cahier/en-cours/'; P = R + 'plan-parties/'
lignes = []
for ix in sorted(glob.glob(M + 'images-module-*/index.html')):
    d = os.path.basename(os.path.dirname(ix)); vus = set()
    for h in re.findall(r'href="([^"#]+\.html)"', open(ix, encoding='utf-8').read()):
        c = os.path.normpath(os.path.join(d, h))
        if c.endswith('index.html') or c in vus: continue
        vus.add(c); n = os.path.basename(c)[:-5]
        if c.startswith('images-module-1d/') and d != 'images-module-1d' and n.startswith(d + '-'): n = n[len(d) + 1:]
        lignes.append((d, n, c))
for f in sorted(glob.glob(M + 'site-public/*.html')):
    if not f.endswith('index.html'): lignes.append(('site-public', os.path.basename(f)[:-5], os.path.relpath(f, M)))
v2 = {n[:-3] for d, n, c in lignes if n.endswith('-v2')}
garde = [l for l in lignes if not (l[1] in v2 and l[0] in ('images-module-1', 'images-module-1b', 'images-module-2', 'images-module-2b', 'images-module-2c'))]
absents = [c for _, _, c in garde if not os.path.isfile(M + c)]
w = csv.writer(open(P + 'donnees/ecrans-presents.tsv', 'w', encoding='utf-8', newline=''), delimiter='\t', lineterminator='\n')
w.writerow(['dossier', 'nom', 'chemin']); w.writerows(garde)
print(len(lignes), 'écrans,', len(lignes) - len(garde), 'remplacés par une seconde version,', len(absents), 'absents', absents[:5])
