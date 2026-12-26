---
paths:
  - "app/Domain/Catalogue/**/*{Produit,Stock,Declinaison,Categorie,Unite,Mouvement,Origine}*"
  - "app/Domain/Stock/**/*{Produit,Stock,Declinaison,Categorie,Unite,Mouvement,Origine}*"
  - "app/Filament/App/**/*{Produit,Stock,Declinaison,Categorie,Unite,Mouvement,Origine}*"
  - "app/Policies/*{Produit,Stock,Declinaison,Categorie,Unite,Mouvement,Origine}*"
  - "tests/**/*{Produit,Stock,Declinaison,Categorie,Unite,Mouvement,Origine}*"
  - "database/migrations/*_create_categories_produits_table.php"
  - "database/migrations/*_create_fiches_stock_table.php"
  - "database/migrations/*_create_lignes_fiche_stock_table.php"
  - "database/migrations/*_create_mouvements_stock_table.php"
  - "database/migrations/*_create_pieces_fiche_stock_table.php"
  - "database/migrations/*_create_prix_de_vente_table.php"
  - "database/migrations/*_create_produits_table.php"
  - "database/migrations/*_create_totaux_ajustements_stock_jour_table.php"
  - "database/migrations/*_create_totaux_stock_jour_table.php"
  - "database/migrations/*_create_unites_produits_table.php"
---

# Produits

Produits de l’établissement (route `produits`) : fiches, stock, déclinaisons, articles fabriqués, fiches de stock (comptage, casse). Le grand livre du stock et la vente au-delà du stock, que suivent aussi la caisse, les factures, les avoirs et les achats, sont dans `commun/stock` ; le produit d’occasion dans `commun/tva-sur-la-marge`.

## Boutons qui l’ouvrent

- « Produits » (entrée de menu) : Menus de la maquette : propriétaire, administrateur, responsable, vendeur, observateur, jamais dans un établissement d’un cabinet. Accès : selon les autorisations d’établissement cochées (`comptes-et-equipe.md`).

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Créer | E3.6, E8.5, F3.14 | Crée la fiche d’un produit avec son prix de vente. | `produits`, `prix_de_vente`, `sequences_documents` | achats-et-stock.md:22, catalogue.md:54, catalogue.md:70 |
| Appliquer le prix du barème | E5.2 | Enregistre le prix du barème sur la fiche et ôte « Prix à revoir ». | `produits`, `prix_de_vente` | prix-et-tva.md:29 |
| Sauvegarder les modifications | E19.3, E5.3, F19.2, F5.1, F5.13, F5.2, F5.4 | Enregistre la fiche modifiée et, s’il change, son nouveau prix de vente. | `produits`, `prix_de_vente` | catalogue.md:54, catalogue.md:70 |
| Rattacher | N19.11, N5.2 | Rattache la fiche choisie à un modèle. | `produits` | catalogue.md:52 |
| Détacher | N19.12 | Confirmé, détache la déclinaison de son modèle. | `produits` | catalogue.md:52 |
| Ajouter un produit (comptage) | N19.2, N19.4 | Ajoute à la fiche de comptage la quantité comptée d’un produit, avec son auteur et l’instant. | `fiches_stock`, `lignes_fiche_stock` | achats-et-stock.md:76 |
| Enregistrer le brouillon | N19.2, N19.4 | Enregistre la fiche de comptage ou de casse en brouillon. | `fiches_stock`, `lignes_fiche_stock` | achats-et-stock.md:75 |
| Valider le comptage | N19.2, N19.3 | Confirmé, numérote la fiche, fige les écarts, ajuste le stock et calcule la TVA à reverser. | `fiches_stock`, `lignes_fiche_stock`, `sequences_documents`, `mouvements_stock`, `produits`, `totaux_stock_jour`, `totaux_ajustements_stock_jour`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer` | achats-et-stock.md:75, achats-et-stock.md:77, achats-et-stock.md:79 |
| Joindre une pièce | N19.4 | Joint à la fiche de casse sa pièce (constat, déclaration, photo, récépissé). | `fichiers_en_controle`, `pieces_fiche_stock` | achats-et-stock.md:78, emails-audit-fichiers.md:87 |
| Valider la fiche | N19.4 | Confirmé, numérote la fiche de casse, sort le stock et calcule la TVA à reverser. | `fiches_stock`, `lignes_fiche_stock`, `sequences_documents`, `mouvements_stock`, `produits`, `totaux_stock_jour`, `totaux_ajustements_stock_jour`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `mentions_rachat`, `livres_police`, `contrats_depot`, `totaux_depots_jour` | achats-et-stock.md:78, achats-et-stock.md:79, livre-de-police-et-occasion.md:76 |
| Joindre l’attestation | N19.4 | Joint à un don validé l’attestation du bénéficiaire. | `fichiers_en_controle`, `pieces_fiche_stock` | achats-et-stock.md:80, emails-audit-fichiers.md:87 |
| Archiver (catégorie ou unité) | N19.6, N5.1 | Confirmé, archive une catégorie ou une unité, qui ne se choisit plus. | `categories_produits`, `unites_produits` | catalogue.md:81 |
| Archiver (fiche) | N19.6, N5.1 | Archive la fiche de l’article. | `produits` | catalogue.md:42 |
| Renommer | N19.6 | Renomme une catégorie ou une unité. | `categories_produits`, `unites_produits` | catalogue.md:81 |
| Restaurer (catégorie ou unité) | N19.6 | Restaure une catégorie ou une unité archivée. | `categories_produits`, `unites_produits` | catalogue.md:81 |
| Enregistrer | N5.1 | Crée l’article fabriqué avec son prix et ses taux. | `produits`, `prix_de_vente`, `sequences_documents` | catalogue.md:37, catalogue.md:39 |
| Restaurer (fiche) | N19.6 | Restaure une fiche archivée. | `produits` | catalogue.md:42 |
| Supprimer le brouillon | N19.2, N19.4 | Confirmé, supprime la fiche de stock en brouillon, ses lignes et ses pièces. | `fiches_stock`, `lignes_fiche_stock`, `pieces_fiche_stock` | achats-et-stock.md:75 |
| Créer le modèle | N19.12 | Crée un modèle qui regroupe des fiches. | `categories_produits` | catalogue.md:52 |
| Archiver le modèle | N19.12 | Archive le modèle, qui reste sur ses fiches. | `categories_produits` | catalogue.md:52 |
| Créer la catégorie | N19.6 | Crée une catégorie de l’établissement. | `categories_produits` | catalogue.md:81 |
| Créer l’unité | N19.6 | Crée une unité de vente avec son code de la facture électronique. | `unites_produits` | catalogue.md:81 |

### Sans effet

- Imprimer l’étiquette
- Fixer le prix de vente
- Exporter (CSV ou Excel)
- Modifier Carte microSD 128 Go
- Imprimer des étiquettes
- Télécharger
- Modifier
- Modifier Batterie externe 10 000 mAh
- Modifier Câble USB-C 1 m
- Modifier Chargeur USB-C 20 W
- Modifier Coque silicone iPhone 15
- Modifier Écouteurs Bluetooth
- Modifier Smartphone Galaxy A15 128 Go
- Modifier Smartphone Redmi Note 13
- Rattacher à un modèle
- Modifier Smartphone Samsung Galaxy S23 · 128 Go · noir
- Modifier Support voiture magnétique
- Modifier Verre trempé iPhone 15
- Imprimer la feuille de comptage
- Imprimer
- Ajouter un composant
- Ajouter un produit (casse)

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E12.6 | `images-module-1d/images-module-12-E12.6-fiche-objet`, `images-module-1d/images-module-12-E12.6-fiche-objet-renove` | Smartphone Samsung Galaxy S23 · 128 Go · noir ; Objet d’occasion ; Produit ; Régime et taxes de l’objet ; Mouvements de stock |
| E19.1 | `images-module-1d/images-module-19-E19.1-produits`, `images-module-1d/images-module-19-E19.1-produits-aucun-inventaire`, `images-module-1d/images-module-19-E19.1-produits-lecture-seule`, `images-module-1d/images-module-19-E19.1-produits-menu-ouvert`, `images-module-1d/images-module-19-E19.1-produits-sans-valeur` | Produits |
| E19.10 | `images-module-1d/images-module-19-E19.10-bandeau-cession-en-cours` | Produits |
| E19.12 | `images-module-1d/images-module-19-E19.12-etat-du-stock`, `images-module-1d/images-module-19-E19.12-etat-du-stock-aucun-inventaire`, `images-module-1d/images-module-19-E19.12-etat-du-stock-par-categorie` | Produits |
| E19.2 | `images-module-1d/images-module-19-E19.2-fiche-produit-mouvements`, `images-module-1d/images-module-19-E19.2-fiche-produit-sans-valeur` | Carte microSD 128 Go ; Produit ; Mouvements de stock |
| E19.3 | `images-module-1d/images-module-19-E19.3-modification-produit`, `images-module-1d/images-module-19-E19.3-modification-produit-unite-changee` | Modifier Carte microSD 128 Go ; Produit ; Prix ; Stock |
| E26.5 | `images-module-1d/images-module-26-E26.5-liste-produits-telephone` | Produits |
| E3.6 | `images-module-1d/images-module-03-E3.6-taux-a-une-date`, `images-module-1d/images-module-03-E3.6-taux-corse`, `images-module-1d/images-module-03-E3.6-taux-guyane-sans-champ`, `images-module-1d/images-module-03-E3.6-taux-saint-martin`, `images-module-1d/images-module-03-E3.6-taux-societe-sans-tva` | Nouveau produit ; Produit ; Prix ; Fournisseur |
| E5.1 | `images-module-1d/images-module-05-E5.1-liste-produits`, `images-module-1d/images-module-05-E5.1-liste-produits-archives`, `images-module-1d/images-module-05-E5.1-liste-produits-lecture-seule`, `images-module-1d/images-module-05-E5.1-liste-produits-menu-ouvert`, `images-module-1d/images-module-05-E5.1-liste-produits-sans-valeur`, `images-module-1d/images-module-05-E5.1-liste-produits-vide` | Produits |
| E5.2 | `images-module-1d/images-module-05-E5.2-fiche-produit-achats`, `images-module-1d/images-module-05-E5.2-fiche-produit-mouvements`, `images-module-1d/images-module-05-E5.2-fiche-produit-prix`, `images-module-1d/images-module-05-E5.2-fiche-produit-prix-a-revoir`, `images-module-1d/images-module-05-E5.2-fiche-produit-sans-valeur` | Support voiture magnétique ; Produit ; Achats ; Carte microSD 128 Go ; Mouvements de stock ; Prix |
| E5.3 | `images-module-1d/images-module-05-E5.3-modification-produit`, `images-module-1d/images-module-05-E5.3-modification-produit-denree`, `images-module-1d/images-module-05-E5.3-modification-produit-sous-le-seuil` | Modifier Carte microSD 128 Go ; Produit ; Prix ; Stock |
| E8.5 | `images-module-1d/images-module-08-E8.5-produit-formule-hebergement` | Nouveau produit ; Produit ; Prix ; Fournisseur |
| F12.9 | `images-module-12/F12.9-fiche-produit`, `images-module-12/F12.9-liste-des-produits` | Smartphone Samsung Galaxy S23 · 128 Go · noir ; Objet d’occasion ; Produit ; Mouvements de stock ; Produits |
| F19.2 | `images-module-19/F19.2-stock-actuel-fiche` | Modifier Carte microSD 128 Go ; Produit ; Prix ; Stock |
| F3.14 | `images-module-03/F3.14-nouveau-produit-taux-des-dom` | Nouveau produit ; Produit ; Prix ; Fournisseur |
| F5.1 | `images-module-05/F5.1-liste-nouvel-article-fabrique`, `images-module-05/F5.1-modification-sans-suivi-de-stock` | Produits ; Modifier Carte microSD 128 Go ; Produit ; Prix ; Stock |
| F5.13 | `images-module-05/F5.13-stock-actuel-fiche` | Modifier Carte microSD 128 Go ; Produit ; Prix ; Stock |
| F5.2 | `images-module-05/F5.2-fournisseur-en-lecture-seule` | Modifier Carte microSD 128 Go ; Produit ; Prix ; Stock |
| F5.20 | `images-module-05/F5.20-liste-vide-des-produits` | Produits |
| F5.4 | `images-module-05/F5.4-code-barres-avertissement` | Modifier Carte microSD 128 Go ; Produit ; Prix ; Stock |
| F5.9 | `images-module-05/F5.9-mouvements-grand-livre` | Carte microSD 128 Go ; Produit ; Mouvements de stock |
| N19.1 | `images-module-19/N19.1-comptages-et-casses`, `images-module-19/N19.1-comptages-et-casses-lecture-seule`, `images-module-19/N19.1-comptages-et-casses-sans-stock`, `images-module-19/N19.1-comptages-et-casses-sans-valeur`, `images-module-19/N19.1-comptages-et-casses-vide` | Comptages et casses ; Fiches de stock ; Produits non comptés depuis plus de douze mois |
| N19.11 | `images-module-19/N19.11-produits-groupes-par-modele`, `images-module-19/N19.11-produits-groupes-par-modele-refus-deja-dans-le-modele`, `images-module-19/N19.11-produits-groupes-par-modele-vide` | Produits |
| N19.12 | `images-module-19/N19.12-fiche-modele`, `images-module-19/N19.12-fiche-modele-detacher`, `images-module-19/N19.12-fiche-modele-detacher-apres`, `images-module-19/N19.12-fiche-modele-vide` | Coque cuir iPhone 15 ; Modèle ; Déclinaisons ; Nouveau modèle |
| N19.2 | `images-module-19/N19.2-fiche-casse-validee-perte-vol-ou-destruction-acc`, `images-module-19/N19.2-fiche-comptage-brouillon`, `images-module-19/N19.2-fiche-comptage-code-barres-inconnu`, `images-module-19/N19.2-fiche-comptage-compte-sans-autorisation`, `images-module-19/N19.2-fiche-comptage-compteur`, `images-module-19/N19.2-fiche-comptage-ligne-changee`, `images-module-19/N19.2-fiche-comptage-produit-non-suivi`, `images-module-19/N19.2-fiche-comptage-quantite-negative`, `images-module-19/N19.2-fiche-comptage-validee`, `images-module-19/N19.2-fiche-inventaire-complet`, `images-module-19/N19.2-fiche-validee-comptage-ou-casse-vue-compte-sans` | Casse CAS-MTR-2027-0002 ; Fiche de casse ; Lignes ; Comptage partiel · Accessoires ; Fiche de comptage ; Ajouter à la fiche ; Lignes comptées ; Comptage partiel · Vitrine |
| N19.3 | `images-module-19/N19.3-valider-comptage-demarque-inconnue`, `images-module-19/N19.3-valider-comptage-partiel`, `images-module-19/N19.3-valider-comptage-sans-ecart`, `images-module-19/N19.3-valider-comptage-sans-valeur`, `images-module-19/N19.3-valider-comptage-simultane`, `images-module-19/N19.3-valider-inventaire-complet` | Comptage partiel · Accessoires ; Fiche de comptage ; Lignes comptées |
| N19.4 | `images-module-19/N19.4-casse-destruction-accident-sans-piece`, `images-module-19/N19.4-casse-destruction-avec-piece`, `images-module-19/N19.4-casse-destruction-invendu-neuf`, `images-module-19/N19.4-casse-don`, `images-module-19/N19.4-casse-motif-vide`, `images-module-19/N19.4-casse-objet-occasion`, `images-module-19/N19.4-casse-perte`, `images-module-19/N19.4-casse-quantite-trop-grande`, `images-module-19/N19.4-casse-sans-valeur`, `images-module-19/N19.4-casse-vol-avec-plainte`, `images-module-19/N19.4-casse-vol-sans-plainte`, `images-module-19/N19.4-don-valide-attestation-attendue`, `images-module-19/N19.4-don-valide-dont-attestation-beneficiaire-est-joi` | Destruction ; Fiche de casse ; Lignes ; Don ; Casse à motiver ; Perte ; Objet d’occasion ; Vol |
| N19.5 | `images-module-19/N19.5-feuille-de-comptage`, `images-module-19/N19.5-feuille-de-comptage-avec-livre` | Feuille de comptage ; Feuille de comptage · Accessoires |
| N19.6 | `images-module-19/N19.6-categorie-nom-en-double`, `images-module-19/N19.6-categories-et-unites`, `images-module-19/N19.6-unite-utilisee` | Catégories et unités ; Catégories ; Unités de vente |
| N19.8 | `images-module-19/N19.8-etiquettes-de-prix`, `images-module-19/N19.8-etiquettes-de-prix-planche-40` | Étiquettes de prix ; Produits ; Format ; Aperçu |
| N26.20 | `images-module-26/N26.20-produits-panneau-etablissement-vue-fontaine-admi`, `images-module-26/N26.20-produits-panneau-etablissement-vue-s-haddad-prop` | Produits |
| N5.1 | `images-module-05/N5.1-article-fabrique`, `images-module-05/N5.1-article-fabrique-restauration`, `images-module-05/N5.1-menu-sans-composant`, `images-module-05/N5.1-modification-article-fabrique`, `images-module-05/N5.1-reference-deja-prise` | Nouvel article fabriqué ; Article ; Prix et TVA ; Contributions comprises dans le prix ; Menu ; Pack protection iPhone 15 (coque + verre posé) |
| N5.2 | `images-module-05/N5.2-rattacher-fiche-produit-modele-declinaisons`, `images-module-05/N5.2-rattacher-fiche-produit-modele-declinaisons-apres` | Carte microSD 128 Go ; Produit ; Mouvements de stock |
| N5.8 | `images-module-05/N5.8-etat-du-stock`, `images-module-05/N5.8-etat-du-stock-aucun-stock`, `images-module-05/N5.8-etat-du-stock-date-a-venir` | Produits |

## Boutons qui ouvrent

- « Produits » (E12.6) : F12.9 · Produits
- « Nouvel article fabriqué » (E19.1) : N5.1 · Nouvel article fabriqué
- « Autres gestes de la liste » (E19.1)
- « État du stock à une date » (E19.1) : E19.12 · État du stock à une date · avec comptage
- « Nouveau produit N » (E19.1) : E3.6 · Nouveau produit
- « Produits 11 10 suivis en stock » (E19.1)
- « À réapprovisionner 1 Au seuil d’alerte ou en dessous » (E19.1)
- « En rupture 0 Aucune rupture » (E19.1)
- « Archivés 2 Retirés de la liste » (E19.1)
- « Grouper par modèle » (E19.1)
- « Colonnes » (E19.1)
- « Produit ↑ » (E19.1)
- « Stock ↕ » (E19.1)
- « PV TTC ↕ » (E19.1)
- « TVA ↕ » (E19.1)
- « Dernière vente ↕ » (E19.1)
- « Marge HT ↕ » (E19.1)
- « Voir Carte microSD 128 Go » (E19.1) : E19.2 · Fiche produit · mouvements
- « Comptages et casses » (E19.1) : N19.1 · Comptages et casses · lecture seule
- « Nouveau comptage » (E19.1) : N19.2 · Fiche de comptage · brouillon
- « Nouvelle fiche de casse » (E19.1) : N19.4 · Fiche de casse · motif à choisir
- « Catégories et unités » (E19.1) : N19.6 · Catégories et unités
- « Produits 10 10 suivis en stock » (E19.10)
- « Mouvements » (E19.2)
- « Achats » (E19.2) : E5.2 · Support voiture magnétique
- « Prix » (E19.2) : E5.2 · Carte microSD 128 Go
- « Comptage n° CMP-MTR-2027-0002 (écart −1) » (E19.2) : N19.2 · Fiche de comptage · validée
- « Casse n° CAS-MTR-2027-0002 · Destruction » (E19.2) : N19.2 · Casse validée : destruction · PILIQI
- « Don n° CAS-MTR-2027-0001 » (E19.2) : N19.2 · Comptage validé sans valeur · PILIQI
- « Voir Batterie externe 10 000 mAh » (E26.5) : E5.2 · Carte microSD 128 Go
- « Voir Câble USB-C 1 m » (E26.5) : E5.2 · Carte microSD 128 Go
- « Voir Chargeur USB-C 20 W » (E26.5) : E5.2 · Carte microSD 128 Go
- « Voir Coque silicone iPhone 15 » (E26.5) : E5.2 · Carte microSD 128 Go
- « Voir Écouteurs Bluetooth » (E26.5) : E5.2 · Carte microSD 128 Go
- « Voir Smartphone Galaxy A15 128 Go » (E26.5) : E5.2 · Carte microSD 128 Go
- « Voir Smartphone Redmi Note 13 » (E26.5) : E5.2 · Carte microSD 128 Go
- « Produits 11 11 suivis en stock » (F12.9)
- « Voir Smartphone Samsung Galaxy S23 · 128 Go · noir » (F12.9) : F12.9 · Produits
- « Produits 0 10 suivis en stock » (F5.20)
- « À réapprovisionner 0 Au seuil d’alerte ou en dessous » (F5.20)
- « CAS-MTR-2027-0005 » (N19.1) : N19.2 · Casse validée : destruction · PILIQI
- « CAS-MTR-2027-0003 » (N19.1) : N19.4 · Fiche de casse · don validé, attestation attendue
- « CMP-MTR-2027-0002 » (N19.1) : N19.2 · Fiche de comptage · validée
- « Nouveau modèle » (N19.11) : N19.11 · Produits · rattacher à un modèle
- « Voir Coque cuir iPhone 15 » (N19.11) : N19.12 · Fiche du modèle
- « Voir Coque cuir iPhone 15 Noir » (N19.11) : N19.12 · Fiche du modèle · déclinaison détachée · PILIQI
- « Voir Coque cuir iPhone 15 Marron » (N19.11) : N19.12 · Fiche du modèle · déclinaison détachée · PILIQI
- « Voir Coque cuir iPhone 15 Bleu » (N19.11) : N19.12 · Fiche du modèle · déclinaison détachée · PILIQI
- « Voir Support voiture magnétique » (N19.11) : E19.1 · Produits · catégorie et inventaire
- « Voir Verre trempé iPhone 15 » (N19.11) : E19.1 · Produits · catégorie et inventaire
- « Nouvelle catégorie » (N19.6) : N19.6 · Catégories et unités · nom déjà pris
- « Nouvelle unité » (N19.6) : N19.6 · Catégories et unités
- « i » (N19.8)

## Mène à

- `etablissement/factures-d-achat` : « ACH-MTR-2027-000095 »
- `etablissement/inventaire-d-ouverture` : « Nouvel article fabriqué »
- `etablissement/livre-de-police` : « Voir la ligne du livre MTR-086 »

## Tables

- `categories_produits` : catégorie des produits, des articles fabriqués et des services de l'établissement, ou modèle qui regroupe les tailles et les couleurs d'un même produit.
- `fiches_stock` : fiche de comptage ou de casse de l'établissement, seul document par lequel son stock s'ajuste à la main.
- `lignes_fiche_stock` : produit compté ou sorti par une fiche de stock, avec sa quantité, puis l'écart, le coût et la TVA que fige la validation.
- `mouvements_stock` : grand livre du stock : chaque entrée, sortie ou correction de coût d'un produit, le document qui la justifie, et la quantité, la valeur et le coût moyen du produit après elle.
- `pieces_fiche_stock` : fichier reçu d'un établissement hors des achats et du livre de police : pièce d'une fiche de stock, d'une preuve d'opération, d'un bordereau de détaxe, d'un chantier, d'un engagement d'un client ou d'une certification, et logo de l'établissement.
- `prix_de_vente` : chaque prix de vente qu'un produit, un article fabriqué ou un objet d'occasion a eu, avec sa date, son auteur et son origine.
- `produits` : fiche d'un produit acheté pour la revente, d'un article fabriqué ou préparé par l'entreprise, ou d'un objet d'occasion, avec son prix, son stock et son coût moyen.
- `totaux_ajustements_stock_jour` : quantités, valeur HT et TVA à reverser des fiches de stock validées d'un jour, par nature et par motif, tenues dans la transaction de chaque validation et recomptées chaque nuit.
- `totaux_stock_jour` : valeur du stock de l'établissement à la fin de chaque jour qui a un mouvement, et ses objets d'occasion, tenus dans la transaction de chaque mouvement et recomptés chaque nuit.
- `unites_produits` : unité de vente des produits et des articles fabriqués de l'établissement, avec son code de la facture électronique.

## Lot

- L17, L78, L96

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/outillage`, `commun/organisation`, `commun/demandes-repetees`, `commun/calcul-des-ventes`, `commun/stock`, `commun/tva-sur-la-marge`, `commun/lecture-seule-et-fermeture`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

<!-- RÈGLES -->
achats-et-stock.md:22
achats-et-stock.md:42
achats-et-stock.md:54
achats-et-stock.md:55
achats-et-stock.md:56
achats-et-stock.md:57
achats-et-stock.md:58
achats-et-stock.md:59
achats-et-stock.md:60
catalogue.md:37
catalogue.md:38
catalogue.md:39
catalogue.md:40
catalogue.md:41
catalogue.md:42
catalogue.md:43
catalogue.md:47
catalogue.md:48
catalogue.md:49
catalogue.md:50
catalogue.md:51
catalogue.md:52
catalogue.md:53
catalogue.md:54
catalogue.md:60
catalogue.md:70
catalogue.md:71
catalogue.md:72
catalogue.md:73
catalogue.md:74
catalogue.md:81
catalogue.md:82
emails-audit-fichiers.md:20
emails-audit-fichiers.md:21
