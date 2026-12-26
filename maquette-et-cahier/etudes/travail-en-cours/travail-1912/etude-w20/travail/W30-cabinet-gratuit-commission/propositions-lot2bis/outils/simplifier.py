"""Simplification du départ d'un cabinet et barre d'onglets d'un dossier selon le rôle (lot 2 bis de W30).

Usage : python3 -I simplifier.py
Lit avant-simplification/proposition.json (copie d'avant, jamais touchée) et la copie des règles au commit 348f0bf0,
puis écrit proposition.json dans le dossier propositions-lot2bis. Chaque remplacement vérifie que le texte remplacé
se lit une seule fois ; sinon le script s'arrête sans rien écrire.
"""
import json
import os
import sys

BASE = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W30-cabinet-gratuit-commission/propositions-lot2bis'
DEPOT = '/tmp/claude-0/s/776445562285/scratchpad/regles-w30'
L2 = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W30-cabinet-gratuit-commission/propositions-lot2'


def lire_json(chemin):
    with open(chemin, encoding='utf-8') as fh:
        return json.load(fh)


def ligne_depot(rel, n):
    with open(os.path.join(DEPOT, rel), encoding='utf-8') as fh:
        return fh.read().split('\n')[n - 1]


def remplacer(texte, ancien, nouveau, quoi):
    if texte.count(ancien) != 1:
        sys.exit(f'{quoi} : le texte à remplacer se lit {texte.count(ancien)} fois')
    return texte.replace(ancien, nouveau)


def couper(texte, debut, fin, quoi, garder_fin=True):
    """Retire de texte la partie qui va de debut (compris) à fin (gardée si garder_fin)."""
    if texte.count(debut) != 1:
        sys.exit(f'{quoi} : le début se lit {texte.count(debut)} fois')
    i = texte.index(debut)
    j = texte.find(fin, i)
    if j < 0:
        sys.exit(f'{quoi} : fin introuvable')
    return texte[:i] + (texte[j:] if garder_fin else texte[j + len(fin):])


P = lire_json(os.path.join(BASE, 'avant-simplification', 'proposition.json'))
TOUR6 = lire_json(os.path.join(L2, 'avant-correction-tour6', 'proposition.json'))
assert len(P) == 89

# ---------------------------------------------------------------- entrée 12 : cabinets-suite.md (fichier nouveau)
e = P[12]
lignes = e['apres'].split('\n')
assert lignes[47].startswith('- Verrous du départ :')
assert lignes[49].startswith('- Jusqu\'à la date d\'effet, les liens durent')
assert lignes[52].startswith('- Après son effet, la société du cabinet est « Résiliée »')
assert lignes[63].startswith('  - le départ : sa liste et son e-mail')
assert lignes[65].startswith('  - la concurrence (groupe `concurrence`)')

lignes[47] = (
    "- Verrous du départ : la naissance d'un lien, par tout chemin, verrouille en partage, après la ligne de la société "
    "cliente (voir `cabinets.md`), celle de la société du cabinet, et relit qu'il est actif (ci-dessous) et la date de "
    "son départ s'il est confirmé et n'a pas encore pris effet ; « Quitter PILIQI », son annulation, la tâche qui "
    "applique le départ et la réactivation la verrouillent en écriture ; cette tâche, qui se reprend toujours jusqu'au "
    "bout, passe la société du cabinet « Résiliée » et rend « Close » ses invitations et demandes ouvertes, puis met fin "
    "à chacun de ses liens encore actifs, chacun dans sa propre transaction, qui verrouille la société cliente, puis le "
    "lien, puis le dossier, et tient son montant à régler, comme toute fin d'un lien, sans toucher aux autres dossiers "
    "(voir « Tables de la base, suite », « Verrous d'un dossier ») (décision de Claude, option recommandée).")

lignes[49] = remplacer(
    lignes[49],
    "; au jour où le départ prend effet, sa société passe en lecture seule et, tant qu'elle l'est, ce qui reste se règle "
    "hors de PILIQI, sans note de répartition ni « À faire »",
    "; dès la fin du jour d'effet, en instants UTC au calendrier du siège, que la tâche du départ soit passée ou non, et "
    "jusqu'à sa réactivation, le cabinet n'est plus actif : sa société est en lecture seule pour tout geste du "
    "cabinet, ceux que permet un lien fini compris (ci-dessus, « Seulement ses clients liés »), toute lecture chez un "
    "client lui est fermée, et toute garde qui lit que le cabinet est actif ou que sa société est en lecture seule, "
    "déclencheur de la répartition compris, lit cette date ; ce qui reste alors se règle hors de "
    "PILIQI, sans note de répartition ni « À faire »",
    'cabinets-suite.md l. 50')

lignes[52] = remplacer(
    lignes[52],
    "et un cabinet réactivé ne retrouve aucun lien (RGPD, art. 28, § 3, g), le montant à régler de ses dossiers se "
    "recalculant à la réactivation",
    "et un cabinet réactivé ne retrouve aucun lien (RGPD, art. 28, § 3, g) : sa réactivation, qui verrouille sa société "
    "en écriture, est refusée tant que la tâche du départ ne l'a pas passée « Résiliée » ou qu'un de ses liens est "
    "actif, avec « Le départ de votre cabinet se termine encore : réessayez dans quelques minutes. », et le montant à "
    "régler de ses dossiers se recalcule à la réactivation",
    'cabinets-suite.md l. 53')

lignes[63] = remplacer(
    lignes[63],
    "chaque lien fini dans sa propre transaction, la tâche arrêtée puis reprise après une réactivation ne finissant que "
    "les liens nés avant le passage « Résiliée », et, entre la réactivation et la reprise, une facture, un message, un "
    "dépôt et une lecture du cabinet sur un lien du départ que la tâche n'a pas encore fini refusés avec le message "
    "d'un lien fini, puis ce lien fini par la tâche, un lien né après la réactivation et ceux d'un cabinet jamais passé "
    "« Résiliée » restant ouverts au cabinet, une écriture de production et une ligne d'« Honoraires à facturer » du "
    "cabinet sur le dossier d'un lien du départ que la tâche n'a pas encore fini refusées, même par une requête forgée, "
    "une réponse du client à une question de ce dossier acceptée tant que ce lien n'est pas fini, et un lien nouveau "
    "avec ce client qui met d'abord fin au lien du départ, puis relie son dossier, sans erreur technique, chaque "
    "invitation et demande « Close » ;",
    "chaque lien fini dans sa propre transaction, la tâche arrêtée puis reprise jusqu'au bout, la réactivation refusée "
    "avec son message avant le passage « Résiliée » et tant qu'un de ses liens est actif, puis permise sans aucun "
    "lien retrouvé, chaque invitation et demande « Close » ;",
    'cabinets-suite.md l. 64 (a)')
lignes[63] = remplacer(
    lignes[63],
    "la naissance refusée par chaque chemin, et une facture du cabinet permise au dernier instant du jour d'effet et "
    "refusée au premier instant du lendemain, la tâche pas encore passée, avec le message de son propre état,",
    "la naissance refusée par chaque chemin, et une facture, une lecture du cabinet chez son client, un paiement noté, "
    "un avoir et, sur un dossier au lien déjà terminé, une note de la répartition permis au dernier instant du jour "
    "d'effet et refusés au premier instant du lendemain, la tâche pas encore passée, la facture avec le message de son "
    "propre état,",
    'cabinets-suite.md l. 64 (b)')

lignes[65] = remplacer(
    lignes[65],
    "réactivation d'un cabinet parti pendant la tâche du départ, puis naissance d'un lien, le lien neuf gardé sans "
    "aucun avis du départ et les liens du départ tous finis, sans interblocage ni écart à la nuit, réactivation d'un "
    "cabinet parti, puis naissance d'un lien nouveau avec un client dont le lien du départ n'est pas encore fini, et "
    "tâche du départ, le lien du départ fini une seule fois, sans interblocage,",
    "réactivation d'un cabinet parti pendant la tâche du départ, refusée tant qu'un de ses liens est actif, puis "
    "permise, sans interblocage ni écart à la nuit,",
    'cabinets-suite.md l. 66 (a)')
lignes[65] = remplacer(
    lignes[65],
    "départ et facture au jour d'effet, la facture émise ou refusée selon l'ordre,",
    "départ et facture au jour d'effet, la facture émise ou refusée selon l'instant où elle est jugée, que la tâche "
    "soit passée ou non,",
    'cabinets-suite.md l. 66 (paire départ et facture)')
lignes[65] = remplacer(
    lignes[65],
    "tâche du départ, dont la transaction commence avant celle de la naissance, et naissance d'un lien, jugée au "
    "dernier instant du jour d'effet, qui tient déjà le verrou partagé de la société du cabinet, ce lien fini par la "
    "tâche, naissance d'un lien dont la transaction commence avant celle du passage « Résiliée » et qui n'obtient le "
    "verrou partagé de la société du cabinet qu'après une réactivation, ce lien gardé par la tâche qui tourne encore,",
    "tâche du départ et naissance d'un lien, jugée au dernier instant du jour d'effet, qui tient déjà le verrou partagé "
    "de la société du cabinet, ce lien fini par la tâche, ou qui ne l'obtient qu'après le passage « Résiliée », "
    "refusée,",
    'cabinets-suite.md l. 66 (b)')
e['apres'] = '\n'.join(lignes)

r = e['raison']
r = couper(r, "; (T4-2) la tâche du départ ne finit que les liens nés avant", "; (T4-3)", 'raison 12, T4-2')
r = remplacer(r, "la réactivation pendant la tâche du départ, désormais « sans interblocage ni écart à la nuit », ",
              "la réactivation pendant la tâche du départ, « sans interblocage ni écart à la nuit », ", 'raison 12, T5-1')
r = couper(r, "; (T5-2) l. 48 : l'instant de la naissance d'un lien", "; (T5-3)", 'raison 12, T5-2')
r = remplacer(r, " ; un client lié après une réactivation ne lit plus d'avis à la naissance, ce que teste déjà la l. 66", "",
              'raison 12, T5-3')
r = couper(r, "(T6-1) l. 48 : un lien né avant le dernier passage", "(T6-5)", 'raison 12, T6-1 et T6-2')
r = couper(r, "; (T6-6) l. 66 : `now()` donne l'heure", "; décisions techniques, sans argent ni droit d'un tiers : aucune question. Tour 7 :",
           'raison 12, T6-6')
i = r.index(" Tour 7 : (T7-4) l. 48 :")
r = r[:i] + (
    " Simplification (décision de Claude) : la fenêtre entre l'effet du départ et le passage de la tâche est supprimée "
    "au lieu d'être réglée clause par clause, ce que les tours 4 à 7 faisaient sans converger. Un seul critère, la date "
    "d'effet (l. 50) : dès la fin du jour d'effet, en instants UTC au calendrier du siège, que la tâche soit passée ou "
    "non, et jusqu'à la réactivation, le cabinet n'est plus actif : sa société est en lecture seule pour tout geste du "
    "cabinet, ceux que permet un lien fini compris, toute lecture chez un client lui est fermée, et toute garde "
    "« cabinet actif », déclencheur de la répartition compris, lit cette date (défaut V7-2 de la vérification du "
    "tour 7). La tâche ne fait que l'écrire dans la base (l. 48) : "
    "« Résiliée », invitations et demandes « Close », puis chacun des liens encore actifs dans sa propre transaction, "
    "l'ordre des verrous gardé ; elle se reprend toujours jusqu'au bout. Aucun lien ne naît pendant la tâche : la "
    "naissance relit sous verrou que le cabinet est actif. La réactivation d'un cabinet parti, qui verrouille sa "
    "société, est refusée tant que la tâche ne l'a pas passée « Résiliée » ou qu'un de ses liens est actif, avec un "
    "message en français (l. 53) : après une réactivation, tout lien est donc neuf, et un cabinet réactivé ne retrouve "
    "aucun lien. C'est l'autre voie que donnait la vérification du tour 3 (V3-2) ; son message est un écran nouveau, "
    "nommé dans `nouveau-piliqi.md` parmi les écrans qui attendent leur image. Sont retirés : l'instant de la naissance "
    "d'un lien et celui du passage « Résiliée », la règle qui fermait au cabinet un lien né avant le dernier passage, "
    "la naissance d'un lien nouveau qui mettait d'abord fin au lien du départ, « un lien né après une réactivation "
    "n'est jamais touché », la tâche arrêtée puis reprise après une réactivation, et leurs tests (l. 64 et 66) ; les "
    "défauts V7-1, V7-3 et V7-5 n'ont plus d'objet. Gardés : l'avis à la naissance d'un lien, dû seulement pour un "
    "départ confirmé qui n'a pas encore pris effet (T5-3), le verrou `FOR NO KEY UPDATE` de la société du cabinet "
    "(T5-1) et l'ordre des verrous avec l'invitation et la demande (T6-5). La révocation et la radiation du cabinet "
    "n'utilisaient rien du mécanisme retiré : une société révoquée ne se réactive jamais. Tests au départ (l. 64) : la "
    "tâche reprise jusqu'au bout, la réactivation refusée avec son message puis permise sans aucun lien retrouvé, et "
    "une facture, une lecture chez le client, un paiement noté, un avoir et, sur un dossier au lien déjà terminé, une "
    "note de la répartition permis au dernier instant du jour d'effet et refusés au premier instant du lendemain, la "
    "tâche pas encore passée ; en concurrence (l. 66) : la réactivation pendant la tâche, refusée puis permise, sans "
    "interblocage ni écart à la nuit, et la naissance qui tient déjà le verrou partagé, finie par la tâche, ou qui ne "
    "l'obtient qu'après le passage, refusée, et la paire « départ et facture au jour d'effet », la facture émise ou "
    "refusée selon l'instant où elle est jugée, que la tâche soit passée ou non. Décision "
    "technique, sans argent ni droit d'un tiers : aucune question.")
e['raison'] = r

# ---------------------------------------------------------------- entrée 26 : tables-de-la-base-suite.md (fichier nouveau)
e = P[26]
lignes = e['apres'].split('\n')
assert lignes[15].startswith('- Dossier au lien terminé :')
assert lignes[22].startswith('- Répartition d\'une provision non imputée')
assert lignes[26].startswith('- Instants du départ d\'un cabinet :')
assert lignes[27] == ''
lignes[15] = remplacer(
    lignes[15],
    " ; il refuse de même ces écritures, avec les mêmes exceptions, hors celles d'un compte de la société cliente, pour "
    "un dossier encore lié dont le lien est né avant le dernier passage « Résiliée » de la société du cabinet, d'après "
    "l'instant de la naissance de ce lien que le dossier recopie (ci-dessous, « Instants du départ d'un cabinet ») "
    "(décision de Claude, option recommandée ; dossier d'un lien du départ : décision de Claude).",
    " (décision de Claude, option recommandée).",
    'tables-de-la-base-suite.md l. 16')
lignes[22] = remplacer(
    lignes[22],
    "quand la société du cabinet ou l'établissement de l'acompte est en lecture seule,",
    "quand la société du cabinet ou l'établissement de l'acompte est en lecture seule, départ du cabinet ayant pris "
    "effet compris (voir `cabinets-suite.md`, « Départ d'un cabinet »),",
    'tables-de-la-base-suite.md l. 23')
del lignes[26]
e['apres'] = '\n'.join(lignes)

r = e['raison']
r = couper(r, "; (T5-2) « Instants du départ d'un cabinet », ajouté", " Tour 6 :", 'raison 26, T5-2')
r = remplacer(r, "décision technique, sans argent ni droit d'un tiers : aucune question ; les paires de concurrence sont dans "
                 "`cabinets-suite.md` (« Tests »)  Tour 6 :",
              "décision technique, sans argent ni droit d'un tiers : aucune question ; les paires de concurrence sont dans "
              "`cabinets-suite.md` (« Tests »). Tour 6 :", 'raison 26, fin du tour 5')
r = couper(r, "; (T6-3) l. 27 : les deux instants", " Tour 7 :", 'raison 26, T6-3 et T6-1')
r = remplacer(r, "l'ordre de la ligne l'exclut ; décision technique, sans argent ni droit d'un tiers : aucune question  Tour 7 :",
              "l'ordre de la ligne l'exclut ; décision technique, sans argent ni droit d'un tiers : aucune question. Tour 7 :",
              'raison 26, fin du tour 6')
i = r.index(" Tour 7 : (T7-2) l. 16 :")
r = r[:i] + (
    " Simplification (décision de Claude) : la puce « Instants du départ d'un cabinet » (instant du dernier passage "
    "« Résiliée » sur la société du cabinet, instant de la naissance de chaque lien, copie de cet instant sur le "
    "dossier, leurs contraintes, leurs déclencheurs et leurs tests) et la clause du déclencheur « Dossier au lien "
    "terminé » sur un dossier encore lié né avant le dernier passage sont retirées avec la fenêtre du départ qu'elles "
    "servaient (voir la raison de `cabinets-suite.md`) : la tâche du départ finit chacun des liens encore actifs, aucun "
    "lien ne naît pendant qu'elle tourne et la réactivation attend qu'elle ait fini ; les défauts V7-1 et V7-3 de la "
    "vérification du tour 7 n'ont plus d'objet. Le déclencheur de la répartition (l. 23) lit la lecture seule de la "
    "société du cabinet dès la fin du jour d'effet de son départ, que la tâche soit passée ou non (défaut V7-2). Le "
    "fichier passe de 27 à 26 lignes : c'est un fichier nouveau, aucun numéro de ligne d'un fichier existant ne bouge. "
    "Décision technique, sans argent ni droit d'un tiers : aucune question.")
e['raison'] = r

# ---------------------------------------------------------------- entrée 16 : isolation-cabinets.md l. 39
e = P[16]
e['apres'] = remplacer(
    e['apres'],
    " et l'instant de la naissance de ce lien (voir « Tables de la base, suite », « Instants du départ d'un cabinet »), "
    "relus dans le cabinet",
    ", relu dans le cabinet",
    'isolation-cabinets.md l. 39')
assert e['apres'] == TOUR6[16]['apres']
i = e['raison'].index(" Tour 6 : (T6-1, T6-4)")
e['raison'] = e['raison'][:i] + (
    " Simplification (décision de Claude) : l'instant de la naissance du lien, que la garde lisait depuis le tour 6 "
    "pour fermer au cabinet réactivé un lien du départ, est retiré avec ce mécanisme (voir la raison de "
    "`cabinets-suite.md`) : la garde ne lit plus, de la ligne du lien, que son état ; la ligne revient au texte d'avant "
    "le tour 6. Décision technique : aucune question.")

# ---------------------------------------------------------------- entrée 22 : isolation-cabinets.md l. 81
e = P[22]
base22 = TOUR6[22]['apres']
e['apres'] = remplacer(
    base22,
    "pour le prévenir à la naissance du lien (départ et client prévenu : décision de Claude, option recommandée).",
    "pour le prévenir à la naissance du lien ; cette date, même après l'effet du départ, à toute naissance d'un lien et "
    "à toute garde « cabinet actif », pour les refuser au cabinet qui n'est plus actif, et, à la réactivation d'un "
    "cabinet parti, la seule existence d'un de ses liens encore actif, pour la refuser (voir `cabinets-suite.md`, "
    "« Départ d'un cabinet ») (départ et client prévenu : décision de Claude, option recommandée ; lectures après "
    "l'effet du départ : décision de Claude).",
    'isolation-cabinets.md l. 81')
i = e['raison'].index(" Tour 6 : (T6-4)")
e['raison'] = e['raison'][:i] + (
    " Simplification (décision de Claude) : l'instant de la naissance de chaque lien, que lisait la tâche du départ, et "
    "les deux instants que lisait la naissance d'un lien nouveau après une réactivation sont retirés avec la fenêtre du "
    "départ (voir la raison de `cabinets-suite.md`) : la tâche finit chacun des liens encore actifs. Deux lectures sont "
    "nommées, comme le veut `isolation-et-lectures.md` l. 57 (lecture limitée aux champs nécessaires) : la date du "
    "départ, lue aussi après son effet par toute naissance d'un lien et toute garde « cabinet actif » (défaut V7-4 de "
    "la vérification du tour 7), et, à la réactivation d'un cabinet parti, la seule existence d'un de ses liens encore "
    "actif, ligne de la société cliente (`isolation-et-lectures.md` l. 46), pour refuser la réactivation tant que la "
    "tâche n'a pas fini ; la partie nouvelle porte sa marque. Décision technique : aucune question.")

# ---------------------------------------------------------------- entrée 84 : nouveau-piliqi.md, fin
e = P[84]
e['apres'] = remplacer(
    e['apres'],
    "- Écrans du cabinet seulement avec ses clients liés en attente d'image :",
    "- Écrans du cabinet en attente d'image :",
    'nouveau-piliqi.md fin (titre)')
e['apres'] = remplacer(
    e['apres'],
    ", et « Effacer maintenant » d'un cabinet parti : aucun ne se code avant son image acceptée par l'éditeur.",
    ", « Effacer maintenant » d'un cabinet parti, le refus de la réactivation d'un cabinet dont le départ se termine "
    "encore et la barre d'onglets d'un dossier selon le rôle du membre, la maquette n'en gardant qu'une page de refus, "
    "en exemple (barre selon le rôle et page de refus gardée : décision de Claude) : aucun ne se code avant son image "
    "acceptée par l'éditeur.",
    'nouveau-piliqi.md fin (liste)')
e['raison'] += (
    " Simplification (décision de Claude) : la liste nomme aussi le refus de la réactivation d'un cabinet dont le départ "
    "se termine encore, message nouveau de `cabinets-suite.md` (« Départ d'un cabinet »), et la barre d'onglets d'un "
    "dossier selon le rôle du membre (`missions-du-cabinet.md` l. 15, question QW26 de l'étude des écrans, laissée au "
    "choix de Claude) : les pages de refus d'un onglet dessinées pour chaque rôle se retirent de la maquette, une seule "
    "gardée en exemple ; le titre dit « Écrans du cabinet », la liste nommant maintenant des écrans qui ne tiennent pas "
    "aux seuls clients liés ; la barre selon le rôle et la page de refus gardée portent leur marque. Protocole de "
    "rigueur, n° 8.")

# ---------------------------------------------------------------- entrées 87 et 88 retirées
assert P[87]['fichier'] == '.claude/rules/isolation-et-lectures.md' and P[87]['ligne'] == 51
assert P[88]['fichier'] == '.claude/rules/isolation-cabinets.md' and P[88]['ligne'] == 44
del P[88]
del P[87]

# ---------------------------------------------------------------- entrée nouvelle : missions-du-cabinet.md l. 15
avant15 = ligne_depot('.claude/rules/missions-du-cabinet.md', 15)
apres15 = remplacer(
    avant15,
    "sont dans la barre d'onglets de chaque dossier, pour chaque membre qui ouvre le dossier, à leur place de l'écran "
    "du modèle (après « Contrôles », avant « Mission »), sauf celle d'un dossier au régime de la déclaration contrôlée, "
    "qui garde la barre du modèle (« Recettes et dépenses », « Déclaration ») ; leur page ne s'ouvre qu'aux rôles qui "
    "les lisent (voir « Équipe et dossiers du cabinet ») : « Paie et DSN » au gestionnaire de paie et au signataire, "
    "« Juridique » au juriste et au signataire, « Conseil et IS » aux rôles qui tiennent la comptabilité du dossier ; à "
    "un autre rôle, la page dit seulement « Cette page n'est pas ouverte à votre compte. », sans rien lire du client ; "
    "et seulement quand la lettre de mission signée prévoit la mission et, pour un client lié, quand il accorde le "
    "partage correspondant (paie, juridique). Sinon l'onglet dit ce qui manque,",
    "sont dans la barre d'onglets du dossier, à leur place de l'écran du modèle (après « Contrôles », avant "
    "« Mission »), sauf celle d'un dossier au régime de la déclaration contrôlée, qui garde la barre du modèle "
    "(« Recettes et dépenses », « Déclaration ») ; dans cette barre, un membre ne voit que les onglets que son rôle "
    "ouvre (voir « Équipe et dossiers du cabinet »), « Paie et DSN » au gestionnaire de paie et au signataire, "
    "« Juridique » au juriste et au signataire, « Conseil et IS » aux rôles qui tiennent la comptabilité du dossier, "
    "et le propriétaire du cabinet ceux qu'il lit (ci-dessous) ; l'adresse d'un onglet tapée à la main par un autre rôle ouvre seulement "
    "« Cette page n'est pas ouverte à votre compte. » (voir « Écrans »), sans rien lire du client (barre selon le rôle : "
    "décision de Claude) ; leur page ne s'ouvre que quand la lettre de mission signée prévoit la mission et, pour un "
    "client lié, quand il accorde le partage correspondant (paie, juridique). Sinon l'onglet, montré aux rôles qui le "
    "liraient, dit ce qui manque,",
    'missions-du-cabinet.md l. 15')
P.append({
    'fichier': '.claude/rules/missions-du-cabinet.md',
    'ligne': 15,
    'avant': avant15,
    'apres': apres15,
    'raison': (
        "Simplification, onglets du dossier (question QW26 de l'étude des écrans, l'éditeur ayant laissé le choix à "
        "Claude ; décision de Claude) : un membre ne voit dans la barre d'onglets d'un dossier que les onglets que son "
        "rôle ouvre, comme un geste que son rôle n'ouvre pas ne lui est pas offert (`equipe-du-cabinet.md` l. 48) et "
        "comme un bouton suit la garde de son geste (`ecrans.md` l. 80) ; un juriste ou un gestionnaire de paie seul "
        "n'y voit donc que son onglet (`equipe-du-cabinet.md` l. 25). L'adresse d'un onglet tapée à la main par un "
        "autre rôle ouvre « Cette page n'est pas ouverte à votre compte. », la page d'un écran de l'espace courant que "
        "le compte n'a pas (`ecrans.md` l. 71, inchangée). L'onglet d'une mission que la lettre de mission ne prévoit "
        "pas, ou d'un partage que le client n'accorde pas, reste montré, comme aujourd'hui, aux rôles qui le liraient, "
        "avec sa page qui dit ce qui manque ; le propriétaire du cabinet sans rôle garde ce qu'il lit (« et le "
        "propriétaire du cabinet ceux qu'il lit (ci-dessous) », et la dernière phrase de la ligne, inchangée). La marque « barre "
        "selon le rôle : décision de Claude » porte sur la seule part changée ; le début et la fin de la ligne gardent "
        "les leurs. Aucune autre ligne de règle ne disait le contraire : « Cette page n'est pas ouverte à votre "
        "compte. » et « onglet » ont été cherchés dans tous les fichiers de règles ; les autres lignes qui parlent d'un "
        "onglet du dossier (`equipe-du-cabinet.md` l. 44 et 64, `isolation-cabinets.md` l. 27 et 40, "
        "`echanges-cabinet-client.md` l. 25) disent ce qu'il lit ou où mène une carte, jamais qu'un rôle voit un onglet "
        "qu'il n'ouvre pas ; `missions-du-cabinet.md` l. 50 parle du menu de l'espace du cabinet, déjà limité aux dossiers où le membre est juriste ou signataire. "
        "La barre selon le rôle est nommée dans `nouveau-piliqi.md` parmi les écrans qui attendent leur image. "
        "Décision d'écran, sans argent ni droit d'un tiers : aucune question à l'éditeur."),
    'questions': [],
})

# ---------------------------------------------------------------- entrée nouvelle : abonnements.md l. 81
avant81 = ligne_depot('.claude/rules/abonnements.md', 81)
apres81 = remplacer(
    avant81,
    "crée une autre société (voir « Inscription et vérification de la société », « Vérification de la société ») "
    "(décision de l'éditeur, précisée par Claude, option recommandée).",
    "crée une autre société (voir « Inscription et vérification de la société », « Vérification de la société ») ; un "
    "cabinet parti, seulement une fois son départ terminé (voir `cabinets-suite.md`, « Départ d'un cabinet ») "
    "(décision de l'éditeur, précisée par Claude, option recommandée ; cabinet parti : décision de Claude).",
    'abonnements.md l. 81')
P.append({
    'fichier': '.claude/rules/abonnements.md',
    'ligne': 81,
    'avant': avant81,
    'apres': apres81,
    'raison': (
        "Simplification du départ d'un cabinet (décision de Claude) : la réactivation d'un cabinet parti est refusée "
        "tant que la tâche du départ n'a pas passé sa société « Résiliée » et fini tous ses liens (`cabinets-suite.md`, "
        "« Départ d'un cabinet ») ; la ligne disait sans réserve « reprend son abonnement le jour même » : un court "
        "renvoi le dit pour le cabinet parti, qui se réactive le même jour une fois son départ terminé. La décision de "
        "l'éditeur de la ligne ne change pas et garde sa marque ; la partie nouvelle porte la sienne. Décision "
        "technique, sans argent ni droit d'un tiers : aucune question."),
    'questions': [],
})

with open(os.path.join(BASE, 'proposition.json'), 'w', encoding='utf-8') as fh:
    json.dump(P, fh, ensure_ascii=False, indent=1)
    fh.write('\n')
print('entrées :', len(P))
