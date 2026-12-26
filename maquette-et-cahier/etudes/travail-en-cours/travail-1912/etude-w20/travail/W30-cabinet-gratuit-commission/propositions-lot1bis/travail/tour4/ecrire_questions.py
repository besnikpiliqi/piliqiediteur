"""Tour 4 : réécrit questions-lot1bis.md (défauts D1, D2, D4 et D5).

Les lignes gardées telles quelles se reprennent de l'ancien fichier par leur numéro ; le reste est écrit ici.
Usage : python3 -I ecrire_questions.py ANCIEN NOUVEAU
"""
import sys

ANCIEN, NOUVEAU = sys.argv[1], sys.argv[2]
L = open(ANCIEN, encoding='utf-8').read().split('\n')


def g(n):
    """Ligne n de l'ancien fichier (numérotée à partir de 1)."""
    return L[n - 1]


# Contrôle des lignes reprises : chacune commence comme attendu.
ATTENDU = {
    1: '# W30 · lot 1 bis', 3: "L'éditeur a tranché", 5: 'Deux questions n', 7: '### QW30-6 bis',
    9: '**Le fait.**', 11: '**1. La TVA du total.**', 13: '- En métropole et en Corse', 14: "- Là où il n'y a pas",
    15: '- En Guadeloupe', 16: '  - 9 paiements', 17: '  - 20 paiements', 19: 'La règle générale',
    30: '**2. Le montant de chaque ligne', 32: '- Exemple : 2 paiements', 33: '- Arrondir chaque ligne',
    36: 'Ce que disent les textes', 38: '- Aucun contrôle publié', 39: '- La norme française', 40: '- La liste officielle',
    41: '- Aucun texte lu', 46: '- Chaque ligne garde', 47: '- La facture elle-même', 48: '- La facture se dit',
    50: '**Le risque.**', 52: '- Les données de chaque facture', 53: '- Pour les lignes', 54: "- Avant d'écrire le code",
    79: '### QW30-7 bis', 81: '**Le fait.**', 83: '**Ce que fait Claude', 85: '- PILIQI voit', 86: '- Deux opérateurs',
    87: '- Sa TVA se tire', 88: '- Un remboursement ne figure', 89: "- La société reçoit", 90: '- Si le remboursement',
    92: '**La TVA de chaque avoir', 94: '- premier avoir', 95: '- second avoir', 97: 'Les deux avoirs rendent',
    99: '**Les comptes de la société', 101: '**Options.**', 103: '- **a) (recommandée)** Un avoir', 104: '- **b)**',
    105: '- **c)** Pas d', 106: '- **d) (recommandée en cas de refus', 107: '  - ses lignes', 108: '  - pour sa TVA',
    109: '  - des avoirs « stricts »', 111: '(Textes : CIBS',
}
for n, debut in ATTENDU.items():
    assert g(n).startswith(debut), (n, g(n)[:60])
assert len(L) == 112 and L[111] == ''


def remplacer(ligne, vieux, neuf):
    assert ligne.count(vieux) == 1, (vieux, ligne[:80])
    return ligne.replace(vieux, neuf)


sortie = [
    g(1), '', g(3), '', g(5), '', g(7), '', g(9), '', g(11), '', g(13), g(14), g(15), g(16), g(17), '', g(19), '',
    "**Qui prend ce centime.** La facture doit dire un HT et une TVA dont la somme fait exactement ce que Stripe a "
    "retenu. Deux partages ne s'écartent que d'un centime du calcul sur le HT : pour 1,98 €, 1,82 € HT + 0,16 € ou "
    "1,83 € HT + 0,15 € ; pour 4,40 €, 4,05 € HT + 0,35 € ou 4,06 € HT + 0,34 €.",
    '',
    "- L'option a, recommandée, prend toujours le partage où le centime est à votre charge : le HT est le plus haut "
    "dont la somme avec sa TVA calculée ne dépasse pas ce que Stripe a retenu, et la TVA est le reste, un centime "
    "au-dessus du calcul sur le HT. 1,98 € = 1,82 € HT + 0,16 € ; 4,40 € = 4,05 € HT + 0,35 €. Le centime est pris "
    "sur votre HT, jamais sur la société.",
    "- L'option e prend la TVA que contient la somme payée, arrondie au plus près : 0,16 € pour 1,98 € "
    "(1,98 € × 8,5 ÷ 108,5 = 0,155 €), mais 0,34 € pour 4,40 € (0,3447 €). Le centime tombe alors tantôt sur vous "
    "(1,98 €), tantôt dans votre HT (4,40 € = 4,06 € HT + 0,34 €) : à 8,5 %, il reste dans votre HT un peu plus "
    "d'une fois sur deux (53 % des totaux sans HT juste).",
    "- Quand un HT juste existe, les deux options le prennent. Sans HT juste, elles font encore la même facture dans "
    "3 687 des 7 834 totaux à 8,5 % (de 1 à 100 000 paiements). Aucune ne tient la règle stricte : un refus du portail "
    "public ou d'une plateforme les toucherait de la même façon.",
    '',
    "**La TVA écrite et la déduction de la société.** Pour un prix convenu TTC, le BOFiP donne pour base le prix "
    "diminué de la taxe, sans dire dans quel sens arrondir. Les deux options écrivent souvent un peu plus de TVA que "
    "n'en contient le prix. À 8,5 %, de 1 à 100 000 paiements : l'option a dans 53 917 totaux, d'au plus "
    "0,54 centime (4,40 € : 0,35 € pour 0,3447 €) ; l'option e dans 49 770 totaux, d'au plus 0,50 centime "
    "(1,98 € : 0,16 € pour 0,1551 €). À 20 %, toutes deux dans 33 334 totaux, d'au plus un tiers de centime. Vous "
    "reversez la TVA écrite, puisqu'elle est due. La société la déduit ; mais la Cour de justice de l'Union ne lui "
    "ouvre la déduction que de la taxe due sur l'opération, pas de celle qui n'est due que parce qu'elle est écrite, "
    "et laisse à chaque État la manière d'arrondir. Claude vérifie avant le code que la société peut déduire la TVA "
    "écrite. La question se pose presque à l'identique pour les deux options : elle ne les départage pas.",
    '',
    g(30), '', g(32), g(33),
    "- L'écart d'une ligne reste toujours sous 1,6 centime, prouvé par le calcul. Au prix de 0,22 €, il ne dépasse "
    "pas 0,67 centime à 20 % et 0,72 centime à 8,5 %. Dans un mois à deux prix (un nouveau prix, ou un forfait "
    "propre, en cours de mois), il est allé jusqu'à 1,27 centime dans les essais.",
    '', g(36), '', g(38), g(39), g(40), g(41), '',
    "**Ce que fait Claude en attendant (option a).**",
    '',
    "- Pour chaque taux, le HT est le plus haut dont la somme avec sa TVA calculée ne dépasse pas ce que Stripe a "
    "retenu, et la TVA est le reste : le HT juste quand il existe, sinon un centime de TVA de plus, à votre charge. "
    "Le prix convenu est TTC, et la base de la TVA est ce prix diminué de la taxe (BOFiP, BOI-TVA-BASE-10-20-20, "
    "§ 30). Cette TVA diffère de moins d'un centime de HT × taux, et la TVA écrite sur une facture est due.",
    g(46), g(47), g(48), '', g(50), '', g(52),
    "- Les deux tableaux cochent la règle stricte pour les données envoyées au portail public. S'il l'applique, ces "
    "mois-là ne passeraient qu'avec l'option b (deux factures) ; un avoir refusé ne serait pas émis et suivrait "
    "l'option c de QW30-7 bis (option d).",
    g(53), g(54), '',
    '**Options.**',
    '',
    "- **a) (recommandée)** Une seule facture par mois. Le HT est le plus haut qui ne fait pas dépasser la somme "
    "retenue, et la TVA est le reste : le HT juste quand il existe ; sinon la TVA est un centime au-dessus du calcul "
    "sur le HT, dans la tolérance du profil étendu, et ce centime est toujours à votre charge. Chaque ligne a le prix "
    "unitaire exact, et son montant se tire du HT par cumul. Si le portail public, SUPER PDP ou la plateforme de la "
    "société refuse l'un de ces écarts, Claude ne choisit pas seul : il revient vers vous avant d'écrire le code, sans "
    "jamais rembourser ni écrire de montant de l'arrondi.",
    "- **b)** Comme a, mais vous acceptez dès maintenant qu'en cas de refus de la TVA du total, ces mois-là, PILIQI "
    "fasse deux factures au lieu d'une, chacune avec un total qui tombe juste. Cela s'écarte de « une facture par "
    "mois », que vous avez décidé, et ne règle que la TVA du total : pour les lignes, elle suit a ou d. Exemple : les "
    "9 paiements deviennent 4 paiements (0,88 € = 0,81 € HT + 0,07 €) et 5 paiements (1,10 € = 1,01 € HT + 0,09 €). "
    "Avec 0,22 €, ce partage est toujours possible, aux taux d'aujourd'hui comme à 21 %, 9 % ou 10 %. Avec certains "
    "forfaits propres, il ne l'est pas : leur prix se vérifierait quand on le fixe, et à chaque changement légal du "
    "taux (détail dans « Textes »).",
    "- **c)** Facturer un centime de plus et écrire −0,01 € dans le « montant de l'arrondi ». Écartée : une facture "
    "déjà payée doit dire payé exactement son total, ce que ce montant empêche ; un centime resterait dans les comptes "
    "de la société ; et l'annexe de la norme française note que ce mécanisme n'est pas appliqué en France. Le centime "
    "qu'elle voulait mettre à votre charge, l'option a l'y met sans ce montant.",
    "- **d)** Comme a, mais vous acceptez dès maintenant qu'en cas de refus des lignes, chaque ligne prenne pour prix "
    "unitaire son propre montant : « 1 × 0,19 € = 0,19 € » et « 1 × 0,18 € = 0,18 € ». Une ligne par paiement reste. "
    "La facture dirait alors deux prix unitaires pour le même service, ce que Claude vérifierait avant le code "
    "(détail dans « Textes »).",
    "- **e)** Comme a, mais la TVA est celle que contient la somme retenue, arrondie au plus près, et le HT est le "
    "reste. Même facture que a quand un HT juste existe ; sinon, un peu plus d'une fois sur deux, le centime reste "
    "dans votre HT (4,40 € = 4,06 € HT + 0,34 €), au lieu d'être toujours à votre charge. L'écart d'une ligne y reste "
    "sous 1,5 centime. Elle ne tient pas plus la règle stricte que a, et la déduction de la société se pose pour elle "
    "de la même façon. Les options b et d peuvent s'y ajouter, comme à a.",
    '',
    "(Textes : BOI-TVA-BASE-10-20-20, § 30, prix convenu TTC, base égale au prix diminué de la taxe, sans sens "
    "d'arrondi ; BOI-TVA-DECLA-30-20-20-10, § 210 et 220, prix unitaire hors taxe, et § 330, taux légal appliqué au "
    "prix hors taxe, sans rien dire de l'arrondi ; CGI, annexe II, art. 242 nonies A, I, 8° et 11° ; CGI, art. 283, 3, "
    "TVA mentionnée due ; CJCE, 13 décembre 1989, Genius Holding, C-342/87, déduction limitée à la taxe due sur "
    "l'opération (options a et e) ; CJCE, 5 mars 2009, Wetherspoon, C-302/07, méthodes d'arrondi laissées aux États "
    "membres ; norme EN 16931, règles BR-CO-10 (somme des lignes égale au HT) et BR-CO-17 (TVA égale au HT × taux, "
    "arrondie au centime : « la règle stricte ») ; norme XP Z12-012, annexe A, règle BR-FREXT-S-09 du profil "
    "EXTENDED-CTC-FR (« le profil français étendu », tolérance d'un centime par ligne), règle BR-FR-CO-09 de la "
    "facture déjà payée, colonnes du flux 1 de base et complet (« les données envoyées au portail public », forme de "
    "base et forme complète ; le « flux 2 » est la facture entre plateformes agréées), règle PEPPOL-EN16931-R120 de "
    "Peppol (montant de la ligne égal à quantité × prix) dans sa seule colonne CIUS, note de la même colonne pour le "
    "montant de l'arrondi BT-114 (« This mechanism is not applied in France. », feuille « Flux 2 UBL EXT-CTC-FR », "
    "ligne 465), et tableau des motifs de statuts ; spécifications externes de la facturation électronique v3.3, "
    "annexe 7 V2.0, règle EXTCTCFR-BR-S-9, colonne du flux 1 et motifs CALCUL_ERR (« Erreur de calcul de la "
    "facture ») et PU_ERR (« Prix unitaires incorrects ») ; norme XP Z12-014, § 2.4 (rejet en réception, statut 213), "
    "§ 2.5 (refus par l'acheteur, statut 210) et cas n° 2 ; règle PEPPOL-EN16931-R120, Peppol BIS Billing 3.0, "
    "schematron 3.1.0, tolérance de 0,02 €. La règle BR-CO-16, montant à payer = total TTC − montant payé + montant "
    "de l'arrondi : l'annexe 7 et l'annexe A ne la cochent ni pour le profil étendu ni pour le flux 1, mais le "
    "contrôle publié par la FNFE pour le profil étendu la garde, bloquante. Les options a et e la respectent de toute "
    "façon : montant à payer = TTC − payé = 0. Calculs : `calculs.txt` (sens du centime et TVA écrite face à la TVA "
    "contenue, points 14 et 15 ; borne des lignes, 1 + (0,5 + taux) ÷ (1 + taux) centime avec l'option a, 1,5 avec "
    "l'option e). Option b : les forfaits propres qui ne se partagent pas sont, à 20 %, un prix multiple impair de "
    "0,03 € (0,03, 0,09, 0,15, 0,21 €…) avec un nombre impair de paiements dans le mois (0,15 € n'a aucun HT exact : "
    "0,12 € HT donne 0,02 € de TVA, 0,14 € ; 0,13 € HT donne 0,03 €, 0,16 €) et, à 8,5 %, par exemple 0,06 € ou "
    "0,32 € avec un seul paiement (0,19 €, 0,45 € et 0,57 € ont aussi de tels mois) ; un prix pair ne suffit donc pas ; "
    "le prix d'un forfait propre se vérifierait quand on le fixe, au taux de chaque territoire, et se refuserait si un "
    "total du mois ne pouvait ni tomber juste ni se partager en deux ; 0 € et 0,22 € passent toujours ; à chaque "
    "changement légal du taux, chaque forfait propre se vérifierait de nouveau (à 21 %, 0,14 €, 0,20 € et 0,26 € ne "
    "passeraient plus). Option d : vérifiée par le calcul pour des prix de 0,01 € à 0,99 € et de 1 à 300 paiements, à "
    "six taux, chaque ligne tombe juste au centime, la somme des lignes reste le HT, aucun prix n'est négatif ; un mois "
    "à un seul prix a au plus deux prix unitaires (à 20 %, 0,18 € et 0,19 €), chacun à moins d'un centime du prix "
    "exact ; à un prix d'un ou deux centimes, possible seulement par un forfait propre, une ligne peut valoir 0,00 €, "
    "son prix unitaire aussi, comme avec l'option a ; reste à vérifier que la facture peut dire deux prix unitaires "
    "pour le même service, la loi demandant « le prix unitaire hors taxe », celui qui sert à calculer la base "
    "(BOI-TVA-DECLA-30-20-20-10, § 210 et 220) ; le motif PU_ERR ne permet ni de rejeter ni de refuser la facture.)",
    '',
    g(79), '', g(81), '', g(83), '', g(85), g(86), g(87), g(88), g(89), g(90), '', g(92), '', g(94), g(95), '',
    remplacer(g(97),
              "Environ un avoir d'une commission sur trois à 20 % (28 % à 8,5 %) s'écarte ainsi d'un centime, toujours "
              "dans la tolérance d'un centime par ligne du profil étendu.",
              "Environ un avoir d'une commission sur trois à 20 % (28 % à 8,5 %) s'écarte ainsi d'un centime, toujours "
              "dans la tolérance du contrôle publié par la FNFE ; selon le texte de la norme, sans arrondi, un avoir "
              "d'un remboursement partiel peut s'en écarter de très peu (1,07 centime à 8,5 %, environ un avoir sur "
              "1 800 dans les essais ; par exemple, une commission de 0,22 € rendue en deux fois, 0,06 € puis 0,12 € : "
              "le second avoir dit 0,12 € HT et 0,00 € de TVA, quand 0,12 € × 8,5 % = 0,0102 €)."),
    '',
    remplacer(g(99), "elle attend son avoir au compte d'attente (`4711`).", "elle attend son avoir au compte d'attente."),
    '', g(101), '', g(103), g(104), g(105), g(106), g(107), g(108), g(109), '',
    remplacer(g(111),
              "norme XP Z12-012, annexe A, règle BR-FREXT-S-09 du profil EXTENDED-CTC-FR ;",
              "norme XP Z12-012, annexe A, règle BR-FREXT-S-09 du profil EXTENDED-CTC-FR, dont le texte compare la TVA "
              "à HT × taux sans arrondi, et contrôle publié par la FNFE pour ce profil, qui la compare à HT × taux "
              "arrondi au centime ;"),
    '',
]
texte = '\n'.join(sortie)
# Dernière ligne de « Textes » de QW30-7 bis : le calcul en fin de parenthèse.
texte = texte.replace(
    "règle « Compte d'attente » de `comptabilite-cloture-banque-et-tresorerie.md`.)",
    "règle « Compte d'attente » de `comptabilite-cloture-banque-et-tresorerie.md` ; calculs : `calculs.txt`, avoirs "
    "tirés du cumul et point 15.)")
assert "calculs : `calculs.txt`, avoirs" in texte
open(NOUVEAU, 'w', encoding='utf-8').write(texte)
print('écrit', NOUVEAU)
