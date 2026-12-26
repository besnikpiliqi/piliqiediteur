import sys
sys.path.insert(0, "/tmp/claude-0/s/776445562285/scratchpad/consolidation/scripts-B")
from lib import construire, lire, mention, add_mention, sub

NOM = "nouveau-piliqi.md"
A = lire(NOM)
L = lambda n: A[n - 1]
ops = {}
apres = {}

# S249 : relevé des lots avant le code
apres[30] = [([
    "- Relevé des lots : avant « commence à créer le code », un relevé des lots (`cahier/5-plan-de-construction.md`, partie 4, "
    "refaite une fois) range chaque section de chaque fichier de règles dans un lot, retire L81 (API refusée), réécrit L82 (compte "
    "Stripe de la société, Stripe seul) et L83 (quatre formules, options, factures comptées, paiement à l'année), et ajoute les lots "
    "qui manquent, au moins : tables de totaux et vérification de chaque nuit ; comptabilité générale de la société (journaux, "
    "écritures générées, clôture, comptes annuels, FEC) ; factures répétées et bon de livraison ; déclinaisons par modèle et remise "
    "de fidélité ; rapprochement des achats et de la banque ; commandes aux fournisseurs ; barème kilométrique et notes de frais ; "
    "pages d'aide et « Écrire à l'éditeur » ; compteurs des listes ; page de l'état du service, hébergement chez Scaleway et test de "
    "restauration trimestriel ; passage sous faketime aux changements d'heure et d'année ; rapports exportables ; réservation non "
    "honorée ; éco-contribution et copie privée ; garantie légale de conformité sur le ticket ; devis signé hors de l'établissement "
    "et rétractation ; registre des métaux précieux et fiche individuelle de police ; procédures à l'écran de l'éditeur. Ensuite, le "
    "plan de chaque lot, écrit à son début, couvre tout son thème et les règles écrites depuis ce relevé ; « le plan » de `CLAUDE.md` "
    "et de `organisation-du-travail.md` est ce plan de chaque lot " + mention(["S249"]) + "."
], ["S249"])]

# S254 : une seule ligne « Zéro erreur » (l. 35 et l. 41)
ops[35] = ("repl", [(
    "- Zéro erreur (décisions de l'éditeur du 14/12/2026 et du 19/12/2026) : le zéro erreur vaut pour le code, pas pour la "
    "maquette ; le code se prévoit pour le vrai logiciel et s'écrit sans aucun problème. Les écrans servent à l'éditeur pour voir à "
    "quoi PILIQI ressemble, et une erreur dans la maquette n'est pas grave : ne s'y corrige que ce qui changerait le code (une "
    "règle, une fonction, un droit, une mention, une façon de calculer) ou une erreur visible sur un seul écran ; les données "
    "d'exemple (montants, dates, noms, numéros, historiques) ne s'accordent pas d'une page à l'autre. Façon de faire (décision de "
    "Claude) : le code prend des images l'aspect des écrans (disposition, éléments, gestes) et des règles tout le reste ; quand une "
    "image et une règle diffèrent, il suit la règle ; un écran venu de la maquette unique, gardé tel quel, a sa page à part "
    "(`images-module-1d/`), que le code suit ; les contrôles de la maquette qui ne vérifient que l'accord des données d'exemple ne "
    "bloquent rien ; une image se refait pour un écran nouveau ou changé, pas pour une seule correction de couleur "
    + mention(["S254"]) + ".", [35], [41])],
    ["S254"],
    "« le code suit les images », la correction de toute la maquette avant le code, données d'exemple comprises, et ses façons de "
    "faire (vérification de toutes les pages, contrôle automatique de chaque sorte d'erreur, copie vérifiée comme sa source, compte "
    "de chaque contrôle à l'éditeur)")
ops[41] = ("drop", ["S254"], None, "« Elle remplace la l. 35 pour les données d'exemple » : les deux lignes n'en font plus qu'une")

construire(NOM, ops, apres)
