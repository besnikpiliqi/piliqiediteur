# W30 · lot 1 · questions à l'éditeur

Quatre questions restent ouvertes pour le lot 1 : P1 à P8 et les options a de Claude (Q1 à Q13, K8, C1 à C23, PO6 à PO15) sont déjà tranchés. Chaque question a son option a, recommandée, que les propositions appliquent en attendant la réponse, marquée « (décision de Claude, option recommandée) ».

### QW30-1 · Les centimes retenus en trop par Stripe dans les départements d'outre-mer

**Le fait.** Stripe retient la commission au moment de chaque paiement, en centimes entiers. À 8,5 % (Guadeloupe, Martinique, La Réunion), 0,20 € HT font 0,217 € TTC : Stripe retient 0,22 € par paiement (P2). La facture du mois, elle, doit calculer la TVA une fois par taux, sur le total hors taxe : pour 100 paiements, 20,00 € HT + 1,70 € de TVA = 21,70 €, alors que Stripe a retenu 22,00 €. Il reste 0,30 € à la société.

**Ce que dit la loi.** La facture donne, « par taux d'imposition, le total hors taxe et la taxe correspondante » (CGI, annexe II, art. 242 nonies A, I, 11° ; BOI-TVA-DECLA-30-20-20-10, § 300 à 330). Ce texte seul n'interdit pas d'arrondir la TVA ligne par ligne. C'est la facture électronique qui l'interdit : sa règle BR-CO-17 (norme EN 16931, reprise dans l'annexe 7 « Règles de gestion » V2.0 du paquet v3.3 des spécifications externes publié sur impots.gouv.fr, flux des factures) veut que la TVA de chaque taux soit égale à la base de ce taux multipliée par le taux, arrondie au centime. Calculer la TVA ligne par ligne (0,02 € × 100 = 2,00 €) donnerait une facture refusée, et une TVA facturée en trop serait due à l'État (CGI, art. 283, 3, relu avec le code des impositions sur les biens et services au lot qui le code). La tolérance d'un centime de la même annexe (G1.53) ne vaut que pour l'e-reporting, pas pour une facture.

**Options.**

- **a) (recommandée)** Garder 0,24 / 0,22 / 0,20 € retenus à chaque paiement, toujours arrondis au centime supérieur, au prix HT et au taux du jour où la page de paiement s'ouvre, figés sur le passage. La facture du mois porte chaque ligne à ce prix HT et au taux du jour du paiement, et calcule la TVA par taux sur le total. Après son émission, PILIQI rend la différence à la société par un remboursement partiel de ses commissions chez Stripe : 0,30 € dans l'exemple, réparti sur deux commissions, car chacune ne se rembourse que jusqu'à son propre montant. La facture dit ce qui a été retenu, le trop retenu à rendre et qu'elle est payée ; elle ne dit jamais « rendu », le remboursement se faisant après elle. Avant chaque essai, PILIQI relit chez Stripe ce qui est déjà rendu et ne rembourse que le reste, sous une clé d'idempotence neuve à chaque essai : Stripe rejoue sous une même clé sa première réponse et l'oublie au bout d'au moins vingt-quatre heures, de sorte qu'une même clé reprise plus tard rembourserait deux fois. Si le remboursement échoue, PILIQI réessaie chaque nuit tant que le compte Stripe de la société reste connecté. Au bout de trente jours d'échec, ou dès que la société a déconnecté son compte Stripe, l'éditeur le voit dans « À traiter » et rend le reste par un virement fait hors de PILIQI, sur les coordonnées que le propriétaire lui donne hors de PILIQI : PILIQI ne garde jamais de coordonnées bancaires. Deux opérateurs notent ce virement (montant, date, référence). D'ici là, la page « Abonnement » du propriétaire dit : « [x] € de commissions retenues en trop vous seront rendus par l'éditeur. » Arrondir au centime supérieur sert aussi au forfait propre d'une société (P7). Par exemple, à 0,15 € HT et 8,5 %, l'arrondi au plus près retiendrait 0,16 €, moins que les 0,16275 € dus.
- **b)** Une facture par paiement : 0,20 + 0,02 = 0,22 €, juste à chaque fois, sans rien à rendre. Cela contredit P5 (une facture par mois) et ferait des centaines de factures électroniques par mois pour une société qui encaisse beaucoup en ligne.
- **c)** Garder le trop retenu en crédit sur la facture suivante. Ce crédit ne se solde jamais, car chaque mois en refait un, et un cabinet n'a pas d'autre facture où l'imputer.
- **d)** Retenir tantôt 0,22 €, tantôt 0,21 €, pour que le total du mois tombe juste. Cela ne marche pas : le montant se fixe à l'ouverture de la page de paiement, avant de savoir quelles pages seront payées, et une page abandonnée ou deux paiements en même temps faussent le compte.

Métropole, Corse et territoires sans TVA : 0,24 € et 0,20 € tombent juste et rien n'est à rendre.

### QW30-2 · Les pièces jointes que la société met dans les échanges avec son cabinet

**Le fait.** Une société peut joindre des fichiers à un message, à une réponse, à une demande ou à une question du dossier de son cabinet. Ces pièces jointes se rangent dans les tables du cabinet. Les règles ne les comptaient pas dans la place de la société, mais dans celle du cabinet, qui n'a plus de limite. Place pleine, la société pourrait donc continuer à déposer sans limite par ces échanges, alors que ses propres dépôts se refusent quand sa place est pleine. Aucune règle ni décision ne tranche ce cas : la décision sur les dépôts du cabinet ne vise que ce que le cabinet dépose.

**Options.**

- **a) (recommandée)** La pièce jointe d'un compte de la société dans un échange du dossier de son cabinet compte dans la place de la société et se refuse place pleine, comme tout dépôt de la société, même rangée chez le cabinet. Sa taille s'ajoute à la place de la société, dans son contexte, par la même fonction que tout envoi, et la société garde chez elle la ligne d'envoi du fichier, qui seule le compte : la place se recompte chaque nuit sans rien lire chez le cabinet, et rien ne change à la fin du lien. Le cabinet ne la compte jamais.
- **b)** La laisser sans limite : la société peut joindre des fichiers à ses échanges avec son cabinet même place pleine. C'est plus simple, mais ces échanges deviennent un moyen de passer outre la place comprise, et la place de la société ne dit plus tout ce qu'elle dépose.

### QW30-3 · Une hausse légale du taux de TVA entre l'ouverture d'une page de paiement et son paiement

**Le fait.** La somme que Stripe retient se fixe quand la page de paiement s'ouvre, au prix HT et au taux de ce jour. Les pages encore ouvertes expirent à la date d'effet d'un nouveau taux, mais un paiement commencé juste avant peut se terminer après. La ligne se facture au taux du jour du paiement, que la loi impose. Si ce taux a monté, le TTC peut dépasser ce que Stripe a retenu : de 20 % à 21 %, par exemple, 100 paiements à 0,20 € HT retenus 0,24 € font 24,00 € retenus pour 20,00 + 4,20 = 24,20 € facturés. La facture se dit pourtant payée ; la TVA qu'elle mentionne est due du seul fait de sa mention (CGI, art. 283, 3), et, chez la société, le compte `4711` ne se solde plus.

**Options.**

- **a) (recommandée)** L'éditeur accorde une remise : la facture porte, au niveau de la facture et sur ce taux, la plus petite remise HT en centimes qui ramène son TTC au total retenu ou en dessous ; la TVA de ce taux se calcule sur sa base remisée, comme le veut la facture électronique (BR-CO-17), et ce qui reste se rend comme tout trop retenu. Dans l'exemple : remise de 0,17 € HT, base de 19,83 €, TVA de 4,16 €, TTC de 23,99 €, et 0,01 € rendu. L'éditeur perd au plus quelques centimes, dans un cas très rare.
- **b)** Réclamer le manque à la société par une facture complémentaire à payer. Un cabinet n'a aucun moyen de paiement et une société peut ne pas en avoir pour ces centimes : il faudrait une relance, et la facture du mois ne serait plus « déjà payée ».
- **c)** Facturer la ligne au taux du jour où la page s'est ouverte. C'est contraire à la loi : le taux est celui du jour de l'exigibilité, ici le jour du paiement.

### QW30-4 · Un cabinet qui remplit la place de son client

**Le fait.** Ce que le cabinet lié ou l'expert-comptable déclaré dépose chez un client compte dans la place de ce client et ne se refuse jamais. Un cabinet qui dépose beaucoup peut donc remplir la place d'un client, dont les propres dépôts se refusent ensuite. Chaque envoi reste limité à 10 Mo par fichier et à dix fichiers ; aucune règle ne limite le nombre d'envois.

**Options.**

- **a) (recommandée)** Ne rien ajouter : les limites de chaque envoi (10 Mo par fichier, dix fichiers par envoi) valent pour le comptable comme pour la société, sans autre limite ; l'alerte de la place pleine née d'un envoi du comptable dit au client que ses propres dépôts seront refusés et que ceux de son comptable continuent, avec « Ajouter « Stockage » ». L'éditeur ne lit rien de la place d'une société hors de ses statistiques.
- **b)** Prévenir aussi l'éditeur, dans « À traiter », quand un envoi du comptable remplit la place d'un client. C'est une lecture nouvelle de l'activité d'une société par l'éditeur, hors d'une ouverture, à écrire dans `administration-de-l-editeur.md` et `isolation-et-lectures.md`.
- **c)** Fixer un plafond aux dépôts d'un cabinet chez un client, par mois ou au total. Cela contredit la règle qui ne refuse jamais ses dépôts, et le chiffre ne peut venir que de l'éditeur.
