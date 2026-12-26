---
paths:
  - "app/Domain/Achats/**/*Commande*"
  - "app/Filament/App/**/*Commande*"
  - "app/Policies/*Commande*"
  - "tests/**/*Commande*"
  - "database/migrations/*_create_commandes_fournisseur_table.php"
  - "database/migrations/*_create_lignes_commande_table.php"
---

# Commandes aux fournisseurs

Commandes aux fournisseurs (série « BC ») : nouvelle commande, proposition depuis le stock bas, commande reprise dans une facture d’achat.

## Boutons qui l’ouvrent

- « Commandes » (page hors menu) : Bouton de la page « Factures d’achat » (`boutons-par-ecran.tsv`) ; selon les autorisations d’établissement cochées (« Comptes et équipe »).

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Enregistrer le brouillon | N5.12, N5.13 | Enregistre la commande en brouillon avec ses lignes. | `commandes_fournisseur`, `lignes_commande` | ACS113 |
| Envoyer la commande | N5.12, N5.13, N5.14 | Numérote la commande, garde son PDF et l’envoie par e-mail au fournisseur. | `commandes_fournisseur`, `lignes_commande`, `sequences_documents` | ACS113 |
| Annuler la commande | N5.14 | Confirmée, annule la commande. | `commandes_fournisseur` | ACS113 |
| Créer | N5.15 | Enregistre en brouillon la facture d’achat remplie de la commande (action de `etablissement/factures-d-achat`). | `factures_achat`, `lignes_achat`, `taux_factures_achat` | ACS113 |

### Sans effet

- Proposer depuis le stock bas
- Retirer
- Ajouter à la commande
- Télécharger le PDF
- Modifier
- Reprendre une commande
- Ajouter le lot
- Reprendre la commande

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N5.11 | `images-module-05/N5.11-commandes`, `images-module-05/N5.11-commandes-refus-vendeur`, `images-module-05/N5.11-commandes-vide` | Commandes |
| N5.12 | `images-module-05/N5.12-nouvelle-commande`, `images-module-05/N5.12-nouvelle-commande-refus-sans-fournisseur`, `images-module-05/N5.12-nouvelle-commande-vide` | Nouvelle commande ; Commande au fournisseur ; Produits commandés |
| N5.13 | `images-module-05/N5.13-proposer-depuis-le-stock-bas`, `images-module-05/N5.13-proposer-depuis-le-stock-bas-vide` | Nouvelle commande ; Commande au fournisseur ; Produits commandés |
| N5.14 | `images-module-05/N5.14-commande`, `images-module-05/N5.14-commande-brouillon`, `images-module-05/N5.14-commande-refus-annuler` | Commande BC-MTR-2027-000001 ; Commande au fournisseur ; Produits commandés ; Brouillon de commande |
| N5.15 | `images-module-05/N5.15-reprendre-une-commande`, `images-module-05/N5.15-reprendre-une-commande-quantite-au-dessus`, `images-module-05/N5.15-reprendre-une-commande-vide` | Nouvelle facture d’achat ; Facture du fournisseur ; Produits reçus ; TVA par taux |

## Boutons qui ouvrent

- « Nouvelle commande » (N5.11) : N5.12 · Nouvelle commande
- « Voir BC-MTR-2027-000001 » (N5.11) : N5.14 · Commande BC-MTR-2027-000001
- « En savoir plus : le lot d’occasion » (N5.15)

## Mène à

- `etablissement/factures-d-achat` : « Ajouter le lot », « Ajouter à la commande », « Annuler », « Créer », « Factures d’achat », « Fermer »
- `etablissement/inventaire-d-ouverture` : « Enregistrer le brouillon »
- `etablissement/postes-reconnus` : « Retirer »
- `etablissement/produits` : « Annuler », « Annuler la commande », « Modifier »
- `etablissement/telecharger-les-documents` : « Télécharger le PDF »

## Tables

- `commandes_fournisseur` : commande préparée pour un fournisseur puis envoyée par e-mail, suivie jusqu'à sa réception par les achats validés ; elle ne fait ni stock, ni TVA, ni écriture, ni total.
- `lignes_commande` : ligne d'une commande à un fournisseur : un produit suivi en stock ou un texte libre, sa quantité, son prix indicatif et ce que les achats validés en ont reçu.

## Lot

- L93

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/outillage`, `commun/organisation`, `commun/demandes-repetees`, `commun/lecture-seule-et-fermeture`, `commun/stock`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

### Achats et stock

- Achats et stock (ACS21) :
  - [ACS113] Commande au fournisseur : dans un établissement « Revente d'articles », qui peut créer une facture d'achat prépare une commande, donnée de l'établissement (`BelongsToEtablissement`) désignée par son uuid : un fournisseur de la société, visé par (societe_id, fournisseur_id), des lignes de produits visés par (etablissement_id, produit_id) ou libres, leurs quantités et un PU HT indicatif ; « Proposer depuis le stock bas », dans le forfait (voir « Abonnements, forfait et fonctions »), propose, pour chaque produit suivi en stock, ni archivé ni d'occasion, qui a ce fournisseur (celui de son dernier achat validé), ses ventes des 28 jours qui finissent la veille, lues dans `totaux_produits_jour`, plus son seuil, moins son stock et ses quantités commandées non reçues, si c'est positif ; l'envoi, refusé pour un fournisseur archivé, lui donne un numéro de la série « BC » de l'établissement et de l'année, garde son PDF dix ans et part par e-mail ; elle est brouillon, envoyée, reçue en partie, reçue ou annulée, selon les quantités que reprennent les achats validés, et ne fait ni stock, ni TVA, ni écriture, ni total ; elle s'annule tant que rien n'en est reçu, sans qu'aucun e-mail parte au fournisseur ; « Reprendre une commande » remplit une facture d'achat de ses lignes non reçues, chaque ligne d'achat visant la sienne par (etablissement_id, ligne_commande_id), et recopie son numéro dans le champ du bon de commande ; ses tables sont contrôlées par `app:verifier-isolation` (décision de Claude, option recommandée).
