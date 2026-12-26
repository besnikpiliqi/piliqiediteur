"""Porte d'un lot W15 (W15a à W15g), copie adaptée de etude-w14/verif/porte-lot-w14.py (20/12/2026), elle-même tirée de
etude-w13/verif/porte-lot-w13.py et de etude-w/verif/porte-lot-w.py : le lot n'est fait que si tout passe.

Changé pour les lots W15 (20/12/2026) : plan etude-w15/plan.json, tiré des consignes etude-w15/consignes-w15.md par
verif/plan_depuis_consignes.py (la porte refuse un plan dont le hachage n'est plus celui des consignes) ; sortie etude-w15/verif/ ;
lots W15<lettre> ; base c34554af (commit d'avant les lots W15) ; résultats d'avant le lot : controles/resultats/base-W15, lancé une fois par
l'appelant sur ce commit (`python3 -I tout.py --date base-W15` dans controles/), sans lequel la porte dit un problème, jamais une
comparaison à d'autres résultats ; phrase de chaque carte nouvelle d'une galerie (« · phrase « … » » des consignes) comparée au
texte du `<p>` qui porte le lien « Ouvrir la page » ; seul ajout permis à `donnees-fixes-des-images.md` : les lignes « États
illustratifs du lot W15 », à la fin. Gardé de la porte W13 : façons des consignes (« nouveau », « ajout-a-part » et « galerie » pour W15 ; les
autres façons restent lues) ; en plus pour W15, chaque carte nouvelle et chaque titre d'une galerie se place d'après sa
propre ligne « Groupe » (une galerie peut en avoir plusieurs) ; page de départ identique, octet pour octet, à son état du commit de base ; marque de la première ligne
et ses règles CSS ; textes de chaque ligne d'écran lus par le générateur (à l'écran, partis, balisage, liens, ordre, galerie) ;
pages hors plan : seules les pages, images et LISEZMOI des lots W15 ont pu changer depuis le commit de base ;
`donnees-fixes-des-images.md` (hors l'ajout dit plus haut), `m01.js`, `CLAUDE.md` et `.claude/` inchangés ; une erreur d'un
contrôle sur une page du lot, déjà là au commit de base sur la page (ou sur sa page de départ), n'est qu'un avertissement ; une
erreur qu'un texte de la consigne fait naître reste un problème, dit « venue du texte même de la consigne » (à trancher par
l'appelant) ; gardé de porte W : images, rapport de capture, LISEZMOI, contrôles (accord des données d'exemple et comptes :
avertissements), groupes de copies.

Usage :
  flock /tmp/claude-0/s/776445562285/scratchpad/etude-v/verif/porte.lock python3 -I porte-lot-w15.py W15a
                                 vérifie le lot W15a (lance controles/tout.py --date porte-W15a sur le dossier de travail)
  python3 -I porte-lot-w15.py W15b --resultats /tmp/claude-0/s/776445562285/scratchpad/controles/resultats/porte-W15a
                                 vérifie le lot W15b avec des résultats de contrôle déjà faits
  python3 -I porte-lot-w15.py --hors-lot
                                 vérifie seulement ce qui vaut hors de tout lot (pages hors plan, comptes, copies)
Options :
  --base <commit>         commit d'avant les lots (c34554af par défaut)
  --resultats <dossier>   lit des résultats déjà faits (controles/resultats/<date>) au lieu de lancer controles/tout.py
  --avant <dossier>       résultats du commit de base (controles/resultats/base-W15 par défaut), pour les comptes et les erreurs
                          déjà là
  --depot <dossier>       essai : dépôt de la maquette à lire au lieu de scratchpad/maquette (même plan de dossiers) ; demande
                          --resultats
  --pages <page>[,<page>] essai : ne vérifie, dans le lot, que ces pages (et leurs lignes du LISEZMOI)
  --rapport <fichier>     essai : rapport de capture à lire au lieu de dessin-1d/ECH-<lot>/rapport-cumule.json
  --sortie <fichier>      compte rendu à écrire au lieu de etude-w15/verif/o-porte-<lot>.txt
Sortie : l'écran et le compte rendu ; 0 si tout passe, 1 sinon. Un plantage de la porte s'écrit comme un problème (code 1).
"""
import collections
import glob
import hashlib
import html as H
import json
import os
import re
import subprocess
import sys
import traceback

R = '/tmp/claude-0/s/776445562285/scratchpad/'


def arg(nom):
    for i, a in enumerate(sys.argv):
        if a == nom and i + 1 < len(sys.argv):
            return sys.argv[i + 1]
    return None


DEPOT = os.path.abspath(arg('--depot')) if arg('--depot') else R + 'maquette'
PREF = 'maquette-et-cahier/en-cours/'
EC = DEPOT + '/' + PREF
CTRL = R + 'controles/'
ICI = R + 'etude-w15/verif/'
PLAN_F = R + 'etude-w15/plan.json'
PORTE_P = CTRL + 'resultats/porte-P'
QUATRE = ['clair-1280', 'sombre-1280', 'clair-390', 'sombre-390']
HORS = re.compile(r'^essai-factures-recues/')
PROTEGES = re.compile(r'^CLAUDE\.md$|^\.claude/|(^|/)m01\.js$|^' + re.escape(PREF) + r'donnees-fixes-des-images\.md$')
NOUVELLES = ('ajout-a-part', 'part-a-creer', 'nouveau')
SORTE_DU_SCRIPT = {'c-%s' % s: s for s in ['documents', 'personnes', 'dossiers', 'compteurs', 'calculs', 'ordre', 'etats', 'identifiants',
                                          'dates', 'etablissements', 'totaux', 'ordre-annonce', 'par-page', 'cellule-etat',
                                          'filtre-couleur', 'stripe', 'dates-calculees', 'bande-ecran', 'api', 'contraste']}
# contrôles qui ne vérifient que l'accord des données d'exemple d'une page à l'autre : leurs erreurs ne bloquent rien (décision de
# l'éditeur du 19/12/2026 ; consignes-w15.md : « Les données d'exemple ne s'accordent pas d'une page à l'autre »)
ACCORD_DONNEES = {'documents', 'personnes', 'dossiers', 'identifiants', 'etablissements'}
# ligne de bande ajoutée par une correction de contraste (etude-w/consignes-dessin-w.md, « Captures et LISEZMOI ») : permise à la fin
CONTRASTE = re.compile(r'^Changé · .*contraste AA')

pb, av, hp = [], [], []
lot = None
pages_lot = []


def ns(s):
    return re.sub(r'\s+', ' ', (s or '').replace('\u00a0', ' ').replace('\u202f', ' ')).strip()


def apo(s):
    return (s or '').replace("'", '’')


def sans_balises(s):
    return ns(H.unescape(re.sub(r'<[^>]+>', '', s or '')))


def sep(s):
    """« · » se lit comme un espace (comme dans controles/c-bande-ecran.py et porte-lot-w.py)."""
    return re.sub(r'\s+', ' ', (s or '').replace('·', ' ')).strip()


def norm(s):
    """Texte comparé : espaces réduits, apostrophe droite lue comme ’, « · » lu comme un espace."""
    return sep(apo(ns(s)))


def items(txt):
    m = re.search(r'<ul class="annotation__liste">(.*?)</ul>\s*</aside>', txt, re.S) or re.search(r'<ul class="annotation__liste">(.*)</ul>', txt, re.S)
    if not m:
        return None
    return [ns(x) for x in re.findall(r'<li\b[^>]*>(.*?)</li>', m.group(1), re.S)]


def git(*a, binaire=False):
    return subprocess.run(['git', '-C', DEPOT] + list(a), capture_output=True, text=not binaire)


BASE_DEMANDEE = arg('--base') or 'c34554af'
BASE = None


def base_brut(rel):
    r = git('show', BASE + ':' + PREF + rel, binaire=True)
    return r.stdout if r.returncode == 0 else None


def base(rel):
    b = base_brut(rel)
    return b.decode('utf-8', errors='replace') if b is not None else None


def lire(rel):
    return open(EC + rel, encoding='utf-8', errors='replace').read()


def sans_bande(txt):
    return re.sub(r'<aside\b[^>]*\bclass="annotation[^"]*"[^>]*>.*?</aside>', ' ', txt, flags=re.S)


def valeur_en_ligne(m):
    """Une saisie se lit à sa place par sa valeur (« Service » puis la valeur du champ) ; ni case, ni bouton radio, ni champ caché."""
    tag = m.group(0)
    ty = re.search(r'\btype="([^"]*)"', tag)
    if ty and ty.group(1) in ('hidden', 'checkbox', 'radio'):
        return ' '
    v = re.search(r'\bvalue="([^"]*)"', tag)
    return ' %s ' % v.group(1) if v else ' '


def ecran(txt):
    """Texte visible hors de la bande (balises, scripts, styles, icônes et titre ôtés ; la valeur d'une saisie à sa place)."""
    t = re.sub(r'<(script|style|svg|title)\b.*?</\1>', ' ', sans_bande(txt), flags=re.S)
    t = re.sub(r'<input\b[^>]*>', valeur_en_ligne, t)
    t = re.sub(r'<[^>]+>', ' ', t)
    return ns(H.unescape(t))


def attributs(txt):
    """Titre de la page, description et textes d'attributs (aria-label, alt, title, value, placeholder, data-tip) hors de la bande."""
    t = sans_bande(txt)
    out = [m.group(1) for m in re.finditer(r'<title>(.*?)</title>', t, flags=re.S)]
    for m in re.finditer(r'<meta\b[^>]*>', t):
        if re.search(r'name="description"', m.group(0)):
            c = re.search(r'content="([^"]*)"', m.group(0))
            if c:
                out.append(c.group(1))
    out += [m.group(1) for m in re.finditer(r'\b(?:aria-label|alt|title|value|placeholder|data-tip)="([^"]*)"', t)]
    return ns(H.unescape(' '.join(out)))


def styles(txt):
    return ' '.join(re.findall(r'<style\b[^>]*>(.*?)</style>', txt, flags=re.S))


def sans_blancs(s):
    return re.sub(r'\s+', '', s or '')


def balisage(txt):
    """Code de la page hors de la bande, des styles et des scripts ; espaces réduits, « /> » lu comme « > », apostrophe ’."""
    t = re.sub(r'<(script|style)\b.*?</\1>', ' ', sans_bande(txt), flags=re.S)
    return code(t)


def code(s):
    s = apo(ns(s))
    s = re.sub(r'\s*/>', '>', s)
    return re.sub(r'>\s+<', '><', s)


def compte(a, e):
    return len(re.findall(r'(?<!\w)' + re.escape(a) + r'(?!\w)', e))


def present(a, e):
    return re.search(r'(?<!\w)' + re.escape(a) + r'(?!\w)', e) is not None


def en_ordre(js, e, ecart=None):
    i = 0
    for k, j in enumerate(js):
        n = e.find(j, i)
        if n < 0 or (ecart is not None and k > 0 and n - i > ecart):
            return False
        i = n + len(j)
    return True


def trouve(t, e):
    """Texte à l'écran ; « … » dans le texte : les morceaux autour, dans l'ordre (un « … » de l'écran passe aussi)."""
    if '…' in t and not present(t, e):
        morceaux = [m.strip() for m in t.split('…') if m.strip()]
        return bool(morceaux) and en_ordre(morceaux, e, 400)
    return present(t, e)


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


VARIANTES = json.load(open(R + 'dessin-26b/variantes.json', encoding='utf-8'))


def variantes(pg):
    return VARIANTES.get(pg.split('/')[-1][:-5], QUATRE)


RAPPORTS = {}


def rapport_lot(lt):
    if lt not in RAPPORTS:
        f = arg('--rapport') or R + 'dessin-1d/ECH-%s/rapport-cumule.json' % lt
        RAPPORTS[lt] = json.load(open(f, encoding='utf-8')) if os.path.exists(f) else None
    return RAPPORTS[lt]


def court(s, n=110):
    s = ns(s)
    return s if len(s) <= n else s[:n - 1] + '…'


def proche(t, lignes):
    """Ligne la plus proche d'un texte attendu (pour dire ce qui diffère)."""
    import difflib
    m = difflib.get_close_matches(t, lignes, n=1, cutoff=0.6)
    if not m:
        return None
    a, b = t, m[0]
    i = next((k for k, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))
    return 'la bande a, au caractère %d : « …%s… » au lieu de « …%s… »' % (i + 1, b[max(0, i - 25):i + 35], a[max(0, i - 25):i + 35])


def element_entier(txt, debut):
    """Élément qui commence à l'indice debut (balise ouvrante) jusqu'à sa balise fermante, balises de même nom comptées."""
    m = re.match(r'<([a-zA-Z0-9]+)\b', txt[debut:])
    if not m:
        return ''
    nom = m.group(1)
    prof, i = 0, debut
    for mm in re.finditer(r'<(/?)%s\b[^>]*?(/?)>' % re.escape(nom), txt[debut:]):
        if mm.group(1):
            prof -= 1
        elif not mm.group(2):
            prof += 1
        if prof == 0:
            return txt[debut:debut + mm.end()]
        i = debut + mm.end()
    return txt[debut:]


def signatures(txt, t):
    """Éléments dont tout le texte est t : {(balise, classe): nombre}, hors de la bande, des styles et des scripts."""
    c = re.sub(r'<(script|style)\b.*?</\1>', ' ', sans_bande(txt or ''), flags=re.S)
    out = collections.Counter()
    for m in re.finditer(r'<([a-zA-Z0-9]+)\b([^>]*)>([^<]*)</\1>', c):
        if norm(H.unescape(m.group(3))) == t:
            k = re.search(r'\bclass="([^"]*)"', m.group(2))
            out[(m.group(1), k.group(1) if k else '')] += 1
    return out


def ancres(txt):
    """Liens de la page hors de la bande : [(position, href, texte lu)]."""
    t = sans_bande(txt)
    out = []
    for m in re.finditer(r'<a\b([^>]*)>(.*?)</a>', t, flags=re.S):
        h = re.search(r'\bhref="([^"]*)"', m.group(1))
        out.append((m.start(), H.unescape(h.group(1)) if h else None, norm(sans_balises(m.group(2)))))
    return out


def regles_css(txt, prefixe):
    st = re.sub(r'/\*.*?\*/', ' ', styles(txt), flags=re.S)
    return [sans_blancs(m.group(0)) for m in re.finditer(r'([^{}]+)\{([^{}]*)\}', st) if m.group(1).strip().startswith(prefixe)]


# ---------------------------------------------------------------- 0. plan et lot
def charger_plan():
    plan = json.load(open(PLAN_F, encoding='utf-8'))
    src = plan.get('source')
    if not src or not os.path.exists(src):
        pb.append('consignes du plan introuvables : %s' % src)
        return None
    h = hashlib.sha256(open(src, 'rb').read()).hexdigest()
    if h != plan.get('sha256'):
        pb.append('les consignes ont changé depuis le plan (%s) : relancez « python3 -I %splan_depuis_consignes.py », puis la porte'
                  % (plan.get('genere_le'), ICI))
        return None
    return plan


def verifier_page(x, plan, toutes):
    pg, f = x['page'], x['facon']
    q = '%s (%s)' % (pg, x['id'])
    if not os.path.exists(EC + pg):
        pb.append('page absente : ' + q)
        return
    brut = open(EC + pg, 'rb').read()
    txt = brut.decode('utf-8', errors='replace')
    if '</html>' not in txt[-400:]:
        pb.append('page tronquée (pas de </html> à la fin) : ' + q)
    avant = base(pg)
    if f in NOUVELLES and avant is not None:
        pb.append('page déjà au commit de base %s alors que la consigne la crée : %s' % (BASE[:8], q))
    if f not in NOUVELLES and avant is None:
        pb.append('page absente du commit de base %s (façon %s : la page se corrige à sa place) : %s' % (BASE[:8], f, q))
    # images (sauf galerie) et rapport de capture
    if f != 'galerie':
        for v in variantes(pg):
            w = EC + pg[:-5] + '-' + v + '.webp'
            if not os.path.exists(w):
                pb.append('image absente : %s' % w[len(EC):])
                continue
            if os.path.getsize(w) < 5000:
                pb.append('image vide ou tronquée : %s' % w[len(EC):])
            if os.path.getmtime(w) < os.path.getmtime(EC + pg):
                pb.append('image plus vieille que la page : %s' % w[len(EC):])
        rc = rapport_lot(lot)
        nom = pg.split('/')[-1][:-5]
        if rc is None:
            pb.append('rapport de capture absent : dessin-1d/ECH-%s/rapport-cumule.json' % lot)
        elif nom not in rc:
            pb.append('page sans entrée dans le rapport de capture de ECH-%s : %s' % (lot, q))
        else:
            autres = []
            for ligne in rc[nom]:
                if 'contraste' in str(ligne):
                    pb.append('capture : alerte de contraste : %s : %s' % (q, court(str(ligne), 160)))
                else:
                    autres.append(str(ligne))
            if autres:
                av.append('capture : %d alerte(s) hors contraste (non bloquantes, comme porte W) : %s : %s' % (len(autres), q, court(' / '.join(autres), 200)))
    # page de départ, page d'origine, source : identiques au commit de base (départ, origine) ou à la page (copie)
    for role, rel in (('de départ', x.get('depart')), ('d’origine', x.get('origine'))):
        if not rel:
            continue
        b = base_brut(rel)
        if b is None:
            pb.append('page %s absente du commit de base : %s (pour %s)' % (role, rel, q))
        elif not os.path.exists(EC + rel):
            pb.append('page %s absente du dossier : %s' % (role, rel))
        elif open(EC + rel, 'rb').read() != b:
            pb.append('page %s changée depuis le commit de base (elle ne change jamais) : %s' % (role, rel))
    if f == 'copie':
        src = x.get('source')
        if not src or not os.path.exists(EC + src):
            pb.append('source de la copie introuvable : %s → %s' % (q, src))
        elif open(EC + src, 'rb').read() != brut:
            pb.append('copie : pas identique, octet pour octet, à sa source %s : %s' % (src, q))
        return
    ref = None
    if f in NOUVELLES:
        ref = base(x['depart'] or x['origine'] or '') if (x.get('depart') or x.get('origine')) else None
    else:
        ref = avant
    # <title>
    t_now = re.search(r'<title>(.*?)</title>', txt, re.S)
    t_now = ns(H.unescape(t_now.group(1))) if t_now else None
    tt = x.get('title') or {}
    if 'texte' in tt:
        if t_now is None or apo(t_now) != apo(ns(tt['texte'])):
            pb.append('`<title>` « %s » au lieu de « %s » (consignes l. %d) : %s' % (t_now, tt['texte'], tt['ligne'], q))
    elif tt.get('inchange') and ref is not None:
        t_ref = re.search(r'<title>(.*?)</title>', ref, re.S)
        t_ref = ns(H.unescape(t_ref.group(1))) if t_ref else None
        if t_now != t_ref:
            pb.append('`<title>` changé (« %s » → « %s ») alors que la consigne l. %d le dit inchangé : %s' % (t_ref, t_now, tt['ligne'], q))
    # bande
    if f != 'galerie':
        verifier_bande(x, txt, avant, plan, q)
    # pages sans bande : <aside>, titre, liste, CSS .annotation…
    if x.get('sans_bande'):
        verifier_aside(txt, plan, q)
    # textes de l'écran
    verifier_textes(x, txt, ref, q)
    if x.get('galerie'):
        verifier_galerie(x, txt, q)
    for h3 in x.get('cible_h3', []):
        if not re.search(r'<h3\b[^>]*\bid="%s"' % re.escape(h3), txt):
            pb.append('titre `<h3 id="%s">` absent : %s' % (h3, q))
    for n in x.get('non_lus', []):
        av.append('consigne non lue par le générateur, à vérifier à la main, l. %d : %s · %s · %s' % (n['ligne'], court(n['texte'], 120), court(n['raison'], 120), pg))
    for n in x.get('non_verifies', []):
        hp.append('l. %d : %s [%s] · %s' % (n['ligne'], court(n['texte'], 120), court(n['mots'], 70), pg.split('/')[-1]))


def verifier_bande(x, txt, avant, plan, q):
    f = x['facon']
    nouv = items(txt)
    if nouv is None:
        pb.append('bande absente (pas de `<ul class="annotation__liste">`) : ' + q)
        return
    lues = [sans_balises(l_) for l_ in nouv]
    if x.get('bande_incomplete'):
        av.append('bande de la consigne incomplète (lignes illisibles, voir o-plan.txt) : seules les lignes lues se vérifient : ' + q)
    donnees = [b for b in x['bande'] if 'li' in b or b.get('lignes_d_origine')]
    attendu = []  # (genre, texte, ligne des consignes) ; genre « brut » : ligne d'avant, octet pour octet (espaces réduits)
    if f in ('claude', 'part'):
        anc = items(avant or '') or []
        attendu += [('brut', a, None) for a in anc]
        attendu += [('donnee', sans_balises(b['li']), b['ligne']) for b in donnees if 'li' in b]
    elif f == 'part-a-creer':
        o = base(x['origine']) if x.get('origine') else None
        anc = items(o or '') or []
        marqueur = any(b.get('lignes_d_origine') for b in donnees)
        for k, b in enumerate(donnees):
            if b.get('lignes_d_origine'):
                attendu += [('brut', a, None) for a in anc]
            else:
                attendu.append(('donnee', sans_balises(b['li']), b['ligne']))
            if k == 0 and not marqueur:
                attendu += [('brut', a, None) for a in anc]
    else:
        attendu += [('donnee', sans_balises(b['li']), b['ligne']) for b in donnees if 'li' in b]
    # chaque ligne attendue, à sa place : alignement de la bande attendue sur la bande de la page
    import difflib
    cles_att = [('b', t) if g == 'brut' else ('d', t) for g, t, _ in attendu]
    connues = set(cles_att)
    cles_page = []
    for k in range(len(nouv)):
        if ('b', nouv[k]) in connues:
            cles_page.append(('b', nouv[k]))
        elif ('d', lues[k]) in connues:
            cles_page.append(('d', lues[k]))
        else:
            cles_page.append(('x', k))
    manquantes, en_plus = [], []
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, cles_att, cles_page, autojunk=False).get_opcodes():
        if tag != 'equal':
            manquantes += list(range(i1, i2))
            en_plus += list(range(j1, j2))
    textes_en_plus = [lues[j] for j in en_plus if cles_page[j][0] == 'x']
    for i in manquantes:
        g, t, l_ = attendu[i]
        if cles_att[i] in cles_page:
            pb.append('bande : %s pas à sa place (n° %d dans la bande, n° %d attendu) : %s' % (
                'ligne d’avant' if g == 'brut' else 'ligne de la consigne l. %d' % l_, cles_page.index(cles_att[i]) + 1, i + 1, q))
        elif g == 'brut':
            d = proche(sans_balises(t), textes_en_plus)
            pb.append('bande : ligne d’avant n° %d changée ou retirée (« %s »)%s : %s' % (i + 1, court(sans_balises(t), 90), (' ; ' + d) if d else '', q))
        else:
            d = proche(t, textes_en_plus)
            pb.append('bande : ligne de la consigne l. %d %s « %s »%s : %s' % (l_, 'changée' if d else 'absente', court(t, 80), (' ; ' + d) if d else '', q))
    textes_manquants = [sans_balises(attendu[i][1]) for i in manquantes]
    for j in en_plus:
        if cles_page[j][0] != 'x':
            continue  # ligne attendue, pas à sa place : déjà dite
        if CONTRASTE.search(lues[j]):
            av.append('bande : ligne de contraste en plus (permise) : « %s » : %s' % (court(lues[j], 90), q))
        elif not proche(lues[j], textes_manquants):
            pb.append('bande : ligne en plus, qu’aucune consigne ne donne : « %s » : %s' % (court(lues[j], 110), q))
    # marque de la première ligne et ses règles CSS
    if x.get('marque'):
        if not nouv or '<b class="marque marque--%s">' % x['marque'] not in nouv[0]:
            pb.append('bande : première ligne sans `<b class="marque marque--%s">` : %s' % (x['marque'], q))
        st = sans_blancs(styles(txt))
        for cle in ('marque', x['marque']):
            regle = plan['regles_marques'].get(cle)
            if regle and sans_blancs(regle) not in st:
                pb.append('CSS : règle `%s` absente : %s' % (court(regle, 70), q))


def verifier_aside(txt, plan, q):
    tag = plan.get('aside_annotation')
    n = txt.count(tag) if tag else 0
    if n != 1:
        pb.append('page sans bande : `%s` présent %d fois (1 attendu) : %s' % (tag, n, q))
        return
    i = txt.find(tag)
    m = re.search(r'<body\b[^>]*>\s*$', txt[:i])
    if not m:
        pb.append('page sans bande : l’`<aside>` ne vient pas juste après `<body …>` : ' + q)
    fin = txt.find('</aside>', i)
    if fin < 0 or not re.match(r'\s*<div id="app">', txt[fin + len('</aside>'):]):
        pb.append('page sans bande : `<div id="app">` ne suit pas l’`</aside>` : ' + q)
    bloc = txt[i:fin] if fin > 0 else txt[i:]
    if plan.get('titre_annotation') and plan['titre_annotation'] not in sans_balises(bloc):
        pb.append('page sans bande : titre « %s » absent de l’`<aside>` : %s' % (plan['titre_annotation'], q))
    if plan.get('liste_annotation') and plan['liste_annotation'] not in bloc:
        pb.append('page sans bande : `%s` absent de l’`<aside>` : %s' % (plan['liste_annotation'], q))
    ca = plan.get('css_annotation') or {}
    if ca.get('depuis'):
        modele = base(ca['depuis'])
        if modele is None:
            pb.append('page modèle de la CSS de l’`<aside>` introuvable au commit de base : ' + ca['depuis'])
        else:
            st = sans_blancs(styles(txt))
            manque = [r_ for r_ in regles_css(modele, ca['prefixe']) if r_ not in st]
            if manque:
                pb.append('page sans bande : %d règle(s) CSS `%s…` de %s absente(s) (ex. `%s`) : %s' % (
                    len(manque), ca['prefixe'], ca['depuis'].split('/')[-1], court(manque[0], 80), q))


def verifier_textes(x, txt, ref, q):
    e_seul = norm(ecran(txt))
    e_attr = e_seul + ' ' + norm(attributs(txt))
    e_ref = norm(ecran(ref)) if ref is not None else None
    bal = balisage(txt)
    bal_ref = balisage(ref) if ref is not None else None
    presents = [norm(v['texte']) for v in x['verifs'] if v['quoi'] == 'present']
    for v in x['verifs']:
        quoi, l_ = v['quoi'], v.get('ligne')
        if quoi in ('present', 'repere'):
            t = norm(v['texte'])
            if len(t) < 2 and not v.get('au_moins'):
                av.append('texte trop court pour se vérifier, l. %d : « %s » : %s' % (l_, v['texte'], q))
                continue
            if v.get('au_moins'):
                n = compte(t, e_attr)
                if n < v['au_moins']:
                    pb.append('« %s » à l’écran %d fois, %d attendues (consignes l. %d) : %s' % (court(t, 80), n, v['au_moins'], l_, q))
                continue
            if not trouve(t, e_attr):
                (pb if quoi == 'present' else av).append('%s « %s » absent de l’écran (consignes l. %d) : %s' % (
                    'texte' if quoi == 'present' else 'repère', court(v['texte'], 90), l_, q))
        elif quoi == 'parti':
            t = norm(v['texte'])
            if '…' in t:
                # texte abrégé par « … » : son plus long morceau se compte
                t = max((m.strip() for m in t.split('…')), key=len)
            if len(t) < 3:
                av.append('texte retiré trop court pour se vérifier, l. %d : « %s » : %s' % (l_, v['texte'], q))
                continue
            n = compte(t, e_seul)
            # le texte d'avant peut rester dans un texte d'après qui le contient (« a » dans « b »)
            n -= sum(compte(t, b) * compte(b, e_seul) for b in presents if b != t and t in b)
            if v['mode'] in ('tous', 'zero'):
                if n > 0:
                    pb.append('« %s » encore à l’écran (%d fois ; la consigne l. %d le retire) : %s' % (court(v['texte'], 90), n, l_, q))
            else:
                if e_ref is None:
                    av.append('« %s » : pas de page de référence au commit de base pour compter ce qui part : %s' % (court(v['texte'], 80), q))
                    continue
                n0 = compte(t, e_ref)
                lim = max(0, n0 - (v.get('n') or 1))
                if n > lim:
                    # l'élément nommé par ce texte (même balise, même classe) est-il parti ? le texte peut venir d'un autre élément
                    s_ref, s_now = signatures(ref, t), signatures(txt, t)
                    n0s = sum(s_ref.values())
                    n1s = sum(s_now.get(k_, 0) for k_ in s_ref)
                    if n0s and n1s <= max(0, n0s - (v.get('n') or 1)):
                        av.append('« %s » encore %d fois à l’écran (%d au commit de base ; consignes l. %d), mais l’élément d’avant (%s) est parti : '
                                  'le texte vient d’un autre élément, à relire : %s' % (court(v['texte'], 80), n, n0, l_, ', '.join('`<%s class="%s">`' % k_ for k_ in s_ref), q))
                    else:
                        pb.append('« %s » encore %d fois à l’écran (%d au commit de base ; la consigne l. %d en retire %d) : %s' % (
                            court(v['texte'], 80), n, n0, l_, v.get('n') or 1, q))
        elif quoi == 'balisage_parti':
            t = code(v['texte'])
            if len(t) < 3:
                continue
            n = bal.count(t)
            if v['mode'] in ('tous', 'zero'):
                if n > 0:
                    pb.append('code `%s` encore dans la page (%d fois ; consignes l. %d) : %s' % (court(v['texte'], 80), n, l_, q))
            else:
                if bal_ref is None:
                    av.append('code `%s` : pas de page de référence : %s' % (court(v['texte'], 80), q))
                    continue
                n0 = bal_ref.count(t)
                lim = max(0, n0 - (v.get('n') or 1))
                if n > lim:
                    pb.append('code `%s` encore %d fois dans la page (%d au commit de base ; consignes l. %d) : %s' % (
                        court(v['texte'], 80), n, n0, l_, q))
        elif quoi == 'balisage_present':
            t = code(v['texte'])
            morceaux = [m.strip() for m in t.split('…') if m.strip()]
            if not en_ordre(morceaux, bal, 6000):
                d = ''
                if len(morceaux) == 1 or not en_ordre(morceaux[:1], bal):
                    k = 0
                    while k < len(morceaux[0]) and morceaux[0][:k + 1] in bal:
                        k += 1
                    d = ' ; la page a le début jusqu’au caractère %d (« …%s »)' % (k, morceaux[0][max(0, k - 30):k + 10])
                pb.append('code `%s` absent de la page (consignes l. %d)%s : %s' % (court(v['texte'], 90), l_, d, q))
        elif quoi == 'lien':
            t = norm(v['texte'])
            a = [z for z in ancres(txt) if z[2] == t]
            if not a:
                a2 = [z for z in ancres(txt) if t in z[2]]
                pb.append('lien « %s » absent (consignes l. %d)%s : %s' % (court(v['texte'], 80), l_, ' ; un lien le contient : « %s »' % court(a2[0][2], 80) if a2 else '', q))
            elif not any(z[1] == v['href'] for z in a):
                pb.append('lien « %s » vers %s au lieu de %s (consignes l. %d) : %s' % (court(v['texte'], 80), a[0][1], v['href'], l_, q))
        elif quoi == 'lien_entre':
            t = norm(v['texte'])
            ls = ancres(txt)
            k = next((i for i, z in enumerate(ls) if z[2] == t and z[1] == v['href']), None)
            a, b = norm(v['entre'][0]), norm(v['entre'][1])
            if k is None:
                pb.append('lien « %s » vers %s absent (consignes l. %d) : %s' % (v['texte'], v['href'], l_, q))
            elif not (k > 0 and ls[k - 1][2] == a and k + 1 < len(ls) and ls[k + 1][2] == b):
                pb.append('lien « %s » pas entre « %s » et « %s » (liens voisins : « %s » et « %s » ; consignes l. %d) : %s' % (
                    v['texte'], v['entre'][0], v['entre'][1], ls[k - 1][2] if k > 0 else '—', ls[k + 1][2] if k + 1 < len(ls) else '—', l_, q))
        elif quoi == 'conteneur':
            t = sans_bande(txt)
            bon = False
            for m in re.finditer(r'<[a-zA-Z0-9]+\b[^>]*\bclass="(?:[^"]*\s)?%s(?:\s[^"]*)?"[^>]*>' % re.escape(v['classe']), t):
                e_in = norm(ecran(element_entier(t, m.start())) + ' ' + attributs(element_entier(t, m.start())))
                if all(trouve(norm(y), e_in) for y in v['textes']):
                    bon = True
                    break
            if not bon:
                pb.append('« %s » pas tous dans un élément `.%s` (consignes l. %d) : %s' % (' », « '.join(v['textes']), v['classe'], l_, q))
        elif quoi == 'ordre':
            ts = [norm(y) for y in v['textes']]
            if all(trouve(y, e_attr) for y in ts) and not en_ordre(ts, e_attr):
                pb.append('« %s » pas dans cet ordre (consignes l. %d) : %s' % (' », « '.join(v['textes']), l_, q))
        elif quoi == 'aspect':
            hp.append('l. %d : aspect de « %s » (la porte ne compare pas l’aspect) · %s' % (l_, court(v['texte'], 60), x['page'].split('/')[-1]))


def verifier_galerie(x, txt, q):
    g = x['galerie']
    dossier = x['page'].rsplit('/', 1)[0]
    # sommaire : chaque <li> donné, à sa place
    lis = [(m.start(), m.group(0)) for m in re.finditer(r'<li\b[^>]*>.*?</li>', txt, flags=re.S)]
    prec = None
    for s in g['sommaire']:
        voulu = code(s['li'])
        k = next((i for i, (_, l_) in enumerate(lis) if code(l_) == voulu), None)
        if k is None:
            pb.append('sommaire : `%s` absent (consignes l. %d) : %s' % (court(s['li'], 100), s['ligne'], q))
            prec = None
            continue
        if s.get('apres'):
            a = norm(s['apres'])
            j = next((i for i, (_, l_) in enumerate(lis) if norm(sans_balises(l_)).startswith(a)), None)
            if j is None:
                av.append('sommaire : repère « %s » introuvable (consignes l. %d) : %s' % (s['apres'], s['ligne'], q))
            elif k != j + 1:
                pb.append('sommaire : `%s` pas juste après « %s » (consignes l. %d) : %s' % (court(s['li'], 80), sans_balises(lis[j][1]), s['ligne'], q))
        elif prec is not None and k != prec + 1:
            pb.append('sommaire : `%s` pas juste après la ligne d’avant de la consigne (l. %d) : %s' % (court(s['li'], 80), s['ligne'], q))
        prec = k
    # place du groupe : après la dernière carte de <X>, avant la section ou le titre donné ;
    # W15 : chaque carte et chaque titre peuvent porter la place de leur propre ligne « Groupe »
    def place(apres, avant_):
        d_, f_ = None, None
        if apres:
            xs_ = [m_ for m_ in re.finditer(r'<section class="ecran" id="([^"]+)"', txt)
                   if (m_.group(1) == apres or m_.group(1).startswith(apres + '-')) and m_.group(1) not in noms_nouveaux]
            if xs_:
                d_ = xs_[-1].start()
            else:
                pb.append('galerie : aucune carte de %s, la place du groupe ne se vérifie pas : %s' % (apres, q))
        a_ = avant_ or {}
        if 'code' in a_:
            f_ = txt.find(a_['code'])
            if f_ < 0:
                pb.append('galerie : `%s` introuvable : %s' % (a_['code'], q))
                f_ = None
        elif 'texte' in a_:
            t_ = norm(a_['texte'])
            f_ = next((m_.start() for m_ in re.finditer(r'<h[1-6]\b[^>]*>.*?</h[1-6]>', txt, flags=re.S) if norm(sans_balises(m_.group(0))) == t_), None)
            if f_ is None:
                f_ = next((m_.start() for m_ in re.finditer(r'<(section|div|h[1-6])\b[^>]*>', txt) if norm(sans_balises(txt[m_.start():m_.start() + 400])).startswith(t_)), None)
            if f_ is None:
                pb.append('galerie : section « %s » introuvable : %s' % (a_['texte'], q))
        return d_, f_
    noms_nouveaux = {c_['nom'] for c_ in g['cartes']}
    places = {}
    for el_ in g['titres'] + g['cartes']:
        cle_ = (el_.get('apres_cartes_de'), json.dumps(el_.get('avant'), ensure_ascii=False, sort_keys=True))
        if el_.get('apres_cartes_de') is not None and cle_ not in places:
            places[cle_] = place(el_.get('apres_cartes_de'), el_.get('avant'))
    def place_de(el_):
        cle_ = (el_.get('apres_cartes_de'), json.dumps(el_.get('avant'), ensure_ascii=False, sort_keys=True))
        return places.get(cle_, (debut, fin))
    debut, fin = None, None
    if g.get('apres_cartes_de') and not any(el_.get('apres_cartes_de') for el_ in g['titres'] + g['cartes']):
        xs = [m for m in re.finditer(r'<section class="ecran" id="([^"]+)"', txt) if m.group(1) == g['apres_cartes_de'] or m.group(1).startswith(g['apres_cartes_de'] + '-')]
        if xs:
            debut = xs[-1].start()
        else:
            pb.append('galerie : aucune carte de %s, la place du groupe ne se vérifie pas : %s' % (g['apres_cartes_de'], q))
    av_ = g.get('avant') or {}
    if 'code' in av_:
        fin = txt.find(av_['code'])
        if fin < 0:
            pb.append('galerie : `%s` introuvable : %s' % (av_['code'], q))
            fin = None
    elif 'texte' in av_:
        t = norm(av_['texte'])
        fin = next((m.start() for m in re.finditer(r'<h[1-6]\b[^>]*>.*?</h[1-6]>', txt, flags=re.S) if norm(sans_balises(m.group(0))) == t), None)
        if fin is None:
            fin = next((m.start() for m in re.finditer(r'<(section|div|h[1-6])\b[^>]*>', txt) if norm(sans_balises(txt[m.start():m.start() + 400])).startswith(t)), None)
        if fin is None:
            pb.append('galerie : section « %s » introuvable : %s' % (av_['texte'], q))
    # titres h3
    pos_h3 = {}
    for h in g['titres']:
        m = re.search(r'<h3\b[^>]*\bid="%s"[^>]*>(.*?)</h3>' % re.escape(h['id']), txt, flags=re.S)
        if not m:
            pb.append('galerie : titre `<h3 id="%s">` absent (consignes l. %d) : %s' % (h['id'], h['ligne'], q))
            continue
        pos_h3[h['id']] = m.start()
        if norm(sans_balises(m.group(1))) != norm(h['texte']):
            pb.append('galerie : titre `<h3 id="%s">` « %s » au lieu de « %s » : %s' % (h['id'], court(sans_balises(m.group(1)), 90), court(h['texte'], 90), q))
        debut_, fin_ = place_de(h)
        if (debut_ is not None and m.start() < debut_) or (fin_ is not None and m.start() > fin_):
            pb.append('galerie : titre `<h3 id="%s">` hors de sa place (après les cartes de %s, avant %s) : %s' % (h['id'], g.get('apres_cartes_de'), court(json.dumps(av_, ensure_ascii=False), 60), q))
    # cartes
    dern = -1
    for c in g['cartes']:
        m = re.search(r'<section class="ecran" id="%s">' % re.escape(c['nom']), txt)
        if not m:
            pb.append('galerie : carte `<section class="ecran" id="%s">` absente (consignes l. %d) : %s' % (c['nom'], c['ligne'], q))
            continue
        el = element_entier(txt, m.start())
        tete = re.search(r'<div class="ecran__tete">(.*?)</div>', el, flags=re.S)
        if not tete:
            pb.append('galerie : carte %s sans `<div class="ecran__tete">` : %s' % (c['nom'], q))
        else:
            h3 = re.search(r'<h3\b[^>]*>(.*?)</h3>', tete.group(1), flags=re.S)
            et = re.search(r'<span class="etiquette">(.*?)</span>', tete.group(1), flags=re.S)
            fi = re.search(r'<span class="fichier">(.*?)</span>', tete.group(1), flags=re.S)
            if c.get('titre') and (not h3 or norm(sans_balises(h3.group(1))) != norm(c['titre'])):
                pb.append('galerie : carte %s, titre « %s » au lieu de « %s » : %s' % (c['nom'], sans_balises(h3.group(1)) if h3 else '—', c['titre'], q))
            if c.get('etiquette') and (not et or norm(sans_balises(et.group(1))) != norm(c['etiquette'])):
                pb.append('galerie : carte %s, étiquette « %s » au lieu de « %s » : %s' % (c['nom'], sans_balises(et.group(1)) if et else '—', c['etiquette'], q))
            if not fi or sans_balises(fi.group(1)) != c['nom']:
                pb.append('galerie : carte %s, nom du fichier « %s » : %s' % (c['nom'], sans_balises(fi.group(1)) if fi else '—', q))
        lien = re.search(r'<a\b[^>]*href="%s\.html"[^>]*>(.*?)</a>' % re.escape(c['nom']), el, flags=re.S)
        if not lien:
            pb.append('galerie : carte %s sans lien vers %s.html : %s' % (c['nom'], c['nom'], q))
        elif g.get('texte_du_lien') and norm(sans_balises(lien.group(1))) != norm(g['texte_du_lien']):
            pb.append('galerie : carte %s, lien « %s » au lieu de « %s » : %s' % (c['nom'], sans_balises(lien.group(1)), g['texte_du_lien'], q))
        if c.get('phrase'):
            # W14, gardé en W15 : la phrase de la carte est le texte du <p> qui porte le lien vers la page, le lien ôté
            par = next((pp for pp in re.finditer(r'<p\b[^>]*>(.*?)</p>', el, flags=re.S)
                        if re.search(r'href="%s\.html"' % re.escape(c['nom']), pp.group(1))), None)
            if par is None:
                pb.append('galerie : carte %s sans `<p>` qui porte le lien et sa phrase : %s' % (c['nom'], q))
            else:
                phrase = norm(sans_balises(re.sub(r'<a\b[^>]*>.*?</a>', '', par.group(1), flags=re.S)))
                if phrase != norm(c['phrase']):
                    pb.append('galerie : carte %s, phrase « %s » au lieu de « %s » (consignes l. %d) : %s' % (
                        c['nom'], court(phrase, 90), court(c['phrase'], 90), c['ligne'], q))
        imgs = re.findall(r'<img\b[^>]*\bsrc="([^"]+)"', el)
        for v in variantes(dossier + '/' + c['nom'] + '.html'):
            w = '%s-%s.webp' % (c['nom'], v)
            if w not in imgs:
                pb.append('galerie : carte %s sans figure %s : %s' % (c['nom'], w, q))
            elif not os.path.exists(EC + dossier + '/' + w):
                pb.append('galerie : figure %s/%s introuvable : %s' % (dossier, w, q))
        debut_, fin_ = place_de(c)
        if (debut_ is not None and m.start() < debut_) or (fin_ is not None and m.start() > fin_):
            pb.append('galerie : carte %s hors de sa place (après les cartes de %s, avant %s) : %s' % (c['nom'], g.get('apres_cartes_de'), court(json.dumps(av_, ensure_ascii=False), 60), q))
        if c.get('h3') in pos_h3 and m.start() < pos_h3[c['h3']]:
            pb.append('galerie : carte %s avant son titre `<h3 id="%s">` : %s' % (c['nom'], c['h3'], q))
        if m.start() < dern:
            pb.append('galerie : carte %s pas dans l’ordre de la consigne : %s' % (c['nom'], q))
        dern = m.start()


def verifier_lisezmoi(plan):
    lz = EC + 'images-module-1d/LISEZMOI-ECH-%s.md' % lot
    if not os.path.exists(lz):
        pb.append('LISEZMOI absent : images-module-1d/LISEZMOI-ECH-%s.md' % lot)
        return
    t = open(lz, encoding='utf-8').read()
    if plan['en_tete_lisezmoi'] not in t.splitlines():
        pb.append('LISEZMOI-ECH-%s.md : en-tête pas exactement « %s »' % (lot, plan['en_tete_lisezmoi']))
    for x in pages_lot:
        d, b = x['page'][:-5].split('/', 1)
        if not re.search(r'^\|\s*`?%s/?`?\s*\|\s*`?%s`?\s*\|' % (re.escape(d), re.escape(b)), t, flags=re.M):
            pb.append('LISEZMOI-ECH-%s.md sans ligne pour %s' % (lot, x['page']))


def pages_hors_plan(plan):
    toutes = {x['page'] for xs in plan['lots'].values() for x in xs}
    chg = set(git('diff', '--name-only', BASE).stdout.split('\n'))
    chg |= set(git('ls-files', '--others', '--exclude-standard').stdout.split('\n'))
    chg.discard('')
    hors_ec = []
    for f in sorted(chg):
        if f == PREF + 'donnees-fixes-des-images.md':
            # seul ajout permis, fait par Claude et non par un agent : les lignes « États illustratifs du lot W15 », à la fin,
            # sans toucher une ligne du commit de base (comme la porte W)
            avant_df = git('show', BASE + ':' + f).stdout.splitlines()
            apres_df = open(os.path.join(DEPOT, f), encoding='utf-8').read().splitlines()
            ajout = apres_df[len(avant_df):]
            if apres_df[:len(avant_df)] != avant_df:
                pb.append('données fixes : une ligne du commit de base a changé (seules des lignes s’ajoutent, à la fin)')
            elif not ajout or any(not l_.startswith('- États illustratifs du lot W15 ') for l_ in ajout):
                pb.append('données fixes : ligne ajoutée hors des « États illustratifs du lot W15 »')
            else:
                av.append('données fixes : %d ligne(s) « États illustratifs du lot W15 » ajoutée(s) à la fin' % len(ajout))
            continue
        if PROTEGES.search(f):
            pb.append('fichier qu’aucun lot ne touche, changé depuis le commit de base : ' + f)
            continue
        if not f.startswith(PREF):
            hors_ec.append(f)
            continue
        rel = f[len(PREF):]
        if HORS.search(rel):
            continue
        if rel.endswith('.html') or rel.endswith('.webp'):
            pg = rel if rel.endswith('.html') else re.sub(r'-(clair|sombre)-(1280|390|a4)(-\d+)?\.webp$', '.html', rel)
            if pg in toutes:
                continue
            pb.append('%s hors plan changée ou ajoutée : %s' % ('page' if rel.endswith('.html') else 'image', rel))
        elif re.fullmatch(r'images-module-1d/LISEZMOI-ECH-W15[a-z]\.md', rel):
            continue
        else:
            av.append('fichier de EC changé hors des pages : ' + rel)
    if hors_ec:
        dossiers = collections.Counter(re.sub(r'^((?:[^/]+/){0,2}).*$', r'\1', f) for f in hors_ec)
        av.append('fichiers changés hors de EC (aucun n’est une page ; pas de l’ouvrage des lots W15) : %s' % ', '.join(
            '%s (%d)' % kv for kv in sorted(dossiers.items())))


def venue_de_la_consigne(e, x):
    """Erreur d'un contrôle que le texte même de la consigne fait naître : un texte retiré par la consigne et encore cité par une ligne
    d'avant de la bande (bande-ecran), ou le mot ou la date en faute pris dans un texte que la consigne fait écrire. Renvoie la ligne des
    consignes, ou None."""
    import difflib
    if e['sorte'] == 'bande-ecran':
        cote = norm(' '.join(str(e.get(k_, '')) for k_ in ('avant', 'apres')))
        for v in x['verifs']:
            if v['quoi'] == 'parti' and len(norm(v['texte'])) >= 8 and norm(v['texte']) in cote:
                return 'l. %d retire « %s », que cite une ligne d’avant de la bande, gardée telle quelle' % (v['ligne'], court(v['texte'], 50))
        return None
    ecran_e = norm(re.sub(r'^écran : « …?|…? »$', '', str(e.get('ecran', ''))))
    if len(ecran_e) < 20:
        return None
    textes = [(norm(v['texte']), v['ligne']) for v in x['verifs'] if v['quoi'] == 'present']
    textes += [(norm(sans_balises(b['li'])), b['ligne']) for b in x['bande'] if 'li' in b]
    milieu = len(ecran_e) // 2
    for t, l_ in textes:
        if len(t) < 20:
            continue
        m = difflib.SequenceMatcher(None, ecran_e, t, autojunk=False).find_longest_match(0, len(ecran_e), 0, len(t))
        if m.size < 20:
            continue
        morceau = ecran_e[m.a:m.a + m.size]
        if e.get('mot'):
            if norm(e['mot']) in morceau:
                return 'l. %d fait écrire « %s »' % (l_, court(t, 60))
        elif m.a <= milieu <= m.a + m.size:
            return 'l. %d fait écrire « %s »' % (l_, court(t, 60))
    return None


def controles(plan):
    res = arg('--resultats')
    if res is None:
        date = 'porte-' + (lot or 'hors-lot-W15')
        r = subprocess.run([sys.executable, '-I', CTRL + 'tout.py', '--date', date], cwd=CTRL, capture_output=True, text=True)
        if r.returncode != 0:
            pb.append('controles/tout.py a échoué : ' + (r.stderr or r.stdout)[-600:])
        res = CTRL + 'resultats/' + date
        if os.path.isdir(res):
            with open(os.path.join(res, 'pages-suivies.json'), 'w', encoding='utf-8') as f:
                f.write(open(CTRL + 'pages-suivies.json', encoding='utf-8').read())
    res = res if res.startswith('/') else os.path.join(R, res)
    if not os.path.isdir(res):
        pb.append('résultats des contrôles absents : ' + res)
        return res, None, {}
    ref = arg('--avant')
    if ref is None:
        ref = CTRL + 'resultats/base-W15'
        if not os.path.isdir(ref):
            pb.append('résultats du commit de base absents (controles/resultats/base-W15) : l’appelant lance d’abord, une fois, '
                      '`python3 -I tout.py --date base-W15` dans controles/, sur le commit c34554af, sans aucun changement en cours')
    ref = ref if ref.startswith('/') else os.path.join(R, ref)
    if not os.path.isdir(ref) and arg('--avant') is not None:
        pb.append('résultats d’avant le lot absents : %s' % ref)

    def erreurs_de(d0):
        out = []
        for sous in ('', 'site-public'):
            d = os.path.join(d0, sous)
            for f in sorted(os.listdir(d)) if os.path.isdir(d) else []:
                if f.endswith('.json') and f not in ('resume.json', 'pages-suivies.json'):
                    j = json.load(open(os.path.join(d, f), encoding='utf-8'))
                    if isinstance(j, dict) and 'erreurs' in j:
                        out += [dict(e, sorte=f[:-5]) for e in j['erreurs']]
        return out

    erreurs = erreurs_de(res)
    deja = {(e['sorte'], e.get('page'), e.get('genre'), ns(e.get('ecran', ''))) for e in erreurs_de(ref)} if os.path.isdir(ref) else set()
    lot_pages = {x['page']: x for x in pages_lot}
    nommees = {(x['page'], SORTE_DU_SCRIPT[er]) for x in pages_lot for b in x['bande'] if 'li' in b
               for er in re.findall(r'\b(c-[a-z-]+)\b', b['li']) if er in SORTE_DU_SCRIPT}
    for e in erreurs:
        accord = e['sorte'] in ACCORD_DONNEES
        x = lot_pages.get(e['page'])
        if x is not None:
            refs = [e['page']] + [r_ for r_ in (x.get('depart'), x.get('origine'), x.get('source')) if r_]
            herite = next((r_ for r_ in refs if (e['sorte'], r_, e.get('genre'), ns(e.get('ecran', ''))) in deja), None)
            de_la_consigne = venue_de_la_consigne(e, x)
            if de_la_consigne and not accord and not herite:
                pb.append('erreur d’un contrôle venue du texte même de la consigne (%s), à trancher par l’appelant, pas par le dessinateur : %s · %s · %s · %s' % (
                    de_la_consigne, e['sorte'], e['page'], e.get('genre'), court(e.get('ecran', ''), 110)))
            elif accord or herite:
                av.append('%serreur sur une page du lot : %s · %s · %s · %s' % (
                    'accord des données d’exemple, ne bloque pas : ' if accord else 'déjà là au commit de base sur %s : ' % herite,
                    e['sorte'], e['page'], e.get('genre'), court(e.get('ecran', ''), 90)))
            else:
                pb.append('erreur d’un contrôle sur une page du lot : %s · %s · %s · %s' % (e['sorte'], e['page'], e.get('genre'), court(e.get('ecran', ''), 110)))
        elif (e['page'], e['sorte']) in nommees:
            (av if accord else pb).append('erreur qu’une ligne de bande du lot nomme, restée : %s · %s' % (e['sorte'], e['page']))
    c_av, c_ap = comptes(ref), comptes(res)
    for s, n in c_ap.items():
        if s in c_av and n > c_av[s]:
            av.append('compte monté (avertissement seulement, décision du 19/12/2026) : %s %d → %d' % (s, c_av[s], n))
        elif s not in c_av:
            av.append('contrôle sans compte d’avant (%s) : %s %d' % (os.path.basename(ref), s, n))
    sp_av, sp_ap = comptes(ref, True), comptes(res, True)
    for s, n in sp_ap.items():
        if s in sp_av and n > sp_av[s]:
            av.append('compte monté (site public, avertissement seulement) : %s %d → %d' % (s, sp_av[s], n))
    if res.startswith(CTRL + 'resultats/porte-') and not arg('--depot'):
        conf = open(CTRL + 'conflits.md', encoding='utf-8').read()
        if any(l_.startswith('## ') for l_ in conf.splitlines()):
            pb.append('conflit du registre ouvert (controles/conflits.md)')
    return res, ref, c_ap


def groupes_de_copies(plan, res):
    f0 = PORTE_P + '/pages-suivies.json'
    if not os.path.exists(f0):
        pb.append('groupes de copies de la porte de la passe P absents : ' + f0)
        return
    ps0 = json.load(open(f0, encoding='utf-8'))
    f1 = os.path.join(res, 'pages-suivies.json') if res and os.path.exists(os.path.join(res, 'pages-suivies.json')) else CTRL + 'pages-suivies.json'
    ps1 = json.load(open(f1, encoding='utf-8'))
    ecartees1 = {x['page']: x for x in ps1['ecartees']}
    lot_de = {x['page']: k for k, xs in plan['lots'].items() for x in xs}
    for k, xs in plan['lots'].items():
        for x in xs:
            for r_ in (x.get('depart'), x.get('origine')):
                if r_:
                    lot_de.setdefault(r_, k)
    # pages retirées par un lot W d'avant (etude-w/plan.json, « pages_retirees ») : leur groupe de copies n'existe plus
    plan_w = R + 'etude-w/plan.json'
    retirees = set(json.load(open(plan_w, encoding='utf-8')).get('pages_retirees', [])) if os.path.exists(plan_w) else set()
    for g in ps0['groupes_de_copies']:
        for cp in g['copies']:
            x = ecartees1.get(cp)
            if cp in retirees or g['source'] in retirees:
                continue
            if x is None or x['raison'] != 'copie identique':
                lots_g = {lot_de[q] for q in (cp, g['source']) if q in lot_de}
                if lot and lots_g and lot not in lots_g:
                    av.append('groupe de copies d’un autre lot (%s), pas identique : %s (copie de %s)' % (', '.join(sorted(lots_g)), cp, g['source']))
                else:
                    pb.append('groupe de copies plus identique : %s (copie de %s)' % (cp, g['source']))


def main():
    global BASE, lot, pages_lot
    r = git('rev-parse', '--verify', BASE_DEMANDEE + '^{commit}')
    if r.returncode != 0:
        pb.append('commit de base %s introuvable dans %s' % (BASE_DEMANDEE, DEPOT))
        return None
    BASE = r.stdout.strip()
    if not BASE.startswith('c34554af'):
        av.append('base %s différente du commit c34554af des consignes' % BASE[:8])
    plan = charger_plan()
    if plan is None:
        return None
    hors_lot = '--hors-lot' in sys.argv
    lot = None if hors_lot else next((a for a in sys.argv[1:] if re.fullmatch(r'W15[a-z]', a)), None)
    if not hors_lot and lot not in plan['lots']:
        pb.append('lot inconnu : %s (lots du plan : %s)' % (lot, ', '.join(plan['lots'])))
        return None
    pages_lot = plan['lots'][lot] if lot else []
    if arg('--pages'):
        seules = set(arg('--pages').split(','))
        inconnues = seules - {x['page'] for x in pages_lot}
        if inconnues:
            pb.append('--pages : pages hors du lot %s : %s' % (lot, ', '.join(sorted(inconnues))))
            return None
        pages_lot = [x for x in pages_lot if x['page'] in seules]
        av.append('essai sur %d page(s) du lot seulement (--pages)' % len(pages_lot))
    if arg('--depot') and not arg('--resultats'):
        pb.append('--depot (essai sur une copie) demande --resultats : les contrôles ne se lancent que sur le dossier de travail')
        return None
    toutes = {x['page']: x for xs in plan['lots'].values() for x in xs}
    # 1. pages du lot
    for x in pages_lot:
        try:
            verifier_page(x, plan, toutes)
        except Exception as e:  # une page illisible ne doit pas cacher les autres
            pb.append('la porte n’a pas pu vérifier %s : %s' % (x['page'], court('%s: %s' % (type(e).__name__, e), 200)))
    if lot:
        verifier_lisezmoi(plan)
        for n in plan['notes_des_lots'].get(lot, []):
            hp.append('l. %d (ligne du lot) : %s' % (n['ligne'], court(n['texte'], 150)))
    # 2. pages hors plan
    pages_hors_plan(plan)
    # 3. contrôles
    res, ref, c_ap = controles(plan)
    # 4. groupes de copies
    groupes_de_copies(plan, res)
    return {'ref': ref, 'c_ap': c_ap}


if __name__ == '__main__':
    info = None
    try:
        info = main()
    except Exception:
        pb.append('la porte a planté : ' + court(traceback.format_exc().replace('\n', ' | '), 600))
    info = info or {}
    tete = '%s : %d pages ; %d problèmes ; %d avertissements ; base %s ; comptes %s (avant : %s)' % (
        lot or ('hors lot' if '--hors-lot' in sys.argv else '?'), len(pages_lot), len(pb), len(av), (BASE or BASE_DEMANDEE)[:8],
        ', '.join('%s %d' % kv for kv in (info.get('c_ap') or {}).items()), os.path.basename(info.get('ref') or '—'))
    sortie = [tete] + ['  PROBLÈME ' + l_ for l_ in pb] + ['  à relire ' + l_ for l_ in av]
    if hp:
        sortie += ['  Ce que la porte ne vérifie pas (phrases des consignes lues sans vérification possible) :'] + ['  hors porte ' + l_ for l_ in hp]
    print('\n'.join(sortie[:1 + len(pb) + len(av)]))
    if hp:
        print('  (%d phrases hors porte : voir le compte rendu)' % len(hp))
    f = arg('--sortie') or ICI + 'o-porte-%s%s.txt' % (lot or 'hors-lot', '-essai' if arg('--depot') else '')
    with open(f, 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(sortie) + '\n')
    sys.exit(1 if pb else 0)
