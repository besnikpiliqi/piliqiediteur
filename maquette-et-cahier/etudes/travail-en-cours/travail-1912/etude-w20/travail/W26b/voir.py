"""Décisions effectives des éléments d'une page : python3 -I voir.py <partie> <page> [motif de libellé]"""
import json, sys, os, re
M = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur'
sys.path.insert(0, M); os.chdir(M)
import decisions
nn, pg = sys.argv[1], sys.argv[2]
motif = sys.argv[3] if len(sys.argv) > 3 else None
inv, dec = decisions.charger(nn)
final, err, st = decisions.fusionner(inv, dec)
rel = json.load(open('_reliure.json'))['liens'].get(nn, {})
for p in inv['pages']:
    if p['page'] != pg: continue
    print('==', p['page'], '|', p['compte'], '| sp', p.get('sp'), '| fen', p.get('a_fenetre'), '| actif', p.get('menu_actif'))
    for e in p['elements']:
        if motif and not re.search(motif, e['libelle']): continue
        x = final[pg][e['i']]
        print(e['i'], e['zone'], '«%s»' % e['libelle'][:60], x['action'], x.get('cible') or x.get('cible_hors') or '', '->', rel.get(pg, {}).get(str(e['i'])) or '')
