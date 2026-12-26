---
paths:
  - "app/Domain/Facturation/**/*{Chantier,Situation,Avenant,Certification}*"
  - "app/Filament/App/**/*{Chantier,Situation,Avenant,Certification}*"
  - "app/Policies/*{Chantier,Situation,Avenant,Certification}*"
  - "tests/**/*{Chantier,Situation,Avenant,Certification}*"
  - "database/migrations/*_create_chantiers_table.php"
  - "database/migrations/*_create_modeles_de_mentions_table.php"
---

# Chantiers

Chantiers de l’établissement « Chantiers » : fiche du chantier, situations et facture de solde, avenant, réception et opposition. L’avoir sur une situation, la mention de certification et l’attestation d’assurance décennale, que suivent aussi les devis, les factures et les avoirs, sont dans `commun/chantiers`.

## Boutons qui l’ouvrent

- « Chantiers » (entrée de menu) : Menus de la maquette : responsable. Accès : établissement qui a coché « Chantiers » ; selon les autorisations d’établissement cochées (`comptes-et-equipe.md`).

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Noter la réception | N8.4 | Note la date de la réception, les réserves et le procès-verbal, et fixe l’échéance des retenues de garantie. | `chantiers`, `pieces_fiche_stock`, `totaux_a_encaisser`, `fichiers_en_controle` | `hebergement-chantiers-location.md:98` |
| Créer le devis d’avenant | N8.4 | Crée un devis en brouillon rattaché au chantier. | `devis`, `lignes_devis` | `hebergement-chantiers-location.md:97` |
| Encaisser la retenue | N8.4 | La fenêtre enregistre l’encaissement de la retenue de garantie, imputé sur sa facture de situation. | `paiements`, `paiement_allocations`, `recus_paiement`, `lignes_recu_paiement`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_encaissements_jour`, `totaux_a_encaisser`, `repartitions_encaissements`, `totaux_micro_jour`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `liens_paiement`, `totaux_pieces_jour`, `clotures_caisse_personnelles_paiements`, `factures`, `totaux_ventes_taux_jour`, `chantiers` | `paiements-et-avoirs.md:78`, `paiements-et-avoirs.md:79` |
| Noter l’opposition | N8.4 | Note l’opposition à la retenue, avec son motif et la lettre : la retenue sort des montants à encaisser. | `chantiers`, `pieces_fiche_stock`, `totaux_a_encaisser`, `fichiers_en_controle` | `hebergement-chantiers-location.md:99` |
| Lever l’opposition | N8.4 | Lève l’opposition : la retenue redevient due. | `chantiers`, `totaux_a_encaisser` | `hebergement-chantiers-location.md:99` |
| Émettre la facture de solde | N8.5 | Émet la facture de solde du chantier. | `factures`, `lignes_facture`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_ventes_jour`, `totaux_ventes_taux_jour`, `totaux_clients_jour`, `totaux_produits_jour`, `totaux_factures_jour`, `totaux_a_encaisser`, `totaux_micro_jour`, `totaux_ventes_union_mois`, `repartitions_encaissements`, `mouvements_stock`, `produits`, `totaux_stock_jour`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `transmissions_pdp`, `totaux_pieces_jour`, `totaux_depots_jour`, `clotures_caisse_personnelles_paiements`, `recus_paiement` | `hebergement-chantiers-location.md:67`, `hebergement-chantiers-location.md:72` |
| Émettre la situation | N8.5 | Émet la facture de situation de l’avancement saisi, avec sa retenue et les acomptes déduits. | `factures`, `lignes_facture`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_ventes_jour`, `totaux_ventes_taux_jour`, `totaux_clients_jour`, `totaux_produits_jour`, `totaux_factures_jour`, `totaux_a_encaisser`, `totaux_micro_jour`, `totaux_ventes_union_mois`, `repartitions_encaissements`, `mouvements_stock`, `produits`, `totaux_stock_jour`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `transmissions_pdp`, `totaux_pieces_jour`, `totaux_depots_jour`, `clotures_caisse_personnelles_paiements`, `recus_paiement` | `hebergement-chantiers-location.md:72`, `hebergement-chantiers-location.md:75`, `hebergement-chantiers-location.md:77` |
| Ouvrir un chantier | N8.3 | Ouvre le chantier d’un devis accepté, avec son client et son adresse. | `chantiers` | `hebergement-chantiers-location.md:66` |
| Réserves levées | N8.4 | Note la date de la levée des réserves, sans changer l’échéance de la retenue. | `chantiers` | hebergement-chantiers-location.md:98, demandes-repetees.md:17 |

### Sans effet

- Exporter la liste
- Ajouter un avenant
- Noter une opposition

## Tâches

- `modeles_de_mentions` : référentiel du site des mentions de certification des travaux, chargé par l’éditeur (`outillage.md:53`, `hebergement-chantiers-location.md:81`).

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N8.3 | `images-module-08/N8.3-chantiers`, `images-module-08/N8.3-chantiers-lecture-seule`, `images-module-08/N8.3-chantiers-receptionnes`, `images-module-08/N8.3-chantiers-sans-attestation`, `images-module-08/N8.3-chantiers-vide` | Chantiers |
| N8.4 | `images-module-08/N8.4-chantier`, `images-module-08/N8.4-chantier-ajouter-un-avenant`, `images-module-08/N8.4-chantier-caution-bancaire`, `images-module-08/N8.4-chantier-consignation`, `images-module-08/N8.4-chantier-lecture-seule`, `images-module-08/N8.4-chantier-noter-la-reception`, `images-module-08/N8.4-chantier-noter-la-reception-avec-reserves`, `images-module-08/N8.4-chantier-noter-une-opposition`, `images-module-08/N8.4-chantier-noter-une-opposition-apres-l-echeance`, `images-module-08/N8.4-chantier-receptionne`, `images-module-08/N8.4-chantier-retenue-echue`, `images-module-08/N8.4-chantier-sans-attestation`, `images-module-08/N8.4-chantier-solde`, `images-module-08/N8.4-chantier-sous-opposition` | Chantier · M. et Mme Le Bihan ; Chantier ; Lignes du devis et des avenants ; Situations ; Avenants ; Réception et retenue ; Chantier · M. Hamon ; Situations et solde |
| N8.5 | `images-module-08/N8.5-apercu-avant-emission-situation-travaux-ou-factu`, `images-module-08/N8.5-facture-de-solde`, `images-module-08/N8.5-nouvelle-situation`, `images-module-08/N8.5-nouvelle-situation-aucune-ligne-avancee`, `images-module-08/N8.5-nouvelle-situation-certification-manquante`, `images-module-08/N8.5-nouvelle-situation-refus-avancement`, `images-module-08/N8.5-nouvelle-situation-refus-plus-de-100`, `images-module-08/N8.5-nouvelle-situation-sans-attestation`, `images-module-08/N8.5-situation-en-autoliquidation` | Nouvelle situation ; Chantier ; Avancement des lignes ; Calcul ; Mentions et pièces jointes ; Facture de solde |

## Boutons qui ouvrent

- « Autres gestes » (N8.3)
- « Chantiers » (N8.4) : N8.3 · Chantiers
- « Nouvelle situation » (N8.4) : N8.5 · Nouvelle situation
- « Facture de solde » (N8.4) : N8.5 · Facture de solde
- « Réserves levées » (N8.4) : N8.4 · Chantier · M. et Mme Le Bihan
- « Aperçu » (N8.5) : N8.5 · Aperçu avant émission · situation n° 2 · PILIQI

## Mène à

- `etablissement/devis` : « Créer le devis d’avenant », « Voir le devis »
- `etablissement/retenues-a-encaisser` : « Encaisser la retenue »

## Tables

- `chantiers` : chantier d'un client, né d'un devis accepté, avec sa retenue de garantie, sa réception et l'opposition sur la retenue.
- `modeles_de_mentions` : texte, mot pour mot, des mentions du taux réduit des travaux dans un logement ; le document copie le texte et sa référence.

## Lot

- L32

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/outillage`, `commun/organisation`, `commun/documents-de-vente`, `commun/calcul-des-ventes`, `commun/tva-sur-la-marge`, `commun/ventes-hors-de-france`, `commun/versions-des-regles-fiscales`, `commun/demandes-repetees`, `commun/chantiers`, `commun/lecture-seule-et-fermeture`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

<!-- RÈGLES -->
documents-de-vente.md:129
hebergement-chantiers-location.md:65
hebergement-chantiers-location.md:66
hebergement-chantiers-location.md:67
hebergement-chantiers-location.md:69
hebergement-chantiers-location.md:70
hebergement-chantiers-location.md:71
hebergement-chantiers-location.md:72
hebergement-chantiers-location.md:73
hebergement-chantiers-location.md:75
hebergement-chantiers-location.md:76
hebergement-chantiers-location.md:77
hebergement-chantiers-location.md:78
hebergement-chantiers-location.md:79
hebergement-chantiers-location.md:96
hebergement-chantiers-location.md:97
hebergement-chantiers-location.md:98
hebergement-chantiers-location.md:99
hebergement-chantiers-location.md:100
lois-a-relire.md:103
lois-a-relire.md:105
prix-et-tva.md:123
