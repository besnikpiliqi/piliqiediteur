---
paths:
  - "app/Domain/Comptabilite/**/CompteBancaireSociete*"
  - "app/Domain/Comptabilite/**/ReleveBancaire*"
  - "app/Domain/Comptabilite/**/OperationBancaire*"
  - "app/Domain/Comptabilite/**/AffectationOperation*"
  - "app/Domain/Comptabilite/**/RemboursementARapprocher*"
  - "app/Domain/Comptabilite/**/EtatDeRapprochement*"
  - "app/Filament/Societe/**/Banque*"
  - "tests/**/BanqueSociete*"
  - "database/migrations/*_create_comptes_bancaires_societe_table.php"
  - "database/migrations/*_create_operations_bancaires_table.php"
  - "database/migrations/*_create_rapprochements_bancaires_table.php"
  - "database/migrations/*_create_releves_bancaires_table.php"
---

# Banque

Banque de la société : relevés importés, opérations et leur affectation (facture, charge, CA3, versement du prestataire de paiement, remboursement), compte d'attente, remboursements à rapprocher, état de rapprochement ; les règles du bloc « Banque » sont dans commun/banque-et-rapprochement. L'onglet « Banque » du dossier, état « Tenue dans PILIQI » compris, est cabinet/banque.

## Boutons qui l’ouvrent

- « Banque » (entrée de menu) : Propriétaire et administrateur de tous les établissements

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Affecter | E23.7, F16.12, N11.1, N11.7, N23.10, N23.7 | Affecte l’opération à ses parts (facture, charge, achat, CA3, versement, remboursement), avec son écriture et son lettrage. | `operations_bancaires`, `comptes_bancaires_societe`, `paiements`, `versements_prestataire`, `factures_achat`, `totaux_a_payer`, `lettrages`, `lignes_lettrage`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer` | CCB34, CCB36, CCB37, CCB38 |
| Contre-passer l’affectation | E23.7, F16.12, N11.1, N11.7, N23.10, N23.7 | Défait l’affectation : extourne son écriture, annule le lettrage et remet à son état d’avant ce qu’elle avait baissé ou confirmé. | `operations_bancaires`, `paiements`, `versements_prestataire`, `factures_achat`, `totaux_a_payer`, `lettrages`, `lignes_lettrage`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer` | CCB38, CCB43, CPT27 |
| Mettre en attente | E23.7, F16.12 | Met l’opération au compte d’attente `4711`, avec un motif écrit. | `operations_bancaires`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer` | CCB40 |
| Importer | N10.5 | Enregistre le relevé et ses opérations, une fois le fichier contrôlé ; un relevé déjà importé est refusé. | `comptes_bancaires_societe`, `releves_bancaires`, `operations_bancaires`, `fichiers_en_controle_societe` | CCB35, EAF91 |
| Partager | N10.5 | La fenêtre ouvre au cabinet les comptes et les relevés en lecture seule. | `autorisations_cabinet` | CCB39, ISS51 |
| Arrêter l’état au 02/12 | N11.7 | Arrête l’état de rapprochement à la date de fin du relevé, avec son écart expliqué et le nom de qui l’arrête. | `rapprochements_bancaires` | CCB42 |
| Enregistrer la règle | N11.24 | Crée ou change une règle d’affectation de la société, dans une nouvelle version. | `regles_affectation` | CCB72, MET27 |
| Monter | N11.24 | Fait monter la règle d’un rang. | `regles_affectation` | CCB72, MET20 |
| Descendre | N11.24 | Fait descendre la règle d’un rang. | `regles_affectation` | CCB72, MET20 |
| Désactiver (règle) | N11.24 | Retire la règle des propositions, sans la supprimer. | `regles_affectation` | CCB72, MET18 |
| Réactiver (règle) | N11.24 | Remet la règle dans les propositions. | `regles_affectation` | CCB72, MET18 |
| Valider (proposition) | N11.7 | Valide le compte proposé par une règle : crée l’écriture de l’opération. | `operations_bancaires`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer` | CCB72, MET30 |

### Sans effet

- Partager avec mon cabinet
- Importer un relevé
- Règles d’affectation
- Nouvelle règle
- Changer
- Télécharger
- Ajouter une part
- Partager avec mon expert-comptable

## Tâches

- `rapprochements_bancaires` : l’état arrêté s’écrit par « Arrêter l’état » de l’onglet « Banque » du dossier (cabinet/banque). (CCB42)

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E10.7 | `images-module-1d/images-module-10-E10.7-banque-du-cabinet-aucun-releve`, `images-module-1d/images-module-10-E10.7-banque-du-cabinet-non-partagee`, `images-module-1d/images-module-10-E10.7-banque-du-cabinet-plusieurs-comptes` | Banque ; Opérations ; Banque de la société ; Opérations de novembre et décembre |
| E23.7 | `images-module-1d/images-module-23-E23.7-affecter-versement-du-prestataire-attente`, `images-module-1d/images-module-23-E23.7-affecter-versement-du-prestataire-charge`, `images-module-1d/images-module-23-E23.7-affecter-versement-du-prestataire-choix`, `images-module-1d/images-module-23-E23.7-banque-versements-du-prestataire` | Banque de la société ; Comptes ; Relevés importés ; Opérations ; Remboursements à rapprocher ; Versements de Stripe à affecter ; Paiements en ligne pas encore versés |
| F10.6 | `images-module-10/F10.6-banque-releves-importes` | Banque ; Opérations de novembre et décembre |
| F16.12 | `images-module-16/F16.12-affecter-mettre-en-attente` | Banque de la société ; Comptes ; Relevés importés ; Opérations ; Remboursements à rapprocher |
| N10.5 | `images-module-10/N10.5-banque-aucun-releve`, `images-module-10/N10.5-banque-comptes-et-operations`, `images-module-10/N10.5-banque-sans-cabinet`, `images-module-10/N10.5-fichier-illisible`, `images-module-10/N10.5-importer-un-releve`, `images-module-10/N10.5-operations-ecartees`, `images-module-10/N10.5-partager-avec-mon-cabinet`, `images-module-10/N10.5-releve-deja-importe` | Banque de la société ; Relevés importés ; Comptes ; Opérations |
| N11.1 | `images-module-11/N11.1-fenetre-contre-passer-l-affectation-expert-comptable` | SAS Mobile Express ; Banque de la société ; Comptes ; Relevés importés ; Opérations ; Remboursements à rapprocher |
| N11.24 | `images-module-1d/images-module-11-N11.24-regles-de-banque`, `images-module-1d/images-module-11-N11.24-fenetre-nouvelle-regle` | Règles d’affectation ; Les règles de la société ; Nouvelle règle d’affectation |
| N11.7 | `images-module-11/N11.7-affecter-a-classer`, `images-module-11/N11.7-affecter-parts-differentes`, `images-module-11/N11.7-affecter-un-remboursement`, `images-module-11/N11.7-affecter-une-operation`, `images-module-11/N11.7-aucune-banque`, `images-module-1d/images-module-11-N11.7-banque-arreter-l-etat-de-rapprochement`, `images-module-1d/images-module-11-N11.7-banque-lecture-seule`, `images-module-11/N11.7-banque-operations-a-affecter`, `images-module-11/N11.7-contre-passer-l-affectation`, `images-module-11/N11.7-fichier-liste-operations-banque-societe-telechar`, `images-module-11/N11.7-liste-remboursements-rapprocher-apres-affectatio`, `images-module-11/N11.7-remboursements-a-rapprocher`, `images-module-1c/images-module-11-N11.7-banque-lecture-seule` | Banque de la société ; Comptes ; Relevés importés ; Opérations ; Remboursements à rapprocher ; État de rapprochement |
| N23.10 | `images-module-23/N23.10-banque-versement-du-compte-de-la-societe` | Banque de la société ; Versements de Stripe à affecter ; Paiements en ligne pas encore versés ; Comptes ; Relevés importés ; Opérations ; Remboursements à rapprocher |
| N23.7 | `images-module-23/N23.7-banque-societe-apres-affectation-versement-strip` | Banque de la société ; Comptes ; Relevés importés ; Opérations ; Remboursements à rapprocher |

## Boutons qui ouvrent

- « Afficher plus » (E10.7)
- « Autres gestes » (E23.7)
- « i » (E23.7)
- « Banque » (N11.1)
- « Nouvelle règle » (N11.24) : N11.24 · Nouvelle règle d’affectation

## Mène à

- `cabinet/banque` : « Annuler », « Contre-passer l’affectation », « Fermer »
- `cabinet/comptes` : « Comptes »
- `cabinet/conseil-et-is` : « Conseil et IS »
- `cabinet/controles` : « Contrôles »
- `cabinet/dossiers` : « Dossiers »
- `cabinet/echanges` : « Échanges »
- `cabinet/fiche` : « Fiche »
- `cabinet/mission` : « Mission »
- `cabinet/pieces` : « Pièces »
- `cabinet/synthese` : « Synthèse »
- `cabinet/ventes-et-achats` : « Ventes et achats »
- `etablissement/avoirs` : « AV-MTR-2027-000014 », « AV-PAR-2027-000021 », « AV-VIN-2027-000007 »
- `etablissement/factures-d-achat` : « ACH-MTR-2027-000098 », « ACH-PAR-2027-000098 »
- `societe/charges` : « Charges »
- `societe/ecritures` : « Écritures »
- `societe/fichier-des-ecritures` : « Télécharger »
- `societe/tva` : « TVA »

## Tables

- `comptes_bancaires_societe` : un compte bancaire de la société, dont elle importe les relevés, avec son compte du plan dès qu'une opération s'y affecte.
- `operations_bancaires` : une opération d'un relevé importé, son affectation ou sa mise en attente, et son classement dans « Recettes et dépenses ».
- `rapprochements_bancaires` : un état de rapprochement arrêté d'un compte bancaire, à la date de fin d'un relevé.
- `releves_bancaires` : un relevé importé d'un compte bancaire, avec son fichier ; un relevé importé pour « Recettes et dépenses » ne nourrit ni la banque ni le rapprochement.

## Lot

- L37, L82, L103

## Fichiers communs

- `commun/isolation`, `commun/isolation-espace-de-la-societe`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/demandes-repetees`, `commun/isolation-cabinets`, `commun/ecritures-comptables`, `commun/banque-et-rapprochement`, `commun/lien-de-paiement`, `commun/organisation`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

### Intégrations et paiement en ligne · Lectures permises hors portée

- [IPL66] Dans l'espace de la société, à « Banque », pour qui y affecte une opération : les versements du prestataire à affecter et les paiements en ligne pas encore versés des seuls établissements de sa portée (établissement, date, référence, montants), sans le client ni la facture (décision de Claude).
- [IPL68] Dans l'espace de la société, à « Banque », un versement du compte de la société, avec ses paiements établissement par établissement, seulement pour qui a accès à tous les établissements dont il porte des paiements (décision de Claude, option recommandée).
