---
paths:
  - "app/Domain/Tenancy/**"
  - "app/Filament/App/**/*LaSociete*"
  - "app/Policies/*LaSociete*"
  - "tests/**/*LaSociete*"
---

# La société, vue depuis l’établissement

Page `la-societe` du panneau : la société de l’établissement en lecture (identité, type, régime de TVA, territoire, code d’activité et activités de l’établissement), sans rien des autres établissements.

## Boutons qui l’ouvrent

- « La société » (entrée de menu) : Menus de la maquette : propriétaire, administrateur, responsable, vendeur, observateur, propriétaire d’un cabinet (établissement du cabinet). Accès : tout compte de l’établissement qui a cette entrée ; lecture de l’identité, du type et du régime de TVA de la société (« Isolation des sociétés et des établissements, lectures permises hors portée »).

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E26.8 | `images-module-26/E26.8-la-societe-lyon`, `images-module-26/E26.8-la-societe-vincennes` | La société ; Identité et réglages fiscaux |
| E3.3 | `images-module-03/E3.3-la-societe-depuis-debits-type-et-activite`, `images-module-1d/images-module-03-E3.3-la-societe-guyane-sans-regime`, `images-module-1d/images-module-03-E3.3-la-societe-saint-martin-tgca` | La société ; Identité et réglages fiscaux |
| F3.6 | `images-module-03/F3.6-la-societe-lecture-seule-et-administrateur-autorise` | La société ; Identité et réglages fiscaux |
| F3.7 | `images-module-03/F3.7-la-societe-type-de-societe` | La société ; Identité et réglages fiscaux |
| F3.8 | `images-module-1d/images-module-03-F3.8-la-societe-regime-hors-territoire-de-la-tva` | La société ; Identité et réglages fiscaux |
| N26.20 | `images-module-26/N26.20-societe-panneau-etablissement-vue-s-haddad-propr` | La société ; Identité et réglages fiscaux |
| N3.6 | `images-module-03/N3.6-societe-etablissement-corse-ajaccio` | La société ; Identité et réglages fiscaux |

## Tables

- Aucune à elle.

## Lot

- L11, L10

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/outillage`, `commun/organisation`, `commun/isolation-espace-de-la-societe`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

### Inscription et vérification de la société

- Type d'activité de la société (INS64) :
  - [INS74] La page « La société » d'un établissement montre le libellé du type et, à part, le code d'activité de l'établissement lu au répertoire Sirene, avec son libellé, et ses activités cochées.
