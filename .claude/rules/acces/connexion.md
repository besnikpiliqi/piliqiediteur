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

Identifiant de 8 chiffres, connexion (adresse ou identifiant), essais manqués, sessions et leur durée, « Rester connecté », écrans de la double authentification à la connexion (code, code de secours, mise en service à la première connexion, rappel du secret professionnel d’un membre du cabinet, code redemandé pour un geste sensible), premier mot de passe, mot de passe oublié, accès perdu et redonné, alertes de sécurité (e-mails EM04, EM05, EM08 à EM10e), nouvelle version des conditions générales acceptée à la connexion (C6), fin de session (C1). Tables : doubles_authentifications, codes_de_secours, identifiants (et les colonnes de connexion de users) ; elle décrit aussi les tables de Laravel sessions et password_reset_tokens, rangées dans « tables_techniques ». Les règles de la double authentification (CNX33-47) sont dans commun/double-authentification, celles des conditions générales dans commun/conditions-generales ; la connexion des opérateurs de l’éditeur est dans editeur/connexion, la récupération de l’accès du propriétaire dans editeur/recuperations.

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
| Se connecter | C1, C2, C3, C4, C5 | Vérifie l’adresse ou l’identifiant et le mot de passe, ouvre la session et note la connexion ; la double authentification suit là où le compte l’a. | `sessions`, `users`, `postes_reconnus`, `notifications` | CNX21, CNX26, CNX31 |
| Accepter et continuer | C6 | Garde sur le compte la version des conditions générales acceptée et son instant. | `users` | CEQ23, CEQ24 |
| Vérifier | D1, D2, D3, D4, D7 | Vérifie le code de l’application ou un code de secours, qui ne sert qu’une fois, et ouvre la session ; la case cochée fait de l’appareil un appareil de confiance. | `users`, `sessions`, `codes_de_secours`, `appareils_de_confiance` | CNX33, CNX47 |
| Choisir mon mot de passe | D1.2, EM05, M2, M3, M4 | Garde le mot de passe choisi par la personne avant toute autre page ; un lien qui y mène ne sert qu’une fois. | `users`, `sessions`, `notifications` | CNX62, CNX69, CNX70 |
| Envoyer le lien | M1 | Envoie au propriétaire un lien de 60 minutes pour choisir un nouveau mot de passe, avec la même réponse que l’adresse existe ou non. | `users` | CNX27, CNX61 |
| Enregistrer et continuer | M5 | Remplace le mot de passe que l’éditeur tient pour compromis, avant toute autre page. | `users`, `sessions` | CNX84 |
| Enregistrer | N14, N2b | Bouton du profil derrière la confirmation : enregistre le nom (action de `acces/profil`). | `users` | CNX53 |
| Changer le mot de passe | N14, N2b | Bouton du profil derrière la confirmation : sa fenêtre enregistre le nouveau mot de passe et ferme les autres sessions (action de `acces/profil`). | `users`, `sessions` | CNX53, CNX62 |
| Générer de nouveaux codes | N14, N2b | Bouton du profil derrière la confirmation : sa fenêtre remplace le lot de codes de secours (action de `acces/profil`). | `codes_de_secours` | CNX36, CNX37 |
| Retirer | N14, N2b | Bouton du profil derrière la confirmation : retire un appareil de confiance (action de `acces/profil`). | `appareils_de_confiance` | CNX47 |
| Confirmer | N14, N2b | Vérifie le code redemandé ou un code de secours, qui ne sert qu’une fois, puis le geste sensible s’enregistre dans sa partie. | `users`, `codes_de_secours` | CNX33, CNX40, CNX44 |
| Activer | N2 | Met en service l’application d’authentification après le mot de passe et le premier code, et tire les dix codes de secours, pas encore en service. | `users`, `codes_de_secours` | CNX36, CNX37 |
| Terminer | N2 | Met en service le lot de codes de secours montré. | `codes_de_secours` | CNX37 |
| J’ai lu | Q13.4 | Garde la version et l’instant de la lecture du rappel du secret professionnel. | `users` | CNX35 |
| Me déconnecter | D1.2 | Ferme la session du compte, sans rien faire de l’étape demandée. | `sessions` | CNX31, ECR79 |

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

### Connexion et sécurité des comptes

- [CNX15] Identifiant de connexion : chaque compte, propriétaire compris, a un identifiant de 8 chiffres tiré au hasard par PILIQI (jamais une suite de numéros, jamais calculé depuis la demande), unique dans tout le logiciel, qui ne change jamais, même quand le compte change de rôle, et n'est jamais redonné à un autre compte, même après son retrait.
  - [CNX16] Il ne se montre qu'à la personne, au propriétaire, au responsable de son établissement pour un compte de vendeur ou d'observateur, et à un administrateur seulement par un geste inscrit au journal d'audit (la création d'un compte qu'il fait, un accès qu'il redonne, ou sa demande de le voir) ; un expert-comptable de la société le découvre sur la page du lien de son mot de passe, une fois ce mot de passe choisi ; jamais dans un document, un e-mail, le journal d'audit ni un journal technique.
  - [CNX17] Un administrateur ne demande à voir que l'identifiant d'un compte de membre d'un établissement de sa portée (un compte retiré compris), jamais celui d'un autre administrateur, du propriétaire ni d'un expert-comptable de la société ; sa demande s'inscrit au journal d'audit, sans l'identifiant, et, tant que le mot de passe de ce compte est encore son identifiant, le propriétaire en est prévenu.
  - [CNX18] La recherche d'un compte par son identifiant ne le trouve que pour qui lit cet identifiant.
  - [CNX19] Il se lit dans le profil et ne se modifie pas.
- [CNX20] Connexion :
  - [CNX21] Le propriétaire se connecte avec son adresse e-mail ou son identifiant ; tous les autres comptes (responsables, vendeurs, observateurs, administrateurs, experts-comptables de la société, membres du cabinet) seulement avec leur identifiant et leur mot de passe.
  - [CNX22] L'adresse e-mail du propriétaire est son adresse de connexion : aucun autre propriétaire ne l'utilise, et elle ne sert qu'une fois confirmée par un lien envoyé à cette adresse ; un propriétaire sans adresse de connexion confirmée se connecte avec son identifiant.
  - [CNX23] L'adresse e-mail de tout autre compte est facultative, n'est renseignée que par la personne elle-même dans son profil, jamais par qui crée son compte, n'est qu'un contact, peut être celle de plusieurs comptes et ne sert jamais à se connecter ni à retrouver un accès.
  - [CNX24] Exception voulue, le comptable que déclare la société, jamais un membre de son cabinet : son adresse professionnelle est obligatoire tant que son compte n'est pas retiré ; le propriétaire la tape deux fois en créant son compte et la corrige tant que la personne n'a pas choisi son mot de passe, puis la personne la change elle-même dans son profil ; elle reçoit les liens de son mot de passe que le propriétaire lui envoie, ne sert jamais à se connecter et peut être celle de plusieurs comptes.
  - [CNX25] Une adresse e-mail s'enregistre et se compare en minuscules, sans espaces autour : A@x.fr et a@x.fr sont la même adresse.
  - [CNX26] Les essais de connexion manqués font attendre, jamais bloquer pour de bon, et reçoivent la même réponse, au même délai, avec les mêmes compteurs, pour un identifiant qui n'existe pas ; l'attente est de deux minutes après cinq essais manqués et double à chaque nouvelle série de cinq, au plus 25 essais par 24 heures, et le code de l'application d'authentification suit le même régime. Un appareil où le compte s'est déjà connecté (témoin `postes_connus`) n'attend pas pour les échecs venus d'ailleurs ; ses propres échecs suivent le même régime, comptés pour ce témoin, au plus 25 par 24 heures (décision de Claude, option recommandée).
  - [CNX27] Une seule réponse, qui ne révèle rien, pour toute erreur de connexion (identifiant ou adresse inconnus, mot de passe faux), pour tout code du courrier refusé (faux, expiré, déjà servi, SIREN sans courrier) et pour tout lien refusé (inscription, mot de passe, transmission : expiré, déjà servi, inconnu ou destiné à un autre compte) ; « Mot de passe oublié » et la demande d'inscription répondent de même que l'adresse ou le SIREN existe ou non, hors le refus du SIREN déjà pris.
    - [CNX28] Un compte suspendu qui donne son mot de passe juste lit « Ce compte ne peut pas se connecter. » ; avec un mot de passe faux, il reçoit la réponse unique (décision de Claude). Un compte retiré, dont l'empreinte est effacée, reçoit toujours la réponse unique, au même délai : PILIQI vérifie une empreinte factice, comme pour un identifiant inconnu (décision de Claude, option recommandée).
  - [CNX29] À chaque connexion, la personne voit la date de sa connexion précédente.
  - [CNX30] « Rester connecté » ne vaut que pour le compte du propriétaire, sur un appareil personnel, et ne se propose jamais sur un poste reconnu d'un établissement, où il se connecte à chaque fois : tout autre compte se connecte à chaque fois. Il garde la connexion 30 jours, sans dispenser du code de la double authentification, qui se redemande à la fin des 30 jours de l'appareil de confiance, ou à chaque connexion sur un appareil qui n'est pas de confiance.
  - [CNX31] Durée d'une session : sur un poste reconnu, elle prend fin après 12 heures d'inactivité, et au plus 16 heures après la connexion ; ailleurs, après 2 heures d'inactivité, et au plus 12 heures après la connexion, hors « Rester connecté », qui garde la connexion 30 jours. Après sa fin, la page dit « Votre session a pris fin : reconnectez-vous. », et la saisie d'un formulaire non envoyé reste dans le navigateur, jamais un mot de passe ni un code (décision de Claude). Le témoin de session est `SameSite=Lax`, pour que le retour de Stripe, qui vient d'un autre site, trouve le propriétaire connecté ; ce retour n'écrit rien sans son `state` lié à la session (décision de Claude, option recommandée).
    - [CNX32] Un formulaire envoyé après la fin de la session, ou avec un jeton de formulaire expiré, n'enregistre rien et rend la même page « Votre session a pris fin : reconnectez-vous. », jamais une erreur technique ; sa saisie reste dans le navigateur comme ci-dessus, et rien ne se renvoie de soi-même après la nouvelle connexion au compte (décision de Claude).
  - [CNX48] Alertes de sécurité : un e-mail part à la personne, à son adresse si elle en a une, quand son compte se connecte depuis un appareil jamais vu (hors postes reconnus), quand son mot de passe change, quand sa double authentification est désactivée ou remise à zéro et quand de nouveaux codes de secours sont générés ; un changement d'adresse garde son avis à l'ancienne adresse. Chaque e-mail dit quoi, quand et depuis quel appareil, jamais l'identifiant, et finit par « Ce n'est pas vous ? Changez votre mot de passe dans votre profil, ou écrivez à l'éditeur. » ; un appareil déjà vu se reconnaît au témoin `postes_connus` (un an).
    - [CNX49] Le propriétaire est prévenu, dans sa cloche et par e-mail, quand la saisie d'un compte de sa société dépasse 20 essais de connexion manqués en une heure, une fois par heure au plus, par un message qui nomme le compte, jamais son identifiant ; l'avis part par une tâche en file, jamais pendant la requête de connexion, dont le délai révélerait que l'identifiant existe (décision de Claude).
    - [CNX50] L'entrée « Connexion » du journal d'audit s'écrit, réussie ou non, par une tâche en file, jamais dans la requête de connexion ; la requête fait le même travail, au même délai, que l'identifiant existe ou non, y compris la vérification d'une empreinte factice (décision de Claude, option recommandée).
    - [CNX51] L'alerte part aussi au propriétaire quand le compte Stripe de la société ou celui d'un établissement est connecté, coupé ou débranché chez Stripe, avec le nom lu chez Stripe (voir « Intégrations et paiement en ligne ») (décision de Claude, option recommandée).
    - [CNX52] L'alerte part aussi au propriétaire quand le moyen de paiement de l'abonnement est ajouté, changé ou retiré (voir « Abonnements ») (décision de Claude).
- [CNX61] Liens d'un compte envoyés par e-mail (inscription, confirmation d'une nouvelle adresse, transmission de la propriété, premier mot de passe, mot de passe oublié) : chacun ne sert qu'une fois ; inscription, confirmation d'une nouvelle adresse (l'ancienne étant prévenue) et transmission de la propriété : 24 heures ; premier mot de passe d'un expert-comptable de la société : 7 jours ; « Mot de passe oublié » : 60 minutes, une demande par minute au plus, derrière le test anti-robot (voir « Inscription et vérification de la société », « Courrier recommandé »). Un lien ne part vers une adresse pas encore confirmée que s'il la confirme. Un lien renvoyé (nouvelle adresse, transmission de la propriété, mot de passe oublié) remplace le précédent, qui ne vaut plus (décision de Claude). L'attestation de départ se télécharge par son lien autant de fois qu'il le faut pendant 30 jours (voir « Données personnelles », « Départ ») (décision de Claude, option recommandée).
- [CNX62] Mot de passe choisi par la personne une fois son compte créé : au moins 8 caractères, dont trois au moins des quatre sortes (majuscules, minuscules, chiffres, caractères spéciaux ; recommandation de la CNIL), ou au moins 15 caractères, sans règle de sortes ; dans les deux voies, il n'est jamais son identifiant ni ne le contient, et n'est ni un seul caractère répété ni une suite de chiffres ; dans la seconde voie, un mot de passe fait de chiffres seuls en compte au moins 16, quinze chiffres restant sous les 50 bits (décision de Claude). À l'inscription, l'identifiant tiré pour le propriétaire n'est jamais le mot de passe qu'il a déjà choisi. Les caractères spéciaux qui comptent comme une sorte forment une liste fixe de 33 caractères, l'espace et `` !"#$%&'()*+,-./:;<=>?@[\]^_`{|}~ `` ; tout autre caractère est accepté sans compter comme une sorte (décision de Claude, option recommandée).
  - [CNX63] Au moins 64 caractères sont acceptés, sans troncature ; chaque écran de mot de passe montre les deux voies.
  - [CNX64] Les mots de passe se hachent avec argon2id, jamais bcrypt ; un mot de passe compte au plus 256 caractères, refusé au-delà, avant tout hachage, par « 256 caractères au plus. » (décision de Claude, option recommandée).
  - [CNX65] Un mot de passe courant est refusé, sans tenir compte des majuscules, d'après une liste versionnée dans le dépôt (les 100 000 mots de passe les plus fréquents des fuites publiques, plus « piliqi », le nom de la société, son SIREN et l'identifiant), sans appel à aucun service extérieur, par « Ce mot de passe est trop courant : choisissez-en un autre. » ; chaque écran de mot de passe porte la ligne « Pas un mot de passe courant », et tout refus dit sa raison et rappelle la règle (décision de Claude, CNIL, délibération n° 2022-100, § 36 et 37).
  - [CNX66] Deux écarts à l'ASVS 5.0.0, niveau 2, s'écrivent, justifiés, dans le rapport de l'audit de l'étape 15 : 6.2.5 (la règle de la CNIL gardée pour les mots de passe courts) et 6.4.1 (l'identifiant comme premier mot de passe, limité aux postes reconnus).
- [CNX68] Premier mot de passe : un compte créé par la société a pour premier mot de passe son identifiant, remis en main propre par qui l'a créé, jamais envoyé par e-mail.
  - [CNX69] Exception voulue, un compte d'expert-comptable de la société n'a jamais son identifiant pour mot de passe : le comptable déclaré choisit le sien par un lien valable 7 jours envoyé à son adresse professionnelle, un membre de son cabinet en sa présence (EQC79).
  - [CNX70] Pour tout compte, l'identifiant ne sert de mot de passe qu'à une seule connexion, et de nouveau une seule après un accès redonné en son absence : à cette connexion, la personne choisit son mot de passe avant toute autre page.
  - [CNX71] Tant que le mot de passe d'un compte est encore son identifiant, la liste de l'équipe l'indique au propriétaire et, pour un vendeur ou un observateur, au responsable de son établissement.
    - [CNX72] Dans « Comptes », espace de la société, la case « Mot de passe encore l'identifiant » n'est qu'au propriétaire.
  - [CNX73] Le propriétaire est prévenu de la première connexion de chaque compte.
  - [CNX74] Tant que le mot de passe d'un compte est son identifiant, il n'ouvre ce compte que depuis un poste reconnu de son établissement, ou, pour un administrateur, d'un établissement de sa portée ; ailleurs, la personne doit avoir choisi le sien. Un membre du cabinet n'ouvre jamais son compte avec son identifiant : il choisit son mot de passe en sa présence, sur l'écran du propriétaire du cabinet qui crée son compte ou lui redonne l'accès.
- [CNX80] Accès perdu : il se redonne par le propriétaire pour tout compte, par le comptable déclaré pour un membre de son cabinet, par un responsable de l'établissement pour un vendeur ou un observateur, par un administrateur autorisé à nommer les responsables pour un responsable d'un établissement de sa portée, et par un administrateur autorisé à redonner l'accès pour un vendeur ou un observateur d'un établissement de sa portée.
  - [CNX81] La personne présente tape elle-même son nouveau mot de passe sur l'écran de qui le redonne ; absente, son mot de passe redevient son identifiant, sauf pour un membre d'un cabinet, lié ou déclaré, qui doit être présent, et pour le comptable déclaré, à qui le propriétaire envoie à la place un nouveau lien de 7 jours à son adresse, son mot de passe d'avant ne servant plus dès l'envoi.
  - [CNX82] Chaque renouvellement ferme toutes les sessions du compte, s'inscrit au journal d'audit et s'affiche à la personne à sa connexion suivante ; le propriétaire est prévenu de chaque renouvellement qu'il n'a pas fait lui-même, puis du premier mot de passe choisi ensuite sur ce compte.
  - [CNX83] Personne ne redonne l'accès du propriétaire : il le retrouve par « Mot de passe oublié », un lien envoyé à son adresse de connexion, ou, à défaut, par la procédure de récupération de l'éditeur.
- [CNX84] Mots de passe peut-être compromis (décision de Claude, procédure « Violation de données » de « Développement ») : sur les comptes que désigne l'éditeur, les sessions se ferment et la personne choisit un nouveau mot de passe à sa connexion suivante, avant toute autre page, un message lui disant pourquoi et lui conseillant de le changer ailleurs ; si les secrets de la double authentification sont touchés, elle se remet à zéro et la personne la remet en service.
