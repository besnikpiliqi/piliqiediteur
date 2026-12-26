"""Tour 4 : met à jour proposition.md (lu dans avant-correction-tour4/, écrit à sa place).

Usage : python3 -I ecrire_proposition_md.py DOSSIER_LOT1BIS
"""
import os
import sys

BASE = sys.argv[1]
s = open(os.path.join(BASE, 'avant-correction-tour4', 'proposition.md'), encoding='utf-8').read()


def r(vieux, neuf):
    global s
    assert s.count(vieux) == 1, (vieux[:120], s.count(vieux))
    s = s.replace(vieux, neuf)


# En bref
r("- la TVA est celle que contient cette somme ;\n- le HT est la somme moins cette TVA ;\n",
  "- le HT est le plus haut dont la somme avec sa TVA calculée ne dépasse pas cette somme : le HT exact quand il existe ; "
  "sinon le centime de plus va à la TVA, toujours à la charge de l'éditeur, pris sur son HT ;\n- la TVA est le reste ;\n")
r("Le quatrième touche le texte du lot 2, que ce lot n'écrit pas : il est signalé plus bas (« Contrôles faits »).",
  "Le quatrième touche le texte du lot 2, que ce lot n'écrit pas : il est signalé plus bas (« Contrôles faits »). Les six "
  "défauts du quatrième tour (`verification-tour4.md`), dont un bloquant (D1), sont traités ; la réponse à chacun est dans "
  "`reponses-tour4.md`. D1 change le calcul : la règle écrit la manière qui met toujours le centime à la charge de l'éditeur, "
  "que la vérification appelle « option e » ; elle devient l'option a de QW30-6 bis, recommandée, et la TVA contenue "
  "arrondie au plus près devient l'option e, la recommandation de Claude étant toujours l'option a "
  "(`organisation-du-travail.md`). D3 (le « [prix] HT » du lot 2) et D6 (une règle d'avant ce lot) sont signalés, pas "
  "écrits.")
r("| `recherche-droit.md` | la recherche de droit, compléments « 0,22 € TTC partout », « Complément du tour 2 » et « Complément du tour 3 » |",
  "| `recherche-droit.md` | la recherche de droit, compléments « 0,22 € TTC partout », « Complément du tour 2 », « Complément du tour 3 » et « Complément du tour 4 » |")
r("| `travail/tour3/` | les scripts et sorties du troisième tour (colonnes de l'annexe A pour BT-114, copie du lot 2 lue, applications sur des copies neuves, contrôle avec le lot 2) |",
  "| `travail/tour3/` | les scripts et sorties du troisième tour (colonnes de l'annexe A pour BT-114, copie du lot 2 lue, applications sur des copies neuves, contrôle avec le lot 2) |\n"
  "| `reponses-tour4.md` | la réponse à chaque défaut du quatrième tour de vérification |\n"
  "| `avant-correction-tour4/` | la copie de chaque fichier avant les corrections du quatrième tour |\n"
  "| `travail/tour4/` | les scripts et sorties du quatrième tour (changements du générateur, de `calculs.py` et des documents, exploration des options, copie du lot 2 bis lue, applications et contrôles sur des copies neuves, seul, avec le lot 2 et avec le lot 2 bis) |")

# Le calcul, avec des chiffres
r("  - 0,16 € est la TVA que contient le prix convenu TTC (BOI-TVA-BASE-10-20-20, § 30), à moins d'un centime de 1,82 € × 8,5 % ; "
  "mentionnée, cette TVA est due (CGI, art. 283, 3). Y voir le taux légal appliqué au prix hors taxe avant son arrondi "
  "(BOI-TVA-DECLA-30-20-20-10, § 330, qui ne dit rien de l'arrondi) est une lecture de Claude, dite comme telle.",
  "  - Le HT est le plus haut dont la somme avec sa TVA calculée ne dépasse pas 1,98 € (1,82 € + 0,15 € = 1,97 €), et la TVA "
  "le reste, 0,16 € : le centime de plus est à la charge de l'éditeur, pris sur son HT. La base d'un prix convenu TTC est ce "
  "prix diminué de la taxe (BOI-TVA-BASE-10-20-20, § 30), qui ne fixe aucun sens d'arrondi, pas plus que le § 330 de "
  "BOI-TVA-DECLA-30-20-20-10 ; la TVA reste à moins d'un centime de 1,82 € × 8,5 % et, mentionnée, elle est due (CGI, "
  "art. 283, 3).")
i = s.index("  - Le centime tombe tantôt au-dessus du calcul sur le HT (1,98 €)")
j = s.index("\n", i)
s = s[:i] + (
    "  - Le centime est toujours à la charge de l'éditeur : 20 paiements, 4,40 €, font 4,05 € HT + 0,35 €, quand 4,05 € × "
    "8,5 % = 0,34 €. C'est l'option a de QW30-6 bis, recommandée, que la vérification du tour 4 appelle « option e ». La TVA "
    "contenue arrondie au plus près (option e, écrite jusqu'au tour 3) ferait 4,06 € HT + 0,34 € et laisserait le centime "
    "dans le HT de l'éditeur dans 4 147 des 7 834 totaux sans HT exact à 8,5 % (de 1 à 100 000 paiements), contre la "
    "consigne du lot (« l'éditeur prenant toujours le centime à sa charge »). Les deux options font la même facture quand un "
    "HT exact existe et dans 3 687 des 7 834 autres totaux. Elles écrivent souvent un peu plus de TVA que n'en contient le "
    "prix (à 8,5 %, a dans 53 917 totaux, d'au plus 0,54 centime ; e dans 49 770, d'au plus 0,50 centime) : la déduction de "
    "cet écart par la société (CJCE, Genius Holding, C-342/87) se pose pour les deux et se vérifie avant le code (W30-3). "
    "Les options b et d s'ajoutent à a comme à e.") + s[j:]
r("L'écart est prouvé sous 1,5 centime (2 sur un avoir) ;",
  "L'écart est prouvé sous 1 + (0,5 + t) ÷ (1 + t) centime, moins de 1,6 centime à tout taux sous 25 % (2 sur un avoir) ;")
r("s'écarte d'un centime de BR-CO-17 strict (0,19 € HT + 0,03 €), dans la tolérance du profil.",
  "s'écarte d'un centime de BR-CO-17 strict (0,19 € HT + 0,03 €), dans la tolérance du profil telle que la contrôle le "
  "schematron de la FNFE (HT × taux arrondi au centime). Selon le texte de BR-FREXT-S-09 dans l'annexe A, sans arrondi, un "
  "avoir d'une ligne né d'un remboursement partiel peut s'écarter d'un peu plus d'un centime de son HT × taux (jusqu'à "
  "1,07 centime à 8,5 %, environ un avoir sur 1 800 dans les essais ; aucun à 20 %).")

# commission-paiement-en-ligne.md
r("Le fichier passe de 39 981 à 39 727 caractères et garde ses 38 lignes.",
  "Le fichier passe de 39 981 à 39 923 caractères et garde ses 38 lignes.")
r("  - le calcul, appuyé sur BOI-TVA-BASE-10-20-20, § 30 (prix convenu TTC) ; le § 330 n'y est plus cité ;",
  "  - le calcul (tour 4, défaut 1) : HT = le plus haut B tel que B + arrondi(B × taux) ne dépasse pas la somme retenue, TVA = "
  "la somme moins B, le centime toujours à la charge de l'éditeur, pris sur son HT (1,98 € = 1,82 € + 0,16 € ; 4,40 € = "
  "4,05 € + 0,35 €, et non 4,06 € + 0,34 €), appuyé sur BOI-TVA-BASE-10-20-20, § 30 (prix convenu TTC) ; le § 330 n'y est "
  "plus cité ;")
r("le montant d'une ligne pouvant s'écarter d'au plus 1,5 centime de quantité × prix unitaire (renvoi à W30-3) ;",
  "le montant d'une ligne pouvant s'écarter d'au plus 1,6 centime de quantité × prix unitaire (renvoi à W30-3) ;")
r("  - Sa TVA se tire du total remboursé sur la facture. Une facture remboursée en entier",
  "  - Sa TVA se tire du total remboursé sur la facture, par le calcul de la facture (l. 24 ; tour 4). Une facture remboursée en entier")
r("S'ajoutent au second tour : chaque ligne à au plus 1,5 centime de quantité × prix unitaire, celle d'un avoir à au plus 2 "
  "centimes, et la TVA de chaque avoir à un centime au plus par ligne de son HT × taux.",
  "S'ajoutent au second tour : chaque ligne à au plus 1,6 centime de quantité × prix unitaire (1,5 avant le tour 4), celle "
  "d'un avoir à au plus 2 centimes, et la TVA de chaque avoir à un centime au plus par ligne de son HT × taux arrondi au "
  "centime (tour 4, défaut 5). S'ajoute au tour 4 le total de 4,40 € à 8,5 % : 4,05 € HT + 0,35 €, le centime à la charge "
  "de l'éditeur.")

# W30-3
r("  - le prix convenu TTC (BOI-TVA-BASE-10-20-20, § 30) et la TVA mentionnée due (CGI, art. 283, 3) ; le § 330 de "
  "BOI-TVA-DECLA-30-20-20-10 y est donné comme lecture de Claude, ce paragraphe ne disant rien de l'arrondi ;",
  "  - le prix convenu TTC (BOI-TVA-BASE-10-20-20, § 30, qui ne fixe aucun sens d'arrondi, pas plus que le § 330 de "
  "BOI-TVA-DECLA-30-20-20-10), le HT le plus haut dont la somme avec sa TVA arrondie ne dépasse pas la somme retenue, la "
  "TVA égale au reste, le centime à la charge de l'éditeur, et la TVA mentionnée due (CGI, art. 283, 3) ; la lecture du "
  "§ 330 par Claude s'enlève au tour 4 ;\n"
  "  - la déduction par la société de la TVA écrite au-dessus de celle que contient le prix, pour les deux options de "
  "QW30-6 bis (CJCE, 13 décembre 1989, Genius Holding, C-342/87 ; CJCE, 5 mars 2009, Wetherspoon, C-302/07, méthodes "
  "d'arrondi laissées aux États membres), ajoutée au tour 4 ;")
r("bloquante chez Peppol avec 0,02 € de tolérance, au plus 1,5 centime sur une facture et 2 sur un avoir) et la TVA d'un "
  "avoir tirée du cumul, à tout taux ;",
  "bloquante chez Peppol avec 0,02 € de tolérance, au plus 1,6 centime sur une facture et 2 sur un avoir) et la TVA d'un "
  "avoir tirée du cumul, à tout taux, avec, ajouté au tour 4, l'avoir d'une ligne né d'un remboursement partiel qui "
  "s'écarte d'un peu plus d'un centime de son HT × taux sans arrondi (jusqu'à 1,07 centime à 8,5 %, environ un avoir sur "
  "1 800 dans les essais), toujours dans la forme arrondie du schematron FNFE ;")

# Marques
r("  - le calcul, la forme des lignes, le profil et le cadre ;",
  "  - le calcul, le centime à la charge de l'éditeur, la forme des lignes, le profil et le cadre ;")
r("- **QW30-6 bis** (le centime qui ne tombe pas juste, et son sens : option a, la TVA que contient la somme, ou option e, le "
  "centime toujours à la charge de l'éditeur)",
  "- **QW30-6 bis** (le centime qui ne tombe pas juste, et son sens : option a, le centime toujours à la charge de "
  "l'éditeur, ou option e, la TVA que contient la somme, arrondie au plus près ; lettres échangées au tour 4)")

# Contrôles faits
r("Relancée au tour 3 sur la proposition refaite (`outils/fabriquer_proposition.py`, seule l'entrée de "
  "`lois-a-relire-suite.md` l. 18 change) : « AUCUNE ERREUR ».",
  "Relancée au tour 3 sur la proposition refaite (`outils/fabriquer_proposition.py`, seule l'entrée de "
  "`lois-a-relire-suite.md` l. 18 change) : « AUCUNE ERREUR ». Relancée au tour 4 sur la proposition refaite (entrées de "
  "`commission-paiement-en-ligne.md` l. 24, 30 et 37 et de `lois-a-relire-suite.md` l. 18 changées) : « AUCUNE ERREUR » "
  "(`travail/tour4/controle-seul.txt`) ; avec le lot 2 (`travail/tour4/controle-avec-lot2.txt`) et avec le lot 2 bis "
  "(`travail/tour4/controle-avec-lot2bis.txt`), 54 messages chacun, aucun sur une entrée du lot 1 bis.")
r("les plus grands des fichiers touchés : `commission-paiement-en-ligne.md` 39 727,",
  "les plus grands des fichiers touchés : `commission-paiement-en-ligne.md` 39 923 (39 727 avant le tour 4),")
r("tailles de chaque fichier, avant et après : fin de `releve-lignes.md`.",
  "tailles de chaque fichier, avant et après : fin de `releve-lignes.md`. Au tour 4, `sortie/` et `sortie-avec-lot2/` sont "
  "refaites par-dessus (seuls les fichiers copiés s'y réécrivent) et identiques aux applications faites sur des copies "
  "neuves (`travail/tour4/sortie-seul/`, `travail/tour4/sortie-avec-lot2/`) ; la proposition s'applique aussi avec celle "
  "du lot 2 bis, datée du 24/12 à 14 h 46 UTC et copiée dans `travail/tour4/proposition-lot2bis-1446.json` (89 entrées sur "
  "31 fichiers ; 141 entrées sur 38 fichiers en tout ; `travail/tour4/sortie-avec-lot2bis/`), sans ligne commune, tous les "
  "fichiers sous 40 000 (les plus grands : `cabinets.md` 39 989, `commission-paiement-en-ligne.md` 39 923, "
  "`vitesse-et-tables-de-totaux.md` 39 907).")
r("C'est la seule entrée du lot 2 qui dit la commission en HT (recherche dans ses 89 entrées).",
  "C'est la seule entrée du lot 2 qui dit la commission en HT (recherche dans ses 89 entrées). Défaut D3 du tour 4 : la "
  "proposition du lot 2 bis (`../propositions-lot2bis/proposition.json`, 89 entrées) porte la même phrase dans "
  "`cabinets-suite.md`, à corriger de même avant la fusion.\n"
  "- **à traiter dans un lot suivant** (défaut D6 du tour 4, règle d'avant ce lot) : ce que fait l'éditeur d'une entrée "
  "« Aucun passage » dont la société est connue (`administration-de-l-editeur.md` l. 91, `commission-paiement-en-ligne.md` "
  "l. 33). La question à poser à l'éditeur est prête dans `reponses-tour4.md`.")

# Calculs
r("**Calculs** (`calculs.py`, sortie dans `calculs.txt`) : « ERREURS : 0 ». Le troisième tour y ajoute,",
  "**Calculs** (`calculs.py`, sortie dans `calculs.txt`) : « ERREURS : 0 ». Le quatrième tour fait de l'option a (le "
  "centime toujours à la charge de l'éditeur) la manière des points 1 à 13, échange les lettres a et e dans les textes "
  "(les noms des fonctions gardent les anciennes, comme le dit l'en-tête) et ajoute le point 15 : la TVA écrite face à la "
  "TVA contenue pour les deux options (déduction), la tolérance BR-FREXT-S-09 sous la forme non arrondie du texte de "
  "l'annexe A, pour les factures (au plus 0,710 centime, toujours tenue) et pour les avoirs (d'une ligne nés d'un `fr_` "
  "partiel : 136 sur 243 645 à 8,5 %, 922 sur 244 250 à 21 %, aucun à 20 %, jusqu'à 1,065 et 1,160 centime ; jamais hors "
  "de la forme arrondie), avec leurs plus petits exemples. Ses nombres changent là où la facture et les avoirs suivent "
  "l'option a : borne des lignes 1 + (0,5 + t) ÷ (1 + t) centime au lieu de 1,5 ; BR-CO-17 strict au plus 0,585 centime à "
  "8,5 % au lieu de 0,540 ; 300 000 mois à deux prix, 1,2661 centime au lieu de 1,2810 ; avoirs d'une commission qui "
  "s'écartent de BR-CO-17 strict à 8,5 %, 27,6 % au lieu de 27,7 %. Lettres d'avant le tour 4 dans ce qui suit. Le "
  "troisième tour y ajoute,")

open(os.path.join(BASE, 'proposition.md'), 'w', encoding='utf-8').write(s)
print('écrit proposition.md')
