# Partie 18 — rapport

**Durée** : début dim. 20/12/2026 02:58:16 UTC, fin 03:14:11 UTC, soit environ 16 min.

## Éléments
4347 éléments cliquables sur 101 pages (cabinet : 59 pages, société : 42).
- 2688 décidés mécaniquement par le moteur, 0 par règle, 1659 par élément (`decisions.json`, produit par `outils/gen.py`, relançable).
- Résultat : **643 pages**, **153 pages « Autre exemple »**, **3041 hors**, **130 à dessiner** (28 écrans), **380 affichage**.
- 99 retours « au plus proche » (Fermer / Annuler / Retour). Aucun ne mène à une page d'erreur.
- Les onglets du dossier que le moteur laissait en « affichage » (Synthèse, Fiche, Conseil et IS, Paie et DSN, Juridique) sont devenus des liens vers la page d'onglet la plus proche. Les onglets hors partie renvoient vers une table fixe de la partie 11, 14, 15, 16 ou 17.

## À dessiner (28 écrans, 130 boutons)
**Manque pour le code** (1) : Q18.2, « DSN télétransmise par PILIQI » (option a, question non tranchée, aucun écran à coder tant qu'elle ne l'est pas).

**Manque pour la maquette seulement** (27) :
- Aperçus de pièces : compte rendu de DSN (PDF, 53 boutons), document juridique déposé (récépissé, PV, 17), pièce de paie déposée (6), pièce du foyer fiscal (8).
- Fenêtres vues par l'expert-comptable déclaré : demander les variables et sa relance, noter une distribution, déposer une décision signée, noter le paiement et la 2777.
- Côté société : noter une formalité, écriture d'affectation et de distribution proposée.
- États en modification : notes de conseil, réglages juridiques, notes du foyer fiscal ; fenêtre « Noter une échéance » du foyer fiscal.
- Autres : demande de lien du Dr A. K. refusée, revue annuelle de la vigilance d'un dossier.
- Entrées de menu d'un compte sans page dans cette partie (Juridique, Paie, Associés et dividendes de J. Masson, S. Renaud, N. Bernard, R. Lambert, C. Perrin ; « Justificatifs » de Jean P.).

## Depuis « Commencer »
Page de départ : `R18.1-conseil-et-is-estimation-preparee`. **43 pages sur 101** sont atteignables par les liens des pages. Toutes les 102 y compris l'index le sont depuis l'index.
- Les 42 pages du côté société ne sont pas atteignables : les liens cabinet vers société sont refusés (règle des 20/12).
- 16 pages cabinet ne sont pas atteintes. Ce sont des variantes d'état ou des fenêtres sans geste qui y mène : les 3 pages du foyer fiscal, DSN rejetée, aucune paie, dossier sans signataire, À faire (3 variantes), conditions non cochées, écart brut/net, dépôt remplacé (N18.1), portefeuille du juriste.

## Contradictions entre pages
- Claire, Paie et DSN : « partage fermé » dans R18.1-onglets-partage-ferme-paie, mais partagé dans R18.2-dsn-deposee.
- La carte « Programmer l'approbation » est proposée pour Lebrun (0633), dont la lettre de mission exclut le juridique.
- Le geste mécanique du moteur pour « Pièces » du dossier 0427 allait vers « pièces sans signataire » ; il est corrigé.
- « Fermer » des fenêtres N18.1, N18.2 et N18.4 mène à Q18.2 : c'est la page dessinée sous la fenêtre, pas celle d'où l'on vient.

## Points du moteur ou de la règle
- « Expert-comptable » (Jean P.) est rangé dans la famille cabinet alors que son menu est dans l'espace de la société.
- Le moteur ne couvre pas le gestionnaire « docview » (ouverture d'une visionneuse de PDF).
- « Portefeuille » et « Justificatifs » sont des intitulés de groupe sans page, donc `hors` sans cible.
- Un `hors` dont la cible est dans la même partie ne sert à rien : j'ai mis des liens de page à la place.

## Contrôles
- `verifier.py 18` : **RÉSULTAT : OK**.
- Pixels, sous verrou, pages `R18.1-conseil-et-is-estimation-preparee` et `R18.2-paie-et-dsn-depot-remplace` : 8 comparaisons, 3 différentes. Zone des boutons de l'en-tête, 21 à 35 pixels, écart max. 3 (comme la partie 24). Une zone de 6490 pixels en 1280 sombre sur la première page, écart max. 35 : vérifiée à l'œil, aucune différence visible (cartes et notes identiques).
- Parcours réel sous verrou, sans erreur JavaScript : Commencer → Remettre au client → Accueil du cabinet → « Ouvrir » → DSN à déposer → fenêtre « Noter le dépôt de la DSN » → Fermer → retours arrière. 5 captures dans `controle/parcours-*.png`.
