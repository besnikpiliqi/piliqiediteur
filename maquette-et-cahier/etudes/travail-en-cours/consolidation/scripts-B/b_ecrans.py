import sys
sys.path.insert(0, "/tmp/claude-0/s/776445562285/scratchpad/consolidation/scripts-B")
from lib import construire, lire, mention, add_mention, sub

NOM = "ecrans.md"
A = lire(NOM)
L = lambda n: A[n - 1]

ops = {}

# S254 : l'image pour l'aspect, les règles pour le reste
ops[15] = ("repl", [add_mention(sub(L(15), [(
    "l'écran ne se code qu'une fois son image acceptée, et comme elle.",
    "l'écran ne se code qu'une fois son image acceptée, et comme elle pour son aspect, et comme les règles pour le reste (`nouveau-piliqi.md`, « Zéro erreur »).")]),
    mention(["S254"]))], ["S254"], "rien : l'écran suit toujours son image pour son aspect")
ops[18] = ("repl", [add_mention(sub(L(18), [(
    "chaque écran se code comme sa dernière image acceptée.",
    "chaque écran se code comme sa dernière image acceptée pour son aspect, et comme les règles pour le reste (`nouveau-piliqi.md`, « Zéro erreur »).")]),
    mention(["S254"]))], ["S254"], "rien : l'écran suit toujours sa dernière image pour son aspect")

# S241 : gestes qui attendent le serveur
ops[28] = ("repl", ["  - Seuls les gestes qui demandent des données que la page n'a pas attendent le serveur (une autre période d'une liste, "
    "une recherche dans toutes les périodes) ; au tableau de bord, la période, l'établissement, la comparaison et l'ajout d'un "
    "graphique se font dans le navigateur (voir « Vendeurs et tableau de bord ») " + mention(["S241"]) + "."],
    ["S241"], "« période, établissement, comparaison, graphique ajouté » qui attendaient le serveur au tableau de bord")

# S273 : retour après l'enregistrement
ops[31] = ("repl", ["  - Après l'enregistrement d'un formulaire de création ou de modification ouvert en page entière, l'écran revient à la "
    "liste de la ressource ; une fenêtre ouverte depuis un autre écran rend à cet écran, le geste fait ; la caisse reste sur la "
    "vente suivante " + mention(["S273"]) + "."],
    ["S273"], "« après chaque enregistrement » sans exception")

# S240 : une liste se lit par pages de la base
ops[33] = ("repl", ["  - Une liste se lit par pages de la base (25 lignes par défaut, 50 au plus), triée, filtrée et cherchée par ses index, "
    "pour sa période, le mois en cours au départ ; changer de page, trier, filtrer ou chercher demande la page suivante au serveur "
    "sans rien enregistrer ; seuls les gestes qui ne changent que l'affichage des lignes déjà dans la page (déplier, « Voir les "
    "chiffres ») n'appellent jamais le serveur. Les compteurs et le pied (« de 1 à 25 sur N ») se comptent par la base sur ses "
    "index (ci-dessous, « Compteurs d'une liste ») " + mention(["S240"]) + "."],
    ["S240"], "le chargement de toutes les lignes de la période dans la page, et le filtre, le tri, la recherche et les pages sans appel au serveur")

# S275 : rythme de la cloche
ops[52] = ("repl", ["    - la page regarde au rythme de la cloche, 30 secondes, réglable par l'éditeur seul dans la configuration (entre 15 "
    "et 120 secondes), sans service extérieur " + mention(["S275"]) + " ;"],
    ["S275"], "« réglable » sans dire par qui ni dans quelles bornes")

# S243 (et S257, branchement par clé restreinte) : form-action
ops[56] = ("repl", ["  - Aucun formulaire ne part vers un autre site, et aucune page n'élargit `form-action` dans sa politique de contenu, "
    "sauf la page qui en a besoin pour un service extérieur que l'éditeur a accepté (`outillage.md`), inscrit ici un par un : "
    "SUPER PDP (l'origine de sa page d'autorisation, relevée dans sa documentation au lot qui code la connexion, jamais devinée), "
    "sur la seule page qui la connecte, où `form-action` vaut `'self'` et ce site ; partout ailleurs, `'self'`. Stripe n'y est "
    "pas : son compte se branche par une clé collée dans PILIQI, sans formulaire vers son site (voir « Intégrations et paiement "
    "en ligne »). Le passage au paiement n'est pas un formulaire : la page du lien porte un lien « Payer » vers "
    "`/payer/<uuid public>.<secret>/passage`, qui reprend un passage encore ouvert ou en crée un, puis redirige (303) vers la "
    "page de Stripe ; ce lien n'écrit qu'un passage, rejoué sans effet tant qu'il est ouvert. Chaque redirection a son test en "
    "navigateur, sous Chromium " + mention(["S243", "S257"], editeur=True) + "."],
    ["S243", "S257"], "« aucun aujourd'hui » : SUPER PDP est accepté ; la redirection qui suit la connexion n'est plus cassée par `form-action 'self'`")

# S251 : le paiement en ligne est accepté
ops[96] = ("repl", [add_mention(sub(L(96), [(
    "    - Si le paiement en ligne est accepté, « Paiement en ligne » du panneau", "    - « Paiement en ligne » du panneau")]),
    mention(["S251"]))], ["S251"], "« Si le paiement en ligne est accepté »")

# S250 : pas d'API
ops[102] = ("repl", [add_mention(sub(L(102), [(
    "« Données personnelles », « API et webhooks », « Abonnement »", "« Données personnelles », « Abonnement »")]),
    mention(["S250"]))], ["S250"], "l'entrée « API et webhooks » du menu")

construire(NOM, ops)
