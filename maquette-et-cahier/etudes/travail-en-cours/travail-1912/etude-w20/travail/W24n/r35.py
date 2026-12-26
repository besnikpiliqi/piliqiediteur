# Page nouvelle R3.5 : le menu de E3.5 (octet pour octet), devant l'accueil refait en W24k (R13.1-accueil-proprietaire).
import sys, re
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24n')
from elements import trouver
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
E35 = EC + 'images-module-03/E3.5-menu-du-cabinet-version-des-regles.html'
BASE = EC + 'images-module-13/R13.1-accueil-proprietaire.html'
OUT = EC + 'images-module-03/R3.5-menu-du-cabinet-version-des-regles.html'

def nav(s):
    a, b = trouver(s, 'nav', lambda at: at.get('id') == 'side'); return a, b
def aside(s):
    a = s.index('<aside'); b = s.index('</aside>', a) + len('</aside>'); return a, b

PREMIER = ('<li><b>Corrigé le 21/12/2026</b> · correction de E3.5 : le fond montre l’accueil d’aujourd’hui ; E3.5 reste l’écran d’origine. '
           'Le menu de l’espace du cabinet, avec « Règles fiscales 2027.4 » en bas, est celui de E3.5, sans changement ; derrière lui, le fond est l’accueil du propriétaire tel que le montre la page R13.1-accueil-proprietaire refaite en W24k, '
           'sans « Bonjour Claire D. » ni « Déconnexion » hors du menu du compte (nouveau-piliqi.md l. 19 ; cabinets.md l. 40 ; ecrans.md l. 74 et l. 79). '
           'Les lignes suivantes sont celles de la bande de E3.5, avec leurs règles ; celles qui décrivent son ancien fond (étape « Créer vos collaborateurs », colonne « Statut », carte « Ma démonstration ») gardent leur règle, mais ne se voient plus sur cette page.</li>')

def construire():
    e = open(E35, encoding='utf-8').read()
    r = open(BASE, encoding='utf-8').read()
    # titre de E3.5
    t = re.search(r'<title>.*?</title>', e, re.S).group(0)
    r = re.sub(r'<title>.*?</title>', lambda m: t, r, count=1, flags=re.S)
    # menu de E3.5
    a, b = nav(e); ne = e[a:b]
    a2, b2 = nav(r)
    r = r[:a2] + ne + r[b2:]
    # bande : celle de E3.5, avec la ligne neuve en tête
    ea, eb = aside(e); ae = e[ea:eb]
    k = ae.index('<ul class="annotation__liste">') + len('<ul class="annotation__liste">')
    ae = ae[:k] + PREMIER + ae[k:]
    ra, rb = aside(r)
    r = r[:ra] + ae + r[rb:]
    return r

if __name__ == '__main__':
    out = construire()
    open(OUT, 'w', encoding='utf-8').write(out)
    print('écrit', OUT, len(out))
