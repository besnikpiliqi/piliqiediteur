# W30 · lot 1 bis · questions à l'éditeur

L'éditeur a tranché : la commission de PILIQI est de 0,22 € TTC par paiement réussi par un lien, partout, TVA comprise, et rien n'est jamais rendu. Deux questions restent. Chacune a son option a, recommandée, que la proposition applique en attendant la réponse, marquée « (décision de Claude, option recommandée, QW30-n bis) ». Les numéros portent « bis » pour ne pas croiser ceux du lot 2 (QW30-6 à QW30-13).

Deux questions n'ont plus lieu d'être et ne sont pas reposées. L'éditeur a décidé que rien n'est jamais rendu. Claude en tire deux choses (décision de Claude, option recommandée) : le prix d'un forfait propre est lui aussi une somme TTC, et une hausse ou une baisse du taux de TVA se calcule de la même façon, sans rien rendre ni réclamer.

### QW30-6 bis · Le centime qui ne tombe pas juste sur la facture du mois

**Le fait.** Stripe retient 0,22 € à chaque paiement. Chaque mois, PILIQI fait une facture de ce que Stripe a retenu et en tire le HT et la TVA.

- En métropole et en Corse (20 %), tout tombe toujours juste. Exemple : 100 paiements, 22,00 € retenus = 18,33 € HT + 3,67 € de TVA, et 18,33 € × 20 % = 3,67 €.
- En Guyane et à Mayotte (sans TVA), tout tombe toujours juste aussi.
- En Guadeloupe, en Martinique et à La Réunion (8,5 %), environ un mois sur treize (7,8 % des totaux), aucun HT ne tombe juste. Exemple : 9 paiements, 1,98 € retenus. Avec 1,82 € HT, la TVA calculée sur le HT fait 0,15 € (total 1,97 €). Avec 1,83 € HT, elle fait 0,16 € (total 1,99 €). Aucun HT ne donne 1,98 €.

La règle générale de la facture électronique européenne calcule la TVA sur le HT. Elle manque donc ce 1,98 € d'un centime.

**Ce que fait Claude en attendant (option a).** La facture dit 1,82 € HT + 0,16 € de TVA = 1,98 €.

- 0,16 € est la TVA que contient vraiment le 1,98 € payé (1,98 € × 8,5 ÷ 108,5 = 0,155 €, arrondi à 0,16 €).
- Le profil français étendu de la facture électronique, que toute plateforme agréée doit savoir traiter, admet ce centime d'écart.
- La facture se dit déjà payée : rien à payer, rien à rendre. Les comptes de la société tombent juste au centime.
- Avant d'écrire le code, Claude vérifie que le portail public et SUPER PDP l'acceptent.

**Options.**

- **a) (recommandée)** Une seule facture par mois. La TVA est celle que contient la somme retenue, et le HT est cette somme moins cette TVA. Quand un HT juste existe, c'est toujours celui-là. Sinon, l'écart d'un centime est admis par le profil étendu.
- **b)** Si une plateforme refuse cet écart : ce mois-là, deux factures au lieu d'une, chacune avec un total qui tombe juste. Exemple : les 9 paiements deviennent 4 paiements (0,88 € = 0,81 € HT + 0,07 €) et 5 paiements (1,10 € = 1,01 € HT + 0,09 €). Avec 0,22 €, ce partage est toujours possible. Il ne l'est pas avec un forfait propre d'un nombre impair de centimes à 20 %, par exemple 0,15 € (0,12 € HT + 0,03 €) avec un nombre impair de paiements dans le mois. Il faudrait alors ne donner que des forfaits propres d'un nombre pair de centimes.
- **c)** Facturer un centime de plus et écrire −0,01 € dans le « montant de l'arrondi ». Écartée, pour trois raisons :
  - une facture déjà payée ne peut pas porter de montant de l'arrondi ;
  - la facture dirait 1,99 € quand la société a payé 1,98 €, et un centime resterait dans ses comptes ;
  - une fois sur deux, elle écrirait un centime de TVA de plus que celle que contient le prix (20 paiements, 4,40 € : 0,35 € au lieu de 0,34 €), et l'éditeur devrait reverser cette TVA écrite.

(Textes : BOI-TVA-BASE-10-20-20, § 30, prix convenu TTC ; CGI, annexe II, art. 242 nonies A, I, 8° et 11° ; CGI, art. 283, 3, TVA mentionnée due ; norme EN 16931, règles BR-CO-10, BR-CO-16 et BR-CO-17 ; spécifications externes de la facturation électronique v3.3, annexe 7, règles BR-FR-CO-09 et EXTCTCFR-BR-S-9 du profil EXTENDED-CTC-FR ; norme XP Z12-014, cas n° 2.)

### QW30-7 bis · Une commission que l'éditeur rembourse lui-même chez Stripe

**Le fait.** PILIQI ne rembourse jamais une commission. L'éditeur, lui, peut en rendre à la main, depuis le tableau de bord de Stripe, par exemple par geste commercial. Stripe rend chaque commission à part : un remboursement par commission. Exemple : l'éditeur rend à une société les 100 commissions d'un mois en métropole, soit 22,00 €, c'est-à-dire 100 remboursements chez Stripe. Stripe verse ces 22,00 € sur le compte de la société. Mais la facture du mois dit toujours 22,00 € retenus et payés (18,33 € HT + 3,67 € de TVA). Sans rien de plus, la société a 22,00 € de charge et 22,00 € reçus sans aucune pièce.

**Ce que fait Claude en attendant (option a).**

- PILIQI voit le remboursement, chaque nuit ou par l'avis de Stripe, et le met une seule fois dans la file « À traiter » de l'éditeur.
- Deux opérateurs font alors un avoir de PILIQI, qui peut porter plusieurs remboursements de la même facture : ici, un avoir de 22,00 € TTC pour les 100 remboursements. L'avoir cite la facture, dit qu'il est déjà remboursé par Stripe, et ne laisse ni crédit ni reste.
- Sa TVA se tire du total remboursé sur la facture, comme celle de la facture. Les avoirs d'une facture remboursée en entier rendent donc exactement son HT et sa TVA : 18,33 € + 3,67 €. Additionner la TVA de chaque remboursement ferait 100 × 0,04 € = 4,00 €, plus que les 3,67 € de la facture.
- Un remboursement ne figure jamais sur deux avoirs.
- La société reçoit l'avoir comme toute pièce de PILIQI, et ses comptes tombent juste.
- Si le remboursement a lieu avant la facture du mois, l'avoir attend que la facture soit émise.

**Options.**

- **a) (recommandée)** Un avoir de PILIQI, fait par deux opérateurs à partir des entrées de « À traiter », pour un ou plusieurs remboursements d'une même facture, sa TVA tirée du total remboursé sur cette facture, déjà remboursé, sans crédit.
- **b)** Un avoir fait tout seul, chaque nuit, sans opérateur, avec le même calcul. C'est plus rapide, mais un remboursement fait par erreur chez Stripe donnerait un avoir sans que personne ne l'ait vu.
- **c)** Pas d'avoir : PILIQI note seulement le remboursement dans « À traiter ». La société garde une facture de 22,00 € et un versement de 22,00 € sans pièce, que son expert-comptable doit régler seul. Et la TVA écrite sur la facture reste due par l'éditeur tant qu'aucun avoir ne la corrige.

(Textes : CIBS, art. L. 213-70, réduction de prix ; CGI, art. 283, 3 et directive 2006/112/CE, art. 90 et 203, TVA mentionnée due jusqu'à l'avoir ; CGI, annexe II, art. 242 nonies A ; norme XP Z12-014, cas n° 2, document déjà payé.)
