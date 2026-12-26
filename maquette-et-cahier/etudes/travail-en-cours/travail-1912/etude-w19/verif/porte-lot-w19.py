"""Porte des lots W19 (W19a à W19h) : vérifie un lot dessiné d'après etude-w19/plan.json (fait par plan_depuis_consignes.py
depuis consignes-w19.md, son hachage vérifié).

Usage (depuis n'importe où, en une commande, sous le verrou des portes) :
  flock /tmp/claude-0/s/776445562285/scratchpad/etude-v/verif/porte.lock python3 -I porte-lot-w19.py W19a
  python3 -I porte-lot-w19.py --hors-lot [--resultats <dossier>]      contrôles et pages hors plan, sans lot
Options :
  --base <rév>            base du lot W19 (HEAD par défaut : le dernier commit de la maquette, e420adb9 ou après ; refusée si HEAD est encore a61d3bcf, d’avant W18)
  --resultats <dossier>   résultats de controles/ déjà faits, au lieu de lancer controles/tout.py --date porte-<lot>
  --avant <dossier>       résultats de la base (controles/resultats/base-W19 par défaut)
  --sortie <fichier>      sortie écrite là (etude-w19/verif/o-porte-<lot>.txt par défaut)
  --dans <dossier>        essai : les pages se lisent d'abord dans ce dossier (calque de EC hors de la maquette), puis dans EC
  --sans-images           essai : ni images, ni rapport de capture, ni LISEZMOI, ni pages hors plan
Contrôles, par page du lot : chaque changement du plan (texte parti, texte présent, HTML parti ou présent) ; la bande (lignes
d'avant intactes, puis les lignes données, dans l'ordre ; copie : ses lignes d'avant puis celles de sa source ; page nouvelle :
exactement les lignes données ; une ligne de contraste en plus permise à la fin) ; bande seule : écran identique à la base ;
copie : identique à sa source hors bande, titre et description ; page nouvelle : son titre, sa page de départ inchangée ;
quatre images plus jeunes que la page (hors bande seule, images gardées et galerie) et aucune alerte « contraste » au rapport
de capture ; LISEZMOI-ECH-<lot>.md ; fichiers changés hors plan (d'un autre lot W19 : avertissement) ; contrôles de
controles/ (erreur d'accord des données d'exemple ou déjà là à la base : avertissement) ; groupes de copies.
Lecture seule hors de etude-w19/verif et de controles/resultats.
"""
import collections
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


DEPOT = R + 'maquette'
PREF = 'maquette-et-cahier/en-cours/'
EC = DEPOT + '/' + PREF
CTRL = R + 'controles/'
ICI = R + 'etude-w19/verif/'
PLAN_F = R + 'etude-w19/plan.json'
PORTE_P = CTRL + 'resultats/porte-P'
QUATRE = ['clair-1280', 'sombre-1280', 'clair-390', 'sombre-390']
PROTEGES = re.compile(r'^CLAUDE\.md$|^\.claude/|(^|/)m01\.js$|^' + re.escape(PREF) + r'donnees-fixes-des-images\.md$')
SORTE_DU_SCRIPT = {'c-%s' % s: s for s in ['documents', 'personnes', 'dossiers', 'compteurs', 'calculs', 'ordre', 'etats', 'identifiants',
                                          'dates', 'etablissements', 'totaux', 'ordre-annonce', 'par-page', 'cellule-etat',
                                          'filtre-couleur', 'stripe', 'dates-calculees', 'bande-ecran', 'api', 'contraste']}
# contrôles qui ne vérifient que l'accord des données d'exemple d'une page à l'autre : avertissement seulement (décision du 19/12/2026)
ACCORD_DONNEES = {'documents', 'personnes', 'dossiers', 'identifiants', 'etablissements'}
CONTRASTE = re.compile(r'^Changé · .*contraste AA')
EN_TETE = '| Dossier | Page | Compte | Façon | Ce qui change | Règles |'
AVANT_W15 = 'a61d3bcf'
BANDE_RE = re.compile(r'<aside\b[^>]*class="annotation[^"]*"[^>]*>.*?</aside>', re.S)

pb, av = [], []
lot = None
pages_lot = {}
DANS = os.path.abspath(arg('--dans')) + '/' if arg('--dans') else None
SANS_IMAGES = '--sans-images' in sys.argv


def ns(s):
    return re.sub(r'\s+', ' ', (s or '').replace('\u00a0', ' ').replace('\u202f', ' ')).strip()


def norm(s):
    return ns(s).replace("'", '’')


def court(s, n=110):
    s = ns(s)
    return s if len(s) <= n else s[:n - 1] + '…'


def git(*a, binaire=False):
    return subprocess.run(['git', '-C', DEPOT] + list(a), capture_output=True, text=not binaire)


BASE_DEMANDEE = arg('--base') or 'HEAD'
BASE = None


def base(rel):
    r = git('show', BASE + ':' + PREF + rel, binaire=True)
    return r.stdout.decode('utf-8', errors='replace') if r.returncode == 0 else None


def chemin(rel):
    if DANS and os.path.exists(DANS + rel):
        return DANS + rel
    return EC + rel


def lire(rel):
    p = chemin(rel)
    return open(p, encoding='utf-8', errors='replace').read() if os.path.exists(p) else None


def hors_bande(t):
    return BANDE_RE.sub(' ', t or '')


def visible(t):
    t = hors_bande(t)
    t = re.sub(r'<head\b.*?</head>', ' ', t, flags=re.S)
    t = re.sub(r'<(script|style|svg|template|title)\b.*?</\1>', ' ', t, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    return norm(H.unescape(t))


def li_bande(t):
    m = BANDE_RE.search(t or '')
    if not m:
        return None
    return [ns(x) for x in re.findall(r'<li\b.*?</li>', m.group(0), re.S)]


def sans_balises(s):
    return ns(H.unescape(re.sub(r'<[^>]+>', '', s or '')))


def sans_titre(t):
    t = hors_bande(t)
    t = re.sub(r'<title>.*?</title>', ' ', t, flags=re.S)
    t = re.sub(r'<meta\b[^>]*name="description"[^>]*>', ' ', t)
    return ns(t)


def titre(t):
    m = re.search(r'<title>(.*?)</title>', t or '', re.S)
    return ns(H.unescape(m.group(1))) if m else None


def variantes(pg):
    f = R + 'dessin-26b/variantes.json'
    v = json.load(open(f, encoding='utf-8')) if os.path.exists(f) else {}
    return v.get(pg.split('/')[-1][:-5], QUATRE)


RAPPORTS = {}


def rapport_lot(lt):
    if lt not in RAPPORTS:
        f = arg('--rapport') or R + 'dessin-1d/ECH-%s/rapport-cumule.json' % lt
        RAPPORTS[lt] = json.load(open(f, encoding='utf-8')) if os.path.exists(f) else None
    return RAPPORTS[lt]


# ---------------------------------------------------------------- plan
def charger_plan():
    if not os.path.exists(PLAN_F):
        pb.append('plan absent : %s (lancez plan_depuis_consignes.py --base HEAD)' % PLAN_F)
        return None
    plan = json.load(open(PLAN_F, encoding='utf-8'))
    src = plan.get('consignes')
    if not src or not os.path.exists(src):
        pb.append('consignes du plan introuvables : %s' % src)
        return None
    if hashlib.sha256(open(src, 'rb').read()).hexdigest() != plan.get('sha256'):
        pb.append('les consignes ont changé depuis le plan : relancez « python3 -I %splan_depuis_consignes.py --base HEAD », puis la porte' % ICI)
        return None
    return plan


# ---------------------------------------------------------------- une page
def verifier_verifs(rel, d, txt, q):
    vis = visible(txt)
    hb = hors_bande(txt)
    for v in d['verifs']:
        k, sec = v[0], v[-1]
        if k == 'texte':
            # « a » contenu dans « b » : seul compte un « a » resté hors de chaque « b »
            if v[1] in vis.replace(v[2], '\x00'):
                pb.append('%s : texte d’avant encore à l’écran : « %s » : %s' % (sec, court(v[1], 90), q))
            if v[2] not in vis:
                pb.append('%s : texte attendu absent de l’écran : « %s » : %s' % (sec, court(v[2], 90), q))
        elif k == 'retire':
            for x in v[1]:
                if x in vis:
                    pb.append('%s : texte à retirer encore à l’écran : « %s » : %s' % (sec, court(x, 90), q))
        elif k == 'ajout':
            if v[1] not in vis:
                pb.append('%s : texte attendu absent de l’écran : « %s » : %s' % (sec, court(v[1], 90), q))
        elif k == 'html':
            # « a » contenu dans « b » (b garde a et y ajoute la suite) : seul compte un « a » resté hors de chaque « b »
            if v[1] in hb.replace(v[2], '\x00'):
                pb.append('%s : HTML d’avant encore dans la page : `%s` : %s' % (sec, court(v[1], 90), q))
            if v[2] not in hb:
                pb.append('%s : HTML attendu absent de la page : `%s` : %s' % (sec, court(v[2], 90), q))
        elif k == 'html_retire':
            if v[1] in hb:
                pb.append('%s : HTML à retirer encore dans la page : `%s` : %s' % (sec, court(v[1], 90), q))
        elif k == 'html_ajout':
            if v[1] not in hb:
                pb.append('%s : HTML attendu absent de la page : `%s` : %s' % (sec, court(v[1], 90), q))


def verifier_bande(rel, d, txt, avant, q):
    f = d['facon']
    lues = li_bande(txt)
    if lues is None:
        pb.append('bande absente : ' + q)
        return
    if f in ('nouveau', 'ajout-a-part'):
        attendu = [ns(x) for x in d['bande']]
    else:
        anc = li_bande(avant) or []
        attendu = anc + [ns(x) for x in d['bande']]
    for i, a in enumerate(attendu):
        if i >= len(lues):
            pb.append('bande : ligne n° %d absente (« %s ») : %s' % (i + 1, court(sans_balises(a), 90), q))
            return
        if lues[i] != a:
            genre = 'ligne d’avant' if f not in ('nouveau', 'ajout-a-part') and i < len(attendu) - len(d['bande']) else 'ligne donnée'
            j = next((k for k, (x, y) in enumerate(zip(a, lues[i])) if x != y), min(len(a), len(lues[i])))
            pb.append('bande : %s n° %d différente, au caractère %d : « …%s… » au lieu de « …%s… » : %s' % (
                genre, i + 1, j + 1, lues[i][max(0, j - 30):j + 40], a[max(0, j - 30):j + 40], q))
            return
    for x in lues[len(attendu):]:
        if CONTRASTE.search(sans_balises(x)):
            av.append('bande : ligne de contraste en plus (permise) : « %s » : %s' % (court(sans_balises(x), 90), q))
        else:
            pb.append('bande : ligne en plus, hors des lignes données : « %s » : %s' % (court(sans_balises(x), 90), q))


def verifier_page(rel, d, plan):
    f = d['facon']
    q = '%s (%s%s)' % (rel, f, (', ' + ', '.join(d['mods'])) if d['mods'] else '')
    txt = lire(rel)
    if txt is None:
        pb.append('page absente : ' + q)
        return
    avant = base(d.get('texte_base_de') or rel)
    if f in ('nouveau', 'ajout-a-part'):
        if base(rel) is not None:
            pb.append('page nouvelle déjà dans la base : ' + q)
        dep = d.get('depart')
        if dep and dep not in pages_lot and lire(dep) != base(dep):
            pb.append('page de départ changée : %s (départ de %s)' % (dep, rel))
        if titre(txt) != ns(d.get('titre')):
            pb.append('titre « %s » au lieu de « %s » : %s' % (titre(txt), d.get('titre'), q))
        if rel.split('/')[-1].startswith('depart-'):
            pb.append('page nouvelle nommée depart- : ' + q)
    elif avant is None:
        pb.append('page absente de la base : ' + q)
        return
    verifier_verifs(rel, d, txt, q)
    if f != 'galerie':
        verifier_bande(rel, d, txt, base(rel) if f not in ('nouveau', 'ajout-a-part') else None, q)
    if 'bande seule' in d['mods'] and sans_titre(txt) != sans_titre(avant):
        pb.append('bande seule : la page a changé hors de sa bande depuis la base : ' + q)
    if f == 'copie':
        src = lire(d['source'])
        if src is None or sans_titre(src) != sans_titre(txt):
            pb.append('copie différente de sa source %s hors bande, titre et description : %s' % (d['source'], q))
        if titre(txt) != titre(avant):
            pb.append('copie : son titre a changé (« %s ») : %s' % (titre(txt), q))
    if f == 'galerie' and li_bande(txt) != li_bande(avant):
        pb.append('galerie : sa bande a changé : ' + q)
    # images et rapport de capture
    if SANS_IMAGES or f == 'galerie' or 'bande seule' in d['mods']:
        return
    for v in variantes(rel):
        w = chemin(rel)[:-5] + '-' + v + '.webp'
        if not os.path.exists(w):
            pb.append('image absente : %s' % w.split(PREF)[-1])
            continue
        if os.path.getsize(w) < 5000:
            pb.append('image vide ou tronquée : %s' % w.split(PREF)[-1])
        if 'images gardées' not in d['mods'] and os.path.getmtime(w) < os.path.getmtime(chemin(rel)):
            pb.append('image plus vieille que la page : %s' % w.split(PREF)[-1])
    if 'images gardées' in d['mods']:
        return
    rc = rapport_lot(lot)
    nom = rel.split('/')[-1][:-5]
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
            av.append('capture : %d alerte(s) hors contraste (non bloquantes) : %s : %s' % (len(autres), q, court(' / '.join(autres), 200)))


def verifier_lisezmoi():
    lz = chemin('images-module-1d/LISEZMOI-ECH-%s.md' % lot)
    if not os.path.exists(lz):
        pb.append('LISEZMOI absent : images-module-1d/LISEZMOI-ECH-%s.md' % lot)
        return
    t = open(lz, encoding='utf-8').read()
    if EN_TETE not in t.splitlines():
        pb.append('LISEZMOI-ECH-%s.md : en-tête pas exactement « %s »' % (lot, EN_TETE))
    for rel in pages_lot:
        d_, b_ = rel[:-5].split('/', 1)
        if not re.search(r'^\|\s*`?%s/?`?\s*\|\s*`?%s`?\s*\|' % (re.escape(d_), re.escape(b_)), t, flags=re.M):
            pb.append('LISEZMOI-ECH-%s.md sans ligne pour %s' % (lot, rel))


def pages_hors_plan(plan):
    lot_de = {p: k for k, l_ in plan['lots'].items() for p in l_['pages']}
    chg = set(git('diff', '--name-only', BASE).stdout.split('\n'))
    chg |= set(git('ls-files', '--others', '--exclude-standard').stdout.split('\n'))
    chg.discard('')
    hors_ec = []
    for f in sorted(chg):
        if f == PREF + 'donnees-fixes-des-images.md':
            # seul ajout permis, fait par Claude et non par un agent : les lignes « États illustratifs du lot W19 », à la fin,
            # sans toucher une ligne de la base (comme la porte W13)
            avant_df = git('show', BASE + ':' + f).stdout.splitlines()
            apres_df = open(os.path.join(DEPOT, f), encoding='utf-8').read().splitlines()
            ajout = apres_df[len(avant_df):]
            if apres_df[:len(avant_df)] != avant_df:
                pb.append('données fixes : une ligne de la base a changé (seules des lignes s’ajoutent, à la fin)')
            elif not ajout or any(not l_.startswith('- États illustratifs du lot W19 ') for l_ in ajout):
                pb.append('données fixes : ligne ajoutée hors des « États illustratifs du lot W19 »')
            else:
                av.append('données fixes : %d ligne(s) « États illustratifs du lot W19 » ajoutée(s) à la fin' % len(ajout))
            continue
        if PROTEGES.search(f):
            pb.append('fichier qu’aucun lot ne touche, changé depuis la base : ' + f)
            continue
        if not f.startswith(PREF):
            hors_ec.append(f)
            continue
        rel = f[len(PREF):]
        if rel.startswith('essai-factures-recues/'):
            continue
        if rel.endswith('.html') or rel.endswith('.webp'):
            pg = rel if rel.endswith('.html') else re.sub(r'-(clair|sombre)-(1280|390|a4)(-\d+)?\.webp$', '.html', rel)
            k = lot_de.get(pg)
            if k is not None and (lot is None or k == lot):
                continue
            if k is not None:
                av.append('fichier d’un autre lot W19 (%s), changé : %s' % (k, rel))
                continue
            pb.append('%s hors plan changée ou ajoutée : %s' % ('page' if rel.endswith('.html') else 'image', rel))
        elif re.fullmatch(r'images-module-1d/LISEZMOI-ECH-W19[a-h]\.md', rel):
            continue
        else:
            av.append('fichier de EC changé hors des pages : ' + rel)
    if hors_ec:
        dossiers = collections.Counter(re.sub(r'^((?:[^/]+/){0,2}).*$', r'\1', f) for f in hors_ec)
        av.append('fichiers changés hors de EC (aucun n’est une page) : %s' % ', '.join('%s (%d)' % kv for kv in sorted(dossiers.items())))


# ---------------------------------------------------------------- contrôles de controles/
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


def controles(plan):
    res = arg('--resultats')
    if res is None:
        if DANS:
            pb.append('--dans (essai) demande --resultats : les contrôles ne se lancent que sur le dossier de travail')
            return None, None, {}
        date = 'porte-' + (lot or 'hors-lot-W19')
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
    ref = arg('--avant') or CTRL + 'resultats/base-W19'
    ref = ref if ref.startswith('/') else os.path.join(R, ref)
    if not os.path.isdir(ref):
        pb.append('résultats de la base absents (%s) : l’appelant lance d’abord, une fois, `python3 -I tout.py --date base-W19` dans '
                  'controles/, sur la base de W19, sans aucun changement en cours' % ref)
    erreurs = erreurs_de(res)
    deja = {(e['sorte'], e.get('page'), e.get('genre'), ns(e.get('ecran', ''))) for e in erreurs_de(ref)} if os.path.isdir(ref) else set()
    for e in erreurs:
        accord = e['sorte'] in ACCORD_DONNEES
        d = pages_lot.get(e.get('page'))
        if d is None:
            continue
        refs = [e['page']] + [r_ for r_ in (d.get('depart'), d.get('source')) if r_]
        herite = next((r_ for r_ in refs if (e['sorte'], r_, e.get('genre'), ns(e.get('ecran', ''))) in deja), None)
        if accord or herite:
            av.append('%serreur sur une page du lot : %s · %s · %s · %s' % (
                'accord des données d’exemple, ne bloque pas : ' if accord else 'déjà là à la base sur %s : ' % herite,
                e['sorte'], e['page'], e.get('genre'), court(e.get('ecran', ''), 90)))
        else:
            pb.append('erreur d’un contrôle sur une page du lot : %s · %s · %s · %s' % (e['sorte'], e['page'], e.get('genre'), court(e.get('ecran', ''), 110)))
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
    if res.startswith(CTRL + 'resultats/porte-') and os.path.exists(CTRL + 'conflits.md'):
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
    lot_de = {p: k for k, l_ in plan['lots'].items() for p in l_['pages']}
    plan_w = R + 'etude-w/plan.json'
    retirees = set(json.load(open(plan_w, encoding='utf-8')).get('pages_retirees', [])) if os.path.exists(plan_w) else set()
    for g in ps0['groupes_de_copies']:
        for cp in g['copies']:
            if cp in retirees or g['source'] in retirees:
                continue
            x = ecartees1.get(cp)
            if x is None or x['raison'] != 'copie identique':
                lots_g = {lot_de[q] for q in (cp, g['source']) if q in lot_de}
                if lots_g and (lot is None or lot not in lots_g):
                    av.append('groupe de copies d’un autre lot W19 (%s), pas identique : %s (copie de %s)' % (', '.join(sorted(lots_g)), cp, g['source']))
                elif lots_g:
                    pb.append('groupe de copies plus identique : %s (copie de %s)' % (cp, g['source']))
                else:
                    av.append('groupe de copies hors W19 plus identique (déjà ainsi avant ? à relire) : %s (copie de %s)' % (cp, g['source']))


def main():
    global BASE, lot, pages_lot
    r = git('rev-parse', '--verify', BASE_DEMANDEE + '^{commit}')
    if r.returncode != 0:
        pb.append('base %s introuvable dans %s' % (BASE_DEMANDEE, DEPOT))
        return None
    BASE = r.stdout.strip()
    if arg('--base') is None and BASE.startswith(AVANT_W15):
        pb.append('HEAD est encore le commit a61d3bcf d’avant W18 : la base de W19 n’existe pas encore '
                  '(l’appelant lance tout.py --date base-W19 et plan_depuis_consignes.py --base HEAD)')
    plan = charger_plan()
    if plan is None:
        return None
    hors_lot = '--hors-lot' in sys.argv
    lot = None if hors_lot else next((a for a in sys.argv[1:] if re.fullmatch(r'W19[a-h]', a)), None)
    if not hors_lot and lot not in plan['lots']:
        pb.append('lot inconnu : %s (lots du plan : %s)' % (lot, ', '.join(plan['lots'])))
        return None
    pages_lot = plan['lots'][lot]['pages'] if lot else {}
    for rel, d in sorted(pages_lot.items()):
        try:
            verifier_page(rel, d, plan)
        except Exception as e:
            pb.append('la porte n’a pas pu vérifier %s : %s' % (rel, court('%s: %s' % (type(e).__name__, e), 200)))
    if lot and not SANS_IMAGES:
        verifier_lisezmoi()
    if not SANS_IMAGES and not DANS:
        pages_hors_plan(plan)
    res, ref, c_ap = controles(plan)
    if res:
        groupes_de_copies(plan, res)
    return {'ref': ref, 'c_ap': c_ap}


if __name__ == '__main__':
    info = None
    try:
        info = main()
    except Exception:
        pb.append('la porte a planté : ' + court(traceback.format_exc().replace('\n', ' | '), 600))
    info = info or {}
    tete = '%s : %d pages ; %d problèmes ; %d avertissements ; base %s ; comptes %s (avant : %s)%s' % (
        lot or ('hors lot' if '--hors-lot' in sys.argv else '?'), len(pages_lot), len(pb), len(av), (BASE or BASE_DEMANDEE)[:8],
        ', '.join('%s %d' % kv for kv in (info.get('c_ap') or {}).items()), os.path.basename(info.get('ref') or '—'),
        ' ; essai dans %s' % DANS if DANS else '')
    sortie = [tete] + ['  PROBLÈME ' + l_ for l_ in pb] + ['  à relire ' + l_ for l_ in av]
    print('\n'.join(sortie))
    f = arg('--sortie') or ICI + 'o-porte-%s%s.txt' % (lot or 'hors-lot', '-essai' if DANS else '')
    with open(f, 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(sortie) + '\n')
    sys.exit(1 if pb else 0)
