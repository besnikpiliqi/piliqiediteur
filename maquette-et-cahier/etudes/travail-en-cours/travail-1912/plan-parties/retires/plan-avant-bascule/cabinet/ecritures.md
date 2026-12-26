---
paths:
  - "app/Filament/Cabinet/**/Dossier/Ecritures*"
  - "app/Domain/Production/**/Ecriture*"
  - "app/Domain/Production/**/Fec*"
  - "tests/Feature/Production/Ecriture*"
  - "tests/Feature/Production/Fec*"
  - "tests/Browser/Cabinet/Ecritures*"
---

# Écritures

Écritures du dossier, dans la comptabilité de la société : brouillards, saisie, écriture depuis un modèle, écriture de paie, mois figés, travaux d'inventaire, extournes, éditions et FEC. Le code des écritures est celui de la société, ses règles dans commun/ecritures-comptables.

## Boutons qui l’ouvrent

- « Écritures » (onglet du dossier) : L'équipe du dossier (signataire, chef de mission, collaborateur comptable, assistant, consultation) et le propriétaire du cabinet, chacun selon ce que son rôle ouvre ; chez l’expert-comptable déclaré, le comptable et ses membres, chacun selon son rôle

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Figer novembre | F18.19, N16.2, N16.5, N18.8, R16.5 | Fige le mois : il ne reçoit plus d’écriture, hors les écritures d’inventaire. | `periodes_comptables` | comptabilite.md:33 |
| Enregistrer au brouillard | F18.19, N16.2, N18.8 | Enregistre l’écriture saisie au brouillard, avec sa pièce ou sa pièce interne. | `ecritures`, `lignes_ecriture`, `pieces_internes`, `comptes`, `fichiers_en_controle_societe` | comptabilite.md:27, comptabilite.md:30, production-comptable-du-cabinet.md:19 |
| Produire et remettre le FEC | N13.4 | Produit le FEC de l’exercice clos après ses contrôles et le garde pour la société. | `fec_generes` | comptabilite.md:71, production-comptable-du-cabinet.md:25 |
| Créer le brouillard | N16.11 | Crée le brouillard d’après le modèle choisi. | `ecritures`, `lignes_ecriture`, `comptes` | methodes-du-cabinet.md:24, production-comptable-du-cabinet.md:19 |
| Produire et remettre un nouveau FEC | N17.12 | Produit un nouveau FEC, gardé à côté du précédent. | `fec_generes` | comptabilite.md:76 |
| Extourner | N16.6, R16.5 | Passe l’écriture inverse, liée à l’écriture validée. | `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer` | comptabilite.md:27 |
| Valider | N16.2 | Valide le brouillard, qui reçoit son numéro et ne change plus. | `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer` | comptabilite.md:28, comptabilite.md:31 |
| Supprimer le brouillard | N16.6 | Supprime un brouillard : le sien pour son auteur ; celui d’un autre pour l’expert-comptable déclaré, le collaborateur comptable, le chef de mission et le signataire, jamais l’assistant. | `ecritures`, `lignes_ecriture` | comptabilite.md:27 |
| Lever le verrou | R16.5 | Lève le verrou de travail d’un mois pas encore figé : ses écritures saisies se valident de nouveau. | `periodes_comptables` | production-comptable-du-cabinet.md:20 |

### Sans effet

- Saisir la correction
- Saisir une écriture
- Affecter une opération
- Saisir au brouillard
- Télécharger le livre-journal
- Produire le FEC de 2026
- Exporter les écritures de gestion
- Supprimer

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| F16.16 | `images-module-16/F16.16-comptabilite-assistant`, `images-module-16/F16.16-comptabilite-sans-signataire`, `images-module-17/F17.12-F16.16-comptabilite-assistant`, `images-module-17/F17.12-F16.16-comptabilite-sans-signataire` | SAS Atelier Morel ; Écritures ; SAS Maison Ferrand |
| F18.19 | `images-module-26b/F18.19-saisie-ecriture-de-paie` | SAS Atelier Morel ; Écritures |
| N13.4 | `images-module-17/F17.12-N13.4-comptabilite-assistant-brouillard`, `images-module-17/F17.12-N13.4-comptabilite-remise-du-fec`, `images-module-17/F17.12-N13.4-comptabilite-sans-signataire`, `images-module-17/F17.12-N13.4-comptabilite-tenue-par-le-cabinet-ecritures`, `images-module-13/N13.4-comptabilite-assistant-brouillard`, `images-module-13/N13.4-comptabilite-remise-du-fec`, `images-module-13/N13.4-comptabilite-sans-signataire`, `images-module-13/N13.4-comptabilite-tenue-par-le-cabinet-ecritures` | SAS Atelier Morel ; Écritures ; SAS Lebrun Mobile ; Remise du FEC à la société ; SAS Maison Ferrand |
| N16.11 | `images-module-16/N16.11-fenetre-ecriture-depuis-un-modele`, `images-module-16/N16.11-fenetre-ecriture-depuis-un-modele-apres`, `images-module-16/N16.11-fenetre-ecriture-depuis-un-modele-mois-fige`, `images-module-16/N16.11-fenetre-ecriture-depuis-un-modele-vide` | SAS Atelier Morel ; Écritures de l’exercice 2027 ; Remise du FEC à la société |
| N16.2 | `images-module-16/N16.2-saisie-ecriture-desequilibree`, `images-module-16/N16.2-saisie-ecriture-mois-fige`, `images-module-16/N16.2-saisie-ecriture-prete`, `images-module-16/N16.2-saisie-ecriture-sans-piece` | SAS Atelier Morel ; Écritures |
| N16.5 | `images-module-16/N16.5-fenetre-figer-novembre-dossier-cote-cabinet`, `images-module-16/N16.5-fenetre-figer-novembre-dossier-cote-cabinet-apres` | SAS Atelier Morel ; Écritures de l’exercice 2027 ; Remise du FEC à la société |
| N16.6 | `images-module-1d/images-module-16-N16.6-fenetre-supprimer-le-brouillard`, `images-module-16/N16.6-fiche-ecriture-brouillard`, `images-module-16/N16.6-fiche-ecriture-validee` | SAS Atelier Morel ; Brouillard OD · Loyer de décembre ; Lignes ; Historique du brouillard ; Écriture CH 000049 · Charge Quincaillerie Martel QM-5631 ; Auteur et dates ; Extourne |
| N17.12 | `images-module-17/N17.12-fec-produit-remis-societe-etat-fec-remis` | SAS Lebrun Mobile ; Écritures ; Remise du FEC à la société |
| N18.8 | `images-module-18/N18.8-saisie-ecriture-de-paie` | SAS Atelier Morel ; Écritures |
| Q16.1 | `images-module-16/Q16.1-tenue-hors-de-piliqi-d-un-client-lie` | SAS Mobile Express ; Écritures |
| R16.5 | `images-module-16/R16.5-ecritures-brouillards`, `images-module-16/R16.5-ecritures-exercice-clos`, `images-module-16/R16.5-ecritures-validees-et-extourne`, `images-module-1d/images-module-16-R16.5-ecritures-verrouiller-un-mois` | SAS Atelier Morel ; Écritures de l’exercice 2027 ; Remise du FEC à la société ; Écritures de l’exercice 2026 |

## Boutons qui ouvrent

- « Écritures » (F16.16)
- « Comptes » (F16.16)
- « Grand livre » (F16.16)
- « Balance » (F16.16)
- « Lettrage » (F16.16)
- « Immobilisations » (F16.16)
- « Travaux d’inventaire » (F16.16)
- « Clôture de l’exercice » (F16.16)
- « Comptes annuels et liasse » (F16.16)
- « Fichier des écritures » (F16.16)
- « Tous les journaux » (F16.16)
- « VT-ATM · Ventes » (F16.16)
- « CH · Charges » (F16.16)
- « BQ01 · Banque » (F16.16)
- « TV · TVA » (F16.16)
- « OD · Opérations diverses » (F16.16)
- « IN · Inventaire » (F16.16)
- « AN · À-nouveaux » (F16.16)
- « Toutes 117 » (F16.16)
- « Brouillards 3 » (F16.16)
- « Validées 113 » (F16.16)
- « Extournées 1 » (F16.16)
- « Afficher 110 de plus » (F16.16)
- « VT-LYO, VT-FDF · Ventes » (F16.16)
- « AC-LYO, AC-FDF · Achats » (F16.16)
- « CA-ESP-LYO, CA-CB-LYO… · Caisse par mode » (F16.16)
- « Nouvelle écriture » (F18.19) : N16.2 · Saisir une écriture · prête à valider
- « Synthèse » (N13.4)
- « Fiche » (N13.4)
- « Pièces » (N13.4)
- « Ventes et achats » (N13.4)
- « Charges » (N13.4)
- « TVA » (N13.4)
- « Conseil et IS » (N13.4)
- « Mission » (N13.4)
- « Échanges » (N13.4)
- « Depuis un modèle » (N16.11) : N16.11 · Écriture depuis un modèle · PILIQI
- « Afficher 40 de plus » (N16.11)
- « Banque » (Q16.1)
- « Verrouiller ce mois » (R16.5) : R16.5 · Écritures · brouillards et validées

## Mène à

- `cabinet/banque` : « Banque »
- `cabinet/comptes` : « Comptes », « Figer novembre », « Télécharger le livre-journal »
- `cabinet/conseil-et-is` : « Conseil et IS »
- `cabinet/controles` : « Contrôles »
- `cabinet/dossiers` : « Dossiers »
- `cabinet/echanges` : « Échanges »
- `cabinet/fiche` : « Fiche »
- `cabinet/juridique` : « Juridique »
- `cabinet/mission` : « Mission »
- `cabinet/paie-et-dsn` : « Annuler », « Conseil et IS », « Fermer », « Juridique », « Paie et DSN »
- `cabinet/pieces` : « Pièces »
- `cabinet/synthese` : « Synthèse »
- `cabinet/ventes-et-achats` : « Ventes et achats »
- `societe/charges` : « Charges »
- `societe/ecritures` : « Nouvelle écriture »
- `societe/fichier-des-ecritures` : « Produire et remettre le FEC », « Produire le FEC de 2026 »
- `societe/tva` : « TVA »

## Tables

- Aucune à elle.

## Lot

- L53, L55, L59, L62, L65

## Fichiers communs

- `commun/cabinet-hors-des-etablissements`, `commun/cabinets-et-liens`, `commun/cloture-et-comptes-annuels`, `commun/comptabilite-du-dossier`, `commun/conservation`, `commun/demandes-repetees`, `commun/developpement-et-securite`, `commun/dossiers-du-cabinet`, `commun/ecrans-et-gestes`, `commun/ecritures-comptables`, `commun/emails-audit-et-fichiers`, `commun/equipe-du-cabinet`, `commun/fichier-des-ecritures`, `commun/isolation`, `commun/isolation-cabinets`, `commun/methodes-du-cabinet`, `commun/organisation`, `commun/outillage`, `commun/plan-de-comptes-et-editions`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`

## Règles

<!-- RÈGLES -->
