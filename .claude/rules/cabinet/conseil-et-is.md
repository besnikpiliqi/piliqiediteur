---
paths:
  - "app/Filament/Cabinet/**/Dossier/ConseilEtIs*"
  - "app/Domain/Conseil/**/EstimationIs*"
  - "app/Domain/Conseil/**/NoteDeConseil*"
  - "app/Domain/Conseil/**/Plaquette*"
  - "app/Domain/Production/**/Liasse*"
  - "app/Domain/Production/**/Livrable*"
  - "tests/Feature/Conseil/EstimationIs*"
  - "tests/Feature/Conseil/NoteDeConseil*"
  - "tests/Feature/Conseil/Plaquette*"
  - "tests/Browser/Cabinet/ConseilEtIs*"
  - "database/migrations/*_create_attestations_table.php"
  - "database/migrations/*_create_cases_formulaires_table.php"
  - "database/migrations/*_create_formulaires_fiscaux_table.php"
  - "database/migrations/*_create_plaquettes_table.php"
  - "database/migrations/*_create_travaux_conseil_table.php"
---

# Conseil et IS

Estimation de l'impôt sur les sociétés et de ses acomptes, liasse et dépôt noté, livrables de fin d'exercice (plaquette, attestation), notes de conseil.

## Boutons qui l’ouvrent

- « Conseil et IS » (onglet du dossier) : Équipe du dossier dont la lettre de mission prévoit le conseil ; remise par le chef de mission ou le signataire ; chez l’expert-comptable déclaré, sans lettre de mission

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Enregistrer le dépôt | N17.2 | Note le dépôt de la liasse fait hors de PILIQI : l’échéance passe « faite ». | `echeances`, `fichiers_en_controle_societe` | CCB23, PRO39 |
| Signer l’attestation | N17.3 | Le signataire signe l’attestation de présentation, avec la double authentification. | `attestations` | PRO36, EQC28 |
| Enregistrer la composition | N17.3 | Enregistre la composition de la plaquette de l’exercice. | `plaquettes` | PRO37 |
| Enregistrer l’estimation | N18.1, R18.1 | Enregistre l’estimation de l’impôt sur les sociétés et de ses acomptes. | `estimations_is` | MIS43, MIS45 |
| Enregistrer les notes | N18.1 | Enregistre les notes de conseil du dossier. | `travaux_conseil` | MIS48 |
| Remettre 3 livrables | N17.3 | Remet au client les livrables cochés, qui se copient dans sa société. | `plaquettes`, `attestations`, `documents_remis` | PRO37, ISC69 |
| Remettre au client | N17.3, N18.1, R18.1 | Remet un livrable au client : il est copié dans sa société, avec sa date de remise. | `plaquettes`, `attestations`, `documents_remis` | MIS43, PRO37 |

### Sans effet

- Noter le dépôt
- Préparer une nouvelle estimation
- Télécharger le PDF
- Composer
- Modifier les notes

## Tâches

- `cases_formulaires` : référentiel daté du site, écrit par aucun écran : il se met à jour au déploiement.
- `formulaires_fiscaux` : référentiel daté du site, écrit par aucun écran : il se met à jour au déploiement.

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N17.2 | `images-module-17/N17.2-liasse-deposee-et-notee`, `images-module-17/N17.2-liasse-preparee`, `images-module-17/N17.2-noter-le-depot-de-la-liasse` | SAS Atelier Morel ; Liasse fiscale 2027 ; Les imprimés de la liasse 2026 ; Dépôt ; Les imprimés de la liasse 2027 ; Relevés remis au client |
| N17.3 | `images-module-17/N17.3-attestation-refusee`, `images-module-17/N17.3-fenetre-composer-la-plaquette`, `images-module-17/N17.3-livrables-composer-et-attestation`, `images-module-17/N17.3-livrables-remis-et-remplaces`, `images-module-17/N17.3-remettre-au-client` | SAS Atelier Morel ; Livrables de l’exercice 2027 ; Attestation de présentation ; Ce qui se compose, se signe et se remet ; Livrables remis ; Ce qui se remet |
| N18.1 | `images-module-18/N18.1-notes-conseil-cours-modification`, `images-module-18/N18.1-notes-conseil-cours-modification-apres` | SAS Atelier Morel ; Estimation de l’impôt sur les sociétés 2027iPILIQI calcule sur ce que vous saisissez et cochez ; Notes de conseiliLe conseil est une estimation : elle es… |
| R18.1 | `images-module-18/R18.1-conseil-et-is-dispense-du-4e-acompte`, `images-module-18/R18.1-conseil-et-is-estimation-preparee`, `images-module-18/R18.1-conseil-et-is-estimation-remise`, `images-module-18/R18.1-conseil-et-is-hotel-des-tilleuls-collaboratrice`, `images-module-18/R18.1-conseil-et-is-taux-normal-conditions-non-cochees`, `images-module-18/R18.1-onglets-lettre-de-mission-sans-conseil`, `images-module-18/R18.1-onglets-sans-mission-conseil-0702-claire-d`, `images-module-18/R18.1-onglets-sans-mission-conseil-0702-ines-b`, `images-module-18/R18.1-onglets-sans-role-page-introuvable`, `images-module-18/R18.1-onglets-societe-suspendue` | SAS Lebrun Mobile ; Estimation de l’impôt sur les sociétés 2027iPILIQI calcule sur ce que vous saisissez et cochez ; Notes de conseiliLe conseil est une estimation : elle es… |

## Boutons qui ouvrent

- « Conseil et IS » (N17.2)
- « Page précédente » (N17.3)
- « Page suivante » (N17.3)
- « i » (N18.1)

## Mène à

- `cabinet/banque` : « Banque »
- `cabinet/comptes` : « Comptes »
- `cabinet/controles` : « Contrôles »
- `cabinet/dossiers` : « Dossiers »
- `cabinet/echanges` : « Échanges »
- `cabinet/ecritures` : « Écritures »
- `cabinet/fiche` : « Fiche »
- `cabinet/juridique` : « Juridique »
- `cabinet/mission` : « Mission »
- `cabinet/paie-et-dsn` : « Paie et DSN »
- `cabinet/pieces` : « Pièces »
- `cabinet/synthese` : « Synthèse »
- `cabinet/ventes-et-achats` : « Ventes et achats »
- `societe/charges` : « Charges »
- `societe/ecritures` : « Écritures »
- `societe/tva` : « TVA »

## Tables

- `attestations` : l'attestation de présentation des comptes d'un exercice, ou une attestation particulière, que le signataire signe seul et que le cabinet remet au client, qui en reçoit la copie dans `documents_remis`.
- `cases_formulaires` : la table datée des cases de chaque formulaire : son libellé, et ce qui la remplit, dont les comptes qu'elle range.
- `formulaires_fiscaux` : la liste des formulaires et des modèles de chaque millésime dont PILIQI remplit les cases : CA3, CA12A, comptes annuels et liasse fiscale.
- `plaquettes` : la plaquette d'un exercice, composée par l'équipe du dossier depuis les comptes arrêtés et l'attestation, « Projet » tant que celle-ci n'est pas signée, puis remise au client, qui en reçoit la copie dans `documents_remis`.
- `travaux_conseil` : une note de conseil du cabinet dans un dossier ; elle se remet au client comme pièce jointe d'un échange.

## Lot

- L66, L67, L68, L73, L75, L77

## Fichiers communs

- `commun/cabinet-hors-des-etablissements`, `commun/cabinets-et-liens`, `commun/calcul-des-ventes`, `commun/cloture-et-comptes-annuels`, `commun/comptabilite-du-dossier`, `commun/conservation`, `commun/demandes-repetees`, `commun/developpement-et-securite`, `commun/dossiers-du-cabinet`, `commun/ecrans-et-gestes`, `commun/ecritures-comptables`, `commun/emails-audit-et-fichiers`, `commun/equipe-du-cabinet`, `commun/isolation`, `commun/isolation-cabinets`, `commun/organisation`, `commun/outillage`, `commun/versions-des-regles-fiscales`, `commun/double-authentification`, `commun/tresorerie-et-impots`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`

## Règles

### Autres missions du cabinet

- [MIS43] Impôt sur les sociétés (décision de Claude) : dans « Conseil et IS », PILIQI calcule l'impôt, ses acomptes et le solde sur ce que le comptable saisit et coche ; le comptable relit, enregistre et remet cette estimation, que PILIQI n'enregistre jamais de lui-même ; le propriétaire qui tient sa comptabilité a le même calcul sur sa page « Impôts et taxes » (voir « Comptabilité de la société : clôture, banque et trésorerie », « Trésorerie, impôts et taxes »). Le comptable la prépare, dans le cabinet lié le collaborateur comptable ou le chef de mission du dossier, sur la comptabilité de l'exercice, ses réintégrations et déductions saisies, ou sur un résultat saisi quand la comptabilité n'est pas tenue dans PILIQI, aux taux de la table datée de l'exercice ; le taux réduit ne s'applique que si le comptable coche ses trois conditions : chiffre d'affaires de l'exercice, ramené à douze mois, d'au plus 10 millions d'euros, apprécié, pour une société détenue par une société, sur le chiffre d'affaires de son groupe, fiscalement intégré ou non (Conseil d'État, 13/03/2025, n° 481538 ; impots.gouv.fr, actualité du 14/04/2026), capital entièrement libéré, détenu de manière continue pour 75 % au moins par des personnes physiques ou par une société qui remplit les mêmes conditions (CGI, art. 219, I, b) (décision de Claude, option recommandée). Pendant l'exercice, le résultat des mois tenus se complète d'une part estimée des mois restants et des amortissements pas encore comptés.
  - [MIS44] Chaque acompte est le quart de l'impôt du dernier exercice clos, lu dans la comptabilité (compte `695`) ou saisi ; aucun n'est dû pendant le premier exercice, ni quand cet impôt ne dépasse pas 3 000 € ; le premier, quand il échoit avant la fin du délai de déclaration du dernier exercice clos (le 15 mars pour une clôture au 31 décembre), se calcule sur l'impôt de l'exercice d'avant, et le deuxième le régularise (CGI, art. 1668, 1, et annexe III, art. 359 ; BOI-IS-DECLA-20-10) ; les acomptes versés sont lus dans la comptabilité ou notés ; quand les acomptes versés couvrent l'impôt estimé, la feuille propose de ne pas verser les suivants (« Les acomptes versés couvrent l'impôt estimé : le 4e acompte peut ne pas être versé. »), et quand le dernier acompte dépasserait ce qui reste dû, de le limiter à l'impôt estimé moins les acomptes versés, la case « minoration » du relevé d'acompte cochée (CGI, art. 1668, 4 bis ; BOI-IS-DECLA-20-10, § 400 à 440) ; pour une entreprise dont le chiffre d'affaires atteint 250 millions d'euros, le dernier acompte suit BOI-IS-DECLA-20-10, § 280 et § 310, et la feuille ne propose ni de ne pas verser un acompte ni de le limiter (art. 1668, 1). Quand un acompte est limité ou n'est pas versé, la feuille dit, sans montant, que si l'impôt dû dépasse l'estimation, la différence non versée supporte l'intérêt de retard et la majoration (CGI, art. 1727, 1731 et 1731 A) (décision de Claude, option recommandée).
  - [MIS45] Le comptable enregistre l'estimation, dans le cabinet lié le chef de mission ou le signataire ; c'est une ligne de la société, la même pour l'un et l'autre comptable et pour le propriétaire qui la prépare lui-même ; une estimation enregistrée ne change plus, une nouvelle la remplace, la précédente restant lisible. La société la lit sous « Impôts et taxes » : « Estimation de [auteur] du JJ/MM/AAAA : impôt [montant], acomptes versés [montant], solde estimé [montant] au JJ/MM/AAAA. », l'auteur nommé comme le dit « Cabinets d'expertise comptable ». Un comptable peut y joindre un message à la société.
- [MIS48] Conseil, missions particulières et déclarations complémentaires (décision de Claude, option recommandée) : « Conseil et IS » tient l'estimation de l'impôt sur les sociétés, ligne de la société, et les notes de conseil du cabinet, remises comme pièces jointes d'un échange ; une attestation particulière se remet comme un livrable (voir « Production comptable du cabinet », « Livrables de fin d'exercice ») ; les référentiels des secteurs particuliers (sociétés civiles immobilières, location meublée, associations, exploitations agricoles, groupes) n'entrent pas dans le premier PILIQI, hors la déclaration 2035 d'un dossier en bénéfices non commerciaux. Les déclarations complémentaires (IFU, 2777, taxe sur les salaires, état récapitulatif et enquête statistique des échanges de biens dans l'Union) ne sont que des échéances de la société, datées par le calendrier fiscal, notées faites avec leur pièce ou « sans objet » avec un motif, jamais préparées ni transmises par PILIQI.
