import sys, re, os, json, glob, filecmp
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24d')
from lib24 import *
W = R + 'etude-w20/'
LISTE = [('images-module-17', n, 'principale', None) for n in P17] + [('images-module-26b', 'F14.11a-R17.1-tva-preparee', 'copie', ('images-module-17', 'R17.1-tva-preparee'))]
probs = []
def sans_bande(s): return ASIDE.sub('', s)
def corps(s):
    s = sans_bande(s)
    s = re.sub(r'<style.*?</style>|<script.*?</script>', '', s, flags=re.S)
    return H.unescape(re.sub(r'<[^>]+>', ' ', s[s.index('<main'):])).replace('\u202f', ' ').replace('\xa0', ' ')
CIT = re.compile(r'\(?[\w-]+\.md l\. \d+(?: (?:à|et) l\. \d+)?\)?|\(charges-et-tva\.md\)')
def nombres(s):
    t = CIT.sub(' ', corps(s))
    out = set()
    for m in re.finditer(r'\d+(?: \d{3})*(?:,\d+)?', t):
        out.add(m.group(0).replace(' ', ''))
    return out
def regles(bande_li):
    return set(re.findall(r'([\w-]+\.md l\. \d+)', bande_li))
liens = []
for f in glob.glob(W + 'lots/*liens*.json'):
    try: liens += json.load(open(f))
    except Exception: pass
departs = []
for f in glob.glob(W + 'lots/W*.json'):
    if 'liens' in f: continue
    try: d = json.load(open(f))
    except Exception: continue
    if isinstance(d, dict):
        for e in d.get('ecrans', []): departs.append(e.get('depart', {}))
for dos, nom, sorte, src in LISTE:
    f = EC + dos + '/' + nom + '.html'
    nv = open(f, encoding='utf-8').read()
    if sorte == 'copie':
        if not filecmp.cmp(f, EC + src[0] + '/' + src[1] + '.html', shallow=False): probs.append('%s : copie différente de sa source' % nom)
    else:
        av = open(T + 'avant/' + dos + '/' + nom + '.html', encoding='utf-8').read()
        t0 = re.search(r'<title>.*?</title>', av, re.S).group(0); t1 = re.search(r'<title>.*?</title>', nv, re.S).group(0)
        if t0 != t1: probs.append('%s : <title> changé' % nom)
        if sans_bande(av[:fin_tete(av)]) != sans_bande(nv[:fin_tete(nv)]): probs.append('%s : HTML avant la vue différent' % nom)
        ba = ASIDE.search(av).group(0); bn = ASIDE.search(nv).group(0)
        la = ba.split('<li>')[1:]; ln = bn.split('<li>')[1:]
        if not ln[0].startswith('<b>Corrigé le 21/12/2026</b>'): probs.append('%s : ligne « Corrigé » pas en tête' % nom)
        if len(ln) != len(la) + 1: probs.append('%s : bande : %d lignes, attendu %d' % (nom, len(ln), len(la) + 1))
        manq = regles(' '.join(la)) - regles(' '.join(ln[1:]))
        if manq: probs.append('%s : règles de la bande perdues : %s' % (nom, sorted(manq)))
        if ln[1:] != la and [x for x in ln[1:]] != [x for x in la]: probs.append('%s : lignes de la bande changées' % nom)
        manq = nombres(av) - nombres(nv)
        if manq: probs.append('%s : nombres de l’ancienne page absents : %s' % (nom, sorted(manq)))
        hors = sans_bande(nv)
        if re.search(r'magasin', corps(nv), re.I): probs.append('%s : « magasin » à l’écran' % nom)
        if re.search(r'(?<![\w-])(?:Ajout|Correction proposée|Nouvel écran|Modernisé|Corrigé le)(?![\w-])', corps(nv)): probs.append('%s : marque de travail à l’écran' % nom)
        for c in re.findall(r'class="([^"]*)"', hors):
            if {'ajout', 'ajout-col', 'ajout-ligne', 'correction'} & set(c.split()) or any(x.startswith('correction--') for x in c.split()): probs.append('%s : classe de marque' % nom); break
        if re.search(r'data-etiquette=', hors): probs.append('%s : data-etiquette' % nom)
        if re.search(r'\.md l\. \d', corps('<main>' + nv[fin_tete(nv):])): probs.append('%s : citation de règle à l’écran' % nom)
    for e in liens:
        if e.get('page') == nom and not (H.escape(e['libelle']) in nv or e['libelle'] in nv or H.escape(e['libelle'], quote=False) in nv): probs.append('%s : libellé « %s » absent' % (nom, e['libelle']))
    for dp in departs:
        if dp.get('chemin') == dos + '/' + nom + '.html' and dp.get('libelle') and not (dp['libelle'] in nv or H.escape(dp['libelle']) in nv or H.escape(dp['libelle'], quote=False) in nv): probs.append('%s : depart.libelle « %s » absent' % (nom, dp['libelle']))
    for v in ('clair-1280', 'clair-390', 'sombre-1280', 'sombre-390'):
        im = EC + dos + '/%s-%s.webp' % (nom, v)
        if not os.path.isfile(im) or os.path.getmtime(im) + 1 < os.path.getmtime(f): probs.append('%s : image %s absente ou plus ancienne que la page' % (nom, v))
print(len(probs), 'problème(s)' if probs else 'problème')
for p in probs: print(' -', p)
