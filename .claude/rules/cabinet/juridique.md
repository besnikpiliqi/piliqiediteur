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

Juridique des sociétés : approbation des comptes, décisions des associés, dépôt au greffe noté, portefeuille juridique du comptable et onglet « Juridique » du dossier ; la société lit les mêmes données dans « Associés et dividendes ».

## Boutons qui l’ouvrent

- « Juridique » (entrée de menu) : Propriétaire du cabinet et chaque membre
- « Juridique » (onglet du dossier) : Juriste et signataire du dossier ; le propriétaire du cabinet en lecture ; chez l’expert-comptable déclaré, sans lettre de mission, sous le partage « juridique »

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Noter la formalité | R18.3 | Note une formalité faite sur le guichet unique, avec son récépissé. | `formalites`, `fichiers_en_controle_societe` | MIS36 |
| Enregistrer les réglages | N18.3, R18.3 | Enregistre les réglages juridiques de la société. | `reglages_missions_societe`, `associes` | MIS33 |
| Saisir au brouillard | N18.9 | Crée au brouillard l’écriture d’affectation et de distribution proposée. | `ecritures`, `lignes_ecriture` | MIS42 |
| Noter la distribution | R18.3 | Note la distribution décidée, pour chaque associé. | `distributions`, `lignes_distribution` | MIS37 |
| Programmer | R18.3 | Programme une décision des associés, avec sa date et sa forme. | `operations_juridiques` | MIS32 |
| Déposer la décision | N18.3 | Dépose la décision signée des associés. | `decisions_associes`, `fichiers_en_controle_societe` | MIS34 |
| Noter | N18.3 | Note le paiement d’un dividende et la 2777 déposée, avec sa pièce. | `lignes_distribution`, `fichiers_en_controle_societe` | MIS39, MIS40 |

### Sans effet

- Saisir l’écriture
- Télécharger
- Programmer l’approbation des comptes 2027
- Noter une formalité
- Déposer une décision signée
- Noter une distribution
- Noter la 2777
- Modifier les réglages
- Noter le paiement et la 2777
- Ajouter un associé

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

### Lois à relire avant leur lot · [LOI152] L68 · Approbation et dépôt au greffe (M16)

- [LOI154] **S229** · Code de commerce, L. 223-26, L. 223-27, L. 223-31, L. 225-100, L. 227-1 et L. 227-9 : délai d'approbation des comptes de six mois, et celui d'une SAS à plusieurs associés. Règle : « Autres missions du cabinet », « Approbation des comptes et décisions des associés ».
- [LOI155] **S230** · Code de commerce, R. 221-3 (procès-verbaux d'une SNC ; R. 223-24 pour une SARL, R. 225-106 pour une SA) et L. 123-33 (guichet unique), code monétaire et financier, L. 561-46 (registre des bénéficiaires effectifs) : chaque renvoi fonde-t-il la phrase qui le cite ? Règles : « Autres missions du cabinet », « PILIQI ne tient pas les registres légaux » et « Les formalités (dépôt des comptes ». Aussi L72.

### Lois à relire avant leur lot · [LOI161] L72 · Juridique des sociétés (M20)

- [LOI163] **S223** · CGI, art. 117 quater, 242 ter et 1671 C, et ann. III, art. 49 D : IFU au plus tard le 15 février ; le délai de la déclaration 2777 est confirmé (impots.gouv.fr). Règle : « Autres missions du cabinet », « la déclaration 2777 et son paiement ». Aussi L74.
- [LOI164] **S224** (source non officielle) · Code de la sécurité sociale, L. 131-6 et L. 136-3 (Légifrance), et notice des revenus des travailleurs indépendants (urssaf.fr) : dividendes soumis aux cotisations au-delà de 10 % du capital, des primes d'émission et des comptes courants d'associé, ceux du conjoint, du partenaire de PACS et des enfants mineurs non émancipés compris, que le message de la règle ne compte pas. Règle : « Autres missions du cabinet », « Pour un dirigeant travailleur indépendant ». Aussi L74. Aussi **S308** (source non officielle) · Code de commerce, L. 232-12, L. 232-17 et R. 232-17 (Légifrance), et PCG, art. 1211-12, 1214-44, 1214-45, 821-1 et 822-1 (recueil de l'ANC) : acompte sur un bilan certifié par un commissaire aux comptes, au plus le bénéfice de ce bilan, décidé par le gérant, le conseil d'administration ou le directoire ; répétition seulement si la distribution était irrégulière et que l'associé le savait ou ne pouvait l'ignorer ; la ligne de la liasse qui reprend `1209` est à vérifier. Règles : « Autres missions du cabinet », « L'acompte sur dividende, décidé par » ; « Comptabilité de la société : clôture, banque et trésorerie », « `1209` « Acomptes sur dividendes » gardant ».

### Autres missions du cabinet

- [MIS50] Le menu de l'espace du cabinet a, après « Portefeuille », une entrée « Juridique », la même pour chaque membre : sa page réunit l'onglet « Juridique » des seuls dossiers où le membre est juriste ou signataire et, pour le propriétaire, de tous les dossiers dont le client accorde le partage « juridique », en lecture ; elle ne dit que « Aucun dossier » à qui n'en a pas (décision de Claude, option recommandée).
