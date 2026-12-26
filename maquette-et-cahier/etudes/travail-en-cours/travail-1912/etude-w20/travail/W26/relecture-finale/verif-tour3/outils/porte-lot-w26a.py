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
#  D. pages nouvelles (56) : présentes, quatre images plus récentes que la page, <title> propre, bande « Nouvel écran »,
#     aucune marque de travail, compte et dossier justes, onglet allumé, barre complète, texte de leur sorte ;
#     W26a-liens.json et LISEZMOI-ECH-W26a.md ; aucune alerte contraste ni « TROP HAUTE » ;
#  A bis. comparaison indépendante d'onglets.py : page actuelle moins les onglets ajoutés et les lignes de bande = copie
#     « avant » moins ses lignes de bande ;
#  B bis. règle générale : toute ligne de bande qui parle d'un onglet et d'un des trois noms, hors « Changé · Barre des
#     onglets du dossier », ne le dit ni caché, retiré, absent, ni barré (exceptions nommées une à une) ;
#  C bis. cibles des liens : même compte et même dossier (autres exemples déclarés des 302 pages : avertissement) ;
#     un onglet n'ouvre ni fenêtre, ni état d'un autre cas ;
#  D bis. fond de paie sans fenêtre, fenêtres de lecture (fond inchangé, « Fermer » seul), lignes du rôle ;
#  E. fichiers interdits : depart-*, m01.js, piliqi-demo.html, maquette-et-cahier/maquette/, cahiers 6 et 7,
#     5-plan-de-construction.md inchangés ; index.html et données fixes : avertissement (l'appelant s'en occupe).
#  F. finitions après la relecture finale (travail/W26/finitions/finitions.py) : chaque page changée par les finitions est
#     exactement sa copie d'avant les finitions plus leurs seules étapes (finitions.verifier) ; une page des 302 ou des
#     bandes corrigées qui en fait partie doit être « avant + onglets.py + étapes des finitions », exactement ; aucun
#     « 0633 Programmer l'approbation des comptes 2027 » ; portefeuille juridique sans 0633 ; compteurs de l'« À faire »
#     = lignes ; W26a-26 et LISEZMOI disent les décisions QW26a-1 et QW26a-2 ; une page des finitions (et ses images
#     recapturées après elle) n'est plus un avertissement « hors du lot » de E : elle est vérifiée exactement par F.
import json, os, re, sys, subprocess, html, collections
R = '/tmp/claude-0/s/776445562285/scratchpad/'
W = R + 'etude-w20/'
T = W + 'travail/W26/'
sys.path.insert(0, T)
import barres as B
import bandes as Bd
import onglets as O
sys.path.insert(0, T + 'finitions')
import finitions as FIN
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
    attendu = O.appliquer(src_av, edits)
    if chemin in FIN.PAGES:
        try:
            attendu = FIN.appliquer_etapes(attendu, FIN.etapes(chemin), True, chemin)
        except FIN.Ecart as ex:
            # une page corrigée aussi par W26b n'est plus « avant + onglets.py » : la branche W26b ci-dessous la juge,
            # et F la vérifie exactement (copie d'avant les finitions + étapes)
            if chemin not in W26B:
                P('%s : étapes des finitions inapplicables à « avant + onglets.py » (%s)' % (chemin, ex))
    if attendu != lire(EC + chemin):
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

# ---------- A bis. comparaison sans onglets.py
def sans_lignes_de_bande(h):
    def vide(m):
        return re.sub(r'<li\b[^>]*>.*?</li>', '', m.group(0), flags=re.S)
    return re.sub(r'<aside\b[^>]*\bclass="annotation[^"]*"[^>]*>.*?</aside>', vide, h, flags=re.S)
BOUTON_TROIS = re.compile(r'<button(?: aria-current="page")? class="(?:filtre|tab)[^"]*"(?: data-a="go" data-r=\'[^\']*\')?>'
                          r'(Paie et DSN|Juridique|Conseil et IS)</button>')
for chemin in sorted(changees | set(lot['pages_bande_corrigee'])):
    av = os.path.join(O.AVANT, chemin)
    if not os.path.isfile(av):
        continue
    # page des finitions : on compare sa copie d'avant les finitions, et F vérifie la page = cette copie + les étapes
    a, c = lire(av), (FIN.avant(chemin) if chemin in FIN.PAGES else lire(EC + chemin))
    deja = {m.group(1) for m in BOUTON_TROIS.finditer(a)}
    c2 = BOUTON_TROIS.sub(lambda m: m.group(0) if m.group(1) in deja else '', c)
    if sans_lignes_de_bande(c2) != sans_lignes_de_bande(a):
        if chemin in W26B:
            A('%s : autre changement que les onglets et la bande (page aussi corrigée par W26b)' % chemin)
        else:
            P('%s : autre changement que les onglets ajoutés et les lignes de bande (comparaison indépendante)' % chemin)
# ---------- B bis. règle générale des lignes de bande
TU = re.compile(r'«, cach|cach[ée]|masqu|retir|absent|ne montre|n’appara|n\'appara|barré|ni «', re.I)
# lignes vraies, nommées une à une : (page, début de la ligne, raison)
VRAIES = [
    ('images-module-16/R16.1-synthese-tenue-hors-de-piliqi.html',
     'Ajout · Les onglets « Écritures » et « Comptes » entre « Banque » et « TVA »',
     'elle cite la ligne « Retiré » des onglets « Écritures » et « Comptes », pas des trois onglets'),
]
def lignes_generales(chemin, s):
    out = []
    for a in re.findall(r'<aside\b[^>]*\bclass="annotation[^"]*"[^>]*>(.*?)</aside>', s, re.S):
        for li in re.findall(r'<li\b[^>]*>(.*?)</li>', a, re.S):
            t = sans_balises(li)
            if ('onglet' in t.lower() and any(n in t for n in O.TROIS)
                    and not t.startswith('Changé · Barre des onglets du dossier') and TU.search(t)
                    and not any(chemin == p and t.startswith(d) for p, d, _ in VRAIES)):
                out.append(t)
    return out
a_regarder = [d + '/' + f for d, f in B.pages() if not f.startswith('depart-') and d + '/' + f in ctx]
a_regarder += [e['dossier'] + '/' + e['page_nouvelle'] + '.html' for e in lot['ecrans']]
for chemin in a_regarder:
    if os.path.isfile(EC + chemin):
        for t in lignes_generales(chemin, lire(EC + chemin)):
            nb_fausses += 1
            P('%s : ligne de bande qui parle d’un onglet caché, retiré ou absent : %s' % (chemin, t[:200]))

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

# ---------- C bis. cibles des liens
_vues = {}
def vue(chemin):
    """(compte de l'en-tête, fenêtre ouverte, dossier du fil d'Ariane) d'une page."""
    if chemin not in _vues:
        h = re.sub(r'<aside\b[^>]*\bclass="annotation.*?</aside>', '', lire(EC + chemin), flags=re.S)
        w = re.search(r'<span class="who-t"><b>(.*?)</b>', h)
        corps = re.sub(r'<style.*?</style>|<[^>]+>', ' ', h[h.find('<main'):])
        d = re.search(r'Dossier (\d{4})', corps)
        _vues[chemin] = (w and sans_balises(w.group(1)), 'class="voile' in h, d and d.group(1))
    return _vues[chemin]
def fichier_cible(cible):
    p, n = cible.split(':', 1)
    f = 'images-module-%s/%s.html' % (p, n)
    return f if os.path.isfile(EC + f) else 'images-module-1d/images-module-%s-%s.html' % (p, n)
ETAT = re.compile(r'suspendu|lien-insuffisant|lien-termine')
nouv = {e['page_nouvelle']: e for e in lot['ecrans']}
chemins = {f[:-5]: d + '/' + f for d, f in reversed(list(B.pages()))}
autres_declares = collections.Counter()
try:
    liens_nouveaux = json.load(open(W + 'lots/W26a-liens.json'))
except (OSError, ValueError):
    liens_nouveaux = []
for nom_fic, liste in (('W26a-liens', liens_nouveaux), ('W26a-liens-pages-corrigees', liens)):
    for l in liste:
        if not isinstance(l, dict) or ':' not in str(l.get('cible')) or 'rang' in l or not trouve(l['cible']):
            continue
        e = nouv.get(l['page']) if nom_fic == 'W26a-liens' else None
        source = (e['dossier'] + '/' + e['page_nouvelle'] + '.html') if e else chemins.get(l['page'])
        if source is None or not os.path.isfile(EC + source):
            P('%s : page de départ %s introuvable' % (nom_fic, l['page'])); continue
        cible = fichier_cible(l['cible'])
        a, b = vue(source), vue(cible)
        lib = l['libelle']
        ici = '%s « %s » (%s) → %s' % (l['page'], lib, nom_fic, l['cible'])
        if a[0] != b[0]:
            P('%s : la cible est du compte %s, la page de %s' % (ici, b[0], a[0]))
        onglet = lib in O.ORDRE
        if onglet and b[1]:
            P('%s : un onglet ouvre une page à fenêtre ouverte' % ici)
        m = ETAT.search(os.path.basename(cible))
        if onglet and m and not (m.group(0) in l['page'] or (e and cible == e['cadre']) or l.get('issue') == m.group(0)):
            P('%s : un onglet ouvre l’état d’un autre cas (%s)' % (ici, m.group(0)))
        if a[2] != b[2]:
            x = ctx.get(source)
            c = None
            if e is None and x is not None:
                _, _, info = O.plan_page(x, par_cle, depuis_avant=True)
                pers, roles, dos = info['cle']
                c = cellule.get((pers, roles, dos, lib))
            if c is not None and c['autre_exemple'] and c['cible'] == l['cible']:
                autres_declares[(c['compte'], c['dossier'], lib, l['cible'])] += 1
            else:
                P('%s : le lien ouvre le dossier %s depuis le dossier %s' % (ici, b[2], a[2]))
for (pers, dos, lib, cible), n in sorted(autres_declares.items()):
    A('autre exemple déclaré : %s, %s « %s » → %s (%d liens)' % (pers, dos, lib, cible, n))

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
    ROLE_ICI = 'Votre rôle dans ce dossier : '
    attendu = {  # lignes du cadre mal écrites : la page nouvelle porte la ligne juste, exigée mot pour mot
        'R18.1-onglets-role-sans-acces-paie-0512-paul-r': 'Chef de mission fige les mois, valide les travaux d’inventaire et produit le FEC',
        'R18.1-onglets-role-sans-acces-juridique-0512-paul-r': 'Chef de mission fige les mois, valide les travaux d’inventaire et produit le FEC',
        'R18.1-onglets-role-sans-acces-paie-0633-ines-b': 'Collaboratrice comptable saisit, valide, extourne, lettre et affecte la banque',
        'R18.1-onglets-role-sans-acces-juridique-0633-ines-b': 'Collaboratrice comptable saisit, valide, extourne, lettre et affecte la banque',
    }.get(n)
    dit = lambda h: re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h)).strip()
    if not ri or (attendu is None and ric and sans_balises(ri.group(0)) != sans_balises(ric.group(0))):
        P('%s : ligne du rôle absente ou différente de celle du cadre' % n)
    elif attendu is not None and dit(ri.group(0)) != ROLE_ICI + attendu:
        P('%s : ligne du rôle « %s », attendu « %s »' % (n, dit(ri.group(0)), ROLE_ICI + attendu))
    if ri:
        sp = [sans_balises(x) for x in re.findall(r'<span\b[^>]*>(.*?)</span>', ri.group(0), re.S)]
        if any(not x for x in sp) or any(a and b.startswith(a) for a, b in zip(sp[1:], sp[2:])):
            P('%s : ligne du rôle avec un texte vide ou le rôle écrit deux fois' % n)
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
        if 'a pris fin le 30/11/2027' not in tm or 'rien de ce dossier ne se lit plus ici' not in tm: P('%s : phrase du lien terminé (« rien de ce dossier ne se lit plus ici ») absente' % n)
        if 'sa paie ne se lit plus ici' in lire(EC + e['dossier'] + '/' + n + '.html'): P('%s : « sa paie ne se lit plus ici » reste (Q7 : la lettre de 0731 ne prévoit pas la paie)' % n)
    elif so == 'proprietaire':
        if e['onglet'] == 'Paie et DSN':
            if 'Totaux du mois et état des DSN seulement' not in tm: P('%s : « Totaux du mois et état des DSN seulement » absent' % n)
        else:
            if 'Lecture seule' not in tm: P('%s : « Lecture seule » absent' % n)
        if geste_ecrit(apres): P('%s : geste d’écriture dans une page en lecture du propriétaire : %s' % (n, geste_ecrit(apres)))
    FIGEE = re.compile(r'<header class="top" inert(?:="")?>|<div class="shell" inert(?:="")?>|<div class="pile-m__page" inert(?:="")?>')
    def corps_nu(h):
        """Le corps d'une page sans bande, sans enveloppe de fenêtre ni fenêtre."""
        h = h[h.index('<body'):]
        h = re.sub(r'<aside\b[^>]*\bclass="annotation.*?</aside>', '', h, flags=re.S)
        ns = []
        p = B.P(h); p.feed(h)
        for x in p.nodes:
            cl = B.classes(x)
            if x['tag'] == 'div' and ('pile-m__voile' in cl or cl[:1] == ['voile']):
                ns.append((x['start'], x['end'], None))
        ext = []
        for a_, z_, _ in sorted(ns):
            if not ext or a_ >= ext[-1][1]:
                ext.append((a_, z_))
        for a_, z_ in reversed(ext):
            h = h[:a_] + h[z_:]
        return h.replace('<div class="pile-m"><div class="pile-m__page">', '').replace('</div></div></body>', '</body>') \
            if '<div class="pile-m">' in h else h
    if so in ('contenu', 'apercu') and cadre:
        nu, fond = corps_nu(s), corps_nu(cadre)
        if so == 'apercu':
            sans = lambda z: re.sub(r'</div>|\s', '', z)
            if sans(nu) != sans(fond): P('%s : le fond de la fenêtre n’est pas la page de départ telle quelle' % n)
            v = [x for x in (lambda p: (p.feed(s), p.nodes)[1])(B.P(s)) if x['tag'] == 'div' and 'pile-m__voile' in B.classes(x)]
            if len(v) != 1 or s.count('class="voile') != 1:
                P('%s : une fenêtre de lecture, et une seule, est attendue' % n)
            else:
                vh = s[v[0]['start']:v[0]['end']]
                gestes = [sans_balises(m.group(3)) or (re.search(r'aria-label="([^"]*)"', m.group(2)) or [0, ''])[1]
                          for m in re.finditer(r'<(button|a)\b([^>]*)>(.*?)</\1>', vh, re.S)]
                if gestes != ['Fermer', 'Fermer']: P('%s : gestes de la fenêtre %s (attendu la croix et « Fermer »)' % (n, gestes))
                if re.search(r'<(input|select|textarea)\b', vh): P('%s : champ dans une fenêtre de lecture' % n)
        else:
            # tour 3 : le cadre, dont la fenêtre est ouverte, a l'en-tête et le reste de la page figés (« inert ») ; la page,
            # sans fenêtre, ne l'est pas (ecrans.md l. 65) : elle est le cadre sans sa fenêtre et sans ces deux « inert »
            if FIGEE.search(nu): P('%s : page figée (« inert ») sans fenêtre (ecrans.md l. 65)' % n)
            if nu != FIGEE.sub(lambda m_: re.sub(r' inert(?:="")?>$', '>', m_.group(0)), fond): P('%s : la page n’est pas le cadre sans sa fenêtre' % n)
            if 'class="voile' in hors: P('%s : une fenêtre reste ouverte' % n)
            if 'Ce dossier n’a pas de signataire' not in tm: P('%s : « Ce dossier n’a pas de signataire » absent' % n)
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

# ---------- F. finitions après la relecture finale
for m in FIN.verifier():
    P('finitions : %s' % m)
LIGNE_Q2 = '<span class="code13">0633</span> Programmer l’approbation des comptes 2027'
for d, f in B.pages():
    if f.startswith('depart-'):
        continue
    h = lire(EC + d + '/' + f)
    if LIGNE_Q2 in h:
        P('%s/%s : « 0633 Programmer l’approbation des comptes 2027 » reste (QW26a-1)' % (d, f))
for c in ('images-module-18/R18.4-juridique-portefeuille-signataire.html', 'images-module-18/R18.4-juridique-portefeuille-juriste.html',
          'images-module-26b/F26.22-R18.4-juridique-portefeuille-signataire.html'):
    h = re.sub(r'<aside\b[^>]*class="annotation".*?</aside>', '', lire(EC + c), flags=re.S)
    if '<small>0633 Lebrun Mobile' in h or '<b>0633</b> SAS Lebrun Mobile' in h:
        P('%s : 0633 reste au portefeuille juridique (QW26a-1)' % c)
    if 'décision de Claude, option recommandée' not in lire(EC + c):
        P('%s : la bande ne dit pas la décision QW26a-1 (décision de Claude, option recommandée)' % c)
for c in FIN.PAGES:
    if any(d_ == 'Q2' for d_, _ in FIN.PAGES[c]):
        h = lire(EC + c)
        a_ = h.find('<span class="verif-compte">')
        z_ = h.find('<ul class="liste13">', a_)
        f_ = h.find('</ul>', z_)
        lignes_ = len(re.findall(r'<li\b', h[z_:f_])) if a_ >= 0 and z_ >= 0 else -1
        vals = [re.search(r'<span class="verif-compte">(\d+)</span>', h), re.search(r'Tout<span class="filtre__nombre">(\d+)</span>', h),
                re.search(r'Tous les dossiers<small>(\d+)</small>', h)]
        nums = [int(v.group(1)) if v else -1 for v in vals]
        if len(set(nums + [lignes_])) != 1:
            P('%s : compteurs de l’« À faire » (en-tête, Tout, Tous les dossiers) %s pour %d lignes' % (c, nums, lignes_))
# tour 3 (Q2c) : l'« À faire » filtré sur 0427 garde les compteurs non filtrés de R15.2-a-faire-du-cabinet (filtres et puces des
# dossiers), qui n'a plus la ligne « 0633 Programmer l’approbation des comptes 2027 »
def compteurs_a_faire(h):
    h = re.sub(r'<aside\b[^>]*class="annotation".*?</aside>', '', h, flags=re.S)
    return (re.findall(r'<button class="filtre[^"]*">([^<]+)<span class="filtre__nombre">(\d+)</span>', h),
            re.findall(r'<span(?: class="on")?>([^<]+)<small>(\d+)</small></span>', h))
REF_A_FAIRE = compteurs_a_faire(lire(EC + 'images-module-15/R15.2-a-faire-du-cabinet.html'))
if not REF_A_FAIRE[0] or not REF_A_FAIRE[1] or dict(REF_A_FAIRE[0]).get('Tout') != '43' or dict(REF_A_FAIRE[1]).get('Tous les dossiers') != '43':
    P('R15.2-a-faire-du-cabinet : compteurs de l’« À faire » illisibles ou autres que « Tout » 43 et « Tous les dossiers » 43 : %s' % (REF_A_FAIRE,))
for c in ('images-module-15/R15.2-a-faire-filtre-par-dossier.html', 'images-module-18/F18.2-R15.2-a-faire-filtre-par-dossier.html'):
    if not any(d_ == 'Q2c' for d_, _ in FIN.PAGES.get(c, [])):
        P('%s : pas dans les finitions Q2c (compteurs de l’« À faire » non filtré)' % c)
    cpt_ = compteurs_a_faire(lire(EC + c))
    if cpt_ != REF_A_FAIRE:
        P('%s : compteurs de l’« À faire » %s, attendu ceux de R15.2-a-faire-du-cabinet %s (QW26a-1)' % (c, cpt_, REF_A_FAIRE))
    if 'compteurs seuls : « Tout » 43, « Tous les dossiers » 43, « Pour information » 13 et « Lebrun Mobile » 5' not in lire(EC + c):
        P('%s : la ligne « compteurs seuls » de la bande ne dit pas 43, 43, 13 et 5' % c)
# tour 3 (B6) : aucune page du lot ni des finitions n'est figée (« inert ») sans fenêtre ouverte (ecrans.md l. 65)
FIGEE_F = re.compile(r'<header class="top" inert(?:="")?>|<div class="shell" inert(?:="")?>|<div class="pile-m__page" inert(?:="")?>')
# la fenêtre se cherche dans le HTML seul (hors <style> et <script>, où « pile-m__voile » est une règle, pas une fenêtre)
FENETRE_F = re.compile(r'role="dialog"|role="alertdialog"|class="voile|class="[^"]*\bpile-m__voile|<div class="ov"')
SANS_CSS_JS = re.compile(r'<style\b[^>]*>.*?</style>|<script\b[^>]*>.*?</script>', re.S)
for c in sorted(set(FIN.PAGES) | {e['dossier'] + '/' + n + '.html' for n, e in nouvelles.items()}):
    if not os.path.isfile(EC + c):
        continue
    h = SANS_CSS_JS.sub('', re.sub(r'<aside\b[^>]*class="annotation".*?</aside>', '', lire(EC + c), flags=re.S))
    if FIGEE_F.search(h) and not FENETRE_F.search(h):
        P('%s : page figée (« inert ») sans fenêtre ouverte (ecrans.md l. 65)' % c)
w26 = lire(EC + 'images-module-18/R18.1-onglets-sans-mission-juridique-0633-claire-d.html')
if 'ne prévoit pas le juridique, selon QW26a-1 (décision de Claude, option recommandée) : les pages' not in w26:
    P('W26a-26 : la bande ne dit pas la décision QW26a-1 sous sa forme (« selon QW26a-1 (décision de Claude, option recommandée) »)')
w31 = lire(EC + 'images-module-18/R18.1-onglets-lien-termine-paie-0731-claire-d.html')
if 'missions-du-cabinet.md l. 15), selon QW26a-2 (décision de Claude, option recommandée).' not in w31:
    P('R18.1-onglets-lien-termine-paie-0731-claire-d : la bande ne dit pas la décision QW26a-2 sous sa forme')
# tour 3 : forme des marques : « (décision de Claude, option recommandée) » seule entre ses parenthèses, sans mot devant,
# dans les pages du lot et des finitions et dans les LISEZMOI du lot et du moteur
MARQUE_MAL = re.compile(r'\(([^()]*?)décision de Claude, option recommandée')
for c in sorted(set(FIN.PAGES) | changees | set(lot['pages_bande_corrigee'])
                | {e['dossier'] + '/' + n + '.html' for n, e in nouvelles.items()}):
    if os.path.isfile(EC + c):
        for m_ in MARQUE_MAL.finditer(lire(EC + c)):
            if m_.group(1).strip():
                P('%s : marque avec un mot devant entre ses parenthèses : « (%sdécision de Claude… »' % (c, m_.group(1)[-40:]))
for f_ in (EC + 'images-module-1d/LISEZMOI-ECH-W26a.md', EC + 'images-module-1d/LISEZMOI-ECH-W26b.md',
           R + 'maquette-cliquable/moteur/LISEZMOI.md'):
    for m_ in MARQUE_MAL.finditer(lire(f_)):
        if m_.group(1).strip():
            P('%s : marque avec un mot devant entre ses parenthèses : « (%sdécision de Claude… »' % (os.path.basename(f_), m_.group(1)[-40:]))
lz = lire(EC + 'images-module-1d/LISEZMOI-ECH-W26a.md')
for x in ('- QW26a-1 : la lettre de mission de 0633 ne prévoit pas le juridique (décision de Claude, option recommandée).',
          '- QW26a-2 : ce qui est dessiné est gardé (décision de Claude, option recommandée).'):
    if x not in lz:
        P('LISEZMOI-ECH-W26a.md : « %s » absent' % x[:70])
if 'prévoit-elle' in lz or 'Questions pour l’éditeur' in lz:
    P('LISEZMOI-ECH-W26a.md : QW26a-1 ou QW26a-2 encore écrite comme une question')
FIN_FICHIERS = set(FIN.PAGES)
def image_de_finitions(p):
    m_ = re.match(r'(.*)-(clair|sombre)-(1280|390)\.webp$', p)
    if not m_ or m_.group(1) + '.html' not in FIN_FICHIERS:
        return False
    return os.path.getmtime(EC + p) + 2 >= os.path.getmtime(EC + m_.group(1) + '.html')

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
    elif p.startswith('maquette-et-cahier/en-cours/') and (p[len('maquette-et-cahier/en-cours/'):] in FIN_FICHIERS
                                                          or image_de_finitions(p[len('maquette-et-cahier/en-cours/'):])):
        continue   # vérifié exactement en F (finitions)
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
open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W26/relecture-finale/verif-tour3/o-porte-w26a.txt', 'w').write('\n'.join(['%d problème(s)' % len(probs)] + probs + avert) + '\n')
sys.exit(1 if probs else 0)
