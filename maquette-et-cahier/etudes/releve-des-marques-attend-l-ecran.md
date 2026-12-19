# Audit des marques « Attend l'écran de la maquette » (partie 3 du plan de construction)

Étude en lecture seule, faite le 19/12/2026 sur `maquette-et-cahier/cahier/5-plan-de-construction.md` et les pages de `maquette-et-cahier/en-cours/`. Les chemins des fichiers sont relatifs à `en-cours/` (sauf ceux qui commencent par `maquette/`, relatifs à `maquette-et-cahier/`).

## Suite donnée dans le plan de construction (19/12/2026)

- Marques levées (28) : L07, L08, L09, L10, L17, L24, L31, L33, L37, L38, L40, L50, L62, L68, L74, L78, L79, L80 (écrans dessinés et acceptés par l'éditeur, décision du 13/12/2026, aucun refus sur leur page de revue) ; L71 (222, 095 et 084 corrigés) ; L110 (pages légales N9 à N12, « oui » de l'éditeur le 10/12/2026) ; L36, L53, L58, L63, L69, L73, L75, L77 (ce qui manque n'est demandé par aucune règle, ou est hors du premier PILIQI : il ne se code pas).
- Marques réduites à ce qui manque (10) : L14, L28, L30, L32, L48, L55, L61, L64, L66, L67 ; l'écran qui manque se dessine par le lot W13.
- Marques gardées telles quelles (2) : L21 ; L45, dont les règles manquent aussi.
- Le plan de construction cite ce relevé dans chaque marque levée ou réduite, et sa partie 4.8 liste les 12 lots qui attendent encore un écran.

## Méthode

- Marques relevées dans chaque bloc `#### Lxx` de la partie 3 (champ « Marques », ses sous-puces, ou le champ « Types d'activité (TA) » pour L28 et L36) ; les marques dites « levée(s) » dans leur bloc sont écartées.
- Chaque élément nommé par la marque est cherché dans le texte complet de chaque page HTML de `en-cours/` (pages, bandes « Annotation de maquette » et galeries `index.html`), et pour les identifiants E-Mxx-nn par leur définition dans `cahier/1-cahier-des-charges.md` et les études `etudes/partie-13.md` à `partie-18.md`.
- Verdict strict : « dessiné » seulement si une page montre l'élément ; « en partie » si une page en montre une partie (ce qui manque est dit) ; « absent » si rien ne le montre (les lieux et termes cherchés sont dits).
- Les pages `depart-…` (images « Tel qu'il est ») sont ignorées. Les pages de `images-module-2b` et `images-module-2c` sont des « propositions à accepter ou refuser » : elles comptent comme dessinées, avec la réserve signalée. Les corrections « sauf si vous dites non » (E18.x, Fxx) comptent comme dessinées.
- Tous les chemins cités ont été vérifiés : chaque fichier existe.

Légende : **dessiné** · **en partie** · **absent**.

## Portée

Le relevé de la ligne 5300 (§ 4.8) compte 42 lots. Deux d'entre eux n'ont plus de marque active dans leur bloc : L11 (levée le 14/12/2026, ligne 785) et L12 (deux marques levées le 14/12/2026, ligne 816) ; ils ne sont pas étudiés plus bas. L84, levé le 19/12/2026 (ligne 2900), n'est pas dans la liste. Restent **40 marques actives**, toutes étudiées ci-dessous, chacune avec le texte exact de sa ligne du plan (vérifié par le script).

## L07 · Connexion, profil et postes reconnus

- Ligne du plan : 617 (champ « Marques »)
- Marque : « Attend l'écran de la maquette : connexion, profil, mot de passe oublié, premier mot de passe (S139) ; double authentification (S79) ».

| élément | verdict | preuve (fichiers) | ce qui manque |
|---|---|---|---|
| Connexion | **dessiné** | Page « Connexion » : identifiant de 8 chiffres ou adresse du propriétaire, mot de passe, « Mot de passe oublié ? », « Rester connecté » ; refus, attente, poste non reconnu, compte fermé (C2 à C5) ; versions v2 et « session terminée » dans 2b.<br>`images-module-2/C1-connexion.html`<br>`images-module-2/C1-connexion-proprietaire.html`<br>`images-module-2/C2-connexion-erreur.html`<br>`images-module-2/C3-connexion-attente.html`<br>`images-module-2/C4-connexion-poste-non-reconnu.html`<br>`images-module-2/C5-connexion-compte-ferme.html`<br>`images-module-2b/C1-connexion-v2.html` | — |
| Profil | **dessiné** | « Profil » du propriétaire, d'un membre et de l'expert-comptable : adresse de connexion, mot de passe, double authentification, postes ; fenêtres de changement d'adresse et de mot de passe ; appareils et connexions (P15, 2b).<br>`images-module-2/P1-profil-proprietaire.html`<br>`images-module-2/P2-profil-adresse-en-attente.html`<br>`images-module-2/P3-profil-changer-adresse.html`<br>`images-module-2/P4-profil-mot-de-passe.html`<br>`images-module-2/P9-profil-membre.html`<br>`images-module-2/P10-profil-expert-comptable.html`<br>`images-module-2b/P1-profil-proprietaire-v2.html`<br>`images-module-2b/P15-profil-appareils-connexions.html` | — |
| Mot de passe oublié | **dessiné** | Demande par l'adresse du propriétaire, message neutre « lien envoyé », attente de 60 s, page du lien avec le nouveau mot de passe, lien expiré, confirmation.<br>`images-module-2/M1-mot-de-passe-oublie.html`<br>`images-module-2/M1-lien-envoye.html`<br>`images-module-2/M1-lien-attente.html`<br>`images-module-2/M2-nouveau-mot-de-passe.html`<br>`images-module-2/M2-lien-invalide.html`<br>`images-module-2/M2-mot-de-passe-enregistre.html` | — |
| Premier mot de passe | **dessiné** | « Choisissez votre mot de passe » imposé au membre qui se connecte avec son identifiant ; refus « l'identifiant » ; lien de 7 jours de l'expert-comptable (M3).<br>`images-module-2/M4-premier-mot-de-passe.html`<br>`images-module-2/M4-mot-de-passe-refus.html`<br>`images-module-2b/M4-premier-mot-de-passe-v2.html`<br>`images-module-2/M3-expert-comptable-lien.html` | — |
| Double authentification (S79) | **dessiné** | Saisie du code à six chiffres, code refusé, code de secours, appareil de confiance, page qui l'exige pour un compte de cabinet (D5), activation par QR code, codes de secours, désactivation refusée au cabinet.<br>`images-module-2/D1-2fa-code.html`<br>`images-module-2/D2-2fa-code-faux.html`<br>`images-module-2/D3-2fa-secours.html`<br>`images-module-2/D4-2fa-appareil.html`<br>`images-module-2/D5-2fa-obligatoire.html`<br>`images-module-2/P5-profil-2fa-activer.html`<br>`images-module-2/P6-profil-codes-de-secours.html`<br>`images-module-2/P7-profil-2fa-en-service.html`<br>`images-module-2/P8-profil-2fa-desactiver.html`<br>`images-module-2b/D6-2fa-plus-de-code-cabinet.html` | — |

**Proposition** : Marque entièrement levable.

Remarques : Les pages de 2b sont des « propositions à accepter ou refuser » (galerie) ; celles de images-module-2 sont acceptées (PARTIES-ET-ECRANS.md). La marque « À revoir après une étude : S79 » du même lot n'est pas concernée.

## L08 · E-mails, notifications, fichiers reçus et jetons

- Ligne du plan : 650 (champ « Marques »)
- Marque : « Attend l'écran de la maquette : carte de notification du modèle A dans les trois espaces (S139) ».

| élément | verdict | preuve (fichiers) | ce qui manque |
|---|---|---|---|
| Carte de notification du modèle A, espace d'un établissement | **dessiné** | Carte en haut à droite sous la barre : icône, titre, texte, bouton « Voir », croix, barre du temps qui reste (8 secondes), trois cartes au plus, une seule à l'ouverture de session.<br>`images-module-26/N26.5-carte-de-notification-etablissement-une-carte.html`<br>`images-module-26/N26.5-carte-de-notification-etablissement-trois-cartes.html`<br>`images-module-26/N26.5-carte-de-notification-etablissement-ouverture-de-session.html` | — |
| Carte de notification du modèle A, espace de la société | **dessiné** | Même carte dans l'espace de la société (« elle reste 8 secondes », « barre de temps », « Voir »).<br>`images-module-26/N26.5-carte-de-notification-societe-une-carte.html` | — |
| Carte de notification du modèle A, espace du cabinet | **dessiné** | Espace du cabinet vu par Claire D. : carte glissant du bord droit, 8 secondes, barre du temps, bouton de la notification.<br>`images-module-26/R26.2-carte-de-notification-cabinet-une-carte.html`<br>`images-module-26/R26.2-carte-de-notification-cabinet-trois-cartes.html`<br>`images-module-26/R26.2-carte-de-notification-cabinet-ouverture-de-session.html` | — |

**Proposition** : Marque entièrement levable.

Remarques : Les pages « depart-… » du même dossier sont les images « Tel qu'il est » et ne comptent pas. Le « point ouvert » de la partie 26 sur la notification « déjà montrée » (même bloc) reste.

## L09 · Inscription et vérification de la société

- Ligne du plan : 722 (champ « Marques »)
- Marque : « Attend l'écran de la maquette : inscription (SIREN, type à deux choix, adresse, mot de passe), page du lien (type confirmé, établissements du répertoire à cocher, code et activités de chacun, « Je vends moi-même ici »), code du courrier, société suspendue ou close (S139 ; TA, partie 7.1) ».

| élément | verdict | preuve (fichiers) | ce qui manque |
|---|---|---|---|
| Inscription : SIREN | **dessiné** | Étape 2 : SIREN saisi, lecture au répertoire Sirene, refus (mal formé, inconnu, déjà pris, cessée), répertoire indisponible.<br>`images-module-2/A2-inscription-siren.html`<br>`images-module-2/A2-siren-invalide.html`<br>`images-module-2/A2-siren-inconnu.html`<br>`images-module-2/A2-siren-pris.html`<br>`images-module-2/A2-siren-ferme.html`<br>`images-module-2/A2-repertoire-indisponible.html` | — |
| Inscription : type à deux choix | **dessiné** | Étape 1 : deux choix « Entreprise » et « Cabinet d'expertise comptable », sans valeur par défaut, refus sans choix, refus d'un cabinet hors 69.20Y/69.20Z.<br>`images-module-2/A1-inscription-type.html`<br>`images-module-2/A1-inscription-type-choisi.html`<br>`images-module-2/A1-inscription-type-refus.html`<br>`images-module-2/A2-cabinet-code.html` | — |
| Inscription : adresse et mot de passe | **dessiné** | Étape 3 : adresse e-mail, mot de passe avec règles, acceptations ; refus ; « Vérifiez vos e-mails ».<br>`images-module-2/A3-inscription-proprietaire.html`<br>`images-module-2/A3-inscription-erreurs.html`<br>`images-module-2/A3-mot-de-passe-refus.html`<br>`images-module-2/A3-inscription-adresse-exemple.html`<br>`images-module-2/A4-inscription-envoyee.html`<br>`images-module-2b/A3-inscription-proprietaire-v2.html` | — |
| Page du lien : type confirmé | **dessiné** | Récapitulatif « Votre activité : Entreprise / Cabinet d'expertise comptable » et la case « J'ai compris que ce type d'activité ne pourra plus changer ».<br>`images-module-2/L3-lien-confirmation.html` | — |
| Page du lien : établissements du répertoire à cocher, code et activités de chacun | **dessiné** | Étape 4 : établissements actifs lus au répertoire, cochés, chacun avec son code et ses activités proposées d'après son code d'activité ; refus et diffusion partielle.<br>`images-module-2/L1-lien-etablissements.html`<br>`images-module-2/L1-lien-aucun-etablissement.html`<br>`images-module-2/L1-lien-code-refuse.html`<br>`images-module-2/L1-lien-nic-refuse.html`<br>`images-module-2/L1-lien-avertissement.html`<br>`images-module-2/L1-lien-diffusion-partielle.html` | — |
| Page du lien : « Je vends moi-même ici » | **dessiné** | Étape 5 : pour chaque établissement choisi, la case « Je vends moi-même ici » (cochée au siège, décochée à la Cave) et le mot de passe redemandé.<br>`images-module-2/L2-lien-vente.html`<br>`images-module-2/L2-lien-vente-mot-de-passe.html` | — |
| Code du courrier | **dessiné** | Page publique ouverte par le QR code : SIREN, code, adresse et mot de passe ; refus, attente, validation impossible ; saisie du code dans « Vérification » (V2).<br>`images-module-2/K1-code-saisie.html`<br>`images-module-2/K2-code-faux.html`<br>`images-module-2/K3-code-trop-de-saisies.html`<br>`images-module-2/K4-code-mot-de-passe.html`<br>`images-module-2/K5-code-validation-impossible.html`<br>`images-module-2/K6-code-procedure-editeur.html`<br>`images-module-2/V2-verification-attente.html` | — |
| Société suspendue | **dessiné** | Bandeau de la société suspendue vu par le propriétaire après la connexion : ce qui continue et ce qui s'arrête.<br>`images-module-2/S1-societe-suspendue.html` | — |
| Société close (résiliée, révoquée, inscription close) | **dessiné** | S2 : société résiliée ou révoquée en lecture seule, « Télécharger vos documents » ; X1 : « Cette inscription est close » (code non saisi en 30 jours, SIREN libéré).<br>`images-module-2/S2-societe-resiliee.html`<br>`images-module-2/X1-inscription-close.html` | X1 a été dessinée avant S151 (19/12/2026) : la page « Inscription close le JJ/MM/AAAA » doit offrir « Télécharger mes données », « Votre profil » et « Déconnexion » ; X1 montre « Inscrire la société de nouveau » et « Me déconnecter ». C'est une correction de l'image, pas un écran manquant. |

**Proposition** : Marque entièrement levable (avec une correction de X1 à proposer à l'éditeur pour S151).

Remarques : Écrans de la partie 2 acceptés (images-module-2) ; les versions v2 de 2b sont des propositions.

## L10 · Paramètres fiscaux et régime de TVA

- Ligne du plan : 752 (champ « Marques »)
- Marque : « Attend l'écran de la maquette : cinq régimes, motifs d'exonération et prorata dans 100 et 106 (TA, partie 7.1) ».

| élément | verdict | preuve (fichiers) | ce qui manque |
|---|---|---|---|
| Cinq régimes de TVA (106, partie fiscale de 100) | **dessiné** | « Paramètres fiscaux de la société » : Réel normal, Franchise en base, Régime simplifié agricole, Remboursement forfaitaire agricole, Activité exonérée, rythme de la CA3 à part ; fenêtre « Régime de TVA » à cinq cartes.<br>`images-module-03/F3.1-parametres-fiscaux-cinq-regimes-et-rythme.html`<br>`images-module-03/N3.1-regime-de-tva.html`<br>`images-module-03/N3.1-regime-de-tva-franchise.html`<br>`images-module-03/N3.1-regime-de-tva-simplifie-agricole.html`<br>`images-module-03/N3.1-regime-de-tva-remboursement-forfaitaire.html`<br>`images-module-03/N3.1-regime-de-tva-activite-exoneree.html`<br>`images-module-03/E3.1-parametres-fiscaux-regime-non-choisi.html` | — |
| Motifs d'exonération | **dessiné** | Fenêtre « Motifs d'exonération » (liste, ajout, retrait refusé, dernier motif) et lien « Motifs d'exonération » de 106 ; régime « Activité exonérée » avec son motif.<br>`images-module-03/N3.4-motifs-d-exoneration.html`<br>`images-module-03/N3.4-motifs-d-exoneration-vide.html`<br>`images-module-03/N3.4-motifs-d-exoneration-societe-mixte.html`<br>`images-module-03/N3.4-motifs-d-exoneration-retrait-refuse.html`<br>`images-module-03/N3.4-motifs-d-exoneration-dernier-motif.html`<br>`images-module-03/E3.1-parametres-fiscaux-activite-exoneree.html` | — |
| Prorata de déduction | **dessiné** | Lien « Prorata de déduction » de 106 pour une société mixte, puce « Société mixte : vos achats seront déduits selon un prorata », carte « Prorata de déduction » de la page TVA (prévisionnel, définitif, régularisation).<br>`images-module-03/E3.1-parametres-fiscaux-saint-martin-et-societe-mixte.html`<br>`images-module-03/N3.4-motifs-d-exoneration-societe-mixte.html`<br>`images-module-10/N10.3-prorata-en-cours.html`<br>`images-module-10/N10.3-fenetre-previsionnel.html`<br>`images-module-10/N10.3-prorata-definitif-a-confirmer.html` | — |

**Proposition** : Marque entièrement levable.

Remarques : Dans la maquette nouvelle, 100 est devenu « Identité de la société » (menu « Identité » et « Paramètres fiscaux » séparés, images-module-09/E9.9-identite-taille-de-l-entreprise.html) : la partie fiscale de 100 que cite L10 est dans 106 (E3.1, F3.1). Le champ « Écrans » de L10 pourrait le dire.

## L14 · Fournisseurs de la société

- Ligne du plan : 920 (champ « Marques »)
- Marque : « Attend l'écran de la maquette : page « Fournisseurs » de l'espace de la société et sa case (S124) ».

| élément | verdict | preuve (fichiers) | ce qui manque |
|---|---|---|---|
| Page « Fournisseurs » de l'espace de la société | **dessiné** | Liste avec trois tuiles, filtre « Archivés », vue d'un administrateur d'une sélection, fenêtre « Nouveau fournisseur », fiche, archivage ; compte et documents (partie 20).<br>`images-module-04/N4.1-fournisseurs-de-la-societe.html`<br>`images-module-04/N4.1-fournisseurs-de-la-societe-vide.html`<br>`images-module-04/N4.1-fournisseurs-de-la-societe-archives.html`<br>`images-module-04/N4.1-fournisseurs-de-la-societe-administrateur.html`<br>`images-module-04/N4.1-nouveau-fournisseur.html`<br>`images-module-04/N4.2-fiche-fournisseur-de-la-societe.html`<br>`images-module-04/N4.2-archiver-un-fournisseur.html`<br>`images-module-20/E20.7-fournisseurs-de-la-societe-filtres-compte.html` | — |
| Case « Gérer les fournisseurs de la société » du compte | **en partie** | (Démo hors en-cours : app-m1.js l. 902 à 916, referentiels.js l. 70.) Son effet est dessiné : menu « Fournisseurs » de l'administrateur coché (REF-4, N4.1-administrateur), refus « Cette page n'est pas ouverte à votre compte » aux autres. La case elle-même n'existe que dans la fenêtre « Modifier la portée et les autorisations de société » de la démo cliquable, sous le libellé « Fournisseurs de la société : créer, modifier, archiver et restaurer leurs fiches ».<br>`images-module-04/N4.1-fournisseurs-de-la-societe-administrateur.html`<br>`images-module-1d/REF-4-menu-administrateur-d-une-selection.html`<br>`maquette/demo/app-m1.js`<br>`maquette/demo/base/referentiels.js` | Aucune image d'en-cours ne montre la fenêtre du compte (101 « Comptes ») avec la case cochée sous son nom de règle « Gérer les fournisseurs de la société » ; le libellé de la démo diffère de celui de catalogue.md et comptes-et-equipe.md. |

**Proposition** : Marque réduite : « Attend l'écran de la maquette : la case « Gérer les fournisseurs de la société » dans la fenêtre d'un compte de 101 (S124) » — ou levée entière si l'éditeur accepte la fenêtre de la démo comme image de la case (C1.4 de etudes/partie-01.md y renvoie déjà pour les cases de société).

## L17 · Factures d'achat, produits et grand livre du stock

- Ligne du plan : 1047 (champ « Marques »)
- Marque : « Attend l'écran de la maquette : « Nouvel article fabriqué », à côté de « Nouveau produit » et « Nouveau service » (TA, partie 7.1) ; achats hors de France (nature de l'achat, monnaie et taux, déclaration en douane, frais d'approche, listes « Dédouanement à compléter » et « TVA étrangère à régulariser », TVA saisie à la main), écrans à faire accepter par l'éditeur (G6, plan de la maquette, module 5) ».

| élément | verdict | preuve (fichiers) | ce qui manque |
|---|---|---|---|
| « Nouvel article fabriqué » à côté de « Nouveau produit » et « Nouveau service » | **dessiné** | Bouton « Nouvel article fabriqué » sur la liste « Produits » (à côté de « Nouveau produit » sur E5.1, à sa place sur F5.1 qui retire « Nouveau produit », S148) ; page « Nouvel article fabriqué » et sa modification.<br>`images-module-05/E5.1-liste-produits.html`<br>`images-module-05/F5.1-liste-nouvel-article-fabrique.html`<br>`images-module-05/N5.1-article-fabrique.html`<br>`images-module-05/N5.1-article-fabrique-restauration.html`<br>`images-module-05/N5.1-modification-article-fabrique.html`<br>`images-module-05/N5.1-menu-sans-composant.html`<br>`images-module-05/N5.1-reference-deja-prise.html` | Rien à dessiner : « Nouveau service » reste sur sa propre liste « Services » (écran existant). |
| Nature de l'achat | **dessiné** | Champ « nature de l'achat » (acquisition intracommunautaire, importation) de « Nouvelle facture d'achat » et de sa fiche.<br>`images-module-05/E5.5-acquisition-ue.html`<br>`images-module-05/E5.5-importation-usd.html`<br>`images-module-05/E5.6-fiche-achat.html` | — |
| Monnaie et taux de change | **dessiné** | Importation en dollars : monnaie, taux de change à huit décimales avec sa source, total converti en euros.<br>`images-module-05/E5.5-importation-usd.html`<br>`images-module-05/E5.6-fiche-achat.html` | — |
| Déclaration en douane | **dessiné** | Fenêtre « Déclaration en douane » : n° et date, taux, droits de douane, base et TVA autoliquidée par taux.<br>`images-module-05/N5.4-douane.html`<br>`images-module-05/N5.4-douane-lecture-seule.html`<br>`images-module-05/N5.4-douane-avoir-deja.html` | — |
| Frais d'approche | **dessiné** | Fenêtre « Rattacher une facture de frais » (facture du transporteur, répartition) et fiche d'achat avec frais rattachés et coût d'entrée.<br>`images-module-05/N5.5-frais.html`<br>`images-module-05/N5.5-frais-deja-rattachee.html`<br>`images-module-05/E5.6-fiche-achat-frais.html` | Le mot « frais d'approche » n'apparaît pas : l'écran dit « facture de frais ». |
| Listes « Dédouanement à compléter » et « TVA étrangère à régulariser » | **dessiné** | Tuiles et filtres « Dédouanement à compléter » et « TVA étrangère à régulariser » de la liste « Factures d'achat » ; fenêtre « Régulariser la TVA étrangère ».<br>`images-module-05/E5.4-liste-achats.html`<br>`images-module-05/N5.6-regulariser-choix.html`<br>`images-module-05/N5.6-regulariser-autre-motif.html` | — |
| TVA saisie à la main | **dessiné** | « Saisir la TVA à la main » avec l'autorisation « Achats : saisir la TVA à la main » et un motif obligatoire.<br>`images-module-05/E5.5-tva-a-la-main.html` | — |
| Acceptation de ces écrans par l'éditeur (G6, module 5) | **en partie** | Les images de la partie 5 sont dessinées (galerie de 94 écrans).<br>`images-module-05/index.html` | Rien dans la maquette ni dans les règles ne note leur acceptation par l'éditeur : la clause « à faire accepter » reste. |

**Proposition** : Marque réduite : « Attend l'acceptation par l'éditeur des images de la partie 5 (G6) : N5.1, E5.4, E5.5, E5.6, N5.4 à N5.6 » ; plus aucun écran à dessiner.

## L21 · Factures et clôture du jour

- Ligne du plan : 1208 (champ « Marques »)
- Marque : « Attend l'écran de la maquette : lignes de débours et lignes exonérées avec leur motif dans 067 et 066 (TA, partie 7.1) ».

| élément | verdict | preuve (fichiers) | ce qui manque |
|---|---|---|---|
| Lignes de débours dans 067 « Créer Facture » et 066 « Créer Devis » | **absent** | Recherche « débours » dans toutes les pages d'en-cours : seuls le total « Débours » de la fiche d'une clôture (images-module-06/E6.7-fiche-cloture-contenu.html, F23.1), la franchise (N3.5) et le site public (SP5) le citent ; aucune page « Créer Facture » ou « Créer Devis » (E4.10, E6.9, E7.3, E7.8, F7.1, F7.2, F7.10, E8.2, E8.3, E9.5, C8.2, E21.4) n'a de ligne ni de bouton de débours. | L'ajout d'une ligne de débours (montant, hors base de la TVA, justificatif) dans Créer Facture et Créer Devis. |
| Lignes exonérées avec leur motif dans 067 et 066 | **absent** | Recherche « exonér », « motif d'exonération », « 261 » : les pages Créer Facture ou Devis ne montrent que les natures exonérées d'opération (export, livraison intracommunautaire : F7.1, E7.8, E4.10) ; E21.4 (soins exonérés) ne montre que « Vente sans fiche nominative », sans ligne ni motif ; le séjour exonéré du meublé (C8.7) est une nuitée, pas une ligne de Créer Facture. | Une ligne exonérée portant son motif (motif déclaré de la société, mention et article de loi imprimés) dans Créer Facture et Créer Devis. |

**Proposition** : Marque inchangée.

Remarques : Recherche faite dans tout en-cours/ (galeries, pages hors galerie et images-module-1d) et dans les LISEZMOI des parties 6, 7, 8 et 1d.

## L24 · Caisse au comptoir

- Ligne du plan : 1321 (champ « Marques »)
- Marque : « Attend l'écran de la maquette : « Transformer en facture » sur la fiche d'un ticket et la recherche d'un ticket par son numéro à la caisse (G1) ; l'annulation du bordereau sur la fiche du ticket (G10) ; à faire accepter par l'éditeur ».

| élément | verdict | preuve (fichiers) | ce qui manque |
|---|---|---|---|
| « Transformer en facture » sur la fiche d'un ticket (G1) | **dessiné** | Bouton « Transformer en facture » de la fiche d'un ticket payé et la fenêtre (ticket en lecture seule, client, référence), avec ses refus.<br>`images-module-06/E6.3-fiche-ticket-transformer-et-reimprimer.html`<br>`images-module-06/N6.1-transformer-en-facture.html`<br>`images-module-06/N6.1-transformer-en-facture-client-professionnel.html`<br>`images-module-06/N6.1-transformer-en-facture-deja-transformee.html`<br>`images-module-06/N6.1-transformer-en-facture-repris-par-un-avoir.html`<br>`images-module-06/N6.1-transformer-en-facture-detaxe.html` | — |
| Recherche d'un ticket par son numéro à la caisse (G1) | **dessiné** | « Retrouver un ticket » sur la caisse : n° saisi ou lu à la douchette, ou jour et montant ; trouvé, aucun, plusieurs, transformé.<br>`images-module-06/E6.1-caisse-retrouver-un-ticket.html`<br>`images-module-06/N6.2-retrouver-un-ticket.html`<br>`images-module-06/N6.2-retrouver-un-ticket-trouve.html`<br>`images-module-06/N6.2-retrouver-un-ticket-aucun.html`<br>`images-module-06/N6.2-retrouver-un-ticket-plusieurs.html`<br>`images-module-06/N6.2-retrouver-un-ticket-transforme.html` | — |
| Annulation du bordereau sur la fiche du ticket (G10) | **dessiné** | Fenêtre « Noter l'annulation du bordereau » (date, n° du nouveau bordereau) ouverte depuis la section « Détaxe » de la fiche du ticket ; bandeau « Annulez ce bordereau dans PABLO, puis notez l'annulation. ».<br>`images-module-07/N7.6-detaxe-noter-l-annulation.html`<br>`images-module-07/N7.6-detaxe-avoir-emis.html`<br>`images-module-07/N7.6-detaxe-visa-note.html` | — |
| Acceptation par l'éditeur | **en partie** | Images dessinées dans les parties 6 et 7.<br>`images-module-06/index.html`<br>`images-module-07/index.html` | Aucune trace de leur acceptation par l'éditeur : la clause reste. |

**Proposition** : Marque réduite : « Attend l'acceptation par l'éditeur des images E6.1, E6.3, N6.1, N6.2 et N7.6 (G1, G10) » ; plus aucun écran à dessiner.

## L28 · Téléchargement des documents par période

- Ligne du plan : 1529 (champ « Types d'activité (TA) »)
- Marque : « Attend l'écran de la maquette : livre des recettes et registre des achats dans les téléchargements (TA, partie 7.1) ».

| élément | verdict | preuve (fichiers) | ce qui manque |
|---|---|---|---|
| Livre des recettes du micro-entrepreneur, par période, en PDF et en tableur | **dessiné** | Page « Livre des recettes » (menu de la société) : période, établissement, colonnes date, pièce, client, nature, vente ou service, mode, montant, espèces, totaux ; boutons « Télécharger (PDF) » et « Télécharger (tableur) ».<br>`images-module-11/N11.13-livre-des-recettes.html`<br>`images-module-11/N11.13-livre-sans-recette.html`<br>`images-module-11/C11.6-micro-entrepreneur-livres-seulement.html` | — |
| Registre des achats, par période, en PDF et en tableur | **dessiné** | Page « Registre des achats » : achats, avoir en négatif, charge d'achat, récapitulatif annuel ; état « non demandé » pour une activité de services seule ; mêmes boutons de téléchargement.<br>`images-module-11/N11.13-registre-des-achats.html`<br>`images-module-11/N11.13-registre-non-demande.html` | — |
| Les deux livres parmi les types de « Télécharger les documents » (014, 053, 108) | **absent** | La bande de N11.13 dit « la même page se télécharge depuis « Télécharger les documents » », mais aucune page « Télécharger les documents » (E11.3, E11.4, E9.13, E5.12, E8.11, E19.6, F11.7 à F11.9) ne montre ces types : recherche « Livre des recettes » et « Registre des achats » limitée à N11.13, C11.6, N11.1, N11.14, N11.15, N3.12, E3.1, N10.6, E12.6. | Les cases « Livre des recettes » et « Registre des achats » dans « Types de documents » de « Télécharger les documents » (société et établissement). |

**Proposition** : Marque réduite : « Attend l'écran de la maquette : livre des recettes et registre des achats parmi les types de « Télécharger les documents » (TA, partie 7.1) ». Si l'éditeur juge que les boutons PDF et tableur de N11.13 suffisent, levée entière.

Remarques : Marque écrite dans le champ « Types d'activité (TA) », non dans « Marques ».

## L30 · Restauration

- Ligne du plan : 1588 (champ « Marques »)
- Marque : « Attend l'écran de la maquette : choix « Sur place / À emporter » à la caisse et dans « Créer Facture », deux taux sur la fiche d'un article (TA, partie 7.1) ».

| élément | verdict | preuve (fichiers) | ce qui manque |
|---|---|---|---|
| Choix « Sur place / À emporter » à la caisse | **dessiné** | Caisse d'un restaurant en mode « Sur place » et « À emporter », bouton « Tables ».<br>`images-module-08/E8.1-caisse-restauration-sur-place.html`<br>`images-module-08/E8.1-caisse-restauration-a-emporter.html`<br>`images-module-08/E8.1-caisse-restauration-tables.html`<br>`images-module-08/N8.12-tables.html` | — |
| Choix « Sur place / À emporter » dans « Créer Facture » | **dessiné** | Section « Restauration » de Créer Facture qui choisit « Sur place » ou « À emporter », chaque ligne gardant son mode et son taux.<br>`images-module-08/E8.3-facture-restauration.html` | — |
| Deux taux sur la fiche d'un article | **en partie** | « Nouvel article fabriqué » d'un établissement « Restauration » : « Taux sur place » et « Taux à emporter », proposés puis confirmés ; menu à prix unique et ses composants.<br>`images-module-05/N5.1-article-fabrique-restauration.html`<br>`images-module-05/N5.1-menu-sans-composant.html` | La fiche d'un produit revendu (catalogue.md : « chaque produit et chaque article fabriqué a deux taux ») : ni la fiche produit (E5.2), ni la création d'un produit depuis la ligne d'achat (E5.5-creer-produit), ni la modification d'un article fabriqué (N5.1-modification-article-fabrique) ne montrent les deux taux dans un établissement « Restauration » (recherche « Taux sur place », « Taux à emporter » : deux pages seulement). |

**Proposition** : Marque réduite : « Attend l'écran de la maquette : deux taux, sur place et à emporter, sur la fiche d'un produit d'un établissement « Restauration » et à sa création depuis la ligne d'achat (TA, partie 7.1) ».

Remarques : Le champ « Écrans » du lot dit encore « Aucun n'est encore dans la maquette » : à corriger.

## L31 · Hébergement et taxe de séjour

- Ligne du plan : 1619 (champ « Marques »)
- Marque : « Attend l'écran de la maquette : « Taxe de séjour » et la nuitée dans « Créer Facture » (TA, partie 7.1) ».

| élément | verdict | preuve (fichiers) | ce qui manque |
|---|---|---|---|
| « Taxe de séjour » de l'établissement (tarifs par catégorie et par période, taxe collectée par jour, états et reversements) | **dessiné** | Page « Taxe de séjour » : onglets « Hébergements », « Tarifs » (par nature et catégorie, par année), « Réglages » (période de la délibération), « États et reversements » ; taxe collectée du jour sur la clôture (E8.9) ; 21 états N8.1.<br>`images-module-08/N8.1-taxe-de-sejour-hebergements.html`<br>`images-module-08/N8.1-taxe-de-sejour-tarifs.html`<br>`images-module-08/N8.1-taxe-de-sejour-reglages.html`<br>`images-module-08/N8.1-taxe-de-sejour-etats-et-reversements.html`<br>`images-module-08/N8.1-taxe-de-sejour-etat-a-etablir.html`<br>`images-module-08/N8.1-taxe-de-sejour-etat-etabli.html`<br>`images-module-08/N8.1-taxe-de-sejour-noter-le-reversement.html`<br>`images-module-08/E8.9-clotures-hebergement.html` | — |
| La nuitée dans « Créer Facture » | **dessiné** | « Ajouter une nuitée » ouvre la fenêtre « Séjour » (hébergement, dates, personnes, exonérés) ; la ligne « Taxe de séjour » s'ajoute, hors TVA.<br>`images-module-08/E8.3-facture-sejour.html`<br>`images-module-08/E8.3-facture-meuble.html`<br>`images-module-08/N8.2-sejour.html`<br>`images-module-08/N8.2-sejour-exoneres-et-domicilie.html` | — |

**Proposition** : Marque entièrement levable.

Remarques : Le champ « Écrans » du lot dit encore « Aucun n'est encore dans la maquette » : à corriger.

## L32 · Chantiers

- Ligne du plan : 1666 (champ « Marques »)
- Marque : « Attend l'écran de la maquette : « Chantiers », « Nouvelle situation », et les lignes et mentions nouvelles de « Créer Facture » et « Créer Devis » (TA, partie 7.1) ».

| élément | verdict | preuve (fichiers) | ce qui manque |
|---|---|---|---|
| « Chantiers » (liste, fiche avec son devis, ses situations et ses retenues à encaisser) | **dessiné** | Liste « Chantiers », fiche d'un chantier (devis, avenants, situations, réception, opposition, solde), « Retenues à encaisser ».<br>`images-module-08/N8.3-chantiers.html`<br>`images-module-08/N8.3-chantiers-vide.html`<br>`images-module-08/N8.4-chantier.html`<br>`images-module-08/N8.4-chantier-retenue-echue.html`<br>`images-module-08/N8.4-chantier-noter-la-reception.html`<br>`images-module-08/N8.6-retenues-a-encaisser.html`<br>`images-module-08/N8.6-encaisser-la-retenue.html` | — |
| « Nouvelle situation » | **dessiné** | Page « Nouvelle situation » (avancement par ligne, retenue, acomptes, net à payer) et ses refus ; facture de solde.<br>`images-module-08/N8.5-nouvelle-situation.html`<br>`images-module-08/N8.5-nouvelle-situation-refus-avancement.html`<br>`images-module-08/N8.5-nouvelle-situation-certification-manquante.html`<br>`images-module-08/N8.5-facture-de-solde.html`<br>`images-module-08/N8.5-situation-en-autoliquidation.html` | — |
| Retenue de garantie dans Créer Facture et Créer Devis | **dessiné** | Section « Chantier » : « Retenue de garantie 5 % de chaque situation / Caution bancaire / Consignation / Aucune ».<br>`images-module-08/E8.2-devis-chantier.html`<br>`images-module-08/E8.3-facture-chantier-situation.html` | — |
| Mention de certification du client | **dessiné** | Bloc « Mention de certification » (modèle du BOFiP en vigueur, nom du client qui certifie), deux mentions pour deux taux, refus sans certification, mention allégée, travaux d'urgence.<br>`images-module-08/E8.2-devis-chantier.html`<br>`images-module-08/E8.2-devis-deux-taux.html`<br>`images-module-08/E8.3-facture-chantier-situation.html`<br>`images-module-08/E8.3-facture-certification-manquante.html`<br>`images-module-08/C8.2-facture-moins-de-1000-euros.html`<br>`images-module-08/C8.2-facture-travaux-d-urgence.html` | — |
| Mentions d'assurance | **dessiné** | Bloc « Attestation d'assurance » (décennale jointe d'office) et refus sans attestation en vigueur.<br>`images-module-08/E8.2-devis-chantier.html`<br>`images-module-08/E8.3-facture-chantier-situation.html`<br>`images-module-08/E8.2-devis-sans-attestation.html`<br>`images-module-08/E8.3-facture-sans-attestation.html`<br>`images-module-08/N8.10-attestations-d-assurance.html` | — |
| Autoliquidation (sous-traitance du bâtiment) dans Créer Facture et Créer Devis | **en partie** | Une situation d'un lot sous-traité : aucune TVA, mention « Autoliquidation ».<br>`images-module-08/N8.5-situation-en-autoliquidation.html` | Ni Créer Facture ni Créer Devis d'un établissement « Chantiers » ne proposent la sous-traitance en autoliquidation hors situation (natures de E8.2 et E8.3 : vente en France, export, DOM, situation, solde ; F7.1 ne montre que l'autoliquidation d'une prestation à un professionnel de l'Union). |

**Proposition** : Marque réduite : « Attend l'écran de la maquette : la sous-traitance en autoliquidation dans « Créer Facture » et « Créer Devis » d'un établissement « Chantiers » (TA, partie 7.1) ».

Remarques : Le champ « Écrans » du lot dit encore « Aucun n'est encore dans la maquette » : à corriger.

## L33 · Location et dépôts de garantie

- Ligne du plan : 1693 (champ « Marques »)
- Marque : « Attend l'écran de la maquette : « Dépôts de garantie » et le contrat de location (TA, partie 7.1) ».

| élément | verdict | preuve (fichiers) | ce qui manque |
|---|---|---|---|
| « Dépôts de garantie » (reçus, rendus, gardés) | **dessiné** | Dépôt reçu, rendu et gardé par contrat (colonnes de « Contrats de location »), fenêtres « Recevoir un dépôt », « Rendre le dépôt », « Garder une part du dépôt » (motifs), caisse d'un loueur, relevés et clôtures qui les comptent à part.<br>`images-module-08/N8.7-contrats-de-location.html`<br>`images-module-08/N8.9-recevoir-un-depot.html`<br>`images-module-08/N8.9-rendre-le-depot.html`<br>`images-module-08/N8.9-garder-une-part-dommage.html`<br>`images-module-08/C8.1-garder-une-part-remise-en-etat.html`<br>`images-module-08/E8.1-caisse-location-depots.html`<br>`images-module-08/E8.9-releves-location.html`<br>`images-module-08/E8.9-clotures-location.html` | Pas de page intitulée « Dépôts de garantie » : la maquette les suit dans « Contrats de location » ; le champ « Écrans » du lot est à aligner. |
| Contrat de location | **dessiné** | Fiche d'un contrat (série CTR), « Nouveau contrat de location », refus du moyen de transport hors de France, téléchargement des contrats.<br>`images-module-08/N8.8-contrat-de-location.html`<br>`images-module-08/N8.8-nouveau-contrat.html`<br>`images-module-08/N8.8-contrat-de-location-depot-a-rendre.html`<br>`images-module-08/N8.8-nouveau-contrat-moyen-de-transport-refus.html`<br>`images-module-08/E8.11-telecharger-location.html` | — |

**Proposition** : Marque entièrement levable.

Remarques : Le champ « Écrans » du lot dit encore « Aucun n'est encore dans la maquette » : à corriger.

## L36 · Accueil, ventes, achats et trésorerie de la société

- Ligne du plan : 1828 (champ « Types d'activité (TA) »)
- Marque : « Attend l'écran de la maquette : 086 et 087 en résumé des établissements, et ces trois comptes avec leurs établissements (TA, partie 7.1) ».

| élément | verdict | preuve (fichiers) | ce qui manque |
|---|---|---|---|
| 086 « Ventes » en résumé de tous les établissements de la portée | **dessiné** | Liste des documents de vente de tous les établissements de la portée, colonne « Établissement », chaque ligne menant au document dans son établissement ; variante d'une portée limitée ; « Recettes » garde les recettes arrivées par la banque sans document PILIQI.<br>`images-module-10/N10.6-ventes-documents.html`<br>`images-module-10/N10.6-ventes-portee-limitee.html`<br>`images-module-10/N10.6-ventes-aucun-document.html`<br>`images-module-06/E6.12-ventes-de-la-societe-par-etablissement.html`<br>`images-module-10/N10.6-recettes-documents-et-banque.html`<br>`images-module-10/N10.6-recettes-sans-banque.html` | — |
| 087 « Achats et dépenses » en résumé de tous les établissements | **dessiné** | Factures d'achat de tous les établissements avec leur établissement ; chaque ligne mène à l'achat dans son établissement ; colonne « Origine » (facture reçue ou saisie).<br>`images-module-05/E5.13-achats-et-depenses-factures-d-achat.html`<br>`images-module-09/E9.7-achats-et-depenses-origine.html` | — |
| Comptes `jmorel`, `srenaud` et `drak`, chacun avec son établissement et ses activités | **en partie** | Les données de la démonstration (m01.js l. 93 à 95 : ATM « Atelier Morel · Grands Champs », HTL « Hôtel des Tilleuls », DRK « Cabinet médical du Dr A. K. ») donnent à chacun son établissement ; les images montrent J. Morel (Atelier Morel · Grands Champs) et S. Renaud (Hôtel des Tilleuls) dans l'espace de leur société (« Mon cabinet », associés et dividendes, abonnement), et le cabinet du Dr A. K. n'apparaît que dans L1-lien-avertissement.<br>`maquette/demo/fictif/m01.js`<br>`images-module-15/E15.2-089-a-faire.html`<br>`images-module-18/E18.4-associes-et-dividendes-distribution-et-2777.html`<br>`images-module-24/N24.1-abonnement-resiliee.html`<br>`images-module-2/L1-lien-avertissement.html` | Aucune image ne montre `jmorel`, `srenaud` ni `drak` dans le panneau de son propre établissement avec ses activités cochées (chantiers ; hébergement et restauration ; soins) ; 086 et 087 ne sont dessinés que pour S. Haddad (Mobile Express). |

**Proposition** : Marque réduite : « Attend l'écran de la maquette : les comptes `jmorel`, `srenaud` et `drak`, chacun dans le panneau de son établissement, avec ses activités (TA, partie 7.1) ».

## L37 · Écritures de la société et export comptable

- Ligne du plan : 1863 (champ « Marques (sous-puce) »)
- Marque : « Attend l'écran de la maquette : export comptable de la société dans 108 ».

| élément | verdict | preuve (fichiers) | ce qui manque |
|---|---|---|---|
| Export comptable de la société dans 108 « Télécharger les documents » | **dessiné** | Page 108 de la société avec la carte « Comptabilité » : « Fichier des écritures » et « Description de la comptabilité (PDF) », et les écritures de gestion au format du FEC pour un exercice tenu hors de PILIQI ; la page FEC (N11.12) que la carte cite.<br>`images-module-11/E11.4-telecharger-les-documents-de-la-societe.html`<br>`images-module-11/N11.12-fec-exercice-clos.html`<br>`images-module-11/N11.12-fec-tenue-hors-de-piliqi.html` | — |

**Proposition** : Marque entièrement levable.

## L38 · Connexion SUPER PDP et annuaire

- Ligne du plan : 1892 (champ « Marques »)
- Marque : « Attend l'écran de la maquette : connexion à la plateforme agréée et adresses de réception ».

| élément | verdict | preuve (fichiers) | ce qui manque |
|---|---|---|---|
| Connexion à la plateforme agréée | **dessiné** | Page de la plateforme : connexion par le propriétaire seul, mot de passe redemandé, états connectée, non connectée, en attente, ne répond pas, société non validée ; déconnexion ; case « Suivre la plateforme agréée » des comptes (E9.10).<br>`images-module-09/N9.1-connecter.html`<br>`images-module-09/N9.1-connecter-mot-de-passe-incorrect.html`<br>`images-module-09/N9.1-plateforme-connectee.html`<br>`images-module-09/N9.1-plateforme-non-connectee.html`<br>`images-module-09/N9.1-plateforme-en-attente-de-l-accord.html`<br>`images-module-09/N9.1-plateforme-ne-repond-pas.html`<br>`images-module-09/N9.1-plateforme-societe-non-validee.html`<br>`images-module-09/N9.2-deconnecter-la-plateforme.html`<br>`images-module-09/E9.10-comptes-autorisations-facture-electronique.html` | — |
| Adresses de réception | **dessiné** | Adresse de réception de chaque établissement dans 105, code de routage, adresse retirée à la cession.<br>`images-module-09/E9.12-etablissements-adresse-de-reception.html`<br>`images-module-09/E9.12-etablissements-ceder-adresse-retiree.html`<br>`images-module-09/N9.1-ajouter-un-code-de-routage.html`<br>`images-module-09/N9.1-plateforme-adresse-retiree.html` | — |

**Proposition** : Marque entièrement levable.

Remarques : La marque « À revoir après une étude : S90 » du même lot n'est pas concernée.

## L40 · Factures électroniques reçues

- Ligne du plan : 1938 (champ « Marques »)
- Marque : « Attend l'écran de la maquette : liste « À attribuer » et factures reçues ».

| élément | verdict | preuve (fichiers) | ce qui manque |
|---|---|---|---|
| Liste « À attribuer » | **dessiné** | Liste des factures reçues sans établissement, fenêtre « Attribuer », état vide.<br>`images-module-09/N9.5-a-attribuer.html`<br>`images-module-09/N9.5-attribuer.html`<br>`images-module-09/N9.5-a-attribuer-vide.html` | — |
| Factures reçues | **dessiné** | Liste et fiche d'une facture reçue dans chacun de ses états ; fenêtres « Refuser » et « Contester » ; sans autorisation ; plateforme non connectée.<br>`images-module-09/N9.3-factures-recues.html`<br>`images-module-09/N9.3-factures-recues-a-traiter.html`<br>`images-module-09/N9.3-factures-recues-vide.html`<br>`images-module-09/N9.3-factures-recues-non-connectee.html`<br>`images-module-09/N9.4-facture-recue-a-traiter.html`<br>`images-module-09/N9.4-facture-recue-importee.html`<br>`images-module-09/N9.4-facture-recue-charge.html`<br>`images-module-09/N9.4-facture-recue-refusee.html`<br>`images-module-09/N9.4-facture-recue-en-litige.html`<br>`images-module-09/N9.4-refuser-la-facture.html`<br>`images-module-09/N9.4-contester-la-facture.html` | — |

**Proposition** : Marque entièrement levable.

Remarques : La marque « À revoir après une étude : S91 » du même lot n'est pas concernée.

## L45 · Guichet unique OSS

- Ligne du plan : 2095 (champ « Marques »)
- Marque : « Attend l'écran de la maquette : déclaration OSS et pays de destination ».

| élément | verdict | preuve (fichiers) | ce qui manque |
|---|---|---|---|
| Déclaration OSS (guichet unique) | **absent** | Cherché dans tout `en-cours/` (pages et galeries) : « OSS », « guichet unique », « déclaration OSS », « One-Stop ». Seules des mentions : images-module-07/N7.8-ventes-a-distance*.html (seuil de 10 000 € et refus au-delà), E12.6 et les pages de veille du cabinet. | Toute la page de la déclaration OSS (trimestre, ventes par État membre et par taux, dépôt noté). |
| Pays de destination (vente à distance dans l'Union) | **absent** | Cherché : « pays de destination », « État membre de destination », « TVA du pays » ; N7.8 ne fait que refuser la vente au-delà du seuil, sans choix du pays ni de son taux dans la vente. | Le choix du pays de destination et de son taux dans « Créer Facture » et la caisse, au-delà du seuil. |

**Proposition** : Marque inchangée.

Remarques : La règle renvoie l'OSS à un lot ultérieur ; les pages N7.8 dessinent seulement le seuil et le refus.

## L48 · Dossiers, invitations et liens

- Ligne du plan : 2193 (champ « Marques (sous-puce) »)
- Marque : « Attend l'écran de la maquette : page d'activation du client invité et fenêtre « Inviter sur PILIQI » (`en-cours/CLIENT-PAS-SUR-PILIQI.md`, partie « Où en est la maquette ») ».

| élément | verdict | preuve (fichiers) | ce qui manque |
|---|---|---|---|
| Fenêtre « Inviter sur PILIQI » | **dessiné** | Fenêtre ouverte depuis la fiche du dossier, au propriétaire seul : SIREN, adresse, choix des établissements du répertoire Sirene et de leurs activités, sans mot de passe, 7 jours, limite de 50 par jour (message à part), qui paie (R24.1).<br>`images-module-13/R13.3-inviter-sur-piliqi.html`<br>`images-module-13/R13.3-inviter-limite-du-jour.html`<br>`images-module-24/R24.1-inviter-sur-piliqi-qui-paie.html` | — |
| Page d'activation du client invité (lien `/invitation-cabinet/{jeton}`) | **absent** | Cherché dans tout `en-cours/` et dans `maquette/demo/` : « Activer mon compte », « Refuser l'invitation » (seulement dans les « À faire » du cabinet), « saisies par votre cabinet », « Ouvrir le lien comme le client », « vous invite sur PILIQI », « invitation-cabinet ». Seules pages voisines : images-module-2c/VS2-verification-invitation-cabinet.html (société validée par l'invitation, après activation) et images-module-24/N24.11-societe-invitee-par-son-cabinet.html (premières étapes). CLIENT-PAS-SUR-PILIQI.md (« Où en est la maquette », point 7) décrit la page comme encore à faire, dans un `app-hors.js` jamais écrit. | La page hors connexion du lien : le cabinet qui invite, l'entreprise et ses coordonnées saisies par le cabinet en lecture, les autorisations, l'adresse de connexion, « Votre mot de passe » et sa confirmation, « Activer mon compte » et « Refuser l'invitation » ; ses états lien expiré ou déjà utilisé. |

**Proposition** : Marque réduite : « Attend l'écran de la maquette : page d'activation du client invité (`en-cours/CLIENT-PAS-SUR-PILIQI.md`, partie « Où en est la maquette », point 7) ».

Remarques : etudes/partie-13.md l. 76 et M13.21 : le choix des établissements à l'invitation, marqué « en partie », est désormais dans R13.3-inviter-sur-piliqi.

## L50 · Expert-comptable déclaré

- Ligne du plan : 2263 (champ « Marques »)
- Marque : « Attend l'écran de la maquette : comptes de l'expert-comptable déclaré et sa page « Ventes et achats » (S139, `cabinets.md`, « Nouveau PILIQI ») ».

| élément | verdict | preuve (fichiers) | ce qui manque |
|---|---|---|---|
| Comptes de l'expert-comptable déclaré (déclaration dans 103, personnes, lien de 7 jours) | **dessiné** | 103 : « Déclarer votre expert-comptable » par le SIREN de son cabinet, chaque personne avec « Qualité non vérifiée par PILIQI. », l'état de son compte (lien envoyé, expiré, actif, suspendu, retiré) et ses gestes (ajouter, suspendre, réactiver, retirer, corriger l'adresse, nouveau lien) ; page du lien de 7 jours et de l'identifiant ; menu de référence de Jean P. ; sa page « Bonjour ».<br>`images-module-13/E13.2-cabinet-comptable-expert-comptable-declare.html`<br>`images-module-13/E13.2-declarer-un-autre-expert-comptable.html`<br>`images-module-13/E13.1-liaison-et-partage-expert-comptable-declare.html`<br>`images-module-2/M3-expert-comptable-lien.html`<br>`images-module-2/M3-expert-comptable-identifiant.html`<br>`images-module-1d/REF-5-menu-expert-comptable-declare.html`<br>`images-module-14/N14.3-bonjour-expert-comptable.html` | — |
| Page « Ventes et achats » de l'expert-comptable déclaré | **dessiné** | Les trois vues (« Mois par mois », « Journaux » avec « Exporter » et « Préparer le ZIP du mois », « Suivi des pièces » avec « Poser une question », « Marquer traitées »), la pièce ouverte, la case fermée ; les pages Charges et TVA de ses comptes.<br>`images-module-14/N14.1-ventes-et-achats-mois-par-mois.html`<br>`images-module-14/N14.1-ventes-et-achats-journaux.html`<br>`images-module-14/N14.1-ventes-et-achats-suivi-des-pieces.html`<br>`images-module-14/N14.1-ventes-et-achats-piece-ouverte.html`<br>`images-module-14/N14.1-ventes-et-achats-case-fermee.html`<br>`images-module-14/R14.1-export.html`<br>`images-module-14/E14.1-charges-expert-comptable.html`<br>`images-module-17/E17.1-tva-de-la-societe-ca3-notee-par-l-expert-comptable-declare.html` | — |

**Proposition** : Marque entièrement levable.

Remarques : La fenêtre d'export dessinée (R14.1-export) est celle du cabinet ; N14.1-journaux en montre le bouton pour l'expert-comptable déclaré.

## L53 · Dossiers et exercices (M01)

- Ligne du plan : 2409 (champ « Marques »)
- Marque : « Attend l'écran de la maquette : assistant de création (E-M01-03) ».

| élément | verdict | preuve (fichiers) | ce qui manque |
|---|---|---|---|
| Assistant de création du dossier (E-M01-03 : SIREN, modèle de dossier, exercices, équipe, mission) | **en partie** | La fenêtre « Nouveau dossier » (SIREN, dénomination, établissement de facturation, au propriétaire seul) ; l'équipe se règle ensuite sur la fiche (N13.2, R16.2) et la mission par la lettre de mission (N17.6).<br>`images-module-13/R13.3-nouveau-dossier.html`<br>`images-module-13/N13.2-equipe-du-dossier-deja-un-signataire.html`<br>`images-module-16/R16.2-fiche-chef-de-mission.html`<br>`images-module-17/N17.6-lettre-de-mission-modele-et-rubriques.html` | Aucun assistant en étapes ; ni « modèle de dossier » (aucune occurrence dans `en-cours/`), ni choix des exercices à la création. L'étude 13 a remplacé l'assistant par une fenêtre courte : à confirmer par l'éditeur, sinon les étapes restent à dessiner. |

**Proposition** : Marque réduite : « Attend l'écran de la maquette : modèle de dossier et exercices à la création du dossier (E-M01-03), après la fenêtre « Nouveau dossier » (R13.3) », ou marque levée si l'éditeur garde la fenêtre courte.

Remarques : La marque « À revoir après une étude : client pas sur PILIQI (en cours) » n'est pas concernée.

## L55 · Saisie (M04)

- Ligne du plan : 2430 (champ « Marques »)
- Marque : « Attend l'écran de la maquette : modèles et abonnements, import (E-M04-03, E-M04-04) ».

| élément | verdict | preuve (fichiers) | ce qui manque |
|---|---|---|---|
| Modèles et abonnements d'écritures (E-M04-03) | **absent** | Cherché dans `en-cours/` : « modèle d'écriture », « écritures d'abonnement », « récurrente », « périodique », « échéancier » d'écritures ; rien dans images-module-16 (saisie N16.2, écritures R16.5). images-module-16/LISEZMOI.md l. 62 : « N16.2 : modèles d'écritures, abonnements et import d'écritures : le cahier 5 dit « Attend l'écran de la maquette », non demandé ici. » | La liste des modèles et abonnements, leur échéancier et les écritures générées. |
| Import d'écritures (E-M04-04) | **absent** | Cherché : « Importer des écritures », « correspondance des colonnes », « rapport d'anomalies ». N16.4-importer-un-releve importe un relevé bancaire et N11.14 un FEC d'ouverture de la société, pas des écritures du dossier. | Le choix du fichier, la correspondance des colonnes et le rapport d'anomalies. |

**Proposition** : Marque inchangée.

## L58 · Lettrage, tiers et balance âgée (M06)

- Ligne du plan : 2464 (champ « Marques »)
- Marque : « Attend l'écran de la maquette : balance âgée et lettrage automatique (E-M06-02, E-M06-03) ».

| élément | verdict | preuve (fichiers) | ce qui manque |
|---|---|---|---|
| Balance âgée clients et fournisseurs (E-M06-03) | **dessiné** | Tranches 0 à 30, 31 à 60, 61 à 90 et plus de 90 jours avec totaux, pour les clients (411) et les fournisseurs (sous-onglet « Fournisseurs ») ; « Demander à la société de relancer » ; édition « Balance âgée · Clients et fournisseurs » en PDF et tableur.<br>`images-module-16/N16.3-balance-agee-et-relance.html`<br>`images-module-16/R16.6-comptes-clients.html`<br>`images-module-16/R16.6-comptes-fournisseurs.html`<br>`images-module-16/N16.5-editions-du-dossier.html` | — |
| Lettrage automatique (E-M06-02 : propositions par lot, à accepter ou refuser) | **en partie** | Lettrage de lui-même, au nom de PILIQI, des paiements reliés à leur facture ; bloc « Propositions de PILIQI » (même montant, même référence) avec « Lettrer » ligne par ligne et « Proposer » ; délettrage et historique.<br>`images-module-16/N16.3-lettrage-total.html`<br>`images-module-16/N16.3-lettrage-partiel.html`<br>`images-module-11/N11.6-lettrage.html` | Ni acceptation des propositions par lot ni « Refuser » ; la règle (comptabilite-cloture-banque-et-tresorerie.md l. 44 : « tout autre lettrage est proposé, jamais créé seul ») ne les exige pas : si l'éditeur s'en tient à la règle, la marque se lève. |

**Proposition** : Marque réduite : « Attend l'écran de la maquette : acceptation par lot et refus des propositions de lettrage (E-M06-02) », ou marque levée si la règle suffit.

## L61 · Immobilisations (M09)

- Ligne du plan : 2496 (champ « Marques »)
- Marque : « Attend l'écran de la maquette : E-M09-01 à E-M09-03 ».

| élément | verdict | preuve (fichiers) | ce qui manque |
|---|---|---|---|
| E-M09-01 Fichier des immobilisations (valeur, mode, dotation, VNC) | **en partie** | Liste des immobilisations de la société (compte, mise en service, valeur HT, mode et durée, cumul, valeur nette, totaux), que le cabinet lié ouvre en « Tenue dans PILIQI » (N13.4-comptabilite-tenue-dans-piliqi les met dans son menu).<br>`images-module-11/N11.8-immobilisations.html`<br>`images-module-11/N11.8-immobilisations-administrateur.html`<br>`images-module-11/N11.17-registre-des-immobilisations-et-des-amortissements.html` | Aucun fichier des immobilisations dans le dossier du cabinet, pour un client non lié ou un exercice « Tenue par mon cabinet » (etudes/partie-17.md l. 49 : « aucun écran propre (N11.8 pour la société) »). |
| E-M09-02 Fiche d'une immobilisation (acquisition, plan, sortie) | **en partie** | Fiche avec plan d'amortissement année par année, ajout, « Sortir ou céder », pour la société.<br>`images-module-11/N11.8-immobilisation-fiche.html`<br>`images-module-11/N11.8-immobilisation-imprimante.html`<br>`images-module-11/N11.8-ajouter-une-immobilisation.html`<br>`images-module-11/N11.8-sortir-ou-ceder.html` | La même fiche dans le dossier du cabinet (client non lié, « Tenue par mon cabinet »). |
| E-M09-03 Génération des dotations, avec l'aperçu de l'écriture | **en partie** | Ligne « Dotations aux amortissements de 2027 · Comptes 681 · Tableau des immobilisations » à valider dans les travaux d'inventaire de la société.<br>`images-module-11/N11.9-travaux-d-inventaire.html`<br>`images-module-11/N11.9-tout-valide.html` | L'aperçu de l'écriture de dotation avant son passage, et la génération dans le dossier du cabinet. |

**Proposition** : Marque réduite : « Attend l'écran de la maquette : immobilisations du dossier du cabinet (client non lié, « Tenue par mon cabinet ») et aperçu de l'écriture des dotations (E-M09-01 à E-M09-03) ; celles de la société sont N11.8 et N11.9 ».

Remarques : La marque « À revoir après une étude : anciennes maquettes n° 8 » n'est pas concernée.

## L62 · Travaux d'inventaire (M10)

- Ligne du plan : 2506 (champ « Marques »)
- Marque : « Attend l'écran de la maquette : travaux d'inventaire ».

| élément | verdict | preuve (fichiers) | ce qui manque |
|---|---|---|---|
| Travaux d'inventaire (charges et produits à rattacher, provisions, extournes) | **dessiné** | Dossier du cabinet : étape 3 de la clôture, travaux proposés (stock, charges constatées d'avance, factures non parvenues) validés par le chef de mission, extournes de l'exercice précédent. Société : liste des travaux (stock, factures non parvenues et à établir, charges et produits constatés d'avance, dotations, créances douteuses et provisions) avec « Valider » et « Ajouter un travail ».<br>`images-module-17/N17.1-cloture-etape-3-inventaire-et-extournes.html`<br>`images-module-11/N11.9-travaux-d-inventaire.html`<br>`images-module-11/N11.9-ajouter-un-travail.html`<br>`images-module-11/N11.9-valider-une-charge-constatee-d-avance.html`<br>`images-module-11/N11.9-valider-le-stock.html`<br>`images-module-11/N11.9-tout-valide.html`<br>`images-module-11/N11.9-lecture-seule.html` | — |

**Proposition** : Marque entièrement levable.

Remarques : Le champ « Écrans » du lot les place dans « Écritures » et « Contrôles » ; la maquette les met dans l'étape 3 de la clôture : champ à aligner. Aucune créance douteuse n'est dessinée avec un montant (seulement « sans objet » dans N11.9), alors que la recette R17 en prend une.

## L63 · Révision et supervision (M11)

- Ligne du plan : 2516 (champ « Marques »)
- Marque : « Attend l'écran de la maquette : revue analytique et supervision (E-M11-03, E-M11-04) ».

| élément | verdict | preuve (fichiers) | ce qui manque |
|---|---|---|---|
| Revue analytique (E-M11-03 : variations et ratios au-delà des seuils, commentaires) | **en partie** | Bloc « Revue analytique » : variations sur l'exercice précédent au-delà du seuil du cabinet (15 %), explication et état (« Justifiée », « Sous le seuil », « À justifier ») ; variation de chaque cycle dans sa feuille maîtresse.<br>`images-module-17/R17.2-revision-cycles-et-visas.html` | Aucun ratio ; seules les variations sont dessinées. |
| Supervision (E-M11-04 : visas par niveau, notes au superviseur, points d'attention) | **en partie** | Visas de niveau 1, 2 et 3 par cycle avec « Viser » selon le rôle ; « Points en suspens » avec leur question au client ; bloc « Supervision du chef de mission » (« Cycles relus : 6 sur 8 ; 2 restent à viser »).<br>`images-module-17/R17.2-revision-cycles-et-visas.html`<br>`images-module-17/N17.1-cloture-etape-4-revision-visee.html`<br>`images-module-17/R17.2-controles.html` | Aucune note au superviseur. |

**Proposition** : Marque réduite : « Attend l'écran de la maquette : ratios de la revue analytique et notes au superviseur (E-M11-03, E-M11-04) », ou marque levée si l'éditeur s'en tient à ce que R17.2 montre (aucune règle de `.claude/rules/` n'exige ratios ni notes).

## L64 · Clôture de l'exercice (M12)

- Ligne du plan : 2527 (champ « Marques »)
- Marque : « Attend l'écran de la maquette : assistant de clôture (E-M12-01) ».

| élément | verdict | preuve (fichiers) | ce qui manque |
|---|---|---|---|
| Assistant de clôture (E-M12-01 : étapes numérotées avec statut, étape irréversible signalée, aperçu de l'écriture de clôture et de l'affectation) | **en partie** | Six étapes numérotées avec leur état (Fait, En cours) ; dernière étape au signataire seul, avec la double authentification redemandée et l'avertissement « Après la clôture, rien ne change plus dans cet exercice » ; résultat de l'exercice et à-nouveaux « calculés à la clôture » ; l'écriture d'affectation est « proposée, jamais seule » dans la fenêtre de distribution de « Juridique » (R18.3).<br>`images-module-17/N17.1-cloture-etape-1-controles-bloquants.html`<br>`images-module-17/N17.1-cloture-etape-2-rapprochements-et-lettrages.html`<br>`images-module-17/N17.1-cloture-etape-3-inventaire-et-extournes.html`<br>`images-module-17/N17.1-cloture-etape-4-revision-visee.html`<br>`images-module-17/N17.1-cloture-etape-5-comptes-arretes.html`<br>`images-module-17/N17.1-cloture-etape-6-cloture-definitive.html`<br>`images-module-17/N17.1-cloture-exercice-clos.html`<br>`images-module-17/N17.1-cloture-sans-signataire.html`<br>`images-module-17/N17.1-cloture-role-refuse.html`<br>`images-module-11/N11.10-cloture-etapes.html`<br>`images-module-11/N11.10-cloturer-l-exercice.html`<br>`images-module-18/R18.3-juridique-fenetre-distribution.html` | L'aperçu des lignes de l'écriture de clôture (résultat, à-nouveaux) avant de clôturer, et l'aperçu de l'écriture d'affectation du résultat (recette R05 : 120, 457, 110). |

**Proposition** : Marque réduite : « Attend l'écran de la maquette : aperçu des écritures de clôture, des à-nouveaux et de l'affectation du résultat (E-M12-01) ».

Remarques : La marque « À revoir après une étude : anciennes maquettes n° 8 » n'est pas concernée.

## L66 · Liasse fiscale, impôt sur les sociétés et dépôt noté (M14)

- Ligne du plan : 2549 (champ « Marques »)
- Marque : « Attend l'écran de la maquette : liasse fiscale (E-M14-01) ».

| élément | verdict | preuve (fichiers) | ce qui manque |
|---|---|---|---|
| Liasse fiscale (E-M14-01 : formulaires avec statut, comptes d'origine poste par poste, contrôles, dépôt noté avec son accusé) | **en partie** | Dossier : chaque imprimé (2065, 2033-A à D) avec ses comptes et son état (Prête, À saisir), relevés d'acompte et de solde, « Noter le dépôt » (date, accusé, double authentification), « Déposée le … » avec l'accusé. Société : une ligne par case avec ses comptes et son montant (N11.11).<br>`images-module-17/N17.2-liasse-preparee.html`<br>`images-module-17/N17.2-noter-le-depot-de-la-liasse.html`<br>`images-module-17/N17.2-liasse-deposee-et-notee.html`<br>`images-module-11/N11.11-liasse-preparee.html`<br>`images-module-17/E17.1-declarations-liasse-deposee-et-comptes-au-greffe.html` | Les contrôles de la liasse ; dans le dossier, les comptes d'origine case par case (seulement par imprimé). |

**Proposition** : Marque réduite : « Attend l'écran de la maquette : contrôles de la liasse et comptes d'origine case par case dans le dossier (E-M14-01) ».

## L67 · Plaquette et attestation (M15)

- Ligne du plan : 2560 (champ « Marques »)
- Marque : « Attend l'écran de la maquette : E-M15-01 et E-M15-02 ».

| élément | verdict | preuve (fichiers) | ce qui manque |
|---|---|---|---|
| E-M15-01 Composition de la plaquette (pages incluses, ordre, modèle du cabinet, commentaires) | **en partie** | Ligne « Plaquette · Modèle du cabinet · Composée » avec son empreinte, bouton « Composer », « Signer l'attestation ».<br>`images-module-17/N17.3-livrables-composer-et-attestation.html` | La fenêtre « Composer » : pages incluses, ordre, commentaires. |
| E-M15-02 Aperçu paginé et remise au client | **en partie** | Fenêtre « Remettre au client », livrable par livrable avec son empreinte ; livrables remis, ouverts par la société et remplacés.<br>`images-module-17/N17.3-remettre-au-client.html`<br>`images-module-17/N17.3-livrables-remis-et-remplaces.html`<br>`images-module-17/N17.3-attestation-refusee.html`<br>`images-module-17/N17.3-livrables-client-non-lie.html` | L'aperçu paginé (vignettes des pages) de la plaquette. |

**Proposition** : Marque réduite : « Attend l'écran de la maquette : fenêtre « Composer » de la plaquette et son aperçu paginé (E-M15-01, E-M15-02) ».

Remarques : La marque « Attend le choix de l'éditeur : signature électronique eIDAS (S116) » n'est pas concernée.

## L68 · Approbation et dépôt au greffe (M16)

- Ligne du plan : 2569 (champ « Marques »)
- Marque : « Attend l'écran de la maquette : approbation et dépôt ».

| élément | verdict | preuve (fichiers) | ce qui manque |
|---|---|---|---|
| Approbation des comptes | **dessiné** | « Juridique » du dossier : comptes à approuver, « Programmer l'approbation des comptes », décision des associés déposée en PDF avec sa date, sa forme et l'affectation, délai passé, associé unique ; page « Juridique » du portefeuille ; côté société, dépôt de la décision.<br>`images-module-18/R18.3-juridique-comptes-a-approuver.html`<br>`images-module-18/R18.3-juridique-fenetre-programmer.html`<br>`images-module-18/R18.3-juridique-comptes-approuves.html`<br>`images-module-18/R18.3-juridique-delai-passe.html`<br>`images-module-18/R18.3-juridique-associe-unique-dirigeant.html`<br>`images-module-18/R18.4-juridique-portefeuille-signataire.html`<br>`images-module-18/N18.3-cabinet-deposer-une-decision-et-noter-une-distribution.html`<br>`images-module-18/N18.3-societe-deposer-une-decision.html`<br>`images-module-18/E18.2-juridique-decision-deposee-et-formalites.html` | — |
| Dépôt des comptes au greffe, noté | **dessiné** | Fenêtre « Noter une formalité » (dépôt au greffe avec son récépissé) ; ligne « Dépôt des comptes au greffe · Déposés le … · récépissé » côté société ; nature « Comptes déposés au greffe » dans « Noter un dépôt » ; rappel du dépôt dans les comptes arrêtés.<br>`images-module-18/R18.3-juridique-fenetre-formalite.html`<br>`images-module-17/E17.1-declarations-liasse-deposee-et-comptes-au-greffe.html`<br>`images-module-17/N17.10-noter-un-depot-fenetre-proprietaire.html`<br>`images-module-11/N11.11-comptes-arretes.html` | — |

**Proposition** : Marque entièrement levable.

Remarques : La marque « Attend le choix de l'éditeur : signature eIDAS » n'est pas concernée. E18.2-juridique-decision-deposee-et-formalites dit encore « vous signez en ligne » ; E18.2-juridique-correction le corrige.

## L69 · Gestion interne du cabinet (M17)

- Ligne du plan : 2581 (champ « Marques »)
- Marque : « Attend l'écran de la maquette : temps et facturation (E-M17-03) ; établissement du cabinet (factures d'honoraires, clients, caisse) et « Honoraires à facturer » (TA, partie 7.1) ».

| élément | verdict | preuve (fichiers) | ce qui manque |
|---|---|---|---|
| Temps et facturation (E-M17-03 : saisie des temps, budget et réalisé, factures d'honoraires) | **dessiné** | « Mon temps » (dossier, mission, date, durée, note), temps du dossier par membre, par mission et par mois face au budget de la lettre, dépassement du budget ; factures d'honoraires lues par le client dans 097.<br>`images-module-17/N17.4-mon-temps-saisie-et-semaine.html`<br>`images-module-17/N17.4-mon-temps-duree-refusee.html`<br>`images-module-17/N17.4-temps-passe-du-dossier-par-membre.html`<br>`images-module-17/R17.4-mission-temps-au-dela-du-budget.html`<br>`images-module-17/R17.4-mission-chef-de-mission.html`<br>`images-module-17/F17.12-F17.13-097-mission-et-honoraires-factures.html` | — |
| Établissement du cabinet : ses factures d'honoraires, ses clients, sa caisse | **en partie** | Menu complet de Claire D. dans le panneau de « Cabinet Exemple · Lyon 2e » (Ventes, Caisse, Clients, Factures…) ; fiche d'un client lié de l'établissement du cabinet (« Reprendre l'identité du dossier ») ; facture d'honoraires préremplie dans l'établissement de facturation.<br>`images-module-1d/REF-13-menu-proprietaire-panneau-du-cabinet.html`<br>`images-module-1d/images-module-04-E4.3-fiche-client-reprendre-l-identite.html`<br>`images-module-17/N17.5-honoraires-emettre-une-facture.html`<br>`images-module-2c/PR6-postes-reconnus-etablissement-cabinet.html` | Aucune page de ce panneau avec ses données : liste des factures d'honoraires, liste des clients nés des lettres de mission, caisse de l'établissement du cabinet. |
| « Honoraires à facturer » dans l'espace du cabinet | **dessiné** | Lignes à émettre par dossier et par période, « Émettre », « Émettre les 5 factures prêtes », « Mettre de côté », filtre par établissement de facturation, lecture sans droit de vendre.<br>`images-module-17/N17.5-honoraires-a-facturer-liste.html`<br>`images-module-17/N17.5-honoraires-emettre-une-facture.html`<br>`images-module-17/N17.5-honoraires-mettre-de-cote.html`<br>`images-module-17/N17.5-honoraires-lecture-sans-droit-de-vendre.html` | — |

**Proposition** : Marque réduite : « Attend l'écran de la maquette : établissement du cabinet (liste de ses factures d'honoraires, de ses clients, sa caisse) (TA, partie 7.1) ».

Remarques : La marque « Attend le choix de l'éditeur : signature électronique eIDAS des lettres de mission (S116) » n'est pas concernée. Le panneau d'un établissement du cabinet a les mêmes écrans que tout établissement (REF-13) : l'éditeur peut juger la marque levée.

## L71 · Social et paie (M19)

- Ligne du plan : 2620 (champ « Marques »)
- Marque : « Attend l'écran de la maquette : 222, 095 et 084 corrigés selon l'étude de la partie 18 (dépôt des pièces, DSN notée, lecture par la portée) ».

| élément | verdict | preuve (fichiers) | ce qui manque |
|---|---|---|---|
| 222 « Paie et DSN » du dossier, corrigé | **dessiné** | 222 modernisé : dépôt des pièces du mois, DSN à déposer, « DSN déposée hors de PILIQI et notée … au titre du mandat », rejet, dépôt qui remplace, établissements employeurs, propriétaire sans rôle de paie.<br>`images-module-18/R18.2-paie-et-dsn-dsn-a-deposer.html`<br>`images-module-18/R18.2-paie-et-dsn-dsn-deposee.html`<br>`images-module-18/R18.2-paie-et-dsn-dsn-rejetee.html`<br>`images-module-18/R18.2-paie-et-dsn-depot-remplace.html`<br>`images-module-18/R18.2-paie-et-dsn-aucune-paie.html`<br>`images-module-18/R18.2-paie-et-dsn-etablissements-employeurs.html`<br>`images-module-18/R18.2-paie-et-dsn-proprietaire-sans-role.html`<br>`images-module-18/N18.1-cabinet-deposer-les-pieces-de-paie.html`<br>`images-module-18/N18.2-cabinet-noter-le-depot-de-la-dsn.html` | — |
| 095 « Paie » de la société, corrigé | **dessiné** | « Pièces de paie déposées le … par Sarah V. » au lieu de bulletins publiés ; DSN « à déposer », « déposée », « rejetée » ; historique ; variables du mois.<br>`images-module-18/E18.1-paie-correction.html`<br>`images-module-18/E18.1-paie-pieces-deposees-et-dsn-a-deposer.html`<br>`images-module-18/E18.1-paie-dsn-deposee-et-historique.html`<br>`images-module-18/E18.1-paie-variables-absences-entrees-sorties.html` | — |
| 084 « Rémunérations », corrigé (dépôt, DSN notée, lecture par la portée) | **dessiné** | Dépôt des pièces par la société, DSN notée, page fermée (« Cette page n'est pas ouverte à votre compte. ») à l'administrateur sans « Paie », bornée aux établissements employeurs de sa sélection ; lecture par l'expert-comptable déclaré.<br>`images-module-18/E18.3-remunerations-pieces-et-dsn.html`<br>`images-module-18/E18.3-remunerations-atelier-morel.html`<br>`images-module-18/E18.3-remunerations-correction.html`<br>`images-module-18/E18.3-remunerations-correction-acces.html`<br>`images-module-18/N18.1-societe-deposer-les-pieces-de-paie.html`<br>`images-module-18/N18.2-societe-noter-le-depot-de-la-dsn.html`<br>`images-module-18/N18.5-expert-comptable-remunerations.html` | — |

**Proposition** : Marque entièrement levable.

Remarques : Les pages E18.x « Correction proposée » s'appliquent « sauf si vous dites non » : l'accord de l'éditeur reste à constater. Les marques « Attend le choix de l'éditeur » (canal des DSN, import des logiciels de paie) et « À revoir » ne sont pas concernées.

## L73 · Conseil, prévisionnel et pilotage (M21)

- Ligne du plan : 2647 (champ « Marques »)
- Marque : « Attend l'écran de la maquette : prévisionnel, simulations, pilotage, dossiers (E-M21-01 à E-M21-04) ».

| élément | verdict | preuve (fichiers) | ce qui manque |
|---|---|---|---|
| E-M21-01 Prévisionnel | **absent** | Cherché dans `en-cours/` : « prévisionnel », « plan de trésorerie », « hypothèses ». Seules mentions : R18.1-conseil-et-is-* (« ni prévisionnel, ni simulation »), N10.3-fenetre-previsionnel (prorata de TVA, autre sujet). | Tout l'écran ; mais la règle l'exclut (voir remarques). |
| E-M21-02 Simulations | **absent** | Cherché : « simulation », « scénario », « rémunération du dirigeant » ; seule mention : l'annotation de R18.1 qui l'exclut. | Tout l'écran ; exclu par la règle. |
| E-M21-03 Pilotage (indicateurs comparés au budget et à N-1) | **absent** | Cherché : « indicateurs mensuels », « pilotage », « budget » (hors budget de la lettre de mission) ; rien. | Tout l'écran ; exclu par la règle. |
| E-M21-04 Dossiers (financement, évaluation, transmission, prévention) | **absent** | Cherché : « dossier de financement », « évaluation », « transmission », « prévention des difficultés » ; rien. | Tout l'écran ; exclu par la règle. |

**Proposition** : Marque sans objet : à retirer plutôt qu'à attendre. `missions-du-cabinet.md` l. 48 (Q18.6, option a) : « Conseil et IS » ne tient que l'estimation de l'impôt sur les sociétés et les notes de conseil, remises en PDF, dessinées en R18.1 ; ni prévisionnel ni simulation. Proposé : « Écrans : « Conseil et IS » (R18.1) ; prévisionnel, simulations, pilotage et dossiers hors du premier PILIQI (`missions-du-cabinet.md`, Q18.6 a) ».

Remarques : R18.1 dessine ce que la règle garde : images-module-18/R18.1-conseil-et-is-estimation-preparee.html, -estimation-remise.html, -dispense-du-4e-acompte.html, -taux-normal-conditions-non-cochees.html, -dossier-non-lie.html. Le lot L73 est alors à réécrire.

## L74 · Fiscalité personnelle du dirigeant (M22)

- Ligne du plan : 2659 (champ « Marques »)
- Marque : « Attend l'écran de la maquette : foyer fiscal (E-M22-01 à E-M22-03) ».

| élément | verdict | preuve (fichiers) | ce qui manque |
|---|---|---|---|
| E-M22-01 Foyer fiscal (membres, situation, équipe) | **dessiné** | Fiche du dossier du foyer fiscal de J. Masson : membres du foyer, équipe du dossier ; « Page introuvable » hors de l'équipe.<br>`images-module-18/N18.7-foyer-fiscal-fiche.html`<br>`images-module-18/N18.7-foyer-fiscal-hors-equipe.html` | — |
| E-M22-02 Pièces du foyer | **dessiné** | Pièces déposées (bulletins, IFU, relevés de dividendes), fenêtre « Déposer une pièce » ; rien n'est repris de la société.<br>`images-module-18/N18.7-foyer-fiscal-pieces.html`<br>`images-module-18/N18.7-foyer-fiscal-deposer-une-piece.html` | — |
| E-M22-03 Échéances et notes | **dessiné** | Échéances datées par le calendrier fiscal (déclaration de revenus, impôt sur la fortune immobilière) et notes.<br>`images-module-18/N18.7-foyer-fiscal-echeances-et-notes.html` | — |

**Proposition** : Marque entièrement levable.

Remarques : Q18.4-foyer-fiscal-dans-la-societe-option-a.html dessine une option encore ouverte (ce que le dirigeant lit dans l'espace de la société) : elle relève de la marque « À revoir après une étude » du lot, non de celle-ci.

## L75 · Missions particulières (M23)

- Ligne du plan : 2670 (champ « Marques »)
- Marque : « Attend l'écran de la maquette : missions, attestation, contrôle fiscal (E-M23-01 à E-M23-03) ».

| élément | verdict | preuve (fichiers) | ce qui manque |
|---|---|---|---|
| E-M23-01 Missions du dossier (type, période, statut, rapport émis) | **absent** | Cherché dans `en-cours/` : « missions particulières », « mission d'assurance », « rapport émis ». L'onglet « Mission » (R17.4-mission-*) ne montre que la lettre de mission et le temps par mission (présentation, paie, juridique). | La liste des missions particulières du dossier, avec type, période, statut et rapport. |
| E-M23-02 Attestation particulière | **absent** | Cherché : « attestation particulière », « attestation » hors attestation de présentation. N17.3 ne dessine que l'attestation de présentation des comptes annuels. | L'attestation particulière, que `missions-du-cabinet.md` l. 48 fait remettre « comme un livrable » (mécanisme de N17.3). |
| E-M23-03 Contrôle fiscal (chronologie, pièces) | **absent** | Cherché : « contrôle fiscal », « avis de vérification », « proposition de rectification » ; rien. | Tout l'écran. |

**Proposition** : Marque inchangée (sa portée est à réduire selon `missions-du-cabinet.md` l. 48 : l'attestation particulière se remet comme un livrable ; la règle ne dit rien des missions d'assurance ni du contrôle fiscal).

Remarques : La marque « Attend le choix de l'éditeur : signature électronique eIDAS (S116) » n'est pas concernée.

## L77 · Déclarations complémentaires (M25)

- Ligne du plan : 2697 (champ « Marques »)
- Marque : « Attend l'écran de la maquette : déclarations complémentaires du dossier (directive 28 de `cahier/1` § 4.5) ».

| élément | verdict | preuve (fichiers) | ce qui manque |
|---|---|---|---|
| Déclarations complémentaires du dossier (liste des déclarations possibles, chacune à faire, faite et notée, ou « sans objet » avec sa raison) | **en partie** | États d'une échéance (à faire, faite, « sans objet » avec son motif, passée sans dépôt) ; 2777 notée et rappel de l'IFU au 15 février ; état récapitulatif des ventes dans l'Union « sans objet » ; 083 « Impôts et taxes ».<br>`images-module-17/R17.5-echeancier-etats-et-natures.html`<br>`images-module-17/E17.1-declarations-autres-echeances.html`<br>`images-module-18/R18.3-juridique-distribution.html`<br>`images-module-18/N18.3-cabinet-noter-le-paiement-et-la-2777.html`<br>`images-module-18/E18.4-associes-et-dividendes-distribution-et-2777.html`<br>`images-module-17/R17.1-tva-trimestrielle-marge-et-ventes-dans-l-union.html`<br>`images-module-17/F17.20-083-impots-et-taxes.html` | Dans le dossier du cabinet, la liste des déclarations complémentaires détectées (IFU, 2777, taxes sur les véhicules, EMEBI, taxe sur les salaires) avec, pour chacune, « Noter faite » avec sa pièce ou « Sans objet » avec sa raison (recette R37) ; aucune page ne nomme les taxes sur les véhicules ni la taxe sur les salaires. |

**Proposition** : Marque réduite : « Attend l'écran de la maquette : liste des déclarations complémentaires du dossier, chacune notée faite ou « sans objet » avec sa raison (directive 28 de `cahier/1` § 4.5) ; 2777, IFU et états de l'échéancier sont dessinés ».

Remarques : La marque « À revoir après une étude : anciennes maquettes n° 9 » n'est pas concernée.

## L78 · Stock avancé (étape 7)

- Ligne du plan : 2729 (champ « Marques »)
- Marque : « Attend l'écran de la maquette : comptage, casse, transfert, don, catégories, unités, étiquettes, import, cession ».

| élément | verdict | preuve (fichiers) | ce qui manque |
|---|---|---|---|
| Comptage | **dessiné** | Liste « Comptages et casses », fiche de comptage (brouillon, code-barres inconnu, quantité négative, validée), validation (partielle, sans écart, démarque inconnue, simultanée), feuille de comptage imprimable.<br>`images-module-19/N19.1-comptages-et-casses.html`<br>`images-module-19/N19.2-fiche-comptage-brouillon.html`<br>`images-module-19/N19.2-fiche-comptage-validee.html`<br>`images-module-19/N19.3-valider-comptage-partiel.html`<br>`images-module-19/N19.3-valider-comptage-demarque-inconnue.html`<br>`images-module-19/N19.5-feuille-de-comptage.html` | — |
| Casse | **dessiné** | Fenêtre de casse par motif (destruction avec ou sans pièce, invendu neuf, perte, vol avec ou sans plainte, objet d'occasion) et ses refus.<br>`images-module-19/N19.4-casse-destruction-avec-piece.html`<br>`images-module-19/N19.4-casse-perte.html`<br>`images-module-19/N19.4-casse-vol-avec-plainte.html`<br>`images-module-19/N19.4-casse-motif-vide.html`<br>`images-module-19/N19.4-casse-quantite-trop-grande.html` | — |
| Transfert | **dessiné** | Sortie par transfert, entrée dans l'établissement qui reçoit, produit inconnu, territoire non coché.<br>`images-module-19/N19.4-transfert-sortie.html`<br>`images-module-19/N19.9-entree-transfert.html`<br>`images-module-19/N19.9-entree-transfert-validee.html`<br>`images-module-19/N19.9-entree-transfert-produit-inconnu.html`<br>`images-module-19/N19.9-entree-transfert-territoire-non-coche.html` | — |
| Don | **dessiné** | Don avec bénéficiaire, attestation attendue, rappel dans l'« À faire ».<br>`images-module-19/N19.4-casse-don.html`<br>`images-module-19/N19.4-don-valide-attestation-attendue.html`<br>`images-module-19/E19.5-a-faire-comptable-don.html` | — |
| Catégories et unités | **dessiné** | Page « Catégories et unités », nom en double refusé, unité utilisée non retirable.<br>`images-module-19/N19.6-categories-et-unites.html`<br>`images-module-19/N19.6-categorie-nom-en-double.html`<br>`images-module-19/N19.6-unite-utilisee.html` | — |
| Étiquettes | **dessiné** | Étiquettes de prix et planche de 40.<br>`images-module-19/N19.8-etiquettes-de-prix.html`<br>`images-module-19/N19.8-etiquettes-de-prix-planche-40.html` | — |
| Import | **dessiné** | Import d'inventaire (fichier, aperçu, en cours, résultat partiel, déjà importé, déjà vendu, modèle refusé, repris) ; import des clients et des articles fabriqués.<br>`images-module-19/N19.7-import-inventaire-fichier.html`<br>`images-module-19/N19.7-import-inventaire-apercu.html`<br>`images-module-19/N19.7-import-inventaire-resultat-partiel.html`<br>`images-module-19/N19.7-import-inventaire-deja-importe.html`<br>`images-module-19/E19.11-clients-fichier.html`<br>`images-module-19/E19.11-articles-fabriques-apercu.html` | — |
| Cession | **dessiné** | Fenêtre « Céder l'établissement », dernier établissement, bandeau et carte de la cession, « Documents de la cession ».<br>`images-module-19/E19.9-ceder-etablissement.html`<br>`images-module-19/E19.9-ceder-dernier-etablissement.html`<br>`images-module-19/E19.10-carte-cession-en-cours.html`<br>`images-module-19/E19.10-carte-cedee.html`<br>`images-module-19/N19.10-documents-de-la-cession.html`<br>`images-module-19/C19.12-documents-de-la-cession-deux-documents.html` | — |

**Proposition** : Marque entièrement levable.

Remarques : images-module-19/LISEZMOI.md, « Non dessiné » : quelques états secondaires (refus d'import « pas un texte » et « antivirus », bloc « Stock négatif » de la validation, cession « sans stock ») ; C19.12 reste une question ouverte (deux documents de la cession).

## L79 · Pièces jointes, contacts et coordonnées bancaires (étape 8)

- Ligne du plan : 2761 (champ « Marques »)
- Marque : « Attend l'écran de la maquette : fenêtre « Joindre des fichiers », bloc de la pièce, compte bancaire, « Comptes bancaires à vérifier », documents d'une fiche, e-mail au propriétaire (N20.1 à N20.6) ».

| élément | verdict | preuve (fichiers) | ce qui manque |
|---|---|---|---|
| Fenêtre « Joindre des fichiers » (N20.1) | **dessiné** | 11 états de la fenêtre (vide, en contrôle, acceptés, refusés, trop lourd, dix fichiers, même fichier, connexion perdue, page ajoutée à une pièce validée, document de fiche, libellé).<br>`images-module-20/N20.1-joindre-des-fichiers-vide.html`<br>`images-module-20/N20.1-joindre-des-fichiers-acceptes.html`<br>`images-module-20/N20.1-joindre-des-fichiers-refuses.html`<br>`images-module-20/N20.1-joindre-des-fichiers-fichier-trop-lourd.html`<br>`images-module-20/N20.1-joindre-des-fichiers-dix-fichiers-atteints.html` | — |
| Bloc de la pièce (N20.2) | **dessiné** | Pièce manquante, bloquée avec la question du comptable, lecture seule, pièce introuvable.<br>`images-module-20/N20.2-fiche-achat-piece-manquante-et-documents-joints.html`<br>`images-module-20/N20.2-fiche-achat-piece-bloquee-et-question-du-comptable.html`<br>`images-module-20/N20.2-fiche-achat-lecture-seule-societe-suspendue.html`<br>`images-module-20/N20.2-piece-introuvable.html` | — |
| Compte bancaire d'un fournisseur (N20.3) | **dessiné** | 18 états : enregistrer, IBAN invalide, pays sans IBAN, compte d'un autre fournisseur, confirmer, refuser avec motif, comparer un IBAN, sans autorisation, fiche archivée.<br>`images-module-20/N20.3-enregistrer-un-compte.html`<br>`images-module-20/N20.3-confirmer-le-compte.html`<br>`images-module-20/N20.3-refuser-le-compte-motif-obligatoire.html`<br>`images-module-20/N20.3-comparer-un-iban-c-est-le-compte.html`<br>`images-module-20/N20.3-compte-bancaire-iban-affiche.html` | — |
| « Comptes bancaires à vérifier » (N20.4) | **dessiné** | Carte pour le propriétaire et pour l'administrateur, état vide.<br>`images-module-20/N20.4-carte-comptes-bancaires-a-verifier-proprietaire.html`<br>`images-module-20/N20.4-carte-comptes-bancaires-a-verifier-administrateur.html`<br>`images-module-20/N20.4-aucun-compte-a-verifier.html` | — |
| Documents d'une fiche (N20.5) | **dessiné** | Documents joints à la fiche du fournisseur, document retiré.<br>`images-module-20/N20.5-documents-de-la-fiche-du-fournisseur.html`<br>`images-module-20/N20.5-documents-de-la-fiche-document-retire.html` | — |
| E-mail au propriétaire (N20.6) | **dessiné** | Les quatre e-mails du compte bancaire : enregistré, à confirmer, confirmé, refusé.<br>`images-module-20/N20.6-email-compte-bancaire-enregistre.html`<br>`images-module-20/N20.6-email-compte-bancaire-a-confirmer.html`<br>`images-module-20/N20.6-email-compte-bancaire-confirme.html`<br>`images-module-20/N20.6-email-compte-bancaire-refuse.html` | — |

**Proposition** : Marque entièrement levable.

Remarques : images-module-20/LISEZMOI.md l. 45 : téléchargement d'un RIB et journal côté comptable non dessinés, voulus (le comptable ne lit jamais un document de fiche).

## L80 · Données personnelles et conservation (étape 9)

- Ligne du plan : 2785 (champ « Marques »)
- Marque : « Attend l'écran de la maquette : N21.1 à N21.11, E21.1 à E21.6, R21.1 et R21.2 ».

| élément | verdict | preuve (fichiers) | ce qui manque |
|---|---|---|---|
| N21.1 « Données personnelles » de la société et du cabinet | **dessiné** | Page de l'espace de la société, onglets « Demandes » (filtres ouvertes, refusées, aucune), « Registre des traitements », « Contrat de sous-traitance », « Sous-traitants de PILIQI » (avec un nouveau sous-traitant annoncé) ; vue du responsable d'un établissement, société en lecture seule, compte sans accès ; page de l'espace du cabinet.<br>`images-module-21/N21.1-donnees-personnelles-demandes.html`<br>`images-module-21/N21.1-donnees-personnelles-demandes-ouvertes.html`<br>`images-module-21/N21.1-registre-des-traitements.html`<br>`images-module-21/N21.1-contrat-de-sous-traitance.html`<br>`images-module-21/N21.1-sous-traitants-de-piliqi.html`<br>`images-module-21/N21.1-donnees-personnelles-cabinet.html`<br>`images-module-21/N21.1-donnees-personnelles-compte-sans-acces.html` | — |
| N21.2 Fenêtre « Noter une demande » | **dessiné** | Fenêtre vide (date du jour proposée, échéance calculée), remplie, demande transmise par PILIQI, refus sans nature ou avec une date à venir, échéance au 29/02/2028.<br>`images-module-21/N21.2-noter-une-demande-vide.html`<br>`images-module-21/N21.2-noter-une-demande-remplie.html`<br>`images-module-21/N21.2-noter-une-demande-transmise-par-piliqi.html`<br>`images-module-21/N21.2-noter-une-demande-aucune-nature.html`<br>`images-module-21/N21.2-noter-une-demande-reception-a-venir.html` | — |
| N21.3 Fiche d'une demande et ses gestes | **dessiné** | Fiche reçue, faite, faite en partie, refusée, prolongée, échue, introuvable ; « Prolonger de deux mois » et son refus après l'échéance ; « Préparer l'export » et ses états (en préparation, prêt sept jours, expiré) ; « Prévenir mon cabinet » ; refus d'anonymiser pour facture due.<br>`images-module-21/N21.3-demande-ouverte.html`<br>`images-module-21/N21.3-demande-faite.html`<br>`images-module-21/N21.3-demande-refusee.html`<br>`images-module-21/N21.3-prolonger-de-deux-mois.html`<br>`images-module-21/N21.3-preparer-l-export.html`<br>`images-module-21/N21.3-export-pret.html`<br>`images-module-21/N21.3-prevenir-mon-cabinet.html` | — |
| N21.4 PDF « Réponse à votre demande » | **dessiné** | Aperçu du PDF de réponse : accès avec l'export joint ; demande faite en partie.<br>`images-module-21/N21.4-pdf-reponse-a-votre-demande-acces-avec-export.html`<br>`images-module-21/N21.4-pdf-reponse-a-votre-demande-faite-en-partie.html` | — |
| N21.5 PDF « Registre des traitements faits dans PILIQI » | **dessiné** | Aperçu du PDF du registre des traitements.<br>`images-module-21/N21.5-pdf-registre-des-traitements.html` | — |
| N21.6 Onglet « Conservation » et effacement d'un exercice | **dessiné** | Durées de conservation et exercice 2016 clos depuis dix ans ; fenêtre « Effacer l'exercice 2016 » (année à retaper, double authentification) et ses deux refus ; état sans exercice.<br>`images-module-21/N21.6-conservation.html`<br>`images-module-21/N21.6-conservation-aucun-exercice.html`<br>`images-module-21/N21.6-effacer-un-exercice.html`<br>`images-module-21/N21.6-effacer-un-exercice-annee-fausse.html`<br>`images-module-21/N21.6-effacer-un-exercice-code-faux.html` | — |
| N21.7 « Violations signalées » | **dessiné** | Liste des avis (date, nature, lu ou non), état vide, fiche d'un avis non lu (étapes datées, personnes touchées dans la société seulement) et lu (lecteur et instant).<br>`images-module-21/N21.7-violations-signalees-liste.html`<br>`images-module-21/N21.7-violations-signalees-aucune.html`<br>`images-module-21/N21.7-avis-de-violation-non-lu.html`<br>`images-module-21/N21.7-avis-de-violation-lu.html` | — |
| N21.8 « Après votre départ » | **dessiné** | Écran d'une société résiliée : export en préparation, export prêt et choix de départ, confirmation de « Effacer maintenant ».<br>`images-module-21/N21.8-apres-votre-depart-export-en-preparation.html`<br>`images-module-21/N21.8-apres-votre-depart-export-pret.html`<br>`images-module-21/N21.8-effacer-maintenant.html` | — |
| N21.9 PDF « Attestation de départ » | **dessiné** | Aperçu du PDF : par catégorie, ce qui est effacé, gardé, pourquoi et jusqu'à quand (choix « Effacer maintenant »).<br>`images-module-21/N21.9-pdf-attestation-de-depart.html` | — |
| N21.10 Pages publiques du contrat de sous-traitance et des sous-traitants | **dessiné** | Page publique du contrat ; liste publique des sous-traitants, sans et avec changement annoncé.<br>`images-module-21/N21.10-contrat-de-sous-traitance-page-publique.html`<br>`images-module-21/N21.10-sous-traitants-de-piliqi-page-publique.html`<br>`images-module-21/N21.10-sous-traitants-de-piliqi-page-publique-changement-annonce.html` | — |
| N21.11 Fenêtre « Pièces d'un salarié » | **dessiné** | États de la fenêtre côté société et côté cabinet : saisie, en préparation, ZIP prêt, expiré, salarié inconnu.<br>`images-module-21/N21.11-pieces-d-un-salarie-preparation-societe.html`<br>`images-module-21/N21.11-pieces-d-un-salarie-pret-societe.html`<br>`images-module-21/N21.11-pieces-d-un-salarie-expire-societe.html`<br>`images-module-21/N21.11-pieces-d-un-salarie-inconnu-cabinet.html`<br>`images-module-21/N21.11-pieces-d-un-salarie-saisie-cabinet.html` | — |
| E21.1 « À faire » des données personnelles (075) | **dessiné** | Quatre cartes de l'« À faire » du tableau de bord pour les demandes et la conservation.<br>`images-module-21/E21.1-075-tableau-de-bord-a-faire-donnees-personnelles.html` | — |
| E21.2 Colonne « Paie » de 101 « Comptes » | **dessiné** | Colonne « Paie » de la liste des comptes, et pour l'administrateur d'une sélection.<br>`images-module-21/E21.2-101-comptes-colonne-paie.html`<br>`images-module-21/E21.2-101-comptes-colonne-paie-administrateur-d-une-selection.html` | — |
| E21.3 084 « Rémunérations » : pièces d'un salarié | **dessiné** | Section et fenêtre « Pièces d'un salarié », page filtrée pour l'administrateur d'une sélection.<br>`images-module-21/E21.3-084-remunerations-pieces-d-un-salarie.html`<br>`images-module-21/E21.3-084-remunerations-pieces-d-un-salarie-fenetre.html`<br>`images-module-21/E21.3-084-remunerations-administrateur-d-une-selection.html` | — |
| E21.4 Fiche client et vente de soins | **dessiné** | Fiche client : « Noter une demande », « Limiter l'utilisation » et fiche limitée, demandes de la personne, anonymisation d'un entrepreneur individuel et son refus ; « Créer Facture » de soins sans fiche nominative.<br>`images-module-21/E21.4-fiche-client-noter-une-demande.html`<br>`images-module-21/E21.4-fiche-client-limiter-l-utilisation.html`<br>`images-module-21/E21.4-fiche-client-utilisation-limitee.html`<br>`images-module-21/E21.4-fiche-client-entrepreneur-individuel-anonymiser.html`<br>`images-module-21/E21.4-donnees-personnelles-du-client-anonymisation-refusee.html`<br>`images-module-21/E21.4-creer-facture-soins-sans-fiche-nominative.html` | — |
| E21.5 « Aide et contact » : exercer mes droits | **dessiné** | Carte « Exercer mes droits sur mes données » de la page « Aide et contact ».<br>`images-module-21/E21.5-n13-aide-et-contact-exercer-mes-droits.html` | — |
| E21.6 Politique de confidentialité : données personnelles | **dessiné** | Phrases PC21.1 à PC21.10 ajoutées à la Politique de confidentialité (N10).<br>`images-module-21/E21.6-n10-politique-de-confidentialite-donnees-personnelles.html` | — |
| R21.1 Menu du cabinet : « Données personnelles » | **dessiné** | Le menu de l'espace du cabinet reçoit l'entrée « Données personnelles ».<br>`images-module-21/R21.1-menu-du-cabinet-donnees-personnelles.html` | — |
| R21.2 222 « Paie et DSN » : pièces d'un salarié | **dessiné** | Carte « Pièces d'un salarié » du dossier pour le gestionnaire de paie, et la fenêtre avec son ZIP prêt.<br>`images-module-21/R21.2-222-paie-et-dsn-pieces-d-un-salarie.html`<br>`images-module-21/R21.2-222-paie-et-dsn-pieces-d-un-salarie-pret.html` | — |

**Proposition** : Marque entièrement levable.

Remarques : images-module-21/LISEZMOI.md, « Ce qui n'est pas dessiné » : la ligne de la vigilance de cinq ans dans la page du cabinet, l'attestation de départ du choix « Garder jusqu'aux délais légaux » (même présentation que N21.9), le menu complet de l'administrateur d'une sélection ; points secondaires, sans numéro de la marque.

## L110 · Site public et pages légales

- Ligne du plan : 3024 (champ « Marques »)
- Marque : « Attend l'écran de la maquette : pages légales ».

| élément | verdict | preuve (fichiers) | ce qui manque |
|---|---|---|---|
| Pages légales (Mentions légales, Politique de confidentialité, Conditions générales, Cookies et traceurs) | **dessiné** | Les quatre pages publiques (ML1 à ML6, PC1 à PC18, CG1 à CG13 avec « Télécharger (PDF) » et « Versions précédentes », tableau des témoins CT0 à CT6), crochets jaunes à remplir par l'éditeur ; « Informations légales » dans le menu du compte (E26.1, E26.2).<br>`images-module-2b/N9-mentions-legales.html`<br>`images-module-2b/N10-politique-de-confidentialite.html`<br>`images-module-2b/N11-conditions-generales.html`<br>`images-module-2b/N12-cookies-et-traceurs.html`<br>`images-module-26/E26.1-menu-du-compte-etablissement-informations-legales.html`<br>`images-module-26/E26.2-menu-du-compte-societe-informations-legales.html` | — |

**Proposition** : Marque entièrement levable, sous réserve : les quatre pages sont dans images-module-2b, « propositions à accepter ou refuser », et le lot exige l'accord de l'éditeur sur leur image avant le code.

Remarques : Le texte de la Politique de confidentialité vient de L80 (partie 21) : N10 (partie 2) est à relire contre `donnees-personnelles.md` avant l'accord. Le pied des pages SP montre encore « État du service », que la règle du 19/12/2026 retire (le bloc le dit déjà).

## Synthèse

Sur les 40 marques actives : 134 éléments, dont **100 dessinés**, **19 en partie** et **15 absents**. Lots : 18 levables entièrement + 17 levables en partie + 4 inchangés + 1 sans objet = 40.

### Lots dont la marque se lève entièrement (18)

L07, L08, L09, L10, L31, L33, L37, L38, L40, L50, L62, L68, L71, L74, L78, L79, L80, L110

Réserves à porter avec la levée : L71 (corrections E18.x « sauf si vous dites non », accord à constater) ; L110 (pages légales de `images-module-2b`, propositions, l'image de chaque page légale passant à l'éditeur avant le code) ; L07 (pages 2b en plus des pages acceptées de `images-module-2`).

### Lots dont la marque se lève en partie (17), avec la marque réduite proposée

- **L14** (ligne 920) : Marque réduite : « Attend l'écran de la maquette : la case « Gérer les fournisseurs de la société » dans la fenêtre d'un compte de 101 (S124) » — ou levée entière si l'éditeur accepte la fenêtre de la démo comme image de la case (C1.4 de etudes/partie-01.md y renvoie déjà pour les cases de société).
- **L17** (ligne 1047) : Marque réduite : « Attend l'acceptation par l'éditeur des images de la partie 5 (G6) : N5.1, E5.4, E5.5, E5.6, N5.4 à N5.6 » ; plus aucun écran à dessiner.
- **L24** (ligne 1321) : Marque réduite : « Attend l'acceptation par l'éditeur des images E6.1, E6.3, N6.1, N6.2 et N7.6 (G1, G10) » ; plus aucun écran à dessiner.
- **L28** (ligne 1529) : Marque réduite : « Attend l'écran de la maquette : livre des recettes et registre des achats parmi les types de « Télécharger les documents » (TA, partie 7.1) ». Si l'éditeur juge que les boutons PDF et tableur de N11.13 suffisent, levée entière.
- **L30** (ligne 1588) : Marque réduite : « Attend l'écran de la maquette : deux taux, sur place et à emporter, sur la fiche d'un produit d'un établissement « Restauration » et à sa création depuis la ligne d'achat (TA, partie 7.1) ».
- **L32** (ligne 1666) : Marque réduite : « Attend l'écran de la maquette : la sous-traitance en autoliquidation dans « Créer Facture » et « Créer Devis » d'un établissement « Chantiers » (TA, partie 7.1) ».
- **L36** (ligne 1828) : Marque réduite : « Attend l'écran de la maquette : les comptes `jmorel`, `srenaud` et `drak`, chacun dans le panneau de son établissement, avec ses activités (TA, partie 7.1) ».
- **L48** (ligne 2193) : Marque réduite : « Attend l'écran de la maquette : page d'activation du client invité (`en-cours/CLIENT-PAS-SUR-PILIQI.md`, partie « Où en est la maquette », point 7) ».
- **L53** (ligne 2409) : Marque réduite : « Attend l'écran de la maquette : modèle de dossier et exercices à la création du dossier (E-M01-03), après la fenêtre « Nouveau dossier » (R13.3) », ou marque levée si l'éditeur garde la fenêtre courte.
- **L58** (ligne 2464) : Marque réduite : « Attend l'écran de la maquette : acceptation par lot et refus des propositions de lettrage (E-M06-02) », ou marque levée si la règle suffit.
- **L61** (ligne 2496) : Marque réduite : « Attend l'écran de la maquette : immobilisations du dossier du cabinet (client non lié, « Tenue par mon cabinet ») et aperçu de l'écriture des dotations (E-M09-01 à E-M09-03) ; celles de la société sont N11.8 et N11.9 ».
- **L63** (ligne 2516) : Marque réduite : « Attend l'écran de la maquette : ratios de la revue analytique et notes au superviseur (E-M11-03, E-M11-04) », ou marque levée si l'éditeur s'en tient à ce que R17.2 montre (aucune règle de `.claude/rules/` n'exige ratios ni notes).
- **L64** (ligne 2527) : Marque réduite : « Attend l'écran de la maquette : aperçu des écritures de clôture, des à-nouveaux et de l'affectation du résultat (E-M12-01) ».
- **L66** (ligne 2549) : Marque réduite : « Attend l'écran de la maquette : contrôles de la liasse et comptes d'origine case par case dans le dossier (E-M14-01) ».
- **L67** (ligne 2560) : Marque réduite : « Attend l'écran de la maquette : fenêtre « Composer » de la plaquette et son aperçu paginé (E-M15-01, E-M15-02) ».
- **L69** (ligne 2581) : Marque réduite : « Attend l'écran de la maquette : établissement du cabinet (liste de ses factures d'honoraires, de ses clients, sa caisse) (TA, partie 7.1) ».
- **L77** (ligne 2697) : Marque réduite : « Attend l'écran de la maquette : liste des déclarations complémentaires du dossier, chacune notée faite ou « sans objet » avec sa raison (directive 28 de `cahier/1` § 4.5) ; 2777, IFU et états de l'échéancier sont dessinés ».

### Lots dont la marque reste inchangée (4)

- **L21** (ligne 1208) : « Attend l'écran de la maquette : lignes de débours et lignes exonérées avec leur motif dans 067 et 066 (TA, partie 7.1) ».
- **L45** (ligne 2095) : « Attend l'écran de la maquette : déclaration OSS et pays de destination ».
- **L55** (ligne 2430) : « Attend l'écran de la maquette : modèles et abonnements, import (E-M04-03, E-M04-04) ».
- **L75** (ligne 2670) : « Attend l'écran de la maquette : missions, attestation, contrôle fiscal (E-M23-01 à E-M23-03) ».

### Marque sans objet selon les règles (1)

Tous ses éléments sont absents, mais la règle les exclut : la marque n'attend plus d'écran, elle est à retirer. Elle compte à part des trois groupes ci-dessus.

- **L73** (ligne 2647) : Marque sans objet : à retirer plutôt qu'à attendre. `missions-du-cabinet.md` l. 48 (Q18.6, option a) : « Conseil et IS » ne tient que l'estimation de l'impôt sur les sociétés et les notes de conseil, remises en PDF, dessinées en R18.1 ; ni prévisionnel ni simulation. Proposé : « Écrans : « Conseil et IS » (R18.1) ; prévisionnel, simulations, pilotage et dossiers hors du premier PILIQI (`missions-du-cabinet.md`, Q18.6 a) ».

### Points du plan à corriger en passant

- Relevé de la ligne 5300 : il compte encore L11 et L12, déjà levés, et dit « Aucun écran des étapes 7 à 13 n'est dans la maquette » alors que L78, L79 et L80 sont dessinés (parties 19 à 21).
- Ligne 2701 (introduction de 3.11) : « L82 attend encore celui de la connexion du compte Stripe par Stripe Connect » ; le bloc de L82 n'a pas cette marque, la ligne 5300 dit que L82 n'attend plus rien, et la connexion est dessinée (images-module-23/N23.1-compte-non-branche.html, N23.8-compte-de-la-societe-non-branche.html, N23.11-connexion-n-a-pas-abouti.html, N23.11-compte-stripe-refuse.html). Phrase à retirer.
- Le champ « Écrans » de L30, L31, L32 et L33 dit encore « Aucun n'est encore dans la maquette » ; celui de L62 place les travaux d'inventaire dans « Écritures » et « Contrôles », la maquette dans l'étape 3 de la clôture (N17.1).
- Marques qui gardent leur clause d'acceptation (« à faire accepter ») : L17 et L24 ; les images y sont toutes dessinées.
- L09 : X1 (fin de l'inscription) précède la règle S151 du 19/12/2026 (« Télécharger mes données », « Votre profil », « Déconnexion ») : image à corriger, pas écran manquant.

