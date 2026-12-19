"""Passe C : textes déjà au seuil AA dont la couleur change, en clair et en sombre, dans une mesure d'après (outils/apres.py),
rangés par sorte (élément, couleurs d'avant et d'après) : pour chacun, la page a-t-elle une alerte « contraste » de la même sorte
d'élément dans le même mode au commit de base (même déclaration sous le seuil ailleurs sur la page) ? Sert à dire quelles lignes
de bande ne diraient pas exactement l'écran. Compte aussi les pages de la passe dont aucun texte rendu ne change de couleur.

Usage : python3 -I outils/lignes_exactes.py <mesure-apres.json>
"""
import collections
import json
import sys

PC = '/tmp/claude-0/s/776445562285/scratchpad/etude-v/passe-c/'
base = json.load(open(PC + 'mesure/mesure-9d3c173b.json', encoding='utf-8'))['mesures']
m = json.load(open(sys.argv[1], encoding='utf-8'))['mesures']


def tete(el):
    return el.split(' < ')[0]


alertes = collections.defaultdict(set)
for rel, v in base.items():
    for var, l in v.items():
        if isinstance(l, list):
            for a in l:
                if 'ratio' in a:
                    alertes[(rel, var.split('-')[0])].add(tete(a['el']))
sortes = collections.defaultdict(lambda: {'meme': set(), 'seul': set(), 'n': 0})
sans_rendu = []
for rel, v in sorted(m.items()):
    if rel.endswith('/index.html'):
        continue
    vu = False
    for var, x in v.items():
        if not var.endswith(':diff'):
            continue
        for d in x.get('d', []):
            if d.get('desactive'):
                continue
            if (d['fg_av'], d['bg_av']) != (d['fg_ap'], d['bg_ap']):
                vu = True
            seuil = 3 if d.get('grand') else 4.5
            if d['r_av'] >= seuil and (d['fg_av'], d['bg_av']) != (d['fg_ap'], d['bg_ap']):
                mode = var.split('-')[0]
                k = (mode, tete(d['el']), d['fg_av'], d['bg_av'], d['r_av'], d['fg_ap'], d['r_ap'])
                s = sortes[k]
                s['n'] += 1
                (s['meme'] if tete(d['el']) in alertes[(rel, mode)] else s['seul']).add(rel)
    if not vu:
        sans_rendu.append(rel)
print('pages de la passe mesurées (hors galeries) : %d ; sans aucun texte rendu dont la couleur change : %d' % (
    sum(1 for r in m if not r.endswith('/index.html')), len(sans_rendu)))
for k, s in sorted(sortes.items(), key=lambda kv: (kv[0][0], -len(kv[1]['meme'] | kv[1]['seul']))):
    mode, el, fa, ba, ra, fp, rp = k
    print('%-6s %-28s %s sur %s %.2f → %s %.2f | %d textes | pages avec la même sorte sous le seuil : %d ; sans : %d %s' % (
        mode, el[:28], fa, ba, ra, fp, rp, s['n'], len(s['meme']), len(s['seul']), sorted(s['seul'])[:3]))
