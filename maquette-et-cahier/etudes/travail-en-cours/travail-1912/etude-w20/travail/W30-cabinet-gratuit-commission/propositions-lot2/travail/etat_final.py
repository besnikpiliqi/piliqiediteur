"""Applique proposition.json sur une copie des règles (jamais dans regles-w30) et affiche les tailles.

Usage : python3 -I etat_final.py PROPOSITION.json DOSSIER_DE_SORTIE
"""
import json, os, shutil, sys

DEPOT = '/tmp/claude-0/s/776445562285/scratchpad/regles-w30'
prop = json.load(open(sys.argv[1], encoding='utf-8'))
sortie = sys.argv[2]
if os.path.abspath(sortie).startswith(DEPOT):
    sys.exit('sortie interdite')
if os.path.exists(sortie):
    shutil.rmtree(sortie)
os.makedirs(os.path.join(sortie, '.claude', 'rules'))
fichiers = {}
for e in prop:
    f = e['fichier']
    if f not in fichiers:
        chemin = os.path.join(DEPOT, f)
        fichiers[f] = {'texte': open(chemin, encoding='utf-8').read() if os.path.exists(chemin) else None,
                       'repl': {}, 'fins': [], 'nouveau': None}
    d = fichiers[f]
    if e['ligne'] == 'nouveau':
        d['nouveau'] = e['apres']
    elif e['ligne'] == 'fin':
        d['fins'].append(e['apres'])
    else:
        d['repl'][e['ligne']] = e['apres']
for f, d in fichiers.items():
    if d['nouveau'] is not None:
        t = d['nouveau']
    else:
        lignes = d['texte'].split('\n')
        for n, a in d['repl'].items():
            lignes[n - 1] = a
        t = '\n'.join(lignes)
        for a in d['fins']:
            t = t + a + '\n' if t.endswith('\n') else t + '\n' + a
    os.makedirs(os.path.dirname(os.path.join(sortie, f)), exist_ok=True)
    open(os.path.join(sortie, f), 'w', encoding='utf-8').write(t)
    print(f'{len(t):6d}  {40000 - len(t):5d}  {f}')
