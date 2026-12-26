---
paths:
  - "**/*{Piece,Fichier,Antivirus,Upload}*"
  - "**/*{Piece,Fichier,Antivirus,Upload}*/**"
  - "app/Domain/Fichiers/**"
  - "app/Integrations/Antivirus/**"
  - "**/*{PlaceDocuments,PlaceDesDocuments}*"
  - "**/*{PlaceDocuments,PlaceDesDocuments}*/**"
---

# Fichiers reçus et place des documents déposés

Fichier commun des fichiers reçus (contrôles, antivirus, HEIC, photo sans métadonnées, PDF d’une photo de facture papier, attente hors de toute pièce, refus et leur raison) et de la place des documents déposés (ce qui compte, place comprise de 1 Go, contrôle dans la transaction de l’envoi, refus faute de place, alertes, place à la fermeture, à la cession et au départ, cabinet, tests) : emails-audit-fichiers.md:83-106 et :124, place-des-documents.md:12-26 hors :22. La table place_documents est à societe/abonnement, qui en tient la page ; chaque partie qui reçoit un fichier appelle les actions de ce fichier. Sans bouton.

## Boutons qui l’ouvrent

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Joindre la facture | C23 | Fenêtre de la page de l’achat : joint la facture, recopie son numéro, sa date et ses montants, corrige le coût et compte sa place ; sans place, rien ne s’enregistre (action de `etablissement/factures-d-achat`). | `factures_achat`, `lignes_achat`, `taux_factures_achat`, `pieces_fournisseur`, `mouvements_stock`, `produits`, `totaux_stock_jour`, `totaux_achats_jour`, `totaux_a_payer`, `totaux_pieces_jour`, `place_documents`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer` | achats-et-stock.md:28, place-des-documents.md:13, place-des-documents.md:16 |
| Enregistrer (à valider) | C23b | Fenêtre de la page des charges : crée la charge « à valider » avec ses lignes et sa pièce, et compte sa place ; sans place, rien ne s’enregistre (action de `societe/charges`). | `charges`, `lignes_de_charge`, `pieces_de_charge`, `fichiers_en_controle_societe`, `place_documents` | charges-et-tva.md:29, charges-et-tva.md:44, place-des-documents.md:13, place-des-documents.md:16 |

### Sans effet

- Créer un avoir fournisseur
- Retourner ce produit
- Ajouter « Stockage »
- Ajouter un autre taux

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| C23 | `images-module-1d/images-module-24-C23-depot-refuse-place-pleine` | Facture d’achat ACH-LY2-2028-000004 ; Facture d’achat ; Produits reçus ; TVA par taux ; Totaux |
| C23b | `images-module-1d/images-module-24-C23b-depot-refuse-place-pleine-espace-de-la-societe` | Charges ; Charges de janvier 2028 |

## Boutons qui ouvrent


## Mène à

- `etablissement/factures-d-achat` : « Annuler », « Créer un avoir fournisseur », « Factures d’achat », « Fermer », « Joindre la facture », « Retourner ce produit »
- `societe/abonnement` : « Ajouter « Stockage » »
- `societe/charges` : « Annuler », « Fermer »

## Tables

- Aucune à elle.

## Lot

- aucun

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/conservation`, `commun/outillage`, `commun/organisation`, `commun/emails-audit-et-fichiers`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fonctions-de-la-societe`

## Règles

<!-- RÈGLES -->
emails-audit-fichiers.md:83
emails-audit-fichiers.md:84
emails-audit-fichiers.md:85
emails-audit-fichiers.md:86
emails-audit-fichiers.md:87
emails-audit-fichiers.md:88
emails-audit-fichiers.md:89
emails-audit-fichiers.md:90
emails-audit-fichiers.md:91
emails-audit-fichiers.md:92
emails-audit-fichiers.md:93
emails-audit-fichiers.md:94
emails-audit-fichiers.md:95
emails-audit-fichiers.md:96
emails-audit-fichiers.md:97
emails-audit-fichiers.md:98
emails-audit-fichiers.md:99
emails-audit-fichiers.md:100
emails-audit-fichiers.md:101
emails-audit-fichiers.md:102
emails-audit-fichiers.md:103
emails-audit-fichiers.md:104
emails-audit-fichiers.md:105
emails-audit-fichiers.md:106
emails-audit-fichiers.md:124
place-des-documents.md:12
place-des-documents.md:13
place-des-documents.md:14
place-des-documents.md:15
place-des-documents.md:16
place-des-documents.md:17
place-des-documents.md:18
place-des-documents.md:19
place-des-documents.md:20
place-des-documents.md:21
place-des-documents.md:23
place-des-documents.md:24
place-des-documents.md:25
place-des-documents.md:26
