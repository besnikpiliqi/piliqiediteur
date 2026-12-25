---
paths:
  - "app/Domain/Facturation/**/*{ReglagesFactures,Logo}*"
  - "app/Filament/App/**/*{ReglagesFactures,Logo}*"
  - "app/Policies/*{ReglagesFactures,Logo}*"
  - "tests/**/*{ReglagesFactures,Logo}*"
---

# Réglages · Factures et devis

Réglages des documents de l’établissement (route `reglages/factures-et-devis`) : délai de paiement et « Fin de mois », validité et conditions des devis, logo et aperçu du PDF, réglages d’un établissement « Chantiers ».

## Boutons qui l’ouvrent

- « Factures et devis » (entrée de menu) : Menus de la maquette : propriétaire, administrateur, responsable, observateur, propriétaire d’un cabinet (établissement du cabinet). Accès : selon les autorisations d’établissement cochées (« Comptes et équipe ») ; les autres le lisent (vue d’un observateur dans la maquette).

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Déposer un logo | E7.4, N7.10 | Contrôle et enregistre le logo de l’établissement, imprimé sur ses documents. | `pieces_fiche_stock`, `fichiers_en_controle` | `DOC63` |
| Enregistrer | E7.4, E8.12, F7.9, N7.10 | Enregistre le délai de paiement et sa case « Fin de mois », la validité et les conditions de paiement des devis, le dépannage à domicile et la retenue de garantie par défaut. | `etablissements` | `DOC24` |
| Remplacer | N7.10 | Retire le logo en place et enregistre le nouveau. | `pieces_fiche_stock`, `fichiers_en_controle` | `DOC63` |
| Retirer | N7.10 | Retire le logo : les documents suivants s’impriment sans lui. | `pieces_fiche_stock` | `DOC63` |

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E7.4 | `images-module-1d/images-module-07-E7.4-factures-et-devis-validite-et-conditions` | Factures et devis ; Paiement ; Devis ; Logo |
| E8.12 | `images-module-1d/images-module-08-E8.12-factures-et-devis-chantiers` | Factures et devis ; Paiement ; Devis |
| F7.9 | `images-module-07/F7.9-factures-et-devis-delai-fin-de-mois`, `images-module-07/F7.9-factures-et-devis-delai-fin-de-mois-trop-long` | Factures et devis ; Paiement ; Devis |
| N7.10 | `images-module-07/N7.10-logo`, `images-module-07/N7.10-logo-refus-svg`, `images-module-07/N7.10-logo-vide` | Factures et devis ; Paiement ; Devis ; Logo |
| N7.11 | `images-module-07/N7.11-apercu-du-pdf-avec-le-logo`, `images-module-07/N7.11-apercu-du-pdf-avec-le-logo-sans-logo` | Mobile Express ; Lignes |
| N7.5 | `images-module-07/N7.5-factures-devis-vu-observateur-etablissement-c-mo` | Factures et devis ; Paiement ; Devis |

## Mène à

- `etablissement/devis` : « Retirer »
- `etablissement/lien-du-devis` : « Enregistrer »

## Tables

- Aucune à elle.

## Lot

- L21

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/outillage`, `commun/organisation`, `commun/documents-de-vente`, `commun/lecture-seule-et-fermeture`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

Cette partie n’a aucune règle à elle seule : elle suit celles de ses fichiers communs et celles que citent ses boutons.
