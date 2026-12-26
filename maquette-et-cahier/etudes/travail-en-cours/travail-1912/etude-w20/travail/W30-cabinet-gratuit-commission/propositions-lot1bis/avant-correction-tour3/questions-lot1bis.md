# W30 · lot 1 bis · questions à l'éditeur

L'éditeur a tranché : la commission de PILIQI est de 0,22 € TTC par paiement réussi par un lien, partout, TVA comprise, et rien n'est jamais rendu. Deux questions restent. Chacune a son option a, recommandée, que la proposition applique en attendant la réponse, marquée « (décision de Claude, option recommandée, QW30-n bis) ». Les numéros portent « bis » pour ne pas croiser ceux du lot 2 (QW30-6 à QW30-13).

Deux questions n'ont plus lieu d'être et ne sont pas reposées. L'éditeur a décidé que rien n'est jamais rendu. Claude en tire deux choses (décision de Claude, option recommandée) : le prix d'un forfait propre est lui aussi une somme TTC, et une hausse ou une baisse du taux de TVA se calcule de la même façon, sans rien rendre ni réclamer.

### QW30-6 bis · Les centimes de la facture du mois : la TVA du total et le montant de chaque ligne

**Le fait.** Stripe retient 0,22 € à chaque paiement. Chaque mois, PILIQI fait une facture de ce que Stripe a retenu et en tire le HT et la TVA. Deux sortes de centimes peuvent ne pas tomber juste : la TVA du total, et le montant de chaque ligne.

**1. La TVA du total.**

- En métropole et en Corse (20 %), avec 0,22 € et au taux d'aujourd'hui, la TVA du total tombe toujours juste. Exemple : 100 paiements, 22,00 € retenus = 18,33 € HT + 3,67 € de TVA, et 18,33 € × 20 % = 3,67 €. Ce n'est vrai qu'avec ce prix et ce taux. Avec un forfait propre de 0,15 € (ou un autre multiple impair de 0,03 €), chaque mois d'un nombre impair de paiements n'aurait aucun HT juste. Si le taux passait à 21 %, environ un mois sur six (18 % des totaux) n'en aurait aucun.
- En Guyane et à Mayotte (sans TVA), elle tombe toujours juste.
- En Guadeloupe, en Martinique et à La Réunion (8,5 %), environ un mois sur treize (7,8 % des totaux), aucun HT ne tombe juste. Exemple : 9 paiements, 1,98 € retenus. Avec 1,82 € HT, la TVA calculée sur le HT fait 0,15 € (total 1,97 €). Avec 1,83 € HT, elle fait 0,16 € (total 1,99 €). Aucun HT ne donne 1,98 €.

La règle générale de la facture électronique européenne (BR-CO-17) calcule la TVA sur le HT arrondi au centime. Elle manque donc ce 1,98 € d'un centime.

**2. Le montant de chaque ligne, partout, même à 20 %.** La facture a une ligne par paiement : quantité 1, prix unitaire HT, montant HT. Le prix unitaire exact de 0,22 € à 20 % est 0,183333 € (0,22 € ÷ 1,2). Les montants des lignes, eux, sont au centime, et ensemble ils doivent faire le HT de la facture (règle BR-CO-10).

- Exemple : 2 paiements, 0,44 € = 0,37 € HT + 0,07 €. Les deux lignes font 0,19 € et 0,18 €, avec le même prix unitaire de 0,183333 €. La première dit donc « 1 × 0,183333 € = 0,19 € », à 0,67 centime du compte juste (0,18 €).
- Arrondir chaque ligne seule ne marche pas : 100 lignes de 0,18 € font 18,00 €, alors que le HT est 18,33 €. Les 100 lignes sont donc 33 lignes à 0,19 € et 67 à 0,18 €.
- L'écart d'une ligne reste toujours sous 1,5 centime (prouvé, `calculs.txt`). Au prix de 0,22 €, il ne dépasse pas 0,67 centime à 20 % et 0,72 centime à 8,5 %. Dans un mois à deux prix (un nouveau prix, ou un forfait propre, en cours de mois), il est allé jusqu'à 1,28 centime dans les essais.

Ce que disent les textes sur les lignes :

- Aucun contrôle publié de la facture française (les schematrons de la FNFE) ne compare le montant d'une ligne à quantité × prix unitaire.
- La norme XP Z12-012 cite pourtant, pour le montant de la ligne, une règle du réseau européen Peppol (R120 : montant = quantité × prix, arrondi au centime), dans une colonne qui reprend les règles de Peppol, pas dans ses colonnes de règles françaises. Chez Peppol, cette règle bloque la facture, mais avec une tolérance de 2 centimes, que nos lignes tiennent toujours.
- La liste officielle des motifs prévoit « Erreur de calcul de la facture » (CALCUL_ERR, « pour les lignes, ou arrondi non accepté »). Avec ce motif, une plateforme peut rejeter la facture, et la société qui la reçoit peut la refuser (statut 210). Le motif « Prix unitaires incorrects » (PU_ERR) ne sert qu'à une facture mise en litige ou approuvée en partie, jamais à un rejet ou à un refus.
- Aucun texte lu ne permet expressément cet écart, ni ne l'interdit.

**Ce que fait Claude en attendant (option a).**

- La TVA du total est celle que contient vraiment la somme payée : 1,98 € × 8,5 ÷ 108,5 = 0,155 €, arrondi à 0,16 €. Le prix convenu est TTC, et la base de la TVA est ce prix moins la taxe qu'il contient (BOFiP, BOI-TVA-BASE-10-20-20, § 30). Elle diffère de moins d'un centime de 1,82 € × 8,5 %. Et la TVA écrite sur une facture est due. Le BOFiP dit aussi d'appliquer le taux au prix hors taxe (BOI-TVA-DECLA-30-20-20-10, § 330), sans rien dire de l'arrondi : y voir le prix hors taxe avant son arrondi au centime (1,98 € ÷ 1,085 = 1,8249 €) est une lecture de Claude.
- Chaque ligne garde le prix unitaire exact, à six décimales (0,183333 €) : c'est le prix hors taxe qui sert à calculer la base, celui que la facture doit dire (BOI-TVA-DECLA-30-20-20-10, § 210 et 220). Les montants des lignes se tirent du HT par cumul, de sorte que leur somme est le HT.
- La facture elle-même, que porte la plateforme agréée (le « flux 2 »), part dans le profil français étendu, que toute plateforme agréée doit savoir traiter. Ce profil n'applique pas la règle stricte de la TVA et admet un centime d'écart par ligne.
- La facture se dit déjà payée : rien à payer, rien à rendre. Les comptes de la société tombent juste au centime.

**Le risque.**

- Les données de chaque facture partent aussi vers le portail public de l'administration (le « flux 1 »). Pour ce flux, ses tableaux publiés se contredisent sur la TVA. L'un coche à la fois la règle stricte et la tolérance d'un centime. L'autre coche la règle stricte partout, et la tolérance seulement dans le flux 1 complet, pas dans le flux 1 de base, qui sert au démarrage.
- Pour les lignes, rien ne dit ce que contrôlent le portail public, SUPER PDP et la plateforme qui reçoit les factures de la société (SUPER PDP, ou une autre si la société l'a quittée), ni si la société peut refuser la facture pour cet écart.
- Avant d'écrire le code, Claude vérifie ce que chacun accepte. S'ils refusent un écart, c'est votre réponse à cette question qui dit ce que fait PILIQI.

**Options.**

- **a) (recommandée)** Une seule facture par mois. La TVA est celle que contient la somme retenue, et le HT est cette somme moins cette TVA. Quand un HT juste existe, c'est toujours celui-là ; sinon, l'écart d'un centime suit la tolérance du profil étendu. Chaque ligne a le prix unitaire exact, et son montant se tire du HT par cumul. Si le portail public, SUPER PDP ou la plateforme de la société refuse l'un de ces écarts, Claude ne choisit pas seul : il revient vers vous avant d'écrire le code, sans jamais rembourser ni écrire de montant de l'arrondi.
- **b)** Comme a, mais vous acceptez dès maintenant qu'en cas de refus de la TVA du total, ces mois-là, PILIQI fasse deux factures au lieu d'une, chacune avec un total qui tombe juste. Cela s'écarte de « une facture par mois », que vous avez décidé, et ne règle que la TVA du total : pour les lignes, elle suit a ou d. Exemple : les 9 paiements deviennent 4 paiements (0,88 € = 0,81 € HT + 0,07 €) et 5 paiements (1,10 € = 1,01 € HT + 0,09 €). Avec 0,22 €, ce partage est toujours possible, aux taux d'aujourd'hui comme à 21 %, 9 % ou 10 %. Avec certains forfaits propres, il ne l'est pas :
  - à 20 %, un prix multiple impair de 0,03 € (0,03, 0,09, 0,15, 0,21 €…) avec un nombre impair de paiements dans le mois ; par exemple, 0,15 € n'a aucun HT exact : 0,12 € HT donne 0,02 € de TVA (0,14 €), 0,13 € HT donne 0,03 € (0,16 €) ;
  - à 8,5 %, par exemple 0,06 € ou 0,32 € avec un seul paiement, qui ne tombe pas juste et ne se partage pas (0,19 €, 0,45 € et 0,57 € ont aussi de tels mois) ;
  - un prix pair ne suffit donc pas. Avec cette option, le prix d'un forfait propre se vérifie quand on le fixe, au taux de chaque territoire, et se refuse si un total du mois ne pouvait ni tomber juste ni se partager en deux ; 0 € et 0,22 € passent toujours ; à chaque changement légal du taux, chaque forfait propre se vérifie de nouveau (à 21 %, par exemple, 0,14 €, 0,20 € et 0,26 € ne passeraient plus).
- **c)** Facturer un centime de plus et écrire −0,01 € dans le « montant de l'arrondi ». Écartée, pour trois raisons :
  - une facture déjà payée doit dire payé exactement son total : avec 1,99 € de total, elle dirait payé un centime que la société n'a pas payé ; avec 1,98 € payé, le total et le payé ne seraient plus égaux, ce que la norme refuse pour une facture déjà payée ;
  - un centime resterait dans les comptes de la société ;
  - environ une fois sur deux, elle écrirait un centime de TVA de plus que celle que contient le prix (20 paiements, 4,40 € : 0,35 € au lieu de 0,34 €), et l'éditeur devrait reverser cette TVA écrite.
- **d)** Comme a, mais vous acceptez dès maintenant qu'en cas de refus des lignes, chaque ligne prenne pour prix unitaire son propre montant : « 1 × 0,19 € = 0,19 € » et « 1 × 0,18 € = 0,18 € ». Une ligne par paiement reste.
  - Vérifié par le calcul (`calculs.txt`), pour des prix de 0,01 € à 0,99 € et de 1 à 300 paiements, à six taux : chaque ligne tombe juste au centime, la somme des lignes reste le HT, aucun prix n'est négatif. Un mois à un seul prix a au plus deux prix unitaires (à 20 %, 0,18 € et 0,19 €), chacun à moins d'un centime du prix exact. À un prix d'un ou deux centimes, possible seulement par un forfait propre, une ligne peut valoir 0,00 €, son prix unitaire aussi, comme avec l'option a.
  - Reste à vérifier : la facture dirait deux prix unitaires HT pour le même service, alors que la loi demande « le prix unitaire hors taxe » et que le BOFiP le définit comme celui qui sert à calculer la base (BOI-TVA-DECLA-30-20-20-10, § 210 et 220). Claude le vérifierait avec le reste, avant le code. Le motif « Prix unitaires incorrects » ne permet pas, lui, de rejeter ou de refuser la facture.

(Textes : BOI-TVA-BASE-10-20-20, § 30, prix convenu TTC ; BOI-TVA-DECLA-30-20-20-10, § 210 et 220, prix unitaire hors taxe, et § 330, taux légal appliqué au prix hors taxe ; CGI, annexe II, art. 242 nonies A, I, 8° et 11° ; CGI, art. 283, 3, TVA mentionnée due ; norme EN 16931, règles BR-CO-10 et BR-CO-17 ; norme XP Z12-012, annexe A, règle BR-FREXT-S-09 du profil EXTENDED-CTC-FR, règle BR-FR-CO-09 de la facture déjà payée, colonnes du flux 1 de base et complet, règle R120 de Peppol dans sa seule colonne CIUS et tableau des motifs de statuts ; spécifications externes de la facturation électronique v3.3, annexe 7 V2.0, règle EXTCTCFR-BR-S-9, colonne du flux 1 et motifs CALCUL_ERR et PU_ERR ; norme XP Z12-014, § 2.4 (rejet en réception), § 2.5 (refus par l'acheteur) et cas n° 2 ; règle PEPPOL-EN16931-R120, Peppol BIS Billing 3.0, schematron 3.1.0. La règle BR-CO-16, montant à payer = total TTC − montant payé + montant de l'arrondi : l'annexe 7 et l'annexe A ne la cochent ni pour le profil étendu ni pour le flux 1, mais le contrôle publié par la FNFE pour le profil étendu la garde, bloquante. L'option a la respecte de toute façon : montant à payer = TTC − payé = 0.)

### QW30-7 bis · Une commission que l'éditeur rembourse lui-même chez Stripe

**Le fait.** PILIQI ne rembourse jamais une commission. L'éditeur, lui, peut en rendre à la main, depuis le tableau de bord de Stripe, par exemple par geste commercial. Stripe rend chaque commission à part : un remboursement par commission. Exemple : l'éditeur rend à une société les 100 commissions d'un mois en métropole, soit 22,00 €, c'est-à-dire 100 remboursements chez Stripe. Stripe verse ces 22,00 € sur le compte de la société. Mais la facture du mois dit toujours 22,00 € retenus et payés (18,33 € HT + 3,67 € de TVA). Sans rien de plus, la société a 22,00 € de charge et 22,00 € reçus sans aucune pièce.

**Ce que fait Claude en attendant (option a).**

- PILIQI voit le remboursement, chaque nuit ou par l'avis de Stripe, le note une seule fois, avec son montant et sa date lus chez Stripe, et le met une seule fois dans la file « À traiter » de l'éditeur.
- Deux opérateurs font alors un avoir de PILIQI, qui peut porter plusieurs remboursements de la même facture : ici, un avoir de 22,00 € TTC pour les 100 remboursements. L'avoir cite la facture, dit qu'il est déjà remboursé par Stripe, et ne laisse ni crédit ni reste.
- Sa TVA se tire du total remboursé sur la facture, comme celle de la facture. Les avoirs d'une facture remboursée en entier rendent donc exactement son HT et sa TVA : 18,33 € + 3,67 €. Additionner la TVA de chaque remboursement ferait 100 × 0,04 € = 4,00 €, plus que les 3,67 € de la facture.
- Un remboursement ne figure jamais sur deux avoirs. Fermer son entrée de « À traiter » (« Marquer traitée ») ne fait pas l'avoir et ne l'empêche pas : tant qu'il n'a pas d'avoir, le remboursement reste à constater.
- La société reçoit l'avoir comme toute pièce de PILIQI, et ses comptes tombent juste.
- Si le remboursement a lieu avant la facture du mois, l'avoir attend que la facture soit émise.

**La TVA de chaque avoir et la règle stricte.** La TVA tirée du total remboursé est exacte sur l'ensemble, mais un avoir pris seul peut s'écarter d'un centime de la règle stricte (TVA = HT × taux, arrondi au centime). Exemple, une facture de 2 commissions à 20 % : 0,44 € = 0,37 € HT + 0,07 €. Les deux commissions sont rendues une à une :

- premier avoir : 0,22 € = 0,18 € HT + 0,04 € (0,18 € × 20 % = 0,036 €, soit 0,04 € : juste) ;
- second avoir : 0,22 € = 0,19 € HT + 0,03 € (0,19 € × 20 % = 0,038 €, soit 0,04 € : un centime d'écart).

Les deux avoirs rendent exactement la facture : 0,37 € + 0,07 €. Deux avoirs « stricts » de 0,18 € + 0,04 € chacun rendraient 0,08 € de TVA pour 0,07 € facturés : la règle stricte avoir par avoir et un total exact ne peuvent pas aller ensemble. Environ un avoir d'une commission sur trois à 20 % (28 % à 8,5 %) s'écarte ainsi d'un centime, toujours dans la tolérance d'un centime par ligne du profil étendu. Les lignes d'un avoir s'écartent aussi de quantité × prix unitaire, d'au plus 2 centimes. Comme pour la facture, Claude vérifie avant le code que le portail public, SUPER PDP et la plateforme de la société acceptent ces avoirs ; s'ils en refusent, c'est l'option d ci-dessous qui s'applique, si vous l'acceptez.

**Les comptes de la société et sa clôture.** La commission rendue arrive sur le compte de la société dans un versement de Stripe. Dans sa comptabilité, elle attend son avoir au compte d'attente (`4711`). Or la clôture de l'exercice est refusée tant que ce compte n'est pas soldé. Avec l'option a, la société ne peut donc pas clôturer avant que les deux opérateurs aient fait l'avoir. Avec l'option b, l'avoir arriverait dans la nuit. Avec l'option c, aucun avoir ne viendrait solder ce compte : la personne qui tient la comptabilité devrait classer la somme à la main.

**Options.**

- **a) (recommandée)** Un avoir de PILIQI, fait par deux opérateurs à partir des remboursements de la société qui n'ont pas encore d'avoir, pour un ou plusieurs remboursements d'une même facture, sa TVA tirée du total remboursé sur cette facture, déjà remboursé, sans crédit. Jusqu'à cet avoir, la somme rendue reste au compte d'attente de la société et retient sa clôture.
- **b)** Un avoir fait tout seul, chaque nuit, sans opérateur, avec le même calcul. C'est plus rapide, et la clôture de la société n'attend personne, mais un remboursement fait par erreur chez Stripe donnerait un avoir sans que personne ne l'ait vu.
- **c)** Pas d'avoir : PILIQI note seulement le remboursement dans « À traiter ». La société garde une facture de 22,00 € et un versement de 22,00 € sans pièce, que son expert-comptable doit régler seul : la somme reste au compte d'attente jusqu'à ce qu'il la classe à la main, et la clôture attend ce classement. Et la TVA écrite sur la facture reste due par l'éditeur tant qu'aucun avoir ne la corrige.
- **d) (recommandée en cas de refus, avec a ou b)** Si le contrôle d'avant le code montre qu'un avoir tiré du cumul est refusé :
  - ses lignes prennent pour prix unitaire leur propre montant, comme l'option d de QW30-6 bis (quantité × prix unitaire = montant, exactement) ;
  - pour sa TVA, aucun calcul ne tient à la fois la règle stricte avoir par avoir et un total exact (l'exemple plus haut) : un avoir dont la TVA serait refusée n'est pas émis, et ce remboursement suit l'option c, classé à la main, la TVA de la facture restant due par l'éditeur ;
  - des avoirs « stricts » sont écartés : ils feraient rendre plus de TVA que la facture n'en porte (0,08 € pour 0,07 €), l'éditeur réduisant alors sa TVA collectée d'un centime de trop.

(Textes : CIBS, art. L. 213-70, réduction de prix ; CGI, art. 283, 3 et directive 2006/112/CE, art. 90 et 203, TVA mentionnée due jusqu'à l'avoir ; CGI, annexe II, art. 242 nonies A ; norme EN 16931, règle BR-CO-17 ; norme XP Z12-012, annexe A, règle BR-FREXT-S-09 du profil EXTENDED-CTC-FR ; norme XP Z12-014, cas n° 2, document déjà payé ; règle « Compte d'attente » de `comptabilite-cloture-banque-et-tresorerie.md`.)
