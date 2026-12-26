"""Bilan de l'essai de la passe C : alertes de cap.js d'avant et d'après, page par page (passe-c/essai/images/{avant,apres}/).

Pour chaque page de l'essai : alertes « contraste » d'avant et d'après ; autres alertes de cap.js (texte coupé, défilement de
côté, élément hors de l'écran, page trop haute, console…) : elles doivent être les mêmes avant et après (la passe ne change que
des couleurs, la bande d'une ligne et, pour les fenêtres, leur place) ; une alerte nouvelle après la passe est signalée.
Une page à part se compare à son origine (avant/<origine>, apres/images-module-1d/<dossier>-<nom>).
Usage : python3 -I bilan_essai.py [dossier de l'essai, par défaut passe-c/essai]   (écrit <dossier>/bilan-essai.txt)
"""
import json
import os
import re
import sys

PC = '/tmp/claude-0/s/776445562285/scratchpad/etude-v/passe-c/'
E = (os.path.abspath(sys.argv[1]) + '/') if len(sys.argv) > 1 else PC + 'essai/'
sys.path.insert(0, PC)
import palette_c as C  # noqa: E402

L = C.liste()
ORIG = {x['page']: x['origine'] for x in L['a_part']}


def rapport(etat, rel):
    d, b = rel[:-5].split('/', 1)
    f = '%simages/%s/%s/rapport-%s.json' % (E, etat, d, b)
    if not os.path.exists(f):
        return None
    return json.load(open(f, encoding='utf-8')).get(b, [])


def sorte(ligne):
    m = re.match(r'\[(\w+) (\d+)\] ([^:]+?)(?: \?)? ?:', ligne)
    return (m.group(1), m.group(2), m.group(3).strip()) if m else ('', '', ligne)


def rel_pages(etat):
    out = []
    for dp, dn, fn in os.walk(E + 'pages/' + etat):
        for f in fn:
            if f.endswith('.html'):
                out.append(os.path.relpath(os.path.join(dp, f), E + 'pages/' + etat))
    return sorted(out)


BASE = json.load(open(PC + 'mesure/mesure-%s.json' % C.COMMIT_BASE, encoding='utf-8'))['mesures']
MA = PC + 'mesure/mesure-apres.json'
APRES = json.load(open(MA, encoding='utf-8'))['mesures'] if os.path.exists(MA) else {}


def alertes_mesure(m):
    return sum(1 for var, l in (m or {}).items() if isinstance(l, list) and ':' not in var for a in l if 'ratio' in a)


lignes, nouv, contr_apres, manque = [], 0, 0, []
apres = rel_pages('apres')
for rel in apres:
    o = ORIG.get(rel, rel)
    if rel.endswith('/index.html'):
        # galerie : vue du haut de la page seulement (trop haute pour cap.js) ; alertes de la mesure de toute la page
        na, nb = alertes_mesure(BASE.get(rel)), (alertes_mesure(APRES[rel]) if rel in APRES else None)
        contr_apres += nb or 0
        lignes.append('%s (galerie ; mesure de toute la page, 1 280 et 390 px, clair et sombre) : contraste %d → %s' % (
            rel, na, nb if nb is not None else 'pas encore mesurée'))
        continue
    ra, rp = rapport('avant', o), rapport('apres', rel)
    if ra is None or rp is None:
        manque.append(rel)
        continue
    ca = [l for l in ra if sorte(l)[2] == 'contraste']
    cp = [l for l in rp if sorte(l)[2] == 'contraste']
    aa = {(sorte(l)[0], sorte(l)[1], sorte(l)[2]) for l in ra if sorte(l)[2] != 'contraste'}
    ap = [l for l in rp if sorte(l)[2] != 'contraste']
    neuves = [l for l in ap if (sorte(l)[0], sorte(l)[1], sorte(l)[2]) not in aa]
    nouv += len(neuves)
    contr_apres += len(cp)
    lignes.append('%s%s : contraste %d → %d ; autres alertes %d → %d%s' % (
        rel, (' (page à part de %s)' % o) if o != rel else '', len(ca), len(cp), len(aa), len(ap),
        ' ; NOUVELLES : ' + ' | '.join(neuves) if neuves else ''))
    for l in ca:
        lignes.append('    avant  ' + l[:220])
    for l in cp:
        lignes.append('    APRÈS  ' + l[:220])
tete = ['essai de la passe C : %d pages ; alertes « contraste » après la passe : %d ; alertes nouvelles d’une autre sorte : %d ; '
        'pages sans rapport de capture : %d %s' % (len(apres), contr_apres, nouv, len(manque), manque[:5])]
print('\n'.join(tete + lignes))
with open(E + 'bilan-essai.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(tete + lignes) + '\n')
