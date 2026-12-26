# Lots W27a à W27i : la caisse au comptoir en option, dans tous les écrans touchés

Tu travailles seul, sur UN lot (celui que te donne ton message), sans commit. Lis d'abord, en entier :
- `W/consignes-w20.md` (interdits, sortes d'écrans, liens, captures, LISEZMOI), avec ton lot ;
- ton fichier de lot `W/lots/<lot>.json` : `ecrans` (pages nouvelles : page, dossier, départ et son compte, bouton, règle, modèles, liens attendus, contenu exigé et interdit) et `pages_a_corriger` (chemin exact, ce qui change, montants, textes qui doivent disparaître et apparaître, variantes `figees`) ;
- les règles du lot telles qu'elles seront après le lot W27 : `W/travail/W27/archi/regles-apres/<fichier>.md` (copie des règles avec les changements de `W/travail/W27/propositions-regles.md` ; les numéros de ligne que citent les lots sont ceux de ces copies). Pour un fichier absent de ce dossier, lis `/home/user/piliqiediteur/.claude/rules/<fichier>.md`, en lecture seule ;
- `W/travail/W27/questions.md` : les questions QW27-1 à QW27-8 ; l'option a de chacune est appliquée dans tous les lots ;
- chaque page de départ, chaque page à corriger et chaque modèle de ton lot, avec sa capture claire 1280.

W = `/tmp/claude-0/s/776445562285/scratchpad/etude-w20`, EC = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours`. Un modèle `NN:page` est `EC/images-module-NN/page.html` ; `1d:page` est `EC/images-module-1d/page.html`.

## Ce qui vaut pour tous les lots

- **Deux choses distinctes.** La *caisse sécurisée* (registre signé à six suites, journal des événements, clôture du jour faite à minuit et son ticket Z, clôtures du mois et de l'exercice, grands totaux, archives, attestation, e-reporting) est dans tout établissement, gratuite, avec ou sans caisse au comptoir. La *caisse au comptoir* est l'option payante d'un établissement : écran « Caisse », tickets, caisses personnelles, fond de caisse et comptage, ventes en attente, tables et addition, « Ma caisse », « Les caisses », bouton « Clôturer la journée », bons d'avoir et détaxe.
- **Vocabulaire.** L'option se nomme « caisse au comptoir ». Boutons de l'option : « Activer la caisse », « Désactiver la caisse », « Pas de caisse ici ». Pastilles : « Caisse active », « Caisse active depuis le JJ/MM/AAAA », « Sans caisse ». « Ouvrir ma caisse » et « Fermer ma caisse » restent ceux de la caisse personnelle : ne les remplace jamais par les mots de l'option. Jamais « option Caisse ». Jamais « magasin ».
- **Prix.** 20,00 € HT par mois et par établissement dont la caisse au comptoir est active, dans les quatre formules, aucune n'en comprenant ; au jour près comme un établissement en plus (jours où la caisse est active et l'établissement ouvert) ; TVA du territoire de l'établissement (20 % en métropole, 8,5 % à La Réunion, sans TVA en Guyane) ; à l'année, 17,00 € HT par mois (204,00 € HT par an), le plus grand nombre de caisses actives atteint, rien de remboursé. Ligne d'une facture ou de « Ce mois-ci » : « Caisse au comptoir · [nom de l'établissement] », après la ligne de son établissement.
- **Qui active.** Le propriétaire seul, avec le code de double authentification, jamais depuis un poste reconnu. L'administrateur lit sans case ni bouton : « Seul le propriétaire active la caisse. ». Un cabinet d'expertise comptable n'a jamais de caisse au comptoir : aucun écran de W27 ne la lui montre (son espace est au lot W28).
- **Quand.** Activation : aussitôt. Désactivation : ce soir à minuit, après la clôture du jour, jamais refusée, annulable jusque-là, jour compté. Pendant la fermeture d'un établissement, la caisse garde son état et aucun jour ne compte.
- **Sans caisse au comptoir.** Aucun ticket : toute vente est une facture, comptée dans le forfait ; la journée se clôt d'elle-même à minuit, sans bouton ; menus « Registre sécurisé », « Clôtures », « Moyens de paiement » ; espèces notées depuis la fiche de la facture, au nom de qui les reçoit, dans « Hors des caisses » de la clôture du jour, sous les mêmes plafonds (refuser des espèces est interdit, code pénal, art. R. 642-3) ; la détaxe et les bons d'avoir, qui portent sur des tickets, demandent la caisse au comptoir ; une adresse de la caisse rend « La caisse au comptoir n'est pas activée dans cet établissement. ».
- **Ce qui ne sert pas.** Aucune formule ne se bloque. Une ligne qui ne sert pas se grise avec sa raison, sa case de « Ce qu'il vous faut » ne se coche pas, la formule proposée est la moins chère qui a ce qui sert ; choisir plus haut ouvre une fenêtre « Garder la [formule proposée] » / « Choisir la [formule] » qui ne bloque rien. La page publique ne grise rien.
- **Pages vivantes.** Une page à corriger est donnée par son chemin exact : corrige ce fichier-là. Quand une page a une copie dans `images-module-1d` ou `images-module-1c`, le lot a déjà choisi la ou les variantes qui montrent encore l'ancien contenu ; les variantes listées dans `figees` ne se touchent pas.
- **Copie avant.** Juste avant de modifier une page, copie-la telle quelle (script Python, octet pour octet) dans `W/travail/W27/avant/<lot>/<chemin avec / remplacé par __>` (exemple : `W/travail/W27/avant/W27d/images-module-24__N24.1-abonnement-actif.html`). Sans cette copie, la porte compte la page comme non dessinée.
- **Montants.** Les montants des lots sont calculés par script (centimes, arrondi une fois par ligne, TVA par taux) et contrôlés par la porte : recopie-les tels quels ; ne recalcule rien à la main ; ne change aucun autre chiffre fictif d'une page.
- **Bandes.** Une page nouvelle a sa bande `<aside class="annotation">` dont la première ligne est « Nouvel écran » et qui cite la règle du lot (« fichier.md l. n », numéros de `regles-apres`). Une page corrigée ajoute à sa bande une ligne « Changé » qui cite la règle. Ne recopie jamais une citation déjà dans une bande : plusieurs sont périmées (par exemple `abonnements-formules.md` l. 55 et l. 58 citées pour d'autres sujets) ; cite seulement les lignes que donne ton lot. Aucune citation de règle ni de question hors de la bande.
- **Fond d'une fenêtre** : la page de départ telle qu'elle est, la fenêtre par-dessus, comme les modèles. Une page `-apres` est la page dans l'état d'après le geste, avec un bandeau de réussite court.
- **Données fixes nouvelles** (le lot qui les dessine les ajoute à `EC/donnees-fixes-des-images.md`, sans autre changement) : EI Atelier Royer (N. Royer, SIREN 010 347 201, micro-BIC sans régime réel à venir, franchise en base sans sortie à venir, un établissement ROY · Atelier Royer en métropole, aucune case d'activité, Simple à 13,00 € HT par mois) ; P. Delaunay, responsable de Logistique Rivage · Lyon · Vaise (modèle du responsable) ; caisses au comptoir actives : Mobile Express PAR, MTR, VIN, SDE, CAY (CRS fermé) ; Maison Ferrand LYO et FDF, puis CAV le 14/12/2027 ; Atelier Morel ATM ; Boulangerie des Quais ses deux établissements (à l'acceptation) ; Brasserie du Quai BRA et PQU (le 06/12/2027) ; sans caisse : Hôtel des Tilleuls, Logistique Rivage, Maison Ferrand MAR, GUS, SPM.

## Lot W27a · site public

- SP8 « Abonnements » (montrer seulement) : « Vos options » gagne « Des caisses au comptoir », un nombre de 0 au nombre d'établissements choisi, 0 par défaut, compté dans le total de chaque formule sans rien envoyer ; le tableau gagne « Caisse au comptoir, par établissement : 20,00 € HT par mois » ; « Autant de caisses que vous voulez » devient « Caisse sécurisée et clôture du jour, avec ou sans caisse au comptoir » ; la partie « Cabinets » dit qu'un cabinet n'a pas de caisse au comptoir. Avec 0 caisse, les totaux affichés restent ceux d'aujourd'hui.
- SP1, SP2, SP4, SP5, SP7, SP10, SP16 : les phrases du lot, rien d'autre.
- SP11 « Démonstration » : l'entrée « Responsable de Lyon · Vaise (sans caisse) », qui mène à E11.7 (W27h).

## Lot W27b · validation et premières étapes

- N24.11 et E24.8 (premières étapes) : le prix, sans case : « Vous choisirez à la validation les établissements qui ont une caisse au comptoir : 20,00 € HT par mois chacune. »
- E24.1 propriétaire, page vivante `images-module-1d/images-module-24-E24.1-verification-validee-abonnement-proprietaire.html` (l'original au prix fictif est figé) : bloc « Caisses au comptoir », une case non cochée par établissement (Brasserie du Quai · BRA, Le Petit Quai · PQU), « Activer la caisse », « Plus tard : votre « À faire » vous le rappellera. ». Montants inchangés : 99,00 € HT par mois, 118,80 € TTC, première facture 83,03 € HT, 99,64 € TTC. Le menu perd « Les caisses » (aucune caisse encore).
- E24.1 administrateur (copies 1c et 1d) : le même bloc lu sans case, « Seul le propriétaire active la caisse. ».
- N13.5 (trois pages) et N24.14 : cases sur la page de l'invitation de Boulangerie des Quais ; après l'acceptation avec deux caisses : Étendue 105,00 € HT par mois (126,00 € TTC), première facture 88,05 € HT (105,66 € TTC) ; Complète 139,00 € HT (166,80 € TTC), première facture 116,57 € HT (139,88 € TTC) ; chaque caisse 16,77 € pour les 26 jours de décembre.
- Pages nouvelles : N24.15 fenêtre d'activation (99,00 → 139,00 € HT par mois ; décembre 2 × 16,77 € = 33,54 € HT ; première facture 116,57 € HT, TVA 23,31 €, 139,88 € TTC ; code ; « Activer les 2 caisses »), N24.15-apres (« Caisse active depuis le 06/12/2027 », le menu montre « Les caisses »), EM24.17 e-mail de la validation (99,00 € HT, 118,80 € TTC, 83,03 € HT ; aucune case ; « Ouvrir mon espace »).

## Lot W27c · établissements de Maison Ferrand

- Listes N24.5 d'après la validation (trois pages) : pastilles et « Activer la caisse » au propriétaire. `N24.5-liste-etablissements-maison-ferrand-avec-nouvel-2` est d'avant la validation : aucune caisse, aucun bouton, seulement « Sa caisse au comptoir vous sera proposée à la validation de votre société : 20,00 € HT par mois. »
- E24.5 création (avant et après la validation) et A-creation-etape-4 : « La caisse au comptoir n'est pas activée à la création. », puis le prix et où elle sera proposée ; aucune case.
- E24.5-etablissements-compte-ce-mois : la colonne dit « Caisse active » (LYO, FDF) ou « Sans caisse » ; la page ne montre aucun montant. E24.5-rouvrir : la caisse reprend son état.
- Pages nouvelles : N24.16 « À faire » (propriétaire : « Cave Ferrand · Terreaux vend-il au comptoir ? Sa caisse coûte 20,00 € HT par mois. », « Activer la caisse », « Pas de caisse ici » ; administrateur : sans bouton) ; N24.17 fenêtre (11,61 € HT pour les 18 jours du 14 au 31/12/2027) et sa page `-apres` ; E24.5 fermeture de FDF avec sa caisse (garde son état, aucun jour compté).

## Lot W27d · abonnement de Mobile Express

- N24.1, N24.3, N24.4, N24.10, N24.13 (avec les variantes 1c et 1d de la vue de l'administrateur) : la phrase des options, les lignes de caisse de « Ce mois-ci » et les montants du lot. Décembre 2027 prévu : 345,00 € HT, TVA 56,40 € (53,00 € à 20 % sur 265,00 € ; 3,40 € à 8,5 % sur 40,00 € ; Cayenne sans TVA), 401,40 € TTC. Novembre prévu (pages en retard) : 369,00 € HT, TVA 63,15 €, 432,15 € TTC. Dernière facture 000012 : 437,19 € TTC ; 000010 : 390,00 € TTC ; reste dû 366,00 €. Baisse : 335,00 € HT, 389,40 € TTC. Prix annoncé : 350,00 € HT, 407,40 € TTC. À l'année : 4 140,00 € sans remise, 621,00 € de remise, 3 519,00 € HT, TVA 575,28 € (540,60 € à 20 % sur 2 703,00 € ; 34,68 € à 8,5 % sur 408,00 € ; Cayenne 408,00 € sans TVA), 4 094,28 € TTC. N24.10 « sous la Complète » : dès le 01/01/2028, 311,00 € HT par mois (360,60 € TTC), au lieu de 345,00 € HT.
- N24.10 : rangée « Caisses au comptoir » (cinq interrupteurs actifs à 20,00 € HT, Créteil · Soleil fermé sans interrupteur, « 5 caisses au comptoir : 100,00 € HT par mois »).
- Pages nouvelles : N24.18 fenêtre de désactivation de Vincennes · Château (ce soir à minuit ; 3 jours sur 31 = 1,94 € HT ; dès janvier 325,00 € HT, 377,40 € TTC ; code) et sa page `-apres` (bandeau « … se désactive ce soir à minuit. » et « Annuler la désactivation » ; décembre prévu 326,94 € HT, TVA 52,79 €, 379,73 € TTC).

## Lot W27e · factures de PILIQI

- N24.6 (aperçu de 000012 : six lignes de caisse, récapitulatif par taux 309,20 € à 20 %, TVA 61,84 € ; 25,34 € à 8,5 %, TVA 2,15 € ; 38,66 € hors TVA ; 373,20 € HT, 63,99 € de TVA, 437,19 € TTC), N24.2, l'avoir N24.6 (inchangé, −20,00 € HT, −24,00 € TTC), e-mails, journaux d'audit, « À faire », E24.7 (facture 000012 et son import en charge par taux) : montants du lot.
- Ne changent pas : les deux pages E24.7 « importer en charge de toute la société » et « sans le bouton » (elles ne montrent pas la facture 000012), N24.8-prelevement-rejete (aucun montant de PILIQI), et les copies 1d de E24.11 et des deux E25.1 (pages vivantes sans montant ; leurs originaux sont figés).
- EM24.11 et N24.8 / E24.6 « changement de prix » : 345,00 → 350,00 € HT, « La caisse au comptoir reste à 20,00 € HT par mois. » ; « Prix fictif » disparaît. EM24.15 (baisse du nombre de factures) : 235,00 → 335,00 € HT, 275,70 → 389,40 € TTC, « 5 caisses au comptoir ». Conditions générales (E24.9, page vivante la copie 1d, et aperçus N24.9) : la ligne de la caisse au comptoir.

## Lot W27f · Atelier Morel, formule propre, ce qui ne sert pas

- Atelier Morel (une caisse à Grands Champs) : 104,00 € HT par mois ; factures 000009 et 000010 : 124,80 € TTC ; 000011 : 45,07 € HT, 54,08 € TTC ; reste dû 303,68 € ; « vos options : 1 caisse au comptoir et 1 compte en plus ».
- Logistique Rivage (formule propre) : l'option « caisse au comptoir » à 20,00 € HT dans le bloc de la formule propre ; N24.10 : rangée « Caisses au comptoir », six interrupteurs désactivés ; total 320,00 € HT inchangé.
- Pages nouvelles N24.20 (EI Atelier Royer) : premières étapes et fenêtre « Changer votre formule et vos options » avec trois lignes grisées et leurs raisons (« Au régime micro, la loi vous en dispense. » ; « En franchise en base, vous ne déclarez pas de TVA. » ; « Aucun de vos établissements n'a coché « Revente d'articles ». »), formule proposée la Simple, 13,00 € HT (15,60 € TTC) ; fenêtre d'avertissement en choisissant la Complète (79,00 € HT, 94,80 € TTC), « Garder la Simple » et « Choisir la Complète ». Les fonctions de chaque formule se lisent dans `abonnements-formules.md` : n'en invente aucune.

## Lot W27g · éditeur

- N25.21 (trois pages) : l'option « caisse au comptoir : 20,00 € HT par mois » en lecture, à côté des deux autres options (même prix dans chaque formule). N25.16 « vue du mois » : 437,19 et 390,00 € TTC pour Mobile Express, 199,70 → 245,40 € TTC pour Maison Ferrand (caisses de LYO 24,00 € et FDF 21,70 € TTC), Cabinet Exemple inchangé ; ses trois autres pages : montants de Mobile Express. N25.4 : « Caisses au comptoir : 5 actives (PAR, MTR, VIN, SDE, CAY) ». N25.18 : colonne « Avec une caisse au comptoir active ».

## Lot W27h · panneau sans caisse au comptoir

- Huit pages nouvelles de Logistique Rivage · Lyon · Vaise, vues par P. Delaunay (B-equipe par C. Delmas), sur les modèles du lot (panneau de Mobile Express) : en-tête et menu de l'établissement sans « Caisse », « Ma caisse », « Les caisses », « Réglages de la caisse », « Ventes en attente » ; avec « Registre sécurisé », « Clôtures », « Moyens de paiement ». Ordre de dessin : E11.7, N6.17, puis les autres (leur départ est E11.7 ou N6.21).
- Les numéros de facture et les montants de ces pages suivent le format des factures de la maquette ; un paiement en espèces, son plafond et la clôture du jour qui le reprend sont justes entre eux.

## Lot W27i · menus et bulles

- 61 pages : « Les caisses » quitte le menu de l'espace de la société (Brasserie du Quai avant le 06/12/2027, Hôtel des Tilleuls, Logistique Rivage) ; la bulle de « Je vends moi-même ici » devient « … et, si l'établissement a sa caisse au comptoir, une caisse personnelle. ». Rien d'autre ne change. Les pages écartées et leur raison sont dans `exclus`. Les pages déjà corrigées dans un autre sous-lot y reçoivent aussi ce changement (il est écrit dans leur entrée).

## Liens

Dans `W/lots/<lot>-liens.json` (liste de `{page, libelle, cible}`), comme le dit `consignes-w20.md`, avec au moins chaque lien de `liens_attendus` : « Annuler », « × », « Fermer » : `"depart"` sauf cible donnée ; bouton principal : la page `-apres` ; champs, interrupteurs et cases : `"affichage"`. Les boutons ajoutés aux pages corrigées vont dans `W/lots/<lot>-liens-pages-corrigees.json`, une entrée par bouton.

## Captures, porte, compte rendu

- Captures, par appel 12 noms au plus et par dossier : `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-<lot> <dossier> <noms sans .html…>` ; aucune alerte « contraste », « TROP HAUTE » ni « texte coupé » ne doit rester pour tes pages, nouvelles ou corrigées.
- LISEZMOI : `EC/images-module-1d/LISEZMOI-ECH-<lot>.md`, en-tête `| Id | Dossier | Page | Titre | Compte | Sorte | Ce qui se montre | Règles |`, une ligne par page nouvelle et par page corrigée.
- Porte : `flock W/verif/porte.lock python3 -I W/verif/porte-lot-w27.py` ; sortie `W/travail/W27/o-porte-lot-w27.txt`. Avant le dessin, elle ne compte que les pages à dessiner ; ton lot est fait quand aucune ligne de ton lot n'y reste (montants, consignes, pages corrigées, pages nouvelles, écrans).
- Liste des fichiers créés ou changés (chemins relatifs à `EC`) dans `W/travail/W27/<lot>-a-commiter.txt`.
- Compte rendu court, en français : résultat de la porte pour ton lot, pages créées et corrigées, choix à connaître, ce que tu n'as pas pu faire et pourquoi.
