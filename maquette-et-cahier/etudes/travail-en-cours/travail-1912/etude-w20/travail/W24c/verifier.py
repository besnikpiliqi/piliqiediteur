import re, os, sys, json, glob, html as H
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24c')
from lib24 import EC, W, T, ASIDE, fin_roles

# (dossier, page, sorte)
PAGES = [
 ('images-module-14', 'R14.2-charges-assistante', 'principale'),
 ('images-module-14', 'R14.2-charges-sans-report-du-credit', 'principale'),
 ('images-module-14', 'R14.2-charges-sans-signataire', 'principale'),
 ('images-module-17', 'N17.12-modification-charge-formulaire-edition-apres', 'principale'),
 ('images-module-14', 'R14.2-renvoyer-une-charge', 'fond'),
 ('images-module-17', 'N17.12-modification-charge-formulaire-edition', 'fond'),
 ('images-module-17', 'F17.12-R14.2-charges-collaboratrice', 'correction'),
 ('images-module-17', 'F17.12-R14.2-renvoyer-une-charge', 'correction-fond'),
]
probs = []
def rd(p): return open(p, encoding='utf-8').read()
def sans_bande(s): return ASIDE.sub('', s)
def texte(s):
    s = sans_bande(s)
    s = re.sub(r'<style.*?</style>|<script.*?</script>', '', s, flags=re.S)
    s = re.sub(r'<[^>]+>', ' ', s)
    return re.sub(r'\s+', ' ', H.unescape(s).replace('\u202f', ' ').replace('\xa0', ' '))
def nombres(s):
    t = texte(s)
    montants = {m.replace(' ', '') for m in re.findall(r'\d[\d ]*,\d\d', t)}
    suites = set(re.findall(r'\d+', t))
    dates = set(re.findall(r'\d\d/\d\d/\d{4}', t))
    nums = set(re.findall(r'N° ([A-Z0-9][A-Za-z0-9-]+)', t))
    return montants, suites, dates, nums
def citations(a):
    t = H.unescape(re.sub(r'<[^>]+>', ' ', a))
    return set(re.findall(r'([\w-]+\.md)(?:,)? (?:l\.|ligne) (\d+)', t))
def lis(a): return re.findall(r'<li>.*?</li>', a, re.S)

liens = {}
for f in glob.glob(W + 'lots/*liens*.json'):
    d = json.load(open(f, encoding='utf-8'))
    for it in (d if isinstance(d, list) else d.get('liens', [])):
        if isinstance(it, dict) and 'page' in it and 'libelle' in it: liens.setdefault(it['page'], set()).add(it['libelle'])
departs = {}
for f in glob.glob(W + 'lots/W*.json'):
    if 'liens' in f: continue
    try: d = json.load(open(f, encoding='utf-8'))
    except Exception: continue
    for e in d.get('ecrans', []):
        dep = e.get('depart', {})
        if dep.get('chemin') and dep.get('libelle'): departs.setdefault(dep['chemin'], set()).add(dep['libelle'])

for dos, nom, sorte in PAGES:
    av = rd(T + 'avant/%s/%s.html' % (dos, nom))
    f = EC + '%s/%s.html' % (dos, nom)
    nv = rd(f)
    t0 = re.search(r'<title>.*?</title>', av, re.S).group(0); t1 = re.search(r'<title>.*?</title>', nv, re.S).group(0)
    if t0 != t1: probs.append('%s : <title> changé' % nom)
    if sans_bande(av[:fin_roles(av)]) != sans_bande(nv[:fin_roles(nv)]): probs.append('%s : HTML avant le contenu de l’onglet différent' % nom)
    ba, bn = ASIDE.search(av), ASIDE.search(nv)
    if not bn: probs.append('%s : bande absente' % nom); continue
    la, ln = lis(ba.group(0)), lis(bn.group(0))
    if not ln[0].startswith('<li><b>Corrigé le 21/12/2026</b>'): probs.append('%s : ligne « Corrigé » pas en tête' % nom)
    if len(ln) != len(la) + 1: probs.append('%s : bande de %d lignes, attendu %d' % (nom, len(ln), len(la) + 1))
    manq = citations(ba.group(0)) - citations(bn.group(0))
    if manq: probs.append('%s : règles citées avant et absentes de la bande : %s' % (nom, sorted(manq)))
    ma, sa, da, na = nombres(av); mn, sn, dn, nn = nombres(nv)
    for lab, x, y in (('montants', ma, mn), ('nombres', sa, sn), ('dates', da, dn), ('numéros', na, nn)):
        if x - y: probs.append('%s : %s de avant absents : %s' % (nom, lab, sorted(x - y)))
    hors = sans_bande(nv)
    if re.search(r'magasin', hors, re.I): probs.append('%s : « magasin » à l’écran' % nom)
    t = texte(nv)
    if re.search(r'(?<![\w-])(?:Ajout|Correction proposée|Nouvel écran|Modernisé|Corrigé le)(?![\w-])', t): probs.append('%s : mot de marque de travail à l’écran' % nom)
    for c in re.findall(r'class="([^"]*)"', hors):
        cs = c.split()
        if {'ajout', 'ajout-col', 'ajout-ligne', 'correction'} & set(cs) or any(x.startswith('correction--') for x in cs): probs.append('%s : classe de marque %s' % (nom, c)); break
    if re.search(r'data-etiquette=', hors): probs.append('%s : data-etiquette à l’écran' % nom)
    if re.search(r'\.md l\. \d', t): probs.append('%s : citation de règle à l’écran' % nom)
    if sorte in ('fond', 'correction-fond'):
        i0, i1 = av.index('<div class="voile'), nv.index('<div class="voile')
        if av[i0:] != nv[i1:]: probs.append('%s : fenêtre et fin de page changées' % nom)
        if 'Valider' not in nv: probs.append('%s : fond sans « Valider »' % nom)
    rel = '%s/%s.html' % (dos, nom)
    for lib in sorted(liens.get(nom, set()) | departs.get(rel, set())):
        if lib not in nv and H.escape(lib) not in nv and H.escape(lib, quote=False) not in nv: probs.append('%s : libellé de lien « %s » absent' % (nom, lib))
    for v in ('clair-1280', 'clair-390', 'sombre-1280', 'sombre-390'):
        im = EC + '%s/%s-%s.webp' % (dos, nom, v)
        if not os.path.isfile(im) or os.path.getmtime(im) + 1 < os.path.getmtime(f): probs.append('%s : image %s absente ou plus ancienne que la page' % (nom, v))
print('verifier.py :', len(probs), 'problème(s)' if len(probs) != 1 else 'problème')
for p in probs: print(' -', p)
