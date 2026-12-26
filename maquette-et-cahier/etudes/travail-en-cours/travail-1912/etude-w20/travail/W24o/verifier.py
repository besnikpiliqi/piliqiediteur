import re, os, sys, json, glob, filecmp, html as H
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24o')
from lib import EC, W, T, ASIDE, PAGES
from PIL import Image

probs = []
def rd(p): return open(p, encoding='utf-8').read()
def sans_bande(s): return ASIDE.sub('', s)
def sans_style(s): return re.sub(r'<style id="w24o">.*?</style>', '', s, flags=re.S)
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

# coupe : début de la vue (ancienne / nouvelle)
def coupe(s, dossier):
    for m in ('<div class="tab13" ', '<section class="carte">'):
        if m in s: return s.index(m)
    for m in ('<section class="card ', '<div class="fi-stack dl24">'):
        if m in s: return s.index(m)
    raise ValueError('coupe introuvable')

liens = {}
for f in glob.glob(W + 'lots/*liens*.json'):
    try: d = json.load(open(f, encoding='utf-8'))
    except Exception: continue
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

for dos, nom, sorte, src in PAGES:
    f = EC + '%s/%s.html' % (dos, nom)
    nv = rd(f)
    if not nv.rstrip().endswith('</html>'): probs.append('%s : page tronquée (pas de </html>)' % nom)
    if sorte == 'copie':
        if not filecmp.cmp(f, EC + src + '.html', shallow=False): probs.append('%s : la copie diffère de sa source %s' % (nom, src))
    else:
        av = rd(T + 'avant/%s/%s.html' % (dos, nom))
        t0 = re.search(r'<title>.*?</title>', av, re.S).group(0); t1 = re.search(r'<title>.*?</title>', nv, re.S).group(0)
        if t0 != t1: probs.append('%s : <title> changé' % nom)
        ia, inn = coupe(av, dos), coupe(sans_style(nv), dos)
        if sans_bande(av[:ia]) != sans_bande(sans_style(nv)[:inn]): probs.append('%s : HTML avant la vue différent' % nom)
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
        if sorte == 'fond':
            if '<div class="voile' not in av or '<div class="voile' not in nv: probs.append('%s : fenêtre absente' % nom)
            else:
                if av[av.index('<div class="voile'):] != nv[nv.index('<div class="voile'):]: probs.append('%s : fenêtre et fin de page changées' % nom)
                if av[av.index('</div></main></div><div class="voile'):] != nv[nv.index('</div></main></div><div class="voile'):]: probs.append('%s : fin du main changée' % nom)
            if 'clair-k' in nv[nv.index('<main'):].split('<div class="voile')[0]: probs.append('%s : bloc ajouté au fond (note « En clair »)' % nom)
        rel = '%s/%s.html' % (dos, nom)
        for lib in sorted(liens.get(nom, set()) | departs.get(rel, set())):
            if lib not in nv and H.escape(lib) not in nv and H.escape(lib, quote=False) not in nv: probs.append('%s : libellé de lien « %s » absent' % (nom, lib))
    for v in ('clair-1280', 'clair-390', 'sombre-1280', 'sombre-390'):
        im = EC + '%s/%s-%s.webp' % (dos, nom, v)
        if not os.path.isfile(im): probs.append('%s : image %s absente' % (nom, v)); continue
        if os.path.getmtime(im) + 1 < os.path.getmtime(f): probs.append('%s : image %s plus ancienne que la page' % (nom, v))
        try: Image.open(im).load()
        except Exception as e: probs.append('%s : image %s illisible (%s)' % (nom, v, e))
print('verifier.py :', len(probs), 'problèmes' if len(probs) > 1 else 'problème')
for p in probs: print(' -', p)
