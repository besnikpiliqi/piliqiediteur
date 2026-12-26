---
paths:
  - "app/Filament/Cabinet/**/Dossier/Declaration*"
  - "app/Domain/Production/**/Declaration2035*"
  - "tests/Feature/Production/Declaration2035*"
  - "tests/Browser/Cabinet/Declaration*"
---

# Déclaration 2035

Déclaration 2035 d'un dossier BNC : préparation et dépôt noté.

## Boutons qui l’ouvrent

- « Déclaration 2035 (onglet du dossier en BNC) » (onglet du dossier) : Équipe d’un dossier au régime de la déclaration contrôlée ; chez l’expert-comptable déclaré, le comptable et ses membres, chacun selon son rôle

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Préparer la 2035 | R17.3 | Prépare la déclaration 2035 depuis les « Recettes et dépenses » classées et les charges de l’exercice. | `comptes_annuels`, `valeurs_declaration` | missions-du-cabinet.md:48, production-comptable-du-cabinet.md:27 |
| Enregistrer le dépôt | R17.3 | Note le dépôt de la 2035 fait hors de PILIQI : l’échéance passe « faite ». | `echeances`, `fichiers_en_controle_societe` | production-comptable-du-cabinet.md:39 |
| Remplacer le dépôt | R17.1 | Prépare une CA3 qui remplace celle déposée pour la même période, à renvoyer pour accord. | `declarations_fiscales`, `valeurs_declaration` | declaration-de-tva.md:42 |
| Déposer une rectificative | R17.1 | Prépare la rectificative complète de la même période, liée à la CA3 qu’elle corrige, à renvoyer pour accord. | `declarations_fiscales`, `valeurs_declaration` | declaration-de-tva.md:42 |
| Préparer la nouvelle déclaration | R17.1 | Dans la fenêtre « Corriger la déclaration », prépare la CA3 qui remplace ou rectifie celle déposée, à renvoyer pour accord. | `declarations_fiscales`, `valeurs_declaration` | declaration-de-tva.md:42 |

### Sans effet

- Inviter le Dr A. K. à relier son espace
- Télécharger (PDF et tableur)
- Noter le dépôt
- Indiquer le crédit de TVA
- Télécharger le compte rendu du partenaire EDI
- Corriger la déclaration

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| R17.1 | `images-module-1d/images-module-17-R17.1-fenetre-corriger-la-declaration-deposee` | SAS Atelier Morel ; TVA de novembre 2027 · CA3 ; TVA de la période, calculée par PILIQI sur les ventes et les charges enregistrées ; Comment ce montant est calculé ; Règles appliquées ; Le crédit de… |
| R17.3 | `images-module-17/R17.3-declaration-2035-a-preparer`, `images-module-17/R17.3-declaration-2035-deposee-et-notee`, `images-module-17/R17.3-declaration-2035-noter-le-depot`, `images-module-17/R17.3-declaration-2035-preparee` | Dr A. K., médecin ; Déclaration 2035 des revenus 2027 ; Rubriques de la 2035 et de ses annexes |

## Boutons qui ouvrent

- « TVA » (R17.1)
- « i » (R17.1)
- « Fiche » (R17.3)
- « Déclaration 2035 » (R17.3)
- « Mission » (R17.3)

## Mène à

- `cabinet/banque` : « Banque »
- `cabinet/comptes` : « Comptes »
- `cabinet/conseil-et-is` : « Conseil et IS »
- `cabinet/controles` : « Contrôles »
- `cabinet/dossiers` : « Dossiers »
- `cabinet/echanges` : « Échanges »
- `cabinet/ecritures` : « Écritures »
- `cabinet/fiche` : « Fiche »
- `cabinet/mission` : « Mission »
- `cabinet/pieces` : « Pièces »
- `cabinet/recettes-et-depenses` : « Recettes et dépenses »
- `cabinet/synthese` : « Synthèse »
- `cabinet/ventes-et-achats` : « Ventes et achats »
- `societe/charges` : « Charges »
- `societe/tva` : « Annuler », « Fermer », « Préparer la nouvelle déclaration »

## Tables

- Aucune à elle.

## Lot

- L66, L76

## Fichiers communs

- `commun/cabinet-hors-des-etablissements`, `commun/cabinets-et-liens`, `commun/calcul-des-ventes`, `commun/comptabilite-du-dossier`, `commun/conservation`, `commun/demandes-repetees`, `commun/developpement-et-securite`, `commun/dossiers-du-cabinet`, `commun/ecrans-et-gestes`, `commun/ecritures-comptables`, `commun/emails-audit-et-fichiers`, `commun/equipe-du-cabinet`, `commun/isolation`, `commun/isolation-cabinets`, `commun/organisation`, `commun/outillage`, `commun/versions-des-regles-fiscales`, `commun/fichiers-recus-et-place`

## Règles

<!-- RÈGLES -->
