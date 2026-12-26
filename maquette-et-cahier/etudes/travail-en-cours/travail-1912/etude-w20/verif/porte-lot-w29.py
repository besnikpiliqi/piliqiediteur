"""Porte de la vague A : lots/W29a.json à lots/W29j.json (le propriétaire vend d'office) et la part de lots/W27i.json en vague A.

Lancer : flock /tmp/claude-0/s/776445562285/scratchpad/etude-w20/verif/porte.lock python3 -I porte-lot-w29.py
Sortie : travail/W29-proprietaire-vend/o-porte-lot-w29.txt ; code 1 s'il reste un problème, une page à dessiner,
une page à retirer ou un lien à relier.
Option de lecture : --lot <id> (W29a à W29j, ou W27i) n'affiche que les lignes de ce lot (identifiant d'entrée, chemin ou nom
de page, variante figée, page retirée et ses clés dans le moteur), puis, à part, les lignes qui ne sont d'aucun lot ; elle ne
change ni les contrôles, ni le fichier de sortie (toujours complet), ni le code de sortie.
Options d'essai (jamais pour la porte officielle) : --superpose DIR (pages lues d'abord dans DIR, puis dans la maquette),
--avant DIR (racine des copies « avant » au lieu de etude-w20/), --rapports DIR, --sortie FICHIER, --empreintes FICHIER,
--absentes FICHIER (chemins de la maquette, un par ligne, lus comme absents : essai de l'état après les retraits).

A. Montants : aucun montant n'est calculé ; un montant écrit dans un « doit apparaître » est refusé.
B. Consignes, justes avant le dessin :
   - conservation : chaque page vivante de vague A (recouvrements.tsv) et chaque variante à corriger est dans un seul lot,
     chaque variante figée est nommée (figees et exclus) ; W29 : 162 pages vivantes, 48 variantes, 29 figées ; W27i : 14 entrées ;
   - page pas encore dessinée : chaque « doit disparaître » est sur la page, aucun « doit apparaître » n'y est, le menu est
     menu_avant et n'est pas menu_cible, chaque ligne de bande à ôter est dans la bande, aucun texte de bande à faire apparaître
     ni aucun HTML exigé n'y est déjà ; toute mention « … moi-même ici » de la page (texte, bande, attribut) est visée ;
   - raison : cite une règle dont la ligne existe ; ligne « Changé » proposée : cite une règle de la raison, jamais la case ;
     chaque « questions.md Qn » cité existe ; menu_cible a « Caisse » en tête de « Ventes » ;
   - liens : lots/W29-liens.json est une liste de {page, libelle, cible "<partie>:<page>"} vers des pages qui restent ; chaque
     lien du moteur de la maquette cliquable vers une page retirée a sa cible dans ce fichier ou son bouton ôté dans un lot ;
     aucune page de la maquette hors des lots ne lie une page retirée ; les variantes figées ne changent pas (empreintes).
C. Pages corrigées (copie « avant » dans travail/W29-proprietaire-vend/avant/<lot>/, ou travail/W27/avant/W27i/) : page changée,
   « doit disparaître » absent, « doit apparaître » présent, menu = menu_cible, « Caisse » en tête de « Ventes » pour un
   propriétaire, aucune mention « … moi-même ici » dans tout le HTML, bande avec une nouvelle ligne « Changé » qui cite une
   règle de la raison, lignes de bande ôtées ou présentes, HTML exigé présent, aucun lien vers une page retirée.
D. Liens et documents : une fois une page retirée, chaque document de DOCS (TEXTES.md et LISEZMOI.md des modules 1, 1b, 2, 06 et 22,
   MODULE-1.md, LISEZMOI.md et remise.json des remises p1-p2 ; questions.md Q27) est lisible, ne nomme plus aucune page
   retirée et ne contient plus « … moi-même ici ».
E. Contrôles de l'écran des pages corrigées (hors index) : ni marque de travail ni data-etiquette hors de la bande,
   ni « magasin », ni citation de règle ou de question hors de la bande, quatre images webp plus récentes que la page,
   alertes du rapport.
F. Reste à retirer : pages que W29 retire, encore dans la maquette.
G. Reste à relier : liens du moteur de la maquette cliquable (décisions, reliure, index des pages) qui mènent encore à une
   page retirée (lecture seule : le moteur se relie après le dessin). Les clés des pages retirées viennent de leurs chemins,
   unies à celles des sources.json actuels.
"""
import csv
import hashlib
import html
import json
import os
import re
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
W = R + 'etude-w20/'
V = W + 'travail/ecrans-vagues/'
MOTEUR = R + 'maquette-cliquable/moteur/'
REGLES = '/home/user/piliqiediteur/.claude/rules/'
QUESTIONS = V + 'questions.md'
RECOUV = V + 'recouvrements.tsv'
LOTS_W29 = ['W29' + x for x in 'abcdefghij']
LOTS = LOTS_W29 + ['W27i']
SORTIE = W + 'travail/W29-proprietaire-vend/o-porte-lot-w29.txt'
EMPREINTES = V + 'empreintes-w29-avant-dessin.json'
RAPPORTS = R + 'dessin-1d/'
SUPERPOSE = None
ABSENTES = set()
AVANT = W
ATTENDU_W29 = (162, 48, 29)
ATTENDU_W27I = 14
DOCS = ['images-module-2/TEXTES.md', 'images-module-1/LISEZMOI.md', 'images-module-1b/LISEZMOI.md', 'images-module-2/LISEZMOI.md',
        'images-module-06/LISEZMOI.md', 'images-module-22/LISEZMOI.md', 'MODULE-1.md', 'images-remises-p1-p2/LISEZMOI.md',
        'images-remises-p1-p2/remise.json']
LOT_AFFICHE = None

args = sys.argv[1:]
while args:
    a = args.pop(0)
    if a in ('--superpose', '--avant', '--rapports', '--sortie', '--empreintes', '--absentes', '--lot') and args:
        v_ = args.pop(0)
        if a == '--lot':
            LOT_AFFICHE = v_
        elif a == '--absentes':
            ABSENTES = {x.strip() for x in open(v_, encoding='utf-8') if x.strip()}
        elif a == '--superpose':
            SUPERPOSE = v_.rstrip('/') + '/'
        elif a == '--avant':
            AVANT = v_.rstrip('/') + '/'
        elif a == '--rapports':
            RAPPORTS = v_.rstrip('/') + '/'
        elif a == '--sortie':
            SORTIE = v_
        else:
            EMPREINTES = v_
    else:
        print('option inconnue : %s' % a)
        sys.exit(2)

BANDE = re.compile(r'<aside\b[^>]*\bclass="annotation"[^>]*>.*?</aside>', re.S)
NAV = re.compile(r'<nav\b[^>]*(?:class="side|id="side"|aria-label="Menu principal")[^>]*>(.*?)</nav>', re.S)
MARQ = re.compile(r'class="([^"]*)"')
MAUV = {'ajout', 'ajout-col', 'ajout-ligne', 'correction', 'correction--ligne', 'correction--bloc', 'correction--suite'}
CASE = 'moi-même ici'
probs = {k: [] for k in 'ABCDE'}
a_dessiner, a_retirer, a_relier = [], [], []
dessinees = {'C': 0, 'D': 0, 'E': 0}


def n(s):
    s = (s or '').replace('\u2019', "'").replace('\u00a0', ' ').replace('\u202f', ' ').replace('\u2009', ' ')
    return re.sub(r'\s+', ' ', s).strip()


def chemin_page(c):
    """Page lue d'abord dans le dossier superposé (essai), puis dans la maquette."""
    if SUPERPOSE and os.path.isfile(SUPERPOSE + c):
        return SUPERPOSE + c
    return EC + c


def existe(c):
    return c not in ABSENTES and os.path.isfile(chemin_page(c))


def lire(f):
    with open(f, encoding='utf-8', errors='replace') as h:
        return h.read()


def visible(s):
    t = BANDE.sub(' ', s)
    t = re.sub(r'<script\b.*?</script>', ' ', t, flags=re.S)
    t = re.sub(r'<style\b.*?</style>', ' ', t, flags=re.S)
    t = re.sub(r'<head\b.*?</head>', ' ', t, flags=re.S)
    t = re.sub(r'<!--.*?-->', ' ', t, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    return ' ' + n(html.unescape(t)) + ' '


def tx(x):
    return n(html.unescape(re.sub(r'<[^>]+>', ' ', x)))


def lignes_bande(s):
    m = BANDE.search(s)
    if not m:
        return []
    return [tx(x) for x in re.findall(r'<li\b[^>]*>(.*?)</li>', m.group(0), re.S)]


def texte_bande(s):
    return ' ' + n(' '.join(lignes_bande(s))) + ' '


def html_entier(s):
    return n(html.unescape(s))


def menus(s):
    """Chaque menu principal de la page : titres de groupe « #… », entrées ; le pied « Règles fiscales … » ôté."""
    out = []
    for corps in NAV.findall(s):
        m = [('#' + tx(b)) if b else tx(a) for a, b in re.findall(r'class="nl"[^>]*>(.*?)</span>|class="ng"[^>]*>(.*?)</div>', corps, re.S)]
        out.append([x for x in m if not x.startswith('Règles fiscales')])
    return out


def empreinte(f):
    return hashlib.sha256(open(f, 'rb').read()).hexdigest()


def caisse_en_tete(m):
    return '#Ventes' not in m or (m.index('#Ventes') + 1 < len(m) and m[m.index('#Ventes') + 1] == 'Caisse')


# ---------------------------------------------------------------------------------------------- lecture des lots
donnees = {}
for lot in LOTS:
    try:
        donnees[lot] = json.load(open(W + 'lots/%s.json' % lot, encoding='utf-8'))
    except (OSError, ValueError) as e:
        probs['B'].append('lots/%s.json illisible : %s' % (lot, e))
for lot, d in donnees.items():
    if d.get('vague') != 'A':
        probs['B'].append('%s : le lot n’est pas marqué « vague A »' % lot)
    if lot in LOTS_W29:
        for k in ('lot', 'objet', 'apres_le_lot', 'copies_avant', 'regle_des_pages_vivantes', 'ecrans', 'pages_a_corriger', 'pages_a_retirer', 'exclus'):
            if k not in d:
                probs['B'].append('%s : champ « %s » absent' % (lot, k))
        nv = len([e for e in d.get('pages_a_corriger', []) if e.get('sorte') in ('page vivante', 'index')])
        if not 10 <= nv <= 25:
            probs['B'].append('%s : %d pages vivantes (de 10 à 25 attendues)' % (lot, nv))

if LOT_AFFICHE is not None and LOT_AFFICHE not in LOTS:
    print('lot inconnu : %s (attendu : %s)' % (LOT_AFFICHE, ', '.join(LOTS)))
    sys.exit(2)
ENTREES = [(lot, e) for lot, d in donnees.items() for e in d.get('pages_a_corriger', [])]
RETIRES = [r_['chemin'] for d in donnees.values() for r_ in d.get('pages_a_retirer', [])]
NOMS_RETIRES = sorted({os.path.basename(c)[:-5] for c in RETIRES}, key=len, reverse=True)
RE_RETIRE = re.compile(r'(?:href|src)="[^"]*?(?<![\w.-])(' + '|'.join(map(re.escape, NOMS_RETIRES)) + r')(?:\.html|-(?:clair|sombre)-\d+\.webp)') if NOMS_RETIRES else None


def avant_de(lot, e):
    return AVANT + donnees[lot]['copies_avant'] + e['chemin'].replace('/', '__')


def dessinee(lot, e):
    return os.path.isfile(avant_de(lot, e))


# ---------------------------------------------------------------------------------------------- A. montants
MONTANT = re.compile(r'(?<![\d,])(?<!\d )\d{1,3}(?: \d{3})*,\d{2}(?!\d)')
PERMIS = set()
for lot, e in ENTREES:
    for a in e.get('doit_apparaitre', []):
        for m in MONTANT.findall(n(a['texte'])):
            if m not in PERMIS:
                probs['A'].append('%s : montant %s dans « doit apparaître », ni calculé ni permis' % (e['id'], m))

# ---------------------------------------------------------------------------------------------- outils
REGLES_LUES = {}


def lignes_regle(fichier):
    if fichier not in REGLES_LUES:
        REGLES_LUES[fichier] = len(lire(REGLES + fichier).split('\n')) if os.path.isfile(REGLES + fichier) else 0
    return REGLES_LUES[fichier]


EN_COURS_MD = {'donnees-fixes-des-images.md'}


def citations(texte, ident, gr):
    for fic, suite in re.findall(r'([\w-]+\.md),? ((?:l\. \d+(?:,| et)? ?)+)', texte):
        if fic in EN_COURS_MD:
            nb = len(lire(EC + fic).split('\n'))
        else:
            nb = lignes_regle(fic)
        if not nb:
            probs[gr].append('%s : cite %s, fichier de règles inconnu' % (ident, fic))
            continue
        for ligne in re.findall(r'\d+', suite):
            if int(ligne) > nb:
                probs[gr].append('%s : cite %s l. %s, au-delà de sa fin (%d lignes)' % (ident, fic, ligne, nb))


def regles_de(texte):
    out = set()
    for fic, suite in re.findall(r'([\w-]+\.md),? ((?:l\. \d+(?:,| et)? ?)+)', texte):
        for ligne in re.findall(r'\d+', suite):
            out.add((fic, ligne))
    return out


QUESTIONS_NUM = set(re.findall(r'^## (Q\d+)\.', lire(QUESTIONS), re.M)) if os.path.isfile(QUESTIONS) else set()


def questions_citees(texte, ident):
    for bloc in re.findall(r'questions\.md ((?:Q\d+(?:, | et )?)+)', texte):
        for q in re.findall(r'Q\d+', bloc):
            if q not in QUESTIONS_NUM:
                probs['B'].append('%s : cite questions.md %s, absente de questions.md' % (ident, q))


SANS_RAPPORT = set()


def rapport_de(lot):
    try:
        return json.load(open(RAPPORTS + 'ECH-%s/rapport-cumule.json' % lot, encoding='utf-8'))
    except (OSError, ValueError):
        if lot not in SANS_RAPPORT:
            SANS_RAPPORT.add(lot)
            probs['E'].append('%s : page dessinée, mais dessin-1d/ECH-%s/rapport-cumule.json absent ou illisible' % (lot, lot))
        return {}


def controle_ecran(nom, chemin, s, rap):
    hors = BANDE.sub('', s)
    for c in MARQ.findall(hors):
        if MAUV & set(c.split()):
            probs['E'].append('%s : marque de travail à l’écran : class="%s"' % (nom, c))
            break
    if re.search(r'data-etiquette="(Ajout|Correction proposée|Nouvel écran|Nouveau|Changé|Retiré)"', hors):
        probs['E'].append('%s : étiquette de travail (data-etiquette) à l’écran' % nom)
    vis = visible(s)
    if re.search(r'\bmagasins?\b', vis, re.I):
        probs['E'].append('%s : le mot « magasin » à l’écran' % nom)
    if re.search(r'\.md\b|\(Q\d+(\.\d+)*\)|\bQW?\d+-\d+\b', vis):
        probs['E'].append('%s : citation de règle ou de question à l’écran (hors de la bande)' % nom)
    for v_ in ('clair-1280', 'clair-390', 'sombre-1280', 'sombre-390'):
        im = os.path.join(os.path.dirname(chemin), '%s-%s.webp' % (nom, v_))
        if not os.path.isfile(im):
            probs['E'].append('%s : image absente %s' % (nom, v_))
        elif os.path.getmtime(im) + 2 < os.path.getmtime(chemin):
            probs['E'].append('%s : image %s plus vieille que la page (recapturer)' % (nom, v_))
    for a in rap.get(nom, []):
        if re.search(r'contraste|trop haute', a, re.I) or (re.search(r'défilement de côté|hors de l.écran', a, re.I) and re.match(r'\[(light|dark) 1280\]', a)):
            probs['E'].append('%s : alerte %s' % (nom, a[:160]))


def mentions_case(s, e):
    """Mentions « … moi-même ici » de la page que les consignes de l'entrée ne visent pas (avant le dessin)."""
    out = []
    v = visible(s)
    for x in e.get('doit_disparaitre', []):
        v = v.replace(x['texte'], ' ')
    if CASE in v:
        i = v.index(CASE)
        out.append('texte visible : « …%s… »' % v[max(0, i - 60):i + 20].strip())
    for li in lignes_bande(s):
        if CASE in li and not any(n(x['texte']) in n(li) for x in e.get('bande_doit_disparaitre', [])):
            out.append('bande : « %s… »' % li[:80])
    brut = html_entier(s).count(CASE)
    compte = visible(s).count(CASE) + texte_bande(s).count(CASE) + len(e.get('attributs_a_corriger', []))
    if brut != compte:
        out.append('%d mention(s) dans le HTML pour %d visée(s) (texte, bande, attributs)' % (brut, compte))
    return out


# ---------------------------------------------------------------------------------------------- B. conservation
vivantes_a, variantes_a, figees_a = {}, {}, {}
with open(RECOUV, encoding='utf-8') as h:
    for row in csv.DictReader(h, delimiter='\t'):
        if row['vague'] != 'A':
            continue
        cles = [x for x in ('W29', 'W27i') if x in row['lots']]
        vivantes_a[row['page_vivante']] = cles
        for x in row['variantes_a_corriger'].split(';'):
            if x.strip():
                variantes_a[x.strip()] = row['page_vivante']
        for x in row['variantes_figees'].split(';'):
            if x.strip():
                figees_a[x.strip()] = row['page_vivante']
vues = {}
for lot, e in ENTREES:
    vues.setdefault(e['chemin'], []).append(lot)
for c, ls in vues.items():
    if len(ls) > 1:
        probs['B'].append('%s : page dans plusieurs entrées (%s)' % (c, ', '.join(ls)))
    if c not in vivantes_a and c not in variantes_a:
        probs['B'].append('%s (%s) : page qui n’est ni vivante ni variante à corriger de vague A dans recouvrements.tsv' % (c, ls[0]))
for c, cles in vivantes_a.items():
    if c not in vues:
        probs['B'].append('%s : page vivante de vague A dans aucun lot' % c)
    elif ('W27i' in vues[c]) != ('W27i' in cles):
        probs['B'].append('%s : page vivante dans le lot %s, alors que recouvrements.tsv dit %s' % (c, vues[c][0], '+'.join(cles)))
for c, viv in variantes_a.items():
    if c not in vues:
        probs['B'].append('%s : variante à corriger de %s dans aucun lot' % (c, viv))
    elif viv in vues and vues[c][0] != vues[viv][0]:
        probs['B'].append('%s : variante dans %s, sa page vivante dans %s' % (c, vues[c][0], vues[viv][0]))
nommees = {fg for _, e in ENTREES for fg in e.get('figees', [])}
exclues = {x['chemin'] for d in donnees.values() for x in d.get('exclus', []) if isinstance(x, dict) and 'chemin' in x}
for c, viv in figees_a.items():
    if c not in nommees:
        probs['B'].append('%s : variante figée de %s, absente des champs « figees »' % (c, viv))
    if vues.get(viv, [''])[0] in LOTS_W29 and c not in exclues:
        probs['B'].append('%s : variante figée de %s, absente des « exclus » de son lot' % (c, viv))
for c in vues:
    if c in nommees:
        probs['B'].append('%s : à la fois corrigée et figée' % c)
w29 = [e for lot, e in ENTREES if lot in LOTS_W29]
compte = (len([e for e in w29 if e.get('sorte') in ('page vivante', 'index')]), len([e for e in w29 if e.get('sorte') == 'variante à corriger']),
          len({fg for e in w29 for fg in e.get('figees', [])}))
if compte != ATTENDU_W29:
    probs['B'].append('W29 : %d pages vivantes, %d variantes, %d figées (attendu %d, %d, %d)' % (compte + ATTENDU_W29))
if len(donnees.get('W27i', {}).get('pages_a_corriger', [])) != ATTENDU_W27I:
    probs['B'].append('W27i : %d entrées en vague A (attendu %d)' % (len(donnees.get('W27i', {}).get('pages_a_corriger', [])), ATTENDU_W27I))

# ---------------------------------------------------------------------------------------------- B, C. pages corrigées
anciennes = json.load(open(EMPREINTES, encoding='utf-8')) if os.path.isfile(EMPREINTES) else {}
notees = {}


def garde(c, ident):
    if not existe(c):
        probs['B'].append('%s : variante figée absente %s' % (ident, c))
        return
    notees[c] = empreinte(chemin_page(c))
    if anciennes.get(c) not in (None, notees[c]):
        probs['C'].append('%s : la variante figée %s a changé (elle ne se touche pas)' % (ident, c))


for lot, e in ENTREES:
    ident = e['id']
    c = e['chemin']
    index = c.endswith('/index.html')
    if not existe(c):
        probs['B'].append('%s : page à corriger absente %s' % (ident, c))
        continue
    p = chemin_page(c)
    s = lire(p)
    for fg in e.get('figees', []):
        garde(fg, ident)
    textes = json.dumps({k: e.get(k) for k in ('raison', 'ce_qui_change', 'ligne_changee_proposee', 'bande_doit_disparaitre', 'who')}, ensure_ascii=False)
    questions_citees(textes, ident)
    raison = e.get('raison', '')
    if not regles_de(raison):
        probs['B'].append('%s : la raison ne cite aucune règle' % ident)
    citations(raison, ident, 'B')
    for li in e.get('ligne_changee_proposee', []):
        if not li.startswith('Changé · '):
            probs['B'].append('%s : ligne proposée qui ne commence pas par « Changé · »' % ident)
        if CASE in li:
            probs['B'].append('%s : ligne proposée qui nomme la case' % ident)
        if not regles_de(li) & regles_de(raison):
            probs['B'].append('%s : ligne proposée qui ne cite aucune règle de la raison : %s' % (ident, li[:90]))
        citations(li, ident, 'B')
    if lot in LOTS_W29 and not index and not e.get('ligne_changee_proposee'):
        probs['B'].append('%s : aucune ligne « Changé » proposée' % ident)
    cible = e.get('menu_cible')
    if cible and not caisse_en_tete(cible):
        probs['B'].append('%s : le menu cible n’a pas « Caisse » en tête de « Ventes »' % ident)
    if not dessinee(lot, e):
        v = visible(s)
        bt = texte_bande(s)
        for x in e.get('doit_disparaitre', []):
            if x['texte'] not in v:
                probs['B'].append('%s : consigne fausse, « %s » n’est pas sur %s' % (ident, x['texte'], c))
        for x in e.get('doit_apparaitre', []):
            if x['texte'] in v:
                probs['B'].append('%s : consigne fausse, « %s » est déjà sur %s' % (ident, x['texte'], c))
        if cible:
            ms = menus(s)
            if not ms:
                probs['B'].append('%s : menu cible donné, mais la page n’a pas de menu' % ident)
            for m in ms:
                if m != e.get('menu_avant'):
                    probs['B'].append('%s : le menu de la page n’est plus menu_avant (consigne à refaire)' % ident)
                if m == cible:
                    probs['B'].append('%s : le menu de la page est déjà le menu cible' % ident)
        for x in e.get('bande_doit_disparaitre', []):
            if n(x['texte']) not in bt:
                probs['B'].append('%s : « %s » n’est pas dans la bande' % (ident, x['texte']))
        for x in e.get('bande_doit_apparaitre', []):
            if n(x['texte']) in bt:
                probs['B'].append('%s : « %s » est déjà dans la bande' % (ident, x['texte']))
        for t in e.get('html_doit_contenir', []):
            if n(t) in html_entier(s):
                probs['B'].append('%s : « %s » est déjà dans le HTML' % (ident, t))
        if e.get('bande_a_creer') and BANDE.search(s):
            probs['B'].append('%s : « bande à créer », mais la page a une bande' % ident)
        for x in mentions_case(s, e):
            probs['B'].append('%s : mention de la case sans consigne, %s' % (ident, x))
        notees[c] = empreinte(p)
        a_dessiner.append('%s %s (copie avant absente : %s)' % (ident, c, avant_de(lot, e)[len(AVANT):]))
        continue
    # ------------------------------------------------------------------ C. la page est dessinée
    dessinees['C'] += 1
    sa = lire(avant_de(lot, e))
    va, v = visible(sa), visible(s)
    bt = texte_bande(s)
    for x in e.get('doit_disparaitre', []):
        if x['texte'] not in va:
            probs['B'].append('%s : consigne fausse, « %s » n’était pas sur la copie avant' % (ident, x['texte']))
        if x['texte'] in v:
            probs['C'].append('%s : « %s » est encore sur la page' % (ident, x['texte']))
    for x in e.get('doit_apparaitre', []):
        if x['texte'] not in v:
            probs['C'].append('%s : « %s » n’est pas sur la page' % (ident, x['texte']))
    if sa == s:
        probs['C'].append('%s : page identique à sa copie avant' % ident)
    if CASE in html_entier(s):
        probs['C'].append('%s : « %s » reste dans le HTML de la page (texte, bande ou attribut)' % (ident, CASE))
    ms = menus(s)
    if cible:
        if not ms:
            probs['C'].append('%s : la page n’a plus de menu' % ident)
        for m in ms:
            if m != [n(x) for x in cible]:
                en_trop = [x for x in m if x not in cible]
                manquent = [x for x in cible if x not in m]
                probs['C'].append('%s : menu différent du menu cible (en trop : %s ; manquent : %s%s)' % (
                    ident, ', '.join(en_trop) or '—', ', '.join(manquent) or '—', '' if en_trop or manquent else ' ; ordre différent'))
    if e.get('who', '').startswith('Propriétaire'):
        for m in ms:
            if not caisse_en_tete(m):
                probs['C'].append('%s : « Caisse » n’est pas en tête de « Ventes » dans le menu du propriétaire' % ident)
    if RE_RETIRE:
        for m_ in RE_RETIRE.finditer(s):
            probs['C'].append('%s : lien vers la page retirée %s' % (ident, m_.group(1)))
    for t in e.get('html_doit_contenir', []):
        if n(t) not in html_entier(s):
            probs['C'].append('%s : « %s » absent du HTML' % (ident, t))
    if index:
        continue
    for x in e.get('bande_doit_disparaitre', []):
        if n(x['texte']) in bt:
            probs['C'].append('%s : « %s » est encore dans la bande' % (ident, x['texte']))
    for x in e.get('bande_doit_apparaitre', []):
        if n(x['texte']) not in bt:
            probs['C'].append('%s : « %s » n’est pas dans la bande' % (ident, x['texte']))
    m = BANDE.search(s)
    if not m:
        probs['C'].append('%s : pas de bande <aside class="annotation">' % ident)
    else:
        citations(m.group(0), ident, 'C')
        ma = BANDE.search(sa)
        if len(re.findall(r'>\s*Changé\s*<', m.group(0))) <= len(re.findall(r'>\s*Changé\s*<', ma.group(0) if ma else '')):
            probs['C'].append('%s : la bande n’a pas de nouvelle ligne « Changé »' % ident)
        attendues = regles_de(raison)
        if attendues and not attendues & regles_de(tx(m.group(0))):
            probs['C'].append('%s : la bande ne cite aucune des règles de son entrée (%s)' % (ident, raison[:120]))
    dessinees['E'] += 1
    controle_ecran(e['page'], p, s, rapport_de(lot))

fusion = dict(anciennes)
for k_, v_ in notees.items():
    fusion.setdefault(k_, v_)
json.dump(fusion, open(EMPREINTES, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)

# ---------------------------------------------------------------------------------------------- B. pages hors des lots qui lient une page retirée
dans_lots = {e['chemin'] for _, e in ENTREES}
retires_set = set(RETIRES)
if RE_RETIRE:
    for racine, _, fichiers in os.walk(EC):
        for f in fichiers:
            if not f.endswith('.html') or f.startswith('depart-'):
                continue
            c = os.path.relpath(os.path.join(racine, f), EC)
            if c in dans_lots or c in retires_set:
                continue
            s = lire(chemin_page(c))
            for m_ in RE_RETIRE.finditer(s):
                probs['B'].append('%s : lien vers la page retirée %s, hors de tout lot' % (c, m_.group(1)))

# ---------------------------------------------------------------------------------------------- B. liens de la maquette cliquable
try:
    liens = json.load(open(W + 'lots/W29-liens.json', encoding='utf-8'))
except (OSError, ValueError) as e:
    liens = []
    probs['B'].append('lots/W29-liens.json illisible : %s' % e)
cles_retirees = set()
fichier_de_cle = {}


def cle_du_chemin(c):
    """Clé « partie:page » que le moteur donne à un chemin de la maquette, même si la page n'est plus dans ses données."""
    dossier, nom = os.path.split(c[:-len('.html')])
    if dossier == 'images-module-1d':
        m = re.match(r'^(?:images-module-(\d+[a-z]?(?:-exemples)?)|images-remises-p1-p2)-(.+)$', nom)
        return '%s:%s' % (m.group(1) or '1', m.group(2)) if m else None
    if dossier == 'images-remises-p1-p2':
        return '1:%s' % nom
    m = re.match(r'^images-module-(.+)$', dossier)
    return '%s:%s' % (m.group(1), nom) if m else None


# clés prises dans les chemins retirés (et non dans les seuls sources.json actuels, qui ne les ont plus après la reliure)
for c in RETIRES:
    k_ = cle_du_chemin(c)
    if k_ is None:
        probs['B'].append('page retirée sans clé de la maquette cliquable : %s' % c)
        continue
    cles_retirees.add(k_)
    fichier_de_cle.setdefault(k_, c)
for f in sorted(os.listdir(MOTEUR + 'parties')):
    sf = MOTEUR + 'parties/%s/sources.json' % f
    if os.path.isfile(sf):
        for page, fichier in json.load(open(sf, encoding='utf-8')).items():
            if fichier.startswith(EC) and fichier[len(EC):] in retires_set:
                cles_retirees.add('%s:%s' % (f, page))
                fichier_de_cle['%s:%s' % (f, page)] = fichier[len(EC):]


def pages_partie(p):
    fi = MOTEUR + 'parties/%s/inventaire.json' % p
    if not os.path.isfile(fi):
        return set()
    return {x['page'] for x in json.load(open(fi, encoding='utf-8'))['pages']}


couverts = set()
if not isinstance(liens, list):
    probs['B'].append('lots/W29-liens.json : ce n’est pas une liste')
    liens = []
for l_ in liens:
    if not isinstance(l_, dict) or not all(k in l_ for k in ('page', 'libelle', 'cible')):
        probs['B'].append('W29-liens : entrée sans page, libelle et cible : %s' % str(l_)[:100])
        continue
    if not re.fullmatch(r'[\w.-]+:[\w.-]+', l_['cible']):
        probs['B'].append('W29-liens : cible « %s » qui n’est pas « <partie>:<page> »' % l_['cible'])
        continue
    if l_['cible'] in cles_retirees:
        probs['B'].append('W29-liens : %s mène à une page retirée (%s)' % (l_['page'], l_['cible']))
    p2, pg2 = l_['cible'].split(':')
    if pg2 not in pages_partie(p2):
        probs['B'].append('W29-liens : cible %s absente de la maquette cliquable' % l_['cible'])
    couverts.add((l_.get('partie'), l_['page'], l_.get('index_avant_dessin')))
for d in donnees.values():
    for b_ in d.get('boutons_otes', []):
        couverts.add((b_['partie'], b_['page'], b_['index_avant']))


def cle_cible(p, c):
    if not c:
        return None
    return c.split('|')[0] if ':' in c else '%s:%s' % (p, c.split('|')[0])


parties = [f for f in sorted(os.listdir(MOTEUR + 'parties')) if os.path.isdir(MOTEUR + 'parties/' + f)]
for p in parties:
    fd = MOTEUR + 'parties/%s/decisions.json' % p
    if not os.path.isfile(fd):
        continue
    dd_ = json.load(open(fd, encoding='utf-8'))
    for x in dd_.get('elements', []):
        source = '%s:%s' % (p, x.get('page'))
        cc = cle_cible(p, x.get('cible_hors') or x.get('cible'))
        if source in cles_retirees:
            a_relier.append('parties/%s/decisions.json : élément #%s de la page retirée %s' % (p, x.get('index'), source))
            continue
        if cc in cles_retirees:
            a_relier.append('parties/%s/decisions.json : %s #%s « %s » mène encore à %s' % (p, x.get('page'), x.get('index'), x.get('libelle', ''), cc))
            if (p, x.get('page'), x.get('index')) not in couverts:
                probs['B'].append('moteur : %s #%s « %s » mène à %s, sans cible dans W29-liens.json ni bouton ôté' % (source, x.get('index'), x.get('libelle', ''), cc))
    for x in dd_.get('regles', []):
        cc = cle_cible(p, x.get('cible_hors') or x.get('cible'))
        if cc in cles_retirees:
            a_relier.append('parties/%s/decisions.json : règle « %s » mène encore à %s' % (p, x.get('cle'), cc))
            if not any(l_.get('partie') == p and x.get('cle', '#') in l_.get('decision_a_changer', '') for l_ in liens if isinstance(l_, dict)):
                probs['B'].append('moteur : règle « %s » de la partie %s mène à %s, sans cible dans W29-liens.json' % (x.get('cle'), p, cc))
rel = json.load(open(MOTEUR + '_reliure.json', encoding='utf-8')).get('liens', {})
for p, pages in rel.items():
    for page, els in pages.items():
        if '%s:%s' % (p, page) in cles_retirees:
            a_relier.append('_reliure.json : liens de la page retirée %s:%s' % (p, page))
            continue
        for i, c_ in els.items():
            cc = cle_cible(p, c_)
            if cc in cles_retirees:
                a_relier.append('_reliure.json : %s:%s #%s mène encore à %s' % (p, page, i, cc))
                if (p, page, int(i)) not in couverts:
                    probs['B'].append('moteur : _reliure %s:%s #%s mène à %s, sans cible dans W29-liens.json ni bouton ôté' % (p, page, i, cc))
glob_ = json.load(open(MOTEUR + 'parties/_global.json', encoding='utf-8'))
for k_ in sorted(cles_retirees):
    if k_ in glob_:
        a_relier.append('parties/_global.json : la page retirée %s y est encore' % k_)

# ---------------------------------------------------------------------------------------------- D. documents ; F. retraits
for c in RETIRES:
    if existe(c):
        a_retirer.append('%s (encore dans la maquette ; le coordinateur la retire après le dessin de son lot)' % c)
partis = [os.path.basename(c)[:-5] for c in RETIRES if not existe(c)]
if partis:
    dessinees['D'] += 1
    racines = sorted({re.sub(r'^images-(?:module-1|remises-p1-p2)-', '', nom) for nom in partis})
    for doc in DOCS:
        if not existe(doc):
            probs['D'].append('%s : document absent' % doc)
            continue
        t = lire(chemin_page(doc))
        if doc.endswith('.json'):
            try:
                t = json.dumps(json.loads(t), ensure_ascii=False)
            except ValueError as e:
                probs['D'].append('%s : JSON illisible (%s)' % (doc, e))
                continue
        for racine in racines:
            if re.search(r'(?<![\w-])%s(?![\w-])' % re.escape(racine), t):
                probs['D'].append('%s : nomme encore la page retirée %s' % (doc, racine))
        t_ = n(html.unescape(t))
        if CASE in t_:
            i = t_.index(CASE)
            probs['D'].append('%s : décrit encore la case, %d mention(s) « … moi-même ici » (première : « …%s… »)' % (
                doc, t_.count(CASE), t_[max(0, i - 50):i + 15]))

# ---------------------------------------------------------------------------------------------- sortie
lignes = []
total = 0
titres = (('A', 'Montants'), ('B', 'Consignes justes avant le dessin'), ('C', 'Pages corrigées'), ('D', 'Liens et documents'), ('E', 'Écrans'))
for k, titre in titres:
    note = ''
    if k in dessinees and not dessinees[k] and not probs[k]:
        note = ' (pas encore dessiné)'
    lignes.append('== %s. %s : %d problème(s)%s' % (k, titre, len(probs[k]), note))
    lignes += ['   ' + x for x in probs[k]]
    total += len(probs[k])
lignes.append('== Reste à dessiner : %d page(s) (pas encore dessiné)' % len(a_dessiner))
lignes += ['   ' + x for x in a_dessiner]
lignes.append('== F. Reste à retirer (coordinateur) : %d page(s)' % len(a_retirer))
lignes += ['   ' + x for x in a_retirer]
lignes.append('== G. Reste à relier (maquette cliquable, après le dessin) : %d lien(s)' % len(a_relier))
lignes += ['   ' + x for x in a_relier]
total += len(a_dessiner) + len(a_retirer) + len(a_relier)
lignes.append('TOTAL : %d (dont %d à dessiner, %d à retirer et %d à relier)' % (total, len(a_dessiner), len(a_retirer), len(a_relier)))
os.makedirs(os.path.dirname(SORTIE), exist_ok=True)
open(SORTIE, 'w', encoding='utf-8').write('\n'.join(lignes) + '\n')


def jetons_du_lot(lot):
    """Ce qui désigne une ligne du lot : identifiants d'entrée, chemins et noms de page, variantes figées, pages retirées et leurs
    clés « partie:page » dans le moteur, et le nom du lot lui-même (ligne du rapport de captures)."""
    d = donnees.get(lot, {})
    j = {lot}
    for e in d.get('pages_a_corriger', []):
        j.update(x for x in (e.get('id'), e.get('chemin'), e.get('page')) if x)
        j.update(e.get('figees', []))
    for r_ in d.get('pages_a_retirer', []):
        j.add(r_['chemin'])
        j.update(k_ for k_, c_ in fichier_de_cle.items() if c_ == r_['chemin'])
    return j


def du_lot(ligne, jetons):
    return any(re.search(r'(?<![\w./:-])%s(?![\w-])' % re.escape(x), ligne) for x in jetons)


if LOT_AFFICHE is None:
    print('\n'.join(l_ for l_ in lignes if l_.startswith('==') or l_.startswith('TOTAL')))
else:
    a_moi = jetons_du_lot(LOT_AFFICHE)
    autres = set().union(*(jetons_du_lot(x) for x in LOTS))
    sans_lot = []
    sortie_lot = ['(lot %s seul ; fichier complet : %s)' % (LOT_AFFICHE, SORTIE)]
    for l_ in lignes:
        if l_.startswith('==') or l_.startswith('TOTAL'):
            sortie_lot.append(l_)
        elif du_lot(l_, a_moi):
            sortie_lot.append(l_)
        elif not du_lot(l_, autres):
            sans_lot.append(l_)
    sortie_lot.append('== Lignes qui ne sont d’aucun lot : %d' % len(sans_lot))
    sortie_lot += sans_lot
    print('\n'.join(sortie_lot))
sys.exit(1 if total else 0)
