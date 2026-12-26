# Partie 26b — rapport

Début 03:16:28 UTC, fin 03:27 UTC (environ 11 min).

## Éléments
- 1 366 éléments cliquables sur 31 pages : 708 décidés mécaniquement, 304 par règle de clé (43 règles, toutes des entrées de menu), 354 par élément. 0 « à décider ».
- Outils : `outils/generer.py` (lit `inventaire.json` et le texte de chaque ligne, écrit `outils/elements.json`), `outils/assembler_decisions.py` (règles de menu + `decisions.json`), `outils/ctx.py`, `outils/dump.py`, `outils/menus.py`, `outils/g.py`, `outils/parcours.js` (parcours cliqué).
- « Commencer » = `F26.22-R13.1-accueil-proprietaire` (accueil de Claire D. : « Mon rôle », échanges, dossiers, équipes). La première page de la galerie (F14.11b, Jean P., expert-comptable déclaré) est un cas à part, sans lien entrant.

## Marques
Liens 182 (dont « Autre exemple » 89), hors 899, à dessiner 12 boutons (5 écrans), affichage 183, sans effet 1. « Au plus proche » : 83.

## Atteignables depuis « Commencer »
28 sur 31. Non atteignables : `F14.11b-identite-type-d-activite` (compte de Jean P., aucun lien entrant possible : autre compte, autre espace), `F26.22-R15.2-a-faire-borne-au-role` (état de l'accueil de Paul R. avec 29 actions au lieu de 30 : seul lien possible = le filtre « Tout », qui est le choix courant) et `F26.22-N18.1-cabinet-le-depot-remplace-le-precedent` (fenêtre de dépôt de paie du dossier 0655 vue par Claire D. : aucun bouton de Claire D. ne mène à la paie de 0655).

## Principes de décision
- Les pages de la partie sont des copies corrigées de pages des parties 13 à 18, 23 et 26, vues par cinq comptes (Claire D., Paul R., Inès B., Sarah V., Jean P.). Un bouton mène d'abord à la page de la partie qui montre le résultat (même compte, puis autre compte du cabinet : « Autre exemple »), sinon « hors » vers la page du même écran dessinée en parties 13 à 18, 21 ou 23, choisie pour le même dossier et, si possible, le même compte.
- Lignes « Ouvrir » des accueils et listes (147) : une décision par ligne d'après le texte de la ligne et le numéro du dossier. Ligne de dossier → synthèse du dossier (0427 : page de Paul R. ; 0655 : page d'Inès B. ; 0731 : « Échanges au lien terminé » ; 0388 : seule page du dossier, au plus proche ; autres : synthèses des parties 16 ou 09). DSN de novembre → Paie et DSN vue par Sarah V. ; banque → Banque du dossier 0427 d'Inès B. ; TVA → TVA préparée du dossier 0427 ; approbation des comptes → « Juridique du portefeuille » de Claire D. ; pièces, charges, échanges, juridique, lettre de mission, clôture → « hors » (parties 14 à 18).
- Fenêtres : « Fermer » / « Annuler » → la page sous la fenêtre (liste des équipes des dossiers ; Paie et DSN de 0427). « Me désigner signataire » et « Reprendre l'équipe de Atelier Morel » : remplissent le formulaire, donc « affichage ». « Enregistrer l'équipe » → liste des équipes (au plus proche).
- Menus : même compte seulement (règle 7). Entrées sans page de ce compte → « hors » vers la page de la partie 13 à 18 du même compte, sinon d'un compte voisin. « Café Rivoli » de Claire D. → « Équipe du dossier » (pas « Échanges », qui reste atteint par les lignes « Ouvrir »). « Atelier morel » de Paul R. → « Menu Mes dossiers de Paul R. » (fiche), la synthèse étant atteinte par les lignes « Ouvrir ».
- Deux liens mécaniques corrigés par élément (règle 2 : onglet « courant » d'une autre page sans regarder le dossier) : `N18.1…` #43 « Échanges » menait à la page du dossier 0731 ; `R15.1-echanges-lien-termine` #39 « Paie et DSN » menait à celle du dossier 0655. Remplacés par « hors » vers les pages des parties 15 et 18.

## Écrans à dessiner (12 boutons, 5 écrans)
**Manque pour le code (0)** : aucun, les règles de `cabinets.md` (l. 43), `equipe-du-cabinet.md` (l. 30 à 74) et `missions-du-cabinet.md` disent ce que fait chaque geste.

**Manque pour la maquette seulement (5 écrans, 12 boutons)**
- « Refus de la demande de lien du Dr A. K. » (3 : F16.10 #37, accueil #63, dossiers #44) : `cabinets.md` l. 43 (le propriétaire refuse).
- « Administration de la société du cabinet (page « Comptes ») » (3 : accueil #30, fiche d'un membre et retrait d'un membre #41) : déjà signalé par la partie 26.
- « Noter la date de fin de la relation avec un client » (2 : accueil #78, dossier au lien terminé #28) : `equipe-du-cabinet.md` (conservation de la vigilance cinq ans après la fin).
- « Revue annuelle de la vigilance d'un dossier » (1 : accueil #82), déjà signalée par la partie 26.
- « Retrait d'une invitation ou d'une demande de rattachement envoyée » (3 : dossiers #45, #46, #47) : `cabinets.md` l. 43.

## Contradictions vues entre pages
- Pièces à traiter de Troc Multimédia (0655) : 5 à l'accueil de Claire D., 9 à celui de Paul R. ; opérations bancaires à affecter de 0655 : 6 chez Claire D., 15 chez Paul R., 5 dans la synthèse d'Inès B.
- Accueil de Paul R. : « Tout 30 » (R13.2) contre « Tout 29 » (R15.2, même écran avec les lignes de Troc Multimédia).
- Les menus des pages n'ont pas tous les mêmes entrées : « Juridique » seulement sur le portefeuille juridique ; « Mes dossiers » sur trois pages.
- Dossier 0702 : N13.2 le montre sans signataire (fenêtre) alors que R13.4 liste « Sans signataire » pour 0702 et un signataire pour les autres ; cohérent. Dossier 0731 : « Lien terminé » partout.

## Résultat de `verifier.py`
**RÉSULTAT : OK**, 0 « à décider », 28 pages sur 31 atteignables depuis « Commencer » par les seuls liens, 32 sur 32 depuis l'index.

Contrôle au pixel : 8 comparaisons (R13.1 et N13.2, 390 et 1280, clair et sombre) : 6 identiques, 2 avec 21 et 35 pixels différents à 1280 px, clair, dans l'en-tête (zone 1062,10 à 1263,53 : bouton du compte), écart maximal 3 sur 255 (anti-crénelage du bouton relié). Parcours cliqué (1280 px) : Commencer → menu « Membres et équipes » → onglet « Équipes des dossiers » → « Équipe du dossier » (fenêtre) → Fermer → menu « Accueil » → « Ouvrir » (DSN de novembre) → « Saisir l'écriture de paie » → Fermer : tous les clics mènent à la page prévue. 6 captures gardées dans `controle/`.

## Gênes
- `a-decider.md` ne montre pas la ligne autour d'un bouton : pour les 147 « Ouvrir », j'ai lu le texte de la ligne avec mon propre script (`outils/dump.py`, `outils/ctx.py`).
- Règle 2 du moteur : un onglet est relié à la page « où il est courant » sans comparer le dossier ni le compte (deux liens faux, corrigés à la main). Une règle de plus à contrôler : même dossier avant de relier.
- Clé de geste : les chiffres sont retirés du libellé (« Arrêter l'état au 30/11 » devient `arrêter l’état au /`), ce qui surprend en écrivant une règle.
- « Portefeuille » (entrée de menu) n'a aucune page dessinée ; les règles (`ecrans.md` l. 100) en parlent sans la décrire. J'ai relié « hors » au journal des dossiers (comme la partie 24), à relire.
- Le moteur propose `fenetre|fermer|` sans `proposition` quand le fond est à 87 % : je l'ai posé à la main avec `au_plus_proche`.
