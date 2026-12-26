---
paths:
  - "app/Domain/Abonnements/**/Fonction*"
  - "app/Domain/Abonnements/**/GardeDesFonctions*"
  - "app/Domain/Abonnements/**/OptionAbonnement*"
  - "app/Domain/Abonnements/**/FacturesComptees*"
  - "app/Domain/Abonnements/**/PaiementAnnuel*"
  - "app/Filament/Societe/**/ChangerVosFonctions*"
  - "app/Filament/Societe/**/Fonctions*"
  - "tests/**/Fonctions*"
  - "tests/**/ChangerVosFonctions*"
  - "app/Domain/Abonnements/**/CompterFacture*"
  - "database/migrations/*_create_fonctions_societe_table.php"
  - "database/migrations/*_create_reglages_abonnement_table.php"
  - "database/migrations/*_create_totaux_factures_jour_table.php"
---

# Changer vos fonctions et vos options

Le forfait et les huit fonctions de la carte, leurs liens et leur plafond, les options (établissements, comptes, factures en plus), « Stockage », l’ajout et le retrait d’une fonction et leurs gardes, la garde commune des fonctions, les prix gardés, le paiement à l’année, le forfait propre lu dans l’espace de la société. Tables : fonctions_societe, reglages_abonnement ; prix lus dans tarifs_abonnement (editeur/abonnements) et tarifs_propres (editeur/societes).

## Boutons qui l’ouvrent

- « Ajouter des fonctions / Changer vos fonctions et vos options (depuis « Abonnement ») » (page hors menu) : Propriétaire
- « Choisir vos fonctions (premières étapes) » (page hors menu) : Propriétaire
- « Passer à l’année / Revenir au mois (depuis « Abonnement ») » (page hors menu) : Propriétaire

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Ajouter « Votre comptable » | N24.10 | Avec la double authentification, ajoute la fonction tout de suite ; l’invitation d’un cabinet en attente devient le lien dans le même geste. | `fonctions_societe`, `invitations_cabinet`, `liens_cabinet`, `autorisations_cabinet`, `etablissements_cabinet`, `dossiers_cabinet`, `relations_dossier`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | abonnements-formules.md:43, cabinets.md:52, isolation-cabinets.md:63, caisse-et-clotures.md:88 |
| Enregistrer le changement (fonctions et options) | N24.10, N24.14 | Avec la double authentification, ajoute les fonctions tout de suite et note pour plus tard les baisses et le nombre de factures. | `fonctions_societe`, `reglages_abonnement`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | abonnements-formules.md:33, abonnements-formules.md:42, abonnements-formules.md:43, isolation-cabinets.md:63, caisse-et-clotures.md:88, comptes-et-equipe.md:101 |
| Enregistrer le changement (avec l’invitation du cabinet) | N24.10, N24.14 | Ajoute « Votre comptable » et les fonctions cochées ; l’invitation du cabinet devient le lien dans le même geste, par le propriétaire seul, avec la double authentification, jamais depuis un poste reconnu. | `fonctions_societe`, `reglages_abonnement`, `invitations_cabinet`, `liens_cabinet`, `autorisations_cabinet`, `etablissements_cabinet`, `dossiers_cabinet`, `relations_dossier`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | cabinets.md:52, cabinets.md:54, abonnements-formules.md:43, isolation-cabinets.md:63, caisse-et-clotures.md:88, comptes-et-equipe.md:101 |
| Retirer « Devis en ligne » | N24.10 | Confirmé avec la double authentification, note le retrait de la fonction, qui prend effet plus tard. | `fonctions_societe` | abonnements-formules.md:42, abonnements-formules.md:44 |
| Retirer « Stockage » | N24.10 | Confirmé avec la double authentification, note le retrait de la fonction, qui prend effet plus tard. | `fonctions_societe` | abonnements-formules.md:42, abonnements-formules.md:44 |
| Retirer « Votre comptable » | N24.10 | Confirmé avec la double authentification, note le retrait ; le lien prend fin le jour où il prend effet. | `fonctions_societe` | abonnements-formules.md:42, abonnements-formules.md:45 |
| Refuser l’invitation | N24.14 | Confirmé avec la double authentification par le propriétaire, refuse l’invitation du cabinet. | `invitations_cabinet` | cabinets.md:47, cabinets.md:52 |

### Sans effet

- Ajouter cette fonction
- Prendre plus de factures
- Changer vos fonctions et vos options
- Changer
- Résilier l’abonnement
- Passer à l’année : 15 % de moins
- Écrire à l’éditeur

## Tâches

- `totaux_factures_jour` : la transaction qui émet une facture, ou qui enregistre une facture reçue, compte la facture dans le jour. (abonnements-formules.md:40)

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| C08 | `images-module-1d/images-module-24-C08-fonction-non-prise-proprietaire` | Charges |
| C08b | `images-module-1d/images-module-24-C08b-fonction-non-prise-autre-compte` | Comptabilité |
| EM24.13 | `images-module-24/EM24.13-email-nombre-de-factures-proche` |  |
| EM24.14 | `images-module-24/EM24.14-email-premiere-facture-au-dela` |  |
| EM24.15 | `images-module-24/EM24.15-email-formule-ou-options-changees` |  |
| N24.1 | `images-module-24/N24.1-abonnement-formule-propre` | Abonnement ; Votre abonnement ; Votre forfait propre ; Place des documents déposés ; Ce mois-ci ; Moyen de paiement ; Prochaine facture ; Votre contrat |
| N24.10 | `images-module-24/N24.10-ajouter-une-fonction-fenetre`, `images-module-24/N24.10-changer-vos-fonctions-charges-ajoutee`, `images-module-24/N24.10-changer-vos-fonctions-comptabilite-grisee`, `images-module-24/N24.10-changer-vos-fonctions-plafond-atteint`, `images-module-24/N24.10-changer-votre-formule-fenetre`, `images-module-24/N24.10-changer-votre-formule-formule-propre`, `images-module-24/N24.10-changer-votre-formule-refus-poste-reconnu`, `images-module-24/N24.10-changer-votre-formule-sous-la-complete`, `images-module-24/N24.10-retirer-stockage-place-au-dela`, `images-module-24/N24.10-retirer-votre-comptable` | Abonnement ; Votre abonnement ; Ce mois-ci ; Moyen de paiement ; Prochaine facture ; Votre contrat ; Votre forfait propre ; Place des documents déposés |
| N24.14 | `images-module-24/N24.14-changer-votre-formule-prendre-la-complete` | BOULANGERIE DES QUAIS ; Bonjour E. Collin ; À faire |

## Boutons qui ouvrent

- « Abonnement » (N24.1)
- « Factures de PILIQI » (N24.1)
- « En savoir plus : Paiement par lien » (N24.1)
- « i » (N24.10)

## Mène à

- `societe/abonnement` : « Annuler », « Changer », « Enregistrer le changement », « Factures de PILIQI », « Fermer », « Passer à l’année : 15 % de moins », « Prendre plus de factures », « Retirer « Devis en ligne » » …
- `societe/cabinet-comptable` : « Ajouter « Votre comptable » », « Annuler », « Enregistrer le changement », « Fermer », « Refuser l’invitation »
- `societe/tableau-de-bord` : « Annuler », « Fermer »

## Tables

- `fonctions_societe` : chaque fonction prise par une société, en périodes datées, que lit la garde commune de chaque page, geste et tâche ; une ligne sans début est un choix fait avant la validation de la société.
- `reglages_abonnement` : paiement de l'abonnement, chaque mois ou à l'année, et nombre de factures en plus, en périodes datées ; un changement à venir est une ligne qui commence plus tard, et une ligne sans début est le choix fait avant la validation de la société.
- `totaux_factures_jour` : factures qui comptent dans le nombre de factures de l'abonnement, jour par jour, écrites dans la transaction qui émet ou enregistre chacune ; une facture reçue sans établissement compte à la société, et le reste une fois attribuée.

## Lot

- L90, L83, L09, L48, L84, L21

## Fichiers communs

- `commun/isolation`, `commun/isolation-espace-de-la-societe`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/demandes-repetees`, `commun/versions-des-regles-fiscales`, `commun/double-authentification`, `commun/organisation`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

<!-- RÈGLES -->
abonnements-formules.md:19
abonnements-formules.md:26
abonnements-formules.md:27
abonnements-formules.md:29
abonnements-formules.md:32
abonnements-formules.md:33
abonnements-formules.md:34
abonnements-formules.md:35
abonnements-formules.md:36
abonnements-formules.md:37
abonnements-formules.md:38
abonnements-formules.md:39
abonnements-formules.md:40
abonnements-formules.md:41
abonnements-formules.md:42
abonnements-formules.md:43
abonnements-formules.md:45
abonnements-formules.md:46
abonnements-formules.md:47
abonnements-formules.md:48
abonnements-formules.md:49
abonnements-formules.md:50
abonnements-formules.md:51
abonnements-formules.md:52
abonnements-formules.md:54
abonnements.md:97
