"""Porte d'un lot du plan U : le lot n'est fait que si tout passe.

Usage :
  python3 -I porte-lot.py U3                 vérifie le lot U3 (lance controles/tout.py sur le dossier de travail)
  python3 -I porte-lot.py --hors-lot         vérifie seulement ce qui vaut hors de tout lot (pages hors plan, comptes, copies)
Options :
  --resultats <dossier>   lit des résultats déjà faits (controles/resultats/<date>) au lieu de lancer controles/tout.py
  --sans-comptes          porte d'un dessinateur quand d'autres lots se dessinent en même temps : un compte de contrôle plus haut
                          qu'avant n'est qu'un avertissement (tout le reste reste un problème) ; Claude relance ensuite la porte de
                          chaque lot, dans l'ordre, sans cette option
  --avant <dossier>       résultats d'avant le lot, pour les comptes (par défaut : ceux de la porte du lot précédent,
                          controles/resultats/porte-U<n-1>, sinon controles/resultats/2026-12-14-U0)

Vérifications (comme etude-t/verif/verif-lot.py, base 0d41c96e, plan etude-u/plan.json), puis :
  1. pages du lot : quatre images plus récentes que la page ; copie identique à sa source (html et quatre WebP) ;
     lignes de bande d'avant gardées telles quelles et dans l'ordre, au moins une ligne nouvelle ; page à part créée :
     « Correction proposée », puis les lignes de sa page d'origine telles quelles, puis les nouvelles ; page d'origine
     inchangée (sauf si le plan la corrige à sa place ou la recopie : façons « cabinet », « claude », « copie ») ; copie à bande
     propre (etude-u/copies-a-bande-propre.json : sa bande, au commit de base, n'était pas celle de sa source) : écran
     identique à sa source, lignes d'avant de sa bande telles quelles, puis les lignes nouvelles de sa source, quatre images
     recapturées ; page retirée inchangée, nommée par la ligne « - Pages retirées » de son LISEZMOI et écartée par pages.py ;
     texte d'avant « → » parti de l'écran et texte d'après présent (paires « a » → « b ») ;
     images-module-1d/LISEZMOI-ECH-<lot>.md avec son en-tête et une ligne par page ;
  2. pages hors plan : aucune page HTML de EC changée ou ajoutée depuis la base hors des pages du plan ; les lignes 1 à 150
     des données fixes inchangées ;
  3. contrôles : aucune erreur sur une page du lot (sauf celles que plan.json range sous une question : QM96) ; aucune erreur
     dont l'identifiant est porté par un changement du lot ; aucun compte de contrôle plus haut qu'avant le lot ; aucun
     conflit du registre ; un compte du site public plus haut qu'avant le lot est un avertissement « à relire », pas un
     problème : le site public est hors des lots et un autre travail le change (décision de l'éditeur du 15/12/2026) ;
  4. copies (un groupe dont toutes les pages sont d'un lot plus loin n'est qu'un avertissement : sa porte le vérifie) :
     chaque groupe de copies du lancement U0 est encore identique (chaque copie encore écartée « copie identique »), sauf
     les groupes d'une page retirée par le plan (points U14 et U16), dont chaque copie se retire aussi.
Nouvel écran (façon « nouveau », point U17) : page absente de la base, page de départ inchangée, bande qui commence par
« Nouvel écran », quatre images ; textes d'avant (lus sur la page de départ) partis, textes d'après présents.
« Retiré · » : chaque texte cité avant « → » (8 caractères ou plus) est parti de l'écran.
Lignes « - Pages retirées » : dans tout LISEZMOI*.md du dossier de la page (images-module-1d : LISEZMOI-ECH-<lot>.md).
Sortie : 0 si tout passe, 1 sinon.
"""
import collections
import filecmp
import hashlib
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
U0 = CTRL + 'resultats/2026-12-14-U0'
BASE = '0d41c96e'
PLAN = json.load(open(R + 'etude-u/plan.json', encoding='utf-8'))
SORTES = ['documents', 'personnes', 'dossiers', 'compteurs', 'calculs', 'ordre', 'etats', 'identifiants', 'dates', 'etablissements']
SORTES_SP = ['documents', 'compteurs', 'calculs', 'ordre', 'etats', 'identifiants', 'dates', 'etablissements']
ABR = {'documents': 'DOC', 'personnes': 'PER', 'dossiers': 'DOS', 'compteurs': 'CPT', 'calculs': 'CAL', 'ordre': 'ORD', 'etats': 'ETA',
       'identifiants': 'IDE', 'dates': 'DAT', 'etablissements': 'ETB'}
SUF = ['-clair-1280.webp', '-sombre-1280.webp', '-clair-390.webp', '-sombre-390.webp']
HORS = re.compile(r'(^|/)depart-|^essai-factures-recues/|^site-public/')

pb, av = [], []


def arg(nom):
    for i, a in enumerate(sys.argv):
        if a == nom and i + 1 < len(sys.argv):
            return sys.argv[i + 1]
    return None


def ns(s):
    return re.sub(r'\s+', ' ', (s or '').replace(' ', ' ').replace(' ', ' ')).strip()


def items(txt):
    m = re.search(r'<ul class="annotation__liste">(.*?)</ul>\s*</aside>', txt, re.S) or re.search(r'<ul class="annotation__liste">(.*)</ul>', txt, re.S)
    if not m:
        return None
    return [ns(x) for x in re.findall(r'<li>(.*?)</li>', m.group(1), re.S)]


def git(*a):
    return subprocess.run(['git', '-C', DEPOT] + list(a), capture_output=True, text=True)


def base(rel):
    r = git('show', BASE + ':' + PREF + rel)
    return r.stdout if r.returncode == 0 else None


def ecran(txt):
    """Texte visible hors de la bande (balises, scripts, styles et titre ôtés)."""
    t = re.sub(r'<aside\b[^>]*\bclass="annotation[^"]*"[^>]*>.*?</aside>', ' ', txt, flags=re.S)
    t = re.sub(r'<(script|style|svg|title)\b.*?</\1>', ' ', t, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    return ns(H.unescape(t))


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


def identifiants(dossier):
    """{id: erreur} des résultats d'un dossier, identifiants calculés comme etude-u/scripts/faire_plan.py."""
    out = collections.OrderedDict()
    for s in SORTES:
        f = os.path.join(dossier, s + '.json')
        if not os.path.exists(f):
            pb.append('résultats absents : ' + f)
            continue
        for e in json.load(open(f, encoding='utf-8'))['erreurs']:
            i = '%s-%s' % (ABR[s], hashlib.sha1('|'.join([e['page'], e.get('genre', ''), e.get('ecran', ''), e.get('attendu', '')]).encode()).hexdigest()[:6])
            k, n = i, 2
            while k in out:
                k = '%s-%d' % (i, n)
                n += 1
            out[k] = dict(e, sorte=s, id=k)
    return out


def comptes(dossier, sp=False):
    d = os.path.join(dossier, 'site-public') if sp else dossier
    out = {}
    for s in (SORTES_SP if sp else SORTES):
        f = os.path.join(d, s + '.json')
        if os.path.exists(f):
            out[s] = json.load(open(f, encoding='utf-8'))['nombre']
    return out


toutes = {x['page']: x for xs in PLAN['lots'].values() for x in xs}
LOT_DE = {x['page']: k for k, xs in PLAN['lots'].items() for x in xs}
# copies dont la bande, au commit de base, n'était pas celle de leur source : écran recopié, bande d'avant gardée, images recapturées
COPIES_BP = {pg for xs in json.load(open(R + 'etude-u/copies-a-bande-propre.json', encoding='utf-8')).values() for pg in xs}
hors_lot = '--hors-lot' in sys.argv
lot = None if hors_lot else next((a for a in sys.argv[1:] if re.fullmatch(r'U\d+', a)), None)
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
    if x['facon'] == 'retiree':
        if txt != (base(pg) or ''):
            pb.append('page retirée modifiée (elle ne se redessine pas) ' + pg)
        d, b = pg.split('/', 1)
        lignes = []
        for f in sorted(os.listdir(EC + d)):
            if re.fullmatch(r'LISEZMOI[^/]*\.md', f):
                lignes += open(EC + d + '/' + f, encoding='utf-8').read().splitlines()
        if not any(l.startswith('- Pages retirées') and '`%s`' % b in l for l in lignes):
            prevue = next((l for f, l in PLAN.get('lignes_lisezmoi_pages_retirees', {}).get(lot, {}).items() if f.startswith(d + '/')), '')
            pb.append('ligne « - Pages retirées … `%s` » absente des LISEZMOI de %s (ligne du plan : %s)' % (b, d, prevue[:70] + '…'))
        continue
    if '</html>' not in txt[-400:]:
        pb.append('page tronquée ' + pg)
    if x['facon'] != 'galerie':
        for s in SUF:
            w = EC + pg[:-5] + s
            if not os.path.exists(w):
                pb.append('image absente ' + w)
                continue
            if os.path.getsize(w) < 5000:
                pb.append('image vide ou tronquée ' + w)
            if os.path.getmtime(w) < os.path.getmtime(EC + pg) and (x['facon'] != 'copie' or pg in COPIES_BP):
                pb.append('image plus vieille que la page ' + w)
    if x['facon'] == 'copie':
        m = re.search(r'depuis (images-[^ ]+\.html)', x['facon_texte'])
        if not m:
            pb.append('source inconnue ' + pg)
        else:
            src = m.group(1)
            if ecran(lire(src)) != ecran(txt):
                pb.append('copie : écran différent de sa source %s ' % src + pg)
            if pg in COPIES_BP:
                # copie à bande propre : lignes d'avant de la copie telles quelles, puis les lignes nouvelles de sa source
                anc_c = items(base(pg) or '') or []
                src_b = base(src)
                if src_b is not None:
                    n_src = len(items(src_b) or [])
                else:
                    o_src = origine(src)
                    n_src = 1 + len(items(base(o_src) or '') or []) if o_src else 0
                nouv_s = (items(lire(src)) or [])[n_src:]
                nouv_c = items(txt) or []
                if nouv_c[:len(anc_c)] != anc_c:
                    pb.append('copie à bande propre : lignes d’avant de la copie changées ' + pg)
                elif nouv_c[len(anc_c):] != nouv_s or not nouv_s:
                    pb.append('copie à bande propre : lignes nouvelles différentes de celles de sa source %s ' % src + pg)
                continue
            for s in SUF:
                if os.path.exists(EC + src[:-5] + s) and os.path.exists(EC + pg[:-5] + s) and not filecmp.cmp(EC + src[:-5] + s, EC + pg[:-5] + s, shallow=False):
                    pb.append('image de copie différente ' + pg + s)
        continue
    # bande : lignes d'avant gardées, à l'identique et dans l'ordre ; au moins une nouvelle
    nouv = items(txt)
    avant = base(pg)
    if avant is not None:
        anc = items(avant)
        if anc is not None:
            if nouv is None or nouv[:len(anc)] != anc:
                k = next((i for i, (a, b) in enumerate(zip(anc, nouv or [])) if a != b), min(len(anc), len(nouv or [])))
                pb.append('bande : ligne d’avant n° %d changée, retirée ou déplacée %s' % (k + 1, pg))
            elif len(nouv) == len(anc):
                pb.append('bande : aucune ligne nouvelle ' + pg)
    elif x['facon'] == 'part':
        o = origine(pg)
        ob = base(o) if o else None
        anc = (items(ob) or []) if ob is not None else None  # origine sans bande : aucune ligne à reprendre
        if anc is None:
            pb.append('page à part créée sans page d’origine lisible ' + pg)
        elif not nouv or 'Correction proposée' not in nouv[0] or nouv[1:1 + len(anc)] != anc or len(nouv) <= len(anc) + 1:
            pb.append('bande de la page à part : « Correction proposée », puis les lignes de la page d’origine telles quelles, puis les nouvelles ' + pg)
    # nouvel écran : page de départ inchangée (sauf si le plan la corrige à sa place), bande qui commence par « Nouvel écran »
    if x['facon'] == 'nouveau':
        m = re.search(r'depuis (images-[^ ]+\.html)', x['facon_texte'])
        dep = m.group(1) if m else None
        if not dep or not os.path.exists(EC + dep):
            pb.append('nouvel écran sans page de départ lisible ' + pg)
        elif lire(dep) != (base(dep) or '') and not any(y['page'] == dep and y['facon'] in ('cabinet', 'claude') for y in toutes.values()):
            pb.append('page de départ modifiée ' + dep)
        if base(pg) is not None:
            pb.append('nouvel écran déjà dans la base : ' + pg)
        if not nouv or 'Nouvel écran' not in nouv[0] or len(nouv) < 2:
            pb.append('bande du nouvel écran : première ligne « Nouvel écran · … », puis ses lignes ' + pg)
    # page à part : origine inchangée, sauf si le plan la corrige à sa place
    if x['facon'] == 'part':
        o = origine(pg)
        if o and os.path.exists(EC + o):
            if lire(o) != (base(o) or '') and not any(y['page'] == o and y['facon'] in ('cabinet', 'claude', 'copie') for y in toutes.values()):
                pb.append('page d’origine modifiée ' + o)
        elif o:
            pb.append('page d’origine introuvable ' + o)
        if 'Correction proposée' not in txt:
            pb.append('sans ligne « Correction proposée » ' + pg)
    # textes d'avant partis, textes d'après présents (paires « a » → « b ») ; pour « Retiré · », tout texte cité avant « → » est parti
    # un texte d'avant se cherche en mots entiers : « Établissement » n'est pas dans « Établissements » (lot U30)
    def present(a, e):
        return re.search(r'(?<!\w)' + re.escape(a) + r'(?!\w)', e) is not None
    e = ecran(txt)
    for ch in x['changements']:
        if ch['texte'].startswith('Retiré · ') and not ch['texte'].startswith('Retiré · page retirée'):
            for a in avant_fleches(ch['texte']):
                if len(a) >= 8 and present(a, e):
                    pb.append('%s : « %s » (texte retiré) encore à l’écran' % (pg, a[:80]))
        for a, b in re.findall(r'«\s*([^«»]+?)\s*»\s*→\s*«\s*([^«»]+?)\s*»', ch['texte']):
            a, b = ns(a), ns(b)
            if len(a) >= 8 and a not in b and present(a, e):
                pb.append('%s : « %s » (texte d’avant) encore à l’écran' % (pg, a[:80]))
            if len(b) >= 8 and b not in e:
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
        pg = re.sub(r'-(clair|sombre)-(1280|390|a4)\.webp$', '.html', rel)  # « -clair-a4 » : image d'impression d'une page du plan
        if pg not in toutes:
            pb.append('image hors plan changée ou ajoutée : ' + rel)
    elif rel == 'donnees-fixes-des-images.md':
        avant_df = (base(rel) or '').splitlines()[:150]
        if open(EC + rel, encoding='utf-8').read().splitlines()[:150] != avant_df:
            pb.append('données fixes : une des lignes 1 à 150 a changé')
    elif not re.fullmatch(r'images-module-1d/LISEZMOI-ECH-U\d+\.md|images-module-(19|22|1c|2b)/LISEZMOI\.md', rel):
        av.append('fichier changé hors des pages : ' + rel)

# ---------------------------------------------------------------- 3. contrôles
res = arg('--resultats')
if res is None:
    date = 'porte-' + (lot or 'hors-lot')
    r = subprocess.run([sys.executable, '-I', CTRL + 'tout.py', '--date', date], cwd=CTRL, capture_output=True, text=True)
    if r.returncode != 0:
        pb.append('controles/tout.py a échoué : ' + (r.stderr or r.stdout)[-600:])
    res = CTRL + 'resultats/' + date
res = res if res.startswith('/') else os.path.join(R, res)
ref = arg('--avant')
if ref is None:
    n = int(lot[1:]) if lot else 0
    prec = CTRL + 'resultats/porte-U%d' % (n - 1)
    ref = prec if n > 1 and os.path.isdir(prec) else U0
    if n > 1 and ref == U0:
        av.append('comptes comparés à U0 : la porte du lot U%d n’a pas de résultats (%s)' % (n - 1, prec))
ref = ref if ref.startswith('/') else os.path.join(R, ref)
apres = identifiants(res)
E0 = json.load(open(R + 'etude-u/erreurs-U0.json', encoding='utf-8'))
cle = lambda e, page: (page, e.get('genre', ''), ns(e.get('ecran', '')), e.get('attendu', ''))
attente = {cle(E0[i], E0[i]['page']) for v in PLAN.get('questions', {}).values() for i in v if i in E0}


def en_attente(e):
    return cle(e, e['page']) in attente or cle(e, origine(e['page']) or e['page']) in attente


lot_pages = {x['page'] for x in pages_lot}
ids_lot = {i for x in pages_lot for ch in x['changements'] for i in ch['erreurs']}
for i, e in apres.items():
    if en_attente(e):
        continue
    if e['page'] in lot_pages:
        pb.append('erreur restée sur une page du lot : %s %s · %s · %s' % (i, e['page'], e.get('genre'), ns(e.get('ecran', ''))[:90]))
    elif i in ids_lot:
        pb.append('erreur portée par un changement du lot, restée : %s %s · %s' % (i, e['page'], e.get('genre')))
c_av, c_ap = comptes(ref), comptes(res)
for s in SORTES:
    if s in c_av and s in c_ap and c_ap[s] > c_av[s]:
        if '--sans-comptes' in sys.argv:
            av.append('compte monté (porte d’un dessinateur, d’autres lots en cours ; la porte de Claude, sans --sans-comptes, le juge) : %s %d → %d' % (s, c_av[s], c_ap[s]))
        else:
            pb.append('compte monté : %s %d → %d' % (s, c_av[s], c_ap[s]))
sp_av, sp_ap = comptes(ref, True), comptes(res, True)
for s in SORTES_SP:
    if s in sp_av and s in sp_ap and sp_ap[s] > sp_av[s]:
        av.append('compte monté (site public, hors lots, changé par un autre travail) : %s %d → %d' % (s, sp_av[s], sp_ap[s]))
conf = open(CTRL + 'conflits.md', encoding='utf-8').read() if res.startswith(CTRL + 'resultats/porte-') else ''
if any(l.startswith('## ') for l in conf.splitlines()):
    pb.append('conflit du registre ouvert (controles/conflits.md)')

# ---------------------------------------------------------------- 4. groupes de copies
ps0 = json.load(open(U0 + '/pages-suivies.json', encoding='utf-8')) if os.path.exists(U0 + '/pages-suivies.json') else None
ps0 = ps0 or json.load(open(R + 'etude-u/pages-suivies-U0.json', encoding='utf-8'))
ps1 = json.load(open(CTRL + 'pages-suivies.json', encoding='utf-8'))
ecartees1 = {x['page']: x for x in ps1['ecartees']}
retirees_plan = set(PLAN.get('pages_retirees', []))
for g in ps0['groupes_de_copies']:
    for cp in g['copies']:
        x = ecartees1.get(cp)
        if cp in retirees_plan or g['source'] in retirees_plan:
            src_ret = g['source'] in ecartees1 and 'retirée' in str(ecartees1[g['source']].get('preuve', ''))
            if src_ret and not (x is not None and 'retirée' in str(x.get('preuve', ''))):
                pb.append('copie d’une page retirée, pas retirée elle-même (nommez-la sur une ligne « - Pages retirées » de son dossier) : ' + cp)
            continue
        if x is None or x['raison'] != 'copie identique':
            # groupe d'un lot plus loin (pas encore passé à sa porte officielle, peut-être en train d'être dessiné) :
            # avertissement seulement ; sa propre porte le vérifie. Groupe d'un lot passé ou hors plan : problème.
            lots_g = {LOT_DE[q] for q in (cp, g['source']) if q in LOT_DE}
            if lot and lots_g and all(int(l[1:]) > int(lot[1:]) for l in lots_g):
                av.append('groupe de copies d’un lot plus loin (%s), pas encore identique : %s (copie de %s)' % (', '.join(sorted(lots_g)), cp, g['source']))
            else:
                pb.append('groupe de copies plus identique : %s (copie de %s)' % (cp, g['source']))

print('%s : %d pages ; %d problèmes ; %d avertissements ; comptes %s (avant : %s)' % (
    lot or 'hors lot', len(pages_lot), len(pb), len(av), ', '.join('%s %d' % kv for kv in c_ap.items()), os.path.basename(ref)))
for l in pb:
    print('  PROBLÈME', l)
for l in av:
    print('  à relire', l)
sys.exit(1 if pb else 0)
