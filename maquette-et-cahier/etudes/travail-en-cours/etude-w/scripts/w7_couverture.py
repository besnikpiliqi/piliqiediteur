"""Couverture des lots W7 et W8 : textes retirés présents au commit 150ac2d5, et mots périmés qui resteraient à l'écran.

1. Chaque texte cité (8 caractères ou plus) d'une ligne « Retiré · » sans flèche est à l'écran de la page au commit 150ac2d5 (pour un
   écran nouveau, de sa page de départ telle que le plan la laisse après son lot) ; les guillemets “ ” d'un texte cité se lisent « ».
2. Écran d'après simulé : l'écran de la page (ou de sa page de départ, après son lot), chaque paire « a » → « b » appliquée et chaque
   texte cité d'un « Retiré · » ôté ; on y cherche les mots périmés (Stripe : branché, acct_, titulaire, secret, notifications qui
   n'arrivent plus, coupé d'office, en attente de vérification, dernière notification ; régime micro sur une autre société : Mobile
   Express, Haddad, Lebrun, Y. Bernard, leurs SIREN). Un mot qui reste n'est pas une erreur à coup sûr (un retrait en bloc, « le bloc
   … », ne se simule pas) : chaque reste se relit à la main.
Usage : python3 -I w7_couverture.py   Sortie : l'écran ; 0 si la partie 1 passe, 1 sinon (la partie 2 ne fait qu'afficher).
"""
import json
import re
import sys
import os

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import w7_ecran as E  # noqa: E402

R = '/tmp/claude-0/s/776445562285/scratchpad/'
PLAN = json.load(open(R + 'etude-w/plan.json', encoding='utf-8'))
PAIRE = re.compile(r'«\s*([^«»]+?)\s*»\s*→\s*«\s*([^«»]+?)\s*»')
CITE = re.compile(r'«\s*([^«»]+?)\s*»')
STRIPE = [r'(?<!dé)[Bb]ranch', r'acct_', r'Titulaire', r'[Ss]ecret', r'n’arrivent plus', r'[Cc]oupé d’office', r'[Ee]n attente de vérification',
          r'[Dd]ernière notification']
MICRO = [r'Mobile Express', r'MOBILE EXPRESS', r'Haddad', r'005 569 900', r'Lebrun', r'LEBRUN', r'004 459 954', r'Y\. Bernard']


def sep(s):
    return re.sub(r'\s+', ' ', E.ns(s).replace('·', ' ')).strip()


def guill(s):
    return s.replace('“', '« ').replace('”', ' »')


def cites_retires(texte):
    if not texte.startswith('Retiré · ') or '→' in texte:
        return []
    return [E.ns(q) for q in CITE.findall(texte)]


TOUTES = {x['page']: x for xs in PLAN['lots'].values() for x in xs}


def apres(ecran, changements):
    e = ecran
    for ch in changements:
        for a, b in PAIRE.findall(ch['texte']):
            e = e.replace(sep(guill(a)), sep(guill(b)))
        for q in cites_retires(ch['texte']):
            e = e.replace(sep(guill(q)), ' ')
    return re.sub(r'\s+', ' ', e)


pb, restes = [], []
for lot in ('W7', 'W8'):
    for x in PLAN['lots'][lot]:
        if x['facon'] == 'copie':
            continue
        pg = x['page']
        dep = x.get('depart') if x['facon'] == 'nouveau' else pg
        t = E.lire(dep)
        e0 = sep(E.ecran(t))
        if x['facon'] == 'nouveau' and dep in TOUTES:
            e0 = apres(e0, TOUTES[dep]['changements'])
        for ch in x['changements']:
            for q in cites_retires(ch['texte']):
                if len(q) >= 8 and sep(guill(q)) not in e0:
                    pb.append('%s : « %s » (texte retiré) absent de l’écran de %s' % (pg, q[:90], 'sa page de départ' if dep != pg else 'la page'))
        e1 = apres(e0, x['changements'])
        mots = STRIPE + (MICRO if ('module-03' in pg or 'module-11' in pg) else [])
        if x['facon'] == 'galerie':
            continue
        for m in mots:
            for k in re.finditer(m, e1):
                restes.append('%s : « %s »' % (pg, e1[max(0, k.start() - 70):k.end() + 70]))
print('1. textes retirés sans flèche : %d problèmes' % len(pb))
for p in pb:
    print('  PROBLÈME', p)
print('2. mots périmés qui resteraient (à relire à la main) : %d' % len(restes))
for r in restes:
    print('  reste', r)
sys.exit(1 if pb else 0)
