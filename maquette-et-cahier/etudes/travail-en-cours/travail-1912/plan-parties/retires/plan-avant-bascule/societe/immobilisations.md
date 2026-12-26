---
paths:
  - "app/Domain/Comptabilite/**/Immobilisation*"
  - "app/Domain/Comptabilite/**/Amortissement*"
  - "app/Filament/Societe/**/Immobilisations*"
  - "tests/**/Immobilisations*"
  - "database/migrations/*_create_annuites_amortissement_table.php"
  - "database/migrations/*_create_immobilisations_table.php"
---

# Immobilisations

Fiches d'immobilisation, plan d'amortissement, registre des immobilisations et des amortissements.

## Boutons qui l’ouvrent

- « Immobilisations » (entrée de menu) : Propriétaire et administrateur de tous les établissements, gestes pour qui tient la comptabilité
- « Immobilisations (sous-onglet de « Comptabilité » du dossier en « Tenue dans PILIQI ») » (onglet du dossier) : Équipe du dossier qui tient la comptabilité de la société

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Enregistrer | N11.8 | Crée la fiche saisie à la main, avec son libellé, son compte, sa valeur, sa mise en service et sa durée. | `immobilisations` | comptabilite-cloture-banque-et-tresorerie.md:28, comptabilite-cloture-banque-et-tresorerie.md:33 |
| Enregistrer la cession | N11.8 | Note la sortie de la fiche, cession avec son prix ou mise au rebut, et propose au brouillard la dotation jusqu’à ce jour et l’écriture de sortie. | `immobilisations`, `annuites_amortissement`, `ecritures`, `lignes_ecriture`, `pieces_internes` | comptabilite-cloture-banque-et-tresorerie.md:33, comptabilite.md:70 |

### Sans effet

- Télécharger (tableur)
- Télécharger (PDF)
- Ajouter une immobilisation
- Télécharger le tableau des immobilisations
- Sortir ou céder
- Télécharger le plan

## Tâches

- `annuites_amortissement` : la dotation proposée et sa validation, par les travaux d’inventaire de societe/cloture-de-l-exercice. (comptabilite-cloture-banque-et-tresorerie.md:30, comptabilite-cloture-banque-et-tresorerie.md:33)

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N11.17 | `images-module-11/N11.17-apercu-pdf-registre-immobilisations-amortissemen`, `images-module-11/N11.17-registre-des-immobilisations-et-des-amortissements` | Registre des immobilisations et des amortissements ; Exercice 2027 |
| N11.8 | `images-module-11/N11.8-ajouter-sans-date`, `images-module-11/N11.8-ajouter-une-immobilisation`, `images-module-11/N11.8-apercu-pdf-plan-amortissement-immobilisation`, `images-module-11/N11.8-apercu-pdf-tableau-immobilisations-amortissement`, `images-module-11/N11.8-immobilisation-fiche`, `images-module-11/N11.8-immobilisation-imprimante`, `images-module-11/N11.8-immobilisations`, `images-module-1d/images-module-11-N11.8-immobilisations-administrateur`, `images-module-11/N11.8-sortir-ou-ceder`, `images-module-1c/images-module-11-N11.8-immobilisations-administrateur` | Immobilisations ; Immobilisations de la société ; Serveur et sauvegarde ; Plan d’amortissement ; Imprimante d’étiquettes |

## Boutons qui ouvrent

- « i » (N11.8)
- « Postes de caisse · Paris 11e » (N11.8) : N11.8 · Serveur et sauvegarde
- « Postes de caisse · Montreuil » (N11.8) : N11.8 · Serveur et sauvegarde
- « Serveur et sauvegarde » (N11.8) : N11.8 · Serveur et sauvegarde
- « Agencement de l’établissement de Vincennes » (N11.8) : N11.8 · Serveur et sauvegarde
- « Vitrines et mobilier · Montreuil » (N11.8) : N11.8 · Serveur et sauvegarde
- « Banc de réparation et outillage » (N11.8) : N11.8 · Serveur et sauvegarde
- « Imprimante d’étiquettes » (N11.8) : N11.8 · Imprimante d’étiquettes
- « Retour à la liste » (N11.8) : N11.8 · Immobilisations

## Mène à

- `societe/charges` : « CHG-2027-00036 »

## Tables

- `annuites_amortissement` : la dotation aux amortissements d'une immobilisation pour un exercice, proposée par PILIQI, puis validée ou corrigée.
- `immobilisations` : la fiche de chaque immobilisation de la société, née d'une ligne de charge validée, du bilan d'ouverture ou d'une saisie à la main, et sa sortie.

## Lot

- L104, L61

## Fichiers communs

- `commun/isolation`, `commun/isolation-espace-de-la-societe`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/demandes-repetees`, `commun/ecritures-comptables`, `commun/cloture-et-comptes-annuels`, `commun/organisation`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

<!-- RÈGLES -->
comptabilite-cloture-banque-et-tresorerie.md:33
