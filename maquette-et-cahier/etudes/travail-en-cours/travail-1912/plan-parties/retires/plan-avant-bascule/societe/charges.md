---
paths:
  - "app/Domain/Charges/**/Charge*"
  - "app/Domain/Charges/**/LigneDeCharge*"
  - "app/Domain/Charges/**/PieceDeCharge*"
  - "app/Domain/Charges/**/TypeDeCharge*"
  - "app/Domain/Charges/**/NoteDeFrais*"
  - "app/Domain/Charges/**/IndemniteKilometrique*"
  - "app/Domain/Charges/**/Vehicule*"
  - "app/Domain/Charges/**/PropositionDeCharge*"
  - "app/Domain/Charges/**/EtatDesCharges*"
  - "app/Filament/Societe/**/Charges*"
  - "app/Filament/Societe/**/NotesDeFrais*"
  - "app/Filament/Societe/**/MesVehicules*"
  - "tests/**/Charges*"
  - "tests/**/NotesDeFrais*"
  - "tests/**/MesVehicules*"
  - "app/Domain/Charges/**/Trajet*"
  - "app/Domain/Charges/**/KilometresHorsPiliqi*"
  - "app/Domain/Charges/**/VehiculePersonnel*"
  - "database/migrations/*_create_baremes_kilometriques_table.php"
  - "database/migrations/*_create_charges_table.php"
  - "database/migrations/*_create_fichiers_en_controle_societe_table.php"
  - "database/migrations/*_create_lignes_de_charge_table.php"
  - "database/migrations/*_create_pieces_de_charge_table.php"
  - "database/migrations/*_create_trajets_table.php"
  - "database/migrations/*_create_tva_collectee_des_cadeaux_table.php"
  - "database/migrations/*_create_types_de_charge_de_la_societe_table.php"
  - "database/migrations/*_create_types_de_charge_piliqi_table.php"
  - "database/migrations/*_create_vehicules_personnels_table.php"
---

# Charges

Charges de la société : ajout et circuit d'une charge, justificatif, validation, indemnités kilométriques et véhicules, notes de frais, propositions, état des charges ; la même page s'ouvre dans l'onglet « Charges » du dossier, dans l'espace comptable.

## Boutons qui l’ouvrent

- « Charges » (entrée de menu) : Propriétaire et chaque administrateur, de tous les établissements ou d’une sélection, sur les établissements de sa portée, chaque geste selon ses autorisations
- « Charges de l’établissement (panneau de l’établissement) » (entrée de menu) : Responsable et comptes de l’établissement qui ajoutent des charges
- « Mes notes de frais (panneau de l’établissement) » (entrée de menu) : Vendeur et tout compte qui a des notes de frais
- « Mes véhicules (dans « Votre profil ») » (page hors menu) : Comptes qui saisissent des indemnités kilométriques
- « Charges (onglet du dossier, espace du cabinet) » (onglet du dossier) : Équipe du dossier, sous la case « Charges »
- « Cadre rouge d’une ouverture : Charges » (page hors menu) : Opérateur de l’éditeur qui a pris l’ouverture, en lecture seule, 24 heures au plus (la page s’ouvre depuis editeur/ouvertures, où sont les écrans N25.11-cadre-rouge-*)

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Ajouter un type | C10.2, E10.1, E4.12, E9.7, F10.13, F10.5, F10.8, F10.9, F4.12, N10.1, N10.11, N17.12, N20.2, N9.7, R14.2, X9.1, X9.10, X9.2, X9.3, X9.4, X9.5, X9.6, X9.7, X9.8 | La fenêtre crée un type de la société sous un type de PILIQI, par « Ajouter le type ». | `types_de_charge_de_la_societe` | charges-et-tva.md:31 |
| Supprimer un type | C10.2, E10.1, E4.12, E9.7, F10.13, F10.5, F10.8, F10.9, F4.12, N10.1, N10.11, N20.2, N9.7, R14.2, X9.1, X9.10, X9.2, X9.3, X9.4, X9.5, X9.6, X9.7, X9.8 | La fenêtre supprime un type qu’aucune charge ne porte, ou archive un type qui sert. | `types_de_charge_de_la_societe` | charges-et-tva.md:31 |
| Supprimer | C10.2, E10.1, E10.2, E20.6, E4.12, E9.7, F10.13, F10.5, F10.8, F10.9, F4.12, N10.1, N17.12, N20.2, N20.6, N9.7, R14.2 | La confirmation efface une charge non validée, avec ses lignes, son trajet et ses fichiers. | `charges`, `lignes_de_charge`, `pieces_de_charge`, `trajets`, `fichiers_en_controle_societe`, `place_documents` | charges-et-tva.md:46, place-des-documents.md:16 |
| Enregistrer (à valider par le comptable) | C10.2, E10.1, E10.2, F10.13, F10.8, F10.9 | Crée la charge, « à valider » ou « pièce sans chiffres », avec ses lignes et sa pièce. | `charges`, `lignes_de_charge`, `pieces_de_charge`, `fichiers_en_controle_societe`, `place_documents` | charges-et-tva.md:29, charges-et-tva.md:37, charges-et-tva.md:44, place-des-documents.md:16 |
| Déposer la pièce | C27 | Joint sa pièce à une charge qui n’en a pas, une fois les contrôles du fichier passés. | `pieces_de_charge`, `fichiers_en_controle_societe`, `place_documents` | charges-et-tva.md:29, charges-et-tva.md:30, place-des-documents.md:16 |
| Valider | C27, N17.12, R14.2 | Valide la charge et écrit ce qu’elle entraîne : écriture, fiche d’immobilisation, TVA d’un cadeau, calcul d’un trajet. | `charges`, `trajets`, `tva_collectee_des_cadeaux`, `immobilisations`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `lignes_de_charge`, `pieces_de_charge` | charges-et-tva.md:17, charges-et-tva.md:19, charges-et-tva.md:38, charges-et-tva.md:46, charges-et-tva.md:53, charges-et-tva.md:73, comptabilite.md:49, charges-et-tva.md:52 |
| Corriger | E20.6, N10.1, N17.12, N20.6, R14.2 | Crée l’extourne et la charge nouvelle d’une charge validée, avec le motif, sans la modifier. | `charges`, `lignes_de_charge`, `pieces_de_charge`, `fichiers_en_controle_societe`, `trajets`, `tva_collectee_des_cadeaux`, `immobilisations`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer` | charges-et-tva.md:30, charges-et-tva.md:46, charges-et-tva.md:54, charges-et-tva.md:73, comptabilite.md:49 |
| Ajouter une charge La pièce (PDF, JPEG ou PNG) Glissez-déposez vos fichiers ou Parcourir… | E4.12, F4.12 | Le fichier déposé est gardé hors de toute pièce le temps de ses contrôles. | `fichiers_en_controle_societe`, `place_documents` | charges-et-tva.md:29, place-des-documents.md:16 |
| Ajouter une charge La pièce (PDF, JPEG, PNG ou photo d’iPhone) Glissez-déposez vos fichie… | E4.12, F4.12 | Le fichier ou la photo déposés, dix au plus, sont gardés hors de toute pièce le temps de leurs contrôles. | `fichiers_en_controle_societe`, `place_documents` | charges-et-tva.md:29, charges-et-tva.md:30, place-des-documents.md:16 |
| Ajouter un avoir | E10.1, N10.1 | La fenêtre crée l’avoir du fournisseur, rattaché à la charge validée, à valider comme une charge. | `charges`, `lignes_de_charge`, `pieces_de_charge`, `fichiers_en_controle_societe` | charges-et-tva.md:47 |
| Reprendre | N10.1 | Crée au mois choisi une charge « à valider » avec le type, le fournisseur, l’établissement et les lignes, sans pièce. | `charges`, `lignes_de_charge` | charges-et-tva.md:40 |
| Remplacer la pièce | N10.4, N10.8 | Remplace la pièce de la note de frais, l’ancienne restant gardée et marquée. | `charges`, `pieces_de_charge`, `fichiers_en_controle_societe`, `place_documents` | charges-et-tva.md:30, charges-et-tva.md:45, place-des-documents.md:16 |
| Déposer la note | N10.4 | Crée la note de frais du compte, « à valider », avec sa pièce. | `charges`, `pieces_de_charge`, `fichiers_en_controle_societe`, `place_documents` | charges-et-tva.md:22, charges-et-tva.md:44, place-des-documents.md:16 |
| Déposer le trajet | N10.4, N10.8 | Crée le trajet et sa charge « à valider », avec l’état du trajet pour pièce, et les kilomètres déjà indemnisés de l’année. | `trajets`, `charges`, `pieces_de_charge` | charges-et-tva.md:50, charges-et-tva.md:52, charges-et-tva.md:53 |
| Enregistrer (charge) | N10.9, N17.12, N2b | Enregistre la charge non validée modifiée, et son changement d’établissement. | `charges`, `lignes_de_charge`, `pieces_de_charge`, `trajets`, `fichiers_en_controle_societe` | charges-et-tva.md:14, charges-et-tva.md:16 |
| Enregistrer (profil) | N10.9, N17.12, N2b | Change le nom ou l’adresse de contact du compte. | `users` | connexion-et-securite.md:53 |
| Confirmer | N10.9 | Enregistre l’adresse de contact du compte. | `users` | connexion-et-securite.md:53 |
| Remplacer | N10.9 | Remplace la carte grise d’un véhicule qui ne porte aucun trajet validé. | `vehicules_personnels`, `fichiers_en_controle_societe` | charges-et-tva.md:51 |
| Renvoyer au client | N17.12, R14.2 | Renvoie la charge au client, « renvoyée », avec un mot obligatoire. | `charges` | charges-et-tva.md:45 |
| Supprimer la charge | N20.6 | Efface une charge non validée, avec ses lignes, son trajet et ses fichiers. | `charges`, `lignes_de_charge`, `pieces_de_charge`, `trajets`, `fichiers_en_controle_societe`, `place_documents` | charges-et-tva.md:46, place-des-documents.md:16 |
| Enregistrer les chiffres | N20.6 | Écrit les lignes d’une charge sans chiffres, qui passe « à valider ». | `charges`, `lignes_de_charge` | charges-et-tva.md:37, charges-et-tva.md:44 |
| Retirer | N2b | Retire un appareil de confiance du compte. | `appareils_de_confiance` | connexion-et-securite.md:47 |
| Déconnecter | N2b | Ferme la session ouverte sur un autre appareil. | `sessions` | connexion-et-securite.md:58 |
| Déconnecter tous les autres appareils | N2b | La fenêtre, avec le mot de passe, ferme toutes les autres sessions du compte. | `sessions` | connexion-et-securite.md:58 |
| Ajouter le véhicule | N2b | Crée le véhicule personnel du compte, avec sa carte grise. | `vehicules_personnels`, `fichiers_en_controle_societe` | charges-et-tva.md:51 |
| Ajouter la charge | R14.2 | Crée la charge avec ses chiffres et sa pièce, née validée quand qui l’ajoute peut valider. | `charges`, `lignes_de_charge`, `pieces_de_charge`, `fichiers_en_controle_societe`, `tva_collectee_des_cadeaux`, `immobilisations`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `place_documents` | charges-et-tva.md:19, charges-et-tva.md:20, comptabilite.md:49, place-des-documents.md:16 |
| Enregistrer (à valider par le cabinet) | R14.2 | Crée la charge « à valider », saisie par un membre de l’équipe qui ne valide pas. | `charges`, `lignes_de_charge`, `pieces_de_charge`, `fichiers_en_controle_societe`, `place_documents` | charges-et-tva.md:20, place-des-documents.md:16 |
| Valider les 3 charges | E14.1 | Valide d’un geste les charges qui attendent, avec ce que chaque validation entraîne. | `charges`, `trajets`, `tva_collectee_des_cadeaux`, `immobilisations`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `lignes_de_charge`, `pieces_de_charge` | charges-et-tva.md:17, charges-et-tva.md:19, charges-et-tva.md:38, charges-et-tva.md:46, charges-et-tva.md:53, charges-et-tva.md:73, comptabilite.md:49, charges-et-tva.md:52 |
| Renvoyer | E14.1 | Renvoie la charge au client, « renvoyée », avec un mot obligatoire. | `charges` | charges-et-tva.md:45 |
| Ajouter le type | E9.7 | Dans la fenêtre, crée le type de la société sous un type de PILIQI. | `types_de_charge_de_la_societe` | charges-et-tva.md:31 |
| Archiver | E9.7 | Dans la fenêtre, archive un type qui sert. | `types_de_charge_de_la_societe` | charges-et-tva.md:31 |
| Choisir un autre fichier | N10.9 | Envoie au contrôle un autre fichier pour la carte grise refusée. | `fichiers_en_controle_societe` | charges-et-tva.md:51 |
| Cocher un type habituel | N10.1 | Coche ou décoche un type de PILIQI « habituel » pour la société : sa ligne reste au tableau même sans charge. | `societes` | charges-et-tva.md:26, charges-et-tva.md:31 |

### Sans effet

- Télécharger
- Ajouter un autre taux
- Ajouter une charge
- Ajouter cette fonction
- Écrire les chiffres
- Reprendre ce mois-ci
- Corriger avec un motif
- Saisir le prévisionnel
- Retirer cette ligne
- Ajouter un trajet
- Déposer une note de frais
- Changer le mot de passe
- Mettre en service
- Changer d’adresse
- Générer de nouveaux codes
- Changer d’application
- Ajouter un véhicule
- Modifier

## Tâches

- `baremes_kilometriques` : une ligne ajoutée par une migration ou par une commande de l’éditeur, à chaque barème publié. (outillage.md:55, outillage.md:60)
- `types_de_charge_piliqi` : la liste datée des types, écrite par une migration ou par une commande de l’éditeur. (outillage.md:55, charges-et-tva.md:32)

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| C10.2 | `images-module-10/C10.2-ajouter-une-charge-saint-martin-ht-et-taxe-de-la-piece`, `images-module-20b/F20b.1-C10.2-ajouter-une-charge-saint-martin-ht-et-taxe-de-la-piece-pieces` | Charges ; Ce qui est déjà saisi ; Charges de novembre 2027 ; La TVA du mois ; TVA du mois après le report du crédit : Novembre 2027 |
| C20 | `images-module-1d/images-module-24-C20-charges-apres-retrait` | Charges ; Ce qui est déjà saisi ; Charges de novembre 2027 |
| C27 | `images-module-1d/images-module-24-C27-charge-en-attente-de-sa-piece` | Charges ; Charges de janvier 2028 |
| E10.1 | `images-module-1d/images-module-10-E10.1-ajouter-une-charge-article-283`, `images-module-1d/images-module-10-E10.1-ajouter-une-charge-bien-union`, `images-module-1d/images-module-10-E10.1-ajouter-une-charge-cadeau`, `images-module-1d/images-module-10-E10.1-ajouter-une-charge-carburant`, `images-module-1d/images-module-10-E10.1-ajouter-une-charge-debits-et-immobilisation`, `images-module-1d/images-module-10-E10.1-ajouter-une-charge-hotel-en-deplacement`, `images-module-1d/images-module-10-E10.1-ajouter-une-charge-ligne-mixte`, `images-module-1d/images-module-10-E10.1-ajouter-une-charge-saint-martin`, `images-module-1d/images-module-10-E10.1-ajouter-une-charge-service-hors-de-france`, `images-module-1d/images-module-10-E10.1-ajouter-une-charge-sous-traitance`, `images-module-1d/images-module-10-E10.1-charges-avoir-fournisseur`, `images-module-1d/images-module-10-E10.1-charges-entete-et-tva-du-mois`, `images-module-1d/images-module-10-E10.1-charges-franchise-ou-forfait-agricole`, `images-module-1d/images-module-10-E10.1-charges-menu-reprendre-et-avoir`, `images-module-1d/images-module-10-E10.1-charges-societe-mixte-sans-prorata`, `images-module-1d/images-module-10-E10.1-charges-societe-suspendue`, `images-module-1d/images-module-10-E10.1-charges-tva-du-mois-remboursement-demande`, `images-module-20/F20.2-E10.1-ajouter-une-charge-carburant-pieces`, `images-module-20b/F20b.1-E10.1-ajouter-une-charge-article-283-pieces`, `images-module-20b/F20b.1-E10.1-ajouter-une-charge-bien-union-pieces`, `images-module-20b/F20b.1-E10.1-ajouter-une-charge-cadeau-pieces`, `images-module-20b/F20b.1-E10.1-ajouter-une-charge-debits-et-immobilisation-pieces`, `images-module-20b/F20b.1-E10.1-ajouter-une-charge-hotel-en-deplacement-pieces`, `images-module-20b/F20b.1-E10.1-ajouter-une-charge-ligne-mixte-pieces`, `images-module-20b/F20b.1-E10.1-ajouter-une-charge-saint-martin-pieces`, `images-module-20b/F20b.1-E10.1-ajouter-une-charge-service-hors-de-france-pieces`, `images-module-20b/F20b.1-E10.1-ajouter-une-charge-sous-traitance-pieces` | Charges ; Ce qui est déjà saisi ; Charges de novembre 2027 ; La TVA du mois ; TVA du mois après le report du crédit : Novembre 2027 ; TVA des charges ; TVA du mois après le report du crédit : Septemb… |
| E10.2 | `images-module-1d/images-module-10-E10.2-ajouter-une-charge-etablissement`, `images-module-1d/images-module-10-E10.2-charges-etablissement-ferme`, `images-module-1d/images-module-10-E10.2-charges-etablissement-ligne-mixte`, `images-module-20/F20.2-E10.2-ajouter-une-charge-etablissement-pieces` | Charges de l’établissement ; Ce qui est déjà saisi ; Charges de novembre 2027 ; La TVA du mois |
| E20.6 | `images-module-1d/images-module-20-E20.6-charges-lecture-d-une-piece-en-plusieurs-fichiers`, `images-module-1d/images-module-20-E20.6-charges-lecture-d-une-piece-illisible-corriger` | Charges de l’établissement ; Ce qui est déjà saisi ; Charges de novembre 2027 ; La TVA du mois |
| E4.12 | `images-module-1d/images-module-04-E4.12-charges-fournisseur-de-la-societe`, `images-module-20/F20.2-E4.12-charges-fournisseur-de-la-societe-pieces` | Charges ; Ce qui est déjà saisi ; Charges de novembre 2027 ; La TVA du mois ; TVA du mois après le report du crédit : Novembre 2027 |
| E9.7 | `images-module-1d/images-module-09-E9.7-ajouter-un-type-de-charge`, `images-module-1d/images-module-09-E9.7-charges-a-valider-d-une-facture-recue`, `images-module-1d/images-module-09-E9.7-supprimer-un-type-de-charge` | Charges ; Ce qui est déjà saisi ; Charges de novembre 2027 ; La TVA du mois ; TVA du mois après le report du crédit : Novembre 2027 |
| F10.13 | `images-module-10/F10.13-ajouter-une-charge-autoliquidation`, `images-module-20b/F20b.1-F10.13-ajouter-une-charge-autoliquidation-pieces` | Charges ; Ce qui est déjà saisi ; Charges de novembre 2027 ; La TVA du mois ; TVA du mois après le report du crédit : Novembre 2027 |
| F10.5 | `images-module-10/F10.5-charges-sans-les-remboursements` | Charges ; Ce qui est déjà saisi ; Charges de novembre 2027 ; La TVA du mois ; TVA du mois après le report du crédit : Novembre 2027 |
| F10.8 | `images-module-10/F10.8-ajouter-une-charge-taux`, `images-module-20b/F20b.1-F10.8-ajouter-une-charge-taux-pieces` | Charges ; Ce qui est déjà saisi ; Charges de novembre 2027 ; La TVA du mois ; TVA du mois après le report du crédit : Novembre 2027 |
| F10.9 | `images-module-10/F10.9-ajouter-une-charge-nature-de-la-ligne`, `images-module-20b/F20b.1-F10.9-ajouter-une-charge-nature-de-la-ligne-pieces` | Charges ; Ce qui est déjà saisi ; Charges de novembre 2027 ; La TVA du mois ; TVA du mois après le report du crédit : Novembre 2027 |
| F4.12 | `images-module-20b/F20b.1-F4.12-charges-aide-du-fournisseur-pieces`, `images-module-04/F4.12-charges-aide-du-fournisseur` | Charges ; Ce qui est déjà saisi ; Charges de novembre 2027 ; La TVA du mois ; TVA du mois après le report du crédit : Novembre 2027 |
| N10.1 | `images-module-10/N10.1-choix-mois-reprendre-ce-mois-ci-nouvelle-charge`, `images-module-10/N10.1-choix-mois-reprendre-ce-mois-ci-nouvelle-charge-apres`, `images-module-10/N10.1-confirmation-supprimer-charge-charge-valider-cha`, `images-module-10/N10.1-confirmation-supprimer-charge-charge-valider-cha-apres`, `images-module-10/N10.1-fenetre-charges-d-une-case`, `images-module-10/N10.1-fenetre-corriger-avec-motif-charge-validee-extou`, `images-module-10/N10.1-fenetre-corriger-avec-motif-charge-validee-extou-apres`, `images-module-10/N10.1-fenetre-piece-charge-apercu-piece-detail-charge`, `images-module-10/N10.1-fenetre-types-charge-types-habituels-coches-type` | Charges ; Ce qui est déjà saisi ; Charges de novembre 2027 ; La TVA du mois ; TVA du mois après le report du crédit : Novembre 2027 |
| N10.10 | `images-module-10/N10.10-etat-annuel-des-trajets`, `images-module-10/N10.10-etat-annuel-des-trajets-sans-trajet` | État annuel des trajets ; Trajets de 2027 ; Cumul de l’année |
| N10.11 | `images-module-10/N10.11-trajet-dans-les-charges`, `images-module-10/N10.11-trajet-dans-les-charges-refus-carte-grise`, `images-module-10/N10.11-trajet-dans-les-charges-sans-trajet` | Charges ; Charges de décembre 2027 ; État du trajet ; La TVA du mois ; TVA du mois après le report du crédit : Novembre 2027 |
| N10.3 | `images-module-10/N10.3-charges-societe-m-brunet-ferme-val-regime-agrico`, `images-module-10/N10.3-charges-societe-s-carpentier-domaine-cedres-regi` | Charges ; Charges de novembre 2027 |
| N10.4 | `images-module-20/F20.6-N10.4-piece-deja-deposee-message`, `images-module-20/F20.6-N10.4-remplacer-la-piece-ancienne-gardee`, `images-module-10/N10.4-aucune-note`, `images-module-10/N10.4-deposer-une-note`, `images-module-10/N10.4-fenetre-ajouter-trajet-deplacement-avec-mon-vehi`, `images-module-10/N10.4-fenetre-ajouter-trajet-deplacement-avec-mon-vehi-apres`, `images-module-10/N10.4-lecture-seule`, `images-module-10/N10.4-mes-notes-de-frais`, `images-module-10/N10.4-piece-deja-deposee`, `images-module-10/N10.4-remplacer-la-piece` | Mes notes de frais ; Mes notes |
| N10.6 | `images-module-10/N10.6-charges-societe-vues-administrateur-selection-et` | Charges ; Charges de novembre 2027 |
| N10.8 | `images-module-10/N10.8-ajouter-un-trajet`, `images-module-10/N10.8-ajouter-un-trajet-premier-trajet`, `images-module-10/N10.8-ajouter-un-trajet-refus-kilometres` | Mes notes de frais ; Mes notes |
| N10.9 | `images-module-10/N10.9-fenetre-changer-l-adresse-de-contact`, `images-module-10/N10.9-fenetre-changer-l-adresse-de-contact-apres`, `images-module-10/N10.9-fenetre-changer-le-nom`, `images-module-10/N10.9-fenetre-changer-le-nom-apres`, `images-module-10/N10.9-mes-vehicules`, `images-module-10/N10.9-mes-vehicules-refus-format`, `images-module-10/N10.9-mes-vehicules-vide` | Votre profil ; Votre compte ; Votre nom ; Adresse e-mail de contact (facultative) ; Mot de passe ; Double authentification ; Mes véhicules |
| N17.12 | `images-module-17/N17.12-charge-validee-collaboratrice`, `images-module-17/N17.12-modification-charge-formulaire-edition`, `images-module-17/N17.12-modification-charge-formulaire-edition-apres` | SAS Lebrun Mobile ; Ce qui est déjà saisi ; Charges de novembre 2027 ; La TVA du mois ; TVA du trimestre après le report du crédit : 4e trimestre 2027 |
| N20.2 | `images-module-20b/N20.2-fenetre-types-charge-societe-liste-types-societe` | Charges ; Ce qui est déjà saisi ; Charges de novembre 2027 ; La TVA du mois ; TVA du mois après le report du crédit : Novembre 2027 |
| N20.6 | `images-module-20b/N20.6-confirmation-suppression-charge-valider`, `images-module-20b/N20.6-confirmation-suppression-charge-valider-apres`, `images-module-20/N20.6-email-compte-bancaire-a-confirmer`, `images-module-20/N20.6-email-compte-bancaire-confirme`, `images-module-20/N20.6-email-compte-bancaire-enregistre`, `images-module-20/N20.6-email-compte-bancaire-refuse`, `images-module-20/N20.6-fenetre-corriger-charge-validee-motif-obligatoir`, `images-module-20/N20.6-fenetre-corriger-charge-validee-motif-obligatoir-apres`, `images-module-20b/N20.6-fenetre-ecrire-chiffres-charge-deposee-sans-chif`, `images-module-20b/N20.6-fenetre-ecrire-chiffres-charge-deposee-sans-chif-apres` | Charges de l’établissement ; Ce qui est déjà saisi ; Charges de novembre 2027 ; La TVA du mois |
| N2b | `images-module-2b/N2b-fenetre-ajouter-vehicule-profil-type-puissance-i`, `images-module-2b/N2b-fenetre-ajouter-vehicule-profil-type-puissance-i-apres` | Votre profil ; Votre compte ; Votre nom ; Adresse e-mail de connexion ; Mot de passe ; Double authentification ; Appareils de confiance ; Vos appareils et connexions |
| N9.7 | `images-module-09/N9.7-confirmation-supprimer-charge-valider`, `images-module-09/N9.7-confirmation-supprimer-charge-valider-apres`, `images-module-09/N9.7-lecture-piece-charge-ecran-lecture-pieces` | Charges ; Ce qui est déjà saisi ; Charges de novembre 2027 ; La TVA du mois ; TVA du mois après le report du crédit : Novembre 2027 |
| R14.2 | `images-module-17/F17.12-R14.2-charges-collaboratrice`, `images-module-17/F17.12-R14.2-renvoyer-une-charge`, `images-module-14/R14.2-apercu-piece-charge`, `images-module-14/R14.2-charges-assistante`, `images-module-14/R14.2-charges-sans-report-du-credit`, `images-module-14/R14.2-charges-sans-signataire`, `images-module-14/R14.2-fenetre-ajouter-une-charge`, `images-module-14/R14.2-fenetre-ajouter-une-charge-apres`, `images-module-14/R14.2-fenetre-ajouter-une-charge-assistante`, `images-module-14/R14.2-fenetre-ajouter-une-charge-assistante-apres`, `images-module-14/R14.2-fenetre-ajouter-une-charge-sans-signataire`, `images-module-14/R14.2-fenetre-ajouter-une-charge-sans-signataire-apres`, `images-module-14/R14.2-fenetre-ajouter-une-charge-signataire`, `images-module-14/R14.2-fenetre-ajouter-une-charge-signataire-apres`, `images-module-14/R14.2-fenetre-charges-d-une-case`, `images-module-14/R14.2-fenetre-corriger-une-charge`, `images-module-14/R14.2-fenetre-corriger-une-charge-apres`, `images-module-14/R14.2-fenetre-supprimer-une-charge`, `images-module-14/R14.2-fenetre-supprimer-une-charge-apres`, `images-module-14/R14.2-renvoyer-une-charge` | SAS Lebrun Mobile ; Ce qui est déjà saisi ; Charges de novembre 2027 ; La TVA du mois ; TVA du trimestre après le report du crédit : 4e trimestre 2027 ; SAS Atelier Morel ; TVA du mois après le repor… |
| X9.1 | `images-module-09-exemples/X9.1-charge-loyer` | Charges ; Ce qui est déjà saisi ; Charges de novembre 2027 |
| X9.10 | `images-module-09-exemples/X9.10-charge-cadeaux` | Charges ; Ce qui est déjà saisi ; Charges de novembre 2027 |
| X9.2 | `images-module-09-exemples/X9.2-charge-electricite` | Charges ; Ce qui est déjà saisi ; Charges de novembre 2027 |
| X9.3 | `images-module-09-exemples/X9.3-charge-telephone` | Charges ; Ce qui est déjà saisi ; Charges de novembre 2027 |
| X9.4 | `images-module-09-exemples/X9.4-charge-honoraires` | Charges ; Ce qui est déjà saisi ; Charges de novembre 2027 |
| X9.5 | `images-module-09-exemples/X9.5-charge-gazole` | Charges ; Ce qui est déjà saisi ; Charges de novembre 2027 |
| X9.6 | `images-module-09-exemples/X9.6-charge-hotel` | Charges ; Ce qui est déjà saisi ; Charges de novembre 2027 |
| X9.7 | `images-module-09-exemples/X9.7-charge-fournitures` | Charges ; Ce qui est déjà saisi ; Charges de novembre 2027 |
| X9.8 | `images-module-09-exemples/X9.8-charge-sous-traitance` | Charges ; Ce qui est déjà saisi ; Charges de novembre 2027 |

## Boutons qui ouvrent

- « Types de charge » (C10.2) : N10.1 · Types de charge · PILIQI
- « ✓ 3 » (C10.2)
- « ✓ » (C10.2)
- « ↩ » (C10.2)
- « ! » (C10.2)
- « ◦ » (C10.2)
- « Janv. » (C10.2)
- « Févr. » (C10.2)
- « Mars » (C10.2)
- « Avr. » (C10.2)
- « Mai » (C10.2)
- « Juin » (C10.2)
- « Juil. » (C10.2)
- « Août » (C10.2)
- « Sept. » (C10.2)
- « Oct. » (C10.2)
- « Nov. » (C10.2)
- « Déc. » (C10.2) : N10.11 · Charges · trajets
- « Voir la pièce : facture-casque-audio.pdf » (C10.2) : N10.1 · La pièce d’une charge · PILIQI
- « Voir la pièce : ticket-station-du-canal.jpg » (C10.2) : N10.1 · La pièce d’une charge · PILIQI
- « Voir la pièce : facture-hotel-salon-mobile.pdf » (C10.2) : N10.1 · La pièce d’une charge · PILIQI
- « Voir la pièce : ticket-restaurant-le-comptoir.jpg » (C10.2) : N10.1 · La pièce d’une charge · PILIQI
- « Voir la pièce : facture-fleurs-et-coffrets.pdf » (C10.2) : N10.1 · La pièce d’une charge · PILIQI
- « Voir la pièce : photo-ticket-parking.jpg » (C10.2) : N10.1 · La pièce d’une charge · PILIQI
- « · » (C10.2) : C10.2 · Ajouter une charge à Saint-Martin, HT et taxe de la pièce : pièce en plusieurs fi…
- « Voir la pièce : facture-fournitures.pdf » (C20) : N10.1 · La pièce d’une charge · PILIQI
- « Autres gestes » (E10.1)
- « Voir la pièce : carte-grise-208.pdf » (N10.11) : E10.1 · Charges
- « carte-grise-208.pdf » (N10.11) : E10.1 · Charges
- « Afficher le mot de passe » (N10.9)
- « Charges » (N17.12)
- « Voir la pièce : FE-27-4410.xml » (N17.12) : R14.2 · La pièce d’une charge · collaboratrice comptable · PILIQI
- « Voir la pièce : marketplace-commissions-novembre-2027.pdf » (N17.12) : R14.2 · La pièce d’une charge · collaboratrice comptable · PILIQI
- « TVA » (R14.2)
- « Ventes et achats » (R14.2)

## Mène à

- `acces/profil` : « Annuler », « Changer d’adresse », « Changer d’application », « Changer le mot de passe », « Déconnecter », « Déconnecter tous les autres appareils », « Enregistrer », « Fermer » …
- `cabinet/banque` : « Banque »
- `cabinet/comptes` : « Comptes »
- `cabinet/conseil-et-is` : « Conseil et IS »
- `cabinet/controles` : « Contrôles »
- `cabinet/dossiers` : « Dossiers »
- `cabinet/echanges` : « Échanges »
- `cabinet/ecritures` : « Écritures »
- `cabinet/fiche` : « Fiche »
- `cabinet/mission` : « Mission »
- `cabinet/paie-et-dsn` : « Conseil et IS », « Juridique », « Paie et DSN »
- `cabinet/pieces` : « Pièces »
- `cabinet/synthese` : « Renvoyer au client », « Synthèse »
- `cabinet/ventes-et-achats` : « Ventes et achats »
- `commun/fichiers-recus-et-place` : « Déposer la pièce »
- `etablissement/factures-d-achat` : « Facture reçue d’origine », « Voir la facture reçue »
- `etablissement/telecharger-les-documents` : « Télécharger »
- `societe/achats-et-depenses` : « Types de charge »
- `societe/credit-de-tva-et-prorata` : « Corriger avec un motif », « Prorata de déduction », « Saisir le prévisionnel »
- `societe/fonctions-et-options` : « Ajouter cette fonction »
- `societe/fournisseurs` : « Ouvrir PILIQI »
- `societe/tableau-de-bord` : « Ouvrir PILIQI »
- `societe/tva` : « Modifier », « Reprendre ce mois-ci », « TVA »

## Tables

- `baremes_kilometriques` : le barème kilométrique publié, une ligne par type de véhicule, puissance et tranche de distance.
- `charges` : une charge de toute la société ou d'un établissement, note de frais et trajet compris, avec son avoir et son extourne ; ceux-ci portent leurs montants en négatif.
- `fichiers_en_controle_societe` : fichier envoyé pour une charge, un échange avec le comptable, une fiche, la banque ou la comptabilité de la société, tenu hors de toute pièce, lisible par personne, jusqu'à la fin de ses contrôles, puis jusqu'à ce qu'il rejoigne sa pièce.
- `lignes_de_charge` : une ligne d'une charge, d'un taux et d'une nature, avec sa TVA déductible ; celles d'un avoir et d'une extourne portent le signe de leur charge.
- `pieces_de_charge` : un fichier de la pièce d'une charge, reçu, fait par PILIQI ou lu dans la facture électronique reçue.
- `trajets` : un trajet indemnisé d'un compte, avec son calcul fait une seule fois à la validation, ou ses kilomètres d'une année déjà indemnisés hors de PILIQI.
- `tva_collectee_des_cadeaux` : la TVA qu'une charge validée ajoute à la déclaration en cours : TVA collectée d'un cadeau déjà déduit, régularisation d'une ligne mixte au prorata définitif, ou annulation de l'une d'elles quand sa charge se corrige ; écrite par les fonctions de la base qui valident un cadeau, confirment un prorata et corrigent une charge, dans toute la société.
- `types_de_charge_de_la_societe` : un type de charge que la société ajoute, sous un type de PILIQI dont il reprend le compte, la nature proposée et la règle du mois.
- `types_de_charge_piliqi` : la liste datée des types de charge de PILIQI, chacun avec son compte, sa nature proposée et sa règle du mois de TVA.
- `vehicules_personnels` : un véhicule personnel d'un compte de la société, avec sa carte grise, pour ses indemnités kilométriques.

## Lot

- L34, L40, L100, L79

## Fichiers communs

- `commun/isolation`, `commun/isolation-espace-de-la-societe`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/demandes-repetees`, `commun/isolation-cabinets`, `commun/ecritures-comptables`, `commun/versions-des-regles-fiscales`, `commun/calcul-des-ventes`, `commun/ouvertures-de-l-editeur`, `commun/lecture-seule-et-fermeture`, `commun/organisation`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

<!-- RÈGLES -->
charges-et-tva.md:12
charges-et-tva.md:13
charges-et-tva.md:14
charges-et-tva.md:15
charges-et-tva.md:16
charges-et-tva.md:17
charges-et-tva.md:18
charges-et-tva.md:19
charges-et-tva.md:20
charges-et-tva.md:21
charges-et-tva.md:22
charges-et-tva.md:23
charges-et-tva.md:24
charges-et-tva.md:25
charges-et-tva.md:26
charges-et-tva.md:27
charges-et-tva.md:28
charges-et-tva.md:29
charges-et-tva.md:30
charges-et-tva.md:31
charges-et-tva.md:32
charges-et-tva.md:33
charges-et-tva.md:34
charges-et-tva.md:35
charges-et-tva.md:36
charges-et-tva.md:37
charges-et-tva.md:38
charges-et-tva.md:39
charges-et-tva.md:40
charges-et-tva.md:41
charges-et-tva.md:42
charges-et-tva.md:43
charges-et-tva.md:44
charges-et-tva.md:45
charges-et-tva.md:46
charges-et-tva.md:47
charges-et-tva.md:48
charges-et-tva.md:49
charges-et-tva.md:50
charges-et-tva.md:51
charges-et-tva.md:52
charges-et-tva.md:53
charges-et-tva.md:54
charges-et-tva.md:55
charges-et-tva.md:56
charges-et-tva.md:57
charges-et-tva.md:58
charges-et-tva.md:59
charges-et-tva.md:60
charges-et-tva.md:61
charges-et-tva.md:62
charges-et-tva.md:63
charges-et-tva.md:64
charges-et-tva.md:65
charges-et-tva.md:66
charges-et-tva.md:67
charges-et-tva.md:68
charges-et-tva.md:69
charges-et-tva.md:70
charges-et-tva.md:71
charges-et-tva.md:72
charges-et-tva.md:73
charges-et-tva.md:74
charges-et-tva.md:75
charges-et-tva.md:76
charges-et-tva.md:77
charges-et-tva.md:78
charges-et-tva.md:79
charges-et-tva.md:80
charges-et-tva.md:81
charges-et-tva.md:82
charges-et-tva.md:83
charges-et-tva.md:84
charges-et-tva.md:85
charges-et-tva.md:86
charges-et-tva.md:87
charges-et-tva.md:88
charges-et-tva.md:89
charges-et-tva.md:90
charges-et-tva.md:91
charges-et-tva.md:92
charges-et-tva.md:93
charges-et-tva.md:94
charges-et-tva.md:95
facture-electronique.md:124
lois-a-relire.md:108
lois-a-relire.md:110
lois-a-relire.md:111
lois-a-relire.md:112
