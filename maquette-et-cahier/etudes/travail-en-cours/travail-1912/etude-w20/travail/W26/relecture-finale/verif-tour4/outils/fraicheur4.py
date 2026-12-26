"""Vérification du tour 4 (W26) : fraîcheur de l'assemblage publie-tout et a-publier-v21.json, texte servi des pages des
tours 2, 3 et 4, onglet « Livre de police » servi, correction du voile dans page.html et essai.html. Lecture seule."""
import base64
import glob
import gzip
import hashlib
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from texte import texte  # noqa: E402

MC = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/'
PT = MC + 'publie-tout/'
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W26/'


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


man = json.load(open(PT + 'manifeste.json'))
cache = {}


def servi(nn, page):
    if nn not in cache:
        d = json.load(open(PT + man['parties'][nn]['fichier']))
        cache[nn] = json.loads(gzip.decompress(base64.b64decode(d['z'])))
    noms = [x[0] for x in man['parties'][nn]['pages']]
    return cache[nn][noms.index(page)] if page in noms else None


# 1. a-publier-v21.json
etat = json.load(open(MC + 'etat-publie-publie-tout.json'))
fichiers = [x['path'] for x in json.load(open(PT + 'fichiers.json'))]
diff = sorted(f for f in fichiers if etat.get(f) != sha(PT + f))
ap = sorted(x['path'] for x in json.load(open(MC + 'a-publier-v21.json')))
print('1. fichiers.json :', len(fichiers), '; différents de l’état publié :', len(diff), '; a-publier-v21.json :', len(ap),
      '; identiques :', diff == ap)
print('   dans la liste seulement :', sorted(set(ap) - set(diff)), '; changés hors de la liste :', sorted(set(diff) - set(ap)))
hors_suivi = sorted(os.path.relpath(p, PT) for p in glob.glob(PT + '**', recursive=True)
                    if os.path.isfile(p) and os.path.relpath(p, PT) not in set(fichiers))
print('   fichiers de publie-tout hors de fichiers.json :', hors_suivi, '; suivis par l’état publié :',
      [f for f in hors_suivi if f in etat])
for f in ('donnees/21.json', 'donnees/22.json'):
    print('   %s dans a-publier : %s' % (f, f in ap))

# 2. fraîcheur
t_ass = min(os.path.getmtime(p) for p in glob.glob(PT + '**', recursive=True) if os.path.isfile(p))
t_ass_max = max(os.path.getmtime(p) for p in glob.glob(PT + '**', recursive=True) if os.path.isfile(p))
print('2. assemblage : du', t_ass, 'au', t_ass_max)
srcs = set()
for f in glob.glob(MC + 'moteur/parties/*/sources.json'):
    for page, chemin in json.load(open(f)).items():
        srcs.add(os.path.realpath(chemin))
plus = sorted(p for p in srcs if os.path.getmtime(p) > t_ass)
print('   sources des sources.json :', len(srcs), '; plus récentes que l’assemblage :', len(plus), plus[:5])
gal = glob.glob(EC + 'images-module-*/index.html')
print('   galeries :', len(gal), '; plus récentes :', [g for g in gal if os.path.getmtime(g) > t_ass])
mot = glob.glob(MC + 'moteur/*.py')
print('   moteur/*.py :', len(mot), '; plus récents :', [m for m in mot if os.path.getmtime(m) > t_ass])
sorties = glob.glob(MC + 'moteur/parties/*/sortie/*.html')
print('   moteur/parties/*/sortie/*.html :', len(sorties), '; plus récentes :', len([s for s in sorties if os.path.getmtime(s) > t_ass]))
rel = MC + 'moteur/_reliure.json'
print('   _reliure.json plus récent :', os.path.getmtime(rel) > t_ass)

# 3. correction du voile
for f in ('page.html', 'essai.html'):
    s = open(PT + f, encoding='utf8').read()
    print('3. %s : correction du voile présente : %s ; ancienne forme sans « return true » : %s'
          % (f, "var lv = t.closest('a[href]'); if (lv && lv !== g && g.contains(lv)) return false;" in s,
             'if (t === g){ e.preventDefault(); fermerFenetre(g); }' in s))
src_ass = open(MC + 'moteur/assembler.py', encoding='utf8').read()
print('   assembler.py porte la correction :', "var lv = t.closest('a[href]'); if (lv && lv !== g && g.contains(lv)) return false;" in src_ass)

# 4. texte servi des pages des tours 2, 3 et 4
src_vers = {}
for f in glob.glob(MC + 'moteur/parties/*/sources.json'):
    nn = f.split('/')[-2]
    for page, chemin in json.load(open(f)).items():
        src_vers.setdefault(os.path.realpath(chemin), []).append((nn, page))
listes = {
    'tour 4': [l.strip() for l in open(W + 'finitions-tour4/pages-tour4.txt') if l.strip()],
    'tour 3': [l.strip() for l in open(W + 'avant-finitions-tour3/pages-tour3.txt') if l.strip()]
    + [l.strip() for l in open(W + 'avant-finitions-tour3/lot2/pages-lot2.txt') if l.strip() and not l.strip().endswith('/index.html')],
    'tour 2': [l.strip() for l in open(W + 'finitions-tour2/pages-changees-tour2.txt') if l.strip()],
}
ONGLET = re.compile(r'''data-r='\{[^']*"x":"lp"[^']*\}'[^>]*>(Livre de police[^<]*(?:<span[^>]*>[^<]*</span>)?)\s*</(?:button|a)>''', re.S)
for k, pages in listes.items():
    ok, ecarts, non = 0, [], []
    for r in pages:
        r = r.replace('maquette-et-cahier/en-cours/', '')
        ch = os.path.realpath(EC + r)
        cibles = src_vers.get(ch, [])
        if not cibles:
            non.append(r)
            continue
        t, m, c, b = texte(ch)
        for nn, page in cibles:
            h = servi(nn, page)
            if h is None:
                non.append(r + ' (absente du manifeste)')
                continue
            t2, m2, c2, b2 = texte(None, h)
            c2 = re.sub(r' ?← Index de la partie \S+ Notes du dessin$', '', c2)
            if c == c2 and b == b2:
                ok += 1
            else:
                ecarts.append((r, nn, page, c == c2, b == b2))
            if k == 'tour 4':
                og = [' '.join(x.split()) for x in ONGLET.findall(h)]
                print('   servi %s:%s : onglet %s' % (nn, page, og))
    print('4. %s : %d pages ; servies et égales : %d ; écarts : %d %s ; non servies : %d %s'
          % (k, len(pages), ok, len(ecarts), ecarts[:5], len(non), non[:5]))

# 5. tout l'assemblage : aucun onglet « Livre de police » avec un nombre
DEBUT = re.compile(r'''data-r='\{[^']*"x":"lp"[^']*\}'[^>]*>Livre de police''')
n = 0
n_debut = 0
n_onglets = 0
for nn in man['parties']:
    d = json.load(open(PT + man['parties'][nn]['fichier']))
    for i, h in enumerate(json.loads(gzip.decompress(base64.b64decode(d['z'])))):
        if not isinstance(h, str):
            continue
        n_debut += len(DEBUT.findall(h))
        for og in ONGLET.findall(h):
            n_onglets += 1
            if re.search(r'<span', og):
                n += 1
                print('   onglet avec un nombre servi : %s %d %s' % (nn, i, ' '.join(og.split())))
print('5. onglets « Livre de police » servis : %d (éléments qui commencent ainsi : %d) ; avec un nombre : %d' % (n_onglets, n_debut, n))
