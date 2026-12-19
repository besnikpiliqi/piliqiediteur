"""Lecture du plan des abonnements comme la porte des lots la fait (etude-v/verif/porte-lot-v.py), sans rien lancer d'autre.

Usage :
  python3 -I essai-plan.py                      avant les lots : chaque page et chaque changement ont leurs champs ; chaque texte
                                                d'avant (paires « a » → « b », textes cités d'un « Retiré · ») est à l'écran de sa page
                                                de base au commit c88b3302 ; aucun guillemet emboîté
  python3 -I essai-plan.py apres <dossier>      après un lot, sur <dossier> (le dossier en-cours de la maquette dessinée) : pour chaque
                                                page du plan qui y est, texte d'avant parti et texte d'après présent, comme la porte ;
                                                c'est aussi la vérification des pages du site public (SP1, SP8), que la porte ne lit pas
  python3 -I essai-plan.py base <commit>        avant AB1 : chaque page du plan (et la page d'origine d'une page à part à créer) est, au
                                                <commit> donné à la porte par --base, celle du commit c88b3302, sauf les pages que la passe
                                                C change en place, dont chaque texte d'avant doit y être encore ; chaque nouvel écran y est
                                                encore absent
Sortie : l'écran ; 0 si tout passe, 1 sinon."""
import json
import os
import re
import sys

sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-abonnements/scripts')
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w/scripts')
import lire as L  # noqa: E402
import lire88  # noqa: E402

PLAN = json.load(open('/tmp/claude-0/s/776445562285/scratchpad/etude-abonnements/plan.json', encoding='utf-8'))
PAIRE = re.compile(r'«\s*([^«»]+?)\s*»\s*→\s*«\s*([^«»]+?)\s*»')
CHAMPS_PAGE = ['page', 'compte', 'facon', 'facon_texte', 'points', 'ids', 'changements', 'lot']


def ns(s):
    return re.sub(r'\s+', ' ', (s or '').replace('\u202f', ' ').replace('\u00a0', ' ')).strip()


def sep(s):
    return re.sub(r'\s+', ' ', ns(s).replace('·', ' ')).strip()


def present(a, e):
    return re.search(r'(?<!\w)' + re.escape(a) + r'(?!\w)', e) is not None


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


pb = []
if len(sys.argv) > 2 and sys.argv[1] == 'base':
    import subprocess
    MAQ = '/tmp/claude-0/s/776445562285/scratchpad/maquette'
    EN_PLACE_C = set(json.load(open('/tmp/claude-0/s/776445562285/scratchpad/etude-v/passe-c/passe-c-liste.json',
                                    encoding='utf-8'))['en_place'])

    def montre(commit, rel):
        r = subprocess.run(['git', '-C', MAQ, 'show', commit + ':maquette-et-cahier/en-cours/' + rel], capture_output=True)
        return r.stdout if r.returncode == 0 else None
    k = 0
    for xs in PLAN['lots'].values():
        for x in xs:
            rels = [x['page']]
            if x['facon'] == 'part-a-creer':
                rels.append(re.sub(r'^images-module-1d/images-module-(\d+)-', r'images-module-\1/', x['page']))
            for rel in rels:
                k += 1
                ici, avant = montre(sys.argv[2], rel), montre('c88b3302', rel)
                if x['facon'] in ('nouveau', 'part-a-creer') and rel == x['page']:
                    if ici is not None:
                        pb.append('%s : déjà là au commit %s' % (rel, sys.argv[2][:8]))
                elif ici != avant and rel in EN_PLACE_C and ici is not None:
                    # page de la passe C (« en_place ») : ses styles changent, ses textes d'avant restent
                    e_ici = sep(L.ecran(ici.decode('utf-8', 'replace')))
                    for ch in x['changements']:
                        for a, _ in PAIRE.findall(ch['texte']):
                            a = bord(ns(a))
                            if len(a) >= 8 and not present(sep(a), e_ici):
                                pb.append('%s : « %s » (avant) absent au commit %s' % (rel, a[:70], sys.argv[2][:8]))
                elif ici != avant:
                    pb.append('%s : différente au commit %s de celle du commit c88b3302' % (rel, sys.argv[2][:8]))
    print('base %s : %d pages lues, %d problèmes' % (sys.argv[2][:8], k, len(pb)))
    for p in pb:
        print('  PROBLÈME', p)
    sys.exit(1 if pb else 0)
apres = len(sys.argv) > 2 and sys.argv[1] == 'apres'
dossier = sys.argv[2].rstrip('/') + '/' if apres else None
n = 0
for lot, xs in PLAN['lots'].items():
    for x in xs:
        for c in CHAMPS_PAGE:
            if c not in x:
                pb.append('%s : champ %s absent' % (x.get('page'), c))
        if len(x['ids']) != len(x['changements']):
            pb.append('%s : ids et changements en nombre différent' % x['page'])
        if apres:
            f = dossier + x['page']
            if not os.path.exists(f):
                continue
            e = sep(L.ecran(open(f, encoding='utf-8').read()))
        else:
            if x['facon'] == 'nouveau':
                continue
            base = x['page']
            if x['facon'] == 'part-a-creer':
                base = re.sub(r'^images-module-1d/images-module-(\d+)-', r'images-module-\1/', x['page'])
            e = sep(lire88.ecran(base) or '')
            if not e:
                pb.append('%s : page de base illisible au commit c88b3302' % x['page'])
                continue
        for ch in x['changements']:
            for c in ('texte', 'regles', 'erreurs'):
                if c not in ch:
                    pb.append('%s : changement sans %s' % (x['page'], c))
            t = ch['texte']
            if emboites(t):
                pb.append('%s : guillemets emboîtés ou mal fermés : %s' % (x['page'], t[:80]))
            textes_retires = avant_fleches(t) if t.startswith('Retiré · ') else []
            for a in textes_retires:
                n += 1
                if len(a) >= 8 and present(sep(a), e) == apres:
                    pb.append('%s : texte retiré « %s » %s' % (x['page'], a[:70], 'encore à l’écran' if apres else 'absent avant le lot'))
            for a, b in PAIRE.findall(t):
                n += 1
                a, b = bord(ns(a)), bord(ns(b))
                if apres:
                    une_ligne = re.search(r'\bligne', t)
                    if len(a) >= 8 and a not in b and present(sep(a), e) and not une_ligne:
                        pb.append('%s : « %s » (avant) encore à l’écran' % (x['page'], a[:70]))
                    if len(b) >= 8 and sep(b) not in e:
                        pb.append('%s : « %s » (après) absent de l’écran' % (x['page'], b[:70]))
                elif len(a) >= 8 and not present(sep(a), e):
                    pb.append('%s : « %s » (avant) absent de la page de base' % (x['page'], a[:70]))
print('%s : %d pages, %d textes lus, %d problèmes' % ('après les lots' if apres else 'avant les lots',
                                                      sum(len(v) for v in PLAN['lots'].values()), n, len(pb)))
for p in pb:
    print('  PROBLÈME', p)
sys.exit(1 if pb else 0)
