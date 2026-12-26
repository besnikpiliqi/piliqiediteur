---
paths:
  - "app/Domain/Facturation/**/*Sejour*"
  - "app/Filament/App/**/*Sejour*"
  - "app/Policies/*Sejour*"
  - "tests/**/*Sejour*"
  - "database/migrations/*_create_lignes_sejour_table.php"
  - "database/migrations/*_create_sejours_table.php"
---

# Séjours en cours

Séjours ouverts d’un établissement « Hébergement » : ouvrir un séjour, mettre sur la chambre, note provisoire, facturer le séjour. La taxe de séjour de chaque nuitée suit `commun/hebergement`.

## Boutons qui l’ouvrent

- « Séjours en cours » (entrée de menu) : Menus de la maquette : responsable. Accès : établissement qui a coché « Hébergement » ; qui peut vendre dans l’établissement : responsable, vendeur, propriétaire d’office, dans chaque établissement de sa société, administrateur ou observateur seulement avec les autorisations de vente cochées (`comptes-et-equipe.md`, `tableau-de-bord.md`).

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Facturer le séjour | N8.11 | Émet un seul ticket ou une seule facture du séjour et ferme le séjour. | `factures`, `lignes_facture`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_ventes_jour`, `totaux_ventes_taux_jour`, `totaux_clients_jour`, `totaux_produits_jour`, `totaux_factures_jour`, `totaux_a_encaisser`, `totaux_micro_jour`, `totaux_ventes_union_mois`, `repartitions_encaissements`, `mouvements_stock`, `produits`, `totaux_stock_jour`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `transmissions_pdp`, `sejours`, `totaux_pieces_jour`, `totaux_depots_jour`, `clotures_caisse_personnelles_paiements`, `periodes_taxe_sejour` | `hebergement-chantiers-location.md:57` |
| Ajouter | N8.11 | La fenêtre ajoute une ligne à la note du séjour, avec son origine. | `lignes_sejour` | `hebergement-chantiers-location.md:55` |
| Annuler la ligne | N8.11 | Ajoute une ligne négative tracée, avec son motif, et l’inscrit au journal des événements. | `lignes_sejour`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | `hebergement-chantiers-location.md:55` |
| Ouvrir le séjour | N8.11 | Ouvre le séjour d’un client sur un hébergement, avec ses dates et ses personnes. | `sejours`, `lignes_sejour` | `hebergement-chantiers-location.md:54` |
| Ajouter à la note | N8.11 | Dans la fenêtre d’« Ajouter », inscrit la ligne sur la note du séjour. | `lignes_sejour` | `hebergement-chantiers-location.md:55` |
| Enregistrer le séjour | N8.11 | Enregistre les dates, les personnes et le prix du séjour ouvert ; ses nuitées suivent le départ prévu. | `sejours`, `lignes_sejour` | hebergement-chantiers-location.md:54 |

### Sans effet

- Annuler une ligne
- Imprimer la note provisoire
- Exporter la liste
- Imprimer la note
- Modifier le séjour

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N8.11 | `images-module-08/N8.11-ajouter-a-la-note`, `images-module-08/N8.11-annuler-une-ligne`, `images-module-08/N8.11-annuler-une-ligne-sans-motif`, `images-module-08/N8.11-apercu-pdf-note-provisoire-sejour`, `images-module-08/N8.11-facturer-le-sejour`, `images-module-08/N8.11-facturer-le-sejour-en-facture`, `images-module-1d/images-module-08-N8.11-modifier-le-sejour`, `images-module-08/N8.11-ouvrir-un-sejour`, `images-module-08/N8.11-sejour-depart-passe`, `images-module-08/N8.11-sejour-en-cours`, `images-module-08/N8.11-sejour-facture`, `images-module-08/N8.11-sejours-en-cours`, `images-module-08/N8.11-sejours-en-cours-vide` | Séjour · Mme Sophie Le Goff ; Séjour ; Note du séjour ; Séjours en cours ; Séjour · M. et Mme Cadoret ; Séjour · Mme Claire Lemoine |

## Boutons qui ouvrent

- « Séjours en cours » (N8.11) : N8.11 · Séjours en cours
- « Ouvrir un séjour » (N8.11) : N8.11 · Séjours en cours
- « Autres gestes » (N8.11)

## Mène à

- `etablissement/factures` : « Voir le ticket »

## Tables

- `lignes_sejour` : ligne de la note d'un séjour : des nuitées, une consommation, ou l'annulation d'une ligne.
- `sejours` : séjour d'un client dans un hébergement, de son arrivée au document qui le facture, sans valeur fiscale tant qu'il est en cours.

## Lot

- L31

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/outillage`, `commun/organisation`, `commun/documents-de-vente`, `commun/calcul-des-ventes`, `commun/tva-sur-la-marge`, `commun/ventes-hors-de-france`, `commun/versions-des-regles-fiscales`, `commun/demandes-repetees`, `commun/hebergement`, `commun/lecture-seule-et-fermeture`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

<!-- RÈGLES -->
hebergement-chantiers-location.md:53
hebergement-chantiers-location.md:54
hebergement-chantiers-location.md:55
hebergement-chantiers-location.md:56
hebergement-chantiers-location.md:57
hebergement-chantiers-location.md:58
hebergement-chantiers-location.md:59
