# Rapport — partie 22 (18 pages : « À faire » d'un établissement, corrections F21b/F22, menu de l'administrateur d'une sélection)

## Durée
Début 03:18:01 UTC, fin 03:25 UTC (`date -u`) : **environ 7 min**. Méthode : lecture de `a-decider.md`, recherche des cibles dans `_global.json`, script `outils/generer.py` (écrit `decisions.json`, vérifie que chaque `cible_hors` existe dans `_global.json`), `construire.py`, `verifier.py`, contrôle des pixels, parcours `outils/parcours.js`.

## Chiffres
- 789 éléments cliquables : 583 mécaniques, **184 décidés par règle de clé** (100 règles), **22 par élément** (14 « Voir » de l'« À faire » par route, 8 « Voir ACH-MTR… »). 0 « à décider ».
- Marques : **27 liens**, dont **11 « Autre exemple »** (8 « au plus proche » ; 5 « Voir » des achats de l'« À faire » vers la liste de H. Perrin, 1 « Répondre dans Messages » vers la page de L. Fontaine) ; **595 hors** ; **149 affichage** ; **3 à dessiner** ; 4 sans effet.
- `commencer` : `E22.9-tableau-de-bord-d-un-etablissement-a-faire` (premier écran de la partie).
- Pages atteignables depuis « Commencer » par les seuls liens : **4 / 18** (E22.9 → liste d'achats de H. Perrin → fiche d'une facture d'achat → liste). 19 / 19 depuis l'index.

## Pourquoi si peu de pages atteignables
La partie 22 n'est pas un parcours : ce sont des corrections et ajouts isolés, de 9 comptes d'exemple (L. Fontaine, H. Perrin, N. Lebrun, A. Morel, C. Ferrand, J. Masson, J. Morel, C. Perrin, R. Lambert, Claire D.), chacun sur 1 à 3 pages. Un menu ou un en-tête ne passe jamais à la page d'un autre compte (règle 7) : toutes les entrées de menu sont donc « hors » (écran d'une autre partie) ou la page du même compte. Les seuls liens de contenu possibles sont ceux de H. Perrin (menu « Factures d'achat », fiche, liste, page E9.6).

## Décisions par règle (exemples)
- Menus : même compte seulement ; sinon « hors » vers l'écran de la partie 03, 04, 05, 09, 11, 13, 15, 16 qui le montre (`outils/generer.py`, table `M`).
- « Voir » de l'« À faire » (factures, devis, produits) : « hors » vers la liste de la partie 05, 06 ou 07 ; achats (brouillon, pièce manquante) : liste d'achats de H. Perrin, dessinée dans la partie (« Autre exemple » depuis E22.9, « au plus proche » depuis C21b.1).
- Livre de police (N. Lebrun) : fiche, bon, « Nouveau rachat », « Présenter le livre », « Changer », « Modifier » → partie 12 ; « Compléter » → `21:F21.1-077` (même compte) ; filtres et sélecteur du livre → affichage.
- Profil (C. Ferrand) : « Changer d'adresse » → `2:P3`, mot de passe → `2b:P4-v2`, « Mettre en service » → `2b:P5-v2`, « Télécharger mes données » → page P16 de la partie, « Lire » → `2b:N11` ; téléchargements et œil du mot de passe → affichage.
- Fournisseurs de l'administrateur A. Morel : tris, « Exporter » → affichage ; « Voir » → `04:N4.2-fiche-fournisseur-administrateur` ; filtres → `20:E20.7` ; « Nouveau fournisseur » et « Modifier » → `04:N4.1-nouveau-fournisseur` ; « Archiver » → `04:N4.2-archiver-un-fournisseur`.
- Après votre départ (J. Masson) : « Enregistrer mon choix » → la page elle-même (l'aperçu de l'attestation est son résultat) ; « Fermer » de l'aperçu → hors `21:N21.8-apres-votre-depart-export-pret` (la page sous la fenêtre n'est pas dessinée en partie 22).

## Écrans à dessiner (3)
| Page | Bouton | Écran | Classe |
|---|---|---|---|
| F21b.2-F15.7-098-administrateur-bande | Voir tous les contrôles | Onglet « Contrôles » du dossier vu par le cabinet, vue de l'administrateur | manque pour la maquette seulement (l'écran du cabinet `17:R17.2-controles` existe, le miroir est « à l'identique ») |
| F21b.3-livre-de-police-phrase-du-cabinet | Voir le récépissé | Aperçu du récépissé de déclaration préalable (PDF ou photo) | manque pour la maquette seulement (`livre-de-police-et-occasion.md` l. 16 : le fichier se joint et se revoit) |
| F21b.3-livre-de-police-phrase-du-cabinet | Clore | Clôture du livre de police (confirmation) | manque pour la maquette seulement (règles l. 19 et l. 23) |

Aucun « manque pour le code ».

## À relire (cibles « hors » incertaines)
`FAC-MTR-…` → `23:E23.1-fiche-facture-paiement-en-attente` (aucune fiche de facture générique trouvée) ; « Modifier » d'un fournisseur → fenêtre « Nouveau fournisseur » ; « Voir la facture reçue » → `09:N9.3-factures-recues` ; menus du cabinet de Claire D. (mêmes cibles qu'en partie 24, « candidats à relire »).

## Contradictions vues
- Livre de police (F21b.3) : la phrase « Le cabinet contrôle ces registres chaque mois » reste dans l'en-tête de « Stock et occasions » alors que la bande annonce sa correction (page de correction, pas une contradiction de données).
- E22.9 (L. Fontaine, 3 décembre 2027) et C21b.1 (H. Perrin) montrent le même « À faire » ; leurs chiffres n’ont pas été comparés ligne à ligne.

## Contrôle visuel
- Pixels (E22.9 et P16, 390 et 1280 px, clair et sombre) : 6 jeux sur 8 identiques ; E22.9 clair 1280 : 35 px d'écart (max 3) et P16 clair 1280 : 21 px (max 2), tous dans la zone de l'en-tête (x 976–1263, y 10–53) ; une première mesure de E22.9 avait donné 5 497 px, non reproduite (animation du graphique).
- Parcours Playwright (`outils/parcours.js`, 1280 px, 0 erreur de script) : Commencer → E22.9 → « Voir » (achats) → liste d'achats → « Voir ACH-MTR-2027-000089 » → fiche → fil d'Ariane → liste → « Voir ACH-MTR-2027-000087 » → fiche → retour ; un bouton « hors » ne navigue pas.

## verifier.py 22
**RÉSULTAT : OK** (789 éléments, 0 « à décider », 19/19 depuis l'index, 4/18 depuis « Commencer »).

## Gêne dans le moteur
- Le libellé d'un bouton-icône est dans `aria-label` (pas de texte) : un test Playwright par texte ne le trouve pas.
- Une partie faite de pages sans lien entre elles (comptes différents) ne peut pas dépasser quelques pages atteignables depuis « Commencer » avec la règle 7 ; le moteur ne propose pas d'« index par compte ».
