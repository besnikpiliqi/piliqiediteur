---
paths:
  - "app/Domain/Achats/**/*AvoirFournisseur*"
  - "app/Domain/Stock/**/*AvoirFournisseur*"
  - "app/Filament/App/**/*AvoirFournisseur*"
  - "app/Policies/*AvoirFournisseur*"
  - "tests/**/*AvoirFournisseur*"
  - "database/migrations/*_create_avoirs_fournisseur_table.php"
  - "database/migrations/*_create_lignes_avoir_fournisseur_table.php"
---

# Avoirs fournisseur

Avoirs reçus des fournisseurs (route `avoirs-fournisseur`) : saisie sur une facture d’achat validée, et note d’avoir reçue ensuite.

## Boutons qui l’ouvrent

- « Avoirs fournisseur » (entrée de menu) : Menus de la maquette : propriétaire, administrateur, responsable, observateur. Accès : selon les autorisations d’établissement cochées (`comptes-et-equipe.md`).

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Enregistrer la note | N5.7 | Recopie sur l’avoir « Note d’avoir à recevoir » le numéro, la date, la pièce et les montants par taux de la note ; la TVA déductible baisse. | `avoirs_fournisseur`, `lignes_avoir_fournisseur`, `taux_factures_achat`, `pieces_fournisseur`, `factures_achat`, `totaux_a_payer`, `totaux_achats_jour`, `totaux_pieces_jour`, `place_documents`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `fichiers_en_controle` | achats-et-stock.md:51, prix-et-tva-des-achats.md:24, prix-et-tva-des-achats.md:25, comptabilite.md:26 |
| Émettre l’avoir | N5.3 | Émet l’avoir sur la facture d’achat choisie, au numéro de sa série : le stock rendu sort et la TVA déductible baisse, ou l’avoir attend la note du fournisseur. | `avoirs_fournisseur`, `lignes_avoir_fournisseur`, `taux_factures_achat`, `pieces_fournisseur`, `sequences_documents`, `mouvements_stock`, `produits`, `totaux_stock_jour`, `factures_achat`, `totaux_a_payer`, `totaux_achats_jour`, `totaux_pieces_jour`, `mentions_rachat`, `place_documents`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `fichiers_en_controle`, `livres_police` | achats-et-stock.md:48, achats-et-stock.md:49, achats-et-stock.md:51, achats-et-stock.md:53, achats-et-stock.md:60, prix-et-tva-des-achats.md:24, comptabilite.md:26 |
| Joindre la pièce | E20.3 | Joint la note du fournisseur à l’avoir, une fois les contrôles du fichier passés. | `fichiers_en_controle`, `pieces_fournisseur`, `totaux_pieces_jour`, `place_documents` | achats-et-stock.md:30, emails-audit-fichiers.md:102 |

### Sans effet

- Noter la note d’avoir
- Télécharger
- Ajouter un document
- Continuer

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E20.3 | `images-module-1d/images-module-20-E20.3-fiche-avoir-fournisseur-piece-et-documents-joints` | Avoir fournisseur AVF-MTR-2027-000008 ; Avoir fournisseur ; Pièce du fournisseur ; Documents joints ; Produits rendus ; Totaux |
| E26.5 | `images-module-26/E26.5-liste-avf-telephone` | Avoirs fournisseur |
| E5.7 | `images-module-1d/images-module-05-E5.7-fiche-avoir-a-recevoir`, `images-module-1d/images-module-05-E5.7-liste-avoirs-fournisseur` | Avoir fournisseur AVF-MTR-2027-000008 ; Avoir fournisseur ; Produits rendus ; Totaux ; Avoirs fournisseur |
| F5.10 | `images-module-05/F5.10-bouton-nouvel-avoir-fournisseur` | Avoirs fournisseur |
| N26.20 | `images-module-26/N26.20-avoirs-fournisseur-panneau-etablissement-vue-fon`, `images-module-26/N26.20-avoirs-fournisseur-panneau-etablissement-vue-s-h` | Avoirs fournisseur |
| N5.3 | `images-module-05/N5.3-aucune-facture`, `images-module-05/N5.3-avoir-avec-retour`, `images-module-05/N5.3-avoir-recherche`, `images-module-05/N5.3-avoir-sans-retour` | Avoirs fournisseur |
| N5.7 | `images-module-05/N5.7-note-davoir`, `images-module-05/N5.7-note-ecart`, `images-module-05/N5.7-note-mois-declare`, `images-module-05/N5.7-note-nette-de-taxe`, `images-module-05/N5.7-note-numero-deja-note` | Avoir fournisseur AVF-MTR-2027-000008 ; Avoir fournisseur ; Produits rendus ; Totaux |

## Boutons qui ouvrent

- « Avoirs fournisseur » (E20.3) : E5.7 · Avoir fournisseur AVF-MTR-2027-000008
- « Avoirs fournisseur 1 10,34 € à recevoir ou reçus » (E26.5)
- « Ce mois-ci 0 0,00 € » (E26.5)
- « Colonnes » (E26.5)
- « Numéro ↕ » (E26.5)
- « Facture d’achat ↕ » (E26.5)
- « Fournisseur ↕ » (E26.5)
- « N° avoir fournisseur ↕ » (E26.5)
- « TTC ↕ » (E26.5)
- « Motif ↕ » (E26.5)
- « Voir AVF-MTR-2027-000008 » (E26.5) : E5.7 · Avoir fournisseur AVF-MTR-2027-000008
- « Nouvel avoir fournisseur » (E5.7) : N5.3 · Avoirs fournisseur
- « Avoirs fournisseur 3 120,57 € à recevoir ou reçus » (E5.7)
- « Note d’avoir à recevoir 1 Le fournisseur n’a pas encore envoyé sa note » (E5.7)

## Mène à

- `etablissement/factures-d-achat` : « Ajouter un document »

## Tables

- `avoirs_fournisseur` : avoir d'un fournisseur sur une facture d'achat validée : il sort du stock ce qui est retourné et baisse la TVA déductible au mois de la note d'avoir.
- `lignes_avoir_fournisseur` : ce qu'un avoir fournisseur rend d'une ligne d'achat : une quantité, la part d'un lot pas encore inscrite au livre, ou un objet de ce lot ; la désignation, l'unité et le taux se lisent sur la ligne d'achat.

## Lot

- L18

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/outillage`, `commun/organisation`, `commun/demandes-repetees`, `commun/stock`, `commun/calcul-des-ventes`, `commun/lecture-seule-et-fermeture`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

<!-- RÈGLES -->
achats-et-stock.md:48
achats-et-stock.md:49
achats-et-stock.md:50
achats-et-stock.md:51
achats-et-stock.md:52
achats-et-stock.md:53
prix-et-tva-des-achats.md:24
prix-et-tva-des-achats.md:25
