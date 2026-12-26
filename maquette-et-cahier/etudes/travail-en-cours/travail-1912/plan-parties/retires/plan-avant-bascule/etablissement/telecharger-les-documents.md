---
paths:
  - "app/Domain/Facturation/**/*{Telechargement,Telechargeable,DocumentsDeLaPeriode,RecapitulatifDesDocuments,ChoixDesCharges,AucunePieceDeCharge,OrigineDesAchats}*"
  - "app/Filament/App/**/*{Telechargement,Telechargeable,DocumentsDeLaPeriode,RecapitulatifDesDocuments,ChoixDesCharges,AucunePieceDeCharge,OrigineDesAchats}*"
  - "app/Policies/*{Telechargement,Telechargeable,DocumentsDeLaPeriode,RecapitulatifDesDocuments,ChoixDesCharges,AucunePieceDeCharge,OrigineDesAchats}*"
  - "tests/**/*{Telechargement,Telechargeable,DocumentsDeLaPeriode,RecapitulatifDesDocuments,ChoixDesCharges,AucunePieceDeCharge,OrigineDesAchats}*"
  - "app/Filament/Societe/**/*Telechargement*"
  - "app/Filament/Cabinet/**/*Telechargement*"
  - "database/migrations/*_create_telechargements_documents_table.php"
---

# Télécharger les documents

Téléchargement des documents par période (route `telechargements`), une seule partie pour ses trois vues (établissement, société, espace comptable) : choix des documents, préparation en file, lien valable 7 jours.

## Boutons qui l’ouvrent

- « Télécharger les documents » (entrée de menu) : Menus de la maquette : propriétaire, administrateur, responsable, observateur, propriétaire d’un cabinet (établissement du cabinet). Accès : selon les autorisations d’établissement cochées (`comptes-et-equipe.md`).

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Télécharger | E11.3, E11.4, E19.6, E20.9, E5.12, E8.11, E9.13, F11.7, F11.8, F11.9, N11.1, N11.11, N11.12, N11.16, N11.4, N5.12, R14.4 | Prépare en arrière-plan le fichier des documents cochés ; sur un fichier prêt, le donne après relecture des droits. | `telechargements_documents` | `emails-audit-fichiers.md:55`, `emails-audit-fichiers.md:74` |
| Préparer le téléchargement | R14.4 | Prépare en arrière-plan le fichier des documents choisis. | `telechargements_documents` | `emails-audit-fichiers.md:55` |

### Sans effet

- Télécharger l’état du stock
- Télécharger le PDF
- Télécharger (PDF)
- Télécharger (tableur)

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E11.3 | `images-module-1d/images-module-11-E11.3-telecharger-les-documents-lyon`, `images-module-1d/images-module-11-E11.3-telecharger-les-documents-montreuil` | Télécharger les documents ; Période et documents ; Types de documents ; Origine des factures d’achat et des avoirs fournisseurs ; Charges ; Documents trouvés : 722 ; Format et téléchargement ; Vos té… |
| E11.4 | `images-module-1d/images-module-11-E11.4-telecharger-les-documents-de-la-societe` | Télécharger les documents ; Période et documents ; Types de documents ; Origine des factures d’achat et des avoirs fournisseurs ; Charges ; Établissements ; Documents trouvés : 1482 ; Format et téléc… |
| E19.6 | `images-module-1d/images-module-19-E19.6-telecharger-les-documents-etablissement`, `images-module-1d/images-module-19-E19.6-telecharger-les-documents-societe` | Télécharger les documents ; Période et documents ; Types de documents ; Origine des factures d’achat et des avoirs fournisseurs ; Charges ; Documents trouvés : 448 ; Format et téléchargement ; Vos té… |
| E20.9 | `images-module-1d/images-module-20-E20.9-telecharger-les-documents-documents-joints-et-piece-bloquee` | Télécharger les documents ; Période et documents ; Types de documents ; Origine des factures d’achat et des avoirs fournisseurs ; Charges ; Établissements ; Documents trouvés : 1482 ; Format et téléc… |
| E5.12 | `images-module-1d/images-module-05-E5.12-pdf-etat-du-stock`, `images-module-1d/images-module-05-E5.12-telecharger-etat-du-stock`, `images-module-1d/images-module-05-E5.12-telecharger-pieces-originales` | Télécharger les documents ; État du stock à une date ; Période et documents ; Types de documents ; Origine des factures d’achat et des avoirs fournisseurs ; Charges ; Documents trouvés : 448 ; Format… |
| E8.11 | `images-module-1d/images-module-08-E8.11-telecharger-chantiers`, `images-module-1d/images-module-08-E8.11-telecharger-hebergement`, `images-module-1d/images-module-08-E8.11-telecharger-location` | Télécharger les documents ; Période et documents ; Types de documents ; Origine des factures d’achat et des avoirs fournisseurs ; Charges ; Documents trouvés : 448 ; Format et téléchargement ; Vos té… |
| E9.13 | `images-module-1d/images-module-09-E9.13-telecharger-les-documents-etablissement`, `images-module-1d/images-module-09-E9.13-telecharger-les-documents-societe` | Télécharger les documents ; Période et documents ; Types de documents ; Facture électronique et e-reporting ; Origine des factures d’achat et des avoirs fournisseurs ; Charges ; Documents trouvés : 4… |
| F11.7 | `images-module-11/F11.7-exercice-en-cours-borne-par-la-date-de-fin` | Télécharger les documents ; Période et documents ; Types de documents ; Origine des factures d’achat et des avoirs fournisseurs ; Charges ; Documents trouvés : 448 ; Format et téléchargement ; Vos té… |
| F11.8 | `images-module-11/F11.8-piece-manquante-d-une-charge-validee` | Télécharger les documents ; Période et documents ; Types de documents ; Origine des factures d’achat et des avoirs fournisseurs ; Charges ; Documents trouvés : 448 ; Format et téléchargement ; Vos té… |
| F11.9 | `images-module-11/F11.9-dates-jj-mm-aaaa` | Télécharger les documents ; Période et documents ; Types de documents ; Origine des factures d’achat et des avoirs fournisseurs ; Charges ; Établissements ; Documents trouvés : 1482 ; Format et téléc… |
| N11.1 | `images-module-11/N11.1-telecharger-documents-societe-micro-entrepreneur` | Télécharger les documents ; Période et documents ; Types de documents ; Origine des factures d’achat et des avoirs fournisseurs ; Charges ; Établissements ; Documents trouvés : 23 ; Format et télécha… |
| N11.11 | `images-module-11/N11.11-page-telecharger-documents-societe-entrepreneur`, `images-module-11/N11.11-page-telecharger-documents-societe-micro-entrepr` | Télécharger les documents ; Période et documents ; Types de documents ; Origine des factures d’achat et des avoirs fournisseurs ; Charges ; Établissements ; Documents trouvés : 6 ; Format et téléchar… |
| N11.12 | `images-module-11/N11.12-telecharger-documents-societe-lu-administrateur` | Télécharger les documents ; Période et documents ; Types de documents ; Origine des factures d’achat et des avoirs fournisseurs ; Charges ; Établissements ; Documents trouvés : 1482 ; Format et téléc… |
| N11.16 | `images-module-11/N11.16-page-telecharger-documents-menu-entrepreneur-ind` | Télécharger les documents ; Période et documents ; Types de documents ; Origine des factures d’achat et des avoirs fournisseurs ; Charges ; Établissements ; Documents trouvés : 5 ; Format et téléchar… |
| N11.4 | `images-module-11/N11.4-telecharger-documents-societe-lu-administrateur` | Télécharger les documents ; Période et documents ; Types de documents ; Origine des factures d’achat et des avoirs fournisseurs ; Charges ; Établissements ; Documents trouvés : 815 ; Format et téléch… |
| N5.12 | `images-module-05/N5.12-fichier-pdf-etat-stock-date-telecharge-piece-joi` | Télécharger les documents ; État du stock à une date ; Période et documents ; Types de documents ; Origine des factures d’achat et des avoirs fournisseurs ; Charges ; Documents trouvés : 448 ; Format… |
| R14.4 | `images-module-26b/F26.22-R14.4-clients-du-membre`, `images-module-14/R14.4-aucun-dossier`, `images-module-14/R14.4-clients-du-membre`, `images-module-14/R14.4-telechargement-pret-et-expire`, `images-module-14/R14.4-telecharger-les-documents` | Télécharger les documents ; Période et documents ; Types de documents ; Origine des factures d’achat et des avoirs fournisseurs ; Charges ; Établissements ; Documents trouvés : 1 482 ; Format et télé… |

## Boutons qui ouvrent

- « Ce mois » (E11.3)
- « Mois dernier » (E11.3)
- « Trimestre en cours » (E11.3)
- « Trimestre dernier » (E11.3)
- « Exercice en cours » (E11.3)
- « Exercice précédent » (E11.3)
- « Tout sélectionner » (E11.3)
- « Page suivante » (E11.3)
- « Fichier des écritures » (E19.6) : E11.3 · Télécharger les documents
- « Description de la comptabilité (PDF) » (E19.6)
- « Tout désélectionner » (N11.1)
- « Page précédente » (N11.1)
- « Toutes » (R14.4)
- « Rachat » (R14.4)
- « Dépôt-vente » (R14.4)

## Mène à

- `societe/fichier-des-ecritures` : « Description de la comptabilité (PDF) », « Fichier des écritures »
- `societe/livres-du-micro-entrepreneur` : « Télécharger (PDF) »

## Tables

- `telechargements_documents` : un fichier préparé en arrière-plan pour qui le demande : documents d'une période, ZIP du mois de « Ventes et achats » ou export du journal d'audit.

## Lot

- L28, L105

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/outillage`, `commun/organisation`, `commun/isolation-espace-de-la-societe`, `commun/isolation-cabinets`, `commun/stock`, `commun/lecture-seule-et-fermeture`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

<!-- RÈGLES -->
emails-audit-fichiers.md:55
emails-audit-fichiers.md:56
emails-audit-fichiers.md:57
emails-audit-fichiers.md:58
emails-audit-fichiers.md:59
emails-audit-fichiers.md:60
emails-audit-fichiers.md:61
emails-audit-fichiers.md:62
emails-audit-fichiers.md:63
emails-audit-fichiers.md:64
emails-audit-fichiers.md:65
emails-audit-fichiers.md:66
emails-audit-fichiers.md:67
emails-audit-fichiers.md:68
emails-audit-fichiers.md:69
emails-audit-fichiers.md:70
emails-audit-fichiers.md:71
emails-audit-fichiers.md:72
emails-audit-fichiers.md:73
emails-audit-fichiers.md:74
emails-audit-fichiers.md:75
lois-a-relire.md:87
lois-a-relire.md:89
lois-a-relire.md:90
lois-a-relire.md:91
