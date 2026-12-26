import sys, os, re, json, glob, html, filecmp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bs4 import BeautifulSoup
from liste import *
from fiche import trouve_pile

pb = []
def pbm(p, msg):
    pb.append((p, msg)); print('PROBLÈME', p, ':', msg)

def lis(f):
    return open(f, encoding='utf-8').read()

def bande(s):
    a0 = s.index('<aside'); a1 = s.index('</aside>') + 8
    return a0, a1

def sans_bande(s):
    a0, a1 = bande(s)
    return s[:a0] + s[a1:]

def norm(t):
    return re.sub(r'[\s\u00a0\u202f]+', ' ', t).strip()

def texte_hors_bande(s):
    soup = BeautifulSoup(s, 'html.parser')
    for t in soup.find_all(['style', 'script', 'aside']):
        t.decompose()
    return norm(soup.get_text(' '))

def fin_vue_neuve(s):
    i = s.index('<div class="tabp">')
    d = 0
    for t in re.finditer(r'<div\b|</div>', s[i:]):
        d += 1 if t.group(0) == '<div' else -1
        if d == 0:
            return i + t.end()
    raise AssertionError

def citations(b):
    return set(re.findall(r'[\w.-]+\.md l\. \d+', re.sub(r'<[^>]+>', '', b)))

# libellés à retrouver
liens = {}
for f in glob.glob(W + 'lots/*liens*.json'):
    for e in json.load(open(f)):
        liens.setdefault(e['page'], set()).add(e['libelle'])
for f in glob.glob(W + 'lots/W*.json'):
    if 'liens' in f: continue
    for e in json.load(open(f)).get('ecrans', []):
        d = e.get('depart', {})
        if d.get('chemin', '').endswith('.html'):
            liens.setdefault(os.path.basename(d['chemin'])[:-5], set()).add(d['libelle'])

for p, kind, src in LISTE:
    nom = os.path.basename(p)[:-5]
    d = os.path.dirname(p)
    f = EC + p
    if not os.path.exists(f):
        pbm(p, 'absente'); continue
    # images
    for suf in SUFFIXES:
        im = EC + d + '/' + nom + suf
        if not os.path.exists(im): pbm(p, 'image absente ' + suf)
        elif os.path.getmtime(im) < os.path.getmtime(f): pbm(p, 'image plus ancienne que la page ' + suf)
    if kind == 'copie':
        if not filecmp.cmp(f, EC + src, shallow=False): pbm(p, 'copie différente de sa source')
    else:
        old = lis(AVANT + p); new = lis(f)
        t0 = re.search(r'<title>(.*?)</title>', old, re.S).group(1); t1 = re.search(r'<title>(.*?)</title>', new, re.S).group(1)
        if t0 != t1: pbm(p, 'title changé')
        i0, j0 = trouve_pile(old)
        # avant la vue : jusqu'à la fin de la ligne du rôle
        m = re.search(r'<p[^>]*class="roles-ici13"[^>]*>.*?</p>', new, re.S)
        pre_new = new[:m.end()]; pre_old = old[:i0]
        if sans_bande(pre_new) != sans_bande(pre_old) if False else False: pass
        if sans_bande(new)[:len(sans_bande(pre_old))] != sans_bande(pre_old):
            pbm(p, 'HTML avant la vue changé (hors bande)')
        # la fin : tout ce qui suit la vue
        k = fin_vue_neuve(new)
        if new[k:] != old[j0:]:
            pbm(p, 'HTML après la vue changé (fenêtre, menu ou bandeau)')
        # contenu de l'ancienne vue : que des cartes
        frag = BeautifulSoup(old[i0:j0], 'html.parser')
        top = frag.div
        for ch in top.find_all(recursive=False):
            if ch.name == 'section': continue
            if ch.name == 'div' and ch.find_all(recursive=False) and all(c.name == 'section' for c in ch.find_all(recursive=False)): continue
            pbm(p, 'élément de l’ancienne vue non repris : %s' % str(ch)[:80])
        # bande
        a0, a1 = bande(new); ob0, ob1 = bande(old)
        lis_new = re.findall(r'<li>.*?</li>', new[a0:a1], re.S); lis_old = re.findall(r'<li>.*?</li>', old[ob0:ob1], re.S)
        if not lis_new[0].startswith('<li><b>Corrigé le 21/12/2026</b>'): pbm(p, 'première ligne de bande')
        if len(lis_new) != len(lis_old) + 1: pbm(p, 'nombre de lignes de bande %d/%d' % (len(lis_new), len(lis_old)))
        manque = citations(' '.join(lis_old)) - citations(' '.join(lis_new[1:]))
        if manque: pbm(p, 'règles citées perdues : %s' % sorted(manque))
        if kind == 'fond':
            if 'refaite dans ce lot' not in lis_new[0]: pbm(p, 'ligne de fond')
            attendu = 'R16.2-fiche-chef-de-mission (Paul R.)' if src == 'paul' else 'R16.2-fiche-collaboratrice (Inès B.)'
            if attendu not in lis_new[0]: pbm(p, 'page refaite nommée')
        # nombres
        to = texte_hors_bande(old); tn = texte_hors_bande(new)
        for n in set(re.findall(r'\d[\d ,.:/]*\d|\d', to)):
            if n.strip() not in tn: pbm(p, 'nombre perdu : %r' % n)
        # chaque texte de l'ancienne vue est encore là (hors la phrase du lien, redécoupée, et « N pièces sur N », devenu « N/N »)
        tmain = norm(BeautifulSoup(new, 'html.parser').find('main').get_text(' '))
        for t in BeautifulSoup(old[i0:j0], 'html.parser').find_all(string=True):
            x = norm(t)
            if not x or x in tmain: continue
            if re.fullmatch(r'(\d+) pièces sur \1', x) and ('%s/%s' % tuple(re.findall(r'\d+', x))) in tmain: continue
            if x.startswith('Relié depuis le') and all(part in tmain for part in x.split(' · ')): continue
            pbm(p, 'texte de l’ancienne vue perdu : %r' % x[:80])
        # marques et vocabulaire
        soup = BeautifulSoup(new, 'html.parser')
        for t in soup.find_all(['style', 'script']): t.decompose()
        for a in soup.find_all('aside'): a.decompose()
        for el in soup.find_all(True):
            cl = el.get('class', [])
            if any(c in ('ajout', 'ajout-col', 'ajout-ligne') or c.startswith('correction') for c in cl) or el.has_attr('data-etiquette'):
                pbm(p, 'marque de travail : %s' % str(el)[:80]); break
        if 'magasin' in soup.get_text().lower(): pbm(p, 'mot « magasin »')
    # libellés
    s = lis(f)
    stexte = norm(BeautifulSoup(s, 'html.parser').get_text(' '))
    for lb in liens.get(nom, ()):
        if lb not in s and html.escape(lb) not in s and html.escape(lb, quote=False) not in s and norm(lb) not in stexte:
            pbm(p, 'libellé absent : %r' % lb)
    print('vu', p, kind)
print(len(pb), 'problème' + ('s' if len(pb) > 1 else ''))
