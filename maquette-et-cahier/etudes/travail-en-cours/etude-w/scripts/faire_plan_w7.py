"""Ajoute les lots W7 et W8 (Stripe Connect, S257 et S258 ; régime micro, S067 ; décisions de l'éditeur du 19/12/2026) au plan W.

Lit etude-w/plan.avant-w7.json (copie du plan d'avant W7, jamais changée) et scripts/w7_spec.py ; écrit etude-w/plan.json. Se relance
sans dommage : le plan se refait chaque fois depuis plan.avant-w7.json.

Avant d'écrire, il vérifie, au commit 150ac2d5 de la maquette :
  - chaque page des lots existe (sauf un écran nouveau), la page d'origine d'une page à part et la page de départ d'un écran nouveau
    aussi ; une copie a sa source ;
  - chaque texte d'avant « a » d'une paire « a » → « b » (8 caractères ou plus) est à l'écran de la page (ou, pour un écran nouveau,
    de sa page de départ, ou parmi les textes d'après que le plan donne à cette page de départ) ;
  - aucun guillemet emboîté dans un texte ; chaque règle citée par son fichier et le début de sa ligne existe (w7_citations.py) ;
  - chaque lot a 35 pages au plus.
Usage : python3 -I faire_plan_w7.py [--essai]   (--essai : vérifie et n'écrit rien)
Sortie : l'écran ; 0 si tout passe (et plan.json écrit), 1 sinon.
"""
import json
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import w7_citations  # noqa: E402
import w7_ecran  # noqa: E402
import w7_questions as Q  # noqa: E402
import w7_spec as S  # noqa: E402

R = '/tmp/claude-0/s/776445562285/scratchpad/'
AVANT = R + 'etude-w/plan.avant-w7.json'
SORTIE = R + 'etude-w/plan.json'
PAIRE = re.compile(r'«\s*([^«»]+?)\s*»\s*→\s*«\s*([^«»]+?)\s*»')


def sep(s):
    return re.sub(r'\s+', ' ', w7_ecran.ns(s).replace('·', ' ')).strip()


def present(a, e):
    return re.search(r'(?<!\w)' + re.escape(a) + r'(?!\w)', e) is not None


def emboites(t):
    p = 0
    for ch in t:
        p += 1 if ch == '«' else -1 if ch == '»' else 0
        if p > 1 or p < 0:
            return True
    return p != 0


def attributs(t):
    t = w7_ecran.sans_bande(t)
    out = re.findall(r'<title>(.*?)</title>', t, flags=re.S)
    out += re.findall(r'\b(?:aria-label|alt|title|value|placeholder|data-tip)="([^"]*)"', t)
    import html as H
    return w7_ecran.ns(H.unescape(' '.join(out)))


def facon_texte(x):
    f = x['facon']
    if f == 'claude':
        return 'à sa place (page de Claude), quatre images recapturées'
    if f == 'part':
        return ('page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine (%s) ne change pas ; quatre images '
                'recapturées' % x['origine'])
    if f == 'copie':
        return ('copie identique de %s, recopiée après elle par script (scripts/copies_w.py %s, une fois sa source finie) ; quatre '
                'images recapturées' % (x['source'], x['lot']))
    if f == 'galerie':
        return ('galerie de la partie, changée à sa place après les écrans du lot : chapeau, cartes retirées, titres et cartes nouvelles ; '
                'ni image, ni bande, ni capture (branche « galerie » de verif/porte-lot-w.py, ajoutée le 19/12/2026)')
    if f == 'nouveau':
        dep_lot = TOUTES.get(x['depart'], {}).get('lot')
        apres = (', prise après son changement du lot %s' % dep_lot) if dep_lot else ''
        return ('nouvel écran à créer depuis %s (recopiée, puis changée comme dit ; la page de départ ne change pas%s) ; première ligne '
                'de bande « Nouvel écran · %s ; état “%s” », puis une ligne par changement, chacune avec sa règle ; quatre images (clair '
                'et sombre, 1 280 et 390 px)' % (x['depart'], apres, x['ce_qui'].replace('«', '“').replace('»', '”'), x['etat']))
    raise SystemExit('façon inconnue : %s' % f)


# ---------------------------------------------------------------- lots
copies = []
for cp, src, compte in S.COPIES_W7:
    srcx = next(x for x in S.W7 if x['page'] == src)
    regles = ' ; '.join(dict.fromkeys(rg for c in srcx['changements'] for rg in c['regles'].split(' ; ')))
    copies.append({'page': cp, 'compte': compte, 'facon': 'copie', 'source': src, 'lot': 'W7', 'changements': [
        {'texte': 'Changé · comme sa source, %s : mêmes changements d’écran, mêmes lignes nouvelles de bande' % src, 'regles': regles}]})
LOTS = {'W7': S.W7 + copies, 'W8': S.W8}
TOUTES = {x['page']: x for xs in LOTS.values() for x in xs}

plan = json.load(open(AVANT, encoding='utf-8'))
deja = {x['page'] for xs in plan['lots'].values() for x in xs}
pb = []
n_avant = 0
for lot, xs in LOTS.items():
    if len(xs) > 35:
        pb.append('%s : %d pages (35 au plus)' % (lot, len(xs)))
    for x in xs:
        pg = x['page']
        if pg in deja:
            pb.append('%s : déjà dans un lot W d’avant' % pg)
        ici = w7_ecran.lire(pg)
        if x['facon'] == 'nouveau':
            if ici is not None:
                pb.append('%s : écran nouveau déjà là au commit 150ac2d5' % pg)
            lue = w7_ecran.lire(x['depart'])
            if lue is None:
                pb.append('%s : page de départ absente : %s' % (pg, x['depart']))
                continue
        else:
            if ici is None:
                pb.append('%s : absente au commit 150ac2d5' % pg)
                continue
            lue = ici
            if x['facon'] == 'part' and w7_ecran.lire(x['origine']) is None:
                pb.append('%s : page d’origine absente' % pg)
            if x['facon'] == 'copie' and w7_ecran.lire(x['source']) is None:
                pb.append('%s : source absente' % pg)
        e = sep(w7_ecran.ecran(lue) + ' ' + attributs(lue))
        apres_dep = ''
        if x['facon'] == 'nouveau' and x['depart'] in TOUTES:
            apres_dep = sep(' '.join(b for ch in TOUTES[x['depart']]['changements'] for _, b in PAIRE.findall(ch['texte'])))
        for ch in x['changements']:
            t = ch['texte']
            if emboites(t):
                pb.append('%s : guillemets emboîtés ou mal fermés : %s' % (pg, t[:90]))
            pb += ['%s : %s' % (pg, q) for q in w7_citations.verifier(ch['regles'])]
            if not re.match(r'(Changé|Retiré|Ajout) · ', t):
                pb.append('%s : texte sans « Changé · », « Retiré · » ni « Ajout · » : %s' % (pg, t[:60]))
            if x['facon'] == 'copie':
                continue
            for a, _ in PAIRE.findall(t):
                a = w7_ecran.ns(a)
                if len(a) < 8:
                    continue
                n_avant += 1
                if not present(sep(a), e) and not present(sep(a), apres_dep):
                    pb.append('%s : « %s » (avant) absent au commit 150ac2d5' % (pg, a[:80]))
        if x['facon'] == 'nouveau':
            for tx in S.NOUVEAUX[[n['page'] for n in S.NOUVEAUX].index(pg)]['textes']:
                if '«' in tx or '»' in tx:
                    pb.append('%s : texte de cet état avec des guillemets : %s' % (pg, tx))

# ---------------------------------------------------------------- écriture
ids = [int(c['id'][1:]) for c in plan['changements']]
prochain = max(ids + [699]) + 1 if max(ids) >= 700 else 700
par_texte = {}
for lot, xs in LOTS.items():
    sortie = []
    for x in xs:
        y = {'page': x['page'], 'compte': x['compte'], 'facon': x['facon'], 'facon_texte': facon_texte(x),
             'points': ['S067' if lot == 'W8' and ('module-03' in x['page'] or 'module-11' in x['page']) else 'S257'], 'ids': [],
             'changements': [], 'lot': lot}
        if x['facon'] == 'nouveau':
            y['depart'] = x['depart']
            y['etat'] = x['etat']
        for ch in x['changements']:
            t, rg = ch['texte'], ch['regles']
            if (t, rg) not in par_texte:
                par_texte[(t, rg)] = {'id': 'Z%03d' % prochain, 'point': y['points'][0], 'etiquette': t.split(' · ', 1)[0], 'texte': t,
                                'regles': rg, 'pages': 0, 'erreurs': []}
                prochain += 1
            par_texte[(t, rg)]['pages'] += 1
            y['ids'].append(par_texte[(t, rg)]['id'])
            y['changements'].append({'texte': t, 'regles': rg, 'erreurs': [], 'bande': '%s (%s)' % (t, rg)})
        sortie.append(y)
    plan['lots'][lot] = sortie
plan['changements'] += list(par_texte.values())
plan['titres_des_lots'].update(S.TITRES)
for lot in ('W7', 'W8'):
    if lot not in plan['ordre_des_lots']:
        plan['ordre_des_lots'].append(lot)
plan['nombre_de_pages'] = sum(len(xs) for xs in plan['lots'].values())
plan['pages_retirees'] = list(dict.fromkeys(list(plan.get('pages_retirees', [])) + S.PAGES_RETIREES))
plan['lignes_lisezmoi_pages_retirees'] = S.LIGNES_LISEZMOI
plan['nouveaux_ecrans'] += S.NOUVEAUX
plan['points']['S257'] = {
    'ligne': 'Stripe Connect (décision de l’éditeur du 19/12/2026, S257 ; S258) : integrations-et-paiement-en-ligne.md, « Le compte '
             'Stripe (décision » et les lignes qui la suivent ; lots W7 et W8',
    'changements': [c['id'] for c in par_texte.values() if c['point'] == 'S257'], 'sans_changement': ''}
plan['points']['S067'] = {
    'ligne': 'Régime micro et régime réel d’une entreprise individuelle (décision de l’éditeur du 19/12/2026, S067) : comptabilite.md, '
             '« Régime micro et régime réel d\'une entreprise individuelle » et les lignes « Régime micro, … » et « Régime réel, … » ; '
             'lot W8',
    'changements': [c['id'] for c in par_texte.values() if c['point'] == 'S067'], 'sans_changement': ''}
for num, q in Q.QUESTIONS.items():
    zs = [c['id'] for c in par_texte.values() if q['marque'] in c['texte']]
    if num == 'QM222':
        zs = [c['id'] for c in par_texte.values() if any(c['id'] in y['ids'] for y in plan['lots']['W8'] if y['facon'] == 'galerie')]
    plan['questions'][num] = {'titre': q['titre'], 'changements': zs, 'option_a': q['option_a'], 'autres_options': q['autres'],
                              'pages': q['pages']}
    if not zs and num not in ('QM214', 'QM221'):
        pb.append('%s : aucun changement du plan ne la porte' % num)
plan['pages_relues'] += Q.PAGES_RELUES
for pr in Q.PAGES_RELUES:
    if pr['page'] in TOUTES:
        pb.append('%s : relue sans changement, mais dans un lot' % pr['page'])
    if w7_ecran.lire(pr['page']) is None:
        pb.append('%s : page relue absente au commit 150ac2d5' % pr['page'])
plan['controles_w7'] = Q.CONTROLES_W7
plan['doutes_w7'] = Q.DOUTES_W7
plan['plan_w7'] = {
    'date': '19/12/2026',
    'base_des_lots': '150ac2d5 (les lots W7 et W8 se comparent à ce commit : --base 150ac2d5)',
    'lots': ['W7', 'W8'],
    'ordre_du_dessin': 'W7 puis W8 ; dans W8, la page à part E3.1 avant N3.12, et les écrans avant les galeries',
    'citations': 'chaque règle se cite par son fichier et le début de sa ligne (scripts/w7_citations.py), jamais par un numéro de ligne',
}

print('W7 : %d pages ; W8 : %d pages ; %d textes d’avant lus ; %d changements (%s à %s) ; %d pages retirées ; %d problèmes' % (
    len(LOTS['W7']), len(LOTS['W8']), n_avant, len(par_texte), min(c['id'] for c in par_texte.values()),
    max(c['id'] for c in par_texte.values()), len(S.PAGES_RETIREES), len(pb)))
for q in pb:
    print('  PROBLÈME', q)
if pb:
    sys.exit(1)
if '--essai' not in sys.argv:
    with open(SORTIE, 'w', encoding='utf-8') as f:
        json.dump(plan, f, ensure_ascii=False, indent=1)
        f.write('\n')
    print('écrit : ' + SORTIE)
