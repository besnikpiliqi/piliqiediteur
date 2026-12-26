---
paths:
  - "app/Filament/Cabinet/Pages/NouveauDossier*"
  - "app/Filament/Cabinet/**/Dossier/MiseEnPlace*"
  - "app/Domain/Cabinets/**/CreerUnDossier*"
  - "app/Domain/Production/**/MiseEnPlace*"
  - "tests/Feature/Cabinets/NouveauDossier*"
  - "tests/Browser/Cabinet/NouveauDossier*"
  - "tests/Browser/Cabinet/MiseEnPlace*"
---

# Nouveau dossier

Création d'un dossier par son SIREN (la société, la mission, l'équipe, ce que PILIQI paramètre seul), puis la page « Mise en place » qui suit ses étapes, mandats et accès compris.

## Boutons qui l’ouvrent

- « Nouveau dossier » (entrée de menu) : Propriétaire du cabinet seul
- « Mise en place » (onglet du dossier) : Propriétaire du cabinet et équipe du dossier pendant sa mise en place, chacun selon son rôle

## Ce que chaque bouton enregistre

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Droit | Refus et cas limites |
| --- | --- | --- | --- | --- | --- |
| Inviter le client | F9.4 | À DIRE (ouvre R13.3 · Inviter sur PILIQI) | À DIRE | À DIRE | À DIRE |
| Vérifier l’identité | F9.4 | À DIRE (ouvre R9.4 · Identification du client · vigilance du dossier 0719 · PILIQI) | À DIRE | À DIRE | À DIRE |
| Envoyer pour signature | F9.4 | À DIRE | À DIRE | À DIRE | À DIRE |
| Préparer le bilan d’ouverture | F9.4 | À DIRE (ouvre R9.4 · Bilan d’ouverture · dossier 0719 · PILIQI) | À DIRE | À DIRE | À DIRE |

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| F9.4 | `images-module-09/F9.4-dossier-du-cabinet-date-de-l-obligation` | SARL Boulangerie des Quais ; Mise en place du dossier ; Étapes ; Paramétré automatiquement ; Prochaines obligations |
| R13.3 | `images-module-13/R13.3-nouveau-dossier` | Dossiers |

## Mène à

- `cabinet/bilan-d-ouverture` : « Préparer le bilan d’ouverture »
- `cabinet/dossiers` : « Dossiers »
- `cabinet/identification-du-client` : « Vérifier l’identité »
- `cabinet/inviter-le-client` : « Inviter le client »
- `cabinet/mission` : « Relire »

## Tables

- Aucune à elle.
- Lit aussi : À DIRE

## Tests propres

- À DIRE

## Lot

- L48, L53

## Fichiers communs

- `commun/cabinet-hors-des-etablissements`, `commun/cabinets-et-liens`, `commun/conservation`, `commun/demandes-repetees`, `commun/developpement-et-securite`, `commun/dossiers-du-cabinet`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/equipe-du-cabinet`, `commun/isolation`, `commun/isolation-cabinets`, `commun/organisation`, `commun/outillage`, `commun/versions-des-regles-fiscales`, `commun/fichiers-recus-et-place`

## Règles

<!-- RÈGLES -->
