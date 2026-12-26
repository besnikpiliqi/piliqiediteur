---
paths:
  - "app/Filament/Cabinet/**/Dossier/Mission*"
  - "app/Domain/Production/**/LettreDeMission*"
  - "app/Domain/Production/**/Mission*"
  - "tests/Feature/Production/LettreDeMission*"
  - "tests/Browser/Cabinet/Mission*"
  - "database/migrations/*_create_etablissements_facturation_dossier_table.php"
  - "database/migrations/*_create_honoraires_dossier_table.php"
  - "database/migrations/*_create_lettres_mission_table.php"
  - "database/migrations/*_create_missions_dossier_table.php"
  - "database/migrations/*_create_paiements_sous_mandat_table.php"
---

# Mission

Mission du dossier d'un cabinet lié : lettre de mission et ses versions, signature, dépôt hors de PILIQI, missions qui ouvrent les onglets, temps passé et budget, attestation particulière. La société lit la lettre, la signe et voit ses factures d'honoraires dans « Mon expert-comptable ».

## Boutons qui l’ouvrent

- « Mission » (onglet du dossier) : Signataire et chef de mission (lettre, temps et rentabilité) ; chaque membre pour son temps
- « Lettre de mission » (onglet du dossier) : Chef de mission et signataire du dossier pendant sa mise en place
- « Lettre de mission, dans « Mon expert-comptable » (espace de la société) » (page hors menu) : Propriétaire de la société ; administrateur de tous les établissements en lecture seule ; la signature de la lettre par le propriétaire seul, aussi depuis l'« À faire »

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Signer la lettre | N15.2, N17.6, N17.7 | Le propriétaire du client signe la lettre de mission, qui se fige et se copie dans sa société. | `lettres_mission`, `documents_remis` | equipe-du-cabinet.md:68, equipe-du-cabinet.md:69 |
| Signer pour le cabinet | N17.16, N17.6, R17.4 | Le signataire signe la lettre de mission, avec la double authentification. | `lettres_mission` | equipe-du-cabinet.md:69 |
| Enregistrer le brouillon | N17.16, N17.6 | Enregistre la lettre en brouillon, avec ses missions et ses honoraires. | `lettres_mission`, `missions_dossier`, `honoraires_dossier` | methodes-du-cabinet.md:60, equipe-du-cabinet.md:67 |
| Repartir du modèle | N17.16, N17.6 | Recopie dans la lettre les textes du modèle en vigueur. | `lettres_mission`, `missions_dossier` | methodes-du-cabinet.md:61 |
| Préparer la lettre | N17.16 | Copie dans une nouvelle lettre les textes du modèle et les missions choisis. | `lettres_mission`, `missions_dossier`, `honoraires_dossier` | methodes-du-cabinet.md:60 |
| Déposer la lettre | N17.6 | Dépose au dossier la lettre signée hors de PILIQI, avec sa date, sans valoir signature. | `pieces_dossier`, `place_documents` | equipe-du-cabinet.md:69, place-des-documents.md:25 |
| Envoyer au client | N17.6 | Envoie au client la lettre signée par le signataire. | `lettres_mission` | equipe-du-cabinet.md:69 |
| Envoyer la réponse | N15.2 | La société répond à la demande du cabinet, par un texte ou des fichiers. | `messages`, `demandes_documents`, `questions_dossier`, `pieces_deposees`, `fichiers_en_controle_societe`, `place_documents` | echanges-cabinet-client.md:17, echanges-cabinet-client.md:26 |
| Je n’ai pas ce document | N15.2 | La société répond qu’elle n’a pas le document, avec un mot obligatoire. | `demandes_documents` | echanges-cabinet-client.md:17 |
| Changer l’établissement | R17.4 | La fenêtre change l’établissement de facturation du dossier, pour ses factures suivantes seulement. | `dossiers_cabinet` | equipe-du-cabinet.md:63 |
| Noter le paiement | R17.4 | Note un impôt ou une cotisation payé par le cabinet sous mandat spécial, avec sa pièce ; PILIQI ne paie rien. | `paiements_sous_mandat`, `pieces_dossier`, `place_documents` | missions-du-cabinet.md:17, place-des-documents.md:25 |

### Sans effet

- Lire et signer
- Poser une question au cabinet
- Déposer la lettre signée hors de PILIQI
- Télécharger le PDF
- Saisir mon temps
- Télécharger
- Déposer une ancienne lettre papier
- Changer l’établissement de facturation
- Noter un paiement fait sous mandat spécial
- Choisir un fichier

## Tâches

- `etablissements_facturation_dossier` : écrite à la naissance de la fiche client du dossier (« Depuis un dossier », dans l’établissement de facturation) et à un changement d’établissement de facturation (voir les points ouverts).
- `paiements_sous_mandat` : aucun bouton ne l’écrit : voir les points ouverts.

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E17.2 | `images-module-1d/images-module-17-E17.2-mission-et-honoraires-lettre-signee-par-les-deux-cotes` | Mon expert-comptable ; Votre cabinet : Cabinet Exemple ; Votre lettre de mission ; Lettre de mission 2028 ; Qui fait quoi ; Le cabinet ; Vous |
| N15.2 | `images-module-15/N15.2-signature-lettre-mission-proprietaire-client-lec` | Échanges ; Avenant au crédit-bail du fourgon ; Lettre de mission 2028 à signer ; Relevé de novembre du compte Crédit Mutuel ; Pièce n° 2027-1184 · Martel Bois ; Absence de M. Perrin du 15 au 19 novem… |
| N17.16 | `images-module-17/N17.16-fenetre-preparer-la-lettre-de-mission`, `images-module-17/N17.16-fenetre-preparer-la-lettre-de-mission-apres`, `images-module-17/N17.16-fenetre-preparer-la-lettre-de-mission-premiere-lettre`, `images-module-17/N17.16-fenetre-preparer-la-lettre-de-mission-refus`, `images-module-17/N17.16-fenetre-preparer-la-lettre-de-mission-sans-modele` | SAS Atelier Morel ; Lettre de mission 2028 ; D’après le modèle « Présentation et paie » du 01/12/2027 ; Préalables du dossier |
| N17.4 | `images-module-17/N17.4-temps-passe-du-dossier-par-membre` | SAS Atelier Morel ; Temps passé · dossier 0427 ; Par membre, par mission et par mois |
| N17.6 | `images-module-18/F18.6-N17.6-lettre-de-mission-signer-pour-le-cabinet`, `images-module-17/N17.6-lettre-de-mission-deposer-hors-de-piliqi`, `images-module-17/N17.6-lettre-de-mission-envoyer-au-client-et-versions`, `images-module-1d/images-module-17-N17.6-lettre-de-mission-mandat-special-de-paiement`, `images-module-17/N17.6-lettre-de-mission-modele-et-rubriques` | SAS Atelier Morel ; Lettre de mission 2028 ; Le modèle du cabinet ; Préalables du dossier ; Dr A. K., médecin ; Lettre de mission ; Ancienne lettre papier ; Lettre signée par le cabinet |
| N17.7 | `images-module-17/N17.7-lecture-pdf-lettre-mission-version-2`, `images-module-1d/images-module-17-N17.7-lettre-de-mission-lecture-par-un-administrateur`, `images-module-17/N17.7-lettre-de-mission-signature-du-client` | Mon expert-comptable ; Votre cabinet : Cabinet Exemple ; Votre lettre de mission ; Lettre de mission 2028 ; Qui fait quoi ; Le cabinet ; Vous |
| R17.4 | `images-module-1d/images-module-17-R17.4-fenetre-changer-l-etablissement-de-facturation`, `images-module-1d/images-module-17-R17.4-fenetre-noter-un-paiement-sous-mandat`, `images-module-17/R17.4-mission-chef-de-mission`, `images-module-17/R17.4-mission-collaboratrice-son-temps`, `images-module-17/R17.4-mission-lettre-non-signee`, `images-module-17/R17.4-mission-signataire-lettre-a-signer`, `images-module-17/R17.4-mission-temps-au-dela-du-budget` | SAS Atelier Morel ; Lettre de mission ; Lettre de mission 2028 ; Temps passé en 2027 ; Établissement de facturation ; Honoraires facturés ; Paiements sous mandat spécial ; SAS Mobile Express |

## Boutons qui ouvrent

- « Lire la lettre » (E17.2) : N17.7 · Lettre de mission · lecture du PDF · PILIQI
- « Fils 3 » (N15.2)
- « Demandes 5 » (N15.2)
- « Questions 1 » (N15.2)
- « Voir tout » (N15.2)
- « Mission » (N17.16)
- « Fiche » (N17.6)
- « Contrôles » (N17.6)
- « Lire la lettre (PDF, version 2) » (N17.7) : N17.7 · Lettre de mission · lecture du PDF · PILIQI
- « Rédiger » (R17.4) : N17.6 · Lettre de mission · modèle et rubriques
- « TVA » (R17.4)

## Mène à

- `cabinet/banque` : « Banque »
- `cabinet/comptes` : « Comptes »
- `cabinet/conseil-et-is` : « Conseil et IS », « Déclaration 2035 »
- `cabinet/controles` : « Contrôles »
- `cabinet/dossiers` : « Dossiers »
- `cabinet/echanges` : « Annuler », « Fermer », « Lire et signer », « Poser une question au cabinet », « Vos dépôts 5 », « Échanges »
- `cabinet/ecritures` : « Écritures »
- `cabinet/fiche` : « Fiche »
- `cabinet/juridique` : « Juridique »
- `cabinet/mon-temps` : « Saisir mon temps »
- `cabinet/paie-et-dsn` : « Paie et DSN »
- `cabinet/pieces` : « Pièces »
- `cabinet/recettes-et-depenses` : « Recettes et dépenses »
- `cabinet/synthese` : « Annuler », « Fermer », « Synthèse »
- `cabinet/ventes-et-achats` : « Ventes et achats »
- `societe/charges` : « Charges »
- `societe/tva` : « TVA »

## Tables

- `etablissements_facturation_dossier` : l'historique des établissements de facturation d'un dossier et de sa fiche client dans chacun, par lequel l'onglet « Mission » trouve toutes ses factures d'honoraires ; une ligne naît avec la fiche, ou avec sa reprise à un changement d'établissement.
- `honoraires_dossier` : un honoraire que fixe une lettre de mission, hors taxe : forfait de chaque période, provision, temps passé, travail en plus ou honoraire lié à un résultat.
- `lettres_mission` : une lettre de mission d'un dossier, une ligne par version, que le signataire signe d'abord, puis le propriétaire du client ; la société la lit et la signe par les seules fonctions de la base faites pour cela, filtrées par `client_societe_id` et son lien actif.
- `missions_dossier` : une mission d'une lettre de mission, une ligne par type, avec ses textes copiés du modèle.
- `paiements_sous_mandat` : la note d'un paiement de cotisations ou d'impôt que le cabinet a fait hors de PILIQI au nom du client, sous le mandat spécial de sa lettre de mission.

## Lot

- L47, L69, L75

## Fichiers communs

- `commun/a-faire`, `commun/cabinet-hors-des-etablissements`, `commun/cabinets-et-liens`, `commun/conservation`, `commun/demandes-repetees`, `commun/developpement-et-securite`, `commun/dossiers-du-cabinet`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/equipe-du-cabinet`, `commun/isolation`, `commun/isolation-cabinets`, `commun/methodes-du-cabinet`, `commun/organisation`, `commun/outillage`, `commun/double-authentification`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`

## Règles

<!-- RÈGLES -->
missions-du-cabinet.md:15
missions-du-cabinet.md:16
missions-du-cabinet.md:17
