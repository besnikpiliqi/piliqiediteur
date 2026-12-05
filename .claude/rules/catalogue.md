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

Décisions de l'éditeur reprises mot pour mot de CLAUDE.md : elles s'appliquent à tout le code et ne se reformulent jamais ; une nouvelle décision de ce thème s'ajoute ici.

## Décisions de l'éditeur

- Clients, produits, fournisseurs : un client professionnel établi en France a un SIREN (9 chiffres, ou son SIRET de 14 chiffres) ; un client établi à l'étranger, un n° de TVA ou un autre identifiant. Son mode de paiement préféré est présélectionné à l'encaissement. Une fiche ne se supprime pas : elle s'archive, n'est plus proposée, reste lisible sur les anciens documents et se restaure. Le client comptoir ne s'archive jamais ; il n'apparaît ni dans la liste des clients ni dans leurs sélecteurs, ne se consulte ni ne se modifie, reste « Client comptoir » sur ses tickets et ses avoirs, et ses avoirs sont des bons d'avoir, jamais un crédit du client ; anonyme, il ne se relance jamais : « Relancer » ne s'offre sur aucun de ses tickets et la relance est refusée, même par une requête forgée, « Envoyer par e-mail » restant possible pour un ticket donné au client présent (décision de Claude du 13/11/2026). Les relances automatiques ne partent qu'aux clients professionnels, sauf si le magasin coche « Relancer aussi les particuliers » (Paramètres du magasin, avec les relances, chaque changement inscrit au journal d'audit) ; « Relancer », à la main, reste possible pour un client particulier qui a une adresse e-mail, et une relance à un particulier, à la main ou automatique, ne parle jamais de pénalités de retard ni de l'indemnité forfaitaire de 40 € (décision de l'éditeur du 14/11/2026). Les recherches ignorent la casse et les accents (« creme » trouve « Crème »). Une référence produit est unique dans le magasin sans tenir compte de la casse (« ABC » et « abc » sont la même référence) et s'enregistre telle que saisie. La référence d'un produit est facultative ; quand elle manque, y compris pour un produit reçu par l'API, elle se génère comme une séquence du magasin, sans code de magasin ni année. Un produit se cherche aussi par son code-barres scanné. Toute l'équipe qui en a le droit crée un client depuis la vente, dans une fenêtre, sans la quitter.
