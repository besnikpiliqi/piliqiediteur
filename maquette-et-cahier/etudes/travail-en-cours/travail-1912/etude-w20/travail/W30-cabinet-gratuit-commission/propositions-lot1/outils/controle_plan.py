"""Contrôle du plan du lot 1 contre sa couverture et le dépôt.

Usage : python3 -I controle_plan.py [--depot CHEMIN] plan-lot1.json couverture-lot1.tsv

Contrôles :
  - chaque entrée a ses clés (id, fichier, ligne, groupe, quoi, source, questions, lot, marque) et un id unique ;
  - « ligne » est un numéro, "fin" ou "nouveau" ; une seule entrée "nouveau" par fichier, sur un fichier qui n'existe pas encore ;
  - aucune paire (fichier, numéro) en double ;
  - le début de chaque ligne numérotée (« debut_de_la_ligne ») est celui de la ligne du dépôt ;
  - « questions » ne cite que des QW30-n ;
  - chaque id cité dans la couverture existe dans le plan (les points de droit DROIT-a à DROIT-f sont ceux de l'entrée nouvelle qui les porte) ;
  - chaque entrée du plan est citée au moins une fois dans la couverture ;
  - une ligne de la couverture qui nomme un fichier, un numéro et une seule entrée en premier vise le même fichier et le même numéro que cette entrée.
Affiche « AUCUNE ERREUR » ou la liste des erreurs ; code de sortie 0 ou 1.
"""
import csv
import json
import os
import re
import sys

DEPOT_DEFAUT = '/home/user/piliqiediteur'
RE_ID = re.compile(r'(?<![A-Za-z0-9-])(NEW-[a-z-]+[a-z]|DROIT-[a-f]|np-fin|(?:CL|af|ab|in|ad|il|vt|tb|dr|em|ec|cc|pa|lr|pd|cb|ce|ch|se|td|dp|de|ou|np|al|fr|ic)\d+)(?![A-Za-z0-9])')
CLES = ('id', 'fichier', 'ligne', 'groupe', 'quoi', 'source', 'questions', 'lot', 'marque')


def main(argv):
    depot = DEPOT_DEFAUT
    args = list(argv)
    if len(args) >= 2 and args[0] == '--depot':
        depot = args[1]
        args = args[2:]
    if len(args) != 2:
        print('Usage : python3 -I controle_plan.py [--depot CHEMIN] plan-lot1.json couverture-lot1.tsv')
        return 2
    erreurs = []
    with open(args[0], encoding='utf-8') as fh:
        plan = json.load(fh)
    ids = {}
    paires = {}
    nouveaux = {}
    points = set()
    for i, e in enumerate(plan, 1):
        manque = [k for k in CLES if k not in e]
        if manque:
            erreurs.append(f'entrée {i} : clés manquantes {", ".join(manque)}')
            continue
        ident = e['id']
        if ident in ids:
            erreurs.append(f'{ident} : id en double')
        ids[ident] = e
        if not str(e['marque']).strip():
            erreurs.append(f'{ident} : marque vide')
        if not all(isinstance(q, str) and re.fullmatch(r'QW30-\d+', q) for q in e['questions']):
            erreurs.append(f'{ident} : « questions » ne cite pas que des QW30-n')
        n = e['ligne']
        if n == 'nouveau':
            if e['fichier'] in nouveaux:
                erreurs.append(f'{ident} : deuxième entrée "nouveau" pour {e["fichier"]} ({nouveaux[e["fichier"]]})')
            nouveaux[e['fichier']] = ident
            if os.path.exists(os.path.join(depot, e['fichier'])):
                erreurs.append(f'{ident} : "nouveau" pour un fichier qui existe')
            for p in e.get('points_de_droit', []):
                points.add(p['id'])
        elif n == 'fin':
            pass
        elif isinstance(n, int) and not isinstance(n, bool):
            cle = (e['fichier'], n)
            if cle in paires:
                erreurs.append(f'{ident} : même ligne que {paires[cle]} ({e["fichier"]}:{n})')
            paires[cle] = ident
            chemin = os.path.join(depot, e['fichier'])
            if not os.path.isfile(chemin):
                erreurs.append(f'{ident} : fichier absent du dépôt')
                continue
            with open(chemin, encoding='utf-8') as fh:
                lignes = fh.read().split('\n')
            if n > len(lignes):
                erreurs.append(f'{ident} : le fichier n\'a que {len(lignes)} lignes')
                continue
            dl = e.get('debut_de_la_ligne', '')
            if not dl or not lignes[n - 1].startswith(dl):
                erreurs.append(f'{ident} : le début de la ligne ne correspond pas au dépôt ({e["fichier"]}:{n})')
        else:
            erreurs.append(f'{ident} : « ligne » doit être un numéro, "fin" ou "nouveau" (et non {n!r})')

    connus = set(ids) | points
    cites = set()
    with open(args[1], encoding='utf-8', newline='') as fh:
        lignes_tsv = list(csv.reader(fh, delimiter='\t', quoting=csv.QUOTE_NONE))
    for k, r in enumerate(lignes_tsv[1:], 2):
        if len(r) != 6:
            erreurs.append(f'couverture l. {k} : {len(r)} colonnes au lieu de 6')
            continue
        source, entree, fichier, ligne, point, lot = r
        trouves = RE_ID.findall(point)
        if source.startswith('plan (') or entree.startswith(('DROIT-', 'NEW-')):
            trouves += RE_ID.findall(entree)
        for t in trouves:
            if t not in connus:
                erreurs.append(f'couverture l. {k} : « {t} » n\'est pas une entrée du plan')
            cites.add(t)
        premier = RE_ID.match(point.strip())
        if premier and ligne.isdigit() and premier.group(1) in ids:
            e = ids[premier.group(1)]
            if e['fichier'] != fichier or e['ligne'] != int(ligne):
                erreurs.append(f'couverture l. {k} : {premier.group(1)} vise {e["fichier"]}:{e["ligne"]}, la couverture {fichier}:{ligne}')
    for ident in sorted(set(ids) | points):
        if ident not in cites:
            erreurs.append(f'{ident} : aucune ligne de la couverture ne le cite')

    if erreurs:
        print(f'ERREURS ({len(erreurs)}) :')
        for err in erreurs:
            print('- ' + err)
        return 1
    print(f'AUCUNE ERREUR ({len(ids)} entrées, {len(points)} points de droit, {len(lignes_tsv) - 1} lignes de couverture)')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
