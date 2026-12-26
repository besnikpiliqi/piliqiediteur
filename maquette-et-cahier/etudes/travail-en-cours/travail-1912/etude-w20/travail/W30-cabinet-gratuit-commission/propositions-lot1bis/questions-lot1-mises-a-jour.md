# W30 · lot 1 · questions QW30-1, QW30-3 et QW30-5 mises à jour par le lot 1 bis

Ce fichier donne le texte qui remplace, dans `propositions-lot1/questions-lot1.md`, les sections QW30-1, QW30-3 et QW30-5. Claude l'y recopiera plus tard ; le lot 1 bis n'écrit rien dans le dossier du lot 1. Chaque section garde son titre et son numéro. QW30-2 et QW30-4 ne changent pas.

Après le lot 1 bis, aucune règle ne cite plus QW30-1, QW30-3 ou QW30-5 : leurs marques s'enlèvent de chaque ligne qui les portait (`proposition.json` du lot 1 bis). Les questions nouvelles nées de la décision sont QW30-6 bis et QW30-7 bis (`questions-lot1bis.md`).

### QW30-1 · Les centimes retenus en trop par Stripe dans les départements d'outre-mer

**Tranchée par l'éditeur.** La commission de PILIQI vaut 0,22 € TTC par paiement réussi par un lien, la même somme partout, dans tous les territoires (métropole, Corse, Guadeloupe, Martinique, La Réunion, Guyane, Mayotte, Saint-Martin, Saint-Barthélemy et Saint-Pierre-et-Miquelon), cabinet compris. La TVA est comprise dans ces 0,22 €, et rien n'est jamais rendu.

**Ce qui en découle (décision de Claude, option recommandée).**

- Stripe retient 0,22 € à chaque paiement, sans calcul de TVA ni arrondi.
- La facture du mois part de ce que Stripe a retenu, taux par taux. Le HT est le plus haut qui ne fait pas dépasser cette somme avec sa TVA, et la TVA est le reste. Exemples :
  - 100 paiements en métropole : 22,00 € = 18,33 € HT + 3,67 € de TVA ;
  - 100 paiements à La Réunion : 22,00 € = 20,28 € HT + 1,72 € ;
  - 100 paiements là où il n'y a pas de TVA (Guyane, Mayotte, Saint-Martin, Saint-Barthélemy, Saint-Pierre-et-Miquelon) : 22,00 €, sans TVA.
- Le trop retenu disparaît, et avec lui tout ce qui servait à le rendre :
  - les remboursements partiels de PILIQI chez Stripe et leurs tentatives ;
  - les trente jours et le virement noté par deux opérateurs ;
  - les clés d'idempotence et les métadonnées ;
  - les tables `trop_retenus_commissions` et `trop_retenus_mouvements` ;
  - la phrase « vous seront rendus » ;
  - les entrées du trop retenu dans « À traiter ».

L'option a (rendre la différence après chaque facture) et les options b à d n'ont plus d'objet. Les centimes qui ne tombent pas juste sont la question QW30-6 bis : la TVA du total à 8,5 % pour environ 8 % des totaux, avec le sens de ce centime (option a, le centime toujours à la charge de l'éditeur, ou option e, la TVA que contient la somme, arrondie au plus près), et le montant de chaque ligne face à quantité × prix unitaire, partout, même à 20 %.

### QW30-2 · Les pièces jointes que la société met dans les échanges avec son cabinet

Sans changement.

### QW30-3 · Une hausse légale du taux de TVA entre l'ouverture d'une page de paiement et son paiement

**Sans objet.** Le prix est maintenant une somme TTC, et c'est elle que Stripe retient. Un nouveau taux ne change ni cette somme ni aucune page de paiement ouverte : les pages n'expirent plus qu'à un nouveau prix. Chaque ligne se facture au taux du jour du paiement, que la loi impose, et son HT et sa TVA se tirent de la somme retenue. Exemple d'un mois coupé en deux par une hausse : 50 paiements à 20 % (9,17 € HT + 1,83 € = 11,00 €) et 50 à 21 % (9,09 € HT + 1,91 € = 11,00 €), soit une facture de 22,00 €, égale à ce qui a été retenu. La facture n'a jamais de remise. Rien n'est jamais rendu (décision de l'éditeur), ni réclamé : une hausse du taux reste à la charge de l'éditeur, une baisse à son profit, ce que Claude tire de la décision (décision de Claude, option recommandée). Les options a à d n'ont plus d'objet.

### QW30-4 · Un cabinet qui remplit la place de son client

Sans changement.

### QW30-5 · Un remboursement de PILIQI que Stripe fait quand le trop retenu est déjà rendu

**Sans objet.** PILIQI ne rembourse plus jamais une commission : il n'y a plus de trop retenu, plus de tentative de remboursement, plus d'erreur de serveur à rattraper ni de virement à noter. Les options a à d n'ont plus d'objet.

Reste un seul cas voisin, que traite QW30-7 bis : une commission que l'éditeur rembourse lui-même, à la main, depuis le tableau de bord de Stripe. PILIQI la voit, chaque nuit ou par l'avis de Stripe, la note une seule fois, avec son montant lu chez Stripe, et la met une seule fois dans « À traiter ». Elle ne change ni la commission ni la facture. L'option a de QW30-7 bis est un avoir de PILIQI fait par deux opérateurs, pour un ou plusieurs remboursements d'une même facture, sa TVA tirée du total remboursé sur cette facture, déjà remboursé, sans crédit.
