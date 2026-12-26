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

- « Produits » (entrée de menu) : Menus de la maquette : propriétaire, administrateur, responsable, vendeur, observateur, jamais dans un établissement d’un cabinet. Accès : selon les autorisations d’établissement cochées (« Comptes et équipe »).

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Créer | E3.6, E8.5, F3.14 | Crée la fiche d’un produit avec son prix de vente. | `produits`, `prix_de_vente`, `sequences_documents` | ACS22, CAT54, CAT70 |
| Appliquer le prix du barème | E5.2 | Enregistre le prix du barème sur la fiche et ôte « Prix à revoir ». | `produits`, `prix_de_vente` | PTV29 |
| Sauvegarder les modifications | E19.3, E5.3, F19.2, F5.1, F5.13, F5.2, F5.4 | Enregistre la fiche modifiée et, s’il change, son nouveau prix de vente. | `produits`, `prix_de_vente` | CAT54, CAT70 |
| Rattacher | N19.11, N5.2 | Rattache la fiche choisie à un modèle. | `produits` | CAT52 |
| Détacher | N19.12 | Confirmé, détache la déclinaison de son modèle. | `produits` | CAT52 |
| Ajouter un produit (comptage) | N19.2, N19.4 | Ajoute à la fiche de comptage la quantité comptée d’un produit, avec son auteur et l’instant. | `fiches_stock`, `lignes_fiche_stock` | ACS76 |
| Enregistrer le brouillon | N19.2, N19.4 | Enregistre la fiche de comptage ou de casse en brouillon. | `fiches_stock`, `lignes_fiche_stock` | ACS75 |
| Valider le comptage | N19.2, N19.3 | Confirmé, numérote la fiche, fige les écarts, ajuste le stock et calcule la TVA à reverser. | `fiches_stock`, `lignes_fiche_stock`, `sequences_documents`, `mouvements_stock`, `produits`, `totaux_stock_jour`, `totaux_ajustements_stock_jour`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer` | ACS75, ACS77, ACS79 |
| Joindre une pièce | N19.4 | Joint à la fiche de casse sa pièce (constat, déclaration, photo, récépissé). | `fichiers_en_controle`, `pieces_fiche_stock` | ACS78, EAF87 |
| Valider la fiche | N19.4 | Confirmé, numérote la fiche de casse, sort le stock et calcule la TVA à reverser. | `fiches_stock`, `lignes_fiche_stock`, `sequences_documents`, `mouvements_stock`, `produits`, `totaux_stock_jour`, `totaux_ajustements_stock_jour`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `mentions_rachat`, `livres_police`, `contrats_depot`, `totaux_depots_jour` | ACS78, ACS79, LDP76 |
| Joindre l’attestation | N19.4 | Joint à un don validé l’attestation du bénéficiaire. | `fichiers_en_controle`, `pieces_fiche_stock` | ACS80, EAF87 |
| Archiver (catégorie ou unité) | N19.6, N5.1 | Confirmé, archive une catégorie ou une unité, qui ne se choisit plus. | `categories_produits`, `unites_produits` | CAT81 |
| Archiver (fiche) | N19.6, N5.1 | Archive la fiche de l’article. | `produits` | CAT42 |
| Renommer | N19.6 | Renomme une catégorie ou une unité. | `categories_produits`, `unites_produits` | CAT81 |
| Restaurer (catégorie ou unité) | N19.6 | Restaure une catégorie ou une unité archivée. | `categories_produits`, `unites_produits` | CAT81 |
| Enregistrer | N5.1 | Crée l’article fabriqué avec son prix et ses taux. | `produits`, `prix_de_vente`, `sequences_documents` | CAT37, CAT39 |
| Restaurer (fiche) | N19.6 | Restaure une fiche archivée. | `produits` | CAT42 |
| Supprimer le brouillon | N19.2, N19.4 | Confirmé, supprime la fiche de stock en brouillon, ses lignes et ses pièces. | `fiches_stock`, `lignes_fiche_stock`, `pieces_fiche_stock` | ACS75 |
| Créer le modèle | N19.12 | Crée un modèle qui regroupe des fiches. | `categories_produits` | CAT52 |
| Archiver le modèle | N19.12 | Archive le modèle, qui reste sur ses fiches. | `categories_produits` | CAT52 |
| Créer la catégorie | N19.6 | Crée une catégorie de l’établissement. | `categories_produits` | CAT81 |
| Créer l’unité | N19.6 | Crée une unité de vente avec son code de la facture électronique. | `unites_produits` | CAT81 |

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

### Clients, produits, fournisseurs

- Clients, produits, fournisseurs (CAT18) :
  - [CAT37] Article fabriqué ou préparé par l'entreprise (pain, plat, meuble, panier de légumes) :
    - [CAT38] tout établissement en crée au catalogue, à côté des produits et des services, par qui gère le catalogue de l'établissement (l'autorisation se règle dans « Comptes et équipe ») ;
    - [CAT39] il se vend à son prix TTC et au taux de sa fiche, saisis à sa création et modifiables ensuite, sans barème, sans fournisseur, sans achat ni coût moyen ;
    - [CAT40] sa vente est une livraison de biens, sauf, dans un établissement « Restauration », une vente « Sur place », qui est une prestation de services de restauration, comme l'impose la loi (voir « Prix et TVA des ventes », « Biens et services ») ;
    - [CAT41] il n'a jamais de stock : la base refuse tout mouvement de stock pour lui (voir « Achats et stock ») ;
    - [CAT42] sa référence suit la règle des références des produits, et sa fiche s'archive et se restaure comme celle d'un produit.
  - [CAT43] Dans un établissement qui a coché « Restauration », chaque produit et chaque article fabriqué a deux taux, sur place et à emporter, que PILIQI propose et que la fiche garde une fois confirmés (voir « Prix et TVA des ventes ») ; un menu à prix unique qui mêle plusieurs taux garde sur sa fiche ses composants et leur prix TTC à la carte, sans lesquels il ne se vend pas.
  - [CAT47] La fiche d'un produit et d'un article fabriqué porte « Éco-contribution DEEE (TTC, comprise dans le prix) » et « Copie privée (TTC, comprise dans le prix) », montants unitaires vides par défaut, modifiables à tout moment par qui modifie la fiche, chaque changement inscrit au journal d'audit ; la fiche d'un objet d'occasion n'a pas d'éco-contribution, due seulement sur un équipement neuf ; PILIQI n'a pas de champ pour l'éco-contribution de l'ameublement ; chaque ligne de vente les recopie (voir « Prix et TVA des ventes », « Documents de vente ») (décision de Claude).
    - [CAT48] Sur la fiche d'un objet d'occasion, « Copie privée » reste vide par défaut, jamais proposée d'office ; sa bulle dit : « Le barème des téléphones et tablettes reconditionnés est plus bas que celui des appareils neufs. Votre fournisseur ou votre comptable vous dit si vous la devez. » ; PILIQI ne dit pas qui en est redevable (code de la propriété intellectuelle, L. 311-4 ; décision n° 23 de la commission de la copie privée du 12/01/2023) (décision de Claude).
  - [CAT49] La fiche d'un produit suivi en stock porte aussi les cases « Denrée alimentaire ou aliment pour animaux de compagnie revendu en l'état au consommateur » et « Prix imposé (livre) », décochées par défaut, qui règlent son seuil de revente à perte et son barème (voir « Prix et TVA des ventes », « Arrondi du prix de vente ») (décision de Claude).
  - [CAT50] La fiche d'un produit et d'un article fabriqué, objet d'occasion compris, porte la case « Garantie légale de conformité à mentionner », décochée par défaut, que la société coche pour les biens que liste la loi ; sa bulle les nomme : appareils électroménagers, équipements informatiques, produits électroniques grand public, téléphones, appareils photo, appareils de bricolage ou de jardinage à moteur électrique ou thermique, jeux et jouets (consoles comprises), articles de sport, montres et horlogerie, articles d'éclairage et luminaires, lunettes de protection solaire, éléments d'ameublement (code de la consommation, D. 211-6). Chaque ligne de vente la recopie, figée à l'émission ; son effet est dans « Documents de vente » et « Caisse et clôtures » (décision de Claude).
  - [CAT51] Chaque taille et chaque couleur d'un même modèle est une fiche de produit à part, avec sa taille et sa couleur ; la liste des produits se filtre par taille et par couleur ; le regroupement par modèle attend la partie 19 (décision de Claude, option recommandée).
  - [CAT52] Déclinaisons (le regroupement par modèle qu'attendait la partie 19, dont les écrans viennent avec elle) : un modèle de l'établissement regroupe les fiches de produit qui ne diffèrent que par leur taille et leur couleur, une seule fiche par taille et couleur dans un modèle ; chaque déclinaison reste une fiche à part entière (référence, code-barres, prix, stock, seuil, mouvements) et vise son modèle par (etablissement_id, modele_id) ; le modèle, donnée de l'établissement (`BelongsToEtablissement`), désignée par son uuid et contrôlée par `app:verifier-isolation`, a un nom unique dans l'établissement sans tenir compte de la casse ni des accents, une référence et une catégorie facultatives, se gère par qui crée et modifie les fiches de produit et ne se supprime jamais : archivé, il reste sur ses fiches ; il n'a ni prix, ni stock, ni TVA : il sert seulement à grouper la liste des produits, à chercher, à saisir les quantités en grille (taille × couleur) dans une facture d'achat, un inventaire d'ouverture et une fiche de comptage, chaque case remplie y étant une ligne, à imprimer les étiquettes et à choisir la déclinaison à la caisse ; une déclinaison suivie en stock ne naît, comme tout produit suivi, que de la validation d'une facture d'achat, d'un inventaire d'ouverture ou du livre de police ; une fiche existante se rattache à un modèle ou s'en détache sans rien changer de ses documents ni de son stock (décision de Claude, option recommandée).
  - [CAT53] La fiche d'un produit porte, facultatives, sa quantité nette et son unité de mesure, qui ne servent qu'au prix à l'unité de mesure de ses étiquettes (voir « Étiquettes de prix »), jamais à la quantité vendue (décision de Claude, option recommandée).
  - [CAT54] La fiche d'un produit a un onglet « Prix » : chaque prix de vente, avec sa date, son auteur et son origine (achat, inventaire, livre de police, fiche), en ajout seul, et « Prix le plus bas des 30 derniers jours : X € », prix de référence d'une annonce de réduction (code de la consommation, L. 112-1-1) (décision de Claude, option recommandée).
  - [CAT60] PILIQI ne vend ni carte cadeau ni bon d'achat, pas même comme un produit ordinaire : aucun produit, aucun mode de paiement ni aucun écran ne sert à en vendre ou à en encaisser, et la maquette, la démonstration et les données d'exemple n'en montrent aucun ; le seul bon est le bon d'avoir d'un retour (voir « Paiements et avoirs, demandes répétées »).
  - [CAT70] Une référence produit est unique dans l'établissement sans tenir compte de la casse (« ABC » et « abc » sont la même référence) et s'enregistre telle que saisie. Elle est facultative : quand elle manque, elle prend la forme « P » suivie de six chiffres au moins (« P000123 »), tirée d'une séquence de l'établissement, sans code d'établissement ni année ; si cette référence est déjà prise, la séquence passe au numéro suivant, dans la même transaction (décision de Claude, option recommandée).
    - [CAT71] La forme « OCC- » suivie du numéro d'ordre du livre de police (« OCC-000045 ») est réservée aux objets d'occasion nés du livre de police : toute autre référence de cette forme, sans tenir compte de la casse, est refusée : « Cette forme de référence est réservée aux objets du livre de police. » (décision de Claude, option recommandée).
  - [CAT72] Un produit se cherche aussi par son code-barres scanné.
    - [CAT73] Un code-barres n'est pas unique : deux produits de l'établissement peuvent le partager (un article et son lot) ; la fiche avertit, sans refuser, quand il est déjà porté par un autre produit, et le scan propose alors tous les produits qui le portent (décision de Claude).
  - [CAT74] Quand la liste des produits montre une marge HT, celle d'un objet d'occasion au régime de la marge se calcule depuis sa marge (prix de vente TTC moins prix d'achat, moins la TVA de cette marge), jamais depuis un prix de vente HT.
  - [CAT81] Catégories et unités (décision de Claude) : chaque établissement a ses catégories, pour ses produits, ses services et ses articles fabriqués, et ses unités de vente des produits et des articles fabriqués, chacune avec son code de la facture électronique, tiré d'une liste fermée d'unités qui se comptent en nombres entiers, « unité » (C62) par défaut ; leur nom est unique dans l'établissement, sans tenir compte de la casse ni des accents ; aucune ne se supprime : archivée, elle reste sur ses fiches et ne se choisit plus ; les gère qui crée et modifie les fiches qu'elles classent ; chaque ligne de vente et d'achat recopie l'unité de son produit, figée à son enregistrement, et un changement d'unité ne touche aucun document enregistré ; la création, le renommage et l'archivage s'inscrivent au journal d'audit.
  - [CAT82] Étiquettes de prix (décision de Claude, option recommandée) : pour les produits choisis, PILIQI imprime depuis le navigateur, sans appeler le serveur, le nom, le prix TTC et, quand la fiche a une quantité nette, le prix au kilogramme, au litre ou au mètre, calculé à l'affichage (prix TTC ÷ quantité nette ramenée à cette unité, arrondi au centime) ; il ne vend jamais au poids, au volume ni à la longueur (C. consom., L. 112-1).

### Achats et stock

- Achats et stock (ACS21) :
  - [ACS22] Un produit suivi en stock y naît seulement de la validation d'une facture d'achat ou d'un inventaire d'ouverture (stock existant au démarrage d'un établissement, avec son coût unitaire HT), qui exige aussi le droit de créer des produits, ou de l'inscription d'un objet d'occasion au livre de police : un rachat ou, avec la partie 7 de la base de données, un dépôt-vente (voir « Livre de police et objets d'occasion ») ; aucun écran ni aucun autre code ne crée un produit suivi en stock autrement.
  - [ACS42] Un produit se modifie ensuite dans « Produits », sauf son fournisseur et ses données d'achat (coût moyen, quantités reçues), que seuls les achats, les retours, les inventaires et les pièces de correction du livre de police font évoluer. Le fournisseur d'un produit est celui de son dernier achat validé, même saisi à la main. Modifier une facture d'achat validée exige l'autorisation de valider et porte sur les mêmes champs qu'à la saisie, sans retirer aucun fichier (décision de Claude) ; elle ne se modifie plus dès qu'un rachat ou un avoir fournisseur la vise.
  - [ACS54] Coût d'entrée et coût moyen (décision de Claude) :
    - [ACS55] le coût d'entrée d'une ligne d'achat est son HT net de la facture (remise de la ligne et escompte déduit sur la facture déduits, voir « Prix et TVA des achats »), plus sa part des frais d'approche et des droits de douane, plus la TVA ou la taxe de sa pièce quand elle n'est pas récupérable (franchise en base, remboursement forfaitaire agricole, activité exonérée de TVA, établissement hors des territoires de la TVA) ; son coût unitaire est ce coût ÷ la quantité, au dix-millième le plus proche, un demi au-dessus ;
    - [ACS56] le stock se valorise au coût moyen pondéré, seule méthode de PILIQI, la même chaque année ; après une entrée, il vaut (valeur du stock + coût d'entrée de la ligne) ÷ (quantité en stock + quantité entrée), au dix-millième le plus proche (10 en stock à 4,0000 € et 10 entrés à 5,0000 € : 4,5000 €) ;
    - [ACS57] quand le stock avant l'entrée est nul ou négatif (vente sans stock), le coût moyen devient le coût d'entrée unitaire, et la valeur la quantité après l'entrée × ce coût, jamais sous 0 € (− 2 en stock, 10 entrés à 5,0000 € : 8 en stock à 5,0000 €, valeur 40,00 €) ;
    - [ACS58] une vente sort au coût moyen sans le changer ;
    - [ACS59] chaque mouvement garde la quantité, la valeur et le coût moyen du produit après lui ; la valeur du stock à une date se lit au dernier mouvement de chaque produit à cette date, jamais en rejouant le grand livre.
  - [ACS60] Un retour au fournisseur sort au coût de la ligne d'achat retournée, ou au coût de sa part pour un objet d'occasion, et recalcule le coût moyen ; la valeur d'un stock ne descend jamais sous 0 €.

### E-mails, journal d'audit, téléchargements, fichiers reçus

- E-mails (EAF14) :
  - [EAF20] Les alertes de stock bas ou négatif vont au propriétaire de la société, aux responsables de l'établissement et à toute autre personne qui a accès à l'établissement et y a l'autorisation « Produits : ajuster le stock (comptage, casse) et recevoir les alertes de stock » (administrateurs, vendeurs et observateurs), jamais à un compte d'un cabinet ; la même autorisation donne les ajustements du stock (voir « Achats et stock ») (décision de Claude).
    - [EAF21] Le « stock à surveiller » se met à jour aussitôt dans PILIQI ; l'e-mail part une fois par jour, à l'heure de l'établissement, un récapitulatif par destinataire des produits passés ce jour-là sous leur seuil ou en négatif, jamais un e-mail par franchissement (décision de Claude, option recommandée).
