import re, os, sys, json, glob, html, filecmp
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24k')
from bs4 import BeautifulSoup
from PIL import Image
from pages import *
from marques import sans_marques

AV = W + 'travail/W24k/avant/'
pb = []
def pbm(n, msg): pb.append(f'page {n} : {msg}')

def lire(p): return open(p, encoding='utf-8').read()

def sans_bande(s):
    a = s.index('<aside'); b = s.index('</aside>', a) + len('</aside>')
    return s[:a] + s[b:], s[a:b]

def sans_style_w24k(s): return re.sub(r'<style id="w24k">.*?</style>', '', s, flags=re.S)

def retirer_vue(s):
    """Retire les régions que le lot redessine : carte « Vos dossiers », liste des étapes, carte « Vérification du cabinet »."""
    i = s.index('Vos dossiers</h2>'); a = s.rfind('<section class="carte">', 0, i); b = s.index('</section>', i) + 10
    s = s[:a] + '§DOSSIERS§' + s[b:]
    if '<ol class="verif-parcours"' in s:
        a = s.index('<ol class="verif-parcours"'); b = s.index('</ol>', a) + 5
        s = s[:a] + '§ETAPES§' + s[b:]
    elif '<ol class="etapes13"' in s:
        a = s.index('<ol class="etapes13"'); b = s.index('</ol>', a) + 5
        s = s[:a] + '§ETAPES§' + s[b:]
    s = re.sub(r'<section class="carte verif13">.*?</section>', '', s, flags=re.S)
    return s

OUTLINE = re.compile(r'<span style="outline:2px dashed #b45309;outline-offset:2px;border-radius:3px">\s*(.*?)</span>', re.S)

def texte(s):
    s, _ = sans_bande(s)
    s = re.sub(r'<(style|script)\b.*?</\1>', '', s, flags=re.S)
    t = BeautifulSoup(s, 'html.parser').get_text(' ')
    return re.sub(r'[\s\u00a0\u202f]+', ' ', t)

NB = re.compile(r'\d{1,3}(?: \d{3})+(?:,\d+)?|\d+(?:[,./:]\d+)*')
def nombres(t): return set(NB.findall(t))

CIT = re.compile(r'([A-Za-z0-9_.\-/]+\.(?:md|js)) l\. (\d+)')

def liens_attendus(chemin):
    out = set()
    stem = os.path.basename(chemin)[:-5]
    for f in glob.glob(W + 'lots/*liens*.json'):
        try: d = json.load(open(f, encoding='utf-8'))
        except Exception: continue
        items = d if isinstance(d, list) else d.get('liens', [])
        for it in items if isinstance(items, list) else []:
            if isinstance(it, dict) and str(it.get('page', '')).replace('.html', '').split('/')[-1] == stem and it.get('libelle'):
                out.add(it['libelle'])
    for f in glob.glob(W + 'lots/W*.json'):
        if 'liens' in f: continue
        try: d = json.load(open(f, encoding='utf-8'))
        except Exception: continue
        for e in d.get('ecrans', []):
            dp = e.get('depart', {})
            if dp.get('chemin') == chemin and dp.get('libelle'): out.add(dp['libelle'])
    return out

def verifier_page(n, chemin, sorte, src):
    nouv = lire(EC + chemin)
    if not nouv.rstrip().endswith('</html>'): pbm(n, 'ne finit pas par </html>')
    if sorte == 'copie':
        if not filecmp.cmp(EC + chemin, EC + dict((a, b) for a, b, c, d in LISTE)[src], shallow=False):
            pbm(n, f'pas identique à sa source (page {src})')
    else:
        av = lire(AV + chemin)
        t1 = re.search(r'<title>(.*?)</title>', av, re.S).group(1); t2 = re.search(r'<title>(.*?)</title>', nouv, re.S).group(1)
        if t1 != t2: pbm(n, 'titre changé')
        corps_av, bande_av = sans_bande(sans_marques(av)); corps_n, bande_n = sans_bande(nouv)
        corps_n = sans_style_w24k(corps_n)
        if retirer_vue(corps_av) != retirer_vue(corps_n): pbm(n, 'le HTML hors des régions redessinées a changé')
        lis_av = re.findall(r'<li>(.*?)</li>', bande_av, re.S); lis_n = re.findall(r'<li>(.*?)</li>', bande_n, re.S)
        if not lis_n or not lis_n[0].startswith('<b>Corrigé le 21/12/2026</b>'): pbm(n, 'premier <li> de la bande')
        if len(lis_n) != len(lis_av) + 1: pbm(n, f'bande : {len(lis_n)} lignes pour {len(lis_av)} avant')
        c_av = set(CIT.findall(' '.join(lis_av))); c_n = set(CIT.findall(' '.join(lis_n[1:])))
        for c in sorted(c_av - c_n): pbm(n, f'règle citée avant et disparue de la bande : {c[0]} l. {c[1]}')
        ta, tn = texte(av), texte(nouv)
        for x in sorted(nombres(ta) - nombres(tn)): pbm(n, f'nombre disparu : {x}')
        if re.search(r'magasin', corps_n, re.I) and not re.search(r'magasin', corps_av, re.I): pbm(n, 'mot « magasin » à l’écran')
        vis_n = re.sub(r'<style\b.*?</style>', '', corps_n, flags=re.S)
        for pat in ['dashed', 'data-etiquette', r'class="(?:[^"]*\s)?ajout(?:\s[^"]*)?"', r'class="(?:[^"]*\s)?correction(?:\s[^"]*)?"']:
            if re.search(pat, vis_n): pbm(n, f'marque de travail à l’écran : {pat}')
        for lib in sorted(liens_attendus(chemin)):
            if f'>{lib}<' not in nouv and html.escape(lib) not in nouv and html.escape(lib, quote=False) not in nouv and lib not in nouv:
                pbm(n, f'libellé de lien perdu : {lib}')
    # images
    pm = os.path.getmtime(EC + chemin)
    for im in images(chemin):
        if not os.path.exists(EC + im): pbm(n, 'image absente ' + im); continue
        if os.path.getmtime(EC + im) < pm: pbm(n, 'image plus ancienne que la page : ' + im)
        try: Image.open(EC + im).load()
        except Exception as e: pbm(n, f'image illisible {im} : {e}')

for n, ch, so, src in LISTE: verifier_page(n, ch, so, src)
for l in pb: print(l)
print(f'{len(pb)} problème' + ('s' if len(pb) > 1 else ''))
