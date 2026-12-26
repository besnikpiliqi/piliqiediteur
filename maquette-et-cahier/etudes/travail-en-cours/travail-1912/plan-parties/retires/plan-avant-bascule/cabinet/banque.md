---
paths:
  - "app/Filament/Cabinet/**/Dossier/Banque*"
  - "app/Domain/Production/**/Banque*"
  - "app/Domain/Production/**/Rapprochement*"
  - "tests/Feature/Production/Banque*"
  - "tests/Browser/Cabinet/Banque*"
---

# Banque

Banque du dossier : relevés, opérations à affecter, règles d'affectation du dossier et rapprochement, sur la comptabilité de la société.

## Boutons qui l’ouvrent

- « Banque » (onglet du dossier) : L'équipe du dossier (signataire, chef de mission, collaborateur comptable, assistant, consultation) et le propriétaire du cabinet, chacun selon ce que son rôle ouvre ; en « Tenue dans PILIQI », la banque de la société sous le partage « banque en lecture seule » ; chez l’expert-comptable déclaré, le comptable et ses membres, chacun selon son rôle

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Valider les 11 propositions prêtes | F16.17, N13.4 | Valide les propositions prêtes de la banque : chaque opération est affectée par une écriture validée, et lettrée avec le document qu’elle règle. | `operations_bancaires`, `ecritures`, `lignes_ecriture`, `lettrages`, `lignes_lettrage`, `lignes_a_lettrer`, `soldes_comptes_jour`, `paiements`, `versements_prestataire`, `factures_achat`, `totaux_a_payer`, `comptes_bancaires_societe` | methodes-du-cabinet.md:30, comptabilite-cloture-banque-et-tresorerie.md:36, comptabilite-cloture-banque-et-tresorerie.md:44 |
| Valider | F16.17, N13.4, N16.12, N16.4, R16.4, R23.2 | Valide la proposition d’une opération : une écriture validée naît au journal du compte et l’opération est affectée. | `operations_bancaires`, `ecritures`, `lignes_ecriture`, `lettrages`, `lignes_lettrage`, `lignes_a_lettrer`, `soldes_comptes_jour`, `paiements`, `versements_prestataire`, `factures_achat`, `totaux_a_payer`, `comptes_bancaires_societe` | methodes-du-cabinet.md:30, comptabilite-cloture-banque-et-tresorerie.md:36, comptabilite-cloture-banque-et-tresorerie.md:44 |
| Affecter | F16.17, N13.4, N16.12, N16.4, R16.4, R23.2 | Affecte l’opération au compte ou au document choisi, par une écriture validée. | `operations_bancaires`, `ecritures`, `lignes_ecriture`, `lettrages`, `lignes_lettrage`, `lignes_a_lettrer`, `soldes_comptes_jour`, `paiements`, `versements_prestataire`, `factures_achat`, `totaux_a_payer`, `comptes_bancaires_societe`, `comptes` | methodes-du-cabinet.md:30, comptabilite-cloture-banque-et-tresorerie.md:36 |
| Arrêter l’état au 30/11 | F16.17, N16.12, N16.4, R16.4, R23.2 | Garde l’état de rapprochement du relevé, avec son auteur et l’explication de l’écart. | `rapprochements_bancaires` | comptabilite-cloture-banque-et-tresorerie.md:42 |
| Enregistrer la règle | N16.12 | Crée ou change une règle d’affectation du dossier, dans une nouvelle version. | `regles_affectation` | methodes-du-cabinet.md:27, methodes-du-cabinet.md:31 |
| Descendre | N16.12 | Fait descendre la règle d’un rang. | `regles_affectation` | methodes-du-cabinet.md:20, methodes-du-cabinet.md:31 |
| Désactiver | N16.12 | Retire la règle des propositions, sans la supprimer. | `regles_affectation` | methodes-du-cabinet.md:18, methodes-du-cabinet.md:31 |
| Monter | N16.12 | Fait monter la règle d’un rang. | `regles_affectation` | methodes-du-cabinet.md:20, methodes-du-cabinet.md:31 |
| Valider les 3 propositions prêtes | N16.4, R16.4 | Valide les propositions prêtes de la banque : chaque opération est affectée par une écriture validée, et lettrée avec le document qu’elle règle. | `operations_bancaires`, `ecritures`, `lignes_ecriture`, `lettrages`, `lignes_lettrage`, `lignes_a_lettrer`, `soldes_comptes_jour`, `paiements`, `versements_prestataire`, `factures_achat`, `totaux_a_payer`, `comptes_bancaires_societe` | methodes-du-cabinet.md:30, comptabilite-cloture-banque-et-tresorerie.md:36, comptabilite-cloture-banque-et-tresorerie.md:44 |
| Classer | N16.12, N16.4, R16.4, R23.2 | Classe une opération en attente : elle sort du compte 4711 par son affectation. | `operations_bancaires`, `ecritures`, `lignes_ecriture`, `lettrages`, `lignes_lettrage`, `lignes_a_lettrer`, `soldes_comptes_jour`, `paiements`, `versements_prestataire`, `factures_achat`, `totaux_a_payer`, `comptes_bancaires_societe` | comptabilite-cloture-banque-et-tresorerie.md:40 |
| Mettre en attente | N16.4 | Met l’opération au compte d’attente 4711, avec un motif écrit. | `operations_bancaires`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer` | comptabilite-cloture-banque-et-tresorerie.md:40 |
| Valider les 4 propositions prêtes | N16.12, R23.2 | Valide les propositions prêtes de la banque : chaque opération est affectée par une écriture validée, et lettrée avec le document qu’elle règle. | `operations_bancaires`, `ecritures`, `lignes_ecriture`, `lettrages`, `lignes_lettrage`, `lignes_a_lettrer`, `soldes_comptes_jour`, `paiements`, `versements_prestataire`, `factures_achat`, `totaux_a_payer`, `comptes_bancaires_societe` | methodes-du-cabinet.md:30, comptabilite-cloture-banque-et-tresorerie.md:36, comptabilite-cloture-banque-et-tresorerie.md:44 |
| Contre-passer l’affectation | R23.2 | Extourne l’écriture de l’affectation : les lettrages se défont et l’opération revient à affecter. | `operations_bancaires`, `ecritures`, `lignes_ecriture`, `lettrages`, `lignes_lettrage`, `lignes_a_lettrer`, `soldes_comptes_jour`, `paiements`, `versements_prestataire`, `factures_achat`, `totaux_a_payer` | comptabilite-cloture-banque-et-tresorerie.md:36 |
| Valider les 5 propositions prêtes | R23.2 | Valide les propositions prêtes de la banque : chaque opération est affectée par une écriture validée, et lettrée avec le document qu’elle règle. | `operations_bancaires`, `ecritures`, `lignes_ecriture`, `lettrages`, `lignes_lettrage`, `lignes_a_lettrer`, `soldes_comptes_jour`, `paiements`, `versements_prestataire`, `factures_achat`, `totaux_a_payer`, `comptes_bancaires_societe` | methodes-du-cabinet.md:30, comptabilite-cloture-banque-et-tresorerie.md:36, comptabilite-cloture-banque-et-tresorerie.md:44 |

### Sans effet

- Demander au client
- Changer
- Créer une règle
- Demander un relevé
- Proposer le partage

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| F16.17 | `images-module-16/F16.17-banque-etat-de-rapprochement` | SAS Lebrun Mobile ; Opérations bancaires ; État de rapprochement |
| N13.4 | `images-module-13/N13.4-banque-dossier-apres-validation-propositions-ope`, `images-module-13/N13.4-comptabilite-tenue-par-le-cabinet-banque` | SAS Lebrun Mobile ; Opérations bancaires ; État de rapprochement |
| N16.12 | `images-module-16/N16.12-banque-regle-du-dossier-creee`, `images-module-16/N16.12-fenetre-regle-du-dossier`, `images-module-16/N16.12-fenetre-regle-du-dossier-apres`, `images-module-16/N16.12-fenetre-regle-du-dossier-depuis-une-operation`, `images-module-16/N16.12-fenetre-regle-du-dossier-refus-version`, `images-module-16/N16.12-regles-du-dossier`, `images-module-16/N16.12-regles-du-dossier-refus`, `images-module-16/N16.12-regles-du-dossier-vide`, `images-module-16/N16.12-regles-du-dossier-vue-par-ines` | SAS Atelier Morel ; Opérations bancaires ; État de rapprochementiL’état est daté et rattaché à un relevé : le solde du relevé, moins ce qui n’est pas encore compta ; Compte d’attente 4711i« Mettre en… |
| N16.4 | `images-module-16/N16.4-banque-apres-validation-proposition-affectation`, `images-module-16/N16.4-fenetre-affecter-operation-cote-cabinet`, `images-module-16/N16.4-fenetre-affecter-operation-cote-cabinet-apres`, `images-module-16/N16.4-fenetre-affecter-operation-cote-cabinet-apres-2`, `images-module-16/N16.4-operation-classee-attente-compte-4711-cote-cabin`, `images-module-16/N16.4-releves-et-continuite` | SAS Atelier Morel ; Opérations bancaires ; État de rapprochementiL’état est daté et rattaché à un relevé : le solde du relevé, moins ce qui n’est pas encore compta ; Compte d’attente 4711i« Mettre en… |
| R16.4 | `images-module-16/R16.4-banque-non-partagee`, `images-module-16/R16.4-banque-tenue-dans-piliqi`, `images-module-16/R16.4-banque-tenue-par-mon-cabinet` | SARL Hôtel des Tilleuls ; Relevés ; Pourquoi partager la banque ? ; Relevés reçus en 2027 ; SARL Troc Multimédia ; Opérations bancaires ; État de rapprochementiL’état est daté et rattaché à un relevé… |
| R23.2 | `images-module-26b/F14.11a-R23.2-banque-versement-du-prestataire-affecte`, `images-module-23/R23.2-banque-versement-du-prestataire-a-affecter` | SAS Atelier Morel ; Opérations bancaires ; État de rapprochementiL’état est daté et rattaché à un relevé : le solde du relevé, moins ce qui n’est pas encore compta ; Compte d’attente 4711i« Mettre en… |

## Boutons qui ouvrent

- « Synthèse » (F16.17)
- « Fiche » (F16.17)
- « Pièces » (F16.17)
- « Banque » (F16.17)
- « Conseil et IS » (F16.17)
- « Mission » (F16.17)
- « Échanges » (F16.17)
- « À traiter 16 » (F16.17)
- « Affectées 23 » (F16.17)
- « Toutes 39 » (F16.17)
- « Afficher 8 de plus » (F16.17)
- « Écritures » (N13.4)
- « À traiter 5 » (N13.4)
- « Rapprochées 34 » (N13.4)
- « Afficher 2 de plus » (N13.4)
- « Comptes » (N16.12)
- « Règles de ce dossier » (N16.12) : N16.12 · Règles du dossier · PILIQI
- « À traiter 10 » (N16.12)
- « Affectées 24 » (N16.12) : R23.2 · Banque du dossier : versement de Stripe affecté
- « Toutes 34 » (N16.12)
- « i » (N16.12)
- « Nouvelle règle » (N16.12) : N16.12 · Règle du dossier · nouvelle · PILIQI
- « À traiter 9 » (N16.4)
- « Affectées 25 » (N16.4)
- « Charges » (R16.4)
- « TVA » (R16.4)
- « Contrôles » (R16.4)
- « À traiter 6 » (R16.4)
- « Affectées 18 » (R16.4)
- « Toutes 24 » (R16.4)
- « À affecter 10 » (R23.2)

## Mène à

- `cabinet/comptes` : « Comptes »
- `cabinet/conseil-et-is` : « Conseil et IS »
- `cabinet/controles` : « Affecter », « Contrôles »
- `cabinet/dossiers` : « Dossiers »
- `cabinet/echanges` : « Demander au client », « Demander un relevé », « Proposer le partage », « Échanges »
- `cabinet/ecritures` : « Valider les 4 propositions prêtes », « Écritures »
- `cabinet/fiche` : « Fiche »
- `cabinet/juridique` : « Juridique »
- `cabinet/mission` : « Mission »
- `cabinet/pieces` : « Pièces », « Valider les 11 propositions prêtes », « Valider les 3 propositions prêtes », « Valider les 5 propositions prêtes », « Voir la pièce »
- `cabinet/synthese` : « Synthèse »
- `cabinet/ventes-et-achats` : « Ventes et achats », « Voir la pièce »
- `societe/charges` : « Charges »
- `societe/tva` : « TVA »

## Tables

- Aucune à elle.

## Lot

- L57

## Fichiers communs

- `commun/banque-et-rapprochement`, `commun/cabinet-hors-des-etablissements`, `commun/cabinets-et-liens`, `commun/comptabilite-du-dossier`, `commun/conservation`, `commun/demandes-repetees`, `commun/developpement-et-securite`, `commun/dossiers-du-cabinet`, `commun/ecrans-et-gestes`, `commun/ecritures-comptables`, `commun/emails-audit-et-fichiers`, `commun/equipe-du-cabinet`, `commun/isolation`, `commun/isolation-cabinets`, `commun/methodes-du-cabinet`, `commun/organisation`, `commun/outillage`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`

## Règles

<!-- RÈGLES -->
