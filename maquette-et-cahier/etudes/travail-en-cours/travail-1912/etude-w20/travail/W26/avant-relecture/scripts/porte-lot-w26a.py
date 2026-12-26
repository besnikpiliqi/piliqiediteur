# Porte du sous-lot W26a : python3 -I porte-lot-w26a.py
# Onglets « Paie et DSN », « Juridique » et « Conseil et IS » dans la barre du dossier de chaque membre
# (missions-du-cabinet.md l. 15), bandes corrigées, pages de refus et du propriétaire dessinées.
# Vérifie :
#  A. barres : aucune barre du cabinet hors BNC (hors depart-*, hors miroir) sans l'un des trois onglets ; ordre du modèle ;
#     les 302 pages changées : copie « avant » gardée, et la page = copie « avant » + les seules modifications d'onglets.py
#     (balisage identique au modèle, rien d'autre de normalisé) ; 302 barres, 575 onglets ; decalages.json écrit ;
#  B. bandes : aucune ligne de bande ne dit plus un des trois onglets caché, retiré ou absent (hors barre miroir) ;
#  C. liens : chaque onglet ajouté (575) a sa ligne dans lots/W26a-liens-pages-corrigees.json, avec la cible de la matrice,
#     qui existe ; les entrées de menu de même libellé gardées avant lui ;
#  D. pages nouvelles (53) : présentes, quatre images plus récentes que la page, <title> propre, bande « Nouvel écran »,
#     aucune marque de travail, compte et dossier justes, onglet allumé, barre complète, texte de leur sorte ;
#     W26a-liens.json et LISEZMOI-ECH-W26a.md ; aucune alerte contraste ni « TROP HAUTE » ;
#  E. fichiers interdits : depart-*, m01.js, piliqi-demo.html, maquette-et-cahier/maquette/, cahiers 6 et 7,
#     5-plan-de-construction.md inchangés ; index.html et données fixes : avertissement (l'appelant s'en occupe).
import json, os, re, sys, subprocess, html, collections
R = '/tmp/claude-0/s/776445562285/scratchpad/'
W = R + 'etude-w20/'
T = W + 'travail/W26/'
sys.path.insert(0, T)
import barres as B
import bandes as Bd
import onglets as O
EC = B.EC.rstrip('/') + '/'          # W26_EC : essai sur une copie

ATTENDU_PAGES, ATTENDU_ONGLETS = 302, 575
probs, avert = [], []
def P(m): probs.append(m)
def A(m): avert.append(m)
def lire(p):
    with open(p, encoding='utf-8', newline='') as f:
        return f.read()
def norm(l): return re.sub(r'\d+$', '', l).strip()
def sans_balises(s): return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', s)).strip()

lot = json.load(open(W + 'lots/W26a.json'))
mat = json.load(open(T + 'matrice.json'))
cellule = {(c['compte'], tuple(c['roles']), c['dossier'], c['onglet']): c for c in mat['cellules']}

# ---------- A. barres
nb_pages_barre, nb_onglets = 0, 0
changees = set(lot['pages_barre_changee'])
for d, f in B.pages():
    if f.startswith('depart-'):
        continue
    chemin = d + '/' + f
    src, bs, err = B.barres(EC + chemin)
    if err or not bs:
        continue
    for b in bs:
        labs = [norm(l) for l in b['labs']]
        if 'Recettes et dépenses' in labs or '"v":"mir"' in src[b['start']:b['end']]:
            continue
        manque = [t for t in O.TROIS if t not in labs]
        if manque:
            P('%s : barre du cabinet sans %s' % (chemin, ', '.join('« %s »' % t for t in manque)))
            continue
        ordre = [z for z in labs if z in O.ORDRE]
        if ordre != sorted(ordre, key=O.ORDRE.index):
            P('%s : ordre de la barre faux : %s' % (chemin, ' · '.join(labs)))
        for it in b['items']:
            lab = norm(it['lab'])
            if lab not in O.TROIS:
                continue
            h = src[it['start']:it['end']]
            if b['tag'] == 'nav':
                ok = re.fullmatch(r'<button( aria-current="page")? class="tab( on)?" data-a="go" data-r=\'\{"v":"dos","d":"\d{4}","t":"%s"\}\'>%s</button>'
                                  % (O.CLE_T[lab], re.escape(lab)), h)
            else:
                ok = h in (O.MODELE_FILTRE % lab, '<button class="filtre filtre--actif">%s</button>' % lab)
            if not ok:
                P('%s : balisage de « %s » différent du modèle : %s' % (chemin, lab, h[:160]))
ctx = {x['f']: x for x in O.cibles()}
par_cle = O.matrice()
# pages que le sous-lot W26b corrige aussi (après onglets.py) : la page peut alors différer de « avant + onglets.py » ;
# elle doit seulement garder la barre et la bande d'onglets.py
try:
    W26B = {c['chemin'] for c in json.load(open(W + 'lots/W26b.json')).get('pages_a_corriger', []) if isinstance(c, dict) and c.get('chemin')}
except (OSError, ValueError):
    W26B = set()
def garde_onglets(chemin, info):
    cur = lire(EC + chemin)
    _, bs, _ = B.barres_src(cur)
    bs = [b for b in bs if not b['note']]
    if len(bs) != 1 or [norm(l) for l in bs[0]['labs']] != info['labs_apres']:
        return False
    return not [l for _, _, _, l in Bd.lignes_fausses(cur)]
def comparer(chemin, x, msg):
    src_av, edits, info = O.plan_page(x, par_cle, depuis_avant=True)
    if O.appliquer(src_av, edits) != lire(EC + chemin):
        if chemin in W26B and garde_onglets(chemin, info):
            A('%s : page corrigée aussi par W26b ; barre et bande d’onglets.py gardées' % chemin)
        else:
            P(msg % chemin)
    return info
for chemin in sorted(changees):
    x = ctx.get(chemin)
    av = os.path.join(O.AVANT, chemin)
    if x is None:
        P('%s : page de la liste hors des barres du cabinet' % chemin); continue
    if not os.path.isfile(av):
        P('%s : barre pas encore changée (onglets.py), ou copie « avant » absente' % chemin); continue
    info = comparer(chemin, x, '%s : la page n’est pas la copie « avant » plus les seules modifications d’onglets.py (autre changement, ou rien d’appliqué)')
    nb_pages_barre += 1 if info['insertions'] else 0
    nb_onglets += len(info['insertions'])
for chemin in lot['pages_bande_corrigee']:
    if chemin not in changees:
        x = ctx.get(chemin)
        av = os.path.join(O.AVANT, chemin)
        if x is None or not os.path.isfile(av):
            P('%s : bande pas encore corrigée (onglets.py), ou copie « avant » absente' % chemin); continue
        comparer(chemin, x, '%s : la page n’est pas la copie « avant » plus la seule bande corrigée')
if nb_pages_barre != ATTENDU_PAGES or nb_onglets != ATTENDU_ONGLETS:
    P('barres changées : %d pages, %d onglets ; attendu %d pages, %d onglets' % (nb_pages_barre, nb_onglets, ATTENDU_PAGES, ATTENDU_ONGLETS))
dec = os.path.join(O.SORTIE, 'decalages.json')
if not os.path.isfile(dec):
    P('decalages.json absent : onglets.py n’a pas écrit les pages (le recalage de la maquette cliquable en a besoin)')
else:
    dd = {os.path.dirname(z['chemin']) + '/' + os.path.basename(z['chemin']) for z in json.load(open(dec))}
    for c in changees - dd:
        P('%s : absent de decalages.json' % c)

# ---------- B. bandes
nb_fausses = 0
for d, f in B.pages():
    if f.startswith('depart-'):
        continue
    chemin = d + '/' + f
    s = lire(EC + chemin)
    for a, z, n, t in Bd.lignes_fausses(s):
        x = ctx.get(chemin)
        if x is None:
            # barre miroir (vue de la société) ou page sans barre du cabinet : la ligne y est juste
            continue
        nb_fausses += 1
        P('%s : la bande dit encore un onglet caché ou retiré : %s' % (chemin, t[:200]))

# ---------- C. liens des onglets
liens = json.load(open(W + 'lots/W26a-liens-pages-corrigees.json'))
def trouve(cible):
    if ':' not in cible: return False
    p, n = cible.split(':', 1)
    return os.path.isfile(EC + 'images-module-%s/%s.html' % (p, n)) or os.path.isfile(EC + 'images-module-1d/images-module-%s-%s.html' % (p, n))
par_page = collections.defaultdict(list)
for l in liens:
    par_page[(l['page'], l['libelle'])].append(l)
nb_liens_ajoutes = 0
for chemin in sorted(changees):
    x = ctx.get(chemin)
    if x is None:
        continue
    _, _, info = O.plan_page(x, par_cle, depuis_avant=True)
    page = os.path.basename(chemin)[:-5]
    pers, roles, dos = info['cle']
    for t, _ in info['insertions']:
        ls = [l for l in par_page.get((page, t), []) if 'rang' not in l]
        if len(ls) != 1:
            P('%s « %s » : %d lignes de lien (attendu 1)' % (page, t, len(ls))); continue
        nb_liens_ajoutes += 1
        c = cellule.get((pers, roles, dos, t))
        if c is None or c['cible'] != ls[0]['cible']:
            P('%s « %s » : cible %s, la matrice dit %s' % (page, t, ls[0]['cible'], c and c['cible']))
        if not trouve(ls[0]['cible']):
            P('%s « %s » : la page visée %s n’existe pas (encore)' % (page, t, ls[0]['cible']))
        avant = [l for l in par_page.get((page, t), []) if 'rang' in l]
        for l in avant:
            if not trouve(l['cible']):
                P('%s « %s » (menu) : cible %s introuvable' % (page, t, l['cible']))
        if liens.index(ls[0]) < max([liens.index(l) for l in avant] or [-1]):
            P('%s « %s » : l’entrée de menu de même libellé doit venir avant l’onglet dans le fichier de liens' % (page, t))
for l in liens:
    if 'rang' not in l and not trouve(l['cible']):
        if not any(e['page_nouvelle'] == l['cible'].split(':', 1)[1] for e in lot['ecrans']):
            P('lien %s « %s » : cible %s introuvable' % (l['page'], l['libelle'], l['cible']))
if nb_liens_ajoutes != ATTENDU_ONGLETS and nb_pages_barre == ATTENDU_PAGES:
    P('liens des onglets ajoutés : %d, attendu %d' % (nb_liens_ajoutes, ATTENDU_ONGLETS))

# ---------- D. pages nouvelles
MARQ = re.compile(r'class="([^"]*)"')
MAUV = {'ajout', 'ajout-col', 'ajout-ligne', 'correction', 'correction--ligne', 'correction--bloc', 'correction--suite'}
ECRIT_MOT = re.compile(r'^(Programmer|Déposer|Noter|Approuver|Envoyer|Modifier|Ajouter|Relancer|Enregistrer|Valider|Signer|Supprimer|Corriger|Préparer|Remettre)\b')
def geste_ecrit(h):
    """Premier bouton ou lien du contenu dont le texte commence par un verbe qui écrit ou envoie (None sinon)."""
    for m in re.finditer(r'<(button|a)\b[^>]*>(.*?)</\1>', h, re.S):
        t = sans_balises(m.group(2))
        if ECRIT_MOT.match(t):
            return t
    return None
def sans_style(h):
    return re.sub(r'<style.*?</style>|<script.*?</script>', '', h, flags=re.S)
try:
    rap = json.load(open(R + 'dessin-1d/ECH-W26a/rapport-cumule.json'))
except Exception:
    rap = {}
nouvelles = {}
for e in lot['ecrans']:
    n = e['page_nouvelle']
    f = EC + e['dossier'] + '/' + n + '.html'
    nouvelles[n] = e
    if not os.path.isfile(f):
        P('%s : page nouvelle absente (%s, %s, %s)' % (n, e['sorte'], e['onglet'], e['depart']['compte'])); continue
    s = lire(f)
    t = re.search(r'<title>(.*?)</title>', s, re.S)
    cadre = lire(EC + e['cadre']) if os.path.isfile(EC + e['cadre']) else ''
    t0 = re.search(r'<title>(.*?)</title>', cadre, re.S)
    if not t: P('%s : pas de <title>' % n)
    elif t0 and t0.group(1).strip() == t.group(1).strip(): P('%s : <title> resté celui du cadre' % n)
    m = re.search(r'<aside\b[^>]*\bclass="annotation[^"]*"[^>]*>(.*?)</aside>', s, re.S)
    if not m: P('%s : pas de bande <aside class="annotation">' % n)
    else:
        lis = re.findall(r'<li>(.*?)</li>', m.group(1), re.S)
        if not lis or 'marque--nouveau' not in lis[0] or 'Nouvel écran' not in lis[0]:
            P('%s : la première ligne de la bande n’est pas « Nouvel écran »' % n)
        if 'missions-du-cabinet.md l. 15' not in m.group(1):
            P('%s : la bande ne cite pas missions-du-cabinet.md l. 15' % n)
    hors = re.sub(r'<aside\b[^>]*\bclass="annotation.*?</aside>', '', s, flags=re.S)
    for c in MARQ.findall(hors):
        if MAUV & set(c.split()): P('%s : marque de travail à l’écran : class="%s"' % (n, c)); break
    if re.search(r'data-etiquette="(Ajout|Correction proposée|Nouvel écran|Nouveau|Changé|Retiré)"', hors):
        P('%s : étiquette de travail à l’écran' % n)
    if re.search(r'magasin', sans_balises(hors), re.I): P('%s : le mot « magasin »' % n)
    if re.search(r'\.md\b|l\. \d+ ;|décision de Claude', sans_balises(re.sub(r'<style.*?</style>|<script.*?</script>', '', hors, flags=re.S))):
        P('%s : citation de règle hors de la bande' % n)
    who = re.search(r'<span class="who-t"><b>(.*?)</b>', hors)
    if not who or sans_balises(who.group(1)) != e['depart']['compte'].split(' · ')[0]:
        P('%s : compte de l’en-tête %s, attendu %s' % (n, who and sans_balises(who.group(1)), e['depart']['compte'].split(' · ')[0]))
    _, bs, _ = B.barres_src(s)
    bs = [b for b in bs if not b['note']]
    if len(bs) != 1:
        P('%s : %d barres d’onglets du dossier (attendu 1)' % (n, len(bs)))
    else:
        labs = [norm(l) for l in bs[0]['labs']]
        actif = [labs[i] for i in bs[0]['on']]
        if actif != [e['onglet']]: P('%s : onglet allumé %s, attendu « %s »' % (n, actif, e['onglet']))
        if any(t2 not in labs for t2 in O.TROIS): P('%s : barre incomplète %s' % (n, labs))
        cl = [norm(l) for l in B.barres_src(cadre)[1][0]['labs']] if cadre and B.barres_src(cadre)[1] else None
        if cl and cl != labs: P('%s : barre différente de celle du cadre %s' % (n, e['cadre']))
    main = re.search(r'<main.*?</main>', hors, re.S)
    mh = sans_style(main.group(0)) if main else ''
    tm = sans_balises(mh)
    # ligne du rôle : celle du cadre (même compte, mêmes rôles, même dossier)
    ri = re.search(r'<p class="roles-ici13">.*?</p>', mh, re.S)
    ric = re.search(r'<p class="roles-ici13">.*?</p>', cadre, re.S)
    if not ri or (ric and sans_balises(ri.group(0)) != sans_balises(ric.group(0))):
        P('%s : ligne du rôle absente ou différente de celle du cadre' % n)
    num = re.search(r'-(\d{4})-', n).group(1)
    if num not in tm: P('%s : le dossier %s n’est pas dans la page' % (n, num))
    so = e['sorte']
    # ce qui suit la barre, dans le contenu principal, hors bande et hors style
    apres = ''
    if len(bs) == 1:
        bh = [b for b in B.barres_src(hors)[1] if not b['note']]
        apres = hors[bh[0]['end']:] if bh else ''
        apres = sans_style(apres.split('</main>', 1)[0])
    if so == 'refus-role':
        if 'Cette page n’est pas ouverte à votre compte.' not in tm: P('%s : la phrase du refus manque' % n)
        if re.search(r'Votre rôle dans ce dossier ne (lit|permet)', tm): P('%s : seconde phrase du refus (la page dit seulement la phrase)' % n)
        if re.search(r'class="[^"]*\bbandeau\b', apres): P('%s : bandeau après la barre dans une page de refus de rôle' % n)
        if re.search(r'<(button|a)\b', apres): P('%s : bouton ou lien après la barre dans une page de refus de rôle' % n)
    elif so == 'mission-non-prevue':
        mot = {'Paie et DSN': 'la paie', 'Juridique': 'le juridique', 'Conseil et IS': 'le conseil'}[e['onglet']]
        if 'La lettre de mission de ce dossier ne prévoit pas %s.' % mot not in tm: P('%s : phrase « ne prévoit pas %s » absente' % (n, mot))
    elif so == 'lien-termine':
        if 'a pris fin le 30/11/2027' not in tm or 'sa paie ne se lit plus ici' not in tm: P('%s : phrase du lien terminé (sa paie) absente' % n)
    elif so == 'proprietaire':
        if e['onglet'] == 'Paie et DSN':
            if 'Totaux du mois et état des DSN seulement' not in tm: P('%s : « Totaux du mois et état des DSN seulement » absent' % n)
        else:
            if 'Lecture seule' not in tm: P('%s : « Lecture seule » absent' % n)
        if geste_ecrit(apres): P('%s : geste d’écriture dans une page en lecture du propriétaire : %s' % (n, geste_ecrit(apres)))
    for v in ('clair-1280', 'clair-390', 'sombre-1280', 'sombre-390'):
        im = EC + e['dossier'] + '/%s-%s.webp' % (n, v)
        if not os.path.isfile(im): P('%s : image absente %s' % (n, v))
        elif os.path.getmtime(im) + 2 < os.path.getmtime(f): P('%s : image %s plus vieille que la page (recapture)' % (n, v))
    for a in rap.get(n, []):
        if 'contraste' in a or 'TROP HAUTE' in a: P('%s : alerte %s' % (n, a[:160]))
# liens des pages nouvelles
try:
    ln = json.load(open(W + 'lots/W26a-liens.json'))
    if not isinstance(ln, list): P('W26a-liens.json : pas un tableau'); ln = []
except FileNotFoundError:
    P('W26a-liens.json absent (liens des boutons des pages nouvelles)'); ln = []
except Exception as ex:
    P('W26a-liens.json illisible (%s)' % ex); ln = []
for i, l in enumerate(ln):
    if not isinstance(l, dict) or not {'page', 'libelle', 'cible'} <= set(l):
        P('W26a-liens[%d] : il faut page, libelle, cible' % i); continue
    if l['page'] not in nouvelles: P('W26a-liens[%d] : page %s hors du lot' % (i, l['page'])); continue
    if l['cible'] not in ('depart', 'affichage') and not trouve(l['cible']):
        P('W26a-liens[%d] : cible introuvable %s' % (i, l['cible']))
    f = EC + nouvelles[l['page']]['dossier'] + '/' + l['page'] + '.html'
    if os.path.isfile(f):
        s = lire(f); lib = l['libelle'].strip()
        if lib and html.escape(lib, quote=False) not in s and lib not in s:
            P('W26a-liens[%d] : libellé « %s » absent de %s' % (i, lib[:60], l['page']))
for n, e in nouvelles.items():
    f = EC + e['dossier'] + '/' + n + '.html'
    if os.path.isfile(f):
        cadre = lire(EC + e['cadre']) if os.path.isfile(EC + e['cadre']) else ''
        bc = B.barres_src(cadre)[1]
        if bc and bc[0]['on']:
            ancien = norm(bc[0]['labs'][bc[0]['on'][0]])
            if ancien != e['onglet'] and not any(l['page'] == n and l['libelle'] == ancien for l in ln if isinstance(l, dict)):
                P('%s : l’onglet « %s », allumé dans le cadre et éteint ici, n’a pas sa ligne dans W26a-liens.json' % (n, ancien))
lz = EC + 'images-module-1d/LISEZMOI-ECH-W26a.md'
if not os.path.isfile(lz): P('LISEZMOI-ECH-W26a.md absent')
else:
    t = lire(lz)
    if '| Id | Dossier | Page | Titre | Compte | Sorte | Ce qui se montre | Règles |' not in t: P('LISEZMOI : en-tête du tableau inexact')
    for n in nouvelles:
        if not re.search(r'\|\s*%s\s*\|' % re.escape(n), t): P('LISEZMOI : pas de ligne pour %s' % n)

# ---------- E. fichiers interdits
st = subprocess.run(['git', '-C', R + 'maquette', 'status', '--porcelain'], capture_output=True, text=True).stdout
for l in st.splitlines():
    p = l[3:].strip('"')
    if l.startswith('??'):
        if re.search(r'\.png$', p) and ('/images-module-18/' in p or '/images-module-1d/' in p): A('PNG laissé : %s' % p)
        continue
    if re.search(r'(^|/)depart-[^/]*$', p): P('page depart-* changée : %s' % p)
    elif p.endswith('/m01.js') or p.endswith('piliqi-demo.html') or '/maquette-et-cahier/maquette/' in '/' + p:
        P('fichier interdit changé : %s' % p)
    elif re.search(r'cahier/(6|7)[^/]*', p) or p.endswith('5-plan-de-construction.md'):
        P('cahier interdit changé : %s' % p)
    elif p.endswith('index.html') or p.endswith('donnees-fixes-des-images.md'):
        A('changé (l’appelant s’en occupe) : %s' % p)
    elif p.startswith('maquette-et-cahier/en-cours/') and p[len('maquette-et-cahier/en-cours/'):] not in changees \
            and p[len('maquette-et-cahier/en-cours/'):] not in set(lot['pages_bande_corrigee']):
        A('fichier suivi changé hors du lot (peut-être un autre lot) : %s' % p)

print('Porte W26a : %d barres changées (%d onglets) sur %d attendues ; %d lignes de bande fausses restantes ; %d pages nouvelles attendues'
      % (nb_pages_barre, nb_onglets, ATTENDU_PAGES, nb_fausses, len(nouvelles)))
cpt = collections.Counter(re.sub(r'^[^:]*: ', '', m).split(' (')[0][:70] for m in probs)
for m in probs[:80]:
    print('PROBLÈME :', m)
if len(probs) > 80:
    print('… %d problèmes de plus ; par sorte :' % (len(probs) - 80))
    for k, v in cpt.most_common(15):
        print('   %5d  %s' % (v, k))
for m in avert[:30]:
    print('avertissement :', m)
print('%d problème%s, %d avertissement%s' % (len(probs), '' if len(probs) < 2 else 's', len(avert), '' if len(avert) < 2 else 's'))
open(W + 'verif/o-porte-W26a.txt', 'w').write('\n'.join(['%d problème(s)' % len(probs)] + probs + avert) + '\n')
sys.exit(1 if probs else 0)
