---
paths:
  - "app/Domain/Facturation/**/*Retenue*"
  - "app/Filament/App/**/*Retenue*"
  - "app/Policies/*Retenue*"
  - "tests/**/*Retenue*"
---

# Retenues à encaisser

Retenues de garantie des situations, échues ou non, sous opposition ou consignées, et leur encaissement. Suit aussi le calcul et l’impression de la retenue, la réception et l’opposition (hebergement-chantiers-location.md:69, :75, :76 et :96 à :100), rangés dans `etablissement/chantiers`.

## Boutons qui l’ouvrent

- « Retenues à encaisser » (entrée de menu) : Menus de la maquette : responsable. Accès : établissement qui a coché « Chantiers » ; encaisser : un compte autorisé à encaisser.

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Encaisser | N8.6 | La fenêtre enregistre l’encaissement de la retenue, imputé sur sa facture, avec son reçu. | `paiements`, `paiement_allocations`, `recus_paiement`, `lignes_recu_paiement`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_encaissements_jour`, `totaux_a_encaisser`, `repartitions_encaissements`, `totaux_micro_jour`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `liens_paiement`, `totaux_pieces_jour`, `clotures_caisse_personnelles_paiements`, `factures`, `totaux_ventes_taux_jour`, `chantiers` | `paiements-et-avoirs.md:78`, `paiements-et-avoirs.md:79`, `paiements-et-avoirs.md:80` |
| Enregistrer l’encaissement | N8.6 | Dans la fenêtre d’« Encaisser », enregistre l’encaissement de la retenue, avec son reçu. | `paiements`, `paiement_allocations`, `recus_paiement`, `lignes_recu_paiement`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_encaissements_jour`, `totaux_a_encaisser`, `repartitions_encaissements`, `totaux_micro_jour`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `liens_paiement`, `totaux_pieces_jour`, `clotures_caisse_personnelles_paiements`, `factures`, `totaux_ventes_taux_jour`, `chantiers` | `paiements-et-avoirs.md:78`, `paiements-et-avoirs.md:79`, `paiements-et-avoirs.md:80` |

### Sans effet

- Exporter la liste

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N8.6 | `images-module-08/N8.6-encaisser-la-retenue`, `images-module-08/N8.6-encaisser-la-retenue-consignataire`, `images-module-08/N8.6-retenues-a-encaisser`, `images-module-08/N8.6-retenues-a-encaisser-echues`, `images-module-08/N8.6-retenues-a-encaisser-lecture-seule`, `images-module-08/N8.6-retenues-a-encaisser-vide` | Retenues à encaisser |

## Boutons qui ouvrent

- « Autres gestes » (N8.6)

## Mène à


## Tables

- Aucune à elle.

## Lot

- L32

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/outillage`, `commun/organisation`, `commun/demandes-repetees`, `commun/documents-de-vente`, `commun/chantiers`, `commun/encaissements`, `commun/calcul-des-ventes`, `commun/lecture-seule-et-fermeture`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

<!-- RÈGLES -->
paiements-et-avoirs.md:77
paiements-et-avoirs.md:78
paiements-et-avoirs.md:79
paiements-et-avoirs.md:80
