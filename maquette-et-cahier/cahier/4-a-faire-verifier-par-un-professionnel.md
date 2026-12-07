# À faire vérifier par un professionnel

Chaque point porte une décision de Claude, que PILIQI applique sans attendre. Quand un professionnel (expert-comptable, avocat) répond, sa réponse s'écrit ici, prime sur la décision et se reporte dans la maquette et dans le code.

## LP1 · Le cabinet et le livre de police

**Question.** Quand un établissement rachète un objet à un particulier, seul ou en lot, et l'inscrit au livre de police, faut-il alerter le cabinet comptable pour qu'il contrôle ou confirme l'inscription ?

**Décision de Claude : non.** Pas d'alerte à chaque rachat, et pas de confirmation par le cabinet.

**Pourquoi**

- Le livre de police est une obligation du commerçant envers les autorités (art. 321-7 du code pénal). À notre connaissance, aucun texte ne donne de rôle à l'expert-comptable dans sa tenue.
- Le cabinet n'a vu ni le vendeur ni sa pièce d'identité. S'il confirmait une inscription, il semblerait garantir ce qu'il ne peut pas vérifier.
- Une boutique fait souvent plusieurs rachats par jour : une alerte à chaque fois noierait le cabinet, qui finirait par ne plus les lire.

**Ce que PILIQI fait à la place**

1. Chaque rachat devient une pièce du journal des achats, dans « Ventes et achats », sous le nom « Rachat à un particulier » : numéro d'ordre du livre, objets, prix de chaque objet, mode de règlement et bon de rachat signé joint. Le cabinet le traite dans le mois avec les autres pièces, dans « Suivi des pièces ».
2. Le cabinet n'est alerté que quand il doit agir : le bon de rachat signé manque, ou une mention de correction est ajoutée sur une ligne qu'il a déjà traitée (prix ou objet).
3. Le bouton « Marquer contrôlé » du livre devient l'état « Traitée » dans « Suivi des pièces » : un seul endroit, et un mot qui ne laisse pas croire que le cabinet garantit le livre.
4. Le ZIP des factures d'achat du mois contient aussi les bons de rachat signés.

**Ce sur quoi repose la décision (à confirmer)**

- Le bon de rachat signé est la pièce justificative d'un achat à un particulier, qui ne fait pas de facture.
- Cet achat n'ouvre droit à aucune TVA déductible.
- Sous le régime de la marge, le prix d'achat de chaque objet sert à calculer sa marge à la revente : d'où la répartition du prix d'un lot entre ses objets, déjà demandée à l'inscription.
- Un professionnel ne paie pas en espèces au-delà de 1 000 € (code monétaire et financier, art. L. 112-6 et D. 112-3) : PILIQI le refuse déjà à l'inscription.

**Questions au professionnel**

- La décision convient-elle, ou le cabinet doit-il au contraire confirmer chaque rachat ?
- Comment répartir le prix d'un lot entre ses objets : au prorata des prix de revente prévus, à parts égales, ou librement par l'établissement comme aujourd'hui ?
- Le cabinet doit-il voir l'identité du vendeur, ou seulement le bon de rachat signé, qui la porte ?

**État.** Décision prise. Maquette à mettre à jour (points 1 à 4). Réponse d'un professionnel : en attente.

## LP2 · Le produit né du livre de police

**Question.** Un objet racheté doit pouvoir se vendre comme un produit. Peut-on, pour cela, créer sa facture d'achat à partir du livre de police, et inscrire un lot acheté à un professionnel sans le nombre d'objets sur sa facture ?

**Décision de Claude : oui, avec les règles ci-dessous.** Un produit d'occasion naît toujours d'une facture d'achat, et son stock se compte une seule fois.

**Ce que PILIQI fait**

1. Particulier : l'inscription au livre crée une facture d'achat validée, « Créée par le livre de police ». Son n° de facture est le n° de police (« premier à dernier » pour un lot). Le vendeur est « Particulier · NOM Prénom », sans fiche fournisseur. Chaque ligne est un objet : référence = n° de l'objet, description = l'objet, prix payé, sans TVA. Le bon de rachat signé est sa pièce.
2. Professionnel : sa facture d'achat est saisie d'abord, avec une ligne « Lot d'occasion » : une description (« Lot de téléphones ») et un total, sans nombre d'objets. Le livre propose ensuite cette facture ; chaque inscription prend une part du total, en une ou plusieurs fois, jusqu'à ce que « Reste à inscrire » soit à zéro. Une inscription au-delà du reste est refusée.
3. Chaque objet inscrit devient un produit en stock 1 : référence = n° de l'objet, code-barres = IMEI ou n° de série, prix de vente à fixer avant la vente. La ligne du lot n'entre pas en stock. Un objet vendu quitte la liste des produits à vendre ; un avoir le remet en stock.
4. Revente sur la marge : la facture et le ticket n'indiquent pas de TVA, la colonne TVA dit « Marge », et la facture porte la mention « Régime particulier – Biens d'occasion ». La TVA due se calcule sur la marge : (prix de vente − prix d'achat de l'objet) × taux ÷ (100 + taux). Un lot facturé avec TVA se revend en TVA normale, au coût hors taxe.
5. Pour le cabinet : la facture créée par le livre est une pièce du journal des achats ; le ZIP du mois contient le bon de rachat, sans le numéro de la pièce d'identité du vendeur.

**Ce sur quoi repose la décision (à confirmer)**

- Le bon de rachat signé justifie l'achat à un particulier, qui ne fait pas de facture. La « facture d'achat » créée par PILIQI est un document interne qui le range avec les autres achats ; ce n'est pas une facture du vendeur.
- La facture d'un professionnel reste valable quand elle décrit un lot par un total, sans détailler les objets ; le livre de police donne ce détail.
- Sous le régime de la marge, la TVA ne figure pas sur la facture de revente, et la mention ci-dessus est obligatoire (textes à confirmer : CGI, art. 297 E, et annexe II, art. 242 nonies A).
- Un lot acheté avec la TVA facturée par un professionnel au régime normal sort du régime de la marge : sa TVA d'achat se déduit et l'objet se revend en TVA normale.

**Questions au professionnel**

- La facture interne créée pour un particulier, avec le bon signé en pièce, convient-elle comme pièce comptable ?
- La mention et le calcul de la TVA sur la marge, objet par objet, conviennent-ils ?
- Comment répartir le total d'un lot entre ses objets (voir LP1) : librement, au prorata des prix de revente prévus, ou à parts égales ?
- Le ZIP du cabinet doit-il contenir le bon signé, qui porte l'identité du vendeur, ou seulement la facture interne ?
- Un lot acheté avec TVA : la règle du point 4 est-elle juste ?

**État.** Décision prise et appliquée dans la maquette (version 30). Réponse d'un professionnel : en attente.

## LP3 · La copie de la pièce d'identité du vendeur

**Question.** L'établissement peut-il garder une copie (photo ou PDF) de la pièce d'identité du vendeur particulier, et faut-il l'exiger ?

**Décision de Claude : oui, avec deux cas.**

1. À l'inscription, la copie est facultative : le vendeur est là, la pièce est vue au comptoir, et le livre en garde la nature, le numéro, la date et l'autorité.
2. Quand la pièce manquait et qu'on la complète après le rachat, la copie est obligatoire : elle prouve que la pièce a bien été vue depuis. La pièce et sa copie s'ajoutent en mention datée ; la ligne d'origine ne change pas.

**Ce que PILIQI fait**

- Un bouton « Copie de la pièce » (photo ou PDF) dans l'inscription et dans « Compléter la pièce d'identité ».
- Dans le livre, la ligne montre « Ajoutée en mention le … » et un lien vers la copie ; la fiche du rachat les reprend.
- Seuls la société et son cabinet voient la copie. Elle n'entre ni dans le ZIP du cabinet ni dans le PDF « Présenter le livre », et elle s'efface avec la ligne du livre.

**Ce sur quoi repose la décision (à confirmer)**

- Le code pénal (art. R. 321-3) demande les références de la pièce, pas sa copie.
- Une copie de pièce d'identité est une donnée sensible : on ne la garde que si elle sert, ici pour prouver un ajout fait après coup.

**Questions au professionnel**

- Garder une copie au comptoir, même facultative, est-il permis, ou vaut-il mieux l'interdire et ne garder que les références ?
- Pour une pièce complétée après coup, la copie suffit-elle, ou faut-il aussi une mention signée par le vendeur ?
- Combien de temps garder la copie : autant que la ligne du livre, ou moins ?

**État.** Décision prise et appliquée dans la maquette (version 31). Réponse d'un professionnel : en attente.
