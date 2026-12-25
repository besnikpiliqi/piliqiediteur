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

# Charges : règles, suite

Suite de `societe/charges`.

## Règles

### Charges et TVA (suite)

- Charges et TVA (CHT12) :
  - [CHT81] Société mixte (prorata de déduction), report du crédit de TVA et crédit de TVA de départ : voir « Prorata et crédit de TVA ».
  - [CHT82] Message de la TVA, page « TVA » et déclaration de TVA (CA3) : voir « Déclaration de TVA ».
  - [CHT83] Tableau de bord et page des charges
    - [CHT84] Au tableau de bord, la carte de la TVA montre la réelle ; sa bulle « i » ajoute « Avec les charges à valider » (voir « Tableau de bord », « Graphiques du tableau de bord ») ; son graphique ajoute la TVA déductible des charges et l'estimation en pointillés, pour qui voit les charges ; sinon ils gardent le calcul des ventes et des achats et disent « sans les charges ».
    - [CHT85] La TVA à payer ne se montre qu'à qui voit la TVA de la société : le propriétaire, l'administrateur de tous les établissements et le comptable qui la voit (voir « Déclaration de TVA », « Page « TVA » ») (comptable : décision de Claude) ; les autres comptes ne voient que la TVA déductible de leurs seules charges, avec « La TVA déductible de vos seules charges. La TVA à payer de la société est réservée au propriétaire et aux administrateurs de toute la société. »
    - [CHT86] Chaque TVA ne compte que les charges des établissements qu'elle compte, et celles de « Toute la société » seulement quand elle compte tous les établissements de la personne situés dans un territoire de la TVA, sinon elle le dit.
    - [CHT87] La page des charges montre aussi, sous sa liste, la TVA du mois choisi (collectée, déductible des achats et des charges validées, à payer réelle et estimée, puis le report du crédit de sa période) pour ce qu'elle montre, ou, pour qui ne voit pas la TVA de la société, la TVA déductible de ses seules charges, et un lien vers la page TVA.
  - [CHT88] Téléchargement de l'état des charges
    - [CHT89] Un bouton « Télécharger », à droite des filtres de la page des charges, donne l'état des charges (modèle E3) en PDF ou en Excel, avec les filtres de la page et seulement les charges qu'elle montre à la personne, lues par les mêmes requêtes.
    - [CHT90] PDF, A4 à l'horizontale : le tableau « type de charge × mois » avec la pastille colorée et le TTC de chaque case, la liste des charges de la vue, la TVA de chaque mois telle que la page la compte, avec le report du crédit quand elle le montre, et la mention « document de travail, n'est pas une déclaration de TVA ».
    - [CHT91] Excel, trois feuilles (tableau, liste des charges, TVA par mois) : montants en vrais nombres, aucune formule, un texte qui commencerait comme une formule précédé d'une apostrophe.
    - [CHT92] Il se sert en pièce jointe et s'inscrit au journal d'audit de la société (période, vue, établissement, format, jamais son contenu).
    - [CHT93] Le droit est celui de voir la page, sans l'autorisation « télécharger les documents par période », puisqu'il ne contient aucun document.
- [CHT94] Les charges, leur tableau, leurs exports, les notes de frais, les indemnités kilométriques et « Importer en charge » sont dans la fonction « Charges » (voir « Abonnements, forfait et fonctions ») ; le propriétaire valide tant qu'aucun comptable ne valide les charges de la société (ci-dessus, « Le propriétaire ne valide que quand ») ; avec « Votre comptable », un cabinet lié ou un expert-comptable déclaré qui a « Charges : voir, ajouter, saisir et valider » valide seul, sauf un cabinet lié qui n'est pas actif ou sans signataire valable, qui ne compte pas comme comptable qui valide (décision de Claude, option recommandée).
- [CHT95] Assurances (décision de Claude, option recommandée) : une prime d'assurance se propose sans TVA, les opérations d'assurance et de réassurance étant exonérées (CGI, art. 261 C, 2° ; BOI-TVA-CHAMP-30-10-70 ; article du CIBS relu au lot qui le code) ; la taxe sur les conventions d'assurance que porte la pièce (CGI, art. 991) n'est pas une TVA et reste dans le montant de la ligne. Une ligne sans TVA ou à 0 % n'est jamais « mixte » et n'entre dans aucune régularisation du prorata.

### Lois à relire avant leur lot · [LOI108] L34 · Charges

- [LOI110] **S077** · CGI, ann. IV, art. 28-00 A (Légifrance), et BOI-TVA-DED-30-30-50, § 90 et 100 : plafond de 73 € TTC des cadeaux, par objet et par an pour un même bénéficiaire ; ni « par nature d'article » ni une « limite légale (100 €, indexée) » ne sont dans le BOFiP lu. Règles : « Charges et TVA », « Cadeaux : la ligne demande » et « Le seuil est un paramètre daté ».
- [LOI111] **S085** · CGI, ann. II, art. 207 (cinq et vingt ans), 208, I (délai de deux ans), 242-0 E et 242-0 G ; CIBS, L. 223-12 à L. 223-16 et L. 226-7 ; BOI-TVA-DED-30-30-20 (GPL et gaz naturel à 50 %, électricité de recharge à 100 %) ; CGI, art. 991 (taxe sur les conventions d'assurance). Règles : « Charges et TVA », « carburant d'un véhicule exclu » et « Assurances (décision de Claude » ; « Prorata et crédit de TVA », « Le prorata d'une année civile » et « Chaque immobilisation d'une société mixte » ; « TVA exigible et régimes de TVA », « Lignes de la CA3 en cours ». Aussi L35.
- [LOI112] **S289** · CGI, ann. IV, art. 6 B, et BOI-BAREME-000001 : barème kilométrique de l'année et majoration de 20 % des véhicules 100 % électriques. Règle : « Outillage », « Ils tiennent aussi le barème kilométrique ».

### Facture électronique (SUPER PDP)

- [FEL124] « Importer en charge » vient avec la fonction « Charges » (voir « Abonnements, forfait et fonctions ») ; sans elle, une facture reçue de frais se range, se lit et se télécharge, sans import.
