"""facon.py <page rel EC>… : façon de correction de chaque page, par le test des lots V et W (etude-v/scripts/v.py, cible et est_mu).

Test (le même que etude-v/scripts/v.py, 15/12/2026, repris par W et W15) :
  - `depart-*` : page de départ, ne change jamais ;
  - `index.html` : galerie ;
  - `images-module-1d/…` : page à part existante (façon part), corrigée à sa place, sa page d'origine jamais changée ;
  - `images-module-1c/…` : page corrigée par Claude (façon claude) ;
  - écran de la maquette unique (nom qui commence par « E<chiffre> », ou dossier images-module-1, -2, -2b, -2c, -2d,
    images-remises-p1-p2), hors espace du cabinet : sa page à part `images-module-1d/<dossier>-<nom>` se corrige si elle existe
    (part), sinon elle se crée (part-a-creer) ; l'écran d'origine ne change jamais ;
  - écran de l'espace du cabinet (pages-suivies.json, « espace ») : modernisé à sa place (façon cabinet) ;
  - toute autre page (pages de Claude : N, F, C, R, D, SP…) : à sa place (façon claude).
Copies (testées d'abord) : une copie identique (groupes de copies de pages-suivies.json) change à sa place comme sa source,
dans le même lot, avec les mêmes changements ; sa bande et son titre restent les siens.
Lecture seule.
"""
import json
import os
import re
import sys

EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
PS = json.load(open('/tmp/claude-0/s/776445562285/scratchpad/controles/pages-suivies.json', encoding='utf-8'))
SUIV = {x['page']: x for x in PS['suivies']}
ECART = {x['page']: x for x in PS['ecartees']}
MU_DOSSIERS = {'images-module-1', 'images-module-2', 'images-module-2b', 'images-module-2c', 'images-module-2d', 'images-remises-p1-p2'}
COPIES = {}
for g in PS['groupes_de_copies']:
    for c in g['copies']:
        COPIES.setdefault(g['source'], []).append(c)
        COPIES.setdefault(c, []).append('source : ' + g['source'])


def espace(rel):
    return (SUIV.get(rel) or {}).get('espace') or (ECART.get(rel) or {}).get('espace')


def est_mu(rel):
    d, b = rel.split('/', 1)
    return (re.match(r'E\d', b) is not None or d in MU_DOSSIERS) and espace(rel) != 'Espace du cabinet'


def facon(rel):
    d, b = rel.split('/', 1)
    if b.startswith('depart-'):
        return rel, 'départ (ne change jamais)'
    src = [c[len('source : '):] for c in COPIES.get(rel, []) if c.startswith('source : ')]
    if src:
        # copie identique (pages-suivies.json) : elle change à sa place comme sa source (plan V : « elles changent à leur
        # place comme elle »), avant tout autre test ; même lot et mêmes changements que sa source, sa bande et son titre gardés
        return rel, 'copie de ' + src[0]
    if b == 'index.html':
        return rel, 'galerie'
    if d == 'images-module-1d':
        return rel, 'part'
    if d == 'images-module-1c':
        return rel, 'claude'
    if est_mu(rel):
        pa = 'images-module-1d/%s-%s' % (d, b)
        return pa, ('part' if os.path.exists(EC + pa) else 'part-a-creer depuis ' + rel)
    if espace(rel) == 'Espace du cabinet':
        return rel, 'cabinet'
    return rel, 'claude'


if __name__ == '__main__':
    for rel in sys.argv[1:]:
        rel = rel[2:] if rel.startswith('./') else rel
        cible, f = facon(rel)
        cp = COPIES.get(rel, [])
        print('%s\t%s\t%s\t%s%s' % (rel, f, cible, espace(rel) or '-', ('\tcopies : ' + ', '.join(cp)) if cp else ''))
