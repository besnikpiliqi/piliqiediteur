import re, os, sys, json, glob, html, filecmp
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24m')
from html.parser import HTMLParser
from bs4 import BeautifulSoup
from PIL import Image
from pages import *
from marques import sans_marques

AV = W + 'travail/W24m/avant/'
pb = []
def pbm(n, msg): pb.append(f'page {n} : {msg}')
def lire(p): return open(p, encoding='utf-8').read()

# élément conservé octet pour octet : fenêtre (div.voile), menu (nav.side) ou carte de la cloche (div.p26-pile)
def selecteur(chemin):
    nom = os.path.basename(chemin)
    if 'menu-du-cabinet' in nom: return ('nav', 'side')
    if 'carte-de-notification' in nom: return ('div', 'p26-pile')
    return ('div', 'voile')

class Trouve(HTMLParser):
    def __init__(self, s, tag, cls):
        super().__init__(convert_charrefs=False)
        self.s, self.tag, self.cls = s, tag, cls
        self.lignes = [0]
        for l in s.split('\n'): self.lignes.append(self.lignes[-1] + len(l) + 1)
        self.prof = 0; self.debut = None; self.fin = None
    def off(self):
        l, c = self.getpos(); return self.lignes[l - 1] + c
    def handle_starttag(self, tag, attrs):
        if self.fin is not None: return
        if self.debut is None:
            if tag == self.tag and self.cls in (dict(attrs).get('class') or '').split():
                self.debut = self.off(); self.prof = 1
        elif tag == self.tag: self.prof += 1
    def handle_endtag(self, tag):
        if self.fin is not None or self.debut is None: return
        if tag == self.tag:
            self.prof -= 1
            if self.prof == 0: self.fin = self.off() + len(f'</{tag}>')

def element(s, tag, cls):
    p = Trouve(s, tag, cls); p.feed(s)
    assert p.debut is not None and p.fin is not None, (tag, cls)
    return s[p.debut:p.fin]

def sans_bande(s):
    a = s.index('<aside'); b = s.index('</aside>', a) + len('</aside>')
    return s[:a] + s[b:], s[a:b]
def sans_style_w24m(s): return re.sub(r'<style id="w24m">.*?</style>', '', s, flags=re.S)

def retirer_vue(s):
    i = s.index('Vos dossiers</h2>'); a = s.rfind('<section class="carte">', 0, i); b = s.index('</section>', i) + 10
    return s[:a] + '§DOSSIERS§' + s[b:]

def texte(s):
    s, _ = sans_bande(s)
    s = re.sub(r'<(style|script)\b.*?</\1>', '', s, flags=re.S)
    t = BeautifulSoup(s, 'html.parser').get_text(' ')
    return re.sub(r'[\s\u00a0\u202f]+', ' ', t)
NB = re.compile(r'\d{1,3}(?: \d{3})+(?:,\d+)?|\d+(?:[,./:]\d+)*')
def nombres(t): return set(NB.findall(t))
CIT = re.compile(r'([A-Za-z0-9_.\-/]+\.(?:md|js)) l\. (\d+)')

def liens_attendus(chemin):
    out = set(); stem = os.path.basename(chemin)[:-5]
    for f in glob.glob(W + 'lots/*liens*.json'):
        try: d = json.load(open(f, encoding='utf-8'))
        except Exception: continue
        items = d if isinstance(d, list) else d.get('liens', [])
        for it in items if isinstance(items, list) else []:
            if isinstance(it, dict) and str(it.get('page', '')).replace('.html', '').split('/')[-1] == stem and it.get('libelle'): out.add(it['libelle'])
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
        if not filecmp.cmp(EC + chemin, EC + dict((a, b) for a, b, c, d in LISTE)[src], shallow=False): pbm(n, f'pas identique à sa source (page {src})')
        if not filecmp.cmp(EC + chemin, EC + chemin, shallow=False): pass
    else:
        av = lire(AV + chemin)
        t1 = re.search(r'<title>(.*?)</title>', av, re.S).group(1); t2 = re.search(r'<title>(.*?)</title>', nouv, re.S).group(1)
        if t1 != t2: pbm(n, 'titre changé')
        corps_av, bande_av = sans_bande(sans_marques(av)); corps_n, bande_n = sans_bande(nouv)
        corps_n = sans_style_w24m(corps_n)
        if retirer_vue(corps_av) != retirer_vue(corps_n): pbm(n, 'le HTML hors du tableau des dossiers a changé')
        tag, cls = selecteur(chemin)
        try:
            if element(sans_marques(av), tag, cls) != element(nouv, tag, cls): pbm(n, f'élément {tag}.{cls} (fenêtre, menu ou carte) changé')
        except AssertionError as e: pbm(n, f'élément introuvable : {e}')
        # l'élément conservé n'a changé que par ses marques de travail : sans marques, il est identique octet pour octet ; avec marques, il ne diffère que par elles
        lis_av = re.findall(r'<li>(.*?)</li>', bande_av, re.S); lis_n = re.findall(r'<li>(.*?)</li>', bande_n, re.S)
        if not lis_n or not lis_n[0].startswith('<b>Corrigé le 21/12/2026</b>'): pbm(n, 'premier <li> de la bande')
        if len(lis_n) != len(lis_av) + 1: pbm(n, f'bande : {len(lis_n)} lignes pour {len(lis_av)} avant')
        c_av = set(CIT.findall(' '.join(lis_av))); c_n = set(CIT.findall(' '.join(lis_n[1:])))
        for c in sorted(c_av - c_n): pbm(n, f'règle citée avant et disparue de la bande : {c[0]} l. {c[1]}')
        ta, tn = texte(av), texte(nouv)
        for x in sorted(nombres(ta) - nombres(tn)): pbm(n, f'nombre disparu : {x}')
        if re.search(r'magasin', corps_n, re.I) and not re.search(r'magasin', corps_av, re.I): pbm(n, 'mot « magasin » à l’écran')
        vis_n = re.sub(r'<style\b.*?</style>', '', corps_n, flags=re.S)
        vis_n = re.sub(r'<script\b.*?</script>', '', vis_n, flags=re.S)
        for pat in ['dashed', 'data-etiquette', r'class="(?:[^"]*\s)?ajout(?:\s[^"]*)?"', r'class="(?:[^"]*\s)?correction(?:\s[^"]*)?"', 'outline:']:
            if re.search(pat, vis_n): pbm(n, f'marque de travail à l’écran : {pat}')
        for mot in ['Ma démonstration', 'Déconnexion', 'Vos priorités']:
            if mot in vis_n: pbm(n, f'texte retiré par une règle à l’écran : {mot}')
        if re.search(r'(?:md|js) l\. \d+', BeautifulSoup(vis_n, 'html.parser').get_text(' ')): pbm(n, 'citation de règle à l’écran')
        for lib in sorted(liens_attendus(chemin)):
            if f'>{lib}<' not in nouv and html.escape(lib) not in nouv and html.escape(lib, quote=False) not in nouv and lib not in nouv: pbm(n, f'libellé de lien perdu : {lib}')
    pm = os.path.getmtime(EC + chemin)
    for im in images(chemin):
        if not os.path.exists(EC + im): pbm(n, 'image absente ' + im); continue
        if os.path.getmtime(EC + im) < pm: pbm(n, 'image plus ancienne que la page : ' + im)
        try: Image.open(EC + im).load()
        except Exception as e: pbm(n, f'image illisible {im} : {e}')

for n, ch, so, src in LISTE: verifier_page(n, ch, so, src)
for l in pb: print(l)
print(f'{len(pb)} problème' + ('s' if len(pb) > 1 else ''))
