---
paths:
  - "app/Domain/Juridique/**"
  - "app/Filament/Cabinet/Pages/Juridique*"
  - "app/Filament/Cabinet/**/Dossier/Juridique*"
  - "tests/Feature/Juridique/**"
  - "tests/Browser/Cabinet/Juridique*"
  - "database/migrations/*_create_operations_juridiques_table.php"
---

# Juridique

Juridique des sociétés : approbation des comptes, décisions des associés, dépôt au greffe noté, portefeuille juridique du comptable et onglet « Juridique » du dossier ; la société lit les mêmes données dans « Mon expert-comptable ».

## Boutons qui l’ouvrent

- « Juridique » (entrée de menu) : Propriétaire du cabinet et membres qui ont un rôle juridique dans au moins un dossier

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Noter la formalité | R18.3 | Note une formalité faite sur le guichet unique, avec son récépissé. | `formalites`, `fichiers_en_controle_societe` | missions-du-cabinet.md:36 |
| Enregistrer les réglages | N18.3, R18.3 | Enregistre les réglages juridiques de la société. | `reglages_missions_societe`, `associes` | missions-du-cabinet.md:33 |
| Saisir au brouillard | N18.9 | Crée au brouillard l’écriture d’affectation et de distribution proposée. | `ecritures`, `lignes_ecriture` | missions-du-cabinet.md:42 |
| Noter la distribution | R18.3 | Note la distribution décidée, pour chaque associé. | `distributions`, `lignes_distribution` | missions-du-cabinet.md:37 |
| Programmer | R18.3 | Programme une décision des associés, avec sa date et sa forme. | `operations_juridiques` | missions-du-cabinet.md:32 |
| Déposer la décision | N18.3 | Dépose la décision signée des associés. | `decisions_associes`, `fichiers_en_controle_societe` | missions-du-cabinet.md:34 |
| Noter | N18.3 | Note le paiement d’un dividende et la 2777 déposée, avec sa pièce. | `lignes_distribution`, `fichiers_en_controle_societe` | missions-du-cabinet.md:39, missions-du-cabinet.md:40 |

### Sans effet

- Saisir l’écriture
- Télécharger
- Programmer l’approbation des comptes 2027
- Noter une formalité
- Déposer une décision signée
- Noter une distribution
- Noter la 2777
- Modifier les réglages

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N18.3 | `images-module-18/N18.3-apercu-document-juridique-depose-recepisse-depot`, `images-module-18/N18.3-cabinet-deposer-une-decision-et-noter-une-distribution`, `images-module-18/N18.3-cabinet-noter-le-paiement-et-la-2777` | SAS Mobile Express ; Vie sociale ; Associés et réglages juridiques ; SARL Troc Multimédia |
| N18.9 | `images-module-18/N18.9-ecriture-d-affectation-et-de-distribution` | SARL Hôtel des Tilleuls ; Distribution des dividendes 2026 |
| R18.1 | `images-module-18/R18.1-onglets-dossier-sans-signataire`, `images-module-18/R18.1-onglets-lettre-de-mission-sans-juridique`, `images-module-18/R18.1-onglets-partage-ferme-juridique`, `images-module-18/R18.1-onglets-proprietaire-juridique-0641-claire-d`, `images-module-18/R18.1-onglets-proprietaire-juridique-0641-claire-d-decision`, `images-module-18/R18.1-onglets-proprietaire-juridique-0641-claire-d-recepisse`, `images-module-18/R18.1-onglets-proprietaire-juridique-0702-claire-d`, `images-module-18/R18.1-onglets-sans-mission-juridique-0633-claire-d` | SAS Maison Ferrand ; Ce que le cabinet ne lit pas ; SAS Lebrun Mobile ; SARL Hôtel des Tilleuls ; SAS Mobile Express ; Vie sociale ; Associés et réglages juridiques |
| R18.3 | `images-module-18/R18.3-juridique-associe-unique-dirigeant`, `images-module-18/R18.3-juridique-comptes-a-approuver`, `images-module-18/R18.3-juridique-comptes-approuves`, `images-module-18/R18.3-juridique-delai-passe`, `images-module-18/R18.3-juridique-distribution`, `images-module-18/R18.3-juridique-fenetre-distribution`, `images-module-18/R18.3-juridique-fenetre-formalite`, `images-module-18/R18.3-juridique-fenetre-programmer` | SARL Troc Multimédia ; Vie sociale ; Associés et réglages juridiques ; SAS Mobile Express ; SAS Atelier Morel ; SAS Maison Ferrand ; SARL Hôtel des Tilleuls ; Distribution des dividendes 2026 |
| R18.4 | `images-module-26b/F26.22-R18.4-juridique-portefeuille-signataire`, `images-module-18/R18.4-juridique-portefeuille-juriste`, `images-module-18/R18.4-juridique-portefeuille-signataire` | À faire du juridique ; Juridique ; Approbation des comptes |

## Boutons qui ouvrent

- « Juridique » (N18.3)
- « Ouvrir le récépissé » (N18.3) : N18.3 · Décision des associés déposée · aperçu · PILIQI
- « Comptes » (N18.9)
- « Voir l’écriture » (N18.9) : N18.9 · Juridique · écriture d’affectation et de distribution
- « Ouvrir la décision » (R18.1) : R18.1 · Décision des associés · aperçu · Claire D. · PILIQI
- « Conseil et IS » (R18.1)

## Mène à

- `cabinet/banque` : « Banque »
- `cabinet/comptes` : « Comptes »
- `cabinet/conseil-et-is` : « Conseil et IS »
- `cabinet/controles` : « Contrôles »
- `cabinet/dossiers` : « Dossiers »
- `cabinet/echanges` : « Échanges »
- `cabinet/ecritures` : « Saisir au brouillard », « Écritures »
- `cabinet/fiche` : « Fiche »
- `cabinet/identification-du-client` : « Ouvrir la décision »
- `cabinet/mission` : « Mission »
- `cabinet/paie-et-dsn` : « Paie et DSN »
- `cabinet/pieces` : « Pièces »
- `cabinet/synthese` : « Synthèse »
- `cabinet/ventes-et-achats` : « Ventes et achats »
- `societe/charges` : « Charges »
- `societe/tva` : « TVA »

## Tables

- `operations_juridiques` : une décision des associés d'un client que le cabinet programme, avec sa date et sa forme prévues ; la décision signée est une ligne de la société.

## Lot

- L68, L72

## Fichiers communs

- `commun/a-faire`, `commun/cabinet-hors-des-etablissements`, `commun/cabinets-et-liens`, `commun/conservation`, `commun/demandes-repetees`, `commun/developpement-et-securite`, `commun/dossiers-du-cabinet`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/equipe-du-cabinet`, `commun/isolation`, `commun/isolation-cabinets`, `commun/juridique-du-dossier`, `commun/organisation`, `commun/outillage`, `commun/versions-des-regles-fiscales`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`

## Règles

<!-- RÈGLES -->
lois-a-relire.md:152
lois-a-relire.md:154
lois-a-relire.md:155
lois-a-relire.md:161
lois-a-relire.md:163
lois-a-relire.md:164
missions-du-cabinet.md:50
