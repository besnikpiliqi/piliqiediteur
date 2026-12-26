---
paths:
  - "app/Domain/Cabinets/**/Inviter*"
  - "app/Domain/Cabinets/**/Invitation*"
  - "app/Filament/Cabinet/**/Dossier/Inviter*"
  - "tests/Feature/Cabinets/Invitation*"
  - "tests/Browser/Cabinet/InviterLeClient*"
  - "app/Filament/Cabinet/Pages/NouveauDossier*"
  - "app/Filament/Cabinet/**/Dossier/MiseEnPlace*"
  - "app/Domain/Cabinets/**/CreerUnDossier*"
  - "app/Domain/Production/**/MiseEnPlace*"
  - "tests/Feature/Cabinets/NouveauDossier*"
  - "tests/Browser/Cabinet/NouveauDossier*"
  - "tests/Browser/Cabinet/MiseEnPlace*"
  - "database/migrations/*_create_invitations_cabinet_table.php"
---

# Inviter un client et mise en place

Invitation d'un client par son SIREN et une adresse e-mail, avec les établissements et les activités choisis, ou demande de rattachement d'une société déjà inscrite ; puis la page « Mise en place », qui suit les étapes du dossier né de ce lien. La page d'acceptation /invitation-cabinet/{jeton} est à societe/cabinet-comptable.

## Boutons qui l’ouvrent

- « Inviter le client » (étape) : Propriétaire du cabinet seul
- « Inviter un client » (entrée de menu) : Propriétaire du cabinet seul
- « Mise en place » (onglet du dossier) : Propriétaire du cabinet et équipe du dossier pendant sa mise en place, chacun selon son rôle

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Envoyer pour signature | F9.4 | Le signataire signe la lettre de mission et l’envoie au client. | `lettres_mission` | EQC69 |
| Cocher (mandats et accès) | F9.4 | Note le jour où le client donne l’accès à son espace professionnel ou le mandat SEPA des honoraires. | `dossiers_cabinet` | EQC88 |
| Envoyer l’invitation | R13.3 | Envoie l’invitation du client à son adresse, après le mot de passe redonné. | `invitations_cabinet` | CAB44, CBS27 |
| Accepter | R13.3, WC12 | Accepte la demande de lien : le lien naît avec les établissements et les autorisations proposés, et le dossier naît ou se relie, sans équipe. | `invitations_cabinet`, `liens_cabinet`, `autorisations_cabinet`, `etablissements_cabinet`, `dossiers_cabinet`, `relations_dossier`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements`, `users`, `exercices`, `demandes_documents`, `questions_dossier`, `questions_pieces`, `fils_messages`, `telechargements_documents`, `honoraires_a_facturer` | CAB43, CAB55, EQC61, EQC63, CAC88, CAB77 |
| Refuser | R13.3, WC12 | Refuse la demande de lien : aucun lien ni dossier ne naît, et la société attend 7 jours avant de la renouveler. | `invitations_cabinet` | CAB43, CAB96 |
| Refuser l’invitation | WC12 | Refuse l’invitation du cabinet. | `invitations_cabinet` | CAB47, CAB52 |
| Désigner ce cabinet | WC12 | Envoie au cabinet vérifié la demande de lien. | `invitations_cabinet` | CAB55 |
| Ajouter « Votre comptable » | WC12 | Avec la double authentification, ajoute la fonction tout de suite ; l’invitation d’un cabinet en attente devient le lien dans le même geste. | `fonctions_societe`, `invitations_cabinet`, `liens_cabinet`, `autorisations_cabinet`, `etablissements_cabinet`, `dossiers_cabinet`, `relations_dossier`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | AFO43, CAB52, ISC63, CAC88 |
| Accepter en ajustant | WC12 | Le propriétaire de la société accepte la demande du cabinet, avec les établissements et les autorisations qu’il choisit : le lien et le dossier naissent. | `invitations_cabinet`, `liens_cabinet`, `autorisations_cabinet`, `etablissements_cabinet`, `dossiers_cabinet`, `relations_dossier`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements`, `users`, `exercices`, `demandes_documents`, `questions_dossier`, `questions_pieces`, `fils_messages`, `telechargements_documents`, `honoraires_a_facturer` | CAB43, CAB55, EQC61, EQC63, CAC88, CAB77 |

### Sans effet

- Composer l’équipe
- Vérifier l’identité
- Préparer le bilan d’ouverture
- Inviter le client
- Inviter sur PILIQI
- Inviter un client
- Retirer
- Se connecter
- Continuer

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| F9.4 | `images-module-09/F9.4-dossier-du-cabinet-date-de-l-obligation` | SARL Boulangerie des Quais ; Mise en place du dossier ; Étapes ; Paramétré automatiquement ; Prochaines obligations |
| R13.3 | `images-module-1d/images-module-13-R13.3-inviter-limite-du-jour`, `images-module-1d/images-module-13-R13.3-inviter-metier-de-la-sante`, `images-module-1d/images-module-13-R13.3-inviter-sur-piliqi` | Invitations et demandes ; Demandes reçues ; Invitations envoyées ; Demandes de rattachement envoyées |
| WC12 | `images-module-1d/images-module-24-WC12-date-du-depart-la-ou-un-lien-naitrait` | Cabinet Exemple vous invite sur PILIQI ; Cabinet Exemple vous demande de rattacher votre société ; Ajouter « Votre comptable » ; Cabinet Exemple ; Accepter la demande du Dr A. K. ; Établissement de f… |

## Boutons qui ouvrent

- « Mise en place » (F9.4)
- « Fiche du dossier » (F9.4)
- « Lettre de mission » (F9.4)
- « Afficher le mot de passe » (R13.3)

## Mène à

- `cabinet/dossiers` : « Annuler », « Dossiers », « Envoyer l’invitation », « Fermer », « Retirer »
- `cabinet/echanges` : « Refuser »
- `cabinet/fiche` : « Accepter »
- `cabinet/identification-du-client` : « Vérifier l’identité »
- `cabinet/mission` : « Relire »
- `site-public/conditions-generales` : « Conditions générales d’utilisation »
- `site-public/mentions-legales` : « Mentions légales »
- `site-public/politique-de-confidentialite` : « Politique de confidentialité »
- `societe/tenue-de-l-exercice` : « Préparer le bilan d’ouverture »

## Tables

- `invitations_cabinet` : une invitation d'un cabinet à une entreprise, ou une demande de lien entre un cabinet et une société, dans un sens ou dans l'autre ; la société y lit, y envoie, y retire et y répond par les seules fonctions de la base faites pour cela, filtrées par `client_societe_id`.

## Lot

- L48, L53

## Fichiers communs

- `commun/cabinet-hors-des-etablissements`, `commun/cabinets-et-liens`, `commun/conservation`, `commun/demandes-repetees`, `commun/developpement-et-securite`, `commun/dossiers-du-cabinet`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/equipe-du-cabinet`, `commun/isolation`, `commun/isolation-cabinets`, `commun/isolation-espace-de-la-societe`, `commun/organisation`, `commun/outillage`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/versions-des-regles-fiscales`

## Règles

### Cabinets d'expertise comptable, suite · Invitation d'un client

- [CBS27] La fenêtre « Inviter un client » demande le SIREN, l'adresse e-mail à laquelle part le lien, l'établissement de facturation du cabinet, proposé d'office quand le cabinet n'en a qu'un, et les établissements et leurs activités, choisis dans la liste lue au seul répertoire Sirene, puis redemande le mot de passe ; elle est la même que le SIREN soit inscrit ou non et ne demande aucun téléphone (décision de Claude, option recommandée).
- [CBS28] Son aide dit qu'une invitation refusée, retirée ou expirée ne laisse aucun dossier, et que la vigilance déjà faite reste alors au cabinet, qui la garde lui-même cinq ans (décision de Claude, option recommandée).
- [CBS29] La liste des invitations montre les invitations ouvertes et « En attente », sans dossier ; aucun dossier ne se crée à la main : un dossier naît seulement dans la transaction d'un lien (voir « Équipe et dossiers du cabinet ») (décision de Claude, option recommandée).
- [CBS30] Une invitation ouverte d'un SIREN qu'une société prend en s'abonnant avant qu'elle soit acceptée devient caduque dans la transaction où la société prend ce SIREN, avant sa validation, « Close » pour le cabinet, sans la raison (voir « Isolation : lectures permises aux cabinets et entre cabinets et sociétés », « pour les rendre caduques ») ; le cabinet n'apprend l'inscription qu'en invitant de nouveau ce SIREN par « Inviter un client », l'invitation devenant alors une demande de rattachement (voir « Équipe et dossiers du cabinet ») (décision de Claude, option recommandée, QW30-11).
