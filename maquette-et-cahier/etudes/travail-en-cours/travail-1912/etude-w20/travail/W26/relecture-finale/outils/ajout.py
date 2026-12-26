"""ajout.py <fichier json d'un constat> : ajoute (ou remplace par id) un constat dans constats.json"""
import json, sys, os
F = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W26/relecture-finale/constats.json'
d = json.load(open(F)) if os.path.isfile(F) else {'constats': []}
neuf = json.loads(sys.stdin.read())
if isinstance(neuf, dict): neuf = [neuf]
for n in neuf:
    d['constats'] = [c for c in d['constats'] if c['id'] != n['id']] + [n]
json.dump(d, open(F, 'w'), ensure_ascii=False, indent=1)
print(len(d['constats']), 'constats')
