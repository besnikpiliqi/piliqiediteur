# Module 2b : propositions pour la partie 2 (étude de complétude)

Images **proposées**, à accepter ou refuser par l’éditeur : les écrans nouveaux N1 à N14, les 22 modifications E1 à E22, les e-mails du module 2, les écrans, états et textes de 3.1, 3.2 et 3.3, et le choix par défaut (a) de Q1 à Q11. Rien n’est modifié dans `images-module-1/` ni dans `images-module-2/` (images acceptées) ; aucun écran de la maquette unique n’est refait.

## Comment lire ce dossier

- `index.html` montre les images, groupées comme ci-dessous. Pour chaque écran modifié, l’image acceptée (`../images-module-2/…`) est à côté de la proposée. Chaque écran a ses points numérotés, à qui l’éditeur répond Oui ou Non, et ses questions (Q1 à Q11) avec leur choix par défaut. Les 11 questions sont en tête, avec les écrans qu’elles changent ; Q8 n’a aucun écran.
- Chaque écran a sa page HTML autonome, du même nom que ses images : sans script ni appel extérieur, police Inter et icônes intégrées ; fenêtres dessinées ouvertes, page derrière `inert`. Chaque page porte en haut une bande « Annotation de maquette · ne se code pas » : sa marque, ses références (N…, E…, M…, R…) et ses choix par défaut. La bande ne fait pas partie de l’écran.
- Chaque écran existe en clair et en sombre, à 1 280 et à 390 px, en WebP sans perte au facteur 2 : `<écran>-<clair|sombre>-<1280|390>.webp`.
- Styles : les feuilles de la maquette, `module-1.css` et `module-2.css` inchangés, et `module-2b.css`, qui n’ajoute que les composants qui manquaient (annotation, règles du mot de passe à deux voies, anti-robot, décompte, liste de connexions, feuille A4, e-mail, pages légales, liens et listes).
- Les crochets jaunes `[…]` sont ce que l’éditeur de PILIQI remplit (identité, adresses, prestataires) : aucune identité n’est inventée.

## Les trois marques

| Marque | Sens |
|---|---|
| **Ajout** | une fonction, un état ou une mention s’ajoute à un écran accepté ; le reste de l’écran (mise en page, textes, aspect) est identique |
| **Correction proposée** | quelque chose est faux sur l’image acceptée (un SIRET, un texte qui contredit une règle) ; une phrase dit ce qui change |
| **Nouvel écran** | écran ou e-mail nouveau de la partie 2 |

Les marques sont dans chaque page, dans sa bande d’annotation, et dans l’index.

## Données fictives ajoutées

Celles du module 2 (jour d’ancrage : 03/12/2027), plus :

| Donnée | Valeur | Écrans |
|---|---|---|
| SIRET du Dr A. K. | 003 344 553 00015 (valide ; le SIRET montré à tort était celui de la Brasserie du Quai) | L1-lien-avertissement-v2 |
| Gérant du Garage Lambert | Jean Lambert, 27 rue des Charrons, 44000 Nantes (SIREN 009 324 625) | V5-nouveau-courrier-v2 |
| Entrepreneur individuel en diffusion partielle | Nadia Perret, Rennes, SIREN 005 739 255, SIRET 005 739 255 00015 (valides) | V2 et V5 « diffusion partielle » |
| Version des conditions | version du 01/09/2027, acceptée le 12/10/2027 par C. Ferrand ; nouvelle version du 03/12/2027 ; version précédente du 15/03/2027 | C6, N11, P1-v2 |
| Code du courrier | K7QD-4MWX-9PB2 (fictif) | N8 |
| Appareils | Ordinateur · Firefox · Windows ; Téléphone · Safari · iPhone ; Ordinateur · Edge · Windows ; Téléphone · Chrome · Android | P15 |
| Autres personnes | L. Garnier (membre du cabinet Delmas Expertise), M. Joseph (responsable), S. Marchetti (expert-comptable), L. Fontaine, S. Haddad | D6, e-mails |
| Adresses | toutes en `@exemple.fr` | e-mails |

## Les écrans

### Inscription et code du courrier

| Écran | Marque | Références | Ce qu’il montre |
|---|---|---|---|
| `A2-diffusion-partielle-v2` · Inscription · diffusion partielle (v2) | Correction proposée | E12, Q11 | Le texte disait que le courrier part à l’adresse du représentant légal, ce qui contredit la règle « adresse officielle du siège ». |
| `A3-inscription-anti-robot-echec` · Inscription · anti-robot refusé | Ajout | M22, Q7 | Deux états de l’anti-robot de l’inscription, sur l’écran v2. |
| `A3-inscription-anti-robot-en-cours` · Inscription · anti-robot en cours | Ajout | M22, Q7 | Deux états de l’anti-robot de l’inscription, sur l’écran v2. |
| `A3-inscription-proprietaire-v2` · Inscription · le propriétaire (v2) | Ajout | E1, M10, M32, M4, M5, N11, R10, R11, Q6, Q7 | Le lien et le PDF des conditions, l’information PC0, les deux voies du mot de passe et l’anti-robot s’ajoutent ; le reste de l’écran est inchangé. |
| `A3-mot-de-passe-refus-v2` · Inscription · mots de passe refusés (v2) | Ajout | E2, M10, M32, R7, Q6 | Deux refus de plus (trois sortes, mot de passe courant), trois états nouveaux ; les états acceptés sont inchangés. |
| `K1-code-saisie-v2` · Le code du courrier · la saisie (v2) | Ajout | E3, M2, M22, M5, R10, R11, Q6, Q7 | Deux cases, règles du mot de passe, information PC0b et anti-robot s’ajoutent ; le reste de l’écran est inchangé. |
| `K2-code-faux-v2` · Le code du courrier · code refusé (v2) | Ajout | E3, M2, M22, M5, R10, R11, Q6, Q7 | Deux cases, règles du mot de passe, information PC0b et anti-robot s’ajoutent ; le reste de l’écran est inchangé. |
| `K3-code-trop-de-saisies-v2` · Le code du courrier · trop de saisies (v2) | Ajout | E3, M2, M22, M5, R10, R11, Q6, Q7 | Deux cases, règles du mot de passe, information PC0b et anti-robot s’ajoutent ; le reste de l’écran est inchangé. |
| `K4-code-mot-de-passe-v2` · Le code du courrier · mot de passe de l’inscription (v2) | Ajout | E4, M32, Q6, Q7 | Deux cases, règles du mot de passe, information PC0b et anti-robot s’ajoutent ; le reste de l’écran est inchangé. |
| `K5-code-validation-impossible-v2` · Le code du courrier · validation impossible (v2) | Ajout | E3, M2, M22, M25, M5, N13, R10, R11, Q6, Q7 | Deux cases, règles du mot de passe, information PC0b et anti-robot s’ajoutent ; le reste de l’écran est inchangé. |

### Lien avec un SIREN et vérification de la société

| Écran | Marque | Références | Ce qu’il montre |
|---|---|---|---|
| `L1-lien-avertissement-v2` · Lien avec un SIREN · avertissement (v2) | Correction proposée | C16, E21 | Le SIRET de l’établissement du Dr A. K. n’était pas celui de son SIREN : il est pris sur 003 344 553 (clé de Luhn valide). |
| `L1-lien-diffusion-partielle-v2` · Lien avec un SIREN · diffusion partielle (v2) | Correction proposée | E12, Q11 | Le texte disait que le courrier part à l’adresse du représentant légal, ce qui contredit la règle « adresse officielle du siège ». |
| `L3-lien-adresse-introuvable` · Confirmez votre inscription · courrier impossible | Nouvel écran | M28, N7, Q11 | Écran ou e-mail nouveau de la partie 2. |
| `V1-premieres-etapes-v2` · Premières étapes (v2) | Ajout | Q1 | Une première étape « Mettre en service la double authentification » s’ajoute. |
| `V2-verification-attente-diffusion-partielle` · Vérification de la société · diffusion partielle | Ajout | E18, Q11 | Nouvel état : le destinataire se limite à son nom et à sa commune. |
| `V2-verification-courrier-impossible` · Vérification de la société · courrier impossible | Nouvel écran | N7, Q11 | Écran ou e-mail nouveau de la partie 2. |
| `V5-nouveau-courrier-diffusion-partielle` · Nouveau courrier recommandé · diffusion partielle | Ajout | E18, Q11 | Nouvel état : le destinataire se limite à son nom et à sa commune. |
| `V5-nouveau-courrier-v2` · Nouveau courrier recommandé (v2) | Correction proposée | C15, E18 | Le destinataire du courrier était celui de la Brasserie du Quai : c’est celui du Garage Lambert, société de l’écran. |
| `V7-depot-de-pieces-v2` · Déposer une pièce (v2) | Ajout | C12, E19 | Le format HEIC s’ajoute aux formats acceptés. |

### Connexion et conditions générales

| Écran | Marque | Références | Ce qu’il montre |
|---|---|---|---|
| `C1-connexion-proprietaire-v2` · Connexion · propriétaire (v2) | Ajout | E13, M19, M35, Q5 | L’aide de « Rester connecté » dit sa durée : 30 jours. |
| `C1-connexion-session-terminee` · Connexion · la session a pris fin | Ajout | M19, Q5 | Nouvel état : la connexion après la fin d’une session. |
| `C1-connexion-v2` · Connexion (v2) | Ajout | E13, M19, M35, Q5 | L’aide de « Rester connecté » dit sa durée : 30 jours. |
| `C2-connexion-erreur-v2` · Connexion refusée (v2) | Ajout | E13, M19, M35, Q5 | L’aide de « Rester connecté » dit sa durée : 30 jours. |
| `C2-connexion-forme-v2` · Connexion · identifiant mal formé (v2) | Ajout | E13, M19, M35, Q5 | L’aide de « Rester connecté » dit sa durée : 30 jours. |
| `C3-connexion-attente-v2` · Connexion · attente (v2) | Ajout | E13, M19, M35, Q5 | L’aide de « Rester connecté » dit sa durée : 30 jours. |
| `C4-connexion-poste-non-reconnu-v2` · Connexion refusée (v2) | Ajout | E13, M19, M35, Q5 | L’aide de « Rester connecté » dit sa durée : 30 jours. |
| `C5-connexion-compte-ferme-v2` · Connexion impossible (v2) | Ajout | E13, M19, M35, Q5 | L’aide de « Rester connecté » dit sa durée : 30 jours. |
| `C6-conditions-changent` · Les conditions générales changent | Nouvel écran | C6, M30, N6, R11 | Écran ou e-mail nouveau de la partie 2. |
| `C6-conditions-changent-acceptees` · Les conditions générales changent · case cochée | Nouvel écran | C6, M30, N6, R11 | Écran ou e-mail nouveau de la partie 2. |

### Double authentification

| Écran | Marque | Références | Ce qu’il montre |
|---|---|---|---|
| `D1-2fa-code-v2` · Double authentification · le code de l’application (v2) | Ajout | E14, M35 | La case « Ne plus demander le code » et son aide s’ajoutent. |
| `D3-2fa-secours-v2` · Double authentification · un code de secours (v2) | Correction proposée | E22, M20, M21, M25, N1 | « il vous restera 6 codes de secours » était fixé à tort : le nombre est lu (ici 9 sur 10) et le texte propose de changer d’application ou de générer de nouveaux codes. |
| `D4-2fa-appareil-v2` · Double authentification · reconnaître cet appareil (v2) | Ajout | C10, E14, M35, M7 | La case « Ne plus demander le code » et son aide s’ajoutent. |
| `D5-2fa-obligatoire-v2` · Double authentification · exigée pour votre rôle (v2) | Ajout | Q1 | Variante pour le propriétaire et les administrateurs, avec le texte « Votre rôle exige… ». |
| `D6-2fa-plus-de-code-cabinet` · Double authentification · vous n’avez plus de code (cabinet) | Nouvel écran | M20, M25, N1, Q1 | Écran ou e-mail nouveau de la partie 2. |
| `D6-2fa-plus-de-code-expert-comptable` · Double authentification · vous n’avez plus de code (expert comptable) | Nouvel écran | M20, M25, N1, Q1 | Écran ou e-mail nouveau de la partie 2. |
| `D6-2fa-plus-de-code-proprietaire` · Double authentification · vous n’avez plus de code (proprietaire) | Nouvel écran | M20, M25, N1, N13, Q1 | Écran ou e-mail nouveau de la partie 2. |
| `D6-2fa-plus-de-code-responsable` · Double authentification · vous n’avez plus de code (responsable) | Nouvel écran | M20, M25, N1, Q1 | Écran ou e-mail nouveau de la partie 2. |
| `D7-2fa-attente-application` · Double authentification · attente (application) | Nouvel écran | M27, N2 | Écran ou e-mail nouveau de la partie 2. |
| `D7-2fa-attente-secours` · Double authentification · attente (code de secours) | Nouvel écran | M27, N2 | Écran ou e-mail nouveau de la partie 2. |
| `N14-confirmer-double-authentification` · Confirmez avec la double authentification | Nouvel écran | N14 | Écran ou e-mail nouveau de la partie 2. |
| `N14-confirmer-double-authentification-attente` · Confirmez avec la double authentification · attente | Nouvel écran | N14 | Écran ou e-mail nouveau de la partie 2. |
| `N14-confirmer-double-authentification-refus` · Confirmez avec la double authentification · code refusé | Nouvel écran | N14 | Écran ou e-mail nouveau de la partie 2. |

### Mot de passe

| Écran | Marque | Références | Ce qu’il montre |
|---|---|---|---|
| `M1-lien-envoye-v2` · Mot de passe oublié · lien envoyé (v2) | Ajout | M13, R9 | Une phrase dit que le nouveau lien remplace le précédent. |
| `M1-mot-de-passe-oublie-v2` · Mot de passe oublié · la demande (v2) | Ajout | M22, M25, N13, Q7 | L’anti-robot et le lien « Aide et contact » s’ajoutent. |
| `M2-mot-de-passe-enregistre-expert-comptable` · Mot de passe enregistré · expert-comptable après un accès redonné | Ajout | C11, E6 | Variante de l’écran enregistré pour l’expert-comptable après un accès redonné : « Le propriétaire de la société en est prévenu. » reste. |
| `M2-mot-de-passe-enregistre-v2` · Mot de passe oublié · mot de passe enregistré (v2) | Correction proposée | C11, E6 | La phrase « Le propriétaire est prévenu du changement » est retirée quand le propriétaire renouvelle lui-même son mot de passe. |
| `M2-nouveau-mot-de-passe-refus-v2` · Mot de passe oublié · mot de passe refusé (v2) | Ajout | E1, E2, E5, Q6 | Les règles du mot de passe à deux voies et l’information courte s’ajoutent. |
| `M2-nouveau-mot-de-passe-v2` · Mot de passe oublié · choisir un nouveau mot de passe (v2) | Ajout | E1, E2, E5, M10, M32, Q6 | Les règles du mot de passe à deux voies et l’information courte s’ajoutent. |
| `M3-expert-comptable-lien-v2` · Mot de passe · le lien de l’expert-comptable (v2) | Ajout | E7, M2, R10, Q6 | Les règles à deux voies et l’information PC0c s’ajoutent. |
| `M4-mot-de-passe-refus-v2` · Premier mot de passe · refus : l’identifiant (v2) | Ajout | E8, Q6 | Les règles du mot de passe à deux voies et l’information courte s’ajoutent. |
| `M4-premier-mot-de-passe-v2` · Premier mot de passe · un membre doit choisir le sien (v2) | Ajout | E8, M2, R10, Q6 | Les règles du mot de passe à deux voies et l’information courte s’ajoutent. |
| `M5-nouveau-mot-de-passe-impose` · Nouveau mot de passe imposé | Nouvel écran | M23, M9, R14 | Écran ou e-mail nouveau de la partie 2. |

### Profil

| Écran | Marque | Références | Ce qu’il montre |
|---|---|---|---|
| `P1-profil-proprietaire-v2` · Votre profil · propriétaire (v2) | Ajout | E9, M10, M33, R11, Q1, Q10 | L’aide du mot de passe, la carte « Vos données » et la carte des conditions acceptées s’ajoutent, et la double authentification est marquée obligatoire. |
| `P10-profil-expert-comptable-v2` · Votre profil · expert-comptable (v2) | Ajout | E9, M10, M33, Q10 | L’aide du mot de passe et la carte « Vos données » s’ajoutent. |
| `P11-adresse-confirmee-v2` · Votre adresse est confirmée (v2) | Ajout | M11, R15, Q9 | Une phrase dit le délai de 72 heures avant un renouvellement du mot de passe à la nouvelle adresse. |
| `P13-profil-application-changee` · Changer d’application · réussite | Nouvel écran | M21, N3, Q2 | Écran ou e-mail nouveau de la partie 2. |
| `P13-profil-changer-application` · Changer d’application d’authentification | Nouvel écran | M21, N3, Q2 | Écran ou e-mail nouveau de la partie 2. |
| `P13-profil-changer-application-attente` · Changer d’application · attente | Nouvel écran | M21, N2, N3, Q2 | Écran ou e-mail nouveau de la partie 2. |
| `P13-profil-changer-application-code-refuse` · Changer d’application · code refusé | Nouvel écran | M21, N3, Q2 | Écran ou e-mail nouveau de la partie 2. |
| `P13-profil-changer-application-mot-de-passe-refuse` · Changer d’application · mot de passe refusé | Nouvel écran | M21, N3, Q2 | Écran ou e-mail nouveau de la partie 2. |
| `P14-profil-nouveaux-codes-etape-1` · Nouveaux codes de secours · étape 1 | Nouvel écran | C9, M21, N4, Q2 | Écran ou e-mail nouveau de la partie 2. |
| `P14-profil-nouveaux-codes-etape-2` · Nouveaux codes de secours · étape 2 | Nouvel écran | C9, M21, N4, Q2 | Écran ou e-mail nouveau de la partie 2. |
| `P14-profil-nouveaux-codes-etape-2-gardes` · Nouveaux codes de secours · codes gardés | Nouvel écran | C9, M21, N4, Q2 | Écran ou e-mail nouveau de la partie 2. |
| `P14-profil-nouveaux-codes-refus` · Nouveaux codes de secours · mot de passe refusé | Nouvel écran | C9, M21, N4, Q2 | Écran ou e-mail nouveau de la partie 2. |
| `P15-profil-appareils-connexions` · Vos appareils et connexions | Nouvel écran | M16, M17, N5, Q3 | Écran ou e-mail nouveau de la partie 2. |
| `P15-profil-appareils-connexions-vide` · Vos appareils et connexions · aucun autre appareil | Nouvel écran | M16, M17, N5, Q3 | Écran ou e-mail nouveau de la partie 2. |
| `P15-profil-deconnecter-tous` · Déconnecter tous les autres appareils | Nouvel écran | M16, M17, N5, Q3 | Écran ou e-mail nouveau de la partie 2. |
| `P15-profil-deconnecter-tous-refus` · Déconnecter tous les autres appareils · refus | Nouvel écran | M16, M17, N5, Q3 | Écran ou e-mail nouveau de la partie 2. |
| `P16-profil-telecharger-mes-donnees` · Télécharger mes données | Nouvel écran | M26, M33, Q10 | Écran ou e-mail nouveau de la partie 2. |
| `P2-profil-adresse-en-attente-v2` · Votre profil · adresse en attente (v2) | Ajout | M13 | Une phrase dit que le nouveau lien remplace le précédent. |
| `P4-profil-mot-de-passe-v2` · Votre profil · changer le mot de passe (v2) | Correction proposée | E10, Q6 | La phrase « le propriétaire est prévenu du changement » contredit la règle pour le propriétaire lui-même ; l’aide et les lignes du mot de passe suivent les nouvelles règles. |
| `P5-profil-2fa-activer-v2` · Votre profil · mettre en service la double authentification (v2) | Ajout | E11, M12, R10, Q2 | Le mot de passe actuel et l’information courte PC0e s’ajoutent. |
| `P6-profil-codes-de-secours-autre-compte` · Vos codes de secours · responsable (v2) | Ajout | C17, E15, Q1 | Variante dessinée pour un responsable : aide selon le rôle ou code de l’application demandé. |
| `P6-profil-codes-de-secours-v2` · Vos codes de secours · propriétaire (v2) | Ajout | C17, C9, E15, Q1 | Aide selon le rôle (propriétaire) et bouton « Générer de nouveaux codes » ; le reste est inchangé. |
| `P7-profil-2fa-en-service-v2` · Votre profil · double authentification en service (v2) | Ajout | C9, E16, Q1 | « Générer de nouveaux codes », « Changer d’application » et, quand il reste 3 codes, un avertissement s’ajoutent. |
| `P7-profil-2fa-peu-de-codes` · Votre profil · il reste trois codes de secours | Ajout | E16, M21, N4 | « Générer de nouveaux codes », « Changer d’application » et, quand il reste 3 codes, un avertissement s’ajoutent. |
| `P8-profil-2fa-desactiver-v2` · Votre profil · désactiver la double authentification (v2) | Ajout | E17, Q1, Q2 | Variante dessinée pour un responsable : aide selon le rôle ou code de l’application demandé. |
| `P9-profil-membre-v2` · Votre profil · membre (v2) | Ajout | E9, M10, M33, Q10 | L’aide du mot de passe et la carte « Vos données » s’ajoutent. |

### Transmission de la propriété

| Écran | Marque | Références | Ce qu’il montre |
|---|---|---|---|
| `T8-transmission-proposer-refus-v2` · Transmettre la propriété · refus (v2) | Correction proposée | C13, E20 | « collaborateur actif » devient « membre du cabinet actif », mot de la règle des cabinets. |
| `T9-transmission-en-attente-v2` · Transmission de la propriété · en attente (v2) | Ajout | M13 | Une phrase dit que le nouveau lien remplace le précédent. |

### Pages publiques et courrier

| Écran | Marque | Références | Ce qu’il montre |
|---|---|---|---|
| `N10-politique-de-confidentialite` · Politique de confidentialité | Nouvel écran | M1, M14, M3, M6, N10, R10, Q1, Q3, Q4, Q6, Q10 | Écran ou e-mail nouveau de la partie 2. |
| `N11-conditions-generales` · Conditions générales d’utilisation | Nouvel écran | M15, M30, M5, N11, R11 | Écran ou e-mail nouveau de la partie 2. |
| `N12-cookies-et-traceurs` · Cookies et traceurs | Nouvel écran | M7, N12, R13, Q5 | Écran ou e-mail nouveau de la partie 2. |
| `N13-aide-et-contact` · Aide et contact | Nouvel écran | M25, M31, N13 | Écran ou e-mail nouveau de la partie 2. |
| `N13-aide-et-contact-recuperation` · Aide et contact · récupération de l’accès | Nouvel écran | N1, N13 | Écran ou e-mail nouveau de la partie 2. |
| `N8-courrier-recommande` · Le courrier recommandé | Nouvel écran | M1, M29, N8, R10 | Écran ou e-mail nouveau de la partie 2. |
| `N8-courrier-recommande-recuperation` · Le courrier recommandé · récupération de l’accès | Nouvel écran | N8 | Écran ou e-mail nouveau de la partie 2. |
| `N9-mentions-legales` · Mentions légales | Nouvel écran | M31, M8, N9, R13 | Écran ou e-mail nouveau de la partie 2. |

### E-mails

| Écran | Marque | Références | Ce qu’il montre |
|---|---|---|---|
| `EM01-lien-inscription` · E-mail · lien d’inscription | Nouvel écran |  | Écran ou e-mail nouveau de la partie 2. |
| `EM02-accuse-de-reception` · E-mail · accusé de réception | Nouvel écran | R11, R6 | Écran ou e-mail nouveau de la partie 2. |
| `EM03-nouvelle-adresse` · E-mail · nouvelle adresse (à la nouvelle) | Nouvel écran |  | Écran ou e-mail nouveau de la partie 2. |
| `EM03b-ancienne-adresse` · E-mail · nouvelle adresse (à l’ancienne) | Nouvel écran | R15, Q9 | Écran ou e-mail nouveau de la partie 2. |
| `EM04-mot-de-passe-oublie` · E-mail · mot de passe oublié | Nouvel écran |  | Écran ou e-mail nouveau de la partie 2. |
| `EM05-lien-expert-comptable` · E-mail · lien de l’expert-comptable | Nouvel écran |  | Écran ou e-mail nouveau de la partie 2. |
| `EM06-transmission-proposition` · E-mail · transmission, la proposition | Nouvel écran |  | Écran ou e-mail nouveau de la partie 2. |
| `EM06b-transmission-refus` · E-mail · transmission, le refus | Nouvel écran |  | Écran ou e-mail nouveau de la partie 2. |
| `EM06c-transmission-acceptation` · E-mail · transmission, l’acceptation | Nouvel écran |  | Écran ou e-mail nouveau de la partie 2. |
| `EM07-inscription-close` · E-mail · clôture de l’inscription | Nouvel écran |  | Écran ou e-mail nouveau de la partie 2. |
| `EM08-premiere-connexion-compte` · E-mail · première connexion d’un compte | Nouvel écran |  | Écran ou e-mail nouveau de la partie 2. |
| `EM09-acces-redonne` · E-mail · accès redonné | Nouvel écran |  | Écran ou e-mail nouveau de la partie 2. |
| `EM09b-premier-mot-de-passe-choisi` · E-mail · premier mot de passe choisi ensuite | Nouvel écran |  | Écran ou e-mail nouveau de la partie 2. |
| `EM10-alerte-appareil-jamais-vu` · E-mail · alerte, appareil jamais vu | Nouvel écran | M18, Q4 | Écran ou e-mail nouveau de la partie 2. |
| `EM10b-alerte-mot-de-passe-change` · E-mail · alerte, mot de passe changé | Nouvel écran | M18, Q4 | Écran ou e-mail nouveau de la partie 2. |
| `EM10c-alerte-double-authentification` · E-mail · alerte, double authentification | Nouvel écran | M18, Q4 | Écran ou e-mail nouveau de la partie 2. |
| `EM10d-alerte-nouveaux-codes` · E-mail · alerte, nouveaux codes de secours | Nouvel écran | M18, Q4 | Écran ou e-mail nouveau de la partie 2. |
| `EM10e-alerte-echecs-proprietaire` · E-mail · alerte, essais manqués | Nouvel écran | M18, Q4 | Écran ou e-mail nouveau de la partie 2. |
| `EM11-violation-de-donnees` · E-mail · violation de données | Nouvel écran | R14 | Écran ou e-mail nouveau de la partie 2. |

## Couverture de 3.1, 3.2 et 3.3

| Repère | Où il est dessiné |
|---|---|
| M1 | N8 (information de l’article 14, PC17) |
| M2 | M3-v2, M4-v2, EM05 (PC0c, PC0d) |
| M3 | N10 |
| M4 | A3-v2 (PC0), K1 à K5-v2 (PC0b), P5-v2 (PC0e) |
| M5 | A3-v2, K1 à K5-v2, N11, C6 |
| M6 | N10 (durées), N11 |
| M7 | N12, D1-v2, D4-v2 |
| M8 | N9 |
| M9 | EM11, M5 (R14) |
| M10 | A3-v2, A3-mot-de-passe-refus-v2, M2, M4, P4-v2 |
| M11 | EM03b, P11-v2 (R15) |
| M12 | P5-v2, P8-v2, P13, P14, N14 (Q2) |
| M13 | M1-lien-envoye-v2, P2-v2, T9-v2 |
| M14 | N10, N13, P16 |
| M15 | N9 (langue) ; la déclaration d’accessibilité n’est pas dessinée (voir plus bas) |
| M16 et M17 | P15 (Q3) |
| M18 | EM10 à EM10e (Q4) |
| M19 | C1-v2 et ses 6 variantes, C1-connexion-session-terminee (Q5) |
| M20 | D6 (quatre rôles), D3-v2 |
| M21 | P13, P14, P7-v2, P7 peu de codes |
| M22 | A3-v2, K1 à K5-v2, M1-v2 et états de l’anti-robot (Q7) |
| M23 | A3-mot-de-passe-refus-v2, M5 |
| M24 | Q8 : aucun écran |
| M25 | K5-v2, M1-v2, D6, N13 |
| M26 | P1-v2, P9-v2, P10-v2, P16 (Q10) |
| M27 | D7 (application et code de secours), P13 attente, N14 attente |
| M28 | L3-lien-adresse-introuvable, V2-verification-courrier-impossible (Q11) |
| M29 | N8 et N8 récupération |
| M30 | C6 |
| M31 | N9 à N13 |
| M32 | A3-v2, K4-v2, M2, M4, P4-v2 |
| M33 (C9 à C16) | C9 P6-v2 et P7-v2 ; C10 D4-v2 ; C11 M2-v2 ; C12 V7-v2 ; C13 T8-v2 ; C14 A3-v2 ; C15 V5-v2 ; C16 L1-lien-avertissement-v2 |
| M34 | EM01 à EM11 |
| M35 | D1-v2, D4-v2, C1-v2 |

## Choix par défaut dessinés (Q1 à Q11)

| Question | Choix a dessiné | Écrans qu’elle change |
|---|---|---|
| **Q1** · Double authentification obligatoire : pour qui ? | Obligatoire pour le propriétaire et pour tout administrateur, proposée aux autres comptes. | `D5-2fa-obligatoire-v2`, `D6-2fa-plus-de-code-cabinet`, `D6-2fa-plus-de-code-expert-comptable`, `D6-2fa-plus-de-code-proprietaire`, `D6-2fa-plus-de-code-responsable`, `N10-politique-de-confidentialite`, `P1-profil-proprietaire-v2`, `P6-profil-codes-de-secours-autre-compte`, `P6-profil-codes-de-secours-v2`, `P7-profil-2fa-en-service-v2`, `P8-profil-2fa-desactiver-v2`, `V1-premieres-etapes-v2` |
| **Q2** · Gérer la double authentification : avec quoi ? | Le mot de passe actuel, plus un code quand la double authentification est déjà en service. | `P13-profil-application-changee`, `P13-profil-changer-application`, `P13-profil-changer-application-attente`, `P13-profil-changer-application-code-refuse`, `P13-profil-changer-application-mot-de-passe-refuse`, `P14-profil-nouveaux-codes-etape-1`, `P14-profil-nouveaux-codes-etape-2`, `P14-profil-nouveaux-codes-etape-2-gardes`, `P14-profil-nouveaux-codes-refus`, `P5-profil-2fa-activer-v2`, `P8-profil-2fa-desactiver-v2` |
| **Q3** · Appareils connectés et journal des connexions | Une section « Vos appareils et connexions » dans le profil. | `N10-politique-de-confidentialite`, `P15-profil-appareils-connexions`, `P15-profil-appareils-connexions-vide`, `P15-profil-deconnecter-tous`, `P15-profil-deconnecter-tous-refus` |
| **Q4** · Alertes de sécurité par e-mail | Un e-mail à chaque geste sensible : appareil jamais vu, mot de passe changé, double authentification désactivée ou remise à zéro, nouveaux codes, seuil d’échecs au propriétaire. | `EM10-alerte-appareil-jamais-vu`, `EM10b-alerte-mot-de-passe-change`, `EM10c-alerte-double-authentification`, `EM10d-alerte-nouveaux-codes`, `EM10e-alerte-echecs-proprietaire`, `N10-politique-de-confidentialite` |
| **Q5** · Durée des sessions et « Rester connecté » | Sessions de 12 h (16 h sur un poste reconnu), 2 h d’inactivité ; « Rester connecté » 30 jours. | `C1-connexion-proprietaire-v2`, `C1-connexion-session-terminee`, `C1-connexion-v2`, `C2-connexion-erreur-v2`, `C2-connexion-forme-v2`, `C3-connexion-attente-v2`, `C4-connexion-poste-non-reconnu-v2`, `C5-connexion-compte-ferme-v2`, `N12-cookies-et-traceurs` |
| **Q6** · Règles du mot de passe | Les règles décidées, avec deux ajouts : trois sortes ou 15 caractères sans autre règle, et les mots de passe courants refusés. | `A3-inscription-proprietaire-v2`, `A3-mot-de-passe-refus-v2`, `K1-code-saisie-v2`, `K2-code-faux-v2`, `K3-code-trop-de-saisies-v2`, `K4-code-mot-de-passe-v2`, `K5-code-validation-impossible-v2`, `M2-nouveau-mot-de-passe-refus-v2`, `M2-nouveau-mot-de-passe-v2`, `M3-expert-comptable-lien-v2`, `M4-mot-de-passe-refus-v2`, `M4-premier-mot-de-passe-v2`, `N10-politique-de-confidentialite`, `P4-profil-mot-de-passe-v2` |
| **Q7** · Anti-robot | Un test calculé par le navigateur, servi par PILIQI, sur A3, « Mot de passe oublié » et la page du code. | `A3-inscription-anti-robot-echec`, `A3-inscription-anti-robot-en-cours`, `A3-inscription-proprietaire-v2`, `K1-code-saisie-v2`, `K2-code-faux-v2`, `K3-code-trop-de-saisies-v2`, `K4-code-mot-de-passe-v2`, `K5-code-validation-impossible-v2`, `M1-mot-de-passe-oublie-v2` |
| **Q8** · Clés d’accès (passkeys) | Après la mise en production, d’abord second facteur, puis connexion sans mot de passe pour le propriétaire. Aucun écran dans ce module. | aucun : rien à dessiner (index, rubrique « sans écran ») |
| **Q9** · Délai après un changement d’adresse de connexion | 72 heures. | `EM03b-ancienne-adresse`, `P11-adresse-confirmee-v2` |
| **Q10** · Export des données personnelles | « Télécharger mes données » dans le profil, en JSON et en PDF. | `N10-politique-de-confidentialite`, `P1-profil-proprietaire-v2`, `P10-profil-expert-comptable-v2`, `P16-profil-telecharger-mes-donnees`, `P9-profil-membre-v2` |
| **Q11** · Adresse du courrier recommandé, et courrier impossible | Toujours l’adresse officielle du siège ; si aucune adresse n’est lisible, la société est créée sans courrier et le dépôt de pièces s’ouvre. | `A2-diffusion-partielle-v2`, `L1-lien-diffusion-partielle-v2`, `L3-lien-adresse-introuvable`, `V2-verification-attente-diffusion-partielle`, `V2-verification-courrier-impossible`, `V5-nouveau-courrier-diffusion-partielle` |

## Ajouts au-delà de E1 à E22 (à valider)

- **Q1 a** : D5 pour le propriétaire (« Votre rôle exige la double authentification »), première étape de V1, P1 (carte « non activée », pastille « Obligatoire »), P7 sans « Désactiver », P8 dessiné pour un responsable.
- **Q3 a** : N5 dessiné comme section sous « Appareils de confiance » du profil, avec son état vide, la fenêtre « Confirmez avec votre mot de passe » et son refus.
- **Q4 a** : six e-mails d’alerte (EM10 à EM10e).
- **Q5 a** : page de connexion « la session a pris fin ».
- **Q9 a, M13, M25** : phrase de 72 heures sur P11, renvoi d’un lien qui remplace le précédent (M1, P2, T9), liens « Aide et contact » (K5, M1, D3).
- **Q10 a** : carte « Vos données » dans P1, P9 et P10, et fenêtre P16.
- **Q11 a** : V2 et V5 en diffusion partielle (nom et commune seulement), L3 « courrier impossible » et V2 « courrier impossible ».
- **R11** : la version des conditions acceptée et son PDF, dans une carte du profil du propriétaire (P1) ; **emplacement proposé, à valider**.
- **R14** : écran M5 (nouveau mot de passe imposé) ; l’e-mail EM11 laisse les faits à écrire par l’éditeur.
- **Rôles** : D6 en quatre versions, N8 en deux (inscription, récupération de l’accès), N13 avec et sans l’objet « Récupération de l’accès du propriétaire », P13 et P14 avec leurs refus, attentes et réussite, N14 en trois états.
- **Q7 a** : l’anti-robot, avec ses états « en cours » et « échec », sur A3, K1 à K5 et M1.

## Textes proposés

Les textes entre guillemets des écrans N1 à N14 et des e-mails sont ceux de l’étude `etudes/partie-02.md`. Textes écrits en plus (à relire) :

- P1 : « Obligatoire pour le propriétaire et les administrateurs de la société. Mettez-la en service pour continuer. » ; carte « Vos données » : « Un fichier JSON et un PDF des données de votre compte : identité, adresses, connexions, appareils de confiance, acceptations des conditions. » ; carte « Conditions générales acceptées ».
- P7 : « Obligatoire pour votre rôle : elle ne se désactive pas. » ; P7 à trois codes : « Il vous reste 3 codes de secours : générez-en de nouveaux. » (texte de l’étude).
- P11 : « Par prudence, « Mot de passe oublié » n’enverra rien à cette adresse pendant 72 heures. Votre ancienne adresse a été prévenue du changement. »
- D7 : « Réessayez dans 1 minute 42 » et « Le décompte tourne dans votre navigateur ; la durée double à chaque série de 5 essais manqués. »
- P15 : titres « Connectés maintenant » et « Vos 20 dernières connexions » ; « Les autres appareils seront déconnectés aussitôt ; vous restez connecté ici. »
- C6 : la liste « Ce qui change » (données personnelles, téléchargement des données, double authentification obligatoire) est un exemple : l’éditeur l’écrit.
- P16 : « Le fichier contient les données de votre compte … Il ne contient ni clients ni documents de la société. »
- M5 : « Par précaution, le mot de passe de votre compte doit être renouvelé : il a pu figurer dans une fuite de données. »
- N9 à N13 : textes de la partie 9 (ML1 à ML6, PC1 à PC18, CG1 à CG13, CT0 à CT6) ; les pages se déplient pour tenir sur un téléphone ; les crochets restent à remplir.
- N13 : quatre cas fréquents, chacun en une phrase ; adresse e-mail et adresse postale de l’éditeur en crochets.
- E-mails : les objets et les corps sont écrits ici ; aucun ne contient l’identifiant de connexion ; chacun porte le pied « PILIQI · [éditeur] · Politique de confidentialité ».

## Pour le lot du code

Ce qui ne se dessine pas, avec la référence de l’étude (3.4) :

- **M36** table `appareils_retenus` (isolation par société, secret haché SHA-256, libellé, 30 jours, retrait) pour « Appareils de confiance » (P7, P15).
- **M37** tables `versions_conditions` et `acceptations_conditions` (versions en ajout seul, acceptation par société, personne, instant) pour C6, N11, P1.
- **M38** colonnes de `demandes_inscription` : version des conditions et instant, déclaration, mot de passe haché hors `donnees`, adresse IP à part, purge (R12).
- **M39** `transmissions_propriete` : `refusee_le`, une seule proposition en attente par société (index unique partiel), jeton haché remplacé à chaque renvoi.
- **M40** `codes_de_secours` et `codes_confirmation` : hachage salé argon2id, plus d’unicité sur l’empreinte.
- **M41** `doubles_authentifications` : état « en préparation », `derniere_utilisation_le`, `reinitialisee_le`/`reinitialisee_par`, remplacement du secret au changement d’application (P13).
- **M42** déclencheur de `users` : toutes les sessions se ferment à chaque écriture du mot de passe, au changement d’application et à la remise à zéro ; `doit_changer_mot_de_passe_le` pour M5 (R14).
- **M43** table `connexions` (Q3 a) : 20 dernières connexions, résultat, appareil, poste reconnu ou appareil retenu, adresse IP à part, 1 an.
- **M44** gestes à ajouter au plan, avec jeton : `transmission.refuser`, `transmission.renvoyer_lien`, `adresse.renvoyer_lien`, `adresse.annuler_changement`, `verification.reverifier_etablissements`, `verification.demander_nouveau_courrier`, `deux_facteurs.preparer/activer/desactiver/changer_application/reinitialiser`, `codes_de_secours.regenerer`, `appareil.retirer`, `conditions.accepter`, `sessions.fermer_les_autres` ; sans jeton : `deux_facteurs.verifier_pour_geste` (N14), `connexion.annuler`, `connexion.deconnecter`.
- **M45** lectures permises à ajouter dans `isolation-et-lectures.md` : l’appareil retenu désigné par le témoin, le compte désigné par le lien de « Mot de passe oublié », la demande d’inscription désignée par son lien, le compte de la personne inscrite au code du courrier.
- **M46** `pieces_verification` : chiffrement (clé d’enveloppe, algorithme) et tâche d’effacement à 30 jours.
- **M47** `echanges_interfaces` : durée et minimisation (1 an) des réponses de l’INSEE, de l’INPI et de La Poste.
- **M48** jeton des gestes existants : `inscription.confirmer_lien`, `verification.envoyer_courrier`, `verification.saisir_code`, `transmission.accepter`, `mot_de_passe.choisir`, `poste.reconnaitre`.
- **R12** tâche planifiée de purge ; **R14** procédure de violation de données (information des personnes, mot de passe imposé).
- **Q7** preuve de travail servie par PILIQI (M22) ; **Q5** durées de session, témoin « Rester connecté » à 30 jours ; **Q9** délai de 72 heures sur « Mot de passe oublié » ; **Q10** export JSON et PDF du compte ; **Q4** six alertes e-mail.

## Ce qui n’est pas dessiné

- **Q8** (clés d’accès) : aucun écran dans ce module, la réponse a les place après la mise en production.
- **Carte « À faire »** d’une société touchée par une violation de données (R14) : elle relève du tableau de bord.
- **Pages de présentation** (partie 10) : hors module 2. Pour les pages légales, seules N9 à N13 sont dessinées ; le texte complet de `cahier/9` se copie depuis la partie 9.
- **Déclaration d’accessibilité** (M15, R13) : le texte n’est pas arrêté ; aucune page n’est dessinée.
- **Tableaux, colonnes, gestes d’enregistrement et tâches du serveur** : ils sont ci-dessus.

## Écrans de la maquette unique refaits

Aucun. Les écrans « Postes reconnus », « Vérification du cabinet », « Comptes », « Journal d’audit » et les autres de la maquette unique ne sont pas touchés : les profils montrent la carte « Postes reconnus » telle qu’elle est acceptée.


## Balayage des données du 14/12/2026

- Données fixes · code d’activité 74.10Z · Activités spécialisées de design → 74.14Y · Autres activités spécialisées de design (2 pages).
- Données fixes · code d’activité 86.21Z → 86.21Y (1 page).
- Données fixes · code d’activité 86.21Z · Activité des médecins généralistes → 86.21Y · Activités de médecine générale (1 page).
- Images · 3 pages recapturées sur 3 modifiées (12 images, mêmes variantes qu’avant : clair et sombre à 1 280 et à 390 px, clair seul pour les pages « tel qu’il est », WebP sans perte, mêmes noms) : A2-diffusion-partielle-v2, L1-lien-avertissement-v2, L1-lien-diffusion-partielle-v2.
