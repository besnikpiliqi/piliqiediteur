# Écrans des fonctions QL (option a) : écrans nouveaux, puis pages à changer

Préparé le 15/12/2026, corrigé le même jour d'après la relecture (`revue.md`). Rien n'est dessiné ni changé dans la maquette. Chaque page se dessine en clair et en sombre, à 1 280 px et à 390 px (le téléphone), comme toute page de la maquette. Les exemples suivent `donnees-fixes.md` (même dossier). Les numéros de lignes des règles sont ceux du commit 72d0745e, où les règles QL relues sont collées (commit 7ce99960) ; QL16 est retiré (`revue.md`, L28 ; `abonnements.md` l. 34).

Racine des dossiers : `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/`.

Numéros vérifiés libres le 15/12/2026 : N4.8, N5.10 à N5.15, N6.13 à N6.16, N7.10 à N7.13, N10.7 à N10.11, N19.11 à N19.14, SP14 et SP15.

## A. Écrans nouveaux (25)

### QL1 · Factures répétées (partie 6, `images-module-06/`)

| Page | Compte qui regarde | États | Modèle à suivre |
|---|---|---|---|
| N6.13 « Modèles répétés », onglet de « Factures » | K. Benali, responsable de Paris 11e · Oberkampf | vide : « Aucun modèle répété » et « Nouveau modèle » ; rempli : deux modèles (SAS Nettoyage Pro Est, actif, prochaine date 03/01/2028 ; SARL Café Oberkampf, « À revoir : le client est archivé ») ; refus : A. Morin, vendeur, ne voit que ses modèles (aucun), état illustratif (dans `m01.js` l. 128, il ne s'est jamais connecté) ; téléphone : chaque modèle en carte | `images-module-08/N8.7-contrats-de-location.html` (liste, bouton « À émettre (1) ») et `images-module-06/E6.2-factures-nature-et-recherche.html` (onglets de « Factures ») |
| N6.14 « Modèle répété » (création et fiche) | K. Benali | vide : « Nouveau modèle », client à choisir (jamais le client comptoir) ; rempli : le modèle de SAS Nettoyage Pro Est, rythme mensuel, le 3, à échoir (la période commence à la date prévue, imprimée « du 03/11/2027 au 02/12/2027 » sur sa première facture), sans fin, 94,80 € TTC, ses factures (FAC-PAR-2027-000303), boutons « Suspendre » et « Arrêter », aucun « Supprimer » ; refus : prix de ligne changé par A. Morin, sans l'autorisation des remises, état illustratif comme sur N6.13 : « Seul un compte autorisé à accorder des remises peut fixer ce prix. » ; téléphone : formulaire en une colonne | `images-module-08/N8.8-contrat-de-location.html` |
| N6.15 « À émettre » | K. Benali | vide : « Aucun brouillon à émettre » ; rempli : le brouillon du 03/12/2027 (période du 03/12/2027 au 02/01/2028, 94,80 €), case à cocher, « Émettre la sélection » ; refus : un brouillon à prix fixé sur le modèle, vu par A. Morin, état illustratif comme sur N6.13 : « À émettre par un compte autorisé à accorder des remises » ; téléphone : cartes et bouton en bas | `images-module-08/N8.7-contrats-de-location.html` (« À émettre ») |

Bande : `documents-de-vente.md` l. 115 à 120 (nouvelles), l. 25 (brouillon sans numéro), l. 39 (période « du … au … ») ; `tableau-de-bord.md` l. 22 (nouvelle) et l. 20 ; `prix-et-tva.md` l. 65 et l. 70 ; `hebergement-chantiers-location.md` l. 114 (précédent de « À émettre ») ; `outillage.md` l. 64 (tâches du calendrier, toutes les heures) ; `demandes-repetees.md` l. 34 (nouvelle).

### QL2 · Déclinaisons (partie 19, `images-module-19/`)

| Page | Compte qui regarde | États | Modèle à suivre |
|---|---|---|---|
| N19.11 « Produits » groupés par modèle | K. Benali, Paris 11e | vide : « Grouper par modèle » sans aucun modèle (la liste reste celle des fiches) ; rempli : « Coque cuir iPhone 15 », 3 déclinaisons, 13 en stock, dépliée en Noir, Marron, Bleu ; refus : rattacher une fiche qui a déjà une taille et une couleur prises dans ce modèle : « Ce modèle a déjà une déclinaison Noir. » ; téléphone : modèle en carte, déclinaisons dessous | `images-module-19/E19.1-produits.html` |
| N19.12 « Modèle » (fiche du modèle et sa grille) | K. Benali | vide : modèle nouveau sans déclinaison, « Les déclinaisons naissent d'un achat, d'un inventaire d'ouverture ou du livre de police » ; rempli : grille taille × couleur avec le stock de chaque case ; refus : « Détacher » une fiche : confirmation, rien d'autre ne change ; téléphone : grille en liste | `images-module-19/N19.2-fiche-comptage-brouillon.html` |
| N19.13 Saisie en grille dans « Nouvelle facture d'achat » | K. Benali | vide : grille vide du modèle ; rempli : Accessoires Pro Distribution, Noir 4, Marron 2, Bleu 6, PU HT 11,20 €, pas encore enregistrée ; refus : quantité non entière : « La quantité est un nombre entier. » ; téléphone : une ligne par case remplie | `images-module-05/E5.5-totaux-par-taux.html` |
| N19.14 Choix de la déclinaison à la caisse | K. Benali, responsable de Paris 11e (A. Morin ne s'est jamais connecté, `m01.js` l. 128) | vide : recherche « coque cuir » qui montre le modèle ; rempli : fenêtre Noir, Marron, Bleu, Marron choisi, panier à 29,90 € ; refus : déclinaison sans stock d'un établissement sans vente sans stock, comme toute fiche ; téléphone : fenêtre plein écran | `images-module-06/E6.1-caisse-remise-et-attente.html` |

Bande : `catalogue.md` l. 52 (nouvelle) et l. 51 ; `achats-et-stock.md` (un produit suivi naît d'un achat, d'un inventaire d'ouverture ou du livre de police, rappel de `CLAUDE.md`) ; `demandes-repetees.md` l. 34 (nouvelle).

### QL3 · Trésorerie à venir et paiement des achats

| Page | Partie et dossier | Compte qui regarde | États | Modèle à suivre |
|---|---|---|---|---|
| N10.7 « Trésorerie », onglet « Semaines à venir » | 10, `images-module-10/` | S. Haddad, propriétaire de SAS Mobile Express | vide : sans relevé importé, « Importez un relevé pour voir les semaines à venir », aucune courbe ; rempli : départ 201 774,00 € (dernier relevé de chaque compte et espèces des caisses, aucune remise de carte), treize semaines du lundi au dimanche, du 29/11/2027 au 27/02/2028, la semaine en cours d'abord, le retard compté dans elle, des montants par semaine seulement, sans nom, sans numéro de document et sans aucun montant saisi à la main, solde de 180 037,47 € en fin de période ; refus : un administrateur d'une sélection ne voit que ses établissements, la phrase « Montants des seuls établissements de votre portée » ; téléphone : tableau en cartes par semaine | `images-module-10/E10.4-tresorerie.html` et sa page à part `images-module-1d/images-module-10-E10.4-tresorerie.html` |
| N5.10 « Noter le paiement » (fenêtre de la fiche d'un achat) | 5, `images-module-05/` | H. Perrin, responsable de Montreuil | vide : fenêtre ouverte, date à choisir et mode parmi virement, prélèvement, chèque ou carte, jamais espèces ; rempli : ACH-MTR-2027-000088, 864,76 € restant à payer, le 03/12/2027, virement, fenêtre remplie et pas encore validée, avec la phrase « Une fois noté, l'achat est payé le 03/12/2027, sort des achats à payer et reste proposé à la banque, qui confirmera le paiement ; « Retirer » le remet tant qu'aucune opération ne l'a confirmé. » ; refus : date après aujourd'hui : « La date du paiement ne peut pas être après aujourd'hui. » ; téléphone : fenêtre plein écran | `images-module-05/E5.6-fiche-achat.html` |

Bande : `comptabilite.md` l. 94 et l. 106 (nouvelles), l. 92 (banque) et l. 105 (« Trésorerie ») ; `caisse-et-clotures.md` l. 27 (aucune espèce sortie d'une caisse pour un achat) ; `developpement.md` l. 37 (tables de totaux) ; `prix-et-tva-des-achats.md` l. 22 (nouvelle) ; `isolation-espace-de-la-societe.md` l. 73 (nouvelle) et l. 51 (banque) ; `abonnements.md` l. 33 (formules).

### QL4 · Commande au fournisseur (partie 5, `images-module-05/`)

| Page | Compte qui regarde | États | Modèle à suivre |
|---|---|---|---|
| N5.11 « Commandes », onglet de « Factures d'achat » | H. Perrin, Montreuil | vide : « Aucune commande » ; rempli : BC-MTR-2027-000001, Caisse Pro Solutions, « Envoyée » ; refus : un observateur n'a pas « Nouvelle commande » ; téléphone : cartes | `images-module-05/E5.4-liste-achats.html` |
| N5.12 « Nouvelle commande » | H. Perrin | vide : fournisseur à choisir ; rempli : Caisse Pro Solutions, une ligne Carte microSD 128 Go, 28 ; refus : fournisseur archivé : « Ce fournisseur est archivé : la commande ne peut pas partir. » ; téléphone : une colonne | `images-module-05/E5.5-totaux-par-taux.html` |
| N5.13 « Proposer depuis le stock bas » | H. Perrin | vide : « Aucun produit de ce fournisseur n'est sous son seuil » ; rempli : SD-128, ventes des 28 jours 26, seuil 3, stock 1, commandé 0, proposé 28 ; refus : formule Légère : l'entrée ne se montre pas, la phrase dit la formule qui l'a ; téléphone : liste | `images-module-05/E5.11-tableau-de-bord-stock-a-surveiller.html` |
| N5.14 « Commande » (fiche, envoi, PDF) | H. Perrin | vide : brouillon sans numéro ; rempli : BC-MTR-2027-000001 envoyée le 03/12/2027 à 16:05, son PDF et son envoi ; refus : « Annuler » une commande reçue en partie est refusé : « Une commande reçue en partie ne s'annule plus. » ; téléphone : une colonne | `images-module-05/E5.6-fiche-achat.html` et `images-module-26/N26.6-impression-fiche-d-une-facture.html` (aperçu imprimé) |
| N5.15 « Reprendre une commande » dans une nouvelle facture d'achat | H. Perrin | vide : aucune commande envoyée de ce fournisseur ; rempli : lignes non reçues de BC-MTR-2027-000001 reprises, numéro recopié dans le champ du bon de commande, pas encore enregistrée ; refus : quantité reçue au-dessus de la commande : avertie, sans refus ; téléphone : liste | `images-module-05/E5.5-totaux-par-taux.html` |

Bande : `achats-et-stock.md` l. 117 (nouvelle), l. 31 et l. 32 (champ du bon de commande) ; `abonnements.md` l. 33 ; `demandes-repetees.md` l. 34 (nouvelle).

### QL5 · Logo (partie 7, `images-module-07/`)

| Page | Compte qui regarde | États | Modèle à suivre |
|---|---|---|---|
| N7.10 « Logo » (fenêtre des paramètres « Factures et devis ») | H. Perrin, Montreuil | vide : aucun logo, « Déposer un logo (PNG ou JPEG, 1 Mo au plus) » ; rempli : logo-mobile-express.png, aperçu, « Remplacer », « Retirer », phrase « Vaut pour les documents émis à partir de maintenant » ; refus : SVG refusé : « Ce fichier n'est pas un PNG ou un JPEG : il n'a pas été envoyé. » ; téléphone : fenêtre plein écran | `images-module-07/E7.4-factures-et-devis-validite-et-conditions.html` |
| N7.11 « Aperçu du PDF avec le logo » | H. Perrin | rempli : un document d'exemple marqué « Exemple », sans numéro, le logo à gauche du nom de l'établissement ; vide : sans logo, l'en-tête de toujours ; refus : sans objet (aperçu sans geste) ; téléphone : aperçu réduit | `images-module-26/N26.6-impression-fiche-d-une-facture.html` |

Bande : `documents-de-vente.md` l. 62 (nouvelle) et l. 61 ; `emails-audit-fichiers.md` l. 86 (nouvelle), l. 95 et l. 101 ; `devis.md` l. 39 (« tel qu'il a été envoyé ») ; `demandes-repetees.md` l. 34 (nouvelle).

### QL6 · Indemnités kilométriques (partie 10, `images-module-10/`)

| Page | Compte qui regarde | États | Modèle à suivre |
|---|---|---|---|
| N10.8 « Ajouter un trajet » | N. Roux, vendeur de Montreuil | vide : premier trajet de l'année, champ « Kilomètres déjà indemnisés cette année hors de PILIQI » ; rempli : 02/12/2027, Montreuil – Reims, aller et retour, 320 km, Peugeot 208 5 CV, estimation 170,04 € « calculée à la validation », sur le cumul de 2027 de l'immatriculation GE-418-KT (4 800 km) ; refus : kilomètres non entiers ou nuls : « Les kilomètres sont un nombre entier, au moins 1. » ; téléphone : une colonne | `images-module-10/N10.4-deposer-une-note.html` |
| N10.9 « Mes véhicules » (profil) | N. Roux | vide : « Aucun véhicule » ; rempli : Peugeot 208, automobile, 5 CV, non électrique, GE-418-KT, carte grise déposée, bouton « Remplacer » (un véhicule qui porte un trajet validé ne change plus) ; refus : carte grise dans un format refusé (message des fichiers reçus) ; téléphone : carte | `images-module-2b/P15-profil-appareils-connexions.html` |
| N10.10 « État annuel des trajets » | N. Roux | vide : aucun trajet dans PILIQI, 4 800 km déclarés hors de PILIQI ; rempli : 2027, GE-418-KT, 4 800 km indemnisés hors de PILIQI et 320 km de trajets, 170,04 € de trajets, barème appliqué aux 5 120 km 3 222,84 €, écart 0,00 €, avec la phrase « Le barème des kilomètres de 2027 se publie au printemps 2028 ; d'ici là, l'écart se lit au dernier barème publié. » ; refus : sans objet (lecture) ; téléphone : tableau en cartes | `images-module-10/N10.4-mes-notes-de-frais.html` |
| N10.11 « Trajet » dans « Charges » de la société | S. Haddad, propriétaire | rempli : charge « Indemnités kilométriques », N. Roux, 170,04 €, « À valider » par le cabinet, pièce : état du trajet et carte grise ; vide : sans trajet ; refus : véhicule sans carte grise : « Ce trajet ne se validera qu'avec la carte grise du véhicule. » ; téléphone : une colonne | page à part `images-module-1d/images-module-10-E10.1-charges-entete-et-tva-du-mois.html` |

Bande : `charges-et-tva.md` l. 50 à 54 (nouvelles), l. 22 et l. 46 ; `comptabilite.md` l. 48 (nouvelle) ; `connexion-et-securite.md` l. 61 (nouvelle) ; `outillage.md` l. 61 (nouvelle) ; `isolation-et-lectures.md` l. 51 (nouvelle) ; `emails-audit-fichiers.md` l. 87 (nouvelle) ; `comptes-et-equipe.md` l. 60.

### QL7 · Bon de livraison (partie 7, `images-module-07/`)

| Page | Compte qui regarde | États | Modèle à suivre |
|---|---|---|---|
| N7.12 « Imprimer un bon de livraison » (fenêtre) | H. Perrin, Montreuil | rempli : FAC-MTR-2027-000394, Câble USB-C 1 m 10, Coque silicone iPhone 15 8, les frais de port non repris ; vide : un document sans bien n'a pas le bouton ; refus : quantité au-dessus de la facture : le champ ne monte pas au-delà, « Au plus 10, la quantité de la facture » ; téléphone : liste | `images-module-19/N19.8-etiquettes-de-prix.html` |
| N7.13 « Bon de livraison » imprimé (aperçu du navigateur) | H. Perrin | rempli : page A4, établissement, SAS Nettoyage Pro Est et l'adresse de sa fiche, 34 rue du Commerce, 93100 Montreuil (la facture n'a pas d'adresse de livraison distincte), « Facture FAC-MTR-2027-000394 du 19/11/2027 », lignes sans prix, cadres « Reçu le », « Nom », « Signature » ; vide, refus : sans objet ; téléphone : aperçu réduit | `images-module-26/N26.6-impression-fiche-d-une-facture.html` |

Bande : `documents-de-vente.md` l. 129 (nouvelle) et l. 19 (adresse de livraison) ; `ecrans.md` (un geste qui ne change que l'affichage n'appelle pas le serveur, point 8 du protocole).

### QL8 · Remise de fidélité (partie 6, `images-module-06/`)

| Page | Compte qui regarde | États | Modèle à suivre |
|---|---|---|---|
| N6.16 « Remise de fidélité proposée » à la caisse | H. Perrin, Montreuil | rempli : client Lucas Bernard, cumul 512,50 € HT depuis le 01/11/2027, seuil 500,00 €, « Appliquer 5 % » sur 59,80 €, total 56,81 €, la remise marquée « Fidélité » ; vide : Inès Garnier, sous le seuil, rien de proposé, la caisse dit sous son nom « Fidélité : encore 17,50 € HT », rien sur sa fiche ; refus : R. Diallo, vendeur sans l'autorisation des remises : « Remise de fidélité possible (5 %) : un compte autorisé à accorder des remises peut l'appliquer. » ; téléphone : bandeau au-dessus du total | `images-module-06/E6.1-caisse-remise-et-attente.html` |

Bande : `catalogue.md` l. 83 (nouvelle), l. 26 et l. 60 ; `prix-et-tva.md` l. 36, l. 65 et l. 74 ; `abonnements.md` l. 33.

### QL9 · Aide (site public, `site-public/`)

| Page | Compte qui regarde | États | Modèle à suivre |
|---|---|---|---|
| SP14 « Aide » (sommaire et recherche) | visiteur, sans compte | rempli : rubriques rangées comme les menus (Ventes, Achats, Charges, Paramètres…) ; vide : recherche « xyz », « Aucune page ne répond à « xyz » » ; refus : page d'aide inconnue, « Page introuvable. » ; téléphone : rubriques en accordéon | `site-public/SP10-aide-et-contact.html` |
| SP15 « Aide · Émettre les factures répétées » (page type) | visiteur | rempli : étapes, renvois, « Écrire à l'éditeur » en pied, « Texte à jour au 03/12/2027 », le jour des images, comme SP10 ; vide, refus : sans objet ; téléphone : une colonne | `site-public/SP13-avec-votre-comptable.html` |

Bande : `ecrans.md` l. 43 (nouvelle), l. 40 et l. 42 ; `nouveau-piliqi.md` l. 27 et l. 36.

### QL10

Aucun écran nouveau : il change des pages existantes (ci-dessous). QL16 (« Lien ouvert le … ») est retiré : ni écran ni page changée (`revue.md`, L28 ; `abonnements.md` l. 34).

## B. Pages existantes à changer (23 lignes, 30 fichiers)

Façons : « cabinet », écran du cabinet corrigé à sa place ; « claude », page de Claude corrigée à sa place ; « part », original de la maquette unique (pages E, écrans de `modeles/ecrans/`) corrigé sur une page à part de `images-module-1d/`, nommée `images-module-XX-<page>.html` ; « copie », copie identique recopiée après sa source.

| QL | Page | Façon | Ce qui change |
|---|---|---|---|
| QL1 | `images-module-06/E6.2-factures-nature-et-recherche.html` | part, nouvelle page à part `images-module-1d/images-module-06-E6.2-factures-nature-et-recherche.html` | onglets « Modèles répétés » et « À émettre (n) » de « Factures » |
| QL2 | `images-module-19/E19.1-produits.html` | part, nouvelle page à part `images-module-1d/images-module-19-E19.1-produits.html` | bascule « Grouper par modèle » et bouton « Nouveau modèle » ; Montreuil n'a aucun modèle, ses 10 produits restent tels quels |
| QL2 | `images-module-05/E5.2-fiche-produit-prix.html` | part, nouvelle page à part `images-module-1d/images-module-05-E5.2-fiche-produit-prix.html` | champ « Modèle : — » et « Rattacher à un modèle » |
| QL2 | `images-module-19/N19.8-etiquettes-de-prix.html` | claude | choisir un modèle ajoute toutes ses déclinaisons |
| QL3 | `images-module-1d/images-module-10-E10.4-tresorerie.html` | part, corriger la page à part existante | onglets « Aujourd'hui » et « Semaines à venir » ; « Fournisseurs à payer » devient le restant à payer des achats non payés |
| QL3 | `images-module-1d/images-module-10-E10.4-tresorerie-sans-releve.html` | part, corriger la page à part existante | l'onglet « Semaines à venir » dit qu'il faut un relevé |
| QL3, QL4 | `images-module-05/E5.4-liste-achats.html` | part, nouvelle page à part `images-module-1d/images-module-05-E5.4-liste-achats.html` | colonne « Échéance · Payée le » ; onglet « Commandes » |
| QL3, QL4 | `images-module-05/E5.5-totaux-par-taux.html` | part, nouvelle page à part `images-module-1d/images-module-05-E5.5-totaux-par-taux.html` | champ « Échéance » ; bouton « Reprendre une commande » |
| QL3 | `images-module-05/E5.6-fiche-achat.html` | part, nouvelle page à part `images-module-1d/images-module-05-E5.6-fiche-achat.html` | « Échéance 13/12/2027 », « Restant à payer 864,76 € », bouton « Noter le paiement » |
| QL3 | `images-module-10/N10.5-banque-comptes-et-operations.html` | claude | une opération proposée contre une facture d'achat et son restant à payer |
| QL5 | `images-module-07/E7.4-factures-et-devis-validite-et-conditions.html` | part, nouvelle page à part `images-module-1d/images-module-07-E7.4-factures-et-devis-validite-et-conditions.html` | bloc « Logo » (sans logo) et son bouton |
| QL6 | `images-module-10/N10.4-mes-notes-de-frais.html` | claude | bouton « Ajouter un trajet » à côté de « Déposer une note de frais » |
| QL6 | `images-module-10/N10.4-deposer-une-note.html` | claude | lien « C'est un trajet avec mon véhicule ? Ajouter un trajet » |
| QL6 | `images-module-2b/P15-profil-appareils-connexions.html` | claude | entrée « Mes véhicules » dans le profil |
| QL7 | `images-module-07/E7.6-fiche-facture-envois.html` | part, nouvelle page à part `images-module-1d/images-module-07-E7.6-fiche-facture-envois.html` | bouton « Imprimer un bon de livraison » |
| QL7 | `images-module-1d/images-module-07-E7.2-fiche-devis-accepte-envois.html` | part, corriger la page à part existante | bouton « Imprimer un bon de livraison » |
| QL8 | `images-module-05/E5.9-prix-de-vente.html` | part, nouvelle page à part `images-module-1d/images-module-05-E5.9-prix-de-vente.html` | bloc « Remise de fidélité » : seuil 500,00 € HT, 5 %, depuis le 01/11/2027 |
| QL9 | `site-public/SP10-aide-et-contact.html` | claude | lien « L'aide, geste par geste » vers SP14 |
| QL9 | `images-module-06/E6.11-paiement-titres-restaurant-et-bulle.html` | part, nouvelle page à part `images-module-1d/images-module-06-E6.11-paiement-titres-restaurant-et-bulle.html` | la bulle « i » finit par « En savoir plus » |
| QL10 | `images-module-26/E26.1-menu-du-compte-etablissement-ouvert.html` et `E26.1-menu-du-compte-etablissement-informations-legales.html` | part, deux nouvelles pages à part `images-module-1d/images-module-26-E26.1-…` | « Écrire à l'éditeur » après « Aide et contact » |
| QL10 | `images-module-1d/images-module-26-E26.2-menu-du-compte-societe-ouvert.html` et `…-E26.2-menu-du-compte-societe-informations-legales.html` | part, corriger les pages à part existantes | même entrée |
| QL10 | `images-module-26/R26.1-menu-du-compte-du-cabinet-ouvert.html` et `R26.1-menu-du-compte-du-cabinet-informations-legales.html` ; `images-module-1d/NC1-menu-du-compte-administration-du-cabinet.html` | cabinet pour R26.1, corrigé à sa place, et ses pages à part existantes de `images-module-1d/` corrigées de même ; claude pour NC1 | même entrée |
| QL10 | `images-module-26/F26.20-menu-du-compte-panneau-proprietaire.html` et `F26.20-menu-du-compte-panneau-administrateur.html` | claude | la bande dit « Les quatre entrées de E26.1 s'y ajoutent aussi » |

Les 23 lignes ci-dessus réunissent les pages qui vont ensemble (deux menus E26.1, deux menus E26.2, deux F26.20, R26.1 avec ses deux pages à part et NC1) : 30 fichiers en tout : 12 originaux corrigés sur une page à part nouvelle, 7 pages à part existantes corrigées (E10.4 et sa page sans relevé, E7.2 du devis accepté, les deux E26.2 et les deux pages à part de R26.1), 2 pages du cabinet corrigées à leur place (R26.1) et 9 pages de Claude.

Ne changent pas : `E26.1-menu-du-compte-etablissement-ferme.html` (menu fermé) ; `N7.1-lien-devis-professionnel.html` (le devis montré est envoyé avant tout logo) ; `F11.2-a-faire-et-a-surveiller-montreuil.html` (aucun modèle répété à Montreuil) ; `E4.3-fiche-client-professionnel.html` (la remise de fidélité ne met rien sur la fiche).
