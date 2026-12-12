# Partie 9 · exemples de factures de frais reçues

Dix exemples de factures de frais reçues par la plateforme agréée (SUPER PDP) dans la société fictive SAS Mobile Express (SIREN 005 569 900), pour que l'éditeur voie comment PILIQI les traite. Aucun code n'est écrit, rien n'est commité.

## Contenu

- 24 pages HTML autonomes (sans script, sans appel extérieur, police Inter intégrée) et 96 images WebP sans perte, au facteur 2 : chaque page en clair et sombre, à 1 280 et à 390 px (`<page>-<clair|sombre>-<1280|390>.webp`). `index.html` les présente toutes.
- `X9.0-factures-recues-exemples` : la page « Factures d'achat » de l'établissement de Montreuil, onglet « Reçues » actif (décision de l'éditeur du 12/12/2026), avec la pastille du nombre de factures à traiter (8, égal au nombre de lignes « À traiter »), trois chiffres, les filtres et onze factures reçues en novembre 2027. Le menu « Achats » n'a plus d'entrée « Factures reçues ».
- Pour chaque exemple : `X9.n-facture-recue-<sujet>` (la facture du fournisseur telle qu'elle arrive, avec ses données, ses lignes, son historique et ses gestes « Importer en charge », « Refuser », « Contester », fil « Factures d'achat › Reçues › numéro » et retour « ← Reçues ») et `X9.n-charge-<sujet>` (la charge « À valider » dans « Charges » de la société, en fenêtre de lecture : type, nature de chaque ligne, TVA déductible proposée avec sa phrase grise, mois de TVA).
- Exemples : 1 loyer ; 2 électricité, avec une seconde facture contestée « En litige » ; 3 téléphone et internet ; 4 honoraires du cabinet lié ; 5 gazole de la voiture de tourisme du dirigeant ; 6 hôtel du dirigeant ; 7 fournitures de bureau reçues deux fois, la copie refusée (motif DOUBLON, page « Refuser » comprise) ; 8 sous-traitance autoliquidée de l'établissement de Rennes ; 9 transport de marchandises d'un achat (page de la facture reçue et page `X9.9-achat-rattache-transport`) ; 10 dix coffrets cadeaux.
- Chaque montant est calculé ligne par ligne, TVA arrondie une fois par ligne, en centimes entiers ; les totaux sont les sommes des lignes (les données et leurs contrôles sont dans `dessin-p9-exemples/outils/ex_data.py`).

## À savoir une fois

- Les pages sont dessinées dans le style des modules 1 à 3 et de la partie 9, depuis les écrans figés de la maquette actuelle. Les fenêtres sont ouvertes sur une page inerte. Les données sont fictives (fournisseurs aux SIREN et SIRET valides à la clé de Luhn ou fictifs, numéros de factures plausibles).
- Chaque ligne de la bande d'annotation commence par « Exemple · » (ce que la page montre, avec le nom de la règle) ou « Proposition de Claude · » (ce qu'aucune règle n'écrit).
- La page « Charges » de fond est la page figée de la maquette, simplifiée : la liste de novembre 2027 et la colonne de novembre du tableau ne montrent que la charge de l'exemple, les tuiles « À valider » et « Renvoyées » suivent, la carte « La TVA du mois » est retirée. Les tuiles de l'année sont celles de la maquette.
- La facture de l'exemple 8 est attribuée à l'établissement « Chantiers » de Rennes (partie 8) : elle n'apparaît pas dans la liste de Montreuil (isolation des établissements), et sa page a son propre menu.

## Non dessiné

Aucun exemple d'assurance, de service bancaire exonéré ni de denrées alimentaires : les assurances et les services bancaires exonérés n'arrivent pas tous par la plateforme, et les denrées attendent une décision de l'éditeur.

## Propositions de Claude (à relire)

- Le geste « Importer en charge » (aucune règle ne l'écrit : la règle dit qu'une facture de frais reste une facture reçue, à consulter, refuser ou contester, puis à comptabiliser à l'étape 5), repris sur chaque facture de frais et sur chaque charge qui en naît (comme l'écran E9.7).
- Les gestes d'une facture déjà importée en charge (exemple 7 : « Refuser » et « Contester » restent offerts tant que la charge est à valider, par analogie avec le brouillon d'achat de N9.4) ; d'une facture en litige (l'exemple 2 : « Importer en charge » n'est pas offert, par analogie avec le brouillon qui ne se valide pas tant que la facture est contestée).
- Le geste « Rattacher à une facture d'achat » depuis une facture reçue et la section « Frais d'approche rattachés » de la fiche de l'achat, avec le coût unitaire avant et après (exemple 9, étiquette « Proposition » dans l'index) : la règle des frais d'approche dit le calcul, pas où se lit le rattachement.
- La fenêtre de lecture « Charge à valider » et les textes qu'elle porte (message d'information, phrases grises de chaque nature, phrase sur l'arrondi, phrase sur la taxe de séjour, lignes de la CA3 de l'exemple 8, cumul des cadeaux) ; la liste dans `dessin-p9-exemples/textes.json` (entrées « prop »).
- Les honoraires du cabinet lié (exemple 4) : aucune règle ne dit qui valide la charge quand le fournisseur est le cabinet lui-même ; elle est dessinée « À valider » comme toute charge.

## Points que les règles ne tranchent pas

- Le geste « Importer en charge » et ses suites (ci-dessus).
- Le lien entre une charge et sa facture reçue, qui mène à « Factures d'achat › Reçues » de l'établissement : le cabinet n'ouvre jamais un établissement, la pièce devrait être jointe à la charge ; seul le lien « Voir la facture reçue » est dessiné.
- L'état « Rattachée à un achat » n'a pas de ligne dans la liste : il se voit sur la fiche de l'achat (exemple 9), la liste montre encore « À traiter ».
- Le motif DOUBLON vient de l'annexe 7 (onglet « Tableau des motifs de refus »), communiquée par le coordinateur ; il est ajouté à la liste de motifs de la copie de travail.
- La liste montre « À traiter » pour les exemples dont la charge est dessinée : la charge est le résultat du geste « Importer en charge ».
- Le menu de Rennes (partie 8) contient déjà « Factures d'achat » : l'onglet « Reçues » s'y rattache.
- Les numéros de lignes de la CA3 (A2, ligne du taux, 20) sont ceux de la règle ; ils se relisent dans la notice de 2027.

## Page de revue

Publiée le 12/12/2026 : https://claude.ai/artifact/Lcvk4BH2P16Nq37SQyPy9R (24 écrans, 81 points, questions QF.1 à QF.6). Ses sources sont dans `page-de-revue/` : `construire.py` écrit `donnees.json` et `questions.json` depuis `dessin-p9-exemples/manifeste.json`, puis `generer.py` écrit la page. La ligne de X9.0 sur les onglets est une « Exemple » (décision de l'éditeur du 12/12/2026), plus une « Proposition de Claude ».
