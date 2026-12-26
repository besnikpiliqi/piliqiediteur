# Rapport — partie 20 (pièce en plusieurs fichiers, documents joints, comptes bancaires de fournisseurs, charges, cabinet)

Début 02:38:36 UTC, fin 02:56 UTC (20/12/2026) : environ 17 min pour les parties 20 et 20b ensemble.

## Chiffres
- 71 pages, 3 556 éléments cliquables : 1 770 mécaniques, 0 par règle, 1 786 décidés par élément (186 gestes).
- Marques : lien 952, « Autre exemple » 44, hors 1 612 (dont 9 sans cible nommée), affichage 795, sans effet 24, à dessiner 129 boutons (17 écrans). « Au plus proche » : 112.
- Depuis « Commencer » : 9 / 71 pages atteignables par les seuls liens des pages (72 / 72 depuis l'index). Faible par nature : la partie est un ensemble d'états, et les entrées de menu mènent à d'autres parties.
- `verifier.py 20` : RÉSULTAT : OK (0 « à décider »). Parcours Playwright (1280 et 390 px) : 44 OK, 0 échec. Pixels : 8 comparaisons, 2 différences (12 px et 54 px, écart max 3 en clair) : négligeables.

## Écrans à dessiner
« manque pour le code » (aucune règle ne dit le résultat) :
- Confirmation de suppression d'une charge à valider (« Supprimer », 15 boutons).
- Fil du comptable clos (« Clore » / « Clore le fil », 3 boutons).

« manque pour la maquette seulement » (la règle existe, l'image manque) :
- Liste des fichiers d'une pièce après retrait d'un fichier (« Retirer », 31).
- « Modifier le fournisseur » de l'établissement (1) et fenêtre de la société (34).
- « Écrire les chiffres » d'une charge déposée sans chiffres (15).
- Fenêtre « Corriger » une charge validée (1).
- Relance envoyée d'une demande du comptable (3).
- Types de charge (2), Ajouter un type de charge (2), Suppression d'un type (2).
- « Noter le paiement » d'une facture d'achat (2 ; pages N5.10 absentes de la galerie 05).
- Cartes de N20.4 : annulation de la nomination d'un administrateur (2), nomination gardée (2), création de la démonstration (3), chiffres détaillés d'un graphique (9), confirmation « vérifié après appel » (2).

## Contradictions vues entre pages
- E20.7 affiche « aucun compte à confirmer », alors que la carte de N20.4 montre un compte •••• 7868 à confirmer pour Distrimobile : états de moments différents. Le filtre « Compte à confirmer » mène à la page « aucun », au plus proche.
- Les pages de charges du propriétaire (6 charges avec pièces) et du responsable (une seule charge) montrent des données différentes.

## Ce qui a gêné
- Une page qui existe en fichier mais que la galerie ne liste pas (N5.10, N5.15) n'a pas de clé dans `_global.json` : elle force « à dessiner ».
- Un « hors » ne porte pas `au_plus_proche`, donc les « Fermer » d'une fenêtre ouverte sur une page d'une autre partie ne sont pas marqués.
- « Retirer » mêle lignes de produit et fichiers (distingués par le href).
- Le moteur a été mis à jour pendant le travail (reconnaissance de « Autre exemple ») : reconstruction nécessaire.

## Lot W15 (20/12/2026)

### Page ajoutée
N20.4-carte-apres-verifie-administrateur (carte des comptes bancaires après « Vérifié après appel »).

### Décisions ajoutées (16 éléments)
Copie par alignement de N20.4-carte-comptes-bancaires-a-verifier-administrateur (14 éléments) ; « Voir les chiffres » (3) → affichage.

### Éléments reliés (page, bouton : avant → après)
- N20.4-carte-comptes-bancaires-a-verifier-administrateur, « Vérifié après appel » : à dessiner → N20.4-carte-apres-verifie-administrateur.
- N20.4-carte-comptes-bancaires-a-verifier-proprietaire, « Vérifié après appel » : à dessiner → la même page (« autre exemple »).

### À dessiner restant
129/17 → 127/16. Aucun ajouté. **À signaler** : 9 « Voir les chiffres » de la partie sont encore à dessiner alors que la politique les range en « affichage » ; gardés tels quels (consigne : conserver les décisions existantes).

### Pages atteignables depuis « Commencer »
9/72 (inchangé) ; la nouvelle page ne l'est pas.

### Contrôles
`verifier.py 20` : **RÉSULTAT : OK**, 0 « à décider » (3 605 éléments). Pas de contrôle visuel ni de parcours pour cette partie.

### Rejouer
Appliquer `python3 -I parties/20/outils/w15.py` après le générateur de la partie ou après `inventaire.py` (statique, idempotent : il retire d'abord ses entrées `"lot": "W15"`, puis rétablit en tête de `regles`, avec `remplace: true`, les décisions antérieures que les nouvelles pages ont fait basculer en mécanique, sauf celles que le lot change exprès) ; puis `construire.py`, `verifier.py`. États d'avant le lot : `sauvegardes-moteur/avant-w15/20/`.

## W16 (20/12/2026)

Liens des pages nouvelles et des pages à part posés par `outils/w16.py` (entrées marquées `"lot": "W16"`) ; détail dans `../../../RAPPORT-W16.md`.
