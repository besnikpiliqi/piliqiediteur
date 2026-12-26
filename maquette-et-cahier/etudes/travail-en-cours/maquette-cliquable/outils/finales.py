"""Décisions finales (inventaire + decisions.json) des éléments d'une page : python3 -I finales.py NN motif-de-page [i_min]"""
import sys, os, fnmatch, json
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur')
os.chdir('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur')
import decisions
nn, motif = sys.argv[1], sys.argv[2]
imin = int(sys.argv[3]) if len(sys.argv) > 3 else 0
inv, dec = decisions.charger(nn)
final, err, st = decisions.fusionner(inv, dec)
for p in inv['pages']:
    if not fnmatch.fnmatchcase(p['page'], motif): continue
    for e in p['elements']:
        if e['i'] < imin or e['zone'] == 'note': continue
        f = final.get(p["page"], {}).get(e["i"])
        print(p['page'], e['i'], e['zone'], repr(e['libelle'])[:40], '->', json.dumps(f, ensure_ascii=False)[:170])
