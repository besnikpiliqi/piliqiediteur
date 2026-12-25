---
paths:
  - "app/Domain/Comptabilite/**/FichierDesEcritures*"
  - "app/Filament/Societe/**/FichierDesEcritures*"
  - "tests/**/FichierDesEcritures*"
  - "database/migrations/*_create_fec_generes_table.php"
---

# Fichier des écritures

FEC de la société : production, contrôle, production à nouveau, téléchargement ; ses règles sont dans commun/fichier-des-ecritures.

## Boutons qui l’ouvrent

- « Fichier des écritures » (entrée de menu) : Propriétaire (absent du menu de l’administrateur) ; expert-comptable déclaré depuis « Comptabilité »
- « Fichier des écritures (sous-onglet de « Comptabilité » du dossier en « Tenue dans PILIQI ») » (onglet du dossier) : Équipe du dossier qui tient la comptabilité de la société

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Produire le FEC | N11.12, N13.4, N17.12 | La fenêtre, avec la double authentification, produit le FEC de l’exercice clos, contrôlé, et le garde. | `fec_generes` | CPT14, CPT72, CPT75, CPT76 |
| Produire à nouveau le FEC | N11.12 | La fenêtre produit un nouveau fichier, gardé à côté du précédent. | `fec_generes` | CPT76 |
| Figer novembre | N13.4, N17.12 | Fige le mois de l’exercice. | `periodes_comptables`, `controles_societe` | CPT33, CCB47 |
| Produire de nouveau | N17.12 | La fenêtre, avec la double authentification, produit un nouveau FEC, gardé à côté du précédent. | `fec_generes` | CPT76 |

### Sans effet

- Télécharger la description (PDF)
- Télécharger le FEC
- Télécharger les écritures
- Saisir une écriture
- Affecter une opération
- Télécharger le livre-journal
- Télécharger

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N11.12 | `images-module-11/N11.12-apercu-pdf-description-comptabilite-description`, `images-module-11/N11.12-fec-administrateur`, `images-module-11/N11.12-fec-controle-echoue`, `images-module-11/N11.12-fec-exercice-clos`, `images-module-11/N11.12-fec-exercice-en-cours`, `images-module-11/N11.12-fec-tenue-hors-de-piliqi`, `images-module-11/N11.12-fec-tenue-par-mon-cabinet`, `images-module-11/N11.12-fichier-fec-ou-ecritures-telecharge-apercu-son-d`, `images-module-11/N11.12-production-nouveau-fec-confirmation-avec-double`, `images-module-11/N11.12-production-nouveau-fec-confirmation-avec-double-apres`, `images-module-1c/images-module-11-N11.12-fec-administrateur` | Fichier des écritures ; Fichier ; Contrôles avant la remise ; Premières lignes ; Produire à nouveau le FEC ; Productions de ce FEC ; Description du FEC ; Écritures de l’exercice en cours |
| N11.17 | `images-module-11/N11.17-page-fichier-ecritures-menu-entrepreneur-individ` | Fichier des écritures ; Écritures de l’exercice en cours ; Premières lignes ; Description du FEC |
| N13.4 | `images-module-17/F17.12-N13.4-comptabilite-double-authentification`, `images-module-13/N13.4-comptabilite-double-authentification` | SAS Lebrun Mobile ; Écritures |
| N17.12 | `images-module-17/N17.12-fec-produit-dossier-telechargement-etat-fec-prod` | SAS Lebrun Mobile ; Écritures ; Écritures de l’exercice en cours · exercice 2027 |

## Boutons qui ouvrent

- « i » (N11.12)
- « Synthèse » (N13.4)
- « Fiche » (N13.4)
- « Pièces » (N13.4)
- « Ventes et achats » (N13.4)
- « Charges » (N13.4)
- « Banque » (N13.4)
- « Écritures » (N13.4)
- « TVA » (N13.4)
- « Contrôles » (N13.4)
- « Conseil et IS » (N13.4)
- « Mission » (N13.4)
- « Échanges » (N13.4)
- « Grand livre » (N13.4)
- « Balance » (N13.4)
- « Lettrage » (N13.4)
- « Immobilisations » (N13.4)
- « Travaux d’inventaire » (N13.4)
- « Clôture de l’exercice » (N13.4)
- « Comptes annuels et liasse » (N13.4)
- « Fichier des écritures » (N13.4)
- « Tous les journaux » (N13.4)
- « VT-LYN · Ventes » (N13.4)
- « AC-LYN · Achats » (N13.4)
- « CA-ESP-LYN, CA-CB-LYN… · Caisse par mode » (N13.4)
- « CH · Charges » (N13.4)
- « BQ01 · Banque » (N13.4)
- « TV · TVA » (N13.4)
- « OD · Opérations diverses » (N13.4)
- « IN · Inventaire » (N13.4)
- « AN · À-nouveaux » (N13.4)
- « Toutes 143 » (N13.4)
- « Brouillards 1 » (N13.4)
- « Validées 141 » (N13.4)
- « Extournées 1 » (N13.4)
- « Afficher 131 de plus » (N13.4)

## Mène à

- `cabinet/comptes` : « Comptes », « Télécharger le livre-journal »
- `cabinet/conseil-et-is` : « Conseil et IS »
- `cabinet/dossiers` : « Dossiers »
- `cabinet/ecritures` : « Saisir une écriture »
- `societe/ecritures` : « Annuler », « Fermer », « Figer novembre », « Saisir une écriture »
- `societe/tva` : « TVA »

## Tables

- `fec_generes` : un FEC produit pour un exercice clos, avec son fichier, sa description et le résultat de son contrôle.

## Lot

- L37

## Fichiers communs

- `commun/isolation`, `commun/isolation-espace-de-la-societe`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/demandes-repetees`, `commun/isolation-cabinets`, `commun/ecritures-comptables`, `commun/fichier-des-ecritures`, `commun/banque-et-rapprochement`, `commun/organisation`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

### Lois à relire avant leur lot · [LOI119] L37 · Écritures de la société et export comptable

- [LOI121] **S083** · LPF, A. 47 A-1, dont VI et XII (Légifrance), et BOI-CF-IOR-60-40-20, § 410 : séparateur des champs, codage des caractères, séparateur décimal, code de l'établissement, tableaux d'une comptabilité de trésorerie ; les dix-huit champs, le champ vide, `EcritureLet`, `DateLet` et le nom du fichier sont confirmés (§ 70, 210, 240 et 370). Règles : « Comptabilité de la société », « Un FEC par exercice clos » ; « Production comptable du cabinet », « FEC de la société, quel que soit ». Aussi L65.
