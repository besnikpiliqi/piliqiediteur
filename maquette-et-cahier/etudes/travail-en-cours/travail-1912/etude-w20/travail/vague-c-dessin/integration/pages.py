"""python3 -I pages.py nn [motif] : pages de la partie (nom, compte, titre)."""
import sys, re
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/vague-c-dessin/integration')
from commun_v24 import *
for nn in sys.argv[1].split(','):
    for p in lire(MOT+'parties/%s/inventaire.json'%nn)['pages']:
        if len(sys.argv)<3 or re.search(sys.argv[2], p['page']+' '+p['titre'], re.I):
            print(nn, p['page'], '|', p['compte'][:3], '|', p['titre'][:80])
