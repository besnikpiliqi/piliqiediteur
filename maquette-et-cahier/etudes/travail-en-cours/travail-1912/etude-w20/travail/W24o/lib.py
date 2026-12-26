import re, os, html as H
R = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
W = R + 'etude-w20/'
T = W + 'travail/W24o/'
ASIDE = re.compile(r'<aside[^>]*class="annotation".*?</aside>', re.S)
TH = '\u202f'
# (dossier, page, sorte, source si copie)
PAGES = [
 ('images-module-13', 'R13.4-equipes-des-dossiers', 'principale', None),
 ('images-module-26b', 'F26.22-R13.4-equipes-des-dossiers', 'copie', 'images-module-13/R13.4-equipes-des-dossiers'),
 ('images-module-13', 'N13.2-equipe-du-dossier', 'fond', None),
 ('images-module-13', 'N13.2-equipe-du-dossier-deja-un-signataire', 'fond', None),
 ('images-module-13', 'N13.2-equipe-du-dossier-qualite-perdue', 'fond', None),
 ('images-module-26b', 'F26.22-N13.2-equipe-du-dossier', 'copie', 'images-module-13/N13.2-equipe-du-dossier'),
 ('images-module-14', 'R14.4-telecharger-les-documents', 'principale', None),
 ('images-module-14', 'R14.4-clients-du-membre', 'principale', None),
 ('images-module-26b', 'F26.22-R14.4-clients-du-membre', 'copie', 'images-module-14/R14.4-clients-du-membre'),
 ('images-module-14', 'R14.4-aucun-dossier', 'principale', None),
 ('images-module-14', 'R14.4-telechargement-pret-et-expire', 'principale', None),
]
def rd(p): return open(p, encoding='utf-8').read()
def wr(p, s): open(p, 'w', encoding='utf-8').write(s)
def sub(s, old, new, n=1):
    c = s.count(old)
    assert c == n, 'attendu %d, trouvé %d : %r' % (n, c, old[:100])
    return s.replace(old, new)
