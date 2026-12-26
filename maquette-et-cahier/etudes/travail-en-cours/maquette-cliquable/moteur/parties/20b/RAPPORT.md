# Rapport — partie 20b (copies de pages d'autres parties avec la zone de pièce en plusieurs fichiers)

Début 02:38:36 UTC, fin 02:56 UTC (20/12/2026) : environ 17 min pour les parties 20 et 20b ensemble.

## Chiffres
- 48 pages (copies de pages des parties 10, 04, 05, 12, 03, 09), 4 810 éléments cliquables : 1 678 mécaniques, 0 par règle, 3 132 décidés par élément (49 gestes).
- Marques : lien 1 060, « Autre exemple » 18, hors 1 520, affichage 1 986, sans effet 3, à dessiner 223 boutons (7 écrans). « Au plus proche » : 24.
- Depuis « Commencer » : 3 / 48 pages atteignables (49 / 49 depuis l'index). Les pages sont des copies sans liens entre elles ; les gestes mènent à la page d'origine, dans sa partie (« hors »).
- `verifier.py 20b` : RÉSULTAT : OK (0 « à décider »). Parcours Playwright : Commencer → « Créer » → F20b.3-E5.6 → « Rattacher des frais » → N5.5 → « Rattacher » → E5.6, OK à 1280 et 390 px. Pixels : 8 comparaisons, 2 différences (18 et 19 px, écart max 64, zone étroite) : négligeables.

## Écrans à dessiner
« manque pour le code » :
- Confirmation de suppression d'une charge à valider (84 boutons).

« manque pour la maquette seulement » :
- « Écrire les chiffres » d'une charge sans chiffres (84).
- Types de charge (14), Ajouter un type (14), Suppression d'un type (14).
- Fenêtre « Reprendre une commande » (12 ; pages N5.15 absentes de la galerie 05).
- « Noter le paiement » (1 ; pages N5.10 absentes de la galerie 05).

## Contradictions vues entre pages
Aucune propre à 20b. Les copies reprennent les données de leur page d'origine.

## Ce qui a gêné
- Mêmes limites que la partie 20 : pages sans clé globale (N5.10, N5.15), « hors » sans `au_plus_proche`.
- Le moteur a été mis à jour pendant le travail : reconstruction, puis nouvelle vérification.
- Les 48 pages sont des copies : presque tout geste est « hors » vers la partie d'origine, d'où une faible atteignabilité depuis « Commencer ».

## W16 (20/12/2026)

Liens des pages nouvelles et des pages à part posés par `outils/w16.py` (entrées marquées `"lot": "W16"`) ; détail dans `../../../RAPPORT-W16.md`.
