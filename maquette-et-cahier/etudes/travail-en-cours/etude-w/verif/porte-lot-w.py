"""Porte d'un lot du plan W (W1, W1b, W2, W3, W6), copie de etude-abonnements/verif/porte-lot-ab.py : le lot n'est fait que si
tout passe.

Changé pour les lots W (19/12/2026, décision de l'éditeur du 19/12/2026 : le zéro erreur vaut pour le code, pas pour la maquette ;
nouveau-piliqi.md l. 41) : plan etude-w/plan.json (réduit le 19/12/2026, scripts/reduire_plan_w.py), sortie etude-w/verif/, lots
W<n> et W1b ; base 7464d804 (passe C : les pages W y ont déjà la palette de la passe C, aucune étape de palette) ; --avant par défaut
controles/resultats/porte-<lot précédent dans l'ordre W1, W1b, W2, W3, W6>, ou controles/resultats/porte-C s'il n'existe pas ;
façons « claude », « cabinet », « part », « part-a-creer » (page à part à créer), « part-passe-c » (page à part que la passe C a créée,
lue comme une page existante, sa page d'origine inchangée), « copie », « nouveau » ; page dont l'écran ne change pas (seuls
changements « Ajout · ligne de bande seule : … l'écran ne change pas ») : images gardées, écran identique à celui du commit de base ;
chaque ligne « bande » du plan dans la bande de la page (sauf une copie, qui prend les lignes nouvelles de sa source) ; sur un écran
nouveau, chacun des « textes de cet état » à l'écran (texte ou attributs) ; pages de site-public/ contrôlées (SP10, SP14, SP15),
erreurs des contrôles du site public (resultats/<date>/site-public/) comprises ; pages hors plan : les pages, images et LISEZMOI des
lots AB (etude-abonnements/plan.json) et K (etude-caisses/plan.json), dessinés en même temps, s'acceptent (avertissement) ; un compte
de contrôle plus haut et une erreur d'un contrôle d'accord des données d'exemple (ACCORD_DONNEES) ne sont que des avertissements.

Usage :
  flock /tmp/claude-0/s/776445562285/scratchpad/etude-v/verif/porte.lock python3 -I porte-lot-w.py W1 --base 7464d804 --sans-comptes \
      --avant /tmp/claude-0/s/776445562285/scratchpad/controles/resultats/porte-C
                                 vérifie le lot W1 (lance controles/tout.py --date porte-W1 sur le dossier de travail)
  python3 -I porte-lot-w.py --hors-lot --base 7464d804
                                 vérifie seulement ce qui vaut hors de tout lot (pages hors plan, comptes, copies)
Options :
  --base <commit>         commit d'avant les lots (obligatoire : 7464d804, la passe C) ; chaque page se compare à son état dans ce
                          commit
  --resultats <dossier>   lit des résultats déjà faits (controles/resultats/<date>) au lieu de lancer controles/tout.py
  --sans-comptes          gardé pour la commande des consignes : un compte de contrôle plus haut n'est de toute façon qu'un
                          avertissement (décision du 19/12/2026)
  --avant <dossier>       résultats d'avant le lot, pour les comptes
  --depot <dossier>       essai : dépôt de la maquette à lire au lieu de scratchpad/maquette (copie hors de la maquette, au même
                          plan de dossiers) ; demande --resultats ; la sortie va dans o-porte-<lot>-essai.txt
  --pages <page>[,<page>] essai : ne vérifie, dans le lot, que ces pages (et leurs lignes du LISEZMOI)
  --rapport <fichier>     essai : rapport de capture à lire au lieu de dessin-1d/ECH-<lot>/rapport-cumule.json
Se lance sous flock /tmp/claude-0/s/776445562285/scratchpad/etude-v/verif/porte.lock.

Vérifications :
  1. pages du lot : page complète ; images (quatre, ou celles de dessin-26b/variantes.json ; une longue page du site public en
     parties -1, -2…) plus récentes que la page, sauf page dont l'écran ne change pas ; rapport de capture du lot
     (dessin-1d/ECH-<lot>/rapport-cumule.json) : une entrée par page capturée, sans alerte « contraste » ; copie : écran identique à
     celui de sa source, lignes de bande de la copie au commit de base telles quelles et dans l'ordre, puis les lignes nouvelles de sa
     source ; autres pages existantes : lignes de bande du commit de base gardées telles quelles et dans l'ordre, au moins une ligne
     nouvelle ; écran nouveau : « Nouvel écran · … » en première ligne, puis une ligne par changement ; page à part à créer :
     « Correction proposée », puis les lignes de sa page d'origine, puis les nouvelles ; page à part : sa page d'origine inchangée ;
     ligne « bande » de chaque changement du plan dans la bande ; texte d'avant « → » parti de l'écran et texte d'après présent
     (paires « a » → « b ») ; « Retiré · » : texte cité avant « → » parti ; « Ajout · textes de cet état » : chaque texte cité à
     l'écran ; images-module-1d/LISEZMOI-ECH-<lot>.md avec son en-tête et une ligne par page ;
  2. pages hors plan : aucune page HTML ni image de EC changée ou ajoutée depuis le commit de base hors des pages du plan W et des
     lots AB et K ; aucune ligne des données fixes du commit de base changée (des lignes peuvent s'ajouter à la fin) ;
  3. contrôles : aucune erreur sur une page du lot (site public compris), sauf celles que plan.json range sous « erreurs_sans_issue »
     et celles des contrôles d'accord des données d'exemple (avertissement) ; aucune erreur d'un contrôle qu'un changement de la
     page nomme ; aucun conflit du registre ; un compte plus haut qu'avant est un avertissement ;
  4. copies : chaque groupe de copies de la porte de la passe P (controles/resultats/porte-P/pages-suivies.json) est encore
     identique (un groupe dont les pages sont d'un autre lot, W, AB ou K, n'est qu'un avertissement : sa porte le vérifie).
Sortie : l'écran et etude-w/verif/o-porte-<lot>.txt ; 0 si tout passe, 1 sinon.
"""
import collections
import glob
import html as H
import json
import os
import re
import subprocess
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad/'


def arg(nom):
    for i, a in enumerate(sys.argv):
        if a == nom and i + 1 < len(sys.argv):
            return sys.argv[i + 1]
    return None


DEPOT = os.path.abspath(arg('--depot')) if arg('--depot') else R + 'maquette'
PREF = 'maquette-et-cahier/en-cours/'
EC = DEPOT + '/' + PREF
if arg('--depot') and not arg('--resultats'):
    raise SystemExit('--depot (essai sur une copie) demande --resultats : les contrôles ne se lancent que sur le dossier de travail')
CTRL = R + 'controles/'
ICI = R + 'etude-w/verif/'
PORTE_P = CTRL + 'resultats/porte-P'
PLAN = json.load(open(R + 'etude-w/plan.json', encoding='utf-8'))
ORDRE = [k for k in PLAN['ordre_des_lots'] if k in PLAN['lots']]
VARIANTES = json.load(open(R + 'dessin-26b/variantes.json', encoding='utf-8'))
QUATRE = ['clair-1280', 'sombre-1280', 'clair-390', 'sombre-390']
HORS = re.compile(r'(^|/)depart-|^essai-factures-recues/')
SORTE_DU_SCRIPT = {'c-%s' % s: s for s in ['documents', 'personnes', 'dossiers', 'compteurs', 'calculs', 'ordre', 'etats', 'identifiants',
                                          'dates', 'etablissements', 'totaux', 'ordre-annonce', 'par-page', 'cellule-etat',
                                          'filtre-couleur', 'stripe', 'dates-calculees', 'bande-ecran', 'api', 'contraste']}
# contrôles qui ne vérifient que l'accord des données d'exemple d'une page à l'autre (même numéro, même nom, même dossier, même
# graphie, établissement de sa société) : décision de l'éditeur du 19/12/2026, leurs erreurs ne bloquent plus rien
ACCORD_DONNEES = {'documents', 'personnes', 'dossiers', 'identifiants', 'etablissements'}
NOUVEAUX = {n['page']: n for n in PLAN.get('nouveaux_ecrans', [])}
# page dont l'écran ne change pas : sa seule ligne nouvelle est sa ligne de bande, ses images se gardent
ECRAN_INCHANGE = re.compile(r'^Ajout · ligne de bande seule : .*l’écran ne change pas')
TEXTES_ETAT = 'Ajout · textes de cet état'


def lots_d_un_autre_plan(fichier, nom):
    """{page: lot} des pages des lots d'un autre plan dessiné en même temps (pages des lots, écrans nouveaux, pages à part à créer)."""
    if not os.path.exists(fichier):
        return {}
    q = json.load(open(fichier, encoding='utf-8'))
    out = {x['page']: k for k, xs in q.get('lots', {}).items() for x in xs}
    for cle in ('nouveaux_ecrans', 'pages_a_part_a_creer'):
        for n in q.get(cle, []) or []:
            if isinstance(n, dict) and 'page' in n:
                out.setdefault(n['page'], n.get('lot') or nom)
    return out


AUTRES = {}
AUTRES.update(lots_d_un_autre_plan(R + 'etude-caisses/plan.json', 'K'))
AUTRES.update(lots_d_un_autre_plan(R + 'etude-abonnements/plan.json', 'AB'))

pb, av = [], []


def ns(s):
    return re.sub(r'\s+', ' ', (s or '').replace('\u00a0', ' ').replace('\u202f', ' ')).strip()


def sans_balises(s):
    return ns(H.unescape(re.sub(r'<[^>]+>', '', s or '')))


def items(txt):
    m = re.search(r'<ul class="annotation__liste">(.*?)</ul>\s*</aside>', txt, re.S) or re.search(r'<ul class="annotation__liste">(.*)</ul>', txt, re.S)
    if not m:
        return None
    return [ns(x) for x in re.findall(r'<li\b[^>]*>(.*?)</li>', m.group(1), re.S)]


def git(*a):
    return subprocess.run(['git', '-C', DEPOT] + list(a), capture_output=True, text=True)


BASE = arg('--base')
if BASE is None:
    raise SystemExit('donnez --base 7464d804 (la passe C) : chaque page se compare à son état dans ce commit')
if not '7464d8046be7d40ff2286e87f0542c17693913df'.startswith(BASE):
    av.append('base %s différente du commit 7464d804 des consignes' % BASE)


def base(rel):
    r = git('show', BASE + ':' + PREF + rel)
    return r.stdout if r.returncode == 0 else None


def ecran(txt):
    """Texte visible hors de la bande (balises, scripts, styles et titre ôtés)."""
    t = re.sub(r'<aside\b[^>]*\bclass="annotation[^"]*"[^>]*>.*?</aside>', ' ', txt, flags=re.S)
    t = re.sub(r'<(script|style|svg|title)\b.*?</\1>', ' ', t, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    return ns(H.unescape(t))


ATTRIBUTS_VISES = re.compile(r'<title>|\bdescription\b|aria-label|\bvaleur\b|\bvalue\b|\balt\b|placeholder|\battribut|\bchamps?\b')
# paire de code (style) : se compare au texte des balises <style> de la page, pas à l'écran
CODE = re.compile(r'[{}]|var\(|:root|^@media|^\.')
# changement qui ne vise qu'une ligne d'une liste (« ligne du fournisseur … ») ou que le titre de la page (« « Aide et contact »
# (titre) → « Aide » ») : le texte d'avant peut rester ailleurs (autres lignes, pied de page), s'il a disparu au moins une fois
LIGNE_VISEE = re.compile(r'\bligne\b|\(titre\)')
# paire de balisage (« bandeau bandeau--attention ») : se compare au code de la page hors de la bande, des styles et des scripts
BALISAGE = re.compile(r'<|class=|\w--\w')


def sep(s):
    """Le plan écrit « · » entre deux éléments de l'écran : il se lit comme un espace, comme dans controles/c-bande-ecran.py."""
    return re.sub(r'\s+', ' ', (s or '').replace('·', ' ')).strip()


def styles(txt):
    return ns(' '.join(re.findall(r'<style\b[^>]*>(.*?)</style>', txt, flags=re.S)))


def balisage(txt):
    """Code de la page hors de la bande, sans les balises <style> ni <script> (espaces réduits)."""
    t = re.sub(r'<aside\b[^>]*\bclass="annotation[^"]*"[^>]*>.*?</aside>', ' ', txt, flags=re.S)
    t = re.sub(r'<(script|style)\b.*?</\1>', ' ', t, flags=re.S)
    return ns(t)


# côté d'une paire écrit en liste (éléments séparés par « ; » ou « · ») : ses éléments se lisent à l'écran dans cet ordre
LISTE = re.compile(r'[;·]')


def jetons(s):
    return re.findall(r'[^\s()·;«»]+', s)


def en_ordre(js, e):
    i = 0
    for j in js:
        k = e.find(j, i)
        if k < 0:
            return False
        i = k + len(j)
    return True


def compte(a, e):
    return len(re.findall(r'(?<!\w)' + re.escape(a) + r'(?!\w)', e))


def present(a, e):
    return re.search(r'(?<!\w)' + re.escape(a) + r'(?!\w)', e) is not None


def attributs(txt):
    """Titre de la page, description et textes d'attributs (aria-label, alt, title, value, placeholder, data-tip) hors de la
    bande."""
    t = re.sub(r'<aside\b[^>]*\bclass="annotation[^"]*"[^>]*>.*?</aside>', ' ', txt, flags=re.S)
    out = [m.group(1) for m in re.finditer(r'<title>(.*?)</title>', t, flags=re.S)]
    for m in re.finditer(r'<meta\b[^>]*>', t):
        if re.search(r'name="description"', m.group(0)):
            c = re.search(r'content="([^"]*)"', m.group(0))
            if c:
                out.append(c.group(1))
    out += [m.group(1) for m in re.finditer(r'\b(?:aria-label|alt|title|value|placeholder|data-tip)="([^"]*)"', t)]
    return ns(H.unescape(' '.join(out)))


def origine(pg):
    m = re.match(r'images-module-1d/(images-remises-p1-p2|images-(?:module|remises)-[0-9a-z]+(?:-exemples)?)-(.*)$', pg)
    return (m.group(1) + '/' + m.group(2)) if m else None


def avant_fleches(texte):
    """Textes entre guillemets qui précèdent chaque « → » (comme etude-u/scripts/faire_plan.py)."""
    out = []
    corps = texte.split(' · ', 1)[1] if ' · ' in texte else texte
    morceaux = corps.split('→')
    for k, m in enumerate(morceaux[:-1]):
        seg = re.split(r' ; ', m)[-1] if k else m
        seg = seg.split('»', 1)[1] if k and seg.count('»') > seg.count('«') else seg
        out += [ns(y) for y in re.findall(r'«\s*([^«»]+?)\s*»', seg)]
    return out


def lire(rel):
    return open(EC + rel, encoding='utf-8', errors='replace').read()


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


def variantes(pg):
    return VARIANTES.get(pg.split('/')[-1][:-5], QUATRE)


RAPPORTS = {}


def rapport_lot(lt):
    if lt not in RAPPORTS:
        f = arg('--rapport') or R + 'dessin-1d/ECH-%s/rapport-cumule.json' % lt
        RAPPORTS[lt] = json.load(open(f, encoding='utf-8')) if os.path.exists(f) else None
    return RAPPORTS[lt]


def ecran_inchange(x):
    """Page dont l'écran ne change pas (seuls changements « Ajout · ligne de bande seule : … l'écran ne change pas ») : images
    gardées (nouveau-piliqi.md l. 41 : les images se refont pour un écran nouveau ou changé)."""
    return bool(x['changements']) and all(ECRAN_INCHANGE.search(c['texte']) for c in x['changements'])


toutes = {x['page']: x for xs in PLAN['lots'].values() for x in xs}
LOT_DE = dict(AUTRES)
LOT_DE.update({x['page']: k for k, xs in PLAN['lots'].items() for x in xs})
hors_lot = '--hors-lot' in sys.argv
lot = None if hors_lot else next((a for a in sys.argv[1:] if re.fullmatch(r'W\d+b?', a)), None)
if not hors_lot and lot not in PLAN['lots']:
    raise SystemExit('lot inconnu : %s (lots : %s)' % (lot, ', '.join(PLAN['lots'])))
pages_lot = PLAN['lots'][lot] if lot else []
if arg('--pages'):
    seules = set(arg('--pages').split(','))
    inconnues = seules - {x['page'] for x in pages_lot}
    if inconnues:
        raise SystemExit('--pages : pages hors du lot %s : %s' % (lot, ', '.join(sorted(inconnues))))
    pages_lot = [x for x in pages_lot if x['page'] in seules]
    av.append('essai sur %d page(s) du lot seulement (--pages)' % len(pages_lot))

# ---------------------------------------------------------------- 1. pages du lot
for x in pages_lot:
    pg = x['page']
    if not os.path.exists(EC + pg):
        pb.append('absente ' + pg)
        continue
    txt = lire(pg)
    if '</html>' not in txt[-400:]:
        pb.append('page tronquée ' + pg)
    inchange = ecran_inchange(x)
    # galerie (index.html d'un dossier, façon ajoutée le 19/12/2026 pour le lot W8, comme etude-abonnements/verif/porte-lot-ab.py) :
    # ni image, ni rapport de capture, ni bande ; ses paires « a » → « b » se lisent comme celles des autres pages
    if x['facon'] != 'galerie':
        for v in variantes(pg):
            w = EC + pg[:-5] + '-' + v + '.webp'
            # une longue page du site public a son image en parties : SP13-avec-votre-comptable-clair-1280-1.webp, -2…
            parts = [w] if os.path.exists(w) else sorted(glob.glob(EC + glob.escape(pg[:-5]) + '-' + v + '-[0-9]*.webp'))
            if not parts:
                pb.append('image absente ' + w)
                continue
            for w in parts:
                if os.path.getsize(w) < 5000:
                    pb.append('image vide ou tronquée ' + w)
                if os.path.getmtime(w) < os.path.getmtime(EC + pg) and not inchange:
                    pb.append('image plus vieille que la page ' + w)
        # rapport de capture du lot (dessin-1d/ECH-<lot>/rapport-cumule.json, rangé par nom de page) : une entrée pour la page, sans
        # alerte « contraste »
        rc = rapport_lot(lot)
        nom = pg.split('/')[-1][:-5]
        if inchange:
            # écran inchangé : images gardées, pas de capture ; une capture faite quand même se lit comme les autres
            rc = rc if rc is not None and nom in rc else {nom: []}
        if rc is None:
            pb.append('rapport de capture absent : dessin-1d/ECH-%s/rapport-cumule.json (page %s)' % (lot, pg))
        elif nom not in rc:
            pb.append('page sans entrée dans le rapport de capture de ECH-%s : %s' % (lot, pg))
        else:
            for ligne in rc[nom]:
                if 'contraste' in str(ligne):
                    pb.append('capture : alerte de contraste %s : %s' % (pg, str(ligne)[:160]))
    nouv = items(txt)
    avant = base(pg)
    if x['facon'] == 'copie':
        m = re.search(r'(?:depuis|copie identique de) (images-[^ ,]+\.html)', x['facon_texte'])
        if not m:
            pb.append('source inconnue ' + pg)
            continue
        src = m.group(1)
        if not os.path.exists(EC + src):
            pb.append('source absente %s de la copie ' % src + pg)
            continue
        if ecran(lire(src)) != ecran(txt):
            pb.append('copie : écran différent de sa source %s ' % src + pg)
        anc_c = items(avant or '') or []
        n_src = len(items(base(src) or '') or [])
        nouv_s = (items(lire(src)) or [])[n_src:]
        if (nouv or [])[:len(anc_c)] != anc_c:
            pb.append('copie : lignes d’avant de sa bande changées ' + pg)
        elif (nouv or [])[len(anc_c):] != nouv_s or not nouv_s:
            pb.append('copie : lignes nouvelles différentes de celles de sa source %s ' % src + pg)
        continue
    # bande : lignes d'avant (au commit de base, lignes des passes P et C comprises) gardées, à l'identique et dans l'ordre ; au
    # moins une nouvelle
    if avant is not None:
        if x['facon'] in ('nouveau', 'part-a-creer'):
            pb.append('page déjà au commit de base %s alors que le plan la crée ' % BASE[:8] + pg)
        anc = items(avant)
        if anc is not None:
            if nouv is None or nouv[:len(anc)] != anc:
                k = next((i for i, (a, b) in enumerate(zip(anc, nouv or [])) if a != b), min(len(anc), len(nouv or [])))
                pb.append('bande : ligne d’avant n° %d changée, retirée ou déplacée %s' % (k + 1, pg))
            elif len(nouv) == len(anc):
                pb.append('bande : aucune ligne nouvelle ' + pg)
        if inchange and ecran(txt) != ecran(avant):
            pb.append('écran changé alors que le plan dit « l’écran ne change pas » (seule la bande change) ' + pg)
    elif x['facon'] == 'nouveau':
        # première ligne lue sans ses balises : « <b class="marque marque--nouveau">Nouvel écran</b> · … »
        if not nouv or not sans_balises(nouv[0]).startswith('Nouvel écran') or len(nouv) < 2:
            pb.append('bande du nouvel écran : « Nouvel écran · … » en première ligne, puis une ligne par changement ' + pg)
    elif x['facon'] in ('part', 'part-a-creer'):
        o = origine(pg)
        ob = base(o) if o else None
        anc = (items(ob) or []) if ob is not None else None
        if anc is None:
            pb.append('page à part créée sans page d’origine lisible ' + pg)
        elif not nouv or 'Correction proposée' not in nouv[0] or nouv[1:1 + len(anc)] != anc or len(nouv) <= len(anc) + 1:
            pb.append('bande de la page à part : « Correction proposée », puis les lignes de la page d’origine telles quelles, puis les '
                      'nouvelles ' + pg)
    else:
        pb.append('page absente du commit de base %s (seuls un écran nouveau et une page à part à créer peuvent se créer) ' % BASE[:8] + pg)
    if x['facon'] in ('part', 'part-a-creer', 'part-passe-c'):
        o = origine(pg)
        if o and os.path.exists(EC + o):
            if lire(o) != (base(o) or '') and not any(y['page'] == o and y['facon'] in ('cabinet', 'claude', 'copie') for y in toutes.values()):
                pb.append('page d’origine modifiée ' + o)
        elif o:
            pb.append('page d’origine introuvable ' + o)
        if 'Correction proposée' not in txt:
            pb.append('sans ligne « Correction proposée » ' + pg)
    # ligne « bande » de chaque changement du plan, telle quelle (balises ôtées, espaces réduits) ; la ligne « Nouvel écran · … »
    # d'un écran nouveau vient de facon_texte et n'est pas un changement
    lignes = {sans_balises(l_) for l_ in (nouv or [])}
    for ch in x['changements']:
        if x['facon'] != 'galerie' and ch.get('bande') and ns(ch['bande']) not in lignes:
            pb.append('%s : ligne de bande du plan absente (champ « bande ») : %s' % (pg, ns(ch['bande'])[:110]))

    e_seul = ecran(txt)
    e_attr = e_seul + ' ' + attributs(txt)
    e_style = styles(txt)
    if x['facon'] == 'nouveau':
        # écran nouveau : se compare à sa page de départ telle qu'elle est (prise après son changement dans un lot W qui vient
        # avant), ou à défaut au commit de base
        dep = (NOUVEAUX.get(pg) or {}).get('depart')
        ob = (lire(dep) if os.path.exists(EC + dep) else base(dep)) if dep else None
    else:
        ob = avant if avant is not None else (base(origine(pg)) if origine(pg) else None)
    e_base_seul = ecran(ob) if ob else None
    e_base_attr = (e_base_seul + ' ' + attributs(ob)) if ob else None
    for ch in x['changements']:
        if ECRAN_INCHANGE.search(ch['texte']):
            continue
        # un changement qui vise le titre de la page, sa description ou un attribut se lit aussi dans ces textes-là
        vise_attr = bool(ATTRIBUTS_VISES.search(ch['texte']))
        e = e_attr if vise_attr else e_seul
        e_base = e_base_attr if vise_attr else e_base_seul
        if ch['texte'].startswith(TEXTES_ETAT):
            # écran nouveau : chacun des « textes de cet état » à l'écran (texte ou attributs)
            cites = re.findall(r'«\s*([^«»]+?)\s*»', ch['texte'].split(':', 1)[1] if ':' in ch['texte'] else '')
            for t in cites:
                if not present(sep(ns(t)), sep(e_attr)):
                    pb.append('%s : « %s » (texte de cet état) absent de l’écran' % (pg, ns(t)[:80]))
            continue
        if ch['texte'].startswith('Retiré · ') and not ch['texte'].startswith('Retiré · page retirée'):
            for a in avant_fleches(ch['texte']):
                if len(a) >= 8 and present(a, e):
                    pb.append('%s : « %s » (texte retiré) encore à l’écran' % (pg, a[:80]))
        for a, b in re.findall(r'«\s*([^«»]+?)\s*»\s*→\s*«\s*([^«»]+?)\s*»', ch['texte']):
            a, b = ns(a), ns(b)
            # un côté qui finit par « … » est un modèle : seul son début se compare ; qui commence par « … » : seule sa fin
            a, b = a.rstrip('… ').strip() if a.endswith('…') else a, b.rstrip('… ').strip() if b.endswith('…') else b
            a, b = a.lstrip('… ').strip() if a.startswith('…') else a, b.lstrip('… ').strip() if b.startswith('…') else b
            if CODE.search(a) or CODE.search(b):
                if len(a) >= 8 and a not in b and a in e_style:
                    pb.append('%s : « %s » (style d’avant) encore dans le style de la page' % (pg, a[:80]))
                if len(b) >= 8 and b not in e_style:
                    pb.append('%s : « %s » (style d’après) absent du style de la page' % (pg, b[:80]))
                continue
            if BALISAGE.search(a) or BALISAGE.search(b):
                e_bal = balisage(txt)
                if len(a) >= 8 and a not in b and present(a, e_bal):
                    if ob is None or compte(a, e_bal) >= compte(a, balisage(ob)):
                        pb.append('%s : « %s » (balisage d’avant) encore dans le code de la page' % (pg, a[:80]))
                if len(b) >= 8 and not present(b, e_bal):
                    pb.append('%s : « %s » (balisage d’après) absent du code de la page' % (pg, b[:80]))
                continue
            a_s, b_s, e_s = sep(a), sep(b), sep(e)
            if len(a) >= 8 and a not in b and present(a_s, e_s):
                # changement d'une seule ligne d'une liste, ou du seul titre : le texte d'avant peut rester ailleurs, s'il a disparu
                # au moins une fois
                une_ligne = LIGNE_VISEE.search(ch['texte']) and e_base is not None and compte(a_s, e_s) < compte(a_s, sep(e_base))
                if not une_ligne:
                    pb.append('%s : « %s » (texte d’avant) encore à l’écran' % (pg, a[:80]))
            if len(a) >= 8 and LISTE.search(a) and a not in b and sorted(jetons(a)) == sorted(jetons(b)) and jetons(a) != jetons(b) \
                    and en_ordre(jetons(a), e_s) and not en_ordre(jetons(b), e_s):
                pb.append('%s : « %s » (ordre d’avant) encore à l’écran' % (pg, a[:80]))
            if len(b) >= 8 and b_s not in e_s and not (LISTE.search(b) and en_ordre(jetons(b), e_s)):
                (av if 'recompter' in ch['texte'] else pb).append('%s : « %s » (texte d’après) absent de l’écran' % (pg, b[:80]))
if lot:
    lz = EC + 'images-module-1d/LISEZMOI-ECH-%s.md' % lot
    if not os.path.exists(lz):
        pb.append('LISEZMOI absent : images-module-1d/LISEZMOI-ECH-%s.md' % lot)
    else:
        t = open(lz, encoding='utf-8').read()
        if '| Dossier | Page | Compte | Façon | Ce qui change | Règles |' not in t:
            pb.append('en-tête du LISEZMOI-ECH-%s.md' % lot)
        for x in pages_lot:
            d, b = x['page'][:-5].split('/', 1)
            if not re.search(r'\|\s*`?%s`?\s*\|\s*`?%s`?\s*\|' % (re.escape(d), re.escape(b)), t):
                pb.append('LISEZMOI-ECH-%s.md sans ligne pour %s' % (lot, x['page']))

# ---------------------------------------------------------------- 2. pages hors plan
chg = set(git('diff', '--name-only', BASE, '--', PREF).stdout.split())
chg |= set(git('ls-files', '--others', '--exclude-standard', '--', PREF).stdout.split())
autres_vues = collections.Counter()
for f in sorted(chg):
    rel = f[len(PREF):] if f.startswith(PREF) else f
    if HORS.search(rel):
        continue
    if rel.endswith('.html') or rel.endswith('.webp'):
        pg = rel if rel.endswith('.html') else re.sub(r'-(clair|sombre)-(1280|390|a4)(-\d+)?\.webp$', '.html', rel)
        if pg in toutes:
            continue
        if pg in AUTRES:
            # page d'un lot AB ou K, dessiné en même temps : sa porte la vérifie
            autres_vues[AUTRES[pg]] += 1
            continue
        pb.append('%s hors plan changée ou ajoutée : %s' % ('page' if rel.endswith('.html') else 'image', rel))
    elif rel == 'donnees-fixes-des-images.md':
        avant_df = (base(rel) or '').splitlines()
        if open(EC + rel, encoding='utf-8').read().splitlines()[:len(avant_df)] != avant_df:
            pb.append('données fixes : une ligne du commit de base a changé (seules des lignes s’ajoutent, à la fin)')
    elif not re.fullmatch(r'images-module-1d/LISEZMOI-ECH-(W\d+b?|AB\d+|K\d+)\.md|images-[0-9a-z-]+/LISEZMOI[^/]*\.md', rel):
        av.append('fichier changé hors des pages : ' + rel)
if autres_vues:
    av.append('fichiers changés des lots %s, dessinés en même temps (leur porte les vérifie)' % ', '.join(
        '%s (%d)' % kv for kv in sorted(autres_vues.items())))

# ---------------------------------------------------------------- 3. contrôles
res = arg('--resultats')
if res is None:
    date = 'porte-' + (lot or 'hors-lot-W')
    r = subprocess.run([sys.executable, '-I', CTRL + 'tout.py', '--date', date], cwd=CTRL, capture_output=True, text=True)
    if r.returncode != 0:
        pb.append('controles/tout.py a échoué : ' + (r.stderr or r.stdout)[-600:])
    res = CTRL + 'resultats/' + date
    if os.path.isdir(res):
        with open(os.path.join(res, 'pages-suivies.json'), 'w', encoding='utf-8') as f:
            f.write(open(CTRL + 'pages-suivies.json', encoding='utf-8').read())
res = res if res.startswith('/') else os.path.join(R, res)
ref = arg('--avant')
if ref is None:
    i = ORDRE.index(lot) if lot in ORDRE else 0
    ref = CTRL + 'resultats/porte-%s' % ORDRE[i - 1] if i > 0 else CTRL + 'resultats/porte-C'
    if not os.path.isdir(ref):
        ref = CTRL + 'resultats/porte-C'
    if ref.endswith('porte-C'):
        av.append('comptes comparés à ceux de la porte de la passe C (controles/resultats/porte-C)')
ref = ref if ref.startswith('/') else os.path.join(R, ref)
if not os.path.isdir(ref):
    pb.append('résultats d’avant le lot absents : %s' % ref)
erreurs = []
for sous in ('', 'site-public'):
    d = os.path.join(res, sous)
    for f in sorted(os.listdir(d)) if os.path.isdir(d) else []:
        if f.endswith('.json') and f not in ('resume.json', 'pages-suivies.json'):
            j = json.load(open(os.path.join(d, f), encoding='utf-8'))
            if isinstance(j, dict) and 'erreurs' in j:
                erreurs += [dict(e, sorte=f[:-5]) for e in j['erreurs']]
attente = {(x['controle'], x['page']) for x in PLAN.get('erreurs_sans_issue', [])}


def en_attente(e):
    return (e['sorte'], e['page']) in attente or (e['sorte'], origine(e['page']) or e['page']) in attente


lot_pages = {x['page'] for x in pages_lot}
nommees = {(x['page'], SORTE_DU_SCRIPT[er]) for x in pages_lot for ch in x['changements'] for er in ch['erreurs'] if er in SORTE_DU_SCRIPT}
for e in erreurs:
    if en_attente(e):
        continue
    accord = e['sorte'] in ACCORD_DONNEES
    if e['page'] in lot_pages:
        (av if accord else pb).append('%serreur restée sur une page du lot : %s · %s · %s · %s' % (
            'accord des données d’exemple, ne bloque pas : ' if accord else '', e['sorte'], e['page'], e.get('genre'),
            ns(e.get('ecran', ''))[:90]))
    elif (e['page'], e['sorte']) in nommees:
        (av if accord else pb).append('erreur qu’un changement du lot nomme, restée : %s · %s' % (e['sorte'], e['page']))
c_av, c_ap = comptes(ref), comptes(res)
for s, n in c_ap.items():
    if s in c_av and n > c_av[s]:
        # décision de l'éditeur du 19/12/2026 : un compte de contrôle plus haut n'est qu'un avertissement
        av.append('compte monté (avertissement seulement, décision du 19/12/2026) : %s %d → %d' % (s, c_av[s], n))
    elif s not in c_av:
        av.append('contrôle sans compte d’avant (%s) : %s %d' % (os.path.basename(ref), s, n))
sp_av, sp_ap = comptes(ref, True), comptes(res, True)
for s, n in sp_ap.items():
    if s in sp_av and n > sp_av[s]:
        av.append('compte monté (site public, avertissement seulement) : %s %d → %d' % (s, sp_av[s], n))
conf = open(CTRL + 'conflits.md', encoding='utf-8').read() if res.startswith(CTRL + 'resultats/porte-') else ''
if any(l_.startswith('## ') for l_ in conf.splitlines()):
    pb.append('conflit du registre ouvert (controles/conflits.md)')

# ---------------------------------------------------------------- 4. groupes de copies
f0 = PORTE_P + '/pages-suivies.json'
if not os.path.exists(f0):
    pb.append('groupes de copies de la porte de la passe P absents : ' + f0)
else:
    ps0 = json.load(open(f0, encoding='utf-8'))
    ps1 = json.load(open(CTRL + 'pages-suivies.json', encoding='utf-8'))
    ecartees1 = {x['page']: x for x in ps1['ecartees']}
    retirees_plan = set(PLAN.get('pages_retirees', []))
    for g in ps0['groupes_de_copies']:
        for cp in g['copies']:
            x = ecartees1.get(cp)
            if cp in retirees_plan or g['source'] in retirees_plan:
                continue
            if x is None or x['raison'] != 'copie identique':
                lots_g = {LOT_DE[q] for q in (cp, g['source']) if q in LOT_DE}
                if lot and lots_g and lot not in lots_g:
                    # groupe d'un autre lot (W plus loin, AB ou K dessinés en même temps) : sa porte le vérifie
                    av.append('groupe de copies d’un autre lot (%s), pas encore identique : %s (copie de %s)' % (', '.join(sorted(lots_g)), cp, g['source']))
                else:
                    pb.append('groupe de copies plus identique : %s (copie de %s)' % (cp, g['source']))

sortie = ['%s : %d pages ; %d problèmes ; %d avertissements ; base %s ; comptes %s (avant : %s)' % (
    lot or 'hors lot', len(pages_lot), len(pb), len(av), BASE[:8], ', '.join('%s %d' % kv for kv in c_ap.items()), os.path.basename(ref))]
sortie += ['  PROBLÈME ' + l_ for l_ in pb] + ['  à relire ' + l_ for l_ in av]
print('\n'.join(sortie))
with open(ICI + 'o-porte-%s%s.txt' % (lot or 'hors-lot', '-essai' if arg('--depot') else ''), 'w', encoding='utf-8') as f:
    f.write('\n'.join(sortie) + '\n')
sys.exit(1 if pb else 0)
