"""Vérification indépendante du tour 4 (reprise de l'outil des tours 2 et 3) : a-commiter.txt et git status, lecture seule.

- chaque ligne existe, unique, aucun fichier gelé ;
- chaque fichier changé de git status (-uall) est dans la liste, ou classé (explication) ;
- chaque page html de la liste : ses quatre captures existent et sont dans la liste ; captures plus vieilles que la page ;
- pages changées au tour 2 (pages-changees-tour2.txt) et C5 : quatre captures plus récentes que la page.
"""
import collections
import os
import re
import subprocess

R = '/tmp/claude-0/s/776445562285/scratchpad/'
M = R + 'maquette/'
W = R + 'etude-w20/travail/W26/'
VERIF1 = W + 'relecture-finale/verif/'

lignes = [l.rstrip('\n') for l in open(W + 'a-commiter.txt', encoding='utf8')]
lignes_ne = [l for l in lignes if l.strip()]
print('a-commiter.txt :', len(lignes), 'lignes ;', len(lignes_ne), 'non vides ; uniques :', len(set(lignes_ne)))
absentes = [l for l in lignes_ne if not os.path.exists(M + l)]
print('lignes absentes du disque :', len(absentes), absentes[:5])


def gele(p):
    b = os.path.basename(p)
    return (b.startswith('depart-') or b == 'm01.js' or b == 'piliqi-demo.html' or '/maquette-et-cahier/maquette/' in '/' + p
            or p.startswith('maquette-et-cahier/maquette/') or re.search(r'cahier[-_/ ]?(6|7)\b|cahier/(6|7)', p) is not None)


geles = [l for l in lignes_ne if gele(l)]
print('lignes gelées :', len(geles), geles[:5])

st = subprocess.run(['git', '-C', M, 'status', '--porcelain', '-uall', '-z'], capture_output=True, text=True,
                    env=dict(os.environ, GIT_OPTIONAL_LOCKS='0')).stdout
entrees = [e for e in st.split('\0') if e]
changes = []
i = 0
while i < len(entrees):
    e = entrees[i]
    code, chemin = e[:2], e[3:]
    if code.startswith('R') or code.startswith('C'):
        i += 1
    changes.append((code, chemin))
    i += 1
print('git status -uall :', len(changes), 'fichiers changés ;', collections.Counter(c for c, _ in changes))
liste = set(lignes_ne)
hors = [(c, p) for c, p in changes if p not in liste]
classes = collections.Counter()
exemples = collections.defaultdict(list)
for c, p in hors:
    if p.startswith('maquette-et-cahier/etudes/travail-en-cours/'):
        k = 'copie de sauvegarde (etudes/travail-en-cours)'
    elif p.startswith('maquette-et-cahier/en-cours/essai-factures-recues/'):
        k = 'prototype essai-factures-recues'
    elif p.startswith('maquette-et-cahier/etudes/controles/'):
        k = 'cache des contrôles'
    else:
        k = 'AUTRE (%s)' % c.strip()
    classes[k] += 1
    exemples[k].append(p)
print('changés hors de la liste :', len(hors), dict(classes))
for k, v in exemples.items():
    if k.startswith('AUTRE'):
        for p in v:
            print('   ', k, p)
pas_changes = [l for l in lignes_ne if l not in {p for _, p in changes}]
print('lignes de la liste non changées dans git :', len(pas_changes), pas_changes[:10])
mod_hors = [(c, p) for c, p in hors if 'M' in c]
print('fichiers suivis modifiés (M) hors de la liste :', len(mod_hors), mod_hors[:10])

# captures
VARS = ['-clair-1280.webp', '-clair-390.webp', '-sombre-1280.webp', '-sombre-390.webp']
pages = [l for l in lignes_ne if l.endswith('.html') and '/images-module-' in l and not l.endswith('/index.html')]
sans, incompletes, hors_liste, vieilles = [], [], [], []
for p in pages:
    base = p[:-5]
    caps = [base + v for v in VARS]
    ex = [c for c in caps if os.path.exists(M + c)]
    if not ex:
        sans.append(p)
        continue
    if len(ex) < 4:
        incompletes.append((p, len(ex)))
    hl = [c for c in ex if c not in liste]
    if hl:
        hors_liste.append((p, hl))
    tp = os.path.getmtime(M + p)
    v = [c for c in ex if os.path.getmtime(M + c) < tp]
    if v:
        vieilles.append((p, len(v), tp))
print('pages html de la liste :', len(pages), '; sans capture :', len(sans), sans[:5], '; incomplètes :', len(incompletes),
      incompletes[:5])
print('captures existantes hors de la liste :', len(hors_liste), hors_liste[:5])
print('pages aux captures plus vieilles que la page :', len(vieilles))
t2 = [l.strip() for l in open(W + 'finitions-tour2/pages-changees-tour2.txt') if l.strip()]
t2 = ['maquette-et-cahier/en-cours/' + p if not p.startswith('maquette-et-cahier') else p for p in t2]
c5 = 'maquette-et-cahier/en-cours/images-module-14/E14.1-fenetre-ajouter-une-charge-expert-comptable-declare.html'
pb = []
for p in t2 + [c5]:
    if p not in liste:
        pb.append(('page hors liste', p))
    tp = os.path.getmtime(M + p)
    for v in VARS:
        c = p[:-5] + v
        if not os.path.exists(M + c):
            pb.append(('capture absente', c))
        elif os.path.getmtime(M + c) < tp:
            pb.append(('capture plus vieille', c))
        elif c not in liste:
            pb.append(('capture hors liste', c))
print('pages du tour 2 (+ C5) :', len(t2) + 1, '; problèmes :', len(pb), pb[:10])
vt2 = [x for x in vieilles if x[0] in set(t2)]
print('dont pages du tour 2 aux captures vieilles :', len(vt2))
# pages aux captures vieilles : changées après la vérification 1 ?
v1 = os.path.getmtime(VERIF1 + '../verification.md')
apres_v1 = [x for x in vieilles if x[2] > v1]
print('pages aux captures vieilles changées après la vérification 1 (%s) :' % v1, len(apres_v1), [x[0] for x in apres_v1][:10])
open('/dev/shm/verif-tour4/captures-vieilles.txt', 'w').write('\n'.join('%s %d' % (p, n) for p, n, _ in vieilles) + '\n')

# tour 3 : pages changées au tour 3 (premier passage 10, second passage 30 fichiers dont la galerie 15)
t3 = [l.strip() for l in open(W + 'avant-finitions-tour3/pages-tour3.txt') if l.strip()]
t3 += [l.strip() for l in open(W + 'avant-finitions-tour3/lot2/pages-lot2.txt') if l.strip()]
t3 = ['maquette-et-cahier/en-cours/' + p for p in t3]
print('fichiers du tour 3 :', len(t3), '; uniques :', len(set(t3)))
pb3 = []
n_img = 0
for p in t3:
    if p not in liste:
        pb3.append(('page hors liste', p))
    if p.endswith('/index.html'):
        continue
    tp = os.path.getmtime(M + p)
    for v in VARS:
        c = p[:-5] + v
        if not os.path.exists(M + c):
            pb3.append(('capture absente', c))
        elif os.path.getmtime(M + c) < tp:
            pb3.append(('capture plus vieille', c))
        elif c not in liste:
            pb3.append(('capture hors liste', c))
        else:
            n_img += 1
print('pages du tour 3 : images plus récentes et listées :', n_img, '; problèmes :', len(pb3), pb3[:10])
vt3 = [x for x in vieilles if x[0] in set(t3)]
print('pages du tour 3 aux captures vieilles :', len(vt3))
# tour 4 : les 8 pages du tour (finitions-tour4/pages-tour4.txt)
t4 = ['maquette-et-cahier/en-cours/' + l.strip() for l in open(W + 'finitions-tour4/pages-tour4.txt') if l.strip()]
print('pages du tour 4 :', len(t4), '; uniques :', len(set(t4)))
pb4 = []
n4 = 0
for p in t4:
    if p not in liste:
        pb4.append(('page hors liste', p))
    tp = os.path.getmtime(M + p)
    for v in VARS:
        c = p[:-5] + v
        if not os.path.exists(M + c):
            pb4.append(('capture absente', c))
        elif os.path.getmtime(M + c) < tp:
            pb4.append(('capture plus vieille', c))
        elif c not in liste:
            pb4.append(('capture hors liste', c))
        else:
            n4 += 1
print('pages du tour 4 : images plus récentes et listées :', n4, '; problèmes :', len(pb4), pb4[:10])
vt4 = [x for x in vieilles if x[0] in set(t4)]
print('pages du tour 4 aux captures vieilles :', len(vt4))
lz = 'maquette-et-cahier/en-cours/images-module-1d/LISEZMOI-ECH-W26b.md'
print('LISEZMOI-ECH-W26b.md dans la liste :', lz in liste)
for cr in ('corrections-tour3.md', 'corrections-tour4.md'):
    ct = os.path.getmtime(W + 'relecture-finale/' + cr)
    apres = [l for l in lignes_ne if os.path.getmtime(M + l) > ct]
    print('lignes de la liste plus récentes que %s :' % cr, len(apres), apres[:5])
