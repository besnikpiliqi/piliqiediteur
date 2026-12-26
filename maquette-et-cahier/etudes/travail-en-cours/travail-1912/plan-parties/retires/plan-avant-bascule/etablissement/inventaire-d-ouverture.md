---
paths:
  - "app/Domain/Stock/**/*Inventaire*"
  - "app/Filament/App/**/*Inventaire*"
  - "app/Policies/*Inventaire*"
  - "tests/**/*Inventaire*"
  - "database/migrations/*_create_imports_fichiers_table.php"
  - "database/migrations/*_create_inventaires_ouverture_table.php"
  - "database/migrations/*_create_lignes_import_fichier_table.php"
  - "database/migrations/*_create_lignes_inventaire_ouverture_table.php"
---

# Inventaire d’ouverture

Inventaire d’ouverture de l’établissement (route `inventaire-ouverture`) : saisie ou import, application qui crée les produits suivis en stock.

## Boutons qui l’ouvrent

- « Inventaire d’ouverture » (entrée de menu) : Menus de la maquette : propriétaire, administrateur, responsable, observateur. Accès : selon les autorisations d’établissement cochées (`comptes-et-equipe.md`).

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Enregistrer le brouillon | E19.4, N5.2 | Enregistre l’inventaire en brouillon avec ses lignes. | `inventaires_ouverture`, `lignes_inventaire_ouverture` | achats-et-stock.md:37, achats-et-stock.md:43 |
| Valider l’inventaire | E19.4, N5.2 | Confirmé, numérote l’inventaire, crée ses produits et entre leur stock au coût saisi. | `inventaires_ouverture`, `lignes_inventaire_ouverture`, `produits`, `prix_de_vente`, `mouvements_stock`, `totaux_stock_jour`, `sequences_documents` | achats-et-stock.md:37, achats-et-stock.md:38, achats-et-stock.md:39 |
| Supprimer le brouillon | E19.4, N5.2 | Confirmé, supprime le brouillon et ses lignes. | `inventaires_ouverture`, `lignes_inventaire_ouverture` | achats-et-stock.md:37 |
| Créer le brouillon d’inventaire | N19.7 | Applique l’import : un brouillon d’inventaire à partir des lignes retenues. | `inventaires_ouverture`, `lignes_inventaire_ouverture`, `imports_fichiers`, `lignes_import_fichier` | achats-et-stock.md:41, catalogue.md:78 |
| Choisir un fichier | N19.7 | Lit le fichier déposé et garde ses lignes contrôlées pour l’aperçu. | `imports_fichiers`, `lignes_import_fichier` | achats-et-stock.md:41, catalogue.md:78 |

### Sans effet

- Ajouter un produit
- Importer un fichier
- Télécharger le modèle Un fichier CSV avec les colonnes de l’inventaire d’ouverture et un…
- Télécharger les lignes refusées Le rapport, avec le rang et la raison de chaque ligne.

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E19.4 | `images-module-19/E19.4-apres-premiere-vente`, `images-module-19/E19.4-inventaire-saisie`, `images-module-1d/images-module-19-E19.4-liste-inventaires-apres-vente`, `images-module-1d/images-module-19-E19.4-liste-inventaires-avant-vente` | Nouvel inventaire d’ouverture ; Inventaire d’ouverture ; En-tête ; Produits comptés |
| E26.5 | `images-module-1d/images-module-26-E26.5-liste-inventaire-telephone` | Inventaire d’ouverture |
| E5.8 | `images-module-1d/images-module-05-E5.8-fiche-inventaire`, `images-module-1d/images-module-05-E5.8-liste-inventaires` | Inventaire INV-MTR-2027-0001 ; Inventaire d’ouverture ; Lignes |
| F19.2 | `images-module-19/F19.2-bandeau-inventaire` | Inventaire d’ouverture |
| F19.4 | `images-module-19/F19.4-liste-inventaires-raison-du-bouton` | Inventaire d’ouverture |
| F5.11 | `images-module-05/F5.11-inventaire-bouton-actif` | Inventaire d’ouverture |
| F5.13 | `images-module-05/F5.13-bandeau-inventaire` | Inventaire d’ouverture |
| F5.19 | `images-module-05/F5.19-numero-d-inventaire` | Inventaire d’ouverture |
| N19.7 | `images-module-19/N19.7-import-inventaire-apercu`, `images-module-19/N19.7-import-inventaire-deja-importe`, `images-module-19/N19.7-import-inventaire-deja-vendu`, `images-module-19/N19.7-import-inventaire-en-cours`, `images-module-19/N19.7-import-inventaire-fichier`, `images-module-19/N19.7-import-inventaire-fichier-refuse-modele`, `images-module-19/N19.7-import-inventaire-repris`, `images-module-19/N19.7-import-inventaire-resultat-partiel` | Inventaire d’ouverture |
| N26.20 | `images-module-26/N26.20-inventaire-ouverture-panneau-etablissement-vue-f`, `images-module-26/N26.20-inventaire-ouverture-panneau-etablissement-vue-s` | Inventaire d’ouverture |
| N5.2 | `images-module-05/N5.2-apres-premiere-vente`, `images-module-05/N5.2-inventaire-saisie`, `images-module-05/N5.2-inventaire-validation` | Nouvel inventaire d’ouverture ; Inventaire d’ouverture ; En-tête ; Produits comptés |

## Boutons qui ouvrent

- « Inventaire d’ouverture » (E19.4) : E19.4 · Inventaire d’ouverture · après la première vente
- « Retour à l’inventaire » (E19.4) : E19.4 · Inventaire d’ouverture · après la première vente
- « i » (E19.4)
- « Inventaires d’ouverture » (E19.4)
- « Afficher » (E19.4) : E5.8 · Inventaire INV-MTR-2027-0001
- « Nouvel inventaire d’ouverture » (E19.4) : E19.4 · Inventaire d’ouverture · saisie
- « Ouvrir le brouillon » (N19.7) : E19.4 · Inventaire d’ouverture · saisie

## Mène à

- `etablissement/factures-d-achat` : « Voir les factures d’achat »
- `etablissement/produits` : « Carte microSD 128 Go », « Comptages et casses »

## Tables

- `imports_fichiers` : import d'un fichier de clients, de services, d'articles fabriqués ou d'un inventaire d'ouverture dans un établissement, avec son état, ses comptes de lignes et son fichier.
- `inventaires_ouverture` : stock existant au démarrage d'un établissement, avec son coût, sans TVA ni fournisseur ; sa validation crée ses produits et entre leur stock.
- `lignes_import_fichier` : ligne lue dans un fichier importé dans un établissement, avec son contrôle et son choix dans l'aperçu.
- `lignes_inventaire_ouverture` : produit suivi en stock à créer par un inventaire d'ouverture, avec sa quantité et son coût ; dans un établissement « Objets d'occasion », objet déjà en stock avec son numéro dans l'ancien livre de police.

## Lot

- L19, L78

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/outillage`, `commun/organisation`, `commun/demandes-repetees`, `commun/stock`, `commun/calcul-des-ventes`, `commun/lecture-seule-et-fermeture`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

<!-- RÈGLES -->
achats-et-stock.md:37
achats-et-stock.md:38
achats-et-stock.md:39
achats-et-stock.md:40
achats-et-stock.md:41
