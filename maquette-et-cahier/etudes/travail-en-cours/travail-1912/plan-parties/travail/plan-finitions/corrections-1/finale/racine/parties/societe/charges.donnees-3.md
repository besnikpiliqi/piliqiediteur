---
paths:
  - "app/Domain/Charges/Models/Charge*"
  - "app/Domain/Charges/Models/LigneDeCharge*"
  - "app/Domain/Charges/Models/PieceDeCharge*"
  - "app/Domain/Charges/Models/TypeDeCharge*"
  - "app/Domain/Charges/Models/NoteDeFrais*"
  - "app/Domain/Charges/Models/IndemniteKilometrique*"
  - "app/Domain/Charges/Models/Vehicule*"
  - "app/Domain/Charges/Models/PropositionDeCharge*"
  - "app/Domain/Charges/Models/EtatDesCharges*"
  - "tests/Feature/**/Charges*"
  - "tests/Unit/**/Charges*"
  - "tests/Feature/**/NotesDeFrais*"
  - "tests/Unit/**/NotesDeFrais*"
  - "tests/Feature/**/MesVehicules*"
  - "tests/Unit/**/MesVehicules*"
  - "database/migrations/*_create_charges_table.php"
  - "database/migrations/*_create_fichiers_en_controle_societe_table.php"
  - "database/migrations/*_create_lignes_de_charge_table.php"
  - "database/migrations/*_create_pieces_de_charge_table.php"
  - "database/migrations/*_create_types_de_charge_de_la_societe_table.php"
  - "database/migrations/*_create_vehicules_personnels_table.php"
  - "database/migrations/*_create_kilometres_hors_piliqi_table.php"
  - "database/migrations/*_create_trajets_table.php"
  - "app/Domain/Charges/Models/Trajet*"
  - "app/Domain/Charges/Models/KilometresHorsPiliqi*"
  - "app/Domain/Charges/Models/VehiculePersonnel*"
  - "database/migrations/*_create_baremes_kilometriques_table.php"
  - "database/migrations/*_create_tva_collectee_des_cadeaux_table.php"
  - "database/migrations/*_create_types_de_charge_piliqi_table.php"
---

# Données de la partie societe/charges (fin)

Annexe de la section 4 de `charges.md` (tables : `charges.donnees.md`, `charges.donnees-2.md`, `charges.donnees-4.md`) : champs des écrans et détail des points ouverts de sa section 9. Les 41 écrans de la partie sont rangés par modèle ; seuls leurs éléments de cette partie sont décrits : le fond de page d'une autre partie se lit par elle (facture de vente et ses fenêtres « Redéposer la facture », « Retransmettre la facture » en N9.7 ; facture d'achat en N20.2 ; tableau de bord, TVA, prorata et crédit de TVA en N10.3 et N10.1 ; écritures, FEC et lettre de mission en N17.12 et F17.12 ; profil en N2b et N10.9 ; recettes de la banque en N10.6 ; page « Achats et dépenses » en E9.7 ; page de la facture reçue et sa fenêtre « Refuser la facture » en X9.1 à X9.10, point D4 ; fenêtres de confirmation par mot de passe ou double authentification de ces parties) ; les gestes (A1 à E12, H1 à H3) sont ceux de `charges.ecrans.md`. Abréviations des index : DM `charges_du_mois_idx`, EM `charges_etablissement_mois_idx`, AV `charges_a_valider_idx`, RV `charges_renvoyees_idx`, DP `charges_deposant_idx`, UU `charges_uuid_unique`, LR `lignes_de_charge_rang_unique`, PO `pieces_de_charge_charge_ordre_idx`.

## Champs des écrans

### Avec et sans la fonction « Charges »

Vues, qui les voit et messages : `charges.ecrans.md`, « Les vues ». Données seules :

- La garde commune lit `fonctions_societe` par son index, dans la transaction de chaque route, action et tâche (`abonnements-formules.md:31`, `:32`) ; sans « Charges », les mêmes lectures sur les mêmes index, aucun geste n'écrit, aucune colonne propre à cet état (`abonnements-formules.md:44`) ; « La TVA du mois » se lit seulement avec « TVA en temps réel ».
- Cabinet lié : lecture par le lien actif si « Charges », « Comptabilité » ou « TVA en temps réel » est prise ce jour-là (`isolation-cabinets.md:33`), puis par les fonctions du lien (fichier 2) ; « La TVA du mois » et ses montants seulement si le cabinet voit la TVA et que le client a « TVA en temps réel ».
- Expert-comptable déclaré : compte de la société, après `verrouiller_lien_du_cabinet` (`charges.donnees-4.md`), mêmes lectures que l'espace de la société, `piliqi.etablissements_lisibles` = établissements de sa déclaration, aucun établissement où écrire hors de la transaction d'un geste (`tables-de-la-base.md:127`, `:133` ; point D13).
- Miroir « Le dossier vu par le cabinet » et ouverture d'un opérateur de l'éditeur : lectures de l'espace de la société, en lecture seule.

### Place des documents déposés

Ce qui compte, contrôle, refus, messages et baisse : `charges.ecrans.md`, « Place des documents déposés ». Données seules :

- `compte_dans_la_place` (`pieces_de_charge`, `fichiers_en_controle_societe`) : vrai seulement pour un fichier d'une pièce de charge ou de note de frais déposé par un compte de la société, fixé à la réception par l'action d'après le geste et la charge (`place-des-documents.md:13`-`:19`).
- Ajout : fonction `compte_dans_la_place` de `societe/abonnement` (verrou de la ligne de la société en dernier, `vitesse-et-tables-de-totaux.md:97`, point D16) ; refus : aucune ligne de `fichiers_en_controle_societe`, ligne d'audit du refus seule. Baisse : fonction `retirer_de_la_place`, appelée par `supprimer_charge_non_validee`, au refus d'un envoi et par `effacer_envois_de_charges_echus` (quand `a_effacer`).
- Contrôle de la nuit : somme des tailles comptées de la société sur `pieces_de_charge_place_idx` et `fichiers_en_controle_societe_place_idx` (index seuls), comparée à `place_documents` (essai : 2 848 octets, la carte grise jamais comptée).

### Page « Charges » et ses vues : E10.1, E10.2, E14.1, R14.2, F17.12, N10.6, N10.3, F10.5, F14.10, F14.9, E4.12, F4.12, E20.6, E9.7, N9.7, X9.1, X9.2, X9.3, X9.4, X9.5, X9.6, X9.7, X9.8, X9.10

| Élément | Lecture ou colonne |
|---|---|
| Titre « Charges » (espace de la société), « Charges de l'établissement » (panneau), nom du client (espace du cabinet) | calculé |
| Filtre Période (année) | `mois_tva` du 1er janvier au 1er décembre, sur DM (espace de la société) ou EM (panneau, vue d'un établissement) |
| Filtre Vue : Toutes, À valider, Renvoyées, « Toute la société », un établissement | DM ; AV ; RV ; EM avec `etablissement_id IS NULL` ; EM avec l'établissement |
| Filtre Établissement | liste des établissements de la portée (`etablissements`, `isolation-espace-de-la-societe.md:50`), jamais les autres ni leur nombre (N10.6) ; EM |
| Mois (A2, Janv. à Déc.) | `mois_tva` = le mois, sur DM ou EM |
| Filtre Type (N10.11 : « Tous les types », « Indemnités kilométriques ») | égalité `type` après `mois_tva`, sur DM ou EM |
| En-tête « Charges validées en [année] » (hors taxes, nombre) | somme de `total_ht` des charges `validee` de l'année, extourne et avoir en moins, extourne d'un avoir en plus, et leur nombre, sur EM : branche `etablissement_id IS NULL` et établissements lisibles réunies, lignes lues dans la table, pas sur l'index seul (essai X2) |
| « TVA récupérée » | somme signée de `total_tva_deductible` validée |
| « Part non récupérable » | somme signée de `total_tva − total_tva_deductible` validée |
| « À valider par le cabinet », « dont pièces sans chiffres » | compte sur AV (`etat`) |
| « Renvoyées par le cabinet » (société), « Renvoyées à la société » (cabinet) | compte sur RV |
| « TVA des charges » (franchise, forfait ou régime simplifié agricole, activité exonérée ; E10.1, N10.3) | somme de `total_tva` validée, restée dans le coût ; calculé |
| « TVA déductible des charges à valider » (panneau) | somme de `total_tva_deductible` des charges à valider du mois, EM |
| « Ce qui est déjà saisi », tableau type × mois (colonnes Janv. à Déc.) : lignes | `type`, `type_de_la_societe_id` (nom : `types_de_charge_de_la_societe.nom`) ; types « habituels » sans charge : `societes.types_de_charge_habituels` (point D15) |
| Case : pastille, nombre, état le moins avancé, TTC | calculé par mois et type, pour l'année sur EM (essai X2), pour un mois sur DM ou EM (`etat`, compte, somme signée de `total_ttc`) |
| « Charges de [mois] », 50 par page, type par type | DM ou EM, curseur `(type, date_piece, id)`, `type` nul en dernier (H3) |
| Colonne État | `etat` ; marques : `tva_a_verifier`, `note_de_frais`, `origine` (plateforme : « Facture reçue », trajet), « Corrigée » (`charges_origine_idx`) |
| Type et date | `type` ou nom du type de la société ; `date_piece` |
| Fournisseur et n° | `fournisseur`, `numero_piece` |
| Établissement (espace de la société) | `etablissement_id` → nom, « Toute la société » si nul |
| TTC (« Montant » d'un trajet, N10.11) | `total_ttc`, en moins pour une extourne ou un avoir, en plus pour l'extourne d'un avoir ; trajet à valider : « Estimation, calculée à la validation » |
| « Déposé par » (N10.11) | `deposee_par_nom` |
| TVA déductible | `total_tva_deductible` (0 au forfait ou au régime simplifié agricole, en franchise, en activité exonérée : N10.3, `charges-et-tva.md:79`) |
| Gestes (O2 à O9) | calculé : droit du compte, `etat`, `nature`, lien actif ; nombre de fichiers par PO sur les 50 charges de la page |
| « La TVA du mois » et son tableau « TVA du mois après le report du crédit : [mois] » (« TVA du trimestre après le report du crédit : [trimestre] » au rythme trimestriel, `tva-exigible-et-regimes.md`) : « TVA collectée », déductible des achats | `TvaDeLaPeriode` de `societe/tva` |
| « TVA déductible » (achats + charges validées), « TVA du mois (réelle) », « TVA du mois (estimation) », « TVA à payer » | somme de `total_tva_deductible` du mois, validées, puis à valider (estimation), sur DM ou EM ; à payer calculé |
| « Crédit reporté de la période d'avant », « Crédit de TVA à reporter », « Crédit de TVA » et « dont remboursement demandé » (E10.1), sans les remboursements (F10.5) | `credits_de_tva` de `societe/credit-de-tva-et-prorata` |
| F14.10 « La TVA du mois » du tableau de bord | même calcul, établissements comptés selon `charges-et-tva.md:86` |
| E14.1, R14.2, F17.12 (comptable) | mêmes éléments ; cabinet par `grille_des_charges_du_lien` et `charges_du_lien_du_mois`, expert-comptable déclaré par les politiques ; montants de TVA seulement s'il voit la TVA |
| E20.6, N9.7 : « Pièce de la charge » | charge par UU ; fichiers par PO (`nom`, `type_mime`, `taille`, `retiree_le`, `remplacee_par_id`) ; copie d'affichage `chemin_affichage` ; pièce illisible : « Corriger » |
| « La pièce » (N10.1, N17.12, R14.2), à gauche | le fichier lui-même, montré par sa copie d'affichage : désignation, « Qté », montants et nom du fournisseur sont ceux du document, jamais des colonnes |
| « La pièce », à droite « La charge » : Type, Fournisseur, N° de la pièce, Date de la pièce, Établissement, Mois de TVA, Origine ou « Saisie », HT, TVA, TTC, TVA déductible | charge par UU : `type`, `fournisseur`, `numero_piece`, `date_piece`, `etablissement_id`, `mois_tva`, `origine` ou `deposee_par_nom` et `created_at`, totaux |
| « Charge à valider » (X9.1 à X9.10) : « Nature de la ligne », Taux, HT, TVA, TTC, « TVA déductible proposée » | lignes par LR : `nature`, `taux`, `ht`, `tva`, `ttc`, `tva_deductible` ; « Établissement destinataire et nature » : `etablissement_id`, `nature` |
| X9.10 « Bénéficiaire et nature », « Cumul de chaque bénéficiaire sur l'année » | `beneficiaire`, `nature_article` ; `lignes_de_charge_cadeaux_idx` |
| X9.8 « TVA autoliquidée », « TTC de la pièce », « Sur la déclaration de TVA (CA3), numéros » | `tva` ; `ht` (calculé, point ouvert D12) ; cases de la CA3 de chaque cas d'autoliquidation, calculées par `societe/tva` |
| X9.1, X9.2, X9.3, X9.4, X9.5, X9.6, X9.7, X9.8, X9.10, E9.7 : charge née d'une facture reçue (loyer, électricité, téléphone, honoraires, gazole, hôtel, fournitures, sous-traitance, cadeaux) | `origine = 'plateforme'`, `etat`, lignes par LR ; L5 mène à la facture par sa partie |
| E4.12, F4.12 : champ Fournisseur | noms des fiches non archivées (`fournisseurs`, index de `societe/fournisseurs`, `isolation-espace-de-la-societe.md:66`) et noms déjà écrits (`charges_fournisseur_cle_idx`, préfixe de `fournisseur_cle` cherché par intervalle, jamais `LIKE` : fiche de `charges`, essais X9, X10) |
| L1, fenêtre « [type] · [mois] » (« Loyer · novembre 2027 ») : État, Établissement, Fournisseur et n°, Date de la pièce (« Paiement non renseigné » si `date_paiement` nul), Origine, Pièce, HT, TVA, TTC, TVA déductible, Gestes | DM ou EM, égalité `(mois_tva, type)` ; Pièce : nom du premier fichier par PO |
| L4, vue « À valider » ; « À faire » | AV ; RV ; cabinet : `charges_a_valider_des_liens_du_cabinet` |
| L3, état des charges (PDF, Excel) | les mêmes lectures que la page, filtres compris ; lignes par LR |

### Fenêtre « Ajouter une charge » et ses états : E10.1, E10.2, C10.2, F10.13, F10.8, F10.9, F20.2, F20b.1, E14.1, R14.2, N17.12

| Champ | Colonne |
|---|---|
| La pièce, « Glissez-déposez vos fichiers ou Parcourir » (10 fichiers, ordre) | `fichiers_en_controle_societe` (`envoi`, `ordre`, `nom`, `taille`, `facture_papier`) puis `pieces_de_charge` ; suivi des envois par `fichiers_en_controle_societe_uuid_unique` |
| Type | `charges.type`, `type_de_la_societe_id` (types non archivés, `types_de_charge_de_la_societe_nom_unique`) |
| Fournisseur | `fournisseur` ; `fournisseur_id` si une fiche est choisie ; `fournisseur_cle` calculé |
| N° de la pièce | `numero_piece` ; doublon : `charges_fournisseur_numero_idx`, sans n° `charges_fournisseur_mois_ttc_idx`, dans la portée de la personne seulement |
| Date de la pièce, date de paiement, date de livraison | `date_piece`, `date_paiement`, `date_livraison` |
| Mois de TVA | `mois_tva`, proposé (calculé, `charges-et-tva.md:75`-`:77`), écrit par qui valide (`mois_tva_fixe`) |
| « Établissement concerné » | `etablissement_id` (nul : « Toute la société ») ; fixé dans le panneau |
| « Autoliquidation » (F10.13, quatre cas), fournisseur qui a opté pour les débits | `autoliquidation`, `fournisseur_opte_debits` |
| Note | `note` |
| « Une charge du même type est déjà saisie ce mois » | DM ou EM, égalité `(mois_tva, type)` |
| Par ligne : Nature (F10.9) | `lignes_de_charge.nature` ; `pourcentage_nature` calculé |
| Taux (F10.8), « sans TVA » | `taux`, `sans_tva` |
| HT, TVA, TTC | `ht`, `tva` ; `ttc` = HT + TVA ; écart de plus d'un centime confirmé : `tva_a_verifier` |
| « TVA déductible proposée » | `tva_deductible`, proposée = TVA × pourcentage (× `prorata_applique`), arrondie une fois ; écrite par qui valide |
| Affectation, mixte | `affectation`, `prorata_applique` |
| Immobilisation, Immeuble | `immobilisation`, `immeuble` |
| Bénéficiaire, nature de l'article (cadeau) | `beneficiaire`, `nature_article` ; cumul par `lignes_de_charge_cadeaux_idx` |
| C10.2 Saint-Martin : HT de la pièce, Taxe de la pièce | `ht − taxe_de_la_piece`, `taxe_de_la_piece` ; ligne `sans_tva`, `ht` = montant sans TVA |
| « Véhicule utilitaire (100 %) », « Fournisseur établi hors de France » (cases du dessin) | nature de ligne `vehicule_utilitaire` ; choix de l'autoliquidation (point ouvert D8) |
| Totaux de la fenêtre | calculé ; gardés dans `total_ht`, `total_tva`, `total_ttc`, `total_tva_deductible` |
| N17.12 « Modifier la charge » : Fournisseur, N° de la pièce, Date de la pièce, Date de paiement, HT, TVA, TTC, TVA déductible proposée, Note | mêmes colonnes ; lignes remplacées en entier (E3), jamais d'une charge validée |

### Fenêtres des gestes : N10.1, N9.7, N20.6, N17.12, R14.2, E20.6

| Fenêtre | Champs et lectures |
|---|---|
| « Écrire les chiffres de la pièce » (O2, E3 ; N20.6, N17.12) | `type`, lignes comme l'ajout (HT, TVA, TTC) ; `ttc_annonce` affiché ; `etat` passe `a_valider` |
| « Corriger avec un motif » (O5, E6 ; N10.1, N20.6, N17.12, R14.2) : Motif, Type de charge, Date de la pièce, Mois de TVA (« Celui de la charge corrigée »), Taux, HT, TVA, TTC, TVA déductible proposée | colonnes de la charge nouvelle et de ses lignes, comme l'ajout ; « Motif obligatoire » → `motif_correction` (extourne et charge nouvelle) ; mois au mois de la charge, ou au mois en cours s'il est déclaré (calculé) ; pièce lisible jointe, non comptée |
| « Renvoyer la charge au client » (O6, E5 ; R14.2) | « Un mot pour le client » → `motif_renvoi` ; `renvoyee_le`, auteur |
| « Supprimer la charge » (O4, E7 ; N9.7, N10.1, N20.6) | charge par UU ; `supprimer_charge_non_validee` |
| « Reprendre ce mois-ci » (O8, E8 ; N10.1) | « Mois de la nouvelle charge » → `mois_tva` de la charge nouvelle ; type, fournisseur, établissement et lignes recopiés, sans pièce ni n° |
| « Ajouter un avoir » (O9) | `nature = 'avoir'`, `charge_d_origine_id`, lignes et pièce comme l'ajout |
| « [type] · [mois] » (L1 ; N10.1) | DM ou EM |
| N20.6, e-mails de compte bancaire | `societe/fournisseurs` |

### Types de charge : N20.2, E9.7, F14.9, N10.1

| Élément | Colonne ou lecture |
|---|---|
| « Types de charge », « Types de la société » | `types_de_charge_de_la_societe` par `types_de_charge_de_la_societe_nom_unique` (nom, type de PILIQI, `archive_le`) |
| « Ajouter un type de charge » : Nom, Type de PILIQI (Loyer, Assurances, Formation… : codes de `charges_type_connu`) | `nom` (`nom_cle` calculé, unique), `type_piliqi` |
| « Supprimer un type de charge » | DELETE si aucune charge ne le porte (`charges_type_de_la_societe_idx`), sinon `archive_le` |
| « Types de PILIQI habituels de la société », cases (O10) | `societes.types_de_charge_habituels`, écrite par l'action de `societe/identite` (point D15) |
| F14.9 types montrés au comptable | `types_de_charge_lecture_par_le_lien_fn` ; boutons selon `charges-et-tva.md:31` |

### Notes de frais : N10.4, F20.6

| Élément | Colonne ou lecture |
|---|---|
| Liste « Mes notes de frais » : Date, Objet, Montant TTC, Pièce, État | DP (`deposee_par_id` = le compte, tri `date_piece`, `id`) : `date_piece`, `note`, `ttc_annonce` puis `total_ttc`, fichiers par PO, `etat` |
| « Déposer une note de frais » : Date, Montant TTC, Objet, pièce | `date_piece`, `ttc_annonce`, `note` ; `note_de_frais = true`, `etat = 'piece_sans_chiffres'`, `type` nul ; fichiers comme l'ajout |
| « Pièce déjà déposée » (F20.6) | `pieces_de_charge_empreinte_idx` (`societe_id`, `empreinte`), parmi les fichiers que le compte voit |
| « Remplacer la pièce » | ancien fichier : `retiree_le`, auteur, `remplacee_par_id` ; nouveau fichier par un envoi |

### Trajets et véhicules : N10.8, N10.10, N10.11, N10.9, N2b

Tables `vehicules_personnels`, `kilometres_hors_piliqi` et `trajets` (`charges.donnees-4.md`). « Mes véhicules », « Ajouter un véhicule » : `type`, `puissance_fiscale` (« Puissance administrative (CV) »), `immatriculation`, `electrique` (« 100 % électrique »), carte grise par un envoi `carte_grise` ; liste par `vehicules_personnels_compte_idx`, `user_id` = le compte. « Kilomètres déjà indemnisés cette année hors de PILIQI » : `kilometres_hors_piliqi.kilometres`, avant le premier trajet de l'année. « Ajouter un trajet » : `date_trajet`, `depart`, `arrivee`, `motif`, `aller_retour`, `kilometres`, `vehicule_id` (véhicules actifs du compte), la charge (`origine = 'trajet'`, `type = 'indemnites_kilometriques'`, `note_de_frais`, `charges_trajet_en_indemnites`), à valider avec une ligne `sans_tva` à 0 : aucun montant avant la validation, seulement « Estimation, calculée à la validation » (`charges-et-tva.md:53`). « État du trajet » : Trajet, Motif, Véhicule, « Kilomètres de [année] » (`kilometres_avant`), Barème (`bareme_annee`), Montant (`montant`), Carte grise, « Déposé le » ; sa pièce est la ligne `etat_du_trajet` de `pieces_de_charge`, jamais comptée. « État annuel des trajets » : `trajets_compte_idx` par compte et immatriculation, « Cumul de l'année » sans recalcul. « Déposé par » (N10.11) par DP. Les fenêtres du profil (N10.9) sont à `acces/profil`, qui appelle les actions de cette partie.

## Détail des sections 1 et 8

- Un seul écran pour la société, l'établissement, le dossier du cabinet et l'expert-comptable déclaré : la page « Charges » et ses vues.
- Cadre rouge d'une ouverture : écrans `N25.11-cadre-rouge-*` de `editeur/ouvertures`.
- Lots : L100 porte les véhicules, les trajets et les notes de frais ; L40, « Importer en charge », se fait avec `etablissement/factures-d-achat` ; L79, la pièce en plusieurs fichiers, vient après L36 et L38 ; `cahier/5` range `fichiers_en_controle_societe` en L79, mais les dépôts de L34 (E1, E2, E10, H1) l'écrivent : elle se crée en L34 (section 8 de `charges.md`). Le test de L100 de `cahier/5` suit l'ancien découpage de l'abonnement (L90) ; option a : refus sans la fonction « Charges ».

## Détail des points ouverts

Chacun garde son option a, appliquée dans l'essai et dans les fiches, sauf D13 à D17, qui attendent l'éditeur ou une autre partie (et D3 pour ce qui revient à `societe/cabinet-comptable`, `cabinet/dossiers` et `cabinet/membres-et-equipes`). Renvois à la section 9 de `charges.md` : D6 question 3, D9 question 4, D10 question 5, D12 question 6, D13 question 7, D17 question 8, question 9 ci-dessous ; D14 trou 1, D4 trou 4, D3 trou 9, D1 trou 10 ; geste H1 (`charges.ecrans.md`) trou 12. Réglés : D2 (section 8 de `charges.md`), D5 et D8 (fiches ; cases de D8 : écart de la maquette, E10.1 de `charges.ecrans-2.md`), D15 et D16 (noms partagés de `charges.md`). D7 est retiré : la paire charge et facture d'achat est permise par `isolation-espace-de-la-societe.md:55`.

- Question 1. « Choisir un mois » et ouvrir une fenêtre n'appellent pas le serveur (`ecrans.md:26`, `:45`), mais la liste du mois se lit par pages (`ecrans.md:33`, `charges-et-tva.md:27`) et les fenêtres d'une case (L1) et d'une pièce (L2) lisent ce que la page n'a pas. Option a : ces gestes lisent sans rien écrire ; « La TVA du mois » change de mois sans serveur.
- Question 9. Société d'un cabinet d'expertise comptable : `cabinets.md:101` ne lui garde, des charges, que les notes de frais et les indemnités kilométriques « selon son abonnement » ; `cabinets.md:100` lui refuse toute fiche de fournisseur et `cabinets.md:102` « Achats et dépenses » ; mais `charges-et-tva.md:12` ouvre la page « Charges » à « un cabinet d'expertise comptable suivant sa page dédiée », qui n'existe pas encore, et aucune règle ne dit si ses notes de frais prennent un type de la société. Le `cahier/2` refusait toute charge d'un cabinet (`charges_d_une_societe_a_etablissements`). Option a, appliquée dans les fiches et l'essai (KC1 à KC8) : la base refuse charge ordinaire, fiche de fournisseur, « Importer en charge », facture de PILIQI, dépôt d'un comptable et type de la société (`charges_d_une_societe_a_etablissements`, `types_de_charge_d_une_societe_a_etablissements`) ; la garde des fonctions ne refuse ni ne cache ses notes de frais et ses trajets tant que sa page d'abonnement ne fixe rien (`abonnements-formules.md:31`). Option b : une page « Charges » complète pour le cabinet, si sa page d'abonnement la lui donne.
- Question 2. S077 : le BOFiP lu donne 73 € TTC par objet, par an et par bénéficiaire, sans « par nature d'article » ni « limite légale (100 €, indexée) » (`charges-et-tva.md:71`, `:74`). Option a : la règle ; relire la source avant L34 et soumettre l'écart à l'éditeur.
- Trous 1 à 7. Règles : 1 `outillage.md:60`, 2 `comptabilite.md:49` (« table datée des types de charge ») et `charges-et-tva.md:32`, 3 `charges-et-tva.md:73`, 4 `facture-electronique.md:50`, 5 `comptabilite.md:26` et `comptabilite-cloture-banque-et-tresorerie.md:33` (fiche d'immobilisation, « donnée de la société », alors que `immobilisations` du `cahier/2` est au niveau « Cabinet », `dossier_id` non nul), 6 `comptabilite.md:49`, 7 `prorata-et-credit-de-tva.md:21` (`credits_de_tva` n'a pas de prorata). Tables et colonne proposées avec leur règle et leurs colonnes : `charges.tables-proposees.json` ; ce que chacune change ici : `charges.donnees-4.md`, « Tables proposées par cette partie, sans fiche ». Trou 4 : `transmissions_pdp` est une table d'établissement (`etablissement_id` non nul) et ne peut porter une facture « À attribuer » ; le lien d'une charge à sa facture d'origine (geste L5) attend cette table.
- Trou 8. Noms pris à d'autres parties et absents du registre : `charges.noms.tsv` (état « demandé ») ; noms fournis par cette partie : même fichier (état « fixé »).
- Trou 11. `paths` du découpage sans les actions (`app/Domain/Charges/Actions/*`, dont `ImporterEnChargeAction`), `app/Filament/App/**`, `app/Filament/Cabinet/**` ni `app/Filament/PageDesCharges.php`. Option a : les ajouter au découpage.
- Trou 12. Joindre la pièce d'une charge déjà enregistrée (reprise, ou refusée faute de place : `place-des-documents.md:19` ; pièce exigée pour valider : `charges-et-tva.md:29`) n'a pas d'écran : aucune image ne montre la zone « La pièce » d'une charge déjà enregistrée (geste H1 de `charges.ecrans.md`). Option a : une zone « La pièce » dans « Écrire les chiffres », à dessiner et faire accepter par l'éditeur avant le code (protocole, point 8).
- Réglés dans les fiches : `cahier/2` contre les règles (unicité fournisseur et numéro contraire à `charges-et-tva.md:41` et à « Corriger », unicité (charge, version, taux) qui refuse deux natures au même taux, colonnes manquantes : nature, mixte, immobilisation, bénéficiaire, autoliquidation, débits ; `charges_type_connu` ancienne) : les règles ; auteurs, compte de la société ou compte du cabinet avec son cabinet et son lien (`tables-de-la-base.md:50`) : les deux auteurs des règles communes ; e-mails de compte bancaire (N20.6) et fenêtres du profil (N10.9, N2b) : comptés ici, codés par `societe/fournisseurs` et `acces/profil` (gestes L8, L9).
- D1. Noms du contexte : `tables-de-la-base.md:129` nomme `piliqi.etablissement_id` et `piliqi.etablissements_lisibles` ; `piliqi.societe_id` et `piliqi.etablissements_ecriture` sont supposés. Option a : les aligner sur le fichier commun de la base ; trou 10 de `charges.md`.
- D2. Rang : `donnees/tables-ordre.txt` met `charges` au rang 18, avant `fournisseurs` (28), que `charges_fournisseur_fk` vise. Option a, réglée : `charges` juste après `fournisseurs` ; `types_de_charge_de_la_societe` reste au rang 17 (section 8 de `charges.md`).
- D3. Les gestes et lectures du cabinet demandent `verrouiller_lien_du_cabinet` (`charges.donnees-4.md`), `lien_actif_du_cabinet_pour_les_charges` et des politiques `TO piliqi_migrations` sur `liens_cabinet`, `etablissements_cabinet`, `autorisations_cabinet`, `dossiers_cabinet`, `equipes_dossier`, `comptes_expert_comptable` et `etablissements` (uuid), tables d'autres parties ; la clé de la case « Charges : voir, ajouter, saisir et valider » (`cabinet-hors-des-etablissements.md:16`) est supposée `charges`. Les fonctions de lecture du lien ne rendent ni le trajet ni la carte grise, que le cabinet doit voir pour valider un trajet. Option a : `societe/cabinet-comptable` crée les deux fonctions, nomme la clé et pose les politiques de ses tables (`liens_cabinet`, `etablissements_cabinet`, `autorisations_cabinet`, `comptes_expert_comptable`) ; `cabinet/dossiers` celle de `dossiers_cabinet`, `cabinet/membres-et-equipes` celle de `equipes_dossier` (propriétaires au découpage, `donnees/tables-par-partie.tsv`) ; celle d'`etablissements` (uuid) `societe/etablissements` ; cette partie ajoute `trajet_d_une_charge_du_lien(lien, compte, charge)` (trajet, véhicule, kilomètres de l'année, carte grise), faite et essayée avec ses trois politiques `*_lecture_par_le_lien_fn` (`charges.donnees-2.md`, `charges.donnees-4.md`, essais K19 à K19d) ; et chaque fin de lien, retrait d'une case ou d'un établissement (`societe/cabinet-comptable`) et changement de rôle dans l'équipe (`cabinet/membres-et-equipes`) verrouille la ligne du lien en écriture ; cette partie s'y aligne.
- D4. `factures_recues` n'a pas de partie et aucune lecture permise ne nomme « Importer en charge ». Option a : `societe/facture-electronique` la porte (`charges.md`, trou 4) et son action remet à `ImporterEnChargeAction` le fichier et les montants ; une ligne de lecture s'écrit dans `isolation-espace-de-la-societe.md`.
- D5. `cahier/2` de `fichiers_en_controle_societe` : clé vers `users` qui refuse le cabinet, `taille integer`, `chemin_zone` nul, deux rôles du fournisseur, `libelle` de 30, colonne `jeton`. Option a : fiche du fichier 2 (deux auteurs, le cabinet seulement pour une pièce de charge, jamais pour un document de fournisseur : `fichiers_en_controle_societe_fournisseur_sans_comptable`, `catalogue.md:102` ; `bigint`, chemin gardé, `libelle` de 120, jeton dans `actions_traitees_de_la_societe`) ; `societe/fournisseurs` écrit ses envois par `EnvoyerDesFichiersEnControleAction`, action de cette partie.
- D6. Le vendeur ne lit que ses notes (`charges-et-tva.md:22`) : la base ne connaît pas les rôles, la sécurité des lignes laisse lire les charges de son établissement. Option a : politique de l'application et requête par `deposee_par_id`, avec leurs tests ; de même pour les véhicules et les trajets du compte (`user_id`) ; sinon un réglage `piliqi.charges_du_compte` lu par les politiques, à décider.
- D8. Colonnes du `cahier/2` et de la maquette laissées : `fournisseur_identifiant` et son unicité avec le n° (contraire à `charges-et-tva.md:41`), `fournisseur_hors_france` et `vehicule_utilitaire` (remplacés par `autoliquidation`, `charges-et-tva.md:35`, et la nature de ligne `vehicule_utilitaire`, `:63`), `corrections` et `corrigee_le` (correction en place), `version` des lignes, `nature_correction` (`extourne` reste une nature, `remplacement` devient une charge de nature `charge` avec `charge_d_origine_id`), `validee_par_compte` (`validee_par_id`). Option a : les règles ; les cases « Fournisseur établi hors de France » et « Véhicule utilitaire » des dessins deviennent le choix de l'autoliquidation et la nature de la ligne.
- D9. « Corriger » un avoir validé : `charges-et-tva.md:47` le dépose et le valide « comme une charge » sans dire sa correction. Option a : une nature `extourne_avoir`, comptée en plus, le vise, et un avoir nouveau se rattache à la même charge (essais E10, R27b, K15 : l'avoir et son extourne s'annulent) ; une extourne ne se corrige jamais (R27).
- D10. La recherche d'un doublon (`charges-et-tva.md:41`) ignore-t-elle une charge déjà extournée ? Option a : oui ; la charge nouvelle de « Corriger » garde son n° sans refus, la charge extournée et son extourne étant écartées par `charges_origine_idx`.
- D12. Ligne autoliquidée : la fenêtre F10.13 montre TTC = HT + TVA, la fenêtre X9.8 un « TTC de la pièce » égal au HT. Option a : `ttc` et `total_ttc` = HT + TVA due (coût avec la TVA autoliquidée, déduite selon la nature, `charges-et-tva.md:78`, essai E11) ; « TTC de la pièce » et montant payé au fournisseur = `ht`, calculés à l'affichage ; la recherche d'un doublon sans numéro compare les TTC calculés de la même façon.
- D13. `isolation-cabinets.md` ne nomme aucune écriture du cabinet lié ni de l'expert-comptable déclaré dans les charges du client, alors que `tables-de-la-base.md:127` ne laisse écrire chez le client que les actions qu'il nomme, et que `charges-et-tva.md:19` à `:21` et `isolation-espace-de-la-societe.md:64`, `:65` leur donnent ajouter, saisir, valider, renvoyer et corriger. Option a : soumettre à l'éditeur une ligne de `isolation-cabinets.md` qui nomme ces gestes (verrou du lien, puis contexte du client par `set_config(…, true)`), comme les fiches l'appliquent.
- D14. Le barème kilométrique est un référentiel du site (`isolation-et-lectures.md:55`, `outillage.md:60` : par date de publication et année de revenus, type de véhicule, puissance, tranches, coefficients, sommes fixes, majoration de 20 % des véhicules électriques, source), sans table au découpage. Option a : `baremes_kilometriques`, table du site sans société, écrite par une migration ou une commande de l'éditeur, proposée à cette partie, premier écrivain (L100), comme le découpage range les référentiels du site ; la validation d'un trajet la lit et la copie dans `trajets.bareme`.
- D15. Types « habituels » : colonne `societes.types_de_charge_habituels` (migration existante, `jsonb`, loyer et électricité par défaut, `charges-et-tva.md:26`), table de `societe/identite`. Option a : son action `ReglerLesTypesHabituelsAction` (nom demandé, `charges.noms.tsv`) est appelée par O10, pour le propriétaire, l'administrateur coché et le comptable qui valide (après le verrou du lien) ; sa contrainte vérifie chaque code dans la liste de PILIQI, sans `indemnites_kilometriques`.
- D16. Fonctions de la place : `societe/abonnement` crée les fonctions `SECURITY DEFINER` de `vitesse-et-tables-de-totaux.md:97`, l'une qui ajoute un envoi et rend oui ou non, l'autre qui retire un fichier effacé ; cette partie appelle la première dans l'action de dépôt (E1, E2, E10, H1, remplacement de la pièce ; jamais pour une carte grise) et la seconde dans `supprimer_charge_non_validee`, au refus d'un envoi et dans `effacer_envois_de_charges_echus` ; leurs noms, pris à `societe/abonnement` : `compte_dans_la_place` (au registre) et `retirer_de_la_place` (demandé, `charges.noms.tsv`) ; la fonction `compte_dans_la_place` porte le même nom que la colonne `compte_dans_la_place` de `pieces_de_charge` et de `fichiers_en_controle_societe`, sans conflit dans PostgreSQL (une fonction s'appelle avec ses parenthèses). La troisième fonction, qui réévalue les seuils, appelée par la tâche de fin de « Stockage » et par la vérification de chaque nuit, ne sert pas à cette partie, qui ne la nomme pas.
- D17. Note de frais et trajet hors d'un établissement : aucune règle ne dit où se range la note de frais ou le trajet d'un compte qui a « Charges : ajouter » sur « Toute la société » (`charges-et-tva.md:22`, `:50`). La contrainte `charges_note_de_frais_d_un_compte`, déjà dans la fiche avant la relecture, la met toujours dans un établissement, et la sécurité des trajets suit. Option a : garder ; « Ajouter » demande l'établissement pour une note de frais ou un trajet. Option b : admettre « Toute la société » (contrainte et politiques des trajets avec la branche sans établissement). À soumettre.
