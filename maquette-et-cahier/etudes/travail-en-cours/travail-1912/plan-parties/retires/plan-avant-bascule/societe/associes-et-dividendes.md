---
paths:
  - "app/Domain/Juridique/**/Associe*"
  - "app/Domain/Juridique/**/Dividende*"
  - "app/Domain/Juridique/**/Distribution*"
  - "app/Domain/Juridique/**/DecisionDesAssocies*"
  - "app/Domain/Juridique/**/MouvementDeTitres*"
  - "app/Filament/Societe/**/AssociesEtDividendes*"
  - "tests/**/AssociesEtDividendes*"
  - "database/migrations/*_create_associes_table.php"
  - "database/migrations/*_create_decisions_associes_table.php"
  - "database/migrations/*_create_distributions_table.php"
  - "database/migrations/*_create_formalites_table.php"
  - "database/migrations/*_create_lignes_distribution_table.php"
  - "database/migrations/*_create_reglages_missions_societe_table.php"
---

# Associés et dividendes

Associés de la société, décisions, dividendes décidés et versés ; les règles partagées avec le juridique du dossier sont dans commun/juridique-du-dossier.

## Boutons qui l’ouvrent

- « Associés et dividendes » (entrée de menu) : Propriétaire et administrateur de tous les établissements

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Saisir au brouillard | N18.3 | Saisit au brouillard l’écriture d’affectation et de distribution proposée, avec la décision pour pièce. | `ecritures`, `lignes_ecriture` | missions-du-cabinet.md:42 |
| Enregistrer les réglages | N18.4, N18.6 | Enregistre les associés et les réglages juridiques de la société. | `reglages_missions_societe`, `associes` | missions-du-cabinet.md:33 |
| Déposer la décision | N18.3 | Dépose la décision signée en PDF, avec l’affectation du résultat et la distribution qu’elle prend. | `decisions_associes`, `distributions`, `lignes_distribution`, `fichiers_en_controle_societe` | missions-du-cabinet.md:34, missions-du-cabinet.md:37 |
| Noter la formalité | N18.2 | Note une formalité faite sur le guichet unique, avec son récépissé. | `formalites`, `fichiers_en_controle_societe` | missions-du-cabinet.md:35, missions-du-cabinet.md:36 |
| Noter | N18.3 | Note le paiement d’une distribution et la déclaration 2777 déposée, avec ses montants. | `lignes_distribution`, `fichiers_en_controle_societe` | missions-du-cabinet.md:38, missions-du-cabinet.md:39, missions-du-cabinet.md:40 |

### Sans effet

- Télécharger
- Déposer une décision signée
- Noter une distribution
- Modifier les réglages
- Saisir l’écriture
- Programmer l’approbation des comptes 2027
- Noter une formalité

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E18.2 | `images-module-18/E18.2-apercu-document-juridique-depose-societe` | Associés et dividendes ; Capital et associés ; Dividendes ; Réglages juridiques ; Décisions des associés ; Formalités |
| E18.4 | `images-module-1d/images-module-18-E18.4-associes-et-dividendes-associe-unique`, `images-module-1d/images-module-18-E18.4-associes-et-dividendes-distribution-et-2777`, `images-module-1d/images-module-18-E18.4-associes-et-dividendes-reglages-et-decisions` | Associés et dividendes ; Capital et associés ; Dividendes ; Réglages juridiques ; Distribution ; Distribution 2026 ; Décisions des associés |
| N18.2 | `images-module-18/N18.2-fenetre-noter-formalite-cote-societe`, `images-module-18/N18.2-fenetre-noter-formalite-cote-societe-apres` | Associés et dividendes ; Capital et associés ; Dividendes ; Réglages juridiques ; Décisions des associés ; Formalités |
| N18.3 | `images-module-18/N18.3-associes-dividendes-espace-nb-n-bernard-administ`, `images-module-18/N18.3-ecriture-affectation-distribution-proposee-vue-s`, `images-module-18/N18.3-ecriture-affectation-distribution-proposee-vue-s-apres`, `images-module-1d/images-module-18-N18.3-societe-deposer-une-decision`, `images-module-1d/images-module-18-N18.3-societe-noter-le-paiement-et-la-2777` | Associés et dividendes ; Capital et associés ; Dividendes ; Réglages juridiques ; Décisions des associés |
| N18.4 | `images-module-18/N18.4-reglages-juridiques-societe-modification-associe`, `images-module-18/N18.4-reglages-juridiques-societe-modification-associe-apres` | Associés et dividendes ; Capital et associés ; Dividendes ; Réglages juridiques ; Décisions des associés |
| N18.6 | `images-module-18/N18.6-fenetre-modifier-reglages-juridiques-expert-comptable` | SARL Troc Multimédia ; Vie sociale ; Associés et réglages juridiques |
| N18.9 | `images-module-18/N18.9-associes-dividendes-espace-rl-r-lambert-administ` | Associés et dividendes ; Capital et associés ; Dividendes ; Réglages juridiques ; Décisions des associés |

## Boutons qui ouvrent

- « Pièces » (N18.6)
- « Comptes » (N18.6)
- « Paie et DSN » (N18.6)
- « Juridique » (N18.6)

## Mène à

- `cabinet/banque` : « Banque »
- `cabinet/conseil-et-is` : « Conseil et IS »
- `cabinet/controles` : « Contrôles »
- `cabinet/dossiers` : « Dossiers »
- `cabinet/echanges` : « Ouvrir », « Échanges »
- `cabinet/ecritures` : « Écritures »
- `cabinet/fiche` : « Fiche »
- `cabinet/juridique` : « Annuler », « Enregistrer les réglages », « Fermer »
- `cabinet/mission` : « Mission »
- `cabinet/synthese` : « Synthèse »
- `cabinet/ventes-et-achats` : « Ventes et achats »
- `societe/charges` : « Charges »
- `societe/tva` : « TVA »

## Tables

- `associes` : un associé de la société, avec ses titres.
- `decisions_associes` : une décision signée, déposée en PDF, avec l'affectation du résultat qu'elle prend.
- `distributions` : la distribution de dividendes ou l'acompte que prend une décision, avec sa date de mise en paiement.
- `formalites` : une formalité faite sur le guichet unique, hors de PILIQI, notée avec son récépissé.
- `lignes_distribution` : la part d'un associé dans une distribution, son paiement et la déclaration 2777 déposée pour lui.
- `reglages_missions_societe` : les réglages de la paie ou les réglages juridiques de la société ; la dernière ligne d'un domaine vaut.

## Lot

- L72

## Fichiers communs

- `commun/isolation`, `commun/isolation-espace-de-la-societe`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/demandes-repetees`, `commun/isolation-cabinets`, `commun/juridique-du-dossier`, `commun/organisation`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

<!-- RÈGLES -->
missions-du-cabinet.md:37
missions-du-cabinet.md:38
missions-du-cabinet.md:39
missions-du-cabinet.md:40
missions-du-cabinet.md:41
missions-du-cabinet.md:42
missions-du-cabinet.md:49
