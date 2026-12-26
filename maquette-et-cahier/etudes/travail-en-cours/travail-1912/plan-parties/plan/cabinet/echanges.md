---
paths:
  - "app/Domain/Cabinets/**/Echange*"
  - "app/Domain/Cabinets/**/Message*"
  - "app/Domain/Cabinets/**/DemandeDeDocument*"
  - "app/Domain/Cabinets/**/QuestionDuDossier*"
  - "app/Domain/Cabinets/**/Depot*"
  - "app/Filament/Cabinet/Pages/Messagerie*"
  - "app/Filament/Cabinet/**/Dossier/Echanges*"
  - "app/Filament/Societe/**/Echanges/Fils*"
  - "app/Filament/Societe/**/Echanges/Depots*"
  - "tests/Feature/Cabinets/Echange*"
  - "tests/Browser/Cabinet/Messagerie*"
  - "tests/Browser/Cabinet/Echanges*"
  - "database/migrations/*_create_demandes_documents_table.php"
  - "database/migrations/*_create_documents_remis_table.php"
  - "database/migrations/*_create_fils_messages_table.php"
  - "database/migrations/*_create_lectures_fils_table.php"
  - "database/migrations/*_create_messages_table.php"
  - "database/migrations/*_create_pieces_deposees_table.php"
  - "database/migrations/*_create_questions_dossier_table.php"
  - "database/migrations/*_create_variables_paie_table.php"
---

# Messagerie

Échanges entre le comptable et la société : fils de messages, demandes de documents, questions du dossier, dépôts et leur retrait, échanges « Paie », avis et relances. Deux vues des mêmes données : « Messagerie » et l'onglet « Échanges » du dossier dans l'espace comptable, « Échanges » dans l'espace de la société.

## Boutons qui l’ouvrent

- « Messagerie » (entrée de menu) : Tout compte du cabinet : le propriétaire et chaque membre, selon ses rôles ; un compte ne lit que les fils des dossiers où il a un rôle
- « Échanges » (onglet du dossier) : L'équipe du dossier (signataire, chef de mission, collaborateur comptable, assistant, consultation) et le propriétaire du cabinet, chacun selon ce que son rôle ouvre ; les échanges « Paie » au gestionnaire de paie et au signataire
- « Échanges (espace de la société) » (entrée de menu) : Propriétaire de la société ; administrateur de tous les établissements en lecture seule
- « « Demandes » et « Questions » de « Échanges » (espace de la société) » (onglet) : Propriétaire de la société et comptes de la société à qui s'adressent les demandes et questions du dossier

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Envoyer la réponse | E15.2, F15.7, N15.3, N15.4 | La société répond à une demande ou à une question, par un texte ou des fichiers. | `messages`, `demandes_documents`, `questions_dossier`, `questions_pieces`, `pieces_deposees`, `fichiers_en_controle_societe`, `place_documents` | echanges-cabinet-client.md:17, echanges-cabinet-client.md:26, cabinet-hors-des-etablissements.md:36, place-des-documents.md:13 |
| Envoyer (message) | E15.3, N15.1, N15.2, N15.3, N15.4, N20.1, R15.1, R15.3 | Envoie le message dans le fil, avec ses fichiers joints. | `messages`, `pieces_deposees`, `fichiers_en_controle_societe`, `place_documents` | echanges-cabinet-client.md:16, echanges-cabinet-client.md:19, place-des-documents.md:13 |
| Envoyer (demande de documents) | E15.3, N15.1, N15.2, N15.3, N15.4, N20.1, R15.1, R15.3 | Crée la demande de documents, une par pièce demandée. | `demandes_documents` | echanges-cabinet-client.md:17, echanges-cabinet-client.md:19 |
| Retirer | E15.4, N15.4, N16.10 | La société retire un dépôt dont le comptable n’a rien fait. | `pieces_deposees` | echanges-cabinet-client.md:28 |
| Annuler la demande | N15.2, N20.1, R15.1 | Passe la demande « Annulée ». | `demandes_documents` | echanges-cabinet-client.md:17, echanges-cabinet-client.md:19 |
| Clore | N15.2, N20.1, R15.1 | Clôt la demande ou la question traitée. | `demandes_documents`, `questions_dossier` | echanges-cabinet-client.md:17, echanges-cabinet-client.md:19 |
| Redemander | N15.2, N20.1, R15.1 | Redemande le document de la demande répondue. | `demandes_documents` | echanges-cabinet-client.md:17 |
| Clore le fil | N15.1, N15.2, N20.1, R15.1, R15.3 | Clôt le fil de messages. | `fils_messages` | echanges-cabinet-client.md:19 |
| Je n’ai pas ce document | E15.2, N15.3 | La société répond qu’elle n’a pas le document, avec un mot obligatoire. | `demandes_documents` | echanges-cabinet-client.md:17 |
| Créer le fil | N15.3, R15.1, R15.3 | Ouvre un fil sur un sujet, avec son premier message. | `fils_messages`, `messages`, `pieces_deposees`, `fichiers_en_controle_societe`, `place_documents` | echanges-cabinet-client.md:16, echanges-cabinet-client.md:19, place-des-documents.md:13 |
| Accepter | N16.10 | Accepte la demande de lien : le lien naît avec les établissements et les autorisations proposés, et le dossier naît ou se relie, sans équipe. | `invitations_cabinet`, `liens_cabinet`, `autorisations_cabinet`, `etablissements_cabinet`, `dossiers_cabinet`, `relations_dossier`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements`, `users`, `exercices`, `demandes_documents`, `questions_dossier`, `questions_pieces`, `fils_messages`, `telechargements_documents`, `honoraires_a_facturer` | cabinets.md:43, cabinets.md:55, equipe-du-cabinet.md:61, equipe-du-cabinet.md:63, caisse-et-clotures.md:88, cabinets.md:77 |
| Refuser la demande | N16.10 | Refuse la demande de lien : aucun lien ni dossier ne naît. | `invitations_cabinet` | cabinets.md:43, cabinets.md:96 |
| Envoyer les variables de décembre | N18.4 | La société envoie les variables de paie du mois par un échange « Paie ». | `variables_paie`, `demandes_documents`, `messages` | missions-du-cabinet.md:23, echanges-cabinet-client.md:21 |
| Relancer | N15.2, N20.1, R15.1 | Renvoie l’avis d’un échange en attente, une fois par jour au plus. | `demandes_documents`, `questions_dossier`, `questions_pieces` | echanges-cabinet-client.md:18 |
| Passer en Paie | R15.1 | Pose la marque « Paie » sur l’échange, qui ne s’enlève jamais. | `demandes_documents`, `fils_messages`, `questions_dossier` | echanges-cabinet-client.md:21 |
| Refuser | N16.10 | Refuse la demande de lien : aucun lien ni dossier ne naît. | `invitations_cabinet` | cabinets.md:43, cabinets.md:96 |

### Sans effet

- Lire et signer
- Ajouter une charge
- Comptabiliser la pièce jointe
- Catégoriser l’opération
- Rapprocher la banque
- Joindre des fichiers
- Ajouter une pièce
- Télécharger
- Garder la demande
- Inviter un client

## Tâches

- `documents_remis` : écrite par une tâche de PILIQI à la remise d’un livrable (« Conseil et IS ») et à la lettre de mission signée des deux côtés (« Mission »), puis à sa première ouverture par la société.
- `lectures_fils` : écrite à l’ouverture d’un fil par un compte, pour les fils non lus.

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E15.2 | `images-module-1d/images-module-15-E15.2-089-a-faire` | Échanges ; Avenant au crédit-bail du fourgon ; Lettre de mission 2028 à signer ; Relevé de novembre du compte Crédit Mutuel ; Pièce n° 2027-1184 · Martel Bois ; Absence de M. Perrin du 15 au 19 novem… |
| E15.3 | `images-module-1d/images-module-15-E15.3-090-fil-paie`, `images-module-1d/images-module-15-E15.3-090-fil-vide`, `images-module-1d/images-module-15-E15.3-090-messages` | Échanges ; Vos fils ; Conversation avec le Cabinet Exemple |
| E15.4 | `images-module-1d/images-module-15-E15.4-091-depots-retirer` | Échanges ; Une facture, un ticket de dépense ? ; Vos dépôts |
| F15.7 | `images-module-15/F15.7-089-administrateur`, `images-module-22/F21b.2-F15.7-089-administrateur-bande`, `images-module-22/F21b.2-F15.7-090-administrateur-bande` | Échanges ; Facture du casque audio au nom de la société ; Facture d’achat Mobilteile Großhandel GmbH ; Conversation avec le Cabinet Exemple |
| N15.1 | `images-module-15/N15.1-messagerie-cabinet-vue-marc`, `images-module-15/N15.1-messagerie-cabinet-vue-paul-r-chef-mission` | Messagerie ; Fils ; Fil ouvert ; Tickets de novembre |
| N15.2 | `images-module-15/N15.2-nouvelle-demande`, `images-module-15/N15.2-nouvelle-demande-plusieurs-pieces`, `images-module-15/N15.2-nouvelle-demande-refus` | SAS Atelier Morel ; Demandes au client ; Avenant au crédit-bail du fourgon ; Lettre de mission 2028 à signer ; Absence de M. Perrin du 15 au 19 novembre ; Relevé de novembre du compte Crédit Mutuel ;… |
| N15.3 | `images-module-20/F20.1-N15.3-repondre-refus-fichiers-trop-lourd`, `images-module-15/N15.3-fenetre-nouveau-fil-client-j-morel-j-masson-suje`, `images-module-15/N15.3-fenetre-nouveau-fil-client-j-morel-j-masson-suje-apres`, `images-module-15/N15.3-repondre`, `images-module-15/N15.3-repondre-controle`, `images-module-15/N15.3-repondre-envoyee`, `images-module-15/N15.3-repondre-fichiers`, `images-module-15/N15.3-repondre-photos`, `images-module-15/N15.3-repondre-refus-fichiers`, `images-module-15/N15.3-repondre-sans-document` | Échanges ; Avenant au crédit-bail du fourgon ; Lettre de mission 2028 à signer ; Vos fils ; Conversation avec le Cabinet Exemple |
| N15.4 | `images-module-15/N15.4-anciens-echanges`, `images-module-15/N15.4-mon-expert-comptable-a-faire`, `images-module-15/N15.4-mon-expert-comptable-documents`, `images-module-15/N15.4-mon-expert-comptable-messages` | Messages ; Anciens échanges avec votre expert-comptable ; À faire ; Rachat n° RB-NTE-2027-0415 ; Écart de caisse du 12/11 ; Déjà traité ; Documents ; Vos dépôts |
| N15.7 | `images-module-15/N15.7-messages-mon-cabinet-vus-r-lambert-administrateu` | Échanges ; Vos fils ; Conversation avec le Cabinet Exemple |
| N16.1 | `images-module-16/N16.1-justificatifs-expert-comptable-declare` | SARL Troc Multimédia ; Justificatifs ; Dépôts de novembre 2027 |
| N16.10 | `images-module-26b/N16.10-refus-demande-lien-dr-k`, `images-module-26b/N16.10-refus-demande-lien-dr-k-apres` | Invitations et demandes ; Demandes reçues ; Invitations envoyées ; Demandes de rattachement envoyées |
| N18.4 | `images-module-22/F21b.1-N18.4-societe-compte-paie-en-lecture-seule-bande`, `images-module-18/N18.4-societe-variables-du-mois` | Échanges ; Fil « Paie » ; Variables de décembre 2027 Paie |
| N20.1 | `images-module-20/N20.1-fil-comptable-clos`, `images-module-20/N20.1-relance-envoyee-demande-comptable` | SAS Atelier Morel ; Demandes au client ; Avenant au crédit-bail du fourgon ; Lettre de mission 2028 à signer ; Absence de M. Perrin du 15 au 19 novembre ; Relevé de novembre du compte Crédit Mutuel ;… |
| R15.1 | `images-module-20/F20.1-R15.1-joindre-des-fichiers-trop-lourd`, `images-module-26b/F26.22-R15.1-echanges-lien-termine`, `images-module-15/R15.1-annuler-une-demande`, `images-module-15/R15.1-echanges-cabinet-non-verifie`, `images-module-15/R15.1-echanges-du-dossier`, `images-module-15/R15.1-echanges-gestionnaire-de-paie`, `images-module-15/R15.1-echanges-membre-retire`, `images-module-15/R15.1-echanges-proprietaire-en-lecture`, `images-module-15/R15.1-echanges-question-close-et-fil-clos`, `images-module-15/R15.1-echanges-sans-echange`, `images-module-15/R15.1-echanges-sans-paie`, `images-module-15/R15.1-joindre-des-fichiers`, `images-module-15/R15.1-nouveau-fil`, `images-module-15/R15.1-passer-en-paie`, `images-module-15/R15.1-redemander` | SAS Atelier Morel ; Demandes au client ; Avenant au crédit-bail du fourgon ; Lettre de mission 2028 à signer ; Absence de M. Perrin du 15 au 19 novembre ; Relevé de novembre du compte Crédit Mutuel ;… |
| R15.3 | `images-module-15/R15.3-messagerie`, `images-module-15/R15.3-messagerie-cabinet-non-verifie`, `images-module-15/R15.3-messagerie-gestionnaire-de-paie`, `images-module-15/R15.3-messagerie-vide`, `images-module-15/R15.3-nouveau-fil` | Messagerie ; Fils ; Fil ouvert ; Tickets de novembre ; Variables de paie de novembre |

## Boutons qui ouvrent

- « Fils 3 » (E15.2)
- « Demandes 5 » (E15.2)
- « Questions 1 » (E15.2)
- « Vos dépôts 5 » (E15.2) : E15.4 · Échanges · vos dépôts
- « Voir tout » (E15.2)
- « Nouveau fil » (E15.3) : N15.3 · Échanges · nouveau fil
- « 23/11 photo-note-restaurant.jpg Restaurant L'Établi · 104,00 € Reçu par le cabinet » (E15.4)
- « 22/11 photo-ticket-carburant.jpg Station du Pont · 126,00 € Reçu par le cabinet » (E15.4)
- « 12/11 scierie-durand-novembre.pdf Scierie Durand · 3 744,00 € Reçu par le cabinet » (E15.4)
- « 10/11 facture-martel-QM5631.pdf Quincaillerie Martel · 223,80 € Reçu par le cabinet » (E15.4)
- « 24/11 photo-ticket-carburant-doublon.jpg Station du Pont · 126,00 € Retiré par J. Morel l… » (E15.4)
- « Demandes 2 » (F15.7)
- « Fils » (F15.7)
- « Demandes » (F15.7)
- « Questions » (F15.7)
- « Vos dépôts » (F15.7)
- « Tous 6 » (N15.1)
- « Non lus 4 » (N15.1)
- « Mes dossiers 6 » (N15.1)
- « Échanges » (N15.2)
- « Nouvelle demande » (N15.2) : N15.2 · Nouvelle demande au client
- « i » (N15.2)
- « Document » (N15.2) : N15.2 · Nouvelle demande au client
- « Question » (N15.2) : N15.2 · Nouvelle demande au client
- « 03/12 bon-de-rachat-0415-signe.pdf Réponse à la question de Jean P. Reçu par l’expert-com… » (N15.4)
- « Pièces » (N16.1)
- « Comptes » (N16.1)
- « Tous 7 » (R15.3)
- « Mes dossiers 7 » (R15.3)

## Mène à

- `cabinet/banque` : « Banque », « Catégoriser l’opération », « Rapprocher la banque »
- `cabinet/comptes` : « Comptes »
- `cabinet/conseil-et-is` : « Conseil et IS »
- `cabinet/controles` : « Contrôles »
- `cabinet/dossiers` : « Dossiers », « Retirer »
- `cabinet/ecritures` : « Écritures »
- `cabinet/fiche` : « Accepter », « Fiche »
- `cabinet/inviter-le-client` : « Inviter un client »
- `cabinet/juridique` : « Juridique »
- `cabinet/mission` : « Lire et signer », « Mission »
- `cabinet/paie-et-dsn` : « Contrôles », « Paie et DSN »
- `cabinet/pieces` : « Comptabiliser la pièce jointe », « Pièces », « Voir », « Voir les pièces »
- `cabinet/synthese` : « Synthèse »
- `cabinet/ventes-et-achats` : « Revoir la pièce », « Ventes et achats », « Voir », « Voir la pièce », « Voir les pièces »
- `cabinet/verification` : « Ouvrir la vérification »
- `etablissement/tableau-de-bord` : « Envoyer la réponse »
- `societe/charges` : « Ajouter une charge », « Charges », « Ouvrir les charges », « Voir mes charges »
- `societe/tableau-de-bord` : « Annuler », « Fermer »
- `societe/tva` : « TVA »

## Tables

- `demandes_documents` : un document que le comptable demande à la société, pour une pièce, une opération de banque ou une période ; les fichiers reçus sont dans `pieces_deposees`.
- `documents_remis` : la copie, dans la société, d'une plaquette, d'une attestation ou d'une lettre de mission signée que son cabinet lié lui remet ; une tâche de PILIQI l'écrit dans la société.
- `fils_messages` : un fil de messages entre la société et son comptable, cabinet lié ou expert-comptable déclaré, un par sujet.
- `lectures_fils` : jusqu'où un compte a lu un fil, une ligne par compte et par fil, écrite à l'ouverture du fil ; les fils non lus s'y comparent.
- `messages` : un message d'un fil, écrit par la société, par son comptable ou par PILIQI ; ses pièces jointes sont dans `pieces_deposees`.
- `pieces_deposees` : un fichier d'un échange entre la société et son comptable : joint à un message, à une réponse ou à une question, ou déposé hors d'une demande.
- `questions_dossier` : une question du comptable à la société sur son dossier, hors des pièces de « Ventes et achats », et sa réponse.
- `variables_paie` : une variable de paie du mois d'un salarié, envoyée au comptable par un échange « Paie ».

## Lot

- L49, L52, L56, L70, L67

## Fichiers communs

- `commun/a-faire`, `commun/cabinet-hors-des-etablissements`, `commun/cabinets-et-liens`, `commun/conservation`, `commun/demandes-repetees`, `commun/developpement-et-securite`, `commun/dossiers-du-cabinet`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/equipe-du-cabinet`, `commun/isolation`, `commun/isolation-cabinets`, `commun/organisation`, `commun/outillage`, `commun/vitesse-et-tables-de-totaux`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`

## Règles

<!-- RÈGLES -->
echanges-cabinet-client.md:15
echanges-cabinet-client.md:16
echanges-cabinet-client.md:17
echanges-cabinet-client.md:18
echanges-cabinet-client.md:19
echanges-cabinet-client.md:20
echanges-cabinet-client.md:21
echanges-cabinet-client.md:22
echanges-cabinet-client.md:23
echanges-cabinet-client.md:24
echanges-cabinet-client.md:25
echanges-cabinet-client.md:26
echanges-cabinet-client.md:27
echanges-cabinet-client.md:28
echanges-cabinet-client.md:29
