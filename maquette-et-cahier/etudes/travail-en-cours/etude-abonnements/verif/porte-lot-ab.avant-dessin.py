"""Porte d'un lot du plan des abonnements (AB1 à AB4), copie de etude-v/verif/porte-lot-v.py : le lot n'est fait que si tout passe.
Changé par l'étude des abonnements (19/12/2026) : plan etude-abonnements/plan.json, sortie etude-abonnements/verif/, lots AB<n> ;
façon « nouveau » (page absente de la base, bande qui commence par « Nouvel écran ») ; façon « part-a-creer » lue comme « part » ;
source d'une copie lue dans « copie identique de … » ; image d'une page du site public en parties (-1, -2…) acceptée ; --base obligatoire (le commit d'avant le lot AB1, où W3 est fait : les pages du
plan y sont encore celles de c88b3302, verif/essai-plan.py base <commit> le vérifie) ; --avant obligatoire pour AB1 (résultats de la
porte de W3), ensuite controles/resultats/porte-AB<n-1>.

Usage :
  python3 -I porte-lot-ab.py AB2 --base <commit>   vérifie le lot AB2 (lance controles/tout.py --date porte-AB2 sur le dossier de travail)
  python3 -I porte-lot-v.py --hors-lot        vérifie seulement ce qui vaut hors de tout lot (pages hors plan, comptes, copies)
Options :
  --resultats <dossier>   lit des résultats déjà faits (controles/resultats/<date>) au lieu de lancer controles/tout.py
  --sans-comptes          porte d'un dessinateur quand d'autres lots se dessinent en même temps : un compte de contrôle plus haut
                          qu'avant n'est qu'un avertissement (tout le reste reste un problème) ; Claude relance ensuite la porte de
                          chaque lot, dans l'ordre, sans cette option
  --avant <dossier>       résultats d'avant le lot, pour les comptes (par défaut : ceux de la porte de la passe P,
                          controles/resultats/porte-P, pour V1 ; ceux de la porte du lot précédent, controles/resultats/porte-V<n-1>,
                          ensuite)
  --base <commit>         commit d'avant les lots (par défaut : le commit qui a ajouté images-module-1d/LISEZMOI-ECH-P.md, celui de
                          la passe P, passée à sa porte) ; chaque page se compare à son état dans ce commit
Se lance sous flock /tmp/claude-0/s/776445562285/scratchpad/etude-v/verif/porte.lock.

Plan : etude-v/plan.json. Vérifications (comme etude-u/verif/porte-lot.py), avec ce que le plan V ajoute :
  1. pages du lot : images plus récentes que la page, quatre (clair et sombre, 1 280 et 390 px), deux (clair-1280, sombre-1280)
     pour les deux pages d'impression N26.6 (QM104 a : leur ligne de dessin-26b/variantes.json doit le dire) ; copie (façon
     « copie », refaite par etude-v/scripts/copies_bande_propre_v.py) : écran identique à celui de sa source, lignes de bande de la
     copie au commit de base telles quelles et dans l'ordre, puis les lignes nouvelles de sa source, images recapturées ; autres
     pages : lignes de bande du commit de base gardées telles quelles et dans l'ordre (la ligne de la passe P comprise), au moins
     une ligne nouvelle ; page à part (y compris les trois pages E5.2 de V4, créées par la passe P) : sa page d'origine inchangée ;
     texte d'avant « → » parti de l'écran et texte d'après présent (paires « a » → « b ») ; « Retiré · » : texte cité avant « → »
     parti ; images-module-1d/LISEZMOI-ECH-<lot>.md avec son en-tête et une ligne par page ; rapport de capture du lot
     (dessin-1d/ECH-<lot>/rapport-cumule.json) : une entrée par page capturée, sans alerte « contraste » ;
  2. pages hors plan : aucune page HTML ni image de EC changée ou ajoutée depuis le commit de base hors des pages du plan ; aucune
     ligne des données fixes du commit de base changée (des lignes peuvent s'ajouter à la fin) ;
  3. contrôles (les dix contrôles de départ, les neuf venus de l'étude V et c-contraste.py) : aucune erreur sur une page du lot,
     sauf celles que plan.json range sous « erreurs_sans_issue » (contrôle et page) ; aucune erreur d'un contrôle qu'un changement
     de la page nomme ; aucun compte de contrôle plus haut qu'avant le lot ; aucun conflit du registre ; un compte du site public
     plus haut est un avertissement « à relire » ;
  4. copies : chaque groupe de copies de la porte de la passe P (controles/resultats/porte-P/pages-suivies.json) est encore
     identique (un groupe dont toutes les pages sont d'un lot plus loin n'est qu'un avertissement : sa porte le vérifie).
Sortie : l'écran et etude-v/verif/o-porte-<lot>.txt ; 0 si tout passe, 1 sinon.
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
DEPOT = R + 'maquette'
PREF = 'maquette-et-cahier/en-cours/'
EC = R + 'maquette/' + PREF
CTRL = R + 'controles/'
ICI = R + 'etude-abonnements/verif/'
PORTE_P = CTRL + 'resultats/porte-P'
PLAN = json.load(open(R + 'etude-abonnements/plan.json', encoding='utf-8'))
VARIANTES = json.load(open(R + 'dessin-26b/variantes.json', encoding='utf-8'))
QUATRE = ['clair-1280', 'sombre-1280', 'clair-390', 'sombre-390']
IMPRESSION = {'images-module-26/N26.6-impression-liste-des-factures.html', 'images-module-26/N26.6-impression-fiche-d-une-facture.html'}
HORS = re.compile(r'(^|/)depart-|^essai-factures-recues/|^site-public/')
SORTE_DU_SCRIPT = {'c-%s' % s: s for s in ['documents', 'personnes', 'dossiers', 'compteurs', 'calculs', 'ordre', 'etats', 'identifiants',
                                          'dates', 'etablissements', 'totaux', 'ordre-annonce', 'par-page', 'cellule-etat',
                                          'filtre-couleur', 'stripe', 'dates-calculees', 'bande-ecran', 'api', 'contraste']}

pb, av = [], []


def arg(nom):
    for i, a in enumerate(sys.argv):
        if a == nom and i + 1 < len(sys.argv):
            return sys.argv[i + 1]
    return None


def ns(s):
    return re.sub(r'\s+', ' ', (s or '').replace(' ', ' ').replace(' ', ' ')).strip()


def items(txt):
    m = re.search(r'<ul class="annotation__liste">(.*?)</ul>\s*</aside>', txt, re.S) or re.search(r'<ul class="annotation__liste">(.*)</ul>', txt, re.S)
    if not m:
        return None
    return [ns(x) for x in re.findall(r'<li\b[^>]*>(.*?)</li>', m.group(1), re.S)]


def git(*a):
    return subprocess.run(['git', '-C', DEPOT] + list(a), capture_output=True, text=True)


BASE = arg('--base')
if BASE is None:
    raise SystemExit('donnez --base <commit d’avant le lot AB1, où W3 est fait> : les pages du plan y sont celles de c88b3302')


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
# changement qui ne vise qu'une ligne d'une liste (« ligne du fournisseur … ») : le texte d'avant peut rester sur les autres lignes
LIGNE_VISEE = re.compile(r'\bligne\b')
# paire de balisage (« bandeau bandeau--attention », « <span class="filtre__point …"></span>Ouverts ») : se compare au code de
# la page hors de la bande, des styles et des scripts, comme le filtre des paires de code de controles/c-bande-ecran.py
BALISAGE = re.compile(r'<|class=|\w--\w')


def sep(s):
    """Le plan écrit « · » entre deux éléments de l'écran (« Ce mois-ci 2 143,97 € · 1 facture ») : il se lit comme un espace,
    comme dans controles/c-bande-ecran.py."""
    return re.sub(r'\s+', ' ', (s or '').replace('·', ' ')).strip()


def styles(txt):
    return ns(' '.join(re.findall(r'<style\b[^>]*>(.*?)</style>', txt, flags=re.S)))


def balisage(txt):
    """Code de la page hors de la bande, sans les balises <style> ni <script> (espaces réduits)."""
    t = re.sub(r'<aside\b[^>]*\bclass="annotation[^"]*"[^>]*>.*?</aside>', ' ', txt, flags=re.S)
    t = re.sub(r'<(script|style)\b.*?</\1>', ' ', t, flags=re.S)
    return ns(t)


# côté d'une paire écrit en liste (lignes séparées par « ; » ou « · », auteurs entre parenthèses : « 008140 (R. Diallo) ·
# 008137 (H. Perrin) ») : un tableau ne le montre pas d'un seul tenant ; ses éléments se lisent à l'écran dans cet ordre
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
    nom = pg.split('/')[-1][:-5]
    v = VARIANTES.get(nom, QUATRE)
    if pg in IMPRESSION and sorted(v) != ['clair-1280', 'sombre-1280']:
        pb.append('page d’impression N26.6 : sa ligne de dessin-26b/variantes.json doit être « clair-1280 », « sombre-1280 » '
                  '(QM104 a) : ' + pg)
        return ['clair-1280', 'sombre-1280']
    return v


RAPPORTS = {}


def rapport_lot(lt):
    if lt not in RAPPORTS:
        f = R + 'dessin-1d/ECH-%s/rapport-cumule.json' % lt
        RAPPORTS[lt] = json.load(open(f, encoding='utf-8')) if os.path.exists(f) else None
    return RAPPORTS[lt]


toutes = {x['page']: x for xs in PLAN['lots'].values() for x in xs}
LOT_DE = {x['page']: k for k, xs in PLAN['lots'].items() for x in xs}
hors_lot = '--hors-lot' in sys.argv
lot = None if hors_lot else next((a for a in sys.argv[1:] if re.fullmatch(r'AB\d+', a)), None)
if not hors_lot and lot not in PLAN['lots']:
    raise SystemExit('lot inconnu : %s (lots : %s)' % (lot, ', '.join(PLAN['lots'])))
pages_lot = PLAN['lots'][lot] if lot else []

# ---------------------------------------------------------------- 1. pages du lot
for x in pages_lot:
    pg = x['page']
    if not os.path.exists(EC + pg):
        pb.append('absente ' + pg)
        continue
    txt = lire(pg)
    if '</html>' not in txt[-400:]:
        pb.append('page tronquée ' + pg)
    if x['facon'] != 'galerie':
        for v in variantes(pg):
            w = EC + pg[:-5] + '-' + v + '.webp'
            # une longue page du site public (SP1, SP8) a son image en parties : SP1-accueil-clair-1280-1.webp, -2…
            parts = [w] if os.path.exists(w) else sorted(glob.glob(EC + glob.escape(pg[:-5]) + '-' + v + '-[0-9]*.webp'))
            if not parts:
                pb.append('image absente ' + w)
                continue
            for w in parts:
                if os.path.getsize(w) < 5000:
                    pb.append('image vide ou tronquée ' + w)
                if os.path.getmtime(w) < os.path.getmtime(EC + pg):
                    pb.append('image plus vieille que la page ' + w)
        # 1 ter. rapport de capture du lot (dessin-1d/ECH-<lot>/rapport-cumule.json, rangé par nom de page) : une entrée pour la
        # page, sans aucune alerte « contraste » (plan.md, « Passe P » : chaque lot prend, pour les styles hors palette de ses
        # pages, la couleur de la même famille qui atteint 4,5 ; porte-recapture.py le vérifie de même à la fin)
        rc = rapport_lot(lot)
        nom = pg.split('/')[-1][:-5]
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
    # bande : lignes d'avant (au commit de base, ligne de la passe P comprise) gardées, à l'identique et dans l'ordre ; au moins
    # une nouvelle
    if avant is not None:
        anc = items(avant)
        if anc is not None:
            if nouv is None or nouv[:len(anc)] != anc:
                k = next((i for i, (a, b) in enumerate(zip(anc, nouv or [])) if a != b), min(len(anc), len(nouv or [])))
                pb.append('bande : ligne d’avant n° %d changée, retirée ou déplacée %s' % (k + 1, pg))
            elif len(nouv) == len(anc):
                pb.append('bande : aucune ligne nouvelle ' + pg)
    elif x['facon'] == 'nouveau':
        if not nouv or not nouv[0].startswith('Nouvel écran') or len(nouv) < 2:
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
    elif x['facon'] != 'galerie':
        pb.append('page absente du commit de base %s (seule une page à part peut se créer) ' % BASE[:8] + pg)
    if x['facon'] in ('part', 'part-a-creer'):
        o = origine(pg)
        if o and os.path.exists(EC + o):
            if lire(o) != (base(o) or '') and not any(y['page'] == o and y['facon'] in ('cabinet', 'claude', 'copie') for y in toutes.values()):
                pb.append('page d’origine modifiée ' + o)
        elif o:
            pb.append('page d’origine introuvable ' + o)
        if 'Correction proposée' not in txt:
            pb.append('sans ligne « Correction proposée » ' + pg)

    def present(a, e):
        return re.search(r'(?<!\w)' + re.escape(a) + r'(?!\w)', e) is not None
    e_seul = ecran(txt)
    e_attr = e_seul + ' ' + attributs(txt)
    e_style = styles(txt)
    ob = avant if avant is not None else (base(origine(pg)) if origine(pg) else None)
    e_base_seul = ecran(ob) if ob else None
    e_base_attr = (e_base_seul + ' ' + attributs(ob)) if ob else None
    for ch in x['changements']:
        # un changement qui vise le titre de la page, sa description ou un attribut (aria-label, valeur d'un champ…) se lit
        # aussi dans ces textes-là, que l'écran ne montre pas en texte
        vise_attr = bool(ATTRIBUTS_VISES.search(ch['texte']))
        e = e_attr if vise_attr else e_seul
        e_base = e_base_attr if vise_attr else e_base_seul
        if ch['texte'].startswith('Retiré · ') and not ch['texte'].startswith('Retiré · page retirée'):
            for a in avant_fleches(ch['texte']):
                if len(a) >= 8 and present(a, e):
                    pb.append('%s : « %s » (texte retiré) encore à l’écran' % (pg, a[:80]))
        for a, b in re.findall(r'«\s*([^«»]+?)\s*»\s*→\s*«\s*([^«»]+?)\s*»', ch['texte']):
            a, b = ns(a), ns(b)
            # un côté qui finit par « … » est un modèle (« Retour de Stripe : … ») : seul son début se compare
            a, b = a.rstrip('… ').strip() if a.endswith('…') else a, b.rstrip('… ').strip() if b.endswith('…') else b
            # un côté qui commence par « … » (« … signalé par Stripe ») : seule sa fin se compare
            a, b = a.lstrip('… ').strip() if a.startswith('…') else a, b.lstrip('… ').strip() if b.startswith('…') else b
            if CODE.search(a) or CODE.search(b):
                # paire de style : texte d'avant parti des balises <style>, texte d'après présent
                if len(a) >= 8 and a not in b and a in e_style:
                    pb.append('%s : « %s » (style d’avant) encore dans le style de la page' % (pg, a[:80]))
                if len(b) >= 8 and b not in e_style:
                    pb.append('%s : « %s » (style d’après) absent du style de la page' % (pg, b[:80]))
                continue
            if BALISAGE.search(a) or BALISAGE.search(b):
                # paire de balisage : texte d'après présent dans le code de la page ; texte d'avant parti, ou au moins une fois de
                # moins qu'au départ (la même classe peut rester sur un autre élément)
                e_bal = balisage(txt)
                if len(a) >= 8 and a not in b and present(a, e_bal):
                    if ob is None or compte(a, e_bal) >= compte(a, balisage(ob)):
                        pb.append('%s : « %s » (balisage d’avant) encore dans le code de la page' % (pg, a[:80]))
                if len(b) >= 8 and not present(b, e_bal):
                    pb.append('%s : « %s » (balisage d’après) absent du code de la page' % (pg, b[:80]))
                continue
            a_s, b_s, e_s = sep(a), sep(b), sep(e)
            if len(a) >= 8 and a not in b and present(a_s, e_s):
                # changement d'une seule ligne d'une liste : le texte d'avant peut rester ailleurs, s'il a disparu au moins une fois
                une_ligne = LIGNE_VISEE.search(ch['texte']) and e_base is not None and compte(a_s, e_s) < compte(a_s, sep(e_base))
                if not une_ligne:
                    pb.append('%s : « %s » (texte d’avant) encore à l’écran' % (pg, a[:80]))
            if len(a) >= 8 and LISTE.search(a) and a not in b and sorted(jetons(a)) == sorted(jetons(b)) and jetons(a) != jetons(b) \
                    and en_ordre(jetons(a), e_s) and not en_ordre(jetons(b), e_s):
                # nouvel ordre d'une liste : l'ordre d'avant ne se lit plus, celui d'après se lit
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
for f in sorted(chg):
    rel = f[len(PREF):] if f.startswith(PREF) else f
    if HORS.search(rel):
        continue
    if rel.endswith('.html'):
        if rel not in toutes:
            pb.append('page hors plan changée ou ajoutée : ' + rel)
    elif rel.endswith('.webp'):
        pg = re.sub(r'-(clair|sombre)-(1280|390|a4)\.webp$', '.html', rel)
        if pg not in toutes:
            pb.append('image hors plan changée ou ajoutée : ' + rel)
    elif rel == 'donnees-fixes-des-images.md':
        avant_df = (base(rel) or '').splitlines()
        if open(EC + rel, encoding='utf-8').read().splitlines()[:len(avant_df)] != avant_df:
            pb.append('données fixes : une ligne du commit de base a changé (seules des lignes s’ajoutent, à la fin)')
    elif not re.fullmatch(r'images-module-1d/LISEZMOI-ECH-AB\d+\.md|images-[0-9a-z-]+/LISEZMOI[^/]*\.md', rel):
        av.append('fichier changé hors des pages : ' + rel)

# ---------------------------------------------------------------- 3. contrôles
res = arg('--resultats')
if res is None:
    date = 'porte-' + (lot or 'hors-lot-AB')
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
    n = int(lot[2:]) if lot else 0
    if n <= 1:
        raise SystemExit('donnez --avant <résultats de la porte de W3> pour AB1 (ou pour --hors-lot)')
    ref = CTRL + 'resultats/porte-AB%d' % (n - 1)
    if not os.path.isdir(ref):
        pb.append('résultats d’avant le lot absents : %s (passez la porte du lot précédent, ou donnez --avant)' % ref)
ref = ref if ref.startswith('/') else os.path.join(R, ref)
erreurs = []
for f in sorted(os.listdir(res)) if os.path.isdir(res) else []:
    if f.endswith('.json') and f not in ('resume.json', 'pages-suivies.json'):
        j = json.load(open(os.path.join(res, f), encoding='utf-8'))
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
    if e['page'] in lot_pages:
        pb.append('erreur restée sur une page du lot : %s · %s · %s · %s' % (e['sorte'], e['page'], e.get('genre'), ns(e.get('ecran', ''))[:90]))
    elif (e['page'], e['sorte']) in nommees:
        pb.append('erreur qu’un changement du lot nomme, restée : %s · %s' % (e['sorte'], e['page']))
c_av, c_ap = comptes(ref), comptes(res)
for s, n in c_ap.items():
    if s in c_av and n > c_av[s]:
        if '--sans-comptes' in sys.argv:
            av.append('compte monté (porte d’un dessinateur, d’autres lots en cours ; la porte de Claude, sans --sans-comptes, le juge) : '
                      '%s %d → %d' % (s, c_av[s], n))
        else:
            pb.append('compte monté : %s %d → %d' % (s, c_av[s], n))
    elif s not in c_av:
        av.append('contrôle sans compte d’avant (%s) : %s %d' % (os.path.basename(ref), s, n))
sp_av, sp_ap = comptes(ref, True), comptes(res, True)
for s, n in sp_ap.items():
    if s in sp_av and n > sp_av[s]:
        av.append('compte monté (site public, hors lots, changé par un autre travail) : %s %d → %d' % (s, sp_av[s], n))
conf = open(CTRL + 'conflits.md', encoding='utf-8').read() if res.startswith(CTRL + 'resultats/porte-') else ''
if any(l.startswith('## ') for l in conf.splitlines()):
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
                if lot and lots_g and all(int(l[2:]) > int(lot[2:]) for l in lots_g):
                    av.append('groupe de copies d’un lot plus loin (%s), pas encore identique : %s (copie de %s)' % (', '.join(sorted(lots_g)), cp, g['source']))
                else:
                    pb.append('groupe de copies plus identique : %s (copie de %s)' % (cp, g['source']))

sortie = ['%s : %d pages ; %d problèmes ; %d avertissements ; base %s ; comptes %s (avant : %s)' % (
    lot or 'hors lot', len(pages_lot), len(pb), len(av), BASE[:8], ', '.join('%s %d' % kv for kv in c_ap.items()), os.path.basename(ref))]
sortie += ['  PROBLÈME ' + l for l in pb] + ['  à relire ' + l for l in av]
print('\n'.join(sortie))
with open(ICI + 'o-porte-%s.txt' % (lot or 'hors-lot'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(sortie) + '\n')
sys.exit(1 if pb else 0)
