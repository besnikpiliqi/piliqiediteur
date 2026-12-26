---
paths:
  - "app/Filament/Cabinet/Pages/HonorairesAFacturer*"
  - "app/Domain/Production/**/Honoraire*"
  - "tests/Feature/Production/Honoraire*"
  - "tests/Browser/Cabinet/HonorairesAFacturer*"
  - "database/migrations/*_create_honoraires_a_facturer_table.php"
  - "database/migrations/*_create_repartitions_provisions_table.php"
---

# Honoraires à facturer

Honoraires à facturer : préparation des factures d'honoraires de chaque dossier, émises comme toute facture de l'établissement de facturation du cabinet.

## Boutons qui l’ouvrent

- « Honoraires à facturer » (entrée de menu) : Propriétaire du cabinet pour tout le cabinet ; signataire et chef de mission pour leurs dossiers

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Mettre de côté | N17.5, WC7 | Met la ligne de côté, avec un motif. | `honoraires_a_facturer` | production-comptable-du-cabinet.md:28 |
| Émettre les 5 factures prêtes | N17.5, WC7 | Émet d’un geste les factures prêtes, chacune avec son jeton. | `factures`, `lignes_facture`, `honoraires_a_facturer`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_ventes_jour`, `totaux_ventes_taux_jour`, `totaux_clients_jour`, `totaux_factures_jour`, `totaux_a_encaisser`, `repartitions_encaissements`, `transmissions_pdp`, `etats_preuve_facture`, `totaux_pieces_jour`, `temps_passes` | production-comptable-du-cabinet.md:28, production-comptable-du-cabinet.md:29 |
| Préciser et émettre | N17.5 | Confirme les heures d’une ligne au temps passé et émet sa facture. | `factures`, `lignes_facture`, `honoraires_a_facturer`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_ventes_jour`, `totaux_ventes_taux_jour`, `totaux_clients_jour`, `totaux_factures_jour`, `totaux_a_encaisser`, `repartitions_encaissements`, `transmissions_pdp`, `etats_preuve_facture`, `totaux_pieces_jour`, `temps_passes` | production-comptable-du-cabinet.md:28, production-comptable-du-cabinet.md:41, production-comptable-du-cabinet.md:29 |
| Ajouter les honoraires | WC7 | Ajoute un travail en plus ou un honoraire lié à un résultat, avec la date et la pièce de l’accord. | `honoraires_a_facturer`, `pieces_dossier`, `place_documents` | production-comptable-du-cabinet.md:28, place-des-documents.md:25 |
| Noter la répartition | WC9 | Note une seule fois la part rendue et la part gardée d’une provision non imputée. | `repartitions_provisions`, `factures`, `recus_paiement`, `dossiers_cabinet` | production-comptable-du-cabinet.md:42, tables-de-la-base-suite.md:23 |
| Émettre la facture | N17.5 | Émet la facture d’une ligne prête, avec son jeton. | `factures`, `lignes_facture`, `honoraires_a_facturer`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_ventes_jour`, `totaux_ventes_taux_jour`, `totaux_clients_jour`, `totaux_factures_jour`, `totaux_a_encaisser`, `repartitions_encaissements`, `transmissions_pdp`, `etats_preuve_facture`, `totaux_pieces_jour`, `temps_passes` | production-comptable-du-cabinet.md:28, production-comptable-du-cabinet.md:29 |
| Envoyer par e-mail | WC9 | Envoie la facture au client. | `envois_documents` | `emails-audit-fichiers.md:25`, `emails-audit-fichiers.md:26` |
| Remettre à facturer | N17.5 | Remet une ligne mise de côté parmi celles à facturer. | `honoraires_a_facturer` | production-comptable-du-cabinet.md:28 |

### Sans effet

- Émettre
- Ajouter des honoraires
- Télécharger le PDF

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N17.5 | `images-module-1d/images-module-17-N17.5-honoraires-a-facturer-liste`, `images-module-1d/images-module-17-N17.5-honoraires-emettre-une-facture`, `images-module-17/N17.5-honoraires-facturer-apres-emission-cinq-factures`, `images-module-1d/images-module-17-N17.5-honoraires-lecture-sans-droit-de-vendre`, `images-module-17/N17.5-honoraires-mettre-de-cote`, `images-module-1d/images-module-17-N17.5-honoraires-mises-de-cote` | Honoraires à facturer ; À émettre · 6 lignes ; Émises à l’instant · 5 factures ; À émettre · 1 ligne ; Mises de côté · 1 ligne |
| WC7 | `images-module-1d/images-module-17-WC7-ajouter-des-honoraires` | Honoraires à facturer ; À émettre · 6 lignes |
| WC8 | `images-module-1d/images-module-17-WC8-rentabilite-des-dossiers` | Honoraires à facturer ; Rentabilité par dossier et par mission · exercice 2027 |
| WC9 | `images-module-1d/images-module-17-WC9-repartir-une-provision-non-imputee` | Facture d’acompte FAC-CAB-2027-000190 ; Facture ; Lignes ; TVA par taux ; Totaux et règlement ; Paiements reçus |

## Boutons qui ouvrent

- « À facturer » (N17.5)
- « Mises de côté » (N17.5) : N17.5 · Honoraires à facturer · Mises de côté
- « Rentabilité » (N17.5) : WC8 · Rentabilité des dossiers · PILIQI
- « Préciser et émettre » (N17.5) : N17.5 · Préciser et émettre · honoraires au temps passé
- « Répartir la provision » (WC9)

## Mène à


## Tables

- `honoraires_a_facturer` : une ligne d'« Honoraires à facturer » : ce qu'une lettre signée des deux côtés permet de facturer pour une période, ou ce qu'« Ajouter des honoraires » y met ; la facture ou le reçu d'acompte qui la reprend la vise.
- `repartitions_provisions` : la répartition d'une provision sur honoraires non imputée, notée une fois à la fin du lien entre ce que le cabinet rend et ce qu'il garde.

## Lot

- L69

## Fichiers communs

- `commun/cabinet-hors-des-etablissements`, `commun/cabinets-et-liens`, `commun/calcul-des-ventes`, `commun/conservation`, `commun/demandes-repetees`, `commun/developpement-et-securite`, `commun/dossiers-du-cabinet`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/equipe-du-cabinet`, `commun/isolation`, `commun/isolation-cabinets`, `commun/organisation`, `commun/outillage`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`

## Règles

<!-- RÈGLES -->
lois-a-relire-suite.md:26
lois-a-relire.md:203
lois-a-relire.md:204
production-comptable-du-cabinet.md:28
production-comptable-du-cabinet.md:29
production-comptable-du-cabinet.md:30
production-comptable-du-cabinet.md:40
production-comptable-du-cabinet.md:41
production-comptable-du-cabinet.md:42
