"""Propose, pour chaque élément à décider de la partie 1c, la décision déjà prise dans la partie d'origine de sa page."""
import json, sys, re, os
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur')
import decisions as D
from commun import norm
R = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties'
inv1 = json.load(open(R + '/1c/inventaire.json'))
pages1 = {p['page'] for p in inv1['pages']}
cache = {}
def orig(mm):
    if mm in cache: return cache[mm]
    try:
        inv, dec = D.charger(mm)
        fin, err, st = D.fusionner(inv, dec)
        pg = {p['page']: p for p in inv['pages']}
        cache[mm] = (fin, pg)
    except SystemExit:
        cache[mm] = None
    return cache[mm]
out = {}
for p in inv1['pages']:
    m = re.match(r'images-module-([^-]+)-(.*)$', p['page'])
    mm, nom = m.group(1), m.group(2)
    o = orig(mm)
    if not o:
        continue
    fin, pg = o
    if nom not in pg:
        continue
    po = pg[nom]
    # n-ième occurrence par libellé
    occ = {}
    for e in po['elements']:
        if e['zone'] in ('menu', 'note'): continue
        occ.setdefault(norm(e['libelle']), []).append(e['i'])
    cnt = {}
    for e in p['elements']:
        if e['zone'] in ('menu', 'note'): continue
        lib = norm(e['libelle']); k = cnt.get(lib, 0); cnt[lib] = k + 1
        if e['decision']['etat'] == 'decide': continue
        l = occ.get(lib, [])
        if k >= len(l): continue
        f = fin[nom][l[k]]
        out['%s|%d' % (p['page'], e['i'])] = {'lib': e['libelle'], 'mm': mm, 'f': {x: f.get(x) for x in ('action', 'cible', 'cible_hors', 'ecran', 'au_plus_proche', 'motif', 'source')}}
json.dump(out, open(R + '/1c/outils/reprise.json', 'w'), ensure_ascii=False, indent=1)
import collections
c = collections.Counter((v['mm'], v['f']['action']) for v in out.values())
print(len(out), c)
