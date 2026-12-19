"""Simule la porte des lots (etude-v/verif/porte-lot-v.py, contrôle des textes) sur l'écran « après » de chaque page du plan :
l'écran d'aujourd'hui (lu comme la porte), chaque paire « a » → « b » appliquée dans l'ordre, chaque « Ajout » mis au bout, chaque
« Retiré » ôté ; puis les règles de la porte : texte d'avant (8 caractères ou plus) parti, texte d'après présent, texte retiré parti.
Écrit o-simulation-porte.txt. Aucune page de la maquette n'est lue en écriture."""
import html as H
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cibles as C  # noqa: E402

ICI = C.ICI
P = json.load(open(ICI + 'plan.json', encoding='utf-8'))
PAIRE = re.compile(r'«\s*([^«»]+?)\s*»\s*→\s*«\s*([^«»]+?)\s*»')
LIGNE_VISEE = re.compile(r'\bligne\b')
LISTE = re.compile(r'[;·]')
BALISAGE = re.compile(r'<|class=|\w--\w')      # paire de balisage : la porte la lit dans le code de la page, pas dans le texte de l'écran


def ns(s):
    return re.sub(r'\s+', ' ', (s or '').replace(' ', ' ').replace(' ', ' ')).strip()


def sep(s):
    return re.sub(r'\s+', ' ', (s or '').replace('·', ' ')).strip()


def ecran(rel):
    t = open(C.EC + rel, encoding='utf-8', errors='replace').read()
    t = re.sub(r'<aside\b[^>]*\bclass="annotation[^"]*"[^>]*>.*?</aside>', ' ', t, flags=re.S)
    t = re.sub(r'<(script|style|svg|title)\b.*?</\1>', ' ', t, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    return ns(H.unescape(t))


def present(a, e):
    return re.search(r'(?<!\w)' + re.escape(a) + r'(?!\w)', e) is not None


def compte(a, e):
    return len(re.findall(r'(?<!\w)' + re.escape(a) + r'(?!\w)', e))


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


def avant_fleches(texte):
    out = []
    corps = texte.split(' · ', 1)[1] if ' · ' in texte else texte
    morceaux = corps.split('→')
    for k, m in enumerate(morceaux[:-1]):
        seg = re.split(r' ; ', m)[-1] if k else m
        seg = seg.split('»', 1)[1] if k and seg.count('»') > seg.count('«') else seg
        out += [ns(y) for y in re.findall(r'«\s*([^«»]+?)\s*»', seg)]
    return out


def bornes(a):
    return re.compile(r'(?<!\w)' + re.escape(a) + r'(?!\w)')


pb, appl, nb_pages, nbal = [], [], 0, 0
for lt in P['ordre_des_lots']:
    for x in P['lots'][lt]:
        nb_pages += 1
        pg, src = x['page'], x['source']
        lu = pg if os.path.exists(C.EC + pg) else src
        base = sep(ecran(lu))
        e = base
        for ch in x['changements']:
            t = ch['texte']
            if t.startswith('Retiré · '):
                for a in avant_fleches(t):
                    a_s = sep(a)
                    if not present(a_s, e):
                        appl.append('%s : « %s » (à retirer) absent au moment du changement' % (pg, a[:80]))
                    e = bornes(a_s).sub(' ', e)
                e = sep(e)
                continue
            if t.startswith('Ajout · '):
                e = e + ' ' + ' '.join(sep(y) for y in re.findall(r'«\s*([^«»]+?)\s*»', t))
                continue
            for a, b in PAIRE.findall(t):
                if BALISAGE.search(a) or BALISAGE.search(b):
                    nbal += 1
                    continue
                a_s, b_s = sep(ns(a)), sep(ns(b))
                if not present(a_s, e):
                    appl.append('%s : « %s » (texte d’avant) absent au moment du changement %s' % (pg, a[:80], t[:12]))
                e = bornes(a_s).sub(lambda m: b_s, e)
        # règles de la porte, sur l'écran simulé
        for ch in x['changements']:
            t = ch['texte']
            if t.startswith('Retiré · '):
                for a in avant_fleches(t):
                    if len(a) >= 8 and present(sep(a), e):
                        pb.append('%s : « %s » (texte retiré) encore à l’écran' % (pg, a[:80]))
            for a, b in PAIRE.findall(t):
                if BALISAGE.search(a) or BALISAGE.search(b):
                    continue
                a, b = ns(a), ns(b)
                a_s, b_s = sep(a), sep(b)
                if len(a) >= 8 and a not in b and present(a_s, e):
                    une_ligne = LIGNE_VISEE.search(t) and compte(a_s, e) < compte(a_s, base)
                    if not une_ligne:
                        pb.append('%s : « %s » (texte d’avant) encore à l’écran' % (pg, a[:80]))
                if len(b) >= 8 and b_s not in e and not (LISTE.search(b) and en_ordre(jetons(b), e)):
                    pb.append('%s : « %s » (texte d’après) absent de l’écran' % (pg, b[:80]))
with open(ICI + 'o-simulation-porte.txt', 'w', encoding='utf-8') as f:
    f.write('Simulation de la porte des lots sur les écrans « après » : %d pages, %d problèmes, %d textes d’avant absents au moment de leur changement '
            '(%d paires de balisage laissées à la porte, qui les lit dans le code de la page)\n' % (nb_pages, len(pb), len(appl), nbal))
    for y in pb + appl:
        f.write('  ' + y + '\n')
print(nb_pages, 'pages ;', len(pb), 'problèmes ;', len(appl), 'avant absents')
for y in (pb + appl)[:40]:
    print(' ', y)
