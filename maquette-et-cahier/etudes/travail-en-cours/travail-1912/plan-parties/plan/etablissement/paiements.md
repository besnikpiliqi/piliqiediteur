---
paths:
  - "app/Domain/Facturation/**/*{Paiement,ContrePass,Recu,PartDeReglement,EncaisserEnPlusieursModes}*"
  - "app/Filament/App/**/*{Paiement,ContrePass,Recu,PartDeReglement,EncaisserEnPlusieursModes}*"
  - "app/Policies/*{Paiement,ContrePass,Recu,PartDeReglement,EncaisserEnPlusieursModes}*"
  - "tests/**/*{Paiement,ContrePass,Recu,PartDeReglement,EncaisserEnPlusieursModes}*"
  - "database/migrations/*_create_lignes_recu_paiement_table.php"
  - "database/migrations/*_create_paiement_allocations_table.php"
  - "database/migrations/*_create_paiements_table.php"
  - "database/migrations/*_create_recus_paiement_table.php"
  - "database/migrations/*_create_totaux_a_encaisser_table.php"
  - "database/migrations/*_create_totaux_encaissements_jour_table.php"
---

# Paiements

Paiements de l’établissement (route `paiements`) : liste et fiche d’un paiement, « Nouveau paiement » (mode « Paiement en ligne » compris), reçus, contre-passations, paiements notés hors de la caisse. Les modes de règlement, les plafonds des espèces, l’acompte et le crédit d’avoir sont dans `commun/encaissements`.

## Boutons qui l’ouvrent

- « Paiements » (entrée de menu) : Menus de la maquette : propriétaire, administrateur, responsable, vendeur, observateur, propriétaire d’un cabinet (établissement du cabinet). Accès : selon les autorisations d’établissement cochées (`comptes-et-equipe.md`) ; encaisser : un compte autorisé à vendre (`paiements-et-avoirs.md`, « Qui encaisse »).

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Envoyer | E6.11 | Envoie au client le lien de paiement de la facture. | `envois_documents`, `liens_paiement` | `paiements-et-avoirs.md:16`, `integrations-et-paiement-en-ligne.md:34` |
| Créer | E6.11, F6.6, N6.8 | Enregistre le paiement et son imputation sur les factures du client, avec son reçu. | `paiements`, `paiement_allocations`, `recus_paiement`, `lignes_recu_paiement`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_encaissements_jour`, `totaux_a_encaisser`, `repartitions_encaissements`, `totaux_micro_jour`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `liens_paiement`, `totaux_pieces_jour`, `clotures_caisse_personnelles_paiements`, `factures`, `totaux_ventes_taux_jour`, `chantiers` | `paiements-et-avoirs.md:19`, `paiements-et-avoirs.md:21` |
| Contre-passer | E6.3, E6.5, N6.5 | Enregistre le paiement opposé, avec son motif, et remet dû ce qu’il réglait. | `paiements`, `paiement_allocations`, `recus_paiement`, `lignes_recu_paiement`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_encaissements_jour`, `totaux_a_encaisser`, `repartitions_encaissements`, `totaux_micro_jour`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `liens_paiement`, `totaux_avoirs_ouverts`, `totaux_pieces_jour`, `clotures_caisse_personnelles_paiements`, `factures`, `totaux_ventes_taux_jour`, `chantiers`, `avoirs` | `paiements-et-avoirs.md:53`, `paiements-et-avoirs.md:54`, `paiements-et-avoirs.md:55` |
| Encaisser l’acompte | N6.8 | Enregistre l’acompte du devis, avec sa facture d’acompte pour un professionnel ou son reçu d’acompte pour un particulier. | `paiements`, `paiement_allocations`, `recus_paiement`, `lignes_recu_paiement`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_encaissements_jour`, `totaux_a_encaisser`, `repartitions_encaissements`, `totaux_micro_jour`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `liens_paiement`, `factures`, `lignes_facture`, `totaux_pieces_jour`, `clotures_caisse_personnelles_paiements`, `totaux_ventes_taux_jour`, `transmissions_pdp` | `documents-de-vente.md:110`, `paiements-et-avoirs.md:48` |

### Sans effet

- Encaisser un acompte
- Copier le lien
- Envoyer par e-mail
- Télécharger le reçu (PDF)
- Créer le devis

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E26.5 | `images-module-1d/images-module-26-E26.5-liste-paiements-telephone` | Paiements |
| E6.11 | `images-module-1d/images-module-06-E6.11-paiement-aucun-document-du`, `images-module-1d/images-module-06-E6.11-paiement-en-ligne-choisi`, `images-module-1d/images-module-06-E6.11-paiement-en-ligne-envoyer-par-e-mail`, `images-module-1d/images-module-06-E6.11-paiement-en-ligne-lien-et-qr-code`, `images-module-1d/images-module-06-E6.11-paiement-en-ligne-paye`, `images-module-1d/images-module-06-E6.11-paiement-en-ligne-sans-compte-stripe`, `images-module-1d/images-module-06-E6.11-paiement-lecture-seule`, `images-module-1d/images-module-06-E6.11-paiement-refus-especes`, `images-module-1d/images-module-06-E6.11-paiement-titres-restaurant-et-bulle` | Nouveau paiement ; Paiement ; Imputation ; Facture à payer en ligne |
| E6.3 | `images-module-1d/images-module-06-E6.3-contre-passer-motif` | Paiement du 03/12/2027 ; Paiement ; Documents réglés |
| E6.5 | `images-module-1d/images-module-06-E6.5-fiche-paiement-recu`, `images-module-1d/images-module-06-E6.5-paiements-encaisser-un-acompte`, `images-module-1d/images-module-06-E6.5-paiements-modes-et-cloture`, `images-module-1d/images-module-06-E6.5-paiements-motif-de-la-contre-passation` | Paiement du 27/11/2027 ; Paiement ; Documents réglés ; Paiements |
| F23.1 | `images-module-23/F23.1-paiements-liste-filtre-paiement-en-ligne` | Paiements |
| F6.12 | `images-module-06/F6.12-paiements-sans-encadre-propose` | Paiements |
| F6.6 | `images-module-06/F6.6-paiement-tous-les-clients` | Nouveau paiement ; Paiement ; Imputation |
| N26.20 | `images-module-26/N26.20-paiements-panneau-etablissement-vue-fontaine-adm`, `images-module-26/N26.20-paiements-panneau-etablissement-vue-s-haddad-pro` | Paiements |
| N6.10 | `images-module-06/N6.10-paiements-etablissement-montreuil-vu-s-haddad-pr` | Paiements |
| N6.5 | `images-module-06/N6.5-pdf-recu-paiement-serie-rp` | Paiement du 27/11/2027 ; Paiement ; Documents réglés |
| N6.8 | `images-module-06/N6.8-acompte-depasse-le-devis`, `images-module-06/N6.8-acompte-devis-expire`, `images-module-06/N6.8-acompte-particulier`, `images-module-06/N6.8-acompte-professionnel`, `images-module-06/N6.8-acompte-refus-especes`, `images-module-06/N6.8-acompte-sans-devis` | Nouveau paiement ; Paiement ; Imputation |

## Boutons qui ouvrent

- « Nouveau paiement N » (E26.5) : E6.11 · Nouveau paiement
- « Paiements 864 98 737,09 € reçus » (E26.5)
- « Aujourd’hui 59,70 € 2 paiements » (E26.5)
- « Espèces 27 691,78 € 225 paiements » (E26.5)
- « Contre-passations 0 Aucune correction » (E26.5)
- « Colonnes » (E26.5)
- « Reçu le ↓ » (E26.5)
- « Client ↕ » (E26.5)
- « Mode ↕ » (E26.5)
- « Montant ↕ » (E26.5)
- « Référence ↕ » (E26.5)
- « Enregistré par ↕ » (E26.5)
- « Voir le paiement du 03/12/2027 » (E26.5) : E6.5 · Paiement
- « 1 » (E26.5)
- « Suivant » (E26.5)
- « Paiements » (E6.11) : E6.5 · Paiements
- « Montrer le lien et le QR code » (E6.11) : E6.11 · Nouveau paiement · lien de paiement et son QR code
- « Paiements 6 392,40 € reçus » (E6.5)
- « Espèces 0,00 € Aucun paiement » (E6.5)
- « Clôture ↕ » (E6.5)
- « Paiements 8 392,40 € reçus » (F23.1)
- « Aujourd’hui − 117,36 € 3 paiements » (F23.1)
- « Contre-passations 1 1 correction » (F23.1)
- « Paiements 8 432,20 € reçus » (F6.12)

## Mène à

- `etablissement/caisse` : « En savoir plus »
- `etablissement/devis` : « Créer le devis »
- `etablissement/factures` : « FAC-MTR-2027-000394 », « TK-MTR-2027-008192 », « Voir la facture »

## Tables

- `lignes_recu_paiement` : ligne imprimée d'un reçu : une facture réglée, avec ce qui en restait dû ce jour-là, ou, sur un reçu d'acompte, une part par nature, taux et régime avec sa TVA.
- `paiement_allocations` : part d'un paiement ou d'un crédit d'avoir imputée sur une facture ou un ticket ; ce qui s'annule s'écrit par une ligne opposée.
- `paiements` : chaque somme reçue ou rendue par l'établissement, signée et chaînée : encaissement, remboursement noté, remboursement d'une détaxe, dépôt de garantie reçu, rendu ou gardé en indemnité, paiement d'un rachat, règlement d'un déposant ; une erreur se corrige par une contre-passation, ligne opposée liée à la première.
- `recus_paiement` : reçu numéroté remis au client pour un paiement, une contre-passation, un remboursement, un acompte ou une indemnité gardée sur un dépôt ; un reçu d'acompte suit aussi ce qui reste à imputer sur la facture finale, et ce qui y redevient dû après un impayé.
- `totaux_a_encaisser` : total des factures, et des acomptes redevenus dus sur leur reçu, à encaisser d'un établissement, par vendeur, jour d'échéance et nature, tenu dans la transaction de chaque émission, paiement, contre-passation et imputation, et recompté chaque nuit ; le retard se calcule à la lecture.
- `totaux_encaissements_jour` : encaissements d'un établissement par jour, vendeur et mode, chaque sorte à part, tenus dans la transaction de chaque paiement, contre-passation, imputation d'un crédit, remboursement noté et geste d'un dépôt, et recomptés chaque nuit.

## Lot

- L22, L82

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/outillage`, `commun/organisation`, `commun/demandes-repetees`, `commun/documents-de-vente`, `commun/versions-des-regles-fiscales`, `commun/encaissements`, `commun/journee-de-caisse`, `commun/lien-de-paiement`, `commun/calcul-des-ventes`, `commun/a-faire`, `commun/lecture-seule-et-fermeture`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

<!-- RÈGLES -->
caisse-et-clotures.md:119
lois-a-relire.md:72
lois-a-relire.md:74
lois-a-relire.md:75
paiements-et-avoirs.md:52
paiements-et-avoirs.md:53
paiements-et-avoirs.md:54
paiements-et-avoirs.md:55
paiements-et-avoirs.md:56
paiements-et-avoirs.md:57
