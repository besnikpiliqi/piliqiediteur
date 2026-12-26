---
paths:
  - "app/Domain/Occasion/**"
  - "app/Filament/App/**/*{Rachat,LivreDePolice,Deposant,DepotVente,Occasion}*"
  - "app/Policies/*{Rachat,LivreDePolice,Deposant,DepotVente,Occasion}*"
  - "tests/**/*{Rachat,LivreDePolice,Deposant,DepotVente,Occasion}*"
  - "database/migrations/*_create_consultations_livre_table.php"
  - "database/migrations/*_create_contrats_depot_table.php"
  - "database/migrations/*_create_livres_police_table.php"
  - "database/migrations/*_create_mentions_rachat_table.php"
  - "database/migrations/*_create_objets_rachetes_table.php"
  - "database/migrations/*_create_pieces_rachat_table.php"
  - "database/migrations/*_create_presentations_livre_table.php"
  - "database/migrations/*_create_rachats_table.php"
  - "database/migrations/*_create_totaux_depots_jour_table.php"
---

# Livre de police

Livre de police de l’établissement (route `livre-de-police`) : rachats et bons de rachat, numéro d’ordre, lots, consultations et présentation du livre, registre des métaux précieux, dépôts reçus (onglet « Dépôts ») avec leurs gestes. Le livre, sa déclaration préalable, le registre des objets et le dépôt-vente, que montre aussi « Stock et occasions » de l’espace de la société, sont dans `commun/livre-de-police` ; la déclaration préalable et ses pièces sont des tables de `societe/stock-et-occasions`, qui porte L42 et L44.

## Boutons qui l’ouvrent

- « Livre de police » (entrée de menu) : Menus de la maquette : propriétaire, administrateur, responsable, vendeur. Accès : établissement qui tient un livre de police ; lecture du livre et rachats selon les autorisations (`livre-de-police-et-occasion.md`, « Lecture du livre »).

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Présenter le livre | C12.1, C12.8, E12.1, E26.10, E26.5, F12.1, F12.2, F12.3, F12.4, F12.5, F12.6, F12.7, F12.8, N12.1, N26.20 | Produit le PDF du livre pour la période choisie et inscrit la présentation. | `presentations_livre`, `consultations_livre` | livre-de-police-et-occasion.md:21, livre-de-police-et-occasion.md:23 |
| Joindre | C12.1, C12.8, E12.1, E26.10, E26.5, F12.1, F12.2, F12.3, F12.4, F12.5, F12.6, F12.8, N12.1, N26.20 | Joint à la ligne le bon ou le contrat signé, ou une photo, par une mention datée. | `fichiers_en_controle`, `pieces_rachat`, `mentions_rachat`, `livres_police` | livre-de-police-et-occasion.md:40, livre-de-police-et-occasion.md:43 |
| Télécharger en CSV | E12.1 | Télécharge les lignes et inscrit la consultation. | `consultations_livre` | livre-de-police-et-occasion.md:21 |
| Télécharger en PDF | E12.1 | Télécharge les lignes et inscrit la consultation. | `consultations_livre` | livre-de-police-et-occasion.md:21 |
| Clore le livre | N12.1 | Confirmé, clôt le livre, qui ne reçoit plus de rachat. | `livres_police` | livre-de-police-et-occasion.md:17 |
| Inscrire le rachat | E12.1 | Inscrit la ligne et ses objets, crée leurs produits d’occasion et, pour un particulier, la facture d’achat ; le paiement noté s’inscrit. | `rachats`, `objets_rachetes`, `contrats_depot`, `livres_police`, `factures_achat`, `lignes_achat`, `sequences_documents`, `produits`, `mouvements_stock`, `totaux_stock_jour`, `totaux_achats_jour`, `totaux_pieces_jour`, `totaux_depots_jour`, `paiements`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `clotures_caisse_personnelles_paiements`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `totaux_a_payer`, `taux_factures_achat`, `prix_de_vente` | livre-de-police-et-occasion.md:29, livre-de-police-et-occasion.md:36, livre-de-police-et-occasion.md:55, livre-de-police-et-occasion.md:72, achats-et-stock.md:20 |
| Ajouter la mention | E12.1 | Ajoute sous la ligne une mention datée : complément, numéro, bon signé ou pièce de correction du prix ou de l’objet. | `mentions_rachat`, `livres_police`, `produits`, `mouvements_stock`, `totaux_stock_jour`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `totaux_achats_jour` | livre-de-police-et-occasion.md:43, livre-de-police-et-occasion.md:44 |
| Noter la déclaration | E12.1 | Note la déclaration du déménagement et joint son récépissé. | `fichiers_en_controle`, `pieces_rachat`, `livres_police` | livre-de-police-et-occasion.md:24 |
| Joindre le récépissé | E12.1, N12.1 | Joint le fichier du récépissé à la déclaration préalable de la société. | `declarations_prealables`, `fichiers_en_controle_societe` | livre-de-police-et-occasion.md:16 |
| Changer | E12.1, N12.1 | Saisit un nouveau récépissé, l’ancien restant dans l’historique. | `declarations_prealables`, `fichiers_en_controle_societe` | livre-de-police-et-occasion.md:16 |
| Modifier | E12.1, N12.1 | Note l’ancien livre papier, une seule fois, avec sa clôture et le lieu où il est rangé. | `livres_police` | livre-de-police-et-occasion.md:17 |
| Rendre l’objet | E12.4 | Confirmé, numérote la restitution, inscrit la mention et sort l’objet du stock. | `contrats_depot`, `mentions_rachat`, `livres_police`, `sequences_documents`, `mouvements_stock`, `produits`, `totaux_depots_jour` | livre-de-police-et-occasion.md:81, livre-de-police-et-occasion.md:87 |
| Noter le règlement | E12.4 | Note le paiement de la somme due au déposant ; en espèces, il sort de la caisse ouverte. | `paiements`, `contrats_depot`, `mentions_rachat`, `livres_police`, `totaux_depots_jour`, `totaux_pieces_jour`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `clotures_caisse_personnelles_paiements`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer` | livre-de-police-et-occasion.md:52, livre-de-police-et-occasion.md:86 |
| Prolonger le dépôt | E12.4 | Ajoute la mention de la nouvelle date de fin ou du nouveau prix. | `mentions_rachat`, `contrats_depot`, `livres_police`, `produits`, `prix_de_vente` | livre-de-police-et-occasion.md:87 |
| L’objet revient à l’établissement | E12.4 | À la fin d’un dépôt dont le contrat le prévoit, inscrit l’acquisition gratuite de l’objet au livre de police. | `mentions_rachat`, `livres_police`, `contrats_depot`, `produits`, `totaux_depots_jour` | livre-de-police-et-occasion.md:82, livre-de-police-et-occasion.md:87 |
| Contre-passer le règlement | E12.4 | Corrige un règlement noté par erreur, par une contre-passation liée, avec son motif : la somme redevient due. | `paiements`, `contrats_depot`, `mentions_rachat`, `livres_police`, `totaux_depots_jour`, `totaux_pieces_jour`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements`, `clotures_caisse_personnelles_paiements`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer` | livre-de-police-et-occasion.md:86 |
| Appliquer le contrat | E12.4 | Confirme « L’objet revient à l’établissement » : l’objet s’inscrit au livre comme une acquisition gratuite, à l’estimation du contrat. | `mentions_rachat`, `livres_police`, `contrats_depot`, `produits`, `totaux_depots_jour` | livre-de-police-et-occasion.md:82, livre-de-police-et-occasion.md:87 |

### Sans effet

- Inscrire la suite du lot
- Imprimer les étiquettes
- Imprimer le bon
- Imprimer
- Déclarer un déménagement
- Imprimer l’étiquette
- Clore
- Présenter le livre · Montreuil · Croix-de-Chavaux Exemple du document produit. C’est ce q…
- Imprimer le récépissé
- Imprimer le contrat de dépôt
- Prolonger
- Régler le déposant
- Imprimer la restitution

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| C12.1 | `images-module-12/C12.1-ligne-du-livre`, `images-module-12/C12.1-nouveau-rachat-personne-morale` | Livre de police ; Livre de police · Montreuil · Croix-de-Chavaux ; Les rachats · 10 lignes ; Les rachats · 9 lignes |
| C12.8 | `images-module-12/C12.8-fiche-d-un-rachat` | Livre de police ; Livre de police · Montreuil · Croix-de-Chavaux ; Les rachats · 9 lignes |
| E12.1 | `images-module-1d/images-module-12-E12.1-bon-de-rachat`, `images-module-1d/images-module-12-E12.1-bon-de-rachat-mineur`, `images-module-1d/images-module-12-E12.1-consultations`, `images-module-1d/images-module-12-E12.1-demenagement`, `images-module-1d/images-module-12-E12.1-etiquette`, `images-module-1d/images-module-12-E12.1-fiche-rachat`, `images-module-1d/images-module-12-E12.1-fin-inscription`, `images-module-1d/images-module-12-E12.1-livre`, `images-module-1d/images-module-12-E12.1-livre-vendeur-autorise`, `images-module-1d/images-module-12-E12.1-mention-correction`, `images-module-1d/images-module-12-E12.1-metaux`, `images-module-1d/images-module-12-E12.1-nouveau-depot`, `images-module-1d/images-module-12-E12.1-nouveau-depot-estimation`, `images-module-1d/images-module-12-E12.1-nouveau-rachat-achat`, `images-module-1d/images-module-12-E12.1-nouveau-rachat-don`, `images-module-1d/images-module-12-E12.1-nouveau-rachat-etat-neuf`, `images-module-1d/images-module-12-E12.1-nouveau-rachat-matiere`, `images-module-1d/images-module-12-E12.1-nouveau-rachat-mineur`, `images-module-1d/images-module-12-E12.1-nouveau-rachat-reprise`, `images-module-1d/images-module-12-E12.1-presenter-le-livre` | Livre de police ; Livre de police · Montreuil · Croix-de-Chavaux ; Les rachats · 9 lignes ; Livre de police · Vincennes · Château ; Les rachats · 7 lignes ; Livre de police · Nantes · Talensac ; Les… |
| E12.4 | `images-module-1d/images-module-12-E12.4-contrat-de-depot`, `images-module-1d/images-module-12-E12.4-depots-de-l-etablissement`, `images-module-1d/images-module-12-E12.4-fenetre-contre-passer-le-reglement`, `images-module-1d/images-module-12-E12.4-fenetre-l-objet-revient-a-l-etablissement`, `images-module-1d/images-module-12-E12.4-prolonger`, `images-module-1d/images-module-12-E12.4-regler-le-deposant`, `images-module-1d/images-module-12-E12.4-regler-le-deposant-trop`, `images-module-1d/images-module-12-E12.4-rendre-lobjet`, `images-module-1d/images-module-12-E12.4-restitution` | Livre de police ; Registre des dépôts · 6 lignes |
| E26.10 | `images-module-1d/images-module-26-E26.10-photo-de-l-objet-telephone` | Livre de police ; Livre de police · Montreuil · Croix-de-Chavaux ; Les rachats · 9 lignes |
| E26.5 | `images-module-1d/images-module-26-E26.5-liste-police-telephone` | Livre de police ; Livre de police · Montreuil · Croix-de-Chavaux ; Les rachats · 9 lignes |
| F12.1 | `images-module-12/F12.1-controle-du-cabinet`, `images-module-12/F12.1-fiche-controle` | Livre de police ; Livre de police · Montreuil · Croix-de-Chavaux ; Les rachats · 9 lignes |
| F12.2 | `images-module-12/F12.2-piece-manquante` | Livre de police ; Livre de police · Montreuil · Croix-de-Chavaux ; Les rachats · 9 lignes |
| F12.3 | `images-module-12/F12.3-copie-de-la-piece`, `images-module-12/F12.3-fiche-et-bon` | Livre de police ; Livre de police · Montreuil · Croix-de-Chavaux ; Les rachats · 9 lignes |
| F12.4 | `images-module-12/F12.4-imei` | Livre de police ; Livre de police · Montreuil · Croix-de-Chavaux ; Les rachats · 9 lignes |
| F12.5 | `images-module-12/F12.5-plafond-du-lot` | Livre de police ; Livre de police · Montreuil · Croix-de-Chavaux ; Les rachats · 9 lignes |
| F12.6 | `images-module-12/F12.6-lot-heterogene`, `images-module-12/F12.6-partage-du-prix` | Livre de police ; Livre de police · Montreuil · Croix-de-Chavaux ; Les rachats · 9 lignes |
| F12.7 | `images-module-12/F12.7-vendeur-autorise` | Livre de police ; Livre de police · Vincennes · Château ; Les rachats · 6 lignes |
| F12.8 | `images-module-12/F12.8-conservation` | Livre de police ; Livre de police · Montreuil · Croix-de-Chavaux ; Les rachats · 9 lignes |
| N12.1 | `images-module-12/N12.1-apercu-fichier-recepisse-declaration-prealable`, `images-module-12/N12.1-cloture-livre-police-etablissement`, `images-module-12/N12.1-cloture-livre-police-etablissement-apres` | Livre de police ; Livre de police · Montreuil · Croix-de-Chavaux ; Les rachats · 9 lignes ; Livre de police · Nantes · Talensac ; Les rachats · 26 lignes |
| N26.20 | `images-module-26/N26.20-livre-police-panneau-etablissement-vue-fontaine`, `images-module-26/N26.20-livre-police-panneau-etablissement-vue-s-haddad` | Livre de police ; Livre de police · Montreuil · Croix-de-Chavaux ; Les rachats · 9 lignes |

## Boutons qui ouvrent

- « Voir le récépissé » (C12.1) : N12.1 · Aperçu du récépissé de la déclaration préalable · PILIQI
- « D’où viennent ces informations ? » (C12.1)
- « Nouveau rachat » (C12.1) : E12.1 · Livre de police
- « Tous 10 » (C12.1)
- « Particuliers 9 » (C12.1)
- « Professionnels 0 » (C12.1)
- « Bon manquant 1 » (C12.1)
- « Fiche du rachat n° MTR-085 » (C12.1) : E12.1 · Livre de police
- « MTR-085 » (C12.1) : E12.1 · Livre de police
- « Qui fait quoi, selon la loi » (C12.1)
- « Nouveau rachat · Montreuil · Croix-de-Chavaux Numéro d’ordre MTR-086 · 03/12/2027 à 09:12… » (C12.1)
- « Tous 9 » (C12.8)
- « Fiche du rachat · n° MTR-085 Fiche du rachat n° MTR-085 au livre de police SAS Mobile Exp… » (C12.8)
- « Bon signé » (E12.1) : E12.1 · Livre de police
- « Voir et imprimer le bon » (E12.1) : E12.1 · Livre de police
- « Consultations du livre » (E12.1) : E12.1 · Livre de police
- « Achats de métaux de l’année » (E12.1) : E12.1 · Livre de police
- « Nouveau dépôt · Nantes · Talensac Numéro d’ordre 2027-833 · 03/12/2027 à 09:12 (à reporte… » (E12.1)
- « Livre » (E12.4)
- « Dépôts 3 » (E12.4)
- « Vendus, à régler 1 » (E12.4)
- « L’objet revient à l’établissement » (E12.4) : E12.4 · Livre de police · L’objet revient à l’établissement
- « Tous 6 » (E12.4)
- « Particuliers 6 » (F12.7)

## Mène à

- `societe/stock-et-occasions` : « Annuler », « Arrivés à échéance 1 », « Fermer », « Tous 6 », « Voir le récépissé »

## Tables

- `consultations_livre` : journal des consultations du livre de police : qui a lu quoi, à l'instant où la ligne se crée, et sur quel poste ; écrit par une fonction de la base à chaque lecture, même en lecture seule.
- `contrats_depot` : contrat d'un dépôt inscrit au livre de police : ses conditions, figées et chaînées, puis l'état courant du dépôt, que tiennent la vente, l'avoir, le règlement, la restitution, la casse, le retour à l'établissement et la prolongation.
- `livres_police` : livre de police d'un établissement « Objets d'occasion », ouvert à la création de la ligne, avec la tête de sa chaîne d'empreintes ; clos, il ne reçoit plus de rachat, mais encore les mentions et les règlements de ses lignes.
- `mentions_rachat` : mention datée sous une ligne du livre de police : complément, pièce de correction, ou geste qui touche l'objet ou le dépôt ; elle est la seule façon de compléter ou de corriger une ligne.
- `objets_rachetes` : objet d'une inscription au livre de police, avec son numéro d'ordre, sa description, sa part du prix et, pour un dépôt, ses conditions de vente ; il ne change jamais et devient un produit d'occasion.
- `pieces_rachat` : fichier joint à une ligne du livre de police (photo d'un objet, bon de rachat, contrat de dépôt ou restitution signés) ou au livre (récépissé de la déclaration d'un déménagement) ; jamais une copie de pièce d'identité.
- `presentations_livre` : présentation du livre de police à l'autorité, avec le PDF remis et le résultat du contrôle de sa chaîne ; écrite par une fonction de la base, même dans une société suspendue, un établissement fermé ou cédé et un livre clos.
- `rachats` : inscription au livre de police, au moment où la ligne se crée : achat, reprise, échange, don ou dépôt d'un à vingt objets, avec l'identité de la personne qui vend ou qui dépose ; elle ne change jamais, hors l'effacement de cette identité.
- `totaux_depots_jour` : mouvements et état du dépôt-vente d'un établissement pour un jour, tenus dans la transaction de chaque réception, vente, avoir, règlement, restitution, casse et retour d'un objet à l'établissement, et recomptés chaque nuit ; un jour sans ligne garde l'état du jour précédent.

## Lot

- L42, L43, L44, L106

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/outillage`, `commun/organisation`, `commun/demandes-repetees`, `commun/tva-sur-la-marge`, `commun/calcul-des-ventes`, `commun/livre-de-police`, `commun/encaissements`, `commun/journee-de-caisse`, `commun/stock`, `commun/lecture-seule-et-fermeture`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

<!-- RÈGLES -->
achats-et-stock.md:20
achats-et-stock.md:114
livre-de-police-et-occasion.md:25
livre-de-police-et-occasion.md:26
livre-de-police-et-occasion.md:27
livre-de-police-et-occasion.md:28
livre-de-police-et-occasion.md:29
livre-de-police-et-occasion.md:30
livre-de-police-et-occasion.md:31
livre-de-police-et-occasion.md:32
livre-de-police-et-occasion.md:33
livre-de-police-et-occasion.md:34
livre-de-police-et-occasion.md:35
livre-de-police-et-occasion.md:36
livre-de-police-et-occasion.md:37
livre-de-police-et-occasion.md:38
livre-de-police-et-occasion.md:39
livre-de-police-et-occasion.md:40
livre-de-police-et-occasion.md:41
livre-de-police-et-occasion.md:42
livre-de-police-et-occasion.md:43
livre-de-police-et-occasion.md:44
livre-de-police-et-occasion.md:45
livre-de-police-et-occasion.md:46
livre-de-police-et-occasion.md:47
livre-de-police-et-occasion.md:48
livre-de-police-et-occasion.md:49
livre-de-police-et-occasion.md:50
livre-de-police-et-occasion.md:51
livre-de-police-et-occasion.md:52
livre-de-police-et-occasion.md:53
livre-de-police-et-occasion.md:54
livre-de-police-et-occasion.md:61
livre-de-police-et-occasion.md:62
livre-de-police-et-occasion.md:63
livre-de-police-et-occasion.md:64
livre-de-police-et-occasion.md:65
livre-de-police-et-occasion.md:66
livre-de-police-et-occasion.md:67
livre-de-police-et-occasion.md:68
livre-de-police-et-occasion.md:69
livre-de-police-et-occasion.md:70
livre-de-police-et-occasion.md:88
lois-a-relire.md:127
lois-a-relire.md:129
lois-a-relire.md:130
lois-a-relire.md:132
lois-a-relire.md:134
