# Lot W24m : le fond des fenêtres et des menus sur l'accueil du cabinet reprend le tableau à colonnes du modèle 209.
import re, sys, os
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24m')
import refaire as R
from marques import sans_marques
from pages import *

AV = W + 'travail/W24m/avant/'
LI_FOND = ('<li><b>Corrigé le 21/12/2026</b> · le fond suit la disposition de l’écran du modèle, comme la page R13.1-accueil-proprietaire '
           'refaite en W24k ; la fenêtre, le menu ou le bandeau ouvert dessus ne change pas (nouveau-piliqi.md l. 19).</li>')

# seul le CSS du tableau de la liste des dossiers (le reste du style de W24k sert aux étapes et à la vérification, absentes ici)
CSS = R.CSS
a = CSS.index('.etapes13{')
CSS = CSS[:a] + '</style>'
CSS = CSS.replace('<style id="w24k">', '<style id="w24m">')

def faire(n, chemin, maxh=None):
    s = open(AV + chemin, encoding='utf-8').read()
    a, b = R.section_dossiers(s)
    sec = s[a:b]
    rows = R.lignes(sec)
    tete = sec[:sec.index('<div class="tab13"')]
    s = s[:a] + tete + R.table_complete(rows) + '</section>' + s[b:]
    s = sans_marques(s)
    assert '<style id="w24m">' not in s
    css = CSS
    if maxh: css = css.replace('</style>', '@media (max-width:640px){main.main{max-height:%dpx}}</style>' % maxh)
    s = s.replace('</head>', css + '</head>', 1)
    s = R.maj_bande(s, LI_FOND, R.BANDE_COMMUNE)
    return s

if __name__ == '__main__':
    quoi = [int(x) for x in sys.argv[1:]] or [n for n, c, so, src in LISTE if so == 'fond']
    for n, ch, so, src in LISTE:
        if n in quoi and so == 'fond':
            out = faire(n, ch)
            open(EC + ch, 'w', encoding='utf-8').write(out)
            print('écrit', n, ch, len(out))
