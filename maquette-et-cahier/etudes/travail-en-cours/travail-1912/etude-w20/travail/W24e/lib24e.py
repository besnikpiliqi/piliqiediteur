import re, os, shutil, html as H, sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24d')
from lib24 import sub, court, ASIDE, TH
R = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
T = R + 'etude-w20/travail/W24e/'
def lire(dos, nom, avant=True):
    p = (T + 'avant/' if avant else EC) + dos + '/' + nom + '.html'
    return open(p, encoding='utf-8').read()
def fin_tete(s):
    i = s.index('<p class="roles-ici13">')
    return s.index('</p>', i) + 4
