# Éléments à décider · partie 05

1296 éléments à décider en 170 gestes distincts (clé = `zone|libellé|data-a`, ou `menu|compte|libellé`).
Une décision de règle (`regles`) par clé règle tous les éléments de la clé ; une décision d'élément (`elements`) règle un seul élément.

## `menu|HP H. Perrin Responsable de l’établissement Montreuil · Croi|prix de vente` · 102 élément(s) · 102 page(s)
- motif : menu : plusieurs pages de la partie pour ce compte (états)
- premier : `N5.1-article-fabrique` #30 « Prix de vente »
  - suggestion : `E5.9-prix-de-vente` · Prix de vente · seuil de revente à perte et coefficient des denrées
  - suggestion : `E5.9-prix-de-vente-lecture-seule` · Prix de vente · compte sans l’autorisation de régler
  - suggestion : `E5.9-essai-arrondi-au-dessus` · Prix de vente · l’essai arrondit au-dessus du seuil

## `menu|HP H. Perrin Responsable de l’établissement Montreuil · Croi|inventaire d’ouverture` · 100 élément(s) · 100 page(s)
- motif : menu : plusieurs pages de la partie pour ce compte (états)
- premier : `N5.1-article-fabrique` #24 « Inventaire d’ouverture »
  - suggestion : `N5.2-inventaire-saisie` · Nouvel inventaire d’ouverture · saisie
  - suggestion : `N5.2-apres-premiere-vente` · Inventaire d’ouverture · après la première vente
  - suggestion : `E5.8-liste-inventaires` · Inventaire d’ouverture · date du comptage

## `menu|HP H. Perrin Responsable de l’établissement Montreuil · Croi|avoirs fournisseur` · 94 élément(s) · 94 page(s)
- motif : menu : plusieurs pages de la partie pour ce compte (états)
- premier : `N5.1-article-fabrique` #23 « Avoirs fournisseur »
  - suggestion : `E5.7-liste-avoirs-fournisseur` · Avoirs fournisseur · nouvel avoir, note à recevoir, dates, sans retour
  - suggestion : `E5.7-fiche-avoir-a-recevoir` · Fiche d’un avoir fournisseur · note d’avoir à recevoir
  - suggestion : `F5.10-bouton-nouvel-avoir-fournisseur` · Avoirs fournisseur · le bouton « Nouvel avoir fournisseur »

## `menu|HP H. Perrin Responsable de l’établissement Montreuil · Croi|produits` · 79 élément(s) · 79 page(s)
- motif : menu : plusieurs pages de la partie pour ce compte (états)
- premier : `N5.2-apres-premiere-vente` #19 « Produits »
  - suggestion : `N5.1-article-fabrique` · Nouvel article fabriqué
  - suggestion : `N5.1-article-fabrique-restauration` · Nouvel article fabriqué · établissement Restauration
  - suggestion : `N5.1-menu-sans-composant` · Nouvel article fabriqué · menu sans composant

## `menu|HP H. Perrin Responsable de l’établissement Montreuil · Croi|factures d’achat` · 54 élément(s) · 54 page(s)
- motif : menu : plusieurs pages de la partie pour ce compte (états)
- premier : `N5.1-article-fabrique` #22 « Factures d’achat »
  - suggestion : `E5.4-liste-achats` · Factures d’achat · nature, douane, TVA étrangère, facture à recevoir
  - suggestion : `E5.4-liste-achats-vide` · Factures d’achat · liste vide
  - suggestion : `E5.4-liste-achats-lecture-seule` · Factures d’achat · société suspendue, lecture seule

## `contenu|voir ach-mtr--|go` · 36 élément(s) · 8 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N5.4-douane` #46 « Voir ACH-MTR-2027-000089 »
  - suggestion : `N5.4-douane-avoir-deja` · Déclaration en douane · achat déjà visé par un avoir
  - suggestion : `N5.4-douane-lecture-seule` · Déclaration en douane · déjà saisie
  - suggestion : `N5.5-frais` · Rattacher une facture de frais
  - ailleurs : 04:E4.11-nouvelle-facture-d-achat-fournisseur, 04:E4.11-nouvelle-facture-d-achat-fournisseur-archive, 09:E9.6-factures-d-achat-origine

## `contenu|retourner ce produit|avfnew` · 33 élément(s) · 11 page(s)
- motif : résultat à nommer
- premier : `N5.5-frais` #35 « Retourner ce produit »
  - suggestion : `E5.1-liste-produits-menu-ouvert` (0.5) · Produits · menu « ⋯ » ouvert
  - suggestion : `E5.1-liste-produits-vide` (0.5) · Produits · liste vide
  - suggestion : `E5.2-fiche-produit-achats` (0.5) · Fiche d’un produit · onglet « Achats »

## `contenu|factures d’achat|go` · 32 élément(s) · 32 page(s)
- motif : route d'écran : plusieurs pages de la partie
- premier : `N5.5-frais` #33 « Factures d’achat »
  - suggestion : `N5.4-douane` · Déclaration en douane
  - suggestion : `N5.4-douane-avoir-deja` · Déclaration en douane · achat déjà visé par un avoir
  - suggestion : `N5.4-douane-lecture-seule` · Déclaration en douane · déjà saisie

## `contenu|retirer|` · 31 élément(s) · 19 page(s)
- motif : résultat à nommer
- premier : `E5.5-acquisition-ue` #35 « Retirer »

## `fenetre|fermer|` · 28 élément(s) · 26 page(s)
- motif : fermer la fenêtre : aucun fond identique unique, voir les pages proches
- premier : `N5.3-avoir-recherche` #43 « Fermer »
  - suggestion : `F5.10-bouton-nouvel-avoir-fournisseur` (0.977) · Avoirs fournisseur · le bouton « Nouvel avoir fournisseur »
  - suggestion : `E5.7-liste-avoirs-fournisseur` (0.624) · Avoirs fournisseur · nouvel avoir, note à recevoir, dates, sans retour
  - suggestion : `E5.4-liste-achats-vide` (0.515) · Factures d’achat · liste vide

## `contenu|retirer la ligne|ppx` · 27 élément(s) · 3 page(s)
- motif : résultat à nommer
- premier : `E5.9-prix-de-vente` #34 « Retirer la ligne 1 »
  - suggestion : `E5.1-liste-produits-menu-ouvert` (0.5) · Produits · menu « ⋯ » ouvert
  - suggestion : `E5.10-caisse-contributions-et-avertissements` (0.5) · Caisse · contributions comprises, vente sans stock, remise sous le prix d’achat
  - suggestion : `E5.2-fiche-produit-achats` (0.5) · Fiche d’un produit · onglet « Achats »

## `fenetre|annuler|` · 24 élément(s) · 24 page(s)
- motif : fermer la fenêtre : aucun fond identique unique, voir les pages proches
- premier : `N5.3-avoir-recherche` #44 « Annuler »
  - suggestion : `F5.10-bouton-nouvel-avoir-fournisseur` (0.977) · Avoirs fournisseur · le bouton « Nouvel avoir fournisseur »
  - suggestion : `E5.7-liste-avoirs-fournisseur` (0.624) · Avoirs fournisseur · nouvel avoir, note à recevoir, dates, sans retour
  - suggestion : `E5.4-liste-achats-vide` (0.515) · Factures d’achat · liste vide

## `contenu|annuler|achann` · 21 élément(s) · 21 page(s)
- motif : retour / annuler hors fenêtre : page d'où l'on vient
- premier : `E5.5-acquisition-ue` #39 « Annuler »
  - suggestion : `N5.1-modification-article-fabrique` (1.0) · Article fabriqué · modification et archivage

## `contenu|ajouter le lot|achlot` · 20 élément(s) · 20 page(s)
- motif : résultat à nommer
- premier : `E5.5-acquisition-ue` #37 « Ajouter le lot »

## `contenu|créer|` · 20 élément(s) · 20 page(s)
- motif : résultat à nommer
- premier : `E5.5-acquisition-ue` #38 « Créer »
  - suggestion : `E5.5-creer-produit` (1.0) · Nouvelle facture d’achat · créer un produit depuis une ligne

## `contenu|reprendre une commande|` · 18 élément(s) · 18 page(s)
- motif : résultat à nommer
- premier : `E5.5-acquisition-ue` #34 « Reprendre une commande »
  - suggestion : `N5.15-reprendre-une-commande` (1.0) · Reprendre une commande
  - suggestion : `N5.15-reprendre-une-commande-quantite-au-dessus` (1.0) · Reprendre une commande
  - suggestion : `N5.15-reprendre-une-commande-vide` (1.0) · Reprendre une commande

## `contenu|produits|go` · 15 élément(s) · 15 page(s)
- motif : route d'écran : plusieurs pages de la partie
- premier : `E5.2-fiche-produit-mouvements` #33 « Produits »
  - suggestion : `N5.1-article-fabrique` · Nouvel article fabriqué
  - suggestion : `N5.1-article-fabrique-restauration` · Nouvel article fabriqué · établissement Restauration
  - suggestion : `N5.1-menu-sans-composant` · Nouvel article fabriqué · menu sans composant

## `contenu|voir batterie externe mah|go` · 12 élément(s) · 9 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N5.8-etat-du-stock` #43 « Voir Batterie externe 10 000 mAh »
  - suggestion : `N5.1-article-fabrique` · Nouvel article fabriqué
  - suggestion : `N5.1-article-fabrique-restauration` · Nouvel article fabriqué · établissement Restauration
  - suggestion : `N5.1-menu-sans-composant` · Nouvel article fabriqué · menu sans composant
  - ailleurs : 03:E3.6-taux-a-une-date, 03:E3.6-taux-corse, 03:E3.6-taux-guyane-sans-champ

## `contenu|commandes|` · 11 élément(s) · 11 page(s)
- motif : résultat à nommer
- premier : `E5.4-liste-achats` #33 « Commandes »
  - suggestion : `N5.11-commandes` (1.0) · Commandes
  - suggestion : `N5.11-commandes-refus-vendeur` (1.0) · Commandes
  - suggestion : `N5.11-commandes-vide` (1.0) · Commandes

## `contenu|créer un avoir fournisseur|avfnew` · 11 élément(s) · 11 page(s)
- motif : résultat à nommer
- premier : `N5.5-frais` #34 « Créer un avoir fournisseur »
  - suggestion : `E5.6-modifier-un-achat-valide` (0.67) · Modifier la facture d’achat · PILIQI
  - suggestion : `E5.7-fiche-avoir-a-recevoir` (0.67) · Fiche d’un avoir fournisseur · note d’avoir à recevoir
  - suggestion : `E5.7-liste-avoirs-fournisseur` (0.67) · Avoirs fournisseur · nouvel avoir, note à recevoir, dates, sans retour

## `contenu|annuler|` · 10 élément(s) · 10 page(s)
- motif : retour / annuler hors fenêtre : page d'où l'on vient
- premier : `N5.1-article-fabrique` #36 « Annuler »
  - suggestion : `N5.1-modification-article-fabrique` (1.0) · Article fabriqué · modification et archivage

## `contenu|modifier batterie externe mah|go` · 10 élément(s) · 8 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N5.8-etat-du-stock` #44 « Modifier Batterie externe 10 000 mAh »
  - suggestion : `N5.1-article-fabrique` · Nouvel article fabriqué
  - suggestion : `N5.1-article-fabrique-restauration` · Nouvel article fabriqué · établissement Restauration
  - suggestion : `N5.1-menu-sans-composant` · Nouvel article fabriqué · menu sans composant
  - ailleurs : 03:E3.6-taux-a-une-date, 03:E3.6-taux-corse, 03:E3.6-taux-guyane-sans-champ

## `contenu|enregistrer|` · 9 élément(s) · 9 page(s)
- motif : résultat à nommer
- premier : `N5.1-article-fabrique` #35 « Enregistrer »
  - suggestion : `N5.1-modification-article-fabrique` (1.0) · Article fabriqué · modification et archivage

## `contenu|voir les chiffres|grvoir` · 9 élément(s) · 3 page(s)
- motif : résultat à nommer
- premier : `N5.9-carte-achats-a-verifier` #31 « Voir les chiffres »
  - suggestion : `F5.19-numero-d-inventaire` (1.0) · Inventaire d’ouverture · numéro sur six chiffres

## `contenu||go` · 9 élément(s) · 3 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N5.9-carte-achats-a-verifier` #43 « 10 »

## `contenu|nouveau produit n|go` · 8 élément(s) · 8 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N5.8-etat-du-stock` #33 « Nouveau produit N »
  - suggestion : `N5.1-article-fabrique` · Nouvel article fabriqué
  - suggestion : `N5.1-article-fabrique-restauration` · Nouvel article fabriqué · établissement Restauration
  - suggestion : `N5.1-menu-sans-composant` · Nouvel article fabriqué · menu sans composant
  - ailleurs : 03:E3.6-taux-a-une-date, 03:E3.6-taux-corse, 03:E3.6-taux-guyane-sans-champ

## `contenu|nouvelle facture d’achat n|go` · 8 élément(s) · 8 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N5.4-douane` #33 « Nouvelle facture d’achat N »
  - suggestion : `N5.4-douane-avoir-deja` · Déclaration en douane · achat déjà visé par un avoir
  - suggestion : `N5.4-douane-lecture-seule` · Déclaration en douane · déjà saisie
  - suggestion : `N5.5-frais` · Rattacher une facture de frais
  - ailleurs : 04:E4.11-nouvelle-facture-d-achat-fournisseur, 04:E4.11-nouvelle-facture-d-achat-fournisseur-archive, 09:E9.6-factures-d-achat-origine

## `contenu|voir avf-mtr--|go` · 8 élément(s) · 6 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N5.3-avoir-recherche` #42 « Voir AVF-MTR-2027-000008 »
  - suggestion : `N5.3-aucune-facture` · Nouvel avoir fournisseur · aucune facture
  - suggestion : `N5.3-avoir-avec-retour` · Nouvel avoir fournisseur · avec retour
  - suggestion : `N5.3-avoir-sans-retour` · Nouvel avoir fournisseur · sans retour
  - ailleurs : 20:E20.3-fiche-avoir-fournisseur-piece-et-documents-joints, 26:E26.5-liste-avf-telephone, 26:N26.20-avoirs-fournisseur-panneau-etablissement-vue-fon

## `contenu|voir carte microsd go|go` · 8 élément(s) · 8 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N5.8-etat-du-stock` #47 « Voir Carte microSD 128 Go »
  - suggestion : `N5.1-article-fabrique` · Nouvel article fabriqué
  - suggestion : `N5.1-article-fabrique-restauration` · Nouvel article fabriqué · établissement Restauration
  - suggestion : `N5.1-menu-sans-composant` · Nouvel article fabriqué · menu sans composant
  - ailleurs : 03:E3.6-taux-a-une-date, 03:E3.6-taux-corse, 03:E3.6-taux-guyane-sans-champ

## `contenu|voir chargeur usb-c w|go` · 8 élément(s) · 8 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N5.8-etat-du-stock` #49 « Voir Chargeur USB-C 20 W »
  - suggestion : `N5.1-article-fabrique` · Nouvel article fabriqué
  - suggestion : `N5.1-article-fabrique-restauration` · Nouvel article fabriqué · établissement Restauration
  - suggestion : `N5.1-menu-sans-composant` · Nouvel article fabriqué · menu sans composant
  - ailleurs : 03:E3.6-taux-a-une-date, 03:E3.6-taux-corse, 03:E3.6-taux-guyane-sans-champ

## `contenu|voir coque silicone iphone|go` · 8 élément(s) · 8 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N5.8-etat-du-stock` #51 « Voir Coque silicone iPhone 15 »
  - suggestion : `N5.1-article-fabrique` · Nouvel article fabriqué
  - suggestion : `N5.1-article-fabrique-restauration` · Nouvel article fabriqué · établissement Restauration
  - suggestion : `N5.1-menu-sans-composant` · Nouvel article fabriqué · menu sans composant
  - ailleurs : 03:E3.6-taux-a-une-date, 03:E3.6-taux-corse, 03:E3.6-taux-guyane-sans-champ

## `contenu|voir câble usb-c m|go` · 8 élément(s) · 8 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N5.8-etat-du-stock` #45 « Voir Câble USB-C 1 m »
  - suggestion : `N5.1-article-fabrique` · Nouvel article fabriqué
  - suggestion : `N5.1-article-fabrique-restauration` · Nouvel article fabriqué · établissement Restauration
  - suggestion : `N5.1-menu-sans-composant` · Nouvel article fabriqué · menu sans composant
  - ailleurs : 03:E3.6-taux-a-une-date, 03:E3.6-taux-corse, 03:E3.6-taux-guyane-sans-champ

## `contenu|voir le brouillon|go` · 8 élément(s) · 8 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N5.4-douane` #45 « Voir le brouillon »
  - suggestion : `N5.4-douane-avoir-deja` · Déclaration en douane · achat déjà visé par un avoir
  - suggestion : `N5.4-douane-lecture-seule` · Déclaration en douane · déjà saisie
  - suggestion : `N5.5-frais` · Rattacher une facture de frais
  - ailleurs : 04:E4.11-nouvelle-facture-d-achat-fournisseur, 04:E4.11-nouvelle-facture-d-achat-fournisseur-archive, 09:E9.6-factures-d-achat-origine

## `contenu|voir smartphone galaxy ago|go` · 8 élément(s) · 8 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N5.8-etat-du-stock` #55 « Voir Smartphone Galaxy A15 128 Go »
  - suggestion : `N5.1-article-fabrique` · Nouvel article fabriqué
  - suggestion : `N5.1-article-fabrique-restauration` · Nouvel article fabriqué · établissement Restauration
  - suggestion : `N5.1-menu-sans-composant` · Nouvel article fabriqué · menu sans composant
  - ailleurs : 03:E3.6-taux-a-une-date, 03:E3.6-taux-corse, 03:E3.6-taux-guyane-sans-champ

## `contenu|voir smartphone redmi note|go` · 8 élément(s) · 8 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N5.8-etat-du-stock` #57 « Voir Smartphone Redmi Note 13 »
  - suggestion : `N5.1-article-fabrique` · Nouvel article fabriqué
  - suggestion : `N5.1-article-fabrique-restauration` · Nouvel article fabriqué · établissement Restauration
  - suggestion : `N5.1-menu-sans-composant` · Nouvel article fabriqué · menu sans composant
  - ailleurs : 03:E3.6-taux-a-une-date, 03:E3.6-taux-corse, 03:E3.6-taux-guyane-sans-champ

## `contenu|voir support voiture magnétique|go` · 8 élément(s) · 8 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N5.8-etat-du-stock` #59 « Voir Support voiture magnétique »
  - suggestion : `N5.1-article-fabrique` · Nouvel article fabriqué
  - suggestion : `N5.1-article-fabrique-restauration` · Nouvel article fabriqué · établissement Restauration
  - suggestion : `N5.1-menu-sans-composant` · Nouvel article fabriqué · menu sans composant
  - ailleurs : 03:E3.6-taux-a-une-date, 03:E3.6-taux-corse, 03:E3.6-taux-guyane-sans-champ

## `contenu|voir verre trempé iphone|go` · 8 élément(s) · 8 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N5.8-etat-du-stock` #61 « Voir Verre trempé iPhone 15 »
  - suggestion : `N5.1-article-fabrique` · Nouvel article fabriqué
  - suggestion : `N5.1-article-fabrique-restauration` · Nouvel article fabriqué · établissement Restauration
  - suggestion : `N5.1-menu-sans-composant` · Nouvel article fabriqué · menu sans composant
  - ailleurs : 03:E3.6-taux-a-une-date, 03:E3.6-taux-corse, 03:E3.6-taux-guyane-sans-champ

## `contenu|voir écouteurs bluetooth|go` · 8 élément(s) · 8 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N5.8-etat-du-stock` #53 « Voir Écouteurs Bluetooth »
  - suggestion : `N5.1-article-fabrique` · Nouvel article fabriqué
  - suggestion : `N5.1-article-fabrique-restauration` · Nouvel article fabriqué · établissement Restauration
  - suggestion : `N5.1-menu-sans-composant` · Nouvel article fabriqué · menu sans composant
  - ailleurs : 03:E3.6-taux-a-une-date, 03:E3.6-taux-corse, 03:E3.6-taux-guyane-sans-champ

## `contenu|annuler|go` · 7 élément(s) · 7 page(s)
- motif : retour / annuler hors fenêtre : page d'où l'on vient
- premier : `E5.3-modification-produit` #35 « Annuler »
  - suggestion : `N5.1-modification-article-fabrique` (1.0) · Article fabriqué · modification et archivage

## `contenu|enregistrer le brouillon|` · 7 élément(s) · 7 page(s)
- motif : résultat à nommer
- premier : `N5.2-inventaire-saisie` #33 « Enregistrer le brouillon »
  - suggestion : `E5.5-doublon-averti` (0.5) · Nouvelle facture d’achat · doublon probable, avertissement
  - suggestion : `E5.6-fiche-achat-brouillon` (0.5) · Facture d’achat (brouillon) · PILIQI
  - suggestion : `F5.18-brouillon-chez-un-grossiste` (0.5) · Factures d’achat · un brouillon chez un grossiste

## `contenu|modifier carte microsd go|go` · 7 élément(s) · 7 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N5.8-etat-du-stock` #48 « Modifier Carte microSD 128 Go »
  - suggestion : `N5.1-article-fabrique` · Nouvel article fabriqué
  - suggestion : `N5.1-article-fabrique-restauration` · Nouvel article fabriqué · établissement Restauration
  - suggestion : `N5.1-menu-sans-composant` · Nouvel article fabriqué · menu sans composant
  - ailleurs : 03:E3.6-taux-a-une-date, 03:E3.6-taux-corse, 03:E3.6-taux-guyane-sans-champ

## `contenu|modifier chargeur usb-c w|go` · 7 élément(s) · 7 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N5.8-etat-du-stock` #50 « Modifier Chargeur USB-C 20 W »
  - suggestion : `N5.1-article-fabrique` · Nouvel article fabriqué
  - suggestion : `N5.1-article-fabrique-restauration` · Nouvel article fabriqué · établissement Restauration
  - suggestion : `N5.1-menu-sans-composant` · Nouvel article fabriqué · menu sans composant
  - ailleurs : 03:E3.6-taux-a-une-date, 03:E3.6-taux-corse, 03:E3.6-taux-guyane-sans-champ

## `contenu|modifier coque silicone iphone|go` · 7 élément(s) · 7 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N5.8-etat-du-stock` #52 « Modifier Coque silicone iPhone 15 »
  - suggestion : `N5.1-article-fabrique` · Nouvel article fabriqué
  - suggestion : `N5.1-article-fabrique-restauration` · Nouvel article fabriqué · établissement Restauration
  - suggestion : `N5.1-menu-sans-composant` · Nouvel article fabriqué · menu sans composant
  - ailleurs : 03:E3.6-taux-a-une-date, 03:E3.6-taux-corse, 03:E3.6-taux-guyane-sans-champ

## `contenu|modifier câble usb-c m|go` · 7 élément(s) · 7 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N5.8-etat-du-stock` #46 « Modifier Câble USB-C 1 m »
  - suggestion : `N5.1-article-fabrique` · Nouvel article fabriqué
  - suggestion : `N5.1-article-fabrique-restauration` · Nouvel article fabriqué · établissement Restauration
  - suggestion : `N5.1-menu-sans-composant` · Nouvel article fabriqué · menu sans composant
  - ailleurs : 03:E3.6-taux-a-une-date, 03:E3.6-taux-corse, 03:E3.6-taux-guyane-sans-champ

## `contenu|modifier smartphone galaxy ago|go` · 7 élément(s) · 7 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N5.8-etat-du-stock` #56 « Modifier Smartphone Galaxy A15 128 Go »
  - suggestion : `N5.1-article-fabrique` · Nouvel article fabriqué
  - suggestion : `N5.1-article-fabrique-restauration` · Nouvel article fabriqué · établissement Restauration
  - suggestion : `N5.1-menu-sans-composant` · Nouvel article fabriqué · menu sans composant
  - ailleurs : 03:E3.6-taux-a-une-date, 03:E3.6-taux-corse, 03:E3.6-taux-guyane-sans-champ

## `contenu|modifier smartphone redmi note|go` · 7 élément(s) · 7 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N5.8-etat-du-stock` #58 « Modifier Smartphone Redmi Note 13 »
  - suggestion : `N5.1-article-fabrique` · Nouvel article fabriqué
  - suggestion : `N5.1-article-fabrique-restauration` · Nouvel article fabriqué · établissement Restauration
  - suggestion : `N5.1-menu-sans-composant` · Nouvel article fabriqué · menu sans composant
  - ailleurs : 03:E3.6-taux-a-une-date, 03:E3.6-taux-corse, 03:E3.6-taux-guyane-sans-champ

## `contenu|modifier support voiture magnétique|go` · 7 élément(s) · 7 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N5.8-etat-du-stock` #60 « Modifier Support voiture magnétique »
  - suggestion : `N5.1-article-fabrique` · Nouvel article fabriqué
  - suggestion : `N5.1-article-fabrique-restauration` · Nouvel article fabriqué · établissement Restauration
  - suggestion : `N5.1-menu-sans-composant` · Nouvel article fabriqué · menu sans composant
  - ailleurs : 03:E3.6-taux-a-une-date, 03:E3.6-taux-corse, 03:E3.6-taux-guyane-sans-champ

## `contenu|modifier verre trempé iphone|go` · 7 élément(s) · 7 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N5.8-etat-du-stock` #62 « Modifier Verre trempé iPhone 15 »
  - suggestion : `N5.1-article-fabrique` · Nouvel article fabriqué
  - suggestion : `N5.1-article-fabrique-restauration` · Nouvel article fabriqué · établissement Restauration
  - suggestion : `N5.1-menu-sans-composant` · Nouvel article fabriqué · menu sans composant
  - ailleurs : 03:E3.6-taux-a-une-date, 03:E3.6-taux-corse, 03:E3.6-taux-guyane-sans-champ

## `contenu|modifier écouteurs bluetooth|go` · 7 élément(s) · 7 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N5.8-etat-du-stock` #54 « Modifier Écouteurs Bluetooth »
  - suggestion : `N5.1-article-fabrique` · Nouvel article fabriqué
  - suggestion : `N5.1-article-fabrique-restauration` · Nouvel article fabriqué · établissement Restauration
  - suggestion : `N5.1-menu-sans-composant` · Nouvel article fabriqué · menu sans composant
  - ailleurs : 03:E3.6-taux-a-une-date, 03:E3.6-taux-corse, 03:E3.6-taux-guyane-sans-champ

## `contenu|modifier|go` · 7 élément(s) · 7 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E5.2-fiche-produit-mouvements` #34 « Modifier »
  - suggestion : `N5.1-article-fabrique` · Nouvel article fabriqué
  - suggestion : `N5.1-article-fabrique-restauration` · Nouvel article fabriqué · établissement Restauration
  - suggestion : `N5.1-menu-sans-composant` · Nouvel article fabriqué · menu sans composant
  - ailleurs : 03:E3.6-taux-a-une-date, 03:E3.6-taux-corse, 03:E3.6-taux-guyane-sans-champ

## `contenu|sauvegarder les modifications|` · 7 élément(s) · 7 page(s)
- motif : résultat à nommer
- premier : `E5.3-modification-produit` #34 « Sauvegarder les modifications »

## `contenu|voir|go` · 7 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E5.11-tableau-de-bord-stock-a-surveiller` #45 « Voir »
  - ailleurs : 04:E4.10-creer-facture-adresse-et-reference, 04:E4.10-creer-facture-adresse-manquante, 04:E4.10-creer-facture-entite-publique

## `contenu|ach-mtr--|go` · 6 élément(s) · 6 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N5.7-note-davoir` #34 « ACH-MTR-2027-000086 »
  - suggestion : `N5.4-douane` · Déclaration en douane
  - suggestion : `N5.4-douane-avoir-deja` · Déclaration en douane · achat déjà visé par un avoir
  - suggestion : `N5.4-douane-lecture-seule` · Déclaration en douane · déjà saisie
  - ailleurs : 04:E4.11-nouvelle-facture-d-achat-fournisseur, 04:E4.11-nouvelle-facture-d-achat-fournisseur-archive, 09:E9.6-factures-d-achat-origine

## `contenu|avoirs fournisseur|go` · 6 élément(s) · 6 page(s)
- motif : route d'écran : plusieurs pages de la partie
- premier : `N5.7-note-davoir` #33 « Avoirs fournisseur »
  - suggestion : `N5.3-avoir-recherche` · Nouvel avoir fournisseur · choisir la facture
  - suggestion : `N5.3-aucune-facture` · Nouvel avoir fournisseur · aucune facture
  - suggestion : `N5.3-avoir-avec-retour` · Nouvel avoir fournisseur · avec retour

## `contenu|envoyer la commande|` · 6 élément(s) · 6 page(s)
- motif : résultat à nommer
- premier : `N5.12-nouvelle-commande` #37 « Envoyer la commande »
  - suggestion : `N5.12-nouvelle-commande-refus-sans-fournisseur` (0.5) · Nouvelle commande
  - suggestion : `N5.12-nouvelle-commande-vide` (0.5) · Nouvelle commande
  - suggestion : `N5.14-commande` (0.5) · Commande BC-MTR-2027-000001

## `contenu|joindre la pièce|achpiece` · 6 élément(s) · 6 page(s)
- motif : résultat à nommer
- premier : `E5.6-fiche-achat` #38 « Joindre la pièce »
  - suggestion : `E5.6-joindre-la-facture` (1.0) · Joindre la facture d’un achat reçu avant elle
  - suggestion : `E5.12-telecharger-pieces-originales` (0.5) · Télécharger les documents · pièces originales des fournisseurs
  - suggestion : `E5.6-fiche-achat-a-recevoir` (0.5) · Fiche d’une facture d’achat · facture à recevoir

## `contenu|nouvel article fabriqué|` · 6 élément(s) · 5 page(s)
- motif : résultat à nommer
- premier : `E5.1-liste-produits` #33 « Nouvel article fabriqué »
  - suggestion : `F5.1-liste-nouvel-article-fabrique` (1.0) · Produits · « Nouvel article fabriqué » à la place de « Nouveau produit »
  - suggestion : `N5.1-article-fabrique` (1.0) · Nouvel article fabriqué
  - suggestion : `N5.1-article-fabrique-restauration` (1.0) · Nouvel article fabriqué · établissement Restauration

## `contenu|rattacher des frais|` · 6 élément(s) · 6 page(s)
- motif : résultat à nommer
- premier : `E5.6-fiche-achat` #34 « Rattacher des frais »
  - suggestion : `N5.5-frais` (1.0) · Rattacher une facture de frais
  - suggestion : `N5.5-frais-deja-rattachee` (1.0) · Rattacher une facture de frais · déjà rattachée
  - suggestion : `E5.6-fiche-achat-frais` (0.5) · Fiche d’une facture d’achat · frais rattachés et coût d’entrée

## `contenu|tk-mtr--|go` · 6 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E5.11-tableau-de-bord-stock-a-surveiller` #55 « TK-MTR-2027-008192 »
  - ailleurs : 04:E4.10-creer-facture-adresse-et-reference, 04:E4.10-creer-facture-adresse-manquante, 04:E4.10-creer-facture-entite-publique

## `contenu|noter le paiement|` · 5 élément(s) · 5 page(s)
- motif : résultat à nommer
- premier : `E5.6-fiche-achat` #36 « Noter le paiement »
  - suggestion : `N5.10-noter-le-paiement` (1.0) · Noter le paiement
  - suggestion : `N5.10-noter-le-paiement-apres` (1.0) · Facture d’achat · paiement noté
  - suggestion : `N5.10-noter-le-paiement-refus-date` (1.0) · Noter le paiement

## `contenu|produits|` · 5 élément(s) · 5 page(s)
- motif : résultat à nommer
- premier : `N5.1-article-fabrique` #32 « Produits »
  - suggestion : `E5.1-liste-produits` (1.0) · Produits · archivés, type, prix à revoir et dernière vente
  - suggestion : `E5.1-liste-produits-archives` (1.0) · Produits · filtre « Archivés »
  - suggestion : `E5.1-liste-produits-lecture-seule` (1.0) · Produits · société suspendue, lecture seule

## `contenu|proposer depuis le stock bas|` · 5 élément(s) · 5 page(s)
- motif : résultat à nommer
- premier : `N5.12-nouvelle-commande` #34 « Proposer depuis le stock bas »
  - suggestion : `N5.13-proposer-depuis-le-stock-bas` (1.0) · Proposer depuis le stock bas
  - suggestion : `N5.13-proposer-depuis-le-stock-bas-vide` (1.0) · Proposer depuis le stock bas
  - suggestion : `E5.1-liste-produits` (0.33) · Produits · archivés, type, prix à revoir et dernière vente

## `contenu|rattacher à un modèle|` · 5 élément(s) · 5 page(s)
- motif : résultat à nommer
- premier : `E5.2-fiche-produit-mouvements` #35 « Rattacher à un modèle »
  - suggestion : `N5.2-rattacher-fiche-produit-modele-declinaisons` (1.0) · Produit · rattacher à un modèle
  - suggestion : `N5.2-rattacher-fiche-produit-modele-declinaisons-apres` (1.0) · Produit · fiche rattachée
  - suggestion : `E5.6-fiche-achat` (0.5) · Fiche d’une facture d’achat · identité figée, retours, modification grisée

## `contenu|état du stock à une date|` · 5 élément(s) · 5 page(s)
- motif : résultat à nommer
- premier : `E5.1-liste-produits` #37 « État du stock à une date »
  - suggestion : `E5.1-liste-produits-menu-ouvert` (1.0) · Produits · menu « ⋯ » ouvert
  - suggestion : `E5.12-telecharger-etat-du-stock` (1.0) · Télécharger les documents · état du stock à une date
  - suggestion : `E5.14-stock-et-occasions-valeur-du-stock` (1.0) · Stock et occasions · valeur du stock par établissement

## `fenetre|enregistrer la note|` · 5 élément(s) · 5 page(s)
- motif : résultat à nommer
- premier : `N5.7-note-davoir` #37 « Enregistrer la note »
  - suggestion : `E5.7-fiche-avoir-a-recevoir` (0.5) · Fiche d’un avoir fournisseur · note d’avoir à recevoir
  - suggestion : `E5.7-liste-avoirs-fournisseur` (0.5) · Avoirs fournisseur · nouvel avoir, note à recevoir, dates, sans retour
  - suggestion : `F5.8-avoir-numero-facultatif` (0.5) · Nouvel avoir fournisseur · numéro de la note facultatif

## `contenu|afficher|go` · 4 élément(s) · 4 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E5.8-liste-inventaires` #34 « Afficher »
  - suggestion : `N5.2-inventaire-saisie` · Nouvel inventaire d’ouverture · saisie
  - suggestion : `N5.2-inventaire-validation` · Nouvel inventaire d’ouverture · validation
  - suggestion : `N5.2-apres-premiere-vente` · Inventaire d’ouverture · après la première vente
  - ailleurs : 19:E19.4-apres-premiere-vente, 19:E19.4-inventaire-saisie, 19:E19.4-liste-inventaires-apres-vente

## `contenu|ce mois|dlracc` · 4 élément(s) · 4 page(s)
- motif : résultat à nommer
- premier : `E5.12-telecharger-etat-du-stock` #34 « Ce mois »
  - suggestion : `E5.6-joindre-la-facture` (1.0) · Joindre la facture d’un achat reçu avant elle
  - suggestion : `N5.7-note-mois-declare` (1.0) · Noter la note d’avoir · mois déjà déclaré

## `contenu|déconnexion|umout` · 4 élément(s) · 4 page(s)
- motif : résultat à nommer
- premier : `N5.9-carte-achats-a-verifier` #19 « Déconnexion »

## `contenu|essayer le barème|ppessayer` · 4 élément(s) · 4 page(s)
- motif : résultat à nommer
- premier : `E5.9-prix-de-vente` #46 « Essayer le barème »
  - suggestion : `E5.9-essai-arrondi-au-dessus` (1.0) · Prix de vente · l’essai arrondit au-dessus du seuil
  - suggestion : `E5.5-creer-produit` (0.5) · Nouvelle facture d’achat · créer un produit depuis une ligne
  - suggestion : `E5.5-creer-produit-prix-impose` (0.5) · Nouvelle facture d’achat · produit à prix imposé

## `contenu|exercice en cours|dlracc` · 4 élément(s) · 4 page(s)
- motif : résultat à nommer
- premier : `E5.12-telecharger-etat-du-stock` #38 « Exercice en cours »
  - suggestion : `E5.6-joindre-la-facture` (0.5) · Joindre la facture d’un achat reçu avant elle
  - suggestion : `N5.7-note-mois-declare` (0.5) · Noter la note d’avoir · mois déjà déclaré

## `contenu|exercice précédent|dlracc` · 4 élément(s) · 4 page(s)
- motif : résultat à nommer
- premier : `E5.12-telecharger-etat-du-stock` #39 « Exercice précédent »

## `contenu|exporter (csv ou excel)|` · 4 élément(s) · 4 page(s)
- motif : résultat à nommer
- premier : `E5.1-liste-produits` #36 « Exporter (CSV ou Excel) »
  - suggestion : `E5.1-liste-produits-menu-ouvert` (0.5) · Produits · menu « ⋯ » ouvert

## `contenu|importer|` · 4 élément(s) · 4 page(s)
- motif : résultat à nommer
- premier : `E5.1-liste-produits` #34 « Importer »

## `contenu|mois dernier|dlracc` · 4 élément(s) · 4 page(s)
- motif : résultat à nommer
- premier : `E5.12-telecharger-etat-du-stock` #35 « Mois dernier »
  - suggestion : `E5.6-joindre-la-facture` (0.5) · Joindre la facture d’un achat reçu avant elle
  - suggestion : `N5.7-note-mois-declare` (0.5) · Noter la note d’avoir · mois déjà déclaré

## `contenu|page suivante|dlpage` · 4 élément(s) · 4 page(s)
- motif : résultat à nommer
- premier : `E5.12-telecharger-etat-du-stock` #43 « Page suivante »

## `contenu|tout sélectionner|dltout` · 4 élément(s) · 4 page(s)
- motif : résultat à nommer
- premier : `E5.12-telecharger-etat-du-stock` #40 « Tout sélectionner »

## `contenu|trimestre dernier|dlracc` · 4 élément(s) · 4 page(s)
- motif : résultat à nommer
- premier : `E5.12-telecharger-etat-du-stock` #37 « Trimestre dernier »

## `contenu|trimestre en cours|dlracc` · 4 élément(s) · 4 page(s)
- motif : résultat à nommer
- premier : `E5.12-telecharger-etat-du-stock` #36 « Trimestre en cours »
  - suggestion : `E5.6-joindre-la-facture` (0.5) · Joindre la facture d’un achat reçu avant elle
  - suggestion : `N5.7-note-mois-declare` (0.5) · Noter la note d’avoir · mois déjà déclaré

## `fenetre|ouvrir|` · 4 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N5.9-achats-a-verifier-liste` #50 « Ouvrir »

## `contenu|ajouter une ligne|ppadd` · 3 élément(s) · 3 page(s)
- motif : résultat à nommer
- premier : `E5.9-prix-de-vente` #33 « Ajouter une ligne »
  - suggestion : `E5.1-liste-produits-menu-ouvert` (0.5) · Produits · menu « ⋯ » ouvert
  - suggestion : `E5.10-caisse-contributions-et-avertissements` (0.5) · Caisse · contributions comprises, vente sans stock, remise sous le prix d’achat
  - suggestion : `E5.2-fiche-produit-achats` (0.5) · Fiche d’un produit · onglet « Achats »

## `contenu|annuler la nomination|m1nomannuler` · 3 élément(s) · 3 page(s)
- motif : résultat à nommer
- premier : `N5.9-carte-achats-a-verifier` #22 « Annuler la nomination »
  - suggestion : `N5.1-modification-article-fabrique` (0.5) · Article fabriqué · modification et archivage

## `contenu|brouillons de facture · devis qui expire · achat à valider · pièce du fournisseur manquante · produit en stock bas · avoirs non utilisés ()|go` · 3 élément(s) · 3 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N5.9-carte-achats-a-verifier` #44 « 2 brouillons de facture · 1 devis qui expire · 1 achat à valider · 1 pièce du fournisseur manquante · 1 produit en stock bas · 3 avoirs non utilisés (251,80 €) »
  - suggestion : `E5.11-tableau-de-bord-stock-a-surveiller` · Tableau de bord · stock à surveiller et valeur du stock
  - ailleurs : 09-exemples:N9.8-ecran-rr-rennes-renovation-mobile-express-rrn-me, 11:E11.1-ajouter-un-graphique, 11:E11.1-graphiques-detail-d-un-mois

## `contenu|cabinet exemple|go` · 3 élément(s) · 3 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `N5.9-carte-achats-a-verifier` #42 « Cabinet Exemple »

## `contenu|dernière vente ↕|` · 3 élément(s) · 3 page(s)
- motif : résultat à nommer
- premier : `E5.1-liste-produits` #48 « Dernière vente ↕ »
  - suggestion : `E5.1-liste-produits-sans-valeur` (1.0) · Produits · compte sans la valeur du stock
  - suggestion : `E5.10-caisse-contributions-et-avertissements` (0.5) · Caisse · contributions comprises, vente sans stock, remise sous le prix d’achat
  - suggestion : `E5.2-fiche-produit-prix` (0.5) · Fiche d’un produit · onglet « Prix »

## `contenu|garder|m1nomgarder` · 3 élément(s) · 3 page(s)
- motif : résultat à nommer
- premier : `N5.9-carte-achats-a-verifier` #23 « Garder »

## `contenu|inventaire d’ouverture|` · 3 élément(s) · 3 page(s)
- motif : résultat à nommer
- premier : `N5.2-inventaire-saisie` #32 « Inventaire d’ouverture »
  - suggestion : `E5.1-liste-produits-vide` (1.0) · Produits · liste vide
  - suggestion : `E5.8-liste-inventaires` (1.0) · Inventaire d’ouverture · date du comptage
  - suggestion : `F5.11-inventaire-bouton-actif` (1.0) · Inventaire d’ouverture · bouton actif jusqu’à la première vente

## `contenu|nouvelle commande|` · 3 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `N5.11-commandes` #33 « Nouvelle commande »
  - suggestion : `N5.12-nouvelle-commande` (1.0) · Nouvelle commande
  - suggestion : `N5.12-nouvelle-commande-refus-sans-fournisseur` (1.0) · Nouvelle commande
  - suggestion : `N5.12-nouvelle-commande-vide` (1.0) · Nouvelle commande

## `contenu|retirer le mot-clé coque|` · 3 élément(s) · 3 page(s)
- motif : résultat à nommer
- premier : `E5.9-prix-de-vente` #35 « Retirer le mot-clé coque »

## `contenu|retirer le mot-clé montre|` · 3 élément(s) · 3 page(s)
- motif : résultat à nommer
- premier : `E5.9-prix-de-vente` #41 « Retirer le mot-clé montre »
  - suggestion : `N5.9-carte-achats-a-verifier` (0.5) · Tableau de bord de la société · carte « Achats à vérifier »

## `contenu|retirer le mot-clé étui|` · 3 élément(s) · 3 page(s)
- motif : résultat à nommer
- premier : `E5.9-prix-de-vente` #36 « Retirer le mot-clé étui »

## `contenu|télécharger l’état du stock|` · 3 élément(s) · 3 page(s)
- motif : résultat à nommer
- premier : `E5.12-telecharger-etat-du-stock` #33 « Télécharger l’état du stock »
  - suggestion : `E5.12-pdf-etat-du-stock` (1.0) · Télécharger les documents · PDF de l’état du stock
  - suggestion : `N5.8-etat-du-stock-aucun-stock` (1.0) · État du stock à une date · aucun stock
  - suggestion : `N5.8-etat-du-stock-date-a-venir` (1.0) · État du stock à une date · date à venir

## `contenu|voir la liste|` · 3 élément(s) · 3 page(s)
- motif : résultat à nommer
- premier : `N5.9-carte-achats-a-verifier` #20 « Voir la liste »

## `fenetre|c’est vérifié|` · 3 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `N5.9-achats-a-verifier-liste` #52 « C’est vérifié »
  - suggestion : `N5.9-achats-a-verifier-cest-verifie` (1.0) · Achats à vérifier · « C’est vérifié »

## `fenetre|noter le paiement|` · 3 élément(s) · 3 page(s)
- motif : résultat à nommer
- premier : `N5.10-noter-le-paiement` #45 « Noter le paiement »
  - suggestion : `N5.10-noter-le-paiement-apres` (1.0) · Facture d’achat · paiement noté
  - suggestion : `N5.10-noter-le-paiement-refus-date` (1.0) · Noter le paiement
  - suggestion : `N5.10-noter-le-paiement-vide` (1.0) · Noter le paiement

## `fenetre|reprendre la commande|` · 3 élément(s) · 3 page(s)
- motif : résultat à nommer
- premier : `N5.5-reprise-commande-fournisseur-dans-saisie-facture` #42 « Reprendre la commande »
  - suggestion : `N5.15-reprendre-une-commande` (1.0) · Reprendre une commande
  - suggestion : `N5.15-reprendre-une-commande-quantite-au-dessus` (1.0) · Reprendre une commande
  - suggestion : `N5.15-reprendre-une-commande-vide` (1.0) · Reprendre une commande

## `fenetre|émettre l’avoir|` · 3 élément(s) · 3 page(s)
- motif : résultat à nommer
- premier : `N5.3-avoir-avec-retour` #46 « Émettre l’avoir »
  - suggestion : `E5.6-modifier-un-achat-valide` (0.5) · Modifier la facture d’achat · PILIQI
  - suggestion : `E5.7-fiche-avoir-a-recevoir` (0.5) · Fiche d’un avoir fournisseur · note d’avoir à recevoir
  - suggestion : `E5.7-liste-avoirs-fournisseur` (0.5) · Avoirs fournisseur · nouvel avoir, note à recevoir, dates, sans retour

## `contenu|ajouter un composant|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `N5.1-article-fabrique-restauration` #35 « Ajouter un composant »
  - suggestion : `N5.1-menu-sans-composant` (0.5) · Nouvel article fabriqué · menu sans composant

## `contenu|ajouter un produit|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `N5.2-inventaire-saisie` #36 « Ajouter un produit »
  - suggestion : `E5.1-liste-produits-menu-ouvert` (0.5) · Produits · menu « ⋯ » ouvert
  - suggestion : `E5.1-liste-produits-vide` (0.5) · Produits · liste vide
  - suggestion : `E5.2-fiche-produit-achats` (0.5) · Fiche d’un produit · onglet « Achats »

## `contenu|annuler la commande|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `N5.14-commande` #35 « Annuler la commande »
  - suggestion : `N5.1-modification-article-fabrique` (0.5) · Article fabriqué · modification et archivage
  - suggestion : `N5.12-nouvelle-commande` (0.5) · Nouvelle commande
  - suggestion : `N5.12-nouvelle-commande-refus-sans-fournisseur` (0.5) · Nouvelle commande

## `contenu|joindre la facture|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `E5.6-fiche-achat-a-recevoir` #34 « Joindre la facture »
  - suggestion : `E5.6-joindre-la-facture` (1.0) · Joindre la facture d’un achat reçu avant elle
  - suggestion : `E5.12-telecharger-pieces-originales` (0.5) · Télécharger les documents · pièces originales des fournisseurs
  - suggestion : `E5.13-achats-et-depenses-factures-d-achat` (0.5) · Achats et dépenses · factures d’achat de marchandises et « Achats à vérifier »

## `contenu|modifier|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `E5.6-fiche-achat-brouillon` #34 « Modifier »
  - suggestion : `E5.3-modification-produit` (1.0) · Modifier un produit · contributions, denrée, prix imposé
  - suggestion : `E5.3-modification-produit-denree` (1.0) · Modifier un produit · denrée alimentaire et prix imposé
  - suggestion : `E5.3-modification-produit-sous-le-seuil` (1.0) · Modifier un produit · prix sous le seuil de revente à perte

## `contenu|mouvements|` · 2 élément(s) · 2 page(s)
- motif : onglet ou filtre : plusieurs pages le montrent courant
- premier : `E5.2-fiche-produit-achats` #36 « Mouvements »
  - suggestion : `E5.2-fiche-produit-mouvements` · Fiche d’un produit · onglet « Mouvements »
  - suggestion : `N5.2-rattacher-fiche-produit-modele-declinaisons` · Produit · rattacher à un modèle
  - suggestion : `N5.2-rattacher-fiche-produit-modele-declinaisons-apres` · Produit · fiche rattachée

## `contenu|nouvel avoir fournisseur|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `E5.7-liste-avoirs-fournisseur` #33 « Nouvel avoir fournisseur »
  - suggestion : `F5.10-bouton-nouvel-avoir-fournisseur` (1.0) · Avoirs fournisseur · le bouton « Nouvel avoir fournisseur »
  - suggestion : `F5.8-avoir-numero-facultatif` (1.0) · Nouvel avoir fournisseur · numéro de la note facultatif
  - suggestion : `N5.3-aucune-facture` (1.0) · Nouvel avoir fournisseur · aucune facture

## `contenu|supprimer le brouillon|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `N5.2-inventaire-saisie` #37 « Supprimer le brouillon »
  - suggestion : `E5.5-doublon-averti` (0.5) · Nouvelle facture d’achat · doublon probable, avertissement
  - suggestion : `E5.6-fiche-achat-brouillon` (0.5) · Facture d’achat (brouillon) · PILIQI
  - suggestion : `F5.18-brouillon-chez-un-grossiste` (0.5) · Factures d’achat · un brouillon chez un grossiste

## `contenu|télécharger le pdf|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `N5.14-commande` #34 « Télécharger le PDF »
  - suggestion : `E5.12-pdf-etat-du-stock` (1.0) · Télécharger les documents · PDF de l’état du stock
  - suggestion : `E5.12-telecharger-etat-du-stock` (1.0) · Télécharger les documents · état du stock à une date
  - suggestion : `E5.12-telecharger-pieces-originales` (1.0) · Télécharger les documents · pièces originales des fournisseurs

## `contenu|valider l’inventaire|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `N5.2-inventaire-saisie` #34 « Valider l’inventaire »
  - suggestion : `N5.2-inventaire-validation` (1.0) · Nouvel inventaire d’ouverture · validation
  - suggestion : `E5.1-liste-produits-vide` (0.5) · Produits · liste vide
  - suggestion : `E5.5-mentions-et-refus` (0.5) · Nouvelle facture d’achat · numéro et date de la facture du fournisseur exigés

## `fenetre|créer le produit|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `E5.5-creer-produit` #43 « Créer le produit »
  - suggestion : `E5.1-liste-produits-menu-ouvert` (0.5) · Produits · menu « ⋯ » ouvert
  - suggestion : `E5.1-liste-produits-vide` (0.5) · Produits · liste vide
  - suggestion : `E5.2-fiche-produit-achats` (0.5) · Fiche d’un produit · onglet « Achats »

## `fenetre|enregistrer la déclaration|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `N5.4-douane` #52 « Enregistrer la déclaration »
  - suggestion : `N5.1-modification-article-fabrique` (0.5) · Article fabriqué · modification et archivage
  - suggestion : `N5.4-douane-avoir-deja` (0.5) · Déclaration en douane · achat déjà visé par un avoir
  - suggestion : `N5.4-douane-lecture-seule` (0.5) · Déclaration en douane · déjà saisie

## `fenetre|noter la régularisation|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `N5.6-regulariser-choix` #52 « Noter la régularisation »
  - suggestion : `E5.7-fiche-avoir-a-recevoir` (0.5) · Fiche d’un avoir fournisseur · note d’avoir à recevoir
  - suggestion : `N5.10-noter-le-paiement` (0.5) · Noter le paiement
  - suggestion : `N5.10-noter-le-paiement-apres` (0.5) · Facture d’achat · paiement noté

## `fenetre|rattacher|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `N5.5-frais` #41 « Rattacher »
  - suggestion : `E5.6-fiche-achat` (1.0) · Fiche d’une facture d’achat · identité figée, retours, modification grisée
  - suggestion : `N5.2-rattacher-fiche-produit-modele-declinaisons` (1.0) · Produit · rattacher à un modèle
  - suggestion : `N5.2-rattacher-fiche-produit-modele-declinaisons-apres` (1.0) · Produit · fiche rattachée

## `fenetre|télécharger|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `N5.8-etat-du-stock` #65 « Télécharger »
  - suggestion : `E5.12-pdf-etat-du-stock` (1.0) · Télécharger les documents · PDF de l’état du stock
  - suggestion : `E5.12-telecharger-etat-du-stock` (1.0) · Télécharger les documents · état du stock à une date
  - suggestion : `E5.12-telecharger-pieces-originales` (1.0) · Télécharger les documents · pièces originales des fournisseurs

## `menu|HP H. Perrin Responsable de l’établissement Lyon · Presqu’îl|avoirs fournisseur` · 2 élément(s) · 2 page(s)
- motif : menu : plusieurs pages de la partie pour ce compte (états)
- premier : `N5.1-article-fabrique-restauration` #23 « Avoirs fournisseur »
  - suggestion : `E5.7-liste-avoirs-fournisseur` · Avoirs fournisseur · nouvel avoir, note à recevoir, dates, sans retour
  - suggestion : `E5.7-fiche-avoir-a-recevoir` · Fiche d’un avoir fournisseur · note d’avoir à recevoir
  - suggestion : `F5.10-bouton-nouvel-avoir-fournisseur` · Avoirs fournisseur · le bouton « Nouvel avoir fournisseur »

## `menu|HP H. Perrin Responsable de l’établissement Lyon · Presqu’îl|factures d’achat` · 2 élément(s) · 2 page(s)
- motif : menu : plusieurs pages de la partie pour ce compte (états)
- premier : `N5.1-article-fabrique-restauration` #22 « Factures d’achat »
  - suggestion : `E5.4-liste-achats` · Factures d’achat · nature, douane, TVA étrangère, facture à recevoir
  - suggestion : `E5.4-liste-achats-vide` · Factures d’achat · liste vide
  - suggestion : `E5.4-liste-achats-lecture-seule` · Factures d’achat · société suspendue, lecture seule

## `menu|HP H. Perrin Responsable de l’établissement Lyon · Presqu’îl|inventaire d’ouverture` · 2 élément(s) · 2 page(s)
- motif : menu : plusieurs pages de la partie pour ce compte (états)
- premier : `N5.1-article-fabrique-restauration` #24 « Inventaire d’ouverture »
  - suggestion : `N5.2-inventaire-saisie` · Nouvel inventaire d’ouverture · saisie
  - suggestion : `N5.2-apres-premiere-vente` · Inventaire d’ouverture · après la première vente
  - suggestion : `E5.8-liste-inventaires` · Inventaire d’ouverture · date du comptage

## `menu|HP H. Perrin Responsable de l’établissement Lyon · Presqu’îl|prix de vente` · 2 élément(s) · 2 page(s)
- motif : menu : plusieurs pages de la partie pour ce compte (états)
- premier : `N5.1-article-fabrique-restauration` #30 « Prix de vente »
  - suggestion : `E5.9-prix-de-vente` · Prix de vente · seuil de revente à perte et coefficient des denrées
  - suggestion : `E5.9-prix-de-vente-lecture-seule` · Prix de vente · compte sans l’autorisation de régler
  - suggestion : `E5.9-essai-arrondi-au-dessus` · Prix de vente · l’essai arrondit au-dessus du seuil

## `menu|HP H. Perrin Responsable de l’établissement Nantes · Commerc|avoirs fournisseur` · 2 élément(s) · 2 page(s)
- motif : menu : plusieurs pages de la partie pour ce compte (états)
- premier : `N5.2-inventaire-saisie` #23 « Avoirs fournisseur »
  - suggestion : `E5.7-liste-avoirs-fournisseur` · Avoirs fournisseur · nouvel avoir, note à recevoir, dates, sans retour
  - suggestion : `E5.7-fiche-avoir-a-recevoir` · Fiche d’un avoir fournisseur · note d’avoir à recevoir
  - suggestion : `F5.10-bouton-nouvel-avoir-fournisseur` · Avoirs fournisseur · le bouton « Nouvel avoir fournisseur »

## `menu|HP H. Perrin Responsable de l’établissement Nantes · Commerc|factures d’achat` · 2 élément(s) · 2 page(s)
- motif : menu : plusieurs pages de la partie pour ce compte (états)
- premier : `N5.2-inventaire-saisie` #22 « Factures d’achat »
  - suggestion : `E5.4-liste-achats` · Factures d’achat · nature, douane, TVA étrangère, facture à recevoir
  - suggestion : `E5.4-liste-achats-vide` · Factures d’achat · liste vide
  - suggestion : `E5.4-liste-achats-lecture-seule` · Factures d’achat · société suspendue, lecture seule

## `menu|HP H. Perrin Responsable de l’établissement Nantes · Commerc|prix de vente` · 2 élément(s) · 2 page(s)
- motif : menu : plusieurs pages de la partie pour ce compte (états)
- premier : `N5.2-inventaire-saisie` #30 « Prix de vente »
  - suggestion : `E5.9-prix-de-vente` · Prix de vente · seuil de revente à perte et coefficient des denrées
  - suggestion : `E5.9-prix-de-vente-lecture-seule` · Prix de vente · compte sans l’autorisation de régler
  - suggestion : `E5.9-essai-arrondi-au-dessus` · Prix de vente · l’essai arrondit au-dessus du seuil

## `menu|HP H. Perrin Responsable de l’établissement Nantes · Commerc|produits` · 2 élément(s) · 2 page(s)
- motif : menu : plusieurs pages de la partie pour ce compte (états)
- premier : `N5.2-inventaire-saisie` #19 « Produits »
  - suggestion : `N5.1-article-fabrique` · Nouvel article fabriqué
  - suggestion : `N5.1-article-fabrique-restauration` · Nouvel article fabriqué · établissement Restauration
  - suggestion : `N5.1-menu-sans-composant` · Nouvel article fabriqué · menu sans composant

## `menu|RD R. Diallo Vendeur · établissement Montreuil · Croix-de-Ch|caisse` · 2 élément(s) · 2 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `E5.1-liste-produits-sans-valeur` #7 « Caisse »
  - suggestion : `E5.10-caisse-contributions-et-avertissements` · Caisse · contributions comprises, vente sans stock, remise sous le prix d’achat

## `menu|RD R. Diallo Vendeur · établissement Montreuil · Croix-de-Ch|mt montreuil · croix-de-chavaux mobile express · mtr` · 2 élément(s) · 2 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `E5.1-liste-produits-sans-valeur` #4 « MT Montreuil · Croix-de-Chavaux MOBILE EXPRESS · MTR »
  - suggestion : `E5.11-tableau-de-bord-stock-a-surveiller` · Tableau de bord · stock à surveiller et valeur du stock

## `menu|RD R. Diallo Vendeur · établissement Montreuil · Croix-de-Ch|tableau de bord` · 2 élément(s) · 2 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `E5.1-liste-produits-sans-valeur` #5 « Tableau de bord »
  - suggestion : `E5.11-tableau-de-bord-stock-a-surveiller` · Tableau de bord · stock à surveiller et valeur du stock

## `contenu|achats à vérifier ()|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E5.13-achats-et-depenses-factures-d-achat` #21 « Achats à vérifier (4) »
  - suggestion : `E5.5-totaux-tva-a-verifier` (1.0) · Nouvelle facture d’achat · écart au-delà des tolérances
  - suggestion : `N5.9-achats-a-verifier-cest-verifie` (1.0) · Achats à vérifier · « C’est vérifié »
  - suggestion : `N5.9-achats-a-verifier-liste` (1.0) · Achats à vérifier · les paires

## `contenu|ajouter un mode de paiement|capadd` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E5.10-caisse-contributions-et-avertissements` #39 « Ajouter un mode de paiement »
  - suggestion : `N5.10-noter-le-paiement` (0.33) · Noter le paiement
  - suggestion : `N5.10-noter-le-paiement-apres` (0.33) · Facture d’achat · paiement noté
  - suggestion : `N5.10-noter-le-paiement-refus-date` (0.33) · Noter le paiement

## `contenu|ajouter un produit|pvprod` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E5.10-caisse-contributions-et-avertissements` #37 « Ajouter un produit »
  - suggestion : `E5.1-liste-produits-menu-ouvert` (0.5) · Produits · menu « ⋯ » ouvert
  - suggestion : `E5.1-liste-produits-vide` (0.5) · Produits · liste vide
  - suggestion : `E5.2-fiche-produit-achats` (0.5) · Fiche d’un produit · onglet « Achats »

## `contenu|ajouter un service|pvserv` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E5.10-caisse-contributions-et-avertissements` #38 « Ajouter un service »

## `contenu|ajouter une copie lisible|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E5.6-modifier-un-achat-valide` #35 « Ajouter une copie lisible »
  - suggestion : `E5.10-caisse-contributions-et-avertissements` (0.33) · Caisse · contributions comprises, vente sans stock, remise sous le prix d’achat
  - suggestion : `E5.3-modification-produit` (0.33) · Modifier un produit · contributions, denrée, prix imposé

## `contenu|ajouter une page|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E5.6-modifier-un-achat-valide` #34 « Ajouter une page »

## `contenu|appliquer le prix du barème|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E5.2-fiche-produit-prix-a-revoir` #36 « Appliquer le prix du barème »
  - suggestion : `E5.5-creer-produit` (0.67) · Nouvelle facture d’achat · créer un produit depuis une ligne
  - suggestion : `E5.5-creer-produit-prix-impose` (0.67) · Nouvelle facture d’achat · produit à prix imposé
  - suggestion : `E5.9-essai-arrondi-au-dessus` (0.67) · Prix de vente · l’essai arrondit au-dessus du seuil

## `contenu|archiver|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N5.1-modification-article-fabrique` #37 « Archiver »
  - suggestion : `E5.1-liste-produits-menu-ouvert` (1.0) · Produits · menu « ⋯ » ouvert

## `contenu|batterie externe mah|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E5.8-fiche-inventaire` #39 « Batterie externe 10 000 mAh »

## `contenu|carte microsd go|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E5.8-fiche-inventaire` #43 « Carte microSD 128 Go »
  - suggestion : `N5.2-rattacher-fiche-produit-modele-declinaisons-apres` (1.0) · Produit · fiche rattachée
  - suggestion : `N5.9-achats-a-verifier-liste` (0.5) · Achats à vérifier · les paires
  - suggestion : `N5.9-carte-achats-a-verifier` (0.5) · Tableau de bord de la société · carte « Achats à vérifier »

## `contenu|carte microsd go|go` · 1 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E5.11-tableau-de-bord-stock-a-surveiller` #64 « Carte microSD 128 Go »
  - suggestion : `N5.1-article-fabrique` · Nouvel article fabriqué
  - suggestion : `N5.1-article-fabrique-restauration` · Nouvel article fabriqué · établissement Restauration
  - suggestion : `N5.1-menu-sans-composant` · Nouvel article fabriqué · menu sans composant
  - ailleurs : 03:E3.6-taux-a-une-date, 03:E3.6-taux-corse, 03:E3.6-taux-guyane-sans-champ

## `contenu|chargeur usb-c w|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E5.8-fiche-inventaire` #36 « Chargeur USB-C 20 W »

## `contenu|chercher un client|pvclcherche` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E5.10-caisse-contributions-et-avertissements` #36 « Chercher un client »

## `contenu|client comptoir|pvclpick` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E5.10-caisse-contributions-et-avertissements` #34 « Client comptoir »

## `contenu|coque silicone iphone|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E5.8-fiche-inventaire` #34 « Coque silicone iPhone 15 »

## `contenu|câble usb-c m|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E5.8-fiche-inventaire` #37 « Câble USB-C 1 m »

## `contenu|fac-mtr--|go` · 1 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E5.11-tableau-de-bord-stock-a-surveiller` #61 « FAC-MTR-2027-000391 »
  - ailleurs : 04:E4.10-creer-facture-adresse-et-reference, 04:E4.10-creer-facture-adresse-manquante, 04:E4.10-creer-facture-entite-publique

## `contenu|facture d’achat|go` · 1 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E5.11-tableau-de-bord-stock-a-surveiller` #36 « Facture d’achat »
  - suggestion : `N5.4-douane` · Déclaration en douane
  - suggestion : `N5.4-douane-avoir-deja` · Déclaration en douane · achat déjà visé par un avoir
  - suggestion : `N5.4-douane-lecture-seule` · Déclaration en douane · déjà saisie
  - ailleurs : 04:E4.11-nouvelle-facture-d-achat-fournisseur, 04:E4.11-nouvelle-facture-d-achat-fournisseur-archive, 09:E9.6-factures-d-achat-origine

## `contenu|factures d’achat|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E5.6-fiche-achat-brouillon` #33 « Factures d’achat »
  - suggestion : `E5.1-liste-produits-vide` (1.0) · Produits · liste vide
  - suggestion : `E5.13-achats-et-depenses-factures-d-achat` (1.0) · Achats et dépenses · factures d’achat de marchandises et « Achats à vérifier »
  - suggestion : `E5.4-liste-achats` (1.0) · Factures d’achat · nature, douane, TVA étrangère, facture à recevoir

## `contenu|inventaire d’ouverture|go` · 1 élément(s) · 1 page(s)
- motif : route d'écran : plusieurs pages de la partie
- premier : `E5.8-fiche-inventaire` #33 « Inventaire d’ouverture »
  - suggestion : `N5.2-inventaire-saisie` · Nouvel inventaire d’ouverture · saisie
  - suggestion : `N5.2-inventaire-validation` · Nouvel inventaire d’ouverture · validation
  - suggestion : `N5.2-apres-premiere-vente` · Inventaire d’ouverture · après la première vente

## `contenu|noter la note d’avoir|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E5.7-fiche-avoir-a-recevoir` #34 « Noter la note d’avoir »
  - suggestion : `N5.7-note-davoir` (1.0) · Noter la note d’avoir
  - suggestion : `N5.7-note-ecart` (1.0) · Noter la note d’avoir · écart au-delà des tolérances
  - suggestion : `N5.7-note-mois-declare` (1.0) · Noter la note d’avoir · mois déjà déclaré

## `contenu|nouveau client|clnew` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E5.10-caisse-contributions-et-avertissements` #35 « Nouveau client »
  - suggestion : `F5.1-liste-nouvel-article-fabrique` (0.5) · Produits · « Nouvel article fabriqué » à la place de « Nouveau produit »
  - suggestion : `N5.10-noter-le-paiement` (0.5) · Noter le paiement
  - suggestion : `N5.10-noter-le-paiement-refus-date` (0.5) · Noter le paiement

## `contenu|nouveau devis|go` · 1 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E5.11-tableau-de-bord-stock-a-surveiller` #35 « Nouveau devis »
  - ailleurs : 07:E7.1-devis-colonne-envoi, 07:E7.1-devis-etat-retracte, 07:E7.1-devis-filtres-retracte-et-hors-etablissement

## `contenu|nouvel article fabriqué n|go` · 1 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `F5.1-liste-nouvel-article-fabrique` #33 « Nouvel article fabriqué N »
  - suggestion : `N5.1-article-fabrique` · Nouvel article fabriqué
  - suggestion : `N5.1-article-fabrique-restauration` · Nouvel article fabriqué · établissement Restauration
  - suggestion : `N5.1-menu-sans-composant` · Nouvel article fabriqué · menu sans composant
  - ailleurs : 03:E3.6-taux-a-une-date, 03:E3.6-taux-corse, 03:E3.6-taux-guyane-sans-champ

## `contenu|nouvel inventaire d’ouverture|invnew` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `F5.11-inventaire-bouton-actif` #33 « Nouvel inventaire d’ouverture »
  - suggestion : `N5.2-inventaire-saisie` (1.0) · Nouvel inventaire d’ouverture · saisie
  - suggestion : `N5.2-inventaire-validation` (1.0) · Nouvel inventaire d’ouverture · validation
  - suggestion : `E5.1-liste-produits-vide` (0.67) · Produits · liste vide

## `contenu|nouvelle facture d’achat|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E5.4-liste-achats-vide` #40 « Nouvelle facture d’achat »
  - suggestion : `E5.5-acquisition-ue` (1.0) · Nouvelle facture d’achat · acquisition intracommunautaire
  - suggestion : `E5.5-code-barres` (1.0) · Nouvelle facture d’achat · produit retrouvé par son code-barres
  - suggestion : `E5.5-creer-produit` (1.0) · Nouvelle facture d’achat · créer un produit depuis une ligne

## `contenu|nouvelle facture|go` · 1 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E5.11-tableau-de-bord-stock-a-surveiller` #34 « Nouvelle facture »
  - ailleurs : 04:E4.10-creer-facture-adresse-et-reference, 04:E4.10-creer-facture-adresse-manquante, 04:E4.10-creer-facture-entite-publique

## `contenu|produits en stock bas|go` · 1 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E5.11-tableau-de-bord-stock-a-surveiller` #63 « Produits en stock bas »
  - suggestion : `N5.1-article-fabrique` · Nouvel article fabriqué
  - suggestion : `N5.1-article-fabrique-restauration` · Nouvel article fabriqué · établissement Restauration
  - suggestion : `N5.1-menu-sans-composant` · Nouvel article fabriqué · menu sans composant
  - ailleurs : 03:E3.6-taux-a-une-date, 03:E3.6-taux-corse, 03:E3.6-taux-guyane-sans-champ

## `contenu|retour à l’inventaire|` · 1 élément(s) · 1 page(s)
- motif : retour / annuler hors fenêtre : page d'où l'on vient
- premier : `N5.2-apres-premiere-vente` #34 « Retour à l’inventaire »
  - suggestion : `E5.1-liste-produits-vide` (0.5) · Produits · liste vide
  - suggestion : `E5.7-liste-avoirs-fournisseur` (0.5) · Avoirs fournisseur · nouvel avoir, note à recevoir, dates, sans retour
  - suggestion : `E5.8-fiche-inventaire` (0.5) · Fiche d’un inventaire · produits liés et date du comptage

## `contenu|retrouver un ticket|go` · 1 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E5.10-caisse-contributions-et-avertissements` #33 « Retrouver un ticket »
  - ailleurs : 06:E6.10-avoir-apercu-de-l-imputation, 06:E6.10-avoir-d-acompte, 06:E6.10-avoir-detaxe

## `contenu|smartphone galaxy ago|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E5.8-fiche-inventaire` #40 « Smartphone Galaxy A15 128 Go »

## `contenu|smartphone redmi note|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E5.8-fiche-inventaire` #41 « Smartphone Redmi Note 13 »
  - suggestion : `E5.7-fiche-avoir-a-recevoir` (0.33) · Fiche d’un avoir fournisseur · note d’avoir à recevoir
  - suggestion : `E5.7-liste-avoirs-fournisseur` (0.33) · Avoirs fournisseur · nouvel avoir, note à recevoir, dates, sans retour
  - suggestion : `F5.8-avoir-numero-facultatif` (0.33) · Nouvel avoir fournisseur · numéro de la note facultatif

## `contenu|support voiture magnétique|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E5.8-fiche-inventaire` #42 « Support voiture magnétique »

## `contenu|supprimer|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E5.6-fiche-achat-brouillon` #35 « Supprimer »

## `contenu|valider|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E5.6-fiche-achat-brouillon` #36 « Valider »
  - suggestion : `E5.5-mentions-et-refus` (1.0) · Nouvelle facture d’achat · numéro et date de la facture du fournisseur exigés
  - suggestion : `E5.6-modifier-un-achat-valide` (1.0) · Modifier la facture d’achat · PILIQI
  - suggestion : `N5.2-inventaire-validation` (1.0) · Nouvel inventaire d’ouverture · validation

## `contenu|verre trempé iphone|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E5.8-fiche-inventaire` #35 « Verre trempé iPhone 15 »

## `contenu|voir bc-mtr--|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N5.11-commandes` #34 « Voir BC-MTR-2027-000001 »

## `contenu|voir les factures d’achat|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N5.2-apres-premiere-vente` #33 « Voir les factures d’achat »
  - suggestion : `E5.1-liste-produits-vide` (1.0) · Produits · liste vide
  - suggestion : `E5.13-achats-et-depenses-factures-d-achat` (1.0) · Achats et dépenses · factures d’achat de marchandises et « Achats à vérifier »
  - suggestion : `E5.4-liste-achats` (1.0) · Factures d’achat · nature, douane, TVA étrangère, facture à recevoir

## `contenu|voir les factures à encaisser|go` · 1 élément(s) · 1 page(s)
- motif : route d'écran sans page exacte (objet précis ou état non dessiné)
- premier : `E5.11-tableau-de-bord-stock-a-surveiller` #62 « Voir les factures à encaisser »
  - ailleurs : 04:E4.10-creer-facture-adresse-et-reference, 04:E4.10-creer-facture-adresse-manquante, 04:E4.10-creer-facture-entite-publique

## `contenu|écouteurs bluetooth|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E5.8-fiche-inventaire` #38 « Écouteurs Bluetooth »

## `fenetre|ajouter à la commande|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N5.13-proposer-depuis-le-stock-bas` #40 « Ajouter à la commande »
  - suggestion : `N5.12-nouvelle-commande` (0.5) · Nouvelle commande
  - suggestion : `N5.12-nouvelle-commande-refus-sans-fournisseur` (0.5) · Nouvelle commande
  - suggestion : `N5.12-nouvelle-commande-vide` (0.5) · Nouvelle commande

## `fenetre|continuer|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N5.3-avoir-recherche` #45 « Continuer »
  - suggestion : `N5.3-aucune-facture` (1.0) · Nouvel avoir fournisseur · aucune facture

## `fenetre|joindre la facture|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E5.6-joindre-la-facture` #41 « Joindre la facture »
  - suggestion : `E5.6-fiche-achat-a-recevoir` (1.0) · Fiche d’une facture d’achat · facture à recevoir
  - suggestion : `E5.12-telecharger-pieces-originales` (0.5) · Télécharger les documents · pièces originales des fournisseurs
  - suggestion : `E5.13-achats-et-depenses-factures-d-achat` (0.5) · Achats et dépenses · factures d’achat de marchandises et « Achats à vérifier »

## `fenetre|télécharger le pdf|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `E5.12-pdf-etat-du-stock` #47 « Télécharger le PDF »
  - suggestion : `E5.12-telecharger-etat-du-stock` (1.0) · Télécharger les documents · état du stock à une date
  - suggestion : `E5.12-telecharger-pieces-originales` (1.0) · Télécharger les documents · pièces originales des fournisseurs
  - suggestion : `N5.8-etat-du-stock-aucun-stock` (1.0) · État du stock à une date · aucun stock

## `fenetre|valider l’inventaire|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N5.2-inventaire-validation` #40 « Valider l’inventaire »
  - suggestion : `E5.1-liste-produits-vide` (0.5) · Produits · liste vide
  - suggestion : `E5.5-mentions-et-refus` (0.5) · Nouvelle facture d’achat · numéro et date de la facture du fournisseur exigés
  - suggestion : `E5.6-modifier-un-achat-valide` (0.5) · Modifier la facture d’achat · PILIQI

## `menu|RD R. Diallo Vendeur de l’établissement Montreuil · Croix-de|caisse` · 1 élément(s) · 1 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `N5.11-commandes-refus-vendeur` #7 « Caisse »
  - suggestion : `E5.10-caisse-contributions-et-avertissements` · Caisse · contributions comprises, vente sans stock, remise sous le prix d’achat

## `menu|RD R. Diallo Vendeur de l’établissement Montreuil · Croix-de|mt montreuil · croix-de-chavaux mobile express · mtr` · 1 élément(s) · 1 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `N5.11-commandes-refus-vendeur` #4 « MT Montreuil · Croix-de-Chavaux MOBILE EXPRESS · MTR »
  - suggestion : `E5.11-tableau-de-bord-stock-a-surveiller` · Tableau de bord · stock à surveiller et valeur du stock

## `menu|RD R. Diallo Vendeur de l’établissement Montreuil · Croix-de|tableau de bord` · 1 élément(s) · 1 page(s)
- motif : menu : aucune page de ce compte, mais d'autres comptes ont cet écran dans la partie
- premier : `N5.11-commandes-refus-vendeur` #5 « Tableau de bord »
  - suggestion : `E5.11-tableau-de-bord-stock-a-surveiller` · Tableau de bord · stock à surveiller et valeur du stock
