"""Preuve par mutation : applique une mutation à un fichier de la copie de travail, lance les tests donnés, puis remet
le fichier tel qu'il était (copie d'octets, jamais git). Usage :
  python3 -I muter.py mutations.json [nom...]
mutations.json : [{ "nom", "fichier" (relatif à maquette-et-cahier/maquette), "avant", "apres", "tests": [chemins] , "commande"?: [argv] }]
"""
import json
import os
import re
import shutil
import subprocess
import sys

RACINE = os.environ['MAQUETTE']


def lancer(mutation):
    chemin = os.path.join(RACINE, mutation['fichier'])
    with open(chemin, 'rb') as f:
        original = f.read()
    texte = original.decode('utf-8')
    if texte.count(mutation['avant']) != 1:
        return ('INAPPLICABLE', f"« avant » trouvé {texte.count(mutation['avant'])} fois")
    sauvegarde = chemin + '.avant-mutation'
    shutil.copyfile(chemin, sauvegarde)
    try:
        with open(chemin, 'wb') as f:
            f.write(texte.replace(mutation['avant'], mutation['apres']).encode('utf-8'))
        commande = mutation.get('commande') or (['node', '--test'] + mutation['tests'])
        sortie = subprocess.run(commande, cwd=RACINE, capture_output=True, text=True, timeout=1200)
        texte_sortie = sortie.stdout + sortie.stderr
        tues = sorted(set(re.findall(r'^not ok \d+ - (.+)$', texte_sortie, re.M)))
        if sortie.returncode != 0:
            return ('TUÉE', tues if tues else texte_sortie[-600:])
        return ('SURVIT', texte_sortie[-300:])
    finally:
        with open(chemin, 'wb') as f:
            f.write(original)
        os.remove(sauvegarde)


def main():
    with open(sys.argv[1], encoding='utf-8') as f:
        mutations = json.load(f)
    noms = set(sys.argv[2:])
    for mutation in mutations:
        if noms and mutation['nom'] not in noms:
            continue
        etat, detail = lancer(mutation)
        print(f"{etat:12} {mutation['nom']}")
        if isinstance(detail, list):
            for nom in detail:
                print(f'             - {nom}')
        else:
            print('             ' + str(detail).replace('\n', '\n             ')[:800])
        sys.stdout.flush()


main()
