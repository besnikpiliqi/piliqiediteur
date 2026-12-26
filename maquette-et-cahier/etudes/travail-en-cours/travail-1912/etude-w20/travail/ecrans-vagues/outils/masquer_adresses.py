"""Masque les adresses e-mail (fictives, recopiées des pages de la maquette) dans les sorties intermédiaires du
relevé W29 refait : w29-releve/menus.json et w29-releve/texte/**. Aucune adresse ne doit rester dans les fichiers
écrits par ce travail. L'arbre extrait du commit 9e5a6807 (copie conforme de la maquette) n'est pas touché.

Lancer : python3 -I ecrans-vagues/outils/masquer_adresses.py
"""
import os
import re

EV = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/ecrans-vagues/'
ADRESSE = re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}')
MASQUE = '[adresse masquée]'


def masquer(chemin):
    with open(chemin, encoding='utf-8') as f:
        t = f.read()
    t2, n = ADRESSE.subn(MASQUE, t)
    if n:
        with open(chemin, 'w', encoding='utf-8') as f:
            f.write(t2)
    return n


total = 0
fichiers = 0
cibles = [EV + 'w29-releve/menus.json']
for racine, _, noms in os.walk(EV + 'w29-releve/texte'):
    for nom in noms:
        cibles.append(os.path.join(racine, nom))
for c in cibles:
    n = masquer(c)
    if n:
        total += n
        fichiers += 1
print('adresses masquées', total, 'dans', fichiers, 'fichiers')
