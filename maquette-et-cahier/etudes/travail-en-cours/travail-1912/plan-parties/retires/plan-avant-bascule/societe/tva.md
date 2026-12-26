---
paths:
  - "app/Domain/Tva/**/PageTva*"
  - "app/Domain/Tva/**/TvaDeLaPeriode*"
  - "app/Domain/Tva/**/Exigibilite*"
  - "app/Domain/Tva/**/EcheanceTva*"
  - "app/Domain/Tva/**/CompteDePaiementDesImpots*"
  - "app/Filament/Societe/**/Tva*"
  - "tests/**/TvaSociete*"
  - "database/migrations/*_create_comptes_paiement_impots_table.php"
  - "database/migrations/*_create_releves_marge_globale_table.php"
  - "database/migrations/*_create_repartitions_encaissements_table.php"
  - "database/migrations/*_create_totaux_ventes_union_mois_table.php"
---

# TVA

Page « TVA » de la société : TVA de chaque période, exigibilité, échéances, crédit de départ à vérifier, accord du propriétaire sur une déclaration préparée et compte de paiement des impôts, ventes dans l'Union et e-reporting ; elle mène à la déclaration CA3, au crédit de TVA et au guichet unique.

## Boutons qui l’ouvrent

- « TVA » (entrée de menu) : Propriétaire et administrateur de tous les établissements
- « TVA (onglet du dossier, espace du cabinet) » (onglet du dossier) : Équipe du dossier
- « Cadre rouge d’une ouverture : TVA » (page hors menu) : Opérateur de l’éditeur qui a pris l’ouverture, en lecture seule, 24 heures au plus (la page s’ouvre depuis editeur/ouvertures, où sont les écrans N25.11-cadre-rouge-*)

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Modifier (crédit de départ) | C10.3, E10.3, E14.2, E7.9, F10.10, F10.2, F10.3, N14.2 | La fenêtre modifie ou indique le crédit de TVA de départ. | `credits_de_tva` | prorata-et-credit-de-tva.md:42, prorata-et-credit-de-tva.md:43 |
| Confirmer le crédit | E14.2, N14.2 | Le comptable confirme le crédit de TVA de départ saisi par le propriétaire. | `credits_de_tva` | prorata-et-credit-de-tva.md:43, prorata-et-credit-de-tva.md:45 |
| Noter une CA3 | E14.2, N14.2 | La fenêtre note la CA3 déposée hors de PILIQI, avec la double authentification, et passe son écriture de liquidation. | `declarations_fiscales`, `valeurs_declaration`, `remboursements_credit_tva`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `fichiers_en_controle_societe` | declaration-de-tva.md:52, declaration-de-tva.md:53, declaration-de-tva.md:54, comptabilite.md:52 |
| Indiquer mon crédit de TVA | E17.1, E3.10, F17.4, F3.15, N17.8 | La fenêtre enregistre le crédit de TVA de la dernière déclaration. | `credits_de_tva` | prorata-et-credit-de-tva.md:42, prorata-et-credit-de-tva.md:45 |
| Donner mon accord | E17.1, N17.8 | La fenêtre, avec la double authentification, donne l’accord du propriétaire sur la CA3 préparée, avec le compte et le montant de chaque télérèglement. | `declarations_fiscales` | declaration-de-tva.md:36, declaration-de-tva.md:48 |
| Poser une question | E17.1, N17.8 | La fenêtre pose au comptable une question à la place de l’accord, avec la double authentification. | `declarations_fiscales` | declaration-de-tva.md:36 |
| Enregistrer la correction | N14.2 | Corrige le crédit de TVA de départ, avec un motif. | `credits_de_tva` | prorata-et-credit-de-tva.md:43 |
| Indiquer le crédit de TVA | R17.1 | La fenêtre indique le crédit de TVA de départ, depuis le dossier. | `credits_de_tva` | prorata-et-credit-de-tva.md:42, prorata-et-credit-de-tva.md:43 |
| Valider et envoyer au client | R17.1 | Valide la CA3 préparée et l’envoie au client pour son accord. | `declarations_fiscales` | declaration-de-tva.md:33, declaration-de-tva.md:36 |
| Recalculer | R17.1 | Recalcule la CA3 préparée dont un montant a changé ; l’accord donné tombe. | `declarations_fiscales`, `valeurs_declaration` | declaration-de-tva.md:38 |
| Préparer la déclaration | R17.1 | Prépare la CA3 de la période et fige ses montants. | `declarations_fiscales`, `valeurs_declaration` | declaration-de-tva.md:27, declaration-de-tva.md:33, declaration-de-tva.md:38 |
| Télétransmettre | R17.1 | Télétransmet la CA3 accordée par le partenaire EDI ; à l’accusé de la DGFiP, son écriture de liquidation est passée et la demande de remboursement de la ligne 26 naît. | `declarations_fiscales`, `transmissions_edi`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `remboursements_credit_tva`, `echanges_interfaces` | declaration-de-tva.md:31, declaration-de-tva.md:36, comptabilite.md:52 |
| Relancer le client | R17.1 | Renvoie au propriétaire l’avis d’accord attendu, une fois par jour au plus. | `declarations_fiscales` | declaration-de-tva.md:36 |
| Enregistrer la note | R17.1 | Note la CA3 déposée hors de PILIQI et passe son écriture de liquidation. | `declarations_fiscales`, `valeurs_declaration`, `remboursements_credit_tva`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `fichiers_en_controle_societe` | declaration-de-tva.md:52, declaration-de-tva.md:53, declaration-de-tva.md:54, comptabilite.md:52 |
| Reprendre la déclaration | R17.1 | Reprend une CA3 rejetée pour la préparer de nouveau. | `declarations_fiscales` | declaration-de-tva.md:40 |

### Sans effet

- Ajouter cette fonction
- Modifier (charges)
- Télécharger
- Corriger
- Télécharger (CSV)
- Télécharger (XLSX)
- Répondre à la question
- Noter le dépôt
- Télécharger les deux dépôts
- Télécharger le compte rendu du partenaire EDI

## Tâches

- `comptes_paiement_impots` : écrits par « Enregistrer le compte » et « Retirer le compte » de « Paramètres fiscaux » (societe/parametres-fiscaux). (declaration-de-tva.md:47)
- `releves_marge_globale` : le relevé de la marge globale, calculé une seule fois à la clôture de la période. (tva-sur-la-marge.md:39)
- `repartitions_encaissements` : écrite à chaque paiement, contre-passation, avoir et emploi d’un crédit, avec l’opération elle-même. (tva-exigible-et-regimes.md:36, tva-exigible-et-regimes.md:46)
- `totaux_ventes_union_mois` : tenus à chaque émission d’un document d’une vente dans l’Union. (territoires-et-ventes-hors-de-france.md:115)

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| C10.3 | `images-module-10/C10.3-tva-ca3-avoirs-en-b5-et-ligne-21` | TVA ; TVA de novembre 2027 · CA3 ; Déclaration CA3 · calculée en direct depuis la comptabilité ; Comment ce montant est calculé ; Règles appliquées ; Votre crédit de TVA ; Déclarations de TVA 2027 |
| C21 | `images-module-1d/images-module-24-C21-tva-apres-retrait` | TVA ; Déclarations de TVA notées en 2027 |
| E10.3 | `images-module-1d/images-module-10-E10.3-tva-ligne-19-immobilisations`, `images-module-1d/images-module-10-E10.3-tva-regularisation-et-retard`, `images-module-1d/images-module-10-E10.3-tva-remboursement-forfaitaire-agricole`, `images-module-1d/images-module-10-E10.3-tva-simplifie-agricole`, `images-module-10/E10.3-tva-societe-suspendue` | TVA ; TVA de novembre 2027 · CA3 ; Déclaration CA3 · calculée en direct depuis la comptabilité ; Comment ce montant est calculé ; Règles appliquées ; Votre crédit de TVA ; Déclarations de TVA 2027 ;… |
| E14.2 | `images-module-1d/images-module-17-F17.4-E14.2-tva-credit-a-verifier` | SARL Troc Multimédia ; Noter une CA3 ; TVA du 4e trimestre 2027 · CA3 ; Déclaration CA3 · estimation de la période en cours ; Comment ce montant est calculé ; Règles appliquées ; Crédit de TVA de dép… |
| E17.1 | `images-module-1d/images-module-17-E17.1-tva-de-la-societe-en-attente-de-votre-accord`, `images-module-1d/images-module-17-E17.1-tva-de-la-societe-rejetee`, `images-module-18/F18.14-E17.1-declarations-accord-donne-et-prelevement-prevu`, `images-module-18/F18.14-E17.1-declarations-depot-qui-remplace-et-rectificative`, `images-module-18/F18.14-E17.1-declarations-teletransmise-par-le-partenaire-edi` | TVA ; TVA de novembre 2027 · CA3 ; Déclaration CA3 · calculée en direct depuis la comptabilité ; Comment ce montant est calculé ; Règles appliquées ; Votre crédit de TVA ; Déclarations de TVA 2027 ;… |
| E3.10 | `images-module-1d/images-module-03-E3.10-tva-societe-jour-de-depot-non-saisi`, `images-module-1d/images-module-03-E3.10-tva-societe-sans-tva`, `images-module-1d/images-module-03-E3.10-tva-societe-simplifie-jusqu-a-la-cloture` | TVA ; Règles appliquées ; TVA du 4e trimestre 2027 · CA3 ; Déclaration CA3 · estimation de la période en cours ; Comment ce montant est calculé ; Votre crédit de TVA ; Déclarations de TVA 2027 |
| E7.9 | `images-module-1d/images-module-07-E7.9-tva-de-la-societe-ventes-dans-l-union` | TVA ; TVA de novembre 2027 · CA3 ; Déclaration CA3 · calculée en direct depuis la comptabilité ; Comment ce montant est calculé ; Règles appliquées ; Ventes dans l’Union ; Votre crédit de TVA ; Décla… |
| F10.10 | `images-module-10/F10.10-tva-regles-appliquees` | TVA ; TVA de novembre 2027 · CA3 ; Déclaration CA3 · calculée en direct depuis la comptabilité ; Comment ce montant est calculé ; Règles appliquées ; Votre crédit de TVA ; Déclarations de TVA 2027 |
| F10.2 | `images-module-10/F10.2-tva-declaration-calculee-depuis-vos-pieces` | TVA ; TVA de novembre 2027 · CA3 ; Déclaration CA3 · calculée depuis vos ventes, vos achats et vos charges enregistrés dans PILIQI ; Comment ce montant est calculé ; Règles appliquées ; Votre crédit… |
| F10.3 | `images-module-10/F10.3-tva-estimation-unique` | TVA ; TVA de novembre 2027 · CA3 ; Déclaration CA3 · calculée en direct depuis la comptabilité ; Comment ce montant est calculé ; Règles appliquées ; Votre crédit de TVA ; Déclarations de TVA 2027 |
| F10.4 | `images-module-10/F10.4-tva-ligne-26-remboursement-demande` | TVA ; Déclaration CA3 · extrait des lignes 16 à 27 |
| F17.4 | `images-module-17/F17.2-F17.3-F17.4-081-tva-du-mois` | TVA ; TVA de novembre 2027 · CA3 ; Déclaration CA3 · montants de la période, calculés par PILIQI ; Comment ce montant est calculé ; Règles appliquées ; Votre crédit de TVA ; Déclarations de TVA 2027 |
| F3.15 | `images-module-03/F3.15-tva-de-la-societe-echeance-vers-le` | TVA ; TVA du 4e trimestre 2027 · CA3 ; Déclaration CA3 · estimation de la période en cours ; Comment ce montant est calculé ; Règles appliquées ; Votre crédit de TVA ; Déclarations de TVA 2027 |
| N14.2 | `images-module-14/N14.2-fenetre-corriger-credit-tva-depart-avec-motif-ob` | SARL Troc Multimédia ; Noter une CA3 ; TVA du 4e trimestre 2027 · CA3 ; Déclaration CA3 · estimation de la période en cours ; Comment ce montant est calculé ; Règles appliquées ; Crédit de TVA de dép… |
| N14.4 | `images-module-14/N14.4-lien-sans-tous-les-etablissements`, `images-module-14/N14.4-tva-sur-la-marge-cabinet`, `images-module-14/N14.4-ventes-dans-l-union-et-e-reporting-cabinet` | SAS Mobile Express ; TVA sur la marge, par mois et par taux ; SAS Lebrun Mobile ; Ventes dans l’Union européenne ; E-reporting du mois |
| N14.5 | `images-module-14/N14.5-guichet-unique-oss-cabinet` | SAS Lebrun Mobile ; Ventes dans l’Union européenne ; Guichet unique (OSS) ; E-reporting du mois |
| N17.8 | `images-module-17/N17.8-accord-sur-une-rectificative-a-la-baisse` | TVA ; TVA de novembre 2027 · CA3 ; Déclaration CA3 · calculée en direct depuis la comptabilité ; Comment ce montant est calculé ; Règles appliquées ; Votre crédit de TVA ; Déclarations de TVA 2027 |
| N7.9 | `images-module-07/N7.9-ventes-dans-l-union`, `images-module-07/N7.9-ventes-dans-l-union-aucune-vente` | Ventes dans l’Union ; Livraisons intracommunautaires ; Services autoliquidés par le client |
| R17.1 | `images-module-26b/F14.11a-R17.1-tva-preparee`, `images-module-17/R17.1-tva-a-preparer`, `images-module-17/R17.1-tva-accord-donne`, `images-module-17/R17.1-tva-collaboratrice-prepare-sans-valider`, `images-module-17/R17.1-tva-envoyee-pour-accord`, `images-module-17/R17.1-tva-lettre-de-mission-non-signee`, `images-module-17/R17.1-tva-lien-partiel`, `images-module-17/R17.1-tva-noter-le-depot`, `images-module-17/R17.1-tva-preparee`, `images-module-17/R17.1-tva-rectificative-a-la-baisse`, `images-module-17/R17.1-tva-rectificative-apres-la-date-limite`, `images-module-17/R17.1-tva-rejetee`, `images-module-17/R17.1-tva-rejetee-apres-l-echeance`, `images-module-17/R17.1-tva-relance-envoyee`, `images-module-17/R17.1-tva-remplace-un-depot`, `images-module-17/R17.1-tva-sans-chef-de-mission`, `images-module-17/R17.1-tva-sans-signataire`, `images-module-17/R17.1-tva-societe-suspendue`, `images-module-17/R17.1-tva-teletransmise`, `images-module-17/R17.1-tva-trimestrielle-marge-et-ventes-dans-l-union` | SAS Atelier Morel ; TVA de novembre 2027 · CA3 ; TVA de la période, calculée par PILIQI sur les ventes et les charges enregistrées ; Comment ce montant est calculé ; Règles appliquées ; Le crédit de… |

## Boutons qui ouvrent

- « Pièces » (E14.2)
- « Comptes » (E14.2)
- « TVA » (E14.2)
- « Ventes dans l’Union » (E7.9) : N7.9 · Ventes dans l’Union
- « Ventes et achats » (N14.2)
- « Charges » (N14.2)
- « i » (N14.4)
- « Fiche » (R17.1)
- « Banque » (R17.1)
- « Écritures » (R17.1)
- « Mission » (R17.1)
- « Échanges » (R17.1)

## Mène à

- `cabinet/banque` : « Banque »
- `cabinet/comptes` : « Comptes »
- `cabinet/conseil-et-is` : « Conseil et IS »
- `cabinet/controles` : « Contrôles »
- `cabinet/declaration` : « Préparer la déclaration », « TVA »
- `cabinet/dossiers` : « Dossiers »
- `cabinet/echanges` : « Poser une question », « Répondre à la question », « Échanges »
- `cabinet/ecritures` : « Écritures »
- `cabinet/fiche` : « Fiche »
- `cabinet/juridique` : « Juridique »
- `cabinet/mission` : « Mission »
- `cabinet/paie-et-dsn` : « Contrôles », « Juridique », « Paie et DSN », « Synthèse »
- `cabinet/pieces` : « Pièces »
- `cabinet/synthese` : « Synthèse », « Valider et envoyer au client »
- `cabinet/ventes-et-achats` : « Ventes et achats »
- `societe/charges` : « Charges », « Modifier »
- `societe/credit-de-tva-et-prorata` : « Indiquer mon crédit de TVA », « Modifier », « Voir la demande et la décision », « voir »
- `societe/declaration-ca3` : « Donner mon accord »
- `societe/guichet-unique-oss` : « Ventes à distance dans l’Union »

## Tables

- `comptes_paiement_impots` : les comptes bancaires de la société que la DGFiP prélève pour la TVA d'une déclaration télétransmise, trois au plus en service ; un changement crée un autre compte et retire l'ancien.
- `releves_marge_globale` : le relevé de la marge globale d'une période, une ligne par taux du bien neuf sous un même numéro, calculé une seule fois à la clôture de la période.
- `repartitions_encaissements` : ce que chaque événement encaisse ou déplace d'une facture, d'un ticket ou d'un acompte, par part et par taux, calculé une fois et gardé.
- `totaux_ventes_union_mois` : totaux d'un mois des ventes dans l'Union, par liste et par numéro de TVA du client, tenus à chaque émission, pour la page « Ventes dans l'Union » de la société.

## Lot

- L35, L22, L23, L60

## Fichiers communs

- `commun/isolation`, `commun/isolation-espace-de-la-societe`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/demandes-repetees`, `commun/isolation-cabinets`, `commun/ecritures-comptables`, `commun/versions-des-regles-fiscales`, `commun/ventes-hors-de-france`, `commun/double-authentification`, `commun/tva-sur-la-marge`, `commun/ouvertures-de-l-editeur`, `commun/lecture-seule-et-fermeture`, `commun/organisation`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

<!-- RÈGLES -->
declaration-de-tva.md:12
declaration-de-tva.md:13
declaration-de-tva.md:14
declaration-de-tva.md:15
declaration-de-tva.md:16
declaration-de-tva.md:17
declaration-de-tva.md:18
declaration-de-tva.md:19
declaration-de-tva.md:20
declaration-de-tva.md:21
declaration-de-tva.md:22
declaration-de-tva.md:23
declaration-de-tva.md:24
declaration-de-tva.md:25
emails-audit-fichiers.md:81
tva-exigible-et-regimes.md:14
tva-exigible-et-regimes.md:15
tva-exigible-et-regimes.md:16
tva-exigible-et-regimes.md:17
tva-exigible-et-regimes.md:18
tva-exigible-et-regimes.md:19
tva-exigible-et-regimes.md:20
tva-exigible-et-regimes.md:21
tva-exigible-et-regimes.md:22
tva-exigible-et-regimes.md:23
tva-exigible-et-regimes.md:24
tva-exigible-et-regimes.md:25
tva-exigible-et-regimes.md:26
tva-exigible-et-regimes.md:27
tva-exigible-et-regimes.md:28
tva-exigible-et-regimes.md:29
tva-exigible-et-regimes.md:30
tva-exigible-et-regimes.md:31
tva-exigible-et-regimes.md:32
tva-exigible-et-regimes.md:33
tva-exigible-et-regimes.md:34
tva-exigible-et-regimes.md:36
tva-exigible-et-regimes.md:37
tva-exigible-et-regimes.md:38
tva-exigible-et-regimes.md:39
tva-exigible-et-regimes.md:40
tva-exigible-et-regimes.md:41
tva-exigible-et-regimes.md:42
tva-exigible-et-regimes.md:43
tva-exigible-et-regimes.md:44
tva-exigible-et-regimes.md:45
tva-exigible-et-regimes.md:46
tva-exigible-et-regimes.md:47
tva-exigible-et-regimes.md:48
tva-exigible-et-regimes.md:49
tva-exigible-et-regimes.md:50
tva-exigible-et-regimes.md:51
tva-exigible-et-regimes.md:52
tva-exigible-et-regimes.md:53
tva-exigible-et-regimes.md:54
tva-exigible-et-regimes.md:55
tva-exigible-et-regimes.md:56
tva-exigible-et-regimes.md:57
