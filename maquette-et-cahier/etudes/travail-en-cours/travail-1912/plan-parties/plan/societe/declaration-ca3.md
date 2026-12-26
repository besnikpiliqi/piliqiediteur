---
paths:
  - "app/Domain/Tva/**/DeclarationCa3*"
  - "app/Domain/Tva/**/ValeurDeclaration*"
  - "app/Domain/Tva/**/AccordCa3*"
  - "app/Filament/Societe/**/DeclarationCa3*"
  - "app/Filament/Societe/**/Ca3*"
  - "tests/**/DeclarationCa3*"
  - "database/migrations/*_create_declarations_fiscales_table.php"
  - "database/migrations/*_create_valeurs_declaration_table.php"
---

# Déclaration de TVA (CA3)

Déclaration de TVA CA3 préparée depuis les montants enregistrés : lignes et cadres, régularisations, dépôt et paiement notés, rectificative, accord du propriétaire.

## Boutons qui l’ouvrent

- « Déclaration de TVA (depuis « TVA ») » (page hors menu) : Propriétaire, administrateur de tous les établissements en lecture, expert-comptable déclaré et équipe du dossier selon leur rôle

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Modifier | E10.3, E17.1, F10.1 | La fenêtre modifie ou indique le crédit de TVA de départ. | `credits_de_tva` | prorata-et-credit-de-tva.md:42, prorata-et-credit-de-tva.md:43 |
| Noter la CA3 | N10.1 | Note la CA3 déposée hors de PILIQI, avec la double authentification, et passe son écriture de liquidation. | `declarations_fiscales`, `valeurs_declaration`, `remboursements_credit_tva`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `fichiers_en_controle_societe` | declaration-de-tva.md:52, declaration-de-tva.md:53, declaration-de-tva.md:54, comptabilite.md:52 |
| Indiquer mon crédit de TVA | N17.8 | La fenêtre enregistre le crédit de TVA de la dernière déclaration. | `credits_de_tva` | prorata-et-credit-de-tva.md:42, prorata-et-credit-de-tva.md:45 |
| Poser une question | N17.8 | La fenêtre pose au comptable une question à la place de l’accord, avec la double authentification. | `declarations_fiscales` | declaration-de-tva.md:36 |
| Donner mon accord | N17.8 | La fenêtre, avec la double authentification, donne l’accord du propriétaire sur la CA3 préparée, avec le compte et le montant de chaque télérèglement. | `declarations_fiscales` | declaration-de-tva.md:36, declaration-de-tva.md:48 |
| Ajouter un compte | N17.8 | La fenêtre ajoute un compte de paiement des impôts, depuis l’accord. | `comptes_paiement_impots` | declaration-de-tva.md:47, declaration-de-tva.md:48 |

### Sans effet

- Noter une CA3

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E10.3 | `images-module-1d/images-module-10-E10.3-tva-copiee-du-cabinet`, `images-module-10/E10.3-tva-ecart-avec-la-note`, `images-module-1d/images-module-10-E10.3-tva-lignes-de-la-ca3`, `images-module-10/E10.3-tva-sans-cabinet` | TVA ; TVA de novembre 2027 · CA3 ; Déclaration CA3 · calculée en direct depuis la comptabilité ; Comment ce montant est calculé ; Règles appliquées ; Votre crédit de TVA ; Déclarations de TVA 2027 ;… |
| E17.1 | `images-module-1d/images-module-17-E17.1-tva-de-la-societe-ca3-notee-par-l-expert-comptable-declare` | TVA ; TVA du 4e trimestre 2027 · CA3 ; Déclaration CA3 · estimation de la période en cours ; Comment ce montant est calculé ; Règles appliquées ; Votre crédit de TVA ; Déclarations de TVA 2027 |
| F10.1 | `images-module-10/F10.1-tva-lignes-de-la-ca3-en-euros` | TVA ; TVA de novembre 2027 · CA3 ; Déclaration CA3 · calculée en direct depuis la comptabilité ; Comment ce montant est calculé ; Règles appliquées ; Votre crédit de TVA ; Déclarations de TVA 2027 |
| N10.1 | `images-module-10/N10.1-noter-une-ca3-credit`, `images-module-10/N10.1-noter-une-ca3-nouvelle-note`, `images-module-10/N10.1-noter-une-ca3-refus-26-27`, `images-module-10/N10.1-noter-une-ca3-refus-date`, `images-module-10/N10.1-noter-une-ca3-refus-due-et-credit`, `images-module-10/N10.1-noter-une-ca3-sous-le-seuil`, `images-module-10/N10.1-noter-une-ca3-tva-due` | TVA ; TVA de novembre 2027 · estimation ; Comment ce montant est calculé ; Règles appliquées ; Report du crédit de TVA ; Déclarations de TVA 2027 |
| N17.8 | `images-module-17/N17.8-accord-sur-la-ca3-compte-et-montant`, `images-module-17/N17.8-accord-sur-la-ca3-paiement-partiel`, `images-module-17/N17.8-accord-sur-la-ca3-sans-compte` | TVA ; TVA de novembre 2027 · CA3 ; Déclaration CA3 · calculée en direct depuis la comptabilité ; Comment ce montant est calculé ; Règles appliquées ; Votre crédit de TVA ; Déclarations de TVA 2027 |

## Boutons qui ouvrent


## Mène à

- `cabinet/echanges` : « Poser une question »
- `societe/credit-de-tva-et-prorata` : « Indiquer mon crédit de TVA », « Modifier », « voir »
- `societe/tva` : « Donner mon accord », « Fermer »

## Tables

- `declarations_fiscales` : les déclarations de TVA de la société, une ligne par version d'une période, préparée puis télétransmise, ou déposée hors de PILIQI et notée ; la CA3, la déclaration annuelle du régime simplifié agricole et celle du guichet unique.
- `valeurs_declaration` : les lignes d'une déclaration de TVA, ou les cases des comptes annuels et de la liasse d'un exercice.

## Lot

- L60, L35

## Fichiers communs

- `commun/isolation`, `commun/isolation-espace-de-la-societe`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/demandes-repetees`, `commun/isolation-cabinets`, `commun/ecritures-comptables`, `commun/versions-des-regles-fiscales`, `commun/double-authentification`, `commun/lecture-seule-et-fermeture`, `commun/organisation`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

<!-- RÈGLES -->
declaration-de-tva.md:26
declaration-de-tva.md:27
declaration-de-tva.md:28
declaration-de-tva.md:29
declaration-de-tva.md:30
declaration-de-tva.md:31
declaration-de-tva.md:32
declaration-de-tva.md:33
declaration-de-tva.md:34
declaration-de-tva.md:35
declaration-de-tva.md:36
declaration-de-tva.md:37
declaration-de-tva.md:38
declaration-de-tva.md:39
declaration-de-tva.md:40
declaration-de-tva.md:41
declaration-de-tva.md:42
declaration-de-tva.md:43
declaration-de-tva.md:44
declaration-de-tva.md:45
declaration-de-tva.md:46
declaration-de-tva.md:47
declaration-de-tva.md:48
declaration-de-tva.md:49
declaration-de-tva.md:50
declaration-de-tva.md:51
declaration-de-tva.md:52
declaration-de-tva.md:53
declaration-de-tva.md:54
declaration-de-tva.md:55
declaration-de-tva.md:56
declaration-de-tva.md:57
declaration-de-tva.md:58
declaration-de-tva.md:59
declaration-de-tva.md:60
declaration-de-tva.md:61
declaration-de-tva.md:62
declaration-de-tva.md:63
declaration-de-tva.md:64
declaration-de-tva.md:65
declaration-de-tva.md:66
declaration-de-tva.md:67
declaration-de-tva.md:68
declaration-de-tva.md:69
declaration-de-tva.md:70
declaration-de-tva.md:71
declaration-de-tva.md:72
declaration-de-tva.md:73
declaration-de-tva.md:74
lois-a-relire.md:114
lois-a-relire.md:116
lois-a-relire.md:117
