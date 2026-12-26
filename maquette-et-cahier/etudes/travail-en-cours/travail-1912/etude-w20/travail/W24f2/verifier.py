import sys, os, re, json, glob, html, filecmp
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24f')
from bs4 import BeautifulSoup
from liste import LISTE, EC, W, SUFFIXES
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from construit2 import PHRASE, LI_PRINC, LI_FOND, LI_0655, lignes
AVANT = W + 'travail/W24f2/avant/'

pb = []
def pbm(p, msg):
    pb.append((p, msg)); print('PROBLÈME', p, ':', msg)
def lis(f): return open(f, encoding='utf-8').read()
def norm(t): return re.sub(r'[\s\u00a0\u202f]+', ' ', t).strip()
def sans_bande(s):
    a0 = s.index('<aside'); a1 = s.index('</aside>') + 8
    return s[:a0] + s[a1:]
def texte_hors_bande(s):
    soup = BeautifulSoup(s, 'html.parser')
    for t in soup.find_all(['style', 'script', 'aside']): t.decompose()
    return norm(soup.get_text(' '))
def citations(b): return set(re.findall(r'[\w.-]+\.md l\. \d+', re.sub(r'<[^>]+>', '', b)))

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
    nom = os.path.basename(p)[:-5]; d = os.path.dirname(p); f = EC + p
    if not os.path.exists(f):
        pbm(p, 'absente'); continue
    if not os.path.exists(AVANT + p): pbm(p, 'copie avant/ absente'); continue
    if not lis(f).rstrip().endswith('</html>'): pbm(p, 'ne finit pas par </html>')
    for suf in SUFFIXES:
        im = EC + d + '/' + nom + suf
        if not os.path.exists(im): pbm(p, 'image absente ' + suf)
        elif os.path.getmtime(im) < os.path.getmtime(f): pbm(p, 'image plus ancienne que la page ' + suf)
    if kind == 'copie':
        if not filecmp.cmp(f, EC + src, shallow=False): pbm(p, 'copie différente de sa source')
    old = lis(AVANT + p); new = lis(f)
    cp = (kind == 'copie')
    kind_eff = kind
    # une copie est lue comme sa source : principale ou fond
    if cp:
        kind_eff = dict((q, k) for q, k, s in LISTE)[src]
    t0 = re.search(r'<title>(.*?)</title>', old, re.S).group(1); t1 = re.search(r'<title>(.*?)</title>', new, re.S).group(1)
    if t0 != t1: pbm(p, 'title changé')
    # tout le reste identique : on retire les ajouts du nouveau, on doit retrouver l'ancien
    code = re.findall(r'<span class="code13">([^<]*)</span>', old[old.index('<h3>Prochaines obligations</h3>'):])[0]
    ajout = lignes(code)
    est0427 = (code == '0427')
    if est0427 and new.count(ajout) != 1: pbm(p, 'les deux lignes planifiées absentes ou répétées, ou mal formées')
    if not est0427 and ('DSN de décembre' in texte_hors_bande(new) or 'TVA de décembre' in texte_hors_bande(new)): pbm(p, 'lignes planifiées sur un dossier qui n’est pas le 0427')
    if new.count(PHRASE) != 1: pbm(p, 'phrase sur l’équipe absente ou répétée')
    li = LI_FOND if kind_eff == 'fond' else (LI_PRINC if est0427 else LI_0655)
    rest = (new.replace(ajout, '', 1) if est0427 else new).replace(PHRASE, '', 1).replace(li, '', 1)
    if rest != old: pbm(p, 'autre chose que les ajouts a changé')
    # ordre : les deux lignes viennent juste après les quatre échéances, dans la carte
    i = new.index('<h3>Prochaines obligations</h3>'); j = new.index('</ul></section>', i)
    items = re.findall(r'<li><span class="edt">.*?</li>(?=<li>|$)', new[i:j], re.S)
    ts = [re.sub(r'<[^>]+>', ' ', x) for x in items]
    if not est0427:
        if len(items) != 4: pbm(p, 'nombre d’échéances %d' % len(items))
    elif len(items) != 6: pbm(p, 'nombre d’échéances %d' % len(items))
    else:
        if 'DSN de décembre' not in ts[4] or 'TVA de décembre (CA3)' not in ts[5]: pbm(p, 'ordre des deux lignes')
        if 'novembre' not in ts[3] and 'trimestre' not in ts[3]: pbm(p, 'quatrième échéance inattendue')
        for x in items[4:]:
            if 'amt' in x or '€' in x: pbm(p, 'montant dans une ligne planifiée')
    if new.count('class="amt"') != old.count('class="amt"'): pbm(p, 'montant ajouté')
    if len(re.findall(r'€', texte_hors_bande(new))) != len(re.findall(r'€', texte_hors_bande(old))): pbm(p, 'nombre de « € » changé')
    # place de la phrase : dans la carte Mission et équipe, sous la liste de l'équipe
    k = new.index('<h3>Mission et équipe</h3>'); e = new.index('</section>', k)
    if not re.search(r'class="team-l".*?</ul>' + re.escape(PHRASE) + r'</section>$', new[k:e + 10], re.S): pbm(p, 'phrase pas sous la liste de l’équipe')
    # bande
    a0 = new.index('<aside'); a1 = new.index('</aside>') + 8; b0 = old.index('<aside'); b1 = old.index('</aside>') + 8
    ln = re.findall(r'<li>.*?</li>', new[a0:a1], re.S); lo = re.findall(r'<li>.*?</li>', old[b0:b1], re.S)
    if ln[0] != li: pbm(p, 'première ligne de bande')
    if len(ln) != len(lo) + 1 or ln[1:] != lo: pbm(p, 'lignes de bande')
    manque = citations(' '.join(lo)) - citations(' '.join(ln[1:]))
    if manque: pbm(p, 'règles citées perdues : %s' % sorted(manque))
    if 'equipe-du-cabinet.md l. 61' not in ln[0]: pbm(p, 'citation l. 61')
    # nombres
    to = texte_hors_bande(old); tn = texte_hors_bande(new)
    for n in set(re.findall(r'\d[\d ,.:/]*\d|\d', to)):
        if n.strip() not in tn: pbm(p, 'nombre perdu : %r' % n)
    # marques, vocabulaire, citations de règles à l'écran
    soup = BeautifulSoup(new, 'html.parser')
    for t in soup.find_all(['style', 'script']): t.decompose()
    for a in soup.find_all('aside'): a.decompose()
    for el in soup.find_all(True):
        cl = el.get('class', [])
        if any(c in ('ajout', 'ajout-col', 'ajout-ligne') or c.startswith('correction') for c in cl) or el.has_attr('data-etiquette'):
            pbm(p, 'marque de travail : %s' % str(el)[:80]); break
    txt = soup.get_text()
    if 'magasin' in txt.lower(): pbm(p, 'mot « magasin »')
    if re.search(r'\.md\b|\bl\. \d+', txt): pbm(p, 'citation de règle à l’écran')
    # libellés
    stexte = norm(BeautifulSoup(new, 'html.parser').get_text(' '))
    for lb in liens.get(nom, ()):
        if lb not in new and html.escape(lb) not in new and html.escape(lb, quote=False) not in new and norm(lb) not in stexte:
            pbm(p, 'libellé absent : %r' % lb)
    print('vu', p, kind)
print(len(pb), 'problème' + ('s' if len(pb) > 1 else ''))
