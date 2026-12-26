---
paths:
  - "app/Domain/Tenancy/**/IdentiteSociete*"
  - "app/Domain/Tenancy/**/BeneficiaireEffectif*"
  - "app/Domain/Tenancy/**/Mediateur*"
  - "app/Filament/Societe/**/Identite*"
  - "app/Integrations/Sirene/**/Siren*"
  - "app/Integrations/Rne/**"
  - "tests/**/IdentiteSociete*"
  - "app/Filament/Cabinet/Pages/IdentiteDuCabinet*"
  - "app/Domain/Cabinets/**/Identite*"
  - "tests/Feature/Cabinets/Identite*"
  - "tests/Browser/Cabinet/IdentiteDuCabinet*"
  - "database/migrations/*_create_societes_table.php"
---

# Identité

Identité de la société : SIREN, dénomination, forme, siège, type et code d'activité, médiateur de la consommation, mentions de ses documents, attestations d'assurance déposées (onglet de l'écran, règles dans commun/chantiers). Dans l’espace du cabinet, « Identité du cabinet » (N13.2, N13.3, R13.5) ouvre la même identité, celle de la société du cabinet, que le propriétaire du cabinet modifie et que chaque membre lit, avec en lecture le code d’activité et l’inscription à l’Ordre (données de cabinet/verification) et la liste de ses établissements, où il facture ses honoraires.

## Boutons qui l’ouvrent

- « Identité » (entrée de menu) : Propriétaire et administrateur de tous les établissements, chaque geste selon ses autorisations
- « Identité du cabinet (menu du cabinet) » (entrée de menu) : Propriétaire du cabinet (gestes) ; chaque membre du cabinet en lecture
- « Cadre rouge d’une ouverture : Identité » (page hors menu) : Opérateur de l’éditeur qui a pris l’ouverture, en lecture seule, 24 heures au plus (la page s’ouvre depuis editeur/ouvertures, où sont les écrans N25.11-cadre-rouge-*)
- « Identité · Attestations d’assurance (espace de la société) » (page hors menu) : Propriétaire et administrateur de tous les établissements, qui déposent l’attestation d’assurance décennale et choisissent les établissements couverts (onglet de « Identité »)

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Enregistrer (identité) | E1.2, E7.9, E8.7, E9.9, F8.1, N8.10, R13.5 | Enregistre l’identité, le médiateur et l’assurance professionnelle de la société, et la taille de l’entreprise quand la page la porte. | `societes`, `regimes_tva_societe` | societe-et-etablissements.md:65, societe-et-etablissements.md:67, societe-et-etablissements.md:73 |
| Enregistrer (établissements couverts) | E1.2, E7.9, E8.7, E9.9, F8.1, N8.10, R13.5 | La fenêtre enregistre les établissements que couvre l’attestation, et, si la société anticipe, la date où elle émet par une plateforme agréée, datée. | `attestations_assurance_etablissements`, `regimes_tva_societe` | hebergement-chantiers-location.md:92, societe-et-etablissements.md:73 |
| Déposer l’attestation | N8.10 | Dépose l’attestation d’assurance décennale, avec son PDF et les établissements qu’elle couvre. | `attestations_assurance`, `attestations_assurance_etablissements`, `fichiers_en_controle_societe` | hebergement-chantiers-location.md:92 |

### Sans effet

- Déposer une attestation

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E1.2 | `images-module-1d/images-module-1b-E1.2-identite-societe-en-liquidation`, `images-module-1d/images-module-1b-E1.2-identite-societe-en-liquidation-cochee` | Identité de la société ; Identité légale ; Siège social ; Assurance professionnelle |
| E14.4 | `images-module-1d/images-module-14-E14.4-identite-en-lecture-seule` | SARL Troc Multimédia ; Fiche du dossier ; IdentitéiIdentité légale, type d’activité et réglages fiscaux communs de la société : ils se lisent dans la société, ave ; Fiscalité |
| E7.9 | `images-module-1d/images-module-07-E7.9-identite-de-la-societe-mediateur` | Identité de la société ; Identité légale ; Siège social ; Médiateur de la consommation ; Assurance professionnelle |
| E8.7 | `images-module-1d/images-module-08-E8.7-identite-attestations` | Identité de la société ; Identité légale ; Siège social ; Assurance professionnelle |
| E9.9 | `images-module-1d/images-module-09-E9.9-identite-taille-de-l-entreprise` | Identité de la société ; Identité légale ; Siège social ; Assurance professionnelle |
| F8.1 | `images-module-08/F8.1-identite-assurance-professionnelle` | Identité de la société ; Identité légale ; Siège social ; Assurance professionnelle |
| N13.2 | `images-module-13/N13.2-page-identite-cabinet-vue-lg-garnier`, `images-module-13/N13.2-page-identite-cabinet-vue-sv-sarah-v` | Identité du cabinet ; Identité légale ; Siège social ; Inscription à l’Ordre ; Code d’activité |
| N13.3 | `images-module-13/N13.3-page-identite-cabinet-vue-ib-ines-b` | Identité du cabinet ; Identité légale ; Siège social ; Inscription à l’Ordre ; Code d’activité |
| N8.10 | `images-module-08/N8.10-apercu-pdf-attestation-assurance-deposee`, `images-module-08/N8.10-attestations-d-assurance`, `images-module-08/N8.10-attestations-d-assurance-aucune`, `images-module-08/N8.10-attestations-d-assurance-expiree`, `images-module-08/N8.10-deposer-une-attestation`, `images-module-08/N8.10-deposer-une-attestation-fichier-refuse`, `images-module-08/N8.10-etablissements-couverts` | Attestations d’assurance |
| R13.5 | `images-module-1d/images-module-13-R13.5-identite-du-cabinet`, `images-module-1d/images-module-13-R13.5-identite-du-cabinet-membre` | Identité du cabinet ; Identité légale ; Siège social ; Inscription à l’Ordre ; Code d’activité ; Établissements |

## Boutons qui ouvrent

- « Mon dossier » (E14.4)
- « Synthèse » (E14.4)
- « Pièces » (E14.4)
- « Ventes et achats » (E14.4)
- « Charges » (E14.4)
- « Banque » (E14.4)
- « Écritures » (E14.4)
- « Comptes » (E14.4)
- « TVA » (E14.4)
- « Contrôles » (E14.4)
- « Paie et DSN » (E14.4)
- « Juridique » (E14.4)
- « Conseil et IS » (E14.4)
- « Échanges » (E14.4)
- « i » (E14.4)
- « Ouvrir la page des attestations » (E8.7) : N8.10 · Attestations d’assurance
- « Capital variable » (N13.2)
- « Identité » (N8.10) : E8.7 · Identité de la société
- « Autres gestes » (N8.10)
- « Établissements couverts » (N8.10) : N8.10 · Attestations d’assurance

## Mène à

- `cabinet/fiche` : « Fiche »
- `cabinet/verification` : « Voir la vérification du cabinet »
- `societe/etablissements` : « Gérer dans l’administration »

## Tables

- `societes` : une ligne par inscription d'un SIREN, entreprise ou cabinet d'expertise comptable ; toutes les données d'une société s'y rattachent.

## Lot

- L11, L09, L10, L46, L03, L34

## Fichiers communs

- `commun/isolation`, `commun/isolation-espace-de-la-societe`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/demandes-repetees`, `commun/isolation-cabinets`, `commun/chantiers`, `commun/lecture-seule-et-fermeture`, `commun/cabinets-et-liens`, `commun/equipe-du-cabinet`, `commun/cabinet-hors-des-etablissements`, `commun/ouvertures-de-l-editeur`, `commun/organisation`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

<!-- RÈGLES -->
societe-et-etablissements.md:64
societe-et-etablissements.md:65
societe-et-etablissements.md:66
societe-et-etablissements.md:67
societe-et-etablissements.md:93
societe-et-etablissements.md:94
societe-et-etablissements.md:99
societe-et-etablissements.md:100
societe-et-etablissements.md:101
societe-et-etablissements.md:102
societe-et-etablissements.md:103
societe-et-etablissements.md:104
