import json, os, re, fnmatch
B = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/21/'
inv = json.load(open(B + 'inventaire.json'))
PAGES = {p['page']: p for p in inv['pages']}
regles = []
elements = []

def R(cle, decision, raison, cible=None, hors=None, ecran=None, pages=None, plus=False, remplace=False):
    r = {'cle': cle, 'decision': decision, 'raison': raison}
    if decision == 'page':
        r['cible'] = cible
    if decision == 'hors':
        r['cible_hors'] = hors
    if decision == 'a_dessiner':
        r['ecran'] = ecran
    if pages:
        r['pages'] = pages
    if plus:
        r['au_plus_proche'] = True
    if remplace:
        r['remplace'] = True
    regles.append(r)

def E(page, index, decision, raison, cible=None, hors=None, ecran=None, plus=False):
    p = PAGES[page]
    el = next(e for e in p['elements'] if e['i'] == index)
    r = {'page': page, 'index': index, 'libelle': el['libelle'], 'decision': decision, 'raison': raison}
    if decision == 'page':
        r['cible'] = cible
    if decision == 'hors':
        r['cible_hors'] = hors
    if decision == 'a_dessiner':
        r['ecran'] = ecran
    if plus:
        r['au_plus_proche'] = True
    elements.append(r)

def pend(page, cle_part):
    """indices des éléments encore à décider d'une page dont la clé contient cle_part"""
    return [e['i'] for e in PAGES[page]['elements'] if e['decision']['etat'] != 'decide' and cle_part in e['cle']]

exec(open(B + 'outils/decisions_src.py').read())

out = {'partie': '21', 'commencer': COMMENCER, 'regles': regles, 'elements': elements}
json.dump(out, open(B + 'decisions.json', 'w'), ensure_ascii=False, indent=1)
print(len(regles), 'règles', len(elements), 'éléments')
