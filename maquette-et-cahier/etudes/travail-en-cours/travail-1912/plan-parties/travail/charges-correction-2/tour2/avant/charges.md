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
  - "database/migrations/*_create_charges_table.php"
  - "database/migrations/*_create_fichiers_en_controle_societe_table.php"
  - "database/migrations/*_create_lignes_de_charge_table.php"
  - "database/migrations/*_create_pieces_de_charge_table.php"
  - "database/migrations/*_create_types_de_charge_de_la_societe_table.php"
  - "database/migrations/*_create_vehicules_personnels_table.php"
  - "database/migrations/*_create_kilometres_hors_piliqi_table.php"
  - "database/migrations/*_create_trajets_table.php"
  - "app/Domain/Charges/**/Trajet*"
  - "app/Domain/Charges/**/KilometresHorsPiliqi*"
  - "app/Domain/Charges/**/VehiculePersonnel*"
---
# Charges · societe

Les frais de la société et leur TVA déductible, notes de frais et indemnités kilométriques comprises.

À lire aussi : `commun/isolation.md`, `commun/isolation-espace-de-la-societe.md`, `commun/isolation-cabinets.md`, `commun/developpement-et-securite.md`, `commun/tables-de-la-base.md`, `commun/ecrans-et-gestes.md`, `commun/emails-audit-et-fichiers.md`, `commun/conservation.md`, `commun/vitesse-et-tables-de-totaux.md`, `commun/outillage.md`, `commun/demandes-repetees.md`, `commun/ecritures-comptables.md`, `commun/versions-des-regles-fiscales.md`, `commun/calcul-des-ventes.md`, `commun/ouvertures-de-l-editeur.md`, `commun/lecture-seule-et-fermeture.md`, `commun/organisation.md`, `commun/ce-que-voit-un-cabinet.md`, `commun/fichiers-recus-et-place.md`, `commun/fonctions-de-la-societe.md`.

## 1. Boutons qui ouvrent la partie

- « Charges » de l'espace de la société (`Societe/Pages/Charges`) : propriétaire ; administrateur (tous les établissements ou une sélection) coché « Charges : ajouter », sur sa portée.
- Panneau (`App`) : « Charges de l'établissement » (responsable coché, propriétaire, administrateur) ; « Mes notes de frais » (vendeur coché, tout compte qui en a).
- « Mes véhicules » de « Votre profil » (`acces/profil`) : qui saisit des indemnités kilométriques.
- Cabinet (`Cabinet`), sous la case « Charges » : onglet du dossier (équipe, selon le rôle) ; menu de l'expert-comptable déclaré.
- Miroir « Le dossier vu par le cabinet » (propriétaire, administrateur de tous les établissements) et cadre rouge d'une ouverture (`editeur/ouvertures`, opérateur, 24 h au plus) : lecture seule.

## 2. Règles

<!-- RÈGLES -->

## 3. Écrans

41 écrans, 150 pages, 1 133 boutons en 40 gestes. `charges.ecrans.md` : vues, place des documents, droits, gestes, écarts de la maquette. `charges.ecrans-2.md` : écrans un par un, code existant, tests.

## 4. Données

### Tables de la partie

`charges.donnees.md` : règles communes, `types_de_charge_de_la_societe`, `charges`. `charges.donnees-2.md` : `pieces_de_charge`, `fichiers_en_controle_societe`, `lignes_de_charge`, fonctions, circuit. `charges.donnees-4.md` : `vehicules_personnels`, `kilometres_hors_piliqi`, `trajets`, verrou du lien, concurrence. Propositions : `charges.tables-proposees.json`.

### Tables d'autres parties

`charges.donnees-4.md` (lecture permise de chacune).

### Noms partagés

- `ImporterEnChargeAction` · action · fourni
- `EnvoyerDesFichiersEnControleAction` · action · fourni
- `charges_a_valider_des_liens_du_cabinet` · fonction de la base · fourni
- `verrouiller_lien_du_cabinet` · fonction de la base · pris à societe/cabinet-comptable
- `lien_actif_du_cabinet_pour_les_charges` · fonction de la base · pris à societe/cabinet-comptable
- `compte_dans_la_place` · fonction de la base · pris à societe/abonnement
- `retirer_de_la_place` · fonction de la base · pris à societe/abonnement
- `FonctionPrise` · garde · pris à societe/fonctions-et-options
- `ReglerLesTypesHabituelsAction` · action · pris à societe/identite
- `TvaDeLaPeriode` · lecture · pris à societe/tva
- `GenererLesEcritures` · action · pris à societe/ecritures
- `CreerUneImmobilisationAction` · action · pris à societe/immobilisations
- `JetonDeDemande` · action · pris à commun/demandes-repetees
- `EcrireAuJournalAudit` · action · pris à commun/emails-audit-et-fichiers
- `AvertirParLaCloche` · action · pris à commun/cloche

### Champs des écrans

`charges.donnees-3.md` : champs et leur index ; détail des sections 1, 8 et 9.

## 5. Droits

`charges.ecrans.md`, « Droits ».

## 6. Code existant repris

`charges.ecrans-2.md`, « Code existant repris ».

## 7. Tests

`charges.ecrans-2.md`, « Tests » ; tests de chaque table dans sa fiche.

## 8. Lot

L34 (charges, types, pièces, `fichiers_en_controle_societe`, état) après L28, L17 et les tables de `commun/isolation`, `commun/demandes-repetees`, `commun/emails-audit-et-fichiers`, `societe/fonctions-et-options`, `societe/abonnement`, `societe/fournisseurs`, avant L35 ; puis L100 (véhicules, trajets), L40 (« Importer en charge »), L79 (pièce en plusieurs fichiers). `charges` après `fournisseurs`. Test de L100 (`cahier/5`) : refus sans « Charges ».

## 9. Points ouverts

Détail : `charges.donnees-3.md`.

- Question : 1. mois et fenêtres sans serveur (`ecrans.md:26`, `:33`, `:45`) ; option a : lecture seule.
- Question : 2. cadeaux, 73 € par objet au BOFiP contre `charges-et-tva.md:71`, `:74` ; option a : la règle, source relue avant L34.
- Question : 3. vendeur borné à ses notes hors de la base (`charges-et-tva.md:22`) ; option a : politique.
- Question : 4. « Corriger » un avoir validé, sans règle (`charges-et-tva.md:47`) ; option a : nature `extourne_avoir`.
- Question : 5. doublon et charge extournée (`charges-et-tva.md:41`) ; option a : charge extournée écartée.
- Question : 6. TTC d'une ligne autoliquidée ; option a : HT + TVA due.
- Question : 7. gestes du cabinet absents de `isolation-cabinets.md` ; option a : verrou du lien.
- Question : 8. note de frais de « Toute la société » (`charges-et-tva.md:22`, `:50`) ; option a : dans un établissement.
- Trou : 1. barème kilométrique sans table (`outillage.md:60`) ; proposition : `baremes_kilometriques`.
- Trou : 2. types de PILIQI datés et leur compte sans table (`comptabilite.md:49`) ; proposition : `types_de_charge_piliqi`.
- Trou : 3. TVA collectée des cadeaux déjà déduits sans table (`charges-et-tva.md:73`) ; proposition : `tva_collectee_des_cadeaux`.
- Trou : 4. facture reçue « À attribuer » sans table (`facture-electronique.md:50`) ; proposition : `factures_recues`.
- Trou : 5. écritures générées de la société sans table (`comptabilite.md:26`) ; proposition : `ecritures_de_la_societe`.
- Trou : 6. « dirigeant non salarié » sans colonne (`comptabilite.md:49`) ; proposition : `users.dirigeant_non_salarie`.
- Trou : 7. prorata de l'année sans table (`prorata-et-credit-de-tva.md:21`) ; proposition : `prorata_deduction`.
- Trou : 8. noms demandés absents du registre ; proposition : `charges.noms.tsv`.
- Trou : 9. politiques du lien et clé de la case sans nom ; proposition : `societe/cabinet-comptable`.
- Trou : 10. `piliqi.societe_id`, `piliqi.etablissements_ecriture` sans règle (`tables-de-la-base.md:129`) ; proposition : les y nommer.
- Trou : 11. `paths` sans actions ni `Filament/App`, `Filament/Cabinet` ; proposition : les ajouter.
