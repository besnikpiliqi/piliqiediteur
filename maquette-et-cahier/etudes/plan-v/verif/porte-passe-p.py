"""Porte de la passe P du plan V (palette au contraste AA, QM101 a) : la passe n'est faite que si tout passe.

Usage :
  python3 -I porte-passe-p.py                       lance controles/tout.py --date porte-P, puis vérifie tout
  python3 -I porte-passe-p.py --essai               avant la passe : vérifications 1 à 3 sur les pages calculées en mémoire
Options :
  --resultats <dossier>   lit des résultats déjà faits au lieu de lancer controles/tout.py
  --avant <dossier>       résultats d'avant la passe, pour les comptes (par défaut controles/resultats/2026-12-15-V0, lancement
                          des contrôles sur le commit de base 866d690c)

Base : commit 866d690c de la maquette ; liste figée de la passe : etude-v/scripts/passe-p-liste.json (palette_v.py) ; écrans de
la maquette unique sans page à part (aucun élément de la palette changé n'est rendu) : etude-v/scripts/passe-p-sans-page-a-part.json.
Vérifications :
  1. pages changées à leur place (« en_place », 2 553) : la page a changé ; ses lignes de bande d'avant sont identiques et dans le
     même ordre, suivies d'une seule ligne nouvelle, la ligne de la palette (palette_v.LIGNE), la dernière ; hors de la bande et des
     <style>, rien ne change ; dans les <style>, chaque morceau changé est une déclaration de la palette (« color » ou « background »
     en var(--…600) ou var(--…500) devenu var(--…700) ou var(--…400), « opacity:.72 » devenu « opacity:1 », règles sombres des
     liens et de « Parcourir » ajoutées) ; enfin la page est celle que palette_v.py calcule depuis la page du commit de base ;
  2. pages à part (« a_part », 219) : absente du commit de base, présente ; la passe change au moins une couleur montrée de
     l'écran (palette_v.changements_visibles) ; bande : « Correction proposée » d'abord, puis les lignes
     de la bande d'origine telles quelles et dans l'ordre, puis la ligne de la palette, la dernière ; hors de la bande (et du style
     « bande-c2 » qu'elle reçoit quand l'origine n'a pas de bande), la page est l'origine, au même titre et à la même description
     près, avec la palette seule changée (même vérification qu'en 1) ; et c'est la page que palette_v.py calcule ;
  2 bis. écrans sans page à part (181) : la passe n'y change aucune couleur montrée (palette_v.sans_changement_visible, sur la
     page du commit de base) ; ni leur page à part ni leurs copies ne sont dans la passe ;
  3. copies refaites (« copies », 1) : écran (texte hors de la bande) identique à celui de leur page à part ; HTML de la page à
     part hors bande, titre et description ; lignes de bande d'avant de la copie telles quelles et dans l'ordre, puis la ligne de
     la palette, la dernière ; et c'est la page que palette_v.py calcule ;
  4. les pages d'origine (219) et les écrans sans page à part (181) sont inchangés, et la page à part de ceux-ci est absente ; aucune autre page ni aucun autre fichier de EC n'est changé ou ajouté depuis le
     commit de base, hors images-module-1d/LISEZMOI-ECH-P.md (son en-tête et une ligne par page de la passe) et
     essai-factures-recues/ ;
  5. « palette_v.py compter » rend 0 page à faire et 0 signalement ; dans Chromium (scripts/js/fenetres.js, 1 280 et 390 px), sur
     chaque page de la passe qui montre une fenêtre ouverte, la fenêtre et la bande ne se recouvrent pas (8 pages où la fenêtre
     recouvrait déjà la bande au commit de base : avertissement) ; une page de FENETRES a, dans son style « bande-c2 », les règles
     de palette_v.regles_fenetre() à la place de celles du plan U ;
  6. contrôles officiels (controles/tout.py --date porte-P, résultats dans controles/resultats/porte-P/) : contraste à 0 ; aucun
     compte plus haut qu'avant la passe ; chaque page d'origine écartée, aucun écran sans page à part écarté comme « page à
     part », et chaque page à part suivie (pages-suivies.json), ou
     écartée comme copie identique d'une page suivie qui la contrôle (avertissement : pages.py ne range pas une page à part de
     images-remises-p1-p2 avant ses copies, ainsi PR1-postes-reconnus-bulle) ; aucun conflit du registre ; un compte du site
     public plus haut est un avertissement.
Sortie : l'écran et etude-v/verif/o-porte-P.txt ; code 0 si tout passe, 1 sinon. Se lance sous
flock /tmp/claude-0/s/776445562285/scratchpad/etude-v/verif/porte.lock, comme les portes des lots.
"""
import collections
import difflib
import html as H
import json
import os
import re
import subprocess
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad/'
DEPOT = R + 'maquette'
PREF = 'maquette-et-cahier/en-cours/'
EC = R + 'maquette/' + PREF
CTRL = R + 'controles/'
ICI = R + 'etude-v/verif/'
BASE = '866d690c'
V0 = CTRL + 'resultats/2026-12-15-V0'
HORS = re.compile(r'^essai-factures-recues/')
LISEZMOI = 'images-module-1d/LISEZMOI-ECH-P.md'
ENTETE = '| Dossier | Page | Compte | Façon | Ce qui change | Règles |'
sys.path.insert(0, R + 'etude-v/scripts')
import palette_v as P  # noqa: E402

pb, av = [], []


def arg(nom):
    for i, a in enumerate(sys.argv):
        if a == nom and i + 1 < len(sys.argv):
            return sys.argv[i + 1]
    return None


def git(*a):
    return subprocess.run(['git', '-C', DEPOT] + list(a), capture_output=True, text=True)


class Base:
    """Pages du commit de base, lues par un seul « git cat-file --batch »."""

    def __init__(self):
        self.p = subprocess.Popen(['git', '-C', DEPOT, 'cat-file', '--batch'], stdin=subprocess.PIPE, stdout=subprocess.PIPE)

    def __call__(self, rel):
        self.p.stdin.write(('%s:%s%s\n' % (BASE, PREF, rel)).encode())
        self.p.stdin.flush()
        tete = self.p.stdout.readline().decode().split()
        if len(tete) < 3 or tete[1] == 'missing':
            return None
        n = int(tete[2])
        data = self.p.stdout.read(n)
        self.p.stdout.read(1)
        return data.decode('utf-8')


base = Base()


ESSAI = {}
if '--essai' in sys.argv:
    # essai de la porte avant la passe : les pages de la passe sont lues dans le calcul de palette_v.py (rien n'est écrit), et
    # seules les vérifications 1 à 3 se font
    ESSAI.update({rel: v[0] for rel, v in P.calculer(P.liste())[0].items()})


def lire(rel):
    if rel in ESSAI:
        return ESSAI[rel]
    with open(EC + rel, encoding='utf-8') as f:
        return f.read()


def ns(s):
    return re.sub(r'\s+', ' ', (s or '').replace(' ', ' ').replace(' ', ' ')).strip()


def lis(txt):
    return [ns(x) for x in P.lis(txt)]


ASIDE = re.compile(r'<aside\b[^>]*\bclass="annotation[^"]*"[^>]*>.*?</aside>', re.S)
BANDE_C2 = re.compile(r'<style id="bande-c2">.*?</style>\n?', re.S)
STYLE = re.compile(r'(<style\b[^>]*>)(.*?)(</style>)', re.S | re.I)


def sans_bande(t):
    return ASIDE.sub('', t, count=1)


def hors_style(t):
    return STYLE.sub(lambda m: m.group(1) + m.group(3), t)


def styles(t):
    return [m.group(2) for m in STYLE.finditer(t)]


def ecran(txt):
    t = ASIDE.sub(' ', txt)
    t = re.sub(r'<(script|style|svg|title)\b.*?</\1>', ' ', t, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    return ns(H.unescape(t))


JETON = re.compile(r'[^{};]+|[{};]')
PERMIS_AVANT = re.compile(r'^\s*(?:(?:color|background)\s*:\s*var\(--(?:p|ok|wa|da|in)(?:600|500)\)|opacity:\.72)\s*$')
PERMIS_APRES = re.compile(r'^\s*(?:(?:color|background)\s*:\s*var\(--(?:p|ok|wa|da|in|g)(?:700|400)\)|opacity:1)\s*$')
SELECTEUR_AJOUTE = re.compile(r'^\s*(?:@media \(prefers-color-scheme:dark\)|:root\[data-theme="dark"\] \.(?:fi-lk(?:\.[\w-]+)?|fi-file b)'
                              r'|:root:not\(\[data-theme="light"\]\) \.(?:fi-lk(?:\.[\w-]+)?|fi-file b))\s*$')
DECL_AJOUTEE = re.compile(r'^\s*color\s*:\s*var\(--(?:p|ok|wa|da|g)400\)\s*$')


def styles_seule_palette(avant, apres):
    """Problème (texte) si les <style> diffèrent autrement que par les déclarations de la palette, sinon None."""
    sa, sp = styles(avant), styles(apres)
    if len(sa) != len(sp):
        return 'nombre de <style> changé'
    for a, p in zip(sa, sp):
        if a == p:
            continue
        # d'abord par règles (morceaux finis par « } »), puis jeton par jeton dans les seules règles changées : rapide
        ra, rp = re.split(r'(?<=\})', a), re.split(r'(?<=\})', p)
        for op0, a1, a2, b1, b2 in difflib.SequenceMatcher(None, ra, rp, autojunk=False).get_opcodes():
            if op0 == 'equal':
                continue
            x = jetons_seule_palette(JETON.findall(''.join(ra[a1:a2])), JETON.findall(''.join(rp[b1:b2])))
            if x:
                return x
    return None


def jetons_seule_palette(ja, jp):
    """Problème si des jetons CSS (« sélecteur », « { », « déclaration », « ; », « } ») changent autrement que par la palette."""
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, ja, jp, autojunk=False).get_opcodes():
        if op == 'equal':
            continue
        for x in ja[i1:i2]:
            if not PERMIS_AVANT.match(x):
                return 'style : « %s » retiré ou changé (pas une déclaration de la palette)' % x.strip()[:80]
        ajout = op == 'insert' or (i2 - i1) != (j2 - j1)
        for x in jp[j1:j2]:
            if x in '{};':
                if not ajout:
                    return 'style : « %s » changé' % x
                continue
            if PERMIS_APRES.match(x):
                continue
            if ajout and (SELECTEUR_AJOUTE.match(x) or DECL_AJOUTEE.match(x)):
                continue
            return 'style : « %s » ajouté (pas une déclaration de la palette)' % x.strip()[:80]
    return None


def seule_palette(avant, apres):
    """Problème si, hors de la bande, avant et après diffèrent autrement que par la palette."""
    a, p = sans_bande(avant), sans_bande(apres)
    if hors_style(a) != hors_style(p):
        return 'hors des <style> et de la bande, la page a changé'
    return styles_seule_palette(a, p)


L = P.liste()
EN_PLACE = L['en_place']
A_PART = L['a_part']
COPIES = L['copies']
SANS = json.load(open(R + 'etude-v/scripts/passe-p-sans-page-a-part.json', encoding='utf-8'))['ecrans']
LIGNE = ns(P.LIGNE[len('<li>'):-len('</li>')]) if P.LIGNE.startswith('<li>') else ns(P.LIGNE)
LIGNE_LI = lis('<aside class="annotation"><ul class="annotation__liste">' + P.LIGNE + '</ul></aside>')[0]

# ---------------------------------------------------------------- 1. pages changées à leur place
for rel in EN_PLACE:
    if rel not in ESSAI and not os.path.exists(EC + rel):
        pb.append('absente ' + rel)
        continue
    t, b = lire(rel), base(rel)
    if b is None:
        pb.append('absente du commit de base ' + rel)
        continue
    if t == b:
        pb.append('inchangée ' + rel)
        continue
    la, lp = lis(b), lis(t)
    if lp[:len(la)] != la:
        k = next((i for i, (x, y) in enumerate(zip(la, lp)) if x != y), min(len(la), len(lp)))
        pb.append('bande : ligne d’avant n° %d changée, retirée ou déplacée %s' % (k + 1, rel))
    elif len(lp) != len(la) + 1 or lp[-1] != LIGNE_LI:
        pb.append('bande : la ligne de la palette n’est pas la seule ligne nouvelle, la dernière ' + rel)
    bc_b, bc_t = BANDE_C2.search(b), BANDE_C2.search(t)
    x = seule_palette(BANDE_C2.sub('', b, count=1), BANDE_C2.sub('', t, count=1))
    if x:
        pb.append('%s : %s' % (x, rel))
    if bool(bc_b) != bool(bc_t):
        pb.append('style « bande-c2 » ajouté ou retiré ' + rel)
    elif bc_b:
        attendu = P.FENETRE_DU_PLAN_U.sub(lambda m: P.regles_fenetre(rel), bc_b.group(0), count=1) if rel in P.FENETRES else bc_b.group(0)
        if bc_t.group(0) != attendu:
            pb.append('style « bande-c2 » changé autrement que par les règles de la fenêtre ouverte (FENETRES) ' + rel)
    n, k = P.palette(b)
    n = P.FIN_BANDE.sub(lambda m: m.group(1) + P.LIGNE + m.group(2), n, count=1)
    if rel in P.FENETRES:
        n = P.FENETRE_DU_PLAN_U.sub(lambda m: P.regles_fenetre(rel), n, count=1)
    if n != t:
        pb.append('page différente du calcul de palette_v.py depuis le commit de base ' + rel)

# ---------------------------------------------------------------- 2. pages à part
textes_a_part = {}
for x in A_PART:
    o, rel = x['origine'], x['page']
    if base(rel) is not None:
        pb.append('page à part déjà dans le commit de base ' + rel)
    if rel not in ESSAI and not os.path.exists(EC + rel):
        pb.append('page à part absente ' + rel)
        continue
    t, ob = lire(rel), base(o)
    textes_a_part[o] = t
    if ob is None:
        pb.append('origine absente du commit de base ' + o)
        continue
    la, lp = lis(ob), lis(t)
    if (not lp or 'Correction proposée' not in lp[0] or lp[1:1 + len(la)] != la or len(lp) != len(la) + 2
            or lp[-1] != LIGNE_LI):
        pb.append('bande de la page à part : « Correction proposée », puis les lignes de l’origine telles quelles, puis la ligne de '
                  'la palette, la dernière ' + rel)
    t_cmp = t
    if not ASIDE.search(ob):
        t_cmp = re.sub(r'<style id="bande-c2">.*?</style>\n', '', t, count=1, flags=re.S)
        if t_cmp == t:
            pb.append('origine sans bande : style « bande-c2 » absent de la page à part ' + rel)
        elif BANDE_C2.search(t).group(0) != (P.STYLE_BANDE if rel not in P.FENETRES else
                                             P.STYLE_BANDE[:-len('</style>\n')] + P.style_fenetre(rel) + '</style>\n'):
            pb.append('style « bande-c2 » de la page à part différent de celui des pages à part de U (et des règles FENETRES) ' + rel)
    y = seule_palette(ob, t_cmp)
    if y:
        pb.append('%s : %s' % (y, rel))
    n, _, ch, _ = P.construire_a_part(o, ob)
    if n != t:
        pb.append('page à part différente du calcul de palette_v.py depuis l’origine du commit de base ' + rel)
    if not ch:
        pb.append('page à part sans couleur montrée qui change (sa place est dans passe-p-sans-page-a-part.json) ' + rel)

# ---------------------------------------------------------------- 2 bis. écrans sans page à part
DANS_LA_PASSE = set(EN_PLACE) | {x['page'] for x in A_PART} | {x['copie'] for x in COPIES}
for x in SANS:
    o = x['origine']
    ob = base(o)
    if ob is None:
        pb.append('écran sans page à part absent du commit de base ' + o)
        continue
    n, k, ch, pourquoi = P.construire_a_part(o, ob)
    if pourquoi is not None or ch:
        pb.append('écran sans page à part où la passe change une couleur montrée (%s) : %s' % (pourquoi or '%d paires' % len(ch), o))
    for f in [o, x['page_a_part_non_creee']] + x['copies_non_refaites']:
        if f in DANS_LA_PASSE or f in ESSAI:
            pb.append('écran sans page à part : %s est dans la passe' % f)

# ---------------------------------------------------------------- 3. copies refaites depuis leur page à part
TITRE = re.compile(r'<title>.*?</title>', re.S)
META = re.compile(r'<meta\b[^>]*name="description"[^>]*>')
for x in COPIES:
    rel, src, pap = x['copie'], x['source'], x['page_a_part']
    if not all(q in ESSAI or os.path.exists(EC + q) for q in (rel, pap)):
        pb.append('copie ou page à part absente ' + rel)
        continue
    t, cb, tp = lire(rel), base(rel), lire(pap)
    if cb is None:
        pb.append('copie absente du commit de base ' + rel)
        continue
    if ecran(t) != ecran(tp):
        pb.append('copie : écran différent de sa page à part %s ' % pap + rel)
    gab = lambda s: META.sub('', TITRE.sub('', sans_bande(s), count=1), count=1)
    if gab(t) != gab(tp):
        pb.append('copie : HTML différent de celui de sa page à part (hors bande, titre et description) ' + rel)
    tb = TITRE.search(cb)
    if tb and TITRE.search(t).group(0) != tb.group(0):
        pb.append('copie : titre changé ' + rel)
    la, lp = lis(cb), lis(t)
    if la:
        if lp[:len(la)] != la or len(lp) != len(la) + 1 or lp[-1] != LIGNE_LI:
            pb.append('copie : lignes de bande d’avant telles quelles, puis la ligne de la palette, la dernière ' + rel)
    elif lp != [LIGNE_LI]:
        pb.append('copie sans bande d’avant : sa bande n’a que la ligne de la palette ' + rel)
    n = P.construire_copie(cb, tp, base(src) or '')
    if n != t:
        pb.append('copie différente du calcul de palette_v.py ' + rel)

if ESSAI:
    print('essai de la porte (vérifications 1 à 3, pages calculées en mémoire) : %d pages ; %d problèmes' % (len(ESSAI), len(pb)))
    for l in pb[:60]:
        print('  PROBLÈME', l)
    sys.exit(1 if pb else 0)

# ---------------------------------------------------------------- 4. origines et autres fichiers inchangés
ORIGINES = {x['origine'] for x in A_PART} | {x['origine'] for x in SANS}
for o in sorted(ORIGINES):
    if os.path.exists(EC + o) and lire(o) != (base(o) or ''):
        pb.append('page d’origine modifiée ' + o)
for x in SANS:
    if os.path.exists(EC + x['page_a_part_non_creee']):
        pb.append('page à part créée pour un écran sans changement visible ' + x['page_a_part_non_creee'])
PERMISES = set(EN_PLACE) | {x['page'] for x in A_PART} | {x['copie'] for x in COPIES} | {LISEZMOI}
chg = set(git('diff', '--name-only', BASE, '--', PREF).stdout.split())
chg |= set(git('ls-files', '--others', '--exclude-standard', '--', PREF).stdout.split())
for f in sorted(chg):
    rel = f[len(PREF):] if f.startswith(PREF) else f
    if HORS.search(rel) or rel in PERMISES:
        continue
    pb.append('fichier changé ou ajouté hors de la passe : ' + rel)
if not os.path.exists(EC + LISEZMOI):
    pb.append('LISEZMOI absent : ' + LISEZMOI)
else:
    lz = open(EC + LISEZMOI, encoding='utf-8').read()
    if ENTETE not in lz:
        pb.append('en-tête du ' + LISEZMOI)
    lignes = {tuple(c.strip(' `') for c in l.split('|')[1:3]) for l in lz.splitlines() if l.startswith('| ')}
    manque = [p for p in sorted(PERMISES - {LISEZMOI}) if tuple(p[:-5].split('/', 1)) not in lignes]
    if manque:
        pb.append('%s sans ligne pour %d pages (%s…)' % (LISEZMOI, len(manque), manque[0]))

# ---------------------------------------------------------------- 5. palette_v.py compter
r = subprocess.run([sys.executable, '-I', R + 'etude-v/scripts/palette_v.py', 'compter'], capture_output=True, text=True)
m = re.search(r'à faire : (\d+) pages .*signalements (\d+)', r.stdout)
if r.returncode != 0 or not m:
    pb.append('palette_v.py compter a échoué : ' + (r.stderr or r.stdout)[-400:])
elif m.group(1) != '0' or m.group(2) != '0':
    pb.append('palette_v.py compter : %s pages à faire, %s signalements' % (m.group(1), m.group(2)))

# ---------------------------------------------------------------- 5 bis. fenêtres ouvertes et bande (navigateur)
# les 8 pages dont la fenêtre recouvrait déjà la bande au commit de base (la fenêtre au-dessus) : avertissement seulement
DEJA_RECOUVERTES = {
    'images-module-14/N14.1-ventes-et-achats-piece-ouverte.html', 'images-module-14/N14.2-etat-du-stock-expert-comptable.html',
    'images-module-14/N14.2-etat-du-stock-sans-produit.html', 'images-module-1d/images-module-14-N14.1-ventes-et-achats-piece-ouverte.html',
    'images-module-1d/images-module-14-N14.2-etat-du-stock-expert-comptable.html',
    'images-module-1d/images-module-14-N14.2-etat-du-stock-sans-produit.html',
    'images-module-1d/images-remises-p1-p2-A-modification-decocher-occasion.html',
    'images-module-1d/images-remises-p1-p2-A-modification-decocher-revente.html'}
avec_fenetre = [[p, EC + p] for p in sorted(PERMISES - {LISEZMOI}) if os.path.exists(EC + p) and 'aria-modal="true"' in lire(p)]
json.dump(avec_fenetre, open(ICI + 'fenetres-liste.json', 'w', encoding='utf-8'))
racine_npm = subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip()
r = subprocess.run(['node', R + 'etude-v/scripts/js/fenetres.js', ICI + 'fenetres-liste.json', ICI + 'fenetres-P.json'],
                   capture_output=True, text=True, env=dict(os.environ, NODE_PATH=racine_npm))
if r.returncode != 0 or not os.path.exists(ICI + 'fenetres-P.json'):
    pb.append('mesure des fenêtres ouvertes échouée : ' + (r.stderr or r.stdout)[-400:])
else:
    for k, v in sorted(json.load(open(ICI + 'fenetres-P.json', encoding='utf-8')).items()):
        page, w = k.rsplit(' ', 1)
        if 'erreur' in v:
            pb.append('fenêtre ouverte non mesurée (%s px) : %s' % (w, page))
        elif v.get('recouvre'):
            (av if page in DEJA_RECOUVERTES else pb).append(
                'fenêtre ouverte et bande se recouvrent à %s px (bas de la bande %s, haut de la fenêtre %s, dessus : %s)%s : %s' % (
                    w, v.get('bas_bande'), v.get('haut_fenetre'), v.get('dessus'),
                    ' — déjà au commit de base' if page in DEJA_RECOUVERTES else '', page))

# ---------------------------------------------------------------- 6. contrôles officiels
res = arg('--resultats')
if res is None:
    r = subprocess.run([sys.executable, '-I', CTRL + 'tout.py', '--date', 'porte-P'], cwd=CTRL, capture_output=True, text=True)
    if r.returncode != 0:
        pb.append('controles/tout.py a échoué : ' + (r.stderr or r.stdout)[-600:])
    res = CTRL + 'resultats/porte-P'
    if os.path.isdir(res):
        # groupes de copies d'après la passe, que porte-lot-v.py relit (section 4)
        with open(os.path.join(res, 'pages-suivies.json'), 'w', encoding='utf-8') as f:
            f.write(open(CTRL + 'pages-suivies.json', encoding='utf-8').read())
res = res if res.startswith('/') else os.path.join(R, res)
ref = arg('--avant') or V0
ref = ref if ref.startswith('/') else os.path.join(R, ref)


def comptes(dossier, sp=False):
    d = os.path.join(dossier, 'site-public') if sp else dossier
    out = collections.OrderedDict()
    if not os.path.isdir(d):
        return out
    for f in sorted(os.listdir(d)):
        if f.endswith('.json') and f not in ('resume.json', 'pages-suivies.json'):
            j = json.load(open(os.path.join(d, f), encoding='utf-8'))
            if isinstance(j, dict) and 'nombre' in j:
                out[f[:-5]] = j['nombre']
    return out


c_av, c_ap = comptes(ref), comptes(res)
if not c_ap:
    pb.append('résultats des contrôles absents : ' + res)
if c_ap.get('contraste', 0) != 0 or 'contraste' not in c_ap:
    pb.append('contraste : %s erreur(s) après la passe (attendu : 0)' % c_ap.get('contraste', 'pas de résultat'))
for s, n in c_ap.items():
    if s in c_av and n > c_av[s]:
        pb.append('compte monté : %s %d → %d' % (s, c_av[s], n))
    elif s not in c_av:
        av.append('contrôle sans compte d’avant (%s) : %s %d' % (os.path.basename(ref), s, n))
sp_av, sp_ap = comptes(ref, True), comptes(res, True)
for s, n in sp_ap.items():
    if s in sp_av and n > sp_av[s]:
        av.append('compte monté (site public, hors de la passe) : %s %d → %d' % (s, sp_av[s], n))
ps = json.load(open(CTRL + 'pages-suivies.json', encoding='utf-8'))
suivies = {x['page'] for x in ps['suivies']}
ECARTEES = {x['page']: x for x in ps['ecartees']}
for x in A_PART:
    if x['origine'] in suivies:
        pb.append('origine encore suivie (sa page à part devrait l’écarter) : ' + x['origine'])
    if x['page'] not in suivies:
        # une page à part de images-remises-p1-p2 identique à une autre page suivie (sa copie refaite) en est écartée comme copie
        # identique : pages.py ne la range pas avant les autres sources (son motif de 1d ne lit pas « images-remises-p1-p2- »),
        # comme images-module-1d/images-remises-p1-p2-A-modification au commit de base ; elle se contrôle alors par sa source
        e = ECARTEES.get(x['page']) or {}
        src = (e.get('preuve') or {}).get('source')
        if e.get('raison') == 'copie identique' and src in suivies:
            av.append('page à part écartée comme copie identique de %s, suivie, qui la contrôle : %s' % (src, x['page']))
        else:
            pb.append('page à part non suivie : ' + x['page'])
for x in SANS:
    if (ECARTEES.get(x['origine']) or {}).get('raison') == 'page à part':
        pb.append('écran sans page à part écarté comme « page à part » : ' + x['origine'])
conf = open(CTRL + 'conflits.md', encoding='utf-8').read()
if any(l.startswith('## ') for l in conf.splitlines()):
    pb.append('conflit du registre ouvert (controles/conflits.md)')

sortie = ['passe P : %d pages à leur place, %d pages à part, %d copies ; %d problèmes ; %d avertissements' % (
    len(EN_PLACE), len(A_PART), len(COPIES), len(pb), len(av)),
    'comptes : %s (avant : %s)' % (', '.join('%s %d' % kv for kv in c_ap.items()), os.path.basename(ref))]
sortie += ['  PROBLÈME ' + l for l in pb] + ['  à relire ' + l for l in av]
print('\n'.join(sortie))
with open(ICI + 'o-porte-P.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(sortie) + '\n')
sys.exit(1 if pb else 0)
