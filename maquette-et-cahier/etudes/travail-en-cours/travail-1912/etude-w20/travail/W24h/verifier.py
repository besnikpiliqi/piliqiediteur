import sys, os, re, json, glob, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bs4 import BeautifulSoup
from lib import *
LISTE_ = LISTE

pb = []
def pbm(p, msg):
    pb.append((p, msg)); print('PROBLÈME', p, ':', msg)

def lis(f): return open(f, encoding='utf-8').read()
def bande(s): return s.index('<aside'), s.index('</aside>') + 8
def sans_bande(s):
    a0, a1 = bande(s); return s[:a0] + s[a1:]
def texte_hors_bande(s):
    soup = BeautifulSoup(s, 'html.parser')
    for t in soup.find_all(['style', 'script', 'aside']): t.decompose()
    return norm(soup.get_text(' '))
def citations(b): return set(re.findall(r'[\w.-]+\.md l\. \d+', re.sub(r'<[^>]+>', '', b)))
def fin_vue_neuve(s):
    i = s.index('<div class="tabp">'); d = 0
    for t in re.finditer(r'<div\b|</div>', s[i:]):
        d += 1 if t.group(0) == '<div' else -1
        if d == 0: return i + t.end()
    raise AssertionError
# marques de travail que la page montrait à l'écran et que ce lot retire (références d'écrans et de règles), ni nombres ni texte à garder
EXEMPT = []
def sans_marques(t):
    for x in EXEMPT: t = re.sub(r'\s*' + x, '', t)
    return t
def mots(t): return set(re.findall(r'\w+', t.lower()))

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
    if not lis(f).rstrip().endswith('</html>'): pbm(p, 'ne finit pas par </html>')
    for suf in SUFFIXES:
        im = EC + d + '/' + nom + suf
        if not os.path.exists(im): pbm(p, 'image absente ' + suf)
        elif os.path.getmtime(im) < os.path.getmtime(f): pbm(p, 'image plus ancienne que la page ' + suf)
    import filecmp
    SRC = {'F14.11a-R18.2-paie-et-dsn-dsn-a-deposer': 'images-module-18/R18.2-paie-et-dsn-dsn-a-deposer.html', 'F18.19-R18.2-paie-et-dsn-dsn-a-deposer': 'images-module-18/R18.2-paie-et-dsn-dsn-a-deposer.html'}
    if nom in SRC:
        if not filecmp.cmp(EC + SRC[nom], f, shallow=False): pbm(p, 'copie différente de sa source')
        for lb in liens.get(nom, ()):
            if lb not in lis(f) and html.escape(lb) not in lis(f): pbm(p, 'libellé absent : %r' % lb)
        print('vu copie', p); continue
    old = lis(AVANT + p); new = lis(f)
    t0 = re.search(r'<title>(.*?)</title>', old, re.S).group(1); t1 = re.search(r'<title>(.*?)</title>', new, re.S).group(1)
    if t0 != t1: pbm(p, 'title changé')
    m = re.search(r'<p class="roles-ici13">.*?</p>', old, re.S)
    pre_old = old[:m.end()]
    if sans_bande(new)[:len(sans_bande(pre_old))] != sans_bande(pre_old): pbm(p, 'HTML avant la vue changé (hors bande)')
    k = fin_vue_neuve(new); kold = old.rindex('</div></main>')
    if new[k:] != old[kold:]: pbm(p, 'HTML après la vue changé')
    if new.count('<div class="tabp">') != 1: pbm(p, 'tabp pas unique')
    a0, a1 = bande(new); ob0, ob1 = bande(old)
    ln = re.findall(r'<li>.*?</li>', new[a0:a1], re.S); lo = re.findall(r'<li>.*?</li>', old[ob0:ob1], re.S)
    if not ln[0].startswith('<li><b>Corrigé le 21/12/2026</b>'): pbm(p, 'première ligne de bande')
    extra = 1
    if len(ln) != len(lo) + extra: pbm(p, 'lignes de bande %d/%d' % (len(ln), len(lo)))
    manque = citations(' '.join(lo)) - citations(' '.join(ln[1:]))
    if manque: pbm(p, 'règles citées perdues : %s' % sorted(manque))
    to = sans_marques(texte_hors_bande(old)); tn = texte_hors_bande(new)
    for n in set(re.findall(r'\d[\d ,.:/]*\d|\d', to)):
        if n.strip() not in tn: pbm(p, 'nombre perdu : %r' % n)
    mn = mots(tn)
    tmain = norm(BeautifulSoup(new, 'html.parser').find('main').get_text(' '))
    vue_old = old[m.end():kold]
    for t in BeautifulSoup(vue_old, 'html.parser').find_all(string=True):
        x = norm(sans_marques(t))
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
    main = soup.find('main').get_text(' ')
    if re.search(r'\.md l\. \d', main): pbm(p, 'citation de règle à l’écran')
    if re.search(r'\bD[2-9]\b|\bN1[78]\.\d+', ' '.join(t for t in soup.find('div', class_='tabp').find_all(string=True))): pbm(p, 'référence de travail dans la vue')
    s = new
    stexte = norm(BeautifulSoup(s, 'html.parser').get_text(' '))
    for lb in liens.get(nom, ()):
        if lb not in s and html.escape(lb) not in s and html.escape(lb, quote=False) not in s and norm(lb) not in stexte:
            pbm(p, 'libellé absent : %r' % lb)
    print('vu', p)
print(len(pb), 'problème' + ('s' if len(pb) > 1 else ''))
if not pb: print('0 problème')
