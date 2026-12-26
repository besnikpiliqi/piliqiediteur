# W24s : « Comptable au quotidien » sous Inès B. devient « Collaboratrice comptable » (equipe-du-cabinet.md l. 25),
# sur les écrans dessinés par Claude (N, F, R) et leurs copies ; les écrans d'origine (E) et les copies « depart- » restent tels quels.
import os, re, shutil, json, sys
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
ICI = os.path.dirname(os.path.abspath(__file__)) + '/'
VIEUX = '<b>Inès B.</b><small>Comptable au quotidien</small>'
NEUF = '<b>Inès B.</b><small>Collaboratrice comptable</small>'
T_VIEUX = 'title="Inès B. · Comptable au quotidien"'
T_NEUF = 'title="Inès B. · Collaboratrice comptable"'
LIGNE = ('<li><b>Changé</b> · « Comptable au quotidien » sous Inès B. devient « Collaboratrice comptable » : '
         'c’est le nom de son rôle dans le dossier (equipe-du-cabinet.md l. 25).</li>')

def bande(s):
    m = re.search(r'<aside[^>]*class="annotation[^"]*"[^>]*>', s)
    a = m.start(); b = s.index('</aside>', a) + 8
    return a, b

def hors_bande(s):
    a, b = bande(s); return s[:a] + s[b:]

def est_origine(p):
    n = os.path.basename(p)
    return n.startswith('E') or n.startswith('depart-') or re.match(r'images-module-[0-9a-z]+-E\d', n) is not None or n == 'index.html'

pages = [l.strip()[2:] for l in open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/w24s-liste.txt')]
faites = []
for p in pages:
    if est_origine(p):
        continue
    f = EC + p
    s = open(f, encoding='utf-8').read()
    if 'Comptable au quotidien' not in hors_bande(s):
        if os.path.exists(ICI + 'avant/' + p.replace('/', '__')):
            faites.append(p); print('déjà fait', p)
        continue
    sauve = ICI + 'avant/' + p.replace('/', '__')
    if not os.path.exists(sauve):
        shutil.copy2(f, sauve)
    a, b = bande(s)
    corps = s[:a] + '\x00' + s[b:]
    n = corps.count(VIEUX) + corps.count(T_VIEUX)
    corps = corps.replace(VIEUX, NEUF).replace(T_VIEUX, T_NEUF)
    if 'Comptable au quotidien' in corps:
        print('RESTE', p); sys.exit(1)
    bd = s[a:b]
    if LIGNE not in bd:
        i = re.search(r'<ul[^>]*class="annotation__liste"[^>]*>', bd).start(); j = bd.index('</ul>', i)
        bd = bd[:j] + LIGNE + bd[j:]
    s2 = corps.replace('\x00', bd)
    open(f, 'w', encoding='utf-8').write(s2)
    faites.append(p); print('fait', p, n)
json.dump(faites, open(ICI + 'pages.json', 'w'), ensure_ascii=False, indent=1)
print(len(faites), 'pages')
