---
paths:
  - "app/Domain/Facturation/**/*{Avoir,BonDAvoir,ImputationDuCredit,LignesRetirees}*"
  - "app/Filament/App/**/*{Avoir,BonDAvoir,ImputationDuCredit,LignesRetirees}*"
  - "app/Policies/*{Avoir,BonDAvoir,ImputationDuCredit,LignesRetirees}*"
  - "tests/**/*{Avoir,BonDAvoir,ImputationDuCredit,LignesRetirees}*"
  - "database/migrations/*_create_avoirs_table.php"
  - "database/migrations/*_create_lignes_avoir_table.php"
  - "database/migrations/*_create_totaux_avoirs_ouverts_table.php"
---

# Avoirs

Avoirs de l’établissement (route `avoirs`) : retours, avoir d’annulation, crédit d’avoir et bons d’avoir, remboursement noté.

## Boutons qui l’ouvrent

- « Avoirs » (entrée de menu) : Menus de la maquette : propriétaire, administrateur, responsable, vendeur, observateur, propriétaire d’un cabinet (établissement du cabinet). Accès : qui peut vendre dans l’établissement : responsable, vendeur, propriétaire d’office, dans chaque établissement de sa société, administrateur ou observateur seulement avec les autorisations de vente cochées (`comptes-et-equipe.md`, `tableau-de-bord…

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Noter le remboursement | E23.8, N6.9 | Note le remboursement du crédit de l’avoir, dans le mode choisi, avec son reçu quand il est noté après l’avoir. | `paiements`, `recus_paiement`, `lignes_recu_paiement`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_avoirs_ouverts`, `totaux_encaissements_jour`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `totaux_pieces_jour`, `clotures_caisse_personnelles_paiements`, `avoirs`, `totaux_ventes_taux_jour`, `repartitions_encaissements`, `totaux_micro_jour` | `paiements-et-avoirs.md:61`, `paiements-et-avoirs.md:62`, `paiements-et-avoirs.md:63` |
| Émettre l’avoir | E6.10 | Émet l’avoir, impute son crédit sur ce qui reste dû, remet en stock ce qui revient et note le remboursement quand il est choisi. | `avoirs`, `lignes_avoir`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_avoirs_ouverts`, `paiement_allocations`, `totaux_ventes_jour`, `totaux_ventes_taux_jour`, `totaux_clients_jour`, `totaux_produits_jour`, `totaux_a_encaisser`, `totaux_micro_jour`, `totaux_ventes_union_mois`, `repartitions_encaissements`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `transmissions_pdp`, `mouvements_stock`, `produits`, `totaux_stock_jour`, `paiements`, `totaux_pieces_jour`, `totaux_depots_jour`, `clotures_caisse_personnelles_paiements`, `factures`, `totaux_encaissements_jour`, `liens_paiement`, `periodes_taxe_sejour`, `avoirs_fournisseur`, `lignes_avoir_fournisseur`, `taux_factures_achat`, `contrats_depot`, `totaux_achats_jour` | `paiements-et-avoirs.md:59`, `paiements-et-avoirs.md:60`, `paiements-et-avoirs.md:61` |
| Envoyer par e-mail | E7.7, F7.6 | Envoie l’avoir au client. | `envois_documents` | `emails-audit-fichiers.md:25`, `emails-audit-fichiers.md:26` |

### Sans effet

- Envoyer
- Télécharger le PDF
- Rembourser

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| C9.1 | `images-module-09/C9.1-avoir-interne-non-transmis` | Avoir AV-MTR-2027-000040 ; Avoir ; Lignes ; Totaux ; Crédit appliqué |
| E23.8 | `images-module-1d/images-module-23-E23.8-rembourser-paiement-en-ligne`, `images-module-1d/images-module-23-E23.8-rembourser-prerempli-depuis-la-facture` | Avoir AV-MTR-2027-000033 ; Avoir ; Lignes ; Totaux ; Crédit appliqué ; Avoir AV-MTR-2027-000041 |
| E26.5 | `images-module-1d/images-module-26-E26.5-liste-avoirs-telephone` | Avoirs |
| E6.10 | `images-module-1d/images-module-06-E6.10-avoir-apercu-de-l-imputation`, `images-module-1d/images-module-06-E6.10-avoir-d-acompte`, `images-module-1d/images-module-06-E6.10-avoir-detaxe`, `images-module-1d/images-module-06-E6.10-avoir-motif-en-liste`, `images-module-1d/images-module-06-E6.10-avoir-refus-deja-credite`, `images-module-1d/images-module-06-E6.10-avoir-refus-ticket-transforme` | Nouvel avoir ; Documents à créditer ; Lignes à créditer |
| E6.4 | `images-module-1d/images-module-06-E6.4-avoirs-colonne-rembourse`, `images-module-1d/images-module-06-E6.4-avoirs-nature`, `images-module-1d/images-module-06-E6.4-fiche-avoir-d-annulation`, `images-module-1d/images-module-06-E6.4-fiche-avoir-rembourser` | Avoirs ; Avoir AV-MTR-2027-000033 ; Avoir ; Lignes ; Totaux ; Crédit appliqué |
| E7.7 | `images-module-1d/images-module-07-E7.7-avoir-envoyer-par-e-mail`, `images-module-1d/images-module-07-E7.7-avoir-prefere-le-papier`, `images-module-1d/images-module-07-E7.7-fiche-avoir-envois`, `images-module-1d/images-module-07-E7.7-fiche-avoir-retractation` | Avoir AV-MTR-2027-000039 ; Avoir ; Lignes ; Totaux ; Crédit appliqué ; Envois |
| E8.4 | `images-module-08/E8.4-fiche-avoir-situation` | Avoir AV-RRN-2027-000007 ; Avoir ; Lignes ; Totaux ; Crédit appliqué |
| F6.12 | `images-module-06/F6.12-avoirs-sans-encadre-propose` | Avoirs |
| F7.6 | `images-module-07/F7.6-fiche-avoir-envoyer-par-e-mail` | Avoir AV-MTR-2027-000039 ; Avoir ; Lignes ; Totaux ; Crédit appliqué |
| N26.20 | `images-module-26/N26.20-avoirs-panneau-etablissement-vue-fontaine-admini`, `images-module-26/N26.20-avoirs-panneau-etablissement-vue-s-haddad-propri` | Avoirs |
| N6.10 | `images-module-06/N6.10-avoirs-etablissement-montreuil-vu-s-haddad-propr` | Avoirs |
| N6.9 | `images-module-06/N6.9-rembourser`, `images-module-06/N6.9-rembourser-especes`, `images-module-06/N6.9-rembourser-refus-montant` | Avoir AV-MTR-2027-000033 ; Avoir ; Lignes ; Totaux ; Crédit appliqué |
| N7.5 | `images-module-07/N7.5-avoirs-vu-observateur-etablissement-c-morel-lect` | Avoirs |

## Boutons qui ouvrent

- « Avoirs » (C9.1) : E6.10 · Nouvel avoir
- « i » (E23.8)
- « Nouvel avoir N » (E26.5) : E6.10 · Nouvel avoir
- « Avoirs 3 410,90 € crédités » (E26.5)
- « Crédit restant 410,90 € 3 avoirs pas encore utilisés » (E26.5)
- « Ce mois-ci 0 0,00 € crédités » (E26.5)
- « Colonnes » (E26.5)
- « Numéro ↕ » (E26.5)
- « Client ↕ » (E26.5)
- « TTC ↕ » (E26.5)
- « Reste à utiliser ↕ » (E26.5)
- « Motif ↕ » (E26.5)
- « Émis par ↕ » (E26.5)
- « Voir AV-MTR-2027-000035 » (E26.5) : E6.4 · Avoir
- « Chercher » (E6.10)
- « Remboursé ↕ » (E6.4)
- « Voir AV-MTR-2027-000033 » (E6.4) : E6.4 · Avoir
- « Voir AV-MTR-2027-000034 » (N26.20) : E6.4 · Avoir

## Mène à

- `etablissement/factures` : « Annuler », « FAC-MTR-2027-000394 », « Fermer », « TK-MTR-2027-007556 », « Télécharger le PDF »
- `etablissement/relances` : « Aperçu », « Voir le message envoyé »

## Tables

- `avoirs` : avoir émis, qui corrige des lignes de factures ou de tickets et donne un crédit au client ; celui du client comptoir est un bon d'avoir.
- `lignes_avoir` : ligne d'un avoir : ce qu'il rend d'une ligne de facture ou de ticket, ou d'un reçu d'acompte.
- `totaux_avoirs_ouverts` : crédit d'avoir qui reste à utiliser, par bon d'avoir et par client, écrit dans la transaction de chaque avoir, utilisation et remboursement.

## Lot

- L23, L39, L97, L24

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/outillage`, `commun/organisation`, `commun/documents-de-vente`, `commun/calcul-des-ventes`, `commun/tva-sur-la-marge`, `commun/ventes-hors-de-france`, `commun/versions-des-regles-fiscales`, `commun/demandes-repetees`, `commun/encaissements`, `commun/journee-de-caisse`, `commun/hebergement`, `commun/chantiers`, `commun/stock`, `commun/lien-de-paiement`, `commun/lecture-seule-et-fermeture`, `commun/facture-electronique`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

<!-- RÈGLES -->
paiements-et-avoirs.md:58
paiements-et-avoirs.md:59
paiements-et-avoirs.md:60
paiements-et-avoirs.md:61
paiements-et-avoirs.md:62
paiements-et-avoirs.md:63
paiements-et-avoirs.md:64
paiements-et-avoirs.md:65
paiements-et-avoirs.md:66
paiements-et-avoirs.md:67
paiements-et-avoirs.md:68
paiements-et-avoirs.md:69
paiements-et-avoirs.md:70
paiements-et-avoirs.md:71
paiements-et-avoirs.md:72
