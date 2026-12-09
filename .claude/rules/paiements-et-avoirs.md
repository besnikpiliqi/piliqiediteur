---
paths:
  - "app/Domain/Facturation/**"
  - "tests/Feature/Facturation/**"
  - "**/*{Paiement,Avoir,Encaissement,ContrePassation,Imputation,Credit,Recu,Jeton,Repet,Acompte}*"
  - "**/*{Paiement,Avoir,Encaissement,ContrePassation,Imputation,Credit,Recu,Jeton,Repet,Acompte}*/**"
---
# Paiements et avoirs, demandes répétées

Décisions de l'éditeur : elles s'appliquent à tout le code ; une nouvelle décision de ce thème s'ajoute ici, courte et claire, sans la discussion qui l'a amenée.

## Décisions de l'éditeur

- Paiements et avoirs : le montant d'un paiement est égal au total imputé sur les factures, ou sur le reçu d'un acompte.
  - Modes de règlement :
    - Une vente se règle en un ou plusieurs modes (espèces, carte bancaire, chèque, virement, prélèvement, titre-restaurant, chèque-vacances ; le prélèvement n'est pas proposé à la caisse), d'un seul geste, à la caisse comme sur une facture, chaque part étant un paiement. Le mode « Paiement en ligne » ne se saisit jamais : seul PILIQI l'enregistre (voir « Paiement en ligne », décision du 09/12/2026).
    - Les titres-restaurant et les chèques-vacances sont des modes de tout établissement, sans règle de TVA propre (décision du 08/12/2026).
    - À la caisse, les parts et le crédit d'avoir égalent exactement le total à payer, et seule la part en espèces rend la monnaie.
    - Sur une facture, leur somme ne dépasse jamais le restant dû.
    - Un paiement a une date de réception, au plus tard le jour de sa saisie et jamais avant la date du document qu'il règle (du devis pour un acompte), sauf un paiement reçu avant tout document de sa vente (voir « Acompte ») ; elle fixe le mois de sa TVA, ou la déclaration en cours quand ce mois est déjà déclaré (voir « TVA exigible et régimes de TVA », « TVA d'une période ») ; sa saisie fixe la clôture qui le compte (voir « Caisse et clôtures ») ; la date à retenir pour un chèque se relit au lot qui le code (un virement reçu le 31/01 et saisi le 02/02 rend sa TVA exigible en janvier).
  - Qui encaisse :
    - Un compte autorisé à vendre dans l'établissement, le propriétaire seulement dans un établissement où il a coché « Je vends moi-même ici », ses paiements étant alors à son nom, comme ceux de tout vendeur ; ailleurs, il n'encaisse pas (voir « Comptes et équipe »). Seule exception : un paiement en ligne, et la contre-passation que PILIQI en fait quand le prestataire retire la somme, s'enregistrent au nom de l'établissement, sans vendeur (voir « Paiement en ligne » ; décision du 09/12/2026, et pour la contre-passation décision de Claude).
  - Paiement en ligne (étape 11) :
    - PILIQI ne pilote aucun terminal de paiement sur place : la carte bancaire au comptoir reste un mode noté, encaissé par le terminal de l'établissement (décision de Claude).
    - À distance, le client paie une facture émise, par un lien, par carte bancaire (Apple Pay et Google Pay compris), depuis sa banque ou par PayPal, sur le compte de l'établissement chez son prestataire de paiement : l'argent va directement à l'établissement, jamais à l'éditeur ; le lien ne propose que le restant dû et cesse quand la facture est soldée (décision du 02/11/2026 ; le restant dû et la fin du lien : décision de Claude).
    - La contestation d'un paiement en ligne par la banque du client s'enregistre comme une contre-passation de ce paiement, faite par PILIQI quand le prestataire retire la somme, et la facture redevient due ; un litige gagné par l'établissement s'enregistre comme un nouveau paiement ; rien n'est remboursé : une facture payée en ligne puis corrigée donne un crédit d'avoir (décision de Claude, confirmée le 09/12/2026).
    - PILIQI enregistre seul le paiement en ligne, dès que le prestataire de paiement le confirme, au nom de l'établissement, sans vendeur, en mode « Paiement en ligne » ; la facture est payée aussitôt, et la clôture du jour le compte dans ce mode (décision du 09/12/2026).
    - Un devis ne se paie pas en ligne : le client l'accepte, l'établissement le transforme lui-même en facture, puis le client reçoit le lien qui paie cette facture ; rien ne part sans l'établissement (décision du 09/12/2026).
    - L'établissement paie les frais du prestataire sur son propre compte chez lui ; PILIQI ne prend rien sur les paiements (décision du 09/12/2026). Le paiement s'enregistre pour la somme entière payée par le client ; les frais que retient le prestataire sont une charge de la société, jamais déduits du paiement (décision de Claude).
    - Sa date de réception est le jour, au calendrier de l'établissement, où le prestataire confirme le paiement ; son jeton de demande répétée est l'identifiant de l'événement du prestataire (décision de Claude).
  - Acompte :
    - Un acompte reçu avant la facture est un paiement d'un mode, imputé sur sa facture d'acompte ou son reçu d'acompte ; la facture finale le déduit de son net à payer, et ses paiements ne portent que sur ce qui reste (voir « Documents de vente »).
    - Paiement reçu avant tout document de sa vente (ni devis, ni facture, ni ticket ; décision de Claude) : il règle un document fait après sa réception, jamais antidaté, sa date de réception précédant alors celle de ce document :
      - reçu avant la livraison ou la prestation, c'est un acompte, sur la facture d'acompte ou le reçu d'acompte d'un devis, fait au besoin le jour de sa saisie : sa TVA, de biens comme de services, compte au mois de sa réception (CIBS L. 214-2, 1° et L. 214-6) ;
      - reçu après, il règle la facture, ou le ticket fait hors de la caisse, qui porte la date de la livraison ou de la prestation : la TVA des biens compte au mois de leur livraison, celle des services au mois de sa réception, par la répartition des encaissements ;
      - exemples : un virement de 1 200,00 € TTC reçu le 28/02 sans aucun document, pour une prestation à 20 % à faire en mars, saisi le 02/03 : devis et facture d'acompte du 02/03, qui imprime « Date de versement de l'acompte : 28/02 », TVA de 200,00 € exigible en février, la facture finale déduisant cet acompte ; une réparation de 120,00 € TTC à 20 % faite le 25/02, payée le 28/02 et facturée le 02/03 : TVA de 20,00 € exigible en février.
  - Crédit d'avoir :
    - Il ne fait entrer aucun argent : il s'affiche comme le mode « Avoir » (le crédit du client, imputé d'office, ou un bon d'avoir, dont on saisit le numéro) et s'enregistre comme une imputation, jamais comme un paiement d'un mode.
    - La TVA de services que rend le crédit resté au client se minore le jour où il règle une autre vente, à proportion de ce qu'il en règle (voir « TVA exigible et régimes de TVA », « Répartition des encaissements »).
  - Correction d'un paiement :
    - Un paiement erroné se corrige par une contre-passation (paiement opposé, lié à l'original et signé), puis par le bon paiement.
    - À la contre-passation, le crédit d'avoir disponible du client s'impute aussitôt sur ce qui reste dû, dans le même ordre qu'à l'émission d'un avoir, dans la même transaction signée.
  - Retours :
    - Rien n'est jamais remboursé : un retour donne un crédit, imputé automatiquement d'abord sur ce qui reste dû des factures qu'il corrige, puis sur les autres factures impayées du client, de la plus ancienne à la plus récente (pour le client comptoir, seulement sur les tickets qu'il corrige).
    - Le remboursement de la TVA au voyageur après le visa d'un bordereau de détaxe n'est pas un retour : c'est une opération de caisse à part, signée et chaînée, liée au ticket et au bordereau, comptée à part dans la clôture du jour (étape 3) ; elle porte son jeton de demande répétée et s'inscrit au journal d'audit, comme le visa (voir « Territoires et ventes hors de France », « Détaxe »).
    - Exceptions à cet ordre d'imputation : le crédit d'un avoir de régularisation (procédure exceptionnelle de l'éditeur) s'impute d'abord sur la facture qu'il régularise, puis sur sa facture rectificative, et cette imputation n'est jamais déclarée comme un encaissement ; le crédit de l'avoir d'annulation d'un ticket transformé en facture s'impute en entier sur cette facture, quel que soit son client (voir « Documents de vente »).
  - Bon d'avoir :
    - Un avoir fait au client comptoir sert de bon d'avoir : son numéro permet d'imputer son crédit sur une prochaine vente à la caisse, quel qu'en soit le client, ou sur un ticket du client comptoir resté dû, avec au moins une part payée, qui signe l'imputation et dont la contre-passation la rend au bon (les bons n'y règlent donc jamais seuls tout ce qui reste dû).
    - Son crédit ne s'impute jamais sur une autre facture ; plusieurs bons peuvent régler une même vente.
    - L'avoir d'annulation d'un ticket transformé en facture n'est pas un bon d'avoir : son crédit ne s'impute que sur la facture née de la transformation, et le client comptoir n'en garde jamais de solde (décision de Claude).
  - Facture en retard :
    - Une facture en retard le reste tant qu'un montant reste dû après l'échéance, et seulement jusque-là ; la retenue de garantie d'une facture de situation a sa propre échéance et ne la met en retard qu'après elle.
    - Réglée ou soldée par un avoir, même après son échéance, elle n'est plus dite en retard nulle part (liste, filtre, « À faire », totaux).
  - Retenue de garantie (établissement « Chantiers », décision du 08/12/2026) :
    - C'est la dernière part du dû de sa facture de situation (voir « Prix et TVA des ventes ») : elle s'encaisse comme tout paiement, imputé sur cette facture, qu'il solde ; elle n'est due qu'à son échéance, un an après la réception des travaux, sauf caution bancaire ou consignation (voir « Documents de vente »), et ne se relance jamais avant.
    - Son encaissement rend exigible la TVA de sa part de services, sauf sous l'option pour les débits (voir « TVA exigible et régimes de TVA »).
  - Dépôts de garantie (établissement « Location », décision du 08/12/2026 ; part gardée pour une facture : paiement taxable, comme l'impose la loi) :
    - Un dépôt reçu ou rendu n'est ni une vente ni un paiement (voir « Prix et TVA des ventes ») : il ne s'impute sur aucune facture et ne compte dans aucun encaissement des factures, hors sa part gardée pour régler une facture (ci-dessous).
    - Il désigne son contrat de location et son client ; il se reçoit et se rend, en un mode de règlement, par un compte autorisé à encaisser dans l'établissement, dans sa caisse ouverte, qui le compte à part (voir « Caisse et clôtures ») ; un dépôt rendu en espèces sort de cette caisse, et jamais plus n'est rendu que ce qui a été reçu.
    - La part gardée l'est avec son motif, par un compte autorisé à encaisser, jamais au-delà de ce qui reste du dépôt :
      - pour un dommage au bien loué, une indemnité hors du champ de la TVA, avec son reçu d'indemnité numéroté (voir « Documents de vente ») ;
      - pour régler une facture restée due du même client (loyer, frais), un paiement de cette facture, du mode « Dépôt de garantie », imputé sur elle, jamais en espèces, dont la TVA est exigible ce jour-là ;
      - le reste se rend (voir l'exemple de « Prix et TVA des ventes », « Sommes hors vente »).
    - Chaque geste porte le jeton du dépôt gardé et s'inscrit au journal d'audit.
    - Un dépôt enregistré par erreur se corrige par une contre-passation liée, comme un paiement.

- Demandes répétées : chaque émission, vente à la caisse, émission de devis, transformation d'un ticket en facture, paiement, contre-passation, avoir, dépôt de garantie reçu, rendu ou gardé (reçu d'indemnité compris), visa d'un bordereau de détaxe, remboursement de la détaxe, envoi, fermeture de caisse, clôture du jour, validation d'achat, prorata prévisionnel et CA3 notée porte un jeton unique, lié au contenu de la demande (celui de la caisse est celui de son panier ; celui d'un paiement en ligne, l'identifiant de l'événement du prestataire de paiement).
  - Le visa et le remboursement de la détaxe, le prorata prévisionnel et la CA3 notée s'inscrivent aussi au journal d'audit.
  - Une demande répétée après une réponse perdue renvoie le résultat déjà enregistré, sans doublon, seulement après les mêmes contrôles de portée et d'autorisation qu'une demande neuve : un compte qui ne voit plus la cible ou n'a plus le droit reçoit exactement la réponse d'une demande neuve ; quand ce que la demande avait rendu n'est plus visible de son auteur, la demande répétée répond comme une donnée absente, sans rien en rendre. Les contrôles qui portent sur l'auteur (portée, autorisations, cases qu'il peut donner) valent pour la demande répétée comme pour la neuve. La demande répétée de la création d'un compte rend son identifiant à qui pourrait encore le voir par cette création (le propriétaire, le responsable pour un vendeur ou un observateur de son établissement, l'administrateur qui l'a créé tant que le compte reste dans sa portée), sans rien écrire. Cela vaut pour chaque geste qui porte un jeton.
  - Le même jeton avec une demande différente est refusé.
  - Les autres gestes sont protégés par leur état ou une contrainte d'unicité.
