### QW30-6 bis · Les centimes de la facture du mois : la TVA du total et le montant de chaque ligne

**Le fait.** Stripe retient 0,22 € à chaque paiement. Chaque mois, PILIQI fait une facture de ce que Stripe a retenu et en tire le HT et la TVA. Deux sortes de centimes peuvent ne pas tomber juste : la TVA du total, et le montant de chaque ligne.

**1. La TVA du total.**

- En métropole et en Corse (20 %), avec 0,22 € et au taux d'aujourd'hui, la TVA du total tombe toujours juste. Exemple : 100 paiements, 22,00 € retenus = 18,33 € HT + 3,67 € de TVA, et 18,33 € × 20 % = 3,67 €. Ce n'est vrai qu'avec ce prix et ce taux. Avec un forfait propre de 0,15 € (ou un autre multiple impair de 0,03 €), chaque mois d'un nombre impair de paiements n'aurait aucun HT juste. Si le taux passait à 21 %, environ un mois sur six (18 % des totaux) n'en aurait aucun.
- Là où il n'y a pas de TVA (Guyane, Mayotte, Saint-Martin, Saint-Barthélemy, Saint-Pierre-et-Miquelon), elle tombe toujours juste.
- En Guadeloupe, en Martinique et à La Réunion (8,5 %), environ un mois sur treize (7,8 % des totaux), aucun HT ne tombe juste. Deux exemples :
  - 9 paiements, 1,98 € retenus. Avec 1,82 € HT, la TVA calculée sur le HT fait 0,15 € (total 1,97 €). Avec 1,83 € HT, elle fait 0,16 € (total 1,99 €). Aucun HT ne donne 1,98 €.
  - 20 paiements, 4,40 € retenus. Avec 4,05 € HT, la TVA calculée sur le HT fait 0,34 € (total 4,39 €). Avec 4,06 € HT, elle fait 0,35 € (total 4,41 €). Aucun HT ne donne 4,40 €.

La règle générale de la facture électronique européenne calcule la TVA sur le HT arrondi au centime. Pour ces totaux, elle manque donc la somme d'un centime, quel que soit le partage choisi.

**Dans quel sens tombe ce centime.** La facture doit dire un HT et une TVA dont la somme fait exactement ce que Stripe a retenu. Deux partages ne s'écartent que d'un centime du calcul sur le HT :

- 1,98 € : 1,82 € HT + 0,16 € (TVA un centime au-dessus du calcul sur le HT, 0,15 €) ou 1,83 € HT + 0,15 € (un centime au-dessous de 0,16 €) ;
- 4,40 € : 4,06 € HT + 0,34 € (TVA un centime au-dessous du calcul sur le HT, 0,35 €) ou 4,05 € HT + 0,35 € (un centime au-dessus de 0,34 €).

L'option a prend toujours la TVA que contient la somme payée, arrondie au plus près : 0,16 € pour 1,98 € (1,98 € × 8,5 ÷ 108,5 = 0,155 €), 0,34 € pour 4,40 € (0,345 €). Pour un prix convenu TTC, le BOFiP donne pour base le prix moins la taxe qu'il contient (BOI-TVA-BASE-10-20-20, § 30) : c'est cette TVA-là. Le centime tombe donc tantôt au-dessus du calcul sur le HT (1,98 €), et c'est vous qui le reversez en TVA, tantôt au-dessous (4,40 €). À 8,5 %, parmi les mois sans HT juste, il tombe au-dessous un peu plus d'une fois sur deux (53 %).

L'autre partage met toujours ce centime à votre charge : la TVA est toujours celle du centime au-dessus, et le centime se prend sur votre HT (4,40 € = 4,05 € HT + 0,35 €). C'est l'option e ci-dessous. Vous pouvez la préférer. Aucun des deux partages ne tient la règle stricte : un refus du portail public ou d'une plateforme les toucherait de la même façon.

**2. Le montant de chaque ligne, partout, même à 20 %.** La facture a une ligne par paiement : quantité 1, prix unitaire HT, montant HT. Le prix unitaire exact de 0,22 € à 20 % est 0,183333 € (0,22 € ÷ 1,2). Les montants des lignes, eux, sont au centime, et ensemble ils doivent faire le HT de la facture.

- Exemple : 2 paiements, 0,44 € = 0,37 € HT + 0,07 €. Les deux lignes font 0,19 € et 0,18 €, avec le même prix unitaire de 0,183333 €. La première dit donc « 1 × 0,183333 € = 0,19 € », à 0,67 centime du compte juste (0,18 €).
- Arrondir chaque ligne seule ne marche pas : 100 lignes de 0,18 € font 18,00 €, alors que le HT est 18,33 €. Les 100 lignes sont donc 33 lignes à 0,19 € et 67 à 0,18 €.
- L'écart d'une ligne reste toujours sous 1,5 centime (prouvé, `calculs.txt`). Au prix de 0,22 €, il ne dépasse pas 0,67 centime à 20 % et 0,72 centime à 8,5 %. Dans un mois à deux prix (un nouveau prix, ou un forfait propre, en cours de mois), il est allé jusqu'à 1,28 centime dans les essais.

Ce que disent les textes sur les lignes :

- Aucun contrôle publié de la facture française (ceux de la FNFE) ne compare le montant d'une ligne à quantité × prix unitaire.
- La norme française de la facture électronique cite pourtant, pour le montant de la ligne, une règle du réseau européen Peppol (montant = quantité × prix, arrondi au centime), dans une colonne qui reprend les règles de Peppol, pas dans ses colonnes de règles françaises. Chez Peppol, cette règle bloque la facture, mais avec une tolérance de 2 centimes, que nos lignes tiennent toujours.
- La liste officielle des motifs prévoit « Erreur de calcul de la facture », « pour les lignes, ou arrondi non accepté ». Avec ce motif, une plateforme peut rejeter la facture, et la société qui la reçoit peut la refuser. Le motif « Prix unitaires incorrects » ne sert qu'à une facture mise en litige ou approuvée en partie, jamais à un rejet ou à un refus.
- Aucun texte lu ne permet expressément cet écart, ni ne l'interdit.

**Ce que fait Claude en attendant (option a).**

- La TVA du total est celle que contient vraiment la somme payée : 1,98 € × 8,5 ÷ 108,5 = 0,155 €, arrondi à 0,16 €. Le prix convenu est TTC, et la base de la TVA est ce prix moins la taxe qu'il contient (BOFiP, BOI-TVA-BASE-10-20-20, § 30). Elle diffère de moins d'un centime de 1,82 € × 8,5 %. Et la TVA écrite sur une facture est due. Le BOFiP dit aussi d'appliquer le taux au prix hors taxe (BOI-TVA-DECLA-30-20-20-10, § 330), sans rien dire de l'arrondi : y voir le prix hors taxe avant son arrondi au centime (1,98 € ÷ 1,085 = 1,8249 €) est une lecture de Claude.
- Chaque ligne garde le prix unitaire exact, à six décimales (0,183333 €) : c'est le prix hors taxe qui sert à calculer la base, celui que la facture doit dire (BOI-TVA-DECLA-30-20-20-10, § 210 et 220). Les montants des lignes se tirent du HT par cumul, de sorte que leur somme est le HT.
- La facture elle-même, qui passe d'une plateforme agréée à l'autre, part dans le profil français étendu, que toute plateforme agréée doit savoir traiter. Ce profil n'applique pas la règle stricte de la TVA et admet un centime d'écart par ligne.
- La facture se dit déjà payée : rien à payer, rien à rendre. Les comptes de la société tombent juste au centime.

**Le risque.**

- Les données de chaque facture partent aussi vers le portail public de l'administration. Pour ces données, ses tableaux publiés se contredisent sur la TVA. L'un coche à la fois la règle stricte et la tolérance d'un centime. L'autre coche la règle stricte partout, et la tolérance seulement dans la forme complète de ces données, pas dans leur forme de base, qui sert au démarrage.
- Pour les lignes, rien ne dit ce que contrôlent le portail public, SUPER PDP et la plateforme qui reçoit les factures de la société (SUPER PDP, ou une autre si la société l'a quittée), ni si la société peut refuser la facture pour cet écart.
- Avant d'écrire le code, Claude vérifie ce que chacun accepte. S'ils refusent un écart, c'est votre réponse à cette question qui dit ce que fait PILIQI.

**Options.**

- **a) (recommandée)** Une seule facture par mois. La TVA est celle que contient la somme retenue, et le HT est cette somme moins cette TVA. Quand un HT juste existe, c'est toujours celui-là ; sinon, l'écart d'un centime suit la tolérance du profil étendu, tantôt au-dessus, tantôt au-dessous du calcul sur le HT. Chaque ligne a le prix unitaire exact, et son montant se tire du HT par cumul. Si le portail public, SUPER PDP ou la plateforme de la société refuse l'un de ces écarts, Claude ne choisit pas seul : il revient vers vous avant d'écrire le code, sans jamais rembourser ni écrire de montant de l'arrondi.
- **b)** Comme a, mais vous acceptez dès maintenant qu'en cas de refus de la TVA du total, ces mois-là, PILIQI fasse deux factures au lieu d'une, chacune avec un total qui tombe juste. Cela s'écarte de « une facture par mois », que vous avez décidé, et ne règle que la TVA du total : pour les lignes, elle suit a ou d. Exemple : les 9 paiements deviennent 4 paiements (0,88 € = 0,81 € HT + 0,07 €) et 5 paiements (1,10 € = 1,01 € HT + 0,09 €). Avec 0,22 €, ce partage est toujours possible, aux taux d'aujourd'hui comme à 21 %, 9 % ou 10 %. Avec certains forfaits propres, il ne l'est pas :
  - à 20 %, un prix multiple impair de 0,03 € (0,03, 0,09, 0,15, 0,21 €…) avec un nombre impair de paiements dans le mois ; par exemple, 0,15 € n'a aucun HT exact : 0,12 € HT donne 0,02 € de TVA (0,14 €), 0,13 € HT donne 0,03 € (0,16 €) ;
  - à 8,5 %, par exemple 0,06 € ou 0,32 € avec un seul paiement, qui ne tombe pas juste et ne se partage pas (0,19 €, 0,45 € et 0,57 € ont aussi de tels mois) ;
  - un prix pair ne suffit donc pas. Avec cette option, le prix d'un forfait propre se vérifie quand on le fixe, au taux de chaque territoire, et se refuse si un total du mois ne pouvait ni tomber juste ni se partager en deux ; 0 € et 0,22 € passent toujours ; à chaque changement légal du taux, chaque forfait propre se vérifie de nouveau (à 21 %, par exemple, 0,14 €, 0,20 € et 0,26 € ne passeraient plus).
- **c)** Facturer un centime de plus et écrire −0,01 € dans le « montant de l'arrondi ». Écartée, pour trois raisons :
  - une facture déjà payée doit dire payé exactement son total : avec 1,99 € de total, elle dirait payé un centime que la société n'a pas payé ; avec 1,98 € payé, le total et le payé ne seraient plus égaux, ce que la norme refuse pour une facture déjà payée ;
  - un centime resterait dans les comptes de la société ;
  - en appui, l'annexe de la norme française note, pour ce montant de l'arrondi, que ce mécanisme n'est pas appliqué en France.

  Le centime qu'elle voulait mettre à votre charge, l'option e le met à votre charge sans ce montant.
- **d)** Comme a, mais vous acceptez dès maintenant qu'en cas de refus des lignes, chaque ligne prenne pour prix unitaire son propre montant : « 1 × 0,19 € = 0,19 € » et « 1 × 0,18 € = 0,18 € ». Une ligne par paiement reste.
  - Vérifié par le calcul (`calculs.txt`), pour des prix de 0,01 € à 0,99 € et de 1 à 300 paiements, à six taux : chaque ligne tombe juste au centime, la somme des lignes reste le HT, aucun prix n'est négatif. Un mois à un seul prix a au plus deux prix unitaires (à 20 %, 0,18 € et 0,19 €), chacun à moins d'un centime du prix exact. À un prix d'un ou deux centimes, possible seulement par un forfait propre, une ligne peut valoir 0,00 €, son prix unitaire aussi, comme avec l'option a.
  - Reste à vérifier : la facture dirait deux prix unitaires HT pour le même service, alors que la loi demande « le prix unitaire hors taxe » et que le BOFiP le définit comme celui qui sert à calculer la base (BOI-TVA-DECLA-30-20-20-10, § 210 et 220). Claude le vérifierait avec le reste, avant le code. Le motif « Prix unitaires incorrects » ne permet pas, lui, de rejeter ou de refuser la facture.
- **e)** Comme a, mais quand aucun HT ne tombe juste, le centime est toujours à votre charge : le HT est le plus haut qui ne fait pas dépasser la somme retenue, et la TVA est le reste, toujours un centime au-dessus du calcul sur le HT. Exemples : 1,98 € = 1,82 € HT + 0,16 €, comme a ; 4,40 € = 4,05 € HT + 0,35 €, au lieu de 4,06 € + 0,34 €. Quand un HT juste existe, rien ne change : en métropole, avec 0,22 € au taux d'aujourd'hui, e et a font toujours la même facture.
  - Vérifié par le calcul (`calculs.txt`), de 1 à 100 000 paiements, à cinq taux et pour quatre prix : la facture fait toujours exactement ce que Stripe a retenu ; le HT et la TVA ne sont jamais négatifs ; la TVA reste dans la tolérance du profil étendu ; l'écart d'une ligne reste sous 1,6 centime au lieu de 1,5, toujours sous la tolérance de Peppol ; les avoirs d'une commission remboursée suivent le même calcul et rendent exactement la facture (QW30-7 bis).
  - La TVA écrite dépasse alors celle que contient le prix, d'au plus 0,54 centime à 8,5 % (0,35 € pour 0,345 € contenus). Vous la reversez, puisqu'elle est écrite. La société la déduit, mais la loi ne lui ouvre la déduction que de la taxe due sur l'opération : Claude vérifierait avant le code qu'elle peut déduire ce centime. C'est pour cela que a reste recommandée.
  - Comme a, elle s'écarte d'un centime de la règle stricte : elle ne met pas à l'abri d'un refus.

(Textes : BOI-TVA-BASE-10-20-20, § 30, prix convenu TTC ; BOI-TVA-DECLA-30-20-20-10, § 210 et 220, prix unitaire hors taxe, et § 330, taux légal appliqué au prix hors taxe ; CGI, annexe II, art. 242 nonies A, I, 8° et 11° ; CGI, art. 283, 3, TVA mentionnée due ; CJCE, 13 décembre 1989, Genius Holding, C-342/87, déduction limitée à la taxe due sur l'opération (option e) ; norme EN 16931, règles BR-CO-10 (somme des lignes égale au HT) et BR-CO-17 (TVA égale au HT × taux, arrondie au centime : « la règle stricte ») ; norme XP Z12-012, annexe A, règle BR-FREXT-S-09 du profil EXTENDED-CTC-FR (« le profil français étendu », tolérance d'un centime par ligne), règle BR-FR-CO-09 de la facture déjà payée, colonnes du flux 1 de base et complet (« les données envoyées au portail public », forme de base et forme complète ; le « flux 2 » est la facture entre plateformes agréées), règle PEPPOL-EN16931-R120 de Peppol (montant de la ligne égal à quantité × prix) dans sa seule colonne CIUS, note de la même colonne pour le montant de l'arrondi BT-114 (« This mechanism is not applied in France. », feuille « Flux 2 UBL EXT-CTC-FR », ligne 465), et tableau des motifs de statuts ; spécifications externes de la facturation électronique v3.3, annexe 7 V2.0, règle EXTCTCFR-BR-S-9, colonne du flux 1 et motifs CALCUL_ERR (« Erreur de calcul de la facture ») et PU_ERR (« Prix unitaires incorrects ») ; norme XP Z12-014, § 2.4 (rejet en réception, statut 213), § 2.5 (refus par l'acheteur, statut 210) et cas n° 2 ; règle PEPPOL-EN16931-R120, Peppol BIS Billing 3.0, schematron 3.1.0, tolérance de 0,02 €. La règle BR-CO-16, montant à payer = total TTC − montant payé + montant de l'arrondi : l'annexe 7 et l'annexe A ne la cochent ni pour le profil étendu ni pour le flux 1, mais le contrôle publié par la FNFE pour le profil étendu la garde, bloquante. L'option a, comme l'option e, la respecte de toute façon : montant à payer = TTC − payé = 0.)

