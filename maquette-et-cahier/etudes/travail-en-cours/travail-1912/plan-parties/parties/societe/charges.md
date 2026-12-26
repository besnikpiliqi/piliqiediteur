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
  - "database/migrations/*_create_baremes_kilometriques_table.php"
  - "database/migrations/*_create_tva_collectee_des_cadeaux_table.php"
  - "database/migrations/*_create_types_de_charge_piliqi_table.php"
---

# Charges · societe

Les frais de la société et leur TVA déductible, notes de frais et indemnités kilométriques comprises.

À lire aussi : `commun/isolation.md`, `commun/isolation-espace-de-la-societe.md`, `commun/isolation-cabinets.md`, `commun/developpement-et-securite.md`, `commun/tables-de-la-base.md`, `commun/ecrans-et-gestes.md`, `commun/emails-audit-et-fichiers.md`, `commun/conservation.md`, `commun/vitesse-et-tables-de-totaux.md`, `commun/outillage.md`, `commun/demandes-repetees.md`, `commun/ecritures-comptables.md`, `commun/versions-des-regles-fiscales.md`, `commun/calcul-des-ventes.md`, `commun/ouvertures-de-l-editeur.md`, `commun/lecture-seule-et-fermeture.md`, `commun/organisation.md`, `commun/ce-que-voit-un-cabinet.md`, `commun/fichiers-recus-et-place.md`, `commun/fonctions-de-la-societe.md`.

## 1. Boutons qui ouvrent la partie

- « Charges » de l'espace de la société (`Societe/Pages/Charges`) : propriétaire ; administrateur coché « Charges : ajouter », sur sa portée.
- Panneau (`App`) : « Charges de l'établissement » (responsable coché, propriétaire, administrateur) ; « Mes notes de frais » (vendeur coché, tout compte qui en a).
- « Mes véhicules » de « Votre profil » (`acces/profil`) : qui saisit des indemnités kilométriques.
- Cabinet (`Cabinet`), sous la case « Charges » : onglet du dossier (équipe, selon le rôle) ; menu de l'expert-comptable déclaré.
- Miroir « Le dossier vu par le cabinet » et cadre rouge d'une ouverture (`editeur/ouvertures`) : lecture seule ; qui les voit : `charges.ecrans.md`, « Les vues ».

## 2. Règles

### Charges

- Charges et TVA : dans toute société qui a la fonction « Charges » (voir « Abonnements · forfait et fonctions »), un cabinet d'expertise comptable suivant sa page dédiée, une page « Charges » dans l'espace de la société, que l'expert-comptable déclaré y ouvre aussi, la même pour chaque client lié dans le dossier de ce client, dans l'espace du cabinet, et « Charges de l'établissement » pour un responsable ; aucun compte d'un cabinet ni l'expert-comptable déclaré n'entre dans un établissement d'un client (décision de Claude, option recommandée). Dans l'espace de la société comme dans le dossier du cabinet, la page « Charges » est le même écran, celui de la maquette unique (tuiles, filtres, « Ce qui est déjà saisi », charges du mois), seuls ses gestes suivant les droits de chacun ; un clic sur une case de « Ce qui est déjà saisi » ouvre la fenêtre des charges de ce type et de ce mois.
  - Données et droits
    - Les charges sont des données de la société (`BelongsToSociete`), de « Toute la société » ou d'un établissement (clé composée).
    - Une charge peut désigner un établissement fermé ou cédé pour ce qui se rapporte encore à lui (pièce d'avant sa fermeture ou sa cession, ou dépense qui en découle encore, comme le loyer jusqu'à la fin du bail) : elle se dépose et se valide dans l'espace de la société, jamais dans le panneau de l'établissement, qui reste en lecture seule.
    - Le propriétaire voit tout, ajoute, saisit et corrige avant la validation.
    - Le propriétaire ne valide que quand aucun comptable ne valide les charges de sa société (ni lien actif avec un cabinet vérifié et actif (ni suspendu, ni résilié, ni révoqué, ni clos, ni effacé) dont le dossier a un signataire valable, ni déclaration d'expert-comptable avec un compte actif, qui ont « Charges : voir, ajouter, saisir et valider ») ; sa validation est « validée par le propriétaire ». Un cabinet lié qui n'est pas actif (voir « Cabinets d'expertise comptable », « Un lien est actif »), ou sans signataire valable, ne compte pas comme comptable qui valide : dans ces deux cas, le propriétaire valide, et son « À faire » le dit, sans signataire valable par « Votre cabinet n'a plus de signataire : vous validez vos charges jusqu'à son retour. », pour un cabinet qui n'est pas actif par « Votre cabinet ne peut pas valider vos charges pour le moment : vous les validez vous-même. », sans en dire la raison (décision de Claude, option recommandée).
    - L'administrateur et le responsable à qui le propriétaire coche « Charges : ajouter » déposent et saisissent dans leur portée, sans jamais valider.
    - Le cabinet lié et l'expert-comptable déclaré ont par défaut « Charges : voir, ajouter, saisir et valider », que le client retire à son gré ; ils voient, ajoutent, valident, corrigent et renvoient au client les charges de « Toute la société » et des établissements qu'il leur ouvre ; une charge qu'ajoute, avec ses chiffres et sa pièce, qui peut la valider naît validée.
      - Dans le cabinet lié, les membres de l'équipe du dossier de ce client s'y partagent selon leurs rôles (voir « Cabinets d'expertise comptable ») : le collaborateur comptable saisit et valide, l'assistant saisit sans valider (sa charge est « à valider »), le chef de mission et le signataire valident, la consultation voit ; le propriétaire du cabinet les lit, et agit selon le rôle qu'il se donne dans le dossier ; sans signataire valable, aucune charge du dossier ne se valide.
      - La pièce d'une charge née d'une facture de PILIQI, qui nomme chaque établissement compté, ne se lit que par qui voit tous les établissements de la société, le cabinet lié et l'expert-comptable déclaré compris quand le client les leur ouvre tous ; les autres lisent la charge sans la pièce, sans message qui en dise la raison (voir « Abonnements ») (décision de Claude).
    - Le vendeur à qui « Charges : déposer mes notes de frais » est cochée ne dépose que ses notes de frais et ne voit que les siennes, sans TVA ni validation ; l'observateur n'a jamais de charges ; un responsable ne voit jamais les charges de « Toute la société » ni d'un autre établissement.
  - Page des charges
    - En tête, les totaux de l'année : charges validées HT, TVA récupérée et part non récupérable, charges à valider (dont les pièces sans chiffres) et charges renvoyées, sur toutes celles que la personne voit pour la période et l'établissement choisis, quelle que soit la vue.
    - Puis un tableau « type de charge × mois » : une case par charge, son état (✓ validée, ! à valider, ◦ pièce sans chiffres, ↩ renvoyée), le nombre et l'état le moins avancé quand il y en a plusieurs ; un clic sur une case ouvre ses charges, une par ligne, et choisit le mois de la liste ; un clic sur une case vide ajoute une charge de ce type et de ce mois, pour qui peut en ajouter.
    - Un type sans charge de l'année n'a pas de ligne, sauf les types de la liste de PILIQI que la société coche « habituels » (le loyer et l'électricité par défaut).
    - Puis la liste des charges du mois choisi, type par type, 50 par page.
  - Fenêtre « Ajouter une charge »
    - La pièce (PDF, JPEG, PNG) est contrôlée comme une pièce du fournisseur, facultative au dépôt, obligatoire pour valider : une TVA ne se déduit pas sans pièce.
      - Une photo d'iPhone (HEIC) s'y accepte aussi, gardée telle quelle avec sa copie en JPEG ; la pièce compte jusqu'à dix fichiers dans leur ordre, comme celle d'un achat (voir « Achats et stock »), qui ne se retirent ou ne se remplacent qu'avant la validation, gardés et marqués ; la pièce illisible d'une charge validée se corrige par « Corriger », qui crée une charge nouvelle avec sa pièce lisible (LPF, art. A. 102 B-2) (décision de Claude ; dix fichiers : décision de Claude, option recommandée).
    - Le type : la liste de PILIQI, que la société complète de ses types, par son propriétaire, l'administrateur coché ou le comptable qui valide ses charges, comme l'écran d'origine, qui règlent aussi ses types « habituels » ; un type qu'aucune charge ne porte se supprime, un type qui sert s'archive. Un type de la société se crée par son nom, unique dans la société, sous un type de PILIQI qu'il précise et dont il reprend, sans les changer, le compte, la nature proposée, biens ou services et la marque « achat » ; la création, l'archivage et la suppression d'un type portent leur jeton et s'inscrivent au journal d'audit de la société (décision de Claude ; le comptable : décision de l'éditeur).
      - La liste de PILIQI compte « Matières premières et fournitures » (`601`) et « Autres approvisionnements » (`602`), pour les factures reçues de matières premières et d'approvisionnements, qui ne créent ni produit ni stock (voir `comptabilite-cloture-banque-et-tresorerie.md`, « Travaux d'inventaire ») (PCG, art. 1011-5 et 1221-60) (décision de Claude). La liste de PILIQI, datée, donne à chaque type son compte du PCG en vigueur : « Matières premières et fournitures » `601`, « Autres approvisionnements » `602`, « Sous-traitance » `604`, « Fournitures » `606`, « Électricité », « Gaz », « Eau » et « Carburant » `6061`, « Loyer » `6132`, « Location de matériel » et « Location d'un véhicule de tourisme » `6135`, « Entretien et réparations » `615`, « Entretien d'un véhicule de tourisme » `6155`, « Assurances » `616`, « Formation » `6185`, « Honoraires » `6226`, « Publicité » `623`, « Cadeaux » `6234`, « Transport de marchandises » `624`, « Repas et réceptions » `625`, « Transport de personnes » et « Indemnités kilométriques » `6251`, « Hébergement » `6256`, « Téléphone et internet » `626`, « Frais bancaires » `627`, « Autres » `628`, « Impôts et taxes » `635` et « Abonnements et logiciels » `6511`. Le mois de TVA suit la règle des biens pour « Matières premières et fournitures », « Autres approvisionnements », « Fournitures », « Eau », « Carburant » et « Cadeaux », celle des services pour les autres ; portent la marque « achat » les types dont le compte commence par `601`, `602` ou `606`. Chaque type propose « toute autre nature », sauf « Carburant » (carburant, selon le véhicule et le carburant), les deux types du véhicule de tourisme (véhicule de tourisme ou mixte), « Hébergement » (logement), « Transport de personnes » (transport de personnes) et « Cadeaux » (cadeau) ; « Assurances », « Impôts et taxes » et « Indemnités kilométriques » proposent « sans TVA », ce dernier ne se choisissant qu'au dépôt d'un trajet, sans type de la société sous lui. L'achat d'un véhicule ou d'un logiciel utilisé au-delà de l'exercice n'est pas une charge : il se saisit sur une ligne cochée « Immobilisation » (PCG, art. 211-6, 611-2, 1121-1, 1221-60, 1221-61/62 et 1221-63) (décision de Claude, option recommandée).
    - Le fournisseur : texte libre ou un fournisseur de la société, sans fiche nouvelle.
    - Le n° et la date de la pièce, la date de paiement, l'établissement, l'autoliquidation (fournisseur établi hors de France, ou sous-traitant de travaux de construction dont la pièce porte « Autoliquidation »), une note.
      - L'autoliquidation se choisit parmi quatre cas, chacun avec ses lignes de la CA3 (voir « Déclaration de TVA », « Déclaration de TVA (CA3) ») : « Service d'un prestataire établi hors de France » (ancien CGI, art. 259, 1°, et 283, 2) ; « Bien expédié d'un autre pays de l'Union », acquisition intracommunautaire, avec la date de la livraison ; « Bien ou service situé en France, fournisseur non établi en France » (art. 283, 1, deuxième alinéa) ; « Sous-traitance de travaux (la pièce porte « Autoliquidation ») » (art. 283, 2 nonies) ; son e-reporting suit « Facture électronique (SUPER PDP) » ; les articles du CIBS qui reprennent ces articles se relisent avant le lot qui les code (décision de Claude).
    - Le mois de TVA est proposé, et suivi en direct tant que personne ne l'a changé, fixé par qui valide ; le client le voit sans l'écrire, comme la TVA déductible proposée de chaque ligne.
    - Une ligne par taux, pris dans la liste datée des taux en vigueur à la date de la pièce (métropole continentale, Corse, Guadeloupe, Martinique et La Réunion), ou 0 % ou sans TVA (seulement « sans TVA » pour un établissement hors des territoires de la TVA, voir « TVA exigible et régimes de TVA ») : la TVA (HT × taux, arrondie une fois) et le TTC se calculent depuis le HT, se recopient de la pièce à un centime près sans question, au-delà après une confirmation qui marque la ligne « TVA à vérifier ».
      - La case « Immobilisation » d'une ligne, avec « Immeuble » pour un bien immobilier, que qui valide confirme, met sa TVA déductible en ligne 19 de la CA3, sans calcul de régularisation ; sa validation crée, dans un exercice « Tenue dans PILIQI » seulement, la fiche d'immobilisation de la comptabilité (voir `comptabilite-cloture-banque-et-tresorerie.md`, « Immobilisations et inventaire ») (décision de Claude, option recommandée).
    - La fenêtre dit si une charge du même type est déjà saisie pour ce mois.
      - « Reprendre ce mois-ci », dans le menu d'une charge, crée pour qui peut ajouter une charge une charge « à valider » avec son type, son fournisseur, son établissement et ses lignes, au mois choisi, sans pièce ni numéro, que la pièce du mois complète (décision de Claude, option recommandée).
    - Parmi les charges que la personne voit, une seconde charge du même fournisseur avec le même numéro est refusée, et une charge sans numéro du même fournisseur, du même mois et du même TTC demande une confirmation ; un doublon d'une charge qu'elle ne voit pas s'enregistre et s'annonce dans l'« À faire » de qui valide les charges, chaque paire seulement à qui voit ses deux charges (décision de Claude, option recommandée).
      - Une charge qui désigne la fiche d'un fournisseur et porte le même numéro, dans sa forme compacte, qu'une facture d'achat d'un établissement n'est pas refusée : la paire se signale dans la carte « Achats à vérifier » de l'espace de la société (voir « Achats et stock ») (décision de Claude).
  - Circuit d'une charge
    - Déposée par le client, une charge est « à valider », ou « pièce sans chiffres ».
    - Renvoyée au client avec un mot obligatoire, elle revient « à valider » quand il la corrige.
    - Validée, elle ne se modifie ni ne s'efface jamais, ni sa pièce (la base le garantit) ; « Corriger », par qui valide et avec un motif, crée une extourne et une charge nouvelle, liées à elle et que la société voit, toutes deux au mois de TVA de la charge, ou au mois en cours quand celui de la charge est déjà déclaré. Avant la validation, qui l'a déposée ou qui valide la supprime.
    - Avoir d'un fournisseur sur une charge validée (décision de Claude) : il se dépose et se valide comme une charge, rattaché à elle, sans jamais la modifier ; il garde les montants de sa note d'avoir, qui prime : PILIQI propose pour chaque taux la TVA du HT cumulé des avoirs de la charge, moins ce que ses avoirs précédents ont déjà rendu, avec les tolérances des charges, et une note « nette de taxe » n'a pas de TVA ; sa TVA déductible se réduit dans la même proportion que celle de la charge (nature, prorata) ; il compte en moins au mois de la date de sa note, ou au mois en cours quand celui-ci est déjà déclaré, et ne rend jamais plus que ce qui reste de la charge.
    - Chaque geste porte son jeton de demande répétée et s'inscrit au journal d'audit de la société (catégorie « opérations ») avec les anciennes et les nouvelles valeurs.
    - Une société suspendue, résiliée, révoquée ou close ne fait plus que consulter ses charges : plus aucune ne se dépose, ne se valide ni ne se corrige, et sa déclaration de TVA s'arrête avec elles (voir « Déclaration de TVA », « Déclaration de TVA (CA3) ») ; un établissement fermé ou cédé reçoit encore les siennes (voir « Données et droits »).
  - Indemnités kilométriques : un compte de la société qui se déplace pour elle avec un véhicule personnel, ni acheté ni loué par la société, dépose un trajet comme une note de frais, sous « Charges : déposer mes notes de frais » ou « Charges : ajouter » ; sa charge prend le type « Indemnités kilométriques » de la liste de PILIQI, sans TVA, et suit le circuit de toute charge (CGI, annexe IV, art. 6 B ; BOI-BAREME-000001) (décision de Claude, option recommandée).
    - Véhicule : « Mes véhicules », dans le profil, garde pour le compte le type (automobile, deux-roues de plus de 50 cm³, cyclomoteur), la puissance administrative, « 100 % électrique » ou non, l'immatriculation, unique parmi les véhicules actifs du compte, et la carte grise, exigée pour valider un trajet ; donnée de la société (`BelongsToSociete`), il vise son compte par (societe_id, user_id) et se désigne par son uuid ; un véhicule qui porte un trajet validé ne change plus, un nouveau le remplace ; un compte d'un cabinet n'en déclare que dans la société de son cabinet, jamais dans celle d'un client, l'expert-comptable déclaré n'en a pas dans la société qu'il suit, et le propriétaire d'une entreprise individuelle n'en déclare pas pour lui-même (décision de Claude, option recommandée).
    - Trajet : date, départ, arrivée, motif, aller et retour ou non, kilomètres entiers et véhicule, visé par (societe_id, vehicule_id), sa charge par (societe_id, charge_id) ; sa pièce est l'état du trajet établi par PILIQI (trajet, kilomètres, barème, calcul) avec la carte grise du véhicule ; avant son premier trajet de l'année, le compte saisit les kilomètres de ce véhicule déjà indemnisés cette année hors de PILIQI, figés ensuite ; un vendeur ne voit que ses véhicules et ses trajets ; les tables sont contrôlées par `app:verifier-isolation` (décision de Claude, option recommandée).
    - Montant, calculé une seule fois, à la validation : B(cumul après le trajet) − B(cumul avant), au dernier barème publié à la date du trajet, chaque B arrondi au centime le plus proche (un demi-centime exact au centime supérieur) ; le cumul compte les kilomètres de l'année civile du compte pour cette immatriculation, quel que soit le véhicule qui la porte, ceux saisis hors de PILIQI compris, dans l'ordre des validations, sous verrou, sans ceux d'un trajet extourné ; pour un véhicule 100 % électrique, B est majoré de 20 % avant l'arrondi ; exemple, 5 CV thermique, 4 800 km déjà indemnisés, trajet de 320 km : 3 222,84 € − 3 052,80 € = 170,04 € (décision de Claude, option recommandée). Avant sa validation, le trajet ne montre aucun montant, seulement « Estimation, calculée à la validation » (décision de Claude, option recommandée).
    - « Corriger » un trajet validé l'extourne et crée un trajet nouveau, comme pour toute charge, sans recalculer les trajets validés après lui ; l'état annuel des trajets d'un compte et d'une immatriculation montre, sans rien recalculer, l'écart entre leur total et le barème de cette année appliqué à ses kilomètres, dès que ce barème est publié, au printemps suivant, et d'ici là au dernier publié ; la société règle l'écart avec son comptable (décision de Claude, option recommandée).
  - « À faire »
    - Le comptable qui valide a « N charges à valider », pièces sans chiffres comprises, qu'il saisit avant de les valider (« dont M pièces sans chiffres à saisir ») ; la vue « À valider » de la page les montre aussi ; au tableau de bord du cabinet, une colonne « Charges » par client, qui mène à la page des charges de son dossier ; pour l'expert-comptable déclaré, en tête de la page des charges de l'espace de la société.
    - Le propriétaire et l'administrateur coché, dans l'espace de la société, et le responsable coché, dans son établissement, ont « N charges renvoyées par votre comptable ».
    - Le propriétaire sans comptable a « N charges à valider ».
    - Chaque ligne mène à la liste filtrée.
  - Propositions, que le comptable corrige toujours
    - La nature de chaque ligne, que propose le type de la charge et que la ligne peut changer (deux lignes d'une même pièce peuvent avoir deux natures), donne sa TVA déductible proposée, chaque fois avec une phrase grise qui dit pourquoi :
      - véhicule conçu pour transporter des personnes, ou des personnes et des marchandises (tourisme, mixte) : 0 € sur son achat, sa location, sa réparation, son entretien, ses pièces, ses accessoires et ses lubrifiants ; 100 % quand il est revendu neuf, affecté au transport de personnes pour autrui ou à l'auto-école, de plus de huit places assises en plus du conducteur (catégories M2 ou M3) pour transporter le personnel jusqu'au lieu de travail (BOI-TVA-DED-30-30-20, § 110), ou aménagé pour les chevaux ; un pick-up qui a au moins deux rangs de places est un véhicule de tourisme ou mixte, jamais un utilitaire (BOI-TVA-DED-30-30-20, § 36) (décision de Claude, option recommandée) ;
      - véhicule utilitaire (marchandises seulement) et son carburant : 100 % ;
      - carburant d'un véhicule exclu : 80 % pour le gazole et l'essence (E85 compris), 50 % pour le GPL et le gaz naturel, 0 € pour les carburéacteurs, 100 % pour l'électricité de recharge ;
      - logement fourni sans contrepartie au dirigeant ou au personnel : 0 €, sauf pour la personne dont les fonctions imposent de résider en permanence sur le lieu de travail (gardien, concierge) : 100 % ;
        - l'hôtel d'un dirigeant ou d'un salarié en déplacement en est un ; une facture d'hébergement qui loge aussi des tiers (clients, fournisseurs) déduit la part des tiers, au nombre des personnes, leur identité et leur qualité portées sur la facture (BOI-TVA-DED-30-30-10, § 1) (décision de Claude) ;
      - transport de personnes et ses services accessoires (train, avion, car, taxi) : 0 €, sauf le transport du personnel sur le lieu de travail par un contrat permanent : 100 % ;
      - cadeau : voir ci-dessous ;
      - toute autre nature : toute la TVA de la ligne.
    - La TVA déductible d'une ligne est sa TVA, telle que l'écrit la pièce du fournisseur, × ce pourcentage, et, pour une ligne « mixte », × le prorata de déduction (voir « Prorata et crédit de TVA », « Société mixte »), arrondie une seule fois au centime le plus proche (un demi-centime au centime supérieur), jamais plus que cette TVA.
    - Cadeaux : la ligne demande le bénéficiaire, et PILIQI cumule leur valeur TTC par bénéficiaire, par année civile et par nature d'article.
      - Tant que le cumul ne dépasse pas le seuil, toute la TVA se déduit ; quand une charge le fait dépasser, aucun de ses cadeaux de ce cumul n'a de TVA déductible, ni aucun cadeau suivant du même cumul (décision de Claude, option recommandée).
      - Chaque cadeau du même cumul d'une charge déjà validée, dont la TVA était déjà déduite, reçoit alors, sur la déclaration en cours, une TVA collectée au taux du bien sur sa valeur d'achat HT, arrondie une fois, par une écriture qui désigne sa charge ; rien ne se reverse.
      - Le seuil est un paramètre daté, pris à sa date d'effet (73 € TTC aujourd'hui), jamais au-delà de la limite légale (100 €, indexée).
    - Le mois de TVA proposé est celui de la pièce pour des biens (fournitures, carburant, véhicule, cadeaux, eau) ; pour des services (loyer, électricité et gaz, téléphone, honoraires, entretien…), celui du paiement s'il est saisi, sinon celui de la pièce, « à confirmer au paiement ».
      - Une charge « Bien expédié d'un autre pays de l'Union » prend le mois de TVA d'une acquisition intracommunautaire (voir « Achats et stock », « Achats hors de France ») ; les autres cas d'autoliquidation suivent la règle des biens et des services (décision de Claude).
      - Une charge de services dont la pièce porte « Option pour le paiement de la taxe d'après les débits » se coche « Fournisseur qui a opté pour les débits » : son mois de TVA proposé est celui de la pièce, sans « à confirmer au paiement » (ancien CGI, art. 271, I, 2, article du CIBS relu au lot qui le code ; CGI, ann. II, art. 242 nonies A, I, 11° bis) (décision de Claude).
    - Une ligne autoliquidée (fournisseur établi hors de France, ou sous-traitant de travaux de construction dont la pièce porte « Autoliquidation ») se saisit HT au taux choisi : sa TVA est due en entier et se déduit comme celle de toute ligne, selon sa nature et, si elle est mixte, le prorata ; elle n'a donc d'effet sur la TVA à payer que par sa part non déductible.
    - En franchise en base, au remboursement forfaitaire agricole et en activité exonérée de TVA, aucune charge n'a de TVA déductible : elle garde les montants de sa pièce, leur TVA restant dans son coût ; une TVA autoliquidée n'y est ni calculée ni déclarée par PILIQI, et une phrase grise dit à la société de la déclarer elle-même (voir « Société et établissements »).
    - Sommes hors vente (voir « Prix et TVA des ventes » et « Hébergement, chantiers et location ») : la taxe de séjour au forfait d'un établissement « Hébergement » est une charge de l'établissement, sans TVA ; le reversement de la taxe de séjour collectée au réel, une dépense payée au nom et pour le compte d'un client et refacturée en débours, et un dépôt de garantie rendu ne sont jamais des charges.
  - Société mixte (prorata de déduction), report du crédit de TVA et crédit de TVA de départ : voir « Prorata et crédit de TVA » (`prorata-et-credit-de-tva.md`).
  - Message de la TVA, page « TVA » et déclaration de TVA (CA3) : voir « Déclaration de TVA » (`declaration-de-tva.md`).
  - Tableau de bord et page des charges
    - Au tableau de bord, la carte de la TVA montre la réelle ; sa bulle « i » ajoute « Avec les charges à valider » (voir « Tableau de bord », « Graphiques du tableau de bord ») ; son graphique ajoute la TVA déductible des charges et l'estimation en pointillés, pour qui voit les charges ; sinon ils gardent le calcul des ventes et des achats et disent « sans les charges ».
    - La TVA à payer ne se montre qu'à qui voit la TVA de la société : le propriétaire, l'administrateur de tous les établissements et le comptable qui la voit (voir « Déclaration de TVA », « Page « TVA » ») (comptable : décision de Claude) ; les autres comptes ne voient que la TVA déductible de leurs seules charges, avec « La TVA déductible de vos seules charges. La TVA à payer de la société est réservée au propriétaire et aux administrateurs de toute la société. »
    - Chaque TVA ne compte que les charges des établissements qu'elle compte, et celles de « Toute la société » seulement quand elle compte tous les établissements de la personne situés dans un territoire de la TVA, sinon elle le dit.
    - La page des charges montre aussi, sous sa liste, la TVA du mois choisi (collectée, déductible des achats et des charges validées, à payer réelle et estimée, puis le report du crédit de sa période) pour ce qu'elle montre, ou, pour qui ne voit pas la TVA de la société, la TVA déductible de ses seules charges, et un lien vers la page TVA.
  - Téléchargement de l'état des charges
    - Un bouton « Télécharger », à droite des filtres de la page des charges, donne l'état des charges (modèle E3) en PDF ou en Excel, avec les filtres de la page et seulement les charges qu'elle montre à la personne, lues par les mêmes requêtes.
    - PDF, A4 à l'horizontale : le tableau « type de charge × mois » avec la pastille colorée et le TTC de chaque case, la liste des charges de la vue, la TVA de chaque mois telle que la page la compte, avec le report du crédit quand elle le montre, et la mention « document de travail, n'est pas une déclaration de TVA ».
    - Excel, trois feuilles (tableau, liste des charges, TVA par mois) : montants en vrais nombres, aucune formule, un texte qui commencerait comme une formule précédé d'une apostrophe.
    - Il se sert en pièce jointe et s'inscrit au journal d'audit de la société (période, vue, établissement, format, jamais son contenu).
    - Le droit est celui de voir la page, sans l'autorisation « télécharger les documents par période », puisqu'il ne contient aucun document.

### Fonction « Charges » et « Importer en charge »

- Les charges, leur tableau, leurs exports, les notes de frais, les indemnités kilométriques et « Importer en charge » sont dans la fonction « Charges » (voir « Abonnements · forfait et fonctions ») ; le propriétaire valide tant qu'aucun comptable ne valide les charges de la société (ci-dessus, « Le propriétaire ne valide que quand ») ; avec « Votre comptable », un cabinet lié ou un expert-comptable déclaré qui a « Charges : voir, ajouter, saisir et valider » valide seul, sauf un cabinet lié qui n'est pas actif ou sans signataire valable, qui ne compte pas comme comptable qui valide (décision de Claude, option recommandée).
- « Importer en charge » vient avec la fonction « Charges » (voir « Abonnements · forfait et fonctions ») ; sans elle, une facture reçue de frais se range, se lit et se télécharge, sans import.

### Assurances

- Assurances (décision de Claude, option recommandée) : une prime d'assurance se propose sans TVA, les opérations d'assurance et de réassurance étant exonérées (CGI, art. 261 C, 2° ; BOI-TVA-CHAMP-30-10-70 ; article du CIBS relu au lot qui le code) ; la taxe sur les conventions d'assurance que porte la pièce (CGI, art. 991) n'est pas une TVA et reste dans le montant de la ligne. Une ligne sans TVA ou à 0 % n'est jamais « mixte » et n'entre dans aucune régularisation du prorata.

### Lois à relire avant le lot

### L34 · Charges
- **S077** · CGI, ann. IV, art. 28-00 A (Légifrance), et BOI-TVA-DED-30-30-50, § 90 et 100 : plafond de 73 € TTC des cadeaux, par objet et par an pour un même bénéficiaire ; ni « par nature d'article » ni une « limite légale (100 €, indexée) » ne sont dans le BOFiP lu. Règles : `charges-et-tva.md`, « Cadeaux : la ligne demande » et « Le seuil est un paramètre daté ».
- **S085** · CGI, ann. II, art. 207 (cinq et vingt ans), 208, I (délai de deux ans), 242-0 E et 242-0 G ; CIBS, L. 223-12 à L. 223-16 et L. 226-7 ; BOI-TVA-DED-30-30-20 (GPL et gaz naturel à 50 %, électricité de recharge à 100 %) ; CGI, art. 991 (taxe sur les conventions d'assurance). Règles : `charges-et-tva.md`, « carburant d'un véhicule exclu » et « Assurances (décision de Claude » ; `prorata-et-credit-de-tva.md`, « Le prorata d'une année civile » et « Chaque immobilisation d'une société mixte » ; `tva-exigible-et-regimes.md`, « Lignes de la CA3 en cours ». Aussi L35.
- **S289** · CGI, ann. IV, art. 6 B, et BOI-BAREME-000001 : barème kilométrique de l'année et majoration de 20 % des véhicules 100 % électriques. Règle : `outillage.md`, « Ils tiennent aussi le barème kilométrique ».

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
- `GardeDesFonctions` · garde · pris à societe/fonctions-et-options
- `ReglerLesTypesHabituelsAction` · action · pris à societe/identite
- `TvaDeLaPeriode` · lecture · pris à societe/tva
- `GenererLesEcritures` · action · pris à societe/ecritures
- `CreerUneImmobilisationAction` · action · pris à societe/immobilisations
- `EnregistrerJeton` · action · pris à commun/demandes-repetees
- `InscrireAuJournal` · action · pris à commun/emails-audit-et-fichiers
- `AvertirParLaCloche` · action · pris à commun/cloche
- `sans_casse_ni_accents` · fonction de la base · pris à commun/tables-de-la-base
- `forme_compacte` · fonction de la base · pris à commun/tables-de-la-base

### Champs des écrans

`charges.donnees-3.md` : champs et leur index ; détail des sections 1, 8 et 9.

## 5. Droits

`charges.ecrans.md`, « Droits ».

## 6. Code existant repris

`charges.ecrans-2.md`, « Code existant repris ».

## 7. Tests

`charges.ecrans-2.md`, « Tests » ; tests de chaque table dans sa fiche.

## 8. Lot

L34 (charges, types, pièces, `fichiers_en_controle_societe` (L79 dans `cahier/5`), état) après L28, L17 et les tables de `commun/isolation`, `commun/demandes-repetees`, `commun/emails-audit-et-fichiers`, `societe/fonctions-et-options`, `societe/abonnement`, `societe/fournisseurs`, avant L35 ; puis L100 (véhicules, trajets), L40 (« Importer en charge »), L79 (pièce en plusieurs fichiers). `charges` après `fournisseurs`.

## 9. Points ouverts

Détail et citations : `charges.donnees-3.md`, « Détail des points ouverts ».

- Question : 1. mois et fenêtres sans serveur ; option a : lecture seule.
- Question : 2. seuil des cadeaux au BOFiP ; option a : la règle, source relue avant L34.
- Question : 3. vendeur borné à ses notes hors de la base ; option a : politique.
- Question : 4. « Corriger » un avoir validé ; option a : nature `extourne_avoir`.
- Question : 5. doublon et charge extournée ; option a : charge extournée écartée.
- Question : 6. TTC d'une ligne autoliquidée ; option a : HT + TVA due.
- Question : 7. gestes du cabinet absents de `isolation-cabinets.md` ; option a : verrou du lien.
- Question : 8. note de frais de « Toute la société » ; option a : dans un établissement.
- Question : 9. charges de la société d'un cabinet ; option a : notes de frais et trajets seuls.
- Trou : 1. barème kilométrique sans table ; proposition : `baremes_kilometriques`.
- Trou : 2. types de PILIQI datés et leur compte sans table ; proposition : `types_de_charge_piliqi`.
- Trou : 3. TVA collectée des cadeaux déjà déduits sans table ; proposition : `tva_collectee_des_cadeaux`.
- Trou : 4. facture reçue « À attribuer » sans table ; proposition : `factures_recues`.
- Trou : 5. écritures et immobilisations de la société sans table de son niveau ; proposition : `ecritures_de_la_societe`, `immobilisations_de_la_societe`.
- Trou : 6. « dirigeant non salarié » sans colonne ; proposition : `users.dirigeant_non_salarie`.
- Trou : 7. prorata de l'année sans table ; proposition : `prorata_deduction`.
- Trou : 8. noms demandés absents du registre ; proposition : `charges.noms.tsv`.
- Trou : 9. politiques du lien, du dossier et de l'équipe, clé de la case ; proposition : chaque partie propriétaire (D3).
- Trou : 10. `piliqi.societe_id`, `piliqi.etablissements_ecriture` sans règle ; proposition : les nommer (D1).
- Trou : 11. `paths` sans actions ni `Filament/App`, `Filament/Cabinet` ; proposition : les ajouter.
- Trou : 12. zone « La pièce » d'une charge enregistrée sans écran (H1) ; proposition : dans « Écrire les chiffres », image à faire accepter.
