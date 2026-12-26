import sys, os, re, json, glob, html, filecmp
from bs4 import BeautifulSoup
from html.parser import HTMLParser
R = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
W = R + 'etude-w20/'
T = W + 'travail/W24i/'
AV = T + 'avant/'
LISTE = json.load(open(T + 'liste.json'))
SUFFIXES = ['-clair-1280.webp', '-sombre-1280.webp', '-clair-390.webp', '-sombre-390.webp']
COPIES = {'F26.22-N18.1-cabinet-le-depot-remplace-le-precedent': 'images-module-18/N18.1-cabinet-le-depot-remplace-le-precedent.html'}
pb = []
def pbm(p, m): pb.append((p, m)); print('PROBLÈME', p, ':', m)
def lis(f): return open(f, encoding='utf-8').read()
def norm(t): return re.sub(r'[\s\u00a0\u202f]+', ' ', t).strip()
def bande(s): return s.index('<aside'), s.index('</aside>') + 8
def sans_bande(s):
    a, b = bande(s); return s[:a] + s[b:]
def citations(b): return set(re.findall(r'[\w.-]+\.md l\. \d+', re.sub(r'<[^>]+>', '', b)))
def texte_hors_bande(s):
    soup = BeautifulSoup(s, 'html.parser')
    for t in soup.find_all(['style', 'script', 'aside']): t.decompose()
    return norm(soup.get_text(' '))
def mots(t): return set(re.findall(r'\w+', t.lower()))

class Extrait(HTMLParser):
    """renvoie le texte brut de l'élément .voile (fenêtre) : de sa balise ouvrante à sa fermante."""
    pass
def element(s, marque):
    """sous-chaîne de l'élément ouvert par `marque` (div équilibré)."""
    i = s.index(marque); d = 0
    for t in re.finditer(r'<div\b|</div>', s[i:]):
        d += 1 if t.group(0) == '<div' else -1
        if d == 0: return s[i:i + t.end()]
    raise AssertionError

liens = {}
for f in glob.glob(W + 'lots/*liens*.json'):
    for e in json.load(open(f)): liens.setdefault(e['page'], set()).add(e['libelle'])
for f in glob.glob(W + 'lots/W*.json'):
    if 'liens' in f: continue
    try: d = json.load(open(f))
    except Exception: continue
    for e in (d.get('ecrans', []) if isinstance(d, dict) else d):
        dp = e.get('depart', {})
        if dp.get('chemin', '').endswith('.html'):
            liens.setdefault(os.path.basename(dp['chemin'])[:-5], set()).add(dp['libelle'])

for p in LISTE:
    nom = os.path.basename(p)[:-5]; d = os.path.dirname(p); f = EC + p
    if not os.path.exists(f): pbm(p, 'absente'); continue
    new = lis(f)
    if not new.rstrip().endswith('</html>'): pbm(p, 'ne finit pas par </html>')
    for suf in SUFFIXES:
        im = EC + d + '/' + nom + suf
        if not os.path.exists(im): pbm(p, 'image absente ' + suf)
        elif os.path.getmtime(im) < os.path.getmtime(f): pbm(p, 'image plus ancienne que la page ' + suf)
    if nom in COPIES:
        if not filecmp.cmp(EC + COPIES[nom], f, shallow=False): pbm(p, 'copie différente de sa source')
        for lb in liens.get(nom, ()):
            if lb not in new and html.escape(lb) not in new: pbm(p, 'libellé absent : %r' % lb)
        print('vu copie', p); continue
    old = lis(AV + p)
    t0 = re.search(r'<title>(.*?)</title>', old, re.S).group(1); t1 = re.search(r'<title>(.*?)</title>', new, re.S).group(1)
    if t0 != t1: pbm(p, 'title changé')
    m = re.search(r'<p class="roles-ici13">.*?</p>', old, re.S)
    pre_old = sans_bande(old[:m.end()])
    # le CSS ajouté vient juste après la ligne « rôle » : on compare le début
    if sans_bande(new)[:len(pre_old)] != pre_old: pbm(p, 'HTML avant la vue changé (hors bande)')
    kold = old.rindex('</div></main>')
    i = new.index('<div class="tabp">'); dd = 0
    for t in re.finditer(r'<div\b|</div>', new[i:]):
        dd += 1 if t.group(0) == '<div' else -1
        if dd == 0: k = i + t.end(); break
    if new[k:] != old[kold:]: pbm(p, 'fenêtre / HTML après la vue changé')
    # fenêtre identique octet pour octet
    if element(new, '<div class="voile') != element(old, '<div class="voile'): pbm(p, 'fenêtre changée')
    if new.count('<div class="tabp">') != 1: pbm(p, 'tabp pas unique')
    a0, a1 = bande(new); b0, b1 = bande(old)
    ln = re.findall(r'<li>.*?</li>', new[a0:a1], re.S); lo = re.findall(r'<li>.*?</li>', old[b0:b1], re.S)
    if not ln[0].startswith('<li><b>Corrigé le 21/12/2026</b>'): pbm(p, 'première ligne de bande')
    if len(ln) != len(lo) + 1: pbm(p, 'lignes de bande %d/%d' % (len(ln), len(lo)))
    manque = citations(' '.join(lo)) - citations(' '.join(ln[1:]))
    if manque: pbm(p, 'règles citées perdues : %s' % sorted(manque))
    if ln[1:] != lo: pbm(p, 'autres lignes de bande changées')
    to = texte_hors_bande(old); tn = texte_hors_bande(new)
    for n in set(re.findall(r'\d[\d ,.:/]*\d|\d', to)):
        if n.strip() not in tn: pbm(p, 'nombre perdu : %r' % n)
    mn = mots(tn)
    tmain = norm(BeautifulSoup(new, 'html.parser').find('main').get_text(' '))
    for t in BeautifulSoup(old[m.end():kold], 'html.parser').find_all(string=True):
        x = norm(t)
        if not x or x in tmain: continue
        manq = mots(x) - mn
        if manq: pbm(p, 'texte de l’ancienne vue perdu : %r (%s)' % (x[:70], sorted(manq)[:4]))
    soup = BeautifulSoup(new, 'html.parser')
    for t in soup.find_all(['style', 'script']): t.decompose()
    for a in soup.find_all('aside'): a.decompose()
    for el in soup.find_all(True):
        cl = el.get('class', [])
        if any(c in ('ajout', 'ajout-col', 'ajout-ligne', 'marque') or c.startswith('correction') for c in cl) or el.has_attr('data-etiquette'):
            pbm(p, 'marque de travail : %s' % str(el)[:80]); break
    ecran = soup.get_text(' ')
    if 'magasin' in ecran.lower(): pbm(p, 'mot « magasin »')
    if re.search(r'\b(?:Ajout|Correction proposée|Nouvel écran|Modernisé)\b', ecran): pbm(p, 'mot de marque de travail')
    if re.search(r'\.md l\. \d', ecran): pbm(p, 'citation de règle à l’écran')
    if re.search(r'\bD[2-9]\b|\bN1[78]\.\d+', ' '.join(soup.find('div', class_='tabp').find_all(string=True))): pbm(p, 'référence de travail dans la vue')
    stexte = norm(BeautifulSoup(new, 'html.parser').get_text(' '))
    for lb in liens.get(nom, ()):
        if lb not in new and html.escape(lb) not in new and html.escape(lb, quote=False) not in new and norm(lb) not in stexte:
            pbm(p, 'libellé absent : %r' % lb)
    print('vu', p)
print(len(pb), 'problème' + ('s' if len(pb) > 1 else ''))
if not pb: print('0 problème')
