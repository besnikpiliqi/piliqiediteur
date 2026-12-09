---
paths:
  - "app/Domain/Catalogue/**"
  - "app/Domain/Contacts/**"
  - "app/Domain/Recherche/**"
  - "tests/Feature/Catalogue/**"
  - "tests/Feature/Contacts/**"
  - "tests/Feature/Recherche/**"
  - "**/*{Client,Produit,Fournisseur,Prestation,Recherche}*"
  - "**/*{Client,Produit,Fournisseur,Prestation,Recherche}*/**"
---
# Clients, produits, fournisseurs

Décisions de l'éditeur : elles s'appliquent à tout le code ; une nouvelle décision de ce thème s'ajoute ici, courte et claire, sans la discussion qui l'a amenée.

## Décisions de l'éditeur

- Clients, produits, fournisseurs : un client professionnel établi en France a un SIREN (9 chiffres, ou son SIRET de 14 chiffres) ; un client établi à l'étranger, un n° de TVA ou un autre identifiant.
  - Le mode de paiement préféré d'un client est présélectionné à l'encaissement.
  - Dans un établissement de Saint-Martin, la fiche d'un client professionnel garde son numéro d'identification TGCA et, s'il le donne, son engagement daté de comptabiliser en stock les biens qu'il achète, en ajout seul, chaque engagement avec sa date et qui l'a noté ; une ligne « stock » sans TGCA ne se vend qu'à un client qui a les deux (voir « Territoires et ventes hors de France »).
  - Une fiche ne se supprime pas : elle s'archive, n'est plus proposée, reste lisible sur les anciens documents et se restaure.
    - Un service ne s'archive pas : « Proposé à la caisse », décoché, le retire de la caisse et des ventes ; il reste sur ses documents et s'y remet en le recochant ; il n'a ni stock ni achat.
    - Un produit d'occasion vendu ne s'archive pas : son stock à 0 le sort des produits à vendre (voir « Achats et stock »).
  - Article fabriqué ou préparé par l'entreprise (pain, plat, meuble, panier de légumes ; décision du 08/12/2026) :
    - tout établissement en crée au catalogue, à côté des produits et des services, par qui gère le catalogue de l'établissement (l'autorisation se règle dans « Comptes et équipe ») ;
    - il se vend à son prix TTC et au taux de sa fiche, saisis à sa création et modifiables ensuite, sans barème, sans fournisseur, sans achat ni coût moyen ;
    - sa vente est une livraison de biens, sauf, dans un établissement « Restauration », une vente « Sur place », qui est une prestation de services de restauration, comme l'impose la loi (voir « Prix et TVA des ventes », « Biens et services ») ;
    - il n'a jamais de stock : la base refuse tout mouvement de stock pour lui (voir « Achats et stock ») ;
    - sa référence suit la règle des références des produits, et sa fiche s'archive et se restaure comme celle d'un produit.
  - Dans un établissement qui a coché « Restauration », chaque produit et chaque article fabriqué a deux taux, sur place et à emporter, que PILIQI propose et que la fiche garde une fois confirmés (voir « Prix et TVA des ventes ») ; un menu à prix unique qui mêle plusieurs taux garde sur sa fiche ses composants et leur prix TTC à la carte, sans lesquels il ne se vend pas.
  - Dans un établissement qui a coché « Chantiers », la fiche d'un service porte la case « Travaux dans un logement », recopiée sur chaque ligne qui le vend (voir « Prix et TVA des ventes », « Taux de TVA »).
  - PILIQI ne vend ni carte cadeau ni bon d'achat, pas même comme un produit ordinaire : aucun produit, aucun mode de paiement ni aucun écran ne sert à en vendre ou à en encaisser, et la maquette, la démonstration et les données d'exemple n'en montrent aucun ; le seul bon est le bon d'avoir d'un retour (voir « Paiements et avoirs, demandes répétées ») (décision du 12/10/2026).
  - Le client comptoir :
    - ne s'archive jamais ;
    - n'apparaît ni dans la liste des clients ni dans leurs sélecteurs, ne se consulte ni ne se modifie ;
    - reste « Client comptoir » sur ses tickets et ses avoirs, et ses avoirs sont des bons d'avoir, jamais un crédit du client, sauf l'avoir d'annulation d'un ticket transformé en facture, dont le crédit règle cette seule facture (voir « Documents de vente », « Transformer un ticket en facture ») ;
    - anonyme, il ne se relance jamais : « Relancer » ne s'offre sur aucun de ses tickets et la relance est refusée, même par une requête forgée, « Envoyer par e-mail » restant possible pour un ticket donné au client présent.
  - Les relances automatiques ne partent qu'aux clients professionnels, sauf si l'établissement coche « Relancer aussi les particuliers » (Paramètres de l'établissement, avec les relances, chaque changement inscrit au journal d'audit).
    - « Relancer », à la main, reste possible pour un client particulier qui a une adresse e-mail.
    - Une relance à un particulier, à la main ou automatique, ne parle jamais de pénalités de retard ni de l'indemnité forfaitaire de 40 €.
  - Les recherches ignorent la casse et les accents (« creme » trouve « Crème »).
  - Une référence produit est unique dans l'établissement sans tenir compte de la casse (« ABC » et « abc » sont la même référence) et s'enregistre telle que saisie. Elle est facultative : quand elle manque, y compris pour un produit reçu par l'API, elle se génère comme une séquence de l'établissement, sans code d'établissement ni année.
    - Une forme de référence est réservée aux numéros des objets d'occasion nés du livre de police : toute autre référence qui la prend, saisie ou reçue par l'API, est refusée.
  - Un produit se cherche aussi par son code-barres scanné.
  - Quand la liste des produits montre une marge HT, celle d'un objet d'occasion au régime de la marge se calcule depuis sa marge (prix de vente TTC moins prix d'achat, moins la TVA de cette marge), jamais depuis un prix de vente HT.
  - Toute l'équipe qui en a le droit crée un client depuis la vente, dans une fenêtre, sans la quitter.
  - Fournisseurs : un fournisseur facture la société, qui fait livrer l'achat à l'un de ses établissements ; il appartient donc à la société (`BelongsToSociete`), jamais à un établissement, et se propose de lui-même dans chacun de ses établissements.
    - Toute personne autorisée à gérer les fournisseurs dans un établissement crée la fiche, y compris à la saisie d'un achat, et la modifie, pour toute la société ; elle ne l'archive ni ne la restaure jamais. Chaque création, modification, archivage et restauration s'inscrit au journal d'audit.
    - Dans un établissement, modifier une fiche de fournisseur exige aussi « Fournisseurs : voir ».
      - Cocher « Fournisseurs : modifier » coche aussi « Fournisseurs : voir », et l'enregistrement des autorisations refuse la première case sans la seconde.
    - La page « Fournisseurs » de l'espace de la société, pour le propriétaire et l'administrateur coché « Gérer les fournisseurs de la société », crée, modifie, archive et restaure les fiches ; elle montre les achats et avoirs de chaque établissement, ceux des seuls établissements de sa portée pour un administrateur. Seule elle archive et restaure.
    - Un fournisseur archivé n'est plus proposé dans aucun établissement ni montré dans leur panneau, et reste modifiable dans l'espace de la société ; un achat en brouillon chez lui ne se valide plus avant sa restauration, avec une alerte claire qui ne nomme personne.
    - Le SIRET d'un fournisseur est unique dans la société.
    - Un SIRET déjà pris dans la société est refusé dans un établissement avec « Ce SIRET est déjà celui d'un autre fournisseur de la société, peut-être archivé : demandez à la société de le restaurer. »
      - Dans l'espace de la société, le même refus dit « Ce SIRET est déjà celui d'un autre fournisseur de la société, peut-être archivé : affichez les fournisseurs archivés pour le restaurer. »
    - La colonne « Créée dans » de la page de la société écrit « La société » pour une fiche créée dans l'espace de la société et, pour un administrateur, « — » pour une fiche créée dans un établissement hors de sa portée, qu'aucun écran ne nomme ; la phrase grise de la fiche ne dit, pour lui, rien d'une écriture faite dans un établissement hors de sa portée (ni cet établissement, ni son auteur, ni sa date).
    - Dans un établissement, la fiche d'un fournisseur montre son identité et les seuls achats et avoirs fournisseur de cet établissement, sans l'auteur ni l'établissement de sa création ou de sa dernière modification : rien ne dit qu'un autre établissement achète chez lui.
    - Les produits, leur stock, leur coût moyen et leur prix de vente restent ceux de chaque établissement.
    - Une société dont aucun établissement n'a coché « Revente d'articles » n'achète aucune marchandise et n'a aucune fiche de fournisseur ; ses fiches naissent avec les achats de son premier établissement qui la coche.
