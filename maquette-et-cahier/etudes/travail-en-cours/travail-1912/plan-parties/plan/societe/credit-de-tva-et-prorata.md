---
paths:
  - "app/Domain/Tva/**/CreditDeTva*"
  - "app/Domain/Tva/**/Prorata*"
  - "app/Domain/Tva/**/RemboursementCreditTva*"
  - "app/Filament/Societe/**/CreditDeTva*"
  - "app/Filament/Societe/**/Prorata*"
  - "tests/**/CreditDeTva*"
  - "tests/**/Prorata*"
  - "database/migrations/*_create_credits_de_tva_table.php"
  - "database/migrations/*_create_prorata_deduction_table.php"
  - "database/migrations/*_create_remboursements_credit_tva_table.php"
---

# Crédit de TVA et prorata

Société mixte et prorata de déduction, report du crédit de TVA et demandes de remboursement, crédit de TVA de départ et sa vérification.

## Boutons qui l’ouvrent

- « Crédit de TVA, remboursement et prorata (depuis « TVA ») » (page hors menu) : Qui voit la TVA de la société : propriétaire, administrateur de tous les établissements et, dans le dossier, le comptable
- « Indiquer mon crédit de TVA de départ » (page hors menu) : Propriétaire et comptable qui voit la TVA de la société, aussi depuis l’administration de la société d’un cabinet

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Noter la décision | N10.2 | La fenêtre, avec la double authentification, note la décision du service des impôts sur la demande de remboursement, avec ses parts. | `remboursements_credit_tva`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `fichiers_en_controle_societe`, `declarations_fiscales` | prorata-et-credit-de-tva.md:32, prorata-et-credit-de-tva.md:33, comptabilite.md:26 |
| Corriger avec un motif | N10.3 | La fenêtre corrige le prorata définitif avec un motif, et les régularisations se recalculent depuis lui. | `prorata_deduction`, `tva_collectee_des_cadeaux`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer` | prorata-et-credit-de-tva.md:18, comptabilite.md:58 |
| Enregistrer (crédit de départ) | N10.3, N17.1, N3.5, R13.1 | Enregistre le crédit de TVA de départ saisi ou modifié. | `credits_de_tva` | prorata-et-credit-de-tva.md:42, prorata-et-credit-de-tva.md:43, prorata-et-credit-de-tva.md:45 |
| Enregistrer (prorata prévisionnel) | N10.3, N17.1, N3.5, R13.1 | Enregistre les ventes prévues et le prorata prévisionnel de l’année. | `prorata_deduction` | prorata-et-credit-de-tva.md:17 |
| Donner mon accord | N17.1 | La fenêtre, avec la double authentification, donne l’accord du propriétaire sur la CA3 préparée, avec le compte et le montant de chaque télérèglement. | `declarations_fiscales` | declaration-de-tva.md:36, declaration-de-tva.md:48 |
| Poser une question | N17.1 | La fenêtre pose au comptable une question à la place de l’accord, avec la double authentification. | `declarations_fiscales` | declaration-de-tva.md:36 |
| Descendre | N3.5 | Descend une carte de graphique et garde l’ordre choisi. | `users` | tableau-de-bord.md:79 |
| Retirer | N3.5 | Retire une carte de graphique et garde le choix. | `users` | tableau-de-bord.md:79 |
| Monter | N3.5 | Monte une carte de graphique et garde l’ordre choisi. | `users` | tableau-de-bord.md:79 |
| Confirmer le prorata définitif | N10.3 | Confirme le prorata définitif : chaque ligne mixte de l’année reçoit sa régularisation. | `prorata_deduction`, `tva_collectee_des_cadeaux`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer` | prorata-et-credit-de-tva.md:18, comptabilite.md:58 |
| Le dire non représentatif | N10.3 | Dit le prorata de l’année précédente non représentatif : le prévisionnel s’applique. | `prorata_deduction` | prorata-et-credit-de-tva.md:17 |
| Enregistrer la correction | N10.3 | Dans la fenêtre de « Corriger avec un motif », enregistre le prorata corrigé. | `prorata_deduction`, `tva_collectee_des_cadeaux`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer` | prorata-et-credit-de-tva.md:18, comptabilite.md:58 |

### Sans effet

- Choisir le régime de TVA
- Télécharger
- Télécharger le détail
- Modifier
- Saisir le prévisionnel
- Indiquer mon crédit de TVA
- Saisir
- Saisir le code du courrier recommandé
- Ajouter un établissement
- Ajouter votre équipe
- Modifier mon crédit de TVA
- Connecter

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N10.2 | `images-module-10/N10.2-aucune-demande`, `images-module-10/N10.2-decision-notee`, `images-module-10/N10.2-fenetre-noter-la-decision`, `images-module-10/N10.2-fenetre-parts-differentes`, `images-module-10/N10.2-fenetre-periode-sans-la-part`, `images-module-10/N10.2-janvier-credit-de-l-annee`, `images-module-10/N10.2-remboursement-demande`, `images-module-10/N10.2-remboursement-sous-le-seuil`, `images-module-10/N10.2-societe-suspendue` | Remboursement du crédit de TVA ; La demande ; La décision notée ; Historique |
| N10.3 | `images-module-10/N10.3-fenetre-corriger-avec-un-motif`, `images-module-10/N10.3-fenetre-modifier-credit-tva-depart`, `images-module-10/N10.3-fenetre-modifier-credit-tva-depart-apres`, `images-module-10/N10.3-fenetre-previsionnel`, `images-module-10/N10.3-immobilisations`, `images-module-10/N10.3-prorata-definitif-a-confirmer`, `images-module-10/N10.3-prorata-en-cours`, `images-module-10/N10.3-prorata-premiere-annee`, `images-module-10/N10.3-prorata-regularisation-en-baisse` | TVA ; Prorata définitif de 2027 ; TVA de novembre 2027 · CA3 ; Déclaration CA3 · calculée en direct depuis la comptabilité ; Comment ce montant est calculé ; Règles appliquées ; Votre crédit de TVA ;… |
| N17.1 | `images-module-17/N17.1-saisie-ou-modification-credit-tva-societe-son-pr`, `images-module-17/N17.1-saisie-ou-modification-credit-tva-societe-son-pr-apres` | TVA ; TVA de novembre 2027 · CA3 ; Déclaration CA3 · calculée en direct depuis la comptabilité ; Comment ce montant est calculé ; Règles appliquées ; Votre crédit de TVA ; Déclarations de TVA 2027 |
| N3.5 | `images-module-03/N3.5-saisie-ou-modification-credit-tva-depart-societe`, `images-module-03/N3.5-saisie-ou-modification-credit-tva-depart-societe-apres` | LEBRUN MOBILE ; Bonjour N. Lebrun ; À faire ; Vos premières étapes ; Chiffre d’affaires HT par mois ; TVA à payer par mois (estimation) ; Chiffre d’affaires par établissement ; Vérification de la soc… |
| R13.1 | `images-module-13/R13.1-credit-de-tva-de-depart-societe-du-cabinet`, `images-module-13/R13.1-credit-de-tva-de-depart-societe-du-cabinet-apres` | Cabinet Exemple ; Bonjour Claire D. ; À faire ; Vérification de la société ; Vos établissements |

## Boutons qui ouvrent

- « i » (N10.2)
- « Votre TVA avant PILIQI : avez-vous un crédit de TVA ? » (N3.5) : N3.5 · Indiquer mon crédit de TVA · PILIQI
- « Voir les chiffres » (N3.5)

## Mène à

- `acces/connexion` : « Déconnexion »
- `cabinet/accueil` : « Annuler », « Fermer »
- `cabinet/echanges` : « Poser une question »
- `etablissement/factures` : « 2 »
- `etablissement/tableau-de-bord` : « 2 brouillons de facture · 1 devis qui expire · 1 achat à valider · 1 pièce du fournisseur… »
- `societe/cabinet-comptable` : « Cabinet Exemple »
- `societe/comptes` : « Ajouter votre équipe »
- `societe/declaration-ca3` : « Annuler », « Donner mon accord », « Fermer », « TVA »
- `societe/etablissements` : « Ajouter un établissement »
- `societe/integrations` : « Connecter »
- `societe/tableau-de-bord` : « Annuler », « Fermer »
- `societe/tva` : « Annuler », « Fermer »
- `societe/verification` : « Saisir le code du courrier recommandé »

## Tables

- `credits_de_tva` : le crédit de TVA de départ, lu sur une déclaration que la société a déposée, d'où part la chaîne du report.
- `prorata_deduction` : le prorata de déduction d'une société mixte pour une année civile, prévisionnel puis définitif.
- `remboursements_credit_tva` : la demande de remboursement d'un crédit de TVA que porte la ligne 26 d'une déclaration, et la décision du service des impôts.

## Lot

- L35

## Fichiers communs

- `commun/isolation`, `commun/isolation-espace-de-la-societe`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/demandes-repetees`, `commun/ecritures-comptables`, `commun/versions-des-regles-fiscales`, `commun/organisation`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

<!-- RÈGLES -->
prorata-et-credit-de-tva.md:12
prorata-et-credit-de-tva.md:13
prorata-et-credit-de-tva.md:14
prorata-et-credit-de-tva.md:15
prorata-et-credit-de-tva.md:16
prorata-et-credit-de-tva.md:17
prorata-et-credit-de-tva.md:18
prorata-et-credit-de-tva.md:19
prorata-et-credit-de-tva.md:20
prorata-et-credit-de-tva.md:21
prorata-et-credit-de-tva.md:22
prorata-et-credit-de-tva.md:23
prorata-et-credit-de-tva.md:24
prorata-et-credit-de-tva.md:25
prorata-et-credit-de-tva.md:26
prorata-et-credit-de-tva.md:27
prorata-et-credit-de-tva.md:28
prorata-et-credit-de-tva.md:29
prorata-et-credit-de-tva.md:30
prorata-et-credit-de-tva.md:31
prorata-et-credit-de-tva.md:32
prorata-et-credit-de-tva.md:33
prorata-et-credit-de-tva.md:34
prorata-et-credit-de-tva.md:35
prorata-et-credit-de-tva.md:36
prorata-et-credit-de-tva.md:37
prorata-et-credit-de-tva.md:38
prorata-et-credit-de-tva.md:39
prorata-et-credit-de-tva.md:40
prorata-et-credit-de-tva.md:41
prorata-et-credit-de-tva.md:42
prorata-et-credit-de-tva.md:43
prorata-et-credit-de-tva.md:44
prorata-et-credit-de-tva.md:45
prorata-et-credit-de-tva.md:46
prorata-et-credit-de-tva.md:47
prorata-et-credit-de-tva.md:48
prorata-et-credit-de-tva.md:49
