---
paths:
  - "app/Filament/Cabinet/**/Dossier/BilanDOuverture*"
  - "app/Domain/Production/**/BilanDOuverture*"
  - "tests/Feature/Production/BilanDOuverture*"
  - "tests/Browser/Cabinet/BilanDOuverture*"
---

# Bilan d’ouverture

Étape 3 de la mise en place : bilan d'ouverture du premier exercice tenu dans PILIQI, importé d'un FEC ou d'une balance, ou saisi, contrôlé puis validé. Elle ne sert qu’aux dossiers dont le cabinet tient la comptabilité dans le dossier (client non lié, exercice « Tenue par mon cabinet », production-comptable-du-cabinet.md:16) ; en « Tenue dans PILIQI », le bilan d’ouverture est celui de la société, societe/tenue-de-l-exercice (renvoi dans parties_d_autres_espaces).

## Boutons qui l’ouvrent

- « Préparer le bilan d’ouverture » (étape) : Équipe du dossier selon son rôle ; validation par le chef de mission ou le signataire

## Ce que chaque bouton enregistre

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Droit | Refus et cas limites |
| --- | --- | --- | --- | --- | --- |
| Inviter le client | R9.4 | À DIRE (ouvre R13.3 · Inviter sur PILIQI) | À DIRE | À DIRE | À DIRE |
| Préparer le bilan d’ouverture | R9.4 | À DIRE (ouvre R9.4 · Bilan d’ouverture · dossier 0719 · PILIQI) | À DIRE | À DIRE | À DIRE |
| Valider le bilan d’ouverture | R9.4 | À DIRE (ouvre R9.4 · Bilan d’ouverture validé · dossier 0719 · PILIQI) | À DIRE | À DIRE | À DIRE |
| Envoyer pour signature | R9.4 | À DIRE (ouvre N17.6 · Lettre de mission · envoyer et versions) | À DIRE | À DIRE | À DIRE |
| Vérifier l’identité | R9.4 | À DIRE | À DIRE | À DIRE | À DIRE |
| Enregistrer l’identification | R9.4 | À DIRE (ouvre R9.4 · Identification enregistrée · mise en place du dossier 0719 · P…) | À DIRE | À DIRE | À DIRE |

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| R9.4 | `images-module-09/R9.4-bilan-d-ouverture-du-dossier-apres`, `images-module-09/R9.4-bilan-d-ouverture-du-dossier` | SARL Boulangerie des Quais ; Bilan d’ouverture ; Écriture d’à-nouveaux ; Détail ; Source du bilan d’ouverture ; Fichier ; Aperçu des comptes ; Contrôle d’équilibre |

## Mène à

- `cabinet/dossiers` : « Dossiers »
- `cabinet/identification-du-client` : « Enregistrer l’identification »
- `cabinet/inviter-le-client` : « Inviter le client »
- `cabinet/mission` : « Envoyer pour signature », « Relire »
- `cabinet/nouveau-dossier` : « Annuler », « Fermer »

## Tables

- Aucune à elle.
- Lit aussi : À DIRE

## Tests propres

- À DIRE

## Lot

- L53

## Fichiers communs

- `commun/cabinet-hors-des-etablissements`, `commun/cabinets-et-liens`, `commun/cloture-et-comptes-annuels`, `commun/comptabilite-du-dossier`, `commun/conservation`, `commun/demandes-repetees`, `commun/developpement-et-securite`, `commun/dossiers-du-cabinet`, `commun/ecrans-et-gestes`, `commun/ecritures-comptables`, `commun/emails-audit-et-fichiers`, `commun/equipe-du-cabinet`, `commun/isolation`, `commun/isolation-cabinets`, `commun/organisation`, `commun/outillage`, `commun/fichiers-recus-et-place`

## Règles

<!-- RÈGLES -->
