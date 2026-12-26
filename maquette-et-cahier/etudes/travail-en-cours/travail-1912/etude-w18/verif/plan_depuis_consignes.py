"""plan_depuis_consignes.py [--base travail|HEAD|<rév>] [--consignes chemin] [--sortie dossier]

Lit etude-w18/consignes-w18.md, lot par lot (## Lot W18x), section par section (### W18x-n), et écrit plan.json :
pour chaque lot, chaque page, sa façon, ses changements vérifiables qui s'y appliquent dans la base, et les lignes
de bande à ajouter, dans l'ordre des sections. Chaque ligne d'une section doit être lue : sinon « texte non lu ».

Contrôles (« problème ») :
  - une page d'un lot n'existe pas dans la base (sauf page nouvelle, qui ne doit pas y être) ; sa façon n'est pas celle du test
    (etude-w18/outils-etude/facon.py) ; une copie sans sa source dans le même lot et les mêmes sections ;
  - une page dans deux lots ; une page changée ou nouvelle dans le dossier de travail (git status) dans un lot ;
  - un changement qui ne s'applique à aucune page ; une page corrigée à sa place sans aucun changement vérifiable
    (hors bande seule) ; une page nouvelle sans ligne de bande, ou dont la première ligne n'a pas sa marque.
Base : « travail » lit le dossier de travail ; « HEAD » (ou une révision) lit `git show <rév>:<chemin>`.
Lecture seule hors de etude-w18. Python : python3 -I.
"""
import argparse
import hashlib
import html
import json
import os
import re
import subprocess
import sys

W18 = '/tmp/claude-0/s/776445562285/scratchpad/etude-w18/'
DEPOT = '/tmp/claude-0/s/776445562285/scratchpad/maquette'
EC_REL = 'maquette-et-cahier/en-cours/'
EC = DEPOT + '/' + EC_REL
sys.path.insert(0, W18 + 'outils-etude')
import facon as F  # noqa: E402

BANDE_RE = re.compile(r'<aside\b[^>]*class="annotation[^"]*"[^>]*>.*?</aside>', re.S)


def lire_base(rel, base):
    if base == 'travail':
        p = EC + rel
        if not os.path.exists(p):
            return None
        return open(p, encoding='utf-8').read()
    r = subprocess.run(['git', '-C', DEPOT, 'show', '%s:%s%s' % (base, EC_REL, rel)], capture_output=True)
    if r.returncode != 0:
        return None
    return r.stdout.decode('utf-8')


def hors_bande(t):
    return BANDE_RE.sub(' ', t)


def visible(t):
    t = hors_bande(t)
    t = re.sub(r'<head\b.*?</head>', ' ', t, flags=re.S)
    t = re.sub(r'<(script|style|svg|template|title)\b.*?</\1>', ' ', t, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    return norm(html.unescape(t))


def norm(s):
    s = s.replace('\u00a0', ' ').replace('\u202f', ' ').replace("'", '’')
    return re.sub(r'\s+', ' ', s).strip()


def bande_li(t):
    m = BANDE_RE.search(t)
    if not m:
        return None
    return re.findall(r'<li\b.*?</li>', m.group(0), re.S)


LOT_RE = re.compile(r'^## Lot (W18[a-h]) · ')
SEC_RE = re.compile(r'^### (W18[a-h]-\d+) · ')
PAGE_RE = re.compile(r'^  - `([^`]+)` \((.+)\)$')
FAC_RE = re.compile(r'^(claude|cabinet|part|copie de `([^`]+)`)((?:, (?:bande seule|images gardées))*)$')


def parse_changement(x):
    """Rend (type, données) ou None si la ligne ne se lit pas."""
    m = re.match(r'^HTML : `([^`]+)` → `([^`]+)`$', x)
    if m:
        return ('html', m.group(1), m.group(2))
    m = re.match(r'^HTML retiré : `([^`]+)`$', x)
    if m:
        return ('html_retire', m.group(1))
    m = re.match(r'^HTML ajout : `([^`]+)`$', x)
    if m:
        return ('html_ajout', m.group(1))
    m = re.match(r'^Retiré : « (.+) »$', x)
    if m:
        return ('retire', [norm(y) for y in m.group(1).split(' » ; « ')])
    m = re.match(r'^Ajout : « (.+) »$', x)
    if m:
        return ('ajout', norm(m.group(1)))
    m = re.match(r'^« (.+?) » → « (.+) »$', x)
    if m:
        return ('texte', norm(m.group(1)), norm(m.group(2)))
    if x.startswith('Consigne : '):
        return ('consigne', x[len('Consigne : '):])
    return None


def lire_consignes(chemin):
    lignes = open(chemin, encoding='utf-8').read().split('\n')
    lots = {}
    non_lus = []
    lot = sec = None
    mode = None
    for n, l in enumerate(lignes, 1):
        m = LOT_RE.match(l)
        if m:
            lot = {'nom': m.group(1), 'sections': []}
            lots[m.group(1)] = lot
            sec = None
            mode = 'intro'
            continue
        if l.startswith('## ') or l.startswith('# '):
            lot = sec = None
            mode = None
            continue
        if lot is None:
            continue
        if l.strip() == '---':
            lot = sec = None
            mode = None
            continue
        m = SEC_RE.match(l)
        if m:
            if not m.group(1).startswith(lot['nom'] + '-'):
                non_lus.append((n, 'section hors de son lot : ' + l))
            sec = {'nom': m.group(1), 'pages': [], 'changements': [], 'bande': [], 'nouvelle': None, 'galerie': None}
            lot['sections'].append(sec)
            mode = None
            continue
        if not l.strip():
            continue
        if sec is None:
            if mode == 'intro' and not l.startswith('- ') and not l.startswith('  '):
                continue
            if l.startswith('- Captures') or (mode == 'captures' and l.startswith('  - ')):
                mode = 'captures'
                continue
            non_lus.append((n, l))
            continue
        if l.startswith('- Pages :'):
            mode = 'pages'
            continue
        if l.startswith('- Écran'):
            mode = 'ecran'
            continue
        if l.startswith('- Bande'):
            mode = 'bande'
            continue
        if l.startswith('- Captures'):
            mode = 'captures'
            continue
        m = re.match(r'^- Page nouvelle : `([^`]+)`$', l)
        if m:
            sec['nouvelle'] = {'page': m.group(1)}
            mode = None
            continue
        m = re.match(r'^- Façon : (nouveau|ajout-a-part)$', l)
        if m and sec['nouvelle'] is not None:
            sec['nouvelle']['facon'] = m.group(1)
            continue
        m = re.match(r'^- Départ : `([^`]+)`$', l)
        if m and sec['nouvelle'] is not None:
            sec['nouvelle']['depart'] = m.group(1)
            continue
        m = re.match(r'^- Titre : « (.+) »$', l)
        if m and sec['nouvelle'] is not None:
            sec['nouvelle']['titre'] = m.group(1)
            continue
        m = re.match(r'^- Compte : (.+)$', l)
        if m and sec['nouvelle'] is not None:
            sec['nouvelle']['compte'] = m.group(1)
            continue
        m = re.match(r'^- Galerie : `([^`]+)`$', l)
        if m:
            sec['galerie'] = m.group(1)
            mode = None
            continue
        if mode == 'pages':
            m = PAGE_RE.match(l)
            if m:
                f = FAC_RE.match(m.group(2))
                if f:
                    mods = [y for y in f.group(3).split(', ') if y]
                    sec['pages'].append({'page': m.group(1), 'facon': 'copie' if f.group(2) else f.group(1),
                                         'source': f.group(2), 'mods': mods, 'ligne': n})
                    continue
        if mode == 'ecran' and l.startswith('  - '):
            c = parse_changement(l[4:])
            if c is not None:
                sec['changements'].append({'c': c, 'ligne': n})
                continue
        if mode == 'bande':
            m = re.match(r'^  (\d+)\. `(<li>.*</li>)`$', l)
            if m and int(m.group(1)) == len(sec['bande']) + 1:
                sec['bande'].append(m.group(2))
                continue
        if mode == 'captures' and l.startswith('  - '):
            continue
        non_lus.append((n, l))
    return lots, non_lus


def s_applique(c, t):
    """Le changement c vise-t-il cette page (texte de la base t) ?"""
    k = c[0]
    if k == 'html':
        return c[1] in hors_bande(t)
    if k == 'html_retire':
        return c[1] in hors_bande(t)
    if k == 'html_ajout':
        return True
    if k == 'retire':
        v = visible(t)
        return any(x in v for x in c[1])
    if k == 'ajout':
        return True
    if k == 'texte':
        return c[1] in visible(t)
    return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--base', default='travail')
    ap.add_argument('--consignes', default=W18 + 'consignes-w18.md')
    ap.add_argument('--sortie', default=W18)
    a = ap.parse_args()
    brut = open(a.consignes, 'rb').read()
    lots, non_lus = lire_consignes(a.consignes)
    problemes = []
    # Fichiers en cours de changement dans le dossier de travail (W16 a fait son commit, 4f7702cb) :
    # une page d'un lot qui y est se dessine ailleurs en ce moment.
    w15 = set()
    st = subprocess.run(['git', '-C', DEPOT, 'status', '--short', '--untracked-files=all', '--', EC_REL], capture_output=True)
    for l in st.stdout.decode('utf-8').splitlines():
        l = l[3:].strip().strip('"')
        if l.startswith(EC_REL):
            w15.add(l[len(EC_REL):])
    plan = {'consignes': os.path.abspath(a.consignes), 'sha256': hashlib.sha256(brut).hexdigest(), 'base': a.base, 'lots': {}}
    deja = {}
    base_cache = {}

    def base(rel):
        if rel not in base_cache:
            base_cache[rel] = lire_base(rel, a.base)
        return base_cache[rel]

    for nom, lot in lots.items():
        pages = {}
        for sec in lot['sections']:
            cibles = []
            if sec['nouvelle'] is not None:
                nv = sec['nouvelle']
                for k in ('facon', 'depart', 'titre', 'compte'):
                    if k not in nv:
                        problemes.append('%s : page nouvelle %s sans « %s »' % (sec['nom'], nv['page'], k))
                if base(nv['page']) is not None:
                    problemes.append('%s : la page nouvelle %s existe déjà dans la base' % (sec['nom'], nv['page']))
                if nv.get('depart') and base(nv['depart']) is None:
                    problemes.append('%s : départ absent de la base : %s' % (sec['nom'], nv.get('depart')))
                if nv.get('facon') == 'ajout-a-part' and not nv['page'].startswith('images-module-1d/'):
                    problemes.append('%s : page à part hors de images-module-1d : %s' % (sec['nom'], nv['page']))
                if nv['page'].split('/')[-1].startswith('depart-'):
                    problemes.append('%s : page nouvelle nommée depart-' % sec['nom'])
                if not sec['bande']:
                    problemes.append('%s : page nouvelle sans ligne de bande' % sec['nom'])
                else:
                    marque = 'marque--nouveau' if nv.get('facon') == 'nouveau' else 'marque--ajout'
                    if not sec['bande'][0].startswith('<li><b class="marque %s">' % marque):
                        problemes.append('%s : la première ligne de bande n’a pas sa marque (%s)' % (sec['nom'], marque))
                    if nv.get('facon') == 'ajout-a-part' and not sec['bande'][-1].startswith('<li><b>Repris</b>'):
                        problemes.append('%s : la ligne « Repris » n’est pas la dernière' % sec['nom'])
                cibles.append((nv['page'], {'facon': nv.get('facon'), 'depart': nv.get('depart'), 'titre': nv.get('titre'),
                                            'compte': nv.get('compte'), 'mods': [], 'texte_base_de': nv.get('depart')}))
            if sec['galerie'] is not None:
                g = sec['galerie']
                if not g.endswith('/index.html'):
                    problemes.append('%s : galerie qui n’est pas un index.html : %s' % (sec['nom'], g))
                if base(g) is None:
                    problemes.append('%s : galerie absente de la base : %s' % (sec['nom'], g))
                if sec['bande']:
                    problemes.append('%s : une galerie ne reçoit pas de bande' % sec['nom'])
                cibles.append((g, {'facon': 'galerie', 'mods': [], 'texte_base_de': g}))
            for p in sec['pages']:
                rel = p['page']
                if base(rel) is None:
                    problemes.append('%s : page absente de la base : %s' % (sec['nom'], rel))
                    continue
                cible, fac = F.facon(rel)
                attendu = fac
                if fac.startswith('copie de '):
                    if p['facon'] != 'copie' or p['source'] != fac[len('copie de '):]:
                        problemes.append('%s : %s est %s, les consignes disent %s' % (sec['nom'], rel, fac, p['facon']))
                elif p['facon'] != attendu or cible != rel:
                    problemes.append('%s : %s est « %s » (cible %s), les consignes disent « %s »' % (sec['nom'], rel, attendu, cible, p['facon']))
                cibles.append((rel, {'facon': p['facon'], 'source': p['source'], 'mods': p['mods'], 'texte_base_de': rel}))
            if not cibles:
                problemes.append('%s : section sans page' % sec['nom'])
            # applicabilité des changements
            for ch in sec['changements']:
                c = ch['c']
                if c[0] == 'consigne':
                    continue
                ou = []
                for rel, info in cibles:
                    t = base(info['texte_base_de'])
                    if t is not None and (s_applique(c, t) or (info['facon'] in ('nouveau', 'ajout-a-part') and c[0] in ('ajout', 'html_ajout'))):
                        ou.append(rel)
                if not ou:
                    problemes.append('%s, ligne %d : changement qui ne vise aucune page de la base : %s' % (sec['nom'], ch['ligne'], str(c)[:160]))
                ch['ou'] = ou
            for rel, info in cibles:
                d = pages.setdefault(rel, dict(info, sections=[], verifs=[], bande=[]))
                if d['facon'] != info['facon']:
                    problemes.append('%s : %s a deux façons dans le lot' % (sec['nom'], rel))
                for m in info.get('mods', []):
                    if m not in d['mods']:
                        d['mods'].append(m)
                d['sections'].append(sec['nom'])
                for ch in sec['changements']:
                    if ch['c'][0] != 'consigne' and rel in ch.get('ou', []):
                        d['verifs'].append(list(ch['c']) + [sec['nom']])
                d['bande'] += sec['bande']
        # contrôles par page
        for rel, d in pages.items():
            if rel in deja:
                problemes.append('%s est dans deux lots : %s et %s' % (rel, deja[rel], nom))
            deja[rel] = nom
            if rel in w15:
                problemes.append('%s : page changée ou créée dans le dossier de travail (git status) : %s' % (nom, rel))
            bs = 'bande seule' in d['mods']
            if d['facon'] in ('claude', 'cabinet', 'part') and not bs and not d['verifs']:
                problemes.append('%s : %s se corrige à sa place sans aucun changement vérifiable' % (nom, rel))
            if bs and d['verifs']:
                problemes.append('%s : %s est en bande seule mais porte des changements à l’écran' % (nom, rel))
            if d['facon'] in ('claude', 'cabinet', 'part', 'copie') and not d['bande']:
                problemes.append('%s : %s sans ligne de bande' % (nom, rel))
            if d['facon'] == 'copie':
                src = d.get('source')
                if src not in pages:
                    problemes.append('%s : la copie %s sans sa source %s dans le lot' % (nom, rel, src))
                elif pages[src]['sections'] != d['sections']:
                    problemes.append('%s : la copie %s n’est pas dans les mêmes sections que sa source' % (nom, rel))
                elif pages[src]['mods'] != d['mods']:
                    problemes.append('%s : la copie %s n’a pas les mêmes marques que sa source' % (nom, rel))
            if d['facon'] in ('claude', 'cabinet', 'part', 'copie'):
                b = bande_li(base(rel))
                if b is None:
                    problemes.append('%s : %s n’a pas de bande dans la base' % (nom, rel))
                d['bande_base'] = len(b or [])
        plan['lots'][nom] = {'pages': pages, 'sections': [s['nom'] for s in lot['sections']]}
    # galeries et pages partagées entre lots : déjà vu par « deja »
    out = []
    for nom, l in plan['lots'].items():
        out.append('%s : %d pages (%s)' % (nom, len(l['pages']), ', '.join('%s %d' % (f, sum(1 for d in l['pages'].values() if d['facon'] == f))
                                                                       for f in ('claude', 'cabinet', 'part', 'copie', 'nouveau', 'ajout-a-part', 'galerie'))))
    for n, l in non_lus:
        out.append('texte non lu, ligne %d : %s' % (n, l[:200]))
    for p in problemes:
        out.append('problème : ' + p)
    out.append('%d problème(s), %d texte(s) non lu(s) ; base %s ; sha256 %s' % (len(problemes), len(non_lus), a.base, plan['sha256'][:16]))
    os.makedirs(a.sortie, exist_ok=True)
    json.dump(plan, open(os.path.join(a.sortie, 'plan.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    open(os.path.join(a.sortie, 'o-plan.txt'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
    print('\n'.join(out))
    return 1 if (problemes or non_lus) else 0


if __name__ == '__main__':
    sys.exit(main())
