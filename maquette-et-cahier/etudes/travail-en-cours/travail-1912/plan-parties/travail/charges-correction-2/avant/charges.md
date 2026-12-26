---
paths:
  - "app/Domain/Charges/**/Charge*"
  - "app/Domain/Charges/**/LigneDeCharge*"
  - "app/Domain/Charges/**/PieceDeCharge*"
  - "app/Domain/Charges/**/TypeDeCharge*"
  - "app/Domain/Charges/**/NoteDeFrais*"
  - "app/Domain/Charges/**/IndemniteKilometrique*"
  - "app/Domain/Charges/**/Vehicule*"
  - "app/Domain/Charges/**/Trajet*"
  - "app/Domain/Charges/**/KilometresHorsPiliqi*"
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
---
# Charges · societe

Les frais de la société, déposés, saisis, validés et corrigés avec leur TVA déductible, notes de frais et indemnités kilométriques comprises ; un seul écran pour la société, l'établissement, le dossier du cabinet et l'expert-comptable déclaré.

À lire aussi : `commun/isolation.md`, `commun/isolation-espace-de-la-societe.md`, `commun/isolation-cabinets.md`, `commun/developpement-et-securite.md`, `commun/tables-de-la-base.md`, `commun/ecrans-et-gestes.md`, `commun/emails-audit-et-fichiers.md`, `commun/conservation.md`, `commun/vitesse-et-tables-de-totaux.md`, `commun/outillage.md`, `commun/demandes-repetees.md`, `commun/ecritures-comptables.md`, `commun/versions-des-regles-fiscales.md`, `commun/calcul-des-ventes.md`, `commun/ouvertures-de-l-editeur.md`, `commun/lecture-seule-et-fermeture.md`, `commun/organisation.md`.

## 1. Boutons qui ouvrent la partie

- « Charges », menu de l'espace de la société (`Societe/Pages/Charges`) : propriétaire ; administrateur de tous les établissements ou d'une sélection coché « Charges : ajouter », sur sa portée.
- « Charges de l'établissement », panneau de l'établissement (`App`) : responsable coché, propriétaire et administrateur dans le panneau.
- « Mes notes de frais », panneau de l'établissement : vendeur coché « Charges : déposer mes notes de frais » et tout compte qui a des notes de frais.
- « Mes véhicules », dans « Votre profil » (`acces/profil`) : comptes qui saisissent des indemnités kilométriques.
- « Charges », onglet du dossier (`Cabinet`) : équipe du dossier sous la case « Charges », selon le rôle.
- « Charges », onglet du miroir « Le dossier vu par le cabinet » : propriétaire et administrateur de tous les établissements du client, en lecture.
- « Charges », menu de l'expert-comptable déclaré : sous la case « Charges ».
- « Charges » dans le cadre rouge d'une ouverture (`editeur/ouvertures`, écrans N25.11-cadre-rouge-*) : opérateur de l'éditeur, lecture seule, 24 h au plus.

## 2. Règles

<!-- RÈGLES -->

## 3. Écrans

41 écrans, 150 pages, 1 133 boutons (1 020 dans la page, 113 dans une fenêtre, 108 libellés), chacun rangé dans un des 40 gestes : annexe `charges.ecrans.md` (vues avec et sans la fonction « Charges », place des documents, catalogue des gestes avec droit, enregistrement, jeton et journal d'audit, écrans un par un).

## 4. Données

Voir les annexes `charges.donnees.md`, `charges.donnees-2.md`, `charges.donnees-3.md` et `charges.donnees-4.md`. Tables de la partie : `charges`, `fichiers_en_controle_societe`, `kilometres_hors_piliqi`, `lignes_de_charge`, `pieces_de_charge`, `trajets`, `types_de_charge_de_la_societe`, `vehicules_personnels`.

## 5. Droits

P propriétaire, A administrateur coché (« Toute la société » et établissements de sa portée où la case est cochée), R responsable coché, V vendeur coché, C collaborateur, chef de mission ou signataire, As assistant, Cs consultation, X expert-comptable déclaré, Op opérateur.

| Geste | P | A | R | V | C | As | Cs | X | Op |
|---|---|---|---|---|---|---|---|---|---|
| Voir | tout | portée | établissement | ses notes | ouverts par le client | idem | idem | déclaration | lecture |
| Déposer, saisir avant validation | oui | portée | établissement | ses notes, sans TVA | oui | « à valider » | non | oui | non |
| Valider, née validée | sans comptable qui valide | non | non | non | avec signataire valable | non | non | oui | non |
| Renvoyer | non | non | non | non | avec signataire valable | non | non | oui | non |
| Corriger une charge validée | sans comptable qui valide | non | non | non | avec signataire valable | non | non | oui | non |
| Supprimer avant validation | ses dépôts, tout s'il valide | ses dépôts | ses dépôts | ses notes | oui | ses dépôts | non | oui | non |
| Types, « habituels » | oui | oui | non | non | avec signataire valable | non | non | oui | non |
| Véhicules, trajets | hors entreprise individuelle | oui | oui | oui | société du cabinet | idem | idem | non | non |
| État des charges | oui | oui | oui | non | oui | oui | oui | oui | non |

TVA à payer : P, administrateur de tous les établissements, comptable qui voit la TVA ; pièce d'une facture de PILIQI : qui voit tous les établissements. Sans le droit, pas de bouton et l'action refuse ; rôle sans accès : « Cette page n'est pas ouverte à votre compte. » ; observateur : jamais ; propriétaire du cabinet : selon son rôle dans le dossier.

## 6. Code existant repris

D'après `cahier/8` : `app/Domain/Charges/` (six actions `…UneChargeAction`, services et supports adaptés en L01 ou gardés, `GererLesTypesDeChargeAction` et énumérations gardées, `ConfirmationRequiseException` et `CleDeComparaison` en L50, modèle `Charge` adapté en L34, les autres gardés ; crédit de TVA à `societe/credit-de-tva-et-prorata`) ; Filament `Societe/Pages/Charges`, `App/Pages/ChargesDuMagasin`, `PageDesCharges` adaptés en L34, `App/Pages/ChargesDeLaSociete` (L50) et `Cabinet/…/ChargesDuClient` (L48) remplacés ; migrations `2026_10_15_100001` à `100004` ; vues et `charges.css` adaptés ; tests `Feature/Charges/*` et `Browser/Parcours/ChargesTest` adaptés ; semis `ChargesDesSocietes` retiré en L01.

## 7. Tests

- Permis et refusés, par ligne des droits et par état : validée jamais modifiée ni effacée (la base refuse) ; renvoi sans mot refusé ; propriétaire qui valide seulement sans comptable qui valide (cabinet inactif, sans signataire valable, case retirée) ; société suspendue, résiliée, révoquée ou close et établissement fermé dans son panneau en lecture.
- Limites : TVA à 1 centime acceptée, à 2 « TVA à vérifier » ; 10 fichiers et 10 Mo acceptés, 11 et 10 Mo + 1 octet refusés ; place égale à la place comprise acceptée, un octet de plus refusé sans « Stockage », jamais avec ni pour ce qui ne compte pas ; 0 km refusé, 1 accepté ; trajet de l'exemple 170,04 €, électrique + 20 % ; seuil des cadeaux à sa date (S077) ; « Corriger » sur un mois déclaré.
- Doublons : même fournisseur et numéro refusé parmi les charges vues, confirmé sans numéro, enregistré et signalé hors de vue, sans rien révéler.
- Isolation : charge, pièce, type, véhicule ou trajet d'une autre société lu comme absent ; responsable sans « Toute la société », autre établissement ni leur nombre ; administrateur d'une sélection ; vendeur à ses notes ; cabinet au seul client du lien actif, hors équipe du dossier refusé ; expert-comptable à sa déclaration ; `exists` des fournisseurs dans la société ; `app:verifier-isolation` sur les huit tables.
- Fonction : chaque route, action et tâche avec « Charges » prise et non prise (et prise avec « TVA en temps réel » ou « Comptabilité »), message et bouton selon la vue, rien écrit ; lecture après un retrait ; société d'un cabinet : notes de frais et trajets permis sans « Charges », sans prix.
- Concurrence (groupe `concurrence`) : deux validations, validation et suppression, deux corrections, deux trajets du même véhicule (cumul sous verrou), deux dépôts qui dépassent la place, même jeton rejoué (une seule écriture) ; verrou du lien contre fin du lien, retrait d'une case, d'un établissement ou d'un rôle, dans les deux ordres (`charges.donnees-4.md`).
- Calculs, propositions, avoirs, indemnités, état des charges, import : annexe `charges.ecrans.md`, « Tests du serveur » ; chaque geste de chaque écran : « Tests en navigateur ».

## 8. Lot

L34 (charges, types, pièces, état) après L28, L17 et les tables de `commun/isolation`, `commun/demandes-repetees`, `commun/emails-audit-et-fichiers`, `societe/fonctions-et-options`, `societe/abonnement`, `societe/fournisseurs` ; L34 avant L35 (`societe/tva`) ; puis L100 (véhicules, trajets, notes de frais), L40 (« Importer en charge », avec `etablissement/factures-d-achat`), L79 (pièce en plusieurs fichiers, après L36 et L38).

## 9. Points ouverts

1. « Choisir un mois » et ouvrir une fenêtre n'appellent pas le serveur (`ecrans.md:26`, `:45`), mais la liste du mois se lit par pages (`ecrans.md:33`, `charges-et-tva.md:27`) et les fenêtres d'une case (L1) et d'une pièce (L2) lisent ce que la page n'a pas. Option a : ces gestes lisent sans rien écrire ; « La TVA du mois » change de mois sans serveur.
2. Types : `charges-et-tva.md:31` les ouvre au comptable qui valide ; maquette, `cahier/2` (S154) et un test de L34 disent jamais. Option a : la règle.
3. Indemnités kilométriques et types « habituels » : points D14 et D15 des données.
4. `cahier/2` contre les règles : unicité fournisseur et numéro (`charges-et-tva.md:41`, « Corriger »), unicité (charge, version, taux) (deux natures au même taux), colonnes manquantes (nature, mixte, immobilisation, bénéficiaire, autoliquidation, débits), `charges_type_connu` ancienne. Option a : les règles.
5. Auteurs : compte de la société, ou compte du cabinet avec son cabinet et son lien (`tables-de-la-base.md:50`), dans les fiches.
6. Le test de L100 dans `cahier/5` suit l'ancien découpage de l'abonnement (L90). Option a : refus sans la fonction « Charges ».
7. S077 : le BOFiP lu donne 73 € TTC par objet, par an et par bénéficiaire, sans « par nature d'article » ni « limite légale (100 €, indexée) » (`charges-et-tva.md:71`, `:74`). Option a : relire la source avant L34 et soumettre l'écart à l'éditeur.
8. Fonctions de la place : point D16 des données.
9. E-mails de compte bancaire (N20.6) et fenêtres du profil (N10.9, N2b) : comptés ici, codés par `societe/fournisseurs` et `acces/profil`.
10. `paths` sans les actions (`app/Domain/Charges/Actions/*`, dont `ImporterEnChargeAction`), `app/Filament/App/**`, `app/Filament/Cabinet/**` ni `app/Filament/PageDesCharges.php`. Option a : les ajouter au découpage.
11. Joindre la pièce d'une charge déjà enregistrée (reprise, refusée faute de place) n'a pas d'écran. Option a : zone « La pièce » dans « Écrire les chiffres », à dessiner et faire accepter avant le code.
12. Aucune partie ne porte « À attribuer », d'où s'importe une charge de « Toute la société ». Option a : `societe/facture-electronique`.
13. `fichiers_en_controle_societe` vient avec L79, mais les dépôts de L34 l'écrivent. Option a : la créer en L34.
14. Points D1 à D6, D8 à D10 et D12 à D17 des données (`charges.donnees-3.md`), dont ceux à soumettre (D6, D9, D10, D12, D13, D17).
