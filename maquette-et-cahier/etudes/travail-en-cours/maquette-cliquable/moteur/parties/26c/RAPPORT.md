# Rapport · partie 26c (rémunérations corrigées et pages « introuvable »)

Début 03:35:46 UTC, fin 03:36:40 UTC : **environ 1 min** (`date -u`).

## Éléments
- 196 éléments cliquables, 6 pages : trois « Rémunérations » (Atelier Morel, N. Bernard administrateur, Troc Multimédia) et trois pages « introuvable » (pièce d'achat, fournisseur, demande). Mécaniques : 191 (97 %) ; par règle : 5 (1 geste par clé, 5 clés) ; par élément : 0.
- Marques : lien 1 (vers l'index, « Notes du dessin »), hors 180, à dessiner 0, affichage 15, sans effet 0, « Autre exemple » 0.
- Commencer : `E18.3-remunerations-atelier-morel`.
- Atteignables depuis « Commencer » par les seuls liens des pages : **1 / 6** (elle-même). Les six pages sont des écrans indépendants (trois comptes différents ; trois pages « introuvable » qui ne s'ouvrent que par une adresse erronée) : aucun bouton dessiné de l'une ne mène à une autre, et l'espace de menu des autres comptes reste « hors » (règle 7).

## Choix à relire
- Menus de J. Morel : « Fournisseurs » → partie 04 (liste des fournisseurs d'une autre société d'exemple) ; « Données personnelles » → partie 21 (demandes de la société). N. Bernard (administrateur) : « Données personnelles » → l'écran « compte sans accès » de la partie 21.
- « Ouvrir la paie » (Atelier Morel, route `mc/paie`) → la page Paie de J. Morel, partie 18 (même compte).
- « Noter le dépôt de la DSN » (Troc Multimédia) → « Paie · DSN déposée et historique », partie 18 (pour Atelier Morel, même côté).

## Écrans à dessiner : aucun.

## Contradictions vues
- Aucune. Remarque : les pages « introuvable » N20.2, N20.3 et N21.3 sont décrites comme identiques (« Page introuvable. ») : chacune garde son menu et son compte, sans bouton de retour.

## Contrôles
- `verifier.py 26c` : **RÉSULTAT : OK**, 0 « à décider ».
- Pixels (`E18.3-remunerations-atelier-morel`, `N20.3-fournisseur-introuvable` ; 390 et 1280 px, clair et sombre) : 8 paires, 6 identiques ; 1280 clair : 35 px (zone du bouton d'en-tête, écart max 3) ; 1280 sombre : 2 894 px, écart max 27 (petite zone 371,230 à 472,259, le bouton « Ouvrir la paie » devenu élément marqué).
- Parcours (Playwright, sous `flock`, `outils/parcours.js`) : aucun lien de contenu à suivre ; vérifié que 50 éléments « hors » sont marqués, que « Ouvrir la paie » est « hors » et qu'un clic n'ouvre rien. Une capture gardée.

## Gêne rencontrée
Une partie sans bouton de contenu relié à une autre page de la partie donne zéro parcours cliqué : le seul contrôle possible est celui des marques.
