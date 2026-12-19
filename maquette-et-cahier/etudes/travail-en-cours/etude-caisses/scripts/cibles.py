"""Façon d'une page (comme etude-v/scripts/v.py, cible) et pages candidates des caisses de SAS Mobile Express."""
import json, gzip, os, re
R = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
ICI = R + 'etude-caisses/'
PS = json.load(open(ICI + 'controles/pages-suivies.json', encoding='utf-8'))
SUIV = {x['page']: x for x in PS['suivies']}
ECART = {x['page']: x for x in PS['ecartees']}
COPIES = {g['source']: g['copies'] for g in PS['groupes_de_copies']}
SOURCE_DE = {c: s for s, cs in COPIES.items() for c in cs}
MU = {'images-module-1', 'images-module-2', 'images-module-2b', 'images-module-2c', 'images-module-2d', 'images-remises-p1-p2'}


def espace(rel):
    x = SUIV.get(rel) or SUIV.get(SOURCE_DE.get(rel, ''))
    return (x or {}).get('espace')


def est_mu(rel):
    d, b = rel.split('/', 1)
    return (re.match(r'E\d', b) is not None or d in MU) and espace(rel) != 'Espace du cabinet'


def cible(rel):
    d, b = rel.split('/', 1)
    if b == 'index.html':
        return rel, 'galerie', 'galerie (index.html du dossier), corrigée à sa place, sans image'
    if d == 'images-module-1d':
        return rel, 'part', 'page à part existante de 1d : corriger à sa place ; la page d’origine ne change pas ; quatre images recapturées'
    if d == 'images-module-1c':
        return rel, 'claude', 'page de 1c (corrigée par Claude) : corriger à sa place, quatre images recapturées'
    if est_mu(rel):
        pa = 'images-module-1d/%s-%s' % (d, b)
        if os.path.exists(EC + pa):
            return pa, 'part', 'page à part existante de 1d : corriger à sa place ; la page d’origine ne change pas ; quatre images recapturées'
        return pa, 'part', ('page à part à créer dans 1d depuis %s (écran de la maquette unique gardé tel quel, nouveau-piliqi.md l. 35) : '
                            'la recopier, première ligne de bande « Correction proposée », puis les lignes de sa bande telles quelles, puis les '
                            'nouvelles ; la page d’origine ne change pas ; quatre images' % rel)
    if rel in SOURCE_DE:
        return rel, 'copie', 'copie de %s, refaite depuis sa source par le script des copies ; quatre images recapturées' % SOURCE_DE[rel]
    if espace(rel) == 'Espace du cabinet':
        return rel, 'cabinet', 'à sa place (écran de l’espace du cabinet, modernisé à sa place), quatre images recapturées'
    return rel, 'claude', 'à sa place (page de Claude), quatre images recapturées'


def compte(rel):
    x = SUIV.get(rel) or SUIV.get(SOURCE_DE.get(rel, '')) or {}
    if not x and rel.startswith('images-module-1d/'):
        m = re.match(r'images-module-1d/(images-(?:module|remises)-[0-9a-z]+(?:-exemples)?|images-remises-p1-p2)-(.*)$', rel)
        if m:
            x = SUIV.get(m.group(1) + '/' + m.group(2)) or {}
    return x.get('compte', '')


def textes():
    return json.load(gzip.open(ICI + 'controles/cache/textes.json.gz', 'rt'))
