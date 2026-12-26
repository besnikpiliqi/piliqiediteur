"""Corrections de la vérification du tour 1 du lot 2 bis de W30 (défauts D1 à D8).

Usage : python3 -I corriger_tour1.py
Lit avant-correction-tour1/proposition.json (copie d'avant, jamais touchée), puis écrit proposition.json dans le
dossier propositions-lot2bis. Ne touche que les clés « apres » et « raison » des entrées 5, 12, 22, 59, 84 et
la clé « raison » de l'entrée 88. Chaque remplacement vérifie que le texte remplacé se lit une seule fois ; sinon le
script s'arrête sans rien écrire.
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


def ajouter_avant(texte, repere, ajout, quoi):
    """Ajoute ajout juste avant repere, qui doit se lire une seule fois."""
    return remplacer(texte, repere, ajout + repere, quoi)


P = lire_json(os.path.join(BASE, 'avant-correction-tour1', 'proposition.json'))
assert len(P) == 89
assert P[5]['fichier'] == '.claude/rules/cabinets.md' and P[5]['ligne'] == 35
assert P[12]['fichier'] == '.claude/rules/cabinets-suite.md' and P[12]['ligne'] == 'nouveau'
assert P[22]['fichier'] == '.claude/rules/isolation-cabinets.md' and P[22]['ligne'] == 81
assert P[59]['fichier'] == '.claude/rules/production-comptable-du-cabinet.md' and P[59]['ligne'] == 'fin'
assert P[84]['fichier'] == '.claude/rules/nouveau-piliqi.md' and P[84]['ligne'] == 'fin'
assert P[88]['fichier'] == '.claude/rules/abonnements.md' and P[88]['ligne'] == 81

# ---------------------------------------------------------------- entrée 12 : cabinets-suite.md (fichier nouveau)
e = P[12]
lignes = e['apres'].split('\n')
assert lignes[49].startswith('- Jusqu\'à la date d\'effet, les liens durent')
assert lignes[52].startswith('- Après son effet, la société du cabinet est « Résiliée »')
assert lignes[63].startswith('  - le départ : sa liste et son e-mail')
assert lignes[65].startswith('  - la concurrence (groupe `concurrence`)')
assert lignes[67].startswith('  - en navigateur (`tests/Browser`)')

# D2 (l. 50) : la lecture seule ne ferme que les gestes que permet un lien fini ; « n'est plus actif » ferme le reste.
lignes[49] = remplacer(
    lignes[49],
    "sa société est en lecture seule pour tout geste du cabinet, ceux que permet un lien fini compris (ci-dessus, "
    "« Seulement ses clients liés »), toute lecture chez un client lui est fermée, et toute garde",
    "sa société est en lecture seule, même pour les gestes que permet un lien fini (ci-dessus, "
    "« Seulement ses clients liés »), et toute garde",
    'D2 l. 50')

# D5 (l. 53) : le passage « Résiliée » est celui qu'écrit la tâche (l. 48).
lignes[52] = remplacer(
    lignes[52],
    "- Après son effet, la société du cabinet est « Résiliée », en lecture seule comme toute société résiliée ;",
    "- Après son effet, la société du cabinet est en lecture seule comme toute société résiliée ;",
    'D5 l. 53')

# D1 (l. 53) : la réactivation attend la fin de la tâche du départ.
lignes[52] = remplacer(
    lignes[52],
    "est refusée tant que la tâche du départ ne l'a pas passée « Résiliée » ou qu'un de ses liens est actif",
    "est refusée tant que la tâche du départ n'est pas finie",
    'D1 l. 53')

# D1 (l. 64) : test de la réactivation.
lignes[63] = remplacer(
    lignes[63],
    "la réactivation refusée avec son message avant le passage « Résiliée » et tant qu'un de ses liens est actif, "
    "puis permise sans aucun lien retrouvé",
    "la réactivation refusée avec son message tant que la tâche n'est pas finie, puis permise sans aucun lien "
    "retrouvé",
    'D1 l. 64')

# D4 (l. 64) : chaque geste que permet un lien fini, un message et un dépôt chez le client.
lignes[63] = remplacer(
    lignes[63],
    "et une facture, une lecture du cabinet chez son client, un paiement noté, un avoir et, sur un dossier au lien "
    "déjà terminé, une note de la répartition permis au dernier instant",
    "et une facture, chaque geste que permet un lien fini, la note de la répartition sur un dossier au lien déjà "
    "terminé, et une lecture, un message et un dépôt du cabinet chez son client permis au dernier instant",
    'D4 l. 64')

# D1 (l. 66) : paire de concurrence de la réactivation.
lignes[65] = remplacer(
    lignes[65],
    "réactivation d'un cabinet parti pendant la tâche du départ, refusée tant qu'un de ses liens est actif, puis "
    "permise",
    "réactivation d'un cabinet parti pendant la tâche du départ, refusée tant que la tâche n'est pas finie, puis "
    "permise",
    'D1 l. 66')

# D6 (l. 68) : le refus de la réactivation a son test en navigateur.
lignes[67] = remplacer(
    lignes[67],
    "de « Quitter PILIQI », et la date d'un départ confirmé",
    "de « Quitter PILIQI » et du refus de la réactivation d'un cabinet dont le départ se termine encore, et la date "
    "d'un départ confirmé",
    'D6 l. 68')

e['apres'] = '\n'.join(lignes)

r = e['raison']
r = remplacer(
    r,
    "Fichier nouveau, suite de cabinets.md (39 989 caractères après le lot,",
    "Fichier nouveau, suite de cabinets.md (39 944 caractères après le lot,",
    'raison 12 taille')
r = remplacer(
    r,
    "sa société est en lecture seule pour tout geste du cabinet, ceux que permet un lien fini compris, toute lecture "
    "chez un client lui est fermée, et toute garde « cabinet actif »",
    "sa société est en lecture seule, même pour les gestes que permet un lien fini, et toute garde « cabinet actif »",
    'raison 12 D2')
r = remplacer(
    r,
    "est refusée tant que la tâche ne l'a pas passée « Résiliée » ou qu'un de ses liens est actif, avec un message en "
    "français (l. 53)",
    "est refusée tant que la tâche du départ n'est pas finie, avec un message en français (l. 53)",
    'raison 12 D1')
r = remplacer(
    r,
    "la réactivation refusée avec son message puis permise sans aucun lien retrouvé, et une facture, une lecture chez "
    "le client, un paiement noté, un avoir et, sur un dossier au lien déjà terminé, une note de la répartition permis "
    "au dernier instant",
    "la réactivation refusée avec son message tant que la tâche n'est pas finie, puis permise sans aucun lien "
    "retrouvé, et une facture, chaque geste que permet un lien fini, la note de la répartition sur un dossier au lien "
    "déjà terminé, et une lecture, un message et un dépôt du cabinet chez son client permis au dernier instant",
    'raison 12 tests')
r = remplacer(
    r,
    "en concurrence (l. 66) : la réactivation pendant la tâche, refusée puis permise,",
    "en concurrence (l. 66) : la réactivation pendant la tâche, refusée tant qu'elle n'est pas finie, puis permise,",
    'raison 12 concurrence')
FIN12 = "Décision technique, sans argent ni droit d'un tiers : aucune question."
assert r.endswith(FIN12)
r += (
    " Lot 2 bis, tour 1 de la vérification : (D1) la réactivation attend la fin de la tâche du départ, et non la "
    "seule fin de ses liens : une tâche tombée en panne après son dernier lien, puis reprise après une réactivation, "
    "repasserait sinon le cabinet « Résiliée » et finirait ses liens neufs ; la fin de la tâche se lit dans la société "
    "du cabinet elle-même ; (D2) la l. 50 ne nomme que les gestes que permet un lien fini : le propriétaire d'un "
    "cabinet qui n'est pas actif garde la fin de ses liens et le retrait de ses invitations et demandes (`cabinets.md` "
    "l. 31, décision de l'éditeur, et l. 35), et « n'est plus actif » ferme déjà toute lecture et tout geste chez un "
    "client (`cabinets.md` l. 35, qui nomme le cabinet parti, D8) ; (D4) le test du lendemain du jour d'effet couvre "
    "chaque geste que permet un lien fini, et un message et un dépôt chez le client ; (D5) la l. 53 ne dit plus la "
    "société « Résiliée » dès l'effet, passage qu'écrit la tâche (l. 48) ; (D6) le refus de la réactivation a son test "
    "en navigateur (l. 68). Décision technique : aucune question.")
e['raison'] = r

# ---------------------------------------------------------------- entrée 22 : isolation-cabinets.md l. 81 (D1, D7)
e = P[22]
e['apres'] = remplacer(
    e['apres'],
    "à toute garde « cabinet actif », pour les refuser au cabinet qui n'est plus actif, et, à la réactivation d'un "
    "cabinet parti, la seule existence d'un de ses liens encore actif, pour la refuser (voir",
    "à toute garde « cabinet actif » (voir",
    'D1 D7 l. 81')
e['raison'] = remplacer(
    e['raison'],
    "Deux lectures sont nommées, comme le veut `isolation-et-lectures.md` l. 57 (lecture limitée aux champs "
    "nécessaires) : la date du départ, lue aussi après son effet par toute naissance d'un lien et toute garde "
    "« cabinet actif » (défaut V7-4 de la vérification du tour 7), et, à la réactivation d'un cabinet parti, la seule "
    "existence d'un de ses liens encore actif, ligne de la société cliente (`isolation-et-lectures.md` l. 46), pour "
    "refuser la réactivation tant que la tâche n'a pas fini ; la partie nouvelle porte sa marque.",
    "Une lecture est nommée, comme le veut `isolation-et-lectures.md` l. 57 (lecture limitée aux champs "
    "nécessaires) : la date du départ, lue aussi après son effet par toute naissance d'un lien et toute garde "
    "« cabinet actif » (défaut V7-4 de la vérification du tour 7) ; la partie nouvelle porte sa marque. Lot 2 bis, "
    "tour 1 de la vérification : (D1) la réactivation d'un cabinet parti attend la fin de la tâche du départ, qu'elle "
    "lit dans la société du cabinet elle-même, sans lecture hors portée : la lecture d'un lien encore actif est "
    "retirée ; (D7) « pour les refuser au cabinet qui n'est plus actif » est retiré, le pronom reprenant aussi la "
    "garde, qui ne se refuse pas.",
    'raison 22')

# ---------------------------------------------------------------- entrée 59 : production-comptable-du-cabinet.md (D3)
e = P[59]
e['apres'] = remplacer(
    e['apres'],
    "sa société passe au même instant en lecture seule : tant qu'elle l'est",
    "sa société est en lecture seule : tant qu'elle l'est",
    'D3')
e['raison'] += (
    " Lot 2 bis, tour 1 de la vérification (D3) : « sa société est en lecture seule », sans « au même instant » : au "
    "départ, le lien finit dans la transaction de la tâche, alors que la lecture seule commence dès la fin du jour "
    "d'effet, que la tâche soit passée ou non (`cabinets-suite.md`, « Départ d'un cabinet »).")

# ---------------------------------------------------------------- entrée 84 : nouveau-piliqi.md (D7)
e = P[84]
e['apres'] = remplacer(
    e['apres'],
    "la maquette n'en gardant qu'une page de refus, en exemple",
    "la maquette ne gardant qu'une page de refus d'un onglet, en exemple",
    'D7 nouveau-piliqi')
e['raison'] += (
    " Lot 2 bis, tour 1 de la vérification (D7) : « la maquette ne gardant qu'une page de refus d'un onglet », le "
    "pronom « en » renvoyant à la barre, qui n'a pas de page de refus.")

# ---------------------------------------------------------------- entrée 5 : cabinets.md l. 35 (D8)
e = P[5]
e['apres'] = remplacer(
    e['apres'],
    "ni suspendu, ni résilié, ni révoqué, ni clos, ni effacé, le seul fait qu'aucun de ses établissements n'est "
    "ouvert ne le rendant jamais inactif",
    "ni suspendu, ni parti, ni résilié, ni révoqué, ni clos, ni effacé, même sans établissement ouvert",
    'D8')
e['raison'] = remplacer(
    e['raison'],
    "Seul le renvoi final change, parce que la l. 31 change (point cb31)",
    "Au lot 2, seul le renvoi final change, parce que la l. 31 change (point cb31)",
    'raison 5')
e['raison'] += (
    " Lot 2 bis, tour 1 de la vérification (D8) : la définition du cabinet actif nomme aussi le cabinet parti, que "
    "`cabinets-suite.md` (« Départ d'un cabinet ») dit n'être plus actif dès la fin du jour d'effet, que la tâche du "
    "départ soit passée ou non, et jusqu'à sa réactivation ; « même sans établissement ouvert » dit en moins de mots "
    "la fin de la définition ; `cabinets.md` passe de 39 989 à 39 944 caractères.")

# ---------------------------------------------------------------- entrée 88 : abonnements.md l. 81 (raison, D1)
e = P[88]
e['raison'] = remplacer(
    e['raison'],
    "est refusée tant que la tâche du départ n'a pas passé sa société « Résiliée » et fini tous ses liens",
    "est refusée tant que la tâche du départ n'est pas finie",
    'raison 88')

with open(os.path.join(BASE, 'avant-correction-tour2', 'chaine', 'sortie-corriger-tour1.json'), 'w', encoding='utf-8') as fh:
    json.dump(P, fh, ensure_ascii=False, indent=1)
    fh.write('\n')
print('entrées :', len(P))
