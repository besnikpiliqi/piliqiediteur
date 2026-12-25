---
paths:
  - "app/Domain/Facturation/**/*{Location,DepotGarantie}*"
  - "app/Filament/App/**/*{Location,DepotGarantie}*"
  - "app/Policies/*{Location,DepotGarantie}*"
  - "tests/**/*{Location,DepotGarantie}*"
  - "database/migrations/*_create_contrats_location_table.php"
---

# Contrats de location

Contrats de location d’un établissement « Location » : contrat et son PDF, loyers préparés en brouillon, dépôts de garantie reçus, gardés ou rendus, reçu d’indemnité.

## Boutons qui l’ouvrent

- « Contrats de location » (entrée de menu) : Menus de la maquette : responsable. Accès : établissement qui a coché « Location » ; selon les autorisations d’établissement cochées (« Comptes et équipe »).

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Clore le contrat | C8.1, N8.8, N8.9 | La confirmation clôt le contrat. | `contrats_location` | `HCL113`, `TDB41` |
| Rendre | C8.1, N8.8, N8.9 | Note le dépôt rendu au client, dans son mode. | `paiements`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `contrats_location`, `totaux_encaissements_jour`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `totaux_pieces_jour`, `clotures_caisse_personnelles_paiements` | `PAI82`, `PAI83` |
| Émettre la sélection (1) | N8.7 | Émet chaque facture de loyer cochée, numérotée et signée. | `factures`, `lignes_facture`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_ventes_jour`, `totaux_ventes_taux_jour`, `totaux_clients_jour`, `totaux_produits_jour`, `totaux_factures_jour`, `totaux_a_encaisser`, `totaux_micro_jour`, `totaux_ventes_union_mois`, `repartitions_encaissements`, `mouvements_stock`, `produits`, `totaux_stock_jour`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `transmissions_pdp`, `totaux_pieces_jour`, `totaux_depots_jour`, `clotures_caisse_personnelles_paiements`, `recus_paiement` | `HCL115` |
| Enregistrer le brouillon | N8.8 | Enregistre le contrat en brouillon, sans numéro. | `contrats_location` | `HCL113` |
| Garder | C8.1, N8.9 | Garde une part du dépôt, avec son motif : indemnité avec son reçu pour un dommage, ou paiement d’une facture restée due. | `paiements`, `recus_paiement`, `lignes_recu_paiement`, `sequences_documents`, `paiement_allocations`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `contrats_location`, `totaux_encaissements_jour`, `totaux_a_encaisser`, `repartitions_encaissements`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `totaux_pieces_jour`, `clotures_caisse_personnelles_paiements`, `factures`, `totaux_ventes_taux_jour`, `liens_paiement`, `totaux_micro_jour` | `PAI84`, `PAI85`, `PAI86` |
| Recevoir | N8.9 | Note le dépôt de garantie reçu et, pour la part taxable, un acompte du contrat avec son reçu. | `paiements`, `recus_paiement`, `lignes_recu_paiement`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `contrats_location`, `totaux_encaissements_jour`, `repartitions_encaissements`, `totaux_micro_jour`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `totaux_pieces_jour`, `clotures_caisse_personnelles_paiements`, `totaux_ventes_taux_jour`, `factures`, `lignes_facture`, `paiement_allocations`, `transmissions_pdp` | `PAI83`, `HCL109` |
| Envoyer | N8.8 | Envoie au client le contrat et son lien de réponse. | `contrats_location`, `envois_documents` | HCL114 |
| Noter la signature | N8.8 | Note le jour de la signature sur papier : le contrat devient signé et prend son numéro de la série « CTR ». | `contrats_location`, `sequences_documents` | HCL113, HCL114 |

### Sans effet

- Recevoir le dépôt
- Garder une part
- Exporter la liste
- Noter la signature sur papier

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| C8.1 | `images-module-08/C8.1-garder-une-part-perte-ou-destruction`, `images-module-08/C8.1-garder-une-part-remise-en-etat` | Contrat CTR-LOR-2027-000012 ; Contrat ; Dépôt de garantie ; Factures du contrat |
| N8.7 | `images-module-08/N8.7-contrats-de-location`, `images-module-08/N8.7-contrats-de-location-depot-a-rendre`, `images-module-08/N8.7-contrats-de-location-lecture-seule`, `images-module-08/N8.7-contrats-de-location-vide`, `images-module-08/N8.7-liste-emettre-brouillons-factures-etablissement`, `images-module-08/N8.7-liste-emettre-brouillons-factures-etablissement-apres` | Contrats de location ; À émettre |
| N8.8 | `images-module-08/N8.8-apercu-pdf-contrat-location`, `images-module-08/N8.8-contrat-de-location`, `images-module-08/N8.8-contrat-de-location-depot-a-rendre`, `images-module-08/N8.8-contrat-de-location-lecture-seule`, `images-module-1d/images-module-08-N8.8-contrat-envoyer-le-lien`, `images-module-1d/images-module-08-N8.8-contrat-noter-la-signature-sur-papier`, `images-module-08/N8.8-nouveau-contrat`, `images-module-08/N8.8-nouveau-contrat-moyen-de-transport-refus` | Contrat CTR-LOR-2027-000014 ; Contrat ; Dépôt de garantie ; Factures du contrat ; Contrat CTR-LOR-2027-000012 ; Contrat (brouillon) ; Nouveau contrat ; Le contrat |
| N8.9 | `images-module-08/N8.9-garder-une-part-au-dela-du-reste`, `images-module-08/N8.9-garder-une-part-dommage`, `images-module-08/N8.9-garder-une-part-facture-due`, `images-module-08/N8.9-recevoir-un-depot`, `images-module-08/N8.9-recevoir-un-depot-au-dela-du-prix`, `images-module-08/N8.9-recevoir-un-depot-caisse-fermee`, `images-module-08/N8.9-rendre-le-depot`, `images-module-08/N8.9-rendre-le-depot-au-dela-du-reste`, `images-module-08/N8.9-rendre-le-depot-lecture-seule` | Contrat CTR-LOR-2027-000012 ; Contrat ; Dépôt de garantie ; Factures du contrat ; Contrat CTR-LOR-2027-000011 |

## Boutons qui ouvrent

- « Contrats de location » (C8.1) : N8.7 · Contrats de location
- « Contrat (PDF) » (C8.1) : N8.8 · Aperçu du PDF · contrat de location · PILIQI
- « Ouvrir la liste « À émettre » » (C8.1) : N8.7 · Contrats de location · à émettre · PILIQI
- « À émettre (1) » (N8.7) : N8.7 · Contrats de location · à émettre · PILIQI
- « Nouveau contrat » (N8.7) : N8.8 · Nouveau contrat de location
- « Autres gestes » (N8.7)
- « Aperçu » (N8.8) : N8.8 · Aperçu du PDF · contrat de location · PILIQI
- « i » (N8.9)

## Tables

- `contrats_location` : contrat de location d'un bien à un client, de son brouillon à sa clôture, avec le dépôt de garantie encore détenu.

## Lot

- L33

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/outillage`, `commun/organisation`, `commun/documents-de-vente`, `commun/calcul-des-ventes`, `commun/tva-sur-la-marge`, `commun/ventes-hors-de-france`, `commun/versions-des-regles-fiscales`, `commun/demandes-repetees`, `commun/encaissements`, `commun/journee-de-caisse`, `commun/lecture-seule-et-fermeture`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

### Hébergement, chantiers et location

- [HCL101] Location (établissement « Location ») :
  - [HCL102] Dépôts de garantie (établissement « Location ») : reçus et rendus, ni vente ni paiement d'une facture, hors chiffre d'affaires et hors TVA (voir « Paiements et avoirs, demandes répétées ») ; la part gardée l'est avec son motif :
    - [HCL103] pour un dommage au bien loué, c'est une indemnité, hors du champ de la TVA : elle reçoit un reçu d'indemnité numéroté, dans sa propre série par établissement et par année, sans TVA, hors chiffre d'affaires ;
    - [HCL104] pour régler une facture restée due du même client (loyer, frais), c'est un paiement de cette facture, du mode « Dépôt de garantie », imputé sur elle, dont la TVA est exigible ce jour-là, comme celle de tout encaissement ;
    - [HCL105] le reste se rend ;
    - [HCL106] exemple : dépôt de 500,00 €, loyer impayé de 120,00 € TTC à 20 %, rayure réparée pour 80,00 € : 120,00 € réglés par le dépôt (TVA 20,00 € exigible ce jour-là), 80,00 € d'indemnité sans TVA, 300,00 € rendus.
  - [HCL107] Le reçu d'indemnité d'un dépôt de garantie gardé pour un dommage (voir « Dépôts de garantie » ci-dessus) a sa propre série, par établissement et par année, continue et sans trou ; il porte le contrat, le client, le motif, le montant et « Indemnité, hors du champ de la TVA », et n'est ni une facture ni un reçu de paiement.
  - [HCL108] Dépôt, empreinte et moyen de transport (décision de Claude) :
    - [HCL109] « Recevoir un dépôt » propose le dépôt prévu au contrat et une part « taxable dès l'encaissement », nulle d'office : la part d'un versement qui dépasse ce que couvrent les risques du contrat n'est pas un dépôt (BOI-TVA-BASE-10-10-10, § 20) ; elle se reçoit comme un acompte du contrat, avec sa TVA (voir « Prix et TVA des ventes », « Acomptes ») ; un dépôt plus grand que le prix TTC du contrat avertit, sans refuser : « Ce dépôt dépasse le prix de la location : la part excédentaire est taxable dès l'encaissement. »
    - [HCL110] Une empreinte de carte bancaire n'encaisse rien : elle ne s'enregistre pas, ce que dit l'aide ; seul un débit réel se note, comme dépôt reçu ou comme paiement.
    - [HCL111] Le contrat porte la case « Moyen de transport » et sa durée : la location longue d'un moyen de transport à un client établi hors de France est refusée (voir « Territoires et ventes hors de France »), et la location avec option d'achat n'est pas gérée (voir « Société et établissements », « Limites connues »).
  - [HCL112] Contrat de location (décision de Claude, option recommandée) :
    - [HCL113] Le contrat porte l'objet loué, la durée, le prix, la périodicité des loyers, le dépôt et les conditions de restitution ; il prend à sa signature un numéro de la série « CTR », par établissement et par année (voir « Documents de vente », « Numérotation »).
    - [HCL114] Il s'imprime en PDF, se signe sur papier ou s'accepte par le lien de réponse d'un devis (voir « Devis », « Devis, états »), valable jusqu'à la réponse du client, un nouvel envoi ou son retrait ; l'accepter en ligne vaut signature (décision de Claude).
    - [HCL115] À chaque échéance, une tâche planifiée prépare en brouillon, dans l'établissement du contrat, la facture du loyer ; la liste « À émettre » de l'établissement les émet d'un geste, chacune avec son jeton ; aucune facture de loyer ne s'émet sans ce geste.

### Paiements et avoirs, demandes répétées

- Paiements et avoirs (PAI14) :
  - [PAI81] Dépôts de garantie (établissement « Location » ; part gardée pour une facture : paiement taxable, comme l'impose la loi) :
    - [PAI82] Un dépôt reçu ou rendu n'est ni une vente ni un paiement (voir « Hébergement, chantiers et location », « Location ») : il ne s'impute sur aucune facture et ne compte dans aucun encaissement des factures, hors sa part gardée pour régler une facture (ci-dessous).
    - [PAI83] Il désigne son contrat de location et son client ; il se reçoit et se rend, en un mode de règlement, par un compte autorisé à encaisser dans l'établissement, dans sa caisse ouverte, qui le compte à part (voir « Caisse et clôtures ») ; un dépôt rendu en espèces sort de cette caisse, et jamais plus n'est rendu que ce qui a été reçu.
    - [PAI84] La part gardée l'est avec son motif, par un compte autorisé à encaisser, jamais au-delà de ce qui reste du dépôt :
      - [PAI85] pour un dommage au bien loué, une indemnité hors du champ de la TVA, avec son reçu d'indemnité numéroté (voir « Hébergement, chantiers et location », « Location ») ;
      - [PAI86] pour régler une facture restée due du même client (loyer, frais), un paiement de cette facture, du mode « Dépôt de garantie », imputé sur elle, jamais en espèces, dont la TVA est exigible ce jour-là ;
      - [PAI87] le reste se rend (voir l'exemple de « Hébergement, chantiers et location », « Dépôts de garantie »).
    - [PAI88] Chaque geste porte le jeton du dépôt gardé et s'inscrit au journal d'audit.
    - [PAI89] Un dépôt enregistré par erreur se corrige par une contre-passation liée, comme un paiement.
    - [PAI90] La part d'un versement qui dépasse les risques couverts se reçoit comme un acompte du contrat, avec sa TVA, et une empreinte de carte bancaire ne s'enregistre jamais : seul un débit réel est un dépôt ou un paiement (voir « Hébergement, chantiers et location », « Location ») (décision de Claude).
