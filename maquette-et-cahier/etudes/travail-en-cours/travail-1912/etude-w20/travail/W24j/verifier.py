import sys, os, re, json, glob, html, filecmp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *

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
def mots(t): return set(re.findall(r'\w+', t.lower()))
def fin_vue_neuve(s):
    i = s.index('<div class="tabp">'); d = 0
    for t in re.finditer(r'<div\b|</div>', s[i:]):
        d += 1 if t.group(0) == '<div' else -1
        if d == 0: return i + t.end()
    raise AssertionError
def fenetre(s):
    soup = BeautifulSoup(s, 'html.parser')
    for a in soup.find_all('aside'): a.decompose()
    el = soup.find('div', class_='voile')
    return str(el) if el else None

SIEGE_ATTENDU = {
    'R18.3-juridique-comptes-approuves': 'ZA des Grands Champs, lot 12, 69800 Saint-Priest',
    'R18.3-juridique-comptes-a-approuver': '112 rue Oberkampf, 75011 Paris',
    'R18.3-juridique-associe-unique-dirigeant': '7 rue Talensac, 44000 Nantes',
    'N18.3-apercu-document-juridique-depose-recepisse-depot': '112 rue Oberkampf, 75011 Paris',
}
liens = {}
for f in glob.glob(W + 'lots/*liens*.json'):
    for e_ in json.load(open(f)): liens.setdefault(e_['page'], set()).add(e_['libelle'])
for f in glob.glob(W + 'lots/W*.json'):
    if 'liens' in f: continue
    try: d = json.load(open(f))
    except Exception: continue
    for e_ in (d.get('ecrans', []) if isinstance(d, dict) else d):
        dp = e_.get('depart', {})
        if dp.get('chemin', '').endswith('.html'):
            liens.setdefault(os.path.basename(dp['chemin'])[:-5], set()).add(dp['libelle'])

for p in LISTE:
    nom = os.path.basename(p)[:-5]; d = os.path.dirname(p); f = EC + p
    sorte = PAGES[p]
    if not os.path.exists(f): pbm(p, 'absente'); continue
    for suf in SUFFIXES:
        im = EC + d + '/' + nom + suf
        if not os.path.exists(im): pbm(p, 'image absente ' + suf)
        elif os.path.getmtime(im) < os.path.getmtime(f): pbm(p, 'image plus ancienne que la page ' + suf)
        else:
            try:
                from PIL import Image
                Image.open(im).load()
            except Exception as ex: pbm(p, 'image illisible ' + suf)
    old = lis(AVANT + p); new = lis(f)
    if not new.rstrip().endswith('</html>'): pbm(p, 'page sans </html> final')
    t0 = re.search(r'<title>(.*?)</title>', old, re.S).group(1); t1 = re.search(r'<title>(.*?)</title>', new, re.S).group(1)
    if t0 != t1: pbm(p, 'title changé')
    m = re.search(r'<p class="roles-ici13">.*?</p>', old, re.S)
    pre_old = old[:m.end()]
    if sans_bande(new)[:len(sans_bande(pre_old))] != sans_bande(pre_old): pbm(p, 'HTML avant la vue changé (hors bande)')
    k = fin_vue_neuve(new); kold = old.rindex('</div></main>')
    if new[k:] != old[kold:]: pbm(p, 'HTML après la vue changé')
    if new.count('<div class="tabp">') != 1: pbm(p, 'tabp pas unique')
    if sorte == 'F':
        if fenetre(new) != fenetre(old) or fenetre(old) is None: pbm(p, 'fenêtre changée')
    a0, a1 = bande(new); ob0, ob1 = bande(old)
    ln = re.findall(r'<li>.*?</li>', new[a0:a1], re.S); lo = re.findall(r'<li>.*?</li>', old[ob0:ob1], re.S)
    if not ln[0].startswith('<li><b>Corrigé le 21/12/2026</b>'): pbm(p, 'première ligne de bande')
    if len(ln) != len(lo) + 1: pbm(p, 'lignes de bande %d/%d' % (len(ln), len(lo)))
    if ln[1:] != lo: pbm(p, 'autres lignes de bande changées')
    manque = citations(' '.join(lo)) - citations(' '.join(ln[1:]))
    if manque: pbm(p, 'règles citées perdues : %s' % sorted(manque))
    if sorte == 'F':
        if FOND_DE[nom] not in ln[0] or sum(x in ln[0] for x in ('1 Atelier Morel', '2 Mobile Express', '3 Troc Multimédia')) != 1:
            pbm(p, 'ligne de fond : une seule page refaite à nommer')
    to = texte_hors_bande(old); tn = texte_hors_bande(new)
    for n in set(re.findall(r'\d[\d ,.:/]*\d|\d', to)):
        if n.strip() not in tn: pbm(p, 'nombre perdu : %r' % n)
    mn = mots(tn)
    vue_old = old[m.end():kold]
    tmain = norm(BeautifulSoup(new, 'html.parser').find('main').get_text(' '))
    for t in BeautifulSoup(vue_old, 'html.parser').find_all(string=True):
        x = norm(t)
        if not x or x in tmain: continue
        manq = mots(x) - mn
        if manq: pbm(p, 'texte de l’ancienne vue perdu : %r (%s)' % (x[:70], sorted(manq)[:4]))
    # fond : rien d'ajouté
    mnew = re.search(r'<p class="roles-ici13">.*?</p>', new, re.S)
    vue_new = new[mnew.end():k]
    sn = BeautifulSoup(vue_new, 'html.parser'); so = BeautifulSoup(vue_old, 'html.parser')
    if sorte == 'F':
        ajoute = mots(norm(sn.get_text(' '))) - mots(norm(so.get_text(' ')))
        if nom in SIEGE_ATTENDU: ajoute -= mots('Siège ' + SIEGE_ATTENDU[nom])  # ligne « Siège » voulue (décision du coordinateur)
        if ajoute: pbm(p, 'mots ajoutés au fond : %s' % sorted(ajoute))
        if len(sn.find_all('section', class_='card')) != len(so.find_all('section', class_='carte')): pbm(p, 'nombre de cartes du fond changé')
        if len(sn.select('tbody tr')) != len(so.find_all('div', class_='tab13__ligne')): pbm(p, 'lignes du fond changées')
    # grille
    if not sn.select('div.grid.g2'): pbm(p, 'pas de grille à deux colonnes')
    cartes = sn.select('div.grid.g2 > div.col > section.card')
    attendu = len(so.find_all('section', class_='carte')) + (1 if nom == 'R18.3-juridique-delai-passe' else 0)  # fiche ajoutée (décision du coordinateur)
    if len(cartes) != attendu: pbm(p, 'cartes %d/%d' % (len(cartes), attendu))
    # fiche : « Siège » entre SIREN et Clôture
    for kv in sn.select('ul.kv'):
        cles = [x.find('span').get_text() for x in kv.find_all('li', recursive=False)]
        if nom in SIEGE_ATTENDU:
            if cles != ['Forme', 'Dirigeant', 'Associés', 'SIREN', 'Siège', 'Clôture']: pbm(p, 'fiche : %s' % cles)
            if SIEGE_ATTENDU[nom] not in kv.get_text(): pbm(p, 'adresse du siège absente')
    if nom in SIEGE_ATTENDU and not sn.select('ul.kv'): pbm(p, 'fiche absente')
    # en-têtes du tableau
    for th in sn.find_all('table'):
        if [x.get_text() for x in th.find_all('th')] != ['Événement', 'Date', 'État', '']: pbm(p, 'en-têtes du tableau')
    # nombre de lignes
    nl_old = len(so.find_all('div', class_='tab13__ligne')); nl_new = len(sn.select('tbody tr'))
    ajout = 1 if nom in ('R18.3-juridique-comptes-approuves', 'R18.3-juridique-associe-unique-dirigeant') else 0
    if nl_new != nl_old + ajout: pbm(p, 'lignes du tableau %d/%d' % (nl_new, nl_old))
    # boutons : chaque bouton de l'ancienne vue est resté (a identique) ou refusé
    for a in so.find_all('a', class_='bouton'):
        if str(a) not in vue_new:
            if not (nom == 'R18.3-juridique-delai-passe'): pbm(p, 'bouton changé : %s' % tx(a))
    if nom == 'R18.3-juridique-delai-passe':
        refs = [tx(x) for x in sn.select('span.geste-refuse13')]
        if len(refs) != 4 or sn.find('a', class_='bouton'): pbm(p, 'gestes refusés attendus : %s' % refs)
        if 'Programmer l’approbation des comptes 2027' not in refs: pbm(p, 'geste Programmer pas refusé')
        fiche = norm(' '.join(x.get_text(' ') for x in sn.select('ul.kv')))
        for v in ('SAS au capital de 50 000 €', 'C. Ferrand, président', 'C. Ferrand (60 %) et L. Ferrand (40 %)', '007 788 995', '102 cours Lafayette, 69003 Lyon', '31 décembre'):
            if norm(v) not in fiche: pbm(p, 'fiche Ferrand sans %s' % v)
        if len(sn.select('div.cond18 input[disabled]')) != 3 or not sn.select('input#dl[disabled]'): pbm(p, 'réglages de la fiche non refusés')
    # marques de travail, mots interdits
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
    if re.search(r'\bD[2-9]\b|\bN1[78]\.\d+', ecran): pbm(p, 'référence de travail à l’écran')
    stexte = norm(BeautifulSoup(new, 'html.parser').get_text(' '))
    for lb in liens.get(nom, ()):
        if lb not in new and html.escape(lb) not in new and html.escape(lb, quote=False) not in new and norm(lb) not in stexte:
            pbm(p, 'libellé absent : %r' % lb)
    print('vu', p)
print(len(pb), 'problème' + ('s' if len(pb) > 1 else ''))
if not pb: print('0 problème')
