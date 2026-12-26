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
| Envoyer pour signature | F9.4 | Le signataire signe la lettre de mission et l’envoie au client. | `lettres_mission` | equipe-du-cabinet.md:69 |
| Envoyer l’invitation | R13.3 | Envoie l’invitation du client à son adresse, après le mot de passe redonné. | `invitations_cabinet` | cabinets.md:44, cabinets-suite.md:27 |
| Accepter | R13.3, WC12 | Accepte la demande de lien : le lien naît avec les établissements et les autorisations proposés, et le dossier naît ou se relie, sans équipe. | `invitations_cabinet`, `liens_cabinet`, `autorisations_cabinet`, `etablissements_cabinet`, `dossiers_cabinet`, `relations_dossier`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements`, `users`, `exercices`, `demandes_documents`, `questions_dossier`, `questions_pieces`, `fils_messages`, `telechargements_documents`, `honoraires_a_facturer` | cabinets.md:43, cabinets.md:55, equipe-du-cabinet.md:61, equipe-du-cabinet.md:63, caisse-et-clotures.md:88, cabinets.md:77 |
| Refuser | R13.3, WC12 | Refuse la demande de lien : aucun lien ni dossier ne naît, et la société attend 7 jours avant de la renouveler. | `invitations_cabinet` | cabinets.md:43, cabinets.md:96 |
| Refuser l’invitation | WC12 | Refuse l’invitation du cabinet. | `invitations_cabinet` | cabinets.md:47, cabinets.md:52 |
| Désigner ce cabinet | WC12 | Envoie au cabinet vérifié la demande de lien. | `invitations_cabinet` | cabinets.md:55 |
| Ajouter « Votre comptable » | WC12 | Avec la double authentification, ajoute la fonction tout de suite ; l’invitation d’un cabinet en attente devient le lien dans le même geste. | `fonctions_societe`, `invitations_cabinet`, `liens_cabinet`, `autorisations_cabinet`, `etablissements_cabinet`, `dossiers_cabinet`, `relations_dossier`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | abonnements-formules.md:43, cabinets.md:52, isolation-cabinets.md:63, caisse-et-clotures.md:88 |
| Accepter en ajustant | WC12 | Le propriétaire de la société accepte la demande du cabinet, avec les établissements et les autorisations qu’il choisit : le lien et le dossier naissent. | `invitations_cabinet`, `liens_cabinet`, `autorisations_cabinet`, `etablissements_cabinet`, `dossiers_cabinet`, `relations_dossier`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements`, `users`, `exercices`, `demandes_documents`, `questions_dossier`, `questions_pieces`, `fils_messages`, `telechargements_documents`, `honoraires_a_facturer` | cabinets.md:43, cabinets.md:55, equipe-du-cabinet.md:61, equipe-du-cabinet.md:63, caisse-et-clotures.md:88, cabinets.md:77 |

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
| R13.3 | `images-module-1d/images-module-13-R13.3-inviter-limite-du-jour`, `images-module-1d/images-module-13-R13.3-inviter-sur-piliqi` | Invitations et demandes ; Demandes reçues ; Invitations envoyées ; Demandes de rattachement envoyées |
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

<!-- RÈGLES -->
cabinets-suite.md:27
cabinets-suite.md:28
cabinets-suite.md:29
cabinets-suite.md:30
