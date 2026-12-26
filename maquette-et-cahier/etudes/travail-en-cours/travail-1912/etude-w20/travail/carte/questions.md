# Passage à la carte : questions à l'éditeur

Votre décision est appliquée dans `propositions-regles.json` : la carte (votre page version 8) remplace les quatre formules, avec la case « Stockage », 1 Go de place compris dans le forfait, la caisse dans le forfait, sans option ni prix à part, comme vous l'avez décidé (commit e1a783f2), le cabinet à part et plus de 500 factures par mois sur devis.

Les points ci-dessous, aucune de vos décisions ne les tranche. Pour chacun, l'option a est écrite dans les propositions, marquée « (décision de Claude, option recommandée) ». Une autre réponse de votre part change seulement la ligne citée. Aucun prix nouveau n'est inventé : quand une réponse demande un prix, c'est à vous de le donner. Les numéros Q4 et Q5 manquent : ils portaient sur la caisse, que votre décision garde dans le forfait.

## Q1 · Prix de « Stockage »

Votre page version 9 (`proposition-stock/abonnements-a-la-carte-v9-stockage.html`) montre la case « Stockage », la place des documents déposés, à 5 € HT par mois, prix à confirmer. C'est le prix de la case « Stock et fidélité » de la version 8, dont elle prend la place ; le stock des produits et la fidélité reviennent dans le forfait.

- **a) (recommandée)** 5 € HT par mois, une seule fois pour toute la société.
- b) Un autre prix, que vous donnez.

L'étude du stockage (`etude-w20/travail/stockage/questions-finales.md`, Q2) pose la même question, avec la même option recommandée : une seule réponse vaut pour les deux.

Où : abonnements-formules.md l. 19 (le prix) et fin (« Stockage »).

## Q2 · Place pleine sans « Stockage »

Vous avez décidé : 1 Go compris, et la place comparée au fichier à chaque dépôt. Que se passe-t-il quand le fichier ne tient plus ?

L'étude du stockage (`etude-w20/travail/stockage/questions-finales.md`, Q1 et Q4) pose la même question en détail, avec la même option recommandée : une seule réponse vaut pour les deux.

- **a) (recommandée)**
  - À 80 %, l'« À faire » et un e-mail préviennent le propriétaire, avec « Ajouter « Stockage » ».
  - Ensuite, un dépôt qui dépasse est refusé sans rien écrire : « Votre place de 1 Go est pleine : ajoutez « Stockage » pour déposer ce fichier. », avec « Ajouter cette fonction ».
  - L'achat se valide quand même, marqué « pièce du fournisseur manquante ».
  - La charge attend sa pièce, car sans pièce la TVA ne se déduit pas.
  - Rien ne s'efface jamais.
  - Une société qui retire « Stockage » au-delà de 1 Go garde tous ses fichiers ; seuls ses nouveaux dépôts sont refusés.
- b) La place en plus se paie par tranche, au prix que vous fixez.
- c) Un rappel seulement, sans jamais refuser un dépôt.

Où : emails-audit-fichiers.md, fin (« Place des fichiers déposés ») ; abonnements-formules.md, fin (« Stockage »).

## Q3 · Ce qui compte dans la place de 1 Go

- **a) (recommandée)** Comptent seulement les fichiers que les comptes de la société déposent :
  - les pièces d'un achat, d'un avoir fournisseur, d'une charge ou d'une note de frais ;
  - un document joint, ou le document d'une fiche de fournisseur ;
  - la pièce jointe d'un échange avec le comptable.

  Ne comptent jamais :
  - les documents faits par PILIQI ;
  - les factures électroniques reçues ;
  - les pièces du livre de police ;
  - les pièces de la vérification de la société ;
  - les pièces d'un chantier ;
  - l'attestation d'assurance ;
  - le logo, les imports, les pièces d'une fiche de stock, la carte grise ;
  - ce que dépose le comptable ;
  - ce que l'on télécharge depuis PILIQI.

  1 Go vaut 1 073 741 824 octets (1 024 × 1 024 × 1 024), comme les 10 Mo d'un fichier que PILIQI contrôle déjà ; chaque fichier compte pour sa taille reçue.

  L'étude du stockage (`questions-finales.md`, Q3 et Q5) détaille ces points, avec les mêmes options recommandées.
- b) Tout fichier reçu compte, hors les documents faits par PILIQI et les factures électroniques reçues.

Où : emails-audit-fichiers.md, fin.

## Q6 · Le plafond de 79 € sur la facture du mois

- **a) (recommandée)** Le plafond se calcule jour par jour :
  - Chaque jour, le forfait et les fonctions comptent au plus 79 €.
  - Le mois paie la moyenne de ces jours, arrondie une fois.
  - Chaque fonction a sa ligne sur la facture.
  - La ligne « Plafond de 79 € HT par mois » n'existe que si, au moins un jour du mois, le forfait et les fonctions de ce jour dépassent 79 €. Elle ramène alors le total, en négatif, au montant plafonné.
  - Sinon, il n'y a pas de ligne du plafond : le total est la somme des lignes, chacune arrondie une fois. Ainsi, aucun arrondi ne crée une fausse ligne d'un centime.

  Exemple sur un mois de 30 jours :
  - forfait, « Charges », « Comptabilité », « Votre comptable » et « Paiement par lien » (71 €) pris tout le mois ;
  - « TVA en temps réel » et « Trésorerie » ajoutées le 16 ;
  - lignes 77,50 €, plafond − 2,50 €, total 75,00 € HT.

  Autre exemple, sans ligne du plafond : le forfait tout le mois, puis « Chiffres clés » et « Trésorerie » ajoutées le 24 (7 jours sur 30) : lignes 13,00 + 1,17 + 1,17 = 15,34 € HT. Aucun jour ne dépasse 79 € : pas de ligne du plafond.
- b) Le plafond s'applique une seule fois, au total du mois : dans l'exemple, 77,50 € HT.

Où : abonnements-formules.md, fin (« Plafond ») ; abonnements.md l. 45.

## Q7 · La banque

Votre page ne range pas la banque dans une fonction.

- **a) (recommandée)** L'import des relevés et ses propositions viennent avec « Trésorerie » ou avec « Comptabilité ». Le lettrage, le compte d'attente et le passage en écritures demandent « Comptabilité ».
- b) Tout avec « Comptabilité » seule.
- c) Tout dans le forfait.

Où : comptabilite-cloture-banque-et-tresorerie.md l. 34 ; abonnements-formules.md l. 24.

## Q8 · L'export des écritures sans « Comptabilité »

- **a) (recommandée)** Le propriétaire télécharge l'export, avec la double authentification. Avec « Votre comptable », le cabinet lié ou l'expert-comptable déclaré le télécharge aussi.
- b) Le propriétaire seul, comme aujourd'hui.

Où : comptabilite.md l. 13.

## Q9 · Retirer « Comptabilité » en gardant « Votre comptable »

- **a) (recommandée)** Le lien reste. La « Tenue par mon cabinet » s'arrête le jour où le retrait prend effet. Les écritures déjà passées se lisent et se téléchargent toujours.
- b) Le retrait de « Comptabilité » est refusé tant que le cabinet tient la comptabilité.

Où : production-comptable-du-cabinet.md l. 23 ; comptabilite.md l. 17.

## Q10 · Le forfait propre au-delà de 500 factures par mois

- **a) (recommandée)** Le devis part du forfait et des fonctions de la société, qu'il garde.
  - Une fonction s'y ajoute ou s'en retire à son prix public, sous le plafond du devis.
  - Le quitter est un retrait : il prend effet le 1er du mois suivant, ou à la fin de l'année payée.
- b) Un seul prix pour tout, toutes les fonctions comprises.

Où : administration-de-l-editeur.md l. 32 ; abonnements-formules.md l. 34.

## Q11 · « TVA en temps réel » grisée quand elle ne sert pas

Votre consigne : ce qui ne sert à rien à une société se bloque, pour qu'elle ne le choisisse pas (`W27/consigne-editeur-formules-inutiles.md`). La règle l'applique à « Comptabilité » au régime micro (`decision-editeur.md` l. 10) : la case se grise avec sa raison et ne se coche pas, sans fenêtre qui prévient. Cette consigne tranche aussi la question QW27-6 de l'étude W27, dont l'option a griser sans bloquer : on bloque.

Reste à savoir dans quels cas « TVA en temps réel » ne sert pas.

- **a) (recommandée)** « TVA en temps réel » se grise de même, avec sa raison, dans quatre cas :
  - en franchise en base sans sortie enregistrée ;
  - au remboursement forfaitaire agricole ;
  - quand toute l'activité est exonérée de TVA ;
  - quand aucun établissement n'est dans un territoire de la TVA.

  Dans les trois premiers cas, aucune déclaration de TVA n'est due (tva-exigible-et-regimes.md l. 64). Dans le quatrième, les établissements sont hors du territoire de la TVA. Une fonction déjà prise ne se retire jamais d'elle-même.
- b) Jamais grisée.

Où : abonnements-formules.md, fin (« Ce qui ne sert pas à une société »).

## Q12 · Les prix gardés

- **a) (recommandée)** Pendant douze mois après sa validation, la société garde les prix de ce jour-là pour le forfait, chaque fonction, le plafond et chaque option, même pour une fonction prise plus tard. Une année payée garde ses prix jusqu'à sa fin.
- b) Seuls le forfait et ce qui est pris à la validation gardent leur prix.

Où : abonnements-formules.md l. 47.

## Q13 · La page de l'invitation d'un cabinet

- **a) (recommandée)** Seule « Votre comptable » est cochée d'office ; la société choisit le reste elle-même.
- b) Ce dont le cabinet a besoin pour travailler est aussi coché d'office : « Comptabilité », « TVA en temps réel » et « Charges ».

Où : abonnements-formules.md l. 28 et 42 ; cabinets.md l. 48 et 52.

## Q14 · Les fichiers préparés par période

Cette question vous a déjà été posée et attend votre réponse.

- **a) (recommandée)** Le fichier prêt se télécharge pendant 7 jours, puis il est effacé et se refait quand on veut. Les documents eux-mêmes sont gardés dix ans.
- b) Garder le fichier prêt plus longtemps, la durée étant à fixer par vous.

Où : emails-audit-fichiers.md l. 71 (inchangée avec a).

## Q15 · Un cabinet et « Stockage »

L'étude W28 (`W28-abonnement/proposition.md`, questions QCAB1 à QCAB10) attend vos réponses. Elle parle encore de « Stock et fidélité », qui n'existe plus.

- **a) (recommandée)** « Stockage » et la place de 1 Go valent pour un cabinet comme pour toute société, pour ses propres pièces, aux prix que vous déciderez pour les cabinets. Ce que le cabinet dépose chez ses clients ne compte jamais, ni chez eux ni chez lui.
- b) « Stockage » n'est jamais proposé à un cabinet.

Où : lignes du cabinet en attente, listées dans `propositions-regles.md`.

## Q16 · La CA3 préparée par le cabinet lié

Votre page range la ligne « Votre déclaration de TVA (CA3) : ses lignes préparées, déposée par vous, ou par votre cabinet avec « Votre comptable » et « Charges » » dans la case « TVA en temps réel ». Votre note du 19/12 dit que le cabinet ne dépose la déclaration de TVA qu'avec « Votre comptable » et « Charges ».

- **a) (recommandée)** Le cabinet lié prépare et télétransmet la CA3 quand son client a « TVA en temps réel » (qui ajoute « Charges » d'elle-même) et « Votre comptable ». Sans « TVA en temps réel », le cabinet la dépose hors de PILIQI.
- b) « Votre comptable » et « Charges » suffisent : le cabinet prépare et télétransmet la CA3 même quand son client n'a pas « TVA en temps réel », et le client ne voit alors ni la page « TVA » ni sa CA3.

Où : abonnements-formules.md l. 32 ; cabinets.md l. 16 ; isolation-cabinets.md l. 21 ; declaration-de-tva.md l. 23.

## Q17 · « Autant de caisses que vous voulez »

La page avec « Stockage » (version 9) dit, dans le forfait, à « Encaisser » : « Autant de caisses que vous voulez ». Vos règles disent : une seule caisse par établissement, et une caisse personnelle pour chaque vendeur (caisse-et-clotures.md l. 16 à 18).

- **a) (recommandée)** La page publique dit « Une caisse par établissement, et une caisse personnelle pour chaque vendeur ».
- b) Une autre phrase, que vous donnez.

Où : page publique des abonnements (`consignes-ecrans.md`, « Page publique des abonnements ») ; aucune ligne des règles ne change.

## Q18 · Le message d'une fonction non prise

- **a) (recommandée)** La page dit « [Fonction] n'est pas dans votre abonnement. », par exemple « « Charges » n'est pas dans votre abonnement. ». Le propriétaire y voit aussi « Ajouter cette fonction ». Dans la fenêtre des autorisations, celles d'une fonction non prise sont grisées, avec « Hors de votre abonnement ».
- b) Un autre texte, que vous donnez.

Le mot « forfait » n'y est pas, car le forfait n'est que la base à 13 €.

Où : abonnements-formules.md l. 31.
