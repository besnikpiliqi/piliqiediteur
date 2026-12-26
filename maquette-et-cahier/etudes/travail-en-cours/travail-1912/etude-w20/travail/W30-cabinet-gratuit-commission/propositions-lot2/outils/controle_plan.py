"""Contrôle du plan du lot 2 contre sa couverture, ses groupes et le dépôt.

Usage : python3 -I controle_plan.py [--depot CHEMIN] plan-lot2.json couverture-lot2.tsv

Contrôles :
  - chaque entrée a ses clés (id, fichier, ligne, groupe, quoi, source, questions, lot, marque) et un id unique ;
  - « ligne » est un numéro, "fin" ou "nouveau:<nom du fichier>" ; une seule entrée nouvelle par fichier, sur un fichier qui
    n'existe pas encore, dont le nom est celui du fichier ; une entrée nouvelle porte ses points de droit s'il y en a ;
  - aucune paire (fichier, numéro) en double ;
  - le début de chaque ligne numérotée (« debut_de_la_ligne ») est celui de la ligne du dépôt ;
  - « groupe » est G1 ou G2, et le bon : G1 pour les fichiers que la tâche lui donne, G2 pour tous les autres ;
  - « questions » ne cite que des QW30-n et E1 à E4 ;
  - chaque ligne de la couverture a six colonnes et dit un point du plan ou « laissée : » avec sa raison ;
  - chaque id cité dans la couverture existe dans le plan (DROIT-a à DROIT-e : points de droit de l'entrée qui les porte) ;
  - chaque entrée du plan et chaque point de droit est cité au moins une fois dans la couverture ;
  - une ligne de la couverture qui nomme un fichier, un numéro et une entrée en premier vise le même fichier et le même numéro.
Affiche « AUCUNE ERREUR » ou la liste des erreurs ; code de sortie 0 ou 1.
"""
import csv
import json
import os
import re
import sys

DEPOT_DEFAUT = '/tmp/claude-0/s/776445562285/scratchpad/regles-w30'
RE_ID = re.compile(
    r'(?<![A-Za-z0-9-])(NEW-[a-z-]+[a-z]|DROIT-[a-e]|[a-z]{2}-fin-\d+|'
    r'(?:CL|cb|hc|ic|il|af|ab|iv|eq|pr|mi|ex|co|dp|pd|ca|pa|dv|dr|em|fe|dt|me|td|ek)\d+)(?![A-Za-z0-9])')
CLES = ('id', 'fichier', 'ligne', 'groupe', 'quoi', 'source', 'questions', 'lot', 'marque')
G1 = {
    'CLAUDE.md', '.claude/feuille-de-route.md',
    '.claude/rules/cabinets.md', '.claude/rules/cabinets-suite.md', '.claude/rules/cabinet-hors-des-etablissements.md',
    '.claude/rules/isolation-cabinets.md', '.claude/rules/isolation-et-lectures.md',
    '.claude/rules/tables-de-la-base.md', '.claude/rules/tables-de-la-base-suite.md',
    '.claude/rules/vitesse-et-tables-de-totaux.md', '.claude/rules/abonnements.md', '.claude/rules/abonnements-formules.md',
    '.claude/rules/administration-de-l-editeur.md', '.claude/rules/inscription-et-verification.md',
    '.claude/rules/lois-a-relire-suite.md',
}


def main(argv):
    depot = DEPOT_DEFAUT
    args = list(argv)
    if len(args) >= 2 and args[0] == '--depot':
        depot = args[1]
        args = args[2:]
    if len(args) != 2:
        print('Usage : python3 -I controle_plan.py [--depot CHEMIN] plan-lot2.json couverture-lot2.tsv')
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
        if not RE_ID.fullmatch(ident):
            erreurs.append(f'{ident} : id hors de la forme connue (le contrôle de la couverture ne le lirait pas)')
        if not str(e['marque']).strip():
            erreurs.append(f'{ident} : marque vide')
        if not str(e['quoi']).strip() or not str(e['source']).strip():
            erreurs.append(f'{ident} : « quoi » ou « source » vide')
        voulu = 'G1' if e['fichier'] in G1 else 'G2'
        if e['groupe'] != voulu:
            erreurs.append(f'{ident} : groupe {e["groupe"]}, mais {e["fichier"]} est à {voulu}')
        if not all(isinstance(q, str) and re.fullmatch(r'QW30-\d+|E[1-4]', q) for q in e['questions']):
            erreurs.append(f'{ident} : « questions » ne cite pas que des QW30-n et E1 à E4')
        n = e['ligne']
        if isinstance(n, str) and n.startswith('nouveau:'):
            nom = n.split(':', 1)[1]
            if os.path.basename(e['fichier']) != nom:
                erreurs.append(f'{ident} : « {n} » ne nomme pas le fichier {e["fichier"]}')
            if e['fichier'] in nouveaux:
                erreurs.append(f'{ident} : deuxième entrée nouvelle pour {e["fichier"]} ({nouveaux[e["fichier"]]})')
            nouveaux[e['fichier']] = ident
            if os.path.exists(os.path.join(depot, e['fichier'])):
                erreurs.append(f'{ident} : nouvelle entrée pour un fichier qui existe')
            for p in e.get('points_de_droit', []):
                if not str(p.get('texte', '')).strip() or not str(p.get('source', '')).strip():
                    erreurs.append(f'{ident} : point de droit {p.get("id")} sans texte ou sans source')
                points.add(p['id'])
        elif n == 'fin':
            if not os.path.isfile(os.path.join(depot, e['fichier'])) and e['fichier'] not in nouveaux:
                erreurs.append(f'{ident} : "fin" sur un fichier absent du dépôt')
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
            erreurs.append(f'{ident} : « ligne » doit être un numéro, "fin" ou "nouveau:<nom>" (et non {n!r})')

    connus = set(ids) | points
    cites = set()
    with open(args[1], encoding='utf-8', newline='') as fh:
        lignes_tsv = list(csv.reader(fh, delimiter='\t', quoting=csv.QUOTE_NONE))
    if not lignes_tsv or lignes_tsv[0] != ['source', 'entree', 'fichier', 'ligne', 'point_ou_raison', 'lot']:
        erreurs.append('couverture : en-tête attendu « source, entree, fichier, ligne, point_ou_raison, lot »')
    for k, r in enumerate(lignes_tsv[1:], 2):
        if len(r) != 6:
            erreurs.append(f'couverture l. {k} : {len(r)} colonnes au lieu de 6')
            continue
        source, entree, fichier, ligne, point, lot = r
        trouves = RE_ID.findall(point)
        if not trouves and not point.startswith('laissée : '):
            erreurs.append(f'couverture l. {k} : ni point du plan ni « laissée : raison » ({point[:60]})')
        if point.startswith('laissée : ') and len(point) < len('laissée : ') + 8:
            erreurs.append(f'couverture l. {k} : raison trop courte')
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
