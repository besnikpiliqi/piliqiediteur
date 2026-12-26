# Rapport · partie 1 (établissements, équipe, autorisations)

Début 03:19:40 UTC, fin 03:26:00 UTC : **environ 6 min 20 s** (`date -u`).

## Éléments
- 867 éléments cliquables, 20 pages. Décidés mécaniquement : 652 (75 %). Par règle (`decisions.json` → `regles`, 14 clés) : 139. Par élément : 76 (générateur `outils/gen.py`, qui contient la table de décisions).
- Marques : lien 72, « Autre exemple » 24, hors 507 (menus et en-têtes surtout), à dessiner 91 boutons (8 écrans), affichage 173, sans effet 0.
- Commencer : `A-etablissements` (liste des établissements).
- Atteignables depuis « Commencer » par les seuls liens : **12 / 20**. Non atteintes : `A-creation-guyane` et `A-creation-bulle` (le choix de Cayenne et la bulle « i » ne sont pas des boutons dans le dessin), `C1`, `C3`, `C4`, `C5` (états de refus, aucun bouton ne les produit dans le dessin), `B-autorisations-vendeur-occasion` et `A-modification-decocher-occasion` (compte S. Haddad, autre société : aucun lien de contenu n'y mène, seul le menu change de compte).

## Choix à relire
- Interrupteur « Je vends moi-même ici » de `B-equipe` (marqué « affichage » par le moteur) : mis en lien vers la fenêtre `B-cocher-je-vends` ; « Cocher » mène au refus `C2` (le seul résultat dessiné ; la case cochée réussie n'est pas dessinée).
- « Enregistrer les activités » de `A-modification` mène à la fenêtre `A-modification-decocher-revente` (seule façon de l'atteindre).
- « Créer l'établissement » mène à la liste `A-etablissements` (« Autre exemple » : la Cave Ferrand n'y figure pas).
- « Gérer » : fiche de Lyon (exacte pour Lyon, « Autre exemple » pour les quatre autres cartes).
- Hors : Fermer / Rouvrir → partie 24 (`E24.5-…-fenetre`, même société) ; Céder → partie 19 (SAS Mobile Express) ; menu « Les caisses » → partie 06 ; menu « Prix de vente » → partie 05.

## Écrans à dessiner (8 écrans, 91 boutons)
Manque pour la maquette seulement (une règle de `comptes-et-equipe.md` ou de `societe-et-etablissements.md` dit ce que fait le geste) :
- Changer le SIRET d'un établissement (déménagement, contrôlé au répertoire Sirene) : `A-etablissements` #37, #42, #48, #58 ; `A-modification` #28 et variantes.
- Indiquer un autre établissement comme principal (confirmation).
- Créer un compte dans l'établissement (rôle, identifiant de 8 chiffres, premier mot de passe) : « Créer un compte N » sur les pages d'équipe.
- Redonner l'accès (19 boutons), Suspendre (19), Retirer de la société (20), Nommer responsable (13), Réactiver (1) : confirmations du menu « ⋯ » d'un compte.

Manque pour le code : aucun relevé avec certitude ; seuls les textes exacts de ces confirmations (mot de passe redemandé ou non) ne sont dans aucun écran.

## Contradictions vues
- `C3` (« Revente d'articles » verrouillée à Lyon car des documents en dépendent) et `A-modification-decocher-revente` (la même case décochée à Lyon, avec D. Roux et A. Vidal qui perdent leurs autorisations) montrent deux issues opposées pour le même établissement.
- Menu « Équipe de l'établissement » : D. Roux a « 17 sur 51 » à Lyon et T. Girard « 18 sur 52 » à Vincennes : cohérent avec les activités, pas une erreur.

## Contrôles
- `verifier.py 1` : **RÉSULTAT : OK**, 0 « à décider », 867 éléments contrôlés.
- Pixels (A-etablissements, B-autorisations-vendeur, 390 et 1280 px, clair et sombre) : 3 paires sur 8 identiques ; les autres diffèrent de 9 à 43 px, sauf `A-etablissements` à 390 px (22 723 px, écart max 28/765, bordure des cartes, invisible à l'œil) et `B-autorisations-vendeur` 390 sombre (10 636 px, écart max 35).
- Parcours Playwright (sous `flock`) : Commencer → « Créer un établissement » → Continuer ×3 → Retour → Modifier → Établissements → Gérer → Équipe → Rôle et autorisations → Fermer ; interrupteur → Cocher : tous OK.

## Gêne rencontrée
Le moteur marque « affichage » l'interrupteur qui ouvre en réalité une fenêtre dessinée : seule une entrée par élément avec `libelle` vide le corrige. Les cases de tuiles d'activités ne sont pas des éléments cliquables : l'état « activité décochée » ne peut se relier que par « Enregistrer les activités ».

## W16 (20/12/2026)

Liens des pages nouvelles et des pages à part posés par `outils/w16.py` (entrées marquées `"lot": "W16"`) ; détail dans `../../../RAPPORT-W16.md`.
