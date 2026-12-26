# Rapport · partie 2c (Postes reconnus ; Vérification du cabinet et de la société)

Début 03:30:11 UTC, fin 03:33:34 UTC : **environ 3 min 20 s** (`date -u`).

## Éléments
- 1 368 éléments cliquables, 41 pages (Postes reconnus PR1 à PR6, Vérification du cabinet VC1 à VC7, Vérification de la société VS1 à VS3). Mécaniques : 1 211 (89 %) ; par règle (16 clés) : 94 ; par élément : 63 (générateur `outils/gen.py`).
- Marques : lien 58, « Autre exemple » 14 (+ 18 « au plus proche »), hors 1 114 (menus du cabinet et de l'établissement, en-têtes), à dessiner 2, affichage 178, sans effet 2.
- Commencer : `PR1-postes-reconnus-vide` (le responsable sans poste : « Reconnaître ce navigateur » ouvre la fenêtre).
- Atteignables depuis « Commencer » par les seuls liens : **6 / 41** (vide → PR3 → liste du responsable → PR4 retirer / ce navigateur). Le reste est atteint par le seul index : les pages du propriétaire, de l'administrateur, du téléphone, des refus de nom, des établissements cédé / suspendu / du cabinet, et tout le parcours « Vérification » (autres comptes ou états de la même page, sans bouton qui y mène ; le menu change de compte, donc reste « hors »).

## Choix à relire
- « Retirer » : première ligne (Comptoir arrière) → `PR4-retirer`, deuxième (Caisse 1, ce navigateur) → `PR4-retirer-ce-navigateur` ; pour le propriétaire, l'administrateur et les établissements cédé / suspendu, ce sont les fenêtres de M. Joseph (« Autre exemple »).
- « Reconnaître » dans la fenêtre : le champ est vide, donc le refus « nom manquant » ; le succès n'est pas dessiné sous cette forme. « Confirmer » le retrait mène à la liste de M. Joseph (la ligne retirée n'y est pas dessinée).
- Vérification du cabinet : « Valider » (code) → `VC2-verification-cabinet-verifiee` ; « Déclarer l'inscription » → `VC4-declarer` → « Déclarer » → `VC4-ordre-en-attente`. « Corriger », « Modifier », « Déposer l'attestation », « Déposer des pièces » sont « hors » vers la partie 2d (même compte), qui montre ces fenêtres.
- Menus du cabinet : mêmes cibles qu'en partie 03 (identité du cabinet 13, portefeuille 16, nouveau dossier 13, assistance 25, veille 03).
- « Revérifier auprès de l'INSEE » (administrateur) : on reste sur la page, aucun écran de résultat n'existe.

## Écrans à dessiner (2 boutons), tous « manque pour la maquette seulement »
- `PR6-postes-reconnus-etablissement-cabinet` #28 « Retirer » : fenêtre « Retirer un poste » d'un établissement du cabinet (seule la version société PR4 est dessinée ; un lien de contenu ne passe pas du cabinet à la société).
- `PR6-postes-reconnus-etablissement-cabinet` #27 « Reconnaître ce navigateur » : fenêtre de saisie pour un établissement du cabinet (même raison).

## Contradictions vues
- Aucune contradiction de montants, de dates ou de libellés. Seule remarque : la liste de `PR3-reconnaitre` montre « Caisse 1 » sans « Ce navigateur » (fenêtre ouverte avant la reconnaissance), alors que `PR1-…-responsable` la montre « Ce navigateur » : cohérent.

## Contrôles
- `verifier.py 2c` : **RÉSULTAT : OK**, 0 « à décider ».
- Pixels (`PR1-postes-reconnus-vide`, `PR3-reconnaitre` ; 390 et 1280 px, clair et sombre) : 8 paires, 8 identiques.
- Parcours Playwright sous `flock` : vide → Reconnaître ce navigateur → Annuler → Retirer → Annuler → Retirer (ce navigateur) → Confirmer : OK. Une capture gardée (`controle/parcours-fin.png`).

## Gêne rencontrée
Une seule page « Commencer » pour trois parcours indépendants (postes, vérification du cabinet, vérification de la société) : l'atteinte depuis « Commencer » est faible par construction. Un bouton « Retirer » sans précision de ligne oblige à compter les occurrences (ordre des lignes).
