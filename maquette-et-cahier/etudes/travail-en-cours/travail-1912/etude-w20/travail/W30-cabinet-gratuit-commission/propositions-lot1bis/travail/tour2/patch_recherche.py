"""Met recherche-droit.md à jour pour le tour 2 (défauts 1, 2, 5, 6, 7 et 8 de verification-tour2.md)."""
import sys

p = sys.argv[1]
s = open(p, encoding='utf-8').read()


def un(vieux, neuf):
    global s
    assert s.count(vieux) == 1, (vieux[:90], s.count(vieux))
    s = s.replace(vieux, neuf)


un("Les fichiers lus sont dans `sources/`, les calculs dans `outils/centimes.py`.\n",
   "Les fichiers lus sont dans `sources/`, les calculs dans `outils/centimes.py` puis `calculs.py` (sortie : `calculs.txt`).\n\n"
   "**À lire d'abord.** Les sections 1 à 4 et « Références à mettre dans `lois-a-relire-suite.md` » ont été écrites quand seul le "
   "prix des départements d'outre-mer était dit TTC (0,20 € HT en métropole, 0,24 € retenus, 24,00 € pour 100 paiements). Elles "
   "restent pour leurs citations des sources, mais les deux compléments de la fin les remplacent partout où ils diffèrent : "
   "« Complément : 0,22 € TTC partout » et « Complément du tour 2 : lignes, avoirs, BR-CO-16, § 330 et compte 4711 ». La réponse "
   "courte ci-dessous est à jour.\n")

un("2. Sans TVA, et à 20 % au taux d'aujourd'hui, au prix public de 0,22 € TTC, le calcul tombe toujours juste (voir le complément à la fin). Ce n'est vrai qu'au taux d'aujourd'hui : à 21 %, 18,18 % des totaux de 0,22 € n'auraient aucun HT exact.",
   "2. Sans TVA, et à 20 % au taux d'aujourd'hui, au prix public de 0,22 € TTC, la TVA du total tombe toujours juste (voir le complément à la fin). Ce n'est vrai qu'à ce prix et à ce taux : à 21 %, 18,18 % des totaux de 0,22 € n'auraient aucun HT exact ; à 20 %, un forfait propre de 0,15 € (ou tout multiple impair de 0,03 €) laisse sans HT exact chaque total d'un nombre impair de paiements. Le montant des lignes, lui, ne tombe pas juste même à 20 % (point 7).")

un("Cette TVA est pourtant le taux légal appliqué au prix hors taxe avant son arrondi au centime (BOI-TVA-DECLA-30-20-20-10, § 330), à moins d'un centime de « HT arrondi × taux »,",
   "Cette TVA est pourtant celle que contient le prix convenu TTC (BOI-TVA-BASE-10-20-20, § 30 : base égale au prix moins la taxe qu'il contient), à moins d'un centime de « HT arrondi × taux » ; y voir aussi le taux légal appliqué au prix hors taxe avant son arrondi (BOI-TVA-DECLA-30-20-20-10, § 330) est une lecture de Claude, ce paragraphe ne disant rien de l'arrondi ;")

un("6. Reste à vérifier avant de coder : que SUPER PDP sait émettre ce profil et ce que le portail public accepte au flux 1 (non vérifié). S'ils refusent l'écart, la facture de ces mois-là suit la réponse de l'éditeur à QW30-6 bis : l'option a y revient vers l'éditeur ; l'option b, deux factures ces mois-là, s'écarte de « une facture par mois » (voir le complément, « Secours de deux factures »).",
   "6. Reste à vérifier avant de coder : que SUPER PDP sait émettre ce profil, et ce qu'acceptent le portail public au flux 1, SUPER PDP et la plateforme de réception de la société (SUPER PDP ou une autre après une déconnexion), ainsi que le refus de l'acheteur (statut 210, motif CALCUL_ERR), pour trois écarts : la TVA d'un total sans HT exact, le montant d'une ligne face à quantité × prix unitaire (point 7) et la TVA d'un avoir tirée du cumul (point 8) (non vérifié). S'ils refusent, la facture suit la réponse de l'éditeur à QW30-6 bis, l'avoir celle à QW30-7 bis : l'option a y revient vers l'éditeur ; l'option b de QW30-6 bis, deux factures ces mois-là, s'écarte de « une facture par mois » (voir le complément, « Secours de deux factures ») ; l'option d, un prix unitaire égal au montant de chaque ligne, est vérifiée par le calcul.\n"
   "7. Le montant de chaque ligne (BT-131), tiré du HT par cumul, s'écarte de quantité × prix unitaire (BT-129 × BT-146) d'au plus 1,5 centime, même à 20 % : 0,19 € pour 1 × 0,183333 €. R120 de Peppol, que l'annexe A de XP Z12-012 cite dans sa seule colonne CIUS, l'admet avec 0,02 € de tolérance ; aucun schematron FNFE ne la contrôle ; l'annexe 7 donne le motif CALCUL_ERR « pour les lignes, ou arrondi non accepté ». Rien ne permet expressément cet écart (complément du tour 2).\n"
   "8. Un avoir tiré du cumul rend exactement la facture, mais environ un avoir d'une commission sur trois à 20 % s'écarte d'un centime de BR-CO-17 strict (0,19 € HT + 0,03 €), toujours dans la tolérance BR-FREXT-S-09 ; des avoirs stricts un à un rendraient plus de TVA que la facture n'en porte (complément du tour 2).")

for vieux, neuf in [
    ("## 1. Facture électronique\n", "## 1. Facture électronique (écrit avant « 0,22 € TTC partout » : les compléments priment)\n"),
    ("## 2. Mentions obligatoires et prix TTC\n", "## 2. Mentions obligatoires et prix TTC (écrit avant « 0,22 € TTC partout » : les compléments priment)\n"),
    ("## 3. Un centime que le vendeur ne reçoit pas\n", "## 3. Un centime que le vendeur ne reçoit pas (écrit avant « 0,22 € TTC partout » : les compléments priment)\n"),
    ("## 4. Conclusion : la manière permise, simple et juste\n",
     "## 4. Conclusion : la manière permise, simple et juste (écrit avant « 0,22 € TTC partout » : les compléments priment)\n\n"
     "Les montants de cette section sont ceux de l'ancien prix (0,20 € HT en métropole, 0,24 € retenus, prix unitaire 0,200000 €). Ceux du prix de 0,22 € TTC partout (22,00 € = 18,33 € HT + 3,67 € pour 100 paiements à 20 %, prix unitaire 0,183333 €) sont dans les compléments.\n"),
    ("## Références à mettre dans `lois-a-relire-suite.md` (lot L83)\n",
     "## Références à mettre dans `lois-a-relire-suite.md` (lot L83) (remplacées par celles des compléments)\n"),
]:
    un(vieux, neuf)

un("| 100 paiements à 20 % | 24,00 | 20,00 | 4,00 | 4,00 |",
   "| 100 paiements à 20 % (ancien prix ; à 0,22 € : 22,00 = 18,33 + 3,67) | 24,00 | 20,00 | 4,00 | 4,00 |")
un("| 100 paiements sans TVA | 20,00 | 20,00 | 0,00 | 0,00 |",
   "| 100 paiements sans TVA (ancien prix ; à 0,22 € : 22,00) | 20,00 | 20,00 | 0,00 | 0,00 |")

un("L'annexe 7 V2.0 dit de même : « En profil extended, la règle BR-CO-16 ne s'applique pas », colonne F1 vide.",
   "L'annexe 7 V2.0 dit de même : « En profil extended, la règle BR-CO-16 ne s'applique pas », colonne F1 vide. Les schematrons de la FNFE du profil EXTENDED-CTC-FR la gardent pourtant, bloquante (`EXTENDED-CTC-FR-UBL.sch` l. 124, `EXTENDED-CTC-FR-CII.sch` l. 94) ; la méthode la tient de toute façon : BT-115 = BT-112 − BT-113 = 0, sans BT-114 (complément du tour 2).")

un("Aucune règle de ce type n'a été trouvée : ni dans l'annexe 7, ni dans XP Z12-012 (annexe A), ni dans les schematrons EXTENDED-CTC-FR de la FNFE (recherche sur les tests qui lient le prix au montant de ligne : aucun résultat). Des règles d'autres réseaux (Peppol) n'ont pas été examinées. La plateforme peut avoir ses propres contrôles (non vérifié).",
   "Remplacé par le complément du tour 2, « Lignes : montant et prix unitaire ». Aucun schematron EXTENDED-CTC-FR de la FNFE ne lie le montant de la ligne au prix ; mais l'annexe A de XP Z12-012 cite, pour BT-131, la règle PEPPOL-EN16931-R120 dans sa colonne CIUS, et l'annexe 7 donne le motif de rejet ou de refus CALCUL_ERR « pour les lignes, ou arrondi non accepté ». La plateforme peut avoir ses propres contrôles (non vérifié).")

un("- **Cette TVA est celle que veut l'administration.** BOI-TVA-DECLA-30-20-20-10, § 330 : « il convient d'appliquer les taux légaux de la taxe au prix « hors taxe » des biens livrés ou services rendus. » Le prix hors taxe convenu est R ÷ (1 + taux) (§ 30) ; la TVA retenue est ce taux appliqué à ce prix avant son arrondi au centime :",
   "- **Cette TVA tient par le prix convenu TTC.** BOI-TVA-BASE-10-20-20, § 30 : le prix convenu est présumé TTC et la base est ce prix moins la taxe qu'il contient ; la TVA retenue est celle que contient R. BOI-TVA-DECLA-30-20-20-10, § 330 : « il convient d'appliquer les taux légaux de la taxe au prix « hors taxe » des biens livrés ou services rendus. » Ce paragraphe ne dit rien de l'arrondi ; y lire le prix hors taxe R ÷ (1 + taux) avant son arrondi au centime est une lecture de Claude, que la proposition ne donne plus pour le texte (complément du tour 2) :")

un("   BR-CO-16 (BT-115 = BT-112 − BT-113 + BT-114) n'est pas en cause : l'annexe A ne l'applique ni au profil EXTENDED-CTC-FR ni au flux 1 ; c'est une règle du profil EN 16931.",
   "   BR-CO-16 (BT-115 = BT-112 − BT-113 + BT-114) : l'annexe A et l'annexe 7 ne la cochent ni pour le profil EXTENDED-CTC-FR ni pour le flux 1, mais les schematrons de la FNFE de ce profil la gardent, bloquante (UBL l. 124, CII l. 94). Elle ne départage pas : la méthode retenue la tient (BT-115 = 1,98 − 1,98 = 0), et la piste du montant de l'arrondi aussi (1,99 − 1,99 − 0,01 ≠ 0 si BT-113 = BT-112 ; 1,99 − 1,98 − 0,01 = 0 si BT-113 = 1,98 €, mais alors BR-FR-CO-09 tombe).")

un("  La somme des lignes est le HT du taux (BR-CO-10). L'écart entre une ligne et son prix unitaire reste sous 0,87 centime dans tous les cas essayés, y compris un mois à deux prix (0,22 € puis 0,15 €). Aucune règle de l'annexe 7 ne lie le montant de la ligne (BT-131) au produit quantité × prix (BT-129 × BT-146).",
   "  La somme des lignes est le HT du taux (BR-CO-10). L'écart entre une ligne et quantité × prix unitaire est prouvé sous 1,5 centime (au plus 2 centimes sur un avoir) ; au prix de 0,22 €, il ne dépasse pas 0,67 centime à 20 % et 0,72 centime à 8,5 % ; dans un mois à deux prix mêlés, les essais vont jusqu'à 1,28 centime (1,18 centime pour 0,05 €, 0,22 €, 0,05 € à 9 %). Ce que les sources en disent, et l'option d qui supprime l'écart : complément du tour 2.")

un("- **SUPER PDP.** Il faut qu'elle sache émettre le profil EXTENDED-CTC-FR",
   "- **La plateforme de réception de la société et l'acheteur.** Une société peut quitter SUPER PDP pour une autre plateforme agréée (`facture-electronique.md` l. 26). La plateforme de réception rejette une facture en erreur (statut 213, XP Z12-014, § 2.4) ; la société qui reçoit la facture peut la refuser (statut 210, § 2.5) avec le motif CALCUL_ERR. Toute plateforme doit savoir traiter le profil EXTENDED-CTC-FR (XP Z12-014). Ce qu'elle contrôle s'établit avant le code, pour la TVA du total, les lignes et les avoirs.\n"
   "- **Les lignes et les avoirs.** Le montant d'une ligne face à quantité × prix unitaire (au plus 1,5 centime ; 2 sur un avoir) et la TVA d'un avoir tirée du cumul (un centime d'écart à BR-CO-17 strict dans environ un avoir d'une commission sur trois à 20 %) se vérifient auprès du portail public, de SUPER PDP et de la plateforme de réception ; s'ils sont refusés, la facture suit la réponse à QW30-6 bis, l'avoir celle à QW30-7 bis.\n"
   "- **SUPER PDP.** Il faut qu'elle sache émettre le profil EXTENDED-CTC-FR")

un("BOI-TVA-BASE-10-20-20, § 30 ; BOI-TVA-DECLA-30-20-20-10, § 330 ; CGI, art. 283, 3 ; CGI, annexe II, art. 242 nonies A, I, 8° et 11° ; annexe 7 V2.0 du paquet v3.3 (BR-CO-10, BR-CO-17, BR-O-11, EXTCTCFR-BR-S-9, EXTCTCFR-BR-O-11, colonne F1) ; XP Z12-012, annexe A (BR-FREXT-S-09, BR-FR-CO-09, colonnes du flux 1 base et full) ; XP Z12-014, cas n° 2. BR-CO-16 ne se cite que comme règle du profil EN 16931, que ni le profil EXTENDED-CTC-FR ni le flux 1 n'appliquent.",
   "BOI-TVA-BASE-10-20-20, § 30 ; BOI-TVA-DECLA-30-20-20-10, § 210, 220 et 330 (le § 330 comme lecture de Claude, lequel ne dit rien de l'arrondi) ; CGI, art. 283, 3 ; CGI, annexe II, art. 242 nonies A, I, 8° et 11° ; annexe 7 V2.0 du paquet v3.3 (BR-CO-10, BR-CO-17, BR-O-11, EXTCTCFR-BR-S-9, EXTCTCFR-BR-O-11, colonne F1, motifs CALCUL_ERR et PU_ERR) ; XP Z12-012, annexe A (BR-FREXT-S-09, BR-FR-CO-09, colonnes du flux 1 base et full, R120 dans la colonne CIUS de BT-131, tableau des motifs de statuts) ; XP Z12-014, § 2.4, § 2.5 et cas n° 2 ; schematrons de la FNFE du profil EXTENDED-CTC-FR (BR-CO-16 gardée, BR-CO-17 désactivée, BR-FREXT-S-09) ; règle PEPPOL-EN16931-R120 (Peppol BIS Billing 3.0, schematron 3.1.0). BR-CO-16 se cite comme règle que les annexes ne cochent pas pour ce profil mais que son schematron FNFE garde, et que la méthode tient.")

s = s.rstrip('\n') + '\n' + r'''
## Complément du tour 2 : lignes, avoirs, BR-CO-16, § 330 et compte 4711

Ce complément répond à la vérification du tour 2 (`verification-tour2.md`). Il prime sur ce qui précède. Les chiffres viennent de `calculs.py` (sortie : `calculs.txt`, « ERREURS : 0 »), calcul en entiers (centimes, et millionièmes d'euro pour les prix unitaires).

### Lignes : montant et prix unitaire

**Le fait.** Une ligne par paiement : quantité 1 (BT-129), prix unitaire HT (BT-146) = retenue ÷ (1 + taux), à six décimales, montant HT (BT-131) à deux décimales, différence de cumuls tirés du HT du taux, pour que la somme des lignes soit le HT (BR-CO-10). Le montant d'une ligne s'écarte donc de quantité × prix unitaire, même à 20 % :

- 2 paiements à 20 % : 0,44 € = 0,37 € HT + 0,07 € ; lignes 0,19 € et 0,18 €, toutes deux au prix de 0,183333 € ; arrondi(1 × 0,183333) = 0,18 € ; écart de la première : 0,6667 centime ;
- 100 paiements à 20 % : 33 lignes à 0,19 € et 67 à 0,18 €, même prix unitaire ; arrondir chaque ligne seule donnerait 100 × 0,18 € = 18,00 € au lieu de 18,33 €, contre BR-CO-10.

**Borne prouvée.** Avec u(k) = retenue(k) ÷ (1 + taux), le HT du taux = R ÷ (1 + taux) + δ, |δ| ≤ 0,5 centime ; le cumul arrondi des k premières lignes vaut HT × S(k) ÷ R + e(k), e(k) dans ]−0,5 ; 0,5] centime, e(0) = e(n) = 0. Donc ligne(k) − u(k) = δ × retenue(k) ÷ R + e(k) − e(k−1), d'où un écart sous 1,5 centime, plus le demi-millionième d'euro de l'arrondi du prix : au plus 1,5 centime. Pour un avoir, le HT vient de deux arrondis du cumul (TVA = T(C) − T(C − A)), |δ| < 1 centime, d'où au plus 2 centimes.

**Essais** (`calculs.txt`) :

| Cas | Écart le plus grand |
|---|---|
| Prix public de 0,22 € seul, 1 à 2 000 paiements | 0,67 c à 20 % ; 0,72 c à 8,5 % ; 0 sans TVA ; 0,82 c à 21 % ; 0,82 c à 9 % |
| Un prix de 0,01 € à 0,99 €, 1 à 400 paiements | 0,9954 c (0,51 € à 8,5 %, 109 paiements) |
| 0,22 € puis un autre prix, en blocs, 0 à 25 de chacun | 0,9917 c |
| 300 000 mois à deux prix mêlés, 1 à 60 paiements, six taux | 1,2810 c (21 % ; 0,15 €, 0,65 €, 0,15 €) |
| 0,05 €, 0,22 €, 0,05 € à 9 % (cas de la vérification) | 1,1835 c |
| 1 077 757 avoirs de 1 à 6 lignes, `fr_` partiels ou entiers, deux prix mêlés | 1,7273 c |

La borne n'est jamais dépassée, et la tolérance de R120 chez Peppol (0,02 €) est toujours tenue. Le seuil « sous 0,87 centime » écrit plus haut ne valait que pour les mois essayés alors (prix en blocs) : il est remplacé par ces chiffres.

**Ce que disent les sources.**

- XP Z12-012, annexe A V1.4, feuilles « Flux 2 UBL EXT-CTC-FR » (ligne 476), « Flux 2 UBL EN16931 FR » (ligne 279) et « Flux 1 UBL » (ligne 115), ligne BT-131 : la colonne « CIUS (CORE INVOICE USAGE SPECIFICATION) » cite « PEPPOL-EN16931-R120: Invoice line net amount (BT-131) MUST equal (Invoiced quantity (BT-129) * (Item net price (BT-146) /item price base quantity (BT-149)) + Sum of invoice line charge amount (BT-142) - sum of invoice line allowance amount (BT-136), rounded 2 digits ». Les colonnes de règles de la même ligne ne la citent pas : « Règle Flux 2, 8 sortant, 9 » donne BR-FR-DEC-01 et BR-FR-MV-10, « Règles de la norme 16931 » donne BR-24. La feuille « A LIRE » ne dit pas quelle force a la colonne CIUS.
- Peppol BIS Billing 3.0, `PEPPOL-EN16931-UBL.sch` (« Last update: 2026 November release 3.1.0 », copie dans `sources/peppol/`) : R120 est `flag="fatal"`, avec `u:slack($lineExtensionAmount, ($quantity * ($priceAmount div $baseQuantity)) + $chargesTotal - $allowancesTotal, 0.02)`, où `u:slack` vaut `xs:decimal($exp + $slack) >= $val and xs:decimal($exp - $slack) <= $val` : tolérance de 0,02 €, bornes comprises.
- Schematrons de la FNFE du profil EXTENDED-CTC-FR (UBL et CII) : aucune règle ne lie BT-131 à BT-129 × BT-146.
- Motifs : annexe 7 V2.0 (`annexe7.txt`, l. 324 et 335) et XP Z12-012, annexe A V1.4, feuille « Tableau des motifs de STATUTS ». CALCUL_ERR, « Erreur de calcul de la facture », « Soit détecté au schematron, soit après (pour les lignes, ou arrondi non accepté) », vaut pour les statuts Rejetée à l'émission, Rejetée en réception, Refusée (B2B et B2G) et En litige. PU_ERR, « Prix Unitaires incorrects », « Un prix Unitaire n'est pas celui attendu », ne vaut que pour En litige et Approuvée partiellement.
- XP Z12-014, § 2.4 : la plateforme de réception « DOIT rejeter la facture » en cas d'erreur aux contrôles réglementaires (statut 213). § 2.5 : l'acheteur peut refuser la facture (statut 210) ; « le statut « Refusée » NE DOIT PAS être utilisé en cas de litige ou de désaccord sur le contenu d'une facture ». Le profil EXTENDED-CTC-FR fait partie du « Socle Minimal que les assujettis et les Plateformes Agréées DOIVENT être en capacité de traiter ».
- Aucune source lue ne permet expressément l'écart, ni ne l'interdit. Ce qu'acceptent le portail public, SUPER PDP et la plateforme de réception de la société s'établit avant le code (W30-3).

**Option qui supprime l'écart en gardant une ligne par paiement (option d de QW30-6 bis).** Le prix unitaire de chaque ligne prend son montant, à deux décimales. Vérifié pour des prix de 0,01 € à 0,99 €, 1 à 300 paiements, six taux : quantité × prix unitaire = montant exactement (R120 tenue sans tolérance), somme des lignes = HT, aucun prix négatif, au plus deux prix unitaires pour un mois à un seul prix (0,18 € et 0,19 € à 20 %), chacun à moins d'un centime (au plus 0,9954 c) du prix hors taxe exact ; 26 754 lignes à 0,00 € pour des prix d'un ou deux centimes, comme avec l'option a. Reste non vérifié : qu'une facture qui donne deux prix unitaires HT pour le même service respecte la mention du prix unitaire HT (CGI, ann. II, art. 242 nonies A, I, 8° ; BOI-TVA-DECLA-30-20-20-10, § 220 : « Le prix hors taxe […] à mentionner sur les factures est celui qui est retenu pour déterminer la base d'imposition »). PU_ERR, qui viserait un prix unitaire inattendu, ne sert qu'à un litige ou à une approbation partielle, jamais à un rejet ou à un refus. L'option a reste recommandée : son prix unitaire est exactement celui qui sert à la base, et son écart reste dans la tolérance de R120 chez Peppol.

### Avoirs et BR-CO-17 strict

La TVA d'un avoir se tire du cumul remboursé sur la facture. Elle rend exactement la facture, mais un avoir pris seul peut s'écarter d'un centime de BR-CO-17 strict (TVA = arrondi(HT × taux)). Exemple, facture de 2 commissions à 20 % (0,44 € = 0,37 € HT + 0,07 €), rendues une à une : 0,18 € HT + 0,04 € (strict : 0,04 €), puis 0,19 € HT + 0,03 € (strict : 0,04 €). Des avoirs stricts un à un, chacun le HT exact de 0,22 € (0,18 € + 0,04 €), rendraient 0,08 € de TVA pour 0,07 € facturés : la règle stricte avoir par avoir et un total exact sont incompatibles.

Avoirs d'une commission chacun, factures de 1 à 300 commissions remboursées une à une (`calculs.txt`) : TVA différente de arrondi(HT × taux) dans 33,3 % des avoirs à 20 %, 27,7 % à 8,5 %, 18,2 % à 21 %, 18,3 % à 9 %, 0 sans TVA et à 10 % ; aucun hors de la tolérance BR-FREXT-S-09. Cette tolérance s'écrit, dans le schematron de la FNFE (`EXTENDED-CTC-FR-UBL.sch` l. 832 et 853), |BT-117 − arrondi(BT-116 × taux ÷ 100)| ≤ 0,01 × (nombre de lignes + nombre de remises et charges) ; `calculs.py` la contrôle sous cette forme. BR-CO-17 est désactivée dans les schematrons de la FNFE du profil (UBL l. 411 à 413, « Règle désactivée dans l'EXTENDED-CTC-FR » ; CII l. 938 à 940). Au flux 1, les tables se contredisent comme pour la facture. Le contrôle d'avant le code (W30-3) couvre donc aussi les avoirs, à tout taux ; s'ils sont refusés, l'avoir suit la réponse de l'éditeur à QW30-7 bis.

### BR-CO-16

L'annexe 7 et l'annexe A ne la cochent ni pour le profil EXTENDED-CTC-FR ni pour le flux 1, mais les schematrons de la FNFE du profil la gardent, `flag="fatal"` (`EXTENDED-CTC-FR-UBL.sch` l. 124, `EXTENDED-CTC-FR-CII.sch` l. 94). La facture et l'avoir la tiennent : BT-115 = BT-112 − BT-113 = 0, sans BT-114.

### § 330 de BOI-TVA-DECLA-30-20-20-10

Il dit d'appliquer les taux légaux au prix hors taxe et ne dit rien de l'arrondi. La méthode tient par BOI-TVA-BASE-10-20-20, § 30 (prix présumé TTC, base égale au prix moins la taxe qu'il contient) et par la tolérance du profil. Le lien entre le § 330 et un prix hors taxe pris avant son arrondi est une lecture de Claude, dite comme telle dans W30-3 et QW30-6 bis ; la règle de la commission ne le cite plus.

### Totaux sans HT exact à 20 % : forfait propre

Au prix public de 0,22 €, aucun total n'est sans HT exact à 20 % (22 × n ne vaut jamais 3 modulo 6). Un forfait propre en fait naître : 0,15 € ou tout multiple impair de 0,03 €, avec un nombre impair de paiements, donne un total qui vaut 3 modulo 6. La règle dit donc « au prix public d'aujourd'hui, aucun à 20 % » et « un forfait propre ou un nouveau taux peut en faire naître à 20 % » ; elle n'écrit pas « avec 0,22 € », le montant ne s'écrivant qu'à un seul endroit (décision de l'éditeur, point 10).

### Compte 4711

`comptabilite-cloture-banque-et-tresorerie.md` l. 40 ne laissait entrer en `4711`, hors « Mettre en attente », que les parts d'un versement de Stripe qui attendent leur facture, et les en faisait sortir par son paiement. La commission que l'éditeur rembourse revient dans un versement, entre en `4711` à l'affectation avec le motif « Commission de PILIQI remboursée, avoir attendu » et en sort par son avoir de PILIQI ; la proposition change la l. 40 et la l. 37. Tant qu'elle y attend, elle compte dans le refus de la clôture, comme toute somme en `4711` : avec l'option a de QW30-7 bis, la clôture de la société attend l'avoir des deux opérateurs ; avec l'option c, aucun avoir ne solderait `4711`, et qui tient la comptabilité classerait la somme à la main. À faire vérifier par un expert-comptable (W30-5).
'''
open(p, 'w', encoding='utf-8').write(s)
print('ok')
