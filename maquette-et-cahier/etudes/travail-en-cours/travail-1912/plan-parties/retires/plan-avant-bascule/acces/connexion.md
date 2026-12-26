---
paths:
  - "app/Domain/Tenancy/**"
  - "app/Models/User.php"
  - "app/Filament/App/Pages/Auth/**"
  - "app/Http/Controllers/Auth/**"
  - "tests/Feature/Connexion/**"
  - "tests/Browser/Connexion/**"
  - "**/*{Connexion,MotDePasse,Identifiant,Session,Authentification,Secours,Appareil,AlerteSecurite}*"
  - "**/*{Connexion,MotDePasse,Identifiant,Session,Authentification,Secours,Appareil,AlerteSecurite}*/**"
  - "database/migrations/*_create_appareils_de_confiance_table.php"
  - "database/migrations/*_create_codes_de_secours_table.php"
  - "database/migrations/*_create_sessions_table.php"
---

# Connexion, double authentification et accès perdu

Identifiant de 8 chiffres, connexion (adresse ou identifiant), essais manqués, sessions et leur durée, « Rester connecté », écrans de la double authentification à la connexion (code, code de secours, mise en service à la première connexion, rappel du secret professionnel d’un membre du cabinet, code redemandé pour un geste sensible), premier mot de passe, mot de passe oublié, accès perdu et redonné, alertes de sécurité (e-mails EM04, EM05, EM08 à EM10e), nouvelle version des conditions générales acceptée à la connexion (C6), fin de session (C1). Tables : doubles_authentifications, codes_de_secours, identifiants (et les colonnes de connexion de users) ; elle décrit aussi les tables de Laravel sessions et password_reset_tokens, rangées dans « tables_techniques ». Les règles de la double authentification (connexion-et-securite.md:33-47) sont dans commun/double-authentification, celles des conditions générales dans commun/conditions-generales ; la connexion des opérateurs de l’éditeur est dans editeur/connexion, la récupération de l’accès du propriétaire dans editeur/recuperations.

## Boutons qui l’ouvrent

- « Se connecter » (page publique) : propriétaire, administrateur, responsable, vendeur, observateur, expert-comptable déclaré, membres du cabinet
- « Mot de passe oublié » (page hors menu) : propriétaire
- « Double authentification à la connexion (code, code de secours, appareil de confiance, mise en service exigée) » (étape) : propriétaire, administrateur, responsable, vendeur, observateur, expert-comptable déclaré, membres du cabinet
- « Premier mot de passe et nouveau mot de passe imposé » (étape) : propriétaire, administrateur, responsable, vendeur, observateur, expert-comptable déclaré, membres du cabinet
- « Les conditions générales changent » (étape) : propriétaire
- « Confirmez avec la double authentification (geste sensible) » (étape) : propriétaire, administrateur, responsable, vendeur, observateur, expert-comptable déclaré, membres du cabinet
- « Déconnexion (menu du compte des trois espaces) » (entrée de menu) : propriétaire, administrateur, responsable, vendeur, observateur, expert-comptable déclaré, membres du cabinet

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Se connecter | C1, C2, C3, C4, C5 | Vérifie l’adresse ou l’identifiant et le mot de passe, ouvre la session et note la connexion ; la double authentification suit là où le compte l’a. | `sessions`, `users`, `postes_reconnus`, `notifications` | connexion-et-securite.md:21, connexion-et-securite.md:26, connexion-et-securite.md:31 |
| Accepter et continuer | C6 | Garde sur le compte la version des conditions générales acceptée et son instant. | `users` | comptes-et-equipe.md:23, comptes-et-equipe.md:24 |
| Vérifier | D1, D2, D3, D4, D7 | Vérifie le code de l’application ou un code de secours, qui ne sert qu’une fois, et ouvre la session ; la case cochée fait de l’appareil un appareil de confiance. | `users`, `sessions`, `codes_de_secours`, `appareils_de_confiance` | connexion-et-securite.md:33, connexion-et-securite.md:47 |
| Choisir mon mot de passe | D1.2, EM05, M2, M3, M4 | Garde le mot de passe choisi par la personne avant toute autre page ; un lien qui y mène ne sert qu’une fois. | `users`, `sessions`, `notifications` | connexion-et-securite.md:62, connexion-et-securite.md:69, connexion-et-securite.md:70 |
| Envoyer le lien | M1 | Envoie au propriétaire un lien de 60 minutes pour choisir un nouveau mot de passe, avec la même réponse que l’adresse existe ou non. | `users` | connexion-et-securite.md:27, connexion-et-securite.md:61 |
| Enregistrer et continuer | M5 | Remplace le mot de passe que l’éditeur tient pour compromis, avant toute autre page. | `users`, `sessions` | connexion-et-securite.md:84 |
| Enregistrer | N14, N2b | Bouton du profil derrière la confirmation : enregistre le nom (action de `acces/profil`). | `users` | connexion-et-securite.md:53 |
| Changer le mot de passe | N14, N2b | Bouton du profil derrière la confirmation : sa fenêtre enregistre le nouveau mot de passe et ferme les autres sessions (action de `acces/profil`). | `users`, `sessions` | connexion-et-securite.md:53, connexion-et-securite.md:62 |
| Générer de nouveaux codes | N14, N2b | Bouton du profil derrière la confirmation : sa fenêtre remplace le lot de codes de secours (action de `acces/profil`). | `codes_de_secours` | connexion-et-securite.md:36, connexion-et-securite.md:37 |
| Retirer | N14, N2b | Bouton du profil derrière la confirmation : retire un appareil de confiance (action de `acces/profil`). | `appareils_de_confiance` | connexion-et-securite.md:47 |
| Confirmer | N14, N2b | Vérifie le code redemandé ou un code de secours, qui ne sert qu’une fois, puis le geste sensible s’enregistre dans sa partie. | `users`, `codes_de_secours` | connexion-et-securite.md:33, connexion-et-securite.md:40, connexion-et-securite.md:44 |
| Activer | N2 | Met en service l’application d’authentification après le mot de passe et le premier code, et tire les dix codes de secours, pas encore en service. | `users`, `codes_de_secours` | connexion-et-securite.md:36, connexion-et-securite.md:37 |
| Terminer | N2 | Met en service le lot de codes de secours montré. | `codes_de_secours` | connexion-et-securite.md:37 |
| J’ai lu | Q13.4 | Garde la version et l’instant de la lecture du rappel du secret professionnel. | `users` | connexion-et-securite.md:35 |
| Me déconnecter | D1.2 | Ferme la session du compte, sans rien faire de l’étape demandée. | `sessions` | connexion-et-securite.md:31, ecrans.md:79 |

### Sans effet

- Inscrire ma société
- Télécharger (PDF)
- Utiliser un code de secours
- Annuler la connexion
- Je n’ai plus de code
- Activer la double authentification
- Écrire à l’éditeur
- Choisir un nouveau mot de passe
- Redemander un lien
- Changer d’adresse
- Changer d’application
- Copier
- Imprimer
- Télécharger

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| C1 | `images-module-2b/C1-connexion-proprietaire-v2`, `images-module-2b/C1-connexion-session-terminee`, `images-module-2b/C1-connexion-v2` | Se connecter |
| C2 | `images-module-2b/C2-connexion-erreur-v2`, `images-module-2b/C2-connexion-forme-v2` | Se connecter |
| C3 | `images-module-2b/C3-connexion-attente-v2` | Se connecter |
| C4 | `images-module-2b/C4-connexion-poste-non-reconnu-v2` | Se connecter |
| C5 | `images-module-2b/C5-connexion-compte-ferme-v2` | Se connecter |
| C6 | `images-module-2b/C6-conditions-changent`, `images-module-2b/C6-conditions-changent-acceptees` | Les conditions générales changent |
| D1 | `images-module-2b/D1-2fa-code-v2` | Vérification en deux étapes ; Code à six chiffres |
| D1.2 | `images-module-1b/D1.2-premier-mot-de-passe-journal-d-audit` | Choisissez votre mot de passe ; Voie courte ; Voie longue |
| D2 | `images-module-2/D2-2fa-code-faux` | Vérification en deux étapes ; Code à six chiffres |
| D3 | `images-module-2b/D3-2fa-secours-v2` | Un code de secours |
| D4 | `images-module-2b/D4-2fa-appareil-v2` | Vérification en deux étapes ; Code à six chiffres |
| D5 | `images-module-2b/D5-2fa-obligatoire-v2` | Votre rôle exige la double authentification |
| D6 | `images-module-1d/images-module-2b-D6-2fa-plus-de-code-cabinet`, `images-module-2b/D6-2fa-plus-de-code-expert-comptable`, `images-module-2b/D6-2fa-plus-de-code-proprietaire`, `images-module-2b/D6-2fa-plus-de-code-responsable` | Vous n’avez plus de code |
| D7 | `images-module-2b/D7-2fa-attente-application`, `images-module-2b/D7-2fa-attente-secours` | Vérification en deux étapes ; Code à six chiffres ; Un code de secours |
| EM04 | `images-module-2b/EM04-mot-de-passe-oublie` | Choisissez un nouveau mot de passe |
| EM05 | `images-module-2b/EM05-lien-expert-comptable` | Votre accès à la SAS Maison Ferrand dans PILIQI |
| EM08 | `images-module-2b/EM08-premiere-connexion-compte` | M. Joseph s’est connecté pour la première fois |
| EM09 | `images-module-2b/EM09-acces-redonne` | L’accès de L. Garnier a été redonné |
| EM09b | `images-module-2b/EM09b-premier-mot-de-passe-choisi` | M. Joseph a choisi son mot de passe |
| EM10 | `images-module-2b/EM10-alerte-appareil-jamais-vu` | Connexion depuis un appareil jamais vu |
| EM10b | `images-module-2b/EM10b-alerte-mot-de-passe-change` | Le mot de passe de votre compte a changé |
| EM10c | `images-module-2b/EM10c-alerte-double-authentification` | La double authentification de votre compte a changé |
| EM10d | `images-module-2b/EM10d-alerte-nouveaux-codes` | De nouveaux codes de secours ont été générés |
| EM10e | `images-module-2b/EM10e-alerte-echecs-proprietaire` | Plusieurs essais de connexion ont échoué |
| M1 | `images-module-2/M1-lien-attente`, `images-module-2b/M1-lien-envoye-v2`, `images-module-2b/M1-mot-de-passe-oublie-v2` | Mot de passe oublié ; Vérifiez vos e-mails |
| M2 | `images-module-2/M2-lien-invalide`, `images-module-2b/M2-mot-de-passe-enregistre-expert-comptable`, `images-module-2b/M2-mot-de-passe-enregistre-v2`, `images-module-2b/M2-nouveau-mot-de-passe-refus-v2`, `images-module-2b/M2-nouveau-mot-de-passe-v2` | Ce lien n’est plus valable : demandez-en un nouveau. ; Votre mot de passe est enregistré : vous pouvez vous connecter. ; Choisissez votre nouveau mot de passe. ; Voie courte ; Voie longue |
| M3 | `images-module-2/M3-expert-comptable-identifiant`, `images-module-2b/M3-expert-comptable-lien-v2` | Votre mot de passe est enregistré : vous pouvez vous connecter. ; Choisissez votre nouveau mot de passe. ; Voie courte ; Voie longue |
| M4 | `images-module-2b/M4-mot-de-passe-refus-v2`, `images-module-2b/M4-premier-mot-de-passe-v2` | Choisissez votre mot de passe ; Voie courte ; Voie longue |
| M5 | `images-module-2b/M5-nouveau-mot-de-passe-impose` | Choisissez un nouveau mot de passe ; Voie courte ; Voie longue |
| N14 | `images-module-1d/images-module-2b-N14-confirmer-double-authentification`, `images-module-1d/images-module-2b-N14-confirmer-double-authentification-attente`, `images-module-1d/images-module-2b-N14-confirmer-double-authentification-refus` | Votre profil ; Votre compte ; Votre nom ; Adresse e-mail de connexion ; Mot de passe ; Double authentification ; Appareils de confiance ; Postes reconnus |
| N2 | `images-module-2/N2-mise-service-double-authentification-membre-cabi`, `images-module-2/N2-mise-service-double-authentification-membre-cabi-apres` | Votre cabinet exige la double authentification |
| N2b | `images-module-2b/N2b-confirmation-code-secours-place-code-application`, `images-module-2b/N2b-resultat-geste-confirme-code-double-authentifica` | Votre profil ; Votre compte ; Votre nom ; Adresse e-mail de connexion ; Mot de passe ; Double authentification ; Appareils de confiance ; Postes reconnus |
| Q13.4 | `images-module-13/Q13.4-rappel-du-secret-professionnel` | Secret professionnel et discrétion |

## Boutons qui ouvrent

- « P PILIQI » (C1) : C1 · Connexion (v2)
- « Mot de passe oublié ? » (C1) : M1 · Mot de passe oublié · la demande (v2)
- « Afficher le mot de passe » (C1)
- « i » (D1.2)
- « Revenir au code de l’application » (D3) : D1 · Double authentification · le code de l’application (v2)
- « Me déconnecter » (D5) : C1 · Connexion (v2)
- « redemandez un lien » (M1) : M1 · Mot de passe oublié · attente
- « Retour à la connexion » (M1) : C1 · Connexion (v2)
- « Me connecter » (M2) : C1 · Connexion (v2)

## Mène à

- `acces/inscription` : « Inscrire ma société »
- `acces/profil` : « Activer la double authentification », « Annuler », « Changer d’adresse », « Changer d’application », « Changer le mot de passe », « Fermer », « Générer de nouveaux codes », « Retirer »
- `cabinet/accueil` : « J’ai lu »
- `site-public/aide-et-contact` : « Aide », « Aide et contact »
- `site-public/conditions-generales` : « Conditions générales d’utilisation », « Lire la nouvelle version », « Télécharger (PDF) », « Version acceptée (PDF) »
- `site-public/mentions-legales` : « Mentions légales »
- `site-public/politique-de-confidentialite` : « Politique de confidentialité », « politique de confidentialité »
- `societe/tableau-de-bord` : « Accepter et continuer », « Enregistrer et continuer », « Plus tard », « Vérifier »

## Tables

- `appareils_de_confiance` : un appareil personnel où un compte ne redonne pas le code de sa double authentification pendant trente jours.
- `codes_de_secours` : un des dix codes à usage unique qui remplacent l'application d'authentification d'un compte.
- `sessions` : les sessions ouvertes : le compte, son appareil, le poste reconnu d'où il s'est connecté.

## Lot

- L07, L04, L08, L87

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/outillage`, `commun/organisation`, `commun/conservation`, `commun/demandes-repetees`, `commun/double-authentification`, `commun/conditions-generales`, `commun/verification-par-courrier`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`

## Règles

<!-- RÈGLES -->
connexion-et-securite.md:15
connexion-et-securite.md:16
connexion-et-securite.md:17
connexion-et-securite.md:18
connexion-et-securite.md:19
connexion-et-securite.md:20
connexion-et-securite.md:21
connexion-et-securite.md:22
connexion-et-securite.md:23
connexion-et-securite.md:24
connexion-et-securite.md:25
connexion-et-securite.md:26
connexion-et-securite.md:27
connexion-et-securite.md:28
connexion-et-securite.md:29
connexion-et-securite.md:30
connexion-et-securite.md:31
connexion-et-securite.md:32
connexion-et-securite.md:48
connexion-et-securite.md:49
connexion-et-securite.md:50
connexion-et-securite.md:51
connexion-et-securite.md:52
connexion-et-securite.md:61
connexion-et-securite.md:62
connexion-et-securite.md:63
connexion-et-securite.md:64
connexion-et-securite.md:65
connexion-et-securite.md:66
connexion-et-securite.md:68
connexion-et-securite.md:69
connexion-et-securite.md:70
connexion-et-securite.md:71
connexion-et-securite.md:72
connexion-et-securite.md:73
connexion-et-securite.md:74
connexion-et-securite.md:80
connexion-et-securite.md:81
connexion-et-securite.md:82
connexion-et-securite.md:83
connexion-et-securite.md:84
