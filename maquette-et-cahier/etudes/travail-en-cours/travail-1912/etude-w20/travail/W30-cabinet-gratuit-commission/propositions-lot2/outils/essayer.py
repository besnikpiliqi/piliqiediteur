"""Lance controle.py sur chaque essai de essais/ et vérifie ce qu'il dit.

Usage : python3 -I essayer.py
Chaque essai doit dire chacun de ses messages attendus ; les essais faux doivent finir en erreur (code 1), ceux dont le nom
commence par « bon- » sans erreur (code 0). L'essai de l'identifiant de modèle d'IA se construit en mémoire, morceau par morceau, et passe par
l'entrée standard, pour qu'aucun fichier n'en porte un.
"""
import json
import os
import subprocess
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
ESSAIS = os.path.join(ICI, 'essais')
CONTROLE = os.path.join(ICI, 'controle.py')
DEPOT = '/tmp/claude-0/s/776445562285/scratchpad/regles-w30'


def lancer(option, chemin, entree=None):
    cmd = [sys.executable, '-I', CONTROLE] + ([option] if option else []) + [chemin]
    r = subprocess.run(cmd, input=entree, capture_output=True, text=True, encoding='utf-8')
    return r.returncode, r.stdout + r.stderr


def main():
    with open(os.path.join(ESSAIS, 'attendus.json'), encoding='utf-8') as fh:
        attendus = json.load(fh)
    echecs = 0
    lignes = []
    for nom, att in attendus.items():
        option = att['option'] if att['option'] not in ('', '--') else ''
        code, sortie = lancer(option, os.path.join(ESSAIS, nom + '.json'))
        manquent = [m for m in att['messages'] if m not in sortie]
        code_voulu = 0 if nom.startswith('bon-') else 1
        ok = not manquent and code == code_voulu
        echecs += 0 if ok else 1
        lignes.append(f'{"OK " if ok else "ÉCHEC"} {nom} (code {code}, voulu {code_voulu})' + (f' ; manque : {manquent}' if manquent else ''))
    me = '.claude/rules/methodes-du-cabinet.md'
    with open(os.path.join(DEPOT, me), encoding='utf-8') as fh:
        m21 = fh.read().split('\n')[20]
    bon = m21.replace('(client non lié, ou exercice « Tenue par mon cabinet »)', '(exercice « Tenue par mon cabinet »)')
    identifiant = 'clau' + 'de' + '-' + 'op' + 'us' + '-' + '4'
    entree = json.dumps([{'fichier': me, 'ligne': 21, 'avant': m21, 'apres': bon + ' ' + identifiant, 'raison': 'essai', 'questions': []}],
                        ensure_ascii=False)
    code, sortie = lancer('', '-', entree)
    ok = code == 1 and 'identifiant de modèle d\'IA dans « apres »' in sortie
    echecs += 0 if ok else 1
    lignes.append(f'{"OK " if ok else "ÉCHEC"} modele-ia, en mémoire (code {code}, voulu 1)')
    for l in lignes:
        print(l)
    print('TOUS LES ESSAIS PASSENT' if not echecs else f'{echecs} ESSAI(S) EN ÉCHEC')
    return 1 if echecs else 0


if __name__ == '__main__':
    sys.exit(main())
