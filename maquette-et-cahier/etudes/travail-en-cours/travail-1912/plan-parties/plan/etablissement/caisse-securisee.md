---
paths:
  - "app/Domain/CaisseSecurisee/**"
  - "app/Domain/Facturation/**/*{Registre,Archive,Integrite,AttestationEditeur}*"
  - "app/Filament/App/**/*{Registre,Archive,Integrite,AttestationEditeur}*"
  - "app/Policies/*{Registre,Archive,Integrite,AttestationEditeur}*"
  - "tests/**/*{Registre,Archive,Integrite,AttestationEditeur}*"
  - "database/migrations/*_create_archives_fiscales_table.php"
  - "database/migrations/*_create_enregistrements_fiscaux_table.php"
  - "database/migrations/*_create_tetes_registre_fiscal_table.php"
  - "database/migrations/*_create_traces_evenements_table.php"
---

# Caisse sécurisée

Registre signé et journal des événements de l’établissement (route `caisse-securisee`) : suites signées et chaînées, contrôle d’intégrité, archives fiscales, attestation de l’éditeur (table `attestations_editeur`).

## Boutons qui l’ouvrent

- « Caisse sécurisée » (entrée de menu) : Menus de la maquette : propriétaire, administrateur, responsable, observateur, propriétaire d’un cabinet (établissement du cabinet). Accès : selon les autorisations d’établissement cochées (`comptes-et-equipe.md`).

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Signer le volet 2 | E25.9, F25.10, N25.9, N6.7 | Confirmé par le mot de passe, signe le volet 2 de l’attestation dans PILIQI. | `attestations_editeur` | caisse-et-clotures.md:118 |
| Vérifier l’intégrité | E26.5, E6.8, N26.20, N6.10 | Recalcule empreintes et signatures et n’écrit que l’alerte d’une rupture. | `alertes_editeur` | caisse-et-clotures.md:120 |
| Vérifier l’archive | N6.6 | Recalcule l’archive signée et n’écrit que l’alerte d’une rupture. | `alertes_editeur` | caisse-et-clotures.md:120 |
| Choisir un fichier | N6.7 | Dépose le volet 2 signé à la main, après ses contrôles. | `fichiers_en_controle`, `attestations_editeur` | caisse-et-clotures.md:118 |

### Sans effet

- Télécharger l’attestation (PDF)
- Exporter le journal (CSV)
- Exporter le journal (XLSX)
- Télécharger
- Restituer au format de l’administration
- Télécharger le volet 2 signé

## Tâches

- `archives_fiscales` : archive signée, produite à la clôture d’un exercice de l’établissement (`caisse-et-clotures.md:66`).
- `enregistrements_fiscaux` : écrite par les gestes de la caisse, des paiements, des factures, des avoirs et des clôtures (`caisse-et-clotures.md:120`).
- `tetes_registre_fiscal` : écrite avec chaque ligne du registre, par les mêmes gestes (`caisse-et-clotures.md:120`).
- `traces_evenements` : écrite avec chaque événement du registre, par les gestes qui l’inscrivent (`caisse-et-clotures.md:87`).

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E25.9 | `images-module-1d/images-module-25-E25.9-attestation-version-majeure-et-signataire` | Attestation de la caisse sécurisée ; Attestation individuelle de l’éditeur ; Attestations de cet établissement ; Volet 2 · signature du représentant légal ; Ce que dit la loi |
| E26.5 | `images-module-1d/images-module-26-E26.5-liste-registre-telephone` | Caisse sécurisée |
| E6.8 | `images-module-1d/images-module-06-E6.8-registre-attestation-et-archives`, `images-module-1d/images-module-06-E6.8-registre-chaine-rompue`, `images-module-1d/images-module-06-E6.8-registre-export-xlsx`, `images-module-1d/images-module-06-E6.8-registre-fiche-d-une-ligne`, `images-module-1d/images-module-06-E6.8-registre-nouveaux-evenements` | Caisse sécurisée |
| EM25.11 | `images-module-25/EM25.11-email-ip-nouvelle`, `images-module-25/EM25.11-email-rupture-de-chaine`, `images-module-25/EM25.11-email-ticket-z-non-signe` |  |
| F25.10 | `images-module-25/F25.10-attestation-version-majeure` | Attestation de la caisse sécurisée ; Attestation individuelle de l’éditeur ; Volet 2 · signature du représentant légal ; Ce que dit la loi |
| N25.9 | `images-module-25/N25.9-pdf-attestation-individuelle-editeur-version-maj` | Attestation de la caisse sécurisée ; Attestation individuelle de l’éditeur ; Attestations de cet établissement ; Volet 2 · signature du représentant légal ; Ce que dit la loi |
| N26.20 | `images-module-26/N26.20-caisse-securisee-panneau-etablissement-vue-fonta`, `images-module-26/N26.20-caisse-securisee-panneau-etablissement-vue-s-had` | Caisse sécurisée |
| N6.10 | `images-module-06/N6.10-caisse-securisee-etablissement-montreuil-vu-s-ha` | Caisse sécurisée |
| N6.6 | `images-module-06/N6.6-archives-de-la-caisse`, `images-module-06/N6.6-archives-echec`, `images-module-06/N6.6-archives-vide`, `images-module-06/N6.6-fichier-archive-signee-exercice-clos` | Archives de la caisse |
| N6.7 | `images-module-06/N6.7-attestation-a-signer`, `images-module-06/N6.7-attestation-signee`, `images-module-06/N6.7-attestation-signee-a-la-main`, `images-module-06/N6.7-pdf-attestation-editeur-etablissement`, `images-module-06/N6.7-pdf-volet-2-signe-attestation` | Attestation de la caisse sécurisée ; Attestation individuelle de l’éditeur ; Volet 2 · signature du représentant légal ; Ce que dit la loi |

## Boutons qui ouvrent

- « Caisse sécurisée » (E25.9) : E6.8 · Caisse sécurisée
- « Afficher le mot de passe » (E25.9)
- « Afficher » (E26.5) : E6.8 · Caisse sécurisée
- « Attestation » (E6.8) : N6.7 · Attestation de la caisse sécurisée
- « Archives » (E6.8) : N6.6 · Archives de la caisse

## Mène à

- `editeur/connexion` : « Ouvrir l’espace de l’éditeur »
- `etablissement/factures` : « TK-MTR-2027-008192 »
- `etablissement/inventaire-d-ouverture` : « Afficher »

## Tables

- `archives_fiscales` : l'archive signée d'un exercice clos de la caisse.
- `enregistrements_fiscaux` : une ligne du registre signé de l'établissement, numérotée et chaînée dans sa suite.
- `tetes_registre_fiscal` : la dernière ligne de chaque suite du registre signé d'un établissement, ligne que verrouille le geste qui en ajoute une.
- `traces_evenements` : l'adresse IP et le navigateur d'un événement du registre signé, rangés à part de son contenu signé.

## Lot

- L20, L26

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/outillage`, `commun/organisation`, `commun/versions-des-regles-fiscales`, `commun/journee-de-caisse`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

<!-- RÈGLES -->
caisse-et-clotures.md:17
caisse-et-clotures.md:86
caisse-et-clotures.md:87
caisse-et-clotures.md:88
caisse-et-clotures.md:89
caisse-et-clotures.md:113
caisse-et-clotures.md:114
caisse-et-clotures.md:115
caisse-et-clotures.md:116
caisse-et-clotures.md:117
caisse-et-clotures.md:118
caisse-et-clotures.md:120
lois-a-relire.md:62
lois-a-relire.md:64
