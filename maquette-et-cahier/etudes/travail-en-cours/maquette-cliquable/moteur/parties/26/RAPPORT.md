# Partie 26 — rapport

Début 02:38:35 UTC, fin 02:50 UTC (environ 12 min).

## Éléments
- 4 010 éléments cliquables sur 77 pages : 2 175 décidés mécaniquement, 960 par règle de clé (109 règles), 875 par élément. 0 « à décider ».
- Outils : `outils/generer.py` (écrit `decisions.json` et `outils/categories-a-dessiner.json`), `outils/ctx.py`, `outils/g.py`, `outils/parcours.js`, `show.py`.

## Marques
Liens 1 118 (dont « Autre exemple » 65), hors 1 972, à dessiner 142 boutons (64 écrans), affichage 698, sans effet 15. « Au plus proche » : 29.

## Atteignables depuis « Commencer » (E26.1 fermé)
24 sur 77. Toutes les pages du côté établissement de H. Perrin (menu, listes en cartes, palette, cloche, menu du compte, informations légales, caisse) sont atteignables. Les pages société, cabinet, éditeur, erreurs, maintenance, trop de demandes, connexion perdue et impression ne le sont pas : on n'y passe pas par un lien de contenu (changement d'espace par le menu du même compte, règle 7) et ce sont des états déclenchés par un événement. Toutes sont atteignables depuis l'index (78/78).

## Principes de décision
- Cartes et boutons de l'accueil d'établissement : même écran pour H. Perrin, L. Fontaine et S. Haddad. Les listes en cartes sur téléphone (E26.5) servent de cible « Autre exemple » aux boutons des panneaux de L. Fontaine et de S. Haddad. Les « Voir » filtrés mènent à la liste non filtrée (le filtre n'est pas dessiné).
- Fiches, créations, écrans d'autres parties : « hors » avec `cible_hors` (suggestions, à relire à la reliure).
- Cabinet : une ligne de dossier mène à la fiche dessinée (Maison Ferrand : même compte ; Atelier Morel et Troc Multimédia : fiches vues par un autre membre du cabinet, « Autre exemple »). Les gestes de l'accueil (échanges, pièces, banque, charges, TVA, invitations…) sont « hors » vers les parties 13 à 18.
- En-tête et menu : même compte seulement. Palette, cloche et menu du compte n'existent ouverts que pour H. Perrin, S. Haddad et Claire D. ; les autres comptes (opérateur A, M. Joseph, T. Girard, P. Lucien, L. Fontaine, Paul R., Inès B.) donnent « à dessiner ». Les entrées du panneau d'un établissement pour L. Fontaine et S. Haddad (clients, devis, factures…) aussi.
- « Fermer la notification » : la page sous la cloche (au plus proche pour le cabinet). « Annuler » d'un formulaire de maintenance : la liste vide (au plus proche).
- « Créer ma démonstration » : F26.17 (la carte se retire).

## Écrans à dessiner (142 boutons, 64 écrans)
**Manque pour le code (5 écrans, 18 boutons)**
- « Annuler la nomination » (7 boutons, pages E26.2, F26.17, F26.20, N26.x société…) : état après l'annulation de la nomination d'un responsable.
- « Garder » (7) : état après « Garder » la nomination.
- Caisse, « Abandonner la vente » (2, N26.2-maintenance-caisse-*) : état de la caisse après abandon.
- E26.5-liste-factures, « Modèles répétés » (1) : liste des modèles de factures répétées.
- E26.5-liste-registre, « Exporter le journal (CSV) » (1) : message ou fichier de l'export.

**Manque pour la maquette seulement (59 écrans, 124 boutons)**
- Palette Ctrl K, cloche avec carte, menu du compte ouvert pour les comptes qui ne les ont pas dessinés (une page par compte).
- Entrées de menu du panneau d'un établissement vues par L. Fontaine et S. Haddad (listes, Coordonnées, Postes reconnus, La société), mêmes écrans que ceux de H. Perrin.
- « Coordonnées » du menu de M. Joseph et de P. Lucien.
- Cabinet : revue annuelle de la vigilance (8 boutons), administration de la société du cabinet (10), panneau d'un établissement du cabinet (4).

## Contradictions
- La cloche de H. Perrin n'affiche aucun chiffre (E26.1) alors que la carte de N26.5 dit « Vous avez 3 notifications non lues ». La cloche de Claire D. affiche 5 et sa carte dit 5.
- « Nomination d'une responsable » : la carte de la société est écrite pour K. Benali (Paris 11e) ; aucun autre écran ne la montre.

## Résultat de `verifier.py`
**1 erreur, pas « RÉSULTAT : OK »** : `N26.2-maintenance-bandeau-connexion : attribut onsubmit sur <div>`. La page source contient `<form onsubmit="return false">` ; `construire.py` change `form` en `div` mais garde `onsubmit`. Défaut du moteur, que je ne peux pas corriger (hors de mon dossier). Autrement : 0 à décider, 77 pages construites, aucun lien cassé, 78/78 depuis l'index.

Contrôle au pixel : 8 comparaisons (E26.1 fermé et N26.8 annulation, 390 et 1280, clair et sombre), 0 pixel différent. Parcours cliqué (Commencer, menu du compte, informations légales, cloche, fermer la notification, Toutes les factures, Tableau de bord) : OK. 5 captures gardées dans `controle/`.

## Gênes
- Le moteur garde `onsubmit` (ci-dessus).
- Le menu du compte ouvert est classé « contenu » : ses entrées (Votre profil, Déconnexion…) n'ont pas la protection de la règle 7. Je les ai traitées comme gestes du compte.
- Aucune vue du contexte de l'élément dans `a-decider.md` : pour les 60 « Ouvrir » du cabinet j'ai lu le texte de la ligne avec mon propre script (`outils/ctx.py`).
