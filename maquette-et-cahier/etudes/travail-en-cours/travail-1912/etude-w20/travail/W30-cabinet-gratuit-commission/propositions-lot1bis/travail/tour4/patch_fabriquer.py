"""Tour 4 : change outils/fabriquer_proposition.py (défauts D1 et D5).

La règle écrit la manière que la vérification du tour 4 appelle « option e » (centime toujours à la charge de
l'éditeur). Comme organisation-du-travail.md veut que la recommandation de Claude soit l'option a, les lettres a
et e de QW30-6 bis sont échangées : cette manière est l'option a, recommandée ; la TVA contenue arrondie au plus
près, ancienne option a, devient l'option e.

Usage : python3 -I patch_fabriquer.py ANCIEN NOUVEAU
"""
import sys

ANCIEN, NOUVEAU = sys.argv[1], sys.argv[2]
s = open(ANCIEN, encoding='utf-8').read()


def r(vieux, neuf, fois=1):
    global s
    assert s.count(vieux) == fois, (vieux[:100], s.count(vieux))
    s = s.replace(vieux, neuf)


# ---------------------------------------------------------------- l. 24 : raison
r('''       "Points 2, 3 et 7, refaits par la recherche (recherche-droit.md, compléments « 0,22 € TTC partout » et « Tour 2 ») : la ligne "
       "« Arrondi et trop retenu » perd tout son objet (trop retenu, remboursements partiels, essais, trente jours, virement, clés, "
       "métadonnées, phrase « vous seront rendus ») et se remplace en place par le calcul de la facture. TVA = TVA contenue dans la somme "
       "retenue, HT = somme moins TVA : HT + TVA = retenu, toujours ; c'est le HT exact quand il existe (vérifié de 1 à 100 000 paiements, "
       "calculs.txt). La méthode tient par BOI-TVA-BASE-10-20-20, § 30 (prix convenu TTC, base égale au prix moins la taxe qu'il "
       "contient) ; le § 330 de BOI-TVA-DECLA-30-20-20-10, qui dit d'appliquer le taux légal au prix hors taxe sans rien dire de "
       "l'arrondi, n'est plus cité dans la règle (W30-3 le donne comme lecture de Claude). La TVA s'écarte de moins d'un centime du HT "
       "arrondi × taux et, mentionnée, elle est due (CGI, art. 283, 3). Le montant de l'arrondi (BT-114) de −0,01 € est écarté : en "''',
  '''       "Points 2, 3 et 7, refaits par la recherche (recherche-droit.md, compléments « 0,22 € TTC partout », « Tour 2 », « Tour 3 » et "
       "« Tour 4 ») : la ligne « Arrondi et trop retenu » perd tout son objet (trop retenu, remboursements partiels, essais, trente "
       "jours, virement, clés, métadonnées, phrase « vous seront rendus ») et se remplace en place par le calcul de la facture. "
       "Tour 4 (défaut 1) : la règle écrit la manière que la vérification appelle « option e », devenue l'option a de "
       "QW30-6 bis, recommandée (les lettres a et e échangées, la recommandation de Claude étant toujours l'option a) : "
       "HT = le plus haut B tel que B + arrondi(B × taux) "
       "ne dépasse pas la somme retenue, TVA = somme moins B ; HT + TVA = retenu, toujours ; c'est le HT exact quand il existe ; sinon "
       "la TVA est arrondi(B × taux) plus un centime, pris sur le HT de l'éditeur, de sorte que le centime est toujours à sa charge, "
       "comme le veut le point 3 de la consigne du lot (ce que Claude tire de la décision) ; la TVA contenue arrondie au plus près, écrite jusqu'ici, le laissait dans son HT dans 4 147 "
       "des 7 834 totaux sans HT exact à 8,5 %, de 1 à 100 000 paiements (4,40 € = 4,06 € + 0,34 €, au lieu de 4,05 € + 0,35 €), et "
       "devient l'alternative, option e (vérifié, calculs.txt, points 14 et 15). La méthode tient par BOI-TVA-BASE-10-20-20, § 30 (prix "
       "convenu TTC, base égale au prix diminué de la taxe), qui ne fixe aucun sens d'arrondi ; le § 330 de BOI-TVA-DECLA-30-20-20-10, "
       "qui dit d'appliquer le taux légal au prix hors taxe sans rien dire de l'arrondi, n'est pas cité dans la règle. La TVA "
       "s'écarte de moins d'un centime du HT × taux et, mentionnée, elle est due (CGI, art. 283, 3). Elle dépasse la TVA que contient "
       "la somme retenue d'au plus 0,54 centime à 8,5 % (53 917 totaux sur 100 000) ; l'option e la dépasse aussi, d'au plus "
       "0,50 centime (49 770 totaux) : la déduction de cet écart par la société (CJCE, Genius Holding, C-342/87) se pose pour les "
       "deux options, et W30-3 la fait vérifier avant le code. Le montant de l'arrondi (BT-114) de −0,01 € est écarté : en "''')
r('''       "ligne, qui étend BR-S-9 (BR-FREXT-S-09 ; EXTCTCFR-BR-S-9 de l'annexe 7) ; ce profil sert aussi aux factures qui mêlent lignes "
       "avec et sans TVA (BR-O-11). Le montant de chaque ligne, différence de cumuls, s'écarte de quantité × prix unitaire d'au plus "
       "1,5 centime, même à 20 % (0,19 € pour 1 × 0,183333 €) : borne prouvée et essais dans calculs.txt ; R120, que l'annexe A cite "''',
  '''       "ligne, qui étend BR-S-9 (BR-FREXT-S-09 ; EXTCTCFR-BR-S-9 de l'annexe 7) ; ce profil sert aussi aux factures qui mêlent lignes "
       "avec et sans TVA (BR-O-11). Le montant de chaque ligne, différence de cumuls, s'écarte de quantité × prix unitaire d'au plus "
       "1 + (0,5 + taux) ÷ (1 + taux) centime avec l'option a, moins de 1,6 centime à tout taux sous 25 % (1,5 avec l'option e), même "
       "à 20 % (0,19 € pour 1 × 0,183333 €) : borne prouvée et essais dans calculs.txt ; R120, que l'annexe A cite "''')
r('''       "par le calcul. Pour tenir sous 40 000 caractères, la ligne perd le § 330, le détail des tables du flux 1 (gardé dans W30-3), la "
       "phrase sur la hausse ou la baisse légale du taux (dite à la l. 22) et un second rappel du montant payé égal au TTC. QW30-1 "
       "(tranchée) et QW30-5 (sans objet) s'enlèvent.",''',
  '''       "par le calcul. Pour tenir sous 40 000 caractères, la ligne perd le § 330, le détail des tables du flux 1 (gardé dans W30-3), la "
       "phrase sur la hausse ou la baisse légale du taux (dite à la l. 22) et un second rappel du montant payé égal au TTC. QW30-1 "
       "(tranchée) et QW30-5 (sans objet) s'enlèvent.",''')

# ---------------------------------------------------------------- l. 24 : texte de la règle
r('''       entier="- HT et TVA tirés de la retenue (TVA comprise dans la somme retenue, rien à rendre : décision de l'éditeur ; calcul, lignes, "
              "profil et cadre : décision de Claude, option recommandée, QW30-6 bis) : pour chaque taux de la facture, R est ce que Stripe "
              "a retenu sur les lignes de ce taux ; sa TVA est celle que contient R, R × taux ÷ (1 + taux), arrondie une fois au centime "
              "le plus proche, un demi-centime exact au centime supérieur, et son HT est R moins cette TVA : HT + TVA = R, sans remise ni "
              "montant de l'arrondi (BOI-TVA-BASE-10-20-20, § 30 : prix convenu TTC, base égale au prix moins la taxe qu'il contient ; "
              "CGI, ann. II, art. 242 nonies A, I, 8° et 11°, relu avec le CIBS au lot qui le code : prix unitaire HT, total HT et taxe "
              "par taux) ; mentionnée sur la facture, cette TVA est due (CGI, art. 283, 3) ; ce HT est le HT exact B, celui pour lequel "
              "B + arrondi(B × taux) = R, quand il existe ; pour un total qui n'en a aucun (au prix public d'aujourd'hui, aucun à 20 % "
              "et environ huit totaux sur cent à 8,5 %, comme 1,98 € : 1,82 € HT et 0,16 € de TVA, quand 1,82 € × 8,5 % arrondi donne "
              "0,15 € ; un forfait propre ou un nouveau taux peut en faire naître à 20 %), la TVA reste celle que contient R, à moins "
              "d'un centime du HT arrondi × taux ; chaque ligne porte quantité 1, son prix unitaire HT, la somme retenue sur son "''',
  '''       entier="- HT et TVA tirés de la retenue (TVA comprise dans la somme retenue, rien à rendre : décision de l'éditeur ; calcul, "
              "centime à la charge de l'éditeur, lignes, profil et cadre : décision de Claude, option recommandée, QW30-6 bis) : pour "
              "chaque taux de la facture, R est ce que Stripe a retenu sur les lignes de ce taux ; son HT est le plus haut B, en "
              "centimes, tel que B + arrondi(B × taux) ne dépasse pas R, l'arrondi au centime le plus proche, un demi-centime exact au "
              "centime supérieur, et sa TVA est R − B : HT + TVA = R, sans remise ni montant de l'arrondi (BOI-TVA-BASE-10-20-20, § 30 : "
              "prix convenu TTC, base égale au prix diminué de la taxe ; CGI, ann. II, art. 242 nonies A, I, 8° et 11°, relu avec le "
              "CIBS au lot qui le code : prix unitaire HT, total HT et taxe par taux) ; mentionnée sur la facture, cette TVA est due "
              "(CGI, art. 283, 3) ; B est le HT exact, B + arrondi(B × taux) = R, quand il existe ; pour un total qui n'en a aucun (au "
              "prix public d'aujourd'hui, aucun à 20 % et environ huit totaux sur cent à 8,5 % ; un forfait propre ou un nouveau taux "
              "peut en faire naître à 20 %), la TVA est arrondi(B × taux) plus un centime, à moins d'un centime de B × taux, ce centime "
              "toujours à la charge de l'éditeur, pris sur son HT (à 8,5 %, 1,98 € : 1,82 € HT et 0,16 € de TVA ; 4,40 € : 4,05 € HT "
              "et 0,35 €, et non 4,06 € et 0,34 €) ; chaque ligne porte quantité 1, son prix unitaire HT, la somme retenue sur son "''')
r('''              "chaque taux est son HT (BR-CO-10), le montant d'une ligne pouvant s'écarter d'au plus 1,5 centime de quantité × prix "''',
  '''              "chaque taux est son HT (BR-CO-10), le montant d'une ligne pouvant s'écarter d'au plus 1,6 centime de quantité × prix "''')

# ---------------------------------------------------------------- l. 30
r('''       "ses lignes de quantité × prix unitaire d'au plus 2 centimes (calculs.txt), dans la tolérance du profil : un renvoi de quelques "
       "mots à W30-3, qui les soumet au contrôle d'avant le code. QW30-1 (tranchée) s'enlève.",''',
  '''       "ses lignes de quantité × prix unitaire d'au plus 2 centimes (calculs.txt), dans la tolérance du profil : un renvoi de quelques "
       "mots à W30-3, qui les soumet au contrôle d'avant le code. QW30-1 (tranchée) s'enlève. Tour 4 (défaut 1) : la TVA du cumul se "
       "tire par le calcul de la facture, l'option a de QW30-6 bis (HT le plus haut dont la somme avec sa TVA arrondie ne dépasse "
       "pas le cumul, TVA égale au reste), et non plus par la TVA contenue arrondie au plus près ; une facture remboursée en entier "
       "est ainsi rendue exactement, et aucun avoir n'a de HT ni de TVA négatifs, le HT de l'option a croissant d'au plus un centime "
       "quand le cumul croît d'un centime (calculs.txt, points 9, 13, 14 et 15).",''')
r('''              "facture, pour le montant de ses `fr_`, TVA comprise, ses lignes formées comme celles de la facture ; la TVA de chaque taux "
              "de l'avoir se tire du cumul : celle que contient tout ce qui a été remboursé sur cette facture à ce taux, cet avoir "
              "compris, arrondie comme ci-dessus (« HT et TVA tirés de la retenue »), moins la TVA de ce taux déjà portée par les avoirs "
              "précédents de cette facture, et son HT est le montant remboursé moins cette TVA, de sorte qu'une facture remboursée en "''',
  '''              "facture, pour le montant de ses `fr_`, TVA comprise, ses lignes formées comme celles de la facture ; la TVA de chaque taux "
              "de l'avoir se tire du cumul : celle que donne le calcul de la facture (ci-dessus, « HT et TVA tirés de la retenue ») pour "
              "tout ce qui a été remboursé sur cette facture à ce taux, cet avoir compris, moins la TVA de ce taux déjà portée par les "
              "avoirs précédents de cette facture, et son HT est le montant remboursé moins cette TVA, de sorte qu'une facture remboursée en "''')

# ---------------------------------------------------------------- l. 37
r('''       "s'ajoutent, avec l'écart d'une ligne à quantité × prix unitaire (au plus 1,5 centime, 2 sur un avoir) et la TVA de chaque "
       "avoir dans la tolérance d'un centime par ligne (W30-3). Aucun montant de prix écrit : les exemples sont des totaux (1,98 €) "
       "ou des prix de test.",''',
  '''       "s'ajoutent, avec l'écart d'une ligne à quantité × prix unitaire (au plus 1,6 centime, 2 sur un avoir) et la TVA de chaque "
       "avoir dans la tolérance d'un centime par ligne (W30-3). Aucun montant de prix écrit : les exemples sont des totaux (1,98 €, "
       "4,40 €) ou des prix de test. Tour 4 : avec l'option a (défaut 1), 4,40 € à 8,5 % fait 4,05 € HT + 0,35 €, le centime à la "
       "charge de l'éditeur, et l'écart d'une ligne va jusqu'à 1 + (0,5 + taux) ÷ (1 + taux) centime, moins de 1,6 centime ; la "
       "TVA de chaque avoir se compare à son HT × taux arrondi au centime, forme du schematron de la FNFE, toujours tenue, et non "
       "à HT × taux sans arrondi, dont un avoir d'un remboursement partiel peut s'écarter d'un peu plus d'un centime (défaut 5 ; "
       "calculs.txt, point 15).",''')
r('''                "8,5 % et sans TVA, jamais la TVA de chaque `fr_` additionnée, la TVA de chaque avoir à un centime au plus par ligne de "
                  "son HT × taux ;")],''',
  '''                "8,5 % et sans TVA, jamais la TVA de chaque `fr_` additionnée, la TVA de chaque avoir à un centime au plus par ligne de "
                  "son HT × taux arrondi au centime ;")],''')
r('''                "et un qui n'en a pas (1,98 € à 8,5 % : 1,82 € HT et 0,16 € de TVA), un forfait propre de test de 0,15 € à 20 %, "''',
  '''                "et deux qui n'en ont pas (1,98 € à 8,5 % : 1,82 € HT et 0,16 € de TVA ; 4,40 € : 4,05 € HT et 0,35 €, le centime à la "
                "charge de l'éditeur), un forfait propre de test de 0,15 € à 20 %, "''')
r('''                "1,5 centime de quantité × prix unitaire, celle d'un avoir à au plus 2 centimes, profil "''',
  '''                "1,6 centime de quantité × prix unitaire, celle d'un avoir à au plus 2 centimes, profil "''')

# ---------------------------------------------------------------- W30-3
r('''       "lu dans le glossaire BOI-ANNX-000514 ; directive 2006/112/CE, art. 90 et 203). Changée en place : le lot 2 ajoute ses entrées "
       "en fin de fichier.",''',
  '''       "lu dans le glossaire BOI-ANNX-000514 ; directive 2006/112/CE, art. 90 et 203). Tour 4 (défauts 1 et 5) : le calcul devient l'option a de "
       "QW30-6 bis (HT le plus haut dont la somme avec sa TVA arrondie ne dépasse pas la somme retenue, centime à la charge de "
       "l'éditeur), d'où l'enlèvement de la lecture du § 330 et une borne des lignes de 1,6 centime ; s'ajoute la vérification de la "
       "déduction par la société d'une TVA écrite au-dessus de celle que contient le prix, que les deux options font dans environ la "
       "moitié des totaux (Genius Holding, C-342/87 ; méthodes d'arrondi laissées aux États membres, Wetherspoon, C-302/07) ; s'ajoute "
       "l'écart, sous le texte non arrondi de BR-FREXT-S-09, d'un avoir d'un remboursement partiel (calculs.txt, point 15). Changée en "
       "place : le lot 2 ajoute ses entrées en fin de fichier.",''')
r('''              "BOI-ANNX-000514), directive 2006/112/CE, art. 90 et 203, ou les textes qui les reprennent : HT et TVA de chaque taux de la "
              "facture des commissions tirés de la somme TTC retenue, TVA contenue dans le prix convenu TTC (BOI-TVA-BASE-10-20-20, "
              "§ 30), à moins d'un centime du HT arrondi × taux, et due une fois mentionnée, le taux légal appliqué au prix hors taxe "
              "(§ 330) s'entendant, selon la lecture de Claude, du prix R ÷ (1 + taux) avant son arrondi, le § 330 ne disant rien de "
              "l'arrondi, prix unitaire HT à six décimales, montant de chaque ligne par cumul, somme des lignes (BR-CO-10), profil "''',
  '''              "BOI-ANNX-000514), directive 2006/112/CE, art. 90 et 203, CJCE, 13 décembre 1989, Genius Holding, C-342/87, CJCE, "
              "5 mars 2009, Wetherspoon, C-302/07, ou les textes qui les reprennent : HT et TVA de chaque taux de la facture des "
              "commissions tirés de la somme TTC retenue, base égale au prix convenu TTC diminué de la taxe (BOI-TVA-BASE-10-20-20, "
              "§ 30, qui ne fixe aucun sens d'arrondi, pas plus que le § 330), HT le plus haut dont la somme avec sa TVA arrondie ne "
              "dépasse pas la somme retenue, TVA égale au reste, un centime au-dessus de arrondi(HT × taux) pour un total sans HT exact, "
              "centime à la charge de l'éditeur, à moins d'un centime de HT × taux, et due une fois mentionnée ; la déduction par la "
              "société de la TVA écrite quand elle dépasse celle que contient le prix (au plus 0,54 centime à 8,5 % ; la TVA contenue "
              "arrondie au plus près, autre option de QW30-6 bis, la dépasse aussi, d'au plus 0,50 centime, dans environ la moitié des "
              "totaux), le droit à déduction ne s'étendant pas à la taxe due du seul fait de sa mention (Genius Holding) et les méthodes "
              "d'arrondi revenant aux États membres (Wetherspoon), pour l'une et l'autre option ; prix unitaire HT à six décimales, "
              "montant de chaque ligne par cumul, somme des lignes (BR-CO-10), profil "''')
r('''              "le montant d'une ligne face à quantité × prix unitaire, au plus 1,5 centime sur une facture et 2 centimes sur un avoir, "''',
  '''              "le montant d'une ligne face à quantité × prix unitaire, au plus 1,6 centime sur une facture et 2 centimes sur un avoir, "''')
r('''              "avec 0,02 € de tolérance, aucun schematron FNFE ne la contrôlant ; la TVA d'un avoir tirée du cumul, à tout taux, à un centime de son "
              "HT × taux dans environ un avoir d'une commission sur trois à 20 % ; et que SUPER PDP émet ce profil ; si l'un d'eux "''',
  '''              "avec 0,02 € de tolérance, aucun schematron FNFE ne la contrôlant ; la TVA d'un avoir tirée du cumul, à tout taux, à un "
              "centime de son HT × taux arrondi dans environ un avoir d'une commission sur trois à 20 %, toujours dans la forme arrondie "
              "du schematron FNFE, et, selon le texte de BR-FREXT-S-09 dans l'annexe A, sans arrondi, à un peu plus d'un centime de son "
              "HT × taux pour un avoir d'une ligne né d'un remboursement partiel (jusqu'à 1,07 centime à 8,5 %, environ un avoir sur "
              "1 800 dans les essais ; 1,16 centime à 21 % ; aucun à 20 %) ; et que SUPER PDP émet ce profil ; si l'un d'eux "''')

r('''"Cette TVA s'écarte d'un centime de HT × taux dans environ un avoir d'une commission sur trois à 20 % (0,19 € HT + 0,03 €) et "''',
  '''"Cette TVA s'écarte d'un centime de HT × taux arrondi dans environ un avoir d'une commission sur trois à 20 % (0,19 € HT + 0,03 €) et "''')

open(NOUVEAU, 'w', encoding='utf-8').write(s)
print('écrit', NOUVEAU)
