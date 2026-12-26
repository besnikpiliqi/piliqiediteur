---
paths:
  - "app/Domain/Paie/**"
  - "app/Filament/Cabinet/**/Dossier/PaieEtDsn*"
  - "tests/Feature/Paie/**"
  - "tests/Browser/Cabinet/PaieEtDsn*"
---

# Paie et DSN

Paie et DSN du dossier : journaux de paie déposés, écriture de paie, DSN à déposer et dépôts notés. La société lit et dépose les mêmes données dans « Échanges » et « Rémunérations ».

## Boutons qui l’ouvrent

- « Paie et DSN » (onglet du dossier) : Gestionnaire de paie et signataire du dossier dont la lettre de mission prévoit la paie ; le propriétaire du cabinet, les seuls totaux du mois et l’état des DSN ; chez l’expert-comptable déclaré, sans lettre de mission, sous le partage « paie »

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Noter le dépôt | N18.2 | Note le dépôt de la DSN, avec sa date et son compte rendu. | `dsn_societe`, `pieces_paie`, `fichiers_en_controle_societe` | MIS28, MIS29 |
| Envoyer la demande | N18.4 | Demande à la société les variables du mois par un échange « Paie ». | `demandes_documents` | MIS23, ECH21 |
| Préparer de nouveau | N21.11 | Prépare de nouveau l’export des pièces de paie d’un salarié. | `exports_personnes` | MIS26, DPE60 |
| Préparer le ZIP | N21.11 | Prépare en arrière-plan le ZIP des pièces de paie du salarié nommé. | `exports_personnes` | MIS26, DPE60 |
| Déposer | N18.1 | Dépose les pièces de paie du mois d’un établissement, avec les montants de chaque salarié. | `pieces_paie`, `lignes_paie_mois`, `totaux_paie_mois`, `dsn_societe`, `fichiers_en_controle_societe` | MIS20, MIS21 |
| Déposer en remplaçant le précédent | N18.1, R18.2 | Dépose des pièces de paie à la place de celles du mois. | `pieces_paie`, `lignes_paie_mois`, `totaux_paie_mois`, `dsn_societe`, `fichiers_en_controle_societe` | MIS20, MIS21 |
| Noter le rejet | N18.2 | Note le rejet de la DSN avec son motif : elle revient « à déposer ». | `dsn_societe` | MIS28 |
| Envoyer les variables de décembre | E18.1, N18.1 | La société envoie les variables de paie du mois par un échange « Paie ». | `variables_paie`, `demandes_documents`, `messages` | MIS23, ECH21 |
| Noter le nouveau dépôt | R18.2 | Note le nouveau dépôt d’une DSN rejetée, avec sa date et son compte rendu. | `dsn_societe`, `pieces_paie`, `fichiers_en_controle_societe` | MIS28, MIS29 |
| Envoyer les variables de décembre par l’échange « Paie » | E18.1 | La société envoie les variables de paie du mois par un échange « Paie ». | `variables_paie`, `demandes_documents`, `messages` | MIS23, ECH21 |
| Viser la révision | R18.1 | Le signataire vise toute la révision, avec sa note de synthèse. | `visas_revision` | MET49 |
| Remettre au client | R18.1 | Remet un livrable au client : il est copié dans sa société, avec sa date de remise. | `plaquettes`, `attestations`, `documents_remis` | MIS43, PRO37 |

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

### Autres missions du cabinet

- [MIS18] Où vivent la paie et la vie sociale (décision de Claude, option recommandée) : les faits de la société (pièces de paie, montants de chaque salarié, totaux du mois, DSN et leurs états, associés, décisions des associés, distributions et leurs 2777) sont des lignes de la société cliente ; le propriétaire, l'expert-comptable déclaré et, par le lien actif, le cabinet lié sous les partages « paie » et « juridique » les déposent et les notent, la société les gardant à la fin du lien ou de la déclaration (voir « Isolation : lectures permises aux cabinets et entre cabinets et sociétés »). L'estimation de l'impôt sur les sociétés est aussi une ligne de la société (MIS43, « Impôt sur les sociétés ») ; un projet d'acte ou une note de conseil du cabinet se remet comme pièce jointe d'un échange ; un dossier au lien terminé ne lit plus rien de la paie ni de la vie sociale de la société.
- [MIS27] DSN (décision de Claude) : la DSN d'un mois est due le 5 du mois suivant pour un employeur d'au moins cinquante salariés qui paie dans le mois du travail, le 15 sinon, une échéance qui tombe un jour férié ou non ouvré passant au jour ouvrable suivant ; elle se dépose chaque mois, même sans salaire versé, tant que le compte de l'employeur n'est pas radié (code de la sécurité sociale, R. 133-14 et R. 243-6). L'effectif et le jour de paie se saisissent sur la société ; l'échéance se date par le calendrier fiscal (voir « Production comptable du cabinet », « Échéances de la société »).
  - [MIS28] Chaque DSN d'un mois et d'un établissement employeur est « à déposer », « déposée » (date, compte rendu en pièce) ou « rejetée » (motif) ; une DSN rejetée revient « à déposer ».
  - [MIS29] Un dépôt fait hors de PILIQI se note avec sa date et son compte rendu par le propriétaire, par l'expert-comptable déclaré (« Noté par [nom], expert-comptable déclaré ») ou, sous le partage « paie », par le gestionnaire de paie ou le signataire du cabinet lié, au titre du mandat du signataire, dont le nom et la qualité s'enregistrent ; un dossier sans signataire valable ne note rien (voir « Équipe et dossiers du cabinet », « Signataire »). Une DSN passée sans dépôt noté entre dans l'« À faire » de qui la note (voir « Vendeurs et tableau de bord »).
  - [MIS30] Les organismes prélèvent les cotisations et le prélèvement à la source sur le compte de la société d'après la DSN : PILIQI ne paie rien et ne déplace aucun fonds.
  - [MIS31] Le canal par lequel une DSN partirait de PILIQI attend l'éditeur : tant qu'il n'est pas choisi, aucune DSN ne part de PILIQI.

### Lois à relire avant leur lot · [LOI157] L71 · Social et paie (M19)

- [LOI159] **S220** · Code de la sécurité sociale, R. 133-14 et R. 243-6 (Légifrance), et net-entreprises.fr : la DSN se dépose-t-elle chaque mois, même sans salaire versé (DSN « néant ») ? Les échéances du 5 et du 15 sont confirmées (service-public.gouv.fr, F34059). Règle : « Autres missions du cabinet », « DSN (décision de Claude ».
