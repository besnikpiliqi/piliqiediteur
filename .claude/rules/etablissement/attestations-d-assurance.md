---
paths:
  - "app/Domain/Facturation/**/*AttestationAssurance*"
  - "app/Filament/App/**/*AttestationAssurance*"
  - "app/Policies/*AttestationAssurance*"
  - "tests/**/*AttestationAssurance*"
  - "database/migrations/*_create_attestations_assurance_table.php"
  - "database/migrations/*_create_attestations_assurance_etablissements_table.php"
---

# Attestations d’assurance

Attestation d’assurance décennale qui couvre l’établissement, en lecture, jointe aux devis et aux factures de travaux soumis à l’assurance décennale. La société la dépose dans les onglets de son « Identité » (`societe/identite`) ; les règles de l’attestation sont dans `commun/chantiers`.

## Boutons qui l’ouvrent

- « Attestations d’assurance » (entrée de menu) : Menus de la maquette : responsable. Accès : établissement qui a coché « Chantiers » : il ne voit que l’attestation qui le couvre.

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |

## Tâches

- `attestations_assurance` : « Déposer l’attestation » de `societe/identite` (onglet des attestations d’assurance) (`HCL92`).
- `attestations_assurance_etablissements` : le même dépôt, pour les établissements que la société coche (`HCL92`).

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N8.10 | `images-module-08/N8.10-attestation-de-l-etablissement`, `images-module-08/N8.10-attestation-de-l-etablissement-aucune` | Attestation d’assurance ; Attestation d’assurance décennale |

## Tables

- `attestations_assurance` : attestation d'assurance décennale déposée par la société, jointe aux devis et aux factures de travaux des établissements qu'elle couvre.
- `attestations_assurance_etablissements` : attestation de la société désignée comme couvrant cet établissement.

## Lot

- L32

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/outillage`, `commun/organisation`, `commun/documents-de-vente`, `commun/isolation-espace-de-la-societe`, `commun/chantiers`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

Cette partie n’a aucune règle à elle seule : elle suit celles de ses fichiers communs et celles que citent ses boutons.
