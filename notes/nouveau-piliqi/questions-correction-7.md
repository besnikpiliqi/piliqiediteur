# Correction 7 : suites (09/12/2026)

Correction 7 fusionnée dans la maquette (61a48f2e).

## Écrans à faire accepter par l'éditeur (images à montrer avant de les faire)

1. G1, module 6 : le bouton « Transformer en facture » sur la fiche d'un ticket payé, avec ses messages de refus.
2. G1, module 6 : à la caisse, retrouver un ticket par son numéro pour le transformer.
3. G2, module 6 : le mode « Paiement en ligne » dans la liste des modes, le ticket Z, la clôture du jour et les grands totaux.
4. G2, module 19 : la page du lien de paiement qu'ouvre le client.
5. G10, module 6 : l'avertissement à l'avoir d'un ticket qui a un bordereau de détaxe, et la marque sur ce ticket.
6. G4 et G10, module 7 : noter une preuve (avec « Établie par ») et l'annuler, noter l'annulation d'un bordereau.
7. G6, module 5 : dans la saisie d'un achat, la nature, la date de la livraison, la monnaie, le taux et sa source, la TVA étrangère, la TVA saisie à la main et son motif.
8. G6, module 5 : sur la fiche d'un achat, la déclaration en douane, les frais d'approche et la régularisation de la TVA étrangère.
9. G6, module 5 : les listes « Dédouanement à compléter » et « TVA étrangère à régulariser ».
10. G9, module 10 : l'avoir d'un fournisseur rattaché à une charge.
11. Module 10 : la page TVA en lecture seule d'une société suspendue ou résiliée.

## Question posée à l'éditeur (sans attendre)

- Q5 : une facture de frais (transport, transitaire) qui couvre plusieurs achats de marchandises. Proposition par défaut : une facture de frais par achat. Sinon, la répartir sur plusieurs achats par une table de parts, au module 5.

## Tranché par Claude

- Q1 : au module 12, cocher « Objets d'occasion » (et « Revente d'articles ») pour PAR, MTR et LYN dans les données fictives.
- Q2 : un mot de passe vide reçoit « Le mot de passe est incorrect. ».
- Q3 : la comparaison de l'adresse aux propriétaires des autres sociétés est écrite dans `isolation-et-lectures.md`, section des unicités voulues (68ebed54).
- Q4 : l'avoir d'un fournisseur sur une charge est une nature `avoir_fournisseur` dans `charges`.
- Q6 : le ticket sur l'avoir et le ticket sur la facture née.
- Q7 : le taux de change en `bigint` de cent-millionièmes.
- Q8 : chaque module reprend les parties qui suivent ces règles (cahier/4 R10 à R20, écritures comptables, modules 11 à 18).
- Q9 : la mention de l'article du CIBS se fait avec la réponse sur la catégorie O.
- Q10 : un bordereau déjà visé ne s'annule pas.
- Q11 : la même source de taux que pour une acquisition.
- Q12 : tout paiement qui n'est pas en ligne a un auteur ; à vérifier au module 6.
- Q13 : la procédure de l'éditeur refuse de retirer un faux ticket Z qui a déjà des pièces, et dit pourquoi ; l'éditeur décide du cas.
