---
paths:
  - "app/Domain/Tenancy/**"
  - "app/Models/User.php"
  - "app/Filament/App/Pages/Auth/**"
  - "tests/Feature/Profil/**"
  - "tests/Browser/Profil/**"
  - "**/*{Profil,NouvelleAdresse,AppareilsEtConnexions,TelechargerMesDonnees}*"
  - "**/*{Profil,NouvelleAdresse,AppareilsEtConnexions,TelechargerMesDonnees}*/**"
---

# Votre profil

Nom, adresse e-mail (confirmation de la nouvelle adresse, e-mails EM03 et EM03b) et mot de passe, gestion de la double authentification depuis le profil (P5 à P8, P13, P14, fenêtres N2 : mise en service, changement d’application, nouveaux codes de secours, désactivation, dont les règles sont dans commun/double-authentification), postes reconnus en lecture, appareils et connexions, « Télécharger mes données » du compte. « Mes véhicules » et la page « Postes reconnus » sont dans d’autres parties (parties_d_autres_espaces) ; le profil d’un opérateur de l’éditeur est dans editeur/profil.

## Boutons qui l’ouvrent

- « Votre profil » (entrée de menu) : propriétaire, administrateur, responsable, vendeur, observateur, expert-comptable déclaré, membres du cabinet (menu du compte)
- « Vos appareils et connexions » (sous-menu) : propriétaire, administrateur, responsable, vendeur, observateur, expert-comptable déclaré, membres du cabinet
- « Télécharger mes données » (sous-menu) : propriétaire, administrateur, responsable, vendeur, observateur, expert-comptable déclaré, membres du cabinet

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Confirmer cette adresse | EM03 | La nouvelle adresse, confirmée par son lien, devient celle du compte. | `users` | connexion-et-securite.md:54, connexion-et-securite.md:55, connexion-et-securite.md:61 |
| Enregistrer | N2, N2b, P1, P10, P13, P14, P15, P16, P2, P3, P4, P5, P6, P7, P8, P9 | Enregistre le nom du compte. | `users` | connexion-et-securite.md:53 |
| Changer le mot de passe | N2, N2b, P1, P10, P13, P14, P15, P16, P2, P3, P4, P5, P6, P7, P8, P9 | La fenêtre enregistre le nouveau mot de passe, donné après l’actuel, et ferme les autres sessions. | `users`, `sessions` | connexion-et-securite.md:53, connexion-et-securite.md:62, connexion-et-securite.md:48 |
| Activer | P5 | Met en service l’application d’authentification après le mot de passe et le premier code, et tire les dix codes de secours, pas encore en service. | `users`, `codes_de_secours` | connexion-et-securite.md:36, connexion-et-securite.md:37 |
| Désactiver | N2, P6, P8 | La fenêtre désactive la double authentification là où elle n’est pas obligatoire, avec le mot de passe et un code. | `users`, `codes_de_secours` | connexion-et-securite.md:34, connexion-et-securite.md:36 |
| Générer de nouveaux codes | N2b, P10, P13, P14, P15, P6, P7, P8 | La fenêtre, avec le mot de passe et un code, remplace le lot de codes de secours. | `codes_de_secours` | connexion-et-securite.md:36, connexion-et-securite.md:37 |
| Retirer | N2b, P13, P14, P15, P6, P7 | Retire un appareil de confiance du compte. | `appareils_de_confiance` | connexion-et-securite.md:47 |
| Déconnecter | N2b, P15 | Ferme la session d’un des appareils connectés. | `sessions` | connexion-et-securite.md:58 |
| Déconnecter tous les autres appareils | N2b, P15 | La fenêtre, avec le mot de passe, ferme toutes les autres sessions du compte. | `sessions`, `users` | connexion-et-securite.md:58 |
| Remplacer l’application | P13 | Remplace l’application d’authentification, avec le mot de passe, un code de l’ancienne et un de la nouvelle. | `users` | connexion-et-securite.md:36 |
| Terminer | P14, P6 | Met en service le lot de codes de secours montré. | `codes_de_secours` | connexion-et-securite.md:37 |
| Renvoyer le lien | P2, P3 | Envoie un nouveau lien de confirmation, qui remplace le précédent. | `users` | connexion-et-securite.md:61 |
| Annuler le changement | P2, P3 | Abandonne la nouvelle adresse qui attend sa confirmation. | `users` | connexion-et-securite.md:54 |
| Envoyer le lien | P3 | La fenêtre garde la nouvelle adresse en attente, avec le mot de passe, et envoie son lien de confirmation ; l’ancienne est prévenue. | `users` | connexion-et-securite.md:54, connexion-et-securite.md:55, connexion-et-securite.md:61 |
| Me déconnecter | N2 | Ferme la session du compte, sans rien faire de l’étape demandée. | `sessions` | connexion-et-securite.md:31, ecrans.md:79 |

### Sans effet

- Mettre en service
- Activer la double authentification
- Changer d’adresse
- Changer d’application
- Ajouter un véhicule
- Télécharger mes données
- Télécharger (PDF)
- Copier
- Imprimer
- Télécharger

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| EM03 | `images-module-2b/EM03-nouvelle-adresse` | Confirmez votre nouvelle adresse de connexion |
| EM03b | `images-module-2b/EM03b-ancienne-adresse` | L’adresse de connexion de votre compte PILIQI change |
| N2 | `images-module-2/N2-fenetre-mettre-service-double-authentification-e`, `images-module-2/N2-profil-apres-retrait-appareil-confiance-ligne-di` | Votre rôle exige la double authentification. ; Votre profil ; Votre compte ; Votre nom ; Adresse e-mail de connexion ; Mot de passe ; Double authentification ; Appareils de confiance |
| N2b | `images-module-2b/N2b-liste-appareils-connectes-apres-deconnexion-seul`, `images-module-2b/N2b-profil-apres-retrait-appareil-confiance-ligne-di` | Votre profil ; Votre compte ; Votre nom ; Adresse e-mail de connexion ; Mot de passe ; Double authentification ; Appareils de confiance ; Vos appareils et connexions |
| P1 | `images-module-22/F22.2-P1-profil-vos-donnees-phrase`, `images-module-1d/images-module-2b-P1-profil-proprietaire-v2` | Votre profil ; Votre compte ; Votre nom ; Adresse e-mail de connexion ; Mot de passe ; Double authentification ; Vos données ; Conditions générales acceptées |
| P10 | `images-module-1d/images-module-2b-P10-profil-expert-comptable-v2`, `images-module-1c/images-module-2b-P10-profil-expert-comptable-v2` | Votre profil ; Votre compte ; Votre nom ; Adresse e-mail professionnelle ; Mot de passe ; Double authentification ; Vos données |
| P11 | `images-module-2b/P11-adresse-confirmee-v2`, `images-module-2/P11-adresse-connexion-requise` | Votre adresse est confirmée ; Confirmer votre nouvelle adresse |
| P12 | `images-module-2/P12-adresse-expert-confirmee` | Votre adresse est confirmée |
| P13 | `images-module-1d/images-module-2b-P13-profil-application-changee`, `images-module-1d/images-module-2b-P13-profil-changer-application`, `images-module-1d/images-module-2b-P13-profil-changer-application-attente`, `images-module-1d/images-module-2b-P13-profil-changer-application-code-refuse`, `images-module-1d/images-module-2b-P13-profil-changer-application-mot-de-passe-refuse` | Votre profil ; Votre compte ; Votre nom ; Adresse e-mail de connexion ; Mot de passe ; Double authentification ; Appareils de confiance ; Postes reconnus |
| P14 | `images-module-1d/images-module-2b-P14-profil-nouveaux-codes-etape-1`, `images-module-1d/images-module-2b-P14-profil-nouveaux-codes-etape-2`, `images-module-1d/images-module-2b-P14-profil-nouveaux-codes-etape-2-gardes`, `images-module-1d/images-module-2b-P14-profil-nouveaux-codes-refus` | Votre profil ; Votre compte ; Votre nom ; Adresse e-mail de connexion ; Mot de passe ; Double authentification ; Appareils de confiance ; Postes reconnus |
| P15 | `images-module-1d/images-module-2b-P15-profil-appareils-connexions`, `images-module-1d/images-module-2b-P15-profil-appareils-connexions-vide`, `images-module-1d/images-module-2b-P15-profil-deconnecter-tous`, `images-module-1d/images-module-2b-P15-profil-deconnecter-tous-refus` | Votre profil ; Votre compte ; Votre nom ; Adresse e-mail de connexion ; Mot de passe ; Double authentification ; Appareils de confiance ; Vos appareils et connexions |
| P16 | `images-module-22/F22.2-P16-telecharger-mes-donnees-phrase`, `images-module-1d/images-module-2b-P16-profil-telecharger-mes-donnees` | Votre profil ; Votre compte ; Votre nom ; Adresse e-mail de connexion ; Mot de passe ; Double authentification ; Vos données ; Conditions générales acceptées |
| P2 | `images-module-1d/images-module-2b-P2-profil-adresse-en-attente-v2` | Votre profil ; Votre compte ; Votre nom ; Adresse e-mail de connexion ; Mot de passe ; Double authentification ; Postes reconnus |
| P3 | `images-module-1d/images-module-2-P3-profil-adresse-lien-envoye`, `images-module-1d/images-module-2-P3-profil-changer-adresse`, `images-module-1d/images-module-2-P3-profil-inscription-close` | Votre profil ; Votre compte ; Adresse e-mail de connexion ; Mot de passe ; Votre nom ; Double authentification ; Postes reconnus |
| P4 | `images-module-1d/images-module-2b-P4-profil-mot-de-passe-v2` | Votre profil ; Votre compte ; Votre nom ; Adresse e-mail de connexion ; Mot de passe ; Double authentification ; Postes reconnus |
| P5 | `images-module-1d/images-module-2b-P5-profil-2fa-activer-v2` | Votre profil ; Votre compte ; Votre nom ; Adresse e-mail de connexion ; Mot de passe ; Double authentification ; Postes reconnus |
| P6 | `images-module-2b/P6-profil-codes-de-secours-autre-compte`, `images-module-1d/images-module-2b-P6-profil-codes-de-secours-v2` | Votre profil ; Votre compte ; Votre nom ; Adresse e-mail de contact (facultative) ; Mot de passe ; Double authentification ; Postes reconnus ; Adresse e-mail de connexion |
| P7 | `images-module-1d/images-module-2b-P7-profil-2fa-en-service-v2`, `images-module-1d/images-module-2b-P7-profil-2fa-peu-de-codes` | Votre profil ; Votre compte ; Votre nom ; Adresse e-mail de connexion ; Mot de passe ; Double authentification ; Appareils de confiance ; Postes reconnus |
| P8 | `images-module-2b/P8-profil-2fa-desactiver-v2` | Votre profil ; Votre compte ; Votre nom ; Adresse e-mail de contact (facultative) ; Mot de passe ; Double authentification ; Postes reconnus |
| P9 | `images-module-2b/P9-profil-membre-v2` | Votre profil ; Votre compte ; Votre nom ; Adresse e-mail de contact (facultative) ; Mot de passe ; Double authentification ; Vos données ; Postes reconnus |

## Boutons qui ouvrent

- « Afficher le mot de passe » (P11)
- « i » (P4)

## Mène à

- `acces/connexion` : « Enregistrer », « Me connecter », « P PILIQI »
- `site-public/aide-et-contact` : « Aide », « Aide et contact »
- `site-public/conditions-generales` : « Conditions générales d’utilisation », « Lire », « Télécharger (PDF) »
- `site-public/mentions-legales` : « Mentions légales »
- `site-public/politique-de-confidentialite` : « Politique de confidentialité »
- `societe/charges` : « Ajouter un véhicule »

## Tables

- Aucune à elle.

## Lot

- L07, L80

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/outillage`, `commun/organisation`, `commun/conservation`, `commun/demandes-repetees`, `commun/double-authentification`, `commun/fichiers-recus-et-place`

## Règles

<!-- RÈGLES -->
connexion-et-securite.md:53
connexion-et-securite.md:54
connexion-et-securite.md:55
connexion-et-securite.md:56
connexion-et-securite.md:57
connexion-et-securite.md:58
connexion-et-securite.md:59
connexion-et-securite.md:60
