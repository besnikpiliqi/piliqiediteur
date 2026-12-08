"""Lance chaque mutation de mutations.json sur la copie de travail, avec toute la suite de la base, puis remet la copie
(git checkout). Usage : python3 -I muter.py <copie (racine git)> [filtre]"""
import json
import pathlib
import re
import subprocess
import sys

copie = pathlib.Path(sys.argv[1])
filtre = sys.argv[2] if len(sys.argv) > 2 else ''
maquette = copie / 'maquette-et-cahier' / 'maquette'
mutations = json.loads((pathlib.Path(__file__).parent / 'mutations.json').read_text(encoding='utf-8'))
sortie = []
for mutation in mutations:
    if filtre not in mutation['nom']:
        continue
    chemin = maquette / mutation['fichier']
    texte = chemin.read_text(encoding='utf-8')
    if texte.count(mutation['avant']) != 1:
        sortie.append(f"{mutation['nom']} : cible introuvable ({texte.count(mutation['avant'])} fois)")
        continue
    chemin.write_text(texte.replace(mutation['avant'], mutation['apres']), encoding='utf-8')
    try:
        resultat = subprocess.run(['node', '--test', 'tests/base/*.test.js'], cwd=maquette, capture_output=True, text=True, timeout=600)
        echecs = re.search(r'^# fail (\d+)', resultat.stdout, re.MULTILINE)
        noms = re.findall(r'^not ok \d+ - (.*)$', resultat.stdout, re.MULTILINE)
        ligne = f"{mutation['nom']} : {'TUÉE' if echecs and int(echecs.group(1)) > 0 else 'SURVIT'} ({echecs.group(1) if echecs else '?'} échec(s))"
        sortie.append(ligne)
        for nom in noms[:12]:
            sortie.append(f'    - {nom}')
    finally:
        subprocess.run(['git', 'checkout', '--', '.'], cwd=copie, check=True)
    print(sortie[-1] if not noms else '\n'.join(sortie[-1 - min(len(noms), 12):]), flush=True)
(pathlib.Path(__file__).parent / 'resultats-mutations.txt').write_text('\n'.join(sortie) + '\n', encoding='utf-8')
