---
paths:
  - "app/Filament/Cabinet/**/Dossier/Synthese*"
  - "app/Domain/Production/**/Synthese*"
  - "tests/Feature/Production/Synthese*"
  - "tests/Browser/Cabinet/Synthese*"
---

# Synthèse

Synthèse du dossier, sur laquelle il s'ouvre : tuiles, graphique, « À faire » de la comptabilité et états du dossier selon sa tenue et son lien.

## Boutons qui l’ouvrent

- « Synthèse » (onglet du dossier) : L'équipe du dossier (signataire, chef de mission, collaborateur comptable, assistant, consultation) et le propriétaire du cabinet, chacun selon ce que son rôle ouvre ; chez l’expert-comptable déclaré, le comptable et ses membres, chacun selon son rôle
- « Dossiers du menu (numéro et nom de chaque dossier) » (sous-menu) : Tout compte du cabinet : le propriétaire et chaque membre, selon ses rôles ; chacun voit les dossiers où il a un rôle, qui s’ouvrent sur leur synthèse

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |

### Sans effet

- Composer l’équipe

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N13.2 | `images-module-1d/images-module-13-N13.2-dossier-sans-signataire-membre`, `images-module-1d/images-module-13-N13.2-dossier-sans-signataire-proprietaire`, `images-module-1d/images-module-13-N13.2-geste-refuse-par-le-role`, `images-module-13/N13.2-page-0702-maison-ferrand-vue-sv-sarah-v` | SAS Maison Ferrand ; Le dossier ; Équipe du dossier ; SAS Lebrun Mobile |
| N16.1 | `images-module-16/N16.1-dossier-cafe-rivoli-vu-ib-ines-b`, `images-module-16/N16.1-dossier-maison-ferrand-vu-ib-ines-b`, `images-module-16/N16.1-dossier-mobile-express-vu-ib-ines-b`, `images-module-16/N16.1-dossier-troc-multimedia-vu-pr-paul-r` | SARL Café Rivoli ; Tenue de l’exercice ; Équipe du dossier ; Mission 2027 ; Activité sur le dossier ; SAS Maison Ferrand ; Avancement de novembre ; Prochaines échéances |
| Q16.2 | `images-module-16/Q16.2-tuiles-et-graphique-de-la-synthese` | SAS Atelier Morel ; Chiffre d’affaires par mois · exercice 2027 |
| R16.1 | `images-module-26b/F14.11a-R16.1-synthese-tenue-par-mon-cabinet`, `images-module-18/F18.9-R16.1-synthese-tenue-par-mon-cabinet`, `images-module-26b/F26.22-R16.1-synthese-tenue-dans-piliqi`, `images-module-16/R16.1-synthese-a-faire-de-la-comptabilite`, `images-module-16/R16.1-synthese-lien-insuffisant`, `images-module-16/R16.1-synthese-sans-signataire`, `images-module-16/R16.1-synthese-societe-suspendue`, `images-module-16/R16.1-synthese-tenue-dans-piliqi`, `images-module-16/R16.1-synthese-tenue-hors-de-piliqi` | SAS Atelier Morel ; Tenue de l’exercice ; Avancement de novembre ; Prochaines échéances ; Équipe du dossier ; Contrôles en continu ; Mission 2027 ; Activité sur le dossier |

## Boutons qui ouvrent

- « Synthèse » (N16.1)
- « Fiche » (N16.1)
- « Pièces » (N16.1)
- « Charges » (N16.1)
- « Banque » (N16.1)
- « Écritures » (N16.1)
- « Comptes » (N16.1)
- « TVA » (N16.1)
- « Contrôles » (N16.1)
- « Conseil et IS » (N16.1)
- « Mission » (N16.1)
- « Échanges » (N16.1)
- « Ventes et achats » (N16.1)
- « Voir tous les contrôles » (N16.1)
- « i » (R16.1)

## Mène à

- `cabinet/banque` : « Banque »
- `cabinet/comptes` : « Comptes »
- `cabinet/conseil-et-is` : « Conseil et IS »
- `cabinet/controles` : « Contrôles », « Voir tous les contrôles »
- `cabinet/dossiers` : « Dossiers »
- `cabinet/echanges` : « Échanges »
- `cabinet/echeancier` : « Tout voir »
- `cabinet/ecritures` : « Écritures »
- `cabinet/fiche` : « Fiche »
- `cabinet/juridique` : « Juridique »
- `cabinet/membres-et-equipes` : « Composer l’équipe »
- `cabinet/mission` : « Mission »
- `cabinet/paie-et-dsn` : « Juridique », « Paie et DSN »
- `cabinet/pieces` : « Pièces »
- `cabinet/ventes-et-achats` : « Ventes et achats »
- `societe/charges` : « Charges »
- `societe/tva` : « TVA »

## Tables

- Aucune à elle.

## Lot

- L53, L63, L84, L70

## Fichiers communs

- `commun/a-faire`, `commun/cabinet-hors-des-etablissements`, `commun/cabinets-et-liens`, `commun/comptabilite-du-dossier`, `commun/conservation`, `commun/developpement-et-securite`, `commun/dossiers-du-cabinet`, `commun/ecrans-et-gestes`, `commun/ecritures-comptables`, `commun/emails-audit-et-fichiers`, `commun/equipe-du-cabinet`, `commun/isolation`, `commun/isolation-cabinets`, `commun/organisation`, `commun/outillage`, `commun/vitesse-et-tables-de-totaux`, `commun/fichiers-recus-et-place`

## Règles

### Administration de l'éditeur

- [ADM60] Ce que voient le cabinet lié et l'expert-comptable déclaré : l'état « Suspendue » de la société, jamais le motif d'une suspension, une mise en demeure, une procédure ni une ouverture (décision de Claude).
