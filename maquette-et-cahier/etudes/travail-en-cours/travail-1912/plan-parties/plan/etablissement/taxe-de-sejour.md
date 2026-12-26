---
paths:
  - "app/Domain/Facturation/**/*{TaxeDeSejour,Hebergement}*"
  - "app/Filament/App/**/*{TaxeDeSejour,Hebergement}*"
  - "app/Policies/*{TaxeDeSejour,Hebergement}*"
  - "tests/**/*{TaxeDeSejour,Hebergement}*"
  - "database/migrations/*_create_hebergements_table.php"
  - "database/migrations/*_create_periodes_taxe_sejour_table.php"
  - "database/migrations/*_create_tarifs_taxe_sejour_table.php"
  - "database/migrations/*_create_taxe_de_sejour_du_site_table.php"
---

# Taxe de séjour

Taxe de séjour d’un établissement « Hébergement » : hébergements et prestations, tarifs, taxes additionnelles, état de chaque période et reversement, régime au forfait. Le calcul de la taxe au réel et les documents d’un hébergement, que font aussi la caisse et les factures, sont dans `commun/hebergement`.

## Boutons qui l’ouvrent

- « Taxe de séjour » (entrée de menu) : Menus de la maquette : responsable. Accès : établissement qui a coché « Hébergement » ; saisir les tarifs et reverser : selon les autorisations (`comptes-et-equipe.md`).

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Noter le reversement | N8.1 | Note le montant reversé, sa date, sa référence et son bénéficiaire. | `periodes_taxe_sejour` | `hebergement-chantiers-location.md:47` |
| Proposer les tarifs du catalogue | N8.1 | Chaque « Confirmer » de la fenêtre enregistre le tarif du catalogue pour la catégorie de l’hébergement. | `tarifs_taxe_sejour` | `hebergement-chantiers-location.md:26` |
| Ajouter le tarif | N8.1 | Enregistre le tarif voté saisi à la main. | `tarifs_taxe_sejour` | `hebergement-chantiers-location.md:25`, `hebergement-chantiers-location.md:28` |
| Ajouter un hébergement | N8.1 | La fenêtre enregistre l’hébergement, sa nature, sa catégorie, son adresse et ses prestations. | `hebergements` | `hebergement-chantiers-location.md:38`, `hebergement-chantiers-location.md:39` |
| Enregistrer | N8.1 | Enregistre le mode de la taxe, la période de perception, la date du reversement, le bénéficiaire et les plateformes utilisées. | `etablissements` | `hebergement-chantiers-location.md:44` |
| Confirmer (taxe additionnelle) | N8.1 | Enregistre la taxe additionnelle et sa date de début. | `tarifs_taxe_sejour` | `hebergement-chantiers-location.md:27` |
| Établir l’état | N8.1 | Établit et fige l’état de la période, avec les montants à reverser. | `periodes_taxe_sejour` | `hebergement-chantiers-location.md:45`, `hebergement-chantiers-location.md:46` |
| Ajouter | C8.7, N8.1 | Dans la fenêtre, enregistre l’hébergement et ses prestations, ou le tarif voté. | `hebergements`, `tarifs_taxe_sejour` | `hebergement-chantiers-location.md:25`, `hebergement-chantiers-location.md:38` |

### Sans effet

- Exporter
- Télécharger
- Ajouter un tarif
- Télécharger (PDF)
- Télécharger (tableur)

## Tâches

- `taxe_de_sejour_du_site` : référentiel du site du barème, des taxes additionnelles et du catalogue de la DGFiP, chargé par l’éditeur (`outillage.md:53`).

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| C8.7 | `images-module-08/C8.7-hebergements-prestations` | Taxe de séjour ; Hôtel du Golfe ; Meublé Les Remparts ; Chambre d’hôtes La Vigie |
| N8.1 | `images-module-08/N8.1-apercu-pdf-etat-taxe-sejour`, `images-module-1d/images-module-08-N8.1-noter-le-reversement-interet-de-retard`, `images-module-08/N8.1-taxe-de-sejour-ajouter-un-hebergement`, `images-module-08/N8.1-taxe-de-sejour-ajouter-un-meuble-sans-numero`, `images-module-08/N8.1-taxe-de-sejour-ajouter-un-tarif-au-dessus-du-plafond`, `images-module-08/N8.1-taxe-de-sejour-ajouter-un-tarif-refuse`, `images-module-08/N8.1-taxe-de-sejour-ajouter-un-tarif-sous-le-plancher`, `images-module-08/N8.1-taxe-de-sejour-ajouter-un-taux-refuse`, `images-module-08/N8.1-taxe-de-sejour-aucun-hebergement`, `images-module-08/N8.1-taxe-de-sejour-catalogue-non-publie`, `images-module-08/N8.1-taxe-de-sejour-etat-a-etablir`, `images-module-08/N8.1-taxe-de-sejour-etat-etabli`, `images-module-08/N8.1-taxe-de-sejour-etats-et-reversements`, `images-module-08/N8.1-taxe-de-sejour-forfait`, `images-module-08/N8.1-taxe-de-sejour-hebergements`, `images-module-08/N8.1-taxe-de-sejour-lecture-seule`, `images-module-08/N8.1-taxe-de-sejour-noter-le-reversement`, `images-module-08/N8.1-taxe-de-sejour-noter-le-reversement-en-retard`, `images-module-08/N8.1-taxe-de-sejour-proposer-les-tarifs-du-catalogue`, `images-module-08/N8.1-taxe-de-sejour-reglages`, `images-module-08/N8.1-taxe-de-sejour-tarif-hors-bareme-confirme`, `images-module-08/N8.1-taxe-de-sejour-tarifs`, `images-module-08/N8.1-taxe-de-sejour-tarifs-2028-a-saisir`, `images-module-08/N8.1-taxe-de-sejour-taxes-additionnelles`, `images-module-08/N8.1-taxe-de-sejour-taxes-additionnelles-a-confirmer` | Taxe de séjour ; Hôtel du Golfe ; Meublé Les Remparts ; Chambre d’hôtes La Vigie ; État · Novembre 2027 ; État de la taxe de séjour · Novembre 2027 ; État · Octobre 2027 ; État de la taxe de séjour ·… |

## Boutons qui ouvrent

- « Autres gestes » (C8.7)
- « Établir l’état » (N8.1) : N8.1 · État de la taxe de séjour · Octobre 2027
- « Taxe de séjour » (N8.1) : N8.1 · Taxe de séjour

## Mène à


## Tables

- `hebergements` : hébergement que loue l'établissement ; sa nature, sa catégorie et sa commune donnent son tarif de taxe de séjour, ses prestations la TVA de sa nuitée.
- `periodes_taxe_sejour` : période de perception de la taxe de séjour au profit d'une commune, avec ses totaux par taxe, son état et son reversement.
- `tarifs_taxe_sejour` : tarif de la taxe de séjour au réel que l'établissement a confirmé pour une commune, une nature, une catégorie et une période, avec ses taxes additionnelles.
- `taxe_de_sejour_du_site` : données publiques de la taxe de séjour : barème de chaque année, taxes additionnelles de chaque département et catalogue des tarifs de la DGFiP.

## Lot

- L31

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/outillage`, `commun/organisation`, `commun/documents-de-vente`, `commun/calcul-des-ventes`, `commun/tva-sur-la-marge`, `commun/ventes-hors-de-france`, `commun/versions-des-regles-fiscales`, `commun/demandes-repetees`, `commun/hebergement`, `commun/lecture-seule-et-fermeture`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

<!-- RÈGLES -->
catalogue.md:44
hebergement-chantiers-location.md:23
hebergement-chantiers-location.md:36
hebergement-chantiers-location.md:37
hebergement-chantiers-location.md:38
hebergement-chantiers-location.md:39
hebergement-chantiers-location.md:40
hebergement-chantiers-location.md:41
hebergement-chantiers-location.md:42
hebergement-chantiers-location.md:43
hebergement-chantiers-location.md:44
hebergement-chantiers-location.md:45
hebergement-chantiers-location.md:46
hebergement-chantiers-location.md:47
hebergement-chantiers-location.md:48
hebergement-chantiers-location.md:49
lois-a-relire.md:98
lois-a-relire.md:100
lois-a-relire.md:101
