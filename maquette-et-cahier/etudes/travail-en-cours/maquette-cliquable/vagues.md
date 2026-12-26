# Vagues de la maquette cliquable (moteur, Sonnet 5.5 réglage haut)

Consignes communes : `consignes-agents.md`. Moteur corrigé le 20/12/2026 vers 2 h 40 UTC : « Autre exemple » (lien de contenu vers le même écran d'un autre compte d'exemple du même côté, marqué en pointillés bleus), CSS partagée dans `sortie/styles/` (60 Mo → 8,6 Mo pour la partie 24, aspect contrôlé au pixel), garde « Fermer/Annuler → page d'erreur ». Sauvegardes du moteur d'avant : `sauvegardes-moteur/avant-autre-exemple/`.

## Vague 1 (lancée vers 2 h 45 UTC)
- 26
- 20 + 20b
- 09 + 09-exemples
- 04
- 11
- 2 + 2b
- 17
- reprise 23 + 24 (politique « Autre exemple », parcours de l'abonnement)

## Vague 2 (à lancer au fil des fins)
19 (lancée 2 h 50), 12, 25 (2 h 52), 08, 1c (2 h 56), 07, 18, 21 (entre 2 h 50 et 3 h ; heures exactes dans les rapports)

## Vague 3
05, 03, 06, 13, 14, 15, 16, 26b (lancées entre 3 h et 3 h 16 ; heures exactes dans les rapports)

## Vague 4
22 (3 h 18) ; 1 + 1b + 2c + 2d + 26c (3 h 19) ; 10 (3 h 20)

## Ensuite
Reliure de toute la maquette (cibles « hors », liens-entre-parties), page publiée, tri des « manque pour le code ».

## Journal des fins
| Partie | Durée | Jetons | Liens (Autre exemple) | À dessiner (pour le code) | Depuis « Commencer » | verifier |
|---|---|---|---|---|---|---|
| 04 | 11 min | 252 802 | 919 (29) | 75 boutons, 3 écrans (0) | 28/74 | OK |
| 26 | 12 min | 327 644 | 1 183 (84) | 142 boutons, 64 écrans (5 écrans pour le code) | 24/77 | OK (après correction du moteur : onsubmit d'un form devenu div) |
| 11 | 13 min | 302 205 | 1 385 (18) | 194 boutons, 45 écrans (4 pour le code) | 51/125 | OK |
| reprise 23 + 24 | 14 min | 313 383 | 23 : 352 (15) ; 24 : 581 (90) | 23 : 43 boutons, 15 écrans (2 pour le code) ; 24 : 90 boutons, 20 écrans (1 pour le code) | 23 : 32/79 ; 24 : 28/114 | OK |

Partie 24 cliquable mise en ligne : https://claude.ai/artifact/2mEiEx8HXawQ97bqWtxRy5 (parcours vérifié : Commencer → N24.11 → menu « Vérification » → E24.1 → « Voir votre abonnement » [Autre exemple] → N24.1 → « Changer votre formule et vos options » → « Annuler » / « Enregistrer le changement » ; « Passer à l'année »).
Moteur : liens « au plus proche » d'un bouton de contenu marqués « Autre exemple » ; dossier des styles partagés renommé `styles/` (le service refuse les noms commençant par « _ ») ; `publier.py` prépare la publication d'une ou plusieurs parties.
| 20 + 20b | 18 min | 90 019 | 20 : 996 (44) ; 20b : 1 078 (18) | 20 : 129 boutons, 17 écrans (2 pour le code) ; 20b : 223 boutons, 7 écrans (1 pour le code, le même) | 20 : 9/71 ; 20b : 3/48 | OK |
| 17 | 18 min | 367 764 | 968 (67) | 140 boutons, 32 écrans (6 pour le code) | 62/129 | OK |
| 2 + 2b | 19 min | 338 034 | 2 : 319 (15) ; 2b : 545 (15) | 2 : 7 boutons, 5 écrans (1 pour le code) ; 2b : 51 boutons, 12 écrans (1 pour le code, le même) | 2 : 11/97 ; 2b : 24/107 | OK |
| 09 + 09-exemples | 22 min | 161 623 | 09 : 1 097 (80) ; 09-ex. : 96 (12) | 09 : 89 boutons, 15 écrans (3 pour le code) ; 09-ex. : 37 boutons, 5 écrans (2 pour le code) | 09 : 52/94 ; 09-ex. : 22/24 | OK |
| 08 | 11 min | 299 693 | 2 041 (77) | 114 boutons, 13 écrans (0) | 72/162 | OK |
Moteur vers 3 h : règles CSS des liens (a, a:hover…) écrites a:not(:where(.essai-b)) : un bouton devenu lien garde sa couleur (09-exemples X9.0 : 0 écart ; 23 N23.8 : écart du bouton principal disparu).
| 12 | 12 min | 297 953 | 590 (1 122) | 53 boutons, 10 écrans (0) | 18/79 | OK |
| 1c | 9 min | 250 108 | 150 (2) | 17 boutons, 8 écrans (1 pour le code : « Vérifié après appel ») | 10/54 | OK |
| 25 | 16 min | 353 696 | 2 074 (101) | 30 boutons, 13 écrans (2 pour le code : « Vérifié après appel », changement de SIRET) | 63/213 | OK |
Lien unique (3 h 08) : assembler.py → publie-tout (16 parties, 1 547 pages, 63 fichiers, 29,8 Mo), essai Playwright sans erreur (Commencer, lien, Précédent, ← Index, ouverture directe #p-12-0, menu à 390 px) ; page https://claude.ai/artifact/RVcHuDHU6fYAuQDu6GPPwa version 1. À republier (même fichier publie-tout/page.html) à chaque partie finie.
| 19 | 19 min | 303 955 | 716 (238) | 78 boutons, 10 écrans (1 pour le code : établissement principal) | 20/98 | OK |
Note moteur (19) : un `summary` passé en lien cache tout son `<details>` ; à traiter dans la passe de toute la maquette.
| 07 | 14 min | 352 066 | 831 (162) | 31 boutons, 16 écrans (0) | 48/137 | OK |
Lien unique version 2 (3 h 12) : 18 parties (07 et 19 ajoutées), 1 782 pages, 67 fichiers, 34,0 Mo ; essai Playwright sans erreur. Liste des parties prêtes : parties-finies.txt.
Note moteur (07) : puces de filtre non cliquables ; même personne de plusieurs établissements comptée comme un seul compte (H. Perrin).
| 18 | 17 min | 94 201 | 643 (153) | 130 boutons, 28 écrans (1 pour le code : Q18.2, question ouverte) | 43/101 | OK |
Note moteur (18) : Jean P. (expert-comptable) rangé côté cabinet alors que son menu est dans l'espace de la société ; pas d'ouverture de visionneuse PDF.
| 05 | 13 min | 313 452 | 946 (267) | 35 boutons, 8 écrans (2 pour le code : fichier de l'état du stock, export de la liste des produits) | 28/94 | OK |
| 21 | 14 min | 86 040 | 573 (23) | 27 boutons, 15 écrans (1 pour le code : lettre de prolongation du délai) | 23/92 | OK |
Note moteur (21) : les lignes `<tr class="lx-clic">` ne sont pas inventoriées comme cliquables (fiches N21.3 sans entrée) ; la règle mécanique 3 met « à dessiner » sur l'ancien menu du cabinet même quand la page existe ailleurs. À corriger dans la passe de toute la maquette, puis reconstruire les parties touchées.
| 06 | 14 min | 292 897 | 985 (184) | 49 boutons, 18 écrans (4 pour le code : vérification de signature d'une clôture, détail d'une ligne du registre, liste des modèles de factures répétées, aide SP14) | 36/126 | OK |
Note moteur (06) : entrée de menu dont l'écran n'existe que pour un autre compte de la même partie sans catégorie ; la clé d'un geste efface les chiffres (« Voir TK-… » mêlés).
| 03 | 15 min | 315 605 | 516 (74) | 27 boutons, 6 écrans (0) | 30/100 | OK |
| 13 | 13 min | 296 881 | 681 (122) | 141 boutons, 31 écrans (2 pour le code : dossier du Dr A. K. après « Valider cette équipe », « Inviter son expert-comptable à créer son espace ») | 34/71 | OK |
Lien unique version 3 (03:21) : 24 parties (03, 05, 06, 13, 18, 21 ajoutées), 2 366 pages, 77 fichiers, 45,3 Mo ; essai Playwright sans erreur.
| 15 | 12 min | 318 937 | 443 (167) | 44 boutons, 11 écrans (0) | 14/68 | OK |
Note moteur (15) : les onglets d'un dossier du cabinet (Fiche, Pièces, Comptes, TVA…) sont mécaniquement « affichage » alors qu'ils changent d'écran ; lien vers soi-même non marqué.
| 22 | 7 min | 242 093 | 27 (11) | 3 boutons, 3 écrans (0) | 4/18 | OK |
| 14 | 15 min | 325 281 | 451 (75) | 26 boutons, 3 écrans (0) | 35/56 | OK |
| 26b | 11 min | 272 554 | 182 (89) | 12 boutons, 5 écrans (0) | 28/31 | OK |
Note moteur (14, 26b) : onglets `span role="tab"` devenus liens perdent leur mise en forme (règles CSS visant span à dupliquer) ; onglet courant mal détecté (classe `on`) ; règle 2 relie un onglet sans comparer le dossier.
Lien unique version 4 (03:28) : 28 parties, 2 539 pages, 82 fichiers, 49,3 Mo ; tous les fichiers donnees renvoyés (gzip sans date : mtime=0) ; a_publier.py retient l'état envoyé (sha256) pour les prochaines mises à jour. construire.py apparie galerie et inventaire par nom de page (W14 ajoute des pages aux galeries 13 et 24) ; routeur : message quand une page ou une partie manque.
| 16 | 13 min | 297 868 | 389 (94) | 243 boutons, 28 écrans (5 pour le code : entrée « Portefeuille » du cabinet, « Justificatifs » de l'expert-comptable déclaré, « Importer en charge » côté cabinet, choix de l'écriture ou de l'opération où joindre une pièce, « Classer sans écriture ») | 31/71 | OK |
| 10 | 14 min | 309 080 | 709 (2 032) | 350 boutons, 16 écrans (1 pour le code : « Créer ma démonstration ») ; contradictions : estimation de TVA de novembre 2027 (11 322,73 / 10 922,73 / 11 242,73 €), S. Haddad avec et sans cabinet, prorata E10.1/N10.3 ; téléchargements « affichage » (23 et 24 : « hors ») | 24/103 | OK |
| 1 | 6 min | 351 759 pour 1, 1b, 2c, 2d, 26c | 72 (24) | 91 boutons, 8 écrans (0) ; contradiction : C3 verrouille « Revente d'articles » à Lyon, A-modification-decocher-revente la décoche | 12/20 | OK |
| 1b | 4 min | (voir 1) | 28 (0) | 4 boutons, 2 écrans (0) ; « Exporter » (summary) laissé en affichage | 3/10 | OK |
| 2c | 3 min | (voir 1) | 58 (14) | 2 boutons, 1 écran (0) | 6/41 | OK |
| 2d | 2 min | (voir 1) | 39 (2) | 0 ; « Valider » devenu lien un peu plus clair à 390 px (règle du dessin sur `button`) | 10/24 | OK |
| 26c | 1 min | (voir 1) | 1 (0) | 0 | 1/6 | OK |

- Version 5 du lien (20/12/2026, vers 3 h 35 UTC) : 35 parties, 2 814 pages, 93 fichiers, 54,7 Mo ; 12 fichiers envoyés (parties 1, 1b, 2c, 2d, 10, 16, 26c) ; essai-tout sans erreur.
- Version 6 du lien (20/12/2026, vers 3 h 45 UTC) : parties 13 et 24 refaites avec les écrans W14 (13 : 72 pages ; 24 : 118 pages, outils/w14.py et outils/refaire.sh) ; 3 fichiers envoyés ; essai-tout et essai-w14 sans erreur.
- Version 7 (20/12/2026, vers 4 h UTC) : passe du moteur sur toute la maquette (onglets en `span` cliquables avec leur style, volets `summary` gardés dépliants), 35 parties refaites, toutes « RÉSULTAT : OK », porte de stabilité « STABLE », décisions des parties 13 et 24 identiques ; 2 819 pages, 90 fichiers envoyés.
- Version 8 (20/12/2026, vers 4 h 10 UTC) : reliure des entrées de menu entre parties (surcouche `moteur/_reliure.json`, `relier.py`, sans toucher aux decisions.json) : 26 878 entrées de menu « hors » deviennent des liens vers la page de base de l'entrée dans une autre partie, pour le même compte seulement (14 252 restent hors faute de page du même compte, 2 217 exclues : sélecteurs de société ou d'établissement, « Déconnexion », « Veille », 90 seulement dans leur partie). Portes : marques avant/après (26 878 hors → lien-partie, 0 autre changement), 35 parties « RÉSULTAT : OK » (contrôle 8 du vérificateur), « STABLE », 4 clics entre parties et retour du navigateur OK. Les liens de contenu et d'en-tête vers d'autres parties restent hors.
