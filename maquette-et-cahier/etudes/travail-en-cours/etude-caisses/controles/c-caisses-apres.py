"""Contrôle « caisses » sur les écrans « après » du plan à part des caisses (copie de lecture de c-caisses.py, rien d'autre ne change).

Usage : python3 -I c-caisses-apres.py --sortie resultats/apres/caisses.json

Chaque page suivie garde le texte de son écran d'aujourd'hui (vue « main » de commun.py), sauf les pages du plan (plan.json) :
leur texte est celui de la page (ou, pour une page à créer, de sa source), auquel s'appliquent dans l'ordre des lots, comme dans
scripts/simuler_porte.py, chaque paire « a » → « b » (une espace de « a » y est facultative, la vue collant parfois un libellé à
sa valeur), chaque « Ajout » (mis au bout) et chaque « Retiré » (ôté) ; une « Copie · refaite depuis » prend l'écran « après » de sa
source ; une page à part créée dans images-module-1d/ remplace sa page d'origine, qui quitte le jeu (pages-suivies.json, « page à part »). Puis les huit
règles de c-caisses.py tournent telles quelles sur ces textes. Aucune page de la maquette n'est écrite.
Règle : nouveau-piliqi.md l. 35 (zéro erreur).
"""
import importlib.util
import json
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import commun as c  # noqa: E402

ETUDE = os.path.dirname(ICI) + '/'
P = json.load(open(ETUDE + 'plan.json', encoding='utf-8'))
PAIRE = re.compile(r'«\s*([^«»]+?)\s*»\s*→\s*«\s*([^«»]+?)\s*»')
ABSENTS = []
BALISAGE = re.compile(r'<|class=|\w--\w')
# pages dont le plan choisit une autre période que « Toutes les dates » (option légère, 19/12/2026) : leurs tuiles suivent la période
# (ecrans.md l. 106) ; la règle « compteur » de c-caisses.py, qui lit une tuile comme le compte de toute l'histoire, ne s'y applique pas
PERIODE_CHOISIE = {x['page'] for lt in P['ordre_des_lots'] for x in P['lots'][lt]
                   if any(ch['texte'].startswith('Changé · filtre « Période »') for ch in x['changements'])}


def ns(s):
    return re.sub(r'\s+', ' ', (s or '').replace('\u202f', ' ').replace('\u00a0', ' ')).strip()


def sep(s):
    return re.sub(r'\s+', ' ', (s or '').replace('·', ' ')).strip()


def bornes(a):
    """Le texte a dans la vue « main », où un libellé et sa valeur se suivent parfois sans espace (« absolu406 756,03 € ») :
    chaque espace de a y est facultative ; bornes : pas de lettre collée à une lettre (sauf devant une majuscule, la valeur collée à son
    libellé : « NuméroER-MTR-… »), pas de chiffre collé à un chiffre ni à une virgule décimale."""
    corps = ' ?'.join(re.escape(x) for x in a.split(' '))
    g = '' if a[:1].isupper() else (r'(?<![^\W\d_])' if a[:1].isalpha() else (r'(?<!\d)(?<!\d,)' if a[:1].isdigit() else ''))
    d = r'(?![^\W\d_])' if a[-1:].isalpha() else (r'(?!\d|,\d)' if a[-1:].isdigit() else '')
    return re.compile(g + corps + d)


def present(a, e):
    return bornes(a).search(e) is not None


def avant_fleches(texte):
    out = []
    corps = texte.split(' · ', 1)[1] if ' · ' in texte else texte
    morceaux = corps.split('→')
    for k, m in enumerate(morceaux[:-1]):
        seg = re.split(r' ; ', m)[-1] if k else m
        seg = seg.split('»', 1)[1] if k and seg.count('»') > seg.count('«') else seg
        out += [ns(y) for y in re.findall(r'«\s*([^«»]+?)\s*»', seg)]
    return out


def appliquer(base, x):
    e = base
    for ch in x['changements']:
        t = ch['texte']
        if t.startswith('Retiré · '):
            for a in avant_fleches(t):
                a_s = sep(a)
                if not present(a_s, e):
                    ABSENTS.append('%s : « %s » (à retirer)' % (x['page'], a[:80]))
                e = bornes(a_s).sub(' ', e)
            e = sep(e)
            continue
        if t.startswith('Ajout · '):
            e = e + ' ' + ' '.join(sep(y) for y in re.findall(r'«\s*([^«»]+?)\s*»', t))
            continue
        for a, b in PAIRE.findall(t):
            if BALISAGE.search(a) or BALISAGE.search(b):
                continue            # paire de balisage (tuile qui ne se marque plus choisie) : le code de la page, pas la vue « main »
            a_s, b_s = sep(ns(a)), sep(ns(b))
            if not present(a_s, e):
                ABSENTS.append('%s : « %s » (texte d’avant)' % (x['page'], a[:80]))
            e = bornes(a_s).sub(lambda m: b_s, e)
    return e


_charger = c.charger


def charger_apres():
    commit, suivies, V, reg = _charger()
    plan = [x for lt in P['ordre_des_lots'] for x in P['lots'][lt]]
    lus = {x['page']: (x['page'] if os.path.exists(c.EC + x['page']) else x['source']) for x in plan}
    manquent = sorted(set(lus.values()) - set(V))
    if manquent:
        V.update(c.vues(commit, manquent, quiet=True))
    V2 = dict(V)
    copies = []
    for x in plan:
        m = re.match(r'Copie · refaite depuis (\S+)', x['changements'][0]['texte']) if x['changements'] else None
        if m:
            copies.append((x, m.group(1)))
            continue
        lu = lus[x['page']]
        base = sep(ns(V[lu].get('main', '')))
        V2[x['page']] = dict(V[lu], main=appliquer(base, x))
        suivies.setdefault(x['page'], {'page': x['page']})
    for x, src in copies:   # une copie est refaite depuis sa source : elle prend l'écran « après » de la source
        V2[x['page']] = dict(V2[x['page']] if x['page'] in V2 else V[src], main=V2[src]['main'])
        suivies.setdefault(x['page'], {'page': x['page']})
    # une page à part que le plan crée (images-module-1d/) remplace sa page d'origine, qui ne se contrôle plus que par elle (pages-suivies.json,
    # raison « page à part ») : l'origine quitte le jeu
    for x in plan:
        if x.get('facon') == 'part' and x['page'] != x['source'] and x['page'].startswith('images-module-1d/'):
            V2.pop(x['source'], None)
            suivies.pop(x['source'], None)
    if '--montrer' in sys.argv:
        pg = sys.argv[sys.argv.index('--montrer') + 1]
        open(os.path.join(ICI, 'resultats', 'apres', 'montrer.txt'), 'w', encoding='utf-8').write(V2[pg]['main'])
    return commit, suivies, V2, reg


c.charger = charger_apres
spec = importlib.util.spec_from_file_location('c_caisses', os.path.join(ICI, 'c-caisses.py'))
cc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cc)
cc.main()
sortie = next((sys.argv[i + 1] for i, a in enumerate(sys.argv) if a == '--sortie' and i + 1 < len(sys.argv)), None)
if sortie:
    res = json.load(open(sortie, encoding='utf-8'))
    # règle 1 (compteur d'une tuile) et règle 2 (grand total d'une liste « Toutes les dates ») : elles lisent la liste comme toute l'histoire
    tuiles = [e for e in res['erreurs'] if e['page'] in PERIODE_CHOISIE and (
        (e.get('regle') == 'compteur' and re.match(r'(Clôtures \d+|Ventes )', e.get('ecran', ''))) or e.get('regle') == 'grand-total')]
    res['erreurs'] = [e for e in res['erreurs'] if e not in tuiles]
    res['nombre'] = len(res['erreurs'])
    res['ecartees_periode'] = tuiles
    res['notes'] = res.get('notes', []) + ['écrans « après » : %d pages du plan ; %d textes d’avant absents de la vue « main » au moment de leur changement' % (
        sum(len(P['lots'][lt]) for lt in P['ordre_des_lots']), len(ABSENTS)),
        '%d erreurs écartées (règle 1 « compteur » d’une tuile, règle 2 « grand-total ») : la page choisit une autre période que « Toutes les dates », '
        'ses tuiles et son total suivent la période (ecrans.md l. 106) ; dans « ecartees_periode »' % len(tuiles)] + ABSENTS[:50]
    json.dump(res, open(sortie, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('caisses (après) :', res['nombre'], 'erreurs ;', len(ABSENTS), 'textes d’avant absents de la vue « main » ;', len(tuiles), 'tuiles écartées (période choisie)')
