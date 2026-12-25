---
paths:
  - "app/Filament/Societe/**/JournalDAudit*"
  - "tests/**/JournalAuditSociete*"
  - "app/Filament/Cabinet/Pages/JournalDAudit*"
  - "tests/Feature/Cabinets/JournalDAudit*"
  - "tests/Browser/Cabinet/JournalDAudit*"
---

# Journal d’audit

Journal d'audit de la société : chaque geste inscrit, filtré par période, compte et établissement, sans donnée effacée. Dans l’espace du cabinet, « Journal d’audit » (R13.6, R25.1) ouvre le même journal, celui de la société du cabinet, actes de l’éditeur et événements des liens compris, au seul propriétaire du cabinet ; le « Journal des dossiers » reste cabinet/journal-des-dossiers. Les tables journal_audit, tetes_journal_audit et traces_audit sont les tables de tous de commun/emails-audit-et-fichiers (ORG54) : la page les lit, et chaque partie y écrit par les actions de ce fichier commun.

## Boutons qui l’ouvrent

- « Journal d’audit » (entrée de menu) : Propriétaire seul (absent du menu de l’administrateur)
- « Journal d’audit (menu du cabinet) » (entrée de menu) : Propriétaire du cabinet seul

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |

### Sans effet

- Exporter
- Télécharger la période (CSV)

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E1.1 | `images-module-1d/images-module-1b-E1.1-journal-d-audit-export-en-preparation`, `images-module-1d/images-module-1b-E1.1-journal-d-audit-menu-d-export`, `images-module-1d/images-module-1b-E1.1-journal-d-audit-periode-et-export` | Journal d’audit |
| E14.5 | `images-module-1d/images-module-14-E14.5-journal-d-audit-exports-de-mon-expert-comptable` | Journal d’audit |
| E20.12 | `images-module-1d/images-module-20-E20.12-journal-d-audit-evenements-des-fichiers-et-des-comptes` | Journal d’audit |
| E23.11 | `images-module-1d/images-module-23-E23.11-journal-d-audit-paiement-en-ligne` | Journal d’audit |
| E24.11 | `images-module-1d/images-module-24-E24.11-journal-d-audit-abonnement` | Journal d’audit |
| E25.1 | `images-module-1d/images-module-25-E25.1-journal-d-audit-actes-de-l-editeur`, `images-module-1d/images-module-25-E25.1-journal-d-audit-intervention-de-l-editeur` | Journal d’audit |
| E26.6 | `images-module-1d/images-module-26-E26.6-journal-d-audit-heure-repetee` | Journal d’audit |
| E9.11 | `images-module-1d/images-module-09-E9.11-journal-d-audit-facture-electronique` | Journal d’audit |
| F25.7 | `images-module-25/F25.7-journal-d-audit-filtre-origine-l-editeur` | Journal d’audit |
| R13.6 | `images-module-13/R13.6-journal-d-audit`, `images-module-13/R13.6-journal-d-audit-periode-vide` | Journal d’audit ; Avant ; Après |
| R25.1 | `images-module-25/R25.1-journal-du-cabinet-actes-de-l-editeur` | Journal d’audit ; Avant ; Après |

## Boutons qui ouvrent

- « CSV » (E1.1) : E1.1 · Journal d’audit : l’heure répétée
- « XLSX » (E1.1) : E1.1 · Journal d’audit : l’heure répétée
- « Afficher » (E1.1)
- « 1 » (E20.12)
- « Suivant » (E20.12)
- « Précédent » (E26.6)
- « Toutes » (R13.6)
- « Opérations » (R13.6)
- « Accès » (R13.6)
- « Vérification » (R13.6)
- « Toutes origines » (R13.6)
- « Une personne » (R13.6)
- « L’éditeur » (R13.6)
- « Le système » (R13.6)
- « L’autre société » (R13.6)
- « Un client, par son lien » (R13.6)

## Mène à

- `etablissement/factures` : « Afficher »
- `etablissement/factures-d-achat` : « Afficher »
- `societe/facture-electronique` : « Afficher »

## Tables

- Aucune à elle.

## Lot

- L05, L38, L51, L83, L84

## Fichiers communs

- `commun/isolation`, `commun/isolation-espace-de-la-societe`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/isolation-cabinets`, `commun/equipe-du-cabinet`, `commun/cabinets-et-liens`, `commun/organisation`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

### Lois à relire avant leur lot · [LOI23] L05 · Journal d'audit

- [LOI25] **S171** · CNIL, délibération n° 2021-122, § 8 (Légifrance ou cnil.fr) : journaux du système effacés un an après leur écriture ; décret n° 2019-341, art. 2 : numéro de sécurité sociale ; ordonnance n° 45-2138, art. 21 : secret professionnel du cabinet. Règles : « Administration de l'éditeur », « Les journaux du système ne portent » ; « Données personnelles », « le numéro de sécurité sociale des salariés » ; « Connexion et sécurité des comptes », « le rappel du secret professionnel » ; « Échanges entre le comptable et la société », « se gardent dix ans à compter ». Aussi L47 et L80.
