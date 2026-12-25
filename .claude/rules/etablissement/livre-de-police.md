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

- « Livre de police » (entrée de menu) : Menus de la maquette : propriétaire, administrateur, responsable, vendeur. Accès : établissement qui tient un livre de police ; lecture du livre et rachats selon les autorisations (« Livre de police et objets d'occasion », « Lecture du livre »).

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Présenter le livre | C12.1, C12.8, E12.1, E26.10, E26.5, F12.1, F12.2, F12.3, F12.4, F12.5, F12.6, F12.7, F12.8, N12.1, N26.20 | Produit le PDF du livre pour la période choisie et inscrit la présentation. | `presentations_livre`, `consultations_livre` | LDP21, LDP23 |
| Joindre | C12.1, C12.8, E12.1, E26.10, E26.5, F12.1, F12.2, F12.3, F12.4, F12.5, F12.6, F12.8, N12.1, N26.20 | Joint à la ligne le bon ou le contrat signé, ou une photo, par une mention datée. | `fichiers_en_controle`, `pieces_rachat`, `mentions_rachat`, `livres_police` | LDP40, LDP43 |
| Télécharger en CSV | E12.1 | Télécharge les lignes et inscrit la consultation. | `consultations_livre` | LDP21 |
| Télécharger en PDF | E12.1 | Télécharge les lignes et inscrit la consultation. | `consultations_livre` | LDP21 |
| Clore le livre | N12.1 | Confirmé, clôt le livre, qui ne reçoit plus de rachat. | `livres_police` | LDP17 |
| Inscrire le rachat | E12.1 | Inscrit la ligne et ses objets, crée leurs produits d’occasion et, pour un particulier, la facture d’achat ; le paiement noté s’inscrit. | `rachats`, `objets_rachetes`, `contrats_depot`, `livres_police`, `factures_achat`, `lignes_achat`, `sequences_documents`, `produits`, `mouvements_stock`, `totaux_stock_jour`, `totaux_achats_jour`, `totaux_pieces_jour`, `totaux_depots_jour`, `paiements`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `clotures_caisse_personnelles_paiements`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `totaux_a_payer`, `taux_factures_achat`, `prix_de_vente` | LDP29, LDP36, LDP55, LDP72, ACS20 |
| Ajouter la mention | E12.1 | Ajoute sous la ligne une mention datée : complément, numéro, bon signé ou pièce de correction du prix ou de l’objet. | `mentions_rachat`, `livres_police`, `produits`, `mouvements_stock`, `totaux_stock_jour`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `totaux_achats_jour` | LDP43, LDP44 |
| Noter la déclaration | E12.1 | Note la déclaration du déménagement et joint son récépissé. | `fichiers_en_controle`, `pieces_rachat`, `livres_police` | LDP24 |
| Joindre le récépissé | E12.1, N12.1 | Joint le fichier du récépissé à la déclaration préalable de la société. | `declarations_prealables`, `fichiers_en_controle_societe` | LDP16 |
| Changer | E12.1, N12.1 | Saisit un nouveau récépissé, l’ancien restant dans l’historique. | `declarations_prealables`, `fichiers_en_controle_societe` | LDP16 |
| Modifier | E12.1, N12.1 | Note l’ancien livre papier, une seule fois, avec sa clôture et le lieu où il est rangé. | `livres_police` | LDP17 |
| Rendre l’objet | E12.4 | Confirmé, numérote la restitution, inscrit la mention et sort l’objet du stock. | `contrats_depot`, `mentions_rachat`, `livres_police`, `sequences_documents`, `mouvements_stock`, `produits`, `totaux_depots_jour` | LDP81, LDP87 |
| Noter le règlement | E12.4 | Note le paiement de la somme due au déposant ; en espèces, il sort de la caisse ouverte. | `paiements`, `contrats_depot`, `mentions_rachat`, `livres_police`, `totaux_depots_jour`, `totaux_pieces_jour`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `clotures_caisse_personnelles_paiements`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer` | LDP52, LDP86 |
| Prolonger le dépôt | E12.4 | Ajoute la mention de la nouvelle date de fin ou du nouveau prix. | `mentions_rachat`, `contrats_depot`, `livres_police`, `produits`, `prix_de_vente` | LDP87 |
| L’objet revient à l’établissement | E12.4 | À la fin d’un dépôt dont le contrat le prévoit, inscrit l’acquisition gratuite de l’objet au livre de police. | `mentions_rachat`, `livres_police`, `contrats_depot`, `produits`, `totaux_depots_jour` | LDP82, LDP87 |
| Contre-passer le règlement | E12.4 | Corrige un règlement noté par erreur, par une contre-passation liée, avec son motif : la somme redevient due. | `paiements`, `contrats_depot`, `mentions_rachat`, `livres_police`, `totaux_depots_jour`, `totaux_pieces_jour`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements`, `clotures_caisse_personnelles_paiements`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer` | LDP86 |
| Appliquer le contrat | E12.4 | Confirme « L’objet revient à l’établissement » : l’objet s’inscrit au livre comme une acquisition gratuite, à l’estimation du contrat. | `mentions_rachat`, `livres_police`, `contrats_depot`, `produits`, `totaux_depots_jour` | LDP82, LDP87 |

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

### Livre de police et objets d'occasion

- Livre de police et objets d'occasion, dans un établissement qui a coché « Objets d'occasion », qui exige «… (LDP14) :
  - [LDP25] Les clés : la facture, sa ligne de lot, le rachat, ses objets, leurs mentions, leurs pièces, leurs produits et leurs mouvements portent le même `etablissement_id` et se visent par des clés composées (`etablissement_id`, …) ; la déclaration préalable se vise par (`societe_id`, …) et un fournisseur par (`societe_id`, `fournisseur_id`).
    - [LDP26] Le rachat d'un professionnel vise sa ligne de lot par (`etablissement_id`, `ligne_achat_id`), et son vendeur est le fournisseur de cette facture, jamais un autre ; la facture que crée le livre vise son rachat par (`etablissement_id`, `rachat_id`), unique ; aucune autre colonne ne relie un rachat à une facture.
    - [LDP27] Le dépôt, son règlement et sa restitution, les consultations et les présentations portent le même `etablissement_id` et se visent par des clés composées (`etablissement_id`, …) ; chacune de leurs lignes, comme chaque ligne du livre, se désigne par son uuid ou son numéro d'ordre, jamais par son `id`, et une action qui en reçoit une déjà chargée la relit dans l'établissement actif avant toute écriture (décision de Claude).
  - [LDP28] Le rachat :
    - [LDP29] il s'inscrit le jour même, au moment où il a lieu ; à un particulier ou à un entrepreneur individuel, et pour un dépôt au déposant, il ne s'enregistre qu'avec le nom, les prénoms, la qualité et le domicile du vendeur, la nature, le numéro et la date de délivrance de la pièce d'identité qu'il produit avec l'autorité qui l'a établie, la description de chaque objet, avec son état et son numéro de série s'il en a un (l'IMEI pour un téléphone), le prix de chaque objet ou du lot et le mode de règlement ;
    - [LDP30] Chaque inscription dit la nature de l'opération : « Achat », par défaut, « Reprise sur une vente », « Échange », « Don » ou « Dépôt » ; hors achat et reprise, l'estimation de la valeur vénale de chaque objet ou du lot, en centimes, est obligatoire : « Indiquez une estimation de la valeur de l'objet : la loi l'exige pour un échange, un don ou un dépôt. » (code pénal, R. 321-5, 1°) ; un don, ou un échange dont la contrepartie n'est pas une vente de PILIQI, a un prix de 0 €, qui est le prix d'achat de l'objet (décision de Claude).
    - [LDP31] Une reprise sur une vente s'inscrit comme un achat, le jour même, à son prix de reprise convenu, qui est aussi son estimation et le prix d'achat de l'objet, avec le mode « Reprise » : elle règle la vente par un paiement de ce mode (voir « Paiements et avoirs, demandes répétées », « Modes de règlement ») ; une reprise plus forte que la vente laisse le reste à payer à la personne par un autre mode, sous le plafond des espèces ci-dessous (décision de Claude).
    - [LDP32] À un particulier, et pour un dépôt au déposant, la case « La personne qui vend est majeure, ou mineure émancipée », jamais cochée d'avance, est obligatoire ; décochée, l'inscription exige le consentement exprès du père, de la mère ou du tuteur, présent, avec ses nom, prénoms et qualité et la nature, le numéro, la date et l'autorité de sa pièce, qui signe aussi le bon ; sans lui : « Un objet ne s'achète à un mineur qu'avec le consentement exprès de son père, de sa mère ou de son tuteur (code pénal, R. 635-4). » (décision de Claude).
    - [LDP33] Le champ facultatif « Mesure de protection (code du patrimoine) » note celle dont la personne qui vend donne connaissance ; rempli, il s'imprime sur la ligne, la fiche de l'objet et la présentation du livre (code pénal, R. 321-5, 2°) (décision de Claude).
    - [LDP34] sans pièce d'identité produite, il est refusé : une pièce oubliée ne se complète pas après coup ; PILIQI ne demande ni ne garde aucune copie ni photo de la pièce d'identité ;
    - [LDP35] la qualité de la personne qui vend se choisit : « Particulier », « Entrepreneur individuel » ou « Société, association ou autre personne morale » ; un entrepreneur individuel s'inscrit avec sa propre identité et sa pièce ; une personne morale avec sa dénomination et son siège, et les nom, prénoms, qualité et domicile de son représentant présent, avec la nature, le numéro, la date et l'autorité de sa pièce (code pénal, R. 321-3) ; le rachat à un entrepreneur individuel ou à une personne morale s'inscrit sur sa facture d'achat, qui reste la pièce du prix (voir « Le lot d'un professionnel ») (décision de Claude, option recommandée) ;
    - [LDP36] chaque objet reçoit un numéro d'ordre, reporté sur l'objet, à la suite des précédents, sans trou, propre à l'établissement, même sous des inscriptions simultanées ; un rachat en lot a un seul vendeur, une seule pièce, un seul prix et vingt objets au plus, chacun sur sa ligne avec son numéro ;
    - [LDP37] « Inscrire la suite du lot » ouvre une nouvelle inscription préremplie de la personne qui vend, de sa pièce et du mode de règlement, le plafond des espèces s'appréciant sur tout le lot ; une description se recopie sur toutes les lignes d'une inscription (décision de Claude, option recommandée) ;
    - [LDP38] Le numéro d'ordre s'imprime sur l'étiquette de l'objet, depuis sa ligne ou sa fiche, à l'inscription et à tout moment : numéro d'ordre, son code-barres, établissement et date d'inscription, jamais l'identité de la personne ni un prix ; elle s'imprime dans le navigateur, depuis ce que l'écran a déjà lu, sans appeler le serveur, et son code-barres retrouve l'objet à la caisse (code pénal, R. 321-4 et R. 633-2) (décision de Claude).
    - [LDP39] un IMEI compte 15 chiffres avec une clé de contrôle (Luhn) exacte, et n'appartient qu'à un seul objet encore en stock dans l'établissement ; le refus ne cite jamais une ligne d'un autre établissement ; un objet coché « Hors service » dont le numéro est illisible s'inscrit sans lui, et ce numéro s'ajoute plus tard en mention datée ;
    - [LDP40] le bon de rachat, imprimé prérempli depuis la ligne, se fait signer par le vendeur, qui y certifie être propriétaire des objets, et se joint à la ligne ; s'il manque à l'inscription, il se joint ensuite en mention datée ; les photos de l'objet sont facultatives.
    - [LDP41] Le bon de rachat imprime la nature de la pièce d'identité et « Relevée au livre de police n° [numéro d'ordre] », jamais le numéro d'une pièce d'identité, du vendeur ou de qui consent pour un mineur, qui reste au seul livre de police.
    - [LDP42] Chaque objet porte la case « Achat pour la matière » : matière (or, argent, platine, autre métal précieux, métaux ferreux et non ferreux), poids en grammes à deux décimales, obligatoire, et titre en millièmes, facultatif ; cochée, le rachat entier se paie par chèque barré ou par virement à un compte au nom de la personne qui vend, dont le titulaire se saisit : « Un achat pour la matière ne se paie jamais en espèces : choisissez le chèque barré ou le virement. » ; l'objet reste un produit d'occasion, au régime général d'office et pour toujours, quand un bijou qui garde sa fonction reste sur la marge (voir « Prix et TVA des ventes », « TVA sur la marge ») ; « Achats de métaux de l'année » (pour chaque personne qui vend : identité, adresse, cumul de l'année, poids et matière) se télécharge depuis le livre, en CSV et en PDF, par qui y lit l'identité des personnes qui vendent, sans que PILIQI dépose rien (BOI-CF-CPF-30-30, § 65) (décision de Claude).
  - [LDP43] Une ligne inscrite ne se modifie ni ne s'efface, ce que la base refuse, hors l'effacement de l'identité ci-dessous ; un oubli ou une erreur se corrige par une mention datée, en ajout seul, toujours visible sous la ligne ; seul l'établissement du rachat complète sa ligne.
    - [LDP44] Une mention qui corrige le prix ou l'objet d'un rachat crée une pièce de correction liée, document de l'établissement, qui corrige le coût de l'objet et justifie le mouvement de stock qu'elle entraîne ; la facture visée par le rachat ne se modifie plus, et l'erreur de la facture d'un professionnel se corrige par un avoir fournisseur.
  - [LDP45] L'identité du vendeur (nom, prénoms, domicile, nature, numéro, date et autorité de la pièce) s'efface de la ligne dix ans après son inscription, le jour anniversaire, chaque ligne à sa propre date, le 28 février pour une inscription du 29 février (code pénal, R. 321-6-1) : un rachat inscrit le 26/11/2027 perd l'identité de son vendeur le 26/11/2037 (décision de Claude, option recommandée).
    - [LDP46] La ligne reste, avec son numéro d'ordre, sa date, la qualité du vendeur (particulier, entrepreneur individuel ou personne morale), ses objets, ses prix et son mode de règlement.
    - [LDP47] La base ne permet sur la ligne que cet effacement, par une seule fonction, inscrite au journal d'audit ; il entre dans la liste fermée des effacements (voir « Conservation et effacements »).
    - [LDP48] L'identité de la personne qui consent pour un vendeur mineur, et celle du représentant d'une personne morale quand la ligne en porte un, s'effacent avec elle, par la même fonction ; la tâche planifiée qui efface travaille établissement par établissement, filtrée explicitement par établissement, et lit la date d'inscription de chaque ligne (décision de Claude ; date d'effacement : décision de Claude, option recommandée).
    - [LDP49] Le bon de rachat et le contrat de dépôt signés, pièces justificatives de leur pièce d'achat, ne s'effacent pas avec l'identité de la ligne : chacun garde sa propre empreinte, hors de la chaîne du livre, et reste joint à sa ligne et à sa pièce d'achat jusqu'à dix ans après la clôture de l'exercice de cette pièce, puis s'efface seul, la pièce d'achat restant, par une seule fonction, inscrite au journal d'audit, la tâche planifiée qui efface filtrant explicitement par établissement (C. com., L. 123-22 ; code pénal, R. 321-6-1) (décision de Claude).
  - [LDP50] Les espèces : un rachat ou un lot dont le prix total (pour un professionnel, le TTC de sa facture d'achat) dépasse 1 000,00 € ne se paie pas en espèces, même en partie, quel que soit le nombre de ses inscriptions ou de ses règlements, qui s'additionnent ; 1 000,00 € tout rond reste permis.
    - [LDP51] Un achat de métaux, au poids ou pour sa matière, ne se paie jamais en espèces, seulement par chèque barré ou par virement à un compte au nom du vendeur.
    - [LDP52] Le règlement d'un déposant suit le même plafond.
    - [LDP53] Le même plafond vaut aussi pour ce que l'établissement reçoit d'une vente, porté à 10 000,00 € pour le client déclaré sans domicile fiscal en France (voir « Paiements et avoirs, demandes répétées », « Espèces ») (décision de Claude).
    - [LDP54] Le plafond s'apprécie sur le prix du rachat, reprise comprise ; une reprise n'est jamais un paiement en espèces ; le paiement d'un rachat et le règlement d'un déposant se notent avec leur mode, leur date et leur référence, PILIQI ne faisant aucune opération de banque (décision de Claude).
  - [LDP61] Le partage du prix d'un lot : il se fait entre ses objets, à l'inscription, en centimes entiers.
    - [LDP62] PILIQI propose un partage au prorata des prix de revente prévus, saisis à l'inscription, ou à parts égales sans eux, arrondi au centime par la méthode du plus fort reste : la somme des parts égale toujours le prix du lot (en centimes, 10 000 partagés selon 9 000, 6 000 et 3 000 donnent 5 000, 3 333 et 1 667).
    - [LDP63] Les parts se changent avant la validation de l'inscription, puis se figent et ne changent plus.
    - [LDP64] Pour un lot facturé avec TVA, chaque inscription prend du HT du lot la part de son prix dans le TTC du lot, arrondie au centime le plus proche, la dernière prenant le reste, et partage ce HT entre ses objets comme le prix ; les sommes égalent, au centime, le HT et le TTC du lot écrits sur la facture.
    - [LDP65] Un lot hétérogène, dont la nature des objets était inconnue à l'achat (une cave, un local vidé), peut donner à chaque objet trié et revendu, à la place d'une part du prix, un prix d'achat réputé égal à son prix de vente TTC ÷ (2 + taux), arrondi au centime le plus proche (en centimes : vendu 15 000 TTC à 20 %, 15 000 ÷ 2,2 = 6 818,18, soit 6 818 de prix d'achat, 8 182 de marge et 1 364 de TVA).
  - [LDP66] Le régime de revente :
    - [LDP67] un objet acheté à un particulier, ou sur la facture sans TVA d'un professionnel (assujetti-revendeur sous le régime de la marge ou non redevable de la TVA), se revend sur la marge ; l'objet d'un lot facturé avec TVA se revend au régime général, sa TVA d'achat déductible et son coût hors taxe ;
    - [LDP68] tout objet d'occasion revendu sur la marge passe par le livre, même acheté à un commerçant, seul ou en lot : une ligne de produit d'une facture d'achat ne donne jamais un produit sur la marge, qui ne naît que du livre, d'un objet de l'inventaire d'ouverture ou, avec la partie 7 de la base de données, d'un dépôt ;
    - [LDP69] le prix d'achat d'un objet, base de sa marge, est sa part du prix payé (ou son prix à l'inventaire d'ouverture), transport compris s'il est stipulé franco ; ni les frais de remise en état, qui portent leur propre TVA déductible, ni les commissions ou frais financiers de l'achat n'y entrent ;
    - [LDP70] un objet dont le prix d'achat n'a aucune pièce justificative se revend avec la TVA sur le prix total ; le calcul de la marge et de sa TVA est celui de « Prix et TVA des ventes ».
  - [LDP88] L'ordre de construction : le livre de police, les objets d'occasion et leur vente sur la marge objet par objet se construisent avec la partie 4 de la base de données ; le registre des objets, le dépôt-vente, la globalisation et l'option pour le régime général, avec sa partie 7.

### Lois à relire avant leur lot · [LOI127] L42 · Livre de police et rachats

- [LOI129] **S087** · Code pénal, R. 321-1 à R. 321-12, R. 633-1, R. 633-2 et R. 635-4 : déclaration d'un déménagement, inscription et ses mentions, étiquette de l'objet, récépissé, vente par un mineur. Règles : « Livre de police et objets d'occasion », « Chaque inscription dit la nature » et « Le numéro d'ordre s'imprime » ; « Société et établissements », « la déclaration du déménagement au commissariat ».
- [LOI130] **S162** · Code de commerce, L. 834-1 et L. 834-6 (avant le 01/07/2025, CGI, art. 537), et CGI, ann. IV, art. 56 J et suivants : registre des métaux précieux ; une réponse ministérielle (JO) admettrait que le livre de police vaut ce registre. Règle : « Activités et limites connues », « qui détient de l'or, de l'argent ».

### Lois à relire avant leur lot · [LOI132] L43 · Objets d'occasion et TVA sur la marge

- [LOI134] **S088** · BOI-TVA-SECT-90-20-20 : globalisation de la marge, prix d'achat d'un objet d'un lot hétérogène réputé égal à son prix de vente TTC ÷ (2 + taux). Règle : « Livre de police et objets d'occasion », « Un lot hétérogène, dont la nature ». Aussi L44.

### Achats et stock

- [ACS20] Rachat à un particulier payé en espèces (livre de police) : l'argent sort de la caisse ouverte de la personne qui inscrit le rachat, par une sortie justifiée par ce rachat et comptée à la fermeture ; sans caisse ouverte, le rachat ne se paie pas en espèces.
- [ACS114] Livre de police et objets d'occasion (déclaration préalable, rachats, dépôt-vente, produit d'occasion) : voir « Livre de police et objets d'occasion ».
