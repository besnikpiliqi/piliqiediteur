import sys, os, re, json, glob, html, filecmp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bs4 import BeautifulSoup
from PIL import Image
from lib import *

pb = []
def pbm(p, msg):
    pb.append((p, msg)); print('PROBLÈME', p, ':', msg)
def norm(t): return re.sub(r'\s+', ' ', t.replace('\u00a0', ' ').replace('\u202f', ' ')).strip()
def bande(s): return s.index('<aside'), s.index('</aside>') + 8
def sans_bande(s):
    a0, a1 = bande(s); return s[:a0] + s[a1:]
def sans_w24p(s): return re.sub(r'<style id="w24p">.*?</style>', '', s, flags=re.S)
def texte_hors_bande(s):
    soup = BeautifulSoup(s, 'html.parser')
    for t in soup.find_all(['style', 'script', 'aside']): t.decompose()
    return norm(soup.get_text(' '))
def citations(b): return set(re.findall(r'[\w.-]+\.md l\. \d+', re.sub(r'<[^>]+>', '', b)))
def mots(t): return set(re.findall(r'\w+', t.lower()))
def debut_vue(s):
    for k in ('<div class="tab13 tab14"', '<p>Aucune action sur vos dossiers', '<ul class="log">'):
        if k in s: return s.index(k)
    raise AssertionError
def fenetre_bornes(s):
    a = s.index('<div class="voile voile--centre">'); b = len(s.rstrip()) - len('</div></body></html>')
    return a, b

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

ENTETES = {'quand', 'qui', 'action'}  # en-têtes de colonnes de l'ancien tableau : le modèle met tout dans la phrase de chaque ligne
for p, sorte, source in PAGES:
    nom = os.path.basename(p)[:-5]; d = os.path.dirname(p); f = EC + p
    if not os.path.exists(f): pbm(p, 'absente'); continue
    new = rd(f)
    if not new.rstrip().endswith('</html>'): pbm(p, 'page tronquée')
    for suf in SUFFIXES:
        im = EC + d + '/' + nom + suf
        if not os.path.exists(im): pbm(p, 'image absente ' + suf); continue
        if os.path.getmtime(im) < os.path.getmtime(f): pbm(p, 'image plus ancienne que la page ' + suf)
        try: Image.open(im).load()
        except Exception as ex: pbm(p, 'image illisible ' + suf)
    if sorte == 'copie':
        if not filecmp.cmp(f, EC + source, shallow=False): pbm(p, 'copie différente de sa source')
    old = rd(AVANT + p)
    t0 = re.search(r'<title>(.*?)</title>', old, re.S).group(1); t1 = re.search(r'<title>(.*?)</title>', new, re.S).group(1)
    if t0 != t1: pbm(p, 'title changé')
    if sorte == 'copie':
        pass
    else:
        o, n = sans_w24p(old), sans_w24p(new)
        if sorte == 'fenetre':
            a0, b0 = fenetre_bornes(o); a1, b1 = fenetre_bornes(n)
            if sans_bande(o[:a0] + o[b0:]) != sans_bande(n[:a1] + n[b1:]): pbm(p, 'hors de la fenêtre, la page diffère de avant')
        else:
            i0, i1 = debut_vue(o), debut_vue(n)
            if sans_bande(o[:i0]) != sans_bande(n[:i1]): pbm(p, 'HTML avant la vue changé (hors bande)')
            e0 = o.index('</section></div></div></main>'); e1 = n.index('</section></div></div></main>')
            # ce qui suit la liste (pied de page, fin de carte) doit être le même
            tail0 = o[e0:]; tail1 = n[e1:]
            if tail0 != tail1: pbm(p, 'HTML après la carte changé')
            bar = '<div class="barre-outils" style="justify-content:space-between">'
            if (bar in o) != (bar in n): pbm(p, 'barre de pagination absente ou ajoutée')
            elif bar in o and o[o.index(bar):e0] != n[n.index(bar):e1]: pbm(p, 'barre de pagination changée')
        if new.count('<style id="w24p">') != 1: pbm(p, 'style w24p absent ou en double')
        a0, a1 = bande(new); ob0, ob1 = bande(old)
        ln = re.findall(r'<li>.*?</li>', new[a0:a1], re.S); lo = re.findall(r'<li>.*?</li>', old[ob0:ob1], re.S)
        if not ln[0].startswith('<li><b>Corrigé le 21/12/2026</b>'): pbm(p, 'première ligne de bande')
        if len(ln) != len(lo) + 1: pbm(p, 'lignes de bande %d/%d' % (len(ln), len(lo)))
        manque = citations(' '.join(lo)) - citations(' '.join(ln[1:]))
        if manque: pbm(p, 'règles citées perdues : %s' % sorted(manque))
        to = texte_hors_bande(old); tn = texte_hors_bande(new)
        for nb in set(re.findall(r'\d[\d ,.:/]*\d|\d', to)):
            if nb.strip() not in tn: pbm(p, 'nombre perdu : %r' % nb)
        if sorte != 'fenetre':
            mn = mots(tn)
            vue_old = old[debut_vue(old):old.index('</section></div></div></main>')]
            for t in BeautifulSoup(vue_old, 'html.parser').find_all(string=True):
                x = norm(t)
                if not x or x.lower() in ENTETES: continue
                manq = mots(x) - mn
                if manq: pbm(p, 'texte de l’ancienne vue perdu : %r (%s)' % (x[:70], sorted(manq)[:4]))
            # une ligne par ligne : mêmes actions, même ordre, mêmes liens
            def acts(s):
                return [norm(a) for a in re.findall(r'a (?:[^<]*?)(?= <a class="lien-discret"|<small>)', s)]
            nl = len(re.findall(r'<a class="lien-discret" href="#">Ouvrir</a>', old)); nn = len(re.findall(r'<a class="lien-discret" href="#">Ouvrir</a>', new))
            if nl != nn: pbm(p, '« Ouvrir » : %d avant, %d après' % (nl, nn))
        else:
            # tout le texte de l'ancienne fenêtre reste dans la nouvelle
            a0, b0 = fenetre_bornes(old); a1, b1 = fenetre_bornes(new)
            wn = mots(norm(BeautifulSoup(new[a1:b1], 'html.parser').get_text(' ')))
            for t in BeautifulSoup(old[a0:b0], 'html.parser').find_all(string=True):
                x = norm(t)
                if x and mots(x) - wn: pbm(p, 'texte de l’ancienne fenêtre perdu : %r' % x[:70])
            wtxt = norm(BeautifulSoup(new[a1:b1], 'html.parser').get_text(' ')).lower()
            if 'honoraires proposés' in wtxt or '390' in wtxt: pbm(p, 'honoraires dans la fenêtre')
            if 'rechercher' in wtxt or 'annuaire' in wtxt: pbm(p, 'recherche dans la fenêtre')
            if 'inviter le client' in wtxt or 'tient déjà sa gestion' in wtxt: pbm(p, 'invitation ou lecture d’inscription dans la fenêtre')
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
        if re.search(r'\.md\b|\bl\. \d', ecran): pbm(p, 'citation de règle à l’écran')
    stexte = norm(BeautifulSoup(new, 'html.parser').get_text(' '))
    for lb in liens.get(nom, ()):
        if lb not in new and html.escape(lb) not in new and html.escape(lb, quote=False) not in new and norm(lb) not in stexte:
            pbm(p, 'libellé absent : %r' % lb)
    print('vu', p)
print(len(pb), 'problème' + ('s' if len(pb) > 1 else ''))
if not pb: print('0 problème')
