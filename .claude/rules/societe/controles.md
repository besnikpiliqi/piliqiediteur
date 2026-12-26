---
paths:
  - "app/Filament/Societe/**/Controles*"
  - "tests/Feature/Societe/Controles*"
  - "tests/Browser/Societe/Controles*"
  - "database/migrations/*_create_controles_societe_table.php"
---

# Contrôles

Page « Contrôles » de la comptabilité de la société, pour qui la tient (écrans N17.9) : les contrôles du dossier d’un cabinet, calculés par le même code et de la même façon sur les soldes de la société, sans cycles ni visas ; calcul à l’ouverture de la page après un changement, au figement d’un mois et par « Relancer les contrôles », jamais à chaque écriture ; résultat gardé avec la date de son calcul ; un contrôle en anomalie n’empêche la clôture que là où une règle de clôture le dit. Ce n’est pas l’onglet « Contrôles » d’un dossier (cabinet/controles) : ses résultats sont ceux de la société, sans dossier ni cycle de révision, et la révision (feuilles maîtresses, visas, seuil de signification) reste au cabinet. Règle : CCB47, dans commun/controles-comptables.

## Boutons qui l’ouvrent

- « Contrôles » (entrée de menu) : Propriétaire et administrateur coché « Tenir la comptabilité », pour qui tient la comptabilité de la société (absent du menu de tout autre administrateur)

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Relancer les contrôles | N17.9 | Recalcule les contrôles sur les soldes de la société et garde le résultat avec sa date. | `controles_societe` | CCB47 |

### Sans effet

- Corriger

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N17.9 | `images-module-17/N17.9-controles-de-la-comptabilite-proprietaire` | Contrôles ; Achats et fournisseurs ; Trésorerie ; Ventes et écritures ; État : TVA et IS |

## Mène à

- `societe/banque` : « Corriger »
- `societe/charges` : « Corriger »

## Tables

- `controles_societe` : le résultat de chaque contrôle de PILIQI sur la comptabilité d'un exercice de la société, avec la date de son calcul.

## Lot

- L104

## Fichiers communs

- `commun/isolation`, `commun/isolation-espace-de-la-societe`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/demandes-repetees`, `commun/isolation-cabinets`, `commun/ecritures-comptables`, `commun/controles-comptables`, `commun/cloture-et-comptes-annuels`, `commun/banque-et-rapprochement`, `commun/cabinet-hors-des-etablissements`, `commun/organisation`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

Cette partie n’a aucune règle à elle seule : elle suit celles de ses fichiers communs et celles que citent ses boutons.
