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
  - "app/Domain/Charges/**/*Charge*"
  - "app/Domain/Charges/**/*{Comparaison,DeLEtat,ValideePar,ConfirmationRequise}*"
  - "tests/Feature/Charges/**"
---

# Charges

Se lit avec `societe/charges.ecrans`, `societe/charges.regles-2`.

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
| Ajouter un type | C10.2, E10.1, E4.12, E9.7, F10.13, F10.5, F10.8, F10.9, F4.12, N10.1, N10.11, N17.12, N20.2, N9.7, R14.2, X9.1, X9.10, X9.2, X9.3, X9.4, X9.5, X9.6, X9.7, X9.8 | La fenêtre crée un type de la société sous un type de PILIQI, par « Ajouter le type ». | `types_de_charge_de_la_societe` | CHT31 |
| Supprimer un type | C10.2, E10.1, E4.12, E9.7, F10.13, F10.5, F10.8, F10.9, F4.12, N10.1, N10.11, N20.2, N9.7, R14.2, X9.1, X9.10, X9.2, X9.3, X9.4, X9.5, X9.6, X9.7, X9.8 | La fenêtre supprime un type qu’aucune charge ne porte, ou archive un type qui sert. | `types_de_charge_de_la_societe` | CHT31 |
| Supprimer | C10.2, E10.1, E10.2, E20.6, E4.12, E9.7, F10.13, F10.5, F10.8, F10.9, F4.12, N10.1, N17.12, N20.2, N20.6, N9.7, R14.2 | La confirmation efface une charge non validée, avec ses lignes, son trajet et ses fichiers. | `charges`, `lignes_de_charge`, `pieces_de_charge`, `trajets`, `fichiers_en_controle_societe`, `place_documents` | CHT46, PLD16 |
| Enregistrer (à valider par le comptable) | C10.2, E10.1, E10.2, F10.13, F10.8, F10.9 | Crée la charge, « à valider » ou « pièce sans chiffres », avec ses lignes et sa pièce. | `charges`, `lignes_de_charge`, `pieces_de_charge`, `fichiers_en_controle_societe`, `place_documents` | CHT29, CHT37, CHT44, PLD16 |
| Déposer la pièce | C27 | Joint sa pièce à une charge qui n’en a pas, une fois les contrôles du fichier passés. | `pieces_de_charge`, `fichiers_en_controle_societe`, `place_documents` | CHT29, CHT30, PLD16 |
| Valider | C27, N17.12, R14.2 | Valide la charge et écrit ce qu’elle entraîne : écriture, fiche d’immobilisation, TVA d’un cadeau, calcul d’un trajet. | `charges`, `trajets`, `tva_collectee_des_cadeaux`, `immobilisations`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `lignes_de_charge`, `pieces_de_charge` | CHT17, CHT19, CHT38, CHT46, CHT53, CHT73, CPT49, CHT52 |
| Corriger | E20.6, N10.1, N17.12, R14.2 | Crée l’extourne et la charge nouvelle d’une charge validée, avec le motif, sans la modifier. | `charges`, `lignes_de_charge`, `pieces_de_charge`, `fichiers_en_controle_societe`, `trajets`, `tva_collectee_des_cadeaux`, `immobilisations`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer` | CHT30, CHT46, CHT54, CHT73, CPT49 |
| Ajouter une charge La pièce (PDF, JPEG ou PNG) Glissez-déposez vos fichiers ou Parcourir… | E4.12, F4.12 | Le fichier déposé est gardé hors de toute pièce le temps de ses contrôles. | `fichiers_en_controle_societe`, `place_documents` | CHT29, PLD16 |
| Ajouter une charge La pièce (PDF, JPEG, PNG ou photo d’iPhone) Glissez-déposez vos fichie… | E4.12, F4.12 | Le fichier ou la photo déposés, dix au plus, sont gardés hors de toute pièce le temps de leurs contrôles. | `fichiers_en_controle_societe`, `place_documents` | CHT29, CHT30, PLD16 |
| Ajouter un avoir | E10.1, N10.1 | La fenêtre crée l’avoir du fournisseur, rattaché à la charge validée, à valider comme une charge. | `charges`, `lignes_de_charge`, `pieces_de_charge`, `fichiers_en_controle_societe` | CHT47 |
| Reprendre | N10.1 | Crée au mois choisi une charge « à valider » avec le type, le fournisseur, l’établissement et les lignes, sans pièce. | `charges`, `lignes_de_charge` | CHT40 |
| Remplacer la pièce | E10.1, N10.4, N10.8 | Remplace la pièce d’une charge ou d’une note de frais pas encore validée, l’ancienne restant gardée et marquée. | `charges`, `pieces_de_charge`, `fichiers_en_controle_societe`, `place_documents` | CHT30, CHT45, PLD16 |
| Déposer la note | N10.4 | Crée la note de frais du compte, « à valider », avec sa pièce. | `charges`, `pieces_de_charge`, `fichiers_en_controle_societe`, `place_documents` | CHT22, CHT44, PLD16 |
| Déposer le trajet | N10.4, N10.8 | Crée le trajet et sa charge « à valider », avec l’état du trajet pour pièce, et les kilomètres déjà indemnisés de l’année. | `trajets`, `charges`, `pieces_de_charge` | CHT50, CHT52, CHT53 |
| Enregistrer (charge) | N10.9, N17.12, N2b | Enregistre la charge non validée modifiée, et son changement d’établissement. | `charges`, `lignes_de_charge`, `pieces_de_charge`, `trajets`, `fichiers_en_controle_societe` | CHT14, CHT16 |
| Enregistrer (profil) | N10.9, N17.12, N2b | Change le nom ou l’adresse de contact du compte. | `users` | CNX53 |
| Confirmer | N10.9 | Enregistre l’adresse de contact du compte. | `users` | CNX53 |
| Remplacer | N10.9 | Remplace la carte grise d’un véhicule qui ne porte aucun trajet validé. | `vehicules_personnels`, `fichiers_en_controle_societe` | CHT51 |
| Renvoyer au client | N17.12, R14.2 | Renvoie la charge au client, « renvoyée », avec un mot obligatoire. | `charges` | CHT45 |
| Supprimer la charge | N20.6 | Efface une charge non validée, avec ses lignes, son trajet et ses fichiers. | `charges`, `lignes_de_charge`, `pieces_de_charge`, `trajets`, `fichiers_en_controle_societe`, `place_documents` | CHT46, PLD16 |
| Enregistrer les chiffres | N20.6 | Écrit les lignes d’une charge sans chiffres, qui passe « à valider ». | `charges`, `lignes_de_charge` | CHT37, CHT44 |
| Retirer | N2b | Retire un appareil de confiance du compte. | `appareils_de_confiance` | CNX47 |
| Déconnecter | N2b | Ferme la session ouverte sur un autre appareil. | `sessions` | CNX58 |
| Déconnecter tous les autres appareils | N2b | La fenêtre, avec le mot de passe, ferme toutes les autres sessions du compte. | `sessions` | CNX58 |
| Ajouter le véhicule | N2b | Crée le véhicule personnel du compte, avec sa carte grise. | `vehicules_personnels`, `fichiers_en_controle_societe` | CHT51 |
| Ajouter la charge | R14.2 | Crée la charge avec ses chiffres et sa pièce, née validée quand qui l’ajoute peut valider. | `charges`, `lignes_de_charge`, `pieces_de_charge`, `fichiers_en_controle_societe`, `tva_collectee_des_cadeaux`, `immobilisations`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `place_documents` | CHT19, CHT20, CPT49, PLD16 |
| Enregistrer (à valider par le cabinet) | R14.2 | Crée la charge « à valider », saisie par un membre de l’équipe qui ne valide pas. | `charges`, `lignes_de_charge`, `pieces_de_charge`, `fichiers_en_controle_societe`, `place_documents` | CHT20, PLD16 |
| Valider les 3 charges | E14.1 | Valide d’un geste les charges qui attendent, avec ce que chaque validation entraîne. | `charges`, `trajets`, `tva_collectee_des_cadeaux`, `immobilisations`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `lignes_de_charge`, `pieces_de_charge` | CHT17, CHT19, CHT38, CHT46, CHT53, CHT73, CPT49, CHT52 |
| Renvoyer | E14.1 | Renvoie la charge au client, « renvoyée », avec un mot obligatoire. | `charges` | CHT45 |
| Ajouter le type | E9.7 | Dans la fenêtre, crée le type de la société sous un type de PILIQI. | `types_de_charge_de_la_societe` | CHT31 |
| Archiver | E9.7 | Dans la fenêtre, archive un type qui sert. | `types_de_charge_de_la_societe` | CHT31 |
| Choisir un autre fichier | N10.9 | Envoie au contrôle un autre fichier pour la carte grise refusée. | `fichiers_en_controle_societe` | CHT51 |
| Cocher un type habituel | N10.1 | Coche ou décoche un type de PILIQI « habituel » pour la société : sa ligne reste au tableau même sans charge. | `societes` | CHT26, CHT31 |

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

- `baremes_kilometriques` : une ligne ajoutée par une migration ou par une commande de l’éditeur, à chaque barème publié. (OUT55, OUT60)
- `types_de_charge_piliqi` : la liste datée des types, écrite par une migration ou par une commande de l’éditeur. (OUT55, CHT32)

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

### Charges et TVA

- [CHT12] Charges et TVA : dans toute société qui a la fonction « Charges » (voir « Abonnements, forfait et fonctions »), un cabinet d'expertise comptable l'ayant d'office (décision de l'éditeur), une page « Charges » dans l'espace de la société, la même dans le dossier de chaque client, dans l'espace comptable, pour le cabinet lié comme pour l'expert-comptable déclaré, et « Charges de l'établissement » pour un responsable ; aucun compte d'un cabinet ni l'expert-comptable déclaré n'entre dans un établissement d'un client (décision de Claude, option recommandée). Dans l'espace de la société comme dans le dossier du comptable, la page « Charges » est le même écran, celui de la maquette unique (tuiles, filtres, « Ce qui est déjà saisi », charges du mois), seuls ses gestes suivant les droits de chacun ; un clic sur une case de « Ce qui est déjà saisi » ouvre la fenêtre des charges de ce type et de ce mois.
  - [CHT13] Données et droits
    - [CHT14] Les charges sont des données de la société (`BelongsToSociete`), de « Toute la société » ou d'un établissement (clé composée) ; l'établissement d'une charge non validée se change, pour qui peut écrire dans l'ancien et dans le nouveau, sauf celui d'un avoir et d'une charge née d'une facture électronique reçue (décision de Claude).
    - [CHT15] Une charge peut désigner un établissement fermé ou cédé pour ce qui se rapporte encore à lui (pièce d'avant sa fermeture ou sa cession, ou dépense qui en découle encore, comme le loyer jusqu'à la fin du bail) : elle se dépose et se valide dans l'espace de la société, jamais dans le panneau de l'établissement, qui reste en lecture seule.
    - [CHT16] Le propriétaire voit tout, ajoute, saisit et corrige avant la validation.
    - [CHT17] Le propriétaire ne valide que quand aucun comptable ne valide les charges de sa société (ni lien actif avec un cabinet vérifié et actif (ni suspendu, ni résilié, ni révoqué, ni clos, ni effacé) dont le dossier a un signataire valable, ni déclaration d'expert-comptable avec un compte actif, qui ont « Charges : voir, ajouter, saisir et valider ») ; sa validation est « validée par le propriétaire ». Un cabinet lié qui n'est pas actif (voir « Cabinets d'expertise comptable », « Un lien est actif »), ou sans signataire valable, ne compte pas comme comptable qui valide : dans ces deux cas, le propriétaire valide, et son « À faire » le dit, sans signataire valable par « Votre cabinet n'a plus de signataire : vous validez vos charges jusqu'à son retour. », pour un cabinet qui n'est pas actif par « Votre cabinet ne peut pas valider vos charges pour le moment : vous les validez vous-même. », sans en dire la raison (décision de Claude, option recommandée).
    - [CHT18] L'administrateur et le responsable à qui le propriétaire coche « Charges : ajouter » déposent et saisissent dans leur portée, sans jamais valider.
    - [CHT19] Le cabinet lié et l'expert-comptable déclaré ont par défaut « Charges : voir, ajouter, saisir et valider », que le client retire à son gré ; ils voient, ajoutent, valident, corrigent et renvoient au client les charges de « Toute la société » et des établissements qu'il leur ouvre ; une charge qu'ajoute, avec ses chiffres et sa pièce, qui peut la valider naît validée.
      - [CHT20] Dans le cabinet lié, les membres de l'équipe du dossier de ce client s'y partagent selon leurs rôles (voir « Cabinets d'expertise comptable ») : le collaborateur comptable saisit et valide, l'assistant saisit sans valider (sa charge est « à valider »), le chef de mission et le signataire valident, la consultation voit ; le propriétaire du cabinet les lit, et agit selon le rôle qu'il se donne dans le dossier ; sans signataire valable, aucune charge du dossier ne se valide.
      - [CHT21] La pièce d'une charge née d'une facture de PILIQI, qui nomme chaque établissement compté ou, pour la facture des commissions, l'établissement de chaque paiement en ligne, ne se lit que par qui voit tous les établissements de la société, le cabinet lié et l'expert-comptable déclaré compris quand le client les leur ouvre tous ; les autres lisent la charge sans la pièce, sans message qui en dise la raison (voir « Abonnements ») (décision de Claude).
    - [CHT22] Le vendeur à qui « Charges : déposer mes notes de frais » est cochée ne dépose que ses notes de frais et ne voit que les siennes, sans TVA ni validation ; l'observateur n'a jamais de charges ; un responsable ne voit jamais les charges de « Toute la société » ni d'un autre établissement.
  - [CHT23] Page des charges
    - [CHT24] En tête, les totaux de l'année : charges validées HT, TVA récupérée et part non récupérable, charges à valider (dont les pièces sans chiffres) et charges renvoyées, sur toutes celles que la personne voit pour la période et l'établissement choisis, quelle que soit la vue.
    - [CHT25] Puis un tableau « type de charge × mois » : une case par charge, son état (✓ validée, ! à valider, ◦ pièce sans chiffres, ↩ renvoyée), le nombre et l'état le moins avancé quand il y en a plusieurs ; un clic sur une case ouvre ses charges, une par ligne, et choisit le mois de la liste ; un clic sur une case vide ajoute une charge de ce type et de ce mois, pour qui peut en ajouter.
    - [CHT26] Un type sans charge de l'année n'a pas de ligne, sauf les types de la liste de PILIQI que la société coche « habituels » (le loyer et l'électricité par défaut).
    - [CHT27] Puis la liste des charges du mois choisi, type par type, 50 par page.
  - [CHT28] Fenêtre « Ajouter une charge » : son bouton est « Ajouter la charge » pour qui peut la valider, sinon « Enregistrer (à valider par le comptable) », ou « Enregistrer (à valider par le propriétaire) » quand aucun comptable ne valide ; sans comptable, le mois de TVA dit « Calculé par défaut depuis les dates. »
    - [CHT29] La pièce (PDF, JPEG, PNG) est contrôlée comme une pièce du fournisseur, facultative au dépôt, obligatoire pour valider : une TVA ne se déduit pas sans pièce.
      - [CHT30] Une photo d'iPhone (HEIC) s'y accepte aussi, gardée telle quelle avec sa copie en JPEG ; la pièce compte jusqu'à dix fichiers dans leur ordre, comme celle d'un achat (voir « Achats et stock »), qui ne se retirent ou ne se remplacent qu'avant la validation, gardés et marqués ; la pièce illisible d'une charge validée se corrige par « Corriger », qui crée une charge nouvelle avec sa pièce lisible (LPF, art. A. 102 B-2) (décision de Claude ; dix fichiers : décision de Claude, option recommandée).
    - [CHT31] Le type : la liste de PILIQI, que la société complète de ses types, par son propriétaire, l'administrateur coché ou le comptable qui valide ses charges, comme l'écran d'origine, qui règlent aussi ses types « habituels » ; un type qu'aucune charge ne porte se supprime, un type qui sert s'archive. Un type de la société se crée par son nom, unique dans la société, sous un type de PILIQI qu'il précise et dont il reprend, sans les changer, le compte, la nature proposée, biens ou services et la marque « achat » ; la création, l'archivage et la suppression d'un type portent leur jeton et s'inscrivent au journal d'audit de la société (décision de Claude ; le comptable : décision de l'éditeur).
      - [CHT32] La liste de PILIQI compte « Matières premières et fournitures » (`601`) et « Autres approvisionnements » (`602`), pour les factures reçues de matières premières et d'approvisionnements, qui ne créent ni produit ni stock (voir « Comptabilité de la société : clôture, banque et trésorerie », « Travaux d'inventaire ») (PCG, art. 1011-5 et 1221-60) (décision de Claude). La liste de PILIQI, datée, donne à chaque type son compte du PCG en vigueur : « Matières premières et fournitures » `601`, « Autres approvisionnements » `602`, « Sous-traitance » `604`, « Fournitures » `606`, « Électricité », « Gaz », « Eau » et « Carburant » `6061`, « Loyer » `6132`, « Location de matériel » et « Location d'un véhicule de tourisme » `6135`, « Entretien et réparations » `615`, « Entretien d'un véhicule de tourisme » `6155`, « Assurances » `616`, « Formation » `6185`, « Honoraires » `6226`, « Publicité » `623`, « Cadeaux » `6234`, « Transport de marchandises » `624`, « Repas et réceptions » `625`, « Transport de personnes » et « Indemnités kilométriques » `6251`, « Hébergement » `6256`, « Téléphone et internet » `626`, « Frais bancaires » `627`, « Autres » `628`, « Impôts et taxes » `635` et « Abonnements et logiciels » `6511`. Importée en charge, la facture des commissions de PILIQI sur les paiements en ligne se voit proposer le type « Frais bancaires » (`627`), sa TVA n'allant en `44566` que si la société la déduit (voir « Commission du paiement en ligne », « Comptes de la société » ; à vérifier par un expert-comptable : « Lois à relire avant leur lot (suite) », W30-5). Le mois de TVA suit la règle des biens pour « Matières premières et fournitures », « Autres approvisionnements », « Fournitures », « Eau », « Carburant » et « Cadeaux », celle des services pour les autres ; portent la marque « achat » les types dont le compte commence par `601`, `602` ou `606`. Chaque type propose « toute autre nature », sauf « Carburant » (carburant, selon le véhicule et le carburant), les deux types du véhicule de tourisme (véhicule de tourisme ou mixte), « Hébergement » (logement), « Transport de personnes » (transport de personnes) et « Cadeaux » (cadeau) ; « Assurances », « Impôts et taxes » et « Indemnités kilométriques » proposent « sans TVA », ce dernier ne se choisissant qu'au dépôt d'un trajet, sans type de la société sous lui. L'achat d'un véhicule ou d'un logiciel utilisé au-delà de l'exercice n'est pas une charge : il se saisit sur une ligne cochée « Immobilisation » (PCG, art. 211-6, 611-2, 1121-1, 1221-60, 1221-61/62 et 1221-63) (décision de Claude, option recommandée).
    - [CHT33] Le fournisseur : texte libre ou un fournisseur de la société, sans fiche nouvelle.
    - [CHT34] Le n° et la date de la pièce, la date de paiement, l'établissement, l'autoliquidation (fournisseur établi hors de France, ou sous-traitant de travaux de construction dont la pièce porte « Autoliquidation »), une note.
      - [CHT35] L'autoliquidation se choisit parmi quatre cas, chacun avec ses lignes de la CA3 (voir « Déclaration de TVA », « Déclaration de TVA (CA3) ») : « Service d'un prestataire établi hors de France » (ancien CGI, art. 259, 1°, et 283, 2) ; « Bien expédié d'un autre pays de l'Union », acquisition intracommunautaire, avec la date de la livraison ; « Bien ou service situé en France, fournisseur non établi en France » (art. 283, 1, deuxième alinéa) ; « Sous-traitance de travaux (la pièce porte « Autoliquidation ») » (art. 283, 2 nonies) ; son e-reporting suit « Facture électronique (SUPER PDP) » ; les articles du CIBS qui reprennent ces articles se relisent avant le lot qui les code (décision de Claude).
    - [CHT36] Le mois de TVA est proposé, et suivi en direct tant que personne ne l'a changé, fixé par qui valide ; le client le voit sans l'écrire, comme la TVA déductible proposée de chaque ligne.
    - [CHT37] Une ligne par taux, pris dans la liste datée des taux en vigueur à la date de la pièce (métropole continentale, Corse, Guadeloupe, Martinique et La Réunion), ou 0 % ou sans TVA (seulement « sans TVA » pour un établissement hors des territoires de la TVA, voir « TVA exigible et régimes de TVA ») : la TVA (HT × taux, arrondie une fois) et le TTC se calculent depuis le HT, se recopient de la pièce à un centime près sans question, au-delà après une confirmation qui marque la ligne « TVA à vérifier ».
      - [CHT38] La case « Immobilisation » d'une ligne, avec « Immeuble » pour un bien immobilier, que qui valide confirme, met sa TVA déductible en ligne 19 de la CA3, sans calcul de régularisation ; sa validation crée, dans un exercice tenu dans PILIQI seulement, la fiche d'immobilisation de la comptabilité (voir « Comptabilité de la société : clôture, banque et trésorerie », « Immobilisations et inventaire ») (décision de Claude, option recommandée).
      - [CHT96] Valider une ligne « Immobilisation » demande le compte du bien, sa date de mise en service et, hors un terrain, qui ne s'amortit pas, sa durée (décision de Claude, option recommandée).
    - [CHT39] La fenêtre dit si une charge du même type est déjà saisie pour ce mois.
      - [CHT40] « Reprendre ce mois-ci », dans le menu d'une charge, crée pour qui peut ajouter une charge une charge « à valider » avec son type, son fournisseur, son établissement et ses lignes, au mois choisi, sans pièce ni numéro, que la pièce du mois complète (décision de Claude, option recommandée).
    - [CHT41] Parmi les charges que la personne voit, une seconde charge du même fournisseur avec le même numéro est refusée, et une charge sans numéro du même fournisseur, du même mois et du même TTC demande une confirmation ; un doublon d'une charge qu'elle ne voit pas s'enregistre et s'annonce dans l'« À faire » de qui valide les charges, chaque paire seulement à qui voit ses deux charges (décision de Claude, option recommandée).
      - [CHT42] Une charge qui désigne la fiche d'un fournisseur et porte le même numéro, dans sa forme compacte, qu'une facture d'achat d'un établissement n'est pas refusée : la paire se signale dans la carte « Achats à vérifier » de l'espace de la société (voir « Achats et stock ») (décision de Claude).
  - [CHT43] Circuit d'une charge
    - [CHT44] Déposée par le client, une charge est « à valider », ou « pièce sans chiffres ».
    - [CHT45] Renvoyée au client avec un mot obligatoire, elle revient « à valider » quand il la corrige.
    - [CHT46] Validée, elle ne se modifie ni ne s'efface jamais, ni sa pièce (la base le garantit) ; « Corriger », par qui valide et avec un motif, crée une extourne et une charge nouvelle, liées à elle et que la société voit, toutes deux au mois de TVA de la charge, ou au mois en cours quand celui de la charge est déjà déclaré. Avant la validation, qui l'a déposée ou qui valide la supprime.
    - [CHT47] Avoir d'un fournisseur sur une charge validée (décision de Claude) : il se dépose et se valide comme une charge, rattaché à elle, sans jamais la modifier ; il garde les montants de sa note d'avoir, qui prime : PILIQI propose pour chaque taux la TVA du HT cumulé des avoirs de la charge, moins ce que ses avoirs précédents ont déjà rendu, avec les tolérances des charges, et une note « nette de taxe » n'a pas de TVA ; sa TVA déductible se réduit dans la même proportion que celle de la charge (nature, prorata) ; il compte en moins au mois de la date de sa note, ou au mois en cours quand celui-ci est déjà déclaré, et ne rend jamais plus que ce qui reste de la charge.
    - [CHT48] Chaque geste porte son jeton de demande répétée et s'inscrit au journal d'audit de la société (catégorie « opérations ») avec les anciennes et les nouvelles valeurs.
    - [CHT49] Une société suspendue, résiliée, révoquée ou close ne fait plus que consulter ses charges : plus aucune ne se dépose, ne se valide ni ne se corrige, et sa déclaration de TVA s'arrête avec elles (voir « Déclaration de TVA », « Déclaration de TVA (CA3) ») ; un établissement fermé ou cédé reçoit encore les siennes (voir « Données et droits »).
  - [CHT50] Indemnités kilométriques : un compte de la société qui se déplace pour elle avec un véhicule personnel, ni acheté ni loué par la société, dépose un trajet comme une note de frais, sous « Charges : déposer mes notes de frais » ou « Charges : ajouter » ; sa charge prend le type « Indemnités kilométriques » de la liste de PILIQI, sans TVA, et suit le circuit de toute charge (CGI, annexe IV, art. 6 B ; BOI-BAREME-000001) (décision de Claude, option recommandée).
    - [CHT51] Véhicule : « Mes véhicules », dans le profil, garde pour le compte le type (automobile, deux-roues de plus de 50 cm³, cyclomoteur), la puissance administrative, « 100 % électrique » ou non, l'immatriculation, unique parmi les véhicules actifs du compte, et la carte grise, exigée pour valider un trajet ; donnée de la société (`BelongsToSociete`), il vise son compte par (societe_id, user_id) et se désigne par son uuid ; un véhicule qui porte un trajet validé ne change plus, un nouveau le remplace ; un compte d'un cabinet n'en déclare que dans la société de son cabinet, jamais dans celle d'un client, l'expert-comptable déclaré n'en a pas dans la société qu'il suit, et le propriétaire d'une entreprise individuelle n'en déclare pas pour lui-même (décision de Claude, option recommandée).
    - [CHT52] Trajet : date, départ, arrivée, motif, aller et retour ou non, kilomètres entiers du trajet entier, retour compris, et véhicule, visé par (societe_id, vehicule_id), sa charge par (societe_id, charge_id) ; sa pièce est l'état du trajet établi par PILIQI (trajet, kilomètres, barème, calcul) avec la carte grise du véhicule ; avant son premier trajet de l'année, le compte saisit les kilomètres de ce véhicule déjà indemnisés cette année hors de PILIQI, figés ensuite ; un vendeur ne voit que ses véhicules et ses trajets ; les tables sont contrôlées par `app:verifier-isolation` (décision de Claude, option recommandée).
    - [CHT97] Le propriétaire et l'administrateur notent leurs frais par « Ajouter une charge » et leurs trajets par « Ajouter un trajet », dans « Charges » filtrée sur « Indemnités kilométriques » (décision de Claude, option recommandée).
    - [CHT53] Montant, calculé une seule fois, à la validation : B(cumul après le trajet) − B(cumul avant), au dernier barème publié à la date du trajet, chaque B arrondi au centime le plus proche (un demi-centime exact au centime supérieur) ; le cumul compte les kilomètres de l'année civile du compte pour cette immatriculation, quel que soit le véhicule qui la porte, ceux saisis hors de PILIQI compris, dans l'ordre des validations, sous verrou, sans ceux d'un trajet extourné ; pour un véhicule 100 % électrique, B est majoré de 20 % avant l'arrondi ; exemple, 5 CV thermique, 4 800 km déjà indemnisés, trajet de 320 km : 3 222,84 € − 3 052,80 € = 170,04 € (décision de Claude, option recommandée). Avant sa validation, le trajet ne montre aucun montant, seulement « Estimation, calculée à la validation » (décision de Claude, option recommandée).
    - [CHT54] « Corriger » un trajet validé l'extourne et crée un trajet nouveau, comme pour toute charge, sans recalculer les trajets validés après lui ; l'état annuel des trajets d'un compte et d'une immatriculation montre, sans rien recalculer, l'écart entre leur total et le barème de cette année appliqué à ses kilomètres, dès que ce barème est publié, au printemps suivant, et d'ici là au dernier publié ; la société règle l'écart avec son comptable (décision de Claude, option recommandée).
  - [CHT55] « À faire »
    - [CHT56] Le comptable qui valide a « N charges à valider », pièces sans chiffres comprises, qu'il saisit avant de les valider (« dont M pièces sans chiffres à saisir ») ; la vue « À valider » de la page les montre aussi ; au tableau de bord du cabinet, une colonne « Charges » par client, qui mène à la page des charges de son dossier ; pour l'expert-comptable déclaré, à son « Accueil » et en tête des charges de son dossier.
    - [CHT57] Le propriétaire et l'administrateur coché, dans l'espace de la société, et le responsable coché, dans son établissement, ont « N charges renvoyées par votre comptable ».
    - [CHT58] Le propriétaire sans comptable a « N charges à valider ».
    - [CHT59] Chaque ligne mène à la liste filtrée.
  - [CHT60] Propositions, que le comptable corrige toujours
    - [CHT61] La nature de chaque ligne, que propose le type de la charge et que la ligne peut changer (deux lignes d'une même pièce peuvent avoir deux natures), donne sa TVA déductible proposée, chaque fois avec une phrase grise qui dit pourquoi :
      - [CHT62] véhicule conçu pour transporter des personnes, ou des personnes et des marchandises (tourisme, mixte) : 0 € sur son achat, sa location, sa réparation, son entretien, ses pièces, ses accessoires et ses lubrifiants ; 100 % quand il est revendu neuf, affecté au transport de personnes pour autrui ou à l'auto-école, de plus de huit places assises en plus du conducteur (catégories M2 ou M3) pour transporter le personnel jusqu'au lieu de travail (BOI-TVA-DED-30-30-20, § 110), ou aménagé pour les chevaux ; un pick-up qui a au moins deux rangs de places est un véhicule de tourisme ou mixte, jamais un utilitaire (BOI-TVA-DED-30-30-20, § 36) (décision de Claude, option recommandée) ;
      - [CHT63] véhicule utilitaire (marchandises seulement) et son carburant : 100 % ;
      - [CHT64] carburant d'un véhicule exclu : 80 % pour le gazole et l'essence (E85 compris), 50 % pour le GPL et le gaz naturel, 0 € pour les carburéacteurs, 100 % pour l'électricité de recharge ;
      - [CHT65] logement fourni sans contrepartie au dirigeant ou au personnel : 0 €, sauf pour la personne dont les fonctions imposent de résider en permanence sur le lieu de travail (gardien, concierge) : 100 % ;
        - [CHT66] l'hôtel d'un dirigeant ou d'un salarié en déplacement en est un ; une facture d'hébergement qui loge aussi des tiers (clients, fournisseurs) déduit la part des tiers, au nombre des personnes, leur identité et leur qualité portées sur la facture (BOI-TVA-DED-30-30-10, § 1) (décision de Claude) ;
      - [CHT67] transport de personnes et ses services accessoires (train, avion, car, taxi) : 0 €, sauf le transport du personnel sur le lieu de travail par un contrat permanent : 100 % ;
      - [CHT68] cadeau : voir ci-dessous ;
      - [CHT69] toute autre nature : toute la TVA de la ligne ; une ligne peut être négative (remise ou régularisation à un autre taux), jamais le total d'une charge (décision de Claude, option recommandée).
    - [CHT70] La TVA déductible d'une ligne est sa TVA, telle que l'écrit la pièce du fournisseur, × ce pourcentage, et, pour une ligne « mixte », × le prorata de déduction (voir « Prorata et crédit de TVA », « Société mixte »), arrondie une seule fois au centime le plus proche (un demi-centime au centime supérieur), jamais plus que cette TVA.
    - [CHT71] Cadeaux : la ligne demande le bénéficiaire, et PILIQI cumule leur valeur TTC par bénéficiaire, par année civile et par nature d'article.
      - [CHT72] Tant que le cumul ne dépasse pas le seuil, toute la TVA se déduit ; quand une charge le fait dépasser, aucun de ses cadeaux de ce cumul n'a de TVA déductible, ni aucun cadeau suivant du même cumul (décision de Claude, option recommandée).
      - [CHT73] Chaque cadeau du même cumul d'une charge déjà validée, dont la TVA était déjà déduite, reçoit alors, sur la déclaration en cours, une TVA collectée au taux du bien sur sa valeur d'achat HT, arrondie une fois, par une écriture qui désigne sa charge ; rien ne se reverse. « Corriger » cette charge annule aussi cette TVA collectée, ou la régularisation d'une ligne mixte au prorata définitif, sur la déclaration en cours, sinon la même TVA se paierait deux fois ; la charge nouvelle se calcule comme toute charge (décision de Claude, option recommandée).
      - [CHT74] Le seuil est un paramètre daté, pris à sa date d'effet (73 € TTC aujourd'hui), jamais au-delà de la limite légale (100 €, indexée).
    - [CHT75] Le mois de TVA proposé est celui de la pièce pour des biens (fournitures, carburant, véhicule, cadeaux, eau) ; pour des services (loyer, électricité et gaz, téléphone, honoraires, entretien…), celui du paiement s'il est saisi, sinon celui de la pièce, « à confirmer au paiement ».
      - [CHT76] Une charge « Bien expédié d'un autre pays de l'Union » prend le mois de TVA d'une acquisition intracommunautaire (voir « Achats et stock », « Achats hors de France ») ; les autres cas d'autoliquidation suivent la règle des biens et des services (décision de Claude).
      - [CHT77] Une charge de services dont la pièce porte « Option pour le paiement de la taxe d'après les débits » se coche « Fournisseur qui a opté pour les débits » : son mois de TVA proposé est celui de la pièce, sans « à confirmer au paiement » (ancien CGI, art. 271, I, 2, article du CIBS relu au lot qui le code ; CGI, ann. II, art. 242 nonies A, I, 11° bis) (décision de Claude).
    - [CHT78] Une ligne autoliquidée (fournisseur établi hors de France, ou sous-traitant de travaux de construction dont la pièce porte « Autoliquidation ») se saisit HT au taux choisi, le TTC de la pièce restant son HT : sa TVA est due en entier et se déduit comme celle de toute ligne, selon sa nature et, si elle est mixte, le prorata ; elle n'a donc d'effet sur la TVA à payer que par sa part non déductible.
    - [CHT79] En franchise en base, au remboursement forfaitaire agricole et en activité exonérée de TVA, aucune charge n'a de TVA déductible : elle garde les montants de sa pièce, leur TVA restant dans son coût ; une TVA autoliquidée n'y est ni calculée ni déclarée par PILIQI, et une phrase grise dit à la société de la déclarer elle-même (voir « Société et établissements »).
    - [CHT80] Sommes hors vente (voir « Prix et TVA des ventes » et « Hébergement, chantiers et location ») : la taxe de séjour au forfait d'un établissement « Hébergement » est une charge de l'établissement, sans TVA ; le reversement de la taxe de séjour collectée au réel, une dépense payée au nom et pour le compte d'un client et refacturée en débours, et un dépôt de garantie rendu ne sont jamais des charges.
