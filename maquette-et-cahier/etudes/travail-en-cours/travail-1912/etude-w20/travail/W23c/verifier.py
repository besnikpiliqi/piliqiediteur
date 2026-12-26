import re, os, sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W23c')
from lib import *
import html as H

PAGES = [('images-module-14', 'R14.2-charges-collaboratrice'), ('images-module-17', 'R17.1-tva-a-preparer')]
probs = []
ASIDE = re.compile(r'<aside class="annotation".*?</aside>', re.S)
def sans_bande(s): return ASIDE.sub('', s)
def corps(s):
    s = sans_bande(s)
    s = re.sub(r'<style.*?</style>|<script.*?</script>', '', s, flags=re.S)
    return H.unescape(re.sub(r'<[^>]+>', ' ', s[s.index('<main'):])).replace('\u202f', ' ').replace('\xa0', ' ')
def montants(s):
    out = set()
    for m in re.finditer(r'(?<![\d,.])(\d[\d ]*(?:,\d+)?) ?€', corps(s)):
        v = m.group(1).replace(' ', '').replace(',', '.')
        out.add(round(float(v), 2))
    return out
def numeros(s):
    return set(re.findall(r'N° ([A-Z0-9][A-Z0-9-]+)', corps(s))) | set(re.findall(r'\d\d/\d\d/\d{4}', corps(s)))
def fin_tete(s):
    i = s.index('<p class="roles-ici13">')
    return s.index('</p>', i) + 4
for dos, nom in PAGES:
    av = open(T + 'avant/' + nom + '.html', encoding='utf-8').read()
    f = EC + dos + '/' + nom + '.html'
    nv = open(f, encoding='utf-8').read()
    t0 = re.search(r'<title>.*?</title>', av, re.S).group(0); t1 = re.search(r'<title>.*?</title>', nv, re.S).group(0)
    if t0 != t1: probs.append('%s : <title> changé' % nom)
    h0 = sans_bande(av[:fin_tete(av)]); h1 = sans_bande(nv[:fin_tete(nv)])
    if h0 != h1: probs.append('%s : HTML avant le contenu de l’onglet différent' % nom)
    if not ASIDE.search(nv): probs.append('%s : bande absente' % nom)
    b = ASIDE.search(nv).group(0)
    if '<b>Corrigé le 20/12/2026</b>' not in b.split('<li>')[1]: probs.append('%s : ligne « Corrigé » pas en tête de bande' % nom)
    manq = montants(av) - montants(nv)
    if manq: probs.append('%s : montants de la copie avant absents : %s' % (nom, sorted(manq)))
    manq = numeros(av) - numeros(nv)
    if manq: probs.append('%s : numéros ou dates de la copie avant absents : %s' % (nom, sorted(manq)))
    hors = sans_bande(nv)
    if re.search(r'magasin', hors, re.I): probs.append('%s : « magasin » à l’écran' % nom)
    if re.search(r'(?<![\w-])(?:Ajout|Correction proposée|Nouvel écran|Modernisé)(?![\w-])', corps(nv)): probs.append('%s : mot de marque de travail à l’écran' % nom)
    for c in re.findall(r'class="([^"]*)"', hors):
        if {'ajout', 'ajout-col', 'ajout-ligne', 'correction'} & set(c.split()) or any(x.startswith('correction--') for x in c.split()): probs.append('%s : classe de marque %s' % (nom, c)); break
    if re.search(r'data-etiquette=', hors): probs.append('%s : data-etiquette à l’écran' % nom)
    if re.search(r'\.md l\. \d', corps(nv)): probs.append('%s : citation de règle à l’écran' % nom)
    for v in ('clair-1280', 'clair-390', 'sombre-1280', 'sombre-390'):
        im = EC + dos + '/%s-%s.webp' % (nom, v)
        if not os.path.isfile(im) or os.path.getmtime(im) + 2 < os.path.getmtime(f): probs.append('%s : image %s absente ou plus ancienne que la page' % (nom, v))
print('verifier.py :', len(probs), 'problème(s)')
for p in probs: print(' -', p)
