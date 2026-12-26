"""Corrections de la vérification du tour 2 du lot 2 bis de W30 (défauts V2-1 à V2-3).

Usage : python3 -I corriger_tour2.py
Lit avant-correction-tour2/proposition.json (copie d'avant, jamais touchée), puis écrit proposition.json dans le
dossier propositions-lot2bis. Ne touche que les clés « apres » et « raison » des entrées 12 et 87 ; dans l'entrée 12,
seule la l. 66 du fichier nouveau change. Chaque remplacement vérifie que le texte remplacé se lit une seule fois ;
sinon le script s'arrête sans rien écrire.
"""
import json
import os
import sys

BASE = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W30-cabinet-gratuit-commission/propositions-lot2bis'


def lire_json(chemin):
    with open(chemin, encoding='utf-8') as fh:
        return json.load(fh)


def remplacer(texte, ancien, nouveau, quoi):
    if texte.count(ancien) != 1:
        sys.exit(f'{quoi} : le texte à remplacer se lit {texte.count(ancien)} fois')
    return texte.replace(ancien, nouveau)


P = lire_json(os.path.join(BASE, 'avant-correction-tour2', 'proposition.json'))
assert len(P) == 89
assert P[12]['fichier'] == '.claude/rules/cabinets-suite.md' and P[12]['ligne'] == 'nouveau'
assert P[87]['fichier'] == '.claude/rules/missions-du-cabinet.md' and P[87]['ligne'] == 15

# ---------------------------------------------------------------- entrée 12 : cabinets-suite.md (fichier nouveau)
e = P[12]
lignes = e['apres'].split('\n')
nombre = len(lignes)
assert lignes[65].startswith('  - la concurrence (groupe `concurrence`)')

# V2-1 (l. 66) : le bras qui jugeait la naissance selon l'ordre face au passage « Résiliée » est retiré.
lignes[65] = remplacer(
    lignes[65],
    ", ce lien fini par la tâche, ou qui ne l'obtient qu'après le passage « Résiliée », refusée, fin du lien et "
    "fermeture",
    ", ce lien fini par la tâche, fin du lien et fermeture",
    'V2-1 l. 66')

# V2-3 (l. 66) : paire « tâche du départ et fin d'un lien par le cabinet ».
lignes[65] = remplacer(
    lignes[65],
    "tâche du départ et retrait d'une invitation ou refus d'une demande par le cabinet",
    "tâche du départ et fin d'un lien, retrait d'une invitation ou refus d'une demande par le cabinet",
    'V2-3 l. 66')

assert len(lignes) == nombre
e['apres'] = '\n'.join(lignes)

e['raison'] = remplacer(
    e['raison'],
    "et la naissance qui tient déjà le verrou partagé, finie par la tâche, ou qui ne l'obtient qu'après le passage, "
    "refusée, et la paire",
    "et la naissance qui tient déjà le verrou partagé, finie par la tâche, et la paire",
    'raison 12 (V2-1)')
e['raison'] += (
    " Lot 2 bis, tour 2 de la vérification : (V2-1) dans la paire « tâche du départ et naissance d'un lien » (l. 66), "
    "le bras de la naissance qui n'obtient le verrou partagé qu'après le passage « Résiliée » est retiré : reste de la "
    "fenêtre, il jugeait la naissance selon l'ordre face à la tâche, contre le critère unique de la l. 50 et la paire "
    "« départ et facture au jour d'effet » ; la naissance refusée au premier instant du lendemain, la tâche pas encore "
    "passée, reste testée (l. 64) ; (V2-3) paire « tâche du départ et fin d'un lien par le cabinet » (l. 66) : le "
    "propriétaire d'un cabinet parti peut encore mettre fin à ses liens après l'effet du départ, la tâche pas encore "
    "passée (`cabinets.md` l. 31 et 35), et sa fin du lien et celle de la tâche prennent les mêmes verrous dans le "
    "même ordre : la seconde trouve le lien déjà fini, sans compter deux fois ni écraser le montant à régler, et le "
    "client n'est prévenu qu'une fois. Liste de tests seulement, aucune règle ne change : aucune question.")

# ---------------------------------------------------------------- entrée 87 : missions-du-cabinet.md l. 15 (V2-2)
e = P[87]
e['apres'] = remplacer(
    e['apres'],
    "et le propriétaire du cabinet ceux qu'il lit (ci-dessous) ;",
    "et le propriétaire du cabinet les trois ;",
    'V2-2 (1)')
e['apres'] = remplacer(
    e['apres'],
    "Sinon l'onglet, montré aux rôles qui le liraient, dit ce qui manque",
    "Sinon l'onglet, montré à qui le lirait, dit ce qui manque",
    'V2-2 (2)')
e['raison'] = remplacer(
    e['raison'],
    "(« et le propriétaire du cabinet ceux qu'il lit (ci-dessous) », et la dernière phrase de la ligne, inchangée)",
    "(« et le propriétaire du cabinet les trois », et la dernière phrase de la ligne, inchangée)",
    'raison 87 (1)')
e['raison'] = remplacer(
    e['raison'],
    "reste montré, comme aujourd'hui, aux rôles qui le liraient",
    "reste montré, comme aujourd'hui, à qui le lirait",
    'raison 87 (2)')
e['raison'] += (
    " Lot 2 bis, tour 2 de la vérification (V2-2) : « et le propriétaire du cabinet les trois » et « montré à qui le "
    "lirait » : le propriétaire sans rôle, qui n'est pas l'un des rôles nommés, garde l'onglet d'une mission que la "
    "lettre ne prévoit pas ou d'un partage que le client n'accorde pas, avec sa page qui dit ce qui manque, comme "
    "aujourd'hui ; la dernière phrase de la ligne dit ce qu'il y lit.")

with open(os.path.join(BASE, 'proposition.json'), 'w', encoding='utf-8') as fh:
    json.dump(P, fh, ensure_ascii=False, indent=1)
    fh.write('\n')
print('entrées :', len(P))
