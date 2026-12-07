---
paths:
  - "app/Domain/Achats/**"
  - "app/Domain/Stock/**"
  - "tests/Feature/Achats/**"
  - "tests/Feature/Stock/**"
  - "**/*{Achat,Stock,Inventaire,Mouvement,Cmup,Fournisseur,Ajustement,Monaco}*"
  - "**/*{Achat,Stock,Inventaire,Mouvement,Cmup,Fournisseur,Ajustement,Monaco}*/**"
---
# Achats et stock

Décisions de l'éditeur : elles s'appliquent à tout le code ; une nouvelle décision de ce thème s'ajoute ici, courte et claire, sans la discussion qui l'a amenée.

## Décisions de l'éditeur

- Rachat à un particulier payé en espèces (livre de police, décision du 07/12/2026) : l'argent sort de la caisse ouverte de la personne qui inscrit le rachat, par une sortie justifiée par ce rachat et comptée à la fermeture ; sans caisse ouverte, le rachat ne se paie pas en espèces.
- Achats et stock : seule une société « Commerce ou atelier » a des produits.
  - Un produit y naît seulement de la validation d'une facture d'achat ou d'un inventaire d'ouverture (stock existant au démarrage d'un établissement, avec son coût unitaire HT), qui exige aussi le droit de créer des produits ; aucun écran ni aucun autre code ne crée un produit autrement.
  - Seules les marchandises revendues s'enregistrent en facture d'achat. Les frais de la société (loyer, énergie, honoraires, fournitures…) entrent par la page des charges (voir « Charges et TVA »), ne deviennent jamais un achat de marchandises, ne créent jamais de produit et ne touchent jamais le stock ; les matières premières attendent les factures reçues de l'étape 2 et la comptabilité de l'étape 5.
  - Une facture d'achat ou un avoir fournisseur saisi à la main porte la pièce du fournisseur (PDF ou photo), jointe à la saisie, conservée comme un document et jamais retirée après la validation, et la date de la facture du fournisseur ; sans elle, il se valide mais reste marqué « pièce du fournisseur manquante » dans « À faire » jusqu'à ce qu'elle soit jointe. Un achat reçu par l'API ou par la plateforme agréée n'en exige pas.
  - Le fournisseur d'un achat est un fournisseur de la société ; un fournisseur nouveau créé à la saisie devient celui de la société (voir « Clients, produits, fournisseurs »).
  - Créer une facture d'achat exige aussi « Factures d'achat : voir ».
  - Un inventaire d'ouverture se saisit et se valide jusqu'à la première vente de l'établissement, par une personne autorisée à valider les achats et à créer des produits ; sa validation crée ses produits, entre leur stock au coût saisi, sans TVA ni fournisseur, et s'inscrit au journal d'audit.
  - Un produit se modifie ensuite dans « Produits », sauf son fournisseur et ses données d'achat (coût moyen, quantités reçues), que seuls les achats, les retours et les inventaires font évoluer. Le fournisseur d'un produit est celui de son dernier achat validé, même saisi à la main. Modifier une facture d'achat validée exige l'autorisation de valider.
  - Une facture d'achat et un inventaire d'ouverture n'ont qu'une ligne par produit :
    - choisir de nouveau un produit ajoute sa quantité à sa ligne ;
    - quand le fournisseur facture le même produit à deux prix (10 câbles à 4,00 € HT et 2 offerts), la ligne compte la quantité totale au prix moyen, ce que l'écran dit, et l'écart d'un centime possible avec la facture du fournisseur est accepté ;
    - PILIQI refuse, quel que soit l'écran ou l'API, un achat ou un inventaire qui porte deux lignes du même produit ;
    - à l'étape 2, deux lignes du même produit d'une facture reçue se réunissent en une ou passent en saisie manuelle, à trancher au lot de cette étape.
  - Un avoir fournisseur se crée à la main, depuis le menu « Avoirs fournisseur » ou depuis la fiche d'une facture d'achat (les avoirs reçus par la plateforme agréée ou par l'API y viendront aussi) :
    - il ne porte que des lignes d'une facture d'achat validée de l'établissement, chacune liée à sa ligne d'achat, dans la limite de ce qui reste retournable et en stock ;
    - il garde le n° de l'avoir du fournisseur, que l'écran demande, avec un avertissement sans refus quand il manque ;
    - il ne modifie jamais la facture d'achat et s'inscrit au journal d'audit ; la fiche de la facture d'achat montre sous chaque ligne, en orange, ce qui en a été retourné et par quel avoir.
  - Un retour au fournisseur sort au coût de la ligne d'achat retournée et recalcule le coût moyen ; la valeur d'un stock ne descend jamais sous 0 €.
  - Le grand livre du stock est en ajout seul et le stock d'un produit en est la somme, tenue par la base : chaque mouvement désigne le document de son établissement qui le justifie (vente émise, avoir émis, facture d'achat ou inventaire d'ouverture validé, avoir fournisseur émis, cession), dans la limite de ses lignes, au nom de qui a fait ce document ; la base refuse tout autre mouvement et toute autre écriture du stock.
  - La vérification d'intégrité de chaque nuit rapproche le stock, le coût moyen et le fournisseur de chaque produit de son grand livre et des achats. Un écart entre le stock d'un produit et son grand livre, ou un achat validé sans trace au journal d'audit, qu'elle trouve, prévient l'éditeur et le propriétaire de la société, sans rien bloquer.
  - Une vente au-delà du stock disponible est refusée, sauf pour une personne autorisée à « vendre sans stock » dans cet établissement :
    - les responsables de l'établissement le sont toujours ; le propriétaire, qui ne vend pas, ne l'est jamais ; pour les autres, cette autorisation n'est jamais précochée, et un cabinet lié ne l'a jamais ;
    - cette personne voit un avertissement avant de valider, qui se renouvelle si le stock a encore baissé ; une alerte de stock part, et la quantité négative reste visible jusqu'à sa régularisation par un achat, une réception ou un inventaire ;
    - ces ventes sont journalisées, et des ventes simultanées respectent ces règles sans jamais rendre le stock incohérent.
  - Un ajustement du stock à la main (casse, perte, comptage) passe toujours par un document numéroté (fiche de comptage ou de casse) avec son motif, validé par le propriétaire, un responsable de l'établissement ou un compte à qui l'autorisation « ajuster le stock » est cochée ; un compte du cabinet lié seulement pour un inventaire de comptage, si le client lui accorde les inventaires. D'ici l'étape 7, la base refuse tout ajustement sans document.
  - Un achat auprès d'un fournisseur établi à Monaco suit la TVA française, sans autoliquidation ; il se déclare dans l'e-reporting des achats, quel que soit le canal de la facture, sauf des biens déjà entreposés en France.
  - Une facture d'achat porte le numéro de la séquence de l'établissement, donné à sa validation, et le numéro d'origine du fournisseur.
  - Une facture d'achat fige à sa validation l'identité de son fournisseur (nom, SIRET, n° de TVA, adresse et pays) : ses PDF, récapitulatifs, téléchargements et déclarations la lisent là, jamais sur la fiche, qu'une modification ne réécrit donc jamais sur un achat validé ; un avoir fournisseur reprend celle de sa facture d'achat.
  - Une facture d'achat reçue automatiquement ne se modifie jamais ; un produit qui en vient garde ce que son fournisseur en dit, son prix de vente, sa TVA et son suivi du stock restant modifiables.
