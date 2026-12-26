import re, os, html as H
R = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
W = R + 'etude-w20/'
T = W + 'travail/W24p/'
AVANT = T + 'avant/'
SUFFIXES = ['-clair-1280.webp', '-sombre-1280.webp', '-clair-390.webp', '-sombre-390.webp']
# (chemin sous EC, sorte, source si copie)
PAGES = [
 ('images-module-16/R16.7-journal-des-dossiers-proprietaire.html', 'principale', None),
 ('images-module-16/R16.7-journal-des-dossiers-membre.html', 'principale', None),
 ('images-module-26b/F26.22-R16.7-journal-des-dossiers-membre.html', 'copie', 'images-module-16/R16.7-journal-des-dossiers-membre.html'),
 ('images-module-16/R16.7-journal-des-dossiers-periode-vide.html', 'principale', None),
 ('images-module-16/N16.1-journal-dossiers-vu-ib-ines-b.html', 'principale', None),
 ('images-module-16/N16.3-journal-dossiers-vu-sv-sarah-v.html', 'principale', None),
 ('images-module-13/R13.3-nouveau-dossier.html', 'fenetre', None),
 ('images-module-1d/images-module-13-R13.3-nouveau-dossier.html', 'copie', 'images-module-13/R13.3-nouveau-dossier.html'),
]
L_PAGE = '<li><b>Corrigé le 21/12/2026</b> · disposition de l’écran du modèle reprise (maquette unique), avec tout ce que l’écran modernisé y avait ajouté et ce que les règles y changent (nouveau-piliqi.md l. 19).</li>'
def rd(p): return open(p, encoding='utf-8').read()
def wr(p, s): open(p, 'w', encoding='utf-8').write(s)
def sub(s, old, new, n=1):
    c = s.count(old)
    assert c == n, 'attendu %d, trouvé %d : %r' % (n, c, old[:100])
    return s.replace(old, new)
def ajoute_ligne(s):
    k = '<ul class="annotation__liste">'
    assert s.count(k) == 1
    return s.replace(k, k + L_PAGE)
