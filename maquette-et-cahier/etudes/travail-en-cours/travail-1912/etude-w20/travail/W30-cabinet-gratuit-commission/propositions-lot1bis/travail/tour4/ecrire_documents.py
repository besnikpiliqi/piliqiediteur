"""Tour 4 : met à jour recherche-droit.md, releve-lignes.md, questions-lot1-mises-a-jour.md et proposition.md.

Chaque fichier se lit dans avant-correction-tour4/ (copie d'avant le tour 4) et s'écrit à sa place ; chaque texte
remplacé doit s'y trouver une seule fois.
Usage : python3 -I ecrire_documents.py DOSSIER_LOT1BIS
"""
import os
import sys

BASE = sys.argv[1]


def lire(nom):
    return open(os.path.join(BASE, 'avant-correction-tour4', nom), encoding='utf-8').read()


def ecrire(nom, texte):
    open(os.path.join(BASE, nom), 'w', encoding='utf-8').write(texte)
    print('écrit', nom)


def r(s, vieux, neuf):
    assert s.count(vieux) == 1, (vieux[:120], s.count(vieux))
    return s.replace(vieux, neuf)


# ------------------------------------------------------------------ recherche-droit.md
s = lire('recherche-droit.md')
s = r(s, "et « Complément du tour 3 : sens du centime, option e, BT-114 et réduction de prix ». La réponse courte ci-dessous est à jour.",
      "« Complément du tour 3 : sens du centime, option e, BT-114 et réduction de prix » et « Complément du tour 4 : le centime à "
      "la charge de l'éditeur, la déduction et la tolérance des avoirs ». Au tour 4, les lettres a et e de QW30-6 bis sont "
      "échangées : avant lui, « option a » désigne la TVA contenue arrondie au plus près et « option e » le centime toujours à "
      "la charge de l'éditeur ; depuis, c'est l'inverse (voir le complément du tour 4). La réponse courte ci-dessous est à jour, "
      "avec les lettres nouvelles.")
s = r(s, "1. Chaque mois, pour chaque taux : TTC = le total retenu par Stripe ; TVA = ce TTC × taux / (100 + taux), arrondie au "
         "centime le plus proche, un demi-centime exact au centime supérieur ; HT = TTC − TVA (la section 4 arrondissait le HT, ce "
         "qui diffère au demi-centime exact : le complément « 0,22 € TTC partout » prime).",
      "1. Chaque mois, pour chaque taux : TTC = le total R retenu par Stripe ; HT = le plus grand B, en centimes, tel que "
      "B + arrondi(B × taux) ≤ R, l'arrondi au centime le plus proche, un demi-centime exact au centime supérieur ; TVA = R − HT. "
      "C'est le HT exact quand il existe ; sinon la TVA est arrondi(HT × taux) + 1 centime, le centime toujours à la charge de "
      "l'éditeur (option a de QW30-6 bis, complément du tour 4 ; la TVA contenue dans R arrondie au plus près, écrite jusqu'au "
      "tour 3, devient l'option e ; la section 4 arrondissait le HT).")
s = r(s, "Cette TVA est pourtant celle que contient le prix convenu TTC (BOI-TVA-BASE-10-20-20, § 30 : base égale au prix moins la "
         "taxe qu'il contient), à moins d'un centime de « HT arrondi × taux » ; y voir aussi le taux légal appliqué au prix hors taxe "
         "avant son arrondi (BOI-TVA-DECLA-30-20-20-10, § 330) est une lecture de Claude, ce paragraphe ne disant rien de l'arrondi ; "
         "et, mentionnée, elle est due (CGI, art. 283, 3).",
      "Le prix convenu est TTC, et sa base est ce prix diminué de la taxe (BOI-TVA-BASE-10-20-20, § 30), sans sens d'arrondi "
      "fixé, pas plus que par le § 330 de BOI-TVA-DECLA-30-20-20-10 ; la TVA écrite reste à moins d'un centime de « HT × taux » "
      "et, mentionnée, elle est due (CGI, art. 283, 3).")
s = r(s, "5. La société paie exactement ce que Stripe a retenu ; la TVA est celle que contient cette somme, arrondie au plus près. "
         "Pour un total sans HT exact, elle tombe donc tantôt un centime au-dessus de « HT × taux arrondi » (1,98 € = 1,82 € + "
         "0,16 €), tantôt un centime au-dessous (4,40 € = 4,06 € + 0,34 €) : au-dessous dans 4 147 cas sur 7 834 à 8,5 % avec "
         "0,22 €, de 1 à 100 000 paiements. L'autre partage, qui met toujours ce centime à la charge de l'éditeur (4,40 € = 4,05 € "
         "+ 0,35 €), est l'option e de QW30-6 bis, laissée au choix de l'éditeur (complément du tour 3).",
      "5. La société paie exactement ce que Stripe a retenu. Pour un total sans HT exact, l'option a met toujours le centime à la "
      "charge de l'éditeur : 1,98 € = 1,82 € + 0,16 € ; 4,40 € = 4,05 € + 0,35 €. La TVA contenue arrondie au plus près (option "
      "e) ferait 4,06 € + 0,34 € et laisserait le centime dans le HT de l'éditeur dans 4 147 cas sur 7 834 à 8,5 % avec 0,22 €, "
      "de 1 à 100 000 paiements. Les deux options écrivent souvent un peu plus de TVA que n'en contient le prix (à 8,5 % : a "
      "dans 53 917 totaux, d'au plus 0,54 centime ; e dans 49 770, d'au plus 0,50 centime) : la déduction de cet écart par la "
      "société (CJCE, Genius Holding, C-342/87) se vérifie avant le code pour les deux (complément du tour 4).")
s = r(s, "s'écarte de quantité × prix unitaire (BT-129 × BT-146) d'au plus 1,5 centime, même à 20 %",
      "s'écarte de quantité × prix unitaire (BT-129 × BT-146) d'au plus 1 + (0,5 + taux) ÷ (1 + taux) centime, moins de "
      "1,6 centime à tout taux sous 25 % (complément du tour 4), même à 20 %")
s = r(s, "s'écarte d'un centime de BR-CO-17 strict (0,19 € HT + 0,03 €), toujours dans la tolérance BR-FREXT-S-09 ; des avoirs "
         "stricts un à un rendraient plus de TVA que la facture n'en porte (complément du tour 2).",
      "s'écarte d'un centime de BR-CO-17 strict (0,19 € HT + 0,03 €), toujours dans la tolérance BR-FREXT-S-09 telle que la "
      "contrôle le schematron de la FNFE (HT × taux arrondi) ; des avoirs stricts un à un rendraient plus de TVA que la facture "
      "n'en porte (complément du tour 2). Selon le texte de BR-FREXT-S-09 dans l'annexe A, sans arrondi, un avoir d'une ligne né "
      "d'un remboursement partiel peut s'écarter d'un peu plus d'un centime de son HT × taux (jusqu'à 1,07 centime à 8,5 %, "
      "environ un avoir sur 1 800 dans les essais) : W30-3 l'ajoute aux écarts à vérifier avant le code (complément du tour 4).")
s = r(s, "## Complément du tour 3 : sens du centime, option e, BT-114 et réduction de prix\n",
      "## Complément du tour 3 : sens du centime, option e, BT-114 et réduction de prix\n\n"
      "Lettres d'avant le tour 4 : ici, « option a » est la TVA contenue arrondie au plus près (aujourd'hui option e) et "
      "« option e » le centime toujours à la charge de l'éditeur (aujourd'hui option a). La conclusion de « Droit » (« a reste "
      "recommandée ») est remplacée par le complément du tour 4.\n")
assert s.endswith('\n')
s += '''
## Complément du tour 4 : le centime à la charge de l'éditeur, la déduction et la tolérance des avoirs

Ce complément répond à la vérification du tour 4 (`verification-tour4.md`). Il prime sur ce qui précède. Les chiffres viennent de `calculs.py`, point 15 (sortie : `calculs.txt`, section « Tour 4 », « ERREURS : 0 »). Aucune source nouvelle n'a été lue : les textes cités sont dans `sources/`.

### Les lettres

La recommandation de Claude est toujours l'option a (`organisation-du-travail.md`, et le contrôle `outils/controle.py`, qui le vérifie). La manière qui met toujours le centime à la charge de l'éditeur, « option e » au tour 3 et dans la vérification du tour 4, devient donc l'option a de QW30-6 bis, que la règle applique ; la TVA contenue arrondie au plus près, « option a » jusqu'au tour 3, devient l'option e. Les options b, c et d ne changent pas. `calculs.py` et `calculs.txt` suivent les lettres nouvelles ; les noms de ses fonctions (`facture_a`, `ht_e`, `borne_e_micro`) gardent les anciennes, comme le dit son en-tête.

### Pourquoi l'option a est retenue

- La consigne du lot, point 3 (ce que Claude tire de la décision de l'éditeur), veut « l'éditeur prenant toujours le centime à sa charge ». La TVA au plus près ne la tient pas : dans 4 147 des 7 834 totaux sans HT exact à 8,5 % (1 à 100 000 paiements, 0,22 €), elle laisse le centime dans le HT de l'éditeur (4,40 € = 4,06 € + 0,34 €).
- Le § 30 de BOI-TVA-BASE-10-20-20 (base égale au prix convenu diminué de la taxe, principe rappelé sous le titre de la facture qui ne mentionne pas la TVA : remarque R2 de la vérification) ne fixe aucun sens d'arrondi ; le § 330 de BOI-TVA-DECLA-30-20-20-10 non plus. Le droit de l'Union ne prescrit aucune méthode d'arrondi et laisse aux États membres le soin de la fixer, dans le respect de la neutralité fiscale et de la proportionnalité (CJCE, 5 mars 2009, Wetherspoon, C-302/07, dispositif, points 1 et 2 ; `sources/eu_62007CJ0302.txt`). Aucune règle française d'arrondi propre aux factures n'a été trouvée (section 3, non vérifié).
- La raison donnée au tour 3 pour garder la TVA au plus près, la déduction par la société, ne départage pas : les deux options écrivent souvent un peu plus de TVA que n'en contient le prix.

| 0,22 €, 1 à 100 000 paiements | Option a : totaux où la TVA écrite dépasse la TVA contenue | écart le plus grand | Option e : totaux | écart le plus grand |
|---|---|---|---|---|
| 20 % | 33 334 | 0,3333 c | 33 334 | 0,3333 c |
| 8,5 % | 53 917 | 0,5392 c | 49 770 | 0,4977 c |
| 21 % (hausse) | 54 546 | 0,5455 c | 45 455 | 0,4545 c |
| 9 % (hausse) | 54 129 | 0,5413 c | 49 542 | 0,4954 c |

  Le droit à déduction « ne s'étend pas à la taxe qui est due exclusivement parce qu'elle est mentionnée sur la facture » (CJCE, 13 décembre 1989, Genius Holding, C-342/87, point 19 et dispositif ; `sources/eu_61987CJ0342.txt`). La question vaut pour toute TVA écrite au-dessus de celle que contient le prix, donc pour les deux options, à quelques centièmes de centime près. W30-3 la fait vérifier avant le code, pour l'une et l'autre.
- Les deux options font la même facture quand un HT exact existe (tout total de 0,22 € à 20 % et sans TVA), et dans 3 687 des 7 834 totaux sans HT exact à 8,5 %. Exemples : 1,98 € = 1,82 € + 0,16 € avec l'une et l'autre (HT × taux 15,470 c, arrondi 0,15 € ; TVA contenue 15,5115 c) ; 4,40 € = 4,05 € + 0,35 € avec a (HT × taux 34,425 c, arrondi 0,34 € ; TVA contenue 34,4700 c), 4,06 € + 0,34 € avec e.
- L'option a écrit la même TVA que la piste du montant de l'arrondi (total un centime au-dessus), sans BT-114 : 0 cas différent, à chaque prix et chaque taux essayés.

### Factures : la tolérance sous ses deux formes

BR-FREXT-S-09 compare, dans le texte de l'annexe A, la TVA à HT × taux sans arrondi (|TVA − HT × t| ≤ 0,01 × lignes) ; le schematron de la FNFE la compare à HT × taux arrondi au centime (remarque R3 de la vérification). Avec l'option a, chaque facture tient les deux formes : |TVA − HT × t| au plus 0,710 centime (21 %), 0,585 centime à 8,5 % avec 0,22 €, sur 1 à 100 000 paiements, quatre prix et cinq taux.

### Lignes

Avec l'option a, le HT s'écarte de R ÷ (1 + t) d'au plus (0,5 + t) ÷ (1 + t) centime, d'où une borne de 1 + (0,5 + t) ÷ (1 + t) centime par ligne : 1,5835 c à 20 %, 1,5393 c à 8,5 %, 1,5869 c à 21 % ; moins de 1,6 centime à tout taux sous 25 %, sous les 0,02 € de R120 chez Peppol (avec l'option e, la borne est 1,5 centime). Essais : 0,6667 c à 20 % et 0,7235 c à 8,5 % au prix public seul ; 1,2661 c dans 300 000 mois à deux prix mêlés ; 1,7273 c au plus pour une ligne d'avoir (borne : 2 centimes).

### Avoirs : la forme non arrondie (défaut 5)

- Avoirs d'une commission entière (factures de 1 à 300 commissions de 0,22 € remboursées une à une) : jamais hors d'aucune des deux formes. Part dont la TVA diffère de arrondi(HT × t) : 33,3 % à 20 %, 27,6 % à 8,5 %, 18,1 % à 21 %, 18,3 % à 9 % (option e : 33,3 %, 27,7 %, 18,2 %, 18,3 %).
- Avoirs de `fr_` partiels ou entiers (20 000 factures par taux, de 1 à 40 commissions, chaque `fr_` partiel trois fois sur dix, une à quatre commissions par avoir) : hors de la forme non arrondie, aucun à 20 % et à 10 % ; 136 sur 243 645 à 8,5 % (0,056 %, environ un sur 1 800) ; 922 sur 244 250 à 21 % (0,377 %) ; 151 sur 242 896 à 9 % (0,062 %) ; tous d'une ligne ; écart par ligne jusqu'à 1,065 c à 8,5 %, 1,160 c à 21 %, 1,080 c à 9 % ; jamais hors de la forme arrondie. L'option e en donne à peu près autant (131, 980 et 142).
- Plus petit exemple à 8,5 % : une commission de 0,22 € (0,20 € + 0,02 €) remboursée en deux `fr_`, 0,06 € (0,05 € + 0,01 €) puis 0,12 € ; cumul 0,18 €, HT 0,17 €, TVA 0,01 €, d'où un second avoir de 0,12 € HT + 0,00 €, quand 0,12 € × 8,5 % = 1,020 centime : écart de 1,020 c sans arrondi, 1 c arrondi. À 21 % : 0,02 € (0,02 € + 0,00 €) puis 0,12 € (0,09 € + 0,03 €, quand 0,09 € × 21 % = 1,890 c) : écart de 1,110 c.
- L'exemple de la vérification (0,19 € puis 0,13 €, sur deux commissions d'une facture à 8,5 %) donne avec l'option a 0,17 € + 0,02 € puis 0,12 € + 0,01 € (1,020 c au taux) : dans les deux formes.
- Aucun calcul ne tient à la fois l'avoir strict un à un et la facture rendue exactement (complément du tour 2). Le cas s'ajoute aux écarts que W30-3 fait vérifier avant le code ; un refus suit QW30-7 bis (option d : l'avoir dont la TVA serait refusée n'est pas émis et suit l'option c).

### Flux 1 (défaut 2)

Les deux tableaux publiés cochent BR-CO-17 au flux 1 (annexe 7 V2.0 : colonne F1 ; annexe A : flux 1 de base et complet). Si le portail public l'applique, les mois sans HT exact ne passent qu'avec l'option b de QW30-6 bis (deux factures), et un avoir refusé n'est pas émis et suit l'option c de QW30-7 bis (option d). QW30-6 bis le dit.
'''
ecrire('recherche-droit.md', s)

# ------------------------------------------------------------------ releve-lignes.md
s = lire('releve-lignes.md')
s = r(s, "2. la facture du mois se tire, taux par taux, de ce que Stripe a retenu : TVA contenue dans la somme retenue, HT = somme − "
         "TVA, le HT exact quand il existe ; 3. sans HT exact, la société paie exactement ce que Stripe a retenu ; la TVA est celle "
         "que contient cette somme, arrondie au plus près (l'autre partage, qui met toujours le centime à la charge de l'éditeur, "
         "est l'option e de QW30-6 bis, tour 3), jamais un remboursement ni un montant de l'arrondi",
      "2. la facture du mois se tire, taux par taux, de ce que Stripe a retenu : HT = le plus haut B tel que B + arrondi(B × "
      "taux) ne dépasse pas la somme retenue, TVA = somme − HT, le HT exact quand il existe ; 3. sans HT exact, la société paie "
      "exactement ce que Stripe a retenu, et le centime de TVA de plus est toujours à la charge de l'éditeur, pris sur son HT "
      "(option a de QW30-6 bis depuis le tour 4 ; la TVA contenue arrondie au plus près est l'option e), jamais un remboursement "
      "ni un montant de l'arrondi")
ecrire('releve-lignes.md', s)

# ------------------------------------------------------------------ questions-lot1-mises-a-jour.md
s = lire('questions-lot1-mises-a-jour.md')
s = r(s, "- La facture du mois part de ce que Stripe a retenu, taux par taux. La TVA est celle que contient cette somme, et le HT "
         "est cette somme moins sa TVA. Exemples :",
      "- La facture du mois part de ce que Stripe a retenu, taux par taux. Le HT est le plus haut qui ne fait pas dépasser cette "
      "somme avec sa TVA, et la TVA est le reste. Exemples :")
s = r(s, "(option a, la TVA que contient la somme, ou option e, le centime toujours à la charge de l'éditeur)",
      "(option a, le centime toujours à la charge de l'éditeur, ou option e, la TVA que contient la somme, arrondie au plus "
      "près)")
ecrire('questions-lot1-mises-a-jour.md', s)
