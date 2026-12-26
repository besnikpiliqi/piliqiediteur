---
paths:
  - "app/Domain/Comptabilite/**/SaisieEcriture*"
  - "app/Domain/Comptabilite/**/Brouillard*"
  - "app/Domain/Comptabilite/**/LivreJournal*"
  - "app/Filament/Societe/**/Ecritures*"
  - "app/Filament/Societe/**/LivreJournal*"
  - "tests/**/EcrituresSociete*"
  - "tests/**/LivreJournal*"
  - "database/migrations/*_create_ecritures_table.php"
  - "database/migrations/*_create_imports_ecritures_table.php"
  - "database/migrations/*_create_lignes_ecriture_table.php"
  - "database/migrations/*_create_periodes_comptables_table.php"
  - "database/migrations/*_create_pieces_internes_table.php"
  - "database/migrations/*_create_soldes_comptes_jour_table.php"
---

# Écritures

Écritures de la société : liste par journal et par mois, saisie au brouillard, pièce, validation, suppression d'un brouillard, modèles d'écritures, aperçu du livre-journal en PDF et livre-journal des recettes et des dépenses d'un BNC ; c'est aussi la page d'arrivée de l'onglet « Comptabilité » du dossier en « Tenue dans PILIQI ». Les règles des écritures sont dans commun/ecritures-comptables, qui ne tient aucune table ; la partie tient les écritures, leurs lignes et les soldes de la société ; les gestes du dossier sur ces écritures sont aussi à cabinet/ecritures.

## Boutons qui l’ouvrent

- « Écritures » (entrée de menu) : Propriétaire et administrateur de tous les établissements ; saisie et validation pour qui tient la comptabilité de la société (« Tenue dans PILIQI »)
- « Comptabilité (onglet du dossier en « Tenue dans PILIQI », espace du cabinet) » (onglet du dossier) : Équipe du dossier qui tient la comptabilité de la société : l’onglet ouvre d’abord « Écritures » ; ses autres sous-onglets sont les boutons de societe/lettrage, societe/grand-livre-et-balance, societe/immobilisations, societe/cloture-de-l-exercice et societe/fichier-des-ecritures
- « Écritures (sous-onglet de « Comptabilité » du dossier en « Tenue dans PILIQI ») » (onglet du dossier) : Équipe du dossier qui tient la comptabilité de la société ; les gestes du dossier sur ces écritures sont aussi à cabinet/ecritures
- « Livre-journal des recettes et des dépenses (BNC à la déclaration contrôlée) » (page hors menu) : Qui tient la comptabilité

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Produire le FEC | F16.16, N13.4, N17.12 | La fenêtre, avec la double authentification, produit le FEC de l’exercice clos et le garde. | `fec_generes` | CPT14, CPT72, CPT75, CPT76 |
| Figer novembre | F16.16, F16.8, N11.17, N11.2, N11.3, N13.4, N17.12 | Fige le mois : il ne reçoit plus d’écriture, hors l’inventaire et l’ouverture. | `periodes_comptables`, `controles_societe` | CPT33, CCB47 |
| Enregistrer au brouillard | F16.8, N11.3, N17.12 | Enregistre l’écriture au brouillard, même incomplète, avec sa pièce. | `ecritures`, `lignes_ecriture`, `pieces_internes`, `fichiers_en_controle_societe`, `pieces_deposees` | CPT27, CPT29, CPT30 |
| Valider | F16.8, N11.2, N11.3 | Valide l’écriture : elle prend son numéro et ne change plus. | `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `pieces_internes`, `pieces_deposees` | CPT27, CPT30, CPT31, CPT32, CPT34 |
| Supprimer | N11.2 | La confirmation efface un brouillard avec ses lignes. | `ecritures`, `lignes_ecriture` | CPT27 |
| Supprimer le brouillard | N11.2 | Efface le brouillard avec ses lignes. | `ecritures`, `lignes_ecriture` | CPT27 |
| Extourner | N11.2 | Crée l’écriture d’extourne, liée à l’écriture validée, qui ne change pas. | `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer` | CPT25, CPT27 |
| Ouvrir ce compte | N11.3 | La fenêtre ouvre une subdivision du plan de la société depuis une écriture. | `comptes` | CCB56, CCB57, CCB61 |
| Enregistrer le modèle | N11.23 | Crée ou change un modèle d’écriture de la société, dans une nouvelle version. | `modeles_ecriture` | CPT81, MET23 |
| Désactiver (modèle) | N11.23 | Retire le modèle des choix, sans le supprimer. | `modeles_ecriture` | CPT81, MET18 |
| Réactiver (modèle) | N11.23 | Remet le modèle dans les choix. | `modeles_ecriture` | CPT81, MET18 |
| Créer le brouillard | N11.23 | Crée le brouillard d’après le modèle choisi. | `ecritures`, `lignes_ecriture`, `comptes` | CPT81, MET24, CPT27 |

### Sans effet

- Saisir une écriture
- Depuis un modèle
- Modèles d’écritures
- Nouveau modèle
- Ajouter une ligne
- Retirer (ligne)
- Utiliser
- Changer
- Affecter une opération
- Télécharger le livre-journal
- Télécharger (tableur)
- Télécharger (PDF)
- Modifier

## Tâches

- `imports_ecritures` : le fichier d’un bilan d’ouverture, importé à « Bilan d’ouverture » (societe/tenue-de-l-exercice). (CCB25)

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| F16.16 | `images-module-16/F16.16-comptabilite-tenue-dans-piliqi`, `images-module-17/F17.12-F16.16-comptabilite-tenue-dans-piliqi` | SAS Lebrun Mobile ; Écritures |
| F16.8 | `images-module-16/F16.8-saisie-desequilibree`, `images-module-16/F16.8-saisie-mois-fige`, `images-module-16/F16.8-saisie-piece-a-indiquer` | Écritures ; Mois de l’exercice 2027 |
| N11.16 | `images-module-11/N11.16-apercu-pdf-livre-journal-recettes-depenses`, `images-module-11/N11.16-livre-journal-des-recettes-et-des-depenses` | Livre-journal des recettes et des dépenses ; Période ; Novembre 2027 |
| N11.17 | `images-module-11/N11.17-page-ecritures-menu-entrepreneur-individuel-bnc` | Écritures ; Mois de l’exercice 2027 |
| N11.2 | `images-module-11/N11.2-apercu-pdf-livre-journal-societe`, `images-module-11/N11.2-autre-tenue`, `images-module-11/N11.2-brouillards-a-valider`, `images-module-11/N11.2-confirmation-suppression-brouillard`, `images-module-11/N11.2-confirmation-suppression-brouillard-apres`, `images-module-11/N11.2-ecritures`, `images-module-11/N11.2-ecritures-vide`, `images-module-11/N11.2-extourner`, `images-module-11/N11.2-figer-un-mois`, `images-module-1d/images-module-11-N11.2-lecture-seule`, `images-module-11/N11.2-mois-fige-de-lui-meme`, `images-module-11/N11.2-societe-suspendue`, `images-module-1c/images-module-11-N11.2-lecture-seule` | Écritures ; Mois de l’exercice 2027 ; Brouillards de novembre ; Écritures · opérations diverses |
| N11.3 | `images-module-11/N11.3-saisie-compte-hors-plan`, `images-module-11/N11.3-saisie-compte-nouvelle-subdivision`, `images-module-11/N11.3-saisie-compte-nouvelle-subdivision-apres`, `images-module-11/N11.3-saisie-equilibree`, `images-module-11/N11.3-saisie-mois-fige`, `images-module-11/N11.3-saisie-non-equilibree`, `images-module-11/N11.3-saisie-validee`, `images-module-11/N11.3-saisie-vide` | Écritures ; Mois de l’exercice 2027 |
| N11.23 | `images-module-1d/images-module-11-N11.23-modeles-d-ecritures`, `images-module-1d/images-module-11-N11.23-ecriture-depuis-un-modele`, `images-module-1d/images-module-11-N11.23-fenetre-nouveau-modele` | Modèles d’écritures ; Les modèles de la société ; Écriture depuis un modèle ; Nouveau modèle d’écriture |
| N13.4 | `images-module-17/F17.12-N13.4-comptabilite-tenue-dans-piliqi`, `images-module-13/N13.4-comptabilite-exercice-clos`, `images-module-13/N13.4-comptabilite-lien-insuffisant`, `images-module-13/N13.4-comptabilite-tenue-dans-piliqi` | SAS Lebrun Mobile ; Écritures ; SARL Hôtel des Tilleuls |
| N17.12 | `images-module-17/N17.12-mois-novembre-fige-confirmation-etat-fige`, `images-module-17/N17.12-saisie-ecriture-formulaire-nouvelle-ecriture`, `images-module-17/N17.12-saisie-ecriture-formulaire-nouvelle-ecriture-apres` | SAS Lebrun Mobile ; Écritures |

## Boutons qui ouvrent

- « Synthèse » (F16.16)
- « Nouveau modèle » (N11.23) : N11.23 · Nouveau modèle d’écriture
- « Fiche » (F16.16)
- « Pièces » (F16.16)
- « Ventes et achats » (F16.16)
- « Charges » (F16.16)
- « Banque » (F16.16)
- « Écritures » (F16.16)
- « Contrôles » (F16.16)
- « Mission » (F16.16)
- « Échanges » (F16.16)
- « Grand livre » (F16.16)
- « Balance » (F16.16)
- « Lettrage » (F16.16)
- « Immobilisations » (F16.16)
- « Travaux d’inventaire » (F16.16)
- « Clôture de l’exercice » (F16.16)
- « Comptes annuels et liasse » (F16.16)
- « Fichier des écritures » (F16.16)
- « Tous les journaux » (F16.16)
- « VT-LYN · Ventes » (F16.16)
- « AC-LYN · Achats » (F16.16)
- « CA-ESP-LYN, CA-CB-LYN… · Caisse par mode » (F16.16)
- « CH · Charges » (F16.16)
- « BQ01 · Banque » (F16.16)
- « TV · TVA » (F16.16)
- « OD · Opérations diverses » (F16.16)
- « IN · Inventaire » (F16.16)
- « AN · À-nouveaux » (F16.16)
- « Toutes 143 » (F16.16)
- « Brouillards 1 » (F16.16)
- « Validées 141 » (F16.16)
- « Extournées 1 » (F16.16)
- « Afficher 131 de plus » (F16.16)
- « Autres gestes » (N11.2)
- « Ouvrir ce compte » (N11.3) : N11.3 · Saisie · compte ouvert · PILIQI
- « TVA » (N17.12)
- « Conseil et IS » (N17.12)

## Mène à

- `cabinet/comptes` : « Comptes », « Télécharger le livre-journal »
- `cabinet/conseil-et-is` : « Conseil et IS »
- `cabinet/dossiers` : « Dossiers »
- `cabinet/ecritures` : « Figer novembre », « Saisir une écriture »
- `cabinet/synthese` : « Synthèse »
- `etablissement/factures` : « FAC-VIN-2027-000267 »
- `etablissement/factures-d-achat` : « ACH-VIN-2027-000101 »
- `societe/banque` : « REL-BQ01-20271203 », « VIR-00083 »
- `societe/charges` : « CHG-2027-00084 »
- `societe/fichier-des-ecritures` : « Annuler », « Fermer », « Produire le FEC »
- `societe/grand-livre-et-balance` : « Télécharger le livre-journal »
- `societe/tva` : « TVA »

## Tables

- `ecritures` : une écriture de la société, au brouillard ou validée, avec son journal, sa pièce et ses auteurs ; ses lignes sont dans `lignes_ecriture`.
- `imports_ecritures` : le fichier d'un bilan d'ouverture importé, FEC de l'exercice précédent ou balance.
- `lignes_ecriture` : une ligne d'une écriture : son compte, son compte auxiliaire, son débit ou son crédit.
- `periodes_comptables` : un mois d'un exercice verrouillé pour travail ou figé ; un mois sans ligne est ouvert.
- `pieces_internes` : la pièce interne qui justifie une écriture saisie, avec son libellé et son calcul.
- `soldes_comptes_jour` : débit et crédit des lignes validées d'un jour, par compte, compte auxiliaire et journal ; écrits par une fonction de la base dans la transaction de chaque validation, et lus par le comptable par une fonction de la base.

## Lot

- L37, L102, L105

## Fichiers communs

- `commun/isolation`, `commun/isolation-espace-de-la-societe`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/demandes-repetees`, `commun/isolation-cabinets`, `commun/ecritures-comptables`, `commun/plan-de-comptes-et-editions`, `commun/organisation`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

### Comptabilité de la société

- [CPT81] Modèles d'écritures de la société (décision de l'éditeur) : sur « Modèles d'écritures », ouverte depuis « Écritures », le propriétaire qui tient la comptabilité crée, change, désactive et réactive ses modèles, et « Depuis un modèle » en fait un brouillard ; ils suivent MET18 à MET20 et MET23 à MET25, avec le plan de comptes et le journal d'audit de la société. Dans un cabinet, ce sont ceux de « Méthodes du cabinet ». L'expert-comptable de la société ne les voit pas (cabinet et comptable : décision de Claude).

### Régime micro et régime réel

- [RMR31] Régime réel, déclaration contrôlée (BNC), dans un exercice tenu dans PILIQI (décision de Claude, option recommandée) : PILIQI édite aussi, depuis les écritures validées, le livre-journal des recettes et des dépenses (CGI, art. 99) : chaque mouvement des comptes de trésorerie, dans l'ordre des dates, avec sa date, l'identité du client ou le fournisseur tels qu'écrits sur la pièce, la nature de l'opération, la forme du versement et le montant, les recettes de moins de 76 € payées en espèces au comptant regroupées par jour (BOI-BNC-DECLA-10-20, § 10 à 110) ; et le registre des immobilisations et des amortissements, tiré des fiches d'immobilisation (§ 480 à 540) ; ce sont des éditions, comme le grand livre, jamais des écritures ; sans « Comptabilité », « Recettes » de l'espace de la société dit : « Cette liste ne remplace pas votre livre-journal des recettes et des dépenses. »
