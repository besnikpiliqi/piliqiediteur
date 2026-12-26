import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fiche import refait_page
from liste import *

L_PAGE = '<li><b>Corrigé le 21/12/2026</b> · disposition de l’écran du modèle reprise (maquette unique), avec tout ce que l’écran modernisé y avait ajouté et ce que les règles y changent (nouveau-piliqi.md l. 19).</li>'
FOND = {
 'paul': 'R16.2-fiche-chef-de-mission (Paul R.)',
 'ines': 'R16.2-fiche-collaboratrice (Inès B.)',
}
def l_fond(who):
    return ('<li><b>Corrigé le 21/12/2026</b> · le fond suit la disposition de l’écran du modèle, comme la page %s refaite dans ce lot ; '
            'la fenêtre, le menu ou le bandeau ouvert dessus ne change pas (nouveau-piliqi.md l. 19).</li>' % FOND[who])

SWAPS = [
 ('Carte « Équipe du dossier » :', 'Carte « Mission et équipe » (équipe du dossier) :'),
 ('le reste de l’écran est gardé tel quel.', 'le reste de l’écran est gardé : même contenu, à la disposition de l’écran du modèle.'),
]

def edite_bande(s, li):
    a0 = s.index('<aside'); a1 = s.index('</aside>')
    band = s[a0:a1]
    i = band.index('<li>')
    band = band[:i] + li + band[i:]
    for old, new in SWAPS:
        if old in band:
            assert band.count(old) == 1
            band = band.replace(old, new)
    return s[:a0] + band + s[a1:]

def construit(p, kind, who):
    s = open(AVANT + p, encoding='utf-8').read()
    t = refait_page(s)
    t = edite_bande(t, l_fond(who) if kind == 'fond' else L_PAGE)
    return t

if __name__ == '__main__':
    cibles = sys.argv[1:]
    for p, k, w in LISTE:
        if k == 'copie':
            continue
        if cibles and p not in cibles and os.path.basename(p)[:-5] not in cibles:
            continue
        t = construit(p, k, w)
        open(EC + p, 'w', encoding='utf-8').write(t)
        print('écrit', p, len(t))
