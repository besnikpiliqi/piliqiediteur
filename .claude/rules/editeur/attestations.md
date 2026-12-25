---
paths:
  - "app/Filament/Editeur/Resources/Attestation*/**"
  - "tests/Feature/Editeur/Attestations/**"
  - "tests/Browser/Editeur/Attestations/**"
  - "**/*{AttestationEditeur,ModeleAttestation}*"
  - "**/*{AttestationEditeur,ModeleAttestation}*/**"
  - "database/migrations/*_create_attestations_editeur_table.php"
  - "database/migrations/*_create_modeles_attestation_editeur_table.php"
---

# Attestations de l’éditeur

Attestation par établissement et par version majeure, modèle signé par le représentant légal, copie redonnée (N25.15). Tables : attestations_editeur, modeles_attestation_editeur.

## Boutons qui l’ouvrent

- « Attestations » (entrée de menu) : administrateur de l’éditeur, opérateur

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Signer le modèle | N25.15 | Enregistre le modèle de la version majeure, signé par le représentant légal de l’éditeur ; les attestations qui l’attendaient se délivrent. | `modeles_attestation_editeur` | ADM67, CAC114 |

### Sans effet

- Signer le modèle de la version majeure 1
- Redonner une copie

## Tâches

- `attestations_editeur` : une tâche délivre l’attestation à la validation de la société, à la création d’un établissement dans une société validée et à chaque version majeure.

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N25.15 | `images-module-25/N25.15-attestations-liste`, `images-module-25/N25.15-pdf-modele-attestation-editeur-version-majeure-1`, `images-module-25/N25.15-redonner-une-copie`, `images-module-25/N25.15-signer-le-modele` | Attestations de l’éditeur ; Attestation de l’éditeur : version majeure 1 ; Attestations délivrées ; Redonner une copie ; Signer le modèle d’une version majeure ; Signer le modèle de la version majeur… |

## Boutons qui ouvrent

- « Ouvrir le PDF du modèle » (N25.15) : N25.15 · Aperçu du PDF · modèle d’attestation de l’éditeur · PILIQI

## Mène à

- `editeur/connexion` : « Déconnexion »

## Tables

- `attestations_editeur` : l'attestation individuelle de l'éditeur délivrée d'elle-même à un établissement pour une version majeure, et son volet 2 signé par la société ; la liste de l'éditeur, toutes sociétés réunies, se lit par sa fonction de la base.
- `modeles_attestation_editeur` : le modèle de l'attestation individuelle d'une version majeure de PILIQI, signé par le représentant légal de l'éditeur ; une version sans ligne attend sa signature, et la tâche qui délivre les attestations le lit par sa fonction de la base.

## Lot

- L84

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/outillage`, `commun/organisation`, `commun/espace-de-l-editeur`, `commun/conservation`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`

## Règles

### Administration de l'éditeur

- [ADM67] Attestation de l'éditeur : par établissement et par version majeure, au nom du représentant légal de l'éditeur, qui signe le modèle de chaque version majeure, délivrée d'elle-même (voir « Caisse et clôtures ») (décision de Claude).
