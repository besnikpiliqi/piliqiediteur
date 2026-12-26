"""Outils communs de la correction du tour 1 (lot 2 de W30)."""
import json, sys

def charger(chemin):
    return json.load(open(chemin, encoding='utf-8'))

def trouver(entrees, fichier, ligne, debut=None):
    vus = [e for e in entrees if e['fichier'] == fichier and e['ligne'] == ligne
           and (debut is None or e['apres'].startswith(debut))]
    if len(vus) != 1:
        sys.exit(f'entrée introuvable ou en double : {fichier}:{ligne} ({len(vus)})')
    return vus[0]

def remplacer(entree, ancien, nouveau, cle='apres'):
    n = entree[cle].count(ancien)
    if n != 1:
        sys.exit(f"{entree['fichier']}:{entree['ligne']} ({cle}) : « {ancien[:80]} » trouvé {n} fois")
    entree[cle] = entree[cle].replace(ancien, nouveau)

def raison(entree, texte):
    entree['raison'] = entree['raison'].rstrip() + ' ' + texte

def question(entree, code):
    if code not in entree['questions']:
        entree['questions'].append(code)

def ligne_contenu(entree, index_debut, nouveau):
    """Remplace dans un fichier « nouveau » la ligne unique qui commence par index_debut."""
    lignes = entree['apres'].split('\n')
    vus = [i for i, l in enumerate(lignes) if l.startswith(index_debut)]
    if len(vus) != 1:
        sys.exit(f"{entree['fichier']} : ligne « {index_debut[:60]} » trouvée {len(vus)} fois")
    lignes[vus[0]] = nouveau
    entree['apres'] = '\n'.join(lignes)

def inserer_apres(entree, index_debut, nouvelles):
    lignes = entree['apres'].split('\n')
    vus = [i for i, l in enumerate(lignes) if l.startswith(index_debut)]
    if len(vus) != 1:
        sys.exit(f"{entree['fichier']} : ligne « {index_debut[:60]} » trouvée {len(vus)} fois")
    lignes[vus[0] + 1:vus[0] + 1] = nouvelles
    entree['apres'] = '\n'.join(lignes)
