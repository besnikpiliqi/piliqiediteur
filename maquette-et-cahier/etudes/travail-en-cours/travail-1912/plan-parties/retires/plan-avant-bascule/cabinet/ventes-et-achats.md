---
paths:
  - "app/Filament/Cabinet/**/Dossier/VentesEtAchats*"
  - "app/Domain/Cabinets/**/SuiviDesPieces*"
  - "app/Domain/Cabinets/**/QuestionPiece*"
  - "tests/Feature/Cabinets/VentesEtAchats*"
  - "tests/Browser/Cabinet/VentesEtAchats*"
  - "database/migrations/*_create_questions_pieces_table.php"
  - "database/migrations/*_create_suivis_pieces_cabinet_table.php"
---

# Ventes et achats

Ventes et achats du client lié, en lecture : journaux, mois par mois, suivi des pièces, pièce ouverte, questions au client et export CSV, selon les huit cases. L'état du stock, les comptages et les casses qu'il ouvre sont à societe/stock-et-occasions. totaux_pieces_jour est une table de etablissement/factures-d-achat, écrite par les gestes du client ; la partie la lit par le lien actif (vitesse-et-tables-de-totaux.md:37-38).

## Boutons qui l’ouvrent

- « Ventes et achats » (onglet du dossier) : L'équipe du dossier (signataire, chef de mission, collaborateur comptable, assistant, consultation) et le propriétaire du cabinet, chacun selon ce que son rôle ouvre, selon les huit cases que coche le client ; chez l’expert-comptable déclaré, le comptable et ses membres, chacun selon son rôle

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Remettre à traiter | E20.10, R14.1 | Remet la pièce « À traiter », avec son motif. | `suivis_pieces_cabinet` | cabinet-hors-des-etablissements.md:29 |
| Marquer traitée | E20.10, R14.1 | Marque la pièce « Traitée ». | `suivis_pieces_cabinet` | cabinet-hors-des-etablissements.md:23, cabinet-hors-des-etablissements.md:29 |
| Préparer le ZIP du mois | R14.1, R23.1 | Prépare le ZIP des pièces du mois d’un journal. | `telechargements_documents` | cabinet-hors-des-etablissements.md:24 |
| Marquer traitées | R14.1 | Marque « Traitées » les pièces choisies. | `suivis_pieces_cabinet` | cabinet-hors-des-etablissements.md:23 |
| Envoyer la question | R14.1 | Pose au client la question sur la pièce ou les pièces choisies, qui passent « Question ». | `questions_pieces`, `suivis_pieces_cabinet` | cabinet-hors-des-etablissements.md:23 |
| Préparer le ZIP | R14.1 | Prépare le ZIP des pièces d’un journal. | `telechargements_documents` | cabinet-hors-des-etablissements.md:24 |

### Sans effet

- Télécharger
- Poser une question
- Exporter
- Télécharger le PDF

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E20.10 | `images-module-20/E20.10-r14-1-piece-ouverte-fichiers-recus-et-documents-joints` | SARL Troc Multimédia |
| R14.1 | `images-module-26b/F26.22-R14.1-mois-par-mois`, `images-module-14/R14.1-avant-votre-lien`, `images-module-14/R14.1-cabinet-non-verifie`, `images-module-14/R14.1-case-close`, `images-module-14/R14.1-export`, `images-module-14/R14.1-fenetre-cloture-de-caisse`, `images-module-14/R14.1-fenetre-encaissements`, `images-module-14/R14.1-fenetre-encaissements-carte-troc-nantes`, `images-module-14/R14.1-fenetre-facture`, `images-module-14/R14.1-fenetre-facture-d-achat`, `images-module-14/R14.1-fenetre-facture-d-achat-piece-manquante`, `images-module-14/R14.1-fenetre-paiement-du-rachat`, `images-module-14/R14.1-fenetre-piece-en-question`, `images-module-14/R14.1-fenetre-poser-une-question`, `images-module-14/R14.1-fenetre-poser-une-question-apres`, `images-module-14/R14.1-fenetre-poser-une-question-cloture`, `images-module-14/R14.1-fenetre-poser-une-question-plusieurs`, `images-module-14/R14.1-fenetre-poser-une-question-texte-manquant`, `images-module-14/R14.1-fenetre-rachat`, `images-module-14/R14.1-fenetre-reglement-du-deposant`, `images-module-14/R14.1-fenetre-ticket`, `images-module-14/R14.1-fenetre-ventes-au-comptoir`, `images-module-14/R14.1-huit-cases-fermees`, `images-module-14/R14.1-journal-achats`, `images-module-14/R14.1-journal-clotures`, `images-module-14/R14.1-journal-encaissements`, `images-module-14/R14.1-journal-ventes`, `images-module-14/R14.1-mois-par-mois`, `images-module-14/R14.1-mois-par-mois-exercice`, `images-module-14/R14.1-mois-sans-piece`, `images-module-14/R14.1-piece-et-questions`, `images-module-14/R14.1-role-assistante`, `images-module-14/R14.1-societe-suspendue`, `images-module-14/R14.1-suivi-des-pieces`, `images-module-14/R14.1-ticket-ouvert`, `images-module-14/R14.1-zip-du-mois` | SAS Lebrun Mobile ; Novembre 2027, tel que la société le compteiLes chiffres viennent des journaux de la société, sans brouillon : ce que vo ; Lyon 3e · Guillotière ; Ventes ; Encaissements ; Caisse… |
| R23.1 | `images-module-23/R23.1-ventes-et-achats-clotures-paiement-en-ligne`, `images-module-23/R23.1-ventes-et-achats-encaissements-paiement-en-ligne` | SAS Mobile Express ; Clôtures de caisse · novembre 2027iLes clôtures de caisse (tickets Z) : une par journée de vente, par une personne ou au ; SAS Lebrun Mobile ; Encaissements · novembre 2027iLes p… |

## Boutons qui ouvrent

- « Ventes et achats » (E20.10)
- « i » (E20.10)
- « Journaux » (E20.10)
- « Mois par mois » (E20.10)
- « Suivi des pièces 4 » (E20.10)
- « Suivi des pièces 8 » (R14.1)
- « 89 factures 17 842,16 € HT » (R14.1) : R14.1 · Clôture de caisse · fenêtre de lecture · PILIQI
- « 69 tickets sur 26 journées 23 806,40 € HT » (R14.1) : R14.1 · Clôture de caisse · fenêtre de lecture · PILIQI
- « 5 avoirs clients −349,90 € HT » (R14.1) : R14.1 · Clôture de caisse · fenêtre de lecture · PILIQI
- « Carte bancaire 28 114,60 € » (R14.1) : R14.1 · Encaissements · fenêtre de lecture · PILIQI
- « Espèces 9 862,30 € » (R14.1) : R14.1 · Ventes et achats · encaissements
- « Virement 7 231,20 € » (R14.1) : R14.1 · Ventes et achats · encaissements
- « Chèque 1 612,00 € » (R14.1) : R14.1 · Ventes et achats · encaissements
- « 26 clôtures sur 26 journées de vente toutes par une personne » (R14.1) : R14.1 · Question envoyée au client · PILIQI
- « 13 factures d’achat 21 655,30 € HT » (R14.1) : R14.1 · Ventes et achats · journal des achats
- « 1 avoir fournisseur −180,00 € HT » (R14.1) : R14.1 · Ventes et achats · journal des achats
- « Questions au client 0 » (R14.1) : R14.1 · Question envoyée au client · PILIQI
- « Traitées 3 » (R14.1)
- « Toutes 3 » (R14.1) : R14.1 · Question envoyée au client · PILIQI
- « Toutes » (R14.1)
- « Ventes » (R14.1)
- « Achats » (R14.1)
- « Avoirs » (R14.1)
- « Encaissements » (R14.1)
- « Journées de caisse » (R14.1)
- « TK-HTL-2026-009001 » (R14.1) : R14.1 · Encaissements · fenêtre de lecture · PILIQI
- « F-2026-0302 » (R14.1) : R14.1 · Facture d’achat · fenêtre de lecture · PILIQI
- « Achats 8 » (R14.1)
- « Afficher les 40 lignes suivantes de la page » (R14.1)
- « Tous les modes » (R14.1)
- « Espèces » (R14.1)
- « Carte bancaire » (R14.1)
- « Virement » (R14.1)
- « Chèque » (R14.1)
- « Tout sélectionner » (R14.1)
- « TK-NTE-2027-008041 » (R14.1)
- « DV-NTE-2027-0031 » (R14.1) : R14.1 · Règlement du déposant · fenêtre de lecture · PILIQI
- « RB-NTE-2027-0415 » (R14.1) : R14.1 · Suivi des pièces · pièce et questions
- « Retour aux ventes du jour » (R14.1) : R14.1 · Ventes au comptoir · fenêtre de lecture · PILIQI
- « TK-LYO-2027-011380 » (R14.1) : R14.1 · Ticket · fenêtre de lecture · PILIQI
- « Voir la clôture Z-LYO-2027-000250 » (R14.1) : R14.1 · Clôture de caisse · fenêtre de lecture · PILIQI
- « Suivi des pièces 0 » (R14.1) : R14.1 · Ventes et achats · suivi des pièces
- « Ouvrir « Mois par mois » » (R14.1) : R14.1 · Ventes et achats · mois par mois
- « AV-2027-0044 » (R14.1) : R14.1 · Facture d’achat · fenêtre de lecture · PILIQI
- « Clôtures de caisse 4 » (R14.1) : R14.1 · Ventes et achats · clôtures de caisse
- « TK-PAR-2027-008971 » (R14.1) : R14.1 · Ventes et achats · ticket ouvert
- « Encaissements 158 » (R14.1) : R14.1 · Ventes et achats · encaissements
- « Ventes 60 » (R14.1) : R14.1 · Ventes et achats · journal des ventes
- « Z-LYO-2027-000250 » (R14.1) : R14.1 · Ventes au comptoir · fenêtre de lecture · PILIQI
- « Z-FDF-2027-000237 » (R14.1) : R14.1 · Ventes au comptoir · fenêtre de lecture · PILIQI
- « FAC-LYO-2027-000391 » (R14.1) : R14.1 · Facture · fenêtre de lecture · PILIQI
- « Suivi des pièces 23 » (R23.1)
- « Ventes 140 » (R23.1) : R14.1 · Ventes et achats · journal des ventes
- « Achats 22 » (R23.1) : R14.1 · Ventes et achats · case fermée
- « Encaissements 310 » (R23.1) : R14.1 · Ventes et achats · encaissements
- « Z-PAR-2027-000228 » (R23.1) : R14.1 · Clôture de caisse · fenêtre de lecture · PILIQI
- « Z-MTR-2027-000228 » (R23.1) : R14.1 · Clôture de caisse · fenêtre de lecture · PILIQI
- « Z-VIN-2027-000228 » (R23.1) : R14.1 · Clôture de caisse · fenêtre de lecture · PILIQI
- « Paiement en ligne » (R23.1)
- « Afficher les 42 lignes suivantes de la page » (R23.1)

## Mène à

- `cabinet/banque` : « Banque »
- `cabinet/comptes` : « Comptes »
- `cabinet/conseil-et-is` : « Conseil et IS »
- `cabinet/controles` : « Contrôles »
- `cabinet/dossiers` : « Dossiers »
- `cabinet/echanges` : « Échanges »
- `cabinet/ecritures` : « Écritures »
- `cabinet/fiche` : « Fiche »
- `cabinet/juridique` : « Juridique »
- `cabinet/mission` : « Mission »
- `cabinet/paie-et-dsn` : « Paie et DSN »
- `cabinet/pieces` : « Pièces »
- `cabinet/synthese` : « Synthèse »
- `etablissement/telecharger-les-documents` : « Préparer le ZIP »
- `societe/charges` : « 11 mois lus 459 618,98 € HT », « Charges », « Préparer le ZIP du mois »
- `societe/stock-et-occasions` : « Voir l’état du stock à une date »
- `societe/tva` : « TVA »

## Tables

- `questions_pieces` : une question du comptable à la société sur une pièce d'un établissement, et sa réponse ; les fichiers de la réponse sont dans `pieces_deposees`.
- `suivis_pieces_cabinet` : l'état d'une pièce d'un établissement pour le comptable de la société, « À traiter », « Question » ou « Traitée », une ligne par pièce quel que soit le comptable ; une pièce sans ligne est « À traiter ».

## Lot

- L49, L56

## Fichiers communs

- `commun/cabinet-hors-des-etablissements`, `commun/cabinets-et-liens`, `commun/conservation`, `commun/demandes-repetees`, `commun/developpement-et-securite`, `commun/dossiers-du-cabinet`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/equipe-du-cabinet`, `commun/isolation`, `commun/isolation-cabinets`, `commun/isolation-espace-de-la-societe`, `commun/organisation`, `commun/outillage`, `commun/stock`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`

## Règles

<!-- RÈGLES -->
