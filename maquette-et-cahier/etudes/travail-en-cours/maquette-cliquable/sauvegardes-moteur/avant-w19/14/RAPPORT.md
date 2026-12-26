# Rapport — partie 14 « Ce que le lien ouvre : lectures du cabinet et de l’expert-comptable déclaré »

## Durée
Début 03:09:46 UTC, fin 03:25 UTC (`date -u`) : **environ 15 minutes** (inventaire, lecture, `outils/gen.py` qui contient toute ma table de décisions, construction, vérification, contrôle des pixels, parcours Playwright).

## Éléments
2 364 éléments cliquables sur 56 pages : 1 183 décidés mécaniquement par le moteur, **1 081 par règle** (166 règles de `decisions.json`, 122 gestes à décider), **100 par élément**. Ces 100 corrigent des décisions mécaniques jugées fausses : les onglets du dossier (Journaux / Mois par mois / Suivi des pièces, Charges, TVA, Ventes et achats) que le moteur avait posés « affichage » alors qu’une page les montre (cf. « Moteur ») et les onglets Synthèse, Fiche, Pièces, Banque… des pages du compte de Claire D., alignés sur ceux d’Inès B. (hors, parties 15, 16, 17).

## Marques (liens, hors, à dessiner, affichage, sans effet)
- liens : **451**, dont **75 « Autre exemple »** (même écran dessiné pour un autre compte du côté cabinet, ou même compte et autre dossier, `au_plus_proche`) ; « au plus proche » : 118 ;
- hors : 1 264 (la plupart posés par le moteur : onglets du dossier, menus, cloche ; les miens : menus d’un compte sans page de cette partie (règle 7), « Corriger » vers la partie 17, « Ajouter une charge » vers la partie 04, « Dossiers » vers la partie 13, comptes du propriétaire J. Masson vers la partie 10/11/14) ;
- à dessiner : **26 boutons pour 3 écrans** ;
- affichage : 607 ; sans effet : 16 (dont « Types de charge » et « Ajouter un type » retirés pour l’expert-comptable, F14.9, et « Enregistrer » des pages en lecture seule).

## Pages atteignables depuis « Commencer »
`commencer` = `N14.3-bonjour-expert-comptable` (accueil « Bonjour » de Jean P., expert-comptable déclaré : le premier écran de l’espace que le lien ouvre) : **35 pages sur 56** par les seuls liens des pages. Le moteur range Jean P. (« Expert-comptable · Cabinet Voisin ») du côté **cabinet** (`famille_du_compte`) : ses liens vers les écrans du cabinet (journaux, fenêtres d’export et de ZIP, « Renvoyer au client », onglets Charges et TVA) sont donc des « Autre exemple », et un lien depuis un compte du cabinet vers sa page n’existe pas (aucun bouton du cabinet n’y mène). Depuis `R14.1-journal-clotures` (Claire D.) on atteint 22 pages, depuis les pages d’Inès B. 18. Les 21 pages hors parcours depuis « Commencer » : `E14.3-telechargement-expire`, `E14.4-parametres-fiscaux-en-lecture-seule`, `E14.5-journal-d-audit-exports-de-mon-expert-comptable` (J. Masson, propriétaire : côté société, refusé), `F14.9`, `F14.10`, `N14.1-…-case-fermee`, `N14.2-etat-du-stock-sans-produit`, `N14.3-…-rien-a-faire`, `N14.4-tva-sur-la-marge-expert-comptable`, `N14.4-ventes-dans-l-union-et-e-reporting-cabinet` et `-expert-comptable` (états alternatifs sans bouton qui y mène), `R14.1-huit-cases-fermees`, `R14.1-mois-par-mois-exercice`, `R14.1-mois-sans-piece`, `R14.1-ticket-ouvert` (lignes non cliquables), `R14.1-role-assistante`, `R14.1-societe-suspendue`, `R14.2-charges-assistante`, `R14.2-role-sans-acces`, `R14.3-stock-et-occasions-retire`, `R14.4-aucun-dossier` (comptes de Sarah V., Marc L., et pages que personne ne lie). Toutes les pages sont atteignables depuis l’index (57/57).

## Écrans à dessiner (3 écrans, 26 boutons)
| Page(s) | Bouton | Écran qu’il faudrait | Classement |
|---|---|---|---|
| les 22 pages de l’espace de l’expert-comptable (menu) | « Justificatifs » | Justificatifs de la société lus par l’expert-comptable déclaré (liste des justificatifs déposés hors d’une demande) | **manque pour la maquette seulement** : les règles disent ce que l’entrée ouvre (partage « justificatifs déposés » : `cabinet-hors-des-etablissements.md` l. 38, `isolation-cabinets.md` l. 28), mais aucun écran ne porte ce nom ni sa présentation (le plus proche, « Pièces » d’un dossier de cabinet, partie 16, est la tenue comptable) |
| `E14.2-noter-une-ca3`, `E14.2-tva-credit-a-verifier` | « Confirmer le crédit » | TVA après confirmation : bandeau « à vérifier » retiré, crédit vérifié | **manque pour la maquette seulement** (`charges-et-tva.md` l. 112 : le comptable confirme, ce qu’il saisit naît vérifié) ; aucune page des parties 10, 11, 17 ne le montre |
| mêmes pages | « Corriger » | Fenêtre pour corriger le crédit de départ avec un motif obligatoire | **manque pour la maquette seulement** (même règle, l. 112) |

**« Manque pour le code » : aucun.**

Décidés sans dessin nouveau, à relire : « Valider », « Valider les 3 charges », « Marquer traitée(s) », « Remettre à traiter », « Supprimer » (lien « au plus proche » vers la même liste, une ligne dans l’état voisin : l’état « après » n’est pas dessiné) ; « Écrire les chiffres », « Modifier », « Ajouter une charge » (formulaire de la partie 04) ; « Afficher » du journal d’audit (partie 1b, détail d’une entrée non retrouvé) ; « Pièce » et « Voir la pièce » (affichage : ouvre le fichier).

## Contradictions vues entre pages
- `E14.2-tva-credit-a-verifier` : texte « Vous voyez le même écran que votre comptable » et « à vérifier par votre comptable », alors que le compte est Jean P., le comptable lui-même.
- Troc Multimédia, novembre 2027 : `N14.1-…-journaux` montre les journaux Encaissements et Clôtures de caisse lisibles, `N14.1-…-case-fermee` les dit « non accordés » (deux états du même client, les liens passent par « Journaux »).
- `E14.1` : honoraires de « Cabinet Exemple » (FAC-CAB-2027-000291, « Validée par le cabinet ») alors que l’expert-comptable déclaré est Cabinet Voisin (Jean P.) : deux cabinets sur le même client.
- Les fenêtres `R14.1-export` et `R14.1-zip-du-mois` (Maison Ferrand, Paul R.) ont un fond de journal qui ne correspond à aucune page exacte ; « Fermer » / « Annuler » vont à `R14.1-journal-ventes` (au plus proche).
- Titres : « ventes dans l’Union et e-reporting » (cabinet) / « Union et e-reporting » (expert-comptable).

## `verifier.py 14`
**RÉSULTAT : OK**, 0 « à décider » (2 364 éléments, 56 pages + index).

## Contrôle visuel
`controle_pixels.js 14 N14.3-bonjour-expert-comptable N14.1-ventes-et-achats-piece-ouverte` puis `comparer_pixels.py` : 8 paires, 4 identiques, 4 différentes : `piece-ouverte` 1280 clair 21 px (en-tête, écart max 2) et 390 sombre 11 990 px (écart max 26) ; `bonjour` 1280 clair 12 293 px et 390 clair 12 315 px (écart max 48, zone des quatre boutons « Ouvrir … » devenus liens : même aspect à l’œil, teinte légèrement différente). Mesuré avant sur `R14.1-journal-clotures` et `R14.1-export` : jusqu’à 10 461 px (écart max 705) à cause des onglets (cf. « Moteur »). Parcours Playwright (`outils/parcours.js`, sous `flock`, 1280 et 390 px, facteur 1) : depuis « Commencer », « Ouvrir le suivi » → suivi des pièces → « Poser une question » → fenêtre de la pièce → « Fermer » → suivi → onglet « Journaux » → journaux → « Exporter » → fenêtre d’export (cabinet, Autre exemple) → « Fermer » → journal des ventes → onglet « Charges » → charges du dossier : 7 clics OK aux deux largeurs, aucune erreur JavaScript. Les 8 images du contrôle sont dans `controle/`.

## Moteur : ce qui a gêné
- **Onglets `span role="tab"` convertis en `<a>`** : la mise en forme des onglets est perdue (bordure, icône à côté du texte, 705/765 d’écart sur la page), sur les 18 pages R14.1 et N14.2 du cabinet dont un onglet est relié ; mes 100 décisions d’élément en ont relié davantage (Mois par mois, Suivi des pièces) : à corriger dans `css_boutons.py` (copier aussi les règles qui visent `span`).
- **Onglet « courant » mal détecté** : le moteur pose « onglet courant » sur des onglets qui ne le sont pas (« Suivi des pièces » de `R14.1-mois-par-mois`) et « aucune page ne montre l’état » pour des onglets dont une page existe ; j’ai lu la classe `on` des pages (`outils/gen.py`, `CURTAB`) et corrigé par 100 décisions d’élément.
- **Règle 7 et « hors » vers la même partie** : un compte à peu de pages (Marc L., Sarah V., Jean M.) n’a que des menus « hors » vers une page de cette partie dessinée pour un autre compte (107 boutons grisés alors que l’écran existe).
- `famille_du_compte` range « Expert-comptable » du côté cabinet alors que ses pages sont des pages de l’espace de la société (`data-sp="soc"`) : la politique et le LISEZMOI le disent, mais c’est la seule façon de relier Jean P. aux écrans du cabinet ; J. Masson (propriétaire, E14.5) reste de l’autre côté.
- Les `data-a` des cases du tableau des charges (`chcase`, 276 + 9 boutons) ne sont pas traités mécaniquement.
