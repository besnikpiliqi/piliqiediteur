---
paths:
  - "app/Domain/Tva/**/RegimeTvaSociete*"
  - "app/Domain/Tenancy/**/ParametresFiscaux*"
  - "app/Filament/Societe/**/ParametresFiscaux*"
  - "tests/**/ParametresFiscaux*"
  - "database/migrations/*_create_regimes_tva_societe_table.php"
  - "database/migrations/*_create_taux_tva_territoires_table.php"
  - "database/migrations/*_create_verifications_documents_table.php"
---

# Paramètres fiscaux

Réglages fiscaux communs de la société : régime de TVA et son rythme, régime d'imposition, exercice, options datées, territoires de ses établissements ; chaque réglage enregistré se signale dans le fil du dossier.

## Boutons qui l’ouvrent

- « Paramètres fiscaux » (entrée de menu) : Propriétaire et administrateur de tous les établissements, chaque geste selon ses autorisations
- « Cadre rouge d’une ouverture : Paramètres fiscaux » (page hors menu) : Opérateur de l’éditeur qui a pris l’ouverture, en lecture seule, 24 heures au plus (la page s’ouvre depuis editeur/ouvertures, où sont les écrans N25.11-cadre-rouge-*)

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Enregistrer (page) | E10.3, E12.5, E3.1, E9.9, F3.1, F3.2, F3.3, F3.5, N17.8, N3.1, N3.10, N3.11, N3.12, N3.2, N3.3, N3.4, N3.5, N3.6, N3.8, R13.1 | Enregistre ce que porte la page : le mois de fin d’exercice, verrouillé dès la première vente, avec la double authentification, même sur un appareil de confiance. | `societes`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements`, `exercices` | caisse-et-clotures.md:91, societe-et-etablissements.md:72, societe-et-etablissements.md:92, caisse-et-clotures.md:95 |
| Enregistrer (régime de TVA) | E10.3, E12.5, E3.1, E9.9, F3.1, F3.2, F3.3, F3.5, N17.8, N3.1, N3.10, N3.11, N3.12, N3.2, N3.3, N3.4, N3.5, N3.6, N3.8, R13.1 | La fenêtre enregistre le régime de TVA choisi et sa date d’effet, avec la double authentification, et son justificatif. | `regimes_tva_societe`, `fichiers_en_controle_societe`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | societe-et-etablissements.md:57, tva-exigible-et-regimes.md:69, tva-exigible-et-regimes.md:74, tva-exigible-et-regimes.md:75, societe-et-etablissements.md:92 |
| Enregistrer (rythme de la CA3) | E10.3, E12.5, E3.1, E9.9, F3.1, F3.2, F3.3, F3.5, N17.8, N3.1, N3.10, N3.11, N3.12, N3.2, N3.3, N3.4, N3.5, N3.6, N3.8, R13.1 | La fenêtre enregistre le rythme de la CA3, sa date d’effet et le jour habituel de dépôt, facultatif, avec la double authentification, même sur un appareil de confiance. | `regimes_tva_societe`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements`, `societes` | tva-exigible-et-regimes.md:78, tva-exigible-et-regimes.md:82, tva-exigible-et-regimes.md:74, societe-et-etablissements.md:92, declaration-de-tva.md:34 |
| Enregistrer (globalisation de la marge) | E10.3, E12.5, E3.1, E9.9, F3.1, F3.2, F3.3, F3.5, N17.8, N3.1, N3.10, N3.11, N3.12, N3.2, N3.3, N3.4, N3.5, N3.6, N3.8, R13.1 | La fenêtre enregistre la globalisation de la marge, ou son arrêt, à partir d’une date d’effet, avec la double authentification, même sur un appareil de confiance. | `regimes_tva_societe` | tva-sur-la-marge.md:42, tva-exigible-et-regimes.md:69, tva-exigible-et-regimes.md:74 |
| Enregistrer (régime d’imposition des bénéfices) | E10.3, E12.5, E3.1, E9.9, F3.1, F3.2, F3.3, F3.5, N17.8, N3.1, N3.10, N3.11, N3.12, N3.2, N3.3, N3.4, N3.5, N3.6, N3.8, R13.1 | La fenêtre ajoute un régime d’imposition des bénéfices daté, avec la double authentification, même sur un appareil de confiance. | `regimes_tva_societe` | societe-et-etablissements.md:76, tva-exigible-et-regimes.md:74 |
| Enregistrer (TGCA) | E10.3, E12.5, E3.1, E9.9, F3.1, F3.2, F3.3, F3.5, N17.8, N3.1, N3.10, N3.11, N3.12, N3.2, N3.3, N3.4, N3.5, N3.6, N3.8, R13.1 | La fenêtre enregistre le numéro d’identification TGCA, l’exigibilité ou le rythme de la TGCA, avec la double authentification, même sur un appareil de confiance. | `regimes_tva_societe`, `societes`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | societe-et-etablissements.md:62, societe-et-etablissements.md:75, tva-exigible-et-regimes.md:74, societe-et-etablissements.md:92 |
| Enregistrer (identité de la société) | E10.3, E12.5, E3.1, E9.9, F3.1, F3.2, F3.3, F3.5, N17.8, N3.1, N3.10, N3.11, N3.12, N3.2, N3.3, N3.4, N3.5, N3.6, N3.8, R13.1 | Enregistre la taille de l’entreprise et l’assurance professionnelle, sur la page « Identité ». | `societes`, `regimes_tva_societe` | societe-et-etablissements.md:73 |
| Enregistrer (profession) | E10.3, E12.5, E3.1, E9.9, F3.1, F3.2, F3.3, F3.5, N17.8, N3.1, N3.10, N3.11, N3.12, N3.2, N3.3, N3.4, N3.5, N3.6, N3.8, R13.1 | La fenêtre enregistre la profession qui décide des plafonds de la franchise, avec la double authentification, même sur un appareil de confiance. | `regimes_tva_societe` | societe-et-etablissements.md:77, societe-et-etablissements.md:78, tva-exigible-et-regimes.md:74 |
| Choisir ce régime | E10.3 | Enregistre un régime sans TVA et sa date d’effet, avec la double authentification, même sur un appareil de confiance. | `regimes_tva_societe`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | societe-et-etablissements.md:57, societe-et-etablissements.md:58, tva-exigible-et-regimes.md:74, societe-et-etablissements.md:92 |
| Retirer (motif d’exonération) | N17.8, N3.4 | Retire un motif d’exonération déclaré, avec sa date d’effet, avec la double authentification, même sur un appareil de confiance. | `regimes_tva_societe`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | societe-et-etablissements.md:72, tva-exigible-et-regimes.md:74, societe-et-etablissements.md:92 |
| Enregistrer le compte | N17.8 | Ajoute un compte de paiement des impôts, trois au plus, avec la double authentification. | `comptes_paiement_impots` | declaration-de-tva.md:47 |
| Retirer le compte | N17.8 | Par le propriétaire seul, avec la double authentification, retire un compte de paiement des impôts, qui reste gardé. | `comptes_paiement_impots` | declaration-de-tva.md:47, comptes-et-equipe.md:98 |
| Opter | N3.3 | Enregistre l’option pour les débits et sa date d’effet, avec la double authentification, même sur un appareil de confiance. | `regimes_tva_societe`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | tva-exigible-et-regimes.md:68, tva-exigible-et-regimes.md:74, societe-et-etablissements.md:72, societe-et-etablissements.md:92 |
| Déclarer | N3.4 | Déclare un motif d’exonération avec sa date d’effet, avec la double authentification, même sur un appareil de confiance. | `regimes_tva_societe`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | societe-et-etablissements.md:72, tva-exigible-et-regimes.md:74, societe-et-etablissements.md:92 |
| Annuler cette saisie | N3.7 | Annule un réglage saisi par erreur, avec son motif ; la ligne reste, barrée, avec la double authentification, même sur un appareil de confiance. | `regimes_tva_societe`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | tva-exigible-et-regimes.md:73, tva-exigible-et-regimes.md:74, societe-et-etablissements.md:92 |
| Passer au mensuel | N3.2 | Enregistre le passage à la CA3 mensuelle quand le seuil de la trimestrielle est dépassé, avec la double authentification, même sur un appareil de confiance. | `regimes_tva_societe`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | tva-exigible-et-regimes.md:82, tva-exigible-et-regimes.md:74, societe-et-etablissements.md:92 |
| Renoncer à l’option | N3.3 | Enregistre la fin de l’option pour les débits et sa date, avec la double authentification, même sur un appareil de confiance. | `regimes_tva_societe`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | tva-exigible-et-regimes.md:68, tva-exigible-et-regimes.md:74, societe-et-etablissements.md:72, societe-et-etablissements.md:92 |
| Certifier | N3.5 | Certifie que les ventes faites dans PILIQI et ailleurs sont sous les plafonds de la franchise, avec la double authentification, même sur un appareil de confiance. | `regimes_tva_societe`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | societe-et-etablissements.md:88, tva-exigible-et-regimes.md:74, societe-et-etablissements.md:92 |
| Signaler | N3.5 | Déclare le dépassement d’un plafond de la franchise : les ventes en franchise sont refusées, avec la double authentification, même sur un appareil de confiance. | `regimes_tva_societe`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | societe-et-etablissements.md:88, societe-et-etablissements.md:89, societe-et-etablissements.md:92 |
| Enregistrer l’entrée | N3.10 | Enregistre l’entrée dans un assujetti unique, qui refuse les ventes, avec la double authentification, même sur un appareil de confiance. | `regimes_tva_societe`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | societe-et-etablissements.md:56, tva-exigible-et-regimes.md:74, societe-et-etablissements.md:92 |
| Enregistrer la sortie | N3.10 | Enregistre la sortie de l’assujetti unique : les ventes reprennent, avec la double authentification, même sur un appareil de confiance. | `regimes_tva_societe`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | societe-et-etablissements.md:56, tva-exigible-et-regimes.md:74, societe-et-etablissements.md:92 |
| C’est vérifié | N3.11 | Dit que les documents émis depuis la date d’effet sont vérifiés : ils sortent de l’« À faire ». | `verifications_documents` | tva-exigible-et-regimes.md:71, developpement.md:54 |
| Confirmer | N3.8 | Confirme la fin de l’exercice en cours, avec la double authentification, même sur un appareil de confiance. | `exercices`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | caisse-et-clotures.md:95, tva-exigible-et-regimes.md:74, societe-et-etablissements.md:92 |
| Changer le rythme | E3.1, N3.12 | Ouvre la fenêtre du rythme de la CA3, qui l’enregistre avec sa date d’effet, avec la double authentification, même sur un appareil de confiance. | `regimes_tva_societe`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | tva-exigible-et-regimes.md:78, tva-exigible-et-regimes.md:82, tva-exigible-et-regimes.md:74, societe-et-etablissements.md:92 |
| Confirmer la date | E3.1, N3.12 | Confirme le mois de fin d’exercice, avec la double authentification, même sur un appareil de confiance. | `societes`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements`, `exercices` | societe-et-etablissements.md:72, societe-et-etablissements.md:92, caisse-et-clotures.md:95 |

### Sans effet

- Retirer (compte de paiement)
- Ajouter un réglage daté
- Changer
- Ajouter un régime
- Ajouter un compte
- Choisir un fichier
- Certifier mes ventes faites ailleurs
- Signaler un dépassement
- Choisir le régime de TVA
- Corriger

## Tâches

- `taux_tva_territoires` : les taux de chaque territoire et de chaque pays, ajoutés par une migration ou par une commande de l’éditeur. (outillage.md:55)

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E10.3 | `images-module-1d/images-module-10-E10.3-regime-sans-tva-fenetre` | Paramètres fiscaux de la société |
| E12.5 | `images-module-1d/images-module-12-E12.5-reglage-globalisation`, `images-module-1d/images-module-12-E12.5-reglage-globalisation-fenetre` | Paramètres fiscaux de la société ; Globalisation de la marge |
| E3.1 | `images-module-1d/images-module-03-E3.1-parametres-fiscaux-activite-exoneree`, `images-module-1d/images-module-03-E3.1-parametres-fiscaux-ajouts`, `images-module-1d/images-module-03-E3.1-parametres-fiscaux-exercice-2026-simplifie`, `images-module-1d/images-module-03-E3.1-parametres-fiscaux-hors-territoire-tva`, `images-module-1d/images-module-03-E3.1-parametres-fiscaux-lecture-seule`, `images-module-1d/images-module-03-E3.1-parametres-fiscaux-micro-entrepreneur`, `images-module-1d/images-module-03-E3.1-parametres-fiscaux-page-fermee`, `images-module-1d/images-module-03-E3.1-parametres-fiscaux-regime-non-choisi`, `images-module-1d/images-module-03-E3.1-parametres-fiscaux-saint-martin-et-societe-mixte`, `images-module-1d/images-module-03-E3.1-parametres-fiscaux-societe-non-validee` | Paramètres fiscaux de la société |
| E9.9 | `images-module-1d/images-module-09-E9.9-parametres-fiscaux-rythme-de-l-e-reporting` | Paramètres fiscaux de la société |
| F3.1 | `images-module-03/F3.1-parametres-fiscaux-cinq-regimes-et-rythme` | Paramètres fiscaux de la société |
| F3.2 | `images-module-03/F3.2-parametres-fiscaux-mentions-du-cibs` | Paramètres fiscaux de la société |
| F3.3 | `images-module-03/F3.3-parametres-fiscaux-regime-exige-avant-la-premiere-vente` | Paramètres fiscaux de la société |
| F3.5 | `images-module-03/F3.5-parametres-fiscaux-enregistrer-ouvre-la-fenetre-datee` | Paramètres fiscaux de la société |
| N17.8 | `images-module-17/N17.8-ajouter-un-compte-de-paiement-des-impots`, `images-module-17/N17.8-compte-de-paiement-retire`, `images-module-17/N17.8-reglages-fiscaux-comptes-de-paiement-des-impots`, `images-module-17/N17.8-retirer-un-compte-de-paiement-fenetre` | Paramètres fiscaux de la société ; Comptes de paiement des impôts |
| N3.1 | `images-module-20b/F20b.4-N3.1-regime-de-tva-activite-exoneree-justificatif`, `images-module-20b/F20b.4-N3.1-regime-de-tva-activite-exoneree-sans-motif-justificatif`, `images-module-20b/F20b.4-N3.1-regime-de-tva-concurrence-justificatif`, `images-module-20b/F20b.4-N3.1-regime-de-tva-deja-prevu-justificatif`, `images-module-20b/F20b.4-N3.1-regime-de-tva-franchise-justificatif`, `images-module-20b/F20b.4-N3.1-regime-de-tva-justificatif`, `images-module-20b/F20b.4-N3.1-regime-de-tva-option-pour-la-tva-justificatif`, `images-module-20b/F20b.4-N3.1-regime-de-tva-refus-date-documents-justificatif`, `images-module-20b/F20b.4-N3.1-regime-de-tva-refus-date-justificatif`, `images-module-20b/F20b.4-N3.1-regime-de-tva-remboursement-forfaitaire-justificatif`, `images-module-20b/F20b.4-N3.1-regime-de-tva-retour-franchise-refuse-justificatif`, `images-module-20b/F20b.4-N3.1-regime-de-tva-simplifie-agricole-justificatif`, `images-module-03/N3.1-regime-de-tva`, `images-module-03/N3.1-regime-de-tva-activite-exoneree`, `images-module-03/N3.1-regime-de-tva-activite-exoneree-sans-motif`, `images-module-03/N3.1-regime-de-tva-concurrence`, `images-module-03/N3.1-regime-de-tva-deja-prevu`, `images-module-03/N3.1-regime-de-tva-franchise`, `images-module-03/N3.1-regime-de-tva-option-pour-la-tva`, `images-module-03/N3.1-regime-de-tva-refus-date`, `images-module-03/N3.1-regime-de-tva-refus-date-documents`, `images-module-03/N3.1-regime-de-tva-remboursement-forfaitaire`, `images-module-03/N3.1-regime-de-tva-retour-franchise-refuse`, `images-module-03/N3.1-regime-de-tva-simplifie-agricole` | Paramètres fiscaux de la société |
| N3.10 | `images-module-03/N3.10-assujetti-unique-entree`, `images-module-03/N3.10-assujetti-unique-sortie` | Paramètres fiscaux de la société |
| N3.11 | `images-module-03/N3.11-documents-a-verifier-assujetti-unique`, `images-module-03/N3.11-documents-a-verifier-franchise`, `images-module-03/N3.11-documents-a-verifier-loi-retroactive` | Paramètres fiscaux de la société |
| N3.12 | `images-module-03/N3.12-fenetre-regime-d-imposition-des-benefices` | Paramètres fiscaux de la société |
| N3.2 | `images-module-03/N3.2-rythme-de-la-ca3-option-mensuel`, `images-module-03/N3.2-rythme-de-la-ca3-passage-d-office`, `images-module-03/N3.2-rythme-de-la-ca3-refus-date`, `images-module-03/N3.2-rythme-de-la-ca3-retour-trimestriel` | Paramètres fiscaux de la société |
| N3.3 | `images-module-03/N3.3-option-pour-les-debits-opter`, `images-module-03/N3.3-option-pour-les-debits-refus`, `images-module-03/N3.3-option-pour-les-debits-renoncer` | Paramètres fiscaux de la société |
| N3.4 | `images-module-03/N3.4-motifs-d-exoneration`, `images-module-03/N3.4-motifs-d-exoneration-dernier-motif`, `images-module-03/N3.4-motifs-d-exoneration-retrait-refuse`, `images-module-03/N3.4-motifs-d-exoneration-societe-mixte`, `images-module-03/N3.4-motifs-d-exoneration-vide` | Paramètres fiscaux de la société |
| N3.5 | `images-module-03/N3.5-franchise-en-base`, `images-module-03/N3.5-franchise-en-base-annee-de-debut`, `images-module-03/N3.5-franchise-en-base-certifier`, `images-module-03/N3.5-franchise-en-base-finie`, `images-module-03/N3.5-franchise-en-base-hors-territoire`, `images-module-03/N3.5-franchise-en-base-jamais`, `images-module-03/N3.5-franchise-en-base-ma-profession`, `images-module-03/N3.5-franchise-en-base-profession`, `images-module-03/N3.5-franchise-en-base-signaler-annee-en-cours`, `images-module-03/N3.5-franchise-en-base-signaler-annee-precedente` | Franchise en base ; Toutes vos ventesiComptent : vos ventes taxables, la restauration sur place et l’hébergement avec les biens, les exports ; Vos servicesiComptent : vos prestations de services taxa… |
| N3.6 | `images-module-03/N3.6-changement-numero-tgca-ou-etat-mensuel-trimestri`, `images-module-03/N3.6-changement-numero-tgca-ou-etat-mensuel-trimestri-apres`, `images-module-03/N3.6-tgca-de-saint-martin`, `images-module-03/N3.6-tgca-de-saint-martin-changer` | Paramètres fiscaux de la société |
| N3.7 | `images-module-03/N3.7-historique-des-reglages-fiscaux`, `images-module-03/N3.7-historique-des-reglages-fiscaux-corriger`, `images-module-03/N3.7-historique-des-reglages-fiscaux-refus`, `images-module-03/N3.7-historique-des-reglages-fiscaux-vide` | Historique des réglages fiscaux |
| N3.8 | `images-module-03/N3.8-fin-de-l-exercice-en-cours`, `images-module-03/N3.8-fin-de-l-exercice-en-cours-premier-exercice`, `images-module-03/N3.8-fin-de-l-exercice-en-cours-quatre-dates` | Paramètres fiscaux de la société |
| R13.1 | `images-module-13/R13.1-regime-de-tva-societe-du-cabinet`, `images-module-13/R13.1-regime-de-tva-societe-du-cabinet-apres` | Paramètres fiscaux de la société |

## Boutons qui ouvrent

- « i » (E3.1)
- « Motifs d’exonération » (E3.1) : N3.4 · Motifs d’exonération
- « Ouvrir l’historique » (N3.1) : N3.7 · Historique des réglages fiscaux
- « Avocat, auteur ou artiste-interprète ? » (N3.1) : N3.5 · Franchise en base
- « Gestes du motif « Soins à finalité thérapeutique des professions de santé » » (N3.4)
- « Gestes du motif « Prothèses dentaires » » (N3.4)
- « Ma profession » (N3.5) : N3.5 · Ma profession
- « Voir l’historique des réglages » (N3.5) : N3.7 · Historique des réglages fiscaux
- « Tout » (N3.7)
- « Régime » (N3.7)
- « Rythme » (N3.7)
- « Débits » (N3.7)
- « Motifs » (N3.7)
- « Franchise » (N3.7)
- « TGCA » (N3.7)
- « Exercice » (N3.7)
- « Assujetti unique » (N3.7)
- « Gestes du réglage » (N3.7)

## Mène à

- `cabinet/accueil` : « Annuler », « Fermer »
- `societe/credit-de-tva-et-prorata` : « Prorata de déduction »
- `societe/tva` : « Voir la page TVA »

## Tables

- `regimes_tva_societe` : les réglages fiscaux datés de la société, une ligne par réglage et par date d'effet ; une saisie fausse s'annule par une ligne d'annulation.
- `taux_tva_territoires` : les taux de TVA de chaque territoire et de chaque pays de l'Union, et les taux de la TGCA de Saint-Martin, avec leurs dates.
- `verifications_documents` : « C'est vérifié » sur les documents émis depuis la date d'effet passée d'un réglage fiscal ou d'une version des règles, que l'« À faire » listait.

## Lot

- L10, L35, L16, L11

## Fichiers communs

- `commun/isolation`, `commun/isolation-espace-de-la-societe`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/demandes-repetees`, `commun/versions-des-regles-fiscales`, `commun/ventes-hors-de-france`, `commun/isolation-cabinets`, `commun/double-authentification`, `commun/ouvertures-de-l-editeur`, `commun/organisation`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

<!-- RÈGLES -->
lois-a-relire.md:27
lois-a-relire.md:29
lois-a-relire.md:30
lois-a-relire.md:31
lois-a-relire.md:32
lois-a-relire.md:33
lois-a-relire.md:34
lois-a-relire.md:35
lois-a-relire.md:36
lois-a-relire.md:37
lois-a-relire.md:38
societe-et-etablissements.md:56
societe-et-etablissements.md:57
societe-et-etablissements.md:58
societe-et-etablissements.md:59
societe-et-etablissements.md:60
societe-et-etablissements.md:61
societe-et-etablissements.md:62
societe-et-etablissements.md:63
societe-et-etablissements.md:68
societe-et-etablissements.md:69
societe-et-etablissements.md:70
societe-et-etablissements.md:71
societe-et-etablissements.md:72
societe-et-etablissements.md:73
societe-et-etablissements.md:74
societe-et-etablissements.md:75
societe-et-etablissements.md:76
societe-et-etablissements.md:77
societe-et-etablissements.md:78
societe-et-etablissements.md:79
societe-et-etablissements.md:80
societe-et-etablissements.md:81
societe-et-etablissements.md:82
societe-et-etablissements.md:83
societe-et-etablissements.md:84
societe-et-etablissements.md:85
societe-et-etablissements.md:86
societe-et-etablissements.md:87
societe-et-etablissements.md:88
societe-et-etablissements.md:89
societe-et-etablissements.md:90
societe-et-etablissements.md:91
societe-et-etablissements.md:92
tva-exigible-et-regimes.md:59
tva-exigible-et-regimes.md:60
tva-exigible-et-regimes.md:61
tva-exigible-et-regimes.md:62
tva-exigible-et-regimes.md:63
tva-exigible-et-regimes.md:64
tva-exigible-et-regimes.md:65
tva-exigible-et-regimes.md:66
tva-exigible-et-regimes.md:67
tva-exigible-et-regimes.md:68
tva-exigible-et-regimes.md:69
tva-exigible-et-regimes.md:70
tva-exigible-et-regimes.md:71
tva-exigible-et-regimes.md:72
tva-exigible-et-regimes.md:73
tva-exigible-et-regimes.md:74
tva-exigible-et-regimes.md:75
tva-exigible-et-regimes.md:77
tva-exigible-et-regimes.md:78
tva-exigible-et-regimes.md:79
tva-exigible-et-regimes.md:80
tva-exigible-et-regimes.md:81
tva-exigible-et-regimes.md:82
tva-exigible-et-regimes.md:83
tva-exigible-et-regimes.md:84
tva-exigible-et-regimes.md:86
tva-exigible-et-regimes.md:87
tva-exigible-et-regimes.md:88
tva-exigible-et-regimes.md:89
tva-exigible-et-regimes.md:90
tva-exigible-et-regimes.md:91
tva-exigible-et-regimes.md:92
tva-exigible-et-regimes.md:93
tva-exigible-et-regimes.md:94
tva-exigible-et-regimes.md:95
tva-exigible-et-regimes.md:96
