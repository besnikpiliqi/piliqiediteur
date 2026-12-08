"""Retire un à un chaque sens de C11 (et deux contrôles de C6) dans verifier.py, lance verifier.test.js, puis remet le
fichier d'origine ; imprime, pour chaque mutation, les tests qui échouent."""
import pathlib
import shutil
import subprocess

ICI = pathlib.Path(__file__).parent
MAQUETTE = ICI / 'copie' / 'maquette-et-cahier' / 'maquette'
CIBLE = MAQUETTE / 'outils' / 'verifier.py'
ORIGINE = ICI / 'verifier.apres.py'

MUTATIONS = {
    'C11 sens règle → ligne retiré': ("    for table, regle in sorted(set(voulues) - set(vues)):\n        echecs.append(f'C11 : la règle {regle} de {table} n\\'a pas de ligne", "    for table, regle in []:\n        echecs.append(f'C11 : la règle {regle} de {table} n\\'a pas de ligne"),
    'C11 sens ligne → règle retiré': ("        if (table, regle) not in toutes:\n            echecs.append(f'C11 : cahier/6 (ligne {numero}) nomme la règle", "        if False:\n            echecs.append(f'C11 : cahier/6 (ligne {numero}) nomme la règle"),
    'C11 phrases → SCHEMA retiré': ("            if (table, regle) not in toutes:\n                echecs.append(f'C11 : la phrase de", "            if False:\n                echecs.append(f'C11 : la phrase de"),
    'C6 règle sans message ni ligne retiré': ("            if not a_son_message:\n                echecs.append(f'C6 : la règle {regle} de {table} n\\'a ni message", "            if False:\n                echecs.append(f'C6 : la règle {regle} de {table} n\\'a ni message"),
    'C6 structure avec son message retiré': ("        elif a_son_message:\n            echecs.append(f'C6 : la règle {regle} de {table} a son message", "        elif False:\n            echecs.append(f'C6 : la règle {regle} de {table} a son message"),
}

try:
    for nom, (avant, apres) in MUTATIONS.items():
        texte = ORIGINE.read_text(encoding='utf-8')
        assert texte.count(avant) == 1, nom
        CIBLE.write_text(texte.replace(avant, apres), encoding='utf-8')
        sortie = subprocess.run(['node', '--test', 'tests/base/verifier.test.js'], cwd=MAQUETTE, capture_output=True, text=True).stdout
        echecs = [ligne for ligne in sortie.splitlines() if ligne.startswith('not ok')]
        print(f'{nom} : {len(echecs)} test(s) en échec')
        for ligne in echecs:
            print('   ', ligne)
finally:
    shutil.copyfile(ORIGINE, CIBLE)
print('remis :', CIBLE.read_bytes() == ORIGINE.read_bytes())
