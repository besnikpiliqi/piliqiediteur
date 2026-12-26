# Porte d'un lot W20 : python3 -I porte-w20.py <lot>
# Vérifie les pages nouvelles du lot, leurs images, leur bande, l'absence de marques de travail,
# les liens de leurs boutons (aucun nouvel écran manquant), le LISEZMOI et les fichiers suivis.
import json, os, re, sys, subprocess, html
R = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
W = R + 'etude-w20/'
lot = sys.argv[1]
probs, avert = [], []
def P(m): probs.append(m)
def A(m): avert.append(m)
data = json.load(open(W + 'lots/%s.json' % lot))
ecrans = data['ecrans']
pages = {}  # nom -> (dossier, ecran)
for e in ecrans:
    d = EC + e['dossier'] + '/'
    if not os.path.isfile(d + e['page_nouvelle'] + '.html'):
        P('%s : page nouvelle absente : %s/%s.html' % (e['id'], e['dossier'], e['page_nouvelle']))
        continue
    pages[e['page_nouvelle']] = (e['dossier'], e)
    for f in sorted(os.listdir(d)):
        if f.startswith(e['page_nouvelle'] + '-apres') and f.endswith('.html'):
            pages[f[:-5]] = (e['dossier'], e)
def trouve(cible):
    if ':' not in cible: return False
    p, n = cible.split(':', 1)
    if n in pages: return True
    return os.path.isfile(EC + 'images-module-%s/%s.html' % (p, n)) or os.path.isfile(EC + 'images-module-1d/images-module-%s-%s.html' % (p, n))
MARQ = re.compile(r'class="([^"]*)"')
MAUV = {'ajout', 'ajout-col', 'ajout-ligne', 'correction', 'correction--ligne', 'correction--bloc', 'correction--suite'}
try:
    rap = json.load(open(R + 'dessin-1d/ECH-%s/rapport-cumule.json' % lot))
except Exception:
    rap = {}
for n, (dos, e) in pages.items():
    f = EC + dos + '/' + n + '.html'
    s = open(f, encoding='utf-8').read()
    if e.get('raccord') and n == e['page_nouvelle']:
        # page existante reprise par raccord (copie W20 retirée) : déjà passée à sa propre porte
        continue
    dep = EC + e['depart']['chemin']
    t = re.search(r'<title>(.*?)</title>', s, re.S)
    if not t: P('%s : pas de <title>' % n)
    elif os.path.isfile(dep):
        t0 = re.search(r'<title>(.*?)</title>', open(dep, encoding='utf-8').read(), re.S)
        if t0 and t0.group(1).strip() == t.group(1).strip(): P('%s : <title> resté celui de la page de départ' % n)
    m = re.search(r'<aside class="annotation"[^>]*>(.*?)</aside>', s, re.S)
    if not m: P('%s : pas de bande <aside class="annotation">' % n)
    else:
        lis = re.findall(r'<li>(.*?)</li>', m.group(1), re.S)
        if not lis or 'marque--nouveau' not in lis[0] or 'Nouvel écran' not in lis[0]:
            P('%s : la première ligne de la bande n’est pas « Nouvel écran »' % n)
        elif not re.search(r'\.md l\. \d', m.group(1)) and not n.endswith(tuple('-apres' + x for x in ('', '-2', '-3'))):
            A('%s : la bande ne cite aucune règle (fichier .md l. n)' % n)
    hors = re.sub(r'<aside class="annotation".*?</aside>', '', s, flags=re.S)
    for c in MARQ.findall(hors):
        mauv = MAUV & set(c.split())
        if mauv: P('%s : marque de travail à l’écran : class="%s"' % (n, c)); break
    if re.search(r'data-etiquette="(Ajout|Correction proposée|Nouvel écran|Nouveau|Changé|Retiré)"', hors):
        P('%s : étiquette de travail (data-etiquette) à l’écran' % n)
    for v in ('clair-1280', 'clair-390', 'sombre-1280', 'sombre-390'):
        im = EC + dos + '/%s-%s.webp' % (n, v)
        if not os.path.isfile(im): P('%s : image absente %s' % (n, v))
        elif os.path.getmtime(im) + 2 < os.path.getmtime(f): P('%s : image %s plus vieille que la page (recapture)' % (n, v))
    for a in rap.get(n, []):
        if 'contraste' in a: P('%s : alerte %s' % (n, a[:160]))
        elif 'TROP HAUTE' in a: P('%s : alerte %s' % (n, a[:160]))
# liens
try:
    liens = json.load(open(W + 'lots/%s-liens.json' % lot))
    if not isinstance(liens, list): P('liens : pas un tableau'); liens = []
except FileNotFoundError:
    P('liens : fichier %s-liens.json absent' % lot); liens = []
except Exception as ex:
    P('liens : JSON illisible (%s)' % ex); liens = []
cibles = set()
for i, l in enumerate(liens):
    if not isinstance(l, dict) or not {'page', 'libelle', 'cible'} <= set(l):
        P('liens[%d] : il faut page, libelle, cible' % i); continue
    if l['page'] not in pages: P('liens[%d] : page %s hors du lot' % (i, l['page'])); continue
    c = l['cible']
    if c in ('depart', 'affichage'): continue
    if not trouve(c): P('liens[%d] : cible introuvable %s (%s)' % (i, c, l['libelle'])); continue
    cibles.add(c.split(':', 1)[1])
    s = open(EC + pages[l['page']][0] + '/' + l['page'] + '.html', encoding='utf-8').read()
    lib = l['libelle'].strip()
    if lib and html.escape(lib, quote=False) not in s and lib not in s and html.escape(lib) not in s:
        P('liens[%d] : libellé « %s » absent de %s' % (i, lib[:60], l['page']))
for n in pages:
    # une page nouvelle nommée « -apres » s'ouvre depuis le bouton de sa page de départ (relié à l'intégration), pas depuis une page du lot
    if re.search(r'-apres(-\d+)?$', n) and n not in cibles and n != pages[n][1]['page_nouvelle']: P('%s : page d’après qu’aucun lien du lot n’ouvre' % n)
# LISEZMOI
lz = EC + 'images-module-1d/LISEZMOI-ECH-%s.md' % lot
if not os.path.isfile(lz): P('LISEZMOI absent')
else:
    t = open(lz, encoding='utf-8').read()
    if '| Id | Dossier | Page | Titre | Compte | Sorte | Ce qui se montre | Règles |' not in t: P('LISEZMOI : en-tête du tableau inexact')
    for n in pages:
        if not re.search(r'\|\s*%s\s*\|' % re.escape(n), t): P('LISEZMOI : pas de ligne pour %s' % n)
# fichiers suivis changés
st = subprocess.run(['git', '-C', R + 'maquette', 'status', '--porcelain'], capture_output=True, text=True).stdout
deps = {'maquette-et-cahier/en-cours/' + e['depart']['chemin'] for e in ecrans}
for l in st.splitlines():
    if l.startswith('??'): continue
    p = l[3:]
    if p in deps: P('page de départ changée : %s' % p)
    else: A('fichier suivi changé (peut-être un autre lot) : %s' % p)
print('Porte W20, lot %s : %d pages nouvelles, %d liens' % (lot, len(pages), len(liens)))
for m in probs: print('PROBLÈME :', m)
for m in avert[:40]: print('avertissement :', m)
print('%d problème%s, %d avertissement%s' % (len(probs), '' if len(probs) < 2 else 's', len(avert), '' if len(avert) < 2 else 's'))
open(W + 'verif/o-porte-%s.txt' % lot, 'w').write('\n'.join(['%d problème(s)' % len(probs)] + probs + avert))
