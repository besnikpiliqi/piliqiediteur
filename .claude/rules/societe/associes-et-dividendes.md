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
| Saisir au brouillard | N18.3 | Saisit au brouillard l’écriture d’affectation et de distribution proposée, avec la décision pour pièce. | `ecritures`, `lignes_ecriture` | MIS42 |
| Enregistrer les réglages | N18.4, N18.6 | Enregistre les associés et les réglages juridiques de la société. | `reglages_missions_societe`, `associes` | MIS33 |
| Déposer la décision | N18.3 | Dépose la décision signée en PDF, avec l’affectation du résultat et la distribution qu’elle prend. | `decisions_associes`, `distributions`, `lignes_distribution`, `fichiers_en_controle_societe` | MIS34, MIS37 |
| Noter la formalité | N18.2 | Note une formalité faite sur le guichet unique, avec son récépissé. | `formalites`, `fichiers_en_controle_societe` | MIS35, MIS36 |
| Noter | N18.3 | Note le paiement d’une distribution et la déclaration 2777 déposée, avec ses montants. | `lignes_distribution`, `fichiers_en_controle_societe` | MIS38, MIS39, MIS40 |

### Sans effet

- Télécharger
- Déposer une décision signée
- Noter une distribution
- Modifier les réglages
- Saisir l’écriture
- Programmer l’approbation des comptes 2027
- Noter une formalité
- Noter le paiement et la 2777
- Ajouter un associé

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

### Autres missions du cabinet

- [MIS37] Dividendes (décision de Claude) : l'affectation du résultat, notée avec la décision, propose d'abord la dotation à la réserve légale, un vingtième au moins du bénéfice diminué des pertes antérieures tant que la réserve n'atteint pas le dixième du capital (C. com., L. 232-10). Une distribution se note avec la décision qui la prend, après l'approbation des comptes, ou comme acompte sur dividende sur un bilan certifié par un commissaire aux comptes ; le montant de chaque associé, proposé au prorata de ses titres, se change avec un motif ; la date de mise en paiement, au plus tard neuf mois après la clôture (« Mise en paiement avant le JJ/MM/AAAA (neuf mois après la clôture). »), se refuse au-delà sans décision de justice jointe (L. 232-11 à L. 232-13).
  - [MIS38] États : « décidée », « payée le JJ/MM » pour chaque associé, « 2777 déposée le JJ/MM », notés depuis la ligne de l'associé par « Noter le paiement et la 2777 ».
  - [MIS39] Chaque paiement à une personne physique domiciliée en France fait rappeler, dans l'« À faire », la déclaration 2777 et son paiement au plus tard le 15 du mois qui suit, puis, en janvier, l'IFU de l'année au plus tard le 15 février (CGI, art. 117 quater, 242 ter et 1671 C ; CGI, ann. III, art. 49 D) ; la dispense de prélèvement d'un associé se note avec la date de sa demande (art. 242 quater).
  - [MIS40] PILIQI ne calcule ni le prélèvement ni les prélèvements sociaux : il note les montants de la 2777 déposée (base, prélèvement, prélèvements sociaux) et sa pièce (« PILIQI ne calcule ni ce prélèvement ni les prélèvements sociaux : la société les déclare sur la 2777 et les paie au plus tard le 15 du mois qui suit le paiement. »).
  - [MIS41] Pour un dirigeant travailleur indépendant (gérant majoritaire de SARL, associé d'EURL ou de société de personnes soumise à l'impôt sur les sociétés), la note d'une distribution avertit, sans la calculer : « Pour [nom], travailleur indépendant, la part des dividendes au-delà de 10 % du capital, des primes d'émission et de ses comptes courants d'associé est soumise aux cotisations sociales. » (code de la sécurité sociale, L. 136-3, II, 2°).
  - [MIS42] L'écriture d'affectation et de distribution se saisit dans la comptabilité, la décision pour pièce ; PILIQI la propose, jamais seule. Ses comptes, au journal `OD`, à la date de la décision, l'associé nommé au libellé de sa ligne : `120` au débit du bénéfice affecté ; au crédit les réserves (`1061`, `1063`, `1068`), `110`, `1209` « Acomptes sur dividendes » des acomptes versés sur cet exercice, qu'il solde, et `457` « Associés – Dividendes à payer » de ce qui reste dû à chaque associé, sa part moins l'acompte reçu ; une distribution prélevée sur les réserves ou le report à nouveau débite `106…` ou `110` (PCG, art. 1211-12 et 1214-45). L'acompte sur dividende, décidé par le gérant, le conseil d'administration ou le directoire (code de commerce, R. 232-17), se note avec son bilan certifié et l'exercice dont il anticipe le dividende, pour au plus le bénéfice de ce bilan (L. 232-12) ; son écriture : `1209` au débit, `4579` « Associés – Acomptes sur dividendes à payer » au crédit ; `1209` garde son solde à part, dans les à-nouveaux et au bilan, où il se présente distinctement sous « Résultat de l'exercice », jusqu'à l'affectation (PCG, art. 1211-12, 821-1 et 822-1). Le paiement d'un associé débite `457` ou `4579` du brut et crédite la banque du net, ou `4551` quand il est porté en compte courant, et `4423` « Retenues et prélèvements sur les distributions » du prélèvement et des prélèvements sociaux retenus, saisis avec le paiement noté, jamais calculés ; le paiement de la 2777 débite `4423` contre la banque (PCG, art. 1214-44). Quand les acomptes versés dépassent le dividende voté, PILIQI ne propose l'écriture qu'une fois notée la façon dont la décision couvre l'excédent, et dit : « Les acomptes versés ([montant]) dépassent le dividende voté ([montant]) : notez comment la décision couvre l'excédent. L'associé ne le rend que si l'acompte était irrégulier et qu'il le savait ou ne pouvait l'ignorer (code de commerce, L. 232-17). » (décision de Claude, option recommandée).
- [MIS49] Lecture d'« Associés et dividendes » (décision de Claude, option recommandée) : la page « Associés et dividendes » de la société (associés, réglages juridiques, décisions déposées, dividendes) se lit aussi par l'administrateur de tous les établissements, qui voit les finances (voir « Comptes et équipe »), sans aucun geste ; l'administrateur d'une sélection, le responsable, le vendeur et l'observateur ne l'ont pas, et l'alerte d'approbation des comptes reste au propriétaire et au juriste (voir « Autres missions du cabinet »).
