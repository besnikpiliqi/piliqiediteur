"""Balayage de toute la maquette, indépendant du relevé : pages où W29 change quelque chose et qu'aucun lot ne prend.

Pour chaque page HTML de la maquette (hors copies depart-*), lue dans son propre HTML :
- menu : la page a un menu avec le groupe « Ventes » sans « Caisse » en tête, et le compte qui regarde (bouton « Menu du
  compte ») est « Propriétaire · <société> » d'une entreprise ;
- case : « moi-même ici » est dans le HTML (texte, bande ou attribut).
Chaque page trouvée se range : entrée d'un lot de la vague A (avec menu_cible pour le menu), variante figée d'un lot A,
page retirée (par W29 ou par W28), page de l'API refusée (Q2), ligne B ou C de recouvrements.tsv dont les lots comptent W29, autre ligne B ou C (sans W29), ou nulle part.
Sortie : vague-a-outils/o-balayage-independant.txt. Lancer : python3 -I -B balayage_independant.py
"""
import csv
import html
import json
import os
import re

R = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
W = R + 'etude-w20/'
V = W + 'travail/ecrans-vagues/'
ICI = os.path.dirname(os.path.abspath(__file__)) + '/'
LOTS = ['W29' + x for x in 'abcdefghij'] + ['W27i']
NAV = re.compile(r'<nav\b[^>]*(?:class="side|id="side"|aria-label="Menu principal")[^>]*>(.*?)</nav>', re.S)
WHO = re.compile(r'class="who"[^>]*>.*?<small>(.*?)</small>', re.S)
TITRE_AV = re.compile(r'class="av[^"]*"[^>]*title="([^"]*)"')
CASE = 'moi-même ici'


def n(s):
    s = (s or '').replace('\u2019', "'").replace('\u00a0', ' ').replace('\u202f', ' ').replace('\u2009', ' ')
    return re.sub(r'\s+', ' ', s).strip()


def tx(x):
    return n(html.unescape(re.sub(r'<[^>]+>', ' ', x)))


def menus(s):
    out = []
    for corps in NAV.findall(s):
        m = [('#' + tx(b)) if b else tx(a) for a, b in re.findall(r'class="nl"[^>]*>(.*?)</span>|class="ng"[^>]*>(.*?)</div>', corps, re.S)]
        out.append([x for x in m if not x.startswith('Règles fiscales')])
    return out


def caisse_en_tete(m):
    return '#Ventes' not in m or (m.index('#Ventes') + 1 < len(m) and m[m.index('#Ventes') + 1] == 'Caisse')


def role(s):
    m = WHO.search(s)
    if m:
        return tx(m.group(1))
    m = TITRE_AV.search(s)
    if m:
        p = n(html.unescape(m.group(1))).split(' · ', 1)
        return p[1] if len(p) > 1 else ''
    return ''


lots = {l: json.load(open(W + 'lots/%s.json' % l, encoding='utf-8')) for l in LOTS}
entrees = {e['chemin']: (l, e) for l, d in lots.items() for e in d['pages_a_corriger']}
figees = {fg: l for l, d in lots.items() for e in d['pages_a_corriger'] for fg in e.get('figees', [])}
retires = {r['chemin'] for d in lots.values() for r in d.get('pages_a_retirer', [])}
renvoyees = {e['chemin'] for e in lots['W27i'].get('renvoyees_a_la_vague_c', [])}
retires_w28 = set()
for f in sorted(os.listdir(W + 'lots')):
    if re.fullmatch(r'W28[a-z]*\.json', f):
        retires_w28 |= {r['chemin'] for r in json.load(open(W + 'lots/' + f, encoding='utf-8')).get('pages_a_retirer', [])}
API_REFUSEE = re.compile(r'N22\.2-api-et-webhooks')
lignes_bc = {}
for r in csv.DictReader(open(V + 'recouvrements.tsv', encoding='utf-8'), delimiter='\t'):
    if r['vague'] in ('B', 'C'):
        for c in [r['page_vivante']] + [x.strip() for x in r['variantes_a_corriger'].split(';') if x.strip()] + [x.strip() for x in r['variantes_figees'].split(';') if x.strip()]:
            lignes_bc[c] = (r['vague'], r['lots'])

trouvees = {'menu': [], 'case': []}
sans_role = []
pages = 0
for racine, _, fichiers in os.walk(EC):
    for f in sorted(fichiers):
        if not f.endswith('.html') or f.startswith('depart-'):
            continue
        c = os.path.relpath(os.path.join(racine, f), EC)
        s = open(EC + c, encoding='utf-8', errors='replace').read()
        pages += 1
        ms = menus(s)
        if any(not caisse_en_tete(m) for m in ms):
            r_ = role(s)
            if not r_:
                sans_role.append(c)
            elif r_.startswith('Propriétaire') and 'Cabinet' not in r_:
                trouvees['menu'].append((c, r_))
        if CASE in n(html.unescape(s)):
            trouvees['case'].append((c, ''))


def range_(c, sorte):
    if c in entrees:
        l, e = entrees[c]
        if sorte == 'menu' and not e.get('menu_cible'):
            return 'A-sans-consigne', '%s %s (entrée sans menu_cible)' % (l, e['id'])
        return 'A', '%s %s' % (l, e['id'])
    if c in figees:
        return 'figée', 'variante figée de %s' % figees[c]
    if c in retires:
        return 'retirée', 'page retirée par W29'
    if c in retires_w28:
        return 'retirée-W28', 'page retirée par W28'
    if API_REFUSEE.search(c):
        return 'API-refusée', 'page de l’API refusée, lot à part (questions.md Q2)'
    if c in lignes_bc:
        v_, l_ = lignes_bc[c]
        if 'W29' in l_ or (c in renvoyees):
            return v_ + '-avec-W29', 'vague %s (%s)' % (v_, l_)
        return v_ + '-sans-W29', 'vague %s (%s)' % (v_, l_)
    return 'nulle-part', 'dans aucun lot ni aucune ligne de recouvrements.tsv'


sortie = ['Balayage indépendant du relevé : %d pages HTML lues (hors depart-*)' % pages, '']
compte = {}
for sorte in ('menu', 'case'):
    par = {}
    for c, r_ in trouvees[sorte]:
        k, txt = range_(c, sorte)
        par.setdefault(k, []).append('%s : %s%s' % (c, txt, (' ; ' + r_) if r_ else ''))
    compte[sorte] = {k: len(v) for k, v in par.items()}
    sortie.append('== %s : %d page(s) ; %s' % (sorte, len(trouvees[sorte]), ', '.join('%s %d' % (k, len(v)) for k, v in sorted(par.items()))))
    for k in sorted(par):
        if k in ('A',):
            continue
        sortie.append('  -- %s' % k)
        sortie += ['     ' + x for x in par[k]]
sortie.append('== pages avec « Ventes » sans « Caisse » en tête et sans compte lisible : %d' % len(sans_role))
sortie += ['     ' + x for x in sans_role]
open(ICI + 'o-balayage-independant.txt', 'w', encoding='utf-8').write('\n'.join(sortie) + '\n')
print('\n'.join(x for x in sortie if x.startswith('==') or x.startswith('  --') or x.startswith('Bal')))
print(json.dumps(compte, ensure_ascii=False))
