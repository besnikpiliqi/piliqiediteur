"""État de départ du plan W réduit (etude-w/plan.json), lu comme la porte des lots W (verif/porte-lot-w.py) le lira.

Usage :
  python3 -I essai-plan-w.py base 7464d804
  python3 -I essai-plan-w.py base 150ac2d5 --lots W7,W8   (ajouté le 19/12/2026 : ne lit que ces lots ; sans --lots, tous)
    - chaque page du plan existe au commit donné, sauf un écran nouveau et une page à part à créer, qui n'y sont pas encore ;
    - la page d'origine d'une page à part et la page de départ d'un écran nouveau y existent ;
    - chaque texte d'avant (paires « a » → « b » de 8 caractères ou plus, textes cités d'un « Retiré · ») est à l'écran de la page
      à ce commit (texte ou attributs ; style ou code pour une paire de style ou de balisage) ; pour un écran nouveau, sur sa page
      de départ à ce commit, ou parmi les textes d'après que le plan donne à cette page de départ (prise après son lot) ;
    - aucun guillemet emboîté ; chaque changement a sa ligne « bande » ; chaque lot a 35 pages au plus.
Sortie : l'écran ; 0 si tout passe, 1 sinon. N'écrit rien.
"""
import html as H
import json
import re
import subprocess
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad/'
MAQ = R + 'maquette'
PREF = 'maquette-et-cahier/en-cours/'
PLAN = json.load(open(R + 'etude-w/plan.json', encoding='utf-8'))
PAIRE = re.compile(r'«\s*([^«»]+?)\s*»\s*→\s*«\s*([^«»]+?)\s*»')
CODE = re.compile(r'[{}]|var\(|:root|^@media|^\.')
BALISAGE = re.compile(r'<|class=|\w--\w')


def ns(s):
    return re.sub(r'\s+', ' ', (s or '').replace('\u202f', ' ').replace('\u00a0', ' ')).strip()


def sep(s):
    return re.sub(r'\s+', ' ', ns(s).replace('·', ' ')).strip()


def present(a, e):
    return re.search(r'(?<!\w)' + re.escape(a) + r'(?!\w)', e) is not None


def sans_bande(t):
    return re.sub(r'<aside\b[^>]*\bclass="annotation[^"]*"[^>]*>.*?</aside>', ' ', t, flags=re.S)


def ecran(t):
    t = re.sub(r'<(script|style|svg|title)\b.*?</\1>', ' ', sans_bande(t), flags=re.S)
    return ns(H.unescape(re.sub(r'<[^>]+>', ' ', t)))


def attributs(t):
    t = sans_bande(t)
    out = re.findall(r'<title>(.*?)</title>', t, flags=re.S)
    out += re.findall(r'<meta\b[^>]*name="description"[^>]*content="([^"]*)"', t)
    out += re.findall(r'\b(?:aria-label|alt|title|value|placeholder|data-tip)="([^"]*)"', t)
    return ns(H.unescape(' '.join(out)))


def code(t):
    return ns(re.sub(r'<(script|style)\b.*?</\1>', ' ', sans_bande(t), flags=re.S)) + ' ' + ns(' '.join(re.findall(r'<style\b[^>]*>(.*?)</style>', t, flags=re.S)))


def avant_fleches(texte):
    out = []
    corps = texte.split(' · ', 1)[1] if ' · ' in texte else texte
    morceaux = corps.split('→')
    for k, m in enumerate(morceaux[:-1]):
        seg = re.split(r' ; ', m)[-1] if k else m
        seg = seg.split('»', 1)[1] if k and seg.count('»') > seg.count('«') else seg
        out += [ns(y) for y in re.findall(r'«\s*([^«»]+?)\s*»', seg)]
    return out


def emboites(t):
    p = 0
    for ch in t:
        p += 1 if ch == '«' else -1 if ch == '»' else 0
        if p > 1 or p < 0:
            return True
    return p != 0


def bord(s):
    s = s.rstrip('… ').strip() if s.endswith('…') else s
    return s.lstrip('… ').strip() if s.startswith('…') else s


def origine(pg):
    m = re.match(r'images-module-1d/(images-remises-p1-p2|images-(?:module|remises)-[0-9a-z]+(?:-exemples)?)-(.*)$', pg)
    return (m.group(1) + '/' + m.group(2)) if m else None


if len(sys.argv) < 3 or sys.argv[1] != 'base':
    raise SystemExit('usage : essai-plan-w.py base <commit> [--lots W7,W8]')
COMMIT = sys.argv[2]
LOTS_LUS = None
if '--lots' in sys.argv:
    LOTS_LUS = sys.argv[sys.argv.index('--lots') + 1].split(',')
    inconnus = [lt for lt in LOTS_LUS if lt not in PLAN['lots']]
    if inconnus:
        raise SystemExit('lots inconnus : ' + ', '.join(inconnus))


def montre(rel):
    r = subprocess.run(['git', '-C', MAQ, 'show', COMMIT + ':' + PREF + rel], capture_output=True)
    return r.stdout.decode('utf-8', 'replace') if r.returncode == 0 else None


toutes = {x['page']: x for xs in PLAN['lots'].values() for x in xs}
NOUVEAUX = {n['page']: n for n in PLAN['nouveaux_ecrans']}
pb, n_pages, n_textes = [], 0, 0
for lot, xs in PLAN['lots'].items():
    if LOTS_LUS is not None and lot not in LOTS_LUS:
        continue
    if len(xs) > 35:
        pb.append('%s : %d pages (35 au plus)' % (lot, len(xs)))
    for x in xs:
        pg = x['page']
        n_pages += 1
        ici = montre(pg)
        if x['facon'] in ('nouveau', 'part-a-creer'):
            if ici is not None:
                pb.append('%s : déjà là au commit %s' % (pg, COMMIT[:8]))
            lue = montre(NOUVEAUX[pg]['depart']) if x['facon'] == 'nouveau' else montre(origine(pg))
            if lue is None:
                pb.append('%s : page de départ ou d’origine absente au commit %s' % (pg, COMMIT[:8]))
                continue
        else:
            if ici is None:
                pb.append('%s : absente au commit %s' % (pg, COMMIT[:8]))
                continue
            lue = ici
            if x['facon'] in ('part', 'part-passe-c') and montre(origine(pg)) is None:
                pb.append('%s : page d’origine absente au commit %s' % (pg, COMMIT[:8]))
        e = sep(ecran(lue) + ' ' + attributs(lue))
        c = code(lue)
        # écran nouveau : les textes d'après que le plan donne à sa page de départ (prise après son lot) comptent aussi
        apres_dep = ''
        if x['facon'] == 'nouveau' and NOUVEAUX[pg]['depart'] in toutes:
            apres_dep = sep(' '.join(b for ch in toutes[NOUVEAUX[pg]['depart']]['changements'] for _, b in PAIRE.findall(ch['texte'])))
        for ch in x['changements']:
            t = ch['texte']
            if not ch.get('bande'):
                pb.append('%s : changement sans ligne « bande » : %s' % (pg, t[:70]))
            if emboites(t):
                pb.append('%s : guillemets emboîtés ou mal fermés : %s' % (pg, t[:80]))
            if x['facon'] == 'copie':
                continue
            avants = [bord(ns(a)) for a, _ in PAIRE.findall(t)]
            if t.startswith('Retiré · ') and not t.startswith('Retiré · page retirée'):
                avants += avant_fleches(t)
            for a in avants:
                if len(a) < 8:
                    continue
                n_textes += 1
                if CODE.search(a) or BALISAGE.search(a):
                    if a not in c and not present(sep(a), e):
                        pb.append('%s : « %s » (style ou code d’avant) absent au commit %s' % (pg, a[:70], COMMIT[:8]))
                elif not present(sep(a), e) and not present(sep(a), apres_dep):
                    pb.append('%s : « %s » (avant) absent au commit %s' % (pg, a[:70], COMMIT[:8]))
print(('lots %s, ' % ', '.join(LOTS_LUS) if LOTS_LUS else '') + 'base %s : %d pages lues, %d textes d’avant lus, %d problèmes' % (COMMIT[:8], n_pages, n_textes, len(pb)))
for p in pb:
    print('  PROBLÈME', p)
sys.exit(1 if pb else 0)
