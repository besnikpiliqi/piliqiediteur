---
paths:
  - "app/Domain/Facturation/**"
  - "tests/Feature/Facturation/**"
  - "**/*{Tva,Declaration,Exigibilite,Encaissement,Repartition,Regime,Franchise,Detaxe}*"
  - "**/*{Tva,Declaration,Exigibilite,Encaissement,Repartition,Regime,Franchise,Detaxe}*/**"
---
# TVA exigible et régimes de TVA

Décisions de l'éditeur : elles s'appliquent à tout le code ; une nouvelle décision de ce thème s'ajoute ici, courte et claire, sans la discussion qui l'a amenée. Le calcul de chaque vente est dans « Prix et TVA des ventes » ; les charges, le prorata, le report du crédit, le crédit de départ et la CA3 dans « Charges et TVA ».

## Décisions de l'éditeur

- TVA d'une période
  - `TvaDeLaPeriode` est la seule fonction qui donne la TVA d'une période à tous les écrans : l'estimation tant que la période n'est pas déclarée, puis le montant de sa CA3 déposée, un écart entre les deux s'affichant. Une période est déclarée quand sa CA3 est déposée (accusé de réception de la DGFiP), ou notée par la société (voir « Charges et TVA »).
  - Elle additionne en centimes, dans le code, les montants enregistrés, chacun dans le mois de son établissement :
    - une livraison de biens au mois de sa date de livraison (celle du document quand il n'en porte pas d'autre, voir « Documents de vente ») ;
    - un acompte au mois de son encaissement, la vente ne comptant alors que la TVA qui reste, et la régularisation de ses acomptes au mois de la facture finale (voir « Prix et TVA des ventes », « Acomptes ») ; la minoration d'un avoir d'acompte au mois où son crédit est utilisé, par la répartition du crédit resté au client ;
    - une prestation de services, restauration sur place comprise, au mois de chacun de ses encaissements, retenue de garantie comprise, par la répartition ci-dessous, ou, sous l'option pour les débits, au mois de sa facture ;
    - chaque régularisation de détaxe au mois où le visa est noté (voir « Territoires et ventes hors de France ») ;
    - chaque achat au mois de la date de sa facture, la TVA autoliquidée d'une acquisition intracommunautaire au mois où elle devient exigible et celle d'une importation au mois de sa déclaration en douane (voir « Achats et stock », « Achats hors de France ») ; chaque charge dans son mois de TVA ; chaque régularisation du prorata sur sa déclaration.
  - Un encaissement compte au mois de sa date de réception, pas de sa saisie (voir « Paiements et avoirs, demandes répétées »).
  - Retard (décision de Claude, comme pour la correction d'une charge, voir « Charges et TVA ») : un montant dont le mois est dans une période déjà déclarée (livraison, encaissement, acompte, régularisation d'acomptes, minoration d'un avoir ou d'un crédit utilisé, achat, charge validée) compte sur la déclaration en cours, jamais dans la période déclarée, qui garde le montant de sa CA3 ; la CA3 en cours le reprend sur la ligne que sa notice donne aux régularisations, relue au lot qui la code.
    - Un message, sur la page TVA, pour qui voit la TVA de la société, jamais dans un établissement, dit le retard et le mois d'origine, et, pour une TVA due, que des intérêts de retard peuvent être dus, ce qui regarde la société ; pour une TVA à déduire ou une minoration, qu'elle se reporte sur la déclaration en cours, son délai relu au lot qui le code.
    - Exemple : un virement de 1 200,00 € TTC pour un service à 20 %, reçu le 28/02 et saisi le 20/03, la CA3 de février déposée le 19/03 : février garde le montant de sa CA3, et les 200,00 € de TVA comptent sur la CA3 de mars, avec le message.
  - Pour les ventes d'un établissement de PILIQI, la CA3 reprend la répartition des encaissements, la même que celle de l'e-reporting ; le lettrage du cabinet ne sert qu'aux ventes faites hors de PILIQI.
  - Hors des territoires de la TVA (décision du 08/12/2026) : les territoires de la TVA sont la métropole, Corse comprise, la Guadeloupe, la Martinique et La Réunion ; un établissement de Guyane, de Mayotte, de Saint-Martin, de Saint-Barthélemy ou de Saint-Pierre-et-Miquelon n'a pas de déclaration de TVA ; ses ventes, sans TVA, et ses charges, saisies « sans TVA » (la TVA, la TGCA ou la taxe qu'écrit leur pièce entrant dans le montant de la charge, jamais dans une TVA déductible, sans autoliquidation), n'entrent ni dans `TvaDeLaPeriode`, ni dans la CA3 de la société, sur aucune ligne, ni dans le report du crédit, ni dans aucune carte de la TVA ; seuls y comptent les établissements de la société situés dans un territoire de la TVA et ses charges de « Toute la société ».
  - Réelle : TVA collectée des ventes nettes des avoirs (la TVA sur la marge telle qu'enregistrée, ou, en globalisation, celle du relevé de la marge globale de la période), de l'autoliquidation des achats de marchandises validés (acquisitions intracommunautaires, importations) et des charges validées, et des cadeaux déjà déduits, moins la TVA déductible des achats de marchandises et des charges validées, nette de leurs avoirs fournisseur, régularisations du prorata comprises.
  - Estimée : avec aussi les charges à valider.
  - Aucune TVA ne s'affiche en franchise en base, au remboursement forfaitaire agricole, en activité exonérée de TVA, ni pour une vue qui ne compte que des établissements hors des territoires de la TVA (ni carte, ni graphique, ni tableau, ni message, pas même zéro), ni avant le choix du régime.

- Répartition des encaissements : une seule, gardée à chaque événement, pour la TVA exigible, sa base HT, la CA3, la TGCA de Saint-Martin, les acomptes et l'e-reporting des paiements.
  - La TVA exigible d'un encaissement se calcule une fois, à son enregistrement, et se garde ; tout se compte en centimes, chaque arrondi au centime le plus proche (un demi-centime exact au centime supérieur).
  - Parts d'un document, dans cet ordre : chaque taux de services au régime général, par taux croissant ; les lignes sur la marge, par taux croissant ; chaque taux de biens au régime général, par taux croissant ; les lignes sans TVA ; les débours ; la taxe de séjour.
    - Pour chaque part k : P(k), son TTC, et V(k), sa TVA (pour une ligne sur la marge, la TVA de sa marge), avoirs du document déduits en entier, imputés ou laissés en crédit, et acomptes déduits ; T est la somme des P(k).
    - E est le cumul des paiements du document, contre-passations déduites, et des crédits d'avoirs d'autres documents qui l'ont réglé ; E' est le plus petit de E et de T.
  - Après chaque événement (paiement, contre-passation, avoir, utilisation d'un crédit) :
    - C(0) = 0 et C(k) = arrondi(E' × (P(1) + … + P(k)) ÷ T) ; la part encaissée cumulée de k est C(k) − C(k − 1) ;
    - la TVA cumulée de k est arrondi(V(k) × E' ÷ T), toujours depuis l'encaissé, jamais depuis la part déjà arrondie ;
    - la base HT cumulée de k est sa part cumulée moins sa TVA cumulée ; si T = 0, tout est nul.
  - Chaque événement garde, par part et par taux, la différence entre ce cumul et celui gardé à l'événement précédent ; rien ne se recalcule ensuite. Quand E' = T, le cumul égale P(k) et V(k) : aucun « reste » n'est à prendre. Une part d'un événement peut valoir − 0,01 € sur un paiement positif ; elle se garde telle quelle, sa transmission dans l'e-reporting se relisant dans les spécifications externes.
  - Seule la TVA des parts de services devient exigible ainsi ; celle des biens et des lignes sur la marge l'est à leur livraison ; à Saint-Martin, la TGCA de toutes les parts (voir « Territoires et ventes hors de France »). Les débours, la taxe de séjour et les lignes sans TVA reçoivent leur part, sans TVA.
  - Avoir sur un document de services : la TVA déjà exigible diminue quand la contrepartie est rendue au client (CIBS L. 214-6, deuxième alinéa) : pour la part de l'avoir imputée sur ce qui restait dû du document, le jour de son émission ; pour le crédit qui reste au client, le jour où il règle une autre vente, à proportion de ce qu'il en règle ; sous l'option pour les débits, le jour de l'émission de l'avoir (L. 214-9).
  - Crédit resté au client : R est la part de l'avoir qui n'a pas pu s'imputer sur ce qui restait dû de son document, à son émission, et R' ce qui en reste ; a(k) et w(k) sont le TTC et la TVA de chaque part de l'avoir, α son total.
    - Tant qu'il n'est pas utilisé, il garde sa répartition : sa part cumulée de k suit la même formule, avec R' et a(k) ; sa TVA cumulée de k est arrondi(w(k) × R' ÷ α).
    - La part exigible cumulée d'un document est celle de ses encaissements plus celle de ses crédits non utilisés.
    - À une contre-passation, le crédit disponible du client se réimpute sur le document (voir « Paiements et avoirs, demandes répétées ») : R' diminue de ce qui se réimpute, et les cumuls se recalculent à cet événement.
  - Exemples, en euros :
    - main-d'œuvre de 120,00 € TTC à 20 % (TVA 20,00 €) et débours de 29,76 € ; 100,00 € reçus : TVA exigible 20,00 × 100,00 ÷ 149,76 = 13,3547, soit 13,35 € ; part de la main-d'œuvre 80,13 €, base 66,78 €, débours 19,87 € ;
    - réparation de 60,00 € (TVA 10,00 €) et article de 40,00 €, 30,00 € reçus : réparation 18,00 €, TVA 3,00 € ; l'article rendu, son avoir imputé : T = 60, réparation 30,00 €, TVA 5,00 €, l'avoir déclarant + 12,00 € et + 2,00 € ; la réparation annulée à la place : T = 40, l'avoir déclarant − 18,00 € et − 3,00 € ;
    - la même facture payée 100,00 €, puis la réparation annulée : R = 60,00 €, rien ne change à l'avoir ; le crédit règle 20,00 € d'une autre vente : R' = 40, TVA 10,00 × 40 ÷ 60 = 6,67 €, ce jour-là − 20,00 € et − 3,33 € ; il règle les 40,00 € restants : − 40,00 € et − 6,67 €, en tout − 10,00 € ;
    - la même facture payée 70,00 € (réparation 42,00 €, TVA 7,00 €), puis la réparation annulée : restaient dus 30,00 €, donc R = 30,00 € ; à l'avoir, − 12,00 € et − 2,00 € ; à l'utilisation des 30,00 €, − 30,00 € et − 5,00 € ;
    - Saint-Martin : facture de 1 040,00 € à 4 % (TGCA 40,00 €), 300,00 € reçus : TGCA 40,00 × 300 ÷ 1 040 = 11,54 €.

- Régime de TVA daté
  - Le régime de TVA, le rythme de la CA3 et l'option pour les débits s'enregistrent avec une date d'effet, en ajout seul ; `TvaDeLaPeriode`, la chaîne du report, le crédit de départ et la CA3 lisent le régime en vigueur pour chaque période.
  - Le régime de TVA n'est exigé que pour vendre dans un établissement d'un territoire de la TVA : une société dont aucun établissement n'est dans un territoire de la TVA n'en choisit pas, ce que disent ses réglages fiscaux, et n'a ni TVA, ni crédit de TVA, ni CA3 (décision du 08/12/2026).
  - Page « TVA et TGCA » (décision du 08/12/2026) : quand la société a un établissement à Saint-Martin, la page TVA s'appelle « TVA et TGCA » et porte aussi l'« État de la TGCA » de ses établissements de Saint-Martin, montré aux mêmes personnes que la TVA de la société (voir « Territoires et ventes hors de France ») ; la TGCA n'entre jamais dans `TvaDeLaPeriode`, la CA3, le report du crédit ni une carte de la TVA.
  - Régimes sans TVA (voir « Société et établissements ») : en franchise en base, au remboursement forfaitaire agricole et en activité exonérée de TVA (toutes les opérations exonérées, chaque ligne avec son motif, par exemple des soins médicaux), aucune TVA ne s'affiche, ni crédit de TVA, ni déclaration.
  - Au remboursement forfaitaire agricole, la page TVA ne montre que la liste des encaissements de l'année civile, restitutions déduites, de ses livraisons de biens à des clients assujettis (date de l'encaissement, document, client, montant encaissé), base de la compensation forfaitaire (CIBS L. 255-19 et L. 255-21), à télécharger en PDF et en Excel comme l'état des charges ; l'aide dit que l'exploitant en retire les ventes à un agriculteur franchisé, y ajoute ses livraisons intra-européennes à une personne morale non assujettie, applique lui-même la règle des animaux de boucherie et de charcuterie (L. 255-20) et fait lui-même sa demande.
  - Le choix du remboursement forfaitaire agricole et son aide préviennent que la vente sur un marché à place fixe avec du personnel dédié, dans un établissement agencé pour la vente au détail, sous une marque avec de la publicité, ou de biens transformés par des méthodes industrielles, sort de la franchise agricole et est taxable, sauf usage habituel et normal de l'agriculture (L. 255-16) : une société qui en fait choisit un régime qui les taxe.
  - Régime simplifié agricole : la TVA se calcule comme au réel, mois par mois, par `TvaDeLaPeriode`, et la page TVA montre celle de chaque mois ; la société la déclare une fois par an et verse des acomptes trimestriels quand la TVA de l'année précédente dépasse 1 000 € ; la déclaration annuelle suit le circuit, l'accord, l'arrondi et le report du crédit de la CA3, sur l'année ; son formulaire (3517-AGR-SD, CA12A), son calendrier et le calcul des acomptes se relisent sur impots.gouv.fr au lot qui les code.
  - L'option pour les débits vaut pour tous les services de la société, de tous ses établissements ; elle prend effet par défaut le premier jour du mois qui suit le choix, ou à la date que l'administration a fixée à la société.

- Rythme de la CA3
  - Au réel normal, il se choisit dans les réglages fiscaux de la société, sans valeur par défaut : trimestriel quand le chiffre d'affaires, acquisitions taxables comprises, n'excède ni 1 000 000 € sur l'année civile précédente, ni 1 100 000 € sur l'année en cours ; mensuel au-delà, ou sur option.
  - PILIQI compte ces seuils en HT, sur les ventes des seuls établissements de la société situés dans un territoire de la TVA (décision du 08/12/2026), sans les débours, la taxe de séjour ni les dépôts de garantie, qui ne sont pas du chiffre d'affaires.
  - Le passage au mensuel est d'office, dès le mois du dépassement : la première CA3 mensuelle couvre toutes les opérations depuis le premier jour du trimestre civil en cours jusqu'à la fin de ce mois.
  - Quand les ventes que PILIQI voit franchissent un seuil, l'« À faire » le dit aussitôt au propriétaire et à l'administrateur qui peut modifier les réglages fiscaux, en nommant le mois du dépassement et ce que la déclaration doit reprendre ; le changement de rythme se valide d'un geste, avec effet au mois du dépassement ; sans ce geste, PILIQI ne change rien et ne bloque rien, puisqu'il ne voit ni les acquisitions taxables qui n'entrent pas par ses achats ni les ventes faites ailleurs.
  - L'option pour le mensuel prend effet le premier jour du trimestre civil qui suit la demande, ou d'un trimestre plus tardif choisi par la société.

- Fin du régime simplifié
  - PILIQI n'offre pas le régime simplifié d'imposition, supprimé au 01/01/2027, et ne calcule jamais de CA12 ; la dernière CA12 se traite dans la comptabilité de la société ou du cabinet ; le régime simplifié agricole demeure (voir « Régime de TVA daté »).
  - La dernière CA12 couvre 2026, du 01/01/2026, ou du jour de la création de la société s'il tombe en 2026, au 31/12/2026, ou à la veille du régime qui la suit s'il prend effet en 2026 ; la dernière CA12E couvre l'exercice ouvert en 2026 (décision de Claude).
  - Exercice civil : la dernière CA12, celle de 2026, se dépose au plus tard le 04/05/2027 ; les CA3 commencent en janvier 2027 au mensuel, au premier trimestre 2027 au trimestriel.
  - Exercice ouvert en 2026 et clos entre janvier et novembre 2027 : la société reste au régime simplifié jusqu'à cette clôture, son rythme de CA3 prenant effet au premier mois ou au premier trimestre qui la suit ; PILIQI le dit par un message de quatre dates :
    - la dernière CA12E, à déposer dans les 3 mois de la clôture ;
    - la première CA3, au titre du premier mois ou du premier trimestre qui suit la clôture ;
    - l'acompte de juillet 2027, dû seulement pour une clôture entre juillet et novembre 2027 et si la TVA exigible de l'exercice précédent dépasse 1 000 € ;
    - aucun acompte en décembre 2027.
  - Jusqu'à cette clôture, la page TVA montre la TVA de chaque mois à titre d'information, sans déclaration à remplir ; le crédit de départ est celui de la dernière CA12E (voir « Charges et TVA », « Crédit de TVA de départ »).
  - PILIQI demande la date de clôture de l'exercice à toute société dont l'exercice ouvert en 2026 n'est pas encore clos, pour savoir si elle est concernée et quand commence sa première CA3.
