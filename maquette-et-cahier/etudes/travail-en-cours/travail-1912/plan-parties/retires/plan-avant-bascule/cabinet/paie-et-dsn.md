---
paths:
  - "app/Domain/Paie/**"
  - "app/Filament/Cabinet/**/Dossier/PaieEtDsn*"
  - "tests/Feature/Paie/**"
  - "tests/Browser/Cabinet/PaieEtDsn*"
---

# Paie et DSN

Paie et DSN du dossier : journaux de paie déposés, écriture de paie, DSN à déposer et dépôts notés. La société lit et dépose les mêmes données dans « Échanges » et « Mon expert-comptable ».

## Boutons qui l’ouvrent

- « Paie et DSN » (onglet du dossier) : Gestionnaire de paie et signataire du dossier dont la lettre de mission prévoit la paie

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Noter le dépôt | N18.2 | Note le dépôt de la DSN, avec sa date et son compte rendu. | `dsn_societe`, `pieces_paie`, `fichiers_en_controle_societe` | missions-du-cabinet.md:28, missions-du-cabinet.md:29 |
| Envoyer la demande | N18.4 | Demande à la société les variables du mois par un échange « Paie ». | `demandes_documents` | missions-du-cabinet.md:23, echanges-cabinet-client.md:21 |
| Préparer de nouveau | N21.11 | Prépare de nouveau l’export des pièces de paie d’un salarié. | `exports_personnes` | missions-du-cabinet.md:26, donnees-personnelles.md:60 |
| Préparer le ZIP | N21.11 | Prépare en arrière-plan le ZIP des pièces de paie du salarié nommé. | `exports_personnes` | missions-du-cabinet.md:26, donnees-personnelles.md:60 |
| Déposer | N18.1 | Dépose les pièces de paie du mois d’un établissement, avec les montants de chaque salarié. | `pieces_paie`, `lignes_paie_mois`, `totaux_paie_mois`, `dsn_societe`, `fichiers_en_controle_societe` | missions-du-cabinet.md:20, missions-du-cabinet.md:21 |
| Déposer en remplaçant le précédent | N18.1, R18.2 | Dépose des pièces de paie à la place de celles du mois. | `pieces_paie`, `lignes_paie_mois`, `totaux_paie_mois`, `dsn_societe`, `fichiers_en_controle_societe` | missions-du-cabinet.md:20, missions-du-cabinet.md:21 |
| Noter le rejet | N18.2 | Note le rejet de la DSN avec son motif : elle revient « à déposer ». | `dsn_societe` | missions-du-cabinet.md:28 |
| Envoyer les variables de décembre | E18.1, N18.1 | La société envoie les variables de paie du mois par un échange « Paie ». | `variables_paie`, `demandes_documents`, `messages` | missions-du-cabinet.md:23, echanges-cabinet-client.md:21 |
| Noter le nouveau dépôt | R18.2 | Note le nouveau dépôt d’une DSN rejetée, avec sa date et son compte rendu. | `dsn_societe`, `pieces_paie`, `fichiers_en_controle_societe` | missions-du-cabinet.md:28, missions-du-cabinet.md:29 |
| Envoyer les variables de décembre par l’échange « Paie » | E18.1 | La société envoie les variables de paie du mois par un échange « Paie ». | `variables_paie`, `demandes_documents`, `messages` | missions-du-cabinet.md:23, echanges-cabinet-client.md:21 |
| Viser la révision | R18.1 | Le signataire vise toute la révision, avec sa note de synthèse. | `visas_revision` | methodes-du-cabinet.md:49 |
| Remettre au client | R18.1 | Remet un livrable au client : il est copié dans sa société, avec sa date de remise. | `plaquettes`, `attestations`, `documents_remis` | missions-du-cabinet.md:43, production-comptable-du-cabinet.md:37 |

### Sans effet

- Télécharger
- Noter le dépôt de la DSN
- Déposer les pièces de paie
- Demander les variables à J. Morel
- Saisir l’écriture de paie
- Préparer les pièces d’un salarié
- Télécharger le ZIP
- Noter la fin de la relation
- Composer la plaquette

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E18.1 | `images-module-18/E18.1-apercu-compte-rendu-dsn-societe` | Rémunérations ; Novembre 2027 ; Pièces de paie de novembre ; DSN de novembre ; DSN des mois passés ; Bulletins de novembre 2027 |
| N18.1 | `images-module-26b/F26.22-N18.1-cabinet-le-depot-remplace-le-precedent`, `images-module-18/N18.1-apercu-piece-paie-deposee-bulletins-journal-paie`, `images-module-18/N18.1-cabinet-deposer-les-pieces-de-paie`, `images-module-18/N18.1-cabinet-ecart-entre-le-brut-et-le-net`, `images-module-18/N18.1-cabinet-le-depot-remplace-le-precedent` | SARL Troc Multimédia ; DSN de novembre · échéance le 15/12/2027 ; Rémunérations ; Novembre 2027 ; Pièces de paie de novembre ; DSN de novembre ; Bulletins de novembre 2027 |
| N18.2 | `images-module-18/N18.2-apercu-compte-rendu-dsn-pdf`, `images-module-18/N18.2-cabinet-dossier-sans-signataire`, `images-module-18/N18.2-cabinet-dsn-rejetee`, `images-module-18/N18.2-cabinet-noter-le-depot-de-la-dsn`, `images-module-18/N18.2-dsn-teletransmise-piliqi-option-question-q18-2` | SAS Atelier Morel ; À faire ; DSN de novembre · échéance le 15/12/2027iLa DSN est due le 15 du mois suivant ; le 5 pour un employeur d’au moins cinqua ; Décembre 2027 : variables ; Pièces de paie de… |
| N18.4 | `images-module-18/N18.4-cabinet-demander-les-variables-du-mois` | SARL Troc Multimédia ; DSN de novembre · échéance le 15/12/2027 |
| N21.11 | `images-module-21/N21.11-pieces-d-un-salarie-expire-cabinet`, `images-module-21/N21.11-pieces-d-un-salarie-inconnu-cabinet`, `images-module-21/N21.11-pieces-d-un-salarie-preparation-cabinet`, `images-module-21/N21.11-pieces-d-un-salarie-saisie-cabinet` | SAS Mobile Express ; À faire ; Établissements employeurs de Mobile Express ; Paris 11e · SIRET 005 569 900 00011 ; DSN de novembre · échéance le 15/12 ; Montreuil · SIRET 005 569 900 00029 ; Vincenne… |
| Q18.2 | `images-module-18/Q18.2-dsn-qui-depose-option-a` | SARL Troc Multimédia ; DSN de novembre · échéance le 15/12/2027 |
| R18.1 | `images-module-18/R18.1-onglets-lettre-de-mission-sans-paie`, `images-module-18/R18.1-onglets-lien-termine-paie-0731-claire-d`, `images-module-18/R18.1-onglets-paie-0702-sarah-v`, `images-module-18/R18.1-onglets-partage-ferme-paie`, `images-module-18/R18.1-onglets-proprietaire-paie-0702-claire-d`, `images-module-18/R18.1-onglets-role-sans-acces-paie-0633-ines-b` | SAS Lebrun Mobile ; Ce que le cabinet ne lit pas ; SARL Café Rivoli ; Fin de la relation avec le client ; Révision de l’exercice 2027 ; Livrables remis ; SAS Maison Ferrand ; DSN de novembre · échéan… |
| R18.2 | `images-module-26b/F14.11a-R18.2-paie-et-dsn-dsn-a-deposer`, `images-module-26b/F18.19-R18.2-paie-et-dsn-dsn-a-deposer`, `images-module-18/R18.2-paie-et-dsn-aucune-paie`, `images-module-18/R18.2-paie-et-dsn-depot-remplace`, `images-module-18/R18.2-paie-et-dsn-dsn-a-deposer`, `images-module-18/R18.2-paie-et-dsn-dsn-deposee`, `images-module-18/R18.2-paie-et-dsn-dsn-rejetee`, `images-module-18/R18.2-paie-et-dsn-etablissements-employeurs`, `images-module-18/R18.2-paie-et-dsn-proprietaire-sans-role` | SAS Atelier Morel ; À faire ; DSN de novembre · échéance le 15/12/2027iLa DSN est due le 15 du mois suivant ; le 5 pour un employeur d’au moins cinqua ; Décembre 2027 : variables ; Pièces de paie de… |
| R21.2 | `images-module-21/R21.2-222-paie-et-dsn-pieces-d-un-salarie`, `images-module-21/R21.2-222-paie-et-dsn-pieces-d-un-salarie-pret` | SAS Mobile Express ; À faire ; Établissements employeurs de Mobile Express ; Paris 11e · SIRET 005 569 900 00011 ; DSN de novembre · échéance le 15/12 ; Décembre 2027 : variables ; Montreuil · SIRET… |

## Boutons qui ouvrent

- « Paie et DSN » (N18.1)
- « i » (N18.2)
- « Ouvrir le compte rendu » (N18.2) : N18.2 · Compte rendu de DSN · aperçu · PILIQI
- « Fiche » (R18.1)
- « Contrôles » (R18.1)
- « Mission » (R18.1)
- « Synthèse » (R18.1)
- « Pièces » (R18.1)
- « Conseil et IS » (R18.1)
- « Échanges » (R18.1)

## Mène à

- `cabinet/banque` : « Banque »
- `cabinet/comptes` : « Comptes »
- `cabinet/conseil-et-is` : « Conseil et IS »
- `cabinet/controles` : « Contrôles »
- `cabinet/dossiers` : « Dossiers »
- `cabinet/echanges` : « Envoyer la demande », « Ouvrir l’échange « Paie » », « Échanges »
- `cabinet/ecritures` : « Saisir l’écriture de paie », « Écritures »
- `cabinet/fiche` : « Fiche »
- `cabinet/identification-du-client` : « Noter la fin de la relation »
- `cabinet/juridique` : « Juridique »
- `cabinet/mission` : « Mission »
- `cabinet/pieces` : « Pièces »
- `cabinet/synthese` : « Synthèse »
- `cabinet/ventes-et-achats` : « Ventes et achats »
- `societe/charges` : « Charges »
- `societe/tva` : « TVA »

## Tables

- Aucune à elle.

## Lot

- L71

## Fichiers communs

- `commun/a-faire`, `commun/cabinet-hors-des-etablissements`, `commun/cabinets-et-liens`, `commun/conservation`, `commun/demandes-repetees`, `commun/developpement-et-securite`, `commun/dossiers-du-cabinet`, `commun/ecrans-et-gestes`, `commun/ecritures-comptables`, `commun/emails-audit-et-fichiers`, `commun/equipe-du-cabinet`, `commun/isolation`, `commun/isolation-cabinets`, `commun/organisation`, `commun/outillage`, `commun/paie-du-dossier`, `commun/versions-des-regles-fiscales`, `commun/fichiers-recus-et-place`

## Règles

<!-- RÈGLES -->
lois-a-relire.md:157
lois-a-relire.md:159
missions-du-cabinet.md:18
missions-du-cabinet.md:27
missions-du-cabinet.md:28
missions-du-cabinet.md:29
missions-du-cabinet.md:30
missions-du-cabinet.md:31
