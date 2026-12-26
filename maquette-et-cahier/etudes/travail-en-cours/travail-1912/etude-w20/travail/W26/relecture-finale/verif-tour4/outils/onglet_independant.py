"""Vérification du tour 4 (W26), contrôle indépendant (BeautifulSoup, sans le code des portes) : sur chaque page qui
montre l'onglet « Livre de police » (élément dont data-r porte "x":"lp"), le nombre de l'onglet doit être celui des
rachats sans pièce d'identité (démonstration gelée, app-fin3.js l. 582) : nombre du filtre « Pièce manquante » si la page
l'a, sinon lignes du livre sans pièce (« Manquante » ou « Compléter » dans la cellule de la pièce). Lecture seule.

  python3 -I -B onglet_independant.py <fichier ou dossier>...   (un dossier : ses images-module-*/*.html hors depart-* et index)
"""
import glob
import json
import os
import re
import sys

from bs4 import BeautifulSoup


def norm(t):
    return ' '.join(t.replace('\u00a0', ' ').replace('\u202f', ' ').split())


def examiner(p):
    s = open(p, encoding='utf8').read()
    if '"x":"lp"' not in s:
        return None
    so = BeautifulSoup(s[s.find('<body'):], 'lxml')
    for a in so.select('aside.annotation, style, script'):
        a.decompose()
    onglets = []
    for el in so.find_all(attrs={'data-r': True}):
        try:
            r = json.loads(el['data-r'])
        except ValueError:
            continue
        if r.get('x') == 'lp' and norm(el.get_text(' ')).startswith('Livre de police'):
            sp = el.find('span')
            onglets.append(int(norm(sp.get_text())) if sp and norm(sp.get_text()).isdigit() else 0)
    if not onglets:
        return None
    filtre = None
    for el in so.find_all(attrs={'data-v': 'pid'}):
        n = el.find(class_='n')
        if n and 'Pièce manquante' in el.get_text():
            filtre = int(norm(n.get_text()))
    lignes = 0
    for td in so.find_all('td', attrs={'data-l': 'Pièce d’identité ou facture'}):
        t = norm(td.get_text(' '))
        if 'Manquante' in t or 'Compléter' in t or td.find(attrs={'data-a': 'lpid'}):
            lignes += 1
    attendu = filtre if filtre is not None else lignes
    return onglets, filtre, lignes, attendu


fichiers = []
for a in sys.argv[1:]:
    if os.path.isdir(a):
        fichiers += sorted(p for p in glob.glob(a.rstrip('/') + '/images-module-*/*.html')
                           if not os.path.basename(p).startswith('depart-') and os.path.basename(p) != 'index.html')
    else:
        fichiers.append(a)
vues, ecarts = 0, 0
for p in fichiers:
    r = examiner(p)
    if r is None:
        continue
    vues += 1
    onglets, filtre, lignes, attendu = r
    ok = all(o == attendu for o in onglets)
    if not ok:
        ecarts += 1
    print('%s %s : onglet %s ; filtre « Pièce manquante » %s ; lignes sans pièce %d' % ('OK   ' if ok else 'ÉCART', p, onglets, filtre, lignes))
print('pages qui montrent l’onglet : %d ; écarts : %d' % (vues, ecarts))
