---
paths:
  - "app/Domain/Comptabilite/**/GrandLivre*"
  - "app/Domain/Comptabilite/**/Balance*"
  - "app/Domain/Comptabilite/**/PlanDeComptesSociete*"
  - "app/Filament/Societe/**/GrandLivre*"
  - "app/Filament/Societe/**/Balance*"
  - "app/Filament/Societe/**/PlanDeComptes*"
  - "tests/**/GrandLivre*"
  - "tests/**/Balance*"
  - "tests/**/PlanDeComptes*"
  - "database/migrations/*_create_pcg_comptes_table.php"
---

# Grand livre et balance

Grand livre et balance de la société, lus des mêmes lignes d'écritures par compte (soldes d'ouverture, mouvements, totaux), éditions en PDF et en tableur ; page du plan de comptes de la société, subdivisions et désignations, dont les règles sont dans commun/plan-de-comptes-et-editions.

## Boutons qui l’ouvrent

- « Grand livre » (entrée de menu) : Propriétaire et administrateur de tous les établissements ; expert-comptable déclaré en téléchargement depuis « Comptabilité »
- « Balance » (entrée de menu) : Propriétaire et administrateur de tous les établissements
- « Grand livre et Balance (sous-onglets de « Comptabilité » du dossier en « Tenue dans PILIQI ») » (onglet du dossier) : Équipe du dossier qui tient la comptabilité de la société ; les gestes du dossier sur ces comptes sont aussi à cabinet/comptes
- « Plan de comptes (bouton du grand livre et de la saisie) » (page hors menu) : Qui tient la comptabilité

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Désigner | N11.4 | Désigne la subdivision qui reçoit, à partir d’une date, les écritures générées d’un compte de PILIQI. | `designations_comptes`, `comptes` | CCB59 |
| Changer l’intitulé | N11.4 | La fenêtre change l’intitulé d’une subdivision qu’aucun exercice clos ne porte. | `comptes` | CCB58, CCB61 |
| Archiver | N11.4 | Archive une subdivision qui porte une écriture : elle n’en reçoit plus. | `comptes` | CCB58, CCB61 |
| Supprimer | N11.4 | Supprime une subdivision sans écriture. | `comptes` | CCB58, CCB61 |
| Ouvrir ce compte | N11.4 | Ouvre une subdivision du plan de la société, sous son compte parent. | `comptes` | CCB56, CCB57, CCB61 |

### Sans effet

- Télécharger (PDF)
- Éditions
- PDF
- Tableur
- Désigner une subdivision
- Télécharger

## Tâches

- `pcg_comptes` : la liste datée des comptes de PILIQI, écrite par une migration ou par une commande de l’éditeur. (OUT55, CPT65)

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N11.12 | `images-module-11/N11.12-balance-lue-administrateur-fontaine-sas-mobile-e` | Balance ; Période et niveau ; Balance au 03/12/2027 |
| N11.17 | `images-module-11/N11.17-page-balance-menu-entrepreneur-individuel-bnc-ma`, `images-module-11/N11.17-page-grand-livre-menu-entrepreneur-individuel-bn` | Balance ; Période et niveau ; Balance au 03/12/2027 ; Grand livre ; Compte et période ; 411 · Clients |
| N11.25 | `images-module-1d/images-module-11-N11.25-editions` | Éditions de la société ; Balance âgée au 03/12/2027 ; Clients (411) ; Fournisseurs (401) |
| N11.4 | `images-module-11/N11.4-apercu-pdf-grand-livre-compte-apres-telecharger`, `images-module-11/N11.4-fenetre-designer-une-subdivision`, `images-module-11/N11.4-fenetre-designer-une-subdivision-apres`, `images-module-11/N11.4-fenetre-ouvrir-une-subdivision`, `images-module-11/N11.4-fenetre-ouvrir-une-subdivision-apres`, `images-module-11/N11.4-grand-livre`, `images-module-1d/images-module-11-N11.4-grand-livre-administrateur`, `images-module-11/N11.4-grand-livre-aucun-mouvement`, `images-module-11/N11.4-grand-livre-telecharger`, `images-module-11/N11.4-grand-livre-un-etablissement`, `images-module-11/N11.4-plan-de-comptes-de-la-societe`, `images-module-1c/images-module-11-N11.4-grand-livre-administrateur` | Grand livre ; Compte et période ; 411 · Clients ; Plan de comptes ; Subdivisions archivées ; 512 · Banque ; 6037 · Variation des stocks de marchandises ; 707 · Ventes de marchandises |
| N11.5 | `images-module-11/N11.5-balance`, `images-module-11/N11.5-balance-comptes-auxiliaires`, `images-module-11/N11.5-balance-correction-en-cours`, `images-module-11/N11.5-balance-ecart`, `images-module-11/N11.5-balance-un-etablissement`, `images-module-11/N11.5-fenetre-telecharger-balance-pdf-csv-xlsx`, `images-module-11/N11.5-fenetre-telecharger-balance-pdf-csv-xlsx-apres` | Balance ; Période et niveau ; Balance au 03/12/2027 ; Balance des clients (411) au 03/12/2027 ; Balance de Montreuil · Croix-de-Chavaux au 03/12/2027 |

## Boutons qui ouvrent

- « CSV » (N11.12)
- « XLSX » (N11.12)
- « 101 » (N11.12) : N11.4 · Grand livre
- « i » (N11.17)
- « Ouvrir une subdivision » (N11.4)
- « Ouvrir ce compte » (N11.4) : N11.4 · Plan de comptes · subdivision ouverte · PILIQI
- « Plan de comptes » (N11.4) : N11.4 · Plan de comptes · PILIQI
- « 411 ATLIER » (N11.5) : N11.4 · Grand livre
- « 411 CPTR » (N11.5) : N11.4 · Grand livre
- « 411 DELMAS » (N11.5) : N11.4 · Grand livre
- « 411 ECOO » (N11.5) : N11.4 · Grand livre
- « 411 LEMOIN » (N11.5) : N11.4 · Grand livre
- « 411 NETPE » (N11.5) : N11.4 · Grand livre
- « 411 OPEX » (N11.5) : N11.4 · Grand livre
- « 411 PLACE » (N11.5) : N11.4 · Grand livre
- « 411 VALDR » (N11.5) : N11.4 · Grand livre

## Mène à

- `etablissement/clotures-de-caisse` : « Z-MTR-2027-000248 »
- `etablissement/factures` : « FAC-MTR-2027-000395 », « FAC-PAR-2027-000301 », « FAC-VIN-2027-000243 »
- `etablissement/paiements` : « PAI-PAR-2027-000308 », « PAI-VIN-2027-000236 »
- `societe/banque` : « VIR-00072 », « VIR-MTR-2027-000089 », « VIR-PAIE-10 », « VIR-PAR-2027-000089 »

## Tables

- `pcg_comptes` : la liste datée des comptes de PILIQI : le plan comptable général et ses subdivisions de PILIQI.

## Lot

- L37, L102, L54

## Fichiers communs

- `commun/isolation`, `commun/isolation-espace-de-la-societe`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/demandes-repetees`, `commun/isolation-cabinets`, `commun/ecritures-comptables`, `commun/plan-de-comptes-et-editions`, `commun/organisation`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

### Comptabilité de la société

- [CPT82] « Éditions », ouverte depuis « Balance » (décision de l'éditeur) : livre-journal, centralisateur mensuel, grand livre, balance et balance âgée des clients et des fournisseurs, sur une période de l'exercice, en PDF et en tableur, à qui lit la balance. La balance âgée range le restant dû de chaque tiers par jours de retard depuis l'échéance (à échoir, 1 à 30, 31 à 60, 61 à 90, plus de 90 jours), ses totaux égaux aux soldes de `411` et de `401` de la balance ; chaque édition s'inscrit au journal d'audit de la société et ne crée aucune écriture (détails : décision de Claude).
