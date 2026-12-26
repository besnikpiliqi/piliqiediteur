import re, os, subprocess, sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24n')
from bs4 import BeautifulSoup
from PIL import Image
from elements import trouver
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
GIT = '/tmp/claude-0/s/776445562285/scratchpad/maquette'
D = 'images-module-03/'
E = D + 'E3.5-menu-du-cabinet-version-des-regles'
R = D + 'R3.5-menu-du-cabinet-version-des-regles'
BASE = EC + 'images-module-13/R13.1-accueil-proprietaire.html'
NB = re.compile(r'\d{1,3}(?: \d{3})+(?:,\d+)?|\d+(?:[,./:]\d+)*')
CIT = re.compile(r'([A-Za-z0-9_.\-/]+\.(?:md|js)) l\. (\d+)')

def lire(p): return open(p, encoding='utf-8').read()
def sans_bande(s):
    a = s.index('<aside'); b = s.index('</aside>', a) + len('</aside>'); return s[:a] + s[b:], s[a:b]
def texte(s):
    s, _ = sans_bande(s)
    s = re.sub(r'<(style|script)\b.*?</\1>', '', s, flags=re.S)
    return re.sub(r'[\s\u00a0\u202f]+', ' ', BeautifulSoup(s, 'html.parser').get_text(' '))
def nav(s):
    a, b = trouver(s, 'nav', lambda at: at.get('id') == 'side'); return s[a:b]

def verifier():
    pb = []
    def p(m): pb.append('R3.5 : ' + m)
    # E3.5 inchangée, page et quatre images (comparées à HEAD)
    for suf in ['.html', '-clair-1280.webp', '-sombre-1280.webp', '-clair-390.webp', '-sombre-390.webp']:
        chemin = 'maquette-et-cahier/en-cours/' + E + suf
        try: head = subprocess.check_output(['git', '-C', GIT, 'show', 'HEAD:' + chemin])
        except Exception as ex: p(f'git show HEAD:{chemin} impossible : {ex}'); continue
        if open(EC + E + suf, 'rb').read() != head: p('E3.5 changée : ' + E + suf)
    e = lire(EC + E + '.html'); r = lire(EC + R + '.html'); base = lire(BASE)
    if not r.rstrip().endswith('</html>'): p('ne finit pas par </html>')
    if re.search(r'<title>(.*?)</title>', e, re.S).group(1) != re.search(r'<title>(.*?)</title>', r, re.S).group(1): p('titre différent de E3.5')
    if nav(e) != nav(r): p('menu différent de celui de E3.5')
    # bande
    lis_e = re.findall(r'<li>(.*?)</li>', sans_bande(e)[1], re.S); lis_r = re.findall(r'<li>(.*?)</li>', sans_bande(r)[1], re.S)
    if not lis_r or not lis_r[0].startswith('<b>Corrigé le 21/12/2026</b> · correction de E3.5 : le fond montre l’accueil d’aujourd’hui ; E3.5 reste l’écran d’origine'): p('premier <li> de la bande')
    if lis_r[1:] != lis_e: p('les lignes de la bande de E3.5 ne sont pas reprises telles quelles')
    for c in sorted(set(CIT.findall(' '.join(lis_e))) - set(CIT.findall(' '.join(lis_r[1:])))): p(f'règle disparue {c}')
    # fond sans « Bonjour » ni « Déconnexion », sans marque de travail
    corps, _ = sans_bande(r)
    vis = re.sub(r'<style\b.*?</style>', '', corps, flags=re.S)
    txt = BeautifulSoup(vis, 'html.parser').get_text(' ')
    for mot in ['Bonjour', 'Déconnexion', 'Ma démonstration', 'Vos priorités']:
        if mot in txt: p(f'« {mot} » à l’écran')
    for pat in ['dashed', 'data-etiquette', r'class="(?:[^"]*\s)?ajout(?:\s[^"]*)?"', r'class="(?:[^"]*\s)?correction(?:\s[^"]*)?"', 'p24-ligne-aj', 'outline:']:
        if re.search(pat, vis): p(f'marque de travail : {pat}')
    if re.search(r'magasin', vis, re.I): p('mot « magasin »')
    # le fond est celui de R13.1 (main identique) et ses nombres sont présents
    ma, mb = trouver(base, 'main', lambda at: at.get('id') == 'main'); ra, rb = trouver(r, 'main', lambda at: at.get('id') == 'main')
    if base[ma:mb] != r[ra:rb]: p('le fond n’est pas celui de R13.1-accueil-proprietaire')
    for x in sorted(set(NB.findall(texte(base))) - set(NB.findall(texte(r)))): p(f'nombre de R13.1 absent : {x}')
    soup = BeautifulSoup(r[ra:rb], 'html.parser')
    if not soup.select_one('table.dos13'): p('tableau des dossiers absent')
    # images et galerie
    pm = os.path.getmtime(EC + R + '.html')
    for v in ['clair-1280', 'sombre-1280', 'clair-390', 'sombre-390']:
        im = EC + f'{R}-{v}.webp'
        if not os.path.exists(im): p('image absente ' + v); continue
        if os.path.getmtime(im) < pm: p('image plus ancienne que la page : ' + v)
        try: Image.open(im).load()
        except Exception as ex: p(f'image illisible {v} : {ex}')
    idx = lire(EC + D + 'index.html')
    i = idx.index('id="E3.5-menu-du-cabinet-version-des-regles"'); j = idx.index('id="R3.5-menu-du-cabinet-version-des-regles"')
    if not (i < j < idx.index('id="sec-E3.6"')): p('galerie : section mal placée')
    if idx.count('R3.5-menu-du-cabinet-version-des-regles') != 6 + 1 + 0 and idx.count('R3.5-menu-du-cabinet-version-des-regles.html') != 1: p('galerie : lien « Ouvrir la page » absent')
    return pb
